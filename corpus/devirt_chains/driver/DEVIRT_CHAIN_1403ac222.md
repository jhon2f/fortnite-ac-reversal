# Devirtualized pseudocode — chain driver_1403ac222

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac222` |
| seed | `0x5f3b53650c3f6ce5` |
| insns_emulated | `3802` |
| expected_insns | `1348` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1267 |
| raw mem_writes | 6189 |
| stmts after lifting | 2756 |
| constant-only writes before fold | 1088 |
| constant-only writes after fold  | 1088 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 590 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12b2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2869)
    t2 = (v2874 ^ v2872)
    t3 = (v2878 * v2872)
    t4 = (v2889 >> 0x3c)
    t5 = (v2898 >> 0x20)
    t6 = (v2900 >> (zext<64>(extract<7:0>(v2891)) & 0x3f))
    t7 = (v2907 ^ v2885)
    t8 = (v2925 ^ v2923)
    t9 = (v2927 * v2923)
   t10 = (v2938 >> 0x3c)
   t11 = (v2947 >> 0x20)
   t12 = (v2949 >> (zext<64>(extract<7:0>(v2940)) & 0x3f))
   t13 = (v2921 * v2872)
   t14 = (v2956 ^ v2934)
   t15 = (v2967 * v2923)
   t16 = (v2974 ^ v2963)
   t17 = (v2985 ^ v2978)
   t18 = concat(0x0, ((v2999 == 0) ? 0x1 : 0x0))
   t19 = (v3027 ^ v3014)
   t20 = (v3029 * v3014)
   t21 = (v3040 >> 0x3c)
   t22 = (v3049 >> 0x20)
   t23 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t24 = (v3058 ^ v3036)
   t25 = (v3065 * v3014)
   t26 = (v3072 ^ v2963)
   t27 = (v3094 ^ v3076)
   t28 = concat(0x0, ((v3108 == 0) ? 0x1 : 0x0))
   t29 = (v3103 | v2994)
   t30 = concat(0x0, ((v3135 == 1) ? 0x1 : 0x0))
   t31 = (v3141 ^ v3139)
   t32 = (v3143 * v3139)
   t33 = (v3154 >> 0x3c)
   t34 = (v3163 >> 0x20)
   t35 = (v3165 >> (zext<64>(extract<7:0>(v3156)) & 0x3f))
   t36 = (v3172 ^ v3150)
   t37 = (v3179 * v3139)
   t38 = (v3186 ^ v2963)
   t39 = concat(0x0, ((v3212 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3212 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3231)
   t42 = (v2860 * v3232)
   t43 = (v3283 - v3250)
   t44 = (v3250 + v2829)
   t45 = zext<?>(v3507)
   t46 = zext<?>(v3510)
   t47 = (v3518 >> 0x1a)
   t48 = zext<?>(v3527)
   t49 = zext<?>(v3535)
   t50 = zext<?>(v3543)
   t51 = (v3472 ^ v3396)
   t52 = (v3569 * v3551)
   t53 = (v3394 - v3605)
   t54 = (v3607 * v3615)
   t55 = (v3643 - v3617)
   t56 = (v3617 + v3605)
   t57 = (v3499 * v3615)
   t58 = (v3285 - v3706)
   t59 = (v3706 + v3605)
   t60 = zext<?>(v3741)
   t61 = zext<?>(v3744)
   t62 = zext<?>(v3752)
   t63 = zext<?>(v3760)
   t64 = zext<?>(v3763)
   t65 = zext<?>(v3771)
   t66 = zext<?>(v3779)
   t67 = zext<?>(v3800)
   t68 = zext<?>(v3816)
   t69 = zext<?>(v3827)
   t70 = zext<?>(v3835)
   t71 = zext<?>(v3845)
   t72 = zext<?>(v3848)
   t73 = zext<?>(v3858)
   t74 = (v3859 << 0x1b)
   t75 = (v3878 | v3869)
   t76 = zext<?>(v3892)
   t77 = zext<?>(v3902)
   t78 = zext<?>(v3910)
   t79 = zext<?>(v3927)
   t80 = concat(0x0, zext<?>(v3946))
   t81 = concat(extract<63:16>(v3928), (extract<15:0>(v3927) + zext<?>(v3962)))
   t82 = zext<?>(v4000)
   t83 = (v4001 << 0x36)
   t84 = (v3885 & v4016)
   t85 = (v4018 | v4009)
   t86 = (v4054 - v4056)
   t87 = (v4058 * v4066)
   t88 = (v4074 - v4068)
   t89 = (v4068 + v4056)
   t90 = (v4130 * v4066)
   t91 = (v4161 - v4157)
   t92 = (v4157 + v4056)
   t93 = (v4149 ^ v4183)
   t94 = (v4222 * v4066)
   t95 = (v4253 - v4249)
   t96 = (v4249 + v4056)
   t97 = (v4241 ^ v4183)
   t98 = (v4312 * v4066)
   t99 = (v4343 - v4339)
  t100 = (v4339 + v4056)
  t101 = (v4331 ^ v4183)
  t102 = (v4402 * v4066)
  t103 = (v4433 - v4429)
  t104 = (v4429 + v4056)
  t105 = (v4421 ^ v4183)
  t106 = (v4492 * v4066)
  t107 = (v4525 - v4521)
  t108 = (v4521 + v4056)
  t109 = (v4511 ^ v4183)
  t110 = (v4586 * v4519)
  t111 = (v4600 - v4594)
  t112 = (v4594 + v4535)
  t113 = (v4616 + v4612)
  t114 = (v4670 - v4594)
  t115 = (v4678 - v4612)
  t116 = (v4694 + v4686)
  t117 = (v4715 ^ v4183)
  t118 = (v4732 - v4723)
  t119 = (v4747 + v4739)
  t120 = (v4803 * v4598)
  t121 = (v4815 - v4811)
  t122 = (v4834 - v4811)
  t123 = (v4811 + v4618)
  t124 = (v4852 + v4854)
  t125 = (v4842 - v4854)
  t126 = (v4874 + v4866)
  t127 = (v4895 ^ v4183)
  t128 = (v4912 - v4903)
  t129 = (v4927 + v4919)
  t130 = (v5063 ^ v5061)
  t131 = (v5065 * v5061)
  t132 = (v5076 >> 0x3c)
  t133 = (v5085 >> 0x20)
  t134 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
  t135 = (v5103 ^ v5101)
  t136 = (v5105 * v5101)
  t137 = (v5116 >> 0x3c)
  t138 = (v5125 >> 0x20)
  t139 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
  t140 = (v5094 ^ v5072)
  t141 = (v5141 * v5061)
  t142 = (v5134 ^ v5112)
  t143 = (v5152 * v5101)
  t144 = (v5148 ^ v5159)
  t145 = (v5170 ^ v5163)
  t146 = (v5181 ^ v5179)
  t147 = (v5183 * v5179)
  t148 = (v5194 >> 0x3c)
  t149 = (v5203 >> 0x20)
  t150 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
  t151 = (v5212 ^ v5190)
  t152 = (v5219 * v5179)
  t153 = (v5226 ^ v5159)
  t154 = (v5237 ^ v5230)
  t155 = (v5248 ^ v5246)
  t156 = (v5250 * v5246)
  t157 = (v5261 >> 0x3c)
  t158 = (v5270 >> 0x20)
  t159 = (v5272 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
  t160 = (v5239 | v5172)
  t161 = (v5279 ^ v5257)
  t162 = (v5293 * v5246)
  t163 = (v5300 ^ v5159)
  t164 = (v5311 ^ v5304)
  t165 = (v5313 | v5286)
  t166 = concat(extract<63:8>(v5263), ((v5325 == 0) ? 0x1 : 0x0))
  t167 = (v5329 >> 0x32)
  t168 = (v5338 >> 0x19)
  t169 = zext<?>(v5347)
  t170 = zext<?>(v5363)
  t171 = concat(0x0, ((v5380 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5388)
  t173 = concat(0x0, ((v5409 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v5413)
  t175 = zext<?>(v5421)
  t176 = zext<?>(v5430)
  t177 = zext<?>(v5438)
  t178 = (v5446 >> 0x3f)
  t179 = concat(0x65ec9b, (0xf5 ^ extract<7:0>(v5448)))
  t180 = zext<?>(v5464)
  t181 = concat(extract<63:8>(v5465), (extract<7:0>(v5448) ^ extract<7:0>(v5438)))
  t182 = concat(extract<63:8>(v5465), ((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))))
  t183 = concat(extract<63:8>(v5465), (((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)))
  t184 = concat(extract<63:8>(v5465), ((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1))
  t185 = concat(extract<63:8>(v5465), (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v5448), (extract<7:0>(v5448) ^ (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0))))
  t187 = concat(extract<63:8>(v5448), ((extract<7:0>(v5448) ^ (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0))) & (0xf5 ^ extract<7:0>(v5448))))
  t188 = concat(extract<63:8>(v5448), (((extract<7:0>(v5448) ^ (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0))) & (0xf5 ^ extract<7:0>(v5448))) ^ (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0))))
  t189 = zext<?>(v5554)
  t190 = (v5047 * v5555)
  t191 = (v5510 + v5557)
  t192 = (v5631 * v3232)
  t193 = (v5666 + v5670)
  t194 = (v5488 - v5672)
  t195 = (v5674 + v5641)
  t196 = (v5690 - v5672)
  t197 = (v5682 - v5713)
  t198 = (v5725 + v5717)
  t199 = (v5658 * v5561)
  t200 = (v5727 + v5735)
  t201 = (v5713 + v5672)
  t202 = (v5761 - v5666)
  t203 = zext<?>(v5790)
  t204 = (v5812 >> 0x1a)
  t205 = zext<?>(v5843)
  t206 = zext<?>(v5851)
  t207 = (v5877 >> 0x1b)
  t208 = zext<?>(v5886)
  t209 = concat(0x0, (((~(v5904) & ~(v5908)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v5929)
  t211 = zext<?>(v5940)
  t212 = zext<?>(v5964)
  t213 = (v5956 << 0x1b)
  t214 = (v5852 | v5972)
  t215 = (v5986 >> 0x35)
  t216 = (v5773 >> 0x36)
  t217 = concat(0x0, (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6053)
  t219 = concat(0x0, ((v6074 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6078)
  t221 = zext<?>(v6086)
  t222 = zext<?>(v6165)
  t223 = zext<?>(v6174)
  t224 = (v5979 & v6191)
  t225 = (v6183 << 0x36)
  t226 = (v6193 | v6200)
  t227 = (v6296 * v6304)
  t228 = (v6319 - v6306)
  t229 = (v6335 + v6327)
  t230 = (v6250 * v6304)
  t231 = (v6410 - v6406)
  t232 = (v6406 + v6420)
  t233 = (v6420 + v6306)
  t234 = (v6398 - v6306)
  t235 = (v6430 + v6448)
  t236 = (v6438 - v6448)
  t237 = (v6479 + v6471)
  t238 = (v6390 * v5555)
  t239 = (v6481 + v6489)
  t240 = -(v6514)
  t241 = (v6537 - v6514)
  t242 = (v6545 - v6524)
  t243 = (v6561 + v6553)
  t244 = (v6524 + v6514)
  t245 = (v6583 ^ v6579)
  t246 = (v6585 * v6579)
  t247 = (v6596 >> 0x3c)
  t248 = (v6605 >> 0x20)
  t249 = (v6607 >> (zext<64>(extract<7:0>(v6598)) & 0x3f))
  t250 = (v6614 ^ v6592)
  t251 = (v6646 * v6579)
  t252 = (v6659 ^ v6657)
  t253 = (v6661 * v6657)
  t254 = (v6672 >> 0x3c)
  t255 = (v6681 >> 0x20)
  t256 = (v6683 >> (zext<64>(extract<7:0>(v6674)) & 0x3f))
  t257 = (v6699 ^ v6697)
  t258 = (v6701 * v6697)
  t259 = (v6712 >> 0x3c)
  t260 = (v6721 >> 0x20)
  t261 = (v6723 >> (zext<64>(extract<7:0>(v6714)) & 0x3f))
  t262 = (v6690 ^ v6668)
  t263 = (v6737 * v6657)
  t264 = (v6730 ^ v6708)
  t265 = (v6748 * v6697)
  t266 = (v6755 ^ v6653)
  t267 = (v6766 ^ v6759)
  t268 = (v6777 ^ v6775)
  t269 = (v6779 * v6775)
  t270 = (v6790 >> 0x3c)
  t271 = (v6799 >> 0x20)
  t272 = (v6801 >> (zext<64>(extract<7:0>(v6792)) & 0x3f))
  t273 = (v6808 ^ v6786)
  t274 = (v6815 * v6775)
  t275 = (v6822 ^ v6653)
  t276 = (v6833 ^ v6826)
  t277 = (v6269 ^ v3396)
  t278 = (v6744 ^ v6653)
  t279 = (v6892 + v6874)
  t280 = (v6835 | v6768)
  t281 = concat(0x0, ((v6914 == 1) ? 0x1 : 0x0))
  t282 = (v6920 ^ v6918)
  t283 = (v6922 * v6918)
  t284 = (v6933 >> 0x3c)
  t285 = (v6942 >> 0x20)
  t286 = (v6944 >> (zext<64>(extract<7:0>(v6935)) & 0x3f))
  t287 = (v6951 ^ v6929)
  t288 = (v6969 * v6918)
  t289 = (v6976 ^ v6653)
  t290 = concat(0x0, ((v6995 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7001)
  t292 = (v7024 ^ v7022)
  t293 = (v7026 * v7022)
  t294 = (v7037 >> 0x3c)
  t295 = (v7046 >> 0x20)
  t296 = (v7048 >> (zext<64>(extract<7:0>(v7039)) & 0x3f))
  t297 = (v7055 ^ v7033)
  t298 = (v7062 * v7022)
  t299 = (v7069 ^ v2963)
  t300 = (v6894 * v7009)
  t301 = (v7095 - v7091)
  t302 = (v7105 + v7097)
  t303 = (v7107 * v3232)
  t304 = (v7157 + v7091)
  t305 = (v7414 - v7161)
  t306 = (v7513 - v7161)
  t307 = (v7520 - v7424)
  t308 = (v7547 + v7539)
  t309 = (v7561 ^ v7557)
  t310 = (v7563 * v7557)
  t311 = (v7574 >> 0x3c)
  t312 = (v7583 >> 0x20)
  t313 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t314 = (v7601 ^ v7599)
  t315 = (v7603 * v7599)
  t316 = (v7614 >> 0x3c)
  t317 = (v7623 >> 0x20)
  t318 = (v7625 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t319 = (v7592 ^ v7570)
  t320 = (v7639 * v7557)
  t321 = (v7632 ^ v7610)
  t322 = (v7650 * v7599)
  t323 = (v7657 ^ v7646)
  t324 = (v7668 ^ v7661)
  t325 = (v7692 ^ v7690)
  t326 = (v7694 * v7690)
  t327 = (v7705 >> 0x3c)
  t328 = (v7714 >> 0x20)
  t329 = (v7716 >> (zext<64>(extract<7:0>(v7707)) & 0x3f))
  t330 = (v7723 ^ v7701)
  t331 = (v7730 * v7690)
  t332 = (v7737 ^ v7646)
  t333 = (v7748 ^ v7741)
  t334 = (v7785 + v7161)
  t335 = (v7800 - v7798)
  t336 = (v7827 | v7757)
  t337 = concat(extract<63:8>(v7741), ((v7834 == 1) ? 0x1 : 0x0))
  t338 = (v7840 ^ v7838)
  t339 = (v7842 * v7838)
  t340 = (v7853 >> 0x3c)
  t341 = (v7862 >> 0x20)
  t342 = (v7864 >> (zext<64>(extract<7:0>(v7855)) & 0x3f))
  t343 = (v7871 ^ v7849)
  t344 = (v7895 * v7838)
  t345 = concat(extract<63:8>(v7741), 0x0)
  t346 = (v7902 ^ v7646)
  t347 = (v7922 ^ v7915)
  t348 = concat(0x0, ((v7936 == 1) ? 0x1 : 0x0))
  t349 = (v7953 ^ v7951)
  t350 = (v7955 * v7951)
  t351 = (v7966 >> 0x3c)
  t352 = (v7975 >> 0x20)
  t353 = (v7977 >> (zext<64>(extract<7:0>(v7968)) & 0x3f))
  t354 = (v7984 ^ v7962)
  t355 = (v7991 * v7951)
  t356 = (v7998 ^ v7646)
  t357 = (v8002 - v8009)
  t358 = (v8011 - v7424)
  t359 = (v8043 + v8035)
  t360 = concat(extract<63:8>(v8053), 0x0)
  t361 = (v8084 - v8076)
  t362 = (v8094 + v3301)
  t363 = (v8096 + v7785)
  t364 = (v8120 + v8136)
  t365 = (v8167 * v8169)
  t366 = (v8175 | v7002)
  t367 = (v8177 * v8169)
  t368 = (v8201 * v8199)
  t369 = (v8203 + v8171)
  t370 = (v8195 * v8165)
  t371 = (v8219 * v8169)
  t372 = (v8169 * v8199)
  t373 = (v8221 + v8215)
  t374 = (v8229 + v7559)
  t375 = (v8215 - v8241)
  t376 = (v8245 + v8225)
  t377 = (v8280 >> 0x2a)
  t378 = (v8229 - v8241)
  t379 = (v8289 + v8282)
  t380 = (v8241 + v8207)
  t381 = (v7931 | v7750)
  t382 = (v8421 - v8423)
  t383 = (v8414 | v7670)
  t384 = concat(0x0, ((v8453 == 0) ? 0x1 : 0x0))
  t385 = concat(0x0, (((v8453 == 0) ? 0x1 : 0x0) | 0x1))
  t386 = concat(0x0, ((((v8453 == 0) ? 0x1 : 0x0) | 0x1) & 0xb))
  t387 = zext<?>(v8494)
  t388 = (v8508 * v8495)
  t389 = (v8510 + v8423)
  t390 = (v8533 * v8535)
  t391 = (v8541 * v8535)
  t392 = (v8543 + v3340)
  t393 = (v8573 | v3214)
  t394 = (v8575 | v3110)
  t395 = (v8589 | v8566)
  t396 = (v8547 * v8603)
  t397 = (v8610 + v8537)
  t398 = (v8633 ^ v3396)
  t399 = (v8648 * v8641)
  t400 = (v8654 * v8641)
  t401 = (v8656 + v3353)
  t402 = (v8660 * v8603)
  t403 = (v8668 + v8650)
  t404 = zext<?>(v8682)
  t405 = zext<?>(v8687)
  t406 = (v8695 >> 0x19)
  t407 = zext<?>(v8706)
  t408 = zext<?>(v8709)
  t409 = zext<?>(v8717)
  t410 = zext<?>(v8720)
  t411 = concat(0x0, ((v8741 == 0) ? 0x1 : 0x0))
  t412 = concat(0x0, (((~(v8754) & ~(v8758)) == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v8762)
  t414 = zext<?>(v8771)
  t415 = zext<?>(v8776)
  t416 = zext<?>(v8784)
  t417 = zext<?>(v8793)
  t418 = zext<?>(v8802)
  t419 = (v8794 << 0x19)
  t420 = zext<?>(v8817)
  t421 = (v8818 | v8810)
  t422 = concat(0x0, ((v8841 == 1) ? 0x1 : 0x0))
  t423 = concat(0x0, ((v8861 == 1) ? 0x1 : 0x0))
  t424 = zext<?>(v8865)
  t425 = zext<?>(v8873)
  t426 = zext<?>(v8881)
  t427 = zext<?>(v8890)
  t428 = concat(0x0, ((v8911 == 1) ? 0x1 : 0x0))
  t429 = zext<?>(v8915)
  t430 = concat(0x0, (((~(v8932) & ~(v8936)) == 1) ? 0x1 : 0x0))
  t431 = zext<?>(v9001)
  t432 = zext<?>(v9009)
  t433 = (v9018 & v8825)
  t434 = (v9010 << 0x32)
  t435 = (v9020 | v9027)
  t436 = (v9041 - v9034)
  t437 = (v9043 * v9051)
  t438 = (v9053 + v9034)
  t439 = (v9076 * v3551)
  t440 = (v9082 | v8557)
  t441 = (v9084 | v3214)
  t442 = (v9098 | v3110)
  t443 = (v9116 + v3571)
  t444 = (v9142 ^ v9150)
  t445 = (v9159 * v9152)
  t446 = (v9161 + v9165)
  t447 = (v9167 * v9105)
  t448 = (v9105 * v9173)
  t449 = (v9123 - v9175)
  t450 = (v9187 + v9179)
  t451 = (v9078 + v9175)
  t452 = (v9173 - v9175)
  t453 = (v9260 - v3678)
  t454 = (v9270 + v9262)
  t455 = (v8566 | v8177)
  t456 = (v9296 * v9272)
  t457 = (v9303 + v3698)
  t458 = (v9326 * v9152)
  t459 = (v9332 * v9165)
  t460 = (v9334 + v9161)
  t461 = (v9328 + v9169)
  t462 = (v9338 - v9169)
  t463 = (v9394 - v9396)
  t464 = (v9398 * v9051)
  t465 = (v9406 + v9396)
  t466 = (v9433 * v9051)
  t467 = (v9464 + v6874)
  t468 = (v9466 * v9474)
  t469 = (v9480 - v9476)
  t470 = (v9490 + v9482)
  t471 = (v9492 * v9500)
  t472 = (v9502 + v9476)
  t473 = (v9514 - v9506)
  t474 = (v9506 + v3301)
  t475 = (v9532 + v9524)
  t476 = (v9565 * v9474)
  t477 = (v9571 * v9474)
  t478 = (v9577 + v9573)
  t479 = (v9579 * v9500)
  t480 = (v9573 - v9587)
  t481 = (v9599 + v9591)
  t482 = (v9591 - v9609)
  t483 = (v9621 + v9613)
  t484 = (v9643 + v9635)
  t485 = (v9665 + v9657)
  t486 = (v9679 + v9687)
  t487 = (v9689 + 0x1c321)
  t488 = (v9567 + v3368)
  t489 = (v9709 + v9587)
  t490 = (v9717 + v9609)
  t491 = (v9765 + v9757)
  t492 = (v9767 + v8146)
  t493 = extract<63:56>(v2048)
  t494 = extract<55:48>(v2048)
  t495 = extract<47:40>(v2048)
  t496 = extract<39:32>(v2048)
  t497 = extract<31:24>(v2048)
  t498 = extract<23:16>(v2048)
  t499 = extract<15:8>(v2048)
  t500 = extract<63:56>(v2050)
  t501 = extract<55:48>(v2050)
  t502 = extract<47:40>(v2050)
  t503 = extract<39:32>(v2050)
  t504 = extract<31:24>(v2050)
  t505 = extract<23:16>(v2050)
  t506 = extract<15:8>(v2050)
  t507 = extract<63:56>(v2054)
  t508 = extract<55:48>(v2054)
  t509 = extract<47:40>(v2054)
  t510 = extract<39:32>(v2054)
  t511 = extract<31:24>(v2054)
  t512 = extract<23:16>(v2054)
  t513 = extract<15:8>(v2054)
  t514 = extract<63:56>(v2058)
  t515 = extract<55:48>(v2058)
  t516 = extract<47:40>(v2058)
  t517 = extract<39:32>(v2058)
  t518 = extract<31:24>(v2058)
  t519 = extract<23:16>(v2058)
  t520 = extract<15:8>(v2058)
  t521 = extract<63:56>(v2056)
  t522 = extract<55:48>(v2056)
  t523 = extract<47:40>(v2056)
  t524 = extract<39:32>(v2056)
  t525 = extract<31:24>(v2056)
  t526 = extract<23:16>(v2056)
  t527 = extract<15:8>(v2056)
  t528 = extract<63:56>(v2051)
  t529 = extract<55:48>(v2051)
  t530 = extract<47:40>(v2051)
  t531 = extract<39:32>(v2051)
  t532 = extract<31:24>(v2051)
  t533 = extract<23:16>(v2051)
  t534 = extract<15:8>(v2051)
  t535 = extract<63:56>(v2053)
  t536 = extract<55:48>(v2053)
  t537 = extract<47:40>(v2053)
  t538 = extract<39:32>(v2053)
  t539 = extract<31:24>(v2053)
  t540 = extract<23:16>(v2053)
  t541 = extract<15:8>(v2053)
  t542 = extract<63:56>(v2055)
  t543 = extract<55:48>(v2055)
  t544 = extract<47:40>(v2055)
  t545 = extract<39:32>(v2055)
  t546 = extract<31:24>(v2055)
  t547 = extract<23:16>(v2055)
  t548 = extract<15:8>(v2055)
  t549 = extract<63:56>(v2057)
  t550 = extract<55:48>(v2057)
  t551 = extract<47:40>(v2057)
  t552 = extract<39:32>(v2057)
  t553 = extract<31:24>(v2057)
  t554 = extract<23:16>(v2057)
  t555 = extract<15:8>(v2057)
  t556 = extract<63:56>(v2403)
  t557 = extract<55:48>(v2403)
  t558 = extract<47:40>(v2403)
  t559 = extract<39:32>(v2403)
  t560 = extract<31:24>(v2403)
  t561 = extract<23:16>(v2403)
  t562 = extract<15:8>(v2403)
  t563 = extract<63:56>(v2059)
  t564 = extract<55:48>(v2059)
  t565 = extract<47:40>(v2059)
  t566 = extract<39:32>(v2059)
  t567 = extract<31:24>(v2059)
  t568 = extract<23:16>(v2059)
  t569 = extract<15:8>(v2059)
  t570 = extract<63:56>(v2049)
  t571 = extract<55:48>(v2049)
  t572 = extract<47:40>(v2049)
  t573 = extract<39:32>(v2049)
  t574 = extract<31:24>(v2049)
  t575 = extract<23:16>(v2049)
  t576 = extract<15:8>(v2049)
  t577 = extract<63:56>(v2805)
  t578 = extract<55:48>(v2805)
  t579 = extract<47:40>(v2805)
  t580 = extract<39:32>(v2805)
  t581 = extract<31:24>(v2805)
  t582 = extract<23:16>(v2805)
  t583 = extract<15:8>(v2805)
  t584 = extract<7:0>(v2805)
  t585 = zext<?>(v2868)
  t586 = extract<63:56>(v2876)
  t587 = extract<55:48>(v2876)
  t588 = extract<47:40>(v2876)
  t589 = extract<39:32>(v2876)
  t590 = extract<31:24>(v2869)
  t591 = extract<23:16>(v2869)
  t592 = extract<15:8>(v2869)
  t593 = extract<63:56>(v2963)
  t594 = extract<55:48>(v2963)
  t595 = extract<47:40>(v2963)
  t596 = extract<39:32>(v2963)
  t597 = extract<31:24>(v2963)
  t598 = extract<23:16>(v2963)
  t599 = extract<15:8>(v2963)
  t600 = (v3190 - v3197)
  t601 = (extract<31:0>(v3229) & extract<31:0>(v3137))
  t602 = extract<63:56>(v3232)
  t603 = extract<55:48>(v3232)
  t604 = extract<47:40>(v3232)
  t605 = extract<39:32>(v3232)
  t606 = extract<31:24>(v3231)
  t607 = extract<23:16>(v3231)
  t608 = extract<15:8>(v3231)
  t609 = extract<63:56>(v3314)
  t610 = extract<55:48>(v3314)
  t611 = extract<47:40>(v3314)
  t612 = extract<39:32>(v3314)
  t613 = extract<31:24>(v3314)
  t614 = extract<23:16>(v3314)
  t615 = extract<15:8>(v3314)
  t616 = extract<63:56>(v3327)
  t617 = extract<55:48>(v3327)
  t618 = extract<47:40>(v3327)
  t619 = extract<39:32>(v3327)
  t620 = extract<31:24>(v3327)
  t621 = extract<23:16>(v3327)
  t622 = extract<15:8>(v3327)
  t623 = extract<63:56>(v3353)
  t624 = extract<55:48>(v3353)
  t625 = extract<47:40>(v3353)
  t626 = extract<39:32>(v3353)
  t627 = extract<31:24>(v3353)
  t628 = extract<23:16>(v3353)
  t629 = extract<15:8>(v3353)
  t630 = extract<63:56>(v3381)
  t631 = extract<55:48>(v3381)
  t632 = extract<47:40>(v3381)
  t633 = extract<39:32>(v3381)
  t634 = extract<31:24>(v3381)
  t635 = extract<23:16>(v3381)
  t636 = extract<15:8>(v3381)
  t637 = extract<63:56>(v3396)
  t638 = extract<55:48>(v3396)
  t639 = extract<47:40>(v3396)
  t640 = extract<39:32>(v3396)
  t641 = extract<31:24>(v3396)
  t642 = extract<23:16>(v3396)
  t643 = extract<15:8>(v3396)
  t644 = extract<63:56>(v3409)
  t645 = extract<55:48>(v3409)
  t646 = extract<47:40>(v3409)
  t647 = extract<39:32>(v3409)
  t648 = extract<31:24>(v3409)
  t649 = extract<23:16>(v3409)
  t650 = extract<15:8>(v3409)
  t651 = extract<63:56>(v3422)
  t652 = extract<55:48>(v3422)
  t653 = extract<47:40>(v3422)
  t654 = extract<39:32>(v3422)
  t655 = extract<31:24>(v3422)
  t656 = extract<23:16>(v3422)
  t657 = extract<15:8>(v3422)
  t658 = extract<63:56>(v3435)
  t659 = extract<55:48>(v3435)
  t660 = extract<47:40>(v3435)
  t661 = extract<39:32>(v3435)
  t662 = extract<31:24>(v3435)
  t663 = extract<23:16>(v3435)
  t664 = extract<15:8>(v3435)
  t665 = extract<63:56>(v3394)
  t666 = extract<55:48>(v3394)
  t667 = extract<47:40>(v3394)
  t668 = extract<39:32>(v3394)
  t669 = extract<31:24>(v3394)
  t670 = extract<23:16>(v3394)
  t671 = extract<15:8>(v3394)
  t672 = extract<31:0>(v3366)
  t673 = (v3507 & 0x3ff8000)
  t674 = (extract<31:0>(v3520) << 0xb)
  t675 = (v3510 >> 0xf)
  t676 = (v3535 | v3527)
  t677 = extract<63:56>(v3551)
  t678 = extract<55:48>(v3551)
  t679 = extract<47:40>(v3551)
  t680 = extract<39:32>(v3551)
  t681 = extract<31:24>(v3551)
  t682 = extract<23:16>(v3551)
  t683 = extract<15:8>(v3551)
  t684 = extract<63:56>(v3571)
  t685 = extract<55:48>(v3571)
  t686 = extract<47:40>(v3571)
  t687 = extract<39:32>(v3571)
  t688 = extract<31:24>(v3571)
  t689 = extract<23:16>(v3571)
  t690 = extract<15:8>(v3571)
  t691 = extract<63:56>(v3586)
  t692 = extract<55:48>(v3586)
  t693 = extract<47:40>(v3586)
  t694 = extract<39:32>(v3586)
  t695 = extract<31:24>(v3586)
  t696 = extract<23:16>(v3586)
  t697 = extract<15:8>(v3586)
  t698 = extract<63:56>(v3366)
  t699 = extract<55:48>(v3366)
  t700 = extract<47:40>(v3366)
  t701 = extract<39:32>(v3366)
  t702 = extract<31:24>(v3366)
  t703 = extract<23:16>(v3366)
  t704 = extract<15:8>(v3366)
  t705 = (v3741 & 0x1fff)
  t706 = (v3744 << 0xb)
  t707 = (v3760 << 0xb)
  t708 = (v3763 & 0x3000000)
  t709 = (v3771 | v3752)
  t710 = (v3779 >> 0x1)
  t711 = (v3779 - v3752)
  t712 = (v3543 + zext<?>(v3810))
  t713 = (v3816 << 0x19)
  t714 = (v3827 | v3800)
  t715 = extract<31:0>((v3836 + v3791))
  t716 = (v3835 & 0xc0000)
  t717 = (v3845 - v3848)
  t718 = (v3835 & 0x7fffc00)
  t719 = (v3845 & 0x7ffffff)
  t720 = (v3858 & 0x7ffffff)
  t721 = (v3816 >> 0x2)
  t722 = (v3902 - v3910)
  t723 = (v3902 - v3892)
  t724 = (extract<31:0>(v3968) - extract<31:0>(v3952))
  t725 = extract<63:56>(v4025)
  t726 = extract<55:48>(v4025)
  t727 = extract<47:40>(v4025)
  t728 = extract<39:32>(v4025)
  t729 = extract<31:24>(v4025)
  t730 = extract<23:16>(v4025)
  t731 = extract<15:8>(v4025)
  t732 = extract<63:56>(v4185)
  t733 = extract<55:48>(v4185)
  t734 = extract<47:40>(v4185)
  t735 = extract<39:32>(v4185)
  t736 = extract<31:24>(v4185)
  t737 = extract<23:16>(v4185)
  t738 = extract<15:8>(v4185)
  t739 = extract<63:56>(v4275)
  t740 = extract<55:48>(v4275)
  t741 = extract<47:40>(v4275)
  t742 = extract<39:32>(v4275)
  t743 = extract<31:24>(v4275)
  t744 = extract<23:16>(v4275)
  t745 = extract<15:8>(v4275)
  t746 = extract<63:56>(v4365)
  t747 = extract<55:48>(v4365)
  t748 = extract<47:40>(v4365)
  t749 = extract<39:32>(v4365)
  t750 = extract<31:24>(v4365)
  t751 = extract<23:16>(v4365)
  t752 = extract<15:8>(v4365)
  t753 = extract<63:56>(v4455)
  t754 = extract<55:48>(v4455)
  t755 = extract<47:40>(v4455)
  t756 = extract<39:32>(v4455)
  t757 = extract<31:24>(v4455)
  t758 = extract<23:16>(v4455)
  t759 = extract<15:8>(v4455)
  t760 = extract<63:56>(v4549)
  t761 = extract<55:48>(v4549)
  t762 = extract<47:40>(v4549)
  t763 = extract<39:32>(v4549)
  t764 = extract<31:24>(v4549)
  t765 = extract<23:16>(v4549)
  t766 = extract<15:8>(v4549)
  t767 = extract<63:56>(v4761)
  t768 = extract<55:48>(v4761)
  t769 = extract<47:40>(v4761)
  t770 = extract<39:32>(v4761)
  t771 = extract<31:24>(v4761)
  t772 = extract<23:16>(v4761)
  t773 = extract<15:8>(v4761)
  t774 = extract<63:56>(v4941)
  t775 = extract<55:48>(v4941)
  t776 = extract<47:40>(v4941)
  t777 = extract<39:32>(v4941)
  t778 = extract<31:24>(v4941)
  t779 = extract<23:16>(v4941)
  t780 = extract<15:8>(v4941)
  t781 = extract<31:0>((0x3 + v5059))
  t782 = extract<63:56>(v5059)
  t783 = extract<55:48>(v5059)
  t784 = extract<47:40>(v5059)
  t785 = extract<39:32>(v5059)
  t786 = extract<31:24>(v5059)
  t787 = extract<23:16>(v5059)
  t788 = extract<15:8>(v5059)
  t789 = (v5347 & 0x1ffffff)
  t790 = (v5363 - 0x3)
  t791 = (extract<31:0>(v5340) + extract<31:0>(v5386))
  t792 = (v5388 & 0x1ffffff)
  t793 = (extract<31:0>(v5411) & extract<31:0>(v5386))
  t794 = (v5413 + extract<31:0>(v5331))
  t795 = (v5421 >> 0xd)
  t796 = (v5430 & 0x1)
  t797 = extract<31:0>(v5448)
  t798 = (((extract<7:0>(v5448) ^ (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0))) & (0xf5 ^ extract<7:0>(v5448))) ^ (((((extract<7:0>(v5448) ^ extract<7:0>(v5438)) & (0xf5 ^ extract<7:0>(v5448))) ^ extract<7:0>(v5438)) ^ 0x1) & ((v5325 == 0) ? 0x1 : 0x0)))
  t799 = zext<?>(v5553)
  t800 = extract<63:56>(v5555)
  t801 = extract<55:48>(v5555)
  t802 = extract<47:40>(v5555)
  t803 = extract<39:32>(v5555)
  t804 = extract<31:24>(v5554)
  t805 = extract<23:16>(v5554)
  t806 = extract<15:8>(v5554)
  t807 = extract<63:56>(v5588)
  t808 = extract<55:48>(v5588)
  t809 = extract<47:40>(v5588)
  t810 = extract<39:32>(v5588)
  t811 = extract<31:24>(v5588)
  t812 = extract<23:16>(v5588)
  t813 = extract<15:8>(v5588)
  t814 = extract<63:56>(v5672)
  t815 = extract<55:48>(v5672)
  t816 = extract<47:40>(v5672)
  t817 = extract<39:32>(v5672)
  t818 = extract<31:24>(v5672)
  t819 = extract<23:16>(v5672)
  t820 = extract<15:8>(v5672)
  t821 = extract<31:0>(v5773)
  t822 = (v5790 & 0x7ffffff)
  t823 = extract<31:0>(v5879)
  t824 = -(v5843)
  t825 = (v5886 + extract<31:0>(v5910))
  t826 = (v5929 & 0x7ffffff)
  t827 = (0x7ffffff & v5929)
  t828 = -(v5940)
  t829 = (extract<31:0>(v5879) + extract<31:0>(v5910))
  t830 = (v6053 & 0x7ffffff)
  t831 = (extract<31:0>(v6076) & extract<31:0>(v5910))
  t832 = (v6078 | extract<31:0>(v6051))
  t833 = extract<31:0>(v6029)
  t834 = (v6165 + v6086)
  t835 = extract<63:56>(v6207)
  t836 = extract<55:48>(v6207)
  t837 = extract<47:40>(v6207)
  t838 = extract<39:32>(v6207)
  t839 = extract<31:24>(v6207)
  t840 = extract<23:16>(v6207)
  t841 = extract<15:8>(v6207)
  t842 = extract<63:56>(v6452)
  t843 = extract<55:48>(v6452)
  t844 = extract<47:40>(v6452)
  t845 = extract<39:32>(v6452)
  t846 = extract<31:24>(v6452)
  t847 = extract<23:16>(v6452)
  t848 = extract<15:8>(v6452)
  t849 = extract<63:56>(v6493)
  t850 = extract<55:48>(v6493)
  t851 = extract<47:40>(v6493)
  t852 = extract<39:32>(v6493)
  t853 = extract<31:24>(v6493)
  t854 = extract<23:16>(v6493)
  t855 = extract<15:8>(v6493)
  t856 = extract<63:56>(v6627)
  t857 = extract<55:48>(v6627)
  t858 = extract<47:40>(v6627)
  t859 = extract<39:32>(v6627)
  t860 = extract<31:24>(v6627)
  t861 = extract<23:16>(v6627)
  t862 = extract<15:8>(v6627)
  t863 = extract<63:56>(v6874)
  t864 = extract<55:48>(v6874)
  t865 = extract<47:40>(v6874)
  t866 = extract<39:32>(v6874)
  t867 = extract<31:24>(v6874)
  t868 = extract<23:16>(v6874)
  t869 = extract<15:8>(v6874)
  t870 = extract<63:56>(v6850)
  t871 = extract<55:48>(v6850)
  t872 = extract<47:40>(v6850)
  t873 = extract<39:32>(v6850)
  t874 = extract<31:24>(v6850)
  t875 = extract<23:16>(v6850)
  t876 = extract<15:8>(v6850)
  t877 = (v6980 - v6987)
  t878 = (extract<31:0>(v6999) & extract<31:0>(v6916))
  t879 = extract<63:56>(v7002)
  t880 = extract<55:48>(v7002)
  t881 = extract<47:40>(v7002)
  t882 = extract<39:32>(v7002)
  t883 = extract<31:24>(v7001)
  t884 = extract<23:16>(v7001)
  t885 = extract<15:8>(v7001)
  t886 = extract<63:56>(v7073)
  t887 = extract<55:48>(v7073)
  t888 = extract<47:40>(v7073)
  t889 = extract<39:32>(v7073)
  t890 = extract<31:24>(v7073)
  t891 = extract<23:16>(v7073)
  t892 = extract<15:8>(v7073)
  t893 = extract<63:56>(v7161)
  t894 = extract<55:48>(v7161)
  t895 = extract<47:40>(v7161)
  t896 = extract<39:32>(v7161)
  t897 = extract<31:24>(v7161)
  t898 = extract<23:16>(v7161)
  t899 = extract<15:8>(v7161)
  t900 = extract<63:56>(v7670)
  t901 = extract<55:48>(v7670)
  t902 = extract<47:40>(v7670)
  t903 = extract<39:32>(v7670)
  t904 = extract<31:24>(v7670)
  t905 = extract<23:16>(v7670)
  t906 = extract<15:8>(v7670)
  t907 = extract<63:56>(v7750)
  t908 = extract<55:48>(v7750)
  t909 = extract<47:40>(v7750)
  t910 = extract<39:32>(v7750)
  t911 = extract<31:24>(v7750)
  t912 = extract<23:16>(v7750)
  t913 = extract<15:8>(v7750)
  t914 = extract<63:56>(v7785)
  t915 = extract<55:48>(v7785)
  t916 = extract<47:40>(v7785)
  t917 = extract<39:32>(v7785)
  t918 = extract<31:24>(v7785)
  t919 = extract<23:16>(v7785)
  t920 = extract<15:8>(v7785)
  t921 = extract<63:56>(v7882)
  t922 = extract<55:48>(v7882)
  t923 = extract<47:40>(v7882)
  t924 = extract<39:32>(v7882)
  t925 = extract<31:24>(v7882)
  t926 = extract<23:16>(v7882)
  t927 = extract<15:8>(v7882)
  t928 = extract<63:56>(v8146)
  t929 = extract<55:48>(v8146)
  t930 = extract<47:40>(v8146)
  t931 = extract<39:32>(v8146)
  t932 = extract<31:24>(v8146)
  t933 = extract<23:16>(v8146)
  t934 = extract<15:8>(v8146)
  t935 = extract<63:56>(v8177)
  t936 = extract<55:48>(v8177)
  t937 = extract<47:40>(v8177)
  t938 = extract<39:32>(v8177)
  t939 = extract<31:24>(v8177)
  t940 = extract<23:16>(v8177)
  t941 = extract<15:8>(v8177)
  t942 = ((((v8453 == 0) ? 0x1 : 0x0) | 0x1) & 0xb)
  t943 = zext<?>(v8493)
  t944 = extract<63:56>(v8495)
  t945 = extract<55:48>(v8495)
  t946 = extract<47:40>(v8495)
  t947 = extract<39:32>(v8495)
  t948 = extract<31:24>(v8494)
  t949 = extract<23:16>(v8494)
  t950 = extract<15:8>(v8494)
  t951 = extract<63:56>(v8514)
  t952 = extract<55:48>(v8514)
  t953 = extract<47:40>(v8514)
  t954 = extract<39:32>(v8514)
  t955 = extract<31:24>(v8514)
  t956 = extract<23:16>(v8514)
  t957 = extract<15:8>(v8514)
  t958 = extract<31:0>(v8680)
  t959 = (v8682 & 0x1ffffff)
  t960 = extract<31:0>(v8697)
  t961 = (v8706 | 0x7fffff)
  t962 = extract<31:0>((0xffffffffffffffff + v8680))
  t963 = (v8717 & 0x1ffffff)
  t964 = (v8720 - 0x1ffffff)
  t965 = (v8687 - v8720)
  t966 = (extract<31:0>(v8697) + extract<31:0>(v8743))
  t967 = extract<31:0>((v8763 + v8704))
  t968 = (v8771 & 0x1ffffff)
  t969 = (v8771 - v8709)
  t970 = (v8784 - extract<31:0>(v8760))
  t971 = (0x1ffffff & v8793)
  t972 = (extract<31:0>(v8680) & 0x1ffffff)
  t973 = (v8776 - 0x7fffff)
  t974 = (v8762 & 0x1ffffff)
  t975 = (extract<31:0>(v8863) & extract<31:0>(v8743))
  t976 = (v8865 | extract<31:0>(v8847))
  t977 = (v8709 + extract<31:0>(v8760))
  t978 = -(v8881)
  t979 = (v8890 & 0x1800001)
  t980 = (extract<31:0>(v8913) & extract<31:0>(v8760))
  t981 = (v8802 - v8776)
  t982 = extract<63:56>(v8940)
  t983 = extract<55:48>(v8940)
  t984 = extract<47:40>(v8940)
  t985 = extract<39:32>(v8940)
  t986 = extract<31:24>(v8940)
  t987 = extract<23:16>(v8940)
  t988 = extract<15:8>(v8940)
  t989 = extract<63:56>(v8406)
  t990 = extract<55:48>(v8406)
  t991 = extract<47:40>(v8406)
  t992 = extract<39:32>(v8406)
  t993 = extract<31:24>(v8406)
  t994 = extract<23:16>(v8406)
  t995 = extract<15:8>(v8406)
  t996 = extract<63:56>(v8964)
  t997 = extract<55:48>(v8964)
  t998 = extract<47:40>(v8964)
  t999 = extract<39:32>(v8964)
  t1000 = extract<31:24>(v8964)
  t1001 = extract<23:16>(v8964)
  t1002 = extract<15:8>(v8964)
  t1003 = extract<63:56>(v8614)
  t1004 = extract<55:48>(v8614)
  t1005 = extract<47:40>(v8614)
  t1006 = extract<39:32>(v8614)
  t1007 = extract<31:24>(v8614)
  t1008 = extract<23:16>(v8614)
  t1009 = extract<15:8>(v8614)
  t1010 = extract<63:56>(v8672)
  t1011 = extract<55:48>(v8672)
  t1012 = extract<47:40>(v8672)
  t1013 = extract<39:32>(v8672)
  t1014 = extract<31:24>(v8672)
  t1015 = extract<23:16>(v8672)
  t1016 = extract<15:8>(v8672)
  t1017 = (extract<31:0>(v8988) | v8915)
  t1018 = (v8873 - v9001)
  t1019 = extract<63:56>(v9057)
  t1020 = extract<55:48>(v9057)
  t1021 = extract<47:40>(v9057)
  t1022 = extract<39:32>(v9057)
  t1023 = extract<31:24>(v9057)
  t1024 = extract<23:16>(v9057)
  t1025 = extract<15:8>(v9057)
  t1026 = extract<63:56>(v9241)
  t1027 = extract<55:48>(v9241)
  t1028 = extract<47:40>(v9241)
  t1029 = extract<39:32>(v9241)
  t1030 = extract<31:24>(v9241)
  t1031 = extract<23:16>(v9241)
  t1032 = extract<15:8>(v9241)
  t1033 = extract<63:56>(v9307)
  t1034 = extract<55:48>(v9307)
  t1035 = extract<47:40>(v9307)
  t1036 = extract<39:32>(v9307)
  t1037 = extract<31:24>(v9307)
  t1038 = extract<23:16>(v9307)
  t1039 = extract<15:8>(v9307)
  t1040 = extract<63:56>(v9375)
  t1041 = extract<55:48>(v9375)
  t1042 = extract<47:40>(v9375)
  t1043 = extract<39:32>(v9375)
  t1044 = extract<31:24>(v9375)
  t1045 = extract<23:16>(v9375)
  t1046 = extract<15:8>(v9375)
  t1047 = extract<63:56>(v9410)
  t1048 = extract<55:48>(v9410)
  t1049 = extract<47:40>(v9410)
  t1050 = extract<39:32>(v9410)
  t1051 = extract<31:24>(v9410)
  t1052 = extract<23:16>(v9410)
  t1053 = extract<15:8>(v9410)
  t1054 = extract<63:56>(v9445)
  t1055 = extract<55:48>(v9445)
  t1056 = extract<47:40>(v9445)
  t1057 = extract<39:32>(v9445)
  t1058 = extract<31:24>(v9445)
  t1059 = extract<23:16>(v9445)
  t1060 = extract<15:8>(v9445)
  t1061 = extract<63:56>(v9546)
  t1062 = extract<55:48>(v9546)
  t1063 = extract<47:40>(v9546)
  t1064 = extract<39:32>(v9546)
  t1065 = extract<31:24>(v9546)
  t1066 = extract<23:16>(v9546)
  t1067 = extract<15:8>(v9546)
  t1068 = extract<7:0>(v9841)
  t1069 = (0x2 * extract<7:0>(v9841))
  t1070 = (0x3 * extract<7:0>(v9841))
  t1071 = (0x4 * extract<7:0>(v9841))
  t1072 = (0x5 * extract<7:0>(v9841))
  t1073 = (0x6 * extract<7:0>(v9841))
  t1074 = (0x7 * extract<7:0>(v9841))
  t1075 = (0x8 * extract<7:0>(v9841))
  t1076 = (0x9 * extract<7:0>(v9841))
  t1077 = (0xa * extract<7:0>(v9841))
  t1078 = (0xb * extract<7:0>(v9841))
  t1079 = (0xc * extract<7:0>(v9841))
  t1080 = (0xd * extract<7:0>(v9841))
  t1081 = (0xe * extract<7:0>(v9841))
  t1082 = (0xf * extract<7:0>(v9841))
  t1083 = (0x10 * extract<7:0>(v9841))
  t1084 = (0x11 * extract<7:0>(v9841))
  t1085 = (0x12 * extract<7:0>(v9841))
  t1086 = (0x13 * extract<7:0>(v9841))
  t1087 = (0x14 * extract<7:0>(v9841))
  t1088 = (0x15 * extract<7:0>(v9841))
  t1089 = (0x16 * extract<7:0>(v9841))
  t1090 = (0x17 * extract<7:0>(v9841))
  t1091 = (0x18 * extract<7:0>(v9841))
  t1092 = (0x19 * extract<7:0>(v9841))
  t1093 = (0x1a * extract<7:0>(v9841))
  t1094 = (0x1b * extract<7:0>(v9841))
  t1095 = (0x1c * extract<7:0>(v9841))
  t1096 = (0x1d * extract<7:0>(v9841))
  t1097 = (0x1e * extract<7:0>(v9841))
  t1098 = (0x1f * extract<7:0>(v9841))
  t1099 = (0x20 * extract<7:0>(v9841))
  t1100 = (0x21 * extract<7:0>(v9841))
  t1101 = (0x22 * extract<7:0>(v9841))
  t1102 = (0x23 * extract<7:0>(v9841))
  t1103 = (0x24 * extract<7:0>(v9841))
  t1104 = (0x25 * extract<7:0>(v9841))
  t1105 = (0x26 * extract<7:0>(v9841))
  t1106 = (0x27 * extract<7:0>(v9841))
  t1107 = (0x28 * extract<7:0>(v9841))
  t1108 = (0x29 * extract<7:0>(v9841))
  t1109 = (0x2a * extract<7:0>(v9841))
  t1110 = (0x2b * extract<7:0>(v9841))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427e8133: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e7dfc1: mov rbp, rsp
    rbp = v2770;

    // 0x141e7dfcb: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141e7dfd7: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141e7dfe6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141e7e016: movzx ecx, cl
    rcx = t1;

    // 0x141e7e023: mov rdx, rcx
    rdx = v2870;

    // 0x141e7e026: mov r9, rcx
    r9 = v2870;

    // 0x141e7e029: xor rdx, rax
    rdx = t2;

    // 0x141e7e02c: imul rdx, rax
    rdx = t3;

    // 0x141e7e030: mov rcx, rdx
    rcx = v2885;

    // 0x141e7e033: shr rcx, 0x3c
    rcx = t4;

    // 0x141e7e037: mov rsi, rdx
    rsi = v2885;

    // 0x141e7e03a: shr rsi, 0x20
    rsi = t5;

    // 0x141e7e03e: shr rsi, cl
    rsi = t6;

    // 0x141e7e041: xor rsi, rdx
    rsi = t7;

    // 0x141e7e044: mov r8, rsi
    r8 = v2914;

    // 0x141e7e051: mov rsi, r9
    rsi = v2876;

    // 0x141e7e054: xor rsi, rdx
    rsi = t8;

    // 0x141e7e057: imul rsi, rdx
    rsi = t9;

    // 0x141e7e05b: mov rcx, rsi
    rcx = v2934;

    // 0x141e7e05e: shr rcx, 0x3c
    rcx = t10;

    // 0x141e7e062: mov rdi, rsi
    rdi = v2934;

    // 0x141e7e065: shr rdi, 0x20
    rdi = t11;

    // 0x141e7e069: shr rdi, cl
    rdi = t12;

    // 0x141e7e06c: imul r8, rax
    r8 = t13;

    // 0x141e7e070: xor rdi, rsi
    rdi = t14;

    // 0x141e7e073: imul rdi, rdx
    rdi = t15;

    // 0x141e7e077: xor rdi, r8
    rdi = t16;

    // 0x141e7e086: xor rdx, rdi
    rdx = t17;

    // 0x141e7e089: setne al
    rax = t18;

    // 0x141e7e0a1: mov rsi, r9
    rsi = v2876;

    // 0x141e7e0a4: xor rsi, rax
    rsi = t19;

    // 0x141e7e0a7: imul rsi, rax
    rsi = t20;

    // 0x141e7e0ab: mov rcx, rsi
    rcx = v3036;

    // 0x141e7e0ae: shr rcx, 0x3c
    rcx = t21;

    // 0x141e7e0b2: mov rdi, rsi
    rdi = v3036;

    // 0x141e7e0b5: shr rdi, 0x20
    rdi = t22;

    // 0x141e7e0b9: shr rdi, cl
    rdi = t23;

    // 0x141e7e0bc: xor rdi, rsi
    rdi = t24;

    // 0x141e7e0bf: imul rdi, rax
    rdi = t25;

    // 0x141e7e0c3: xor rdi, r8
    rdi = t26;

    // 0x141e7e0d6: xor rcx, rdi
    rcx = t27;

    // 0x141e7e0d9: setne al
    rax = t28;

    // 0x141e7e0e5: or rcx, rdx
    rcx = t29;

    // 0x141e7e0e8: sete al
    rax = t30;

    // 0x141e7e0f5: mov rsi, r9
    rsi = v2876;

    // 0x141e7e0f8: xor rsi, rdx
    rsi = t31;

    // 0x141e7e0fb: imul rsi, rdx
    rsi = t32;

    // 0x141e7e0ff: mov rcx, rsi
    rcx = v3150;

    // 0x141e7e102: shr rcx, 0x3c
    rcx = t33;

    // 0x141e7e106: mov rdi, rsi
    rdi = v3150;

    // 0x141e7e109: shr rdi, 0x20
    rdi = t34;

    // 0x141e7e10d: shr rdi, cl
    rdi = t35;

    // 0x141e7e110: xor rdi, rsi
    rdi = t36;

    // 0x141e7e113: imul rdi, rdx
    rdi = t37;

    // 0x141e7e117: xor rdi, r8
    rdi = t38;

    // 0x141e7e129: setne dl
    rdx = t39;

    // 0x141e7e138: sete cl
    rcx = t40;

    // 0x141e7e13b: and ecx, eax
    rcx = t41;

    // 0x141e7e141: imul r11, rcx
    r11 = t42;

    // 0x141e7e161: mov rax, rcx
    rax = v3275;

    // 0x141e7e164: mov r14, rcx
    r14 = v3275;

    // 0x141e7e167: sub rax, r11
    rax = t43;

    // 0x141e7e16a: lea rdx, [r11 + r10]
    rdx = t44;

    // 0x141e7e16e: imul rax, rbx
    rax = v3287;

    // 0x141e7e172: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141e7e17d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141e7e189: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141e7e1a1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e7e1ad: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141e7e1b5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141e7e1c4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141e7e1d3: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141e7e1db: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141e7e1e7: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141e7e1f6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e7e205: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141e7e214: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141e7e258: mov r10d, r15d
    r10 = t45;

    // 0x141e7e25b: and r10d, 0x3ff8000
    r10 = t46;

    // 0x141e7e262: mov rax, r15
    rax = v3366;

    // 0x141e7e265: shr rax, 0x1a
    rax = t47;

    // 0x141e7e269: shl eax, 0xb
    rax = t48;

    // 0x141e7e26c: shr r10d, 0xf
    r10 = t49;

    // 0x141e7e270: or r10d, eax
    r10 = t50;

    // 0x141e7e273: xor rdx, rdi
    rdx = t51;

    // 0x141e7e287: imul rax, rdx
    rax = t52;

    // 0x141e7e292: add rsi, rax
    rsi = v3571;

    // 0x141e7e2a0: sub r9, rcx
    r9 = t53;

    // 0x141e7e2a3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3232;

    // 0x141e7e2a7: imul r9, rdi
    r9 = t54;

    // 0x141e7e2b6: mov r12, r14
    r12 = v3285;

    // 0x141e7e2b9: sub r12, r9
    r12 = t55;

    // 0x141e7e2bc: add r9, rcx
    r9 = t56;

    // 0x141e7e2c3: imul r12, rbx
    r12 = v3645;

    // 0x141e7e2e8: imul r11, rdi
    r11 = t57;

    // 0x141e7e2ec: sub r14, r11
    r14 = t58;

    // 0x141e7e2ef: add r11, rcx
    r11 = t59;

    // 0x141e7e2f2: imul r14, rbx
    r14 = v3710;

    // 0x141e7e2fa: mov eax, r15d
    rax = t60;

    // 0x141e7e2fd: and eax, 0x1fff
    rax = t61;

    // 0x141e7e302: shl eax, 0xb
    rax = t62;

    // 0x141e7e305: mov edx, r15d
    rdx = t63;

    // 0x141e7e308: shl edx, 0xb
    rdx = t64;

    // 0x141e7e30b: and edx, 0x3000000
    rdx = t65;

    // 0x141e7e311: or edx, eax
    rdx = t66;

    // 0x141e7e313: mov r15, qword ptr [rbp - 0x90]
    r15 = v3340;

    // 0x141e7e31a: mov rdi, r15
    rdi = v3787;

    // 0x141e7e321: mov ebx, edx
    rbx = t66;

    // 0x141e7e323: shr ebx, 1
    rbx = t67;

    // 0x141e7e327: adc r10d, 0
    r10 = t68;

    // 0x141e7e32b: mov r8d, r10d
    r8 = t68;

    // 0x141e7e32e: shl r8d, 0x19
    r8 = t69;

    // 0x141e7e332: or r8d, ebx
    r8 = t70;

    // 0x141e7e335: mov eax, r8d
    rax = t70;

    // 0x141e7e338: lea ebx, [r8 + rdi]
    rbx = t71;

    // 0x141e7e33c: and r8d, edi
    r8 = t72;

    // 0x141e7e33f: mov edx, ebx
    rdx = t71;

    // 0x141e7e341: sub ebx, r8d
    rbx = t73;

    // 0x141e7e344: mov edi, ebx
    rdi = t73;

    // 0x141e7e346: shl rbx, 0x1b
    rbx = t74;

    // 0x141e7e353: or rcx, rbx
    rcx = t75;

    // 0x141e7e356: and eax, 0x7fffc00
    rax = t76;

    // 0x141e7e360: and edx, ebx
    rdx = t77;

    // 0x141e7e362: and edi, ebx
    rdi = t78;

    // 0x141e7e364: mov r8, r15
    r8 = v3787;

    // 0x141e7e36b: shr r10d, 2
    r10 = t79;

    // 0x141e7e36f: mov r15d, r10d
    r15 = t79;

    // 0x141e7e377: adc r15w, 0
    r15 = t80;

    // 0x141e7e37e: adc r10w, r8w
    r10 = t81;

    // 0x141e7e382: mov rdx, rsi
    rdx = v3698;

    // 0x141e7e390: sub r10d, r15d
    r10 = t82;

    // 0x141e7e393: shl r10, 0x36
    r10 = t83;

    // 0x141e7e3a1: and rcx, rsi
    rcx = t84;

    // 0x141e7e3a4: or rcx, r10
    rcx = t85;

    // 0x141e7e3b2: mov rax, rcx
    rax = v4025;

    // 0x141e7e3b9: sub rax, r9
    rax = t86;

    // 0x141e7e3bc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3232;

    // 0x141e7e3c0: imul rax, rsi
    rax = t87;

    // 0x141e7e3c4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3285;

    // 0x141e7e3c8: mov rcx, rdi
    rcx = v4072;

    // 0x141e7e3cb: sub rcx, rax
    rcx = t88;

    // 0x141e7e3ce: add rax, r9
    rax = t89;

    // 0x141e7e3d1: mov r14, qword ptr [rbp - 0x20]
    r14 = v3271;

    // 0x141e7e3d5: imul rcx, r14
    rcx = v4076;

    // 0x141e7e3ea: mov r11, qword ptr [rbp - 0x18]
    r11 = v2831;

    // 0x141e7e418: imul rcx, rsi
    rcx = t90;

    // 0x141e7e41c: mov rax, rdi
    rax = v4072;

    // 0x141e7e41f: sub rax, rcx
    rax = t91;

    // 0x141e7e422: add rcx, r9
    rcx = t92;

    // 0x141e7e425: imul rax, r14
    rax = v4163;

    // 0x141e7e429: mov r12, qword ptr [rbp - 0x40]
    r12 = v3396;

    // 0x141e7e42d: xor rdx, r12
    rdx = t93;

    // 0x141e7e46b: imul rcx, rsi
    rcx = t94;

    // 0x141e7e46f: mov rax, rdi
    rax = v4072;

    // 0x141e7e472: sub rax, rcx
    rax = t95;

    // 0x141e7e475: add rcx, r9
    rcx = t96;

    // 0x141e7e478: imul rax, r14
    rax = v4255;

    // 0x141e7e47c: xor rdx, r12
    rdx = t97;

    // 0x141e7e4ba: imul rcx, rsi
    rcx = t98;

    // 0x141e7e4be: mov rax, rdi
    rax = v4072;

    // 0x141e7e4c1: sub rax, rcx
    rax = t99;

    // 0x141e7e4c4: add rcx, r9
    rcx = t100;

    // 0x141e7e4c7: imul rax, r14
    rax = v4345;

    // 0x141e7e4cb: xor rdx, r12
    rdx = t101;

    // 0x141e7e509: imul rcx, rsi
    rcx = t102;

    // 0x141e7e50d: mov rax, rdi
    rax = v4072;

    // 0x141e7e510: sub rax, rcx
    rax = t103;

    // 0x141e7e513: add rcx, r9
    rcx = t104;

    // 0x141e7e516: imul rax, r14
    rax = v4435;

    // 0x141e7e51a: xor rdx, r12
    rdx = t105;

    // 0x141e7e558: mov r8, rsi
    r8 = v4066;

    // 0x141e7e55b: imul rcx, rsi
    rcx = t106;

    // 0x141e7e55f: mov rax, rdi
    rax = v4072;

    // 0x141e7e562: sub rax, rcx
    rax = t107;

    // 0x141e7e565: mov rsi, r9
    rsi = v4056;

    // 0x141e7e568: add rcx, r9
    rcx = t108;

    // 0x141e7e56b: imul rax, r14
    rax = v4527;

    // 0x141e7e56f: xor rdx, r12
    rdx = t109;

    // 0x141e7e593: imul rcx, r8
    rcx = t110;

    // 0x141e7e597: mov rbx, r8
    rbx = v4519;

    // 0x141e7e59a: mov rdx, rdi
    rdx = v4072;

    // 0x141e7e59d: mov r9, rdi
    r9 = v4072;

    // 0x141e7e5a0: sub rdx, rcx
    rdx = t111;

    // 0x141e7e5a3: imul rdx, r14
    rdx = v4604;

    // 0x141e7e5a7: lea rax, [rcx + rsi]
    rax = t112;

    // 0x141e7e5ab: mov r10, rsi
    r10 = v4535;

    // 0x141e7e5ae: add rax, rdx
    rax = t113;

    // 0x141e7e5e5: sub rdi, rcx
    rdi = t114;

    // 0x141e7e5e8: sub rdi, rdx
    rdi = t115;

    // 0x141e7e5f5: add rcx, rdi
    rcx = t116;

    // 0x141e7e612: xor rdi, r12
    rdi = t117;

    // 0x141e7e622: sub rdx, rdi
    rdx = t118;

    // 0x141e7e62f: add r8, rdx
    r8 = t119;

    // 0x141e7e636: add r8, rdi
    r8 = v4723;

    // 0x141e7e65e: imul rcx, rbx
    rcx = t120;

    // 0x141e7e662: mov rdx, r9
    rdx = v4602;

    // 0x141e7e665: sub rdx, rcx
    rdx = t121;

    // 0x141e7e678: sub rdi, rcx
    rdi = t122;

    // 0x141e7e67b: mov r11, r10
    r11 = v4618;

    // 0x141e7e67e: lea rax, [rcx + r10]
    rax = t123;

    // 0x141e7e682: imul rdx, r14
    rdx = v4817;

    // 0x141e7e686: add rax, rdx
    rax = t124;

    // 0x141e7e689: sub rdi, rdx
    rdi = t125;

    // 0x141e7e696: add rcx, rdi
    rcx = t126;

    // 0x141e7e6b3: xor rdi, r12
    rdi = t127;

    // 0x141e7e6c3: sub rdx, rdi
    rdx = t128;

    // 0x141e7e6d0: add r8, rdx
    r8 = t129;

    // 0x141e7e6d7: add r8, rdi
    r8 = v4903;

    // 0x141e7e6f0: mov r12, r13
    r12 = v2818;

    // 0x141e7e6f6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x141e7e721: mov r9, qword ptr [rbp - 0x98]
    r9 = v3368;

    // 0x141e7e72b: mov rcx, r11
    rcx = v5027;

    // 0x141e7e742: mov rsi, qword ptr [rax + rbx]
    rsi = v4941;

    // 0x141e7e750: mov rdi, rsi
    rdi = v5059;

    // 0x141e7e753: xor rdi, rax
    rdi = t130;

    // 0x141e7e756: imul rdi, rax
    rdi = t131;

    // 0x141e7e75a: mov rcx, rdi
    rcx = v5072;

    // 0x141e7e75d: shr rcx, 0x3c
    rcx = t132;

    // 0x141e7e761: mov rdx, rdi
    rdx = v5072;

    // 0x141e7e764: shr rdx, 0x20
    rdx = t133;

    // 0x141e7e768: shr rdx, cl
    rdx = t134;

    // 0x141e7e775: mov r15, rsi
    r15 = v5059;

    // 0x141e7e778: xor r15, r8
    r15 = t135;

    // 0x141e7e77b: imul r15, r8
    r15 = t136;

    // 0x141e7e77f: mov rcx, r15
    rcx = v5112;

    // 0x141e7e782: shr rcx, 0x3c
    rcx = t137;

    // 0x141e7e786: mov r10, r15
    r10 = v5112;

    // 0x141e7e789: shr r10, 0x20
    r10 = t138;

    // 0x141e7e78d: shr r10, cl
    r10 = t139;

    // 0x141e7e790: xor rdx, rdi
    rdx = t140;

    // 0x141e7e793: imul rdx, rax
    rdx = t141;

    // 0x141e7e797: xor r10, r15
    r10 = t142;

    // 0x141e7e79a: imul r10, r8
    r10 = t143;

    // 0x141e7e79e: xor rdx, r10
    rdx = t144;

    // 0x141e7e7ab: xor rax, rdx
    rax = t145;

    // 0x141e7e7b8: mov rdi, rsi
    rdi = v5059;

    // 0x141e7e7bb: xor rdi, rdx
    rdi = t146;

    // 0x141e7e7be: imul rdi, rdx
    rdi = t147;

    // 0x141e7e7c2: mov rcx, rdi
    rcx = v5190;

    // 0x141e7e7c5: shr rcx, 0x3c
    rcx = t148;

    // 0x141e7e7c9: mov r8, rdi
    r8 = v5190;

    // 0x141e7e7cc: shr r8, 0x20
    r8 = t149;

    // 0x141e7e7d0: shr r8, cl
    r8 = t150;

    // 0x141e7e7d3: xor r8, rdi
    r8 = t151;

    // 0x141e7e7d6: imul r8, rdx
    r8 = t152;

    // 0x141e7e7da: xor r8, r10
    r8 = t153;

    // 0x141e7e7e7: xor rdx, r8
    rdx = t154;

    // 0x141e7e7f4: mov r8, rsi
    r8 = v5059;

    // 0x141e7e7f7: xor r8, rdi
    r8 = t155;

    // 0x141e7e7fa: imul r8, rdi
    r8 = t156;

    // 0x141e7e7fe: mov rcx, r8
    rcx = v5257;

    // 0x141e7e801: shr rcx, 0x3c
    rcx = t157;

    // 0x141e7e805: mov r15, r8
    r15 = v5257;

    // 0x141e7e808: shr r15, 0x20
    r15 = t158;

    // 0x141e7e80c: shr r15, cl
    r15 = t159;

    // 0x141e7e80f: or rdx, rax
    rdx = t160;

    // 0x141e7e812: xor r15, r8
    r15 = t161;

    // 0x141e7e815: imul r15, rdi
    r15 = t162;

    // 0x141e7e819: xor r15, r10
    r15 = t163;

    // 0x141e7e826: xor rax, r15
    rax = t164;

    // 0x141e7e829: or rax, rdx
    rax = t165;

    // 0x141e7e82c: setne cl
    rcx = t166;

    // 0x141e7e82f: mov rax, rsi
    rax = v5059;

    // 0x141e7e832: shr rax, 0x32
    rax = t167;

    // 0x141e7e836: mov rdx, rsi
    rdx = v5059;

    // 0x141e7e839: shr rdx, 0x19
    rdx = t168;

    // 0x141e7e83d: lea edi, [rsi + 3]
    rdi = t169;

    // 0x141e7e84d: and edi, r8d
    rdi = t170;

    // 0x141e7e856: setb r8b
    r8 = t171;

    // 0x141e7e85a: add edx, r8d
    rdx = t172;

    // 0x141e7e866: sete r10b
    r10 = t173;

    // 0x141e7e86a: and r10d, r8d
    r10 = t174;

    // 0x141e7e86d: add r10d, eax
    r10 = t175;

    // 0x141e7e870: shr r10d, 0xd
    r10 = t176;

    // 0x141e7e874: and r10d, 1
    r10 = t177;

    // 0x141e7e878: mov rax, rsi
    rax = v5059;

    // 0x141e7e87b: shr rax, 0x3f
    rax = t178;

    // 0x141e7e882: xor dl, al
    rdx = t179;

    // 0x141e7e884: mov edi, eax
    rdi = t180;

    // 0x141e7e886: xor dil, r10b
    rdi = t181;

    // 0x141e7e889: and dil, dl
    rdi = t182;

    // 0x141e7e88c: xor dil, r10b
    rdi = t183;

    // 0x141e7e88f: mov rsi, r9
    rsi = v5025;

    // 0x141e7e892: mov r8, r9
    r8 = v5025;

    // 0x141e7e8a8: xor dil, 1
    rdi = t184;

    // 0x141e7e8ac: and dil, cl
    rdi = t185;

    // 0x141e7e8af: xor al, dil
    rax = t186;

    // 0x141e7e8b2: and al, dl
    rax = t187;

    // 0x141e7e8b4: xor al, dil
    rax = t188;

    // 0x141e7e8b7: movzx eax, al
    rax = t189;

    // 0x141e7e8ba: imul r13, rax
    r13 = t190;

    // 0x141e7e8be: mov rdi, rax
    rdi = v5555;

    // 0x141e7e8c5: add r10, r13
    r10 = t191;

    // 0x141e7e8c8: mov r9, qword ptr [rbp - 0x38]
    r9 = v4659;

    // 0x141e7e8d0: mov rax, qword ptr [r10 + rbx]
    rax = v4941;

    // 0x141e7e91a: imul rax, qword ptr [rbp - 0x28]
    rax = t192;

    // 0x141e7e923: lea r10, [rax + r8]
    r10 = t193;

    // 0x141e7e927: sub rsi, r10
    rsi = t194;

    // 0x141e7e92a: add rsi, rcx
    rsi = t195;

    // 0x141e7e92d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3353;

    // 0x141e7e934: sub rcx, r10
    rcx = t196;

    // 0x141e7e93b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3271;

    // 0x141e7e93f: imul rcx, rbx
    rcx = v5692;

    // 0x141e7e943: sub rsi, rcx
    rsi = t197;

    // 0x141e7e950: add r8, rsi
    r8 = t198;

    // 0x141e7e953: imul rdx, rdi
    rdx = t199;

    // 0x141e7e957: add r8, rdx
    r8 = t200;

    // 0x141e7e95a: add rcx, r10
    rcx = t201;

    // 0x141e7e965: mov r8, qword ptr [rbp - 0x10]
    r8 = v3285;

    // 0x141e7e969: sub r8, rax
    r8 = t202;

    // 0x141e7e96f: mov r9, qword ptr [rbp - 0x40]
    r9 = v3396;

    // 0x141e7e978: lea r11d, [r15 + r9]
    r11 = t203;

    // 0x141e7e97c: mov eax, r11d
    rax = t203;

    // 0x141e7e97f: sub r11d, ecx
    r11 = t203;

    // 0x141e7e982: mov rcx, r15
    rcx = v5759;

    // 0x141e7e989: mov r10, r9
    r10 = v5773;

    // 0x141e7e98c: shr r10, 0x1a
    r10 = t204;

    // 0x141e7e993: imul r8, rbx
    r8 = v5763;

    // 0x141e7e9a1: and eax, ebx
    rax = t205;

    // 0x141e7e9a3: and r11d, ebx
    r11 = t206;

    // 0x141e7e9a6: mov rcx, r15
    rcx = v5759;

    // 0x141e7e9b1: mov r13, r9
    r13 = v5773;

    // 0x141e7e9b4: shr r13, 0x1b
    r13 = t207;

    // 0x141e7e9b8: add ecx, r13d
    rcx = t208;

    // 0x141e7e9c0: seta r12b
    r12 = t209;

    // 0x141e7e9ce: add ecx, r12d
    rcx = t210;

    // 0x141e7e9d1: mov edi, ecx
    rdi = t210;

    // 0x141e7e9d3: and edi, ebx
    rdi = t211;

    // 0x141e7e9d5: sub ecx, r10d
    rcx = t210;

    // 0x141e7e9d8: sub ecx, r14d
    rcx = t210;

    // 0x141e7e9db: and ebx, ecx
    rbx = t212;

    // 0x141e7e9dd: shl rcx, 0x1b
    rcx = t213;

    // 0x141e7e9e1: or r11, rcx
    r11 = t214;

    // 0x141e7e9e4: mov rdx, r9
    rdx = v5773;

    // 0x141e7e9e7: shr rdx, 0x35
    rdx = t215;

    // 0x141e7e9f2: mov rax, r15
    rax = v5759;

    // 0x141e7e9ff: shr r9, 0x36
    r9 = t216;

    // 0x141e7ea07: seta cl
    rcx = t217;

    // 0x141e7ea0a: add r13d, r12d
    r13 = t218;

    // 0x141e7ea16: sete sil
    rsi = t219;

    // 0x141e7ea1a: and esi, r12d
    rsi = t220;

    // 0x141e7ea1d: or esi, ecx
    rsi = t221;

    // 0x141e7ea40: add r9d, r15d
    r9 = t222;

    // 0x141e7ea43: add r9d, esi
    r9 = t223;

    // 0x141e7ea46: sub r9d, edi
    r9 = t223;

    // 0x141e7ea53: and r11, rcx
    r11 = t224;

    // 0x141e7ea56: shl r9, 0x36
    r9 = t225;

    // 0x141e7ea5a: or r11, r9
    r11 = t226;

    // 0x141e7ea5d: mov rax, qword ptr [rbp - 0x70]
    rax = v5672;

    // 0x141e7ea6f: mov r10, qword ptr [rbp - 0x60]
    r10 = v4977;

    // 0x141e7ea76: mov r11, qword ptr [rbp - 0x18]
    r11 = v2831;

    // 0x141e7eac1: mov r9, qword ptr [rbp - 0x28]
    r9 = v3232;

    // 0x141e7eac5: imul rax, r9
    rax = t227;

    // 0x141e7ead9: sub rdx, rax
    rdx = t228;

    // 0x141e7eae6: add rcx, rdx
    rcx = t229;

    // 0x141e7eaf6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2792;

    // 0x141e7eb17: imul rsi, r9
    rsi = t230;

    // 0x141e7eb1b: mov r12, qword ptr [rbp - 0x10]
    r12 = v3285;

    // 0x141e7eb1f: sub r12, rsi
    r12 = t231;

    // 0x141e7eb26: add rsi, rdi
    rsi = t232;

    // 0x141e7eb29: add rdi, rax
    rdi = t233;

    // 0x141e7eb2c: sub rdx, rax
    rdx = t234;

    // 0x141e7eb2f: mov r9, qword ptr [rbp - 0x20]
    r9 = v3271;

    // 0x141e7eb33: imul rcx, r9
    rcx = v6337;

    // 0x141e7eb37: add rdi, rcx
    rdi = t235;

    // 0x141e7eb3e: sub rdx, rcx
    rdx = t236;

    // 0x141e7eb4b: add rax, rdx
    rax = t237;

    // 0x141e7eb4e: imul r8, qword ptr [rbp - 0x58]
    r8 = t238;

    // 0x141e7eb53: add rax, r8
    rax = t239;

    // 0x141e7eb5a: mov rax, qword ptr [rbp - 0xb8]
    rax = v5759;

    // 0x141e7eb61: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3551;

    // 0x141e7eb68: sub rax, rdx
    rax = t240;

    // 0x141e7eb6b: imul rax, r9
    rax = v6516;

    // 0x141e7eb83: sub rcx, rdx
    rcx = t241;

    // 0x141e7eb86: sub rcx, rax
    rcx = t242;

    // 0x141e7eb93: add r9, rcx
    r9 = t243;

    // 0x141e7eb96: add rax, rdx
    rax = t244;

    // 0x141e7eba3: mov r15, qword ptr [rbp - 0x78]
    r15 = v3366;

    // 0x141e7eba7: mov r8, r15
    r8 = v6581;

    // 0x141e7ebaa: xor r8, rdi
    r8 = t245;

    // 0x141e7ebad: imul r8, rdi
    r8 = t246;

    // 0x141e7ebb1: mov rcx, r8
    rcx = v6592;

    // 0x141e7ebb4: shr rcx, 0x3c
    rcx = t247;

    // 0x141e7ebb8: mov rdx, r8
    rdx = v6592;

    // 0x141e7ebbb: shr rdx, 0x20
    rdx = t248;

    // 0x141e7ebbf: shr rdx, cl
    rdx = t249;

    // 0x141e7ebc2: mov r13, qword ptr [rbp - 0x38]
    r13 = v4659;

    // 0x141e7ebca: add r9, rax
    r9 = v6571;

    // 0x141e7ebd4: xor rdx, r8
    rdx = t250;

    // 0x141e7ebd7: imul rdx, rdi
    rdx = t251;

    // 0x141e7ebe5: mov rdi, r15
    rdi = v6581;

    // 0x141e7ebe8: xor rdi, r11
    rdi = t252;

    // 0x141e7ebeb: imul rdi, r11
    rdi = t253;

    // 0x141e7ebef: mov rcx, rdi
    rcx = v6668;

    // 0x141e7ebf2: shr rcx, 0x3c
    rcx = t254;

    // 0x141e7ebf6: mov rbx, rdi
    rbx = v6668;

    // 0x141e7ebf9: shr rbx, 0x20
    rbx = t255;

    // 0x141e7ebfd: shr rbx, cl
    rbx = t256;

    // 0x141e7ec0a: mov r9, r15
    r9 = v6581;

    // 0x141e7ec0d: xor r9, r8
    r9 = t257;

    // 0x141e7ec10: imul r9, r8
    r9 = t258;

    // 0x141e7ec14: mov rcx, r9
    rcx = v6708;

    // 0x141e7ec17: shr rcx, 0x3c
    rcx = t259;

    // 0x141e7ec1b: mov r10, r9
    r10 = v6708;

    // 0x141e7ec1e: shr r10, 0x20
    r10 = t260;

    // 0x141e7ec22: shr r10, cl
    r10 = t261;

    // 0x141e7ec25: xor rbx, rdi
    rbx = t262;

    // 0x141e7ec28: imul rbx, r11
    rbx = t263;

    // 0x141e7ec2c: xor r10, r9
    r10 = t264;

    // 0x141e7ec2f: imul r10, r8
    r10 = t265;

    // 0x141e7ec33: xor r10, rdx
    r10 = t266;

    // 0x141e7ec40: xor rax, r10
    rax = t267;

    // 0x141e7ec4d: mov r8, r15
    r8 = v6581;

    // 0x141e7ec50: xor r8, rdi
    r8 = t268;

    // 0x141e7ec53: imul r8, rdi
    r8 = t269;

    // 0x141e7ec57: mov rcx, r8
    rcx = v6786;

    // 0x141e7ec5a: shr rcx, 0x3c
    rcx = t270;

    // 0x141e7ec5e: mov r9, r8
    r9 = v6786;

    // 0x141e7ec61: shr r9, 0x20
    r9 = t271;

    // 0x141e7ec65: shr r9, cl
    r9 = t272;

    // 0x141e7ec68: xor r9, r8
    r9 = t273;

    // 0x141e7ec6b: imul r9, rdi
    r9 = t274;

    // 0x141e7ec6f: xor r9, rdx
    r9 = t275;

    // 0x141e7ec7c: xor rcx, r9
    rcx = t276;

    // 0x141e7ec7f: mov r11, r12
    r11 = v6412;

    // 0x141e7ec82: mov r12, qword ptr [rbp - 0x20]
    r12 = v3271;

    // 0x141e7ec86: imul r11, r12
    r11 = v6842;

    // 0x141e7ec8a: xor r14, qword ptr [rbp - 0x40]
    r14 = t277;

    // 0x141e7ec8e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6493;

    // 0x141e7ec9a: xor rbx, rdx
    rbx = t278;

    // 0x141e7ecab: add r10, rbx
    r10 = t279;

    // 0x141e7ecb0: or rcx, rax
    rcx = t280;

    // 0x141e7ecb3: sete dil
    rdi = t281;

    // 0x141e7ecc1: mov r9, r15
    r9 = v6581;

    // 0x141e7ecc4: xor r9, rax
    r9 = t282;

    // 0x141e7ecc7: imul r9, rax
    r9 = t283;

    // 0x141e7eccb: mov rcx, r9
    rcx = v6929;

    // 0x141e7ecce: shr rcx, 0x3c
    rcx = t284;

    // 0x141e7ecd2: mov r8, r9
    r8 = v6929;

    // 0x141e7ecd5: shr r8, 0x20
    r8 = t285;

    // 0x141e7ecd9: shr r8, cl
    r8 = t286;

    // 0x141e7ece0: xor r8, r9
    r8 = t287;

    // 0x141e7ece3: imul r8, rax
    r8 = t288;

    // 0x141e7ece7: xor r8, rdx
    r8 = t289;

    // 0x141e7ecfc: sete al
    rax = t290;

    // 0x141e7ecff: and eax, edi
    rax = t291;

    // 0x141e7ed01: mov rsi, rax
    rsi = v7002;

    // 0x141e7ed12: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2876;

    // 0x141e7ed16: xor rdx, rax
    rdx = t292;

    // 0x141e7ed19: imul rdx, rax
    rdx = t293;

    // 0x141e7ed1d: mov rcx, rdx
    rcx = v7033;

    // 0x141e7ed20: shr rcx, 0x3c
    rcx = t294;

    // 0x141e7ed24: mov rdi, rdx
    rdi = v7033;

    // 0x141e7ed27: shr rdi, 0x20
    rdi = t295;

    // 0x141e7ed2b: shr rdi, cl
    rdi = t296;

    // 0x141e7ed2e: xor rdi, rdx
    rdi = t297;

    // 0x141e7ed31: imul rdi, rax
    rdi = t298;

    // 0x141e7ed35: xor rdi, qword ptr [rbp - 0x80]
    rdi = t299;

    // 0x141e7ed3d: imul r10, rsi
    r10 = t300;

    // 0x141e7ed41: mov rax, rdi
    rax = v7073;

    // 0x141e7ed44: sub rax, r10
    rax = t301;

    // 0x141e7ed51: add rbx, rax
    rbx = t302;

    // 0x141e7ed5e: mov r8, qword ptr [rbp - 0x90]
    r8 = v3340;

    // 0x141e7ed65: mov rsi, r8
    rsi = v7117;

    // 0x141e7ed6f: mov rcx, rsi
    rcx = v7128;

    // 0x141e7ed76: mov rax, rsi
    rax = v7128;

    // 0x141e7ed7d: shr rax, cl
    rax = v7143;

    // 0x141e7ed80: imul rbx, qword ptr [rbp - 0x28]
    rbx = t303;

    // 0x141e7ed85: add rbx, r10
    rbx = t304;

    // 0x141e7ed99: mov rdi, r8
    rdi = v7117;

    // 0x141e7eda3: mov rcx, rdi
    rcx = v7191;

    // 0x141e7edaa: mov rdx, rdi
    rdx = v7191;

    // 0x141e7edc8: mov rdi, r8
    rdi = v7117;

    // 0x141e7edcb: mov r9, r8
    r9 = v7117;

    // 0x141e7edd5: mov rcx, rdi
    rcx = v7251;

    // 0x141e7eddc: mov r8, rdi
    r8 = v7251;

    // 0x141e7ee17: mov rdi, r9
    rdi = v7242;

    // 0x141e7ee21: mov rcx, rdi
    rcx = v7334;

    // 0x141e7ee28: mov r8, rdi
    r8 = v7334;

    // 0x141e7ee49: mov r15, qword ptr [rbp - 0x60]
    r15 = v4977;

    // 0x141e7ee50: mov r10, r12
    r10 = v6844;

    // 0x141e7ee64: sub r12, rbx
    r12 = t305;

    // 0x141e7ee67: imul r12, rsi
    r12 = v7416;

    // 0x141e7ee7f: mov rsi, r9
    rsi = v7242;

    // 0x141e7ee89: mov rcx, rsi
    rcx = v7455;

    // 0x141e7ee90: mov r8, rsi
    r8 = v7455;

    // 0x141e7eeab: sub r8, rbx
    r8 = t306;

    // 0x141e7eeb2: sub r8, r12
    r8 = t307;

    // 0x141e7eebf: add r11, r8
    r11 = t308;

    // 0x141e7eecc: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3422;

    // 0x141e7eed3: mov rsi, r14
    rsi = v7559;

    // 0x141e7eed6: xor rsi, rax
    rsi = t309;

    // 0x141e7eed9: imul rsi, rax
    rsi = t310;

    // 0x141e7eedd: mov rcx, rsi
    rcx = v7570;

    // 0x141e7eee0: shr rcx, 0x3c
    rcx = t311;

    // 0x141e7eee4: mov rdi, rsi
    rdi = v7570;

    // 0x141e7eee7: shr rdi, 0x20
    rdi = t312;

    // 0x141e7eeeb: shr rdi, cl
    rdi = t313;

    // 0x141e7eef8: mov r9, r14
    r9 = v7559;

    // 0x141e7eefb: xor r9, r8
    r9 = t314;

    // 0x141e7eefe: imul r9, r8
    r9 = t315;

    // 0x141e7ef02: mov rcx, r9
    rcx = v7610;

    // 0x141e7ef05: shr rcx, 0x3c
    rcx = t316;

    // 0x141e7ef09: mov r10, r9
    r10 = v7610;

    // 0x141e7ef0c: shr r10, 0x20
    r10 = t317;

    // 0x141e7ef10: shr r10, cl
    r10 = t318;

    // 0x141e7ef13: xor rdi, rsi
    rdi = t319;

    // 0x141e7ef16: imul rdi, rax
    rdi = t320;

    // 0x141e7ef1a: xor r10, r9
    r10 = t321;

    // 0x141e7ef1d: imul r10, r8
    r10 = t322;

    // 0x141e7ef21: xor r10, rdi
    r10 = t323;

    // 0x141e7ef2e: xor rax, r10
    rax = t324;

    // 0x141e7ef31: mov r10, rax
    r10 = v7670;

    // 0x141e7ef45: mov rsi, r14
    rsi = v7559;

    // 0x141e7ef48: xor rsi, rax
    rsi = t325;

    // 0x141e7ef4b: imul rsi, rax
    rsi = t326;

    // 0x141e7ef4f: mov rcx, rsi
    rcx = v7701;

    // 0x141e7ef52: shr rcx, 0x3c
    rcx = t327;

    // 0x141e7ef56: mov r8, rsi
    r8 = v7701;

    // 0x141e7ef59: shr r8, 0x20
    r8 = t328;

    // 0x141e7ef5d: shr r8, cl
    r8 = t329;

    // 0x141e7ef60: xor r8, rsi
    r8 = t330;

    // 0x141e7ef63: imul r8, rax
    r8 = t331;

    // 0x141e7ef67: xor r8, rdi
    r8 = t332;

    // 0x141e7ef74: xor rax, r8
    rax = t333;

    // 0x141e7ef77: mov rdx, rax
    rdx = v7750;

    // 0x141e7ef88: mov r15, qword ptr [rbp - 0x38]
    r15 = v4659;

    // 0x141e7ef8f: lea rax, [r12 + r11]
    rax = v7424;

    // 0x141e7ef9a: lea r9, [rax + rbx]
    r9 = t334;

    // 0x141e7efa8: sub rsi, r9
    rsi = t335;

    // 0x141e7efb6: mov rcx, r10
    rcx = v7677;

    // 0x141e7efb9: or rcx, rdx
    rcx = t336;

    // 0x141e7efbc: sete r8b
    r8 = t337;

    // 0x141e7efca: mov rdx, r14
    rdx = v7559;

    // 0x141e7efcd: xor rdx, r10
    rdx = t338;

    // 0x141e7efd0: imul rdx, r10
    rdx = t339;

    // 0x141e7efd4: mov rcx, rdx
    rcx = v7849;

    // 0x141e7efd7: shr rcx, 0x3c
    rcx = t340;

    // 0x141e7efdb: mov rax, rdx
    rax = v7849;

    // 0x141e7efde: shr rax, 0x20
    rax = t341;

    // 0x141e7efe2: shr rax, cl
    rax = t342;

    // 0x141e7efe5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6452;

    // 0x141e7efe9: mov r13, qword ptr [rbp - 0x10]
    r13 = v6859;

    // 0x141e7efed: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6627;

    // 0x141e7eff9: xor rax, rdx
    rax = t343;

    // 0x141e7effc: imul rax, r10
    rax = t344;

    // 0x141e7f000: and r8b, r15b
    r8 = t345;

    // 0x141e7f003: mov r10, r15
    r10 = v7776;

    // 0x141e7f006: xor rax, rdi
    rax = t346;

    // 0x141e7f015: xor r13, rax
    r13 = t347;

    // 0x141e7f018: sete cl
    rcx = t348;

    // 0x141e7f021: mov r15, rcx
    r15 = v7942;

    // 0x141e7f02e: mov rdx, r14
    rdx = v7559;

    // 0x141e7f031: xor rdx, rax
    rdx = t349;

    // 0x141e7f034: imul rdx, rax
    rdx = t350;

    // 0x141e7f038: mov rcx, rdx
    rcx = v7962;

    // 0x141e7f03b: shr rcx, 0x3c
    rcx = t351;

    // 0x141e7f03f: mov r8, rdx
    r8 = v7962;

    // 0x141e7f042: shr r8, 0x20
    r8 = t352;

    // 0x141e7f046: shr r8, cl
    r8 = t353;

    // 0x141e7f049: xor r8, rdx
    r8 = t354;

    // 0x141e7f04c: imul r8, rax
    r8 = t355;

    // 0x141e7f050: xor r8, rdi
    r8 = t356;

    // 0x141e7f053: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7161;

    // 0x141e7f057: sub r8, rdi
    r8 = t357;

    // 0x141e7f05a: sub r8, r12
    r8 = t358;

    // 0x141e7f05d: sub r8, r11
    r8 = v8019;

    // 0x141e7f060: sub r8, rsi
    r8 = v8027;

    // 0x141e7f06d: add rax, r8
    rax = t359;

    // 0x141e7f070: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5555;

    // 0x141e7f074: and dl, r10b
    rdx = t360;

    // 0x141e7f07b: mov rbx, r15
    rbx = v7949;

    // 0x141e7f07e: add r9, rsi
    r9 = v7798;

    // 0x141e7f081: add r9, rax
    r9 = v8068;

    // 0x141e7f08e: sub rcx, r9
    rcx = t361;

    // 0x141e7f091: mov r12, rdi
    r12 = v8009;

    // 0x141e7f094: add r12, qword ptr [rbp - 0xe8]
    r12 = t362;

    // 0x141e7f09b: add r12, qword ptr [rbp - 0xf0]
    r12 = t363;

    // 0x141e7f0a2: add r12, rsi
    r12 = v8104;

    // 0x141e7f0a5: add r12, rax
    r12 = v8112;

    // 0x141e7f0af: mov r8, rax
    r8 = v8128;

    // 0x141e7f0bc: add r12, rax
    r12 = t364;

    // 0x141e7f0bf: add r12, rcx
    r12 = v8138;

    // 0x141e7f0d4: mov r10, qword ptr [rbp - 0x88]
    r10 = v3314;

    // 0x141e7f0db: imul rdx, r10
    rdx = t365;

    // 0x141e7f0df: mov rax, qword ptr [rbp - 0x28]
    rax = v3232;

    // 0x141e7f0e3: or rax, qword ptr [rbp - 0x30]
    rax = t366;

    // 0x141e7f0eb: imul rax, r10
    rax = t367;

    // 0x141e7f0f9: mov r9, rax
    r9 = v8195;

    // 0x141e7f0fc: imul r9, rdi
    r9 = t368;

    // 0x141e7f100: add r9, rdx
    r9 = t369;

    // 0x141e7f103: imul rax, rcx
    rax = t370;

    // 0x141e7f10b: imul rsi, r10
    rsi = t371;

    // 0x141e7f10f: imul r10, rdi
    r10 = t372;

    // 0x141e7f113: add rsi, rax
    rsi = t373;

    // 0x141e7f116: lea r15, [rsi + r14]
    r15 = t374;

    // 0x141e7f11a: mov r11, qword ptr [rbp - 0x78]
    r11 = v7396;

    // 0x141e7f11e: imul r15, r11
    r15 = v8237;

    // 0x141e7f122: sub rax, r15
    rax = t375;

    // 0x141e7f125: add rax, r10
    rax = t376;

    // 0x141e7f128: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4977;

    // 0x141e7f134: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5588;

    // 0x141e7f13b: shr rdx, cl
    rdx = t377;

    // 0x141e7f13e: sub rsi, r15
    rsi = t378;

    // 0x141e7f141: add rsi, rdx
    rsi = t379;

    // 0x141e7f144: add r15, r9
    r15 = t380;

    // 0x141e7f147: mov rcx, rax
    rcx = v8253;

    // 0x141e7f14a: mov r10, qword ptr [rbp - 0x20]
    r10 = v7484;

    // 0x141e7f152: sub rsi, rcx
    rsi = v8297;

    // 0x141e7f155: sub rax, rcx
    rax = v8253;

    // 0x141e7f158: add r15, rcx
    r15 = v8305;

    // 0x141e7f15b: mov r12, rbx
    r12 = v8066;

    // 0x141e7f162: mov rcx, rbx
    rcx = v8066;

    // 0x141e7f165: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7810;

    // 0x141e7f169: or rcx, rbx
    rcx = v8360;

    // 0x141e7f174: sub rax, rsi
    rax = v8329;

    // 0x141e7f177: add r15, rsi
    r15 = v8337;

    // 0x141e7f17a: mov r9, r8
    r9 = v8134;

    // 0x141e7f181: add r15, rax
    r15 = v8392;

    // 0x141e7f184: or r13, qword ptr [rbp - 0xf8]
    r13 = t381;

    // 0x141e7f18b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3327;

    // 0x141e7f192: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3409;

    // 0x141e7f199: sub rdx, rsi
    rdx = t382;

    // 0x141e7f19e: mov r8, rdi
    r8 = v8261;

    // 0x141e7f1aa: or r13, qword ptr [rbp - 0x100]
    r13 = t383;

    // 0x141e7f1b1: setne cl
    rcx = t384;

    // 0x141e7f1b4: or cl, dil
    rcx = t385;

    // 0x141e7f1b7: and cl, al
    rcx = t386;

    // 0x141e7f1bc: mov r14, r9
    r14 = v8400;

    // 0x141e7f1c3: or al, cl
    rax = t386;

    // 0x141e7f1c5: movzx ecx, al
    rcx = t387;

    // 0x141e7f1cf: mov rax, rdx
    rax = v8425;

    // 0x141e7f1d2: imul rax, rcx
    rax = t388;

    // 0x141e7f1d6: add rax, rsi
    rax = t389;

    // 0x141e7f1ea: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4025;

    // 0x141e7f1f1: imul rax, rcx
    rax = t390;

    // 0x141e7f1ff: imul r9, rcx
    r9 = t391;

    // 0x141e7f203: add r9, qword ptr [rbp - 0x90]
    r9 = t392;

    // 0x141e7f20a: mov rdi, r11
    rdi = v8239;

    // 0x141e7f20d: mov r13, r11
    r13 = v8239;

    // 0x141e7f210: or rdi, rbx
    rdi = v8555;

    // 0x141e7f213: or rdi, r10
    rdi = v8559;

    // 0x141e7f216: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3001;

    // 0x141e7f21d: or rcx, qword ptr [rbp - 0xd8]
    rcx = t393;

    // 0x141e7f224: or rcx, qword ptr [rbp - 0xe0]
    rcx = t394;

    // 0x141e7f22b: or rcx, r12
    rcx = v8582;

    // 0x141e7f22e: or rcx, rdi
    rcx = t395;

    // 0x141e7f231: or rcx, r14
    rcx = v8596;

    // 0x141e7f234: imul r9, rcx
    r9 = t396;

    // 0x141e7f238: add r9, rax
    r9 = t397;

    // 0x141e7f255: xor rdx, qword ptr [rbp - 0x40]
    rdx = t398;

    // 0x141e7f263: imul rax, rdx
    rax = t399;

    // 0x141e7f271: imul r10, rdx
    r10 = t400;

    // 0x141e7f275: add r10, qword ptr [rbp - 0xc8]
    r10 = t401;

    // 0x141e7f27c: imul r10, rcx
    r10 = t402;

    // 0x141e7f280: add r10, rax
    r10 = t403;

    // 0x141e7f283: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5588;

    // 0x141e7f28a: mov edx, r8d
    rdx = t404;

    // 0x141e7f292: and edx, ebx
    rdx = t405;

    // 0x141e7f294: mov rcx, r8
    rcx = v8680;

    // 0x141e7f297: shr rcx, 0x19
    rcx = t406;

    // 0x141e7f2a0: mov r11d, ecx
    r11 = t407;

    // 0x141e7f2a3: or r11d, eax
    r11 = t408;

    // 0x141e7f2a6: lea r12d, [r8 - 1]
    r12 = t409;

    // 0x141e7f2aa: and r12d, ebx
    r12 = t410;

    // 0x141e7f2b2: setne sil
    rsi = t411;

    // 0x141e7f2bc: seta r14b
    r14 = t412;

    // 0x141e7f2c0: add ecx, esi
    rcx = t413;

    // 0x141e7f2c2: lea r12d, [rcx + rax]
    r12 = t414;

    // 0x141e7f2c6: mov edx, r12d
    rdx = t414;

    // 0x141e7f2c9: and edx, ebx
    rdx = t415;

    // 0x141e7f2cb: sub r12d, r11d
    r12 = t416;

    // 0x141e7f2ce: sub r12d, r14d
    r12 = t417;

    // 0x141e7f2d1: and ebx, r12d
    rbx = t418;

    // 0x141e7f2d4: shl r12, 0x19
    r12 = t419;

    // 0x141e7f2d8: and r8d, 0x1ffffff
    r8 = t420;

    // 0x141e7f2df: or r8, r12
    r8 = t421;

    // 0x141e7f2e7: setb r12b
    r12 = t422;

    // 0x141e7f2f3: sete al
    rax = t423;

    // 0x141e7f2f6: and eax, esi
    rax = t424;

    // 0x141e7f2f8: or eax, r12d
    rax = t425;

    // 0x141e7f2fb: add r11d, r14d
    r11 = t426;

    // 0x141e7f2fe: neg r11d
    r11 = t427;

    // 0x141e7f30a: sete cl
    rcx = t428;

    // 0x141e7f30d: and ecx, r14d
    rcx = t429;

    // 0x141e7f314: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x141e7f31b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8146;

    // 0x141e7f328: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8514;

    // 0x141e7f339: seta sil
    rsi = t430;

    // 0x141e7f342: or esi, ecx
    rsi = t431;

    // 0x141e7f344: sub eax, esi
    rax = t432;

    // 0x141e7f350: and rcx, r8
    rcx = t433;

    // 0x141e7f353: shl rax, 0x32
    rax = t434;

    // 0x141e7f357: or rcx, rax
    rcx = t435;

    // 0x141e7f35a: mov rax, qword ptr [rbp - 0x150]
    rax = v3381;

    // 0x141e7f361: sub rax, rcx
    rax = t436;

    // 0x141e7f364: mov r15, qword ptr [rbp - 0x88]
    r15 = v8495;

    // 0x141e7f36b: imul rax, r15
    rax = t437;

    // 0x141e7f36f: add rax, rcx
    rax = t438;

    // 0x141e7f384: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t439;

    // 0x141e7f38c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3001;

    // 0x141e7f393: or r8, r13
    r8 = t440;

    // 0x141e7f396: or r8, qword ptr [rbp - 0xd8]
    r8 = t441;

    // 0x141e7f39d: or r8, qword ptr [rbp - 0x20]
    r8 = v9091;

    // 0x141e7f3a1: or r8, qword ptr [rbp - 0xe0]
    r8 = t442;

    // 0x141e7f3b2: mov rax, qword ptr [rbp - 0x60]
    rax = v4977;

    // 0x141e7f3b9: add r9, qword ptr [rbp - 0x138]
    r9 = t443;

    // 0x141e7f3da: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3396;

    // 0x141e7f3de: xor rax, rbx
    rax = t444;

    // 0x141e7f3eb: imul rcx, rax
    rcx = t445;

    // 0x141e7f3ef: mov r11, qword ptr [rbp - 0x160]
    r11 = v2805;

    // 0x141e7f3f6: lea rsi, [rcx + r11]
    rsi = t446;

    // 0x141e7f3fa: imul rsi, r8
    rsi = t447;

    // 0x141e7f3fe: mov r14, qword ptr [rbp - 0x140]
    r14 = v3586;

    // 0x141e7f405: imul r8, r14
    r8 = t448;

    // 0x141e7f409: sub r9, r8
    r9 = t449;

    // 0x141e7f416: add r10, r9
    r10 = t450;

    // 0x141e7f419: add rdx, r8
    rdx = t451;

    // 0x141e7f41c: sub r14, r8
    r14 = t452;

    // 0x141e7f41f: mov r9, qword ptr [rbp - 0x38]
    r9 = v8362;

    // 0x141e7f427: add rdx, r10
    rdx = v9197;

    // 0x141e7f42a: sub r14, r10
    r14 = v9205;

    // 0x141e7f42d: mov r10, qword ptr [rbp - 0x58]
    r10 = v8400;

    // 0x141e7f435: add r14, rdx
    r14 = v9219;

    // 0x141e7f440: mov rdx, rbx
    rdx = v9150;

    // 0x141e7f443: sub rdx, qword ptr [rbp - 0x148]
    rdx = t453;

    // 0x141e7f454: add r8, rdx
    r8 = t454;

    // 0x141e7f457: or rdi, qword ptr [rbp - 0x10]
    rdi = t455;

    // 0x141e7f45b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8066;

    // 0x141e7f45f: or rdi, rbx
    rdi = v9280;

    // 0x141e7f462: or rdi, r10
    rdi = v9289;

    // 0x141e7f465: imul rdi, r8
    rdi = t456;

    // 0x141e7f469: add rdi, qword ptr [rbp - 0x130]
    rdi = t457;

    // 0x141e7f482: imul rdx, rax
    rdx = t458;

    // 0x141e7f490: imul rax, r11
    rax = t459;

    // 0x141e7f494: add rax, rcx
    rax = t460;

    // 0x141e7f497: add rdx, rsi
    rdx = t461;

    // 0x141e7f49a: sub rax, rsi
    rax = t462;

    // 0x141e7f49d: mov rcx, r9
    rcx = v9213;

    // 0x141e7f4a0: or rcx, r10
    rcx = v9235;

    // 0x141e7f4a7: add rcx, rdx
    rcx = v9346;

    // 0x141e7f4b2: mov rax, qword ptr [rbp - 0xc0]
    rax = v3422;

    // 0x141e7f4b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5059;

    // 0x141e7f4c0: sub rax, rcx
    rax = t463;

    // 0x141e7f4c3: imul rax, r15
    rax = t464;

    // 0x141e7f4c7: add rax, rcx
    rax = t465;

    // 0x141e7f4d2: mov rax, qword ptr [rbp - 0x158]
    rax = v3435;

    // 0x141e7f4d9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5759;

    // 0x141e7f4e0: sub rax, rcx
    rax = v9429;

    // 0x141e7f4e3: imul rax, r15
    rax = t466;

    // 0x141e7f4e7: add rax, rcx
    rax = v9441;

    // 0x141e7f4fc: add rax, qword ptr [rbp - 0x70]
    rax = t467;

    // 0x141e7f500: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7002;

    // 0x141e7f504: imul rax, rdi
    rax = t468;

    // 0x141e7f508: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7073;

    // 0x141e7f50c: sub rdx, rax
    rdx = t469;

    // 0x141e7f519: add rcx, rdx
    rcx = t470;

    // 0x141e7f51c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3232;

    // 0x141e7f520: imul rcx, rsi
    rcx = t471;

    // 0x141e7f524: add rcx, rax
    rcx = t472;

    // 0x141e7f531: sub rax, rcx
    rax = t473;

    // 0x141e7f534: add rcx, qword ptr [rbp - 0xe8]
    rcx = t474;

    // 0x141e7f545: add rdx, rcx
    rdx = t475;

    // 0x141e7f54c: add rdx, rax
    rdx = v9534;

    // 0x141e7f561: imul rax, rdi
    rax = t476;

    // 0x141e7f56f: imul rdx, rdi
    rdx = t477;

    // 0x141e7f57d: add rcx, rdx
    rcx = t478;

    // 0x141e7f580: imul rcx, rsi
    rcx = t479;

    // 0x141e7f584: sub rdx, rcx
    rdx = t480;

    // 0x141e7f591: add rsi, rdx
    rsi = t481;

    // 0x141e7f594: imul rsi, r13
    rsi = v9601;

    // 0x141e7f598: sub rdx, rsi
    rdx = t482;

    // 0x141e7f5a5: add rdi, rdx
    rdi = t483;

    // 0x141e7f5ad: sub rdx, rdi
    rdx = v9613;

    // 0x141e7f5ba: add r8, rdx
    r8 = t484;

    // 0x141e7f5c2: sub rdx, r8
    rdx = v9635;

    // 0x141e7f5cf: add r9, rdx
    r9 = t485;

    // 0x141e7f5d6: sub rdx, r9
    rdx = v9657;

    // 0x141e7f5e3: add rdx, r11
    rdx = t486;

    // 0x141e7f5e6: add rdx, 0x1c321
    rdx = t487;

    // 0x141e7f5f1: add rax, qword ptr [rbp - 0x98]
    rax = t488;

    // 0x141e7f5f8: add rax, rcx
    rax = t489;

    // 0x141e7f5fb: add rax, rsi
    rax = t490;

    // 0x141e7f5fe: add rax, rdi
    rax = v9725;

    // 0x141e7f601: add rax, r8
    rax = v9733;

    // 0x141e7f604: add rax, r9
    rax = v9741;

    // 0x141e7f607: add rax, rdx
    rax = v9749;

    // 0x141e7f614: add rcx, rax
    rcx = t491;

    // 0x141e7f617: add rcx, qword ptr [rbp - 0x18]
    rcx = t492;

    // 0x141e7f622: pop rbp
    rbp = v2057;

    // 0x140488552: mov rsp, r12
    rsp = v8938;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8406;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8964;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8614;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8672;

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
    r9 = v9057;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9241;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9307;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9375;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9410;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9445;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140488562: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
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
    *(uint8_t*)0x7fff001fee77 = t500;
    *(uint8_t*)0x7fff001fee76 = t501;
    *(uint8_t*)0x7fff001fee75 = t502;
    *(uint8_t*)0x7fff001fee74 = t503;
    *(uint8_t*)0x7fff001fee73 = t504;
    *(uint8_t*)0x7fff001fee72 = t505;
    *(uint8_t*)0x7fff001fee71 = t506;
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
    *(uint8_t*)0x7fff001fee97 = t507;
    *(uint8_t*)0x7fff001fee96 = t508;
    *(uint8_t*)0x7fff001fee95 = t509;
    *(uint8_t*)0x7fff001fee94 = t510;
    *(uint8_t*)0x7fff001fee93 = t511;
    *(uint8_t*)0x7fff001fee92 = t512;
    *(uint8_t*)0x7fff001fee91 = t513;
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
    *(uint8_t*)0x7fff001feecf = t514;
    *(uint8_t*)0x7fff001feece = t515;
    *(uint8_t*)0x7fff001feecd = t516;
    *(uint8_t*)0x7fff001feecc = t517;
    *(uint8_t*)0x7fff001feecb = t518;
    *(uint8_t*)0x7fff001feeca = t519;
    *(uint8_t*)0x7fff001feec9 = t520;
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
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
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
    *(uint8_t*)0x7fff001fef2f = t528;
    *(uint8_t*)0x7fff001fef2e = t529;
    *(uint8_t*)0x7fff001fef2d = t530;
    *(uint8_t*)0x7fff001fef2c = t531;
    *(uint8_t*)0x7fff001fef2b = t532;
    *(uint8_t*)0x7fff001fef2a = t533;
    *(uint8_t*)0x7fff001fef29 = t534;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t535;
    *(uint8_t*)0x7fff001fef3e = t536;
    *(uint8_t*)0x7fff001fef3d = t537;
    *(uint8_t*)0x7fff001fef3c = t538;
    *(uint8_t*)0x7fff001fef3b = t539;
    *(uint8_t*)0x7fff001fef3a = t540;
    *(uint8_t*)0x7fff001fef39 = t541;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t542;
    *(uint8_t*)0x7fff001fef46 = t543;
    *(uint8_t*)0x7fff001fef45 = t544;
    *(uint8_t*)0x7fff001fef44 = t545;
    *(uint8_t*)0x7fff001fef43 = t546;
    *(uint8_t*)0x7fff001fef42 = t547;
    *(uint8_t*)0x7fff001fef41 = t548;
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
    *(uint8_t*)0x7fff001fef67 = t549;
    *(uint8_t*)0x7fff001fef66 = t550;
    *(uint8_t*)0x7fff001fef65 = t551;
    *(uint8_t*)0x7fff001fef64 = t552;
    *(uint8_t*)0x7fff001fef63 = t553;
    *(uint8_t*)0x7fff001fef62 = t554;
    *(uint8_t*)0x7fff001fef61 = t555;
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
    *(uint8_t*)0x7fff001fef97 = t556;
    *(uint8_t*)0x7fff001fef96 = t557;
    *(uint8_t*)0x7fff001fef95 = t558;
    *(uint8_t*)0x7fff001fef94 = t559;
    *(uint8_t*)0x7fff001fef93 = t560;
    *(uint8_t*)0x7fff001fef92 = t561;
    *(uint8_t*)0x7fff001fef91 = t562;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t563;
    *(uint8_t*)0x7fff001fef9e = t564;
    *(uint8_t*)0x7fff001fef9d = t565;
    *(uint8_t*)0x7fff001fef9c = t566;
    *(uint8_t*)0x7fff001fef9b = t567;
    *(uint8_t*)0x7fff001fef9a = t568;
    *(uint8_t*)0x7fff001fef99 = t569;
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
    *(uint8_t*)0x7fff001fefb7 = t570;
    *(uint8_t*)0x7fff001fefb6 = t571;
    *(uint8_t*)0x7fff001fefb5 = t572;
    *(uint8_t*)0x7fff001fefb4 = t573;
    *(uint8_t*)0x7fff001fefb3 = t574;
    *(uint8_t*)0x7fff001fefb2 = t575;
    *(uint8_t*)0x7fff001fefb1 = t576;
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

    // 0x1403ac239: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427e8144: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427e8155: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e7dfc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t549;
    *(uint8_t*)0x7fff001fee36 = t550;
    *(uint8_t*)0x7fff001fee35 = t551;
    *(uint8_t*)0x7fff001fee34 = t552;
    *(uint8_t*)0x7fff001fee33 = t553;
    *(uint8_t*)0x7fff001fee32 = t554;
    *(uint8_t*)0x7fff001fee31 = t555;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e7dfd3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141e7dfdf: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t577;
    *(uint8_t*)0x7fff001fecd6 = t578;
    *(uint8_t*)0x7fff001fecd5 = t579;
    *(uint8_t*)0x7fff001fecd4 = t580;
    *(uint8_t*)0x7fff001fecd3 = t581;
    *(uint8_t*)0x7fff001fecd2 = t582;
    *(uint8_t*)0x7fff001fecd1 = t583;
    *(uint64_t*)0x7fff001fecd0 = v2805;

    // 0x141e7e002: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x141e7e016: movzx ecx, cl
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x141e7e08c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3001;

    // 0x141e7e09d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v2876;

    // 0x141e7e0c6: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t593;
    *(uint8_t*)0x7fff001fedb6 = t594;
    *(uint8_t*)0x7fff001fedb5 = t595;
    *(uint8_t*)0x7fff001fedb4 = t596;
    *(uint8_t*)0x7fff001fedb3 = t597;
    *(uint8_t*)0x7fff001fedb2 = t598;
    *(uint8_t*)0x7fff001fedb1 = t599;
    *(uint64_t*)0x7fff001fedb0 = v2963;

    // 0x141e7e0dc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3110;

    // 0x141e7e126: cmp rdi, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x141e7e12c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3214;

    // 0x141e7e13b: and ecx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x141e7e13d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t602;
    *(uint8_t*)0x7fff001fee0e = t603;
    *(uint8_t*)0x7fff001fee0d = t604;
    *(uint8_t*)0x7fff001fee0c = t605;
    *(uint8_t*)0x7fff001fee0b = t606;
    *(uint8_t*)0x7fff001fee0a = t607;
    *(uint8_t*)0x7fff001fee09 = t608;
    *(uint64_t*)0x7fff001fee08 = v3232;

    // 0x141e7e151: cmp r13, rax
    *(bytes<0>*)<sym> = 0x17464ddd7ddb2c00;

    // 0x141e7e176: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0xde;
    *(uint8_t*)0x7fff001fed4d = 0x87;
    *(uint8_t*)0x7fff001fed4c = 0xd;
    *(uint8_t*)0x7fff001fed4b = 0xae;
    *(uint8_t*)0x7fff001fed4a = 0x48;
    *(uint8_t*)0x7fff001fed49 = 0x45;
    *(uint64_t*)0x7fff001fed48 = v3301;

    // 0x141e7e182: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t609;
    *(uint8_t*)0x7fff001fedae = t610;
    *(uint8_t*)0x7fff001fedad = t611;
    *(uint8_t*)0x7fff001fedac = t612;
    *(uint8_t*)0x7fff001fedab = t613;
    *(uint8_t*)0x7fff001fedaa = t614;
    *(uint8_t*)0x7fff001feda9 = t615;
    *(uint64_t*)0x7fff001feda8 = v3314;

    // 0x141e7e18e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t616;
    *(uint8_t*)0x7fff001fed96 = t617;
    *(uint8_t*)0x7fff001fed95 = t618;
    *(uint8_t*)0x7fff001fed94 = t619;
    *(uint8_t*)0x7fff001fed93 = t620;
    *(uint8_t*)0x7fff001fed92 = t621;
    *(uint8_t*)0x7fff001fed91 = t622;
    *(uint64_t*)0x7fff001fed90 = v3327;

    // 0x141e7e19a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3340;

    // 0x141e7e1a6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t623;
    *(uint8_t*)0x7fff001fed6e = t624;
    *(uint8_t*)0x7fff001fed6d = t625;
    *(uint8_t*)0x7fff001fed6c = t626;
    *(uint8_t*)0x7fff001fed6b = t627;
    *(uint8_t*)0x7fff001fed6a = t628;
    *(uint8_t*)0x7fff001fed69 = t629;
    *(uint64_t*)0x7fff001fed68 = v3353;

    // 0x141e7e1bd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3368;

    // 0x141e7e1cc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t630;
    *(uint8_t*)0x7fff001fece6 = t631;
    *(uint8_t*)0x7fff001fece5 = t632;
    *(uint8_t*)0x7fff001fece4 = t633;
    *(uint8_t*)0x7fff001fece3 = t634;
    *(uint8_t*)0x7fff001fece2 = t635;
    *(uint8_t*)0x7fff001fece1 = t636;
    *(uint64_t*)0x7fff001fece0 = v3381;

    // 0x141e7e1e3: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t637;
    *(uint8_t*)0x7fff001fedf6 = t638;
    *(uint8_t*)0x7fff001fedf5 = t639;
    *(uint8_t*)0x7fff001fedf4 = t640;
    *(uint8_t*)0x7fff001fedf3 = t641;
    *(uint8_t*)0x7fff001fedf2 = t642;
    *(uint8_t*)0x7fff001fedf1 = t643;
    *(uint64_t*)0x7fff001fedf0 = v3396;

    // 0x141e7e1ef: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t644;
    *(uint8_t*)0x7fff001fed16 = t645;
    *(uint8_t*)0x7fff001fed15 = t646;
    *(uint8_t*)0x7fff001fed14 = t647;
    *(uint8_t*)0x7fff001fed13 = t648;
    *(uint8_t*)0x7fff001fed12 = t649;
    *(uint8_t*)0x7fff001fed11 = t650;
    *(uint64_t*)0x7fff001fed10 = v3409;

    // 0x141e7e1fe: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t651;
    *(uint8_t*)0x7fff001fed76 = t652;
    *(uint8_t*)0x7fff001fed75 = t653;
    *(uint8_t*)0x7fff001fed74 = t654;
    *(uint8_t*)0x7fff001fed73 = t655;
    *(uint8_t*)0x7fff001fed72 = t656;
    *(uint8_t*)0x7fff001fed71 = t657;
    *(uint64_t*)0x7fff001fed70 = v3422;

    // 0x141e7e20d: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t658;
    *(uint8_t*)0x7fff001fecde = t659;
    *(uint8_t*)0x7fff001fecdd = t660;
    *(uint8_t*)0x7fff001fecdc = t661;
    *(uint8_t*)0x7fff001fecdb = t662;
    *(uint8_t*)0x7fff001fecda = t663;
    *(uint8_t*)0x7fff001fecd9 = t664;
    *(uint64_t*)0x7fff001fecd8 = v3435;

    // 0x141e7e21c: mov qword ptr [rax + rdx], r9
    *(uint8_t*)0x7fff001feccf = t665;
    *(uint8_t*)0x7fff001fecce = t666;
    *(uint8_t*)0x7fff001feccd = t667;
    *(uint8_t*)0x7fff001feccc = t668;
    *(uint8_t*)0x7fff001feccb = t669;
    *(uint8_t*)0x7fff001fecca = t670;
    *(uint8_t*)0x7fff001fecc9 = t671;
    *(uint64_t*)0x7fff001fecc8 = v3394;

    // 0x141e7e258: mov r10d, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x141e7e25b: and r10d, 0x3ff8000
    *(bytes<0>*)<sym> = t673;

    // 0x141e7e269: shl eax, 0xb
    *(bytes<0>*)<sym> = t674;

    // 0x141e7e26c: shr r10d, 0xf
    *(bytes<0>*)<sym> = t675;

    // 0x141e7e270: or r10d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x141e7e276: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t677;
    *(uint8_t*)0x7fff001fed86 = t678;
    *(uint8_t*)0x7fff001fed85 = t679;
    *(uint8_t*)0x7fff001fed84 = t680;
    *(uint8_t*)0x7fff001fed83 = t681;
    *(uint8_t*)0x7fff001fed82 = t682;
    *(uint8_t*)0x7fff001fed81 = t683;
    *(uint64_t*)0x7fff001fed80 = v3551;

    // 0x141e7e28b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t684;
    *(uint8_t*)0x7fff001fecfe = t685;
    *(uint8_t*)0x7fff001fecfd = t686;
    *(uint8_t*)0x7fff001fecfc = t687;
    *(uint8_t*)0x7fff001fecfb = t688;
    *(uint8_t*)0x7fff001fecfa = t689;
    *(uint8_t*)0x7fff001fecf9 = t690;
    *(uint64_t*)0x7fff001fecf8 = v3571;

    // 0x141e7e295: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t691;
    *(uint8_t*)0x7fff001fecf6 = t692;
    *(uint8_t*)0x7fff001fecf5 = t693;
    *(uint8_t*)0x7fff001fecf4 = t694;
    *(uint8_t*)0x7fff001fecf3 = t695;
    *(uint8_t*)0x7fff001fecf2 = t696;
    *(uint8_t*)0x7fff001fecf1 = t697;
    *(uint64_t*)0x7fff001fecf0 = v3586;

    // 0x141e7e2ab: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141e7e2b2: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3285;

    // 0x141e7e2bf: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3271;

    // 0x141e7e2d4: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xbe;
    *(uint8_t*)0x7fff001fecee = 0xd9;
    *(uint8_t*)0x7fff001feced = 0x32;
    *(uint8_t*)0x7fff001fecec = 0xe1;
    *(uint8_t*)0x7fff001feceb = 0x20;
    *(uint8_t*)0x7fff001fecea = 0x39;
    *(uint8_t*)0x7fff001fece9 = 0x7e;
    *(uint64_t*)0x7fff001fece8 = v3678;

    // 0x141e7e2f6: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t698;
    *(uint8_t*)0x7fff001fedbe = t699;
    *(uint8_t*)0x7fff001fedbd = t700;
    *(uint8_t*)0x7fff001fedbc = t701;
    *(uint8_t*)0x7fff001fedbb = t702;
    *(uint8_t*)0x7fff001fedba = t703;
    *(uint8_t*)0x7fff001fedb9 = t704;
    *(uint64_t*)0x7fff001fedb8 = v3366;

    // 0x141e7e2fa: mov eax, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x141e7e2fd: and eax, 0x1fff
    *(bytes<0>*)<sym> = t705;

    // 0x141e7e302: shl eax, 0xb
    *(bytes<0>*)<sym> = t706;

    // 0x141e7e305: mov edx, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x141e7e308: shl edx, 0xb
    *(bytes<0>*)<sym> = t707;

    // 0x141e7e30b: and edx, 0x3000000
    *(bytes<0>*)<sym> = t708;

    // 0x141e7e311: or edx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x141e7e323: shr ebx, 1
    *(bytes<0>*)<sym> = t710;

    // 0x141e7e325: cmp edx, eax
    *(bytes<0>*)<sym> = t711;

    // 0x141e7e327: adc r10d, 0
    *(bytes<0>*)<sym> = t712;

    // 0x141e7e32e: shl r8d, 0x19
    *(bytes<0>*)<sym> = t713;

    // 0x141e7e332: or r8d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x141e7e338: lea ebx, [r8 + rdi]
    *(bytes<0>*)<sym> = t715;

    // 0x141e7e33c: and r8d, edi
    *(bytes<0>*)<sym> = t716;

    // 0x141e7e341: sub ebx, r8d
    *(bytes<0>*)<sym> = t717;

    // 0x141e7e356: and eax, 0x7fffc00
    *(bytes<0>*)<sym> = t718;

    // 0x141e7e360: and edx, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x141e7e362: and edi, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x141e7e36b: shr r10d, 2
    *(bytes<0>*)<sym> = t721;

    // 0x141e7e375: cmp edx, edi
    *(bytes<0>*)<sym> = t722;

    // 0x141e7e37c: cmp edx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x141e7e385: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x7a;
    *(uint8_t*)0x7fff001fed06 = 0x9;
    *(uint8_t*)0x7fff001fed05 = 0xb9;
    *(uint8_t*)0x7fff001fed04 = 0x5a;
    *(uint8_t*)0x7fff001fed03 = 0x25;
    *(uint8_t*)0x7fff001fed02 = 0x49;
    *(uint8_t*)0x7fff001fed01 = 0x7a;
    *(uint64_t*)0x7fff001fed00 = v3698;

    // 0x141e7e38c: mov qword ptr [r12 + r9], rsi
    *(uint64_t*)0x7fff001fecc8 = v3698;

    // 0x141e7e390: sub r10d, r15d
    *(bytes<0>*)<sym> = t724;

    // 0x141e7e3a7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t725;
    *(uint8_t*)0x7fff001fed1e = t726;
    *(uint8_t*)0x7fff001fed1d = t727;
    *(uint8_t*)0x7fff001fed1c = t728;
    *(uint8_t*)0x7fff001fed1b = t729;
    *(uint8_t*)0x7fff001fed1a = t730;
    *(uint8_t*)0x7fff001fed19 = t731;
    *(uint64_t*)0x7fff001fed18 = v4025;

    // 0x141e7e3ae: mov qword ptr [r14 + r11], rcx
    *(uint8_t*)0x7fff001feccf = t725;
    *(uint8_t*)0x7fff001fecce = t726;
    *(uint8_t*)0x7fff001feccd = t727;
    *(uint8_t*)0x7fff001feccc = t728;
    *(uint8_t*)0x7fff001feccb = t729;
    *(uint8_t*)0x7fff001fecca = t730;
    *(uint8_t*)0x7fff001fecc9 = t731;
    *(uint64_t*)0x7fff001fecc8 = v4025;

    // 0x141e7e3d9: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fecc8 = v3976;

    // 0x141e7e430: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t732;
    *(uint8_t*)0x7fff001fecce = t733;
    *(uint8_t*)0x7fff001feccd = t734;
    *(uint8_t*)0x7fff001feccc = t735;
    *(uint8_t*)0x7fff001feccb = t736;
    *(uint8_t*)0x7fff001fecca = t737;
    *(uint8_t*)0x7fff001fecc9 = t738;
    *(uint64_t*)0x7fff001fecc8 = v4185;

    // 0x141e7e47f: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t739;
    *(uint8_t*)0x7fff001fecce = t740;
    *(uint8_t*)0x7fff001feccd = t741;
    *(uint8_t*)0x7fff001feccc = t742;
    *(uint8_t*)0x7fff001feccb = t743;
    *(uint8_t*)0x7fff001fecca = t744;
    *(uint8_t*)0x7fff001fecc9 = t745;
    *(uint64_t*)0x7fff001fecc8 = v4275;

    // 0x141e7e4ce: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t746;
    *(uint8_t*)0x7fff001fecce = t747;
    *(uint8_t*)0x7fff001feccd = t748;
    *(uint8_t*)0x7fff001feccc = t749;
    *(uint8_t*)0x7fff001feccb = t750;
    *(uint8_t*)0x7fff001fecca = t751;
    *(uint8_t*)0x7fff001fecc9 = t752;
    *(uint64_t*)0x7fff001fecc8 = v4365;

    // 0x141e7e51d: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t753;
    *(uint8_t*)0x7fff001fecce = t754;
    *(uint8_t*)0x7fff001feccd = t755;
    *(uint8_t*)0x7fff001feccc = t756;
    *(uint8_t*)0x7fff001feccb = t757;
    *(uint8_t*)0x7fff001fecca = t758;
    *(uint8_t*)0x7fff001fecc9 = t759;
    *(uint64_t*)0x7fff001fecc8 = v4455;

    // 0x141e7e572: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t760;
    *(uint8_t*)0x7fff001fecce = t761;
    *(uint8_t*)0x7fff001feccd = t762;
    *(uint8_t*)0x7fff001feccc = t763;
    *(uint8_t*)0x7fff001feccb = t764;
    *(uint8_t*)0x7fff001fecca = t765;
    *(uint8_t*)0x7fff001fecc9 = t766;
    *(uint64_t*)0x7fff001fecc8 = v4549;

    // 0x141e7e5bb: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xdf44f198b5ae55c9;

    // 0x141e7e5be: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e7e5ce: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xdf44f198b5ae55ca;

    // 0x141e7e63d: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001feccf = t767;
    *(uint8_t*)0x7fff001fecce = t768;
    *(uint8_t*)0x7fff001feccd = t769;
    *(uint8_t*)0x7fff001feccc = t770;
    *(uint8_t*)0x7fff001feccb = t771;
    *(uint8_t*)0x7fff001fecca = t772;
    *(uint8_t*)0x7fff001fecc9 = t773;
    *(uint64_t*)0x7fff001fecc8 = v4761;

    // 0x141e7e6de: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4659;

    // 0x141e7e6e2: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001feccf = t774;
    *(uint8_t*)0x7fff001fecce = t775;
    *(uint8_t*)0x7fff001feccd = t776;
    *(uint8_t*)0x7fff001feccc = t777;
    *(uint8_t*)0x7fff001feccb = t778;
    *(uint8_t*)0x7fff001fecca = t779;
    *(uint8_t*)0x7fff001fecc9 = t780;
    *(uint64_t*)0x7fff001fecc8 = v4941;

    // 0x141e7e83d: lea edi, [rsi + 3]
    *(bytes<0>*)<sym> = t781;

    // 0x141e7e840: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t782;
    *(uint8_t*)0x7fff001fed26 = t783;
    *(uint8_t*)0x7fff001fed25 = t784;
    *(uint8_t*)0x7fff001fed24 = t785;
    *(uint8_t*)0x7fff001fed23 = t786;
    *(uint8_t*)0x7fff001fed22 = t787;
    *(uint8_t*)0x7fff001fed21 = t788;
    *(uint64_t*)0x7fff001fed20 = v5059;

    // 0x141e7e84d: and edi, r8d
    *(bytes<0>*)<sym> = t789;

    // 0x141e7e853: cmp edi, 3
    *(bytes<0>*)<sym> = t790;

    // 0x141e7e85a: add edx, r8d
    *(bytes<0>*)<sym> = t791;

    // 0x141e7e860: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t792;

    // 0x141e7e86a: and r10d, r8d
    *(bytes<0>*)<sym> = t793;

    // 0x141e7e86d: add r10d, eax
    *(bytes<0>*)<sym> = t794;

    // 0x141e7e870: shr r10d, 0xd
    *(bytes<0>*)<sym> = t795;

    // 0x141e7e874: and r10d, 1
    *(bytes<0>*)<sym> = t796;

    // 0x141e7e884: mov edi, eax
    *(bytes<0>*)<sym> = t797;

    // 0x141e7e8b7: movzx eax, al
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x141e7e8c1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t800;
    *(uint8_t*)0x7fff001fedde = t801;
    *(uint8_t*)0x7fff001feddd = t802;
    *(uint8_t*)0x7fff001feddc = t803;
    *(uint8_t*)0x7fff001feddb = t804;
    *(uint8_t*)0x7fff001fedda = t805;
    *(uint8_t*)0x7fff001fedd9 = t806;
    *(uint64_t*)0x7fff001fedd8 = v5555;

    // 0x141e7e8d4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t807;
    *(uint8_t*)0x7fff001fed8e = t808;
    *(uint8_t*)0x7fff001fed8d = t809;
    *(uint8_t*)0x7fff001fed8c = t810;
    *(uint8_t*)0x7fff001fed8b = t811;
    *(uint8_t*)0x7fff001fed8a = t812;
    *(uint8_t*)0x7fff001fed89 = t813;
    *(uint64_t*)0x7fff001fed88 = v5588;

    // 0x141e7e8e5: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x8a;
    *(uint8_t*)0x7fff001fedd6 = 0x11;
    *(uint8_t*)0x7fff001fedd5 = 0xd3;
    *(uint8_t*)0x7fff001fedd4 = 0x1c;
    *(uint8_t*)0x7fff001fedd3 = 0x65;
    *(uint8_t*)0x7fff001fedd2 = 0xec;
    *(uint8_t*)0x7fff001fedd1 = 0x9b;
    *(uint64_t*)0x7fff001fedd0 = v4977;

    // 0x141e7e937: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t814;
    *(uint8_t*)0x7fff001fedc6 = t815;
    *(uint8_t*)0x7fff001fedc5 = t816;
    *(uint8_t*)0x7fff001fedc4 = t817;
    *(uint8_t*)0x7fff001fedc3 = t818;
    *(uint8_t*)0x7fff001fedc2 = t819;
    *(uint8_t*)0x7fff001fedc1 = t820;
    *(uint64_t*)0x7fff001fedc0 = v5672;

    // 0x141e7e978: lea r11d, [r15 + r9]
    *(bytes<0>*)<sym> = t821;

    // 0x141e7e9a1: and eax, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x141e7e9a3: and r11d, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x141e7e9b8: add ecx, r13d
    *(bytes<0>*)<sym> = t823;

    // 0x141e7e9be: cmp edx, eax
    *(bytes<0>*)<sym> = t824;

    // 0x141e7e9c7: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7e9ce: add ecx, r12d
    *(bytes<0>*)<sym> = t825;

    // 0x141e7e9d3: and edi, ebx
    *(bytes<0>*)<sym> = t826;

    // 0x141e7e9db: and ebx, ecx
    *(bytes<0>*)<sym> = t827;

    // 0x141e7e9eb: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5759;

    // 0x141e7ea05: cmp esi, edi
    *(bytes<0>*)<sym> = t828;

    // 0x141e7ea0a: add r13d, r12d
    *(bytes<0>*)<sym> = t829;

    // 0x141e7ea0f: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t830;

    // 0x141e7ea1a: and esi, r12d
    *(bytes<0>*)<sym> = t831;

    // 0x141e7ea1d: or esi, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x141e7ea21: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7ea2e: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7ea40: add r9d, r15d
    *(bytes<0>*)<sym> = t833;

    // 0x141e7ea43: add r9d, esi
    *(bytes<0>*)<sym> = t834;

    // 0x141e7ea61: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0x7fff001feccf = t835;
    *(uint8_t*)0x7fff001fecce = t836;
    *(uint8_t*)0x7fff001feccd = t837;
    *(uint8_t*)0x7fff001feccc = t838;
    *(uint8_t*)0x7fff001feccb = t839;
    *(uint8_t*)0x7fff001fecca = t840;
    *(uint8_t*)0x7fff001fecc9 = t841;
    *(uint64_t*)0x7fff001fecc8 = v6207;

    // 0x141e7eb3a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t842;
    *(uint8_t*)0x7fff001fedce = t843;
    *(uint8_t*)0x7fff001fedcd = t844;
    *(uint8_t*)0x7fff001fedcc = t845;
    *(uint8_t*)0x7fff001fedcb = t846;
    *(uint8_t*)0x7fff001fedca = t847;
    *(uint8_t*)0x7fff001fedc9 = t848;
    *(uint64_t*)0x7fff001fedc8 = v6452;

    // 0x141e7eb56: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t849;
    *(uint8_t*)0x7fff001fee26 = t850;
    *(uint8_t*)0x7fff001fee25 = t851;
    *(uint8_t*)0x7fff001fee24 = t852;
    *(uint8_t*)0x7fff001fee23 = t853;
    *(uint8_t*)0x7fff001fee22 = t854;
    *(uint8_t*)0x7fff001fee21 = t855;
    *(uint64_t*)0x7fff001fee20 = v6493;

    // 0x141e7ebcd: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t856;
    *(uint8_t*)0x7fff001fed2e = t857;
    *(uint8_t*)0x7fff001fed2d = t858;
    *(uint8_t*)0x7fff001fed2c = t859;
    *(uint8_t*)0x7fff001fed2b = t860;
    *(uint8_t*)0x7fff001fed2a = t861;
    *(uint8_t*)0x7fff001fed29 = t862;
    *(uint64_t*)0x7fff001fed28 = v6627;

    // 0x141e7ec96: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6859;

    // 0x141e7ec9d: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t863;
    *(uint8_t*)0x7fff001fedc6 = t864;
    *(uint8_t*)0x7fff001fedc5 = t865;
    *(uint8_t*)0x7fff001fedc4 = t866;
    *(uint8_t*)0x7fff001fedc3 = t867;
    *(uint8_t*)0x7fff001fedc2 = t868;
    *(uint8_t*)0x7fff001fedc1 = t869;
    *(uint64_t*)0x7fff001fedc0 = v6874;

    // 0x141e7ecdc: mov qword ptr [r11 + rsi], r14
    *(uint8_t*)0x7fff001feccf = t870;
    *(uint8_t*)0x7fff001fecce = t871;
    *(uint8_t*)0x7fff001feccd = t872;
    *(uint8_t*)0x7fff001feccc = t873;
    *(uint8_t*)0x7fff001feccb = t874;
    *(uint8_t*)0x7fff001fecca = t875;
    *(uint8_t*)0x7fff001fecc9 = t876;
    *(uint64_t*)0x7fff001fecc8 = v6850;

    // 0x141e7ecf4: cmp r8, rax
    *(bytes<0>*)<sym> = t877;

    // 0x141e7ecff: and eax, edi
    *(bytes<0>*)<sym> = t878;

    // 0x141e7ed04: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t879;
    *(uint8_t*)0x7fff001fee06 = t880;
    *(uint8_t*)0x7fff001fee05 = t881;
    *(uint8_t*)0x7fff001fee04 = t882;
    *(uint8_t*)0x7fff001fee03 = t883;
    *(uint8_t*)0x7fff001fee02 = t884;
    *(uint8_t*)0x7fff001fee01 = t885;
    *(uint64_t*)0x7fff001fee00 = v7002;

    // 0x141e7ed39: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t886;
    *(uint8_t*)0x7fff001fedb6 = t887;
    *(uint8_t*)0x7fff001fedb5 = t888;
    *(uint8_t*)0x7fff001fedb4 = t889;
    *(uint8_t*)0x7fff001fedb3 = t890;
    *(uint8_t*)0x7fff001fedb2 = t891;
    *(uint8_t*)0x7fff001fedb1 = t892;
    *(uint64_t*)0x7fff001fedb0 = v7073;

    // 0x141e7ee56: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7396;

    // 0x141e7ee9d: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7484;

    // 0x141e7eeae: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t893;
    *(uint8_t*)0x7fff001fee1e = t894;
    *(uint8_t*)0x7fff001fee1d = t895;
    *(uint8_t*)0x7fff001fee1c = t896;
    *(uint8_t*)0x7fff001fee1b = t897;
    *(uint8_t*)0x7fff001fee1a = t898;
    *(uint8_t*)0x7fff001fee19 = t899;
    *(uint64_t*)0x7fff001fee18 = v7161;

    // 0x141e7ef34: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t900;
    *(uint8_t*)0x7fff001fed36 = t901;
    *(uint8_t*)0x7fff001fed35 = t902;
    *(uint8_t*)0x7fff001fed34 = t903;
    *(uint8_t*)0x7fff001fed33 = t904;
    *(uint8_t*)0x7fff001fed32 = t905;
    *(uint8_t*)0x7fff001fed31 = t906;
    *(uint64_t*)0x7fff001fed30 = v7670;

    // 0x141e7ef7a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t907;
    *(uint8_t*)0x7fff001fed3e = t908;
    *(uint8_t*)0x7fff001fed3d = t909;
    *(uint8_t*)0x7fff001fed3c = t910;
    *(uint8_t*)0x7fff001fed3b = t911;
    *(uint8_t*)0x7fff001fed3a = t912;
    *(uint8_t*)0x7fff001fed39 = t913;
    *(uint64_t*)0x7fff001fed38 = v7750;

    // 0x141e7ef93: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t914;
    *(uint8_t*)0x7fff001fed46 = t915;
    *(uint8_t*)0x7fff001fed45 = t916;
    *(uint8_t*)0x7fff001fed44 = t917;
    *(uint8_t*)0x7fff001fed43 = t918;
    *(uint8_t*)0x7fff001fed42 = t919;
    *(uint8_t*)0x7fff001fed41 = t920;
    *(uint64_t*)0x7fff001fed40 = v7785;

    // 0x141e7efae: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7810;

    // 0x141e7eff4: mov qword ptr [r13 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = t921;
    *(uint8_t*)0x7fff001ff00e = t922;
    *(uint8_t*)0x7fff001ff00d = t923;
    *(uint8_t*)0x7fff001ff00c = t924;
    *(uint8_t*)0x7fff001ff00b = t925;
    *(uint8_t*)0x7fff001ff00a = t926;
    *(uint8_t*)0x7fff001ff009 = t927;
    *(uint64_t*)0x7fff001ff008 = v7882;

    // 0x141e7f0c2: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t928;
    *(uint8_t*)0x7fff001fee1e = t929;
    *(uint8_t*)0x7fff001fee1d = t930;
    *(uint8_t*)0x7fff001fee1c = t931;
    *(uint8_t*)0x7fff001fee1b = t932;
    *(uint8_t*)0x7fff001fee1a = t933;
    *(uint8_t*)0x7fff001fee19 = t934;
    *(uint64_t*)0x7fff001fee18 = v8146;

    // 0x141e7f0e7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t935;
    *(uint8_t*)0x7fff001fee26 = t936;
    *(uint8_t*)0x7fff001fee25 = t937;
    *(uint8_t*)0x7fff001fee24 = t938;
    *(uint8_t*)0x7fff001fee23 = t939;
    *(uint8_t*)0x7fff001fee22 = t940;
    *(uint8_t*)0x7fff001fee21 = t941;
    *(uint64_t*)0x7fff001fee20 = v8177;

    // 0x141e7f15e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8066;

    // 0x141e7f16c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8362;

    // 0x141e7f1bf: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8400;

    // 0x141e7f1c5: movzx ecx, al
    *(bytes<0>*)<sym> = t942;
    *(bytes<0>*)<sym> = t943;

    // 0x141e7f1c8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t944;
    *(uint8_t*)0x7fff001fedae = t945;
    *(uint8_t*)0x7fff001fedad = t946;
    *(uint8_t*)0x7fff001fedac = t947;
    *(uint8_t*)0x7fff001fedab = t948;
    *(uint8_t*)0x7fff001fedaa = t949;
    *(uint8_t*)0x7fff001feda9 = t950;
    *(uint64_t*)0x7fff001feda8 = v8495;

    // 0x141e7f1d9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t951;
    *(uint8_t*)0x7fff001fed96 = t952;
    *(uint8_t*)0x7fff001fed95 = t953;
    *(uint8_t*)0x7fff001fed94 = t954;
    *(uint8_t*)0x7fff001fed93 = t955;
    *(uint8_t*)0x7fff001fed92 = t956;
    *(uint8_t*)0x7fff001fed91 = t957;
    *(uint64_t*)0x7fff001fed90 = v8514;

    // 0x141e7f28a: mov edx, r8d
    *(bytes<0>*)<sym> = t958;

    // 0x141e7f292: and edx, ebx
    *(bytes<0>*)<sym> = t959;

    // 0x141e7f2a0: mov r11d, ecx
    *(bytes<0>*)<sym> = t960;

    // 0x141e7f2a3: or r11d, eax
    *(bytes<0>*)<sym> = t961;

    // 0x141e7f2a6: lea r12d, [r8 - 1]
    *(bytes<0>*)<sym> = t962;

    // 0x141e7f2aa: and r12d, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x141e7f2af: cmp r12d, ebx
    *(bytes<0>*)<sym> = t964;

    // 0x141e7f2b9: cmp edx, r12d
    *(bytes<0>*)<sym> = t965;

    // 0x141e7f2c0: add ecx, esi
    *(bytes<0>*)<sym> = t966;

    // 0x141e7f2c2: lea r12d, [rcx + rax]
    *(bytes<0>*)<sym> = t967;

    // 0x141e7f2c9: and edx, ebx
    *(bytes<0>*)<sym> = t968;

    // 0x141e7f2cb: sub r12d, r11d
    *(bytes<0>*)<sym> = t969;

    // 0x141e7f2ce: sub r12d, r14d
    *(bytes<0>*)<sym> = t970;

    // 0x141e7f2d1: and ebx, r12d
    *(bytes<0>*)<sym> = t971;

    // 0x141e7f2d8: and r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t972;

    // 0x141e7f2e5: cmp edx, eax
    *(bytes<0>*)<sym> = t973;

    // 0x141e7f2ed: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t974;

    // 0x141e7f2f6: and eax, esi
    *(bytes<0>*)<sym> = t975;

    // 0x141e7f2f8: or eax, r12d
    *(bytes<0>*)<sym> = t976;

    // 0x141e7f2fb: add r11d, r14d
    *(bytes<0>*)<sym> = t977;

    // 0x141e7f2fe: neg r11d
    *(bytes<0>*)<sym> = t978;

    // 0x141e7f303: test r11d, 0x1800001
    *(bytes<0>*)<sym> = t979;

    // 0x141e7f30d: and ecx, r14d
    *(bytes<0>*)<sym> = t980;

    // 0x141e7f312: cmp ebx, edx
    *(bytes<0>*)<sym> = t981;

    // 0x141e7f31f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t982;
    *(uint8_t*)0x7fff001fee46 = t983;
    *(uint8_t*)0x7fff001fee45 = t984;
    *(uint8_t*)0x7fff001fee44 = t985;
    *(uint8_t*)0x7fff001fee43 = t986;
    *(uint8_t*)0x7fff001fee42 = t987;
    *(uint8_t*)0x7fff001fee41 = t988;
    *(uint64_t*)0x7fff001fee40 = v8940;

    // 0x141e7f323: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t989;
    *(uint8_t*)0x7fff001fee4e = t990;
    *(uint8_t*)0x7fff001fee4d = t991;
    *(uint8_t*)0x7fff001fee4c = t992;
    *(uint8_t*)0x7fff001fee4b = t993;
    *(uint8_t*)0x7fff001fee4a = t994;
    *(uint8_t*)0x7fff001fee49 = t995;
    *(uint64_t*)0x7fff001fee48 = v8406;

    // 0x141e7f32f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t996;
    *(uint8_t*)0x7fff001fee76 = t997;
    *(uint8_t*)0x7fff001fee75 = t998;
    *(uint8_t*)0x7fff001fee74 = t999;
    *(uint8_t*)0x7fff001fee73 = t1000;
    *(uint8_t*)0x7fff001fee72 = t1001;
    *(uint8_t*)0x7fff001fee71 = t1002;
    *(uint64_t*)0x7fff001fee70 = v8964;

    // 0x141e7f334: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t1003;
    *(uint8_t*)0x7fff001fee8e = t1004;
    *(uint8_t*)0x7fff001fee8d = t1005;
    *(uint8_t*)0x7fff001fee8c = t1006;
    *(uint8_t*)0x7fff001fee8b = t1007;
    *(uint8_t*)0x7fff001fee8a = t1008;
    *(uint8_t*)0x7fff001fee89 = t1009;
    *(uint64_t*)0x7fff001fee88 = v8614;

    // 0x141e7f33d: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t1010;
    *(uint8_t*)0x7fff001fee96 = t1011;
    *(uint8_t*)0x7fff001fee95 = t1012;
    *(uint8_t*)0x7fff001fee94 = t1013;
    *(uint8_t*)0x7fff001fee93 = t1014;
    *(uint8_t*)0x7fff001fee92 = t1015;
    *(uint8_t*)0x7fff001fee91 = t1016;
    *(uint64_t*)0x7fff001fee90 = v8672;

    // 0x141e7f342: or esi, ecx
    *(bytes<0>*)<sym> = t1017;

    // 0x141e7f344: sub eax, esi
    *(bytes<0>*)<sym> = t1018;

    // 0x141e7f372: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1019;
    *(uint8_t*)0x7fff001fef2e = t1020;
    *(uint8_t*)0x7fff001fef2d = t1021;
    *(uint8_t*)0x7fff001fef2c = t1022;
    *(uint8_t*)0x7fff001fef2b = t1023;
    *(uint8_t*)0x7fff001fef2a = t1024;
    *(uint8_t*)0x7fff001fef29 = t1025;
    *(uint64_t*)0x7fff001fef28 = v9057;

    // 0x141e7f438: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t1026;
    *(uint8_t*)0x7fff001fef36 = t1027;
    *(uint8_t*)0x7fff001fef35 = t1028;
    *(uint8_t*)0x7fff001fef34 = t1029;
    *(uint8_t*)0x7fff001fef33 = t1030;
    *(uint8_t*)0x7fff001fef32 = t1031;
    *(uint8_t*)0x7fff001fef31 = t1032;
    *(uint64_t*)0x7fff001fef30 = v9241;

    // 0x141e7f470: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t1033;
    *(uint8_t*)0x7fff001fef46 = t1034;
    *(uint8_t*)0x7fff001fef45 = t1035;
    *(uint8_t*)0x7fff001fef44 = t1036;
    *(uint8_t*)0x7fff001fef43 = t1037;
    *(uint8_t*)0x7fff001fef42 = t1038;
    *(uint8_t*)0x7fff001fef41 = t1039;
    *(uint64_t*)0x7fff001fef40 = v9307;

    // 0x141e7f4aa: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1040;
    *(uint8_t*)0x7fff001fef66 = t1041;
    *(uint8_t*)0x7fff001fef65 = t1042;
    *(uint8_t*)0x7fff001fef64 = t1043;
    *(uint8_t*)0x7fff001fef63 = t1044;
    *(uint8_t*)0x7fff001fef62 = t1045;
    *(uint8_t*)0x7fff001fef61 = t1046;
    *(uint64_t*)0x7fff001fef60 = v9375;

    // 0x141e7f4ca: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1047;
    *(uint8_t*)0x7fff001fef9e = t1048;
    *(uint8_t*)0x7fff001fef9d = t1049;
    *(uint8_t*)0x7fff001fef9c = t1050;
    *(uint8_t*)0x7fff001fef9b = t1051;
    *(uint8_t*)0x7fff001fef9a = t1052;
    *(uint8_t*)0x7fff001fef99 = t1053;
    *(uint64_t*)0x7fff001fef98 = v9410;

    // 0x141e7f4ea: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1054;
    *(uint8_t*)0x7fff001fefb6 = t1055;
    *(uint8_t*)0x7fff001fefb5 = t1056;
    *(uint8_t*)0x7fff001fefb4 = t1057;
    *(uint8_t*)0x7fff001fefb3 = t1058;
    *(uint8_t*)0x7fff001fefb2 = t1059;
    *(uint8_t*)0x7fff001fefb1 = t1060;
    *(uint64_t*)0x7fff001fefb0 = v9445;

    // 0x141e7f54f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1061;
    *(uint8_t*)0x7fff001fefde = t1062;
    *(uint8_t*)0x7fff001fefdd = t1063;
    *(uint8_t*)0x7fff001fefdc = t1064;
    *(uint8_t*)0x7fff001fefdb = t1065;
    *(uint8_t*)0x7fff001fefda = t1066;
    *(uint8_t*)0x7fff001fefd9 = t1067;
    *(uint64_t*)0x7fff001fefd8 = v9546;

    // 0x140488555: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x14048855a;

    // 0x140488562: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x140488566;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;
```
