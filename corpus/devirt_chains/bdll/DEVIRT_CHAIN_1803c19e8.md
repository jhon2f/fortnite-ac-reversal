# Devirtualized pseudocode — chain bdll_1803c19e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c19e8` |
| seed | `0xcd455bc24a4c8d8b` |
| insns_emulated | `3555` |
| expected_insns | `842` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9277abb490f4c370` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 849 |
| raw mem_writes | 6326 |
| stmts after lifting | 2045 |
| constant-only writes before fold | 847 |
| constant-only writes after fold  | 847 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 376 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xf01b0e754b5b3005
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x9277abb490f4c372
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3059)
    t2 = (v3101 ^ v3099)
    t3 = (v3103 * v3099)
    t4 = (v3114 >> 0x3c)
    t5 = (v3123 >> 0x20)
    t6 = (v3125 >> (zext<64>(extract<7:0>(v3116)) & 0x3f))
    t7 = (v3132 ^ v3110)
    t8 = (v3148 ^ v3146)
    t9 = (v3150 * v3146)
   t10 = (v3161 >> 0x3c)
   t11 = (v3170 >> 0x20)
   t12 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
   t13 = (v3139 * v3099)
   t14 = (v3179 ^ v3157)
   t15 = (v3190 * v3146)
   t16 = (v3186 ^ v3197)
   t17 = (v3210 ^ v3208)
   t18 = (v3212 * v3208)
   t19 = (v3223 >> 0x3c)
   t20 = (v3232 >> 0x20)
   t21 = (v3234 >> (zext<64>(extract<7:0>(v3225)) & 0x3f))
   t22 = (v3248 ^ v3201)
   t23 = (v3241 ^ v3219)
   t24 = (v3257 * v3208)
   t25 = (v3264 ^ v3197)
   t26 = (v3275 ^ v3268)
   t27 = (v3277 | v3250)
   t28 = (v3293 ^ v3291)
   t29 = (v3295 * v3291)
   t30 = (v3306 >> 0x3c)
   t31 = (v3315 >> 0x20)
   t32 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t33 = (v3324 ^ v3302)
   t34 = (v3331 * v3291)
   t35 = (v3338 ^ v3197)
   t36 = (v3349 ^ v3342)
   t37 = (v3351 | v3284)
   t38 = concat(extract<63:8>(v3358), ((v3363 == 0) ? 0x1 : 0x0))
   t39 = zext<?>(v3367)
   t40 = concat(extract<63:8>(v3368), ((v3363 == 0) ? 0x1 : 0x0))
   t41 = zext<?>(v3377)
   t42 = concat(extract<63:8>(v3378), 0x0)
   t43 = concat(extract<63:8>(v3391), (((v3363 == 0) ? 0x1 : 0x0) & 0x7))
   t44 = concat(extract<63:8>(v3302), (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v3368), (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3435)
   t47 = concat(extract<63:8>(v3436), ((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)))
   t48 = zext<?>(v3446)
   t49 = concat(extract<63:8>(v3436), (((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) << 0x3))
   t50 = concat(extract<63:8>(v3447), (((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) & 0x7))
   t51 = zext<?>(v3479)
   t52 = concat(extract<63:8>(v3480), ((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) & 0x7))
   t53 = concat(extract<63:8>(v2054), ((v3487 == 1) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v2054), (((v3487 == 1) ? 0x1 : 0x0) & (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0)))
   t55 = concat(extract<63:8>(v3447), (((~(v3500) & ~(v3504)) == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, -((((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((v3529 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, (((v3529 == 1) ? 0x1 : 0x0) & (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, ((((v3529 == 1) ? 0x1 : 0x0) & (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) | (((~(v3500) & ~(v3504)) == 1) ? 0x1 : 0x0)))
   t61 = concat(extract<63:8>(v2054), ((((v3487 == 1) ? 0x1 : 0x0) & (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0)) - ((((v3529 == 1) ? 0x1 : 0x0) & (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) | (((~(v3500) & ~(v3504)) == 1) ? 0x1 : 0x0))))
   t62 = concat(extract<63:8>(v2054), (((((v3487 == 1) ? 0x1 : 0x0) & (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0)) - ((((v3529 == 1) ? 0x1 : 0x0) & (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) | (((~(v3500) & ~(v3504)) == 1) ? 0x1 : 0x0))) << 0x6))
   t63 = concat(extract<63:8>(v3436), ((((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f))
   t64 = concat(extract<63:8>(v3436), (((((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | (((((v3487 == 1) ? 0x1 : 0x0) & (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0)) - ((((v3529 == 1) ? 0x1 : 0x0) & (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) | (((~(v3500) & ~(v3504)) == 1) ? 0x1 : 0x0))) << 0x6)))
   t65 = zext<?>(v3577)
   t66 = (v3582 ^ v3580)
   t67 = (v3586 * v3580)
   t68 = (v3597 >> 0x3c)
   t69 = (v3606 >> 0x20)
   t70 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t71 = (v3615 ^ v3593)
   t72 = (v3631 ^ v3629)
   t73 = (v3633 * v3629)
   t74 = (v3644 >> 0x3c)
   t75 = (v3653 >> 0x20)
   t76 = (v3655 >> (zext<64>(extract<7:0>(v3646)) & 0x3f))
   t77 = (v3622 * v3580)
   t78 = (v3662 ^ v3640)
   t79 = (v3673 * v3629)
   t80 = (v3669 ^ v3680)
   t81 = (v3693 ^ v3691)
   t82 = (v3695 * v3691)
   t83 = (v3706 >> 0x3c)
   t84 = (v3715 >> 0x20)
   t85 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t86 = (v3731 ^ v3684)
   t87 = (v3724 ^ v3702)
   t88 = (v3753 * v3691)
   t89 = (v3760 ^ v3680)
   t90 = (v3771 ^ v3764)
   t91 = (v3773 | v3740)
   t92 = concat(0x0, ((v3803 == 1) ? 0x1 : 0x0))
   t93 = (v3809 ^ v3807)
   t94 = (v3824 * v3807)
   t95 = (v3835 >> 0x3c)
   t96 = (v3844 >> 0x20)
   t97 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t98 = (v3853 ^ v3831)
   t99 = (v3860 * v3807)
  t100 = (v3867 ^ v3680)
  t101 = (v3878 ^ v3871)
  t102 = concat(0x0, ((v3885 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v3902)
  t104 = (v3091 * v3903)
  t105 = (v3924 - v3910)
  t106 = (v3910 + v3071)
  t107 = (v3980 * v3914)
  t108 = (v3916 - v4042)
  t109 = (v4042 + v3071)
  t110 = (v4007 * v3914)
  t111 = (v4070 - v4066)
  t112 = (v4066 + v3071)
  t113 = (v4034 * v3914)
  t114 = (v4056 + v4099)
  t115 = (v4046 - v4099)
  t116 = (v4162 >> 0x1b)
  t117 = (v4184 ^ v4182)
  t118 = (v4186 * v4182)
  t119 = (v4197 >> 0x3c)
  t120 = (v4206 >> 0x20)
  t121 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
  t122 = (v4215 ^ v4193)
  t123 = (v4222 * v4182)
  t124 = (v4229 ^ v3680)
  t125 = (v4242 ^ v4240)
  t126 = (v4244 * v4240)
  t127 = (v4255 >> 0x3c)
  t128 = (v4264 >> 0x20)
  t129 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
  t130 = (v4280 + v4233)
  t131 = (v4273 ^ v4251)
  t132 = (v4290 * v4240)
  t133 = (v4303 ^ v4301)
  t134 = (v4305 * v4301)
  t135 = (v4316 >> 0x3c)
  t136 = (v4325 >> 0x20)
  t137 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
  t138 = (v4334 ^ v4312)
  t139 = (v4341 * v4301)
  t140 = (v4348 ^ v4297)
  t141 = (v4359 ^ v4352)
  t142 = (v4370 ^ v4368)
  t143 = (v4372 * v4368)
  t144 = (v4383 >> 0x3c)
  t145 = (v4392 >> 0x20)
  t146 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
  t147 = (v4401 ^ v4379)
  t148 = (v4408 * v4368)
  t149 = (v4415 ^ v4297)
  t150 = (v4426 ^ v4419)
  t151 = (v4282 * v4103)
  t152 = (v4428 | v4361)
  t153 = concat(0x0, ((v4485 == 1) ? 0x1 : 0x0))
  t154 = (v4502 ^ v4500)
  t155 = (v4515 * v4500)
  t156 = (v4526 >> 0x3c)
  t157 = (v4535 >> 0x20)
  t158 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
  t159 = (v4544 ^ v4522)
  t160 = (v4551 * v4500)
  t161 = (v4558 ^ v4297)
  t162 = (v4569 ^ v4562)
  t163 = concat(0x0, ((v4576 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v4593)
  t165 = (v3060 ^ v4614)
  t166 = (v4616 * v4614)
  t167 = (v4627 >> 0x3c)
  t168 = (v4636 >> 0x20)
  t169 = (v4638 >> (zext<64>(extract<7:0>(v4629)) & 0x3f))
  t170 = (v4645 ^ v4623)
  t171 = (v4652 * v4614)
  t172 = (v4659 ^ v4297)
  t173 = (v4681 - v4469)
  t174 = (v4691 + v4683)
  t175 = (v4693 * v4601)
  t176 = (v4701 + v4469)
  t177 = (v4922 - v4747)
  t178 = (v5103 - v4747)
  t179 = (v5126 + v5118)
  t180 = (v5165 ^ v5161)
  t181 = (v5167 * v5161)
  t182 = (v5178 >> 0x3c)
  t183 = (v5187 >> 0x20)
  t184 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
  t185 = (v5196 ^ v5174)
  t186 = (v5220 * v5161)
  t187 = (v5233 ^ v5231)
  t188 = (v5235 * v5231)
  t189 = (v5246 >> 0x3c)
  t190 = (v5255 >> 0x20)
  t191 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
  t192 = (v5264 ^ v5242)
  t193 = (v5271 * v5231)
  t194 = (v5278 ^ v5227)
  t195 = (v5289 ^ v5282)
  t196 = (v5300 ^ v5298)
  t197 = (v5302 * v5298)
  t198 = (v5313 >> 0x3c)
  t199 = (v5322 >> 0x20)
  t200 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
  t201 = (v5331 ^ v5309)
  t202 = (v5338 * v5298)
  t203 = (v5345 ^ v5227)
  t204 = (v5358 ^ v5356)
  t205 = (v5360 * v5356)
  t206 = (v5371 >> 0x3c)
  t207 = (v5380 >> 0x20)
  t208 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t209 = (v5396 ^ v5349)
  t210 = (v5398 | v5291)
  t211 = (v5389 ^ v5367)
  t212 = (v5412 * v5356)
  t213 = (v5419 ^ v5227)
  t214 = (v5430 ^ v5423)
  t215 = -(v5450)
  t216 = (v5432 | v5405)
  t217 = concat(0x0, ((v5489 == 1) ? 0x1 : 0x0))
  t218 = (v5495 ^ v5493)
  t219 = (v5497 * v5493)
  t220 = (v5508 >> 0x3c)
  t221 = (v5517 >> 0x20)
  t222 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
  t223 = (v5526 ^ v5504)
  t224 = (v5557 * v5493)
  t225 = (v5564 ^ v5227)
  t226 = (v5575 - v4747)
  t227 = (v5609 + v5601)
  t228 = (v4747 + v2803)
  t229 = (v5643 + v5635)
  t230 = (v5712 >> 0x2c)
  t231 = (v5721 - v5714)
  t232 = (v5782 | v4480)
  t233 = concat(0x0, ((v5789 == 0) ? 0x1 : 0x0))
  t234 = (v5793 | v3733)
  t235 = (v5795 | v3773)
  t236 = concat(0x0, ((v5814 == 0) ? 0x1 : 0x0))
  t237 = zext<?>(v5818)
  t238 = (v5725 * v5837)
  t239 = (v5844 + v5714)
  t240 = (v5880 ^ v5888)
  t241 = (v5897 - v5890)
  t242 = (v5899 * v5837)
  t243 = (v5907 + v5890)
  t244 = zext<?>(v5991)
  t245 = (v6001 ^ v5888)
  t246 = (v5992 - v6022)
  t247 = (v6037 | v4594)
  t248 = (v6029 * v6039)
  t249 = (v6050 - v6022)
  t250 = (v6052 - v6046)
  t251 = (v6070 ^ v6020)
  t252 = (v6078 - v6022)
  t253 = (v6093 - v6046)
  t254 = (v6046 + v6022)
  t255 = (v6145 >> 0x21)
  t256 = zext<?>(v6156)
  t257 = zext<?>(v6159)
  t258 = (0xffffffffffffffff + v5723)
  t259 = (v6167 & v6169)
  t260 = concat(0x0, ((v6191 == 0) ? 0x1 : 0x0))
  t261 = zext<?>(v6195)
  t262 = (v6143 & v6169)
  t263 = zext<?>(v6219)
  t264 = zext<?>(v6243)
  t265 = (v6244 << 0x21)
  t266 = (v6204 - v6259)
  t267 = (v6261 + v6252)
  t268 = (v6269 * v6039)
  t269 = (v6281 - v6259)
  t270 = (v6283 - v6277)
  t271 = (v6259 + v6303)
  t272 = -(v6303)
  t273 = (v6354 & v6350)
  t274 = (v6356 + v3060)
  t275 = (v5714 - v6363)
  t276 = (v6371 * v6039)
  t277 = (v6352 - v6363)
  t278 = (v6363 + v6379)
  t279 = (v6383 - v6379)
  t280 = (v6432 - v6022)
  t281 = (v6449 - v6451)
  t282 = (v6453 + v6461)
  t283 = (v6463 * v6471)
  t284 = (v6477 * v6471)
  t285 = (v6483 * v6471)
  t286 = (v6471 | v6442)
  t287 = (v6489 * v6434)
  t288 = (v6022 + v6496)
  t289 = (v6085 - v6496)
  t290 = (v6434 - v6496)
  t291 = (v6451 + v6473)
  t292 = -(v6573)
  t293 = (v6583 + v6461)
  t294 = (v6601 - v6591)
  t295 = (v6442 * v6593)
  t296 = (v6603 - v6611)
  t297 = (v6623 + v6615)
  t298 = (v6473 + v6001)
  t299 = (v6593 - v6611)
  t300 = (v6633 + v6611)
  t301 = (v6350 & v6700)
  t302 = (v6702 + v3584)
  t303 = (v6700 - v6709)
  t304 = (v6748 - v6750)
  t305 = (v5568 - v6750)
  t306 = (v6782 + v6774)
  t307 = (v6750 + v2803)
  t308 = (v6808 + v6800)
  t309 = (v6479 + v2842)
  t310 = (v6485 + v6849)
  t311 = (v6851 * v4594)
  t312 = (v6485 - v6853)
  t313 = (v6865 + v6857)
  t314 = (v6887 + v6879)
  t315 = (v6915 + v6849)
  t316 = (v6853 + v6841)
  t317 = (v6975 + v6967)
  t318 = (v6977 + v5670)
  t319 = (v7171 * v7169)
  t320 = (v7177 >> 0x20)
  t321 = (v7186 >> 0x3c)
  t322 = (v7179 >> (zext<64>(extract<7:0>(v7188)) & 0x3f))
  t323 = (v7195 ^ v7173)
  t324 = (v7204 * v7169)
  t325 = (v7211 ^ v7167)
  t326 = (v7222 * v7215)
  t327 = -(v7224)
  t328 = (v7240 * v7215)
  t329 = -(v7242)
  t330 = (v7258 * v7215)
  t331 = -(v7260)
  t332 = (v7276 * v7215)
  t333 = (v7282 ^ v7167)
  t334 = (v7284 ^ v7278)
  t335 = (v7298 * v7215)
  t336 = (v7304 - v7300)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2048)
  t359 = extract<55:48>(v2048)
  t360 = extract<47:40>(v2048)
  t361 = extract<39:32>(v2048)
  t362 = extract<31:24>(v2048)
  t363 = extract<23:16>(v2048)
  t364 = extract<15:8>(v2048)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2051)
  t387 = extract<55:48>(v2051)
  t388 = extract<47:40>(v2051)
  t389 = extract<39:32>(v2051)
  t390 = extract<31:24>(v2051)
  t391 = extract<23:16>(v2051)
  t392 = extract<15:8>(v2051)
  t393 = extract<63:56>(v2247)
  t394 = extract<55:48>(v2247)
  t395 = extract<47:40>(v2247)
  t396 = extract<39:32>(v2247)
  t397 = extract<31:24>(v2247)
  t398 = extract<23:16>(v2247)
  t399 = extract<15:8>(v2247)
  t400 = extract<63:56>(v2058)
  t401 = extract<55:48>(v2058)
  t402 = extract<47:40>(v2058)
  t403 = extract<39:32>(v2058)
  t404 = extract<31:24>(v2058)
  t405 = extract<23:16>(v2058)
  t406 = extract<15:8>(v2058)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2057)
  t415 = extract<55:48>(v2057)
  t416 = extract<47:40>(v2057)
  t417 = extract<39:32>(v2057)
  t418 = extract<31:24>(v2057)
  t419 = extract<23:16>(v2057)
  t420 = extract<15:8>(v2057)
  t421 = extract<63:56>(v2816)
  t422 = extract<55:48>(v2816)
  t423 = extract<47:40>(v2816)
  t424 = extract<39:32>(v2816)
  t425 = extract<31:24>(v2816)
  t426 = extract<23:16>(v2816)
  t427 = extract<15:8>(v2816)
  t428 = extract<63:56>(v2829)
  t429 = extract<55:48>(v2829)
  t430 = extract<47:40>(v2829)
  t431 = extract<39:32>(v2829)
  t432 = extract<31:24>(v2829)
  t433 = extract<23:16>(v2829)
  t434 = extract<15:8>(v2829)
  t435 = extract<63:56>(v2855)
  t436 = extract<55:48>(v2855)
  t437 = extract<47:40>(v2855)
  t438 = extract<39:32>(v2855)
  t439 = extract<31:24>(v2855)
  t440 = extract<23:16>(v2855)
  t441 = extract<15:8>(v2855)
  t442 = extract<63:56>(v2920)
  t443 = extract<55:48>(v2920)
  t444 = extract<47:40>(v2920)
  t445 = extract<39:32>(v2920)
  t446 = extract<31:24>(v2920)
  t447 = extract<23:16>(v2920)
  t448 = extract<15:8>(v2920)
  t449 = extract<63:56>(v2963)
  t450 = extract<55:48>(v2963)
  t451 = extract<47:40>(v2963)
  t452 = extract<39:32>(v2963)
  t453 = extract<31:24>(v2963)
  t454 = extract<23:16>(v2963)
  t455 = extract<15:8>(v2963)
  t456 = extract<63:56>(v2988)
  t457 = extract<55:48>(v2988)
  t458 = extract<47:40>(v2988)
  t459 = extract<39:32>(v2988)
  t460 = extract<31:24>(v2988)
  t461 = extract<23:16>(v2988)
  t462 = extract<15:8>(v2988)
  t463 = extract<63:56>(v3003)
  t464 = extract<55:48>(v3003)
  t465 = extract<47:40>(v3003)
  t466 = extract<39:32>(v3003)
  t467 = extract<31:24>(v3003)
  t468 = extract<23:16>(v3003)
  t469 = extract<15:8>(v3003)
  t470 = extract<63:56>(v3016)
  t471 = extract<55:48>(v3016)
  t472 = extract<47:40>(v3016)
  t473 = extract<39:32>(v3016)
  t474 = extract<31:24>(v3016)
  t475 = extract<23:16>(v3016)
  t476 = extract<15:8>(v3016)
  t477 = extract<63:56>(v3029)
  t478 = extract<55:48>(v3029)
  t479 = extract<47:40>(v3029)
  t480 = extract<39:32>(v3029)
  t481 = extract<31:24>(v3029)
  t482 = extract<23:16>(v3029)
  t483 = extract<15:8>(v3029)
  t484 = extract<63:56>(v3044)
  t485 = extract<55:48>(v3044)
  t486 = extract<47:40>(v3044)
  t487 = extract<39:32>(v3044)
  t488 = extract<31:24>(v3044)
  t489 = extract<23:16>(v3044)
  t490 = extract<15:8>(v3044)
  t491 = zext<?>(vip_ctx_206)
  t492 = extract<31:0>(v3365)
  t493 = (((v3363 == 0) ? 0x1 : 0x0) - (((v3363 == 0) ? 0x1 : 0x0) & 0x7))
  t494 = -((((v3363 == 0) ? 0x1 : 0x0) & 0x7))
  t495 = extract<31:0>(v3416)
  t496 = extract<31:0>(v3438)
  t497 = ((((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) & 0x7) - ((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) & 0x7))
  t498 = (-((((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) & 0x7)
  t499 = (((((((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0) - (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) << 0x3) & 0x3f) | (((((v3487 == 1) ? 0x1 : 0x0) & (((~(v3410) & ~(v3414)) == 1) ? 0x1 : 0x0)) - ((((v3529 == 1) ? 0x1 : 0x0) & (((~(v3427) & ~(v3431)) == 1) ? 0x1 : 0x0)) | (((~(v3500) & ~(v3504)) == 1) ? 0x1 : 0x0))) << 0x6))
  t500 = zext<?>(v3576)
  t501 = extract<63:56>(v3733)
  t502 = extract<55:48>(v3733)
  t503 = extract<47:40>(v3733)
  t504 = extract<39:32>(v3733)
  t505 = extract<31:24>(v3733)
  t506 = extract<23:16>(v3733)
  t507 = extract<15:8>(v3733)
  t508 = extract<63:56>(v3773)
  t509 = extract<55:48>(v3773)
  t510 = extract<47:40>(v3773)
  t511 = extract<39:32>(v3773)
  t512 = extract<31:24>(v3773)
  t513 = extract<23:16>(v3773)
  t514 = extract<15:8>(v3773)
  t515 = extract<63:56>(v3584)
  t516 = extract<55:48>(v3584)
  t517 = extract<47:40>(v3584)
  t518 = extract<39:32>(v3584)
  t519 = extract<31:24>(v3577)
  t520 = extract<23:16>(v3577)
  t521 = extract<15:8>(v3577)
  t522 = extract<63:56>(v3880)
  t523 = extract<55:48>(v3880)
  t524 = extract<47:40>(v3880)
  t525 = extract<39:32>(v3880)
  t526 = extract<31:24>(v3880)
  t527 = extract<23:16>(v3880)
  t528 = extract<15:8>(v3880)
  t529 = (extract<31:0>(v3900) & extract<31:0>(v3805))
  t530 = extract<63:56>(v4080)
  t531 = extract<55:48>(v4080)
  t532 = extract<47:40>(v4080)
  t533 = extract<39:32>(v4080)
  t534 = extract<31:24>(v4080)
  t535 = extract<23:16>(v4080)
  t536 = extract<15:8>(v4080)
  t537 = extract<63:56>(v3914)
  t538 = extract<55:48>(v3914)
  t539 = extract<47:40>(v3914)
  t540 = extract<39:32>(v3914)
  t541 = extract<31:24>(v3902)
  t542 = extract<23:16>(v3902)
  t543 = extract<15:8>(v3902)
  t544 = extract<63:56>(v4116)
  t545 = extract<55:48>(v4116)
  t546 = extract<47:40>(v4116)
  t547 = extract<39:32>(v4116)
  t548 = extract<31:24>(v4116)
  t549 = extract<23:16>(v4116)
  t550 = extract<15:8>(v4116)
  t551 = extract<63:56>(v4164)
  t552 = extract<55:48>(v4164)
  t553 = extract<47:40>(v4164)
  t554 = extract<39:32>(v4164)
  t555 = extract<31:24>(v4164)
  t556 = extract<23:16>(v4164)
  t557 = extract<15:8>(v4164)
  t558 = extract<63:56>(v4480)
  t559 = extract<55:48>(v4480)
  t560 = extract<47:40>(v4480)
  t561 = extract<39:32>(v4480)
  t562 = extract<31:24>(v4480)
  t563 = extract<23:16>(v4480)
  t564 = extract<15:8>(v4480)
  t565 = extract<63:56>(v3060)
  t566 = extract<55:48>(v3060)
  t567 = extract<47:40>(v3060)
  t568 = extract<39:32>(v3060)
  t569 = extract<31:24>(v3059)
  t570 = extract<23:16>(v3059)
  t571 = extract<15:8>(v3059)
  t572 = extract<63:56>(v4571)
  t573 = extract<55:48>(v4571)
  t574 = extract<47:40>(v4571)
  t575 = extract<39:32>(v4571)
  t576 = extract<31:24>(v4571)
  t577 = extract<23:16>(v4571)
  t578 = extract<15:8>(v4571)
  t579 = (extract<31:0>(v4591) & extract<31:0>(v4498))
  t580 = extract<63:56>(v4594)
  t581 = extract<55:48>(v4594)
  t582 = extract<47:40>(v4594)
  t583 = extract<39:32>(v4594)
  t584 = extract<31:24>(v4593)
  t585 = extract<23:16>(v4593)
  t586 = extract<15:8>(v4593)
  t587 = extract<63:56>(v4663)
  t588 = extract<55:48>(v4663)
  t589 = extract<47:40>(v4663)
  t590 = extract<39:32>(v4663)
  t591 = extract<31:24>(v4663)
  t592 = extract<23:16>(v4663)
  t593 = extract<15:8>(v4663)
  t594 = extract<63:56>(v5203)
  t595 = extract<55:48>(v5203)
  t596 = extract<47:40>(v5203)
  t597 = extract<39:32>(v5203)
  t598 = extract<31:24>(v5203)
  t599 = extract<23:16>(v5203)
  t600 = extract<15:8>(v5203)
  t601 = extract<63:56>(v5533)
  t602 = extract<55:48>(v5533)
  t603 = extract<47:40>(v5533)
  t604 = extract<39:32>(v5533)
  t605 = extract<31:24>(v5533)
  t606 = extract<23:16>(v5533)
  t607 = extract<15:8>(v5533)
  t608 = extract<63:56>(v5670)
  t609 = extract<55:48>(v5670)
  t610 = extract<47:40>(v5670)
  t611 = extract<39:32>(v5670)
  t612 = extract<31:24>(v5670)
  t613 = extract<23:16>(v5670)
  t614 = extract<15:8>(v5670)
  t615 = (extract<31:0>(v5791) & extract<31:0>(v5816))
  t616 = extract<63:56>(v5678)
  t617 = extract<55:48>(v5678)
  t618 = extract<47:40>(v5678)
  t619 = extract<39:32>(v5678)
  t620 = extract<31:24>(v5678)
  t621 = extract<23:16>(v5678)
  t622 = extract<15:8>(v5678)
  t623 = extract<63:56>(v5848)
  t624 = extract<55:48>(v5848)
  t625 = extract<47:40>(v5848)
  t626 = extract<39:32>(v5848)
  t627 = extract<31:24>(v5848)
  t628 = extract<23:16>(v5848)
  t629 = extract<15:8>(v5848)
  t630 = extract<63:56>(v5911)
  t631 = extract<55:48>(v5911)
  t632 = extract<47:40>(v5911)
  t633 = extract<39:32>(v5911)
  t634 = extract<31:24>(v5911)
  t635 = extract<23:16>(v5911)
  t636 = extract<15:8>(v5911)
  t637 = (extract<31:0>(v5989) & 0x7ffffff)
  t638 = extract<31:0>(v6147)
  t639 = (v6156 | 0x7ff)
  t640 = (v6171 - v6169)
  t641 = (extract<31:0>(v6193) + extract<31:0>(v6147))
  t642 = (v6171 - v6204)
  t643 = (v6195 - (v6159 + zext<?>(v6213)))
  t644 = extract<63:56>(v6135)
  t645 = extract<55:48>(v6135)
  t646 = extract<47:40>(v6135)
  t647 = extract<39:32>(v6135)
  t648 = extract<31:24>(v6135)
  t649 = extract<23:16>(v6135)
  t650 = extract<15:8>(v6135)
  t651 = (v6219 + 0x7ff)
  t652 = extract<63:56>(v6331)
  t653 = extract<55:48>(v6331)
  t654 = extract<47:40>(v6331)
  t655 = extract<39:32>(v6331)
  t656 = extract<31:24>(v6331)
  t657 = extract<23:16>(v6331)
  t658 = extract<15:8>(v6331)
  t659 = extract<63:56>(v6411)
  t660 = extract<55:48>(v6411)
  t661 = extract<47:40>(v6411)
  t662 = extract<39:32>(v6411)
  t663 = extract<31:24>(v6411)
  t664 = extract<23:16>(v6411)
  t665 = extract<15:8>(v6411)
  t666 = extract<63:56>(v6554)
  t667 = extract<55:48>(v6554)
  t668 = extract<47:40>(v6554)
  t669 = extract<39:32>(v6554)
  t670 = extract<31:24>(v6554)
  t671 = extract<23:16>(v6554)
  t672 = extract<15:8>(v6554)
  t673 = extract<63:56>(v6681)
  t674 = extract<55:48>(v6681)
  t675 = extract<47:40>(v6681)
  t676 = extract<39:32>(v6681)
  t677 = extract<31:24>(v6681)
  t678 = extract<23:16>(v6681)
  t679 = extract<15:8>(v6681)
  t680 = extract<63:56>(v6729)
  t681 = extract<55:48>(v6729)
  t682 = extract<47:40>(v6729)
  t683 = extract<39:32>(v6729)
  t684 = extract<31:24>(v6729)
  t685 = extract<23:16>(v6729)
  t686 = extract<15:8>(v6729)
  t687 = extract<63:56>(v6822)
  t688 = extract<55:48>(v6822)
  t689 = extract<47:40>(v6822)
  t690 = extract<39:32>(v6822)
  t691 = extract<31:24>(v6822)
  t692 = extract<23:16>(v6822)
  t693 = extract<15:8>(v6822)
  t694 = extract<63:56>(v7047)
  t695 = extract<55:48>(v7047)
  t696 = extract<47:40>(v7047)
  t697 = extract<39:32>(v7047)
  t698 = extract<31:24>(v7047)
  t699 = extract<23:16>(v7047)
  t700 = extract<15:8>(v7047)
  t701 = extract<63:56>(v7063)
  t702 = extract<55:48>(v7063)
  t703 = extract<47:40>(v7063)
  t704 = extract<39:32>(v7063)
  t705 = extract<31:24>(v7063)
  t706 = extract<23:16>(v7063)
  t707 = extract<15:8>(v7063)
  t708 = extract<63:56>(v7021)
  t709 = extract<55:48>(v7021)
  t710 = extract<47:40>(v7021)
  t711 = extract<39:32>(v7021)
  t712 = extract<31:24>(v7021)
  t713 = extract<23:16>(v7021)
  t714 = extract<15:8>(v7021)
  t715 = extract<63:56>(v7077)
  t716 = extract<55:48>(v7077)
  t717 = extract<47:40>(v7077)
  t718 = extract<39:32>(v7077)
  t719 = extract<31:24>(v7077)
  t720 = extract<23:16>(v7077)
  t721 = extract<15:8>(v7077)
  t722 = extract<63:56>(v7055)
  t723 = extract<55:48>(v7055)
  t724 = extract<47:40>(v7055)
  t725 = extract<39:32>(v7055)
  t726 = extract<31:24>(v7055)
  t727 = extract<23:16>(v7055)
  t728 = extract<15:8>(v7055)
  t729 = extract<7:0>(v7300)
  t730 = (0x2 * extract<7:0>(v7300))
  t731 = (0x3 * extract<7:0>(v7300))
  t732 = (0x4 * extract<7:0>(v7300))
  t733 = (0x5 * extract<7:0>(v7300))
  t734 = (0x6 * extract<7:0>(v7300))
  t735 = (0x7 * extract<7:0>(v7300))
  t736 = (0x8 * extract<7:0>(v7300))
  t737 = (0x9 * extract<7:0>(v7300))
  t738 = (0xa * extract<7:0>(v7300))
  t739 = (0xb * extract<7:0>(v7300))
  t740 = (0xc * extract<7:0>(v7300))
  t741 = (0xd * extract<7:0>(v7300))
  t742 = (0xe * extract<7:0>(v7300))
  t743 = (0xf * extract<7:0>(v7300))
  t744 = (0x10 * extract<7:0>(v7300))
  t745 = (0x11 * extract<7:0>(v7300))
  t746 = (0x12 * extract<7:0>(v7300))
  t747 = (0x13 * extract<7:0>(v7300))
  t748 = (0x14 * extract<7:0>(v7300))
  t749 = (0x15 * extract<7:0>(v7300))
  t750 = (0x16 * extract<7:0>(v7300))
  t751 = (0x17 * extract<7:0>(v7300))
  t752 = (0x18 * extract<7:0>(v7300))
  t753 = (0x19 * extract<7:0>(v7300))
  t754 = (0x1a * extract<7:0>(v7300))
  t755 = (0x1b * extract<7:0>(v7300))
  t756 = (0x1c * extract<7:0>(v7300))
  t757 = (0x1d * extract<7:0>(v7300))
  t758 = (0x1e * extract<7:0>(v7300))
  t759 = (0x1f * extract<7:0>(v7300))
  t760 = (0x20 * extract<7:0>(v7300))
  t761 = (0x21 * extract<7:0>(v7300))
  t762 = (0x22 * extract<7:0>(v7300))
  t763 = (0x23 * extract<7:0>(v7300))
  t764 = (0x24 * extract<7:0>(v7300))
  t765 = (0x25 * extract<7:0>(v7300))
  t766 = (0x26 * extract<7:0>(v7300))
  t767 = (0x27 * extract<7:0>(v7300))
  t768 = (0x28 * extract<7:0>(v7300))
  t769 = (0x29 * extract<7:0>(v7300))
  t770 = (0x2a * extract<7:0>(v7300))
  t771 = (0x2b * extract<7:0>(v7300))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d2f9ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d63ecf: mov rbp, rsp
    rbp = v2770;

    // 0x180d63edd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d63ee8: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d63ef4: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d63efd: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d63f09: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d63f15: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d63f45: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d63f63: mov rcx, r13
    rcx = v2941;

    // 0x180d63f76: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180d63f86: add rdx, rax
    rdx = v2933;

    // 0x180d63f89: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x180d63f95: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d63f9d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d63fac: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180d63fb8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d63fc7: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180d63fcf: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180d63fe8: movzx r15d, byte ptr [rcx + rdx]
    r15 = t1;

    // 0x180d6401e: mov rsi, r15
    rsi = v3060;

    // 0x180d64021: xor rsi, r8
    rsi = t2;

    // 0x180d64024: imul rsi, r8
    rsi = t3;

    // 0x180d64028: mov rcx, rsi
    rcx = v3110;

    // 0x180d6402b: shr rcx, 0x3c
    rcx = t4;

    // 0x180d6402f: mov rdi, rsi
    rdi = v3110;

    // 0x180d64032: shr rdi, 0x20
    rdi = t5;

    // 0x180d64036: shr rdi, cl
    rdi = t6;

    // 0x180d64039: xor rdi, rsi
    rdi = t7;

    // 0x180d64046: mov r11, r15
    r11 = v3060;

    // 0x180d64049: xor r11, r9
    r11 = t8;

    // 0x180d6404c: imul r11, r9
    r11 = t9;

    // 0x180d64050: mov rcx, r11
    rcx = v3157;

    // 0x180d64053: shr rcx, 0x3c
    rcx = t10;

    // 0x180d64057: mov rsi, r11
    rsi = v3157;

    // 0x180d6405a: shr rsi, 0x20
    rsi = t11;

    // 0x180d6405e: shr rsi, cl
    rsi = t12;

    // 0x180d64061: imul rdi, r8
    rdi = t13;

    // 0x180d64065: xor rsi, r11
    rsi = t14;

    // 0x180d64068: imul rsi, r9
    rsi = t15;

    // 0x180d6406c: xor rdi, rsi
    rdi = t16;

    // 0x180d64079: mov r9, r15
    r9 = v3060;

    // 0x180d6407c: xor r9, r8
    r9 = t17;

    // 0x180d6407f: imul r9, r8
    r9 = t18;

    // 0x180d64083: mov rcx, r9
    rcx = v3219;

    // 0x180d64086: shr rcx, 0x3c
    rcx = t19;

    // 0x180d6408a: mov r11, r9
    r11 = v3219;

    // 0x180d6408d: shr r11, 0x20
    r11 = t20;

    // 0x180d64091: shr r11, cl
    r11 = t21;

    // 0x180d6409e: xor rcx, rdi
    rcx = t22;

    // 0x180d640a1: xor r11, r9
    r11 = t23;

    // 0x180d640a4: imul r11, r8
    r11 = t24;

    // 0x180d640a8: xor r11, rsi
    r11 = t25;

    // 0x180d640b5: xor rdi, r11
    rdi = t26;

    // 0x180d640b8: or rdi, rcx
    rdi = t27;

    // 0x180d640c5: mov r9, r15
    r9 = v3060;

    // 0x180d640c8: xor r9, r8
    r9 = t28;

    // 0x180d640cb: imul r9, r8
    r9 = t29;

    // 0x180d640cf: mov rcx, r9
    rcx = v3302;

    // 0x180d640d2: shr rcx, 0x3c
    rcx = t30;

    // 0x180d640d6: mov r11, r9
    r11 = v3302;

    // 0x180d640d9: shr r11, 0x20
    r11 = t31;

    // 0x180d640dd: shr r11, cl
    r11 = t32;

    // 0x180d640e0: xor r11, r9
    r11 = t33;

    // 0x180d640e3: imul r11, r8
    r11 = t34;

    // 0x180d640e7: xor r11, rsi
    r11 = t35;

    // 0x180d640f4: xor rcx, r11
    rcx = t36;

    // 0x180d640f7: or rcx, rdi
    rcx = t37;

    // 0x180d640fa: setne cl
    rcx = t38;

    // 0x180d640fd: mov esi, ecx
    rsi = t39;

    // 0x180d640ff: or sil, r10b
    rsi = t40;

    // 0x180d64102: lea edi, [rcx + r10]
    rdi = t41;

    // 0x180d6410a: mov r8d, edi
    r8 = t41;

    // 0x180d6410d: sub dil, sil
    rdi = t42;

    // 0x180d64110: and r8b, 7
    r8 = t43;

    // 0x180d64117: seta r9b
    r9 = t44;

    // 0x180d6411b: and dil, 7
    rdi = t42;

    // 0x180d64122: seta sil
    rsi = t45;

    // 0x180d64126: mov ecx, r9d
    rcx = t46;

    // 0x180d64129: sub cl, sil
    rcx = t47;

    // 0x180d6412c: mov r8d, ecx
    r8 = t48;

    // 0x180d6412f: shl cl, 3
    rcx = t49;

    // 0x180d64132: or cl, dil
    rcx = t49;

    // 0x180d64135: and r8b, 7
    r8 = t50;

    // 0x180d6413f: lea r11d, [r9 + rdi]
    r11 = t51;

    // 0x180d64143: and r11b, 7
    r11 = t52;

    // 0x180d64147: sete r14b
    r14 = t53;

    // 0x180d6414b: and r14b, r9b
    r14 = t54;

    // 0x180d64151: seta r8b
    r8 = t55;

    // 0x180d64155: add dil, sil
    rdi = t56;

    // 0x180d64158: neg dil
    rdi = t57;

    // 0x180d6415f: sete dil
    rdi = t58;

    // 0x180d64163: and dil, sil
    rdi = t59;

    // 0x180d64166: or dil, r8b
    rdi = t60;

    // 0x180d64169: sub r14b, dil
    r14 = t61;

    // 0x180d6416c: shl r14b, 6
    r14 = t62;

    // 0x180d64170: and cl, 0x3f
    rcx = t63;

    // 0x180d64173: or cl, r14b
    rcx = t64;

    // 0x180d64176: movzx ecx, cl
    rcx = t65;

    // 0x180d64183: mov rsi, rcx
    rsi = v3578;

    // 0x180d64186: mov r10, rcx
    r10 = v3578;

    // 0x180d64189: xor rsi, r8
    rsi = t66;

    // 0x180d6418c: imul rsi, r8
    rsi = t67;

    // 0x180d64190: mov rcx, rsi
    rcx = v3593;

    // 0x180d64193: shr rcx, 0x3c
    rcx = t68;

    // 0x180d64197: mov rdi, rsi
    rdi = v3593;

    // 0x180d6419a: shr rdi, 0x20
    rdi = t69;

    // 0x180d6419e: shr rdi, cl
    rdi = t70;

    // 0x180d641a1: xor rdi, rsi
    rdi = t71;

    // 0x180d641ae: mov r11, r10
    r11 = v3584;

    // 0x180d641b1: xor r11, r9
    r11 = t72;

    // 0x180d641b4: imul r11, r9
    r11 = t73;

    // 0x180d641b8: mov rcx, r11
    rcx = v3640;

    // 0x180d641bb: shr rcx, 0x3c
    rcx = t74;

    // 0x180d641bf: mov rsi, r11
    rsi = v3640;

    // 0x180d641c2: shr rsi, 0x20
    rsi = t75;

    // 0x180d641c6: shr rsi, cl
    rsi = t76;

    // 0x180d641c9: imul rdi, r8
    rdi = t77;

    // 0x180d641cd: xor rsi, r11
    rsi = t78;

    // 0x180d641d0: imul rsi, r9
    rsi = t79;

    // 0x180d641d4: xor rdi, rsi
    rdi = t80;

    // 0x180d641e1: mov r9, r10
    r9 = v3584;

    // 0x180d641e4: xor r9, r8
    r9 = t81;

    // 0x180d641e7: imul r9, r8
    r9 = t82;

    // 0x180d641eb: mov rcx, r9
    rcx = v3702;

    // 0x180d641ee: shr rcx, 0x3c
    rcx = t83;

    // 0x180d641f2: mov r11, r9
    r11 = v3702;

    // 0x180d641f5: shr r11, 0x20
    r11 = t84;

    // 0x180d641f9: shr r11, cl
    r11 = t85;

    // 0x180d64206: xor rcx, rdi
    rcx = t86;

    // 0x180d64209: mov r14, rcx
    r14 = v3733;

    // 0x180d64213: xor r11, r9
    r11 = t87;

    // 0x180d64216: imul r11, r8
    r11 = t88;

    // 0x180d6421a: xor r11, rsi
    r11 = t89;

    // 0x180d64227: xor rcx, r11
    rcx = t90;

    // 0x180d64230: or rcx, r14
    rcx = t91;

    // 0x180d64233: sete dil
    rdi = t92;

    // 0x180d64241: mov r9, r10
    r9 = v3584;

    // 0x180d64244: mov r14, r10
    r14 = v3584;

    // 0x180d6424e: xor r9, r8
    r9 = t93;

    // 0x180d64251: imul r9, r8
    r9 = t94;

    // 0x180d64255: mov rcx, r9
    rcx = v3831;

    // 0x180d64258: shr rcx, 0x3c
    rcx = t95;

    // 0x180d6425c: mov r11, r9
    r11 = v3831;

    // 0x180d6425f: shr r11, 0x20
    r11 = t96;

    // 0x180d64263: shr r11, cl
    r11 = t97;

    // 0x180d64266: xor r11, r9
    r11 = t98;

    // 0x180d64269: imul r11, r8
    r11 = t99;

    // 0x180d6426d: xor r11, rsi
    r11 = t100;

    // 0x180d6427a: xor rcx, r11
    rcx = t101;

    // 0x180d64289: sete cl
    rcx = t102;

    // 0x180d6428c: and ecx, edi
    rcx = t103;

    // 0x180d6428e: imul rdx, rcx
    rdx = t104;

    // 0x180d64292: mov rdi, rcx
    rdi = v3903;

    // 0x180d64298: mov rcx, r13
    rcx = v3916;

    // 0x180d6429b: sub rcx, rdx
    rcx = t105;

    // 0x180d6429e: add rdx, r12
    rdx = t106;

    // 0x180d642a1: mov r11, qword ptr [rbp - 0x20]
    r11 = v2907;

    // 0x180d642b7: mov rdx, qword ptr [rbp - 8]
    rdx = v2868;

    // 0x180d64308: imul r10, rdi
    r10 = t107;

    // 0x180d6430c: mov r9, r13
    r9 = v3916;

    // 0x180d6430f: sub r13, r10
    r13 = t108;

    // 0x180d64312: mov rcx, r12
    rcx = v3071;

    // 0x180d64315: add r10, r12
    r10 = t109;

    // 0x180d64318: imul rbx, rdi
    rbx = t110;

    // 0x180d6431c: mov r8, r9
    r8 = v4046;

    // 0x180d6431f: sub r8, rbx
    r8 = t111;

    // 0x180d64322: add rbx, r12
    rbx = t112;

    // 0x180d64329: imul rax, rdi
    rax = t113;

    // 0x180d6432d: mov rbx, rdi
    rbx = v3914;

    // 0x180d64334: add rcx, rax
    rcx = t114;

    // 0x180d6433b: sub r9, rax
    r9 = t115;

    // 0x180d6433e: mov r12, r9
    r12 = v4135;

    // 0x180d64349: mov rax, qword ptr [rbp - 0x50]
    rax = v2963;

    // 0x180d6434d: shr rax, cl
    rax = t116;

    // 0x180d6435e: mov rdx, r14
    rdx = v3811;

    // 0x180d64361: xor rdx, rax
    rdx = t117;

    // 0x180d64364: imul rdx, rax
    rdx = t118;

    // 0x180d64368: mov rcx, rdx
    rcx = v4193;

    // 0x180d6436b: shr rcx, 0x3c
    rcx = t119;

    // 0x180d6436f: mov r9, rdx
    r9 = v4193;

    // 0x180d64372: shr r9, 0x20
    r9 = t120;

    // 0x180d64376: shr r9, cl
    r9 = t121;

    // 0x180d64379: xor r9, rdx
    r9 = t122;

    // 0x180d6437c: imul r9, rax
    r9 = t123;

    // 0x180d64380: xor r9, rsi
    r9 = t124;

    // 0x180d6438d: mov r14, r15
    r14 = v3060;

    // 0x180d64390: xor r14, rsi
    r14 = t125;

    // 0x180d64393: imul r14, rsi
    r14 = t126;

    // 0x180d64397: mov rcx, r14
    rcx = v4251;

    // 0x180d6439a: shr rcx, 0x3c
    rcx = t127;

    // 0x180d6439e: mov rdx, r14
    rdx = v4251;

    // 0x180d643a1: shr rdx, 0x20
    rdx = t128;

    // 0x180d643a5: shr rdx, cl
    rdx = t129;

    // 0x180d643b2: add rdi, r9
    rdi = t130;

    // 0x180d643b5: xor rdx, r14
    rdx = t131;

    // 0x180d643b8: imul rdx, rsi
    rdx = t132;

    // 0x180d643c6: mov r9, r15
    r9 = v3060;

    // 0x180d643c9: xor r9, rsi
    r9 = t133;

    // 0x180d643cc: imul r9, rsi
    r9 = t134;

    // 0x180d643d0: mov rcx, r9
    rcx = v4312;

    // 0x180d643d3: shr rcx, 0x3c
    rcx = t135;

    // 0x180d643d7: mov r14, r9
    r14 = v4312;

    // 0x180d643da: shr r14, 0x20
    r14 = t136;

    // 0x180d643de: shr r14, cl
    r14 = t137;

    // 0x180d643e1: xor r14, r9
    r14 = t138;

    // 0x180d643e4: imul r14, rsi
    r14 = t139;

    // 0x180d643e8: xor r14, rdx
    r14 = t140;

    // 0x180d643f5: xor r9, r14
    r9 = t141;

    // 0x180d64402: mov rax, r15
    rax = v3060;

    // 0x180d64405: xor rax, rsi
    rax = t142;

    // 0x180d64408: imul rax, rsi
    rax = t143;

    // 0x180d6440c: mov rcx, rax
    rcx = v4379;

    // 0x180d6440f: shr rcx, 0x3c
    rcx = t144;

    // 0x180d64413: mov r14, rax
    r14 = v4379;

    // 0x180d64416: shr r14, 0x20
    r14 = t145;

    // 0x180d6441a: shr r14, cl
    r14 = t146;

    // 0x180d6441d: xor r14, rax
    r14 = t147;

    // 0x180d64420: imul r14, rsi
    r14 = t148;

    // 0x180d64424: xor r14, rdx
    r14 = t149;

    // 0x180d64431: xor rax, r14
    rax = t150;

    // 0x180d6444e: imul rdi, rbx
    rdi = t151;

    // 0x180d64454: or rax, r9
    rax = t152;

    // 0x180d6445e: sete sil
    rsi = t153;

    // 0x180d6446c: mov r9, r15
    r9 = v3060;

    // 0x180d64473: xor r9, rax
    r9 = t154;

    // 0x180d64476: imul r9, rax
    r9 = t155;

    // 0x180d6447a: mov rcx, r9
    rcx = v4522;

    // 0x180d6447d: shr rcx, 0x3c
    rcx = t156;

    // 0x180d64481: mov r14, r9
    r14 = v4522;

    // 0x180d64484: shr r14, 0x20
    r14 = t157;

    // 0x180d64488: shr r14, cl
    r14 = t158;

    // 0x180d6448b: xor r14, r9
    r14 = t159;

    // 0x180d6448e: imul r14, rax
    r14 = t160;

    // 0x180d64492: xor r14, rdx
    r14 = t161;

    // 0x180d6449f: xor rax, r14
    rax = t162;

    // 0x180d644ae: sete al
    rax = t163;

    // 0x180d644b1: and eax, esi
    rax = t164;

    // 0x180d644b3: mov r8, rax
    r8 = v4594;

    // 0x180d644c4: xor r15, rax
    r15 = t165;

    // 0x180d644c7: imul r15, rax
    r15 = t166;

    // 0x180d644cb: mov rcx, r15
    rcx = v4623;

    // 0x180d644ce: shr rcx, 0x3c
    rcx = t167;

    // 0x180d644d2: mov r9, r15
    r9 = v4623;

    // 0x180d644d5: shr r9, 0x20
    r9 = t168;

    // 0x180d644d9: shr r9, cl
    r9 = t169;

    // 0x180d644dc: xor r9, r15
    r9 = t170;

    // 0x180d644df: imul r9, rax
    r9 = t171;

    // 0x180d644e3: xor r9, rdx
    r9 = t172;

    // 0x180d644ed: mov rcx, r9
    rcx = v4663;

    // 0x180d644f0: sub rcx, rdi
    rcx = t173;

    // 0x180d644fd: add rdx, rcx
    rdx = t174;

    // 0x180d64500: imul rdx, r8
    rdx = t175;

    // 0x180d6450e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3042;

    // 0x180d64512: mov rsi, r15
    rsi = v4707;

    // 0x180d64515: xor rsi, rax
    rsi = v4705;

    // 0x180d6451c: mov rcx, rsi
    rcx = v4718;

    // 0x180d64523: mov r14, rsi
    r14 = v4718;

    // 0x180d6452d: add rdx, rdi
    rdx = t176;

    // 0x180d64541: mov rsi, r15
    rsi = v4707;

    // 0x180d64544: xor rsi, rax
    rsi = v4766;

    // 0x180d6454b: mov rcx, rsi
    rcx = v4777;

    // 0x180d64552: mov rdi, rsi
    rdi = v4777;

    // 0x180d6457d: mov rax, r15
    rax = v4707;

    // 0x180d64580: xor rax, r8
    rax = v4833;

    // 0x180d64587: mov rcx, rax
    rcx = v4844;

    // 0x180d6458e: mov rdi, rax
    rdi = v4844;

    // 0x180d645af: mov rbx, qword ptr [rbp - 8]
    rbx = v2868;

    // 0x180d645c6: sub r9, rdx
    r9 = t177;

    // 0x180d645de: mov rax, r15
    rax = v4707;

    // 0x180d645e1: xor rax, rdi
    rax = v4945;

    // 0x180d645e8: mov rcx, rax
    rcx = v4956;

    // 0x180d645ef: mov r8, rax
    r8 = v4956;

    // 0x180d645f9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3060;

    // 0x180d6462a: mov r10, rcx
    r10 = v5032;

    // 0x180d6463b: mov rsi, r15
    rsi = v4707;

    // 0x180d6463e: xor rsi, rax
    rsi = v5052;

    // 0x180d64645: mov rcx, rsi
    rcx = v5063;

    // 0x180d6464c: mov r8, rsi
    r8 = v5063;

    // 0x180d64660: sub r8, rdx
    r8 = t178;

    // 0x180d64663: sub r8, r9
    r8 = v5110;

    // 0x180d64670: add rdi, r8
    rdi = t179;

    // 0x180d64687: mov r11, rbx
    r11 = v4900;

    // 0x180d64698: mov r15, qword ptr [rbp - 0x30]
    r15 = v2988;

    // 0x180d6469c: mov rsi, r15
    rsi = v5163;

    // 0x180d6469f: xor rsi, rax
    rsi = t180;

    // 0x180d646a2: imul rsi, rax
    rsi = t181;

    // 0x180d646a6: mov rcx, rsi
    rcx = v5174;

    // 0x180d646a9: shr rcx, 0x3c
    rcx = t182;

    // 0x180d646ad: mov r14, rsi
    r14 = v5174;

    // 0x180d646b0: shr r14, 0x20
    r14 = t183;

    // 0x180d646b4: shr r14, cl
    r14 = t184;

    // 0x180d646b7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3016;

    // 0x180d646bb: mov r8, qword ptr [rbp - 0x28]
    r8 = v4080;

    // 0x180d646bf: mov r10, qword ptr [rbp - 0x98]
    r10 = v4439;

    // 0x180d646ca: xor r14, rsi
    r14 = t185;

    // 0x180d646cd: imul r14, rax
    r14 = t186;

    // 0x180d646db: mov rsi, r15
    rsi = v5163;

    // 0x180d646de: xor rsi, rax
    rsi = t187;

    // 0x180d646e1: imul rsi, rax
    rsi = t188;

    // 0x180d646e5: mov rcx, rsi
    rcx = v5242;

    // 0x180d646e8: shr rcx, 0x3c
    rcx = t189;

    // 0x180d646ec: mov r8, rsi
    r8 = v5242;

    // 0x180d646ef: shr r8, 0x20
    r8 = t190;

    // 0x180d646f3: shr r8, cl
    r8 = t191;

    // 0x180d646f6: xor r8, rsi
    r8 = t192;

    // 0x180d646f9: imul r8, rax
    r8 = t193;

    // 0x180d646fd: xor r8, r14
    r8 = t194;

    // 0x180d6470a: xor rsi, r8
    rsi = t195;

    // 0x180d64717: mov r10, r15
    r10 = v5163;

    // 0x180d6471a: xor r10, rax
    r10 = t196;

    // 0x180d6471d: imul r10, rax
    r10 = t197;

    // 0x180d64721: mov rcx, r10
    rcx = v5309;

    // 0x180d64724: shr rcx, 0x3c
    rcx = t198;

    // 0x180d64728: mov r8, r10
    r8 = v5309;

    // 0x180d6472b: shr r8, 0x20
    r8 = t199;

    // 0x180d6472f: shr r8, cl
    r8 = t200;

    // 0x180d64732: xor r8, r10
    r8 = t201;

    // 0x180d64735: imul r8, rax
    r8 = t202;

    // 0x180d64739: xor r8, r14
    r8 = t203;

    // 0x180d64746: mov r10, r15
    r10 = v5163;

    // 0x180d64749: xor r10, rax
    r10 = t204;

    // 0x180d6474c: imul r10, rax
    r10 = t205;

    // 0x180d64750: mov rcx, r10
    rcx = v5367;

    // 0x180d64753: shr rcx, 0x3c
    rcx = t206;

    // 0x180d64757: mov rbx, r10
    rbx = v5367;

    // 0x180d6475a: shr rbx, 0x20
    rbx = t207;

    // 0x180d6475e: shr rbx, cl
    rbx = t208;

    // 0x180d6476b: xor rcx, r8
    rcx = t209;

    // 0x180d6476e: or rcx, rsi
    rcx = t210;

    // 0x180d64771: xor rbx, r10
    rbx = t211;

    // 0x180d64774: imul rbx, rax
    rbx = t212;

    // 0x180d64778: xor rbx, r14
    rbx = t213;

    // 0x180d64785: xor rax, rbx
    rax = t214;

    // 0x180d64792: lea rsi, [r8 + rdx]
    rsi = v4747;

    // 0x180d64796: neg rsi
    rsi = t215;

    // 0x180d647a7: or rax, rcx
    rax = t216;

    // 0x180d647aa: sete bl
    rbx = t217;

    // 0x180d647b7: mov r10, r15
    r10 = v5163;

    // 0x180d647ba: xor r10, rax
    r10 = t218;

    // 0x180d647bd: imul r10, rax
    r10 = t219;

    // 0x180d647c1: mov rcx, r10
    rcx = v5504;

    // 0x180d647c4: shr rcx, 0x3c
    rcx = t220;

    // 0x180d647c8: mov r15, r10
    r15 = v5504;

    // 0x180d647cb: shr r15, 0x20
    r15 = t221;

    // 0x180d647cf: shr r15, cl
    r15 = t222;

    // 0x180d647d2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4164;

    // 0x180d647d6: mov r13, qword ptr [rbp - 0x10]
    r13 = v4116;

    // 0x180d647da: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4454;

    // 0x180d647e8: xor r15, r10
    r15 = t223;

    // 0x180d647eb: imul r15, rax
    r15 = t224;

    // 0x180d647ef: xor r15, r14
    r15 = t225;

    // 0x180d647f2: mov rax, r15
    rax = v5568;

    // 0x180d647f5: sub rax, rdx
    rax = t226;

    // 0x180d647f8: sub rax, r9
    rax = v5577;

    // 0x180d647fb: sub rax, rdi
    rax = v5585;

    // 0x180d647fe: sub rax, rsi
    rax = v5593;

    // 0x180d6480b: add rcx, rax
    rcx = t227;

    // 0x180d6480e: add rdx, qword ptr [rbp - 0x90]
    rdx = t228;

    // 0x180d64815: add rdx, r8
    rdx = v5619;

    // 0x180d64818: add rdx, rsi
    rdx = v5627;

    // 0x180d64825: add rax, rdx
    rax = t229;

    // 0x180d64828: mov rdi, r12
    rdi = v5550;

    // 0x180d64833: add rax, rcx
    rax = v5645;

    // 0x180d64836: mov r8, rax
    r8 = v5670;

    // 0x180d6483d: mov rsi, qword ptr [rbp - 8]
    rsi = v2868;

    // 0x180d64849: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2816;

    // 0x180d64850: mov r14, rdx
    r14 = v5710;

    // 0x180d64853: shr r14, cl
    r14 = t230;

    // 0x180d64856: mov rax, rdx
    rax = v5710;

    // 0x180d64859: mov r11, rdx
    r11 = v5710;

    // 0x180d6485c: sub rax, r14
    rax = t231;

    // 0x180d6485f: mov r13, qword ptr [rbp - 0x20]
    r13 = v5032;

    // 0x180d64863: or r13, qword ptr [rbp - 0x70]
    r13 = v4904;

    // 0x180d64867: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x180d6486b: mov r12, qword ptr [rbp - 0x18]
    r12 = v5460;

    // 0x180d6486f: or r12, rdi
    r12 = v5653;

    // 0x180d64872: mov rcx, r13
    rcx = v5735;

    // 0x180d64875: or rcx, r12
    rcx = v5746;

    // 0x180d64878: mov r9, rcx
    r9 = v5755;

    // 0x180d64881: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4571;

    // 0x180d64888: or rdx, qword ptr [rbp - 0xb0]
    rdx = t232;

    // 0x180d6488f: setne cl
    rcx = t233;

    // 0x180d64892: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3880;

    // 0x180d64899: or rdx, qword ptr [rbp - 0xc0]
    rdx = t234;

    // 0x180d648a2: or rdx, qword ptr [rbp - 0x38]
    rdx = t235;

    // 0x180d648a6: setne dil
    rdi = t236;

    // 0x180d648aa: and ecx, edi
    rcx = t237;

    // 0x180d648af: or rcx, r9
    rcx = v5819;

    // 0x180d648b2: imul rax, rcx
    rax = t238;

    // 0x180d648b6: add rax, r14
    rax = t239;

    // 0x180d648c7: mov rdx, rsi
    rdx = v5691;

    // 0x180d648da: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3029;

    // 0x180d648e1: xor rdi, rsi
    rdi = t240;

    // 0x180d648e4: mov rax, qword ptr [rbp - 0x40]
    rax = v2829;

    // 0x180d648e8: sub rax, rdi
    rax = t241;

    // 0x180d648eb: imul rax, rcx
    rax = t242;

    // 0x180d648ef: add rax, rdi
    rax = t243;

    // 0x180d64903: mov rcx, rax
    rcx = v5932;

    // 0x180d6490a: mov rax, rdx
    rax = v5869;

    // 0x180d64928: mov r9, qword ptr [rbp - 0x50]
    r9 = v2963;

    // 0x180d6492c: and r9d, eax
    r9 = t244;

    // 0x180d64940: mov rax, rsi
    rax = v5888;

    // 0x180d64943: xor rbx, rsi
    rbx = t245;

    // 0x180d64946: sub r9, rbx
    r9 = t246;

    // 0x180d64949: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3914;

    // 0x180d6494d: or rdi, qword ptr [rbp - 0x48]
    rdi = t247;

    // 0x180d64951: imul r9, rdi
    r9 = t248;

    // 0x180d64955: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2855;

    // 0x180d6495c: sub rcx, rbx
    rcx = t249;

    // 0x180d6495f: sub rcx, r9
    rcx = t250;

    // 0x180d6496f: xor rsi, rax
    rsi = t251;

    // 0x180d64972: sub rsi, rbx
    rsi = t252;

    // 0x180d64975: mov r8, rsi
    r8 = v6085;

    // 0x180d64978: sub r8, r9
    r8 = t253;

    // 0x180d6497b: add r9, rbx
    r9 = t254;

    // 0x180d64982: add r9, rcx
    r9 = v6103;

    // 0x180d64985: sub r8, rcx
    r8 = v6095;

    // 0x180d6498c: add r8, r9
    r8 = v6115;

    // 0x180d6498f: mov r10, r11
    r10 = v5723;

    // 0x180d64992: mov r9, r11
    r9 = v5723;

    // 0x180d64995: shr r9, 0x21
    r9 = t255;

    // 0x180d6499e: mov edx, r9d
    rdx = t256;

    // 0x180d649a1: or edx, ecx
    rdx = t257;

    // 0x180d649a3: lea rcx, [r11 - 1]
    rcx = t258;

    // 0x180d649b1: and rcx, r11
    rcx = t259;

    // 0x180d649b9: setne al
    rax = t260;

    // 0x180d649bc: add eax, r9d
    rax = t261;

    // 0x180d649bf: and r10, r11
    r10 = t262;

    // 0x180d649c5: sbb eax, edx
    rax = t263;

    // 0x180d649c7: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x180d649d4: add eax, edx
    rax = t264;

    // 0x180d649d6: shl rax, 0x21
    rax = t265;

    // 0x180d649da: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2963;

    // 0x180d649de: sub r10, rdx
    r10 = t266;

    // 0x180d649e1: add r10, rax
    r10 = t267;

    // 0x180d649e4: imul r10, rdi
    r10 = t268;

    // 0x180d649e8: mov rax, qword ptr [rbp - 0xf0]
    rax = v2920;

    // 0x180d649ef: sub rax, rdx
    rax = t269;

    // 0x180d649f2: sub rax, r10
    rax = t270;

    // 0x180d649f9: add rax, r10
    rax = v6277;

    // 0x180d649fc: add rdx, rax
    rdx = t271;

    // 0x180d649ff: neg rax
    rax = t272;

    // 0x180d64a06: add rax, rdx
    rax = v6311;

    // 0x180d64a17: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3003;

    // 0x180d64a1e: mov rax, rdx
    rax = v6352;

    // 0x180d64a21: and rax, rcx
    rax = t273;

    // 0x180d64a24: add rax, qword ptr [rbp - 0x68]
    rax = t274;

    // 0x180d64a28: sub r14, rax
    r14 = t275;

    // 0x180d64a2b: imul r14, rdi
    r14 = t276;

    // 0x180d64a2f: sub rdx, rax
    rdx = t277;

    // 0x180d64a32: add rax, r14
    rax = t278;

    // 0x180d64a35: sub rdx, r14
    rdx = t279;

    // 0x180d64a3d: add rdx, rax
    rdx = v6391;

    // 0x180d64a47: mov r14, r9
    r14 = v6228;

    // 0x180d64a4a: mov r10, qword ptr [rbp - 0x88]
    r10 = v3029;

    // 0x180d64a51: sub r10, rbx
    r10 = t280;

    // 0x180d64a54: or r13, qword ptr [rbp - 0x48]
    r13 = v4594;

    // 0x180d64a58: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4164;

    // 0x180d64a5c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5932;

    // 0x180d64a60: sub rdi, r9
    rdi = t281;

    // 0x180d64a6d: add rdi, r12
    rdi = t282;

    // 0x180d64a70: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3914;

    // 0x180d64a74: imul rdi, rdx
    rdi = t283;

    // 0x180d64a82: imul r8, rdx
    r8 = t284;

    // 0x180d64a90: imul rax, rdx
    rax = t285;

    // 0x180d64a94: or rdx, r13
    rdx = t286;

    // 0x180d64a97: imul rdx, r10
    rdx = t287;

    // 0x180d64a9b: add rbx, rdx
    rbx = t288;

    // 0x180d64a9e: sub rsi, rdx
    rsi = t289;

    // 0x180d64aa1: sub r10, rdx
    r10 = t290;

    // 0x180d64aa4: mov rdx, r10
    rdx = v6516;

    // 0x180d64aa7: mov r11, qword ptr [rbp - 0x18]
    r11 = v5460;

    // 0x180d64aaf: add rbx, rsi
    rbx = v6500;

    // 0x180d64ab2: sub rdx, rsi
    rdx = v6524;

    // 0x180d64ab5: mov r10, qword ptr [rbp - 0x28]
    r10 = v5550;

    // 0x180d64abd: add rdx, rbx
    rdx = v6532;

    // 0x180d64ac7: add r9, rdi
    r9 = t291;

    // 0x180d64aca: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3042;

    // 0x180d64ace: sub rsi, r9
    rsi = t292;

    // 0x180d64ad1: mov rdx, r9
    rdx = v6573;

    // 0x180d64ad4: add rsi, r12
    rsi = t293;

    // 0x180d64ad7: mov r9, qword ptr [rbp - 0x40]
    r9 = v5956;

    // 0x180d64adb: sub r9, rdx
    r9 = t294;

    // 0x180d64ade: imul r13, rsi
    r13 = t295;

    // 0x180d64ae2: sub r9, r13
    r9 = t296;

    // 0x180d64aef: add rdx, r9
    rdx = t297;

    // 0x180d64af2: add rdi, qword ptr [rbp - 8]
    rdi = t298;

    // 0x180d64af6: sub rsi, r13
    rsi = t299;

    // 0x180d64af9: add rdi, r13
    rdi = t300;

    // 0x180d64b00: sub rsi, rdx
    rsi = v6641;

    // 0x180d64b03: add rdi, rdx
    rdi = v6649;

    // 0x180d64b0a: add rdi, rsi
    rdi = v6669;

    // 0x180d64b14: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3044;

    // 0x180d64b1b: and rcx, rdx
    rcx = t301;

    // 0x180d64b1e: add rcx, qword ptr [rbp - 0xd0]
    rcx = t302;

    // 0x180d64b25: sub rdx, rcx
    rdx = t303;

    // 0x180d64b2d: add rdx, rcx
    rdx = v6709;

    // 0x180d64b41: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4663;

    // 0x180d64b48: sub rcx, rsi
    rcx = t304;

    // 0x180d64b4b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4904;

    // 0x180d64b53: sub r15, rsi
    r15 = t305;

    // 0x180d64b56: sub r15, rcx
    r15 = v6766;

    // 0x180d64b63: add rdx, r15
    rdx = t306;

    // 0x180d64b66: add rsi, qword ptr [rbp - 0x90]
    rsi = t307;

    // 0x180d64b6d: add rsi, rcx
    rsi = v6792;

    // 0x180d64b7a: add rcx, rsi
    rcx = t308;

    // 0x180d64b81: add rcx, rdx
    rcx = v6810;

    // 0x180d64b8b: add r8, qword ptr [rbp - 0x100]
    r8 = t309;

    // 0x180d64b9c: lea rdx, [rax + rcx]
    rdx = t310;

    // 0x180d64ba0: imul rdx, qword ptr [rbp - 0x48]
    rdx = t311;

    // 0x180d64ba5: sub rax, rdx
    rax = t312;

    // 0x180d64bb2: add rsi, rax
    rsi = t313;

    // 0x180d64bb9: sub rax, rsi
    rax = v6857;

    // 0x180d64bc6: add rdi, rax
    rdi = t314;

    // 0x180d64bce: sub rax, rdi
    rax = v6879;

    // 0x180d64bd1: mov r9, r11
    r9 = v6526;

    // 0x180d64bd8: sub rax, r9
    rax = v6901;

    // 0x180d64bdb: add rax, rcx
    rax = t315;

    // 0x180d64be2: add rdx, r8
    rdx = t316;

    // 0x180d64be5: add rdx, rsi
    rdx = v6935;

    // 0x180d64be8: add rdx, rdi
    rdx = v6943;

    // 0x180d64beb: add rdx, r9
    rdx = v6951;

    // 0x180d64bee: add rdx, rax
    rdx = v6959;

    // 0x180d64bfb: add rax, rdx
    rax = t317;

    // 0x180d64bfe: add rax, qword ptr [rbp - 0x30]
    rax = t318;

    // 0x180d64c02: mov r12, r14
    r12 = v6430;

    // 0x180d64c0c: pop rbp
    rbp = v2057;

    // 0x180394404: mov rsp, r12
    rsp = v6993;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5848;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5911;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6135;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6331;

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
    r9 = v6411;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6554;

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
    rax = v6681;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6729;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v7035;

    // 0x18019f210: mov r8, rcx
    r8 = v7035;

    // 0x18019f213: imul r8, rax
    r8 = t319;

    // 0x18019f217: mov r14, r8
    r14 = v7173;

    // 0x18019f21a: shr r14, 0x20
    r14 = t320;

    // 0x18019f21e: mov rcx, r8
    rcx = v7173;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t321;

    // 0x18019f225: shr r14, cl
    r14 = t322;

    // 0x18019f228: mov rsi, rdx
    rsi = v7037;

    // 0x18019f22b: xor r14, r8
    r14 = t323;

    // 0x18019f22e: imul r14, rax
    r14 = t324;

    // 0x18019f232: xor r14, rdi
    r14 = t325;

    // 0x18019f23f: imul rax, r14
    rax = t326;

    // 0x18019f24a: neg rax
    rax = t327;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t328;

    // 0x18019f266: neg rax
    rax = t329;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t330;

    // 0x18019f282: neg rax
    rax = t331;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t332;

    // 0x18019f2a1: xor r8, rdi
    r8 = t333;

    // 0x18019f2a4: xor r8, rax
    r8 = t334;

    // 0x18019f2b1: imul rax, r14
    rax = t335;

    // 0x18019f2bc: sub r9, rax
    r9 = t336;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee7f = t344;
    *(uint8_t*)0x7fff001fee7e = t345;
    *(uint8_t*)0x7fff001fee7d = t346;
    *(uint8_t*)0x7fff001fee7c = t347;
    *(uint8_t*)0x7fff001fee7b = t348;
    *(uint8_t*)0x7fff001fee7a = t349;
    *(uint8_t*)0x7fff001fee79 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001feebf = t358;
    *(uint8_t*)0x7fff001feebe = t359;
    *(uint8_t*)0x7fff001feebd = t360;
    *(uint8_t*)0x7fff001feebc = t361;
    *(uint8_t*)0x7fff001feebb = t362;
    *(uint8_t*)0x7fff001feeba = t363;
    *(uint8_t*)0x7fff001feeb9 = t364;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t365;
    *(uint8_t*)0x7fff001feec6 = t366;
    *(uint8_t*)0x7fff001feec5 = t367;
    *(uint8_t*)0x7fff001feec4 = t368;
    *(uint8_t*)0x7fff001feec3 = t369;
    *(uint8_t*)0x7fff001feec2 = t370;
    *(uint8_t*)0x7fff001feec1 = t371;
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
    *(uint8_t*)0x7fff001feee7 = t372;
    *(uint8_t*)0x7fff001feee6 = t373;
    *(uint8_t*)0x7fff001feee5 = t374;
    *(uint8_t*)0x7fff001feee4 = t375;
    *(uint8_t*)0x7fff001feee3 = t376;
    *(uint8_t*)0x7fff001feee2 = t377;
    *(uint8_t*)0x7fff001feee1 = t378;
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
    *(uint8_t*)0x7fff001feeff = t379;
    *(uint8_t*)0x7fff001feefe = t380;
    *(uint8_t*)0x7fff001feefd = t381;
    *(uint8_t*)0x7fff001feefc = t382;
    *(uint8_t*)0x7fff001feefb = t383;
    *(uint8_t*)0x7fff001feefa = t384;
    *(uint8_t*)0x7fff001feef9 = t385;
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
    *(uint8_t*)0x7fff001fef0f = t386;
    *(uint8_t*)0x7fff001fef0e = t387;
    *(uint8_t*)0x7fff001fef0d = t388;
    *(uint8_t*)0x7fff001fef0c = t389;
    *(uint8_t*)0x7fff001fef0b = t390;
    *(uint8_t*)0x7fff001fef0a = t391;
    *(uint8_t*)0x7fff001fef09 = t392;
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
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef7f = t407;
    *(uint8_t*)0x7fff001fef7e = t408;
    *(uint8_t*)0x7fff001fef7d = t409;
    *(uint8_t*)0x7fff001fef7c = t410;
    *(uint8_t*)0x7fff001fef7b = t411;
    *(uint8_t*)0x7fff001fef7a = t412;
    *(uint8_t*)0x7fff001fef79 = t413;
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
    *(uint8_t*)0x7fff001fefbf = t414;
    *(uint8_t*)0x7fff001fefbe = t415;
    *(uint8_t*)0x7fff001fefbd = t416;
    *(uint8_t*)0x7fff001fefbc = t417;
    *(uint8_t*)0x7fff001fefbb = t418;
    *(uint8_t*)0x7fff001fefba = t419;
    *(uint8_t*)0x7fff001fefb9 = t420;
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

    // 0x1803c19ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d2f9cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d2f9dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d63ece: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d63ed9: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x180d63ee1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc4;
    *(uint8_t*)0x7fff001feda6 = 0x76;
    *(uint8_t*)0x7fff001feda5 = 0xea;
    *(uint8_t*)0x7fff001feda4 = 0x35;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xb9;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v2803;

    // 0x180d63eed: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t421;
    *(uint8_t*)0x7fff001fed5e = t422;
    *(uint8_t*)0x7fff001fed5d = t423;
    *(uint8_t*)0x7fff001fed5c = t424;
    *(uint8_t*)0x7fff001fed5b = t425;
    *(uint8_t*)0x7fff001fed5a = t426;
    *(uint8_t*)0x7fff001fed59 = t427;
    *(uint64_t*)0x7fff001fed58 = v2816;

    // 0x180d63ef9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t428;
    *(uint8_t*)0x7fff001fedf6 = t429;
    *(uint8_t*)0x7fff001fedf5 = t430;
    *(uint8_t*)0x7fff001fedf4 = t431;
    *(uint8_t*)0x7fff001fedf3 = t432;
    *(uint8_t*)0x7fff001fedf2 = t433;
    *(uint8_t*)0x7fff001fedf1 = t434;
    *(uint64_t*)0x7fff001fedf0 = v2829;

    // 0x180d63f02: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2842;

    // 0x180d63f0e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t435;
    *(uint8_t*)0x7fff001fed56 = t436;
    *(uint8_t*)0x7fff001fed55 = t437;
    *(uint8_t*)0x7fff001fed54 = t438;
    *(uint8_t*)0x7fff001fed53 = t439;
    *(uint8_t*)0x7fff001fed52 = t440;
    *(uint8_t*)0x7fff001fed51 = t441;
    *(uint64_t*)0x7fff001fed50 = v2855;

    // 0x180d63f36: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff71f826800023b2;

    // 0x180d63f39: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2868;

    // 0x180d63f41: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x180d63f4d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t442;
    *(uint8_t*)0x7fff001fed46 = t443;
    *(uint8_t*)0x7fff001fed45 = t444;
    *(uint8_t*)0x7fff001fed44 = t445;
    *(uint8_t*)0x7fff001fed43 = t446;
    *(uint8_t*)0x7fff001fed42 = t447;
    *(uint8_t*)0x7fff001fed41 = t448;
    *(uint64_t*)0x7fff001fed40 = v2920;

    // 0x180d63f7e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v2963;

    // 0x180d63f91: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t456;
    *(uint8_t*)0x7fff001fee06 = t457;
    *(uint8_t*)0x7fff001fee05 = t458;
    *(uint8_t*)0x7fff001fee04 = t459;
    *(uint8_t*)0x7fff001fee03 = t460;
    *(uint8_t*)0x7fff001fee02 = t461;
    *(uint8_t*)0x7fff001fee01 = t462;
    *(uint64_t*)0x7fff001fee00 = v2988;

    // 0x180d63fa5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v3003;

    // 0x180d63fb4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t470;
    *(uint8_t*)0x7fff001fee1e = t471;
    *(uint8_t*)0x7fff001fee1d = t472;
    *(uint8_t*)0x7fff001fee1c = t473;
    *(uint8_t*)0x7fff001fee1b = t474;
    *(uint8_t*)0x7fff001fee1a = t475;
    *(uint8_t*)0x7fff001fee19 = t476;
    *(uint64_t*)0x7fff001fee18 = v3016;

    // 0x180d63fc0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t477;
    *(uint8_t*)0x7fff001fedae = t478;
    *(uint8_t*)0x7fff001fedad = t479;
    *(uint8_t*)0x7fff001fedac = t480;
    *(uint8_t*)0x7fff001fedab = t481;
    *(uint8_t*)0x7fff001fedaa = t482;
    *(uint8_t*)0x7fff001feda9 = t483;
    *(uint64_t*)0x7fff001feda8 = v3029;

    // 0x180d63fd7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t484;
    *(uint8_t*)0x7fff001fed3e = t485;
    *(uint8_t*)0x7fff001fed3d = t486;
    *(uint8_t*)0x7fff001fed3c = t487;
    *(uint8_t*)0x7fff001fed3b = t488;
    *(uint8_t*)0x7fff001fed3a = t489;
    *(uint8_t*)0x7fff001fed39 = t490;
    *(uint64_t*)0x7fff001fed38 = v3044;

    // 0x180d63fe8: movzx r15d, byte ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t491;

    // 0x180d640fd: mov esi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x180d64102: lea edi, [rcx + r10]
    *(bytes<0>*)<sym> = t492;

    // 0x180d64106: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3042;

    // 0x180d64114: cmp cl, r8b
    *(bytes<0>*)<sym> = t493;

    // 0x180d6411f: cmp dil, r8b
    *(bytes<0>*)<sym> = t494;

    // 0x180d64126: mov ecx, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x180d6412c: mov r8d, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x180d6413f: lea r11d, [r9 + rdi]
    *(bytes<0>*)<sym> = t495;

    // 0x180d6414e: cmp r8b, r11b
    *(bytes<0>*)<sym> = t497;

    // 0x180d6415b: test dil, 7
    *(bytes<0>*)<sym> = t498;

    // 0x180d64176: movzx ecx, cl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x180d6420c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t501;
    *(uint8_t*)0x7fff001fed76 = t502;
    *(uint8_t*)0x7fff001fed75 = t503;
    *(uint8_t*)0x7fff001fed74 = t504;
    *(uint8_t*)0x7fff001fed73 = t505;
    *(uint8_t*)0x7fff001fed72 = t506;
    *(uint8_t*)0x7fff001fed71 = t507;
    *(uint64_t*)0x7fff001fed70 = v3733;

    // 0x180d6422a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t508;
    *(uint8_t*)0x7fff001fedfe = t509;
    *(uint8_t*)0x7fff001fedfd = t510;
    *(uint8_t*)0x7fff001fedfc = t511;
    *(uint8_t*)0x7fff001fedfb = t512;
    *(uint8_t*)0x7fff001fedfa = t513;
    *(uint8_t*)0x7fff001fedf9 = t514;
    *(uint64_t*)0x7fff001fedf8 = v3773;

    // 0x180d64247: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t515;
    *(uint8_t*)0x7fff001fed66 = t516;
    *(uint8_t*)0x7fff001fed65 = t517;
    *(uint8_t*)0x7fff001fed64 = t518;
    *(uint8_t*)0x7fff001fed63 = t519;
    *(uint8_t*)0x7fff001fed62 = t520;
    *(uint8_t*)0x7fff001fed61 = t521;
    *(uint64_t*)0x7fff001fed60 = v3584;

    // 0x180d6427d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t522;
    *(uint8_t*)0x7fff001fed7e = t523;
    *(uint8_t*)0x7fff001fed7d = t524;
    *(uint8_t*)0x7fff001fed7c = t525;
    *(uint8_t*)0x7fff001fed7b = t526;
    *(uint8_t*)0x7fff001fed7a = t527;
    *(uint8_t*)0x7fff001fed79 = t528;
    *(uint64_t*)0x7fff001fed78 = v3880;

    // 0x180d6428c: and ecx, edi
    *(bytes<0>*)<sym> = t529;

    // 0x180d642a9: mov qword ptr [rcx + rdx], rbx
    *(uint8_t*)0x7fff001fed2f = t456;
    *(uint8_t*)0x7fff001fed2e = t457;
    *(uint8_t*)0x7fff001fed2d = t458;
    *(uint8_t*)0x7fff001fed2c = t459;
    *(uint8_t*)0x7fff001fed2b = t460;
    *(uint8_t*)0x7fff001fed2a = t461;
    *(uint8_t*)0x7fff001fed29 = t462;
    *(uint64_t*)0x7fff001fed28 = v2988;

    // 0x180d64325: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t530;
    *(uint8_t*)0x7fff001fee0e = t531;
    *(uint8_t*)0x7fff001fee0d = t532;
    *(uint8_t*)0x7fff001fee0c = t533;
    *(uint8_t*)0x7fff001fee0b = t534;
    *(uint8_t*)0x7fff001fee0a = t535;
    *(uint8_t*)0x7fff001fee09 = t536;
    *(uint64_t*)0x7fff001fee08 = v4080;

    // 0x180d64330: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t537;
    *(uint8_t*)0x7fff001fedbe = t538;
    *(uint8_t*)0x7fff001fedbd = t539;
    *(uint8_t*)0x7fff001fedbc = t540;
    *(uint8_t*)0x7fff001fedbb = t541;
    *(uint8_t*)0x7fff001fedba = t542;
    *(uint8_t*)0x7fff001fedb9 = t543;
    *(uint64_t*)0x7fff001fedb8 = v3914;

    // 0x180d64337: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t544;
    *(uint8_t*)0x7fff001fee26 = t545;
    *(uint8_t*)0x7fff001fee25 = t546;
    *(uint8_t*)0x7fff001fee24 = t547;
    *(uint8_t*)0x7fff001fee23 = t548;
    *(uint8_t*)0x7fff001fee22 = t549;
    *(uint8_t*)0x7fff001fee21 = t550;
    *(uint64_t*)0x7fff001fee20 = v4116;

    // 0x180d64350: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t551;
    *(uint8_t*)0x7fff001fedb6 = t552;
    *(uint8_t*)0x7fff001fedb5 = t553;
    *(uint8_t*)0x7fff001fedb4 = t554;
    *(uint8_t*)0x7fff001fedb3 = t555;
    *(uint8_t*)0x7fff001fedb2 = t556;
    *(uint8_t*)0x7fff001fedb1 = t557;
    *(uint64_t*)0x7fff001fedb0 = v4164;

    // 0x180d6443c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4439;

    // 0x180d64447: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4454;

    // 0x180d64457: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t558;
    *(uint8_t*)0x7fff001fed86 = t559;
    *(uint8_t*)0x7fff001fed85 = t560;
    *(uint8_t*)0x7fff001fed84 = t561;
    *(uint8_t*)0x7fff001fed83 = t562;
    *(uint8_t*)0x7fff001fed82 = t563;
    *(uint8_t*)0x7fff001fed81 = t564;
    *(uint64_t*)0x7fff001fed80 = v4480;

    // 0x180d6446f: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t565;
    *(uint8_t*)0x7fff001fedce = t566;
    *(uint8_t*)0x7fff001fedcd = t567;
    *(uint8_t*)0x7fff001fedcc = t568;
    *(uint8_t*)0x7fff001fedcb = t569;
    *(uint8_t*)0x7fff001fedca = t570;
    *(uint8_t*)0x7fff001fedc9 = t571;
    *(uint64_t*)0x7fff001fedc8 = v3060;

    // 0x180d644a2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t572;
    *(uint8_t*)0x7fff001fed8e = t573;
    *(uint8_t*)0x7fff001fed8d = t574;
    *(uint8_t*)0x7fff001fed8c = t575;
    *(uint8_t*)0x7fff001fed8b = t576;
    *(uint8_t*)0x7fff001fed8a = t577;
    *(uint8_t*)0x7fff001fed89 = t578;
    *(uint64_t*)0x7fff001fed88 = v4571;

    // 0x180d644b1: and eax, esi
    *(bytes<0>*)<sym> = t579;

    // 0x180d644b6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t580;
    *(uint8_t*)0x7fff001fedee = t581;
    *(uint8_t*)0x7fff001feded = t582;
    *(uint8_t*)0x7fff001fedec = t583;
    *(uint8_t*)0x7fff001fedeb = t584;
    *(uint8_t*)0x7fff001fedea = t585;
    *(uint8_t*)0x7fff001fede9 = t586;
    *(uint64_t*)0x7fff001fede8 = v4594;

    // 0x180d644e6: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t587;
    *(uint8_t*)0x7fff001fed6e = t588;
    *(uint8_t*)0x7fff001fed6d = t589;
    *(uint8_t*)0x7fff001fed6c = t590;
    *(uint8_t*)0x7fff001fed6b = t591;
    *(uint8_t*)0x7fff001fed6a = t592;
    *(uint8_t*)0x7fff001fed69 = t593;
    *(uint64_t*)0x7fff001fed68 = v4663;

    // 0x180d645b8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4904;

    // 0x180d64619: cmp r8, rax
    *(bytes<0>*)<sym> = 0x65ac7271153a91b5;

    // 0x180d6462d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5032;

    // 0x180d64684: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc48a8a812f101f78;

    // 0x180d646c6: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001fed2f = t594;
    *(uint8_t*)0x7fff001fed2e = t595;
    *(uint8_t*)0x7fff001fed2d = t596;
    *(uint8_t*)0x7fff001fed2c = t597;
    *(uint8_t*)0x7fff001fed2b = t598;
    *(uint8_t*)0x7fff001fed2a = t599;
    *(uint8_t*)0x7fff001fed29 = t600;
    *(uint64_t*)0x7fff001fed28 = v5203;

    // 0x180d6479d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5460;

    // 0x180d647e1: mov qword ptr [r11 + r13], rcx
    *(uint8_t*)0x7fff001fed2f = t601;
    *(uint8_t*)0x7fff001fed2e = t602;
    *(uint8_t*)0x7fff001fed2d = t603;
    *(uint8_t*)0x7fff001fed2c = t604;
    *(uint8_t*)0x7fff001fed2b = t605;
    *(uint8_t*)0x7fff001fed2a = t606;
    *(uint8_t*)0x7fff001fed29 = t607;
    *(uint64_t*)0x7fff001fed28 = v5533;

    // 0x180d6482b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5550;

    // 0x180d64839: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t608;
    *(uint8_t*)0x7fff001fee06 = t609;
    *(uint8_t*)0x7fff001fee05 = t610;
    *(uint8_t*)0x7fff001fee04 = t611;
    *(uint8_t*)0x7fff001fee03 = t612;
    *(uint8_t*)0x7fff001fee02 = t613;
    *(uint8_t*)0x7fff001fee01 = t614;
    *(uint64_t*)0x7fff001fee00 = v5670;

    // 0x180d6487b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5755;

    // 0x180d648aa: and ecx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x180d648ac: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = t616;
    *(uint8_t*)0x7fff001fee46 = t617;
    *(uint8_t*)0x7fff001fee45 = t618;
    *(uint8_t*)0x7fff001fee44 = t619;
    *(uint8_t*)0x7fff001fee43 = t620;
    *(uint8_t*)0x7fff001fee42 = t621;
    *(uint8_t*)0x7fff001fee41 = t622;
    *(uint64_t*)0x7fff001fee40 = v5678;

    // 0x180d648b9: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t623;
    *(uint8_t*)0x7fff001fee4e = t624;
    *(uint8_t*)0x7fff001fee4d = t625;
    *(uint8_t*)0x7fff001fee4c = t626;
    *(uint8_t*)0x7fff001fee4b = t627;
    *(uint8_t*)0x7fff001fee4a = t628;
    *(uint8_t*)0x7fff001fee49 = t629;
    *(uint64_t*)0x7fff001fee48 = v5848;

    // 0x180d648f2: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t630;
    *(uint8_t*)0x7fff001fee7e = t631;
    *(uint8_t*)0x7fff001fee7d = t632;
    *(uint8_t*)0x7fff001fee7c = t633;
    *(uint8_t*)0x7fff001fee7b = t634;
    *(uint8_t*)0x7fff001fee7a = t635;
    *(uint8_t*)0x7fff001fee79 = t636;
    *(uint64_t*)0x7fff001fee78 = v5911;

    // 0x180d64906: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x23;
    *(uint8_t*)0x7fff001fedfe = 0x2d;
    *(uint8_t*)0x7fff001fedfd = 0x72;
    *(uint8_t*)0x7fff001fedfc = 0xe;
    *(uint8_t*)0x7fff001fedfb = 0x54;
    *(uint8_t*)0x7fff001fedfa = 0x97;
    *(uint8_t*)0x7fff001fedf9 = 0xfe;
    *(uint64_t*)0x7fff001fedf8 = v5932;

    // 0x180d6491a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x96;
    *(uint8_t*)0x7fff001fedf6 = 0x92;
    *(uint8_t*)0x7fff001fedf5 = 0xe4;
    *(uint8_t*)0x7fff001fedf4 = 0x50;
    *(uint8_t*)0x7fff001fedf3 = 0xdb;
    *(uint8_t*)0x7fff001fedf2 = 0xcb;
    *(uint8_t*)0x7fff001fedf1 = 0xa0;
    *(uint64_t*)0x7fff001fedf0 = v5956;

    // 0x180d6492c: and r9d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x180d6493c: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x52;
    *(uint8_t*)0x7fff001fee2e = 0x4a;
    *(uint8_t*)0x7fff001fee2d = 0xf4;
    *(uint8_t*)0x7fff001fee2c = 0x3f;
    *(uint8_t*)0x7fff001fee2b = 0xdb;
    *(uint8_t*)0x7fff001fee2a = 0xee;
    *(uint8_t*)0x7fff001fee29 = 0xc6;
    *(uint64_t*)0x7fff001fee28 = v6001;

    // 0x180d6499e: mov edx, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x180d649a1: or edx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x180d649b6: cmp rcx, r11
    *(bytes<0>*)<sym> = t640;

    // 0x180d649bc: add eax, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x180d649c2: cmp rcx, r10
    *(bytes<0>*)<sym> = t642;

    // 0x180d649c5: sbb eax, edx
    *(bytes<0>*)<sym> = t643;

    // 0x180d649cb: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t644;
    *(uint8_t*)0x7fff001feebe = t645;
    *(uint8_t*)0x7fff001feebd = t646;
    *(uint8_t*)0x7fff001feebc = t647;
    *(uint8_t*)0x7fff001feebb = t648;
    *(uint8_t*)0x7fff001feeba = t649;
    *(uint8_t*)0x7fff001feeb9 = t650;
    *(uint64_t*)0x7fff001feeb8 = v6135;

    // 0x180d649d4: add eax, edx
    *(bytes<0>*)<sym> = t651;

    // 0x180d64a09: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t652;
    *(uint8_t*)0x7fff001feec6 = t653;
    *(uint8_t*)0x7fff001feec5 = t654;
    *(uint8_t*)0x7fff001feec4 = t655;
    *(uint8_t*)0x7fff001feec3 = t656;
    *(uint8_t*)0x7fff001feec2 = t657;
    *(uint8_t*)0x7fff001feec1 = t658;
    *(uint64_t*)0x7fff001feec0 = v6331;

    // 0x180d64a40: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t659;
    *(uint8_t*)0x7fff001fef0e = t660;
    *(uint8_t*)0x7fff001fef0d = t661;
    *(uint8_t*)0x7fff001fef0c = t662;
    *(uint8_t*)0x7fff001fef0b = t663;
    *(uint8_t*)0x7fff001fef0a = t664;
    *(uint8_t*)0x7fff001fef09 = t665;
    *(uint64_t*)0x7fff001fef08 = v6411;

    // 0x180d64ac0: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t666;
    *(uint8_t*)0x7fff001fef66 = t667;
    *(uint8_t*)0x7fff001fef65 = t668;
    *(uint8_t*)0x7fff001fef64 = t669;
    *(uint8_t*)0x7fff001fef63 = t670;
    *(uint8_t*)0x7fff001fef62 = t671;
    *(uint8_t*)0x7fff001fef61 = t672;
    *(uint64_t*)0x7fff001fef60 = v6554;

    // 0x180d64b0d: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v6681;

    // 0x180d64b30: mov qword ptr [r14 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t680;
    *(uint8_t*)0x7fff001fefbe = t681;
    *(uint8_t*)0x7fff001fefbd = t682;
    *(uint8_t*)0x7fff001fefbc = t683;
    *(uint8_t*)0x7fff001fefbb = t684;
    *(uint8_t*)0x7fff001fefba = t685;
    *(uint8_t*)0x7fff001fefb9 = t686;
    *(uint64_t*)0x7fff001fefb8 = v6729;

    // 0x180d64b84: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v6822;

    // 0x180394407: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x18039440c;

    // 0x180394414: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x180394419;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t694;
    *(uint8_t*)0x7fff001feff6 = t695;
    *(uint8_t*)0x7fff001feff5 = t696;
    *(uint8_t*)0x7fff001feff4 = t697;
    *(uint8_t*)0x7fff001feff3 = t698;
    *(uint8_t*)0x7fff001feff2 = t699;
    *(uint8_t*)0x7fff001feff1 = t700;
    *(uint64_t*)0x7fff001feff0 = v7047;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t701;
    *(uint8_t*)0x7fff001fefee = t702;
    *(uint8_t*)0x7fff001fefed = t703;
    *(uint8_t*)0x7fff001fefec = t704;
    *(uint8_t*)0x7fff001fefeb = t705;
    *(uint8_t*)0x7fff001fefea = t706;
    *(uint8_t*)0x7fff001fefe9 = t707;
    *(uint64_t*)0x7fff001fefe8 = v7063;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t708;
    *(uint8_t*)0x7fff001fefe6 = t709;
    *(uint8_t*)0x7fff001fefe5 = t710;
    *(uint8_t*)0x7fff001fefe4 = t711;
    *(uint8_t*)0x7fff001fefe3 = t712;
    *(uint8_t*)0x7fff001fefe2 = t713;
    *(uint8_t*)0x7fff001fefe1 = t714;
    *(uint64_t*)0x7fff001fefe0 = v7021;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t715;
    *(uint8_t*)0x7fff001fefde = t716;
    *(uint8_t*)0x7fff001fefdd = t717;
    *(uint8_t*)0x7fff001fefdc = t718;
    *(uint8_t*)0x7fff001fefdb = t719;
    *(uint8_t*)0x7fff001fefda = t720;
    *(uint8_t*)0x7fff001fefd9 = t721;
    *(uint64_t*)0x7fff001fefd8 = v7077;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t722;
    *(uint8_t*)0x7fff001fefd6 = t723;
    *(uint8_t*)0x7fff001fefd5 = t724;
    *(uint8_t*)0x7fff001fefd4 = t725;
    *(uint8_t*)0x7fff001fefd3 = t726;
    *(uint8_t*)0x7fff001fefd2 = t727;
    *(uint8_t*)0x7fff001fefd1 = t728;
    *(uint64_t*)0x7fff001fefd0 = v7055;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x9277abb490f4af12: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t729;
    *(uint8_t*)0xf01b0e754b5b3005 = t729;

    // 0x9277abb490f4af14: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t730;
    *(uint8_t*)0xf01b0e754b5b3005 = t730;

    // 0x9277abb490f4af16: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t731;
    *(uint8_t*)0xf01b0e754b5b3005 = t731;

    // 0x9277abb490f4af18: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t732;
    *(uint8_t*)0xf01b0e754b5b3005 = t732;

    // 0x9277abb490f4af1a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t733;
    *(uint8_t*)0xf01b0e754b5b3005 = t733;

    // 0x9277abb490f4af1c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t734;
    *(uint8_t*)0xf01b0e754b5b3005 = t734;

    // 0x9277abb490f4af1e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t735;
    *(uint8_t*)0xf01b0e754b5b3005 = t735;

    // 0x9277abb490f4af20: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t736;
    *(uint8_t*)0xf01b0e754b5b3005 = t736;

    // 0x9277abb490f4af22: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t737;
    *(uint8_t*)0xf01b0e754b5b3005 = t737;

    // 0x9277abb490f4af24: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t738;
    *(uint8_t*)0xf01b0e754b5b3005 = t738;

    // 0x9277abb490f4af26: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t739;
    *(uint8_t*)0xf01b0e754b5b3005 = t739;

    // 0x9277abb490f4af28: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t740;
    *(uint8_t*)0xf01b0e754b5b3005 = t740;

    // 0x9277abb490f4af2a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t741;
    *(uint8_t*)0xf01b0e754b5b3005 = t741;

    // 0x9277abb490f4af2c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t742;
    *(uint8_t*)0xf01b0e754b5b3005 = t742;

    // 0x9277abb490f4af2e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t743;
    *(uint8_t*)0xf01b0e754b5b3005 = t743;

    // 0x9277abb490f4af30: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t744;
    *(uint8_t*)0xf01b0e754b5b3005 = t744;

    // 0x9277abb490f4af32: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t745;
    *(uint8_t*)0xf01b0e754b5b3005 = t745;

    // 0x9277abb490f4af34: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t746;
    *(uint8_t*)0xf01b0e754b5b3005 = t746;

    // 0x9277abb490f4af36: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t747;
    *(uint8_t*)0xf01b0e754b5b3005 = t747;

    // 0x9277abb490f4af38: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t748;
    *(uint8_t*)0xf01b0e754b5b3005 = t748;

    // 0x9277abb490f4af3a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t749;
    *(uint8_t*)0xf01b0e754b5b3005 = t749;

    // 0x9277abb490f4af3c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t750;
    *(uint8_t*)0xf01b0e754b5b3005 = t750;

    // 0x9277abb490f4af3e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t751;
    *(uint8_t*)0xf01b0e754b5b3005 = t751;

    // 0x9277abb490f4af40: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t752;
    *(uint8_t*)0xf01b0e754b5b3005 = t752;

    // 0x9277abb490f4af42: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t753;
    *(uint8_t*)0xf01b0e754b5b3005 = t753;

    // 0x9277abb490f4af44: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t754;
    *(uint8_t*)0xf01b0e754b5b3005 = t754;

    // 0x9277abb490f4af46: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t755;
    *(uint8_t*)0xf01b0e754b5b3005 = t755;

    // 0x9277abb490f4af48: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t756;
    *(uint8_t*)0xf01b0e754b5b3005 = t756;

    // 0x9277abb490f4af4a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t757;
    *(uint8_t*)0xf01b0e754b5b3005 = t757;

    // 0x9277abb490f4af4c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t758;
    *(uint8_t*)0xf01b0e754b5b3005 = t758;

    // 0x9277abb490f4af4e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t759;
    *(uint8_t*)0xf01b0e754b5b3005 = t759;

    // 0x9277abb490f4af50: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t760;
    *(uint8_t*)0xf01b0e754b5b3005 = t760;

    // 0x9277abb490f4af52: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t761;
    *(uint8_t*)0xf01b0e754b5b3005 = t761;

    // 0x9277abb490f4af54: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t762;
    *(uint8_t*)0xf01b0e754b5b3005 = t762;

    // 0x9277abb490f4af56: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t763;
    *(uint8_t*)0xf01b0e754b5b3005 = t763;

    // 0x9277abb490f4af58: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t764;
    *(uint8_t*)0xf01b0e754b5b3005 = t764;

    // 0x9277abb490f4af5a: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t765;
    *(uint8_t*)0xf01b0e754b5b3005 = t765;

    // 0x9277abb490f4af5c: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t766;
    *(uint8_t*)0xf01b0e754b5b3005 = t766;

    // 0x9277abb490f4af5e: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t767;
    *(uint8_t*)0xf01b0e754b5b3005 = t767;

    // 0x9277abb490f4af60: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t768;
    *(uint8_t*)0xf01b0e754b5b3005 = t768;

    // 0x9277abb490f4af62: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t769;
    *(uint8_t*)0xf01b0e754b5b3005 = t769;

    // 0x9277abb490f4af64: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t770;
    *(uint8_t*)0xf01b0e754b5b3005 = t770;

    // 0x9277abb490f4af66: add byte ptr [rax], al
    *(uint8_t*)0xf01b0e754b5b3005 = t771;
    *(uint8_t*)0xf01b0e754b5b3005 = t771;
```
