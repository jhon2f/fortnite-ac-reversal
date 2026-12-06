# Devirtualized pseudocode — chain driver_1404685f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404685f7` |
| seed | `0x5862bcb70761ab11` |
| insns_emulated | `1365` |
| expected_insns | `1304` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140464526` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1187 |
| raw mem_writes | 1654 |
| stmts after lifting | 2841 |
| constant-only writes before fold | 1128 |
| constant-only writes after fold  | 1128 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 792 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3135 >> 0x3f)
    t2 = (v3146 ^ v3144)
    t3 = (v3148 * v3144)
    t4 = (v3159 >> 0x3c)
    t5 = (v3168 >> 0x20)
    t6 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
    t7 = (v2846 ^ v3184)
    t8 = (v3188 * v3184)
    t9 = (v3199 >> 0x3c)
   t10 = (v3208 >> 0x20)
   t11 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t12 = (v3177 ^ v3155)
   t13 = (v3224 * v3144)
   t14 = (v3217 ^ v3195)
   t15 = (v3235 * v3184)
   t16 = (v3248 ^ v3246)
   t17 = (v3250 * v3246)
   t18 = (v3261 >> 0x3c)
   t19 = (v3270 >> 0x20)
   t20 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
   t21 = (v3279 ^ v3257)
   t22 = (v3286 * v3246)
   t23 = (v3293 ^ v3242)
   t24 = (v3306 ^ v3304)
   t25 = (v3319 * v3304)
   t26 = (v3330 >> 0x3c)
   t27 = (v3339 >> 0x20)
   t28 = (v3341 >> (zext<64>(extract<7:0>(v3332)) & 0x3f))
   t29 = (v3355 ^ v3297)
   t30 = (v3348 ^ v3326)
   t31 = (v3364 * v3304)
   t32 = (v3371 ^ v3242)
   t33 = (v3382 ^ v3375)
   t34 = (v3231 ^ v3242)
   t35 = (v3409 + v3391)
   t36 = (v3384 | v3357)
   t37 = concat(0x0, ((v3431 == 1) ? 0x1 : 0x0))
   t38 = (v3437 ^ v3435)
   t39 = (v3439 * v3435)
   t40 = (v3450 >> 0x3c)
   t41 = (v3459 >> 0x20)
   t42 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t43 = (v3468 ^ v3446)
   t44 = (v3475 * v3435)
   t45 = (v3482 ^ v3242)
   t46 = concat(0x0, ((v3508 == 1) ? 0x1 : 0x0))
   t47 = (v3516 ^ v3512)
   t48 = (v3518 * v3512)
   t49 = (v3529 >> 0x3c)
   t50 = (v3538 >> 0x20)
   t51 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t52 = zext<?>(v3567)
   t53 = (v3547 ^ v3525)
   t54 = (v3586 * v3512)
   t55 = (v3599 ^ v3597)
   t56 = (v3601 * v3597)
   t57 = (v3612 >> 0x3c)
   t58 = (v3621 >> 0x20)
   t59 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t60 = (v3630 ^ v3608)
   t61 = (v3637 * v3597)
   t62 = (v3593 ^ v3644)
   t63 = (v3657 ^ v3655)
   t64 = (v3659 * v3655)
   t65 = (v3670 >> 0x3c)
   t66 = (v3679 >> 0x20)
   t67 = (v3681 >> (zext<64>(extract<7:0>(v3672)) & 0x3f))
   t68 = (v3695 ^ v3648)
   t69 = (v3688 ^ v3666)
   t70 = (v3704 * v3655)
   t71 = (v3711 ^ v3644)
   t72 = (v3722 ^ v3715)
   t73 = (v3411 * v3568)
   t74 = (v3744 - v3731)
   t75 = (v3724 | v3697)
   t76 = concat(0x0, ((v3776 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v3776 == 1) ? 0x1 : 0x0) & 0x1))
   t78 = (v3789 ^ v3787)
   t79 = (v3791 * v3787)
   t80 = (v3802 >> 0x3c)
   t81 = (v3811 >> 0x20)
   t82 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t83 = (v3820 ^ v3798)
   t84 = (v3827 * v3787)
   t85 = (v3834 ^ v3644)
   t86 = concat(0x0, ((v3860 == 1) ? 0x1 : 0x0))
   t87 = (v3868 ^ v3866)
   t88 = (v3870 * v3866)
   t89 = (v3881 >> 0x3c)
   t90 = (v3901 >> 0x20)
   t91 = (v3903 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t92 = zext<?>(v3918)
   t93 = zext<?>(v3921)
   t94 = (v3910 ^ v3877)
   t95 = (v3940 * v3866)
   t96 = (v3947 ^ v3644)
   t97 = (v3767 + v3731)
   t98 = (v3977 - v3969)
   t99 = (v3987 + v3979)
  t100 = (v3989 * v3922)
  t101 = concat(extract<63:8>(v3644), 0x1)
  t102 = (v3997 + v3969)
  t103 = (v4023 ^ v4021)
  t104 = (v4025 * v4021)
  t105 = (v4036 >> 0x3c)
  t106 = (v4045 >> 0x20)
  t107 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
  t108 = (v4054 ^ v4032)
  t109 = (v4070 ^ v4068)
  t110 = (v4072 * v4068)
  t111 = (v4083 >> 0x3c)
  t112 = (v4092 >> 0x20)
  t113 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
  t114 = (v4061 * v4021)
  t115 = (v4101 ^ v4079)
  t116 = (v4112 * v4068)
  t117 = (v4119 ^ v4108)
  t118 = (v4132 ^ v4130)
  t119 = (v4134 * v4130)
  t120 = (v4145 >> 0x3c)
  t121 = (v4154 >> 0x20)
  t122 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
  t123 = (v4170 ^ v4123)
  t124 = (v4163 ^ v4141)
  t125 = (v4179 * v4130)
  t126 = (v4186 ^ v4108)
  t127 = (v4197 ^ v4190)
  t128 = (v4217 - v4013)
  t129 = (v4199 | v4172)
  t130 = concat(0xca9d2b, ((v4249 == 1) ? 0x1 : 0x0))
  t131 = (v4255 ^ v4253)
  t132 = (v4257 * v4253)
  t133 = (v4268 >> 0x3c)
  t134 = (v4277 >> 0x20)
  t135 = (v4279 >> (zext<64>(extract<7:0>(v4270)) & 0x3f))
  t136 = (v4286 ^ v4264)
  t137 = (v4293 * v4253)
  t138 = concat(0xca9d2b, (((v4249 == 1) ? 0x1 : 0x0) & 0x1))
  t139 = (v4300 ^ v4108)
  t140 = concat(0x0, ((v4326 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v4333)
  t142 = zext<?>(v4336)
  t143 = (v2960 ^ v4357)
  t144 = (v4359 * v4357)
  t145 = (v4370 >> 0x3c)
  t146 = (v4379 >> 0x20)
  t147 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
  t148 = (v4388 ^ v4366)
  t149 = (v4395 * v4357)
  t150 = (v4402 ^ v4108)
  t151 = (v4406 - v4013)
  t152 = (v4413 - v4240)
  t153 = (v4429 + v4421)
  t154 = (v4431 * v4344)
  t155 = (v4240 + v4439)
  t156 = (v4683 + v4013)
  t157 = (v4693 - v4685)
  t158 = (v4878 - v4013)
  t159 = (v4880 - v4240)
  t160 = (v4888 - v4439)
  t161 = (v4896 - v4705)
  t162 = (v4912 + v4904)
  t163 = (v4685 + v4922)
  t164 = (v4924 + v4705)
  t165 = (v4952 + v4944)
  t166 = (v4954 + 0x163ee)
  t167 = (v4990 - v4988)
  t168 = (v5000 | v3922)
  t169 = (v5029 | v5002)
  t170 = (v5036 | v4337)
  t171 = (v4992 * v5043)
  t172 = (v5050 + v4988)
  t173 = (v5086 - v5077)
  t174 = (v5096 + v5088)
  t175 = (v5098 * v5043)
  t176 = (v5108 + v5116)
  t177 = (v5141 >> 0x29)
  t178 = zext<?>(v5150)
  t179 = zext<?>(v5153)
  t180 = (0xffffffffffffffff + v5139)
  t181 = (v5161 & v5163)
  t182 = concat(0x0, ((v5185 == 0) ? 0x1 : 0x0))
  t183 = zext<?>(v5189)
  t184 = (v5163 & v5139)
  t185 = zext<?>(v5213)
  t186 = zext<?>(v5222)
  t187 = (v5223 << 0x29)
  t188 = (v5231 | v5198)
  t189 = (v5245 - v5238)
  t190 = (v5247 * v5043)
  t191 = (v5255 + v5238)
  t192 = -(v5084)
  t193 = (v5280 * v5043)
  t194 = (v5288 + v5084)
  t195 = (v5139 - v5084)
  t196 = (v5311 * v5043)
  t197 = (v5319 + v5084)
  t198 = (v5351 + v4922)
  t199 = (v5344 - v5353)
  t200 = (v5369 + v5361)
  t201 = (v5379 + v3951)
  t202 = (v5381 * v3922)
  t203 = (v5393 - v5389)
  t204 = (v4871 - v5389)
  t205 = (v5409 - v5405)
  t206 = (v5425 + v5417)
  t207 = (v5371 * v5455)
  t208 = (v5448 - v5353)
  t209 = (v5461 - v5457)
  t210 = (v5477 + v5469)
  t211 = (v5457 + v5353)
  t212 = (v5495 + v5487)
  t213 = (v5497 + v5505)
  t214 = (v5530 + v5389)
  t215 = (v5538 + v5405)
  t216 = (v5554 + v5546)
  t217 = (v4952 * v5583)
  t218 = (v5589 * v5583)
  t219 = (v5595 + v5591)
  t220 = (v5597 * v5455)
  t221 = (v5609 | v4227)
  t222 = (v5591 - v5605)
  t223 = (v5626 + v5618)
  t224 = (v5628 * v5611)
  t225 = (v5618 - v5636)
  t226 = (v5648 + v5640)
  t227 = (v5585 + v5528)
  t228 = (v5662 + v5605)
  t229 = (v5670 + v5636)
  t230 = (v5678 + v5658)
  t231 = (v5694 + v5686)
  t232 = (v5696 + v4956)
  t233 = (v5712 + v5726)
  t234 = zext<?>(v5752)
  t235 = zext<?>(v5813)
  t236 = zext<?>(v5874)
  t237 = zext<?>(v5965)
  t238 = zext<?>(v6026)
  t239 = zext<?>(v6057)
  t240 = zext<?>(v6088)
  t241 = zext<?>(v6269)
  t242 = zext<?>(v6360)
  t243 = zext<?>(v6421)
  t244 = zext<?>(v6512)
  t245 = (v5732 + v5726)
  t246 = (v6535 & 0xfffffffffffffff0)
  t247 = (v6546 - 0x8)
  t248 = (v6565 + v6563)
  t249 = (v6586 + v6563)
  t250 = (v6567 + 0x140003dc3)
  t251 = (v6615 + v6607)
  t252 = (v6553 - 0x8)
  t253 = (v6627 - 0x98)
  t254 = (v6707 ^ v6705)
  t255 = concat(0x0, (((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0))
  t256 = (0xffffffffffffff68 + v6639)
  t257 = (v6735 - v6688)
  t258 = (v6745 - v6709)
  t259 = (v6755 + v6747)
  t260 = (v6757 * v6733)
  t261 = (v6709 + v6688)
  t262 = (v6769 + v6765)
  t263 = (v6785 ^ v6705)
  t264 = (v6794 + v6787)
  t265 = (v6845 ^ v6705)
  t266 = (v6854 - v6847)
  t267 = (v6864 + v6856)
  t268 = (v6866 * v6733)
  t269 = (v6847 + v6688)
  t270 = (v6878 + v6874)
  t271 = (v6894 ^ v6705)
  t272 = (v6737 - v6896)
  t273 = (v6911 + v6903)
  t274 = (v6896 + v6688)
  t275 = (v6913 * v6733)
  t276 = (v6921 + v6929)
  t277 = (v6952 ^ v6705)
  t278 = (v6963 + v6954)
  t279 = zext<?>(v6990)
  t280 = (v6993 >> (zext<64>(extract<7:0>((0xffffffffffffffea + v6705))) & 0x3f))
  t281 = (v7004 ^ v7002)
  t282 = (v7006 * v7002)
  t283 = (v7017 >> 0x3c)
  t284 = (v7026 >> 0x20)
  t285 = (v7028 >> (zext<64>(extract<7:0>(v7019)) & 0x3f))
  t286 = (v6703 ^ v7042)
  t287 = (v7046 * v7042)
  t288 = (v7057 >> 0x3c)
  t289 = (v7066 >> 0x20)
  t290 = (v7068 >> (zext<64>(extract<7:0>(v7059)) & 0x3f))
  t291 = (v7035 ^ v7013)
  t292 = (v7082 * v7002)
  t293 = (v7075 ^ v7053)
  t294 = (v7093 * v7042)
  t295 = (v7106 ^ v7104)
  t296 = (v7108 * v7104)
  t297 = (v7119 >> 0x3c)
  t298 = (v7128 >> 0x20)
  t299 = (v7130 >> (zext<64>(extract<7:0>(v7121)) & 0x3f))
  t300 = (v7137 ^ v7115)
  t301 = (v7144 * v7104)
  t302 = (v7151 ^ v7100)
  t303 = (v7164 ^ v7162)
  t304 = (v7177 * v7162)
  t305 = (v7188 >> 0x3c)
  t306 = (v7197 >> 0x20)
  t307 = (v7199 >> (zext<64>(extract<7:0>(v7190)) & 0x3f))
  t308 = (v7213 ^ v7155)
  t309 = (v7206 ^ v7184)
  t310 = (v7222 * v7162)
  t311 = (v7229 ^ v7100)
  t312 = (v7240 ^ v7233)
  t313 = (v7089 ^ v7100)
  t314 = (v7267 + v7249)
  t315 = (v7242 | v7215)
  t316 = concat(0x0, ((v7289 == 1) ? 0x1 : 0x0))
  t317 = (v7295 ^ v7293)
  t318 = (v7297 * v7293)
  t319 = (v7308 >> 0x3c)
  t320 = (v7317 >> 0x20)
  t321 = (v7319 >> (zext<64>(extract<7:0>(v7310)) & 0x3f))
  t322 = (v7326 ^ v7304)
  t323 = (v7333 * v7293)
  t324 = (v7340 ^ v7100)
  t325 = concat(0x0, ((v7366 == 1) ? 0x1 : 0x0))
  t326 = (v7374 ^ v7370)
  t327 = (v7376 * v7370)
  t328 = (v7387 >> 0x3c)
  t329 = (v7396 >> 0x20)
  t330 = (v7398 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t331 = zext<?>(v7425)
  t332 = (v7405 ^ v7383)
  t333 = (v7444 * v7370)
  t334 = (v7457 ^ v7455)
  t335 = (v7459 * v7455)
  t336 = (v7470 >> 0x3c)
  t337 = (v7479 >> 0x20)
  t338 = (v7481 >> (zext<64>(extract<7:0>(v7472)) & 0x3f))
  t339 = (v7488 ^ v7466)
  t340 = (v7495 * v7455)
  t341 = (v7451 ^ v7502)
  t342 = (v7515 ^ v7513)
  t343 = (v7517 * v7513)
  t344 = (v7528 >> 0x3c)
  t345 = (v7537 >> 0x20)
  t346 = (v7539 >> (zext<64>(extract<7:0>(v7530)) & 0x3f))
  t347 = (v7553 ^ v7506)
  t348 = (v7546 ^ v7524)
  t349 = (v7562 * v7513)
  t350 = (v7569 ^ v7502)
  t351 = (v7580 ^ v7573)
  t352 = (v7269 * v7426)
  t353 = zext<?>(v7593)
  t354 = concat(extract<63:8>(v7594), ((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6705)))
  t355 = (v7603 - v7589)
  t356 = zext<?>(v7614)
  t357 = (v7605 * v7615)
  t358 = (v7582 | v7555)
  t359 = concat(extract<63:8>(v7594), ((v7637 == 1) ? 0x1 : 0x0))
  t360 = concat(extract<63:8>(v7594), (((v7637 == 1) ? 0x1 : 0x0) & (((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0)))
  t361 = (v7650 ^ v7648)
  t362 = (v7652 * v7648)
  t363 = (v7663 >> 0x3c)
  t364 = (v7672 >> 0x20)
  t365 = (v7674 >> (zext<64>(extract<7:0>(v7665)) & 0x3f))
  t366 = (v7681 ^ v7659)
  t367 = (v7688 * v7648)
  t368 = (v7695 ^ v7502)
  t369 = concat(0x0, ((v7721 == 1) ? 0x1 : 0x0))
  t370 = (v7729 ^ v7727)
  t371 = (v7731 * v7727)
  t372 = (v7742 >> 0x3c)
  t373 = (v7762 >> 0x20)
  t374 = (v7764 >> (zext<64>(extract<7:0>(v7744)) & 0x3f))
  t375 = zext<?>(v7779)
  t376 = zext<?>(v7782)
  t377 = (v7771 ^ v7738)
  t378 = (v7801 * v7727)
  t379 = (v7808 ^ v7502)
  t380 = (v7628 + v7589)
  t381 = (v7838 - v7830)
  t382 = (v7848 + v7840)
  t383 = (v7850 * v7783)
  t384 = concat(extract<63:8>(v7502), (((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0))
  t385 = (v7858 + v7830)
  t386 = (v7884 ^ v7882)
  t387 = (v7886 * v7882)
  t388 = (v7897 >> 0x3c)
  t389 = (v7906 >> 0x20)
  t390 = (v7908 >> (zext<64>(extract<7:0>(v7899)) & 0x3f))
  t391 = (v7915 ^ v7893)
  t392 = (v7931 ^ v7929)
  t393 = (v7933 * v7929)
  t394 = (v7944 >> 0x3c)
  t395 = (v7953 >> 0x20)
  t396 = (v7955 >> (zext<64>(extract<7:0>(v7946)) & 0x3f))
  t397 = (v7922 * v7882)
  t398 = (v7962 ^ v7940)
  t399 = (v7973 * v7929)
  t400 = (v7980 ^ v7969)
  t401 = (v7993 ^ v7991)
  t402 = (v7995 * v7991)
  t403 = (v8006 >> 0x3c)
  t404 = (v8015 >> 0x20)
  t405 = (v8017 >> (zext<64>(extract<7:0>(v8008)) & 0x3f))
  t406 = (v8031 ^ v7984)
  t407 = (v8024 ^ v8002)
  t408 = (v8040 * v7991)
  t409 = (v8047 ^ v7969)
  t410 = (v8058 ^ v8051)
  t411 = zext<?>(v8069)
  t412 = concat(extract<63:8>(v8070), (extract<7:0>(v8067) & (((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0)))
  t413 = (v8079 - v7874)
  t414 = zext<?>(v8090)
  t415 = (v8081 * v8091)
  t416 = (v8060 | v8033)
  t417 = concat(extract<63:8>(v8070), ((v8113 == 1) ? 0x1 : 0x0))
  t418 = (v8119 ^ v8117)
  t419 = (v8121 * v8117)
  t420 = (v8132 >> 0x3c)
  t421 = (v8141 >> 0x20)
  t422 = (v8143 >> (zext<64>(extract<7:0>(v8134)) & 0x3f))
  t423 = (v8150 ^ v8128)
  t424 = (v8157 * v8117)
  t425 = concat(extract<63:8>(v8070), (((v8113 == 1) ? 0x1 : 0x0) & (((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0)))
  t426 = (v8164 ^ v7969)
  t427 = concat(0x0, ((v8190 == 1) ? 0x1 : 0x0))
  t428 = zext<?>(v8197)
  t429 = zext<?>(v8200)
  t430 = (v6817 ^ v8221)
  t431 = (v8223 * v8221)
  t432 = (v8234 >> 0x3c)
  t433 = (v8243 >> 0x20)
  t434 = (v8245 >> (zext<64>(extract<7:0>(v8236)) & 0x3f))
  t435 = (v8252 ^ v8230)
  t436 = (v8259 * v8221)
  t437 = (v8266 ^ v7969)
  t438 = (v8270 - v7874)
  t439 = (v8277 - v8104)
  t440 = (v8293 + v8285)
  t441 = (v8295 * v8208)
  t442 = concat(extract<63:8>(v6544), (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0))
  t443 = (v8336 ^ v8332)
  t444 = (v8338 * v8332)
  t445 = (v8349 >> 0x3c)
  t446 = (v8358 >> 0x20)
  t447 = (v8360 >> (zext<64>(extract<7:0>(v8351)) & 0x3f))
  t448 = (v8367 ^ v8345)
  t449 = (v8391 * v8332)
  t450 = (v8404 ^ v8402)
  t451 = (v8406 * v8402)
  t452 = (v8417 >> 0x3c)
  t453 = (v8426 >> 0x20)
  t454 = (v8428 >> (zext<64>(extract<7:0>(v8419)) & 0x3f))
  t455 = (v8435 ^ v8413)
  t456 = (v8442 * v8402)
  t457 = (v8449 ^ v8398)
  t458 = (v8462 ^ v8460)
  t459 = (v8466 * v8460)
  t460 = (v8477 >> 0x3c)
  t461 = (v8486 >> 0x20)
  t462 = (v8488 >> (zext<64>(extract<7:0>(v8479)) & 0x3f))
  t463 = (v8502 ^ v8453)
  t464 = (v8495 ^ v8473)
  t465 = (v8511 * v8460)
  t466 = (v8518 ^ v8398)
  t467 = (v8529 ^ v8522)
  t468 = zext<?>(v8538)
  t469 = concat(extract<63:8>(v8539), (extract<7:0>(v8317) & (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0)))
  t470 = (v8104 + v8303)
  t471 = (v8548 + v7874)
  t472 = (v8558 - v8550)
  t473 = zext<?>(v8569)
  t474 = (v8560 * v8570)
  t475 = (v8531 | v8504)
  t476 = concat(extract<63:8>(v8587), ((v8592 == 1) ? 0x1 : 0x0))
  t477 = (v8334 ^ v8596)
  t478 = (v8598 * v8596)
  t479 = (v8609 >> 0x3c)
  t480 = (v8618 >> 0x20)
  t481 = (v8620 >> (zext<64>(extract<7:0>(v8611)) & 0x3f))
  t482 = (v8627 ^ v8605)
  t483 = (v8634 * v8596)
  t484 = concat(extract<63:8>(v8587), (((v8592 == 1) ? 0x1 : 0x0) & (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0)))
  t485 = (v8641 ^ v8398)
  t486 = concat(0x0, ((v8674 == 1) ? 0x1 : 0x0))
  t487 = (v8680 ^ v8678)
  t488 = (v8682 * v8678)
  t489 = (v8693 >> 0x3c)
  t490 = (v8702 >> 0x20)
  t491 = (v8704 >> (zext<64>(extract<7:0>(v8695)) & 0x3f))
  t492 = zext<?>(v8719)
  t493 = zext<?>(v8722)
  t494 = (v8711 ^ v8689)
  t495 = (v8730 * v8678)
  t496 = (v8737 ^ v8398)
  t497 = (v8748 - v7874)
  t498 = (v8750 - v8104)
  t499 = (v8758 - v8303)
  t500 = (v8766 - v8572)
  t501 = (v8782 + v8774)
  t502 = (v8550 + v8792)
  t503 = (v8794 + v8572)
  t504 = (v8784 * v8723)
  t505 = (v8802 + v8810)
  t506 = (v8822 + v8814)
  t507 = (v8824 + 0x163ee)
  t508 = (v8860 - v8858)
  t509 = (v8870 | v7783)
  t510 = (v8890 | v8091)
  t511 = (v8892 | v8723)
  t512 = (v8899 | v8872)
  t513 = (v8906 | v8201)
  t514 = (v8862 * v8913)
  t515 = (v8920 + v8858)
  t516 = (v8943 ^ v8945)
  t517 = (v8956 - v8947)
  t518 = (v8966 + v8958)
  t519 = (v8976 + v8947)
  t520 = (v8968 * v8913)
  t521 = (v8978 + v8986)
  t522 = (v9011 >> 0x29)
  t523 = zext<?>(v9020)
  t524 = zext<?>(v9023)
  t525 = (0xffffffffffffffff + v9009)
  t526 = (v9031 & v9033)
  t527 = concat(0x0, ((v9055 == 0) ? 0x1 : 0x0))
  t528 = zext<?>(v9059)
  t529 = (v9033 & v9009)
  t530 = zext<?>(v9083)
  t531 = zext<?>(v9092)
  t532 = (v9093 << 0x29)
  t533 = (v9101 | v9068)
  t534 = (v9115 - v9108)
  t535 = (v9117 * v8913)
  t536 = (v9125 + v9108)
  t537 = (v9148 - v8954)
  t538 = (v9150 * v8913)
  t539 = (v9158 + v8954)
  t540 = (v9009 - v8954)
  t541 = (v9181 * v8913)
  t542 = (v9189 + v8954)
  t543 = (v9212 ^ v8945)
  t544 = (v9221 + v8792)
  t545 = (v9214 - v9223)
  t546 = (v9239 + v9231)
  t547 = (v9249 + v7812)
  t548 = (v9251 * v7783)
  t549 = (v9263 - v9259)
  t550 = (v9265 * v9273)
  t551 = (v8741 - v9259)
  t552 = (v9279 - v9275)
  t553 = (v9295 + v9287)
  t554 = (v9297 * v8723)
  t555 = (v8723 | v9273)
  t556 = (v9316 ^ v8945)
  t557 = (v9241 * v9325)
  t558 = (v9318 - v9223)
  t559 = (v9331 - v9327)
  t560 = (v9347 + v9339)
  t561 = (v9327 + v9223)
  t562 = (v9365 + v9357)
  t563 = (v9349 * v9309)
  t564 = (v9367 + v9375)
  t565 = (v8792 + v9398)
  t566 = (v9400 + v9259)
  t567 = (v9408 + v9275)
  t568 = (v9424 + v9416)
  t569 = (v9426 + v9305)
  t570 = (v8822 * v9453)
  t571 = (v9459 * v9453)
  t572 = (v9465 + v9461)
  t573 = (v9467 * v9325)
  t574 = (v9479 | v8091)
  t575 = (v9461 - v9475)
  t576 = (v9496 + v9488)
  t577 = (v9498 * v9481)
  t578 = (v9488 - v9506)
  t579 = (v9518 + v9510)
  t580 = (v9520 * v9309)
  t581 = (v9455 + v9398)
  t582 = (v9532 + v9475)
  t583 = (v9540 + v9506)
  t584 = (v9548 + v9528)
  t585 = (v9564 + v9556)
  t586 = (v9566 + v8826)
  t587 = (v6641 + 0x98)
  t588 = (v9584 + 0x8)
  t589 = (v9596 - 0x8)
  t590 = (v9598 + 0x8)
  t591 = (0x1c0 + v9673)
  t592 = (v9674 + 0x8)
  t593 = extract<63:56>(v2048)
  t594 = extract<55:48>(v2048)
  t595 = extract<47:40>(v2048)
  t596 = extract<39:32>(v2048)
  t597 = extract<31:24>(v2048)
  t598 = extract<23:16>(v2048)
  t599 = extract<15:8>(v2048)
  t600 = extract<63:56>(v2050)
  t601 = extract<55:48>(v2050)
  t602 = extract<47:40>(v2050)
  t603 = extract<39:32>(v2050)
  t604 = extract<31:24>(v2050)
  t605 = extract<23:16>(v2050)
  t606 = extract<15:8>(v2050)
  t607 = extract<63:56>(v2054)
  t608 = extract<55:48>(v2054)
  t609 = extract<47:40>(v2054)
  t610 = extract<39:32>(v2054)
  t611 = extract<31:24>(v2054)
  t612 = extract<23:16>(v2054)
  t613 = extract<15:8>(v2054)
  t614 = extract<63:56>(v2058)
  t615 = extract<55:48>(v2058)
  t616 = extract<47:40>(v2058)
  t617 = extract<39:32>(v2058)
  t618 = extract<31:24>(v2058)
  t619 = extract<23:16>(v2058)
  t620 = extract<15:8>(v2058)
  t621 = extract<63:56>(v2056)
  t622 = extract<55:48>(v2056)
  t623 = extract<47:40>(v2056)
  t624 = extract<39:32>(v2056)
  t625 = extract<31:24>(v2056)
  t626 = extract<23:16>(v2056)
  t627 = extract<15:8>(v2056)
  t628 = extract<63:56>(v2051)
  t629 = extract<55:48>(v2051)
  t630 = extract<47:40>(v2051)
  t631 = extract<39:32>(v2051)
  t632 = extract<31:24>(v2051)
  t633 = extract<23:16>(v2051)
  t634 = extract<15:8>(v2051)
  t635 = extract<63:56>(v2053)
  t636 = extract<55:48>(v2053)
  t637 = extract<47:40>(v2053)
  t638 = extract<39:32>(v2053)
  t639 = extract<31:24>(v2053)
  t640 = extract<23:16>(v2053)
  t641 = extract<15:8>(v2053)
  t642 = extract<63:56>(v2055)
  t643 = extract<55:48>(v2055)
  t644 = extract<47:40>(v2055)
  t645 = extract<39:32>(v2055)
  t646 = extract<31:24>(v2055)
  t647 = extract<23:16>(v2055)
  t648 = extract<15:8>(v2055)
  t649 = extract<63:56>(v2057)
  t650 = extract<55:48>(v2057)
  t651 = extract<47:40>(v2057)
  t652 = extract<39:32>(v2057)
  t653 = extract<31:24>(v2057)
  t654 = extract<23:16>(v2057)
  t655 = extract<15:8>(v2057)
  t656 = extract<63:56>(v2403)
  t657 = extract<55:48>(v2403)
  t658 = extract<47:40>(v2403)
  t659 = extract<39:32>(v2403)
  t660 = extract<31:24>(v2403)
  t661 = extract<23:16>(v2403)
  t662 = extract<15:8>(v2403)
  t663 = extract<63:56>(v2059)
  t664 = extract<55:48>(v2059)
  t665 = extract<47:40>(v2059)
  t666 = extract<39:32>(v2059)
  t667 = extract<31:24>(v2059)
  t668 = extract<23:16>(v2059)
  t669 = extract<15:8>(v2059)
  t670 = extract<63:56>(v2049)
  t671 = extract<55:48>(v2049)
  t672 = extract<47:40>(v2049)
  t673 = extract<39:32>(v2049)
  t674 = extract<31:24>(v2049)
  t675 = extract<23:16>(v2049)
  t676 = extract<15:8>(v2049)
  t677 = extract<63:56>(v2805)
  t678 = extract<55:48>(v2805)
  t679 = extract<47:40>(v2805)
  t680 = extract<39:32>(v2805)
  t681 = extract<31:24>(v2805)
  t682 = extract<23:16>(v2805)
  t683 = extract<15:8>(v2805)
  t684 = extract<63:56>(v2818)
  t685 = extract<55:48>(v2818)
  t686 = extract<47:40>(v2818)
  t687 = extract<39:32>(v2818)
  t688 = extract<31:24>(v2818)
  t689 = extract<23:16>(v2818)
  t690 = extract<15:8>(v2818)
  t691 = extract<63:56>(v2962)
  t692 = extract<55:48>(v2962)
  t693 = extract<47:40>(v2962)
  t694 = extract<39:32>(v2962)
  t695 = extract<31:24>(v2962)
  t696 = extract<23:16>(v2962)
  t697 = extract<15:8>(v2962)
  t698 = extract<63:56>(v3186)
  t699 = extract<55:48>(v3186)
  t700 = extract<47:40>(v3186)
  t701 = extract<39:32>(v3186)
  t702 = extract<31:24>(v3186)
  t703 = extract<23:16>(v3186)
  t704 = extract<15:8>(v3186)
  t705 = extract<63:56>(v3391)
  t706 = extract<55:48>(v3391)
  t707 = extract<47:40>(v3391)
  t708 = extract<39:32>(v3391)
  t709 = extract<31:24>(v3391)
  t710 = extract<23:16>(v3391)
  t711 = extract<15:8>(v3391)
  t712 = (v3486 - v3493)
  t713 = extract<63:56>(v3137)
  t714 = extract<55:48>(v3137)
  t715 = extract<47:40>(v3137)
  t716 = extract<39:32>(v3137)
  t717 = extract<31:24>(v3137)
  t718 = extract<23:16>(v3137)
  t719 = extract<15:8>(v3137)
  t720 = (extract<31:0>(v3510) & extract<31:0>(v3433))
  t721 = extract<63:56>(v3568)
  t722 = extract<55:48>(v3568)
  t723 = extract<47:40>(v3568)
  t724 = extract<39:32>(v3568)
  t725 = extract<31:24>(v3567)
  t726 = extract<23:16>(v3567)
  t727 = extract<15:8>(v3567)
  t728 = (v3838 - v3845)
  t729 = (((v3776 == 1) ? 0x1 : 0x0) & 0x1)
  t730 = zext<?>(v3917)
  t731 = (extract<31:0>(v3864) & v3918)
  t732 = extract<63:56>(v3922)
  t733 = extract<55:48>(v3922)
  t734 = extract<47:40>(v3922)
  t735 = extract<39:32>(v3922)
  t736 = extract<31:24>(v3921)
  t737 = extract<23:16>(v3921)
  t738 = extract<15:8>(v3921)
  t739 = extract<63:56>(v3951)
  t740 = extract<55:48>(v3951)
  t741 = extract<47:40>(v3951)
  t742 = extract<39:32>(v3951)
  t743 = extract<31:24>(v3951)
  t744 = extract<23:16>(v3951)
  t745 = extract<15:8>(v3951)
  t746 = (v4311 - v4318)
  t747 = (((v4249 == 1) ? 0x1 : 0x0) & 0x1)
  t748 = zext<?>(v4332)
  t749 = (extract<31:0>(v4330) & v4333)
  t750 = extract<63:56>(v4337)
  t751 = extract<55:48>(v4337)
  t752 = extract<47:40>(v4337)
  t753 = extract<39:32>(v4337)
  t754 = extract<31:24>(v4336)
  t755 = extract<23:16>(v4336)
  t756 = extract<15:8>(v4336)
  t757 = extract<63:56>(v4956)
  t758 = extract<55:48>(v4956)
  t759 = extract<47:40>(v4956)
  t760 = extract<39:32>(v4956)
  t761 = extract<31:24>(v4956)
  t762 = extract<23:16>(v4956)
  t763 = extract<15:8>(v4956)
  t764 = extract<63:56>(v5002)
  t765 = extract<55:48>(v5002)
  t766 = extract<47:40>(v5002)
  t767 = extract<39:32>(v5002)
  t768 = extract<31:24>(v5002)
  t769 = extract<23:16>(v5002)
  t770 = extract<15:8>(v5002)
  t771 = extract<63:56>(v5054)
  t772 = extract<55:48>(v5054)
  t773 = extract<47:40>(v5054)
  t774 = extract<39:32>(v5054)
  t775 = extract<31:24>(v5054)
  t776 = extract<23:16>(v5054)
  t777 = extract<15:8>(v5054)
  t778 = extract<63:56>(v5120)
  t779 = extract<55:48>(v5120)
  t780 = extract<47:40>(v5120)
  t781 = extract<39:32>(v5120)
  t782 = extract<31:24>(v5120)
  t783 = extract<23:16>(v5120)
  t784 = extract<15:8>(v5120)
  t785 = extract<31:0>(v5143)
  t786 = (v5150 | 0xf)
  t787 = (v5165 - v5163)
  t788 = (extract<31:0>(v5187) + extract<31:0>(v5143))
  t789 = (v5165 - v5198)
  t790 = (v5189 - (v5153 + zext<?>(v5207)))
  t791 = (v5213 + 0xf)
  t792 = extract<63:56>(v5259)
  t793 = extract<55:48>(v5259)
  t794 = extract<47:40>(v5259)
  t795 = extract<39:32>(v5259)
  t796 = extract<31:24>(v5259)
  t797 = extract<23:16>(v5259)
  t798 = extract<15:8>(v5259)
  t799 = extract<63:56>(v5292)
  t800 = extract<55:48>(v5292)
  t801 = extract<47:40>(v5292)
  t802 = extract<39:32>(v5292)
  t803 = extract<31:24>(v5292)
  t804 = extract<23:16>(v5292)
  t805 = extract<15:8>(v5292)
  t806 = extract<63:56>(v5323)
  t807 = extract<55:48>(v5323)
  t808 = extract<47:40>(v5323)
  t809 = extract<39:32>(v5323)
  t810 = extract<31:24>(v5323)
  t811 = extract<23:16>(v5323)
  t812 = extract<15:8>(v5323)
  t813 = extract<63:56>(v5509)
  t814 = extract<55:48>(v5509)
  t815 = extract<47:40>(v5509)
  t816 = extract<39:32>(v5509)
  t817 = extract<31:24>(v5509)
  t818 = extract<23:16>(v5509)
  t819 = extract<15:8>(v5509)
  t820 = extract<63:56>(v5564)
  t821 = extract<55:48>(v5564)
  t822 = extract<47:40>(v5564)
  t823 = extract<39:32>(v5564)
  t824 = extract<31:24>(v5564)
  t825 = extract<23:16>(v5564)
  t826 = extract<15:8>(v5564)
  t827 = concat(v5518, v5519, v5520, v5521, v5522, v5523, v5524, v5525, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t828 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5332, v5333, v5334, v5335, v5336, v5337, v5338, v5339)
  t829 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t830 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t831 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t832 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5301, v5302, v5303, v5304, v5305, v5306, v5307, v5308)
  t833 = concat(v5268, v5269, v5270, v5271, v5272, v5273, v5274, v5275, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t834 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t835 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t836 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5129, v5130, v5131, v5132, v5133, v5134, v5135, v5136)
  t837 = concat(v5063, v5064, v5065, v5066, v5067, v5068, v5069, v5070, v4978, v4979, v4980, v4981, v4982, v4983, v4984, v4985)
  t838 = extract<63:56>(v6567)
  t839 = extract<55:48>(v6567)
  t840 = extract<47:40>(v6567)
  t841 = extract<39:32>(v6567)
  t842 = extract<31:24>(v6567)
  t843 = extract<23:16>(v6567)
  t844 = extract<15:8>(v6567)
  t845 = extract<63:56>(v6588)
  t846 = extract<55:48>(v6588)
  t847 = extract<47:40>(v6588)
  t848 = extract<39:32>(v6588)
  t849 = extract<31:24>(v6588)
  t850 = extract<23:16>(v6588)
  t851 = extract<15:8>(v6588)
  t852 = extract<63:56>(v5722)
  t853 = extract<55:48>(v5722)
  t854 = extract<47:40>(v5722)
  t855 = extract<39:32>(v5722)
  t856 = extract<31:24>(v5722)
  t857 = extract<23:16>(v5722)
  t858 = extract<15:8>(v5722)
  t859 = extract<63:56>(v6649)
  t860 = extract<55:48>(v6649)
  t861 = extract<47:40>(v6649)
  t862 = extract<39:32>(v6649)
  t863 = extract<31:24>(v6649)
  t864 = extract<23:16>(v6649)
  t865 = extract<15:8>(v6649)
  t866 = extract<63:56>(v6662)
  t867 = extract<55:48>(v6662)
  t868 = extract<47:40>(v6662)
  t869 = extract<39:32>(v6662)
  t870 = extract<31:24>(v6662)
  t871 = extract<23:16>(v6662)
  t872 = extract<15:8>(v6662)
  t873 = extract<63:56>(v6675)
  t874 = extract<55:48>(v6675)
  t875 = extract<47:40>(v6675)
  t876 = extract<39:32>(v6675)
  t877 = extract<31:24>(v6675)
  t878 = extract<23:16>(v6675)
  t879 = extract<15:8>(v6675)
  t880 = (v6705 - v6716)
  t881 = extract<63:56>(v6804)
  t882 = extract<55:48>(v6804)
  t883 = extract<47:40>(v6804)
  t884 = extract<39:32>(v6804)
  t885 = extract<31:24>(v6804)
  t886 = extract<23:16>(v6804)
  t887 = extract<15:8>(v6804)
  t888 = extract<63:56>(v6819)
  t889 = extract<55:48>(v6819)
  t890 = extract<47:40>(v6819)
  t891 = extract<39:32>(v6819)
  t892 = extract<31:24>(v6819)
  t893 = extract<23:16>(v6819)
  t894 = extract<15:8>(v6819)
  t895 = extract<63:56>(v6796)
  t896 = extract<55:48>(v6796)
  t897 = extract<47:40>(v6796)
  t898 = extract<39:32>(v6796)
  t899 = extract<31:24>(v6796)
  t900 = extract<23:16>(v6796)
  t901 = extract<15:8>(v6796)
  t902 = extract<63:56>(v6933)
  t903 = extract<55:48>(v6933)
  t904 = extract<47:40>(v6933)
  t905 = extract<39:32>(v6933)
  t906 = extract<31:24>(v6933)
  t907 = extract<23:16>(v6933)
  t908 = extract<15:8>(v6933)
  t909 = extract<63:56>(v6971)
  t910 = extract<55:48>(v6971)
  t911 = extract<47:40>(v6971)
  t912 = extract<39:32>(v6971)
  t913 = extract<31:24>(v6971)
  t914 = extract<23:16>(v6971)
  t915 = extract<15:8>(v6971)
  t916 = extract<31:0>((0xffffffffffffffea + v6705))
  t917 = extract<63:56>(v7044)
  t918 = extract<55:48>(v7044)
  t919 = extract<47:40>(v7044)
  t920 = extract<39:32>(v7044)
  t921 = extract<31:24>(v7044)
  t922 = extract<23:16>(v7044)
  t923 = extract<15:8>(v7044)
  t924 = extract<63:56>(v7249)
  t925 = extract<55:48>(v7249)
  t926 = extract<47:40>(v7249)
  t927 = extract<39:32>(v7249)
  t928 = extract<31:24>(v7249)
  t929 = extract<23:16>(v7249)
  t930 = extract<15:8>(v7249)
  t931 = (v7344 - v7351)
  t932 = extract<63:56>(v6995)
  t933 = extract<55:48>(v6995)
  t934 = extract<47:40>(v6995)
  t935 = extract<39:32>(v6995)
  t936 = extract<31:24>(v6995)
  t937 = extract<23:16>(v6995)
  t938 = extract<15:8>(v6995)
  t939 = (extract<31:0>(v7368) & extract<31:0>(v7291))
  t940 = extract<63:56>(v7426)
  t941 = extract<55:48>(v7426)
  t942 = extract<47:40>(v7426)
  t943 = extract<39:32>(v7426)
  t944 = extract<31:24>(v7425)
  t945 = extract<23:16>(v7425)
  t946 = extract<15:8>(v7425)
  t947 = extract<31:0>(v6733)
  t948 = ((((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6705))
  t949 = zext<?>(v7613)
  t950 = extract<63:56>(v7615)
  t951 = extract<55:48>(v7615)
  t952 = extract<47:40>(v7615)
  t953 = extract<39:32>(v7615)
  t954 = extract<31:24>(v7614)
  t955 = extract<23:16>(v7614)
  t956 = extract<15:8>(v7614)
  t957 = (v7699 - v7706)
  t958 = extract<63:56>(v6544)
  t959 = extract<55:48>(v6544)
  t960 = extract<47:40>(v6544)
  t961 = extract<39:32>(v6544)
  t962 = extract<31:24>(v6544)
  t963 = extract<23:16>(v6544)
  t964 = extract<15:8>(v6544)
  t965 = (((v7637 == 1) ? 0x1 : 0x0) & (((~(v6727) & ~(v6731)) == 1) ? 0x1 : 0x0))
  t966 = zext<?>(v7778)
  t967 = (extract<31:0>(v7725) & v7779)
  t968 = extract<63:56>(v7783)
  t969 = extract<55:48>(v7783)
  t970 = extract<47:40>(v7783)
  t971 = extract<39:32>(v7783)
  t972 = extract<31:24>(v7782)
  t973 = extract<23:16>(v7782)
  t974 = extract<15:8>(v7782)
  t975 = extract<63:56>(v7812)
  t976 = extract<55:48>(v7812)
  t977 = extract<47:40>(v7812)
  t978 = extract<39:32>(v7812)
  t979 = extract<31:24>(v7812)
  t980 = extract<23:16>(v7812)
  t981 = extract<15:8>(v7812)
  t982 = (v6705 - v7862)
  t983 = extract<31:0>(v8067)
  t984 = (extract<7:0>(v8067) & (((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0))
  t985 = zext<?>(v8089)
  t986 = extract<63:56>(v8091)
  t987 = extract<55:48>(v8091)
  t988 = extract<47:40>(v8091)
  t989 = extract<39:32>(v8091)
  t990 = extract<31:24>(v8090)
  t991 = extract<23:16>(v8090)
  t992 = extract<15:8>(v8090)
  t993 = (v8175 - v8182)
  t994 = (((v8113 == 1) ? 0x1 : 0x0) & (((~(v7866) & ~(v7870)) == 1) ? 0x1 : 0x0))
  t995 = zext<?>(v8196)
  t996 = (extract<31:0>(v8194) & v8197)
  t997 = extract<63:56>(v8201)
  t998 = extract<55:48>(v8201)
  t999 = extract<47:40>(v8201)
  t1000 = extract<39:32>(v8201)
  t1001 = extract<31:24>(v8200)
  t1002 = extract<23:16>(v8200)
  t1003 = extract<15:8>(v8200)
  t1004 = (v8067 - v8307)
  t1005 = extract<63:56>(v8067)
  t1006 = extract<55:48>(v8067)
  t1007 = extract<47:40>(v8067)
  t1008 = extract<39:32>(v8067)
  t1009 = extract<31:24>(v8067)
  t1010 = extract<23:16>(v8067)
  t1011 = extract<15:8>(v8067)
  t1012 = extract<63:56>(v8378)
  t1013 = extract<55:48>(v8378)
  t1014 = extract<47:40>(v8378)
  t1015 = extract<39:32>(v8378)
  t1016 = extract<31:24>(v8378)
  t1017 = extract<23:16>(v8378)
  t1018 = extract<15:8>(v8378)
  t1019 = extract<31:0>(v8317)
  t1020 = (extract<7:0>(v8317) & (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0))
  t1021 = zext<?>(v8568)
  t1022 = extract<63:56>(v8570)
  t1023 = extract<55:48>(v8570)
  t1024 = extract<47:40>(v8570)
  t1025 = extract<39:32>(v8570)
  t1026 = extract<31:24>(v8569)
  t1027 = extract<23:16>(v8569)
  t1028 = extract<15:8>(v8569)
  t1029 = (v8652 - v8659)
  t1030 = (((v8592 == 1) ? 0x1 : 0x0) & (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0))
  t1031 = zext<?>(v8718)
  t1032 = (extract<31:0>(v8676) & v8719)
  t1033 = extract<63:56>(v8826)
  t1034 = extract<55:48>(v8826)
  t1035 = extract<47:40>(v8826)
  t1036 = extract<39:32>(v8826)
  t1037 = extract<31:24>(v8826)
  t1038 = extract<23:16>(v8826)
  t1039 = extract<15:8>(v8826)
  t1040 = extract<63:56>(v8872)
  t1041 = extract<55:48>(v8872)
  t1042 = extract<47:40>(v8872)
  t1043 = extract<39:32>(v8872)
  t1044 = extract<31:24>(v8872)
  t1045 = extract<23:16>(v8872)
  t1046 = extract<15:8>(v8872)
  t1047 = extract<63:56>(v8924)
  t1048 = extract<55:48>(v8924)
  t1049 = extract<47:40>(v8924)
  t1050 = extract<39:32>(v8924)
  t1051 = extract<31:24>(v8924)
  t1052 = extract<23:16>(v8924)
  t1053 = extract<15:8>(v8924)
  t1054 = extract<63:56>(v8990)
  t1055 = extract<55:48>(v8990)
  t1056 = extract<47:40>(v8990)
  t1057 = extract<39:32>(v8990)
  t1058 = extract<31:24>(v8990)
  t1059 = extract<23:16>(v8990)
  t1060 = extract<15:8>(v8990)
  t1061 = extract<31:0>(v9013)
  t1062 = (v9020 | 0xf)
  t1063 = (v9035 - v9033)
  t1064 = (extract<31:0>(v9057) + extract<31:0>(v9013))
  t1065 = (v9035 - v9068)
  t1066 = (v9059 - (v9023 + zext<?>(v9077)))
  t1067 = (v9083 + 0xf)
  t1068 = extract<63:56>(v9129)
  t1069 = extract<55:48>(v9129)
  t1070 = extract<47:40>(v9129)
  t1071 = extract<39:32>(v9129)
  t1072 = extract<31:24>(v9129)
  t1073 = extract<23:16>(v9129)
  t1074 = extract<15:8>(v9129)
  t1075 = extract<63:56>(v9162)
  t1076 = extract<55:48>(v9162)
  t1077 = extract<47:40>(v9162)
  t1078 = extract<39:32>(v9162)
  t1079 = extract<31:24>(v9162)
  t1080 = extract<23:16>(v9162)
  t1081 = extract<15:8>(v9162)
  t1082 = extract<63:56>(v9193)
  t1083 = extract<55:48>(v9193)
  t1084 = extract<47:40>(v9193)
  t1085 = extract<39:32>(v9193)
  t1086 = extract<31:24>(v9193)
  t1087 = extract<23:16>(v9193)
  t1088 = extract<15:8>(v9193)
  t1089 = extract<63:56>(v9379)
  t1090 = extract<55:48>(v9379)
  t1091 = extract<47:40>(v9379)
  t1092 = extract<39:32>(v9379)
  t1093 = extract<31:24>(v9379)
  t1094 = extract<23:16>(v9379)
  t1095 = extract<15:8>(v9379)
  t1096 = extract<63:56>(v9434)
  t1097 = extract<55:48>(v9434)
  t1098 = extract<47:40>(v9434)
  t1099 = extract<39:32>(v9434)
  t1100 = extract<31:24>(v9434)
  t1101 = extract<23:16>(v9434)
  t1102 = extract<15:8>(v9434)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008d0e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420be8f3: mov rbp, rsp
    rbp = v2770;

    // 0x1420be8fd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1420be905: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1420be911: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1420be91a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1420be922: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1420be931: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x1420be939: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420be96c: mov rsi, rdi
    rsi = v2880;

    // 0x1420be97f: imul r8, r13
    r8 = v2900;

    // 0x1420be9a3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1420be9af: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1420be9b7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1420be9de: mov r8, rdi
    r8 = v2880;

    // 0x1420be9f1: imul r9, r13
    r9 = v3009;

    // 0x1420bea1b: imul r8, r13
    r8 = v3056;

    // 0x1420bea4b: mov r9, rax
    r9 = v2962;

    // 0x1420bea4e: shr r9, cl
    r9 = t1;

    // 0x1420bea5b: mov r10, rbx
    r10 = v2846;

    // 0x1420bea5e: xor r10, r8
    r10 = t2;

    // 0x1420bea61: imul r10, r8
    r10 = t3;

    // 0x1420bea65: mov rcx, r10
    rcx = v3155;

    // 0x1420bea68: shr rcx, 0x3c
    rcx = t4;

    // 0x1420bea6c: mov r14, r10
    r14 = v3155;

    // 0x1420bea6f: shr r14, 0x20
    r14 = t5;

    // 0x1420bea73: shr r14, cl
    r14 = t6;

    // 0x1420bea80: mov rax, rbx
    rax = v2846;

    // 0x1420bea83: xor rbx, r11
    rbx = t7;

    // 0x1420bea86: imul rbx, r11
    rbx = t8;

    // 0x1420bea8a: mov rcx, rbx
    rcx = v3195;

    // 0x1420bea8d: shr rcx, 0x3c
    rcx = t9;

    // 0x1420bea91: mov rdi, rbx
    rdi = v3195;

    // 0x1420bea94: shr rdi, 0x20
    rdi = t10;

    // 0x1420bea98: shr rdi, cl
    rdi = t11;

    // 0x1420bea9b: xor r14, r10
    r14 = t12;

    // 0x1420bea9e: imul r14, r8
    r14 = t13;

    // 0x1420beaa2: xor rdi, rbx
    rdi = t14;

    // 0x1420beaa5: imul rdi, r11
    rdi = t15;

    // 0x1420beab3: mov r11, rax
    r11 = v3186;

    // 0x1420beab6: xor r11, r10
    r11 = t16;

    // 0x1420beab9: imul r11, r10
    r11 = t17;

    // 0x1420beabd: mov rcx, r11
    rcx = v3257;

    // 0x1420beac0: shr rcx, 0x3c
    rcx = t18;

    // 0x1420beac4: mov r8, r11
    r8 = v3257;

    // 0x1420beac7: shr r8, 0x20
    r8 = t19;

    // 0x1420beacb: shr r8, cl
    r8 = t20;

    // 0x1420beace: xor r8, r11
    r8 = t21;

    // 0x1420bead1: imul r8, r10
    r8 = t22;

    // 0x1420bead5: xor r8, rdi
    r8 = t23;

    // 0x1420beae2: mov r11, rax
    r11 = v3186;

    // 0x1420beae9: xor r11, r10
    r11 = t24;

    // 0x1420beaec: imul r11, r10
    r11 = t25;

    // 0x1420beaf0: mov rcx, r11
    rcx = v3326;

    // 0x1420beaf3: shr rcx, 0x3c
    rcx = t26;

    // 0x1420beaf7: mov rbx, r11
    rbx = v3326;

    // 0x1420beafa: shr rbx, 0x20
    rbx = t27;

    // 0x1420beafe: shr rbx, cl
    rbx = t28;

    // 0x1420beb0b: xor rcx, r8
    rcx = t29;

    // 0x1420beb0e: xor rbx, r11
    rbx = t30;

    // 0x1420beb11: imul rbx, r10
    rbx = t31;

    // 0x1420beb15: xor rbx, rdi
    rbx = t32;

    // 0x1420beb22: xor r10, rbx
    r10 = t33;

    // 0x1420beb25: xor r14, rdi
    r14 = t34;

    // 0x1420beb36: add r8, r14
    r8 = t35;

    // 0x1420beb3b: or r10, rcx
    r10 = t36;

    // 0x1420beb3e: sete bl
    rbx = t37;

    // 0x1420beb4b: mov r11, rax
    r11 = v3186;

    // 0x1420beb4e: xor r11, r10
    r11 = t38;

    // 0x1420beb51: imul r11, r10
    r11 = t39;

    // 0x1420beb55: mov rcx, r11
    rcx = v3446;

    // 0x1420beb58: shr rcx, 0x3c
    rcx = t40;

    // 0x1420beb5c: mov r14, r11
    r14 = v3446;

    // 0x1420beb5f: shr r14, 0x20
    r14 = t41;

    // 0x1420beb63: shr r14, cl
    r14 = t42;

    // 0x1420beb66: xor r14, r11
    r14 = t43;

    // 0x1420beb69: imul r14, r10
    r14 = t44;

    // 0x1420beb6d: xor r14, rdi
    r14 = t45;

    // 0x1420beb7f: sete al
    rax = t46;

    // 0x1420beb8c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2818;

    // 0x1420beb90: mov r11, r14
    r11 = v3514;

    // 0x1420beb93: xor r11, r10
    r11 = t47;

    // 0x1420beb96: imul r11, r10
    r11 = t48;

    // 0x1420beb9a: mov rcx, r11
    rcx = v3525;

    // 0x1420beb9d: shr rcx, 0x3c
    rcx = t49;

    // 0x1420beba1: mov rdi, r11
    rdi = v3525;

    // 0x1420beba4: shr rdi, 0x20
    rdi = t50;

    // 0x1420beba8: shr rdi, cl
    rdi = t51;

    // 0x1420bebb9: and eax, ebx
    rax = t52;

    // 0x1420bebbf: xor rdi, r11
    rdi = t53;

    // 0x1420bebc2: imul rdi, r10
    rdi = t54;

    // 0x1420bebd0: mov r10, r14
    r10 = v3514;

    // 0x1420bebd3: xor r10, r9
    r10 = t55;

    // 0x1420bebd6: imul r10, r9
    r10 = t56;

    // 0x1420bebda: mov rcx, r10
    rcx = v3608;

    // 0x1420bebdd: shr rcx, 0x3c
    rcx = t57;

    // 0x1420bebe1: mov rdx, r10
    rdx = v3608;

    // 0x1420bebe4: shr rdx, 0x20
    rdx = t58;

    // 0x1420bebe8: shr rdx, cl
    rdx = t59;

    // 0x1420bebeb: xor rdx, r10
    rdx = t60;

    // 0x1420bebee: imul rdx, r9
    rdx = t61;

    // 0x1420bebf2: xor rdi, rdx
    rdi = t62;

    // 0x1420bebff: mov r10, r14
    r10 = v3514;

    // 0x1420bec02: xor r10, r9
    r10 = t63;

    // 0x1420bec05: imul r10, r9
    r10 = t64;

    // 0x1420bec09: mov rcx, r10
    rcx = v3666;

    // 0x1420bec0c: shr rcx, 0x3c
    rcx = t65;

    // 0x1420bec10: mov r11, r10
    r11 = v3666;

    // 0x1420bec13: shr r11, 0x20
    r11 = t66;

    // 0x1420bec17: shr r11, cl
    r11 = t67;

    // 0x1420bec24: xor rcx, rdi
    rcx = t68;

    // 0x1420bec27: xor r11, r10
    r11 = t69;

    // 0x1420bec2a: imul r11, r9
    r11 = t70;

    // 0x1420bec2e: xor r11, rdx
    r11 = t71;

    // 0x1420bec3b: xor r9, r11
    r9 = t72;

    // 0x1420bec3e: imul r8, rax
    r8 = t73;

    // 0x1420bec52: sub rdi, r8
    rdi = t74;

    // 0x1420bec5c: imul rdi, rax
    rdi = v3746;

    // 0x1420bec60: or r9, rcx
    r9 = t75;

    // 0x1420bec63: sete bl
    rbx = t76;

    // 0x1420bec66: and bl, r13b
    rbx = t77;

    // 0x1420bec73: mov r9, r14
    r9 = v3514;

    // 0x1420bec76: xor r9, rax
    r9 = t78;

    // 0x1420bec79: imul r9, rax
    r9 = t79;

    // 0x1420bec7d: mov rcx, r9
    rcx = v3798;

    // 0x1420bec80: shr rcx, 0x3c
    rcx = t80;

    // 0x1420bec84: mov r10, r9
    r10 = v3798;

    // 0x1420bec87: shr r10, 0x20
    r10 = t81;

    // 0x1420bec8b: shr r10, cl
    r10 = t82;

    // 0x1420bec8e: xor r10, r9
    r10 = t83;

    // 0x1420bec91: imul r10, rax
    r10 = t84;

    // 0x1420bec95: xor r10, rdx
    r10 = t85;

    // 0x1420beca7: sete cl
    rcx = t86;

    // 0x1420becaa: mov r10, rcx
    r10 = v3862;

    // 0x1420becb7: mov r9, r14
    r9 = v3514;

    // 0x1420becba: xor r9, rax
    r9 = t87;

    // 0x1420becbd: imul r9, rax
    r9 = t88;

    // 0x1420becc1: mov rcx, r9
    rcx = v3877;

    // 0x1420becc4: shr rcx, 0x3c
    rcx = t89;

    // 0x1420beccc: mov r11, r9
    r11 = v3877;

    // 0x1420beccf: shr r11, 0x20
    r11 = t90;

    // 0x1420becd3: shr r11, cl
    r11 = t91;

    // 0x1420becd6: movzx ecx, bl
    rcx = t92;

    // 0x1420becd9: and r10d, ecx
    r10 = t93;

    // 0x1420bece0: xor r11, r9
    r11 = t94;

    // 0x1420bece3: imul r11, rax
    r11 = t95;

    // 0x1420bece7: xor r11, rdx
    r11 = t96;

    // 0x1420becee: add rdi, r8
    rdi = t97;

    // 0x1420becf1: mov rax, r11
    rax = v3951;

    // 0x1420becf4: sub rax, rdi
    rax = t98;

    // 0x1420bed01: add r11, rax
    r11 = t99;

    // 0x1420bed04: imul r11, r10
    r11 = t100;

    // 0x1420bed15: seta dl
    rdx = t101;

    // 0x1420bed18: add r11, rdi
    r11 = t102;

    // 0x1420bed25: mov r8, rsi
    r8 = v2960;

    // 0x1420bed28: xor r8, rdi
    r8 = t103;

    // 0x1420bed2b: imul r8, rdi
    r8 = t104;

    // 0x1420bed2f: mov rcx, r8
    rcx = v4032;

    // 0x1420bed32: shr rcx, 0x3c
    rcx = t105;

    // 0x1420bed36: mov rax, r8
    rax = v4032;

    // 0x1420bed39: shr rax, 0x20
    rax = t106;

    // 0x1420bed3d: shr rax, cl
    rax = t107;

    // 0x1420bed40: xor rax, r8
    rax = t108;

    // 0x1420bed4d: mov rbx, rsi
    rbx = v2960;

    // 0x1420bed50: xor rbx, r10
    rbx = t109;

    // 0x1420bed53: imul rbx, r10
    rbx = t110;

    // 0x1420bed57: mov rcx, rbx
    rcx = v4079;

    // 0x1420bed5a: shr rcx, 0x3c
    rcx = t111;

    // 0x1420bed5e: mov r8, rbx
    r8 = v4079;

    // 0x1420bed61: shr r8, 0x20
    r8 = t112;

    // 0x1420bed65: shr r8, cl
    r8 = t113;

    // 0x1420bed68: imul rax, rdi
    rax = t114;

    // 0x1420bed6c: xor r8, rbx
    r8 = t115;

    // 0x1420bed6f: imul r8, r10
    r8 = t116;

    // 0x1420bed73: xor r8, rax
    r8 = t117;

    // 0x1420bed80: mov r10, rsi
    r10 = v2960;

    // 0x1420bed83: xor r10, rdi
    r10 = t118;

    // 0x1420bed86: imul r10, rdi
    r10 = t119;

    // 0x1420bed8a: mov rcx, r10
    rcx = v4141;

    // 0x1420bed8d: shr rcx, 0x3c
    rcx = t120;

    // 0x1420bed91: mov rbx, r10
    rbx = v4141;

    // 0x1420bed94: shr rbx, 0x20
    rbx = t121;

    // 0x1420bed98: shr rbx, cl
    rbx = t122;

    // 0x1420beda5: xor rcx, r8
    rcx = t123;

    // 0x1420beda8: xor rbx, r10
    rbx = t124;

    // 0x1420bedab: imul rbx, rdi
    rbx = t125;

    // 0x1420bedaf: xor rbx, rax
    rbx = t126;

    // 0x1420bedbc: xor rdi, rbx
    rdi = t127;

    // 0x1420bedbf: mov r10, r15
    r10 = v2848;

    // 0x1420bedd1: sub r15, r11
    r15 = t128;

    // 0x1420beddc: imul r15, r8
    r15 = v4219;

    // 0x1420bede0: or rdi, rcx
    rdi = t129;

    // 0x1420bede3: sete bl
    rbx = t130;

    // 0x1420bedf0: mov r14, rsi
    r14 = v2960;

    // 0x1420bedf3: xor r14, rdi
    r14 = t131;

    // 0x1420bedf6: imul r14, rdi
    r14 = t132;

    // 0x1420bedfa: mov rcx, r14
    rcx = v4264;

    // 0x1420bedfd: shr rcx, 0x3c
    rcx = t133;

    // 0x1420bee01: mov r8, r14
    r8 = v4264;

    // 0x1420bee04: shr r8, 0x20
    r8 = t134;

    // 0x1420bee08: shr r8, cl
    r8 = t135;

    // 0x1420bee0b: xor r8, r14
    r8 = t136;

    // 0x1420bee0e: imul r8, rdi
    r8 = t137;

    // 0x1420bee12: and bl, dl
    rbx = t138;

    // 0x1420bee14: xor r8, rax
    r8 = t139;

    // 0x1420bee29: sete dl
    rdx = t140;

    // 0x1420bee2c: movzx ecx, bl
    rcx = t141;

    // 0x1420bee2f: and edx, ecx
    rdx = t142;

    // 0x1420bee31: mov r8, rdx
    r8 = v4337;

    // 0x1420bee42: xor rsi, rdx
    rsi = t143;

    // 0x1420bee45: imul rsi, rdx
    rsi = t144;

    // 0x1420bee49: mov rcx, rsi
    rcx = v4366;

    // 0x1420bee4c: shr rcx, 0x3c
    rcx = t145;

    // 0x1420bee50: mov rdi, rsi
    rdi = v4366;

    // 0x1420bee53: shr rdi, 0x20
    rdi = t146;

    // 0x1420bee57: shr rdi, cl
    rdi = t147;

    // 0x1420bee5a: xor rdi, rsi
    rdi = t148;

    // 0x1420bee5d: imul rdi, rdx
    rdi = t149;

    // 0x1420bee61: xor rdi, rax
    rdi = t150;

    // 0x1420bee64: sub rdi, r11
    rdi = t151;

    // 0x1420bee67: sub rdi, r15
    rdi = t152;

    // 0x1420bee74: add r9, rdi
    r9 = t153;

    // 0x1420bee77: imul r9, r8
    r9 = t154;

    // 0x1420bee88: mov r14, r10
    r14 = v4206;

    // 0x1420bee9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2947;

    // 0x1420beea1: mov rdi, rdx
    rdi = v4470;

    // 0x1420beea4: xor rdi, rax
    rdi = v4468;

    // 0x1420beeab: mov rcx, rdi
    rcx = v4481;

    // 0x1420beeb2: mov r8, rdi
    r8 = v4481;

    // 0x1420beec6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3076;

    // 0x1420beeca: mov r10, qword ptr [rbp - 8]
    r10 = v3114;

    // 0x1420beee3: mov rbx, rdx
    rbx = v4470;

    // 0x1420beee6: xor rbx, rdi
    rbx = v4538;

    // 0x1420beeed: mov rcx, rbx
    rcx = v4549;

    // 0x1420beef4: mov rax, rbx
    rax = v4549;

    // 0x1420bef12: mov rbx, rdx
    rbx = v4470;

    // 0x1420bef15: mov r10, rdx
    r10 = v4470;

    // 0x1420bef18: xor rbx, rdi
    rbx = v4596;

    // 0x1420bef1f: mov rcx, rbx
    rcx = v4609;

    // 0x1420bef26: mov r13, rbx
    r13 = v4609;

    // 0x1420bef5a: lea rsi, [r15 + r9]
    rsi = t155;

    // 0x1420bef5e: add rsi, r11
    rsi = t156;

    // 0x1420bef6b: sub rdi, rsi
    rdi = t157;

    // 0x1420bef72: imul rdi, r14
    rdi = v4695;

    // 0x1420bef8a: xor rdx, r13
    rdx = v4729;

    // 0x1420bef91: mov rcx, rdx
    rcx = v4738;

    // 0x1420bef98: mov rax, rdx
    rax = v4738;

    // 0x1420befcd: mov rax, r10
    rax = v4600;

    // 0x1420befd0: xor rax, rdx
    rax = v4811;

    // 0x1420befd7: mov rcx, rax
    rcx = v4822;

    // 0x1420befde: mov r10, rax
    r10 = v4822;

    // 0x1420beff8: mov rax, r10
    rax = v4871;

    // 0x1420beffb: sub rax, r11
    rax = t158;

    // 0x1420beffe: sub rax, r15
    rax = t159;

    // 0x1420bf001: sub rax, r9
    rax = t160;

    // 0x1420bf004: sub rax, rdi
    rax = t161;

    // 0x1420bf011: add rcx, rax
    rcx = t162;

    // 0x1420bf014: mov r12, qword ptr [rbp - 0x80]
    r12 = v2792;

    // 0x1420bf018: add rsi, r12
    rsi = t163;

    // 0x1420bf01b: add rsi, rdi
    rsi = t164;

    // 0x1420bf022: add rsi, rcx
    rsi = v4932;

    // 0x1420bf02f: lea rax, [rcx + rsi]
    rax = t165;

    // 0x1420bf033: add rax, 0x163ee
    rax = t166;

    // 0x1420bf03d: mov r15, qword ptr [rbp - 0x58]
    r15 = v2673;

    // 0x1420bf044: mov r8, qword ptr [rbp - 0x40]
    r8 = v3186;

    // 0x1420bf048: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x1420bf04f: sub rax, r8
    rax = t167;

    // 0x1420bf052: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3754;

    // 0x1420bf056: or rsi, qword ptr [rbp - 0x38]
    rsi = t168;

    // 0x1420bf05e: mov rdx, r14
    rdx = v4703;

    // 0x1420bf065: or rdx, r13
    rdx = v5022;

    // 0x1420bf068: or rdx, rsi
    rdx = t169;

    // 0x1420bf06b: or rdx, qword ptr [rbp - 0x20]
    rdx = t170;

    // 0x1420bf06f: imul rax, rdx
    rax = t171;

    // 0x1420bf073: add rax, r8
    rax = t172;

    // 0x1420bf084: mov r14, qword ptr [rbp - 0x50]
    r14 = v4206;

    // 0x1420bf08b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2818;

    // 0x1420bf08f: mov rdi, rbx
    rdi = v5084;

    // 0x1420bf092: sub rdi, rax
    rdi = t173;

    // 0x1420bf09f: add r8, rdi
    r8 = t174;

    // 0x1420bf0af: imul r8, rdx
    r8 = t175;

    // 0x1420bf0b3: add rdi, r8
    rdi = t176;

    // 0x1420bf0ba: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2962;

    // 0x1420bf0be: mov rax, rsi
    rax = v5139;

    // 0x1420bf0c1: shr rax, 0x29
    rax = t177;

    // 0x1420bf0c5: mov edi, eax
    rdi = t178;

    // 0x1420bf0c7: or edi, 0xf
    rdi = t179;

    // 0x1420bf0ca: lea r8, [rsi - 1]
    r8 = t180;

    // 0x1420bf0d8: and r8, r9
    r8 = t181;

    // 0x1420bf0e1: setne r11b
    r11 = t182;

    // 0x1420bf0e5: add r11d, eax
    r11 = t183;

    // 0x1420bf0e8: and r9, rsi
    r9 = t184;

    // 0x1420bf0ee: sbb r11d, edi
    r11 = t185;

    // 0x1420bf0f1: add r11d, 0xf
    r11 = t186;

    // 0x1420bf0f5: shl r11, 0x29
    r11 = t187;

    // 0x1420bf0f9: or r11, r9
    r11 = t188;

    // 0x1420bf0fc: mov rax, qword ptr [rbp - 0x40]
    rax = v3186;

    // 0x1420bf100: sub rax, r11
    rax = t189;

    // 0x1420bf103: imul rax, rdx
    rax = t190;

    // 0x1420bf107: add rax, r11
    rax = t191;

    // 0x1420bf111: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2947;

    // 0x1420bf115: sub rdi, rbx
    rdi = t192;

    // 0x1420bf118: imul rdi, rdx
    rdi = t193;

    // 0x1420bf11c: add rdi, rbx
    rdi = t194;

    // 0x1420bf126: sub rsi, rbx
    rsi = t195;

    // 0x1420bf129: imul rsi, rdx
    rsi = t196;

    // 0x1420bf12d: add rsi, rbx
    rsi = t197;

    // 0x1420bf144: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3391;

    // 0x1420bf148: add rsi, r12
    rsi = t198;

    // 0x1420bf14b: sub rax, rsi
    rax = t199;

    // 0x1420bf158: add rdx, rax
    rdx = t200;

    // 0x1420bf165: add rdi, qword ptr [rbp - 0x60]
    rdi = t201;

    // 0x1420bf169: imul rdi, qword ptr [rbp - 0x38]
    rdi = t202;

    // 0x1420bf174: sub r8, rdi
    r8 = t203;

    // 0x1420bf177: mov rax, qword ptr [rbp - 8]
    rax = v4703;

    // 0x1420bf17b: imul r8, rax
    r8 = v5395;

    // 0x1420bf17f: sub r10, rdi
    r10 = t204;

    // 0x1420bf182: sub r10, r8
    r10 = t205;

    // 0x1420bf18f: add r9, r10
    r9 = t206;

    // 0x1420bf196: or r13, rax
    r13 = v5403;

    // 0x1420bf1a6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5002;

    // 0x1420bf1aa: imul rdx, rbx
    rdx = t207;

    // 0x1420bf1ae: sub rax, rsi
    rax = t208;

    // 0x1420bf1b1: sub rax, rdx
    rax = t209;

    // 0x1420bf1be: add r10, rax
    r10 = t210;

    // 0x1420bf1c1: add rdx, rsi
    rdx = t211;

    // 0x1420bf1ce: add rax, rdx
    rax = t212;

    // 0x1420bf1d1: imul r10, r13
    r10 = v5479;

    // 0x1420bf1d5: add rax, r10
    rax = t213;

    // 0x1420bf1df: mov r10, qword ptr [rbp - 0x90]
    r10 = v2833;

    // 0x1420bf1e9: add r12, rdi
    r12 = t214;

    // 0x1420bf1ec: add r12, r8
    r12 = t215;

    // 0x1420bf1f9: add rax, r12
    rax = t216;

    // 0x1420bf1fc: add rax, r9
    rax = v5556;

    // 0x1420bf206: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3568;

    // 0x1420bf20a: imul rcx, rdx
    rcx = t217;

    // 0x1420bf218: imul rax, rdx
    rax = t218;

    // 0x1420bf226: add rdx, rax
    rdx = t219;

    // 0x1420bf229: imul rdx, rbx
    rdx = t220;

    // 0x1420bf22d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4337;

    // 0x1420bf231: or rsi, qword ptr [rbp - 0x28]
    rsi = t221;

    // 0x1420bf235: sub rax, rdx
    rax = t222;

    // 0x1420bf242: add rdi, rax
    rdi = t223;

    // 0x1420bf245: imul rdi, rsi
    rdi = t224;

    // 0x1420bf249: sub rax, rdi
    rax = t225;

    // 0x1420bf256: add r8, rax
    r8 = t226;

    // 0x1420bf259: imul r8, r13
    r8 = v5650;

    // 0x1420bf25d: add rcx, r10
    rcx = t227;

    // 0x1420bf260: add rcx, rdx
    rcx = t228;

    // 0x1420bf263: add rcx, rdi
    rcx = t229;

    // 0x1420bf266: add rcx, r8
    rcx = t230;

    // 0x1420bf273: add rax, rcx
    rax = t231;

    // 0x1420bf276: add rax, qword ptr [rbp - 0x10]
    rax = t232;

    // 0x1420bf27a: mov r12, r15
    r12 = v4975;

    // 0x1420bf284: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5509;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5564;

    // 0x14038d534: mov rsp, r12
    rsp = v5712;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t233;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;

    // 0x14038d54f: add rsp, rax
    rsp = t245;

    // 0x14038d56b: mov r12, rsp
    r12 = v6535;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t246;

    // 0x14038d572: sub rsp, 8
    rsp = t247;

    // 0x1426387b8: mov rax, qword ptr [r12]
    rax = v4956;

    // 0x1426387c6: add rcx, rax
    rcx = t248;

    // 0x1426387d7: add rdx, rax
    rdx = t249;

    // 0x1426387e2: add rcx, qword ptr [r12 + 0xc0]
    rcx = t250;

    // 0x1426387f4: add rax, rcx
    rax = t251;

    // 0x1420be8f2: push rbp
    rsp = t252;

    // 0x1420be8f3: mov rbp, rsp
    rbp = v6627;

    // 0x1420be8f6: sub rsp, 0x98
    rsp = t253;

    // 0x1420be8fd: mov rax, qword ptr [r12]
    rax = v6567;

    // 0x1420be905: mov rax, qword ptr [r12 + 8]
    rax = v5054;

    // 0x1420be911: mov rax, qword ptr [r12 + 0x30]
    rax = v5120;

    // 0x1420be931: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v5259;

    // 0x1420be939: mov r15, qword ptr [r12 + 0x198]
    r15 = v6588;

    // 0x1420be94b: xor rdx, r15
    rdx = t254;

    // 0x1420be95e: seta r13b
    r13 = t255;

    // 0x1420be962: lea rdi, [rbp - 0x98]
    rdi = t256;

    // 0x1420be969: sub rdi, rcx
    rdi = t257;

    // 0x1420be96c: mov rsi, rdi
    rsi = v6737;

    // 0x1420be96f: sub rsi, rdx
    rsi = t258;

    // 0x1420be97c: add r8, rsi
    r8 = t259;

    // 0x1420be97f: imul r8, r13
    r8 = t260;

    // 0x1420be983: add rdx, rcx
    rdx = t261;

    // 0x1420be986: add rdx, r8
    rdx = t262;

    // 0x1420be993: xor rsi, r15
    rsi = t263;

    // 0x1420be9a0: add r8, rsi
    r8 = t264;

    // 0x1420be9a3: mov rax, qword ptr [r12 + 0xf0]
    rax = v5292;

    // 0x1420be9af: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1420be9b7: mov rax, qword ptr [r12 + 0x170]
    rax = v5323;

    // 0x1420be9db: xor rdx, r15
    rdx = t265;

    // 0x1420be9de: mov r8, rdi
    r8 = v6737;

    // 0x1420be9e1: sub r8, rdx
    r8 = t266;

    // 0x1420be9ee: add r9, r8
    r9 = t267;

    // 0x1420be9f1: imul r9, r13
    r9 = t268;

    // 0x1420be9f5: add rdx, rcx
    rdx = t269;

    // 0x1420be9f8: add rdx, r9
    rdx = t270;

    // 0x1420bea05: xor r9, r15
    r9 = t271;

    // 0x1420bea08: sub rdi, r9
    rdi = t272;

    // 0x1420bea15: add r8, rdi
    r8 = t273;

    // 0x1420bea18: add r9, rcx
    r9 = t274;

    // 0x1420bea1b: imul r8, r13
    r8 = t275;

    // 0x1420bea1f: add r9, r8
    r9 = t276;

    // 0x1420bea30: xor rcx, r15
    rcx = t277;

    // 0x1420bea40: add rdi, rcx
    rdi = t278;

    // 0x1420bea47: lea ecx, [r15 - 0x16]
    rcx = t279;

    // 0x1420bea4b: mov r9, rax
    r9 = v6819;

    // 0x1420bea4e: shr r9, cl
    r9 = t280;

    // 0x1420bea5b: mov r10, rbx
    r10 = v6703;

    // 0x1420bea5e: xor r10, r8
    r10 = t281;

    // 0x1420bea61: imul r10, r8
    r10 = t282;

    // 0x1420bea65: mov rcx, r10
    rcx = v7013;

    // 0x1420bea68: shr rcx, 0x3c
    rcx = t283;

    // 0x1420bea6c: mov r14, r10
    r14 = v7013;

    // 0x1420bea6f: shr r14, 0x20
    r14 = t284;

    // 0x1420bea73: shr r14, cl
    r14 = t285;

    // 0x1420bea80: mov rax, rbx
    rax = v6703;

    // 0x1420bea83: xor rbx, r11
    rbx = t286;

    // 0x1420bea86: imul rbx, r11
    rbx = t287;

    // 0x1420bea8a: mov rcx, rbx
    rcx = v7053;

    // 0x1420bea8d: shr rcx, 0x3c
    rcx = t288;

    // 0x1420bea91: mov rdi, rbx
    rdi = v7053;

    // 0x1420bea94: shr rdi, 0x20
    rdi = t289;

    // 0x1420bea98: shr rdi, cl
    rdi = t290;

    // 0x1420bea9b: xor r14, r10
    r14 = t291;

    // 0x1420bea9e: imul r14, r8
    r14 = t292;

    // 0x1420beaa2: xor rdi, rbx
    rdi = t293;

    // 0x1420beaa5: imul rdi, r11
    rdi = t294;

    // 0x1420beab3: mov r11, rax
    r11 = v7044;

    // 0x1420beab6: xor r11, r10
    r11 = t295;

    // 0x1420beab9: imul r11, r10
    r11 = t296;

    // 0x1420beabd: mov rcx, r11
    rcx = v7115;

    // 0x1420beac0: shr rcx, 0x3c
    rcx = t297;

    // 0x1420beac4: mov r8, r11
    r8 = v7115;

    // 0x1420beac7: shr r8, 0x20
    r8 = t298;

    // 0x1420beacb: shr r8, cl
    r8 = t299;

    // 0x1420beace: xor r8, r11
    r8 = t300;

    // 0x1420bead1: imul r8, r10
    r8 = t301;

    // 0x1420bead5: xor r8, rdi
    r8 = t302;

    // 0x1420beae2: mov r11, rax
    r11 = v7044;

    // 0x1420beae9: xor r11, r10
    r11 = t303;

    // 0x1420beaec: imul r11, r10
    r11 = t304;

    // 0x1420beaf0: mov rcx, r11
    rcx = v7184;

    // 0x1420beaf3: shr rcx, 0x3c
    rcx = t305;

    // 0x1420beaf7: mov rbx, r11
    rbx = v7184;

    // 0x1420beafa: shr rbx, 0x20
    rbx = t306;

    // 0x1420beafe: shr rbx, cl
    rbx = t307;

    // 0x1420beb0b: xor rcx, r8
    rcx = t308;

    // 0x1420beb0e: xor rbx, r11
    rbx = t309;

    // 0x1420beb11: imul rbx, r10
    rbx = t310;

    // 0x1420beb15: xor rbx, rdi
    rbx = t311;

    // 0x1420beb22: xor r10, rbx
    r10 = t312;

    // 0x1420beb25: xor r14, rdi
    r14 = t313;

    // 0x1420beb36: add r8, r14
    r8 = t314;

    // 0x1420beb3b: or r10, rcx
    r10 = t315;

    // 0x1420beb3e: sete bl
    rbx = t316;

    // 0x1420beb4b: mov r11, rax
    r11 = v7044;

    // 0x1420beb4e: xor r11, r10
    r11 = t317;

    // 0x1420beb51: imul r11, r10
    r11 = t318;

    // 0x1420beb55: mov rcx, r11
    rcx = v7304;

    // 0x1420beb58: shr rcx, 0x3c
    rcx = t319;

    // 0x1420beb5c: mov r14, r11
    r14 = v7304;

    // 0x1420beb5f: shr r14, 0x20
    r14 = t320;

    // 0x1420beb63: shr r14, cl
    r14 = t321;

    // 0x1420beb66: xor r14, r11
    r14 = t322;

    // 0x1420beb69: imul r14, r10
    r14 = t323;

    // 0x1420beb6d: xor r14, rdi
    r14 = t324;

    // 0x1420beb7f: sete al
    rax = t325;

    // 0x1420beb8c: mov r14, qword ptr [rbp - 0x30]
    r14 = v6675;

    // 0x1420beb90: mov r11, r14
    r11 = v7372;

    // 0x1420beb93: xor r11, r10
    r11 = t326;

    // 0x1420beb96: imul r11, r10
    r11 = t327;

    // 0x1420beb9a: mov rcx, r11
    rcx = v7383;

    // 0x1420beb9d: shr rcx, 0x3c
    rcx = t328;

    // 0x1420beba1: mov rdi, r11
    rdi = v7383;

    // 0x1420beba4: shr rdi, 0x20
    rdi = t329;

    // 0x1420beba8: shr rdi, cl
    rdi = t330;

    // 0x1420bebb9: and eax, ebx
    rax = t331;

    // 0x1420bebbf: xor rdi, r11
    rdi = t332;

    // 0x1420bebc2: imul rdi, r10
    rdi = t333;

    // 0x1420bebd0: mov r10, r14
    r10 = v7372;

    // 0x1420bebd3: xor r10, r9
    r10 = t334;

    // 0x1420bebd6: imul r10, r9
    r10 = t335;

    // 0x1420bebda: mov rcx, r10
    rcx = v7466;

    // 0x1420bebdd: shr rcx, 0x3c
    rcx = t336;

    // 0x1420bebe1: mov rdx, r10
    rdx = v7466;

    // 0x1420bebe4: shr rdx, 0x20
    rdx = t337;

    // 0x1420bebe8: shr rdx, cl
    rdx = t338;

    // 0x1420bebeb: xor rdx, r10
    rdx = t339;

    // 0x1420bebee: imul rdx, r9
    rdx = t340;

    // 0x1420bebf2: xor rdi, rdx
    rdi = t341;

    // 0x1420bebff: mov r10, r14
    r10 = v7372;

    // 0x1420bec02: xor r10, r9
    r10 = t342;

    // 0x1420bec05: imul r10, r9
    r10 = t343;

    // 0x1420bec09: mov rcx, r10
    rcx = v7524;

    // 0x1420bec0c: shr rcx, 0x3c
    rcx = t344;

    // 0x1420bec10: mov r11, r10
    r11 = v7524;

    // 0x1420bec13: shr r11, 0x20
    r11 = t345;

    // 0x1420bec17: shr r11, cl
    r11 = t346;

    // 0x1420bec24: xor rcx, rdi
    rcx = t347;

    // 0x1420bec27: xor r11, r10
    r11 = t348;

    // 0x1420bec2a: imul r11, r9
    r11 = t349;

    // 0x1420bec2e: xor r11, rdx
    r11 = t350;

    // 0x1420bec3b: xor r9, r11
    r9 = t351;

    // 0x1420bec3e: imul r8, rax
    r8 = t352;

    // 0x1420bec42: mov ebx, r13d
    rbx = t353;

    // 0x1420bec45: and bl, r15b
    rbx = t354;

    // 0x1420bec52: sub rdi, r8
    rdi = t355;

    // 0x1420bec55: movzx eax, bl
    rax = t356;

    // 0x1420bec5c: imul rdi, rax
    rdi = t357;

    // 0x1420bec60: or r9, rcx
    r9 = t358;

    // 0x1420bec63: sete bl
    rbx = t359;

    // 0x1420bec66: and bl, r13b
    rbx = t360;

    // 0x1420bec73: mov r9, r14
    r9 = v7372;

    // 0x1420bec76: xor r9, rax
    r9 = t361;

    // 0x1420bec79: imul r9, rax
    r9 = t362;

    // 0x1420bec7d: mov rcx, r9
    rcx = v7659;

    // 0x1420bec80: shr rcx, 0x3c
    rcx = t363;

    // 0x1420bec84: mov r10, r9
    r10 = v7659;

    // 0x1420bec87: shr r10, 0x20
    r10 = t364;

    // 0x1420bec8b: shr r10, cl
    r10 = t365;

    // 0x1420bec8e: xor r10, r9
    r10 = t366;

    // 0x1420bec91: imul r10, rax
    r10 = t367;

    // 0x1420bec95: xor r10, rdx
    r10 = t368;

    // 0x1420beca7: sete cl
    rcx = t369;

    // 0x1420becaa: mov r10, rcx
    r10 = v7723;

    // 0x1420becb7: mov r9, r14
    r9 = v7372;

    // 0x1420becba: xor r9, rax
    r9 = t370;

    // 0x1420becbd: imul r9, rax
    r9 = t371;

    // 0x1420becc1: mov rcx, r9
    rcx = v7738;

    // 0x1420becc4: shr rcx, 0x3c
    rcx = t372;

    // 0x1420beccc: mov r11, r9
    r11 = v7738;

    // 0x1420beccf: shr r11, 0x20
    r11 = t373;

    // 0x1420becd3: shr r11, cl
    r11 = t374;

    // 0x1420becd6: movzx ecx, bl
    rcx = t375;

    // 0x1420becd9: and r10d, ecx
    r10 = t376;

    // 0x1420bece0: xor r11, r9
    r11 = t377;

    // 0x1420bece3: imul r11, rax
    r11 = t378;

    // 0x1420bece7: xor r11, rdx
    r11 = t379;

    // 0x1420becee: add rdi, r8
    rdi = t380;

    // 0x1420becf1: mov rax, r11
    rax = v7812;

    // 0x1420becf4: sub rax, rdi
    rax = t381;

    // 0x1420bed01: add r11, rax
    r11 = t382;

    // 0x1420bed04: imul r11, r10
    r11 = t383;

    // 0x1420bed15: seta dl
    rdx = t384;

    // 0x1420bed18: add r11, rdi
    r11 = t385;

    // 0x1420bed25: mov r8, rsi
    r8 = v6817;

    // 0x1420bed28: xor r8, rdi
    r8 = t386;

    // 0x1420bed2b: imul r8, rdi
    r8 = t387;

    // 0x1420bed2f: mov rcx, r8
    rcx = v7893;

    // 0x1420bed32: shr rcx, 0x3c
    rcx = t388;

    // 0x1420bed36: mov rax, r8
    rax = v7893;

    // 0x1420bed39: shr rax, 0x20
    rax = t389;

    // 0x1420bed3d: shr rax, cl
    rax = t390;

    // 0x1420bed40: xor rax, r8
    rax = t391;

    // 0x1420bed4d: mov rbx, rsi
    rbx = v6817;

    // 0x1420bed50: xor rbx, r10
    rbx = t392;

    // 0x1420bed53: imul rbx, r10
    rbx = t393;

    // 0x1420bed57: mov rcx, rbx
    rcx = v7940;

    // 0x1420bed5a: shr rcx, 0x3c
    rcx = t394;

    // 0x1420bed5e: mov r8, rbx
    r8 = v7940;

    // 0x1420bed61: shr r8, 0x20
    r8 = t395;

    // 0x1420bed65: shr r8, cl
    r8 = t396;

    // 0x1420bed68: imul rax, rdi
    rax = t397;

    // 0x1420bed6c: xor r8, rbx
    r8 = t398;

    // 0x1420bed6f: imul r8, r10
    r8 = t399;

    // 0x1420bed73: xor r8, rax
    r8 = t400;

    // 0x1420bed80: mov r10, rsi
    r10 = v6817;

    // 0x1420bed83: xor r10, rdi
    r10 = t401;

    // 0x1420bed86: imul r10, rdi
    r10 = t402;

    // 0x1420bed8a: mov rcx, r10
    rcx = v8002;

    // 0x1420bed8d: shr rcx, 0x3c
    rcx = t403;

    // 0x1420bed91: mov rbx, r10
    rbx = v8002;

    // 0x1420bed94: shr rbx, 0x20
    rbx = t404;

    // 0x1420bed98: shr rbx, cl
    rbx = t405;

    // 0x1420beda5: xor rcx, r8
    rcx = t406;

    // 0x1420beda8: xor rbx, r10
    rbx = t407;

    // 0x1420bedab: imul rbx, rdi
    rbx = t408;

    // 0x1420bedaf: xor rbx, rax
    rbx = t409;

    // 0x1420bedbc: xor rdi, rbx
    rdi = t410;

    // 0x1420bedbf: mov r10, r15
    r10 = v6705;

    // 0x1420bedc2: mov ebx, r10d
    rbx = t411;

    // 0x1420bedc5: and bl, dl
    rbx = t412;

    // 0x1420bedd1: sub r15, r11
    r15 = t413;

    // 0x1420bedd4: movzx r8d, bl
    r8 = t414;

    // 0x1420beddc: imul r15, r8
    r15 = t415;

    // 0x1420bede0: or rdi, rcx
    rdi = t416;

    // 0x1420bede3: sete bl
    rbx = t417;

    // 0x1420bedf0: mov r14, rsi
    r14 = v6817;

    // 0x1420bedf3: xor r14, rdi
    r14 = t418;

    // 0x1420bedf6: imul r14, rdi
    r14 = t419;

    // 0x1420bedfa: mov rcx, r14
    rcx = v8128;

    // 0x1420bedfd: shr rcx, 0x3c
    rcx = t420;

    // 0x1420bee01: mov r8, r14
    r8 = v8128;

    // 0x1420bee04: shr r8, 0x20
    r8 = t421;

    // 0x1420bee08: shr r8, cl
    r8 = t422;

    // 0x1420bee0b: xor r8, r14
    r8 = t423;

    // 0x1420bee0e: imul r8, rdi
    r8 = t424;

    // 0x1420bee12: and bl, dl
    rbx = t425;

    // 0x1420bee14: xor r8, rax
    r8 = t426;

    // 0x1420bee29: sete dl
    rdx = t427;

    // 0x1420bee2c: movzx ecx, bl
    rcx = t428;

    // 0x1420bee2f: and edx, ecx
    rdx = t429;

    // 0x1420bee31: mov r8, rdx
    r8 = v8201;

    // 0x1420bee42: xor rsi, rdx
    rsi = t430;

    // 0x1420bee45: imul rsi, rdx
    rsi = t431;

    // 0x1420bee49: mov rcx, rsi
    rcx = v8230;

    // 0x1420bee4c: shr rcx, 0x3c
    rcx = t432;

    // 0x1420bee50: mov rdi, rsi
    rdi = v8230;

    // 0x1420bee53: shr rdi, 0x20
    rdi = t433;

    // 0x1420bee57: shr rdi, cl
    rdi = t434;

    // 0x1420bee5a: xor rdi, rsi
    rdi = t435;

    // 0x1420bee5d: imul rdi, rdx
    rdi = t436;

    // 0x1420bee61: xor rdi, rax
    rdi = t437;

    // 0x1420bee64: sub rdi, r11
    rdi = t438;

    // 0x1420bee67: sub rdi, r15
    rdi = t439;

    // 0x1420bee74: add r9, rdi
    r9 = t440;

    // 0x1420bee77: imul r9, r8
    r9 = t441;

    // 0x1420bee88: mov r14, r10
    r14 = v8067;

    // 0x1420bee8f: seta r12b
    r12 = t442;

    // 0x1420bee9d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6804;

    // 0x1420beea1: mov rdi, rdx
    rdi = v8334;

    // 0x1420beea4: xor rdi, rax
    rdi = t443;

    // 0x1420beea7: imul rdi, rax
    rdi = t444;

    // 0x1420beeab: mov rcx, rdi
    rcx = v8345;

    // 0x1420beeae: shr rcx, 0x3c
    rcx = t445;

    // 0x1420beeb2: mov r8, rdi
    r8 = v8345;

    // 0x1420beeb5: shr r8, 0x20
    r8 = t446;

    // 0x1420beeb9: shr r8, cl
    r8 = t447;

    // 0x1420beec6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6933;

    // 0x1420beeca: mov r10, qword ptr [rbp - 8]
    r10 = v6971;

    // 0x1420beed2: xor r8, rdi
    r8 = t448;

    // 0x1420beed5: imul r8, rax
    r8 = t449;

    // 0x1420beee3: mov rbx, rdx
    rbx = v8334;

    // 0x1420beee6: xor rbx, rdi
    rbx = t450;

    // 0x1420beee9: imul rbx, rdi
    rbx = t451;

    // 0x1420beeed: mov rcx, rbx
    rcx = v8413;

    // 0x1420beef0: shr rcx, 0x3c
    rcx = t452;

    // 0x1420beef4: mov rax, rbx
    rax = v8413;

    // 0x1420beef7: shr rax, 0x20
    rax = t453;

    // 0x1420beefb: shr rax, cl
    rax = t454;

    // 0x1420beefe: xor rax, rbx
    rax = t455;

    // 0x1420bef01: imul rax, rdi
    rax = t456;

    // 0x1420bef05: xor rax, r8
    rax = t457;

    // 0x1420bef12: mov rbx, rdx
    rbx = v8334;

    // 0x1420bef15: mov r10, rdx
    r10 = v8334;

    // 0x1420bef18: xor rbx, rdi
    rbx = t458;

    // 0x1420bef1b: imul rbx, rdi
    rbx = t459;

    // 0x1420bef1f: mov rcx, rbx
    rcx = v8473;

    // 0x1420bef22: shr rcx, 0x3c
    rcx = t460;

    // 0x1420bef26: mov r13, rbx
    r13 = v8473;

    // 0x1420bef29: shr r13, 0x20
    r13 = t461;

    // 0x1420bef2d: shr r13, cl
    r13 = t462;

    // 0x1420bef3a: xor rcx, rax
    rcx = t463;

    // 0x1420bef3d: xor r13, rbx
    r13 = t464;

    // 0x1420bef40: imul r13, rdi
    r13 = t465;

    // 0x1420bef44: xor r13, r8
    r13 = t466;

    // 0x1420bef51: xor rbx, r13
    rbx = t467;

    // 0x1420bef54: mov r13d, r14d
    r13 = t468;

    // 0x1420bef57: and r13b, r12b
    r13 = t469;

    // 0x1420bef5a: lea rsi, [r15 + r9]
    rsi = t470;

    // 0x1420bef5e: add rsi, r11
    rsi = t471;

    // 0x1420bef6b: sub rdi, rsi
    rdi = t472;

    // 0x1420bef6e: movzx r14d, r13b
    r14 = t473;

    // 0x1420bef72: imul rdi, r14
    rdi = t474;

    // 0x1420bef7a: or rbx, rcx
    rbx = t475;

    // 0x1420bef7d: sete bl
    rbx = t476;

    // 0x1420bef8a: xor rdx, r13
    rdx = t477;

    // 0x1420bef8d: imul rdx, r13
    rdx = t478;

    // 0x1420bef91: mov rcx, rdx
    rcx = v8605;

    // 0x1420bef94: shr rcx, 0x3c
    rcx = t479;

    // 0x1420bef98: mov rax, rdx
    rax = v8605;

    // 0x1420bef9b: shr rax, 0x20
    rax = t480;

    // 0x1420bef9f: shr rax, cl
    rax = t481;

    // 0x1420befa2: xor rax, rdx
    rax = t482;

    // 0x1420befa5: imul rax, r13
    rax = t483;

    // 0x1420befa9: and bl, r12b
    rbx = t484;

    // 0x1420befac: xor rax, r8
    rax = t485;

    // 0x1420befbf: sete r13b
    r13 = t486;

    // 0x1420befcd: mov rax, r10
    rax = v8464;

    // 0x1420befd0: xor rax, rdx
    rax = t487;

    // 0x1420befd3: imul rax, rdx
    rax = t488;

    // 0x1420befd7: mov rcx, rax
    rcx = v8689;

    // 0x1420befda: shr rcx, 0x3c
    rcx = t489;

    // 0x1420befde: mov r10, rax
    r10 = v8689;

    // 0x1420befe1: shr r10, 0x20
    r10 = t490;

    // 0x1420befe5: shr r10, cl
    r10 = t491;

    // 0x1420befe8: movzx ecx, bl
    rcx = t492;

    // 0x1420befeb: and r13d, ecx
    r13 = t493;

    // 0x1420befee: xor r10, rax
    r10 = t494;

    // 0x1420beff1: imul r10, rdx
    r10 = t495;

    // 0x1420beff5: xor r10, r8
    r10 = t496;

    // 0x1420beff8: mov rax, r10
    rax = v8741;

    // 0x1420beffb: sub rax, r11
    rax = t497;

    // 0x1420beffe: sub rax, r15
    rax = t498;

    // 0x1420bf001: sub rax, r9
    rax = t499;

    // 0x1420bf004: sub rax, rdi
    rax = t500;

    // 0x1420bf011: add rcx, rax
    rcx = t501;

    // 0x1420bf014: mov r12, qword ptr [rbp - 0x80]
    r12 = v6649;

    // 0x1420bf018: add rsi, r12
    rsi = t502;

    // 0x1420bf01b: add rsi, rdi
    rsi = t503;

    // 0x1420bf01e: imul rcx, r13
    rcx = t504;

    // 0x1420bf022: add rsi, rcx
    rsi = t505;

    // 0x1420bf02f: lea rax, [rcx + rsi]
    rax = t506;

    // 0x1420bf033: add rax, 0x163ee
    rax = t507;

    // 0x1420bf03d: mov r15, qword ptr [rbp - 0x58]
    r15 = v6544;

    // 0x1420bf044: mov r8, qword ptr [rbp - 0x40]
    r8 = v7044;

    // 0x1420bf048: mov rax, qword ptr [rbp - 0x88]
    rax = v6662;

    // 0x1420bf04f: sub rax, r8
    rax = t508;

    // 0x1420bf052: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7615;

    // 0x1420bf056: or rsi, qword ptr [rbp - 0x38]
    rsi = t509;

    // 0x1420bf05e: mov rdx, r14
    rdx = v8570;

    // 0x1420bf061: or rdx, qword ptr [rbp - 0x28]
    rdx = t510;

    // 0x1420bf065: or rdx, r13
    rdx = t511;

    // 0x1420bf068: or rdx, rsi
    rdx = t512;

    // 0x1420bf06b: or rdx, qword ptr [rbp - 0x20]
    rdx = t513;

    // 0x1420bf06f: imul rax, rdx
    rax = t514;

    // 0x1420bf073: add rax, r8
    rax = t515;

    // 0x1420bf084: mov r14, qword ptr [rbp - 0x50]
    r14 = v8067;

    // 0x1420bf088: xor rax, r14
    rax = t516;

    // 0x1420bf08b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6675;

    // 0x1420bf08f: mov rdi, rbx
    rdi = v8954;

    // 0x1420bf092: sub rdi, rax
    rdi = t517;

    // 0x1420bf09f: add r8, rdi
    r8 = t518;

    // 0x1420bf0ac: add rdi, rax
    rdi = t519;

    // 0x1420bf0af: imul r8, rdx
    r8 = t520;

    // 0x1420bf0b3: add rdi, r8
    rdi = t521;

    // 0x1420bf0ba: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6819;

    // 0x1420bf0be: mov rax, rsi
    rax = v9009;

    // 0x1420bf0c1: shr rax, 0x29
    rax = t522;

    // 0x1420bf0c5: mov edi, eax
    rdi = t523;

    // 0x1420bf0c7: or edi, 0xf
    rdi = t524;

    // 0x1420bf0ca: lea r8, [rsi - 1]
    r8 = t525;

    // 0x1420bf0d8: and r8, r9
    r8 = t526;

    // 0x1420bf0e1: setne r11b
    r11 = t527;

    // 0x1420bf0e5: add r11d, eax
    r11 = t528;

    // 0x1420bf0e8: and r9, rsi
    r9 = t529;

    // 0x1420bf0ee: sbb r11d, edi
    r11 = t530;

    // 0x1420bf0f1: add r11d, 0xf
    r11 = t531;

    // 0x1420bf0f5: shl r11, 0x29
    r11 = t532;

    // 0x1420bf0f9: or r11, r9
    r11 = t533;

    // 0x1420bf0fc: mov rax, qword ptr [rbp - 0x40]
    rax = v7044;

    // 0x1420bf100: sub rax, r11
    rax = t534;

    // 0x1420bf103: imul rax, rdx
    rax = t535;

    // 0x1420bf107: add rax, r11
    rax = t536;

    // 0x1420bf111: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6804;

    // 0x1420bf115: sub rdi, rbx
    rdi = t537;

    // 0x1420bf118: imul rdi, rdx
    rdi = t538;

    // 0x1420bf11c: add rdi, rbx
    rdi = t539;

    // 0x1420bf126: sub rsi, rbx
    rsi = t540;

    // 0x1420bf129: imul rsi, rdx
    rsi = t541;

    // 0x1420bf12d: add rsi, rbx
    rsi = t542;

    // 0x1420bf141: xor rax, r14
    rax = t543;

    // 0x1420bf144: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7249;

    // 0x1420bf148: add rsi, r12
    rsi = t544;

    // 0x1420bf14b: sub rax, rsi
    rax = t545;

    // 0x1420bf158: add rdx, rax
    rdx = t546;

    // 0x1420bf165: add rdi, qword ptr [rbp - 0x60]
    rdi = t547;

    // 0x1420bf169: imul rdi, qword ptr [rbp - 0x38]
    rdi = t548;

    // 0x1420bf174: sub r8, rdi
    r8 = t549;

    // 0x1420bf177: mov rax, qword ptr [rbp - 8]
    rax = v8570;

    // 0x1420bf17b: imul r8, rax
    r8 = t550;

    // 0x1420bf17f: sub r10, rdi
    r10 = t551;

    // 0x1420bf182: sub r10, r8
    r10 = t552;

    // 0x1420bf18f: add r9, r10
    r9 = t553;

    // 0x1420bf192: imul r9, r13
    r9 = t554;

    // 0x1420bf196: or r13, rax
    r13 = t555;

    // 0x1420bf1a3: xor rax, r14
    rax = t556;

    // 0x1420bf1a6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8872;

    // 0x1420bf1aa: imul rdx, rbx
    rdx = t557;

    // 0x1420bf1ae: sub rax, rsi
    rax = t558;

    // 0x1420bf1b1: sub rax, rdx
    rax = t559;

    // 0x1420bf1be: add r10, rax
    r10 = t560;

    // 0x1420bf1c1: add rdx, rsi
    rdx = t561;

    // 0x1420bf1ce: add rax, rdx
    rax = t562;

    // 0x1420bf1d1: imul r10, r13
    r10 = t563;

    // 0x1420bf1d5: add rax, r10
    rax = t564;

    // 0x1420bf1df: mov r10, qword ptr [rbp - 0x90]
    r10 = v6690;

    // 0x1420bf1e6: add r12, r10
    r12 = t565;

    // 0x1420bf1e9: add r12, rdi
    r12 = t566;

    // 0x1420bf1ec: add r12, r8
    r12 = t567;

    // 0x1420bf1f9: add rax, r12
    rax = t568;

    // 0x1420bf1fc: add rax, r9
    rax = t569;

    // 0x1420bf206: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7426;

    // 0x1420bf20a: imul rcx, rdx
    rcx = t570;

    // 0x1420bf218: imul rax, rdx
    rax = t571;

    // 0x1420bf226: add rdx, rax
    rdx = t572;

    // 0x1420bf229: imul rdx, rbx
    rdx = t573;

    // 0x1420bf22d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8201;

    // 0x1420bf231: or rsi, qword ptr [rbp - 0x28]
    rsi = t574;

    // 0x1420bf235: sub rax, rdx
    rax = t575;

    // 0x1420bf242: add rdi, rax
    rdi = t576;

    // 0x1420bf245: imul rdi, rsi
    rdi = t577;

    // 0x1420bf249: sub rax, rdi
    rax = t578;

    // 0x1420bf256: add r8, rax
    r8 = t579;

    // 0x1420bf259: imul r8, r13
    r8 = t580;

    // 0x1420bf25d: add rcx, r10
    rcx = t581;

    // 0x1420bf260: add rcx, rdx
    rcx = t582;

    // 0x1420bf263: add rcx, rdi
    rcx = t583;

    // 0x1420bf266: add rcx, r8
    rcx = t584;

    // 0x1420bf273: add rax, rcx
    rax = t585;

    // 0x1420bf276: add rax, qword ptr [rbp - 0x10]
    rax = t586;

    // 0x1420bf27a: mov r12, r15
    r12 = v8845;

    // 0x1420bf27d: add rsp, 0x98
    rsp = t587;

    // 0x1420bf284: pop rbp
    rbp = v5722;
    rsp = t588;

    // 0x140464516: mov rsp, r12
    rsp = v9582;

    // 0x140464519: call 0x14038d18e
    rsp = t589;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8924;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8990;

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
    r9 = v9129;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9162;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9193;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t590;

    // 0x14046451e: lea rsp, [rsp + 0x1c0]
    rsp = t591;

    // 0x140464526: ret
    rsp = t592;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t614;
    *(uint8_t*)0x7fff001feece = t615;
    *(uint8_t*)0x7fff001feecd = t616;
    *(uint8_t*)0x7fff001feecc = t617;
    *(uint8_t*)0x7fff001feecb = t618;
    *(uint8_t*)0x7fff001feeca = t619;
    *(uint8_t*)0x7fff001feec9 = t620;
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
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t635;
    *(uint8_t*)0x7fff001fef3e = t636;
    *(uint8_t*)0x7fff001fef3d = t637;
    *(uint8_t*)0x7fff001fef3c = t638;
    *(uint8_t*)0x7fff001fef3b = t639;
    *(uint8_t*)0x7fff001fef3a = t640;
    *(uint8_t*)0x7fff001fef39 = t641;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t642;
    *(uint8_t*)0x7fff001fef46 = t643;
    *(uint8_t*)0x7fff001fef45 = t644;
    *(uint8_t*)0x7fff001fef44 = t645;
    *(uint8_t*)0x7fff001fef43 = t646;
    *(uint8_t*)0x7fff001fef42 = t647;
    *(uint8_t*)0x7fff001fef41 = t648;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t649;
    *(uint8_t*)0x7fff001fef66 = t650;
    *(uint8_t*)0x7fff001fef65 = t651;
    *(uint8_t*)0x7fff001fef64 = t652;
    *(uint8_t*)0x7fff001fef63 = t653;
    *(uint8_t*)0x7fff001fef62 = t654;
    *(uint8_t*)0x7fff001fef61 = t655;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t656;
    *(uint8_t*)0x7fff001fef96 = t657;
    *(uint8_t*)0x7fff001fef95 = t658;
    *(uint8_t*)0x7fff001fef94 = t659;
    *(uint8_t*)0x7fff001fef93 = t660;
    *(uint8_t*)0x7fff001fef92 = t661;
    *(uint8_t*)0x7fff001fef91 = t662;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t663;
    *(uint8_t*)0x7fff001fef9e = t664;
    *(uint8_t*)0x7fff001fef9d = t665;
    *(uint8_t*)0x7fff001fef9c = t666;
    *(uint8_t*)0x7fff001fef9b = t667;
    *(uint8_t*)0x7fff001fef9a = t668;
    *(uint8_t*)0x7fff001fef99 = t669;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14046860e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008d0f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008d107: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420be8f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t649;
    *(uint8_t*)0x7fff001fee36 = t650;
    *(uint8_t*)0x7fff001fee35 = t651;
    *(uint8_t*)0x7fff001fee34 = t652;
    *(uint8_t*)0x7fff001fee33 = t653;
    *(uint8_t*)0x7fff001fee32 = t654;
    *(uint8_t*)0x7fff001fee31 = t655;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420be901: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xa1;
    *(uint8_t*)0x7fff001fedb6 = 0x62;
    *(uint8_t*)0x7fff001fedb5 = 0x8b;
    *(uint8_t*)0x7fff001fedb4 = 0xae;
    *(uint8_t*)0x7fff001fedb3 = 0x5d;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0xca;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1420be90a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t677;
    *(uint8_t*)0x7fff001fedae = t678;
    *(uint8_t*)0x7fff001fedad = t679;
    *(uint8_t*)0x7fff001fedac = t680;
    *(uint8_t*)0x7fff001fedab = t681;
    *(uint8_t*)0x7fff001fedaa = t682;
    *(uint8_t*)0x7fff001feda9 = t683;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1420be916: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1420be92a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x1420be95b: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x92cbd44f8e5fc8ba;

    // 0x1420be9ab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2947;

    // 0x1420be9bf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v2962;

    // 0x1420be9cd: mov qword ptr [r9 + rdx], r8
    *(uint64_t*)0x7fff001fed98 = v2939;

    // 0x1420bea22: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x1420bea43: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3114;

    // 0x1420beae5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t698;
    *(uint8_t*)0x7fff001fedf6 = t699;
    *(uint8_t*)0x7fff001fedf5 = t700;
    *(uint8_t*)0x7fff001fedf4 = t701;
    *(uint8_t*)0x7fff001fedf3 = t702;
    *(uint8_t*)0x7fff001fedf2 = t703;
    *(uint8_t*)0x7fff001fedf1 = t704;
    *(uint64_t*)0x7fff001fedf0 = v3186;

    // 0x1420beb28: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t705;
    *(uint8_t*)0x7fff001fedc6 = t706;
    *(uint8_t*)0x7fff001fedc5 = t707;
    *(uint8_t*)0x7fff001fedc4 = t708;
    *(uint8_t*)0x7fff001fedc3 = t709;
    *(uint8_t*)0x7fff001fedc2 = t710;
    *(uint8_t*)0x7fff001fedc1 = t711;
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x1420beb7c: cmp r14, rcx
    *(bytes<0>*)<sym> = t712;

    // 0x1420bebb5: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fed9f = t713;
    *(uint8_t*)0x7fff001fed9e = t714;
    *(uint8_t*)0x7fff001fed9d = t715;
    *(uint8_t*)0x7fff001fed9c = t716;
    *(uint8_t*)0x7fff001fed9b = t717;
    *(uint8_t*)0x7fff001fed9a = t718;
    *(uint8_t*)0x7fff001fed99 = t719;
    *(uint64_t*)0x7fff001fed98 = v3137;

    // 0x1420bebb9: and eax, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x1420bebbb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t721;
    *(uint8_t*)0x7fff001fedce = t722;
    *(uint8_t*)0x7fff001fedcd = t723;
    *(uint8_t*)0x7fff001fedcc = t724;
    *(uint8_t*)0x7fff001fedcb = t725;
    *(uint8_t*)0x7fff001fedca = t726;
    *(uint8_t*)0x7fff001fedc9 = t727;
    *(uint64_t*)0x7fff001fedc8 = v3568;

    // 0x1420bec58: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3754;

    // 0x1420beca4: cmp r10, rax
    *(bytes<0>*)<sym> = t728;

    // 0x1420becc8: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1420becd6: movzx ecx, bl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x1420becd9: and r10d, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x1420becdc: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t732;
    *(uint8_t*)0x7fff001fedfe = t733;
    *(uint8_t*)0x7fff001fedfd = t734;
    *(uint8_t*)0x7fff001fedfc = t735;
    *(uint8_t*)0x7fff001fedfb = t736;
    *(uint8_t*)0x7fff001fedfa = t737;
    *(uint8_t*)0x7fff001fedf9 = t738;
    *(uint64_t*)0x7fff001fedf8 = v3922;

    // 0x1420becea: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t739;
    *(uint8_t*)0x7fff001fedd6 = t740;
    *(uint8_t*)0x7fff001fedd5 = t741;
    *(uint8_t*)0x7fff001fedd4 = t742;
    *(uint8_t*)0x7fff001fedd3 = t743;
    *(uint8_t*)0x7fff001fedd2 = t744;
    *(uint8_t*)0x7fff001fedd1 = t745;
    *(uint64_t*)0x7fff001fedd0 = v3951;

    // 0x1420bed12: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4eafa6bac0633652;

    // 0x1420bedd8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4227;

    // 0x1420bee21: cmp r8, rcx
    *(bytes<0>*)<sym> = t746;

    // 0x1420bee2c: movzx ecx, bl
    *(bytes<0>*)<sym> = t747;
    *(bytes<0>*)<sym> = t748;

    // 0x1420bee2f: and edx, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x1420bee34: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t750;
    *(uint8_t*)0x7fff001fee16 = t751;
    *(uint8_t*)0x7fff001fee15 = t752;
    *(uint8_t*)0x7fff001fee14 = t753;
    *(uint8_t*)0x7fff001fee13 = t754;
    *(uint8_t*)0x7fff001fee12 = t755;
    *(uint8_t*)0x7fff001fee11 = t756;
    *(uint64_t*)0x7fff001fee10 = v4337;

    // 0x1420bee85: cmp r10, rax
    *(bytes<0>*)<sym> = 0x129ebbb9ba972f1e;

    // 0x1420bee8b: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4206;

    // 0x1420beece: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fed9f = 0x6b;
    *(uint8_t*)0x7fff001fed9e = 0x6;
    *(uint8_t*)0x7fff001fed9d = 0x3a;
    *(uint8_t*)0x7fff001fed9c = 0xcc;
    *(uint8_t*)0x7fff001fed9b = 0xb4;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xa4;
    *(uint64_t*)0x7fff001fed98 = v4514;

    // 0x1420bef76: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v4703;

    // 0x1420befbc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xcb29d7eef9fbe51d;

    // 0x1420bf039: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t757;
    *(uint8_t*)0x7fff001fee26 = t758;
    *(uint8_t*)0x7fff001fee25 = t759;
    *(uint8_t*)0x7fff001fee24 = t760;
    *(uint8_t*)0x7fff001fee23 = t761;
    *(uint8_t*)0x7fff001fee22 = t762;
    *(uint8_t*)0x7fff001fee21 = t763;
    *(uint64_t*)0x7fff001fee20 = v4956;

    // 0x1420bf041: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t757;
    *(uint8_t*)0x7fff001fee46 = t758;
    *(uint8_t*)0x7fff001fee45 = t759;
    *(uint8_t*)0x7fff001fee44 = t760;
    *(uint8_t*)0x7fff001fee43 = t761;
    *(uint8_t*)0x7fff001fee42 = t762;
    *(uint8_t*)0x7fff001fee41 = t763;
    *(uint64_t*)0x7fff001fee40 = v4956;

    // 0x1420bf05a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t764;
    *(uint8_t*)0x7fff001fee1e = t765;
    *(uint8_t*)0x7fff001fee1d = t766;
    *(uint8_t*)0x7fff001fee1c = t767;
    *(uint8_t*)0x7fff001fee1b = t768;
    *(uint8_t*)0x7fff001fee1a = t769;
    *(uint8_t*)0x7fff001fee19 = t770;
    *(uint64_t*)0x7fff001fee18 = v5002;

    // 0x1420bf076: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t771;
    *(uint8_t*)0x7fff001fee4e = t772;
    *(uint8_t*)0x7fff001fee4d = t773;
    *(uint8_t*)0x7fff001fee4c = t774;
    *(uint8_t*)0x7fff001fee4b = t775;
    *(uint8_t*)0x7fff001fee4a = t776;
    *(uint8_t*)0x7fff001fee49 = t777;
    *(uint64_t*)0x7fff001fee48 = v5054;

    // 0x1420bf0b6: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t778;
    *(uint8_t*)0x7fff001fee76 = t779;
    *(uint8_t*)0x7fff001fee75 = t780;
    *(uint8_t*)0x7fff001fee74 = t781;
    *(uint8_t*)0x7fff001fee73 = t782;
    *(uint8_t*)0x7fff001fee72 = t783;
    *(uint8_t*)0x7fff001fee71 = t784;
    *(uint64_t*)0x7fff001fee70 = v5120;

    // 0x1420bf0c5: mov edi, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1420bf0c7: or edi, 0xf
    *(bytes<0>*)<sym> = t786;

    // 0x1420bf0de: cmp r8, r9
    *(bytes<0>*)<sym> = t787;

    // 0x1420bf0e5: add r11d, eax
    *(bytes<0>*)<sym> = t788;

    // 0x1420bf0eb: cmp r8, r9
    *(bytes<0>*)<sym> = t789;

    // 0x1420bf0ee: sbb r11d, edi
    *(bytes<0>*)<sym> = t790;

    // 0x1420bf0f1: add r11d, 0xf
    *(bytes<0>*)<sym> = t791;

    // 0x1420bf10a: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t792;
    *(uint8_t*)0x7fff001fef2e = t793;
    *(uint8_t*)0x7fff001fef2d = t794;
    *(uint8_t*)0x7fff001fef2c = t795;
    *(uint8_t*)0x7fff001fef2b = t796;
    *(uint8_t*)0x7fff001fef2a = t797;
    *(uint8_t*)0x7fff001fef29 = t798;
    *(uint64_t*)0x7fff001fef28 = v5259;

    // 0x1420bf11f: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t799;
    *(uint8_t*)0x7fff001fef36 = t800;
    *(uint8_t*)0x7fff001fef35 = t801;
    *(uint8_t*)0x7fff001fef34 = t802;
    *(uint8_t*)0x7fff001fef33 = t803;
    *(uint8_t*)0x7fff001fef32 = t804;
    *(uint8_t*)0x7fff001fef31 = t805;
    *(uint64_t*)0x7fff001fef30 = v5292;

    // 0x1420bf130: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t806;
    *(uint8_t*)0x7fff001fefb6 = t807;
    *(uint8_t*)0x7fff001fefb5 = t808;
    *(uint8_t*)0x7fff001fefb4 = t809;
    *(uint8_t*)0x7fff001fefb3 = t810;
    *(uint8_t*)0x7fff001fefb2 = t811;
    *(uint8_t*)0x7fff001fefb1 = t812;
    *(uint64_t*)0x7fff001fefb0 = v5323;

    // 0x1420bf1d8: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t813;
    *(uint8_t*)0x7fff001fefde = t814;
    *(uint8_t*)0x7fff001fefdd = t815;
    *(uint8_t*)0x7fff001fefdc = t816;
    *(uint8_t*)0x7fff001fefdb = t817;
    *(uint8_t*)0x7fff001fefda = t818;
    *(uint8_t*)0x7fff001fefd9 = t819;
    *(uint64_t*)0x7fff001fefd8 = v5509;

    // 0x1420bf1ff: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t820;
    *(uint8_t*)0x7fff001fefe6 = t821;
    *(uint8_t*)0x7fff001fefe5 = t822;
    *(uint8_t*)0x7fff001fefe4 = t823;
    *(uint8_t*)0x7fff001fefe3 = t824;
    *(uint8_t*)0x7fff001fefe2 = t825;
    *(uint8_t*)0x7fff001fefe1 = t826;
    *(uint64_t*)0x7fff001fefe0 = v5564;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5726;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t827;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5518;
    *(uint8_t*)0x7fff001ff016 = v5519;
    *(uint8_t*)0x7fff001ff015 = v5520;
    *(uint8_t*)0x7fff001ff014 = v5521;
    *(uint8_t*)0x7fff001ff013 = v5522;
    *(uint8_t*)0x7fff001ff012 = v5523;
    *(uint8_t*)0x7fff001ff011 = v5524;
    *(uint8_t*)0x7fff001ff00f = v2655;
    *(uint8_t*)0x7fff001ff00e = v2656;
    *(uint8_t*)0x7fff001ff00d = v2657;
    *(uint8_t*)0x7fff001ff00c = v2658;
    *(uint8_t*)0x7fff001ff00b = v2659;
    *(uint8_t*)0x7fff001ff00a = v2660;
    *(uint8_t*)0x7fff001ff009 = v2661;
    *(uint128_t*)0x7fff001ff008 = v5752;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t828;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5332;
    *(uint8_t*)0x7fff001fefee = v5333;
    *(uint8_t*)0x7fff001fefed = v5334;
    *(uint8_t*)0x7fff001fefec = v5335;
    *(uint8_t*)0x7fff001fefeb = v5336;
    *(uint8_t*)0x7fff001fefea = v5337;
    *(uint8_t*)0x7fff001fefe9 = v5338;
    *(uint128_t*)0x7fff001fefe8 = v5813;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t829;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5874;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t830;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5965;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t831;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v6026;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t832;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5301;
    *(uint8_t*)0x7fff001fef6e = v5302;
    *(uint8_t*)0x7fff001fef6d = v5303;
    *(uint8_t*)0x7fff001fef6c = v5304;
    *(uint8_t*)0x7fff001fef6b = v5305;
    *(uint8_t*)0x7fff001fef6a = v5306;
    *(uint8_t*)0x7fff001fef69 = v5307;
    *(uint128_t*)0x7fff001fef68 = v6057;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t833;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5268;
    *(uint8_t*)0x7fff001fef66 = v5269;
    *(uint8_t*)0x7fff001fef65 = v5270;
    *(uint8_t*)0x7fff001fef64 = v5271;
    *(uint8_t*)0x7fff001fef63 = v5272;
    *(uint8_t*)0x7fff001fef62 = v5273;
    *(uint8_t*)0x7fff001fef61 = v5274;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6088;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t834;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6269;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t835;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6360;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t836;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5129;
    *(uint8_t*)0x7fff001feeae = v5130;
    *(uint8_t*)0x7fff001feead = v5131;
    *(uint8_t*)0x7fff001feeac = v5132;
    *(uint8_t*)0x7fff001feeab = v5133;
    *(uint8_t*)0x7fff001feeaa = v5134;
    *(uint8_t*)0x7fff001feea9 = v5135;
    *(uint128_t*)0x7fff001feea8 = v6421;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t837;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5063;
    *(uint8_t*)0x7fff001fee86 = v5064;
    *(uint8_t*)0x7fff001fee85 = v5065;
    *(uint8_t*)0x7fff001fee84 = v5066;
    *(uint8_t*)0x7fff001fee83 = v5067;
    *(uint8_t*)0x7fff001fee82 = v5068;
    *(uint8_t*)0x7fff001fee81 = v5069;
    *(uint8_t*)0x7fff001fee7f = v4978;
    *(uint8_t*)0x7fff001fee7e = v4979;
    *(uint8_t*)0x7fff001fee7d = v4980;
    *(uint8_t*)0x7fff001fee7c = v4981;
    *(uint8_t*)0x7fff001fee7b = v4982;
    *(uint8_t*)0x7fff001fee7a = v4983;
    *(uint8_t*)0x7fff001fee79 = v4984;
    *(uint128_t*)0x7fff001fee78 = v6512;

    // 0x1426387c9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t838;
    *(uint8_t*)0x7fff001fee7e = t839;
    *(uint8_t*)0x7fff001fee7d = t840;
    *(uint8_t*)0x7fff001fee7c = t841;
    *(uint8_t*)0x7fff001fee7b = t842;
    *(uint8_t*)0x7fff001fee7a = t843;
    *(uint8_t*)0x7fff001fee79 = t844;
    *(uint64_t*)0x7fff001fee78 = v6567;

    // 0x1426387da: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t845;
    *(uint8_t*)0x7fff001ff016 = t846;
    *(uint8_t*)0x7fff001ff015 = t847;
    *(uint8_t*)0x7fff001ff014 = t848;
    *(uint8_t*)0x7fff001ff013 = t849;
    *(uint8_t*)0x7fff001ff012 = t850;
    *(uint8_t*)0x7fff001ff011 = t851;
    *(uint64_t*)0x7fff001ff010 = v6588;

    // 0x1420be8f2: push rbp
    *(uint8_t*)0x7fff001fee67 = t852;
    *(uint8_t*)0x7fff001fee66 = t853;
    *(uint8_t*)0x7fff001fee65 = t854;
    *(uint8_t*)0x7fff001fee64 = t855;
    *(uint8_t*)0x7fff001fee63 = t856;
    *(uint8_t*)0x7fff001fee62 = t857;
    *(uint8_t*)0x7fff001fee61 = t858;
    *(uint64_t*)0x7fff001fee60 = v5722;

    // 0x1420be901: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fede7 = t859;
    *(uint8_t*)0x7fff001fede6 = t860;
    *(uint8_t*)0x7fff001fede5 = t861;
    *(uint8_t*)0x7fff001fede4 = t862;
    *(uint8_t*)0x7fff001fede3 = t863;
    *(uint8_t*)0x7fff001fede2 = t864;
    *(uint8_t*)0x7fff001fede1 = t865;
    *(uint64_t*)0x7fff001fede0 = v6649;

    // 0x1420be90a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001feddf = t866;
    *(uint8_t*)0x7fff001fedde = t867;
    *(uint8_t*)0x7fff001feddd = t868;
    *(uint8_t*)0x7fff001feddc = t869;
    *(uint8_t*)0x7fff001feddb = t870;
    *(uint8_t*)0x7fff001fedda = t871;
    *(uint8_t*)0x7fff001fedd9 = t872;
    *(uint64_t*)0x7fff001fedd8 = v6662;

    // 0x1420be916: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee37 = t873;
    *(uint8_t*)0x7fff001fee36 = t874;
    *(uint8_t*)0x7fff001fee35 = t875;
    *(uint8_t*)0x7fff001fee34 = t876;
    *(uint8_t*)0x7fff001fee33 = t877;
    *(uint8_t*)0x7fff001fee32 = t878;
    *(uint8_t*)0x7fff001fee31 = t879;
    *(uint64_t*)0x7fff001fee30 = v6675;

    // 0x1420be92a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v6690;

    // 0x1420be95b: cmp r15, rsi
    *(bytes<0>*)<sym> = t880;

    // 0x1420be9ab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee1f = t881;
    *(uint8_t*)0x7fff001fee1e = t882;
    *(uint8_t*)0x7fff001fee1d = t883;
    *(uint8_t*)0x7fff001fee1c = t884;
    *(uint8_t*)0x7fff001fee1b = t885;
    *(uint8_t*)0x7fff001fee1a = t886;
    *(uint8_t*)0x7fff001fee19 = t887;
    *(uint64_t*)0x7fff001fee18 = v6804;

    // 0x1420be9bf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedef = t888;
    *(uint8_t*)0x7fff001fedee = t889;
    *(uint8_t*)0x7fff001feded = t890;
    *(uint8_t*)0x7fff001fedec = t891;
    *(uint8_t*)0x7fff001fedeb = t892;
    *(uint8_t*)0x7fff001fedea = t893;
    *(uint8_t*)0x7fff001fede9 = t894;
    *(uint64_t*)0x7fff001fede8 = v6819;

    // 0x1420be9cd: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001fedcf = t895;
    *(uint8_t*)0x7fff001fedce = t896;
    *(uint8_t*)0x7fff001fedcd = t897;
    *(uint8_t*)0x7fff001fedcc = t898;
    *(uint8_t*)0x7fff001fedcb = t899;
    *(uint8_t*)0x7fff001fedca = t900;
    *(uint8_t*)0x7fff001fedc9 = t901;
    *(uint64_t*)0x7fff001fedc8 = v6796;

    // 0x1420bea22: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee57 = t902;
    *(uint8_t*)0x7fff001fee56 = t903;
    *(uint8_t*)0x7fff001fee55 = t904;
    *(uint8_t*)0x7fff001fee54 = t905;
    *(uint8_t*)0x7fff001fee53 = t906;
    *(uint8_t*)0x7fff001fee52 = t907;
    *(uint8_t*)0x7fff001fee51 = t908;
    *(uint64_t*)0x7fff001fee50 = v6933;

    // 0x1420bea43: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee5f = t909;
    *(uint8_t*)0x7fff001fee5e = t910;
    *(uint8_t*)0x7fff001fee5d = t911;
    *(uint8_t*)0x7fff001fee5c = t912;
    *(uint8_t*)0x7fff001fee5b = t913;
    *(uint8_t*)0x7fff001fee5a = t914;
    *(uint8_t*)0x7fff001fee59 = t915;
    *(uint64_t*)0x7fff001fee58 = v6971;

    // 0x1420bea47: lea ecx, [r15 - 0x16]
    *(bytes<0>*)<sym> = t916;

    // 0x1420beae5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee27 = t917;
    *(uint8_t*)0x7fff001fee26 = t918;
    *(uint8_t*)0x7fff001fee25 = t919;
    *(uint8_t*)0x7fff001fee24 = t920;
    *(uint8_t*)0x7fff001fee23 = t921;
    *(uint8_t*)0x7fff001fee22 = t922;
    *(uint8_t*)0x7fff001fee21 = t923;
    *(uint64_t*)0x7fff001fee20 = v7044;

    // 0x1420beb28: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedf7 = t924;
    *(uint8_t*)0x7fff001fedf6 = t925;
    *(uint8_t*)0x7fff001fedf5 = t926;
    *(uint8_t*)0x7fff001fedf4 = t927;
    *(uint8_t*)0x7fff001fedf3 = t928;
    *(uint8_t*)0x7fff001fedf2 = t929;
    *(uint8_t*)0x7fff001fedf1 = t930;
    *(uint64_t*)0x7fff001fedf0 = v7249;

    // 0x1420beb7c: cmp r14, rcx
    *(bytes<0>*)<sym> = t931;

    // 0x1420bebb5: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fedcf = t932;
    *(uint8_t*)0x7fff001fedce = t933;
    *(uint8_t*)0x7fff001fedcd = t934;
    *(uint8_t*)0x7fff001fedcc = t935;
    *(uint8_t*)0x7fff001fedcb = t936;
    *(uint8_t*)0x7fff001fedca = t937;
    *(uint8_t*)0x7fff001fedc9 = t938;
    *(uint64_t*)0x7fff001fedc8 = v6995;

    // 0x1420bebb9: and eax, ebx
    *(bytes<0>*)<sym> = t939;

    // 0x1420bebbb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedff = t940;
    *(uint8_t*)0x7fff001fedfe = t941;
    *(uint8_t*)0x7fff001fedfd = t942;
    *(uint8_t*)0x7fff001fedfc = t943;
    *(uint8_t*)0x7fff001fedfb = t944;
    *(uint8_t*)0x7fff001fedfa = t945;
    *(uint8_t*)0x7fff001fedf9 = t946;
    *(uint64_t*)0x7fff001fedf8 = v7426;

    // 0x1420bec42: mov ebx, r13d
    *(bytes<0>*)<sym> = t947;

    // 0x1420bec55: movzx eax, bl
    *(bytes<0>*)<sym> = t948;
    *(bytes<0>*)<sym> = t949;

    // 0x1420bec58: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee4f = t950;
    *(uint8_t*)0x7fff001fee4e = t951;
    *(uint8_t*)0x7fff001fee4d = t952;
    *(uint8_t*)0x7fff001fee4c = t953;
    *(uint8_t*)0x7fff001fee4b = t954;
    *(uint8_t*)0x7fff001fee4a = t955;
    *(uint8_t*)0x7fff001fee49 = t956;
    *(uint64_t*)0x7fff001fee48 = v7615;

    // 0x1420beca4: cmp r10, rax
    *(bytes<0>*)<sym> = t957;

    // 0x1420becc8: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001fee0f = t958;
    *(uint8_t*)0x7fff001fee0e = t959;
    *(uint8_t*)0x7fff001fee0d = t960;
    *(uint8_t*)0x7fff001fee0c = t961;
    *(uint8_t*)0x7fff001fee0b = t962;
    *(uint8_t*)0x7fff001fee0a = t963;
    *(uint8_t*)0x7fff001fee09 = t964;
    *(uint64_t*)0x7fff001fee08 = v6544;

    // 0x1420becd6: movzx ecx, bl
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x1420becd9: and r10d, ecx
    *(bytes<0>*)<sym> = t967;

    // 0x1420becdc: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fee2f = t968;
    *(uint8_t*)0x7fff001fee2e = t969;
    *(uint8_t*)0x7fff001fee2d = t970;
    *(uint8_t*)0x7fff001fee2c = t971;
    *(uint8_t*)0x7fff001fee2b = t972;
    *(uint8_t*)0x7fff001fee2a = t973;
    *(uint8_t*)0x7fff001fee29 = t974;
    *(uint64_t*)0x7fff001fee28 = v7783;

    // 0x1420becea: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fee07 = t975;
    *(uint8_t*)0x7fff001fee06 = t976;
    *(uint8_t*)0x7fff001fee05 = t977;
    *(uint8_t*)0x7fff001fee04 = t978;
    *(uint8_t*)0x7fff001fee03 = t979;
    *(uint8_t*)0x7fff001fee02 = t980;
    *(uint8_t*)0x7fff001fee01 = t981;
    *(uint64_t*)0x7fff001fee00 = v7812;

    // 0x1420bed12: cmp r15, rax
    *(bytes<0>*)<sym> = t982;

    // 0x1420bedc2: mov ebx, r10d
    *(bytes<0>*)<sym> = t983;

    // 0x1420bedd4: movzx r8d, bl
    *(bytes<0>*)<sym> = t984;
    *(bytes<0>*)<sym> = t985;

    // 0x1420bedd8: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee3f = t986;
    *(uint8_t*)0x7fff001fee3e = t987;
    *(uint8_t*)0x7fff001fee3d = t988;
    *(uint8_t*)0x7fff001fee3c = t989;
    *(uint8_t*)0x7fff001fee3b = t990;
    *(uint8_t*)0x7fff001fee3a = t991;
    *(uint8_t*)0x7fff001fee39 = t992;
    *(uint64_t*)0x7fff001fee38 = v8091;

    // 0x1420bee21: cmp r8, rcx
    *(bytes<0>*)<sym> = t993;

    // 0x1420bee2c: movzx ecx, bl
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x1420bee2f: and edx, ecx
    *(bytes<0>*)<sym> = t996;

    // 0x1420bee34: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee47 = t997;
    *(uint8_t*)0x7fff001fee46 = t998;
    *(uint8_t*)0x7fff001fee45 = t999;
    *(uint8_t*)0x7fff001fee44 = t1000;
    *(uint8_t*)0x7fff001fee43 = t1001;
    *(uint8_t*)0x7fff001fee42 = t1002;
    *(uint8_t*)0x7fff001fee41 = t1003;
    *(uint64_t*)0x7fff001fee40 = v8201;

    // 0x1420bee85: cmp r10, rax
    *(bytes<0>*)<sym> = t1004;

    // 0x1420bee8b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee17 = t1005;
    *(uint8_t*)0x7fff001fee16 = t1006;
    *(uint8_t*)0x7fff001fee15 = t1007;
    *(uint8_t*)0x7fff001fee14 = t1008;
    *(uint8_t*)0x7fff001fee13 = t1009;
    *(uint8_t*)0x7fff001fee12 = t1010;
    *(uint8_t*)0x7fff001fee11 = t1011;
    *(uint64_t*)0x7fff001fee10 = v8067;

    // 0x1420beece: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001fedcf = t1012;
    *(uint8_t*)0x7fff001fedce = t1013;
    *(uint8_t*)0x7fff001fedcd = t1014;
    *(uint8_t*)0x7fff001fedcc = t1015;
    *(uint8_t*)0x7fff001fedcb = t1016;
    *(uint8_t*)0x7fff001fedca = t1017;
    *(uint8_t*)0x7fff001fedc9 = t1018;
    *(uint64_t*)0x7fff001fedc8 = v8378;

    // 0x1420bef54: mov r13d, r14d
    *(bytes<0>*)<sym> = t1019;

    // 0x1420bef6e: movzx r14d, r13b
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x1420bef76: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee5f = t1022;
    *(uint8_t*)0x7fff001fee5e = t1023;
    *(uint8_t*)0x7fff001fee5d = t1024;
    *(uint8_t*)0x7fff001fee5c = t1025;
    *(uint8_t*)0x7fff001fee5b = t1026;
    *(uint8_t*)0x7fff001fee5a = t1027;
    *(uint8_t*)0x7fff001fee59 = t1028;
    *(uint64_t*)0x7fff001fee58 = v8570;

    // 0x1420befbc: cmp rax, rcx
    *(bytes<0>*)<sym> = t1029;

    // 0x1420befe8: movzx ecx, bl
    *(bytes<0>*)<sym> = t1030;
    *(bytes<0>*)<sym> = t1031;

    // 0x1420befeb: and r13d, ecx
    *(bytes<0>*)<sym> = t1032;

    // 0x1420bf039: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t1033;
    *(uint8_t*)0x7fff001fee56 = t1034;
    *(uint8_t*)0x7fff001fee55 = t1035;
    *(uint8_t*)0x7fff001fee54 = t1036;
    *(uint8_t*)0x7fff001fee53 = t1037;
    *(uint8_t*)0x7fff001fee52 = t1038;
    *(uint8_t*)0x7fff001fee51 = t1039;
    *(uint64_t*)0x7fff001fee50 = v8826;

    // 0x1420bf041: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee7f = t1033;
    *(uint8_t*)0x7fff001fee7e = t1034;
    *(uint8_t*)0x7fff001fee7d = t1035;
    *(uint8_t*)0x7fff001fee7c = t1036;
    *(uint8_t*)0x7fff001fee7b = t1037;
    *(uint8_t*)0x7fff001fee7a = t1038;
    *(uint8_t*)0x7fff001fee79 = t1039;
    *(uint64_t*)0x7fff001fee78 = v8826;

    // 0x1420bf05a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee4f = t1040;
    *(uint8_t*)0x7fff001fee4e = t1041;
    *(uint8_t*)0x7fff001fee4d = t1042;
    *(uint8_t*)0x7fff001fee4c = t1043;
    *(uint8_t*)0x7fff001fee4b = t1044;
    *(uint8_t*)0x7fff001fee4a = t1045;
    *(uint8_t*)0x7fff001fee49 = t1046;
    *(uint64_t*)0x7fff001fee48 = v8872;

    // 0x1420bf076: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee87 = t1047;
    *(uint8_t*)0x7fff001fee86 = t1048;
    *(uint8_t*)0x7fff001fee85 = t1049;
    *(uint8_t*)0x7fff001fee84 = t1050;
    *(uint8_t*)0x7fff001fee83 = t1051;
    *(uint8_t*)0x7fff001fee82 = t1052;
    *(uint8_t*)0x7fff001fee81 = t1053;
    *(uint64_t*)0x7fff001fee80 = v8924;

    // 0x1420bf0b6: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001feeaf = t1054;
    *(uint8_t*)0x7fff001feeae = t1055;
    *(uint8_t*)0x7fff001feead = t1056;
    *(uint8_t*)0x7fff001feeac = t1057;
    *(uint8_t*)0x7fff001feeab = t1058;
    *(uint8_t*)0x7fff001feeaa = t1059;
    *(uint8_t*)0x7fff001feea9 = t1060;
    *(uint64_t*)0x7fff001feea8 = v8990;

    // 0x1420bf0c5: mov edi, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x1420bf0c7: or edi, 0xf
    *(bytes<0>*)<sym> = t1062;

    // 0x1420bf0de: cmp r8, r9
    *(bytes<0>*)<sym> = t1063;

    // 0x1420bf0e5: add r11d, eax
    *(bytes<0>*)<sym> = t1064;

    // 0x1420bf0eb: cmp r8, r9
    *(bytes<0>*)<sym> = t1065;

    // 0x1420bf0ee: sbb r11d, edi
    *(bytes<0>*)<sym> = t1066;

    // 0x1420bf0f1: add r11d, 0xf
    *(bytes<0>*)<sym> = t1067;

    // 0x1420bf10a: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef67 = t1068;
    *(uint8_t*)0x7fff001fef66 = t1069;
    *(uint8_t*)0x7fff001fef65 = t1070;
    *(uint8_t*)0x7fff001fef64 = t1071;
    *(uint8_t*)0x7fff001fef63 = t1072;
    *(uint8_t*)0x7fff001fef62 = t1073;
    *(uint8_t*)0x7fff001fef61 = t1074;
    *(uint64_t*)0x7fff001fef60 = v9129;

    // 0x1420bf11f: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef6f = t1075;
    *(uint8_t*)0x7fff001fef6e = t1076;
    *(uint8_t*)0x7fff001fef6d = t1077;
    *(uint8_t*)0x7fff001fef6c = t1078;
    *(uint8_t*)0x7fff001fef6b = t1079;
    *(uint8_t*)0x7fff001fef6a = t1080;
    *(uint8_t*)0x7fff001fef69 = t1081;
    *(uint64_t*)0x7fff001fef68 = v9162;

    // 0x1420bf130: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefef = t1082;
    *(uint8_t*)0x7fff001fefee = t1083;
    *(uint8_t*)0x7fff001fefed = t1084;
    *(uint8_t*)0x7fff001fefec = t1085;
    *(uint8_t*)0x7fff001fefeb = t1086;
    *(uint8_t*)0x7fff001fefea = t1087;
    *(uint8_t*)0x7fff001fefe9 = t1088;
    *(uint64_t*)0x7fff001fefe8 = v9193;

    // 0x1420bf1d8: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001ff017 = t1089;
    *(uint8_t*)0x7fff001ff016 = t1090;
    *(uint8_t*)0x7fff001ff015 = t1091;
    *(uint8_t*)0x7fff001ff014 = t1092;
    *(uint8_t*)0x7fff001ff013 = t1093;
    *(uint8_t*)0x7fff001ff012 = t1094;
    *(uint8_t*)0x7fff001ff011 = t1095;
    *(uint64_t*)0x7fff001ff010 = v9379;

    // 0x1420bf1ff: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t1096;
    *(uint8_t*)0x7fff001ff01e = t1097;
    *(uint8_t*)0x7fff001ff01d = t1098;
    *(uint8_t*)0x7fff001ff01c = t1099;
    *(uint8_t*)0x7fff001ff01b = t1100;
    *(uint8_t*)0x7fff001ff01a = t1101;
    *(uint8_t*)0x7fff001ff019 = t1102;
    *(uint64_t*)0x7fff001ff018 = v9434;

    // 0x140464519: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x46;
    *(uint8_t*)0x7fff001fee71 = 0x45;
    *(uint64_t*)0x7fff001fee70 = 0x14046451e;
```
