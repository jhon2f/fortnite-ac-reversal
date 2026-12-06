# Devirtualized pseudocode — chain driver_140417789

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140417789` |
| seed | `0x23570fae3f32be8a` |
| insns_emulated | `3958` |
| expected_insns | `1270` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdb399422d6895132` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 6603 |
| stmts after lifting | 2724 |
| constant-only writes before fold | 1207 |
| constant-only writes after fold  | 1207 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 664 |
| CSE duplicate RHS avoided | 88 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xdb399422d6893cec
   rcx = 0xdccd437a29029596
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xdb399422d6895134
```

## CSE common sub-expressions

```
    t1 = (v3069 * v3025)
    t2 = zext<?>(v3075)
    t3 = (v3080 ^ v3078)
    t4 = (v3082 * v3078)
    t5 = (v3093 >> 0x3c)
    t6 = (v3102 >> 0x20)
    t7 = (v3104 >> (zext<64>(extract<7:0>(v3095)) & 0x3f))
    t8 = (v3120 ^ v3118)
    t9 = (v3122 * v3118)
   t10 = (v3133 >> 0x3c)
   t11 = (v3142 >> 0x20)
   t12 = (v3144 >> (zext<64>(extract<7:0>(v3135)) & 0x3f))
   t13 = (v3111 ^ v3089)
   t14 = (v3158 * v3078)
   t15 = (v3151 ^ v3129)
   t16 = (v3169 * v3118)
   t17 = zext<?>(v3180)
   t18 = zext<?>(v3183)
   t19 = zext<?>(v3193)
   t20 = zext<?>(v3196)
   t21 = zext<?>(v3204)
   t22 = (v3176 ^ v3165)
   t23 = concat(0x0, ((v3235 == 1) ? 0x1 : 0x0))
   t24 = (v3241 ^ v3239)
   t25 = (v3243 * v3239)
   t26 = (v3254 >> 0x3c)
   t27 = (v3263 >> 0x20)
   t28 = (v3265 >> (zext<64>(extract<7:0>(v3256)) & 0x3f))
   t29 = (v3272 ^ v3250)
   t30 = (v3279 * v3239)
   t31 = (v3286 ^ v3165)
   t32 = concat(extract<63:8>(v3250), ((v3305 == 1) ? 0x1 : 0x0))
   t33 = (v3076 ^ v3309)
   t34 = (v3311 * v3309)
   t35 = (v3322 >> 0x3c)
   t36 = (v3331 >> 0x20)
   t37 = (v3333 >> (zext<64>(extract<7:0>(v3324)) & 0x3f))
   t38 = (v3340 ^ v3318)
   t39 = (v3347 * v3309)
   t40 = (v3354 ^ v3165)
   t41 = zext<?>(v3365)
   t42 = concat(extract<63:8>(v3366), (((v3305 == 1) ? 0x1 : 0x0) & ((v3235 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, ((v3390 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3395)
   t45 = zext<?>(v3398)
   t46 = concat(0x0, (((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v3413)
   t48 = zext<?>(v3416)
   t49 = zext<?>(v3424)
   t50 = zext<?>(v3427)
   t51 = concat(extract<63:8>(v3428), (extract<7:0>(v3427) - extract<7:0>(v3416)))
   t52 = zext<?>(v3443)
   t53 = concat(extract<63:8>(v3444), ((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v3453)
   t55 = concat(extract<63:16>(v3454), (zext<16>(((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0))) * zext<16>((extract<7:0>(v3427) - extract<7:0>(v3416)))))
   t56 = zext<?>(v3460)
   t57 = concat(extract<63:8>(v3461), (extract<7:0>((zext<16>(((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0))) * zext<16>((extract<7:0>(v3427) - extract<7:0>(v3416))))) + extract<7:0>(v3416)))
   t58 = zext<?>(v3472)
   t59 = zext<?>(v3475)
   t60 = (v3485 >> 0x7)
   t61 = zext<?>(v3494)
   t62 = zext<?>(v3497)
   t63 = zext<?>(v3508)
   t64 = (v3513 >> 0x7)
   t65 = zext<?>(v3522)
   t66 = zext<?>(v3531)
   t67 = zext<?>(v3536)
   t68 = zext<?>(v3545)
   t69 = zext<?>(v3550)
   t70 = zext<?>(v3553)
   t71 = zext<?>(v3561)
   t72 = zext<?>(v3564)
   t73 = zext<?>(v3572)
   t74 = zext<?>(v3581)
   t75 = zext<?>(v3586)
   t76 = zext<?>(v3595)
   t77 = zext<?>(v3609)
   t78 = zext<?>(v3617)
   t79 = concat(extract<63:8>(v3618), (extract<7:0>(v3617) - extract<7:0>(v3609)))
   t80 = zext<?>(v3633)
   t81 = concat(extract<63:16>(v3634), (zext<16>(((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0))) * zext<16>((extract<7:0>(v3617) - extract<7:0>(v3609)))))
   t82 = concat(extract<63:8>(v3636), (extract<7:0>((zext<16>(((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0))) * zext<16>((extract<7:0>(v3617) - extract<7:0>(v3609))))) + extract<7:0>(v3609)))
   t83 = zext<?>(v3649)
   t84 = zext<?>(v3652)
   t85 = zext<?>(v3660)
   t86 = zext<?>(v3669)
   t87 = zext<?>(v3672)
   t88 = zext<?>(v3680)
   t89 = zext<?>(v3691)
   t90 = zext<?>(v3701)
   t91 = zext<?>(v3704)
   t92 = zext<?>(v3716)
   t93 = zext<?>(v3724)
   t94 = zext<?>(v3732)
   t95 = zext<?>(v3742)
   t96 = concat(extract<63:16>(v3733), (extract<15:0>(v3732) + zext<?>(v3752)))
   t97 = zext<?>(v3766)
   t98 = concat(extract<63:16>(v3767), ((extract<15:0>(v3766) + extract<15:0>(v3704)) + zext<?>(v3777)))
   t99 = zext<?>(v3791)
  t100 = zext<?>(v3804)
  t101 = zext<?>(v3812)
  t102 = zext<?>(v3820)
  t103 = zext<?>(v3828)
  t104 = zext<?>(v3833)
  t105 = zext<?>(v3841)
  t106 = zext<?>(v3851)
  t107 = zext<?>(v3861)
  t108 = zext<?>(v3869)
  t109 = zext<?>(v3877)
  t110 = zext<?>(v3885)
  t111 = zext<?>(v3893)
  t112 = zext<?>(v3901)
  t113 = zext<?>(v3910)
  t114 = zext<?>(v3913)
  t115 = zext<?>(v3922)
  t116 = zext<?>(v3930)
  t117 = zext<?>(v3941)
  t118 = zext<?>(v3949)
  t119 = zext<?>(v3959)
  t120 = concat(extract<63:16>(v3852), (extract<15:0>(v3851) + zext<?>(v3969)))
  t121 = concat(extract<63:16>(v3923), ((extract<15:0>(v3922) + extract<15:0>(v3791)) + zext<?>(v3985)))
  t122 = zext<?>(v3999)
  t123 = zext<?>(v4010)
  t124 = zext<?>(v4020)
  t125 = zext<?>(v4028)
  t126 = zext<?>(v4038)
  t127 = zext<?>(v4048)
  t128 = zext<?>(v4056)
  t129 = zext<?>(v4059)
  t130 = zext<?>(v4068)
  t131 = zext<?>(v4076)
  t132 = zext<?>(v4084)
  t133 = zext<?>(v4095)
  t134 = zext<?>(v4104)
  t135 = zext<?>(v4114)
  t136 = concat(extract<63:16>(v4029), (extract<15:0>(v4028) + zext<?>(v4124)))
  t137 = concat(extract<63:16>(v4000), (extract<15:0>(v3999) + zext<?>(v4140)))
  t138 = zext<?>(v4154)
  t139 = zext<?>(v4167)
  t140 = zext<?>(v4175)
  t141 = zext<?>(v4183)
  t142 = zext<?>(v4186)
  t143 = zext<?>(v4196)
  t144 = zext<?>(v4204)
  t145 = zext<?>(v4212)
  t146 = zext<?>(v4222)
  t147 = zext<?>(v4230)
  t148 = zext<?>(v4233)
  t149 = zext<?>(v4241)
  t150 = zext<?>(v4249)
  t151 = zext<?>(v4265)
  t152 = zext<?>(v4274)
  t153 = zext<?>(v4282)
  t154 = zext<?>(v4298)
  t155 = zext<?>(v4306)
  t156 = zext<?>(v4327)
  t157 = zext<?>(v4335)
  t158 = zext<?>(v4351)
  t159 = concat(extract<63:16>(v4328), (extract<15:0>(v4327) + zext<?>(v4361)))
  t160 = zext<?>(v4386)
  t161 = zext<?>(v4394)
  t162 = (v4474 ^ v4472)
  t163 = (v4478 * v4472)
  t164 = (v4489 >> 0x3c)
  t165 = (v4498 >> 0x20)
  t166 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
  t167 = (v4507 ^ v4485)
  t168 = (v4514 * v4472)
  t169 = (v4529 ^ v4527)
  t170 = (v4533 * v4527)
  t171 = (v4544 >> 0x3c)
  t172 = (v4553 >> 0x20)
  t173 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
  t174 = (v4562 ^ v4540)
  t175 = (v4569 * v4527)
  t176 = (v4576 ^ v4525)
  t177 = (v4589 ^ v4580)
  t178 = (v4600 ^ v4598)
  t179 = (v4613 * v4598)
  t180 = (v4624 >> 0x3c)
  t181 = (v4633 >> 0x20)
  t182 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
  t183 = (v4642 ^ v4620)
  t184 = (v4649 * v4598)
  t185 = (v4656 ^ v4587)
  t186 = (v4678 ^ v4660)
  t187 = (v4680 | v4591)
  t188 = concat(0x0, ((v4699 == 1) ? 0x1 : 0x0))
  t189 = (v4705 ^ v4703)
  t190 = (v4707 * v4703)
  t191 = (v4718 >> 0x3c)
  t192 = (v4727 >> 0x20)
  t193 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
  t194 = (v4736 ^ v4714)
  t195 = (v4743 * v4703)
  t196 = (v4750 ^ v4587)
  t197 = concat(0x0, ((v4769 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v4775)
  t199 = (v5125 ^ v5123)
  t200 = (v5127 * v5123)
  t201 = (v5138 >> 0x3c)
  t202 = (v5147 >> 0x20)
  t203 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
  t204 = (v5156 ^ v5134)
  t205 = (v5172 ^ v5170)
  t206 = (v5174 * v5170)
  t207 = (v5185 >> 0x3c)
  t208 = (v5194 >> 0x20)
  t209 = (v5196 >> (zext<64>(extract<7:0>(v5187)) & 0x3f))
  t210 = (v5163 * v5123)
  t211 = (v5203 ^ v5181)
  t212 = (v5214 * v5170)
  t213 = (v5210 ^ v5221)
  t214 = (v5234 ^ v5232)
  t215 = (v5247 * v5232)
  t216 = (v5258 >> 0x3c)
  t217 = (v5267 >> 0x20)
  t218 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
  t219 = (v5283 ^ v5225)
  t220 = (v5276 ^ v5254)
  t221 = (v5292 * v5232)
  t222 = (v5299 ^ v5221)
  t223 = (v5321 ^ v5314)
  t224 = (v5323 | v5285)
  t225 = (v5121 ^ v5337)
  t226 = (v5339 * v5337)
  t227 = (v5350 >> 0x3c)
  t228 = (v5359 >> 0x20)
  t229 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
  t230 = (v5368 ^ v5346)
  t231 = (v5375 * v5337)
  t232 = (v5382 ^ v5221)
  t233 = (v5393 ^ v5386)
  t234 = (v5395 | v5330)
  t235 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
  t236 = (v5456 * v5458)
  t237 = (v5464 + v5460)
  t238 = (v5466 * v4776)
  t239 = (v5460 - v5474)
  t240 = (v5510 + v5489)
  t241 = zext<?>(v5883)
  t242 = zext<?>(v5934)
  t243 = zext<?>(v5944)
  t244 = zext<?>(v5963)
  t245 = zext<?>(v5971)
  t246 = concat(0x0, ((extract<15:0>(v4327) + zext<?>(v4361)) + zext<?>(v6004)))
  t247 = zext<?>(v6018)
  t248 = zext<?>(v6027)
  t249 = zext<?>(v6035)
  t250 = (v6576 ^ v6574)
  t251 = (v6578 * v6574)
  t252 = (v6589 >> 0x3c)
  t253 = (v6598 >> 0x20)
  t254 = (v6600 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t255 = (v6607 ^ v6585)
  t256 = (v6614 * v6574)
  t257 = (v6621 ^ v4587)
  t258 = (v6632 + v6625)
  t259 = (v6634 * v4776)
  t260 = (v6693 - v6700)
  t261 = (v6712 + v6704)
  t262 = (v6730 ^ v6726)
  t263 = (v6732 * v6726)
  t264 = (v6743 >> 0x3c)
  t265 = (v6752 >> 0x20)
  t266 = (v6754 >> (zext<64>(extract<7:0>(v6745)) & 0x3f))
  t267 = (v6761 ^ v6739)
  t268 = (v6776 * v6726)
  t269 = (v6789 ^ v6787)
  t270 = (v6793 * v6787)
  t271 = (v6804 >> 0x3c)
  t272 = (v6813 >> 0x20)
  t273 = (v6815 >> (zext<64>(extract<7:0>(v6806)) & 0x3f))
  t274 = (v6822 ^ v6800)
  t275 = (v6829 * v6787)
  t276 = (v6836 ^ v6783)
  t277 = (v6847 ^ v6840)
  t278 = (v6728 ^ v6856)
  t279 = (v6858 * v6856)
  t280 = (v6869 >> 0x3c)
  t281 = (v6878 >> 0x20)
  t282 = (v6880 >> (zext<64>(extract<7:0>(v6871)) & 0x3f))
  t283 = (v6887 ^ v6865)
  t284 = (v6894 * v6856)
  t285 = (v6901 ^ v6783)
  t286 = (v6914 ^ v6912)
  t287 = (v6918 * v6912)
  t288 = (v6929 >> 0x3c)
  t289 = (v6938 >> 0x20)
  t290 = (v6940 >> (zext<64>(extract<7:0>(v6931)) & 0x3f))
  t291 = (v6954 ^ v6905)
  t292 = (v6956 | v6849)
  t293 = (v6947 ^ v6925)
  t294 = (v6970 * v6912)
  t295 = (v6977 ^ v6783)
  t296 = (v6988 ^ v6981)
  t297 = (v7017 - v6768)
  t298 = (v6990 | v6963)
  t299 = concat(0x0, ((v7036 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v7042)
  t301 = (v7065 ^ v7063)
  t302 = (v7067 * v7063)
  t303 = (v7078 >> 0x3c)
  t304 = (v7087 >> 0x20)
  t305 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
  t306 = (v7096 ^ v7074)
  t307 = (v7103 * v7063)
  t308 = (v7110 ^ v6783)
  t309 = (v7114 - v6768)
  t310 = (v7121 - v7027)
  t311 = (v7137 + v7129)
  t312 = (v7139 * v7050)
  t313 = (v7151 + v6768)
  t314 = (v7027 + v7147)
  t315 = (v7153 + v7161)
  t316 = (v7161 + v6768)
  t317 = (v7192 - v7184)
  t318 = (v7282 ^ v7280)
  t319 = (v7284 * v7280)
  t320 = (v7295 >> 0x3c)
  t321 = (v7304 >> 0x20)
  t322 = (v7306 >> (zext<64>(extract<7:0>(v7297)) & 0x3f))
  t323 = (v7320 - v7272)
  t324 = (v7313 ^ v7291)
  t325 = (v7330 * v7280)
  t326 = (v7337 ^ v5221)
  t327 = (v7359 - v6768)
  t328 = (v7361 - v7027)
  t329 = (v7369 - v7147)
  t330 = (v7426 + v7418)
  t331 = (v7461 * v4395)
  t332 = (v7463 + v5474)
  t333 = (v7486 ^ v7494)
  t334 = (v7496 + v7503)
  t335 = (v7513 * v7515)
  t336 = (v7515 + v7503)
  t337 = (v7517 + v7503)
  t338 = (v7545 + v7577)
  t339 = (v7561 - v7577)
  t340 = (v7569 - v7577)
  t341 = (v7625 * v7607)
  t342 = (v7581 + v7627)
  t343 = (v7597 - v7627)
  t344 = (v7589 - v7627)
  t345 = (v7870 - v7872)
  t346 = (v8039 - v7872)
  t347 = (v8085 + v8070)
  t348 = (v8115 * v7872)
  t349 = (v8107 + v7872)
  t350 = (v8117 - v8107)
  t351 = -(v8107)
  t352 = (v8139 * v8141)
  t353 = (v8121 + v8143)
  t354 = (v8123 - v8143)
  t355 = (v8131 - v8143)
  t356 = (v8398 * v8400)
  t357 = (v8388 - v8402)
  t358 = (v8414 + v8406)
  t359 = (v8437 - v8435)
  t360 = (v8439 - v8428)
  t361 = (v8457 + v8455)
  t362 = (v8501 * v8459)
  t363 = (v8536 - v8538)
  t364 = (v8552 * v8400)
  t365 = (v8558 + v8554)
  t366 = (v8508 + v8522)
  t367 = (v8522 - v8538)
  t368 = -(v8624)
  t369 = (v8640 * v8644)
  t370 = (v8658 + v8650)
  t371 = (v8650 - v8668)
  t372 = (v8691 + v8683)
  t373 = (v8693 * v8644)
  t374 = (v8644 | v8101)
  t375 = (v8727 - v8725)
  t376 = -(v8739)
  t377 = (v8716 * v8729)
  t378 = (v8785 - v8793)
  t379 = (v8797 + v8805)
  t380 = (v8729 - v8793)
  t381 = (v8815 + v8793)
  t382 = (v8893 + v8885)
  t383 = (v8954 - v8956)
  t384 = (v8966 + v8956)
  t385 = (v8980 * v8978)
  t386 = (v8982 - v8986)
  t387 = (v8986 + v8607)
  t388 = (v8988 - v8607)
  t389 = (v8996 + v8646)
  t390 = (v9004 - v8646)
  t391 = (v8642 - v8646)
  t392 = (v9135 + v7341)
  t393 = (v9173 + v9165)
  t394 = (v9261 * v4776)
  t395 = (v8683 - v9267)
  t396 = (v9269 + v9277)
  t397 = (v9293 + v9285)
  t398 = (v9307 + v9277)
  t399 = (v9263 + v5702)
  t400 = (v9335 + v8668)
  t401 = (v9343 + v9267)
  t402 = (v9383 + v9375)
  t403 = (v9385 + v7442)
  t404 = (v9569 * v9567)
  t405 = (v9575 >> 0x20)
  t406 = (v9584 >> 0x3c)
  t407 = (v9577 >> (zext<64>(extract<7:0>(v9586)) & 0x3f))
  t408 = (v9593 ^ v9571)
  t409 = (v9600 * v9567)
  t410 = (v9607 ^ v9563)
  t411 = (v9631 * v9611)
  t412 = (v9637 ^ v9563)
  t413 = (v9639 ^ v9633)
  t414 = (v9611 * v9565)
  t415 = (v9657 - v9653)
  t416 = extract<63:56>(v2048)
  t417 = extract<55:48>(v2048)
  t418 = extract<47:40>(v2048)
  t419 = extract<39:32>(v2048)
  t420 = extract<31:24>(v2048)
  t421 = extract<23:16>(v2048)
  t422 = extract<15:8>(v2048)
  t423 = extract<63:56>(v2050)
  t424 = extract<55:48>(v2050)
  t425 = extract<47:40>(v2050)
  t426 = extract<39:32>(v2050)
  t427 = extract<31:24>(v2050)
  t428 = extract<23:16>(v2050)
  t429 = extract<15:8>(v2050)
  t430 = extract<63:56>(v2054)
  t431 = extract<55:48>(v2054)
  t432 = extract<47:40>(v2054)
  t433 = extract<39:32>(v2054)
  t434 = extract<31:24>(v2054)
  t435 = extract<23:16>(v2054)
  t436 = extract<15:8>(v2054)
  t437 = extract<63:56>(v2058)
  t438 = extract<55:48>(v2058)
  t439 = extract<47:40>(v2058)
  t440 = extract<39:32>(v2058)
  t441 = extract<31:24>(v2058)
  t442 = extract<23:16>(v2058)
  t443 = extract<15:8>(v2058)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2051)
  t452 = extract<55:48>(v2051)
  t453 = extract<47:40>(v2051)
  t454 = extract<39:32>(v2051)
  t455 = extract<31:24>(v2051)
  t456 = extract<23:16>(v2051)
  t457 = extract<15:8>(v2051)
  t458 = extract<63:56>(v2053)
  t459 = extract<55:48>(v2053)
  t460 = extract<47:40>(v2053)
  t461 = extract<39:32>(v2053)
  t462 = extract<31:24>(v2053)
  t463 = extract<23:16>(v2053)
  t464 = extract<15:8>(v2053)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2057)
  t473 = extract<55:48>(v2057)
  t474 = extract<47:40>(v2057)
  t475 = extract<39:32>(v2057)
  t476 = extract<31:24>(v2057)
  t477 = extract<23:16>(v2057)
  t478 = extract<15:8>(v2057)
  t479 = extract<63:56>(v2403)
  t480 = extract<55:48>(v2403)
  t481 = extract<47:40>(v2403)
  t482 = extract<39:32>(v2403)
  t483 = extract<31:24>(v2403)
  t484 = extract<23:16>(v2403)
  t485 = extract<15:8>(v2403)
  t486 = extract<63:56>(v2059)
  t487 = extract<55:48>(v2059)
  t488 = extract<47:40>(v2059)
  t489 = extract<39:32>(v2059)
  t490 = extract<31:24>(v2059)
  t491 = extract<23:16>(v2059)
  t492 = extract<15:8>(v2059)
  t493 = extract<63:56>(v2049)
  t494 = extract<55:48>(v2049)
  t495 = extract<47:40>(v2049)
  t496 = extract<39:32>(v2049)
  t497 = extract<31:24>(v2049)
  t498 = extract<23:16>(v2049)
  t499 = extract<15:8>(v2049)
  t500 = extract<63:56>(v3025)
  t501 = extract<55:48>(v3025)
  t502 = extract<47:40>(v3025)
  t503 = extract<39:32>(v3025)
  t504 = extract<31:24>(v3025)
  t505 = extract<23:16>(v3025)
  t506 = extract<15:8>(v3025)
  t507 = extract<31:0>(v3071)
  t508 = (v3180 >> 0x13)
  t509 = extract<31:0>(v3191)
  t510 = (v3193 >> 0x13)
  t511 = (v3196 - v3183)
  t512 = (v3213 - v3220)
  t513 = (v3290 - v3297)
  t514 = extract<31:0>(v3307)
  t515 = (v3358 - v3375)
  t516 = (((v3305 == 1) ? 0x1 : 0x0) & ((v3235 == 1) ? 0x1 : 0x0))
  t517 = zext<?>(v3394)
  t518 = (v3395 & extract<31:0>(v3392))
  t519 = (v3413 >> 0x1a)
  t520 = (v3424 >> 0x1a)
  t521 = extract<31:0>(v3406)
  t522 = extract<31:0>(v3446)
  t523 = extract<31:0>(v3456)
  t524 = (((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0))
  t525 = zext<?>(v3471)
  t526 = (v3472 & extract<31:0>(v3237))
  t527 = (v3494 - extract<31:0>(v3483))
  t528 = (v3497 * v3475)
  t529 = (extract<31:0>(v3515) - extract<31:0>(v3487))
  t530 = (v3522 * v3475)
  t531 = (v3531 + extract<31:0>(v3487))
  t532 = (v3204 * v3398)
  t533 = extract<31:0>(v3506)
  t534 = (v3550 >> 0x12)
  t535 = (v3561 >> 0x12)
  t536 = (v3564 - v3553)
  t537 = (v3572 * v3398)
  t538 = (v3581 + v3553)
  t539 = extract<63:56>(v3071)
  t540 = extract<55:48>(v3071)
  t541 = extract<47:40>(v3071)
  t542 = extract<39:32>(v3071)
  t543 = extract<31:24>(v3071)
  t544 = extract<23:16>(v3071)
  t545 = extract<15:8>(v3071)
  t546 = (v3595 >> 0x19)
  t547 = (extract<31:0>(v3191) >> 0x19)
  t548 = (extract<7:0>((zext<16>(((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0))) * zext<16>((extract<7:0>(v3617) - extract<7:0>(v3609))))) + extract<7:0>(v3609))
  t549 = zext<?>(v3648)
  t550 = (v3649 & v3586)
  t551 = (v3508 + extract<31:0>(v3506))
  t552 = extract<31:0>((v3537 + v3661))
  t553 = (v3660 & v3536)
  t554 = (v3672 + v3672)
  t555 = (v3669 - v3680)
  t556 = (extract<7:0>((zext<16>(((((v3390 == 1) ? 0x1 : 0x0) & ((v3305 == 1) ? 0x1 : 0x0)) & ((v3235 == 1) ? 0x1 : 0x0))) * zext<16>((extract<7:0>(v3427) - extract<7:0>(v3416))))) + extract<7:0>(v3416))
  t557 = zext<?>(v3700)
  t558 = (v3701 & 0x3f)
  t559 = (v3536 & 0x7ffff)
  t560 = (v3669 & 0x7ffff)
  t561 = (v3652 & 0x7f)
  t562 = (v3691 & 0x7ffff)
  t563 = (v3724 - v3742)
  t564 = (v3545 + v3183)
  t565 = (v3724 - v3716)
  t566 = (extract<31:0>(v3783) - extract<31:0>(v3758))
  t567 = (v3691 & 0x3fe00)
  t568 = (v3804 >> 0x9)
  t569 = (v3742 >> 0x12)
  t570 = extract<31:0>((v3821 + (v3792 * 0x2)))
  t571 = (v3828 << 0x9)
  t572 = (v3833 | v3812)
  t573 = (v3841 & v3828)
  t574 = (v3691 << 0x9)
  t575 = (v3812 << 0x12)
  t576 = (0x3fe00 & v3861)
  t577 = (v3877 | v3869)
  t578 = (v3861 & v3691)
  t579 = (v3893 + v3893)
  t580 = extract<31:0>((v3886 + v3692))
  t581 = (v3691 - v3901)
  t582 = (v3841 >> 0x1)
  t583 = (v3913 + v3885)
  t584 = (v3885 & 0x7fe00)
  t585 = (v3910 & 0x7ffff)
  t586 = (v3930 & 0x7ffff)
  t587 = (v3949 - v3959)
  t588 = (v3949 - v3941)
  t589 = (extract<31:0>(v3991) - extract<31:0>(v3975))
  t590 = (v3999 >> 0xc)
  t591 = (v3959 >> 0x12)
  t592 = (v4020 & v4010)
  t593 = (v3959 >> 0xd)
  t594 = (v3999 << 0x6)
  t595 = extract<31:0>((v4039 + v3931))
  t596 = (v4056 + v4048)
  t597 = (v4048 | v4038)
  t598 = (v4068 & v3930)
  t599 = (v4076 + v4076)
  t600 = (v4059 - v4084)
  t601 = (v4059 & 0x7ffff)
  t602 = (v4095 & 0x7ffff)
  t603 = (v4104 - v4114)
  t604 = (v4104 - v3959)
  t605 = (extract<31:0>(v4146) - extract<31:0>(v4130))
  t606 = (v4095 & 0x1ff)
  t607 = (v4114 >> 0x12)
  t608 = extract<31:0>((v4176 + (v4155 * 0x2)))
  t609 = (v4183 & 0x1ff)
  t610 = (v4154 >> 0xb)
  t611 = (v4196 & 0x3)
  t612 = (v4167 << 0x2)
  t613 = (v4095 & 0xfe00)
  t614 = extract<31:0>((v4213 + (v4223 * 0x4)))
  t615 = (v4095 >> 0x10)
  t616 = (v4233 & 0x3)
  t617 = (v4186 << 0x2)
  t618 = (v4230 - v4212)
  t619 = ((v4249 + v4241) + zext<?>(v4259))
  t620 = (v4154 & 0x1f00)
  t621 = extract<31:0>((v4266 + (v4275 * 0x8)))
  t622 = extract<63:56>(v4283)
  t623 = extract<55:48>(v4283)
  t624 = extract<47:40>(v4283)
  t625 = extract<39:32>(v4283)
  t626 = extract<31:24>((v4266 + (v4275 * 0x8)))
  t627 = extract<23:16>((v4266 + (v4275 * 0x8)))
  t628 = extract<15:8>((v4266 + (v4275 * 0x8)))
  t629 = (v4282 << 0x12)
  t630 = (v4298 | v4230)
  t631 = extract<63:56>(v4307)
  t632 = extract<55:48>(v4307)
  t633 = extract<47:40>(v4307)
  t634 = extract<39:32>(v4307)
  t635 = extract<31:24>(v4306)
  t636 = extract<23:16>(v4306)
  t637 = extract<15:8>(v4306)
  t638 = (v4282 >> 0x1)
  t639 = (v4306 + v4204)
  t640 = extract<31:24>(v4335)
  t641 = extract<23:16>(v4335)
  t642 = extract<15:8>(v4335)
  t643 = extract<7:0>(v4335)
  t644 = (v4335 & 0x7ffff)
  t645 = (v4351 - v4204)
  t646 = extract<63:56>(v4328)
  t647 = extract<55:48>(v4328)
  t648 = extract<47:40>(v4328)
  t649 = extract<39:32>(v4328)
  t650 = extract<31:24>(v4327)
  t651 = extract<23:16>(v4327)
  t652 = extract<15:8>((extract<15:0>(v4327) + zext<?>(v4361)))
  t653 = (extract<31:0>(v4367) << 0x13)
  t654 = (v4386 | v4351)
  t655 = extract<63:56>(v4395)
  t656 = extract<55:48>(v4395)
  t657 = extract<47:40>(v4395)
  t658 = extract<39:32>(v4395)
  t659 = extract<31:24>(v4394)
  t660 = extract<23:16>(v4394)
  t661 = extract<15:8>(v4394)
  t662 = extract<63:56>(v4531)
  t663 = extract<55:48>(v4531)
  t664 = extract<47:40>(v4531)
  t665 = extract<39:32>(v4531)
  t666 = extract<31:24>(v4531)
  t667 = extract<23:16>(v4531)
  t668 = extract<15:8>(v4531)
  t669 = extract<63:56>(v4587)
  t670 = extract<55:48>(v4587)
  t671 = extract<47:40>(v4587)
  t672 = extract<39:32>(v4587)
  t673 = extract<31:24>(v4587)
  t674 = extract<23:16>(v4587)
  t675 = extract<15:8>(v4587)
  t676 = (v4754 - v4761)
  t677 = (extract<31:0>(v4773) & extract<31:0>(v4701))
  t678 = extract<63:56>(v4776)
  t679 = extract<55:48>(v4776)
  t680 = extract<47:40>(v4776)
  t681 = extract<39:32>(v4776)
  t682 = extract<31:24>(v4775)
  t683 = extract<23:16>(v4775)
  t684 = extract<15:8>(v4775)
  t685 = extract<63:56>(v5121)
  t686 = extract<55:48>(v5121)
  t687 = extract<47:40>(v5121)
  t688 = extract<39:32>(v5121)
  t689 = extract<31:24>(v5121)
  t690 = extract<23:16>(v5121)
  t691 = extract<15:8>(v5121)
  t692 = extract<63:56>(v5221)
  t693 = extract<55:48>(v5221)
  t694 = extract<47:40>(v5221)
  t695 = extract<39:32>(v5221)
  t696 = extract<31:24>(v5221)
  t697 = extract<23:16>(v5221)
  t698 = extract<15:8>(v5221)
  t699 = extract<63:56>(v5474)
  t700 = extract<55:48>(v5474)
  t701 = extract<47:40>(v5474)
  t702 = extract<39:32>(v5474)
  t703 = extract<31:24>(v5474)
  t704 = extract<23:16>(v5474)
  t705 = extract<15:8>(v5474)
  t706 = extract<63:56>(v5489)
  t707 = extract<55:48>(v5489)
  t708 = extract<47:40>(v5489)
  t709 = extract<39:32>(v5489)
  t710 = extract<31:24>(v5489)
  t711 = extract<23:16>(v5489)
  t712 = extract<15:8>(v5489)
  t713 = extract<63:56>(v5512)
  t714 = extract<55:48>(v5512)
  t715 = extract<47:40>(v5512)
  t716 = extract<39:32>(v5512)
  t717 = extract<31:24>(v5512)
  t718 = extract<23:16>(v5512)
  t719 = extract<15:8>(v5512)
  t720 = extract<63:56>(v5633)
  t721 = extract<55:48>(v5633)
  t722 = extract<47:40>(v5633)
  t723 = extract<39:32>(v5633)
  t724 = extract<31:24>(v5633)
  t725 = extract<23:16>(v5633)
  t726 = extract<15:8>(v5633)
  t727 = extract<63:56>(v5676)
  t728 = extract<55:48>(v5676)
  t729 = extract<47:40>(v5676)
  t730 = extract<39:32>(v5676)
  t731 = extract<31:24>(v5676)
  t732 = extract<23:16>(v5676)
  t733 = extract<15:8>(v5676)
  t734 = extract<63:56>(v5689)
  t735 = extract<55:48>(v5689)
  t736 = extract<47:40>(v5689)
  t737 = extract<39:32>(v5689)
  t738 = extract<31:24>(v5689)
  t739 = extract<23:16>(v5689)
  t740 = extract<15:8>(v5689)
  t741 = extract<63:56>(v5715)
  t742 = extract<55:48>(v5715)
  t743 = extract<47:40>(v5715)
  t744 = extract<39:32>(v5715)
  t745 = extract<31:24>(v5715)
  t746 = extract<23:16>(v5715)
  t747 = extract<15:8>(v5715)
  t748 = extract<63:56>(v5728)
  t749 = extract<55:48>(v5728)
  t750 = extract<47:40>(v5728)
  t751 = extract<39:32>(v5728)
  t752 = extract<31:24>(v5728)
  t753 = extract<23:16>(v5728)
  t754 = extract<15:8>(v5728)
  t755 = extract<7:0>(v4394)
  t756 = (v4204 + v4306)
  t757 = (v4282 & 0x1)
  t758 = extract<31:0>((v5935 + (v5942 * 0x2)))
  t759 = (v5883 & 0x7ffff)
  t760 = extract<31:0>(v6010)
  t761 = (v6018 << 0x13)
  t762 = (v6027 | v5971)
  t763 = extract<31:24>(v6035)
  t764 = extract<23:16>(v6035)
  t765 = extract<15:8>(v6035)
  t766 = extract<7:0>(v6035)
  t767 = (extract<31:0>(v7040) & 0x1)
  t768 = extract<63:56>(v7043)
  t769 = extract<55:48>(v7043)
  t770 = extract<47:40>(v7043)
  t771 = extract<39:32>(v7043)
  t772 = extract<31:24>(v7042)
  t773 = extract<23:16>(v7042)
  t774 = extract<15:8>(v7042)
  t775 = extract<63:56>(v7341)
  t776 = extract<55:48>(v7341)
  t777 = extract<47:40>(v7341)
  t778 = extract<39:32>(v7341)
  t779 = extract<31:24>(v7341)
  t780 = extract<23:16>(v7341)
  t781 = extract<15:8>(v7341)
  t782 = extract<63:56>(v7442)
  t783 = extract<55:48>(v7442)
  t784 = extract<47:40>(v7442)
  t785 = extract<39:32>(v7442)
  t786 = extract<31:24>(v7442)
  t787 = extract<23:16>(v7442)
  t788 = extract<15:8>(v7442)
  t789 = extract<63:56>(v7607)
  t790 = extract<55:48>(v7607)
  t791 = extract<47:40>(v7607)
  t792 = extract<39:32>(v7607)
  t793 = extract<63:56>(v7962)
  t794 = extract<55:48>(v7962)
  t795 = extract<47:40>(v7962)
  t796 = extract<39:32>(v7962)
  t797 = extract<31:24>(v7962)
  t798 = extract<23:16>(v7962)
  t799 = extract<15:8>(v7962)
  t800 = extract<63:56>(v7679)
  t801 = extract<55:48>(v7679)
  t802 = extract<47:40>(v7679)
  t803 = extract<39:32>(v7679)
  t804 = extract<31:24>(v7679)
  t805 = extract<23:16>(v7679)
  t806 = extract<15:8>(v7679)
  t807 = extract<63:56>(v8199)
  t808 = extract<55:48>(v8199)
  t809 = extract<47:40>(v8199)
  t810 = extract<39:32>(v8199)
  t811 = extract<31:24>(v8199)
  t812 = extract<23:16>(v8199)
  t813 = extract<15:8>(v8199)
  t814 = extract<63:56>(v8234)
  t815 = extract<55:48>(v8234)
  t816 = extract<47:40>(v8234)
  t817 = extract<39:32>(v8234)
  t818 = extract<31:24>(v8234)
  t819 = extract<23:16>(v8234)
  t820 = extract<15:8>(v8234)
  t821 = extract<63:56>(v8293)
  t822 = extract<55:48>(v8293)
  t823 = extract<47:40>(v8293)
  t824 = extract<39:32>(v8293)
  t825 = extract<31:24>(v8293)
  t826 = extract<23:16>(v8293)
  t827 = extract<15:8>(v8293)
  t828 = extract<63:56>(v8611)
  t829 = extract<55:48>(v8611)
  t830 = extract<47:40>(v8611)
  t831 = extract<39:32>(v8611)
  t832 = extract<31:24>(v8611)
  t833 = extract<23:16>(v8611)
  t834 = extract<15:8>(v8611)
  t835 = extract<63:56>(v8668)
  t836 = extract<55:48>(v8668)
  t837 = extract<47:40>(v8668)
  t838 = extract<39:32>(v8668)
  t839 = extract<31:24>(v8668)
  t840 = extract<23:16>(v8668)
  t841 = extract<15:8>(v8668)
  t842 = extract<63:56>(v8701)
  t843 = extract<55:48>(v8701)
  t844 = extract<47:40>(v8701)
  t845 = extract<39:32>(v8701)
  t846 = extract<31:24>(v8701)
  t847 = extract<23:16>(v8701)
  t848 = extract<15:8>(v8701)
  t849 = extract<63:56>(v8909)
  t850 = extract<55:48>(v8909)
  t851 = extract<47:40>(v8909)
  t852 = extract<39:32>(v8909)
  t853 = extract<31:24>(v8909)
  t854 = extract<23:16>(v8909)
  t855 = extract<15:8>(v8909)
  t856 = extract<63:56>(v8583)
  t857 = extract<55:48>(v8583)
  t858 = extract<47:40>(v8583)
  t859 = extract<39:32>(v8583)
  t860 = extract<31:24>(v8583)
  t861 = extract<23:16>(v8583)
  t862 = extract<15:8>(v8583)
  t863 = extract<63:56>(v9090)
  t864 = extract<55:48>(v9090)
  t865 = extract<47:40>(v9090)
  t866 = extract<39:32>(v9090)
  t867 = extract<31:24>(v9090)
  t868 = extract<23:16>(v9090)
  t869 = extract<15:8>(v9090)
  t870 = extract<63:56>(v9439)
  t871 = extract<55:48>(v9439)
  t872 = extract<47:40>(v9439)
  t873 = extract<39:32>(v9439)
  t874 = extract<31:24>(v9439)
  t875 = extract<23:16>(v9439)
  t876 = extract<15:8>(v9439)
  t877 = extract<63:56>(v9447)
  t878 = extract<55:48>(v9447)
  t879 = extract<47:40>(v9447)
  t880 = extract<39:32>(v9447)
  t881 = extract<31:24>(v9447)
  t882 = extract<23:16>(v9447)
  t883 = extract<15:8>(v9447)
  t884 = extract<63:56>(v9479)
  t885 = extract<55:48>(v9479)
  t886 = extract<47:40>(v9479)
  t887 = extract<39:32>(v9479)
  t888 = extract<31:24>(v9479)
  t889 = extract<23:16>(v9479)
  t890 = extract<15:8>(v9479)
  t891 = extract<63:56>(v9477)
  t892 = extract<55:48>(v9477)
  t893 = extract<47:40>(v9477)
  t894 = extract<39:32>(v9477)
  t895 = extract<31:24>(v9477)
  t896 = extract<23:16>(v9477)
  t897 = extract<15:8>(v9477)
  t898 = extract<63:56>(v9433)
  t899 = extract<55:48>(v9433)
  t900 = extract<47:40>(v9433)
  t901 = extract<39:32>(v9433)
  t902 = extract<31:24>(v9433)
  t903 = extract<23:16>(v9433)
  t904 = extract<15:8>(v9433)
  t905 = extract<7:0>(v9659)
  t906 = (0x2 * extract<7:0>(v9659))
  t907 = (0x3 * extract<7:0>(v9659))
  t908 = (0x4 * extract<7:0>(v9659))
  t909 = (0x5 * extract<7:0>(v9659))
  t910 = (0x6 * extract<7:0>(v9659))
  t911 = (0x7 * extract<7:0>(v9659))
  t912 = (0x8 * extract<7:0>(v9659))
  t913 = (0x9 * extract<7:0>(v9659))
  t914 = (0xa * extract<7:0>(v9659))
  t915 = (0xb * extract<7:0>(v9659))
  t916 = (0xc * extract<7:0>(v9659))
  t917 = (0xd * extract<7:0>(v9659))
  t918 = (0xe * extract<7:0>(v9659))
  t919 = (0xf * extract<7:0>(v9659))
  t920 = (0x10 * extract<7:0>(v9659))
  t921 = (0x11 * extract<7:0>(v9659))
  t922 = (0x12 * extract<7:0>(v9659))
  t923 = (0x13 * extract<7:0>(v9659))
  t924 = (0x14 * extract<7:0>(v9659))
  t925 = (0x15 * extract<7:0>(v9659))
  t926 = (0x16 * extract<7:0>(v9659))
  t927 = (0x17 * extract<7:0>(v9659))
  t928 = (0x18 * extract<7:0>(v9659))
  t929 = (0x19 * extract<7:0>(v9659))
  t930 = (0x1a * extract<7:0>(v9659))
  t931 = (0x1b * extract<7:0>(v9659))
  t932 = (0x1c * extract<7:0>(v9659))
  t933 = (0x1d * extract<7:0>(v9659))
  t934 = (0x1e * extract<7:0>(v9659))
  t935 = (0x1f * extract<7:0>(v9659))
  t936 = (0x20 * extract<7:0>(v9659))
  t937 = (0x21 * extract<7:0>(v9659))
  t938 = (0x22 * extract<7:0>(v9659))
  t939 = (0x23 * extract<7:0>(v9659))
  t940 = (0x24 * extract<7:0>(v9659))
  t941 = (0x25 * extract<7:0>(v9659))
  t942 = (0x26 * extract<7:0>(v9659))
  t943 = (0x27 * extract<7:0>(v9659))
  t944 = (0x28 * extract<7:0>(v9659))
  t945 = (0x29 * extract<7:0>(v9659))
  t946 = (0x2a * extract<7:0>(v9659))
  t947 = (0x2b * extract<7:0>(v9659))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140170488: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f37894: mov rbp, rsp
    rbp = v2809;

    // 0x140f3789e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140f378a6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f378ae: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x140f378b6: mov r13, r12
    r13 = v2673;

    // 0x140f378cb: add rdx, rax
    rdx = v2831;

    // 0x140f378ce: mov rdi, rdx
    rdi = v2856;

    // 0x140f378d5: mov rcx, rax
    rcx = v2831;

    // 0x140f378e6: mov r12, r9
    r12 = v2835;

    // 0x140f37937: add rax, r9
    rax = v2963;

    // 0x140f3794e: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140f37959: imul rcx, rdx
    rcx = v3017;

    // 0x140f37971: imul r15, rax
    r15 = t1;

    // 0x140f37975: mov eax, r15d
    rax = t2;

    // 0x140f37982: mov rdi, rax
    rdi = v3076;

    // 0x140f37985: xor rdi, rsi
    rdi = t3;

    // 0x140f37988: imul rdi, rsi
    rdi = t4;

    // 0x140f3798c: mov rcx, rdi
    rcx = v3089;

    // 0x140f3798f: shr rcx, 0x3c
    rcx = t5;

    // 0x140f37993: mov rdx, rdi
    rdx = v3089;

    // 0x140f37996: shr rdx, 0x20
    rdx = t6;

    // 0x140f3799a: shr rdx, cl
    rdx = t7;

    // 0x140f379a7: mov r9, rax
    r9 = v3076;

    // 0x140f379aa: xor r9, r8
    r9 = t8;

    // 0x140f379ad: imul r9, r8
    r9 = t9;

    // 0x140f379b1: mov rcx, r9
    rcx = v3129;

    // 0x140f379b4: shr rcx, 0x3c
    rcx = t10;

    // 0x140f379b8: mov r10, r9
    r10 = v3129;

    // 0x140f379bb: shr r10, 0x20
    r10 = t11;

    // 0x140f379bf: shr r10, cl
    r10 = t12;

    // 0x140f379c2: xor rdx, rdi
    rdx = t13;

    // 0x140f379c5: imul rdx, rsi
    rdx = t14;

    // 0x140f379c9: xor r10, r9
    r10 = t15;

    // 0x140f379cc: imul r10, r8
    r10 = t16;

    // 0x140f379d0: mov edi, r15d
    rdi = t17;

    // 0x140f379d3: shr edi, 0x13
    rdi = t18;

    // 0x140f379d6: mov r8, qword ptr [r13 + 0x100]
    r8 = v2055;

    // 0x140f379dd: mov esi, r8d
    rsi = t19;

    // 0x140f379e0: shr esi, 0x13
    rsi = t20;

    // 0x140f379e3: sub esi, edi
    rsi = t21;

    // 0x140f379e5: xor r10, rdx
    r10 = t22;

    // 0x140f379f7: sete bl
    rbx = t23;

    // 0x140f37a04: mov r10, rax
    r10 = v3076;

    // 0x140f37a07: xor r10, r9
    r10 = t24;

    // 0x140f37a0a: imul r10, r9
    r10 = t25;

    // 0x140f37a0e: mov rcx, r10
    rcx = v3250;

    // 0x140f37a11: shr rcx, 0x3c
    rcx = t26;

    // 0x140f37a15: mov r11, r10
    r11 = v3250;

    // 0x140f37a18: shr r11, 0x20
    r11 = t27;

    // 0x140f37a1c: shr r11, cl
    r11 = t28;

    // 0x140f37a1f: xor r11, r10
    r11 = t29;

    // 0x140f37a22: imul r11, r9
    r11 = t30;

    // 0x140f37a26: xor r11, rdx
    r11 = t31;

    // 0x140f37a36: sete r10b
    r10 = t32;

    // 0x140f37a44: xor rax, r9
    rax = t33;

    // 0x140f37a47: imul rax, r9
    rax = t34;

    // 0x140f37a4b: mov rcx, rax
    rcx = v3318;

    // 0x140f37a4e: shr rcx, 0x3c
    rcx = t35;

    // 0x140f37a52: mov r14, rax
    r14 = v3318;

    // 0x140f37a55: shr r14, 0x20
    r14 = t36;

    // 0x140f37a59: shr r14, cl
    r14 = t37;

    // 0x140f37a5c: xor r14, rax
    r14 = t38;

    // 0x140f37a5f: imul r14, r9
    r14 = t39;

    // 0x140f37a63: xor r14, rdx
    r14 = t40;

    // 0x140f37a66: mov eax, r10d
    rax = t41;

    // 0x140f37a69: and al, bl
    rax = t42;

    // 0x140f37a7b: sete r11b
    r11 = t43;

    // 0x140f37a7f: movzx r9d, al
    r9 = t44;

    // 0x140f37a83: and r9d, r11d
    r9 = t45;

    // 0x140f37a86: and r11b, r10b
    r11 = t46;

    // 0x140f37a89: mov r10d, r15d
    r10 = t47;

    // 0x140f37a8c: shr r10d, 0x1a
    r10 = t48;

    // 0x140f37a90: mov ecx, r8d
    rcx = t49;

    // 0x140f37a93: shr ecx, 0x1a
    rcx = t50;

    // 0x140f37a96: sub cl, r10b
    rcx = t51;

    // 0x140f37a99: mov edx, r11d
    rdx = t52;

    // 0x140f37a9c: and dl, bl
    rdx = t53;

    // 0x140f37a9e: mov eax, edx
    rax = t54;

    // 0x140f37aa0: mul cl
    rax = t55;

    // 0x140f37aa2: mov ecx, eax
    rcx = t56;

    // 0x140f37aa4: add cl, r10b
    rcx = t57;

    // 0x140f37aa7: movzx eax, r11b
    rax = t58;

    // 0x140f37aab: and eax, ebx
    rax = t59;

    // 0x140f37aad: mov r11, r15
    r11 = v3071;

    // 0x140f37ab0: mov rbx, r15
    rbx = v3071;

    // 0x140f37ab3: shr rbx, 7
    rbx = t60;

    // 0x140f37ab7: mov r10d, r8d
    r10 = t61;

    // 0x140f37aba: sub r10d, r11d
    r10 = t62;

    // 0x140f37abd: mov r14, r15
    r14 = v3071;

    // 0x140f37ac0: imul r10d, eax
    r10 = t63;

    // 0x140f37ac4: mov r11, r8
    r11 = v3191;

    // 0x140f37ac7: shr r11, 7
    r11 = t64;

    // 0x140f37acb: sub r11d, ebx
    r11 = t65;

    // 0x140f37ace: imul r11d, eax
    r11 = t66;

    // 0x140f37ad2: add r11d, ebx
    r11 = t67;

    // 0x140f37ad5: imul esi, r9d
    rsi = t68;

    // 0x140f37ad9: mov eax, r14d
    rax = t69;

    // 0x140f37adc: shr eax, 0x12
    rax = t70;

    // 0x140f37adf: mov ebx, r8d
    rbx = t71;

    // 0x140f37ae2: shr ebx, 0x12
    rbx = t72;

    // 0x140f37ae5: sub ebx, eax
    rbx = t73;

    // 0x140f37ae7: imul ebx, r9d
    rbx = t74;

    // 0x140f37aeb: add ebx, eax
    rbx = t75;

    // 0x140f37aed: mov r9d, r14d
    r9 = t76;

    // 0x140f37af4: shr r9d, 0x19
    r9 = t77;

    // 0x140f37af8: shr r8d, 0x19
    r8 = t78;

    // 0x140f37afc: sub r8b, r9b
    r8 = t79;

    // 0x140f37aff: mov eax, edx
    rax = t80;

    // 0x140f37b01: mul r8b
    rax = t81;

    // 0x140f37b04: add al, r9b
    rax = t82;

    // 0x140f37b07: movzx eax, al
    rax = t83;

    // 0x140f37b0a: and eax, ebx
    rax = t84;

    // 0x140f37b0c: add r10d, r14d
    r10 = t85;

    // 0x140f37b0f: lea edx, [r11 + r10]
    rdx = t86;

    // 0x140f37b13: and r10d, r11d
    r10 = t87;

    // 0x140f37b16: add r10d, r10d
    r10 = t88;

    // 0x140f37b19: mov ebx, edx
    rbx = t86;

    // 0x140f37b1b: sub edx, r10d
    rdx = t89;

    // 0x140f37b1e: movzx ecx, cl
    rcx = t90;

    // 0x140f37b21: and ecx, 0x3f
    rcx = t91;

    // 0x140f37b24: mov r8d, r11d
    r8 = t67;

    // 0x140f37b2d: and r8d, r10d
    r8 = t92;

    // 0x140f37b30: and ebx, r10d
    rbx = t93;

    // 0x140f37b33: and eax, 0x7f
    rax = t94;

    // 0x140f37b36: mov r9d, edx
    r9 = t89;

    // 0x140f37b39: and r9d, r10d
    r9 = t95;

    // 0x140f37b3f: adc ax, 0
    rax = t96;

    // 0x140f37b43: add esi, edi
    rsi = t97;

    // 0x140f37b48: adc si, cx
    rsi = t98;

    // 0x140f37b4b: sub esi, eax
    rsi = t99;

    // 0x140f37b52: mov ebx, edx
    rbx = t89;

    // 0x140f37b54: and ebx, edi
    rbx = t100;

    // 0x140f37b56: shr ebx, 9
    rbx = t101;

    // 0x140f37b59: shr r9d, 0x12
    r9 = t102;

    // 0x140f37b5d: lea r8d, [r9 + rsi*2]
    r8 = t103;

    // 0x140f37b61: mov ecx, r8d
    rcx = t103;

    // 0x140f37b64: shl ecx, 9
    rcx = t104;

    // 0x140f37b67: or ecx, ebx
    rcx = t105;

    // 0x140f37b69: mov eax, ecx
    rax = t105;

    // 0x140f37b6b: and ecx, r8d
    rcx = t106;

    // 0x140f37b6e: mov r8d, edx
    r8 = t89;

    // 0x140f37b71: shl r8d, 9
    r8 = t107;

    // 0x140f37b75: shl ebx, 0x12
    rbx = t108;

    // 0x140f37b78: and edi, r8d
    rdi = t109;

    // 0x140f37b7b: or edi, ebx
    rdi = t110;

    // 0x140f37b7d: and r8d, edx
    r8 = t111;

    // 0x140f37b80: add r8d, r8d
    r8 = t112;

    // 0x140f37b83: lea ebx, [rdi + rdx]
    rbx = t113;

    // 0x140f37b86: sub edx, r8d
    rdx = t114;

    // 0x140f37b89: shr eax, 1
    rax = t115;

    // 0x140f37b8b: add edx, edi
    rdx = t116;

    // 0x140f37b8d: mov r8d, edi
    r8 = t110;

    // 0x140f37b90: and r8d, 0x7fe00
    r8 = t117;

    // 0x140f37b97: and ebx, r10d
    rbx = t118;

    // 0x140f37b9a: mov edi, edx
    rdi = t116;

    // 0x140f37b9c: and edi, r10d
    rdi = t119;

    // 0x140f37ba1: adc cx, 0
    rcx = t120;

    // 0x140f37ba8: adc ax, si
    rax = t121;

    // 0x140f37bab: sub eax, ecx
    rax = t122;

    // 0x140f37bad: mov ecx, eax
    rcx = t122;

    // 0x140f37baf: shr ecx, 0xc
    rcx = t123;

    // 0x140f37bb2: mov esi, edi
    rsi = t119;

    // 0x140f37bb4: shr esi, 0x12
    rsi = t124;

    // 0x140f37bb7: and esi, ecx
    rsi = t125;

    // 0x140f37bb9: mov r8d, edi
    r8 = t119;

    // 0x140f37bbc: shr r8d, 0xd
    r8 = t126;

    // 0x140f37bc0: mov ebx, eax
    rbx = t122;

    // 0x140f37bc2: shl ebx, 6
    rbx = t127;

    // 0x140f37bc5: lea ecx, [r8 + rdx]
    rcx = t128;

    // 0x140f37bc9: add ecx, ebx
    rcx = t129;

    // 0x140f37bcb: or ebx, r8d
    rbx = t130;

    // 0x140f37bce: and ebx, edx
    rbx = t131;

    // 0x140f37bd0: add ebx, ebx
    rbx = t132;

    // 0x140f37bd2: mov r8d, ecx
    r8 = t129;

    // 0x140f37bd5: sub ecx, ebx
    rcx = t133;

    // 0x140f37bd7: and r8d, r10d
    r8 = t134;

    // 0x140f37bda: mov edx, ecx
    rdx = t133;

    // 0x140f37bdc: and edx, r10d
    rdx = t135;

    // 0x140f37be2: adc si, 0
    rsi = t136;

    // 0x140f37be9: adc ax, 0
    rax = t137;

    // 0x140f37bed: sub eax, esi
    rax = t138;

    // 0x140f37bf4: mov esi, ecx
    rsi = t133;

    // 0x140f37bf6: and esi, edi
    rsi = t139;

    // 0x140f37bf8: shr edx, 0x12
    rdx = t140;

    // 0x140f37bfb: lea edx, [rdx + rax*2]
    rdx = t141;

    // 0x140f37bfe: and edx, edi
    rdx = t142;

    // 0x140f37c00: mov r11d, eax
    r11 = t138;

    // 0x140f37c03: shr r11d, 0xb
    r11 = t143;

    // 0x140f37c07: and r11d, 3
    r11 = t144;

    // 0x140f37c0b: shl esi, 2
    rsi = t145;

    // 0x140f37c0e: mov edi, ecx
    rdi = t133;

    // 0x140f37c10: and edi, 0xfe00
    rdi = t146;

    // 0x140f37c16: lea edi, [rsi + rdi*4]
    rdi = t147;

    // 0x140f37c19: shr ecx, 0x10
    rcx = t148;

    // 0x140f37c1c: and ecx, 3
    rcx = t149;

    // 0x140f37c1f: shl edx, 2
    rdx = t150;

    // 0x140f37c24: adc edx, ecx
    rdx = t151;

    // 0x140f37c26: and eax, 0x1f00
    rax = t152;

    // 0x140f37c2b: lea edx, [rdx + rax*8]
    rdx = t153;

    // 0x140f37c32: mov eax, edx
    rax = t153;

    // 0x140f37c34: shl eax, 0x12
    rax = t154;

    // 0x140f37c37: or eax, edi
    rax = t155;

    // 0x140f37c40: mov ecx, edx
    rcx = t153;

    // 0x140f37c42: shr ecx, 1
    rcx = t156;

    // 0x140f37c44: add eax, r11d
    rax = t157;

    // 0x140f37c4d: and eax, r10d
    rax = t158;

    // 0x140f37c53: adc cx, 0
    rcx = t159;

    // 0x140f37c5e: shl ecx, 0x13
    rcx = t160;

    // 0x140f37c61: or ecx, eax
    rcx = t161;

    // 0x140f37c74: mov rcx, r12
    rcx = v2892;

    // 0x140f37ca0: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x140f37cb1: mov rdx, rcx
    rdx = v4470;

    // 0x140f37cb4: mov rsi, rcx
    rsi = v4470;

    // 0x140f37cb7: xor rdx, rax
    rdx = t162;

    // 0x140f37cba: imul rdx, rax
    rdx = t163;

    // 0x140f37cbe: mov rcx, rdx
    rcx = v4485;

    // 0x140f37cc1: shr rcx, 0x3c
    rcx = t164;

    // 0x140f37cc5: mov rdi, rdx
    rdi = v4485;

    // 0x140f37cc8: shr rdi, 0x20
    rdi = t165;

    // 0x140f37ccc: shr rdi, cl
    rdi = t166;

    // 0x140f37ccf: xor rdi, rdx
    rdi = t167;

    // 0x140f37cd2: imul rdi, rax
    rdi = t168;

    // 0x140f37cd6: mov r8, rdi
    r8 = v4521;

    // 0x140f37ce3: mov rdx, rsi
    rdx = v4476;

    // 0x140f37ce6: mov rdi, rsi
    rdi = v4476;

    // 0x140f37ce9: xor rdx, rax
    rdx = t169;

    // 0x140f37cec: imul rdx, rax
    rdx = t170;

    // 0x140f37cf0: mov rcx, rdx
    rcx = v4540;

    // 0x140f37cf3: shr rcx, 0x3c
    rcx = t171;

    // 0x140f37cf7: mov rsi, rdx
    rsi = v4540;

    // 0x140f37cfa: shr rsi, 0x20
    rsi = t172;

    // 0x140f37cfe: shr rsi, cl
    rsi = t173;

    // 0x140f37d01: xor rsi, rdx
    rsi = t174;

    // 0x140f37d04: imul rsi, rax
    rsi = t175;

    // 0x140f37d08: xor rsi, r8
    rsi = t176;

    // 0x140f37d0b: mov r9, r8
    r9 = v4525;

    // 0x140f37d18: xor r8, rsi
    r8 = t177;

    // 0x140f37d25: mov rsi, rdi
    rsi = v4531;

    // 0x140f37d2c: xor rsi, rdx
    rsi = t178;

    // 0x140f37d2f: imul rsi, rdx
    rsi = t179;

    // 0x140f37d33: mov rcx, rsi
    rcx = v4620;

    // 0x140f37d36: shr rcx, 0x3c
    rcx = t180;

    // 0x140f37d3a: mov r10, rsi
    r10 = v4620;

    // 0x140f37d3d: shr r10, 0x20
    r10 = t181;

    // 0x140f37d41: shr r10, cl
    r10 = t182;

    // 0x140f37d44: xor r10, rsi
    r10 = t183;

    // 0x140f37d47: imul r10, rdx
    r10 = t184;

    // 0x140f37d4b: xor r10, r9
    r10 = t185;

    // 0x140f37d5c: xor rcx, r10
    rcx = t186;

    // 0x140f37d61: or rcx, r8
    rcx = t187;

    // 0x140f37d64: sete dl
    rdx = t188;

    // 0x140f37d71: mov r8, rdi
    r8 = v4531;

    // 0x140f37d74: xor r8, rsi
    r8 = t189;

    // 0x140f37d77: imul r8, rsi
    r8 = t190;

    // 0x140f37d7b: mov rcx, r8
    rcx = v4714;

    // 0x140f37d7e: shr rcx, 0x3c
    rcx = t191;

    // 0x140f37d82: mov r10, r8
    r10 = v4714;

    // 0x140f37d85: shr r10, 0x20
    r10 = t192;

    // 0x140f37d89: shr r10, cl
    r10 = t193;

    // 0x140f37d8c: xor r10, r8
    r10 = t194;

    // 0x140f37d8f: imul r10, rsi
    r10 = t195;

    // 0x140f37d93: xor r10, r9
    r10 = t196;

    // 0x140f37da8: sete cl
    rcx = t197;

    // 0x140f37dab: and ecx, edx
    rcx = t198;

    // 0x140f37db1: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x140f37dc2: mov rsi, rcx
    rsi = v4794;

    // 0x140f37dc5: mov r9, rcx
    r9 = v4794;

    // 0x140f37dcf: mov rcx, rsi
    rcx = v4809;

    // 0x140f37dd6: mov r8, rsi
    r8 = v4809;

    // 0x140f37de7: mov rsi, r9
    rsi = v4800;

    // 0x140f37df1: mov rcx, rsi
    rcx = v4858;

    // 0x140f37df8: mov rdx, rsi
    rdx = v4858;

    // 0x140f37e16: mov r10, r9
    r10 = v4800;

    // 0x140f37e27: mov rcx, r10
    rcx = v4927;

    // 0x140f37e2e: mov r14, r10
    r14 = v4927;

    // 0x140f37e4c: mov rdx, r13
    rdx = v2837;

    // 0x140f37e8b: mov r14, r9
    r14 = v4800;

    // 0x140f37e95: mov rcx, r14
    rcx = v5054;

    // 0x140f37ea0: mov r12, r14
    r12 = v5054;

    // 0x140f37ec1: mov rdx, qword ptr [rdx + 0xf8]
    rdx = v2053;

    // 0x140f37ed2: mov r10, rdx
    r10 = v5121;

    // 0x140f37ed5: xor r10, r14
    r10 = t199;

    // 0x140f37ed8: imul r10, r14
    r10 = t200;

    // 0x140f37edc: mov rcx, r10
    rcx = v5134;

    // 0x140f37edf: shr rcx, 0x3c
    rcx = t201;

    // 0x140f37ee3: mov r8, r10
    r8 = v5134;

    // 0x140f37ee6: shr r8, 0x20
    r8 = t202;

    // 0x140f37eea: shr r8, cl
    r8 = t203;

    // 0x140f37eed: xor r8, r10
    r8 = t204;

    // 0x140f37efa: mov rax, rdx
    rax = v5121;

    // 0x140f37efd: xor rax, r12
    rax = t205;

    // 0x140f37f00: imul rax, r12
    rax = t206;

    // 0x140f37f04: mov rcx, rax
    rcx = v5181;

    // 0x140f37f07: shr rcx, 0x3c
    rcx = t207;

    // 0x140f37f0b: mov rsi, rax
    rsi = v5181;

    // 0x140f37f0e: shr rsi, 0x20
    rsi = t208;

    // 0x140f37f12: shr rsi, cl
    rsi = t209;

    // 0x140f37f15: imul r8, r14
    r8 = t210;

    // 0x140f37f19: xor rsi, rax
    rsi = t211;

    // 0x140f37f1c: imul rsi, r12
    rsi = t212;

    // 0x140f37f20: xor r8, rsi
    r8 = t213;

    // 0x140f37f2d: mov r14, rdx
    r14 = v5121;

    // 0x140f37f34: xor r14, r10
    r14 = t214;

    // 0x140f37f37: imul r14, r10
    r14 = t215;

    // 0x140f37f3b: mov rcx, r14
    rcx = v5254;

    // 0x140f37f3e: shr rcx, 0x3c
    rcx = t216;

    // 0x140f37f42: mov r12, r14
    r12 = v5254;

    // 0x140f37f45: shr r12, 0x20
    r12 = t217;

    // 0x140f37f49: shr r12, cl
    r12 = t218;

    // 0x140f37f56: xor rcx, r8
    rcx = t219;

    // 0x140f37f59: xor r12, r14
    r12 = t220;

    // 0x140f37f5c: imul r12, r10
    r12 = t221;

    // 0x140f37f67: xor r12, rsi
    r12 = t222;

    // 0x140f37f74: xor r8, r12
    r8 = t223;

    // 0x140f37f77: or r8, rcx
    r8 = t224;

    // 0x140f37f84: xor rdx, r10
    rdx = t225;

    // 0x140f37f87: imul rdx, r10
    rdx = t226;

    // 0x140f37f8b: mov rcx, rdx
    rcx = v5346;

    // 0x140f37f8e: shr rcx, 0x3c
    rcx = t227;

    // 0x140f37f92: mov r12, rdx
    r12 = v5346;

    // 0x140f37f95: shr r12, 0x20
    r12 = t228;

    // 0x140f37f99: shr r12, cl
    r12 = t229;

    // 0x140f37f9c: xor r12, rdx
    r12 = t230;

    // 0x140f37f9f: imul r12, r10
    r12 = t231;

    // 0x140f37fa3: xor r12, rsi
    r12 = t232;

    // 0x140f37fb0: xor rcx, r12
    rcx = t233;

    // 0x140f37fb6: or rcx, r8
    rcx = t234;

    // 0x140f37fb9: sete r10b
    r10 = t235;

    // 0x140f37fdf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4395;

    // 0x140f37fe6: imul rax, rbx
    rax = t236;

    // 0x140f37fea: mov rdx, qword ptr [rbp - 8]
    rdx = v3071;

    // 0x140f37fee: add rdx, rax
    rdx = t237;

    // 0x140f37ff1: imul rdx, qword ptr [rbp - 0x58]
    rdx = t238;

    // 0x140f37ffa: sub rax, rdx
    rax = t239;

    // 0x140f38004: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4976;

    // 0x140f38008: mov rdx, qword ptr [rsi + 0x120]
    rdx = v2057;

    // 0x140f3800f: add rdx, rax
    rdx = t240;

    // 0x140f38030: mov rcx, rax
    rcx = v5533;

    // 0x140f38033: or rcx, r10
    rcx = v5574;

    // 0x140f38036: or rcx, rdi
    rcx = v5576;

    // 0x140f38043: imul rax, rcx
    rax = v5590;

    // 0x140f38065: imul rax, rcx
    rax = v5617;

    // 0x140f38076: imul rdx, qword ptr [rsi + 0xe8]
    rdx = v2051;

    // 0x140f38094: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x140f3809e: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x140f380a9: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x140f380b7: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x140f380c5: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x140f380d3: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x140f380e1: mov rax, qword ptr [rsi + 0x1a0]
    rax = v2742;

    // 0x140f380f9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3050;

    // 0x140f3810a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2892;

    // 0x140f38114: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2963;

    // 0x140f38128: mov r8, qword ptr [rbp - 0x10]
    r8 = v2948;

    // 0x140f3812c: imul rdx, r8
    rdx = v5783;

    // 0x140f38130: mov r15, qword ptr [rbp - 0x48]
    r15 = v2831;

    // 0x140f38154: mov rbx, rdi
    rbx = v5762;

    // 0x140f38157: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2988;

    // 0x140f3816f: imul rcx, r8
    rcx = v5847;

    // 0x140f38176: add r11d, eax
    r11 = t144;

    // 0x140f38179: add r11d, dword ptr [rbp - 0xc8]
    r11 = t241;

    // 0x140f38180: mov ecx, dword ptr [rbp - 0x8c]
    rcx = t157;

    // 0x140f3818c: mov ecx, r11d
    rcx = t241;

    // 0x140f3818f: sub r11d, edx
    r11 = t241;

    // 0x140f3819a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4283;

    // 0x140f3819e: and edi, 1
    rdi = t242;

    // 0x140f381a1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4367;

    // 0x140f381a8: lea edi, [rdi + r8*2]
    rdi = t243;

    // 0x140f381b5: and ecx, eax
    rcx = t244;

    // 0x140f381b7: and r11d, eax
    r11 = t245;

    // 0x140f381c7: adc r13w, r8w
    r13 = t246;

    // 0x140f381cb: sub r13d, edi
    r13 = t247;

    // 0x140f381ce: shl r13d, 0x13
    r13 = t248;

    // 0x140f381d2: or r13d, r11d
    r13 = t249;

    // 0x140f38218: mov r14, rax
    r14 = v6089;

    // 0x140f3821b: mov r12, rax
    r12 = v6089;

    // 0x140f3821e: xor r14, r11
    r14 = v6093;

    // 0x140f38225: mov rcx, r14
    rcx = v6106;

    // 0x140f3822c: mov r8, r14
    r8 = v6106;

    // 0x140f38233: shr r8, cl
    r8 = v6121;

    // 0x140f38240: xor rax, rdi
    rax = v6135;

    // 0x140f38247: mov rcx, rax
    rcx = v6144;

    // 0x140f3824e: mov rsi, rax
    rsi = v6144;

    // 0x140f38280: mov r8, r12
    r8 = v6097;

    // 0x140f38283: xor r8, rdi
    r8 = v6211;

    // 0x140f3828a: mov rcx, r8
    rcx = v6222;

    // 0x140f38291: mov r11, r8
    r11 = v6222;

    // 0x140f382c6: mov rdi, r12
    rdi = v6097;

    // 0x140f382cd: xor rdi, rax
    rdi = v6294;

    // 0x140f382d4: mov rcx, rdi
    rcx = v6316;

    // 0x140f382db: mov r11, rdi
    r11 = v6316;

    // 0x140f38315: mov rcx, rax
    rcx = v6386;

    // 0x140f3832c: mov r9, rcx
    r9 = v6393;

    // 0x140f38333: add r10, rdx
    r10 = v6052;

    // 0x140f38336: sub rax, rdx
    rax = v6404;

    // 0x140f38346: mov r13, qword ptr [rbp - 0x10]
    r13 = v2948;

    // 0x140f3834a: imul rcx, r13
    rcx = v6447;

    // 0x140f3835e: mov rdi, rax
    rdi = v6479;

    // 0x140f3837b: mov r14, rbx
    r14 = v5833;

    // 0x140f383a2: imul rdx, r13
    rdx = v6519;

    // 0x140f383a9: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4457;

    // 0x140f383c2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4531;

    // 0x140f383c6: xor rdx, rax
    rdx = t250;

    // 0x140f383c9: imul rdx, rax
    rdx = t251;

    // 0x140f383cd: mov rcx, rdx
    rcx = v6585;

    // 0x140f383d0: shr rcx, 0x3c
    rcx = t252;

    // 0x140f383d4: mov rdi, rdx
    rdi = v6585;

    // 0x140f383d7: shr rdi, 0x20
    rdi = t253;

    // 0x140f383db: shr rdi, cl
    rdi = t254;

    // 0x140f383de: xor rdi, rdx
    rdi = t255;

    // 0x140f383e1: imul rdi, rax
    rdi = t256;

    // 0x140f383e5: xor rdi, qword ptr [rbp - 0x70]
    rdi = t257;

    // 0x140f383f3: add rdx, rdi
    rdx = t258;

    // 0x140f38400: mov rdi, r12
    rdi = v6097;

    // 0x140f38403: xor rdi, rax
    rdi = v6642;

    // 0x140f3840a: mov rcx, rdi
    rcx = v6653;

    // 0x140f38411: mov r8, rdi
    r8 = v6653;

    // 0x140f38425: imul rdx, qword ptr [rbp - 0x58]
    rdx = t259;

    // 0x140f3842a: sub r8, rdx
    r8 = t260;

    // 0x140f38437: add r15, r8
    r15 = t261;

    // 0x140f38448: mov r8, qword ptr [rbp - 0x98]
    r8 = v5689;

    // 0x140f3844f: mov rdi, r8
    rdi = v6728;

    // 0x140f38452: xor rdi, rsi
    rdi = t262;

    // 0x140f38455: imul rdi, rsi
    rdi = t263;

    // 0x140f38459: mov rcx, rdi
    rcx = v6739;

    // 0x140f3845c: shr rcx, 0x3c
    rcx = t264;

    // 0x140f38460: mov rax, rdi
    rax = v6739;

    // 0x140f38463: shr rax, 0x20
    rax = t265;

    // 0x140f38467: shr rax, cl
    rax = t266;

    // 0x140f3846a: add r15, rdx
    r15 = v6700;

    // 0x140f3846d: xor rax, rdi
    rax = t267;

    // 0x140f38470: imul rax, rsi
    rax = t268;

    // 0x140f3847e: mov rsi, r8
    rsi = v6728;

    // 0x140f38481: mov r9, r8
    r9 = v6728;

    // 0x140f38484: xor rsi, rdx
    rsi = t269;

    // 0x140f38487: imul rsi, rdx
    rsi = t270;

    // 0x140f3848b: mov rcx, rsi
    rcx = v6800;

    // 0x140f3848e: shr rcx, 0x3c
    rcx = t271;

    // 0x140f38492: mov rdi, rsi
    rdi = v6800;

    // 0x140f38495: shr rdi, 0x20
    rdi = t272;

    // 0x140f38499: shr rdi, cl
    rdi = t273;

    // 0x140f3849c: xor rdi, rsi
    rdi = t274;

    // 0x140f3849f: imul rdi, rdx
    rdi = t275;

    // 0x140f384a3: xor rdi, rax
    rdi = t276;

    // 0x140f384b0: xor rdx, rdi
    rdx = t277;

    // 0x140f384bd: xor r8, rdi
    r8 = t278;

    // 0x140f384c0: imul r8, rdi
    r8 = t279;

    // 0x140f384c4: mov rcx, r8
    rcx = v6865;

    // 0x140f384c7: shr rcx, 0x3c
    rcx = t280;

    // 0x140f384cb: mov rsi, r8
    rsi = v6865;

    // 0x140f384ce: shr rsi, 0x20
    rsi = t281;

    // 0x140f384d2: shr rsi, cl
    rsi = t282;

    // 0x140f384d5: xor rsi, r8
    rsi = t283;

    // 0x140f384d8: imul rsi, rdi
    rsi = t284;

    // 0x140f384dc: xor rsi, rax
    rsi = t285;

    // 0x140f384e9: mov r8, r9
    r8 = v6791;

    // 0x140f384ec: mov r11, r9
    r11 = v6791;

    // 0x140f384ef: xor r8, rdi
    r8 = t286;

    // 0x140f384f2: imul r8, rdi
    r8 = t287;

    // 0x140f384f6: mov rcx, r8
    rcx = v6925;

    // 0x140f384f9: shr rcx, 0x3c
    rcx = t288;

    // 0x140f384fd: mov r9, r8
    r9 = v6925;

    // 0x140f38500: shr r9, 0x20
    r9 = t289;

    // 0x140f38504: shr r9, cl
    r9 = t290;

    // 0x140f38511: xor rcx, rsi
    rcx = t291;

    // 0x140f38514: or rcx, rdx
    rcx = t292;

    // 0x140f38517: xor r9, r8
    r9 = t293;

    // 0x140f3851a: imul r9, rdi
    r9 = t294;

    // 0x140f3851e: xor r9, rax
    r9 = t295;

    // 0x140f3852b: xor rsi, r9
    rsi = t296;

    // 0x140f38542: sub rdx, r15
    rdx = t297;

    // 0x140f38545: imul rdx, rdi
    rdx = v7019;

    // 0x140f38549: or rsi, rcx
    rsi = t298;

    // 0x140f38551: sete cl
    rcx = t299;

    // 0x140f38554: and ecx, r13d
    rcx = t300;

    // 0x140f38557: mov r10, rcx
    r10 = v7043;

    // 0x140f38568: mov rdi, r11
    rdi = v6916;

    // 0x140f3856b: xor rdi, rsi
    rdi = t301;

    // 0x140f3856e: imul rdi, rsi
    rdi = t302;

    // 0x140f38572: mov rcx, rdi
    rcx = v7074;

    // 0x140f38575: shr rcx, 0x3c
    rcx = t303;

    // 0x140f38579: mov r8, rdi
    r8 = v7074;

    // 0x140f3857c: shr r8, 0x20
    r8 = t304;

    // 0x140f38580: shr r8, cl
    r8 = t305;

    // 0x140f38583: xor r8, rdi
    r8 = t306;

    // 0x140f38586: imul r8, rsi
    r8 = t307;

    // 0x140f3858a: xor r8, rax
    r8 = t308;

    // 0x140f3858d: sub r8, r15
    r8 = t309;

    // 0x140f38590: sub r8, rdx
    r8 = t310;

    // 0x140f3859d: add r9, r8
    r9 = t311;

    // 0x140f385a0: imul r9, r10
    r9 = t312;

    // 0x140f385a4: mov rax, qword ptr [rbp - 0xb8]
    rax = v5663;

    // 0x140f385ab: add rax, r15
    rax = t313;

    // 0x140f385ae: lea rdi, [rdx + r9]
    rdi = t314;

    // 0x140f385b2: add rax, rdi
    rax = t315;

    // 0x140f385b5: mov rcx, rbx
    rcx = v6557;

    // 0x140f385bb: mov r11, r14
    r11 = v6507;

    // 0x140f385c2: add rdi, r15
    rdi = t316;

    // 0x140f385cf: sub rsi, rdi
    rsi = t317;

    // 0x140f385da: add rax, rsi
    rax = v7163;

    // 0x140f385dd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4980;

    // 0x140f385f0: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5547;

    // 0x140f38604: mov rbx, rcx
    rbx = v7263;

    // 0x140f38607: add rdi, rsi
    rdi = v7184;

    // 0x140f38614: mov r10, qword ptr [rbp - 0x50]
    r10 = v5121;

    // 0x140f38618: xor r10, r8
    r10 = t318;

    // 0x140f3861b: imul r10, r8
    r10 = t319;

    // 0x140f3861f: mov rcx, r10
    rcx = v7291;

    // 0x140f38622: shr rcx, 0x3c
    rcx = t320;

    // 0x140f38626: mov r14, r10
    r14 = v7291;

    // 0x140f38629: shr r14, 0x20
    r14 = t321;

    // 0x140f3862d: shr r14, cl
    r14 = t322;

    // 0x140f3863a: sub rcx, rdi
    rcx = t323;

    // 0x140f3863d: xor r14, r10
    r14 = t324;

    // 0x140f38640: imul r14, r8
    r14 = t325;

    // 0x140f38644: xor r14, qword ptr [rbp - 0xf0]
    r14 = t326;

    // 0x140f3864f: mov rdi, r14
    rdi = v7341;

    // 0x140f38652: sub rdi, r15
    rdi = t327;

    // 0x140f38655: sub rdi, rdx
    rdi = t328;

    // 0x140f38658: sub rdi, r9
    rdi = t329;

    // 0x140f3865b: sub rdi, rsi
    rdi = v7377;

    // 0x140f38662: mov r9, rbx
    r9 = v7270;

    // 0x140f38669: add rax, rcx
    rax = v7217;

    // 0x140f3866c: sub rdi, rcx
    rdi = v7385;

    // 0x140f38679: add rcx, rdi
    rcx = t330;

    // 0x140f3867c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5438;

    // 0x140f38684: add rcx, rax
    rcx = v7410;

    // 0x140f38695: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t331;

    // 0x140f3869d: add rcx, qword ptr [rbp - 8]
    rcx = t332;

    // 0x140f386bb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4531;

    // 0x140f386bf: xor rdx, rbx
    rdx = t333;

    // 0x140f386c2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5489;

    // 0x140f386c9: add rdx, r8
    rdx = t334;

    // 0x140f386d6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3025;

    // 0x140f386dd: imul rax, rsi
    rax = t335;

    // 0x140f386e1: add rsi, r8
    rsi = t336;

    // 0x140f386e4: add rax, r8
    rax = t337;

    // 0x140f386e7: mov r13, qword ptr [rbp - 0x30]
    r13 = v6393;

    // 0x140f386eb: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5512;

    // 0x140f386f6: add rcx, r8
    rcx = v7467;

    // 0x140f386f9: sub rdx, r8
    rdx = v7505;

    // 0x140f386fc: sub rsi, r8
    rsi = v7521;

    // 0x140f386ff: sub rax, r8
    rax = v7529;

    // 0x140f38702: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7553;

    // 0x140f38707: add rcx, rdx
    rcx = t338;

    // 0x140f3870a: sub rsi, rdx
    rsi = t339;

    // 0x140f3870d: sub rax, rdx
    rax = t340;

    // 0x140f38710: mov r8, qword ptr [rbp - 0x38]
    r8 = v7043;

    // 0x140f38714: or r8, r12
    r8 = v7605;

    // 0x140f3871b: mov rdx, rsi
    rdx = v7589;

    // 0x140f3871e: imul rdx, r8
    rdx = t341;

    // 0x140f38722: add rcx, rdx
    rcx = t342;

    // 0x140f38725: sub rax, rdx
    rax = t343;

    // 0x140f38728: sub rsi, rdx
    rsi = t344;

    // 0x140f3872f: add rcx, rax
    rcx = v7631;

    // 0x140f38732: sub rsi, rax
    rsi = v7647;

    // 0x140f38739: add rsi, rcx
    rsi = v7659;

    // 0x140f38741: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2833;

    // 0x140f38745: mov rdx, rdi
    rdx = v7689;

    // 0x140f3874b: mov rax, rdi
    rax = v7689;

    // 0x140f3874e: mov r12, rdi
    r12 = v7689;

    // 0x140f3875f: mov rcx, r8
    rcx = v7718;

    // 0x140f3876d: mov rdi, r9
    rdi = v7731;

    // 0x140f3877b: add rdi, r15
    rdi = v7744;

    // 0x140f3877e: mov r10, rdi
    r10 = v7748;

    // 0x140f38781: add rdi, rcx
    rdi = v7724;

    // 0x140f38791: add r14, r14
    r14 = v7768;

    // 0x140f3879e: add rcx, rdi
    rcx = v7783;

    // 0x140f387a1: mov r11, rcx
    r11 = v7785;

    // 0x140f387a4: sub rcx, r14
    rcx = v7785;

    // 0x140f387b9: mov rax, r12
    rax = v7702;

    // 0x140f387d2: mov rax, rbx
    rax = v7494;

    // 0x140f387d5: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5676;

    // 0x140f387dc: sub rax, rbx
    rax = t345;

    // 0x140f38803: mov rdx, r8
    rdx = v7895;

    // 0x140f3881a: mov r9, qword ptr [rbp - 0x80]
    r9 = v4976;

    // 0x140f3881e: mov r10, qword ptr [rbp - 0x10]
    r10 = v7442;

    // 0x140f38859: sub rcx, rbx
    rcx = t346;

    // 0x140f3885c: sub rcx, rax
    rcx = v8077;

    // 0x140f3885f: add rcx, rdx
    rcx = t347;

    // 0x140f38862: mov r11, qword ptr [rbp - 0x28]
    r11 = v6999;

    // 0x140f38866: imul rcx, r11
    rcx = v8093;

    // 0x140f3886a: add rcx, rax
    rcx = v8103;

    // 0x140f38877: imul rax, rbx
    rax = t348;

    // 0x140f3887b: lea rdx, [rcx + rbx]
    rdx = t349;

    // 0x140f3887f: sub rax, rcx
    rax = t350;

    // 0x140f38882: neg rcx
    rcx = t351;

    // 0x140f38885: mov rsi, rcx
    rsi = v8131;

    // 0x140f38888: mov r15, qword ptr [rbp - 8]
    r15 = v7607;

    // 0x140f3888c: imul rsi, r15
    rsi = t352;

    // 0x140f38890: add rdx, rsi
    rdx = t353;

    // 0x140f38893: sub rax, rsi
    rax = t354;

    // 0x140f38896: sub rcx, rsi
    rcx = t355;

    // 0x140f38899: mov r10, qword ptr [rbp - 0x20]
    r10 = v7270;

    // 0x140f388a1: add rdx, rax
    rdx = v8147;

    // 0x140f388a4: sub rcx, rax
    rcx = v8163;

    // 0x140f388a7: mov r14, qword ptr [rbp - 0x18]
    r14 = v5438;

    // 0x140f388af: add rcx, rdx
    rcx = v8177;

    // 0x140f388c0: imul rax, qword ptr [rbp - 0x108]
    rax = v8218;

    // 0x140f388d5: imul rcx, qword ptr [rbp - 0x98]
    rcx = v5689;

    // 0x140f388e4: mov rdi, r9
    rdi = v7960;

    // 0x140f388f1: mov r9, qword ptr [rbp - 0x68]
    r9 = v6097;

    // 0x140f388f5: mov rsi, r9
    rsi = v8253;

    // 0x140f388f8: xor rsi, rax
    rsi = v8251;

    // 0x140f388ff: mov rcx, rsi
    rcx = v8264;

    // 0x140f38906: mov rdx, rsi
    rdx = v8264;

    // 0x140f38910: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5633;

    // 0x140f38928: xor r9, rdi
    r9 = v8306;

    // 0x140f3892f: mov rcx, r9
    rcx = v8315;

    // 0x140f38936: mov r8, r9
    r8 = v8315;

    // 0x140f3896d: add rax, rcx
    rax = v8375;

    // 0x140f3897a: lea r13, [rcx + rdx]
    r13 = v8396;

    // 0x140f3897e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4776;

    // 0x140f38982: imul r13, rsi
    r13 = t356;

    // 0x140f38986: sub rax, r13
    rax = t357;

    // 0x140f38993: add r12, rax
    r12 = t358;

    // 0x140f389a0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2892;

    // 0x140f389aa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x140f389ae: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5715;

    // 0x140f389b5: sub rdx, rcx
    rdx = t359;

    // 0x140f389b8: sub rdx, rax
    rdx = t360;

    // 0x140f389bb: mov rdi, rdx
    rdi = v8447;

    // 0x140f389c8: add rdx, rdi
    rdx = t361;

    // 0x140f389d6: or rbx, qword ptr [rbp - 0x140]
    rbx = v2918;

    // 0x140f389dd: or rbx, r14
    rbx = v8193;

    // 0x140f389e0: or rbx, r15
    rbx = v8141;

    // 0x140f389e3: or rbx, r10
    rbx = v8494;

    // 0x140f389e6: imul rbx, rdx
    rbx = t362;

    // 0x140f389fa: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6393;

    // 0x140f38a02: mov rax, qword ptr [rbp - 0x50]
    rax = v5121;

    // 0x140f38a06: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5728;

    // 0x140f38a0d: sub rax, rcx
    rax = t363;

    // 0x140f38a1e: imul r15, rsi
    r15 = t364;

    // 0x140f38a2c: add rsi, r15
    rsi = t365;

    // 0x140f38a37: add rbx, r8
    rbx = t366;

    // 0x140f38a3a: sub r8, rcx
    r8 = t367;

    // 0x140f38a3d: sub r8, rax
    r8 = v8591;

    // 0x140f38a40: imul r8, r11
    r8 = v8599;

    // 0x140f38a44: lea rdx, [rax + rcx]
    rdx = v8538;

    // 0x140f38a4c: add rax, r8
    rax = v8607;

    // 0x140f38a4f: neg rax
    rax = t368;

    // 0x140f38a52: mov r10, rax
    r10 = v8632;

    // 0x140f38a55: mov rdx, rax
    rdx = v8632;

    // 0x140f38a58: mov r9, qword ptr [rbp - 0x38]
    r9 = v7043;

    // 0x140f38a5c: imul r10, r9
    r10 = t369;

    // 0x140f38a60: sub r15, rsi
    r15 = v8554;

    // 0x140f38a6d: add rax, r15
    rax = t370;

    // 0x140f38a70: imul rax, r11
    rax = v8660;

    // 0x140f38a78: sub r15, rax
    r15 = t371;

    // 0x140f38a85: add rax, r15
    rax = t372;

    // 0x140f38a88: imul rax, r9
    rax = t373;

    // 0x140f38a90: or r9, r11
    r9 = t374;

    // 0x140f38a93: mov rsi, r12
    rsi = v8532;

    // 0x140f38a96: lea r14, [r12 + r13]
    r14 = v8402;

    // 0x140f38aa4: sub r12, r14
    r12 = t375;

    // 0x140f38aa7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2833;

    // 0x140f38aab: add r14, rcx
    r14 = v8725;

    // 0x140f38aae: add r13, rcx
    r13 = v8402;

    // 0x140f38ab1: mov rax, qword ptr [rbp - 0x130]
    rax = v4800;

    // 0x140f38abb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7227;

    // 0x140f38ac2: imul rcx, rdi
    rcx = v8757;

    // 0x140f38ad7: sub rax, r14
    rax = t376;

    // 0x140f38ada: imul r9, r12
    r9 = t377;

    // 0x140f38ade: sub rax, r9
    rax = t378;

    // 0x140f38aeb: add rax, rcx
    rax = t379;

    // 0x140f38aee: add r13, rsi
    r13 = v8747;

    // 0x140f38af1: sub r12, r9
    r12 = t380;

    // 0x140f38af4: add r13, r9
    r13 = t381;

    // 0x140f38af7: mov rcx, rax
    rcx = v8807;

    // 0x140f38afa: mov r14, qword ptr [rbp - 0x70]
    r14 = v7182;

    // 0x140f38b02: sub r12, rcx
    r12 = v8823;

    // 0x140f38b05: sub rax, rcx
    rax = v8807;

    // 0x140f38b08: add r13, rcx
    r13 = v8831;

    // 0x140f38b0b: mov r11, qword ptr [rbp - 0x20]
    r11 = v7270;

    // 0x140f38b13: sub rax, r12
    rax = v8855;

    // 0x140f38b16: add r13, r12
    r13 = v8863;

    // 0x140f38b23: add rcx, r13
    rcx = t382;

    // 0x140f38b26: mov r9, qword ptr [rbp - 0x18]
    r9 = v5438;

    // 0x140f38b2e: add rcx, rax
    rcx = v8895;

    // 0x140f38b31: mov r12, qword ptr [rbp - 0x80]
    r12 = v4976;

    // 0x140f38b3d: mov rax, qword ptr [rbp - 0x128]
    rax = v5648;

    // 0x140f38b54: mov rax, qword ptr [rbp - 0xb0]
    rax = v5728;

    // 0x140f38b5b: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5741;

    // 0x140f38b62: sub rax, rcx
    rax = t383;

    // 0x140f38b65: imul rax, rdi
    rax = v8958;

    // 0x140f38b69: add rax, rcx
    rax = t384;

    // 0x140f38b6c: mov rcx, rax
    rcx = v8970;

    // 0x140f38b79: imul rax, rcx
    rax = t385;

    // 0x140f38b7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8611;

    // 0x140f38b81: sub rax, rcx
    rax = t386;

    // 0x140f38b84: add rcx, r8
    rcx = t387;

    // 0x140f38b87: sub rax, r8
    rax = t388;

    // 0x140f38b8a: add rcx, r10
    rcx = t389;

    // 0x140f38b8d: sub rax, r10
    rax = t390;

    // 0x140f38b90: sub rdx, r10
    rdx = t391;

    // 0x140f38b93: mov rsi, rax
    rsi = v9020;

    // 0x140f38b9a: add rcx, rsi
    rcx = v9012;

    // 0x140f38b9d: sub rdx, rsi
    rdx = v9028;

    // 0x140f38ba0: sub rax, rsi
    rax = v9020;

    // 0x140f38ba7: add rcx, rdx
    rcx = v9042;

    // 0x140f38baa: sub rax, rdx
    rax = v9058;

    // 0x140f38bb1: add rax, rcx
    rax = v9070;

    // 0x140f38bc6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5663;

    // 0x140f38be1: sub rsi, rax
    rsi = v9111;

    // 0x140f38bf1: add rsi, qword ptr [rbp - 0x78]
    rsi = t392;

    // 0x140f38bf9: sub rsi, rdi
    rsi = v9153;

    // 0x140f38c06: add r8, rsi
    r8 = t393;

    // 0x140f38c09: add rdi, rax
    rdi = v9121;

    // 0x140f38c16: add rax, rdi
    rax = v9191;

    // 0x140f38c1d: add rax, r8
    rax = v9193;

    // 0x140f38c5e: imul rcx, qword ptr [rbp - 0x58]
    rcx = t394;

    // 0x140f38c63: mov r8, qword ptr [rbp - 0x48]
    r8 = v8701;

    // 0x140f38c67: sub r15, r8
    r15 = t395;

    // 0x140f38c74: lea rsi, [r15 + rax]
    rsi = t396;

    // 0x140f38c7c: sub r15, rsi
    r15 = v9269;

    // 0x140f38c89: add rdi, r15
    rdi = t397;

    // 0x140f38c90: sub r15, rdi
    r15 = v9285;

    // 0x140f38c93: add r15, rax
    r15 = t398;

    // 0x140f38c9a: add rcx, qword ptr [rbp - 0xc0]
    rcx = t399;

    // 0x140f38ca1: add rcx, qword ptr [rbp - 8]
    rcx = v9327;

    // 0x140f38ca5: add rcx, qword ptr [rbp - 0x50]
    rcx = t400;

    // 0x140f38ca9: add rcx, r8
    rcx = t401;

    // 0x140f38cac: add rcx, rsi
    rcx = v9351;

    // 0x140f38caf: add rcx, rdi
    rcx = v9359;

    // 0x140f38cb2: add rcx, r15
    rcx = v9367;

    // 0x140f38cbf: add rax, rcx
    rax = t402;

    // 0x140f38cc2: add rax, qword ptr [rbp - 0x10]
    rax = t403;

    // 0x140f38ccd: pop rbp
    rbp = v2057;

    // 0x140498bf2: mov rsp, r12
    rsp = v8917;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7679;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8199;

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
    rsi = v8234;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8293;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8909;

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
    r10 = v8930;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8583;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9090;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v9483;

    // 0x14001603c: mov rax, rcx
    rax = v9427;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v9427;

    // 0x140016056: imul r10, r9
    r10 = t404;

    // 0x14001605a: mov rbx, r10
    rbx = v9571;

    // 0x14001605d: shr rbx, 0x20
    rbx = t405;

    // 0x140016061: mov rcx, r10
    rcx = v9571;

    // 0x140016064: shr rcx, 0x3c
    rcx = t406;

    // 0x140016068: shr rbx, cl
    rbx = t407;

    // 0x14001606b: xor rbx, r10
    rbx = t408;

    // 0x14001606e: imul rbx, r9
    rbx = t409;

    // 0x140016072: xor rbx, rax
    rbx = t410;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t411;

    // 0x140016099: xor rdi, rax
    rdi = t412;

    // 0x14001609c: xor rdi, rcx
    rdi = t413;

    // 0x14001609f: imul rbx, rdx
    rbx = t414;

    // 0x1400160aa: sub rax, rbx
    rax = t415;

    // 0x1400160ad: mov rcx, rdi
    rcx = v9646;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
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
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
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
    *(uint8_t*)0x7fff001fee97 = t430;
    *(uint8_t*)0x7fff001fee96 = t431;
    *(uint8_t*)0x7fff001fee95 = t432;
    *(uint8_t*)0x7fff001fee94 = t433;
    *(uint8_t*)0x7fff001fee93 = t434;
    *(uint8_t*)0x7fff001fee92 = t435;
    *(uint8_t*)0x7fff001fee91 = t436;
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
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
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
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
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
    *(uint8_t*)0x7fff001fef2f = t451;
    *(uint8_t*)0x7fff001fef2e = t452;
    *(uint8_t*)0x7fff001fef2d = t453;
    *(uint8_t*)0x7fff001fef2c = t454;
    *(uint8_t*)0x7fff001fef2b = t455;
    *(uint8_t*)0x7fff001fef2a = t456;
    *(uint8_t*)0x7fff001fef29 = t457;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t458;
    *(uint8_t*)0x7fff001fef3e = t459;
    *(uint8_t*)0x7fff001fef3d = t460;
    *(uint8_t*)0x7fff001fef3c = t461;
    *(uint8_t*)0x7fff001fef3b = t462;
    *(uint8_t*)0x7fff001fef3a = t463;
    *(uint8_t*)0x7fff001fef39 = t464;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t465;
    *(uint8_t*)0x7fff001fef46 = t466;
    *(uint8_t*)0x7fff001fef45 = t467;
    *(uint8_t*)0x7fff001fef44 = t468;
    *(uint8_t*)0x7fff001fef43 = t469;
    *(uint8_t*)0x7fff001fef42 = t470;
    *(uint8_t*)0x7fff001fef41 = t471;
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
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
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
    *(uint8_t*)0x7fff001fef97 = t479;
    *(uint8_t*)0x7fff001fef96 = t480;
    *(uint8_t*)0x7fff001fef95 = t481;
    *(uint8_t*)0x7fff001fef94 = t482;
    *(uint8_t*)0x7fff001fef93 = t483;
    *(uint8_t*)0x7fff001fef92 = t484;
    *(uint8_t*)0x7fff001fef91 = t485;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t486;
    *(uint8_t*)0x7fff001fef9e = t487;
    *(uint8_t*)0x7fff001fef9d = t488;
    *(uint8_t*)0x7fff001fef9c = t489;
    *(uint8_t*)0x7fff001fef9b = t490;
    *(uint8_t*)0x7fff001fef9a = t491;
    *(uint8_t*)0x7fff001fef99 = t492;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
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

    // 0x1404177a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140170499: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401704a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401704b9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1401704cb: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1401704e0: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140f37893: push rbp
    *(uint8_t*)0x7fff001fee37 = t472;
    *(uint8_t*)0x7fff001fee36 = t473;
    *(uint8_t*)0x7fff001fee35 = t474;
    *(uint8_t*)0x7fff001fee34 = t475;
    *(uint8_t*)0x7fff001fee33 = t476;
    *(uint8_t*)0x7fff001fee32 = t477;
    *(uint8_t*)0x7fff001fee31 = t478;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f378c7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x140f378d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2856;

    // 0x140f378d8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x140f378f8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x653e500b88d6f5e5;

    // 0x140f378fe: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2918;

    // 0x140f37911: cmp r9, rax
    *(bytes<0>*)<sym> = 0x653e500b88d6f5e6;

    // 0x140f37917: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2948;

    // 0x140f37925: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x140f3793a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2988;

    // 0x140f37952: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t500;
    *(uint8_t*)0x7fff001fecfe = t501;
    *(uint8_t*)0x7fff001fecfd = t502;
    *(uint8_t*)0x7fff001fecfc = t503;
    *(uint8_t*)0x7fff001fecfb = t504;
    *(uint8_t*)0x7fff001fecfa = t505;
    *(uint8_t*)0x7fff001fecf9 = t506;
    *(uint64_t*)0x7fff001fecf8 = v3025;

    // 0x140f37963: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3050;

    // 0x140f37975: mov eax, r15d
    *(bytes<0>*)<sym> = t507;

    // 0x140f379d0: mov edi, r15d
    *(bytes<0>*)<sym> = t507;

    // 0x140f379d3: shr edi, 0x13
    *(bytes<0>*)<sym> = t508;

    // 0x140f379dd: mov esi, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x140f379e0: shr esi, 0x13
    *(bytes<0>*)<sym> = t510;

    // 0x140f379e3: sub esi, edi
    *(bytes<0>*)<sym> = t511;

    // 0x140f379f4: cmp r10, rcx
    *(bytes<0>*)<sym> = t512;

    // 0x140f37a33: cmp r11, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x140f37a66: mov eax, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x140f37a78: cmp r14, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x140f37a7f: movzx r9d, al
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x140f37a83: and r9d, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x140f37a89: mov r10d, r15d
    *(bytes<0>*)<sym> = t507;

    // 0x140f37a8c: shr r10d, 0x1a
    *(bytes<0>*)<sym> = t519;

    // 0x140f37a90: mov ecx, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x140f37a93: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t520;

    // 0x140f37a99: mov edx, r11d
    *(bytes<0>*)<sym> = t521;

    // 0x140f37a9e: mov eax, edx
    *(bytes<0>*)<sym> = t522;

    // 0x140f37aa2: mov ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x140f37aa7: movzx eax, r11b
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x140f37aab: and eax, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x140f37ab7: mov r10d, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x140f37aba: sub r10d, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x140f37ac0: imul r10d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x140f37acb: sub r11d, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x140f37ace: imul r11d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x140f37ad2: add r11d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x140f37ad5: imul esi, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x140f37ad9: mov eax, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x140f37adc: shr eax, 0x12
    *(bytes<0>*)<sym> = t534;

    // 0x140f37adf: mov ebx, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x140f37ae2: shr ebx, 0x12
    *(bytes<0>*)<sym> = t535;

    // 0x140f37ae5: sub ebx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x140f37ae7: imul ebx, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x140f37aeb: add ebx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x140f37aed: mov r9d, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x140f37af0: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t539;
    *(uint8_t*)0x7fff001fee2e = t540;
    *(uint8_t*)0x7fff001fee2d = t541;
    *(uint8_t*)0x7fff001fee2c = t542;
    *(uint8_t*)0x7fff001fee2b = t543;
    *(uint8_t*)0x7fff001fee2a = t544;
    *(uint8_t*)0x7fff001fee29 = t545;
    *(uint64_t*)0x7fff001fee28 = v3071;

    // 0x140f37af4: shr r9d, 0x19
    *(bytes<0>*)<sym> = t546;

    // 0x140f37af8: shr r8d, 0x19
    *(bytes<0>*)<sym> = t547;

    // 0x140f37aff: mov eax, edx
    *(bytes<0>*)<sym> = t522;

    // 0x140f37b07: movzx eax, al
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x140f37b0a: and eax, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140f37b0c: add r10d, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x140f37b0f: lea edx, [r11 + r10]
    *(bytes<0>*)<sym> = t552;

    // 0x140f37b13: and r10d, r11d
    *(bytes<0>*)<sym> = t553;

    // 0x140f37b16: add r10d, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x140f37b1b: sub edx, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x140f37b1e: movzx ecx, cl
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x140f37b21: and ecx, 0x3f
    *(bytes<0>*)<sym> = t558;

    // 0x140f37b2d: and r8d, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x140f37b30: and ebx, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x140f37b33: and eax, 0x7f
    *(bytes<0>*)<sym> = t561;

    // 0x140f37b39: and r9d, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x140f37b3c: cmp ebx, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x140f37b43: add esi, edi
    *(bytes<0>*)<sym> = t564;

    // 0x140f37b45: cmp ebx, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x140f37b4b: sub esi, eax
    *(bytes<0>*)<sym> = t566;

    // 0x140f37b54: and ebx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x140f37b56: shr ebx, 9
    *(bytes<0>*)<sym> = t568;

    // 0x140f37b59: shr r9d, 0x12
    *(bytes<0>*)<sym> = t569;

    // 0x140f37b5d: lea r8d, [r9 + rsi*2]
    *(bytes<0>*)<sym> = t570;

    // 0x140f37b64: shl ecx, 9
    *(bytes<0>*)<sym> = t571;

    // 0x140f37b67: or ecx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x140f37b6b: and ecx, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x140f37b71: shl r8d, 9
    *(bytes<0>*)<sym> = t574;

    // 0x140f37b75: shl ebx, 0x12
    *(bytes<0>*)<sym> = t575;

    // 0x140f37b78: and edi, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x140f37b7b: or edi, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x140f37b7d: and r8d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x140f37b80: add r8d, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x140f37b83: lea ebx, [rdi + rdx]
    *(bytes<0>*)<sym> = t580;

    // 0x140f37b86: sub edx, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x140f37b89: shr eax, 1
    *(bytes<0>*)<sym> = t582;

    // 0x140f37b8b: add edx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140f37b90: and r8d, 0x7fe00
    *(bytes<0>*)<sym> = t584;

    // 0x140f37b97: and ebx, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x140f37b9c: and edi, r10d
    *(bytes<0>*)<sym> = t586;

    // 0x140f37b9f: cmp ebx, edi
    *(bytes<0>*)<sym> = t587;

    // 0x140f37ba5: cmp ebx, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x140f37bab: sub eax, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x140f37baf: shr ecx, 0xc
    *(bytes<0>*)<sym> = t590;

    // 0x140f37bb4: shr esi, 0x12
    *(bytes<0>*)<sym> = t591;

    // 0x140f37bb7: and esi, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x140f37bbc: shr r8d, 0xd
    *(bytes<0>*)<sym> = t593;

    // 0x140f37bc2: shl ebx, 6
    *(bytes<0>*)<sym> = t594;

    // 0x140f37bc5: lea ecx, [r8 + rdx]
    *(bytes<0>*)<sym> = t595;

    // 0x140f37bc9: add ecx, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x140f37bcb: or ebx, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x140f37bce: and ebx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x140f37bd0: add ebx, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x140f37bd5: sub ecx, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x140f37bd7: and r8d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x140f37bdc: and edx, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x140f37bdf: cmp r8d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x140f37be6: cmp r8d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x140f37bed: sub eax, esi
    *(bytes<0>*)<sym> = t605;

    // 0x140f37bf6: and esi, edi
    *(bytes<0>*)<sym> = t606;

    // 0x140f37bf8: shr edx, 0x12
    *(bytes<0>*)<sym> = t607;

    // 0x140f37bfb: lea edx, [rdx + rax*2]
    *(bytes<0>*)<sym> = t608;

    // 0x140f37bfe: and edx, edi
    *(bytes<0>*)<sym> = t609;

    // 0x140f37c03: shr r11d, 0xb
    *(bytes<0>*)<sym> = t610;

    // 0x140f37c07: and r11d, 3
    *(bytes<0>*)<sym> = t611;

    // 0x140f37c0b: shl esi, 2
    *(bytes<0>*)<sym> = t612;

    // 0x140f37c10: and edi, 0xfe00
    *(bytes<0>*)<sym> = t613;

    // 0x140f37c16: lea edi, [rsi + rdi*4]
    *(bytes<0>*)<sym> = t614;

    // 0x140f37c19: shr ecx, 0x10
    *(bytes<0>*)<sym> = t615;

    // 0x140f37c1c: and ecx, 3
    *(bytes<0>*)<sym> = t616;

    // 0x140f37c1f: shl edx, 2
    *(bytes<0>*)<sym> = t617;

    // 0x140f37c22: cmp edi, esi
    *(bytes<0>*)<sym> = t618;

    // 0x140f37c24: adc edx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x140f37c26: and eax, 0x1f00
    *(bytes<0>*)<sym> = t620;

    // 0x140f37c2b: lea edx, [rdx + rax*8]
    *(bytes<0>*)<sym> = t621;

    // 0x140f37c2e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t622;
    *(uint8_t*)0x7fff001fedce = t623;
    *(uint8_t*)0x7fff001fedcd = t624;
    *(uint8_t*)0x7fff001fedcc = t625;
    *(uint8_t*)0x7fff001fedcb = t626;
    *(uint8_t*)0x7fff001fedca = t627;
    *(uint8_t*)0x7fff001fedc9 = t628;
    *(uint64_t*)0x7fff001fedc8 = v4283;

    // 0x140f37c34: shl eax, 0x12
    *(bytes<0>*)<sym> = t629;

    // 0x140f37c37: or eax, edi
    *(bytes<0>*)<sym> = t630;

    // 0x140f37c39: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t631;
    *(uint8_t*)0x7fff001fed6e = t632;
    *(uint8_t*)0x7fff001fed6d = t633;
    *(uint8_t*)0x7fff001fed6c = t634;
    *(uint8_t*)0x7fff001fed6b = t635;
    *(uint8_t*)0x7fff001fed6a = t636;
    *(uint8_t*)0x7fff001fed69 = t637;
    *(uint64_t*)0x7fff001fed68 = v4307;

    // 0x140f37c42: shr ecx, 1
    *(bytes<0>*)<sym> = t638;

    // 0x140f37c44: add eax, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x140f37c47: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = t640;
    *(uint8_t*)0x7fff001feda6 = t641;
    *(uint8_t*)0x7fff001feda5 = t642;
    *(uint8_t*)0x7fff001feda4 = t643;
    *(uint32_t*)0x7fff001feda4 = v4335;

    // 0x140f37c4d: and eax, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x140f37c50: cmp eax, r11d
    *(bytes<0>*)<sym> = t645;

    // 0x140f37c57: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t646;
    *(uint8_t*)0x7fff001fed66 = t647;
    *(uint8_t*)0x7fff001fed65 = t648;
    *(uint8_t*)0x7fff001fed64 = t649;
    *(uint8_t*)0x7fff001fed63 = t650;
    *(uint8_t*)0x7fff001fed62 = t651;
    *(uint8_t*)0x7fff001fed61 = t652;
    *(uint64_t*)0x7fff001fed60 = v4367;

    // 0x140f37c5e: shl ecx, 0x13
    *(bytes<0>*)<sym> = t653;

    // 0x140f37c61: or ecx, eax
    *(bytes<0>*)<sym> = t654;

    // 0x140f37c63: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t655;
    *(uint8_t*)0x7fff001fed8e = t656;
    *(uint8_t*)0x7fff001fed8d = t657;
    *(uint8_t*)0x7fff001fed8c = t658;
    *(uint8_t*)0x7fff001fed8b = t659;
    *(uint8_t*)0x7fff001fed8a = t660;
    *(uint8_t*)0x7fff001fed89 = t661;
    *(uint64_t*)0x7fff001fed88 = v4395;

    // 0x140f37c77: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x8c;
    *(uint8_t*)0x7fff001fed96 = 0x86;
    *(uint8_t*)0x7fff001fed95 = 0x4e;
    *(uint8_t*)0x7fff001fed94 = 0x21;
    *(uint8_t*)0x7fff001fed93 = 0xa9;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xc2;
    *(uint64_t*)0x7fff001fed90 = v2892;

    // 0x140f37c7e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd01efbe44cb3bfd7;

    // 0x140f37c92: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd01efbe44cb3bfd8;

    // 0x140f37c99: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4457;

    // 0x140f37d28: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t662;
    *(uint8_t*)0x7fff001fedf6 = t663;
    *(uint8_t*)0x7fff001fedf5 = t664;
    *(uint8_t*)0x7fff001fedf4 = t665;
    *(uint8_t*)0x7fff001fedf3 = t666;
    *(uint8_t*)0x7fff001fedf2 = t667;
    *(uint8_t*)0x7fff001fedf1 = t668;
    *(uint64_t*)0x7fff001fedf0 = v4531;

    // 0x140f37d4e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t669;
    *(uint8_t*)0x7fff001fedc6 = t670;
    *(uint8_t*)0x7fff001fedc5 = t671;
    *(uint8_t*)0x7fff001fedc4 = t672;
    *(uint8_t*)0x7fff001fedc3 = t673;
    *(uint8_t*)0x7fff001fedc2 = t674;
    *(uint8_t*)0x7fff001fedc1 = t675;
    *(uint64_t*)0x7fff001fedc0 = v4587;

    // 0x140f37da0: cmp r10, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x140f37dab: and ecx, edx
    *(bytes<0>*)<sym> = t677;

    // 0x140f37dad: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t678;
    *(uint8_t*)0x7fff001fedde = t679;
    *(uint8_t*)0x7fff001feddd = t680;
    *(uint8_t*)0x7fff001feddc = t681;
    *(uint8_t*)0x7fff001feddb = t682;
    *(uint8_t*)0x7fff001fedda = t683;
    *(uint8_t*)0x7fff001fedd9 = t684;
    *(uint64_t*)0x7fff001fedd8 = v4776;

    // 0x140f37e19: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xa8;
    *(uint8_t*)0x7fff001fed06 = 0xdc;
    *(uint8_t*)0x7fff001fed05 = 0xad;
    *(uint8_t*)0x7fff001fed04 = 0x6b;
    *(uint8_t*)0x7fff001fed03 = 0xf0;
    *(uint8_t*)0x7fff001fed02 = 0x67;
    *(uint8_t*)0x7fff001fed01 = 0xca;
    *(uint64_t*)0x7fff001fed00 = v4800;

    // 0x140f37e5d: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v4980;

    // 0x140f37e79: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5023;

    // 0x140f37e9c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v4976;

    // 0x140f37f30: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t685;
    *(uint8_t*)0x7fff001fede6 = t686;
    *(uint8_t*)0x7fff001fede5 = t687;
    *(uint8_t*)0x7fff001fede4 = t688;
    *(uint8_t*)0x7fff001fede3 = t689;
    *(uint8_t*)0x7fff001fede2 = t690;
    *(uint8_t*)0x7fff001fede1 = t691;
    *(uint64_t*)0x7fff001fede0 = v5121;

    // 0x140f37f60: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t692;
    *(uint8_t*)0x7fff001fed46 = t693;
    *(uint8_t*)0x7fff001fed45 = t694;
    *(uint8_t*)0x7fff001fed44 = t695;
    *(uint8_t*)0x7fff001fed43 = t696;
    *(uint8_t*)0x7fff001fed42 = t697;
    *(uint8_t*)0x7fff001fed41 = t698;
    *(uint64_t*)0x7fff001fed40 = v5221;

    // 0x140f37fc8: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140f37fd1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5438;

    // 0x140f37ff6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t699;
    *(uint8_t*)0x7fff001fee2e = t700;
    *(uint8_t*)0x7fff001fee2d = t701;
    *(uint8_t*)0x7fff001fee2c = t702;
    *(uint8_t*)0x7fff001fee2b = t703;
    *(uint8_t*)0x7fff001fee2a = t704;
    *(uint8_t*)0x7fff001fee29 = t705;
    *(uint64_t*)0x7fff001fee28 = v5474;

    // 0x140f37ffd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t706;
    *(uint8_t*)0x7fff001fed4e = t707;
    *(uint8_t*)0x7fff001fed4d = t708;
    *(uint8_t*)0x7fff001fed4c = t709;
    *(uint8_t*)0x7fff001fed4b = t710;
    *(uint8_t*)0x7fff001fed4a = t711;
    *(uint8_t*)0x7fff001fed49 = t712;
    *(uint64_t*)0x7fff001fed48 = v5489;

    // 0x140f38012: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t713;
    *(uint8_t*)0x7fff001fed3e = t714;
    *(uint8_t*)0x7fff001fed3d = t715;
    *(uint8_t*)0x7fff001fed3c = t716;
    *(uint8_t*)0x7fff001fed3b = t717;
    *(uint8_t*)0x7fff001fed3a = t718;
    *(uint8_t*)0x7fff001fed39 = t719;
    *(uint64_t*)0x7fff001fed38 = v5512;

    // 0x140f38024: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xb9;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0x1f;
    *(uint8_t*)0x7fff001fed54 = 0x2f;
    *(uint8_t*)0x7fff001fed53 = 0x3f;
    *(uint8_t*)0x7fff001fed52 = 0xfa;
    *(uint8_t*)0x7fff001fed51 = 0x4f;
    *(uint64_t*)0x7fff001fed50 = v5547;

    // 0x140f38047: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5583;

    // 0x140f3807e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t720;
    *(uint8_t*)0x7fff001fed26 = t721;
    *(uint8_t*)0x7fff001fed25 = t722;
    *(uint8_t*)0x7fff001fed24 = t723;
    *(uint8_t*)0x7fff001fed23 = t724;
    *(uint8_t*)0x7fff001fed22 = t725;
    *(uint8_t*)0x7fff001fed21 = t726;
    *(uint64_t*)0x7fff001fed20 = v5633;

    // 0x140f3808d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5648;

    // 0x140f38097: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x15;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0xc2;
    *(uint8_t*)0x7fff001fed7c = 0xa6;
    *(uint8_t*)0x7fff001fed7b = 0xcb;
    *(uint8_t*)0x7fff001fed7a = 0x8f;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v5663;

    // 0x140f380a2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t727;
    *(uint8_t*)0x7fff001fed36 = t728;
    *(uint8_t*)0x7fff001fed35 = t729;
    *(uint8_t*)0x7fff001fed34 = t730;
    *(uint8_t*)0x7fff001fed33 = t731;
    *(uint8_t*)0x7fff001fed32 = t732;
    *(uint8_t*)0x7fff001fed31 = t733;
    *(uint64_t*)0x7fff001fed30 = v5676;

    // 0x140f380b0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t734;
    *(uint8_t*)0x7fff001fed9e = t735;
    *(uint8_t*)0x7fff001fed9d = t736;
    *(uint8_t*)0x7fff001fed9c = t737;
    *(uint8_t*)0x7fff001fed9b = t738;
    *(uint8_t*)0x7fff001fed9a = t739;
    *(uint8_t*)0x7fff001fed99 = t740;
    *(uint64_t*)0x7fff001fed98 = v5689;

    // 0x140f380be: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v5702;

    // 0x140f380cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t741;
    *(uint8_t*)0x7fff001fed1e = t742;
    *(uint8_t*)0x7fff001fed1d = t743;
    *(uint8_t*)0x7fff001fed1c = t744;
    *(uint8_t*)0x7fff001fed1b = t745;
    *(uint8_t*)0x7fff001fed1a = t746;
    *(uint8_t*)0x7fff001fed19 = t747;
    *(uint64_t*)0x7fff001fed18 = v5715;

    // 0x140f380da: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t748;
    *(uint8_t*)0x7fff001fed86 = t749;
    *(uint8_t*)0x7fff001fed85 = t750;
    *(uint8_t*)0x7fff001fed84 = t751;
    *(uint8_t*)0x7fff001fed83 = t752;
    *(uint8_t*)0x7fff001fed82 = t753;
    *(uint8_t*)0x7fff001fed81 = t754;
    *(uint64_t*)0x7fff001fed80 = v5728;

    // 0x140f380e8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xbe;
    *(uint8_t*)0x7fff001fed16 = 0x41;
    *(uint8_t*)0x7fff001fed15 = 0x13;
    *(uint8_t*)0x7fff001fed14 = 0x49;
    *(uint8_t*)0x7fff001fed13 = 0xf0;
    *(uint8_t*)0x7fff001fed12 = 0xad;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v5741;

    // 0x140f38144: mov dword ptr [rdx + rcx], ebx
    *(uint8_t*)0x7fff001feceb = t659;
    *(uint8_t*)0x7fff001fecea = t660;
    *(uint8_t*)0x7fff001fece9 = t661;
    *(uint8_t*)0x7fff001fece8 = t755;
    *(uint32_t*)0x7fff001fece8 = v4394;

    // 0x140f38179: add r11d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t756;

    // 0x140f3819e: and edi, 1
    *(bytes<0>*)<sym> = t757;

    // 0x140f381a8: lea edi, [rdi + r8*2]
    *(bytes<0>*)<sym> = t758;

    // 0x140f381b5: and ecx, eax
    *(bytes<0>*)<sym> = t759;

    // 0x140f381b7: and r11d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x140f381be: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f381c5: cmp ecx, edx
    *(bytes<0>*)<sym> = v5963;

    // 0x140f381cb: sub r13d, edi
    *(bytes<0>*)<sym> = t760;

    // 0x140f381ce: shl r13d, 0x13
    *(bytes<0>*)<sym> = t761;

    // 0x140f381d2: or r13d, r11d
    *(bytes<0>*)<sym> = t762;

    // 0x140f382c9: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6097;

    // 0x140f382ef: mov dword ptr [rcx + r9], r13d
    *(uint8_t*)0x7fff001feceb = t763;
    *(uint8_t*)0x7fff001fecea = t764;
    *(uint8_t*)0x7fff001fece9 = t765;
    *(uint8_t*)0x7fff001fece8 = t766;
    *(uint32_t*)0x7fff001fece8 = v6035;

    // 0x140f38307: cmp r11, rax
    *(bytes<0>*)<sym> = 0xafbffb6aef7e649c;

    // 0x140f3832f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6393;

    // 0x140f383b4: mov qword ptr [rdi + r10], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6549;

    // 0x140f38534: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6999;

    // 0x140f38554: and ecx, r13d
    *(bytes<0>*)<sym> = t767;

    // 0x140f3855a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t768;
    *(uint8_t*)0x7fff001fedfe = t769;
    *(uint8_t*)0x7fff001fedfd = t770;
    *(uint8_t*)0x7fff001fedfc = t771;
    *(uint8_t*)0x7fff001fedfb = t772;
    *(uint8_t*)0x7fff001fedfa = t773;
    *(uint8_t*)0x7fff001fedf9 = t774;
    *(uint64_t*)0x7fff001fedf8 = v7043;

    // 0x140f385d6: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7182;

    // 0x140f385e7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7227;

    // 0x140f3864b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t775;
    *(uint8_t*)0x7fff001fedbe = t776;
    *(uint8_t*)0x7fff001fedbd = t777;
    *(uint8_t*)0x7fff001fedbc = t778;
    *(uint8_t*)0x7fff001fedbb = t779;
    *(uint8_t*)0x7fff001fedba = t780;
    *(uint8_t*)0x7fff001fedb9 = t781;
    *(uint64_t*)0x7fff001fedb8 = v7341;

    // 0x140f38665: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7270;

    // 0x140f38687: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t782;
    *(uint8_t*)0x7fff001fee26 = t783;
    *(uint8_t*)0x7fff001fee25 = t784;
    *(uint8_t*)0x7fff001fee24 = t785;
    *(uint8_t*)0x7fff001fee23 = t786;
    *(uint8_t*)0x7fff001fee22 = t787;
    *(uint8_t*)0x7fff001fee21 = t788;
    *(uint64_t*)0x7fff001fee20 = v7442;

    // 0x140f38717: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t789;
    *(uint8_t*)0x7fff001fee2e = t790;
    *(uint8_t*)0x7fff001fee2d = t791;
    *(uint8_t*)0x7fff001fee2c = t792;
    *(uint8_t*)0x7fff001fee2b = t772;
    *(uint8_t*)0x7fff001fee2a = t773;
    *(uint8_t*)0x7fff001fee29 = t774;
    *(uint64_t*)0x7fff001fee28 = v7607;

    // 0x140f3880d: cmp r15, r10
    *(bytes<0>*)<sym> = v7744;

    // 0x140f38814: cmp r8, r10
    *(bytes<0>*)<sym> = v7895;

    // 0x140f38822: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t793;
    *(uint8_t*)0x7fff001fee46 = t794;
    *(uint8_t*)0x7fff001fee45 = t795;
    *(uint8_t*)0x7fff001fee44 = t796;
    *(uint8_t*)0x7fff001fee43 = t797;
    *(uint8_t*)0x7fff001fee42 = t798;
    *(uint8_t*)0x7fff001fee41 = t799;
    *(uint64_t*)0x7fff001fee40 = v7962;

    // 0x140f38825: mov qword ptr [r9 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t800;
    *(uint8_t*)0x7fff001fee4e = t801;
    *(uint8_t*)0x7fff001fee4d = t802;
    *(uint8_t*)0x7fff001fee4c = t803;
    *(uint8_t*)0x7fff001fee4b = t804;
    *(uint8_t*)0x7fff001fee4a = t805;
    *(uint8_t*)0x7fff001fee49 = t806;
    *(uint64_t*)0x7fff001fee48 = v7679;

    // 0x140f38841: cmp r11, rdi
    *(bytes<0>*)<sym> = v7911;

    // 0x140f38849: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f388b2: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t807;
    *(uint8_t*)0x7fff001fee76 = t808;
    *(uint8_t*)0x7fff001fee75 = t809;
    *(uint8_t*)0x7fff001fee74 = t810;
    *(uint8_t*)0x7fff001fee73 = t811;
    *(uint8_t*)0x7fff001fee72 = t812;
    *(uint8_t*)0x7fff001fee71 = t813;
    *(uint64_t*)0x7fff001fee70 = v8199;

    // 0x140f388dd: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t814;
    *(uint8_t*)0x7fff001feece = t815;
    *(uint8_t*)0x7fff001feecd = t816;
    *(uint8_t*)0x7fff001feecc = t817;
    *(uint8_t*)0x7fff001feecb = t818;
    *(uint8_t*)0x7fff001feeca = t819;
    *(uint8_t*)0x7fff001feec9 = t820;
    *(uint64_t*)0x7fff001feec8 = v8234;

    // 0x140f38917: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t821;
    *(uint8_t*)0x7fff001fef2e = t822;
    *(uint8_t*)0x7fff001fef2d = t823;
    *(uint8_t*)0x7fff001fef2c = t824;
    *(uint8_t*)0x7fff001fef2b = t825;
    *(uint8_t*)0x7fff001fef2a = t826;
    *(uint8_t*)0x7fff001fef29 = t827;
    *(uint64_t*)0x7fff001fef28 = v8293;

    // 0x140f38a33: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8568;

    // 0x140f38a48: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t828;
    *(uint8_t*)0x7fff001fedf6 = t829;
    *(uint8_t*)0x7fff001fedf5 = t830;
    *(uint8_t*)0x7fff001fedf4 = t831;
    *(uint8_t*)0x7fff001fedf3 = t832;
    *(uint8_t*)0x7fff001fedf2 = t833;
    *(uint8_t*)0x7fff001fedf1 = t834;
    *(uint64_t*)0x7fff001fedf0 = v8611;

    // 0x140f38a74: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t835;
    *(uint8_t*)0x7fff001fede6 = t836;
    *(uint8_t*)0x7fff001fede5 = t837;
    *(uint8_t*)0x7fff001fede4 = t838;
    *(uint8_t*)0x7fff001fede3 = t839;
    *(uint8_t*)0x7fff001fede2 = t840;
    *(uint8_t*)0x7fff001fede1 = t841;
    *(uint64_t*)0x7fff001fede0 = v8668;

    // 0x140f38a8c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t842;
    *(uint8_t*)0x7fff001fedee = t843;
    *(uint8_t*)0x7fff001feded = t844;
    *(uint8_t*)0x7fff001fedec = t845;
    *(uint8_t*)0x7fff001fedeb = t846;
    *(uint8_t*)0x7fff001fedea = t847;
    *(uint8_t*)0x7fff001fede9 = t848;
    *(uint64_t*)0x7fff001fede8 = v8701;

    // 0x140f38b35: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t849;
    *(uint8_t*)0x7fff001fef36 = t850;
    *(uint8_t*)0x7fff001fef35 = t851;
    *(uint8_t*)0x7fff001fef34 = t852;
    *(uint8_t*)0x7fff001fef33 = t853;
    *(uint8_t*)0x7fff001fef32 = t854;
    *(uint8_t*)0x7fff001fef31 = t855;
    *(uint64_t*)0x7fff001fef30 = v8909;

    // 0x140f38b44: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8930;

    // 0x140f38b4c: mov qword ptr [r12 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t856;
    *(uint8_t*)0x7fff001fef9e = t857;
    *(uint8_t*)0x7fff001fef9d = t858;
    *(uint8_t*)0x7fff001fef9c = t859;
    *(uint8_t*)0x7fff001fef9b = t860;
    *(uint8_t*)0x7fff001fef9a = t861;
    *(uint8_t*)0x7fff001fef99 = t862;
    *(uint64_t*)0x7fff001fef98 = v8583;

    // 0x140f38bb4: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v9090;

    // 0x140f38c20: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9205;

    // 0x140f38c32: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9224;

    // 0x140f38c44: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9237;

    // 0x140f38c4c: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v9127;

    // 0x140498bf5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x140498bfa;

    // 0x140498c02: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x140498c06;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t870;
    *(uint8_t*)0x7fff001feff6 = t871;
    *(uint8_t*)0x7fff001feff5 = t872;
    *(uint8_t*)0x7fff001feff4 = t873;
    *(uint8_t*)0x7fff001feff3 = t874;
    *(uint8_t*)0x7fff001feff2 = t875;
    *(uint8_t*)0x7fff001feff1 = t876;
    *(uint64_t*)0x7fff001feff0 = v9439;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t877;
    *(uint8_t*)0x7fff001fefee = t878;
    *(uint8_t*)0x7fff001fefed = t879;
    *(uint8_t*)0x7fff001fefec = t880;
    *(uint8_t*)0x7fff001fefeb = t881;
    *(uint8_t*)0x7fff001fefea = t882;
    *(uint8_t*)0x7fff001fefe9 = t883;
    *(uint64_t*)0x7fff001fefe8 = v9447;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v9479;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint8_t*)0x7fff001fefd9 = t897;
    *(uint64_t*)0x7fff001fefd8 = v9477;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff157 = t898;
    *(uint8_t*)0x7fff001ff156 = t899;
    *(uint8_t*)0x7fff001ff155 = t900;
    *(uint8_t*)0x7fff001ff154 = t901;
    *(uint8_t*)0x7fff001ff153 = t902;
    *(uint8_t*)0x7fff001ff152 = t903;
    *(uint8_t*)0x7fff001ff151 = t904;
    *(uint64_t*)0x7fff001ff150 = v9433;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xdb399422d6893cec: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t905;
    *(uint8_t*)0xdb399422d6893cec = t905;

    // 0xdb399422d6893cee: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t906;
    *(uint8_t*)0xdb399422d6893cec = t906;

    // 0xdb399422d6893cf0: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t907;
    *(uint8_t*)0xdb399422d6893cec = t907;

    // 0xdb399422d6893cf2: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t908;
    *(uint8_t*)0xdb399422d6893cec = t908;

    // 0xdb399422d6893cf4: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t909;
    *(uint8_t*)0xdb399422d6893cec = t909;

    // 0xdb399422d6893cf6: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t910;
    *(uint8_t*)0xdb399422d6893cec = t910;

    // 0xdb399422d6893cf8: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t911;
    *(uint8_t*)0xdb399422d6893cec = t911;

    // 0xdb399422d6893cfa: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t912;
    *(uint8_t*)0xdb399422d6893cec = t912;

    // 0xdb399422d6893cfc: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t913;
    *(uint8_t*)0xdb399422d6893cec = t913;

    // 0xdb399422d6893cfe: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t914;
    *(uint8_t*)0xdb399422d6893cec = t914;

    // 0xdb399422d6893d00: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t915;
    *(uint8_t*)0xdb399422d6893cec = t915;

    // 0xdb399422d6893d02: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t916;
    *(uint8_t*)0xdb399422d6893cec = t916;

    // 0xdb399422d6893d04: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t917;
    *(uint8_t*)0xdb399422d6893cec = t917;

    // 0xdb399422d6893d06: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t918;
    *(uint8_t*)0xdb399422d6893cec = t918;

    // 0xdb399422d6893d08: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t919;
    *(uint8_t*)0xdb399422d6893cec = t919;

    // 0xdb399422d6893d0a: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t920;
    *(uint8_t*)0xdb399422d6893cec = t920;

    // 0xdb399422d6893d0c: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t921;
    *(uint8_t*)0xdb399422d6893cec = t921;

    // 0xdb399422d6893d0e: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t922;
    *(uint8_t*)0xdb399422d6893cec = t922;

    // 0xdb399422d6893d10: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t923;
    *(uint8_t*)0xdb399422d6893cec = t923;

    // 0xdb399422d6893d12: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t924;
    *(uint8_t*)0xdb399422d6893cec = t924;

    // 0xdb399422d6893d14: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t925;
    *(uint8_t*)0xdb399422d6893cec = t925;

    // 0xdb399422d6893d16: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t926;
    *(uint8_t*)0xdb399422d6893cec = t926;

    // 0xdb399422d6893d18: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t927;
    *(uint8_t*)0xdb399422d6893cec = t927;

    // 0xdb399422d6893d1a: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t928;
    *(uint8_t*)0xdb399422d6893cec = t928;

    // 0xdb399422d6893d1c: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t929;
    *(uint8_t*)0xdb399422d6893cec = t929;

    // 0xdb399422d6893d1e: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t930;
    *(uint8_t*)0xdb399422d6893cec = t930;

    // 0xdb399422d6893d20: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t931;
    *(uint8_t*)0xdb399422d6893cec = t931;

    // 0xdb399422d6893d22: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t932;
    *(uint8_t*)0xdb399422d6893cec = t932;

    // 0xdb399422d6893d24: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t933;
    *(uint8_t*)0xdb399422d6893cec = t933;

    // 0xdb399422d6893d26: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t934;
    *(uint8_t*)0xdb399422d6893cec = t934;

    // 0xdb399422d6893d28: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t935;
    *(uint8_t*)0xdb399422d6893cec = t935;

    // 0xdb399422d6893d2a: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t936;
    *(uint8_t*)0xdb399422d6893cec = t936;

    // 0xdb399422d6893d2c: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t937;
    *(uint8_t*)0xdb399422d6893cec = t937;

    // 0xdb399422d6893d2e: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t938;
    *(uint8_t*)0xdb399422d6893cec = t938;

    // 0xdb399422d6893d30: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t939;
    *(uint8_t*)0xdb399422d6893cec = t939;

    // 0xdb399422d6893d32: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t940;
    *(uint8_t*)0xdb399422d6893cec = t940;

    // 0xdb399422d6893d34: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t941;
    *(uint8_t*)0xdb399422d6893cec = t941;

    // 0xdb399422d6893d36: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t942;
    *(uint8_t*)0xdb399422d6893cec = t942;

    // 0xdb399422d6893d38: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t943;
    *(uint8_t*)0xdb399422d6893cec = t943;

    // 0xdb399422d6893d3a: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t944;
    *(uint8_t*)0xdb399422d6893cec = t944;

    // 0xdb399422d6893d3c: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t945;
    *(uint8_t*)0xdb399422d6893cec = t945;

    // 0xdb399422d6893d3e: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t946;
    *(uint8_t*)0xdb399422d6893cec = t946;

    // 0xdb399422d6893d40: add byte ptr [rax], al
    *(uint8_t*)0xdb399422d6893cec = t947;
    *(uint8_t*)0xdb399422d6893cec = t947;
```
