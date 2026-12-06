# Devirtualized pseudocode — chain bdll_1803b8798

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8798` |
| seed | `0xdf7ed6fef0e3acd9` |
| insns_emulated | `3638` |
| expected_insns | `1081` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x20fb83b510810a10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1067 |
| raw mem_writes | 6245 |
| stmts after lifting | 2506 |
| constant-only writes before fold | 1093 |
| constant-only writes after fold  | 1093 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 572 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0xa721057aa3fccbe4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001ff048
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x20fb83b510810a12
```

## CSE common sub-expressions

```
    t1 = (v3046 ^ v3044)
    t2 = (v3050 * v3044)
    t3 = (v3061 >> 0x3c)
    t4 = (v3070 >> 0x20)
    t5 = (v3072 >> (zext<64>(extract<7:0>(v3063)) & 0x3f))
    t6 = (v3079 ^ v3057)
    t7 = (v3095 ^ v3093)
    t8 = (v3097 * v3093)
    t9 = (v3108 >> 0x3c)
   t10 = (v3117 >> 0x20)
   t11 = (v3119 >> (zext<64>(extract<7:0>(v3110)) & 0x3f))
   t12 = (v3086 * v3044)
   t13 = (v3126 ^ v3104)
   t14 = (v3137 * v3093)
   t15 = (v3133 ^ v3144)
   t16 = (v3155 ^ v3148)
   t17 = concat(0x0, ((v3169 == 0) ? 0x1 : 0x0))
   t18 = (v3208 ^ v3195)
   t19 = (v3210 * v3195)
   t20 = (v3221 >> 0x3c)
   t21 = (v3230 >> 0x20)
   t22 = (v3232 >> (zext<64>(extract<7:0>(v3223)) & 0x3f))
   t23 = (v3239 ^ v3217)
   t24 = (v3246 * v3195)
   t25 = (v3253 ^ v3144)
   t26 = (v3275 ^ v3257)
   t27 = concat(0x0, ((v3289 == 0) ? 0x1 : 0x0))
   t28 = (v3306 ^ v3304)
   t29 = (v3308 * v3304)
   t30 = (v3319 >> 0x3c)
   t31 = (v3328 >> 0x20)
   t32 = (v3330 >> (zext<64>(extract<7:0>(v3321)) & 0x3f))
   t33 = (v3337 ^ v3315)
   t34 = (v3344 * v3304)
   t35 = (v3351 ^ v3144)
   t36 = (v3362 ^ v3355)
   t37 = concat(0x0, ((v3376 == 0) ? 0x1 : 0x0))
   t38 = (v3406 ^ v3404)
   t39 = (v3408 * v3404)
   t40 = (v3419 >> 0x3c)
   t41 = (v3428 >> 0x20)
   t42 = (v3430 >> (zext<64>(extract<7:0>(v3421)) & 0x3f))
   t43 = (v3437 ^ v3415)
   t44 = (v3444 * v3404)
   t45 = (v3457 ^ v3455)
   t46 = (v3459 * v3455)
   t47 = (v3470 >> 0x3c)
   t48 = (v3479 >> 0x20)
   t49 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t50 = (v3488 ^ v3466)
   t51 = (v3495 * v3455)
   t52 = (v3502 ^ v3451)
   t53 = (v3528 ^ v3521)
   t54 = concat(0x0, ((v3542 == 0) ? 0x1 : 0x0))
   t55 = (v3559 ^ v3557)
   t56 = (v3561 * v3557)
   t57 = (v3572 >> 0x3c)
   t58 = (v3581 >> 0x20)
   t59 = (v3583 >> (zext<64>(extract<7:0>(v3574)) & 0x3f))
   t60 = (v3590 ^ v3568)
   t61 = (v3597 * v3557)
   t62 = (v3604 ^ v3451)
   t63 = (v3615 ^ v3608)
   t64 = concat(0x0, ((v3629 == 0) ? 0x1 : 0x0))
   t65 = (v3635 ^ v3633)
   t66 = (v3637 * v3633)
   t67 = (v3648 >> 0x3c)
   t68 = (v3657 >> 0x20)
   t69 = (v3659 >> (zext<64>(extract<7:0>(v3650)) & 0x3f))
   t70 = (v3666 ^ v3644)
   t71 = (v3673 * v3633)
   t72 = (v3680 ^ v3451)
   t73 = (v3691 ^ v3684)
   t74 = concat(0x0, ((v3705 == 0) ? 0x1 : 0x0))
   t75 = (v3624 | v3537)
   t76 = (v3709 | v3700)
   t77 = concat(0x0, ((v3728 == 1) ? 0x1 : 0x0))
   t78 = (v3734 ^ v3732)
   t79 = (v3736 * v3732)
   t80 = (v3747 >> 0x3c)
   t81 = (v3756 >> 0x20)
   t82 = (v3758 >> (zext<64>(extract<7:0>(v3749)) & 0x3f))
   t83 = zext<?>(v3772)
   t84 = (v3765 ^ v3743)
   t85 = (v3791 * v3732)
   t86 = (v3804 ^ v3802)
   t87 = (v3806 * v3802)
   t88 = (v3817 >> 0x3c)
   t89 = (v3826 >> 0x20)
   t90 = (v3828 >> (zext<64>(extract<7:0>(v3819)) & 0x3f))
   t91 = (v3835 ^ v3813)
   t92 = (v3842 * v3802)
   t93 = (v3798 ^ v3849)
   t94 = (v3862 ^ v3853)
   t95 = (v3873 ^ v3871)
   t96 = (v3875 * v3871)
   t97 = (v3886 >> 0x3c)
   t98 = (v3895 >> 0x20)
   t99 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
  t100 = (v3904 ^ v3882)
  t101 = (v3911 * v3871)
  t102 = (v3918 ^ v3860)
  t103 = (v3944 ^ v3942)
  t104 = (v3946 * v3942)
  t105 = (v3957 >> 0x3c)
  t106 = (v3966 >> 0x20)
  t107 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
  t108 = (v3982 ^ v3922)
  t109 = (v3984 | v3864)
  t110 = (v3975 ^ v3953)
  t111 = (v3998 * v3942)
  t112 = (v4005 ^ v3929)
  t113 = (v4016 ^ v4009)
  t114 = (v4018 | v3991)
  t115 = concat(0x0, ((v4050 == 1) ? 0x1 : 0x0))
  t116 = (v3302 | v3182)
  t117 = concat(extract<63:8>(v4045), 0x1)
  t118 = (v4121 | v3389)
  t119 = (v4123 | v4130)
  t120 = (v4143 | v3773)
  t121 = (v4175 * v4157)
  t122 = (v4181 + v4177)
  t123 = (v3707 | v3544)
  t124 = (v3631 | v4193)
  t125 = (v4223 * v4216)
  t126 = (v4229 + v4225)
  t127 = (v4239 * v4216)
  t128 = (v4245 + v4241)
  t129 = (v4191 * v2051)
  t130 = (v4231 * v2057)
  t131 = (v4468 - v3402)
  t132 = (v4478 - v4461)
  t133 = (v4488 + v4480)
  t134 = (v4461 + v3402)
  t135 = (v4504 + v4500)
  t136 = (v4550 - v4543)
  t137 = (v4560 + v4552)
  t138 = (v4543 + v3402)
  t139 = (v4574 + v4570)
  t140 = (v4620 - v4613)
  t141 = (v4630 + v4622)
  t142 = (v4613 + v3402)
  t143 = (v4644 + v4640)
  t144 = (v4778 ^ v4776)
  t145 = (v4780 * v4776)
  t146 = (v4791 >> 0x3c)
  t147 = (v4800 >> 0x20)
  t148 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
  t149 = (v4809 ^ v4787)
  t150 = (v4837 * v4776)
  t151 = (v4850 ^ v4848)
  t152 = (v4852 * v4848)
  t153 = (v4863 >> 0x3c)
  t154 = (v4872 >> 0x20)
  t155 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
  t156 = (v4881 ^ v4859)
  t157 = (v4888 * v4848)
  t158 = (v4844 ^ v4895)
  t159 = (v4906 + v4899)
  t160 = (v4918 ^ v4916)
  t161 = (v4920 * v4916)
  t162 = (v4931 >> 0x3c)
  t163 = (v4940 >> 0x20)
  t164 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t165 = (v4949 ^ v4927)
  t166 = (v4956 * v4916)
  t167 = (v4963 ^ v4895)
  t168 = (v4976 ^ v4974)
  t169 = (v4978 * v4974)
  t170 = (v4989 >> 0x3c)
  t171 = (v4998 >> 0x20)
  t172 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
  t173 = (v5014 ^ v4967)
  t174 = (v5007 ^ v4985)
  t175 = (v5023 * v4974)
  t176 = (v5030 ^ v4895)
  t177 = (v5041 ^ v5034)
  t178 = (v5043 | v5016)
  t179 = concat(0x0, ((v5079 == 1) ? 0x1 : 0x0))
  t180 = (v5085 ^ v5083)
  t181 = (v5087 * v5083)
  t182 = (v5098 >> 0x3c)
  t183 = (v5107 >> 0x20)
  t184 = (v5109 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
  t185 = (v5116 ^ v5094)
  t186 = (v5123 * v5083)
  t187 = (v5130 ^ v4895)
  t188 = concat(0x0, ((v5156 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5160)
  t190 = (v5161 * v4908)
  t191 = (v5172 | v3164)
  t192 = (v5203 - v5168)
  t193 = (v5205 + 0x2147a)
  t194 = (v5174 | v3371)
  t195 = concat(0x0, ((v5237 == 1) ? 0x1 : 0x0))
  t196 = (v5245 ^ v5243)
  t197 = (v5247 * v5243)
  t198 = (v5258 >> 0x3c)
  t199 = (v5267 >> 0x20)
  t200 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
  t201 = zext<?>(v5290)
  t202 = (v5276 ^ v5254)
  t203 = (v5311 * v5243)
  t204 = (v5318 ^ v3144)
  t205 = (v5168 + v5340)
  t206 = (v5168 + v5221)
  t207 = (v5363 - v5355)
  t208 = (v5373 + v5365)
  t209 = (v5385 ^ v5383)
  t210 = (v5400 * v5383)
  t211 = (v5411 >> 0x3c)
  t212 = (v5420 >> 0x20)
  t213 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t214 = (v5429 ^ v5407)
  t215 = (v5436 * v5383)
  t216 = (v5443 ^ v3451)
  t217 = (v5375 * v5298)
  t218 = (v5355 + v5465)
  t219 = (v5477 - v5469)
  t220 = (v5447 - v5469)
  t221 = (v5504 - v5500)
  t222 = (v5522 ^ v5520)
  t223 = (v5524 * v5520)
  t224 = (v5535 >> 0x3c)
  t225 = (v5544 >> 0x20)
  t226 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t227 = (v5560 + v5512)
  t228 = (v5562 * v5570)
  t229 = (v5500 + v5572)
  t230 = (v5578 - v5469)
  t231 = (v5580 - v5576)
  t232 = (v5553 ^ v5531)
  t233 = (v5596 * v5520)
  t234 = (v5603 ^ v3860)
  t235 = (v5607 - v5469)
  t236 = (v5625 - v5500)
  t237 = (v5633 - v5572)
  t238 = (v5663 + v5655)
  t239 = (v5221 + v5342)
  t240 = (v5673 + v5465)
  t241 = (v5681 + v5576)
  t242 = (v5705 + v5697)
  t243 = (v5740 | v4130)
  t244 = (v5742 | v4054)
  t245 = (v5769 * v5771)
  t246 = (v5749 * v5771)
  t247 = (v5783 * v5781)
  t248 = (v5785 + v5773)
  t249 = (v5777 * v5767)
  t250 = (v5801 * v5771)
  t251 = (v5803 * v5781)
  t252 = (v5805 + v5797)
  t253 = (v5809 + v5797)
  t254 = (v5813 * v5570)
  t255 = (v5789 + v5829)
  t256 = (v5821 - v5829)
  t257 = (v5957 * v5931)
  t258 = (v5887 ^ v3048)
  t259 = -(v5970)
  t260 = (v5991 * v5974)
  t261 = (v5974 + v5983)
  t262 = (v5993 + v5983)
  t263 = (v5931 - v5970)
  t264 = (v6019 - v6015)
  t265 = (v6005 - v6015)
  t266 = (v6043 + v6015)
  t267 = (v6035 * v5570)
  t268 = (v6027 - v6059)
  t269 = (v6051 + v6059)
  t270 = (v6104 ^ v4371)
  t271 = (v6258 - v6251)
  t272 = (v5950 * v6260)
  t273 = (v6251 + v6268)
  t274 = (v6244 - v6272)
  t275 = (v6282 - v6272)
  t276 = (v6272 + v6294)
  t277 = (v6300 - v6294)
  t278 = (v6294 + v6268)
  t279 = (v6260 - v6324)
  t280 = (v6316 * v6063)
  t281 = (v6308 + v6340)
  t282 = (v6332 - v6340)
  t283 = (v6494 * v6496)
  t284 = (v6502 * v6496)
  t285 = (v6510 * v6508)
  t286 = (v6512 + v6498)
  t287 = (v6504 * v6492)
  t288 = (v6528 * v6496)
  t289 = (v6496 * v6508)
  t290 = (v6530 + v6524)
  t291 = (v6534 + v6524)
  t292 = (v6538 * v6063)
  t293 = (v6516 + v6556)
  t294 = (v6546 - v6556)
  t295 = (v6601 * v6603)
  t296 = (v6609 | v6554)
  t297 = (v6611 * v6603)
  t298 = (v6626 * v6624)
  t299 = (v6628 + v6605)
  t300 = (v6620 * v6599)
  t301 = (v6644 * v6603)
  t302 = (v6603 * v6624)
  t303 = (v6646 + v6640)
  t304 = (v6650 + v6640)
  t305 = (v6751 * v6618)
  t306 = (v6759 + v6729)
  t307 = (v6719 + v6763)
  t308 = -(v6763)
  t309 = (v6820 * v6801)
  t310 = -(v6854)
  t311 = (v6856 & v6864)
  t312 = (v6875 - v6852)
  t313 = (v6873 >> 0x25)
  t314 = (v6852 >> 0x25)
  t315 = zext<?>(v6907)
  t316 = zext<?>(v6916)
  t317 = (v6877 & v6864)
  t318 = zext<?>(v6940)
  t319 = (v6941 << 0x25)
  t320 = (v6951 | v6925)
  t321 = (v6958 >>a 0x5)
  t322 = (v6989 - v6828)
  t323 = (v7003 ^ v6999)
  t324 = (v7005 * v6999)
  t325 = (v7016 >> 0x3c)
  t326 = (v7025 >> 0x20)
  t327 = (v7027 >> (zext<64>(extract<7:0>(v7018)) & 0x3f))
  t328 = (v7041 + v6991)
  t329 = (v7034 ^ v7012)
  t330 = (v7051 * v6999)
  t331 = (v7064 ^ v7062)
  t332 = (v7066 * v7062)
  t333 = (v7077 >> 0x3c)
  t334 = (v7086 >> 0x20)
  t335 = (v7088 >> (zext<64>(extract<7:0>(v7079)) & 0x3f))
  t336 = (v7095 ^ v7073)
  t337 = (v7102 * v7062)
  t338 = (v7109 ^ v7058)
  t339 = (v7122 ^ v7120)
  t340 = (v7124 * v7120)
  t341 = (v7135 >> 0x3c)
  t342 = (v7144 >> 0x20)
  t343 = (v7146 >> (zext<64>(extract<7:0>(v7137)) & 0x3f))
  t344 = (v7160 ^ v7113)
  t345 = (v7153 ^ v7131)
  t346 = (v7169 * v7120)
  t347 = (v7176 ^ v7058)
  t348 = (v7187 ^ v7180)
  t349 = (v7189 | v7162)
  t350 = (v7205 ^ v7203)
  t351 = (v7207 * v7203)
  t352 = (v7218 >> 0x3c)
  t353 = (v7227 >> 0x20)
  t354 = (v7229 >> (zext<64>(extract<7:0>(v7220)) & 0x3f))
  t355 = (v7236 ^ v7214)
  t356 = (v7243 * v7203)
  t357 = (v7250 ^ v7058)
  t358 = (v7261 ^ v7254)
  t359 = zext<?>(v7270)
  t360 = zext<?>(v7278)
  t361 = (v7263 | v7196)
  t362 = concat(extract<63:8>(v7220), ((v7291 == 0) ? 0x1 : 0x0))
  t363 = -(v7295)
  t364 = (v7297 & v7305)
  t365 = (v7314 - v6965)
  t366 = (v7316 & v7305)
  t367 = (v6965 >> 0x25)
  t368 = zext<?>(v7346)
  t369 = zext<?>(v7476)
  t370 = zext<?>(v7485)
  t371 = zext<?>(v7494)
  t372 = zext<?>(v7502)
  t373 = concat(extract<63:8>(v7510), (extract<7:0>(v7278) & extract<7:0>(v7502)))
  t374 = concat(extract<63:8>(v7510), ((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)))
  t375 = concat(extract<63:8>(v7510), (((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1))
  t376 = concat(extract<63:8>(v7510), ((((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1) & ((v7291 == 0) ? 0x1 : 0x0)))
  t377 = concat(extract<63:8>(v7279), (extract<7:0>(v7278) & ((((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1) & ((v7291 == 0) ? 0x1 : 0x0))))
  t378 = concat(extract<63:8>(v7279), ((extract<7:0>(v7278) & ((((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1) & ((v7291 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1) & ((v7291 == 0) ? 0x1 : 0x0))))
  t379 = zext<?>(v7555)
  t380 = (v7556 * v7043)
  t381 = -(v6822)
  t382 = (v7572 + v7564)
  t383 = (v7574 + v6828)
  t384 = (v7582 + v7558)
  t385 = (v7558 + v6828)
  t386 = (v7606 * v7598)
  t387 = (v7608 + v7564)
  t388 = (v6822 + v7622)
  t389 = (v7612 - v7622)
  t390 = (v7642 + v7634)
  t391 = (v7652 - v7626)
  t392 = (v7644 * v7674)
  t393 = (v7666 + v7676)
  t394 = (v7656 - v7676)
  t395 = (v7740 + v5322)
  t396 = (v7748 * v7770)
  t397 = (v7778 * v7770)
  t398 = (v7860 * v7674)
  t399 = (v7852 + v7876)
  t400 = (v7868 - v7876)
  t401 = (v7945 + v5447)
  t402 = (v7730 - v7772)
  t403 = (v7947 + v7955)
  t404 = (v7963 * v7674)
  t405 = (v7975 - v7971)
  t406 = (v7985 + v7977)
  t407 = (v7955 + v5607)
  t408 = (v7995 - v7971)
  t409 = (v8025 + v8017)
  t410 = (v7772 + v7721)
  t411 = (v8035 + v7971)
  t412 = (v8059 + v8051)
  t413 = (v8098 + v5342)
  t414 = (v8125 - v7786)
  t415 = (v8135 + v8127)
  t416 = (v8127 - v8145)
  t417 = (v8157 + v8149)
  t418 = (v8159 * v7674)
  t419 = (v8149 - v8167)
  t420 = (v8179 + v8171)
  t421 = (v8203 + v8201)
  t422 = (v8217 + v7786)
  t423 = (v8225 + v8145)
  t424 = (v8233 + v8167)
  t425 = (v8265 + v8257)
  t426 = (v8267 + v5721)
  t427 = (v8475 * v8473)
  t428 = (v8481 >> 0x20)
  t429 = (v8490 >> 0x3c)
  t430 = (v8483 >> (zext<64>(extract<7:0>(v8492)) & 0x3f))
  t431 = (v8499 ^ v8477)
  t432 = (v8506 * v8473)
  t433 = (v8513 ^ v8471)
  t434 = (v8524 * v8517)
  t435 = -(v8526)
  t436 = (v8542 * v8517)
  t437 = -(v8544)
  t438 = (v8560 * v8517)
  t439 = -(v8562)
  t440 = (v8578 * v8517)
  t441 = -(v8580)
  t442 = (v8596 * v8517)
  t443 = (v8602 ^ v8471)
  t444 = (v8604 ^ v8598)
  t445 = (v8618 * v8517)
  t446 = (v8624 - v8620)
  t447 = extract<63:56>(v2059)
  t448 = extract<55:48>(v2059)
  t449 = extract<47:40>(v2059)
  t450 = extract<39:32>(v2059)
  t451 = extract<31:24>(v2059)
  t452 = extract<23:16>(v2059)
  t453 = extract<15:8>(v2059)
  t454 = extract<63:56>(v2050)
  t455 = extract<55:48>(v2050)
  t456 = extract<47:40>(v2050)
  t457 = extract<39:32>(v2050)
  t458 = extract<31:24>(v2050)
  t459 = extract<23:16>(v2050)
  t460 = extract<15:8>(v2050)
  t461 = extract<63:56>(v2056)
  t462 = extract<55:48>(v2056)
  t463 = extract<47:40>(v2056)
  t464 = extract<39:32>(v2056)
  t465 = extract<31:24>(v2056)
  t466 = extract<23:16>(v2056)
  t467 = extract<15:8>(v2056)
  t468 = extract<63:56>(v2048)
  t469 = extract<55:48>(v2048)
  t470 = extract<47:40>(v2048)
  t471 = extract<39:32>(v2048)
  t472 = extract<31:24>(v2048)
  t473 = extract<23:16>(v2048)
  t474 = extract<15:8>(v2048)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v2055)
  t483 = extract<55:48>(v2055)
  t484 = extract<47:40>(v2055)
  t485 = extract<39:32>(v2055)
  t486 = extract<31:24>(v2055)
  t487 = extract<23:16>(v2055)
  t488 = extract<15:8>(v2055)
  t489 = extract<63:56>(v2054)
  t490 = extract<55:48>(v2054)
  t491 = extract<47:40>(v2054)
  t492 = extract<39:32>(v2054)
  t493 = extract<31:24>(v2054)
  t494 = extract<23:16>(v2054)
  t495 = extract<15:8>(v2054)
  t496 = extract<63:56>(v2051)
  t497 = extract<55:48>(v2051)
  t498 = extract<47:40>(v2051)
  t499 = extract<39:32>(v2051)
  t500 = extract<31:24>(v2051)
  t501 = extract<23:16>(v2051)
  t502 = extract<15:8>(v2051)
  t503 = extract<63:56>(v2247)
  t504 = extract<55:48>(v2247)
  t505 = extract<47:40>(v2247)
  t506 = extract<39:32>(v2247)
  t507 = extract<31:24>(v2247)
  t508 = extract<23:16>(v2247)
  t509 = extract<15:8>(v2247)
  t510 = extract<63:56>(v2058)
  t511 = extract<55:48>(v2058)
  t512 = extract<47:40>(v2058)
  t513 = extract<39:32>(v2058)
  t514 = extract<31:24>(v2058)
  t515 = extract<23:16>(v2058)
  t516 = extract<15:8>(v2058)
  t517 = extract<63:56>(v2053)
  t518 = extract<55:48>(v2053)
  t519 = extract<47:40>(v2053)
  t520 = extract<39:32>(v2053)
  t521 = extract<31:24>(v2053)
  t522 = extract<23:16>(v2053)
  t523 = extract<15:8>(v2053)
  t524 = extract<63:56>(v2057)
  t525 = extract<55:48>(v2057)
  t526 = extract<47:40>(v2057)
  t527 = extract<39:32>(v2057)
  t528 = extract<31:24>(v2057)
  t529 = extract<23:16>(v2057)
  t530 = extract<15:8>(v2057)
  t531 = extract<63:56>(v3164)
  t532 = extract<55:48>(v3164)
  t533 = extract<47:40>(v3164)
  t534 = extract<39:32>(v3164)
  t535 = extract<31:24>(v3164)
  t536 = extract<23:16>(v3164)
  t537 = extract<15:8>(v3164)
  t538 = extract<63:56>(v3048)
  t539 = extract<55:48>(v3048)
  t540 = extract<47:40>(v3048)
  t541 = extract<39:32>(v3048)
  t542 = extract<31:24>(v3048)
  t543 = extract<23:16>(v3048)
  t544 = extract<15:8>(v3048)
  t545 = extract<63:56>(v3144)
  t546 = extract<55:48>(v3144)
  t547 = extract<47:40>(v3144)
  t548 = extract<39:32>(v3144)
  t549 = extract<31:24>(v3144)
  t550 = extract<23:16>(v3144)
  t551 = extract<15:8>(v3144)
  t552 = extract<63:56>(v3284)
  t553 = extract<55:48>(v3284)
  t554 = extract<47:40>(v3284)
  t555 = extract<39:32>(v3284)
  t556 = extract<31:24>(v3284)
  t557 = extract<23:16>(v3284)
  t558 = extract<15:8>(v3284)
  t559 = extract<63:56>(v3371)
  t560 = extract<55:48>(v3371)
  t561 = extract<47:40>(v3371)
  t562 = extract<39:32>(v3371)
  t563 = extract<31:24>(v3371)
  t564 = extract<23:16>(v3371)
  t565 = extract<15:8>(v3371)
  t566 = (0x1 & extract<31:0>(v3730))
  t567 = extract<63:56>(v3773)
  t568 = extract<55:48>(v3773)
  t569 = extract<47:40>(v3773)
  t570 = extract<39:32>(v3773)
  t571 = extract<31:24>(v3772)
  t572 = extract<23:16>(v3772)
  t573 = extract<15:8>(v3772)
  t574 = extract<63:56>(v3860)
  t575 = extract<55:48>(v3860)
  t576 = extract<47:40>(v3860)
  t577 = extract<39:32>(v3860)
  t578 = extract<31:24>(v3860)
  t579 = extract<23:16>(v3860)
  t580 = extract<15:8>(v3860)
  t581 = extract<63:56>(v4054)
  t582 = extract<55:48>(v4054)
  t583 = extract<47:40>(v4054)
  t584 = extract<39:32>(v4054)
  t585 = extract<31:24>(v4054)
  t586 = extract<23:16>(v4054)
  t587 = extract<15:8>(v4054)
  t588 = extract<63:56>(v4259)
  t589 = extract<55:48>(v4259)
  t590 = extract<47:40>(v4259)
  t591 = extract<39:32>(v4259)
  t592 = extract<31:24>(v4259)
  t593 = extract<23:16>(v4259)
  t594 = extract<15:8>(v4259)
  t595 = extract<63:56>(v4274)
  t596 = extract<55:48>(v4274)
  t597 = extract<47:40>(v4274)
  t598 = extract<39:32>(v4274)
  t599 = extract<31:24>(v4274)
  t600 = extract<23:16>(v4274)
  t601 = extract<15:8>(v4274)
  t602 = extract<63:56>(v4317)
  t603 = extract<55:48>(v4317)
  t604 = extract<47:40>(v4317)
  t605 = extract<39:32>(v4317)
  t606 = extract<31:24>(v4317)
  t607 = extract<23:16>(v4317)
  t608 = extract<15:8>(v4317)
  t609 = extract<63:56>(v4345)
  t610 = extract<55:48>(v4345)
  t611 = extract<47:40>(v4345)
  t612 = extract<39:32>(v4345)
  t613 = extract<31:24>(v4345)
  t614 = extract<23:16>(v4345)
  t615 = extract<15:8>(v4345)
  t616 = extract<63:56>(v4371)
  t617 = extract<55:48>(v4371)
  t618 = extract<47:40>(v4371)
  t619 = extract<39:32>(v4371)
  t620 = extract<31:24>(v4371)
  t621 = extract<23:16>(v4371)
  t622 = extract<15:8>(v4371)
  t623 = extract<63:56>(v4384)
  t624 = extract<55:48>(v4384)
  t625 = extract<47:40>(v4384)
  t626 = extract<39:32>(v4384)
  t627 = extract<31:24>(v4384)
  t628 = extract<23:16>(v4384)
  t629 = extract<15:8>(v4384)
  t630 = extract<63:56>(v4410)
  t631 = extract<55:48>(v4410)
  t632 = extract<47:40>(v4410)
  t633 = extract<39:32>(v4410)
  t634 = extract<31:24>(v4410)
  t635 = extract<23:16>(v4410)
  t636 = extract<15:8>(v4410)
  t637 = (v5134 - v5141)
  t638 = (extract<31:0>(v5158) & extract<31:0>(v5081))
  t639 = (extract<31:0>(v5241) & 0x1)
  t640 = extract<63:56>(v5291)
  t641 = extract<55:48>(v5291)
  t642 = extract<47:40>(v5291)
  t643 = extract<39:32>(v5291)
  t644 = extract<31:24>(v5290)
  t645 = extract<23:16>(v5290)
  t646 = extract<15:8>(v5290)
  t647 = extract<63:56>(v5322)
  t648 = extract<55:48>(v5322)
  t649 = extract<47:40>(v5322)
  t650 = extract<39:32>(v5322)
  t651 = extract<31:24>(v5322)
  t652 = extract<23:16>(v5322)
  t653 = extract<15:8>(v5322)
  t654 = extract<63:56>(v5342)
  t655 = extract<55:48>(v5342)
  t656 = extract<47:40>(v5342)
  t657 = extract<39:32>(v5342)
  t658 = extract<31:24>(v5342)
  t659 = extract<23:16>(v5342)
  t660 = extract<15:8>(v5342)
  t661 = extract<63:56>(v4652)
  t662 = extract<55:48>(v4652)
  t663 = extract<47:40>(v4652)
  t664 = extract<39:32>(v4652)
  t665 = extract<31:24>(v4652)
  t666 = extract<23:16>(v4652)
  t667 = extract<15:8>(v4652)
  t668 = extract<63:56>(v5447)
  t669 = extract<55:48>(v5447)
  t670 = extract<47:40>(v5447)
  t671 = extract<39:32>(v5447)
  t672 = extract<31:24>(v5447)
  t673 = extract<23:16>(v5447)
  t674 = extract<15:8>(v5447)
  t675 = extract<63:56>(v5607)
  t676 = extract<55:48>(v5607)
  t677 = extract<47:40>(v5607)
  t678 = extract<39:32>(v5607)
  t679 = extract<31:24>(v5607)
  t680 = extract<23:16>(v5607)
  t681 = extract<15:8>(v5607)
  t682 = extract<63:56>(v5721)
  t683 = extract<55:48>(v5721)
  t684 = extract<47:40>(v5721)
  t685 = extract<39:32>(v5721)
  t686 = extract<31:24>(v5721)
  t687 = extract<23:16>(v5721)
  t688 = extract<15:8>(v5721)
  t689 = extract<63:56>(v5749)
  t690 = extract<55:48>(v5749)
  t691 = extract<47:40>(v5749)
  t692 = extract<39:32>(v5749)
  t693 = extract<31:24>(v5749)
  t694 = extract<23:16>(v5749)
  t695 = extract<15:8>(v5749)
  t696 = extract<63:56>(v5855)
  t697 = extract<55:48>(v5855)
  t698 = extract<47:40>(v5855)
  t699 = extract<39:32>(v5855)
  t700 = extract<31:24>(v5855)
  t701 = extract<23:16>(v5855)
  t702 = extract<15:8>(v5855)
  t703 = extract<63:56>(v5950)
  t704 = extract<55:48>(v5950)
  t705 = extract<47:40>(v5950)
  t706 = extract<39:32>(v5950)
  t707 = extract<63:56>(v6364)
  t708 = extract<55:48>(v6364)
  t709 = extract<47:40>(v6364)
  t710 = extract<39:32>(v6364)
  t711 = extract<31:24>(v6364)
  t712 = extract<23:16>(v6364)
  t713 = extract<15:8>(v6364)
  t714 = extract<63:56>(v6580)
  t715 = extract<55:48>(v6580)
  t716 = extract<47:40>(v6580)
  t717 = extract<39:32>(v6580)
  t718 = extract<31:24>(v6580)
  t719 = extract<23:16>(v6580)
  t720 = extract<15:8>(v6580)
  t721 = extract<63:56>(v6694)
  t722 = extract<55:48>(v6694)
  t723 = extract<47:40>(v6694)
  t724 = extract<39:32>(v6694)
  t725 = extract<31:24>(v6694)
  t726 = extract<23:16>(v6694)
  t727 = extract<15:8>(v6694)
  t728 = extract<63:56>(v6801)
  t729 = extract<55:48>(v6801)
  t730 = extract<47:40>(v6801)
  t731 = extract<39:32>(v6801)
  t732 = extract<31:24>(v6801)
  t733 = extract<23:16>(v6801)
  t734 = extract<15:8>(v6801)
  t735 = (v6866 - 0x1)
  t736 = ((extract<31:0>(v6885) + 0xffffffff) + zext<?>(v6901))
  t737 = (v6907 - extract<31:0>(v6892))
  t738 = (v6925 - v6866)
  t739 = (v6916 + zext<?>(v6934))
  t740 = (v6940 >> 0x1a)
  t741 = (v7270 & 0x1)
  t742 = (v7307 - 0x1)
  t743 = (extract<31:0>(v7331) - (0xffffffff + zext<?>(v7340)))
  t744 = (v7324 - v7307)
  t745 = extract<63:56>(v7363)
  t746 = extract<55:48>(v7363)
  t747 = extract<47:40>(v7363)
  t748 = extract<39:32>(v7363)
  t749 = extract<31:24>(v7363)
  t750 = extract<23:16>(v7363)
  t751 = extract<15:8>(v7363)
  t752 = extract<63:56>(v7376)
  t753 = extract<55:48>(v7376)
  t754 = extract<47:40>(v7376)
  t755 = extract<39:32>(v7376)
  t756 = extract<31:24>(v7376)
  t757 = extract<23:16>(v7376)
  t758 = extract<15:8>(v7376)
  t759 = extract<63:56>(v6085)
  t760 = extract<55:48>(v6085)
  t761 = extract<47:40>(v6085)
  t762 = extract<39:32>(v6085)
  t763 = extract<31:24>(v6085)
  t764 = extract<23:16>(v6085)
  t765 = extract<15:8>(v6085)
  t766 = extract<63:56>(v7400)
  t767 = extract<55:48>(v7400)
  t768 = extract<47:40>(v7400)
  t769 = extract<39:32>(v7400)
  t770 = extract<31:24>(v7400)
  t771 = extract<23:16>(v7400)
  t772 = extract<15:8>(v7400)
  t773 = extract<63:56>(v7426)
  t774 = extract<55:48>(v7426)
  t775 = extract<47:40>(v7426)
  t776 = extract<39:32>(v7426)
  t777 = extract<31:24>(v7426)
  t778 = extract<23:16>(v7426)
  t779 = extract<15:8>(v7426)
  t780 = extract<63:56>(v7439)
  t781 = extract<55:48>(v7439)
  t782 = extract<47:40>(v7439)
  t783 = extract<39:32>(v7439)
  t784 = extract<31:24>(v7439)
  t785 = extract<23:16>(v7439)
  t786 = extract<15:8>(v7439)
  t787 = extract<63:56>(v7452)
  t788 = extract<55:48>(v7452)
  t789 = extract<47:40>(v7452)
  t790 = extract<39:32>(v7452)
  t791 = extract<31:24>(v7452)
  t792 = extract<23:16>(v7452)
  t793 = extract<15:8>(v7452)
  t794 = extract<63:56>(v6791)
  t795 = extract<55:48>(v6791)
  t796 = extract<47:40>(v6791)
  t797 = extract<39:32>(v6791)
  t798 = extract<31:24>(v6791)
  t799 = extract<23:16>(v6791)
  t800 = extract<15:8>(v6791)
  t801 = (v7346 - zext<?>(v7357))
  t802 = -(v7476)
  t803 = (v7485 >> 0x1a)
  t804 = (v7494 & 0x1)
  t805 = ((extract<7:0>(v7278) & ((((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1) & ((v7291 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v7278) & extract<7:0>(v7502)) ^ extract<7:0>(v7502)) ^ 0x1) & ((v7291 == 0) ? 0x1 : 0x0)))
  t806 = zext<?>(v7554)
  t807 = extract<63:56>(v7700)
  t808 = extract<55:48>(v7700)
  t809 = extract<47:40>(v7700)
  t810 = extract<39:32>(v7700)
  t811 = extract<31:24>(v7700)
  t812 = extract<23:16>(v7700)
  t813 = extract<15:8>(v7700)
  t814 = extract<63:56>(v7900)
  t815 = extract<55:48>(v7900)
  t816 = extract<47:40>(v7900)
  t817 = extract<39:32>(v7900)
  t818 = extract<31:24>(v7900)
  t819 = extract<23:16>(v7900)
  t820 = extract<15:8>(v7900)
  t821 = extract<63:56>(v7919)
  t822 = extract<55:48>(v7919)
  t823 = extract<47:40>(v7919)
  t824 = extract<39:32>(v7919)
  t825 = extract<31:24>(v7919)
  t826 = extract<23:16>(v7919)
  t827 = extract<15:8>(v7919)
  t828 = extract<63:56>(v8075)
  t829 = extract<55:48>(v8075)
  t830 = extract<47:40>(v8075)
  t831 = extract<39:32>(v8075)
  t832 = extract<31:24>(v8075)
  t833 = extract<23:16>(v8075)
  t834 = extract<15:8>(v8075)
  t835 = extract<63:56>(v8106)
  t836 = extract<55:48>(v8106)
  t837 = extract<47:40>(v8106)
  t838 = extract<39:32>(v8106)
  t839 = extract<31:24>(v8106)
  t840 = extract<23:16>(v8106)
  t841 = extract<15:8>(v8106)
  t842 = extract<63:56>(v8333)
  t843 = extract<55:48>(v8333)
  t844 = extract<47:40>(v8333)
  t845 = extract<39:32>(v8333)
  t846 = extract<31:24>(v8333)
  t847 = extract<23:16>(v8333)
  t848 = extract<15:8>(v8333)
  t849 = extract<63:56>(v8337)
  t850 = extract<55:48>(v8337)
  t851 = extract<47:40>(v8337)
  t852 = extract<39:32>(v8337)
  t853 = extract<31:24>(v8337)
  t854 = extract<23:16>(v8337)
  t855 = extract<15:8>(v8337)
  t856 = extract<63:56>(v8347)
  t857 = extract<55:48>(v8347)
  t858 = extract<47:40>(v8347)
  t859 = extract<39:32>(v8347)
  t860 = extract<31:24>(v8347)
  t861 = extract<23:16>(v8347)
  t862 = extract<15:8>(v8347)
  t863 = extract<63:56>(v8353)
  t864 = extract<55:48>(v8353)
  t865 = extract<47:40>(v8353)
  t866 = extract<39:32>(v8353)
  t867 = extract<31:24>(v8353)
  t868 = extract<23:16>(v8353)
  t869 = extract<15:8>(v8353)
  t870 = extract<63:56>(v8311)
  t871 = extract<55:48>(v8311)
  t872 = extract<47:40>(v8311)
  t873 = extract<39:32>(v8311)
  t874 = extract<31:24>(v8311)
  t875 = extract<23:16>(v8311)
  t876 = extract<15:8>(v8311)
  t877 = extract<63:56>(v8345)
  t878 = extract<55:48>(v8345)
  t879 = extract<47:40>(v8345)
  t880 = extract<39:32>(v8345)
  t881 = extract<31:24>(v8345)
  t882 = extract<23:16>(v8345)
  t883 = extract<15:8>(v8345)
  t884 = extract<7:0>(v8620)
  t885 = (0x2 * extract<7:0>(v8620))
  t886 = (0x3 * extract<7:0>(v8620))
  t887 = (0x4 * extract<7:0>(v8620))
  t888 = (0x5 * extract<7:0>(v8620))
  t889 = (0x6 * extract<7:0>(v8620))
  t890 = (0x7 * extract<7:0>(v8620))
  t891 = (0x8 * extract<7:0>(v8620))
  t892 = (0x9 * extract<7:0>(v8620))
  t893 = (0xa * extract<7:0>(v8620))
  t894 = (0xb * extract<7:0>(v8620))
  t895 = (0xc * extract<7:0>(v8620))
  t896 = (0xd * extract<7:0>(v8620))
  t897 = (0xe * extract<7:0>(v8620))
  t898 = (0xf * extract<7:0>(v8620))
  t899 = (0x10 * extract<7:0>(v8620))
  t900 = (0x11 * extract<7:0>(v8620))
  t901 = (0x12 * extract<7:0>(v8620))
  t902 = (0x13 * extract<7:0>(v8620))
  t903 = (0x14 * extract<7:0>(v8620))
  t904 = (0x15 * extract<7:0>(v8620))
  t905 = (0x16 * extract<7:0>(v8620))
  t906 = (0x17 * extract<7:0>(v8620))
  t907 = (0x18 * extract<7:0>(v8620))
  t908 = (0x19 * extract<7:0>(v8620))
  t909 = (0x1a * extract<7:0>(v8620))
  t910 = (0x1b * extract<7:0>(v8620))
  t911 = (0x1c * extract<7:0>(v8620))
  t912 = (0x1d * extract<7:0>(v8620))
  t913 = (0x1e * extract<7:0>(v8620))
  t914 = (0x1f * extract<7:0>(v8620))
  t915 = (0x20 * extract<7:0>(v8620))
  t916 = (0x21 * extract<7:0>(v8620))
  t917 = (0x22 * extract<7:0>(v8620))
  t918 = (0x23 * extract<7:0>(v8620))
  t919 = (0x24 * extract<7:0>(v8620))
  t920 = (0x25 * extract<7:0>(v8620))
  t921 = (0x26 * extract<7:0>(v8620))
  t922 = (0x27 * extract<7:0>(v8620))
  t923 = (0x28 * extract<7:0>(v8620))
  t924 = (0x29 * extract<7:0>(v8620))
  t925 = (0x2a * extract<7:0>(v8620))
  t926 = (0x2b * extract<7:0>(v8620))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b4c8e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18128d7a4: mov rbp, rsp
    rbp = v2770;

    // 0x18128d7ae: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x18128d7b6: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18128d7e0: mov rax, rcx
    rax = v2807;

    // 0x18128d845: mov r10, rdx
    r10 = v2904;

    // 0x18128d84f: imul rcx, rax
    rcx = v2849;

    // 0x18128d868: mov rbx, rdi
    rbx = v2794;

    // 0x18128d872: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18128d87a: mov r11, r12
    r11 = v2673;

    // 0x18128d894: mov rsi, rax
    rsi = v3020;

    // 0x18128d897: mov r8, rax
    r8 = v3020;

    // 0x18128d89a: xor rsi, rdx
    rsi = t1;

    // 0x18128d89d: imul rsi, rdx
    rsi = t2;

    // 0x18128d8a1: mov rcx, rsi
    rcx = v3057;

    // 0x18128d8a4: shr rcx, 0x3c
    rcx = t3;

    // 0x18128d8a8: mov rax, rsi
    rax = v3057;

    // 0x18128d8ab: shr rax, 0x20
    rax = t4;

    // 0x18128d8af: shr rax, cl
    rax = t5;

    // 0x18128d8b2: xor rax, rsi
    rax = t6;

    // 0x18128d8bf: mov rdi, r8
    rdi = v3048;

    // 0x18128d8c2: xor rdi, rsi
    rdi = t7;

    // 0x18128d8c5: imul rdi, rsi
    rdi = t8;

    // 0x18128d8c9: mov rcx, rdi
    rcx = v3104;

    // 0x18128d8cc: shr rcx, 0x3c
    rcx = t9;

    // 0x18128d8d0: mov r9, rdi
    r9 = v3104;

    // 0x18128d8d3: shr r9, 0x20
    r9 = t10;

    // 0x18128d8d7: shr r9, cl
    r9 = t11;

    // 0x18128d8da: imul rax, rdx
    rax = t12;

    // 0x18128d8de: xor r9, rdi
    r9 = t13;

    // 0x18128d8e1: imul r9, rsi
    r9 = t14;

    // 0x18128d8e5: xor rax, r9
    rax = t15;

    // 0x18128d8f4: xor rcx, rax
    rcx = t16;

    // 0x18128d8fb: setne dl
    rdx = t17;

    // 0x18128d910: mov rdx, r8
    rdx = v3048;

    // 0x18128d913: xor rdx, rax
    rdx = t18;

    // 0x18128d916: imul rdx, rax
    rdx = t19;

    // 0x18128d91a: mov rcx, rdx
    rcx = v3217;

    // 0x18128d91d: shr rcx, 0x3c
    rcx = t20;

    // 0x18128d921: mov rsi, rdx
    rsi = v3217;

    // 0x18128d924: shr rsi, 0x20
    rsi = t21;

    // 0x18128d928: shr rsi, cl
    rsi = t22;

    // 0x18128d92b: xor rsi, rdx
    rsi = t23;

    // 0x18128d92e: imul rsi, rax
    rsi = t24;

    // 0x18128d932: xor rsi, r9
    rsi = t25;

    // 0x18128d946: xor rax, rsi
    rax = t26;

    // 0x18128d950: setne r12b
    r12 = t27;

    // 0x18128d95e: mov rdx, r8
    rdx = v3048;

    // 0x18128d961: xor rdx, rax
    rdx = t28;

    // 0x18128d964: imul rdx, rax
    rdx = t29;

    // 0x18128d968: mov rcx, rdx
    rcx = v3315;

    // 0x18128d96b: shr rcx, 0x3c
    rcx = t30;

    // 0x18128d96f: mov rsi, rdx
    rsi = v3315;

    // 0x18128d972: shr rsi, 0x20
    rsi = t31;

    // 0x18128d976: shr rsi, cl
    rsi = t32;

    // 0x18128d979: xor rsi, rdx
    rsi = t33;

    // 0x18128d97c: imul rsi, rax
    rsi = t34;

    // 0x18128d980: xor rsi, r9
    rsi = t35;

    // 0x18128d98f: xor rcx, rsi
    rcx = t36;

    // 0x18128d996: setne al
    rax = t37;

    // 0x18128d99d: mov r9, qword ptr [r11 + 8]
    r9 = v2059;

    // 0x18128d9ab: mov rdx, r9
    rdx = v3402;

    // 0x18128d9ae: xor rdx, rax
    rdx = t38;

    // 0x18128d9b1: imul rdx, rax
    rdx = t39;

    // 0x18128d9b5: mov rcx, rdx
    rcx = v3415;

    // 0x18128d9b8: shr rcx, 0x3c
    rcx = t40;

    // 0x18128d9bc: mov r14, rdx
    r14 = v3415;

    // 0x18128d9bf: shr r14, 0x20
    r14 = t41;

    // 0x18128d9c3: shr r14, cl
    r14 = t42;

    // 0x18128d9c6: xor r14, rdx
    r14 = t43;

    // 0x18128d9c9: imul r14, rax
    r14 = t44;

    // 0x18128d9d7: mov rdx, r9
    rdx = v3402;

    // 0x18128d9da: xor rdx, rax
    rdx = t45;

    // 0x18128d9dd: imul rdx, rax
    rdx = t46;

    // 0x18128d9e1: mov rcx, rdx
    rcx = v3466;

    // 0x18128d9e4: shr rcx, 0x3c
    rcx = t47;

    // 0x18128d9e8: mov rdi, rdx
    rdi = v3466;

    // 0x18128d9eb: shr rdi, 0x20
    rdi = t48;

    // 0x18128d9ef: shr rdi, cl
    rdi = t49;

    // 0x18128d9f2: xor rdi, rdx
    rdi = t50;

    // 0x18128d9f5: imul rdi, rax
    rdi = t51;

    // 0x18128d9f9: mov r11, r10
    r11 = v2955;

    // 0x18128da04: xor rdi, r14
    rdi = t52;

    // 0x18128da13: xor rsi, rdi
    rsi = t53;

    // 0x18128da16: setne al
    rax = t54;

    // 0x18128da27: mov rdi, r9
    rdi = v3402;

    // 0x18128da2a: xor rdi, rax
    rdi = t55;

    // 0x18128da2d: imul rdi, rax
    rdi = t56;

    // 0x18128da31: mov rcx, rdi
    rcx = v3568;

    // 0x18128da34: shr rcx, 0x3c
    rcx = t57;

    // 0x18128da38: mov r8, rdi
    r8 = v3568;

    // 0x18128da3b: shr r8, 0x20
    r8 = t58;

    // 0x18128da3f: shr r8, cl
    r8 = t59;

    // 0x18128da42: xor r8, rdi
    r8 = t60;

    // 0x18128da45: imul r8, rax
    r8 = t61;

    // 0x18128da49: xor r8, r14
    r8 = t62;

    // 0x18128da59: xor rdi, r8
    rdi = t63;

    // 0x18128da5c: setne r13b
    r13 = t64;

    // 0x18128da6a: mov r8, r9
    r8 = v3402;

    // 0x18128da6d: xor r8, rax
    r8 = t65;

    // 0x18128da70: imul r8, rax
    r8 = t66;

    // 0x18128da74: mov rcx, r8
    rcx = v3644;

    // 0x18128da77: shr rcx, 0x3c
    rcx = t67;

    // 0x18128da7b: mov rbx, r8
    rbx = v3644;

    // 0x18128da7e: shr rbx, 0x20
    rbx = t68;

    // 0x18128da82: shr rbx, cl
    rbx = t69;

    // 0x18128da85: xor rbx, r8
    rbx = t70;

    // 0x18128da88: imul rbx, rax
    rbx = t71;

    // 0x18128da8c: xor rbx, r14
    rbx = t72;

    // 0x18128da9c: xor rcx, rbx
    rcx = t73;

    // 0x18128da9f: setne r10b
    r10 = t74;

    // 0x18128daa3: or rdi, rsi
    rdi = t75;

    // 0x18128daa8: or rdi, rcx
    rdi = t76;

    // 0x18128daab: sete sil
    rsi = t77;

    // 0x18128dab9: mov rbx, r9
    rbx = v3402;

    // 0x18128dabc: xor rbx, r8
    rbx = t78;

    // 0x18128dabf: imul rbx, r8
    rbx = t79;

    // 0x18128dac3: mov rcx, rbx
    rcx = v3743;

    // 0x18128dac6: shr rcx, 0x3c
    rcx = t80;

    // 0x18128daca: mov rdi, rbx
    rdi = v3743;

    // 0x18128dacd: shr rdi, 0x20
    rdi = t81;

    // 0x18128dad1: shr rdi, cl
    rdi = t82;

    // 0x18128dad4: and r11d, esi
    r11 = t83;

    // 0x18128dade: xor rdi, rbx
    rdi = t84;

    // 0x18128dae1: imul rdi, r8
    rdi = t85;

    // 0x18128daef: mov r8, r9
    r8 = v3402;

    // 0x18128daf2: xor r8, rsi
    r8 = t86;

    // 0x18128daf5: imul r8, rsi
    r8 = t87;

    // 0x18128daf9: mov rcx, r8
    rcx = v3813;

    // 0x18128dafc: shr rcx, 0x3c
    rcx = t88;

    // 0x18128db00: mov rax, r8
    rax = v3813;

    // 0x18128db03: shr rax, 0x20
    rax = t89;

    // 0x18128db07: shr rax, cl
    rax = t90;

    // 0x18128db0a: xor rax, r8
    rax = t91;

    // 0x18128db0d: imul rax, rsi
    rax = t92;

    // 0x18128db11: xor rdi, rax
    rdi = t93;

    // 0x18128db14: mov rdx, rax
    rdx = v3849;

    // 0x18128db21: xor rsi, rdi
    rsi = t94;

    // 0x18128db2e: mov rax, r9
    rax = v3402;

    // 0x18128db31: xor rax, r8
    rax = t95;

    // 0x18128db34: imul rax, r8
    rax = t96;

    // 0x18128db38: mov rcx, rax
    rcx = v3882;

    // 0x18128db3b: shr rcx, 0x3c
    rcx = t97;

    // 0x18128db3f: mov rdi, rax
    rdi = v3882;

    // 0x18128db42: shr rdi, 0x20
    rdi = t98;

    // 0x18128db46: shr rdi, cl
    rdi = t99;

    // 0x18128db49: xor rdi, rax
    rdi = t100;

    // 0x18128db4c: imul rdi, r8
    rdi = t101;

    // 0x18128db50: xor rdi, rdx
    rdi = t102;

    // 0x18128db53: mov rbx, rdx
    rbx = v3860;

    // 0x18128db64: mov rax, r9
    rax = v3402;

    // 0x18128db67: xor rax, rdx
    rax = t103;

    // 0x18128db6a: imul rax, rdx
    rax = t104;

    // 0x18128db6e: mov rcx, rax
    rcx = v3953;

    // 0x18128db71: shr rcx, 0x3c
    rcx = t105;

    // 0x18128db75: mov r8, rax
    r8 = v3953;

    // 0x18128db78: shr r8, 0x20
    r8 = t106;

    // 0x18128db7c: shr r8, cl
    r8 = t107;

    // 0x18128db89: xor rcx, rdi
    rcx = t108;

    // 0x18128db8c: or rcx, rsi
    rcx = t109;

    // 0x18128db8f: xor r8, rax
    r8 = t110;

    // 0x18128db92: imul r8, rdx
    r8 = t111;

    // 0x18128db96: xor r8, rbx
    r8 = t112;

    // 0x18128dba3: xor rax, r8
    rax = t113;

    // 0x18128dbad: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2794;

    // 0x18128dbb8: or rax, rcx
    rax = t114;

    // 0x18128dbbb: sete sil
    rsi = t115;

    // 0x18128dbbf: or r12, qword ptr [rbp - 0x18]
    r12 = t116;

    // 0x18128dbd1: mov al, byte ptr [rbp - 8]
    rax = t117;

    // 0x18128dbd4: or al, byte ptr [rbp - 0x38]
    rax = t117;

    // 0x18128dbe1: mov rdx, rsi
    rdx = v4072;

    // 0x18128dbe4: or rdx, rcx
    rdx = v4099;

    // 0x18128dbe7: mov rcx, r12
    rcx = v4054;

    // 0x18128dbea: or rcx, qword ptr [rbp - 0x40]
    rcx = t118;

    // 0x18128dbf8: or rcx, rax
    rcx = t119;

    // 0x18128dbfb: or rcx, r11
    rcx = t120;

    // 0x18128dbfe: or rcx, rdx
    rcx = v4150;

    // 0x18128dc12: imul rax, rcx
    rax = t121;

    // 0x18128dc20: add rcx, rax
    rcx = t122;

    // 0x18128dc23: mov rsi, rcx
    rsi = v4183;

    // 0x18128dc26: or r10, qword ptr [rbp - 0x10]
    r10 = t123;

    // 0x18128dc2a: or r13, r10
    r13 = t124;

    // 0x18128dc2d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2874;

    // 0x18128dc31: or r13, rdi
    r13 = v4200;

    // 0x18128dc34: or r13, rdx
    r13 = v4209;

    // 0x18128dc41: imul rax, r13
    rax = t125;

    // 0x18128dc4f: add rcx, rax
    rcx = t126;

    // 0x18128dc5c: imul rax, r13
    rax = t127;

    // 0x18128dc6a: add rdx, rax
    rdx = t128;

    // 0x18128dc6d: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x18128dc7b: imul rsi, qword ptr [rax + 0xc8]
    rsi = t129;

    // 0x18128dc8a: imul rcx, qword ptr [rax + 0x178]
    rcx = t130;

    // 0x18128dca8: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18128dcb2: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x18128dcbd: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18128dcc8: mov r12, qword ptr [rax + 0x78]
    r12 = v2048;

    // 0x18128dccc: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x18128dce8: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x18128dcf6: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18128dd0f: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x18128dd1a: mov rax, qword ptr [rax + 0x170]
    rax = v2411;

    // 0x18128dd41: mov rsi, rbx
    rsi = v4029;

    // 0x18128dd4e: sub r11, r9
    r11 = t131;

    // 0x18128dd51: mov rcx, r11
    rcx = v4470;

    // 0x18128dd54: sub rcx, rax
    rcx = t132;

    // 0x18128dd61: add rdx, rcx
    rdx = t133;

    // 0x18128dd64: mov r10, qword ptr [rbp - 0x68]
    r10 = v2957;

    // 0x18128dd68: imul rdx, r10
    rdx = v4490;

    // 0x18128dd6c: add rax, r9
    rax = t134;

    // 0x18128dd6f: add rax, rdx
    rax = t135;

    // 0x18128dd8d: mov rcx, r11
    rcx = v4470;

    // 0x18128dd90: sub rcx, rax
    rcx = t136;

    // 0x18128dd9d: add rdx, rcx
    rdx = t137;

    // 0x18128dda0: imul rdx, r10
    rdx = v4562;

    // 0x18128dda4: add rax, r9
    rax = t138;

    // 0x18128dda7: add rax, rdx
    rax = t139;

    // 0x18128ddc5: mov rcx, r11
    rcx = v4470;

    // 0x18128ddc8: sub rcx, rax
    rcx = t140;

    // 0x18128ddd5: add rdx, rcx
    rdx = t141;

    // 0x18128ddd8: imul rdx, r10
    rdx = v4632;

    // 0x18128dddc: add rax, r9
    rax = t142;

    // 0x18128dddf: mov rbx, r9
    rbx = v3402;

    // 0x18128dde2: add rax, rdx
    rax = t143;

    // 0x18128dde5: mov r9, rsi
    r9 = v4459;

    // 0x18128de04: imul r11, r10
    r11 = v4470;

    // 0x18128de1b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2807;

    // 0x18128de3e: add rdx, rax
    rdx = v4738;

    // 0x18128de52: mov rdi, r9
    rdi = v4662;

    // 0x18128de5f: mov rsi, r12
    rsi = v4343;

    // 0x18128de62: xor rsi, rdx
    rsi = t144;

    // 0x18128de65: imul rsi, rdx
    rsi = t145;

    // 0x18128de69: mov rcx, rsi
    rcx = v4787;

    // 0x18128de6c: shr rcx, 0x3c
    rcx = t146;

    // 0x18128de70: mov r10, rsi
    r10 = v4787;

    // 0x18128de73: shr r10, 0x20
    r10 = t147;

    // 0x18128de77: shr r10, cl
    r10 = t148;

    // 0x18128de8b: xor r10, rsi
    r10 = t149;

    // 0x18128de8e: imul r10, rdx
    r10 = t150;

    // 0x18128de9c: mov rsi, r12
    rsi = v4343;

    // 0x18128de9f: xor rsi, rax
    rsi = t151;

    // 0x18128dea2: imul rsi, rax
    rsi = t152;

    // 0x18128dea6: mov rcx, rsi
    rcx = v4859;

    // 0x18128dea9: shr rcx, 0x3c
    rcx = t153;

    // 0x18128dead: mov rdx, rsi
    rdx = v4859;

    // 0x18128deb0: shr rdx, 0x20
    rdx = t154;

    // 0x18128deb4: shr rdx, cl
    rdx = t155;

    // 0x18128deb7: xor rdx, rsi
    rdx = t156;

    // 0x18128deba: imul rdx, rax
    rdx = t157;

    // 0x18128debe: xor r10, rdx
    r10 = t158;

    // 0x18128decb: add rax, r10
    rax = t159;

    // 0x18128ded8: mov r10, r12
    r10 = v4343;

    // 0x18128dedb: xor r10, r9
    r10 = t160;

    // 0x18128dede: imul r10, r9
    r10 = t161;

    // 0x18128dee2: mov rcx, r10
    rcx = v4927;

    // 0x18128dee5: shr rcx, 0x3c
    rcx = t162;

    // 0x18128dee9: mov rsi, r10
    rsi = v4927;

    // 0x18128deec: shr rsi, 0x20
    rsi = t163;

    // 0x18128def0: shr rsi, cl
    rsi = t164;

    // 0x18128def3: xor rsi, r10
    rsi = t165;

    // 0x18128def6: imul rsi, r9
    rsi = t166;

    // 0x18128defa: xor rsi, rdx
    rsi = t167;

    // 0x18128df07: mov r10, r12
    r10 = v4343;

    // 0x18128df0a: xor r10, r9
    r10 = t168;

    // 0x18128df0d: imul r10, r9
    r10 = t169;

    // 0x18128df11: mov rcx, r10
    rcx = v4985;

    // 0x18128df14: shr rcx, 0x3c
    rcx = t170;

    // 0x18128df18: mov r15, r10
    r15 = v4985;

    // 0x18128df1b: shr r15, 0x20
    r15 = t171;

    // 0x18128df1f: shr r15, cl
    r15 = t172;

    // 0x18128df2c: xor rcx, rsi
    rcx = t173;

    // 0x18128df2f: xor r15, r10
    r15 = t174;

    // 0x18128df32: imul r15, r9
    r15 = t175;

    // 0x18128df36: xor r15, rdx
    r15 = t176;

    // 0x18128df43: xor rsi, r15
    rsi = t177;

    // 0x18128df5a: or rsi, rcx
    rsi = t178;

    // 0x18128df5d: sete r10b
    r10 = t179;

    // 0x18128df6b: mov r9, r12
    r9 = v4343;

    // 0x18128df6e: xor r9, rsi
    r9 = t180;

    // 0x18128df71: imul r9, rsi
    r9 = t181;

    // 0x18128df75: mov rcx, r9
    rcx = v5094;

    // 0x18128df78: shr rcx, 0x3c
    rcx = t182;

    // 0x18128df7c: mov r15, r9
    r15 = v5094;

    // 0x18128df7f: shr r15, 0x20
    r15 = t183;

    // 0x18128df83: shr r15, cl
    r15 = t184;

    // 0x18128df86: xor r15, r9
    r15 = t185;

    // 0x18128df89: imul r15, rsi
    r15 = t186;

    // 0x18128df8d: xor r15, rdx
    r15 = t187;

    // 0x18128dfa0: sete r8b
    r8 = t188;

    // 0x18128dfa4: and r8d, r10d
    r8 = t189;

    // 0x18128dfa7: imul r8, rax
    r8 = t190;

    // 0x18128dfab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3284;

    // 0x18128dfb2: or rcx, qword ptr [rbp - 0x28]
    rcx = t191;

    // 0x18128dfd0: sub rdi, r8
    rdi = t192;

    // 0x18128dfd3: add rdi, 0x2147a
    rdi = t193;

    // 0x18128dfda: imul rdi, rax
    rdi = v5213;

    // 0x18128dfe0: or rcx, qword ptr [rbp - 0x78]
    rcx = t194;

    // 0x18128dfe4: sete al
    rax = t195;

    // 0x18128dfe7: mov rdx, rax
    rdx = v5239;

    // 0x18128dff4: mov r9, qword ptr [rbp - 0x20]
    r9 = v3048;

    // 0x18128dff8: xor r9, rax
    r9 = t196;

    // 0x18128dffb: imul r9, rax
    r9 = t197;

    // 0x18128dfff: mov rcx, r9
    rcx = v5254;

    // 0x18128e002: shr rcx, 0x3c
    rcx = t198;

    // 0x18128e006: mov rsi, r9
    rsi = v5254;

    // 0x18128e009: shr rsi, 0x20
    rsi = t199;

    // 0x18128e00d: shr rsi, cl
    rsi = t200;

    // 0x18128e014: and edx, r10d
    rdx = t201;

    // 0x18128e017: mov r10, rdx
    r10 = v5291;

    // 0x18128e01e: xor rsi, r9
    rsi = t202;

    // 0x18128e021: imul rsi, rax
    rsi = t203;

    // 0x18128e025: xor rsi, qword ptr [rbp - 0x80]
    rsi = t204;

    // 0x18128e02d: mov rax, qword ptr [rbp - 0xe0]
    rax = v4304;

    // 0x18128e034: lea r13, [r8 + rax]
    r13 = t205;

    // 0x18128e03c: add r8, rdi
    r8 = t206;

    // 0x18128e03f: mov rax, rsi
    rax = v5322;

    // 0x18128e042: sub rax, r8
    rax = t207;

    // 0x18128e04f: add r11, rax
    r11 = t208;

    // 0x18128e05c: mov r9, rbx
    r9 = v4652;

    // 0x18128e05f: mov rsi, rbx
    rsi = v4652;

    // 0x18128e069: xor r9, rax
    r9 = t209;

    // 0x18128e06c: imul r9, rax
    r9 = t210;

    // 0x18128e070: mov rcx, r9
    rcx = v5407;

    // 0x18128e073: shr rcx, 0x3c
    rcx = t211;

    // 0x18128e077: mov rdx, r9
    rdx = v5407;

    // 0x18128e07a: shr rdx, 0x20
    rdx = t212;

    // 0x18128e07e: shr rdx, cl
    rdx = t213;

    // 0x18128e081: xor rdx, r9
    rdx = t214;

    // 0x18128e084: imul rdx, rax
    rdx = t215;

    // 0x18128e088: xor rdx, r14
    rdx = t216;

    // 0x18128e08f: imul r11, r10
    r11 = t217;

    // 0x18128e093: add r8, r11
    r8 = t218;

    // 0x18128e0a0: sub r9, r8
    r9 = t219;

    // 0x18128e0ab: imul r9, rax
    r9 = v5479;

    // 0x18128e0af: sub rdx, r8
    rdx = t220;

    // 0x18128e0b2: sub rdx, r9
    rdx = t221;

    // 0x18128e0bf: mov rax, rsi
    rax = v5387;

    // 0x18128e0c2: xor rax, rbx
    rax = t222;

    // 0x18128e0c5: imul rax, rbx
    rax = t223;

    // 0x18128e0c9: mov rcx, rax
    rcx = v5531;

    // 0x18128e0cc: shr rcx, 0x3c
    rcx = t224;

    // 0x18128e0d0: mov r14, rax
    r14 = v5531;

    // 0x18128e0d3: shr r14, 0x20
    r14 = t225;

    // 0x18128e0d7: shr r14, cl
    r14 = t226;

    // 0x18128e0e4: add rcx, rdx
    rcx = t227;

    // 0x18128e0e7: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3773;

    // 0x18128e0ee: imul rcx, r15
    rcx = t228;

    // 0x18128e0f2: lea r10, [r9 + rcx]
    r10 = t229;

    // 0x18128e100: sub rsi, r8
    rsi = t230;

    // 0x18128e103: sub rsi, r10
    rsi = t231;

    // 0x18128e106: xor r14, rax
    r14 = t232;

    // 0x18128e109: imul r14, rbx
    r14 = t233;

    // 0x18128e10d: xor r14, qword ptr [rbp - 0x50]
    r14 = t234;

    // 0x18128e115: sub r14, r8
    r14 = t235;

    // 0x18128e118: sub r14, r9
    r14 = t236;

    // 0x18128e11b: sub r14, rcx
    r14 = t237;

    // 0x18128e11e: mov rax, qword ptr [rbp - 0x98]
    rax = v4099;

    // 0x18128e129: sub r14, rsi
    r14 = v5641;

    // 0x18128e136: add rax, r14
    rax = t238;

    // 0x18128e139: add rdi, r13
    rdi = t239;

    // 0x18128e13c: add rdi, r11
    rdi = t240;

    // 0x18128e13f: add rdi, r10
    rdi = t241;

    // 0x18128e142: add rdi, rsi
    rdi = v5689;

    // 0x18128e14f: add rdx, rdi
    rdx = t242;

    // 0x18128e152: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4072;

    // 0x18128e15d: add rdx, rax
    rdx = v5707;

    // 0x18128e164: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3389;

    // 0x18128e168: or rsi, qword ptr [rbp - 0x100]
    rsi = t243;

    // 0x18128e16f: or rsi, qword ptr [rbp - 0x48]
    rsi = t244;

    // 0x18128e185: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4317;

    // 0x18128e18c: imul rdx, r8
    rdx = t245;

    // 0x18128e190: imul rsi, r8
    rsi = t246;

    // 0x18128e19e: mov rax, rsi
    rax = v5777;

    // 0x18128e1a1: imul rax, rdi
    rax = t247;

    // 0x18128e1a5: add rax, rdx
    rax = t248;

    // 0x18128e1a8: imul rsi, rcx
    rsi = t249;

    // 0x18128e1b6: mov rdx, r8
    rdx = v5771;

    // 0x18128e1b9: imul rcx, r8
    rcx = t250;

    // 0x18128e1bd: imul rdx, rdi
    rdx = t251;

    // 0x18128e1c1: add rcx, rsi
    rcx = t252;

    // 0x18128e1c4: add rdx, rsi
    rdx = t253;

    // 0x18128e1c7: imul rcx, r15
    rcx = t254;

    // 0x18128e1cb: add rax, rcx
    rax = t255;

    // 0x18128e1ce: sub rdx, rcx
    rdx = t256;

    // 0x18128e1d1: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4114;

    // 0x18128e1dc: add rdx, rax
    rdx = v5833;

    // 0x18128e1f0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2794;

    // 0x18128e20e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4423;

    // 0x18128e215: mov rsi, rdx
    rsi = v5906;

    // 0x18128e21b: mov rdi, rsi
    rdi = v5910;

    // 0x18128e222: sub r12, rdx
    r12 = v4343;

    // 0x18128e225: mov rsi, rdx
    rsi = v5906;

    // 0x18128e230: or r14, qword ptr [rbp - 0x30]
    r14 = v5291;

    // 0x18128e234: mov r13, r14
    r13 = v5950;

    // 0x18128e23b: imul r13, r12
    r13 = t257;

    // 0x18128e23f: xor rcx, qword ptr [rbp - 0x20]
    rcx = t258;

    // 0x18128e243: mov rax, rdi
    rax = v5918;

    // 0x18128e246: sub rax, r13
    rax = t259;

    // 0x18128e253: imul rdx, rcx
    rdx = t260;

    // 0x18128e257: add rcx, rax
    rcx = t261;

    // 0x18128e25a: add rdx, rax
    rdx = t262;

    // 0x18128e25d: mov r8, qword ptr [rbp - 0x28]
    r8 = v5487;

    // 0x18128e261: imul rcx, r8
    rcx = v5997;

    // 0x18128e265: sub r12, r13
    r12 = t263;

    // 0x18128e268: sub r12, rcx
    r12 = t264;

    // 0x18128e26b: sub rdx, rcx
    rdx = t265;

    // 0x18128e26e: add r13, rsi
    r13 = v5970;

    // 0x18128e271: add r13, rcx
    r13 = t266;

    // 0x18128e274: imul rdx, r15
    rdx = t267;

    // 0x18128e278: mov r9, r15
    r9 = v5570;

    // 0x18128e27b: sub r12, rdx
    r12 = t268;

    // 0x18128e27e: add r13, rdx
    r13 = t269;

    // 0x18128e285: add r13, r12
    r13 = v6073;

    // 0x18128e2d3: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x18128e317: xor rdx, qword ptr [rbp - 0xd8]
    rdx = t270;

    // 0x18128e31e: mov rax, qword ptr [rbp - 0xc0]
    rax = v4345;

    // 0x18128e325: sub rax, rdx
    rax = t271;

    // 0x18128e328: imul r14, rax
    r14 = t272;

    // 0x18128e32c: add rdx, r14
    rdx = t273;

    // 0x18128e33d: sub rcx, rdx
    rcx = t274;

    // 0x18128e340: imul rcx, r8
    rcx = v6286;

    // 0x18128e344: mov r15, r8
    r15 = v6013;

    // 0x18128e347: sub rdi, rdx
    rdi = t275;

    // 0x18128e34a: add rdx, rcx
    rdx = t276;

    // 0x18128e34d: sub rdi, rcx
    rdi = t277;

    // 0x18128e350: add rcx, r14
    rcx = t278;

    // 0x18128e353: sub rax, rcx
    rax = t279;

    // 0x18128e356: imul rdi, r9
    rdi = t280;

    // 0x18128e35a: add rdx, rdi
    rdx = t281;

    // 0x18128e35d: sub rax, rdi
    rax = t282;

    // 0x18128e364: add rax, rdx
    rax = v6344;

    // 0x18128e37c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4358;

    // 0x18128e387: mov r14, qword ptr [rbp - 0x40]
    r14 = v5749;

    // 0x18128e38b: mov rdi, r14
    rdi = v6393;

    // 0x18128e39c: mov rcx, rdi
    rcx = v6397;

    // 0x18128e3a3: add rcx, rax
    rcx = v6389;

    // 0x18128e3bc: add rdx, rdi
    rdx = v6417;

    // 0x18128e3bf: add rsi, rdi
    rsi = v6417;

    // 0x18128e3c6: add rcx, rdx
    rcx = v6447;

    // 0x18128e3c9: sub rsi, rdx
    rsi = v6439;

    // 0x18128e3d0: mov rax, r11
    rax = v5849;

    // 0x18128e3d3: add rsi, rcx
    rsi = v6451;

    // 0x18128e3eb: mov r11, qword ptr [rbp - 0x20]
    r11 = v3048;

    // 0x18128e3ef: imul rsi, r11
    rsi = t283;

    // 0x18128e3f3: mov rdi, r14
    rdi = v6393;

    // 0x18128e3f6: imul rdi, r11
    rdi = t284;

    // 0x18128e404: mov rcx, rdi
    rcx = v6504;

    // 0x18128e407: imul rcx, r8
    rcx = t285;

    // 0x18128e40b: add rcx, rsi
    rcx = t286;

    // 0x18128e40e: imul rdi, rdx
    rdi = t287;

    // 0x18128e41c: imul rdx, r11
    rdx = t288;

    // 0x18128e420: imul r11, r8
    r11 = t289;

    // 0x18128e424: add rdx, rdi
    rdx = t290;

    // 0x18128e427: add r11, rdi
    r11 = t291;

    // 0x18128e42a: mov rdi, r9
    rdi = v6063;

    // 0x18128e42d: imul rdx, r9
    rdx = t292;

    // 0x18128e431: add rcx, rdx
    rcx = t293;

    // 0x18128e434: sub r11, rdx
    r11 = t294;

    // 0x18128e43b: add r11, rcx
    r11 = v6560;

    // 0x18128e450: mov r9, qword ptr [rbp - 0x10]
    r9 = v4384;

    // 0x18128e454: imul rsi, r9
    rsi = t295;

    // 0x18128e458: mov r8, r14
    r8 = v6393;

    // 0x18128e45b: or r8, rdi
    r8 = t296;

    // 0x18128e45e: mov r14, rdi
    r14 = v6554;

    // 0x18128e461: imul r8, r9
    r8 = t297;

    // 0x18128e46f: mov rcx, r8
    rcx = v6620;

    // 0x18128e472: imul rcx, rdi
    rcx = t298;

    // 0x18128e476: add rcx, rsi
    rcx = t299;

    // 0x18128e479: imul r8, rdx
    r8 = t300;

    // 0x18128e487: imul rdx, r9
    rdx = t301;

    // 0x18128e48b: imul r9, rdi
    r9 = t302;

    // 0x18128e48f: add rdx, r8
    rdx = t303;

    // 0x18128e492: add r9, r8
    r9 = t304;

    // 0x18128e49d: add rcx, rdx
    rcx = v6632;

    // 0x18128e4a0: sub r9, rdx
    r9 = v6662;

    // 0x18128e4ab: add r9, rcx
    r9 = v6674;

    // 0x18128e4c0: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4397;

    // 0x18128e4ca: imul r10, r15
    r10 = v6721;

    // 0x18128e4e1: imul r11, r14
    r11 = t305;

    // 0x18128e4e5: add r11, r10
    r11 = t306;

    // 0x18128e4e8: add rdx, r11
    rdx = t307;

    // 0x18128e4eb: neg r11
    r11 = t308;

    // 0x18128e4f2: add r11, rdx
    r11 = v6771;

    // 0x18128e4f5: mov rax, qword ptr [rbp - 0x18]
    rax = v4410;

    // 0x18128e4f9: sub rax, qword ptr [rbp - 0xa8]
    rax = v6799;

    // 0x18128e504: mov r10, qword ptr [rbp - 0x48]
    r10 = v5950;

    // 0x18128e508: imul r10, rax
    r10 = t309;

    // 0x18128e521: mov rax, qword ptr [rbp - 0xf8]
    rax = v4652;

    // 0x18128e528: mov rsi, rax
    rsi = v6852;

    // 0x18128e52b: neg rsi
    rsi = t310;

    // 0x18128e538: and rsi, r8
    rsi = t311;

    // 0x18128e53b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4371;

    // 0x18128e542: mov rdi, rdx
    rdi = v6873;

    // 0x18128e545: sub rdi, rax
    rdi = t312;

    // 0x18128e548: shr rdx, 0x25
    rdx = t313;

    // 0x18128e54c: shr rax, 0x25
    rax = t314;

    // 0x18128e554: adc edx, -1
    rdx = t315;

    // 0x18128e557: sub edx, eax
    rdx = t316;

    // 0x18128e559: and rdi, r8
    rdi = t317;

    // 0x18128e55f: adc edx, 0
    rdx = t318;

    // 0x18128e562: mov ebx, edx
    rbx = t318;

    // 0x18128e564: shl rdx, 0x25
    rdx = t319;

    // 0x18128e568: or rdx, rdi
    rdx = t320;

    // 0x18128e56b: sar rdx, cl
    rdx = t321;

    // 0x18128e578: mov rax, qword ptr [rbp - 0x60]
    rax = v4746;

    // 0x18128e57c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4818;

    // 0x18128e584: mov rdi, rdx
    rdi = v6965;

    // 0x18128e587: sub rdi, r9
    rdi = t322;

    // 0x18128e594: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2673;

    // 0x18128e59b: mov r12, rdx
    r12 = v6965;

    // 0x18128e59e: xor r12, r8
    r12 = t323;

    // 0x18128e5a1: imul r12, r8
    r12 = t324;

    // 0x18128e5a5: mov rcx, r12
    rcx = v7012;

    // 0x18128e5a8: shr rcx, 0x3c
    rcx = t325;

    // 0x18128e5ac: mov r14, r12
    r14 = v7012;

    // 0x18128e5af: shr r14, 0x20
    r14 = t326;

    // 0x18128e5b3: shr r14, cl
    r14 = t327;

    // 0x18128e5c0: add rsi, rdi
    rsi = t328;

    // 0x18128e5c3: xor r14, r12
    r14 = t329;

    // 0x18128e5c6: imul r14, r8
    r14 = t330;

    // 0x18128e5d4: mov r12, rdx
    r12 = v6965;

    // 0x18128e5d7: xor r12, r8
    r12 = t331;

    // 0x18128e5da: imul r12, r8
    r12 = t332;

    // 0x18128e5de: mov rcx, r12
    rcx = v7073;

    // 0x18128e5e1: shr rcx, 0x3c
    rcx = t333;

    // 0x18128e5e5: mov rdi, r12
    rdi = v7073;

    // 0x18128e5e8: shr rdi, 0x20
    rdi = t334;

    // 0x18128e5ec: shr rdi, cl
    rdi = t335;

    // 0x18128e5ef: xor rdi, r12
    rdi = t336;

    // 0x18128e5f2: imul rdi, r8
    rdi = t337;

    // 0x18128e5f6: xor rdi, r14
    rdi = t338;

    // 0x18128e603: mov rax, rdx
    rax = v6965;

    // 0x18128e606: xor rax, r8
    rax = t339;

    // 0x18128e609: imul rax, r8
    rax = t340;

    // 0x18128e60d: mov rcx, rax
    rcx = v7131;

    // 0x18128e610: shr rcx, 0x3c
    rcx = t341;

    // 0x18128e614: mov r12, rax
    r12 = v7131;

    // 0x18128e617: shr r12, 0x20
    r12 = t342;

    // 0x18128e61b: shr r12, cl
    r12 = t343;

    // 0x18128e628: xor rcx, rdi
    rcx = t344;

    // 0x18128e62b: xor r12, rax
    r12 = t345;

    // 0x18128e62e: imul r12, r8
    r12 = t346;

    // 0x18128e632: xor r12, r14
    r12 = t347;

    // 0x18128e63f: xor rdi, r12
    rdi = t348;

    // 0x18128e642: or rdi, rcx
    rdi = t349;

    // 0x18128e64f: mov r8, rdx
    r8 = v6965;

    // 0x18128e652: xor r8, rax
    r8 = t350;

    // 0x18128e655: imul r8, rax
    r8 = t351;

    // 0x18128e659: mov rcx, r8
    rcx = v7214;

    // 0x18128e65c: shr rcx, 0x3c
    rcx = t352;

    // 0x18128e660: mov r12, r8
    r12 = v7214;

    // 0x18128e663: shr r12, 0x20
    r12 = t353;

    // 0x18128e667: shr r12, cl
    r12 = t354;

    // 0x18128e66a: xor r12, r8
    r12 = t355;

    // 0x18128e66d: imul r12, rax
    r12 = t356;

    // 0x18128e671: xor r12, r14
    r12 = t357;

    // 0x18128e67e: xor rax, r12
    rax = t358;

    // 0x18128e681: shr ebx, 0x1a
    rbx = t359;

    // 0x18128e684: and ebx, 1
    rbx = t360;

    // 0x18128e687: or rax, rdi
    rax = t361;

    // 0x18128e68a: setne cl
    rcx = t362;

    // 0x18128e68d: mov rax, rdx
    rax = v6965;

    // 0x18128e690: neg rax
    rax = t363;

    // 0x18128e69d: and rax, r8
    rax = t364;

    // 0x18128e6a5: sub rdi, rdx
    rdi = t365;

    // 0x18128e6a8: and rdi, r8
    rdi = t366;

    // 0x18128e6ab: shr rdx, 0x25
    rdx = t367;

    // 0x18128e6b3: sbb edx, -1
    rdx = t368;

    // 0x18128e6b9: mov rax, qword ptr [rbp - 8]
    rax = v5721;

    // 0x18128e6c0: mov rax, qword ptr [rbp - 0xb8]
    rax = v5855;

    // 0x18128e6cf: mov rax, qword ptr [rbp - 0xc0]
    rax = v6364;

    // 0x18128e6dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v6473;

    // 0x18128e6eb: mov rax, qword ptr [rbp - 0x20]
    rax = v6580;

    // 0x18128e6f6: mov rax, qword ptr [rbp - 0x110]
    rax = v4259;

    // 0x18128e704: mov rax, qword ptr [rbp - 0x10]
    rax = v6694;

    // 0x18128e716: sbb edx, 0
    rdx = t369;

    // 0x18128e719: neg edx
    rdx = t370;

    // 0x18128e71b: shr edx, 0x1a
    rdx = t371;

    // 0x18128e71e: and edx, 1
    rdx = t372;

    // 0x18128e721: mov eax, ebx
    rax = t360;

    // 0x18128e723: and al, dl
    rax = t373;

    // 0x18128e725: xor al, dl
    rax = t374;

    // 0x18128e727: xor al, 1
    rax = t375;

    // 0x18128e729: and al, cl
    rax = t376;

    // 0x18128e72b: and bl, al
    rbx = t377;

    // 0x18128e72d: xor bl, al
    rbx = t378;

    // 0x18128e72f: movzx eax, bl
    rax = t379;

    // 0x18128e732: imul rax, rsi
    rax = t380;

    // 0x18128e736: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5910;

    // 0x18128e73a: sub rdx, r10
    rdx = t381;

    // 0x18128e747: add rsi, rdx
    rsi = t382;

    // 0x18128e74a: add rsi, r9
    rsi = t383;

    // 0x18128e74d: add rsi, rax
    rsi = t384;

    // 0x18128e750: add rax, r9
    rax = t385;

    // 0x18128e75d: imul rcx, rax
    rcx = t386;

    // 0x18128e761: add rcx, rdx
    rcx = t387;

    // 0x18128e764: mov r12, qword ptr [rbp - 0x28]
    r12 = v5487;

    // 0x18128e768: imul rsi, r12
    rsi = v7590;

    // 0x18128e76c: add r10, rsi
    r10 = t388;

    // 0x18128e76f: sub rcx, rsi
    rcx = t389;

    // 0x18128e77c: add rax, rcx
    rax = t390;

    // 0x18128e77f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6801;

    // 0x18128e783: mov rcx, r10
    rcx = v7626;

    // 0x18128e786: sub rdx, r10
    rdx = t391;

    // 0x18128e789: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4423;

    // 0x18128e790: add rcx, r10
    rcx = v7654;

    // 0x18128e793: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3773;

    // 0x18128e79a: imul rax, r13
    rax = t392;

    // 0x18128e79e: add rcx, rax
    rcx = t393;

    // 0x18128e7a1: sub rdx, rax
    rdx = t394;

    // 0x18128e7ac: add rdx, rcx
    rdx = v7680;

    // 0x18128e7c7: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4304;

    // 0x18128e7de: add rcx, qword ptr [rbp - 0x68]
    rcx = t395;

    // 0x18128e7ec: mov r14, qword ptr [rbp - 0x88]
    r14 = v5185;

    // 0x18128e7f3: imul rdx, r14
    rdx = v7756;

    // 0x18128e801: imul r14, rsi
    r14 = v7764;

    // 0x18128e805: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5291;

    // 0x18128e809: imul rcx, rdi
    rcx = t396;

    // 0x18128e81a: imul rsi, rdi
    rsi = t397;

    // 0x18128e83e: add r8, r10
    r8 = v7664;

    // 0x18128e841: mov rdi, r9
    rdi = v7802;

    // 0x18128e844: sub rdi, r10
    rdi = v7814;

    // 0x18128e851: mov r11, qword ptr [rbp - 0x38]
    r11 = v6196;

    // 0x18128e859: add r11, rdi
    r11 = v7826;

    // 0x18128e85c: add r10, rdi
    r10 = v7828;

    // 0x18128e85f: imul r11, r12
    r11 = v7832;

    // 0x18128e863: add r8, r11
    r8 = v7848;

    // 0x18128e86c: imul r10, r13
    r10 = t398;

    // 0x18128e870: add r8, r10
    r8 = t399;

    // 0x18128e873: sub r9, r10
    r9 = t400;

    // 0x18128e87e: add r9, r8
    r9 = v7880;

    // 0x18128e888: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4274;

    // 0x18128e896: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4289;

    // 0x18128e8ae: add rdi, qword ptr [rbp - 0x80]
    rdi = t401;

    // 0x18128e8b2: sub rbx, rcx
    rbx = t402;

    // 0x18128e8b5: add rdi, rbx
    rdi = t403;

    // 0x18128e8b8: imul rdi, r13
    rdi = t404;

    // 0x18128e8bc: mov r8, rbx
    r8 = v7955;

    // 0x18128e8bf: sub r8, rdi
    r8 = t405;

    // 0x18128e8cc: add r9, r8
    r9 = t406;

    // 0x18128e8cf: add rbx, qword ptr [rbp - 0x70]
    rbx = t407;

    // 0x18128e8d3: mov r11, qword ptr [rbp - 0x98]
    r11 = v4099;

    // 0x18128e8de: sub rbx, rdi
    rbx = t408;

    // 0x18128e8e1: sub rbx, r9
    rbx = v8009;

    // 0x18128e8ee: add r8, rbx
    r8 = t409;

    // 0x18128e8f1: add rcx, rax
    rcx = t410;

    // 0x18128e8f4: add rcx, rdi
    rcx = t411;

    // 0x18128e8f7: add rcx, r9
    rcx = v8043;

    // 0x18128e904: add rax, rcx
    rax = t412;

    // 0x18128e907: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4072;

    // 0x18128e912: add rax, r8
    rax = v8061;

    // 0x18128e926: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4330;

    // 0x18128e930: add rax, qword ptr [rbp - 0x78]
    rax = t413;

    // 0x18128e93b: mov r8, r14
    r8 = v7766;

    // 0x18128e93e: sub r8, rsi
    r8 = t414;

    // 0x18128e94b: add rax, r8
    rax = t415;

    // 0x18128e94e: imul rax, r12
    rax = v8137;

    // 0x18128e952: sub r8, rax
    r8 = t416;

    // 0x18128e95f: add rcx, r8
    rcx = t417;

    // 0x18128e962: imul rcx, r13
    rcx = t418;

    // 0x18128e966: sub r8, rcx
    r8 = t419;

    // 0x18128e973: add rdi, r8
    rdi = t420;

    // 0x18128e97a: sub r8, rdi
    r8 = v8171;

    // 0x18128e97d: mov r10, r8
    r10 = v8193;

    // 0x18128e98a: add r8, r10
    r8 = t421;

    // 0x18128e994: add rdx, rsi
    rdx = t422;

    // 0x18128e997: add rdx, rax
    rdx = t423;

    // 0x18128e99a: add rdx, rcx
    rdx = t424;

    // 0x18128e99d: add rdx, rdi
    rdx = v8241;

    // 0x18128e9a0: add rdx, r8
    rdx = v8249;

    // 0x18128e9ad: add rax, rdx
    rax = t425;

    // 0x18128e9b0: add rax, qword ptr [rbp - 8]
    rax = t426;

    // 0x18128e9b4: mov r12, r15
    r12 = v7001;

    // 0x18128e9be: pop rbp
    rbp = v2057;

    // 0x1803a06f5: mov rsp, r12
    rsp = v8283;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7376;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6085;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7400;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7413;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7426;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7439;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7452;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6791;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7700;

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
    rax = v7900;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7919;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7932;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8327;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8325;

    // 0x180185aad: mov rdx, rcx
    rdx = v8325;

    // 0x180185ab0: imul rdx, rax
    rdx = t427;

    // 0x180185ab4: mov r15, rdx
    r15 = v8477;

    // 0x180185ab7: shr r15, 0x20
    r15 = t428;

    // 0x180185abb: mov rcx, rdx
    rcx = v8477;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t429;

    // 0x180185ac2: shr r15, cl
    r15 = t430;

    // 0x180185ac5: xor r15, rdx
    r15 = t431;

    // 0x180185ac8: imul r15, rax
    r15 = t432;

    // 0x180185acc: xor r15, rbx
    r15 = t433;

    // 0x180185ad9: imul rax, r15
    rax = t434;

    // 0x180185ae4: neg rax
    rax = t435;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t436;

    // 0x180185b00: neg rax
    rax = t437;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t438;

    // 0x180185b1c: neg rax
    rax = t439;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t440;

    // 0x180185b38: neg rax
    rax = t441;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t442;

    // 0x180185b57: xor r8, rbx
    r8 = t443;

    // 0x180185b5a: xor r8, rax
    r8 = t444;

    // 0x180185b67: imul rax, r15
    rax = t445;

    // 0x180185b72: sub r9, rax
    r9 = t446;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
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
    *(uint8_t*)0x7fff001fee7f = t454;
    *(uint8_t*)0x7fff001fee7e = t455;
    *(uint8_t*)0x7fff001fee7d = t456;
    *(uint8_t*)0x7fff001fee7c = t457;
    *(uint8_t*)0x7fff001fee7b = t458;
    *(uint8_t*)0x7fff001fee7a = t459;
    *(uint8_t*)0x7fff001fee79 = t460;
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
    *(uint8_t*)0x7fff001fee27 = t461;
    *(uint8_t*)0x7fff001fee26 = t462;
    *(uint8_t*)0x7fff001fee25 = t463;
    *(uint8_t*)0x7fff001fee24 = t464;
    *(uint8_t*)0x7fff001fee23 = t465;
    *(uint8_t*)0x7fff001fee22 = t466;
    *(uint8_t*)0x7fff001fee21 = t467;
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
    *(uint8_t*)0x7fff001feebf = t468;
    *(uint8_t*)0x7fff001feebe = t469;
    *(uint8_t*)0x7fff001feebd = t470;
    *(uint8_t*)0x7fff001feebc = t471;
    *(uint8_t*)0x7fff001feebb = t472;
    *(uint8_t*)0x7fff001feeba = t473;
    *(uint8_t*)0x7fff001feeb9 = t474;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t475;
    *(uint8_t*)0x7fff001feec6 = t476;
    *(uint8_t*)0x7fff001feec5 = t477;
    *(uint8_t*)0x7fff001feec4 = t478;
    *(uint8_t*)0x7fff001feec3 = t479;
    *(uint8_t*)0x7fff001feec2 = t480;
    *(uint8_t*)0x7fff001feec1 = t481;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t482;
    *(uint8_t*)0x7fff001feee6 = t483;
    *(uint8_t*)0x7fff001feee5 = t484;
    *(uint8_t*)0x7fff001feee4 = t485;
    *(uint8_t*)0x7fff001feee3 = t486;
    *(uint8_t*)0x7fff001feee2 = t487;
    *(uint8_t*)0x7fff001feee1 = t488;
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
    *(uint8_t*)0x7fff001feeff = t489;
    *(uint8_t*)0x7fff001feefe = t490;
    *(uint8_t*)0x7fff001feefd = t491;
    *(uint8_t*)0x7fff001feefc = t492;
    *(uint8_t*)0x7fff001feefb = t493;
    *(uint8_t*)0x7fff001feefa = t494;
    *(uint8_t*)0x7fff001feef9 = t495;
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
    *(uint8_t*)0x7fff001fef0f = t496;
    *(uint8_t*)0x7fff001fef0e = t497;
    *(uint8_t*)0x7fff001fef0d = t498;
    *(uint8_t*)0x7fff001fef0c = t499;
    *(uint8_t*)0x7fff001fef0b = t500;
    *(uint8_t*)0x7fff001fef0a = t501;
    *(uint8_t*)0x7fff001fef09 = t502;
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
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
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
    *(uint8_t*)0x7fff001fef67 = t510;
    *(uint8_t*)0x7fff001fef66 = t511;
    *(uint8_t*)0x7fff001fef65 = t512;
    *(uint8_t*)0x7fff001fef64 = t513;
    *(uint8_t*)0x7fff001fef63 = t514;
    *(uint8_t*)0x7fff001fef62 = t515;
    *(uint8_t*)0x7fff001fef61 = t516;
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
    *(uint8_t*)0x7fff001fef7f = t517;
    *(uint8_t*)0x7fff001fef7e = t518;
    *(uint8_t*)0x7fff001fef7d = t519;
    *(uint8_t*)0x7fff001fef7c = t520;
    *(uint8_t*)0x7fff001fef7b = t521;
    *(uint8_t*)0x7fff001fef7a = t522;
    *(uint8_t*)0x7fff001fef79 = t523;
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
    *(uint8_t*)0x7fff001fefbf = t524;
    *(uint8_t*)0x7fff001fefbe = t525;
    *(uint8_t*)0x7fff001fefbd = t526;
    *(uint8_t*)0x7fff001fefbc = t527;
    *(uint8_t*)0x7fff001fefbb = t528;
    *(uint8_t*)0x7fff001fefba = t529;
    *(uint8_t*)0x7fff001fefb9 = t530;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b87af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b4c8f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b4c905: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18128d7a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t524;
    *(uint8_t*)0x7fff001fee36 = t525;
    *(uint8_t*)0x7fff001fee35 = t526;
    *(uint8_t*)0x7fff001fee34 = t527;
    *(uint8_t*)0x7fff001fee33 = t528;
    *(uint8_t*)0x7fff001fee32 = t529;
    *(uint8_t*)0x7fff001fee31 = t530;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18128d7d5: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x18128d7d9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x18128d7ff: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x427ada2616d94d3;

    // 0x18128d805: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2874;

    // 0x18128d815: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x427ada2616d94d4;

    // 0x18128d827: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6f53590da2a3c378;

    // 0x18128d82d: mov dword ptr [rbp - 0x30], ebx
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x18128d83a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6f53590da2a3c377;

    // 0x18128d84b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2957;

    // 0x18128d865: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeaf94fb64f0c6100;

    // 0x18128d86b: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xa4;
    *(uint8_t*)0x7fff001feda6 = 0x77;
    *(uint8_t*)0x7fff001feda5 = 0xf8;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint8_t*)0x7fff001feda3 = 0x9b;
    *(uint8_t*)0x7fff001feda2 = 0xc4;
    *(uint8_t*)0x7fff001feda1 = 0x5f;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x18128d87d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x18128d887: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18128d8f7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t531;
    *(uint8_t*)0x7fff001fee0e = t532;
    *(uint8_t*)0x7fff001fee0d = t533;
    *(uint8_t*)0x7fff001fee0c = t534;
    *(uint8_t*)0x7fff001fee0b = t535;
    *(uint8_t*)0x7fff001fee0a = t536;
    *(uint8_t*)0x7fff001fee09 = t537;
    *(uint64_t*)0x7fff001fee08 = v3164;

    // 0x18128d8fe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3182;

    // 0x18128d90c: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t538;
    *(uint8_t*)0x7fff001fee16 = t539;
    *(uint8_t*)0x7fff001fee15 = t540;
    *(uint8_t*)0x7fff001fee14 = t541;
    *(uint8_t*)0x7fff001fee13 = t542;
    *(uint8_t*)0x7fff001fee12 = t543;
    *(uint8_t*)0x7fff001fee11 = t544;
    *(uint64_t*)0x7fff001fee10 = v3048;

    // 0x18128d935: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t545;
    *(uint8_t*)0x7fff001fedb6 = t546;
    *(uint8_t*)0x7fff001fedb5 = t547;
    *(uint8_t*)0x7fff001fedb4 = t548;
    *(uint8_t*)0x7fff001fedb3 = t549;
    *(uint8_t*)0x7fff001fedb2 = t550;
    *(uint8_t*)0x7fff001fedb1 = t551;
    *(uint64_t*)0x7fff001fedb0 = v3144;

    // 0x18128d949: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t552;
    *(uint8_t*)0x7fff001fedae = t553;
    *(uint8_t*)0x7fff001fedad = t554;
    *(uint8_t*)0x7fff001fedac = t555;
    *(uint8_t*)0x7fff001fedab = t556;
    *(uint8_t*)0x7fff001fedaa = t557;
    *(uint8_t*)0x7fff001feda9 = t558;
    *(uint64_t*)0x7fff001feda8 = v3284;

    // 0x18128d992: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t559;
    *(uint8_t*)0x7fff001fedbe = t560;
    *(uint8_t*)0x7fff001fedbd = t561;
    *(uint8_t*)0x7fff001fedbc = t562;
    *(uint8_t*)0x7fff001fedbb = t563;
    *(uint8_t*)0x7fff001fedba = t564;
    *(uint8_t*)0x7fff001fedb9 = t565;
    *(uint64_t*)0x7fff001fedb8 = v3371;

    // 0x18128d999: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3389;

    // 0x18128da19: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3544;

    // 0x18128dad4: and r11d, esi
    *(bytes<0>*)<sym> = t566;

    // 0x18128dad7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t567;
    *(uint8_t*)0x7fff001fed66 = t568;
    *(uint8_t*)0x7fff001fed65 = t569;
    *(uint8_t*)0x7fff001fed64 = t570;
    *(uint8_t*)0x7fff001fed63 = t571;
    *(uint8_t*)0x7fff001fed62 = t572;
    *(uint8_t*)0x7fff001fed61 = t573;
    *(uint64_t*)0x7fff001fed60 = v3773;

    // 0x18128db56: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t574;
    *(uint8_t*)0x7fff001fede6 = t575;
    *(uint8_t*)0x7fff001fede5 = t576;
    *(uint8_t*)0x7fff001fede4 = t577;
    *(uint8_t*)0x7fff001fede3 = t578;
    *(uint8_t*)0x7fff001fede2 = t579;
    *(uint8_t*)0x7fff001fede1 = t580;
    *(uint64_t*)0x7fff001fede0 = v3860;

    // 0x18128dbc3: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t581;
    *(uint8_t*)0x7fff001fedee = t582;
    *(uint8_t*)0x7fff001feded = t583;
    *(uint8_t*)0x7fff001fedec = t584;
    *(uint8_t*)0x7fff001fedeb = t585;
    *(uint8_t*)0x7fff001fedea = t586;
    *(uint8_t*)0x7fff001fede9 = t587;
    *(uint64_t*)0x7fff001fede8 = v4054;

    // 0x18128dbca: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4072;

    // 0x18128dbda: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4099;

    // 0x18128dbf1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4130;

    // 0x18128dc01: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4114;

    // 0x18128dc83: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t588;
    *(uint8_t*)0x7fff001fed26 = t589;
    *(uint8_t*)0x7fff001fed25 = t590;
    *(uint8_t*)0x7fff001fed24 = t591;
    *(uint8_t*)0x7fff001fed23 = t592;
    *(uint8_t*)0x7fff001fed22 = t593;
    *(uint8_t*)0x7fff001fed21 = t594;
    *(uint64_t*)0x7fff001fed20 = v4259;

    // 0x18128dc92: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t595;
    *(uint8_t*)0x7fff001fed16 = t596;
    *(uint8_t*)0x7fff001fed15 = t597;
    *(uint8_t*)0x7fff001fed14 = t598;
    *(uint8_t*)0x7fff001fed13 = t599;
    *(uint8_t*)0x7fff001fed12 = t600;
    *(uint8_t*)0x7fff001fed11 = t601;
    *(uint64_t*)0x7fff001fed10 = v4274;

    // 0x18128dca1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4289;

    // 0x18128dcab: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x11;
    *(uint8_t*)0x7fff001fed56 = 0x76;
    *(uint8_t*)0x7fff001fed55 = 0x94;
    *(uint8_t*)0x7fff001fed54 = 0xcb;
    *(uint8_t*)0x7fff001fed53 = 0x14;
    *(uint8_t*)0x7fff001fed52 = 0xb1;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v4304;

    // 0x18128dcb6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t602;
    *(uint8_t*)0x7fff001fed7e = t603;
    *(uint8_t*)0x7fff001fed7d = t604;
    *(uint8_t*)0x7fff001fed7c = t605;
    *(uint8_t*)0x7fff001fed7b = t606;
    *(uint8_t*)0x7fff001fed7a = t607;
    *(uint8_t*)0x7fff001fed79 = t608;
    *(uint64_t*)0x7fff001fed78 = v4317;

    // 0x18128dcc1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v4330;

    // 0x18128dcd3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t609;
    *(uint8_t*)0x7fff001fed76 = t610;
    *(uint8_t*)0x7fff001fed75 = t611;
    *(uint8_t*)0x7fff001fed74 = t612;
    *(uint8_t*)0x7fff001fed73 = t613;
    *(uint8_t*)0x7fff001fed72 = t614;
    *(uint8_t*)0x7fff001fed71 = t615;
    *(uint64_t*)0x7fff001fed70 = v4345;

    // 0x18128dce1: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4358;

    // 0x18128dcef: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t616;
    *(uint8_t*)0x7fff001fed5e = t617;
    *(uint8_t*)0x7fff001fed5d = t618;
    *(uint8_t*)0x7fff001fed5c = t619;
    *(uint8_t*)0x7fff001fed5b = t620;
    *(uint8_t*)0x7fff001fed5a = t621;
    *(uint8_t*)0x7fff001fed59 = t622;
    *(uint64_t*)0x7fff001fed58 = v4371;

    // 0x18128dcfd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t623;
    *(uint8_t*)0x7fff001fee26 = t624;
    *(uint8_t*)0x7fff001fee25 = t625;
    *(uint8_t*)0x7fff001fee24 = t626;
    *(uint8_t*)0x7fff001fee23 = t627;
    *(uint8_t*)0x7fff001fee22 = t628;
    *(uint8_t*)0x7fff001fee21 = t629;
    *(uint64_t*)0x7fff001fee20 = v4384;

    // 0x18128dd08: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4397;

    // 0x18128dd16: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t630;
    *(uint8_t*)0x7fff001fee1e = t631;
    *(uint8_t*)0x7fff001fee1d = t632;
    *(uint8_t*)0x7fff001fee1c = t633;
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint64_t*)0x7fff001fee18 = v4410;

    // 0x18128dd21: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4423;

    // 0x18128ddb4: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x18128de41: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x9f;
    *(uint8_t*)0x7fff001fedd6 = 0x2f;
    *(uint8_t*)0x7fff001fedd5 = 0x6d;
    *(uint8_t*)0x7fff001fedd4 = 0x54;
    *(uint8_t*)0x7fff001fedd3 = 0x1b;
    *(uint8_t*)0x7fff001fedd2 = 0x64;
    *(uint8_t*)0x7fff001fedd1 = 0x73;
    *(uint64_t*)0x7fff001fedd0 = v4746;

    // 0x18128de87: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4818;

    // 0x18128df9d: cmp r15, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x18128dfa4: and r8d, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x18128dfbf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5185;

    // 0x18128e010: mov dword ptr [r11 + rbx], r13d
    *(uint8_t*)0x7fff001fecf3 = 0x36;
    *(uint8_t*)0x7fff001fecf2 = 0xd9;
    *(uint8_t*)0x7fff001fecf1 = 0x92;
    *(uint32_t*)0x7fff001fecf0 = 0x36d99278;

    // 0x18128e014: and edx, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x18128e01a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = v5291;

    // 0x18128e029: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t647;
    *(uint8_t*)0x7fff001fedce = t648;
    *(uint8_t*)0x7fff001fedcd = t649;
    *(uint8_t*)0x7fff001fedcc = t650;
    *(uint8_t*)0x7fff001fedcb = t651;
    *(uint8_t*)0x7fff001fedca = t652;
    *(uint8_t*)0x7fff001fedc9 = t653;
    *(uint64_t*)0x7fff001fedc8 = v5322;

    // 0x18128e038: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t654;
    *(uint8_t*)0x7fff001fedbe = t655;
    *(uint8_t*)0x7fff001fedbd = t656;
    *(uint8_t*)0x7fff001fedbc = t657;
    *(uint8_t*)0x7fff001fedbb = t658;
    *(uint8_t*)0x7fff001fedba = t659;
    *(uint8_t*)0x7fff001fedb9 = t660;
    *(uint64_t*)0x7fff001fedb8 = v5342;

    // 0x18128e062: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t661;
    *(uint8_t*)0x7fff001fed3e = t662;
    *(uint8_t*)0x7fff001fed3d = t663;
    *(uint8_t*)0x7fff001fed3c = t664;
    *(uint8_t*)0x7fff001fed3b = t665;
    *(uint8_t*)0x7fff001fed3a = t666;
    *(uint8_t*)0x7fff001fed39 = t667;
    *(uint64_t*)0x7fff001fed38 = v4652;

    // 0x18128e08b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t668;
    *(uint8_t*)0x7fff001fedb6 = t669;
    *(uint8_t*)0x7fff001fedb5 = t670;
    *(uint8_t*)0x7fff001fedb4 = t671;
    *(uint8_t*)0x7fff001fedb3 = t672;
    *(uint8_t*)0x7fff001fedb2 = t673;
    *(uint8_t*)0x7fff001fedb1 = t674;
    *(uint64_t*)0x7fff001fedb0 = v5447;

    // 0x18128e0a7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5487;

    // 0x18128e111: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t675;
    *(uint8_t*)0x7fff001fedc6 = t676;
    *(uint8_t*)0x7fff001fedc5 = t677;
    *(uint8_t*)0x7fff001fedc4 = t678;
    *(uint8_t*)0x7fff001fedc3 = t679;
    *(uint8_t*)0x7fff001fedc2 = t680;
    *(uint8_t*)0x7fff001fedc1 = t681;
    *(uint64_t*)0x7fff001fedc0 = v5607;

    // 0x18128e160: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t682;
    *(uint8_t*)0x7fff001fee2e = t683;
    *(uint8_t*)0x7fff001fee2d = t684;
    *(uint8_t*)0x7fff001fee2c = t685;
    *(uint8_t*)0x7fff001fee2b = t686;
    *(uint8_t*)0x7fff001fee2a = t687;
    *(uint8_t*)0x7fff001fee29 = t688;
    *(uint64_t*)0x7fff001fee28 = v5721;

    // 0x18128e173: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v5749;

    // 0x18128e1df: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t696;
    *(uint8_t*)0x7fff001fed7e = t697;
    *(uint8_t*)0x7fff001fed7d = t698;
    *(uint8_t*)0x7fff001fed7c = t699;
    *(uint8_t*)0x7fff001fed7b = t700;
    *(uint8_t*)0x7fff001fed7a = t701;
    *(uint8_t*)0x7fff001fed79 = t702;
    *(uint64_t*)0x7fff001fed78 = v5855;

    // 0x18128e21e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5910;

    // 0x18128e237: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t703;
    *(uint8_t*)0x7fff001fedee = t704;
    *(uint8_t*)0x7fff001feded = t705;
    *(uint8_t*)0x7fff001fedec = t706;
    *(uint8_t*)0x7fff001fedeb = t644;
    *(uint8_t*)0x7fff001fedea = t645;
    *(uint8_t*)0x7fff001fede9 = t646;
    *(uint64_t*)0x7fff001fede8 = v5950;

    // 0x18128e2fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v6196;

    // 0x18128e367: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t707;
    *(uint8_t*)0x7fff001fed76 = t708;
    *(uint8_t*)0x7fff001fed75 = t709;
    *(uint8_t*)0x7fff001fed74 = t710;
    *(uint8_t*)0x7fff001fed73 = t711;
    *(uint8_t*)0x7fff001fed72 = t712;
    *(uint8_t*)0x7fff001fed71 = t713;
    *(uint64_t*)0x7fff001fed70 = v6364;

    // 0x18128e3d6: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6473;

    // 0x18128e43e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t714;
    *(uint8_t*)0x7fff001fee16 = t715;
    *(uint8_t*)0x7fff001fee15 = t716;
    *(uint8_t*)0x7fff001fee14 = t717;
    *(uint8_t*)0x7fff001fee13 = t718;
    *(uint8_t*)0x7fff001fee12 = t719;
    *(uint8_t*)0x7fff001fee11 = t720;
    *(uint64_t*)0x7fff001fee10 = v6580;

    // 0x18128e4ae: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t721;
    *(uint8_t*)0x7fff001fee26 = t722;
    *(uint8_t*)0x7fff001fee25 = t723;
    *(uint8_t*)0x7fff001fee24 = t724;
    *(uint8_t*)0x7fff001fee23 = t725;
    *(uint8_t*)0x7fff001fee22 = t726;
    *(uint8_t*)0x7fff001fee21 = t727;
    *(uint64_t*)0x7fff001fee20 = v6694;

    // 0x18128e500: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t728;
    *(uint8_t*)0x7fff001fee1e = t729;
    *(uint8_t*)0x7fff001fee1d = t730;
    *(uint8_t*)0x7fff001fee1c = t731;
    *(uint8_t*)0x7fff001fee1b = t732;
    *(uint8_t*)0x7fff001fee1a = t733;
    *(uint8_t*)0x7fff001fee19 = t734;
    *(uint64_t*)0x7fff001fee18 = v6801;

    // 0x18128e550: cmp rsi, 1
    *(bytes<0>*)<sym> = t735;

    // 0x18128e554: adc edx, -1
    *(bytes<0>*)<sym> = t736;

    // 0x18128e557: sub edx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x18128e55c: cmp rdi, rsi
    *(bytes<0>*)<sym> = t738;

    // 0x18128e55f: adc edx, 0
    *(bytes<0>*)<sym> = t739;

    // 0x18128e580: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v6976;

    // 0x18128e681: shr ebx, 0x1a
    *(bytes<0>*)<sym> = t740;

    // 0x18128e684: and ebx, 1
    *(bytes<0>*)<sym> = t741;

    // 0x18128e6af: cmp rax, 1
    *(bytes<0>*)<sym> = t742;

    // 0x18128e6b3: sbb edx, -1
    *(bytes<0>*)<sym> = t743;

    // 0x18128e6b6: cmp rdi, rax
    *(bytes<0>*)<sym> = t744;

    // 0x18128e6bd: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t745;
    *(uint8_t*)0x7fff001fee46 = t746;
    *(uint8_t*)0x7fff001fee45 = t747;
    *(uint8_t*)0x7fff001fee44 = t748;
    *(uint8_t*)0x7fff001fee43 = t749;
    *(uint8_t*)0x7fff001fee42 = t750;
    *(uint8_t*)0x7fff001fee41 = t751;
    *(uint64_t*)0x7fff001fee40 = v7363;

    // 0x18128e6c7: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t752;
    *(uint8_t*)0x7fff001fee7e = t753;
    *(uint8_t*)0x7fff001fee7d = t754;
    *(uint8_t*)0x7fff001fee7c = t755;
    *(uint8_t*)0x7fff001fee7b = t756;
    *(uint8_t*)0x7fff001fee7a = t757;
    *(uint8_t*)0x7fff001fee79 = t758;
    *(uint64_t*)0x7fff001fee78 = v7376;

    // 0x18128e6cb: mov qword ptr [r15 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t759;
    *(uint8_t*)0x7fff001feebe = t760;
    *(uint8_t*)0x7fff001feebd = t761;
    *(uint8_t*)0x7fff001feebc = t762;
    *(uint8_t*)0x7fff001feebb = t763;
    *(uint8_t*)0x7fff001feeba = t764;
    *(uint8_t*)0x7fff001feeb9 = t765;
    *(uint64_t*)0x7fff001feeb8 = v6085;

    // 0x18128e6d6: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t766;
    *(uint8_t*)0x7fff001feec6 = t767;
    *(uint8_t*)0x7fff001feec5 = t768;
    *(uint8_t*)0x7fff001feec4 = t769;
    *(uint8_t*)0x7fff001feec3 = t770;
    *(uint8_t*)0x7fff001feec2 = t771;
    *(uint8_t*)0x7fff001feec1 = t772;
    *(uint64_t*)0x7fff001feec0 = v7400;

    // 0x18128e6e4: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7413;

    // 0x18128e6ef: mov qword ptr [r15 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t773;
    *(uint8_t*)0x7fff001feefe = t774;
    *(uint8_t*)0x7fff001feefd = t775;
    *(uint8_t*)0x7fff001feefc = t776;
    *(uint8_t*)0x7fff001feefb = t777;
    *(uint8_t*)0x7fff001feefa = t778;
    *(uint8_t*)0x7fff001feef9 = t779;
    *(uint64_t*)0x7fff001feef8 = v7426;

    // 0x18128e6fd: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t780;
    *(uint8_t*)0x7fff001fef0e = t781;
    *(uint8_t*)0x7fff001fef0d = t782;
    *(uint8_t*)0x7fff001fef0c = t783;
    *(uint8_t*)0x7fff001fef0b = t784;
    *(uint8_t*)0x7fff001fef0a = t785;
    *(uint8_t*)0x7fff001fef09 = t786;
    *(uint64_t*)0x7fff001fef08 = v7439;

    // 0x18128e708: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t787;
    *(uint8_t*)0x7fff001fef36 = t788;
    *(uint8_t*)0x7fff001fef35 = t789;
    *(uint8_t*)0x7fff001fef34 = t790;
    *(uint8_t*)0x7fff001fef33 = t791;
    *(uint8_t*)0x7fff001fef32 = t792;
    *(uint8_t*)0x7fff001fef31 = t793;
    *(uint64_t*)0x7fff001fef30 = v7452;

    // 0x18128e70f: mov qword ptr [r15 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t794;
    *(uint8_t*)0x7fff001fef3e = t795;
    *(uint8_t*)0x7fff001fef3d = t796;
    *(uint8_t*)0x7fff001fef3c = t797;
    *(uint8_t*)0x7fff001fef3b = t798;
    *(uint8_t*)0x7fff001fef3a = t799;
    *(uint8_t*)0x7fff001fef39 = t800;
    *(uint64_t*)0x7fff001fef38 = v6791;

    // 0x18128e716: sbb edx, 0
    *(bytes<0>*)<sym> = t801;

    // 0x18128e719: neg edx
    *(bytes<0>*)<sym> = t802;

    // 0x18128e71b: shr edx, 0x1a
    *(bytes<0>*)<sym> = t803;

    // 0x18128e71e: and edx, 1
    *(bytes<0>*)<sym> = t804;

    // 0x18128e72f: movzx eax, bl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x18128e7af: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t807;
    *(uint8_t*)0x7fff001fef66 = t808;
    *(uint8_t*)0x7fff001fef65 = t809;
    *(uint8_t*)0x7fff001fef64 = t810;
    *(uint8_t*)0x7fff001fef63 = t811;
    *(uint8_t*)0x7fff001fef62 = t812;
    *(uint8_t*)0x7fff001fef61 = t813;
    *(uint64_t*)0x7fff001fef60 = v7700;

    // 0x18128e881: mov qword ptr [r15 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t814;
    *(uint8_t*)0x7fff001fefb6 = t815;
    *(uint8_t*)0x7fff001fefb5 = t816;
    *(uint8_t*)0x7fff001fefb4 = t817;
    *(uint8_t*)0x7fff001fefb3 = t818;
    *(uint8_t*)0x7fff001fefb2 = t819;
    *(uint8_t*)0x7fff001fefb1 = t820;
    *(uint64_t*)0x7fff001fefb0 = v7900;

    // 0x18128e88f: mov qword ptr [r15 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t821;
    *(uint8_t*)0x7fff001fefbe = t822;
    *(uint8_t*)0x7fff001fefbd = t823;
    *(uint8_t*)0x7fff001fefbc = t824;
    *(uint8_t*)0x7fff001fefbb = t825;
    *(uint8_t*)0x7fff001fefba = t826;
    *(uint8_t*)0x7fff001fefb9 = t827;
    *(uint64_t*)0x7fff001fefb8 = v7919;

    // 0x18128e89d: mov qword ptr [r15 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v7932;

    // 0x18128e915: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t828;
    *(uint8_t*)0x7fff001fefde = t829;
    *(uint8_t*)0x7fff001fefdd = t830;
    *(uint8_t*)0x7fff001fefdc = t831;
    *(uint8_t*)0x7fff001fefdb = t832;
    *(uint8_t*)0x7fff001fefda = t833;
    *(uint8_t*)0x7fff001fefd9 = t834;
    *(uint64_t*)0x7fff001fefd8 = v8075;

    // 0x18128e934: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t835;
    *(uint8_t*)0x7fff001fefe6 = t836;
    *(uint8_t*)0x7fff001fefe5 = t837;
    *(uint8_t*)0x7fff001fefe4 = t838;
    *(uint8_t*)0x7fff001fefe3 = t839;
    *(uint8_t*)0x7fff001fefe2 = t840;
    *(uint8_t*)0x7fff001fefe1 = t841;
    *(uint64_t*)0x7fff001fefe0 = v8106;

    // 0x1803a06f8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1803a06fd;

    // 0x1803a0705: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803a070a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t842;
    *(uint8_t*)0x7fff001feff6 = t843;
    *(uint8_t*)0x7fff001feff5 = t844;
    *(uint8_t*)0x7fff001feff4 = t845;
    *(uint8_t*)0x7fff001feff3 = t846;
    *(uint8_t*)0x7fff001feff2 = t847;
    *(uint8_t*)0x7fff001feff1 = t848;
    *(uint64_t*)0x7fff001feff0 = v8333;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t849;
    *(uint8_t*)0x7fff001fefee = t850;
    *(uint8_t*)0x7fff001fefed = t851;
    *(uint8_t*)0x7fff001fefec = t852;
    *(uint8_t*)0x7fff001fefeb = t853;
    *(uint8_t*)0x7fff001fefea = t854;
    *(uint8_t*)0x7fff001fefe9 = t855;
    *(uint64_t*)0x7fff001fefe8 = v8337;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t856;
    *(uint8_t*)0x7fff001fefe6 = t857;
    *(uint8_t*)0x7fff001fefe5 = t858;
    *(uint8_t*)0x7fff001fefe4 = t859;
    *(uint8_t*)0x7fff001fefe3 = t860;
    *(uint8_t*)0x7fff001fefe2 = t861;
    *(uint8_t*)0x7fff001fefe1 = t862;
    *(uint64_t*)0x7fff001fefe0 = v8347;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t863;
    *(uint8_t*)0x7fff001fefde = t864;
    *(uint8_t*)0x7fff001fefdd = t865;
    *(uint8_t*)0x7fff001fefdc = t866;
    *(uint8_t*)0x7fff001fefdb = t867;
    *(uint8_t*)0x7fff001fefda = t868;
    *(uint8_t*)0x7fff001fefd9 = t869;
    *(uint64_t*)0x7fff001fefd8 = v8353;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t870;
    *(uint8_t*)0x7fff001fefd6 = t871;
    *(uint8_t*)0x7fff001fefd5 = t872;
    *(uint8_t*)0x7fff001fefd4 = t873;
    *(uint8_t*)0x7fff001fefd3 = t874;
    *(uint8_t*)0x7fff001fefd2 = t875;
    *(uint8_t*)0x7fff001fefd1 = t876;
    *(uint64_t*)0x7fff001fefd0 = v8311;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t877;
    *(uint8_t*)0x7fff001fefce = t878;
    *(uint8_t*)0x7fff001fefcd = t879;
    *(uint8_t*)0x7fff001fefcc = t880;
    *(uint8_t*)0x7fff001fefcb = t881;
    *(uint8_t*)0x7fff001fefca = t882;
    *(uint8_t*)0x7fff001fefc9 = t883;
    *(uint64_t*)0x7fff001fefc8 = v8345;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x20fb83b51080f6f6: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t884;
    *(uint8_t*)0xa721057aa3fccbe4 = t884;

    // 0x20fb83b51080f6f8: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t885;
    *(uint8_t*)0xa721057aa3fccbe4 = t885;

    // 0x20fb83b51080f6fa: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t886;
    *(uint8_t*)0xa721057aa3fccbe4 = t886;

    // 0x20fb83b51080f6fc: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t887;
    *(uint8_t*)0xa721057aa3fccbe4 = t887;

    // 0x20fb83b51080f6fe: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t888;
    *(uint8_t*)0xa721057aa3fccbe4 = t888;

    // 0x20fb83b51080f700: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t889;
    *(uint8_t*)0xa721057aa3fccbe4 = t889;

    // 0x20fb83b51080f702: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t890;
    *(uint8_t*)0xa721057aa3fccbe4 = t890;

    // 0x20fb83b51080f704: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t891;
    *(uint8_t*)0xa721057aa3fccbe4 = t891;

    // 0x20fb83b51080f706: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t892;
    *(uint8_t*)0xa721057aa3fccbe4 = t892;

    // 0x20fb83b51080f708: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t893;
    *(uint8_t*)0xa721057aa3fccbe4 = t893;

    // 0x20fb83b51080f70a: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t894;
    *(uint8_t*)0xa721057aa3fccbe4 = t894;

    // 0x20fb83b51080f70c: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t895;
    *(uint8_t*)0xa721057aa3fccbe4 = t895;

    // 0x20fb83b51080f70e: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t896;
    *(uint8_t*)0xa721057aa3fccbe4 = t896;

    // 0x20fb83b51080f710: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t897;
    *(uint8_t*)0xa721057aa3fccbe4 = t897;

    // 0x20fb83b51080f712: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t898;
    *(uint8_t*)0xa721057aa3fccbe4 = t898;

    // 0x20fb83b51080f714: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t899;
    *(uint8_t*)0xa721057aa3fccbe4 = t899;

    // 0x20fb83b51080f716: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t900;
    *(uint8_t*)0xa721057aa3fccbe4 = t900;

    // 0x20fb83b51080f718: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t901;
    *(uint8_t*)0xa721057aa3fccbe4 = t901;

    // 0x20fb83b51080f71a: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t902;
    *(uint8_t*)0xa721057aa3fccbe4 = t902;

    // 0x20fb83b51080f71c: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t903;
    *(uint8_t*)0xa721057aa3fccbe4 = t903;

    // 0x20fb83b51080f71e: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t904;
    *(uint8_t*)0xa721057aa3fccbe4 = t904;

    // 0x20fb83b51080f720: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t905;
    *(uint8_t*)0xa721057aa3fccbe4 = t905;

    // 0x20fb83b51080f722: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t906;
    *(uint8_t*)0xa721057aa3fccbe4 = t906;

    // 0x20fb83b51080f724: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t907;
    *(uint8_t*)0xa721057aa3fccbe4 = t907;

    // 0x20fb83b51080f726: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t908;
    *(uint8_t*)0xa721057aa3fccbe4 = t908;

    // 0x20fb83b51080f728: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t909;
    *(uint8_t*)0xa721057aa3fccbe4 = t909;

    // 0x20fb83b51080f72a: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t910;
    *(uint8_t*)0xa721057aa3fccbe4 = t910;

    // 0x20fb83b51080f72c: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t911;
    *(uint8_t*)0xa721057aa3fccbe4 = t911;

    // 0x20fb83b51080f72e: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t912;
    *(uint8_t*)0xa721057aa3fccbe4 = t912;

    // 0x20fb83b51080f730: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t913;
    *(uint8_t*)0xa721057aa3fccbe4 = t913;

    // 0x20fb83b51080f732: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t914;
    *(uint8_t*)0xa721057aa3fccbe4 = t914;

    // 0x20fb83b51080f734: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t915;
    *(uint8_t*)0xa721057aa3fccbe4 = t915;

    // 0x20fb83b51080f736: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t916;
    *(uint8_t*)0xa721057aa3fccbe4 = t916;

    // 0x20fb83b51080f738: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t917;
    *(uint8_t*)0xa721057aa3fccbe4 = t917;

    // 0x20fb83b51080f73a: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t918;
    *(uint8_t*)0xa721057aa3fccbe4 = t918;

    // 0x20fb83b51080f73c: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t919;
    *(uint8_t*)0xa721057aa3fccbe4 = t919;

    // 0x20fb83b51080f73e: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t920;
    *(uint8_t*)0xa721057aa3fccbe4 = t920;

    // 0x20fb83b51080f740: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t921;
    *(uint8_t*)0xa721057aa3fccbe4 = t921;

    // 0x20fb83b51080f742: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t922;
    *(uint8_t*)0xa721057aa3fccbe4 = t922;

    // 0x20fb83b51080f744: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t923;
    *(uint8_t*)0xa721057aa3fccbe4 = t923;

    // 0x20fb83b51080f746: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t924;
    *(uint8_t*)0xa721057aa3fccbe4 = t924;

    // 0x20fb83b51080f748: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t925;
    *(uint8_t*)0xa721057aa3fccbe4 = t925;

    // 0x20fb83b51080f74a: add byte ptr [rax], al
    *(uint8_t*)0xa721057aa3fccbe4 = t926;
    *(uint8_t*)0xa721057aa3fccbe4 = t926;
```
