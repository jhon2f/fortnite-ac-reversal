# Devirtualized pseudocode — chain driver_1403c60f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c60f1` |
| seed | `0xa52211f49ae79168` |
| insns_emulated | `1321` |
| expected_insns | `1260` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404416b3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1149 |
| raw mem_writes | 1610 |
| stmts after lifting | 2759 |
| constant-only writes before fold | 1183 |
| constant-only writes after fold  | 1183 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 846 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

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
    t1 = (v3077 ^ v3075)
    t2 = (v3079 * v3075)
    t3 = (v3090 >> 0x3c)
    t4 = (v3099 >> 0x20)
    t5 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
    t6 = (v3117 ^ v3115)
    t7 = (v3119 * v3115)
    t8 = (v3130 >> 0x3c)
    t9 = (v3139 >> 0x20)
   t10 = (v3141 >> (zext<64>(extract<7:0>(v3132)) & 0x3f))
   t11 = (v3108 ^ v3086)
   t12 = (v3155 * v3075)
   t13 = (v3148 ^ v3126)
   t14 = (v3166 * v3115)
   t15 = (v3179 ^ v3177)
   t16 = (v3181 * v3177)
   t17 = (v3192 >> 0x3c)
   t18 = (v3201 >> 0x20)
   t19 = (v3203 >> (zext<64>(extract<7:0>(v3194)) & 0x3f))
   t20 = (v3210 ^ v3188)
   t21 = (v3217 * v3177)
   t22 = (v3224 ^ v3173)
   t23 = (v3237 ^ v3235)
   t24 = (v3239 * v3235)
   t25 = (v3250 >> 0x3c)
   t26 = (v3259 >> 0x20)
   t27 = (v3261 >> (zext<64>(extract<7:0>(v3252)) & 0x3f))
   t28 = (v3275 ^ v3228)
   t29 = (v3268 ^ v3246)
   t30 = (v3284 * v3235)
   t31 = (v3291 ^ v3173)
   t32 = (v3302 ^ v3295)
   t33 = (v3162 ^ v3173)
   t34 = (v3329 + v3311)
   t35 = (v3304 | v3277)
   t36 = concat(0x0, ((v3351 == 1) ? 0x1 : 0x0))
   t37 = (v3357 ^ v3355)
   t38 = (v3359 * v3355)
   t39 = (v3370 >> 0x3c)
   t40 = (v3379 >> 0x20)
   t41 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t42 = (v3388 ^ v3366)
   t43 = (v3395 * v3355)
   t44 = (v3402 ^ v3173)
   t45 = concat(0x0, ((v3421 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3427)
   t47 = (v3450 ^ v3448)
   t48 = (v3452 * v3448)
   t49 = (v3463 >> 0x3c)
   t50 = (v3472 >> 0x20)
   t51 = (v3474 >> (zext<64>(extract<7:0>(v3465)) & 0x3f))
   t52 = (v3490 ^ v3488)
   t53 = (v3492 * v3488)
   t54 = (v3503 >> 0x3c)
   t55 = (v3512 >> 0x20)
   t56 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t57 = (v3481 ^ v3459)
   t58 = (v3528 * v3448)
   t59 = (v3521 ^ v3499)
   t60 = (v3539 * v3488)
   t61 = (v3546 ^ v3535)
   t62 = (v3557 ^ v3550)
   t63 = (v3568 ^ v3566)
   t64 = (v3570 * v3566)
   t65 = (v3581 >> 0x3c)
   t66 = (v3590 >> 0x20)
   t67 = (v3592 >> (zext<64>(extract<7:0>(v3583)) & 0x3f))
   t68 = (v3599 ^ v3577)
   t69 = (v3606 * v3566)
   t70 = (v3613 ^ v3535)
   t71 = (v3624 ^ v3617)
   t72 = (v3331 * v3435)
   t73 = (v3657 - v3633)
   t74 = (v3626 | v3559)
   t75 = concat(extract<63:8>(v3550), ((v3676 == 1) ? 0x1 : 0x0))
   t76 = (v3682 ^ v3680)
   t77 = (v3695 * v3680)
   t78 = (v3706 >> 0x3c)
   t79 = (v3715 >> 0x20)
   t80 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t81 = (v3724 ^ v3702)
   t82 = (v3731 * v3680)
   t83 = concat(0x0, (0x1 & ((v3676 == 1) ? 0x1 : 0x0)))
   t84 = (v3738 ^ v3535)
   t85 = concat(0x0, ((v3764 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v3771)
   t87 = zext<?>(v3774)
   t88 = (v3797 ^ v3795)
   t89 = (v3799 * v3795)
   t90 = (v3810 >> 0x3c)
   t91 = (v3819 >> 0x20)
   t92 = (v3821 >> (zext<64>(extract<7:0>(v3812)) & 0x3f))
   t93 = (v3828 ^ v3806)
   t94 = (v3835 * v3795)
   t95 = (v3842 ^ v3535)
   t96 = (v3667 + v3633)
   t97 = (v3872 - v3864)
   t98 = (v3882 + v3874)
   t99 = (v3884 * v3782)
  t100 = (v3896 + v3864)
  t101 = (v4138 - v3927)
  t102 = (v4380 - v3927)
  t103 = (v4398 - v4148)
  t104 = (v4414 + v4406)
  t105 = (v4658 + v3927)
  t106 = (v4668 - v4660)
  t107 = (v4872 - v3927)
  t108 = (v4874 - v4148)
  t109 = (v4890 - v4691)
  t110 = (v4906 + v4898)
  t111 = (v4660 + v4916)
  t112 = (v4918 + v4691)
  t113 = (v4938 + v4946)
  t114 = (v4948 + 0x6cf4)
  t115 = (v4990 - v4992)
  t116 = (v5002 | v5004)
  t117 = (v5024 | v5006)
  t118 = (v4994 * v5038)
  t119 = (v5045 + v4992)
  t120 = (v5068 - v4988)
  t121 = (v5070 * v5038)
  t122 = (v5078 + v4988)
  t123 = -(v4988)
  t124 = (v5101 * v5038)
  t125 = (v5109 + v4988)
  t126 = (v5143 - v5136)
  t127 = (v5153 + v5145)
  t128 = (v5155 * v5038)
  t129 = (v5169 + v5163)
  t130 = (v5205 + v4916)
  t131 = (v5198 - v5207)
  t132 = (v5223 + v5215)
  t133 = (v5233 + v3846)
  t134 = (v5235 * v5004)
  t135 = (v5247 - v5243)
  t136 = (v4865 - v5243)
  t137 = (v5261 - v5257)
  t138 = (v5277 + v5269)
  t139 = (v5225 * v5006)
  t140 = (v5300 - v5207)
  t141 = (v5311 - v5307)
  t142 = (v5327 + v5319)
  t143 = (v5307 + v5207)
  t144 = (v5345 + v5337)
  t145 = (v5347 + v5355)
  t146 = (v5382 + v5243)
  t147 = (v5390 + v5257)
  t148 = (v5408 + v5406)
  t149 = (v4946 * v5437)
  t150 = (v5443 * v5437)
  t151 = (v5449 + v5445)
  t152 = (v5451 * v5006)
  t153 = (v5445 - v5459)
  t154 = (v5480 + v5472)
  t155 = (v5472 - v5490)
  t156 = (v5502 + v5494)
  t157 = (v5439 + v5378)
  t158 = (v5516 + v5459)
  t159 = (v5524 + v5490)
  t160 = (v5532 + v5512)
  t161 = (v5548 + v5540)
  t162 = (v5550 + v4956)
  t163 = (v4975 + v5578)
  t164 = zext<?>(v5604)
  t165 = zext<?>(v5665)
  t166 = zext<?>(v5726)
  t167 = zext<?>(v5817)
  t168 = zext<?>(v5878)
  t169 = zext<?>(v5909)
  t170 = zext<?>(v5940)
  t171 = zext<?>(v6121)
  t172 = zext<?>(v6212)
  t173 = zext<?>(v6273)
  t174 = zext<?>(v6364)
  t175 = (v5584 + v5578)
  t176 = (v6387 & 0xfffffffffffffff0)
  t177 = (v6398 - 0x8)
  t178 = (v6417 + v6415)
  t179 = (v6438 + v6415)
  t180 = (v6419 + 0x140003dc3)
  t181 = (v6467 + v6459)
  t182 = (v6405 - 0x8)
  t183 = (v6479 - 0x98)
  t184 = (v6518 ^ v6516)
  t185 = concat(0x0, (((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0))
  t186 = (0xffffffffffffff68 + v6491)
  t187 = (v6548 - v6501)
  t188 = (v6558 - v6520)
  t189 = (v6568 + v6560)
  t190 = (v6570 * v6544)
  t191 = (v6520 + v6501)
  t192 = (v6582 + v6578)
  t193 = (v6598 ^ v6516)
  t194 = (v6607 + v6600)
  t195 = (v6628 ^ v6516)
  t196 = (v6637 - v6630)
  t197 = (v6647 + v6639)
  t198 = (v6649 * v6544)
  t199 = (v6630 + v6501)
  t200 = (v6661 + v6657)
  t201 = (v6688 ^ v6516)
  t202 = (v6550 - v6690)
  t203 = (v6705 + v6697)
  t204 = (v6707 * v6544)
  t205 = (v6690 + v6501)
  t206 = (v6719 + v6715)
  t207 = (v6746 ^ v6516)
  t208 = (v6757 + v6748)
  t209 = (v6786 ^ v6784)
  t210 = (v6788 * v6784)
  t211 = (v6799 >> 0x3c)
  t212 = (v6808 >> 0x20)
  t213 = (v6810 >> (zext<64>(extract<7:0>(v6801)) & 0x3f))
  t214 = (v6826 ^ v6824)
  t215 = (v6828 * v6824)
  t216 = (v6839 >> 0x3c)
  t217 = (v6848 >> 0x20)
  t218 = (v6850 >> (zext<64>(extract<7:0>(v6841)) & 0x3f))
  t219 = (v6817 ^ v6795)
  t220 = (v6864 * v6784)
  t221 = (v6857 ^ v6835)
  t222 = (v6875 * v6824)
  t223 = (v6888 ^ v6886)
  t224 = (v6890 * v6886)
  t225 = (v6901 >> 0x3c)
  t226 = (v6910 >> 0x20)
  t227 = (v6912 >> (zext<64>(extract<7:0>(v6903)) & 0x3f))
  t228 = (v6919 ^ v6897)
  t229 = (v6926 * v6886)
  t230 = (v6933 ^ v6882)
  t231 = (v6946 ^ v6944)
  t232 = (v6948 * v6944)
  t233 = (v6959 >> 0x3c)
  t234 = (v6968 >> 0x20)
  t235 = (v6970 >> (zext<64>(extract<7:0>(v6961)) & 0x3f))
  t236 = (v6984 ^ v6937)
  t237 = (v6977 ^ v6955)
  t238 = (v6993 * v6944)
  t239 = (v7000 ^ v6882)
  t240 = (v7011 ^ v7004)
  t241 = (v6871 ^ v6882)
  t242 = (v7038 + v7020)
  t243 = (v7013 | v6986)
  t244 = concat(0x0, ((v7060 == 1) ? 0x1 : 0x0))
  t245 = (v7066 ^ v7064)
  t246 = (v7068 * v7064)
  t247 = (v7079 >> 0x3c)
  t248 = (v7088 >> 0x20)
  t249 = (v7090 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
  t250 = (v7097 ^ v7075)
  t251 = (v7104 * v7064)
  t252 = (v7111 ^ v6882)
  t253 = concat(0x0, ((v7130 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v7136)
  t255 = (v7159 ^ v7157)
  t256 = (v7161 * v7157)
  t257 = (v7172 >> 0x3c)
  t258 = (v7181 >> 0x20)
  t259 = (v7183 >> (zext<64>(extract<7:0>(v7174)) & 0x3f))
  t260 = (v7199 ^ v7197)
  t261 = (v7201 * v7197)
  t262 = (v7212 >> 0x3c)
  t263 = (v7221 >> 0x20)
  t264 = (v7223 >> (zext<64>(extract<7:0>(v7214)) & 0x3f))
  t265 = (v7190 ^ v7168)
  t266 = (v7237 * v7157)
  t267 = (v7230 ^ v7208)
  t268 = (v7248 * v7197)
  t269 = (v7255 ^ v7244)
  t270 = (v7266 ^ v7259)
  t271 = (v7277 ^ v7275)
  t272 = (v7279 * v7275)
  t273 = (v7290 >> 0x3c)
  t274 = (v7299 >> 0x20)
  t275 = (v7301 >> (zext<64>(extract<7:0>(v7292)) & 0x3f))
  t276 = (v7308 ^ v7286)
  t277 = (v7315 * v7275)
  t278 = (v7322 ^ v7244)
  t279 = (v7333 ^ v7326)
  t280 = (v7040 * v7144)
  t281 = zext<?>(v7346)
  t282 = zext<?>(v7349)
  t283 = (v7368 - v7342)
  t284 = (v7370 * v7350)
  t285 = (v7335 | v7268)
  t286 = concat(extract<63:8>(v7259), ((v7387 == 1) ? 0x1 : 0x0))
  t287 = (v7393 ^ v7391)
  t288 = (v7406 * v7391)
  t289 = (v7417 >> 0x3c)
  t290 = (v7426 >> 0x20)
  t291 = (v7428 >> (zext<64>(extract<7:0>(v7419)) & 0x3f))
  t292 = (v7435 ^ v7413)
  t293 = (v7442 * v7391)
  t294 = concat(0x0, ((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0)))
  t295 = (v7449 ^ v7244)
  t296 = concat(0x0, ((v7475 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v7482)
  t298 = zext<?>(v7485)
  t299 = (v7508 ^ v7506)
  t300 = (v7510 * v7506)
  t301 = (v7521 >> 0x3c)
  t302 = (v7530 >> 0x20)
  t303 = (v7532 >> (zext<64>(extract<7:0>(v7523)) & 0x3f))
  t304 = (v7539 ^ v7517)
  t305 = (v7546 * v7506)
  t306 = (v7553 ^ v7244)
  t307 = (v7378 + v7342)
  t308 = (v7583 - v7575)
  t309 = (v7593 + v7585)
  t310 = (v7595 * v7493)
  t311 = concat(0x0, (((~(v7620) & ~(v7624)) == 1) ? 0x1 : 0x0))
  t312 = (v7607 + v7575)
  t313 = (v7644 ^ v7642)
  t314 = (v7646 * v7642)
  t315 = (v7657 >> 0x3c)
  t316 = (v7666 >> 0x20)
  t317 = (v7668 >> (zext<64>(extract<7:0>(v7659)) & 0x3f))
  t318 = (v7684 ^ v7682)
  t319 = (v7686 * v7682)
  t320 = (v7697 >> 0x3c)
  t321 = (v7706 >> 0x20)
  t322 = (v7708 >> (zext<64>(extract<7:0>(v7699)) & 0x3f))
  t323 = (v7675 ^ v7653)
  t324 = (v7722 * v7642)
  t325 = (v7715 ^ v7693)
  t326 = (v7733 * v7682)
  t327 = (v7729 ^ v7740)
  t328 = (v7751 ^ v7744)
  t329 = (v7762 ^ v7760)
  t330 = (v7764 * v7760)
  t331 = (v7775 >> 0x3c)
  t332 = (v7784 >> 0x20)
  t333 = (v7786 >> (zext<64>(extract<7:0>(v7777)) & 0x3f))
  t334 = (v7793 ^ v7771)
  t335 = (v7800 * v7760)
  t336 = (v7807 ^ v7740)
  t337 = (v7818 ^ v7811)
  t338 = zext<?>(v7827)
  t339 = zext<?>(v7830)
  t340 = zext<?>(v7839)
  t341 = (v7853 - v7638)
  t342 = (v7855 * v7840)
  t343 = (v7820 | v7753)
  t344 = concat(extract<63:8>(v7840), ((v7872 == 1) ? 0x1 : 0x0))
  t345 = (v7891 ^ v7876)
  t346 = (v7893 * v7876)
  t347 = (v7904 >> 0x3c)
  t348 = (v7913 >> 0x20)
  t349 = (v7915 >> (zext<64>(extract<7:0>(v7906)) & 0x3f))
  t350 = (v7922 ^ v7900)
  t351 = (v7983 * v7876)
  t352 = concat(0x0, ((((~(v7620) & ~(v7624)) == 1) ? 0x1 : 0x0) & ((v7872 == 1) ? 0x1 : 0x0)))
  t353 = (v7990 ^ v7740)
  t354 = concat(0x0, ((v8016 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v8023)
  t356 = zext<?>(v8026)
  t357 = (v8049 ^ v8047)
  t358 = (v8051 * v8047)
  t359 = (v8062 >> 0x3c)
  t360 = (v8071 >> 0x20)
  t361 = (v8073 >> (zext<64>(extract<7:0>(v8064)) & 0x3f))
  t362 = (v8080 ^ v8058)
  t363 = (v8087 * v8047)
  t364 = (v8094 ^ v7740)
  t365 = (v8098 - v7638)
  t366 = (v8116 - v7863)
  t367 = (v8132 + v8124)
  t368 = (v8134 * v8034)
  t369 = concat(extract<63:8>(v7811), (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0))
  t370 = (v8171 ^ v8169)
  t371 = (v8173 * v8169)
  t372 = (v8184 >> 0x3c)
  t373 = (v8193 >> 0x20)
  t374 = (v8195 >> (zext<64>(extract<7:0>(v8186)) & 0x3f))
  t375 = (v8202 ^ v8180)
  t376 = (v8222 * v8169)
  t377 = (v8235 ^ v8233)
  t378 = (v8237 * v8233)
  t379 = (v8248 >> 0x3c)
  t380 = (v8257 >> 0x20)
  t381 = (v8259 >> (zext<64>(extract<7:0>(v8250)) & 0x3f))
  t382 = (v8266 ^ v8244)
  t383 = (v8273 * v8233)
  t384 = (v8229 ^ v8280)
  t385 = (v8293 ^ v8291)
  t386 = (v8295 * v8291)
  t387 = (v8306 >> 0x3c)
  t388 = (v8315 >> 0x20)
  t389 = (v8317 >> (zext<64>(extract<7:0>(v8308)) & 0x3f))
  t390 = (v8331 ^ v8284)
  t391 = (v8324 ^ v8302)
  t392 = (v8340 * v8291)
  t393 = (v8347 ^ v8280)
  t394 = (v8358 ^ v8351)
  t395 = zext<?>(v8367)
  t396 = concat(extract<63:8>(v8368), (extract<7:0>(v7626) & (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)))
  t397 = (v7863 + v8142)
  t398 = (v8377 + v7638)
  t399 = (v8387 - v8379)
  t400 = zext<?>(v8398)
  t401 = (v8389 * v8399)
  t402 = (v8360 | v8333)
  t403 = concat(extract<63:8>(v8416), ((v8421 == 1) ? 0x1 : 0x0))
  t404 = (v8427 ^ v8425)
  t405 = (v8429 * v8425)
  t406 = (v8440 >> 0x3c)
  t407 = (v8449 >> 0x20)
  t408 = (v8451 >> (zext<64>(extract<7:0>(v8442)) & 0x3f))
  t409 = (v8458 ^ v8436)
  t410 = (v8482 * v8425)
  t411 = concat(extract<63:8>(v8416), (((v8421 == 1) ? 0x1 : 0x0) & (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0)))
  t412 = (v8489 ^ v8280)
  t413 = concat(0x0, ((v8522 == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v8527)
  t415 = zext<?>(v8530)
  t416 = (v8540 ^ v8538)
  t417 = (v8542 * v8538)
  t418 = (v8553 >> 0x3c)
  t419 = (v8562 >> 0x20)
  t420 = (v8564 >> (zext<64>(extract<7:0>(v8555)) & 0x3f))
  t421 = (v8571 ^ v8549)
  t422 = (v8578 * v8538)
  t423 = (v8585 ^ v8280)
  t424 = (v8596 - v7638)
  t425 = (v8598 - v7863)
  t426 = (v8606 - v8142)
  t427 = (v8614 - v8412)
  t428 = (v8630 + v8622)
  t429 = (v8379 + v8640)
  t430 = (v8642 + v8412)
  t431 = (v8632 * v8531)
  t432 = (v8650 + v8658)
  t433 = (v8662 + v8670)
  t434 = (v8672 + 0x6cf4)
  t435 = (v8714 - v8716)
  t436 = (v8726 | v8728)
  t437 = (v8737 | v8739)
  t438 = (v8741 | v8531)
  t439 = (v8748 | v8730)
  t440 = (v8755 | v8027)
  t441 = (v8718 * v8762)
  t442 = (v8769 + v8716)
  t443 = (v8792 - v8712)
  t444 = (v8794 * v8762)
  t445 = (v8802 + v8712)
  t446 = (v7640 - v8712)
  t447 = (v8825 * v8762)
  t448 = (v8833 + v8712)
  t449 = (v8856 ^ v8858)
  t450 = (v8867 - v8860)
  t451 = (v8877 + v8869)
  t452 = (v8879 * v8762)
  t453 = (v8891 + v8860)
  t454 = (v8893 + v8887)
  t455 = (v8920 ^ v8858)
  t456 = (v8929 + v8640)
  t457 = (v8922 - v8931)
  t458 = (v8947 + v8939)
  t459 = (v8957 + v7557)
  t460 = (v8959 * v8728)
  t461 = (v8971 - v8967)
  t462 = (v8973 * v8739)
  t463 = (v8589 - v8967)
  t464 = (v8985 - v8981)
  t465 = (v9001 + v8993)
  t466 = (v9003 * v8531)
  t467 = (v8531 | v8739)
  t468 = (v9022 ^ v8858)
  t469 = (v8949 * v8730)
  t470 = (v9024 - v8931)
  t471 = (v9035 - v9031)
  t472 = (v9051 + v9043)
  t473 = (v9031 + v8931)
  t474 = (v9069 + v9061)
  t475 = (v9053 * v9015)
  t476 = (v9071 + v9079)
  t477 = (v9104 + v9102)
  t478 = (v9106 + v8967)
  t479 = (v9114 + v8981)
  t480 = (v9132 + v9130)
  t481 = (v9134 + v9011)
  t482 = (v8670 * v9161)
  t483 = (v9167 * v9161)
  t484 = (v9173 + v9169)
  t485 = (v9175 * v8730)
  t486 = (v9187 | v7840)
  t487 = (v9169 - v9183)
  t488 = (v9204 + v9196)
  t489 = (v9206 * v9189)
  t490 = (v9196 - v9214)
  t491 = (v9226 + v9218)
  t492 = (v9228 * v9015)
  t493 = (v9163 + v9102)
  t494 = (v9240 + v9183)
  t495 = (v9248 + v9214)
  t496 = (v9256 + v9236)
  t497 = (v9272 + v9264)
  t498 = (v9274 + v8680)
  t499 = (v6493 + 0x98)
  t500 = (v9290 + 0x8)
  t501 = (v9302 - 0x8)
  t502 = (v9304 + 0x8)
  t503 = (0x1c0 + v9379)
  t504 = (v9380 + 0x8)
  t505 = extract<63:56>(v2048)
  t506 = extract<55:48>(v2048)
  t507 = extract<47:40>(v2048)
  t508 = extract<39:32>(v2048)
  t509 = extract<31:24>(v2048)
  t510 = extract<23:16>(v2048)
  t511 = extract<15:8>(v2048)
  t512 = extract<63:56>(v2050)
  t513 = extract<55:48>(v2050)
  t514 = extract<47:40>(v2050)
  t515 = extract<39:32>(v2050)
  t516 = extract<31:24>(v2050)
  t517 = extract<23:16>(v2050)
  t518 = extract<15:8>(v2050)
  t519 = extract<63:56>(v2054)
  t520 = extract<55:48>(v2054)
  t521 = extract<47:40>(v2054)
  t522 = extract<39:32>(v2054)
  t523 = extract<31:24>(v2054)
  t524 = extract<23:16>(v2054)
  t525 = extract<15:8>(v2054)
  t526 = extract<63:56>(v2058)
  t527 = extract<55:48>(v2058)
  t528 = extract<47:40>(v2058)
  t529 = extract<39:32>(v2058)
  t530 = extract<31:24>(v2058)
  t531 = extract<23:16>(v2058)
  t532 = extract<15:8>(v2058)
  t533 = extract<63:56>(v2056)
  t534 = extract<55:48>(v2056)
  t535 = extract<47:40>(v2056)
  t536 = extract<39:32>(v2056)
  t537 = extract<31:24>(v2056)
  t538 = extract<23:16>(v2056)
  t539 = extract<15:8>(v2056)
  t540 = extract<63:56>(v2051)
  t541 = extract<55:48>(v2051)
  t542 = extract<47:40>(v2051)
  t543 = extract<39:32>(v2051)
  t544 = extract<31:24>(v2051)
  t545 = extract<23:16>(v2051)
  t546 = extract<15:8>(v2051)
  t547 = extract<63:56>(v2053)
  t548 = extract<55:48>(v2053)
  t549 = extract<47:40>(v2053)
  t550 = extract<39:32>(v2053)
  t551 = extract<31:24>(v2053)
  t552 = extract<23:16>(v2053)
  t553 = extract<15:8>(v2053)
  t554 = extract<63:56>(v2055)
  t555 = extract<55:48>(v2055)
  t556 = extract<47:40>(v2055)
  t557 = extract<39:32>(v2055)
  t558 = extract<31:24>(v2055)
  t559 = extract<23:16>(v2055)
  t560 = extract<15:8>(v2055)
  t561 = extract<63:56>(v2057)
  t562 = extract<55:48>(v2057)
  t563 = extract<47:40>(v2057)
  t564 = extract<39:32>(v2057)
  t565 = extract<31:24>(v2057)
  t566 = extract<23:16>(v2057)
  t567 = extract<15:8>(v2057)
  t568 = extract<63:56>(v2403)
  t569 = extract<55:48>(v2403)
  t570 = extract<47:40>(v2403)
  t571 = extract<39:32>(v2403)
  t572 = extract<31:24>(v2403)
  t573 = extract<23:16>(v2403)
  t574 = extract<15:8>(v2403)
  t575 = extract<63:56>(v2059)
  t576 = extract<55:48>(v2059)
  t577 = extract<47:40>(v2059)
  t578 = extract<39:32>(v2059)
  t579 = extract<31:24>(v2059)
  t580 = extract<23:16>(v2059)
  t581 = extract<15:8>(v2059)
  t582 = extract<63:56>(v2049)
  t583 = extract<55:48>(v2049)
  t584 = extract<47:40>(v2049)
  t585 = extract<39:32>(v2049)
  t586 = extract<31:24>(v2049)
  t587 = extract<23:16>(v2049)
  t588 = extract<15:8>(v2049)
  t589 = extract<63:56>(v3311)
  t590 = extract<55:48>(v3311)
  t591 = extract<47:40>(v3311)
  t592 = extract<39:32>(v3311)
  t593 = extract<31:24>(v3311)
  t594 = extract<23:16>(v3311)
  t595 = extract<15:8>(v3311)
  t596 = (v3406 - v3413)
  t597 = (extract<31:0>(v3425) & extract<31:0>(v3353))
  t598 = extract<63:56>(v3428)
  t599 = extract<55:48>(v3428)
  t600 = extract<47:40>(v3428)
  t601 = extract<39:32>(v3428)
  t602 = extract<31:24>(v3427)
  t603 = extract<23:16>(v3427)
  t604 = extract<15:8>(v3427)
  t605 = extract<63:56>(v2837)
  t606 = extract<55:48>(v2837)
  t607 = extract<47:40>(v2837)
  t608 = extract<39:32>(v2837)
  t609 = extract<31:24>(v2837)
  t610 = extract<23:16>(v2837)
  t611 = extract<15:8>(v2837)
  t612 = (v3749 - v3756)
  t613 = (0x1 & ((v3676 == 1) ? 0x1 : 0x0))
  t614 = zext<?>(v3770)
  t615 = (extract<31:0>(v3768) & v3771)
  t616 = extract<63:56>(v3775)
  t617 = extract<55:48>(v3775)
  t618 = extract<47:40>(v3775)
  t619 = extract<39:32>(v3775)
  t620 = extract<31:24>(v3774)
  t621 = extract<23:16>(v3774)
  t622 = extract<15:8>(v3774)
  t623 = extract<63:56>(v3846)
  t624 = extract<55:48>(v3846)
  t625 = extract<47:40>(v3846)
  t626 = extract<39:32>(v3846)
  t627 = extract<31:24>(v3846)
  t628 = extract<23:16>(v3846)
  t629 = extract<15:8>(v3846)
  t630 = extract<63:56>(v4227)
  t631 = extract<55:48>(v4227)
  t632 = extract<47:40>(v4227)
  t633 = extract<39:32>(v4227)
  t634 = extract<31:24>(v4227)
  t635 = extract<23:16>(v4227)
  t636 = extract<15:8>(v4227)
  t637 = extract<63:56>(v4240)
  t638 = extract<55:48>(v4240)
  t639 = extract<47:40>(v4240)
  t640 = extract<39:32>(v4240)
  t641 = extract<31:24>(v4240)
  t642 = extract<23:16>(v4240)
  t643 = extract<15:8>(v4240)
  t644 = extract<63:56>(v3927)
  t645 = extract<55:48>(v3927)
  t646 = extract<47:40>(v3927)
  t647 = extract<39:32>(v3927)
  t648 = extract<31:24>(v3927)
  t649 = extract<23:16>(v3927)
  t650 = extract<15:8>(v3927)
  t651 = extract<31:24>(v4495)
  t652 = extract<23:16>(v4495)
  t653 = extract<15:8>(v4495)
  t654 = extract<31:0>(v4495)
  t655 = extract<63:56>(v4956)
  t656 = extract<55:48>(v4956)
  t657 = extract<47:40>(v4956)
  t658 = extract<39:32>(v4956)
  t659 = extract<31:24>(v4956)
  t660 = extract<23:16>(v4956)
  t661 = extract<15:8>(v4956)
  t662 = extract<63:56>(v5049)
  t663 = extract<55:48>(v5049)
  t664 = extract<47:40>(v5049)
  t665 = extract<39:32>(v5049)
  t666 = extract<31:24>(v5049)
  t667 = extract<23:16>(v5049)
  t668 = extract<15:8>(v5049)
  t669 = extract<63:56>(v5082)
  t670 = extract<55:48>(v5082)
  t671 = extract<47:40>(v5082)
  t672 = extract<39:32>(v5082)
  t673 = extract<31:24>(v5082)
  t674 = extract<23:16>(v5082)
  t675 = extract<15:8>(v5082)
  t676 = extract<63:56>(v5113)
  t677 = extract<55:48>(v5113)
  t678 = extract<47:40>(v5113)
  t679 = extract<39:32>(v5113)
  t680 = extract<31:24>(v5113)
  t681 = extract<23:16>(v5113)
  t682 = extract<15:8>(v5113)
  t683 = extract<63:56>(v5177)
  t684 = extract<55:48>(v5177)
  t685 = extract<47:40>(v5177)
  t686 = extract<39:32>(v5177)
  t687 = extract<31:24>(v5177)
  t688 = extract<23:16>(v5177)
  t689 = extract<15:8>(v5177)
  t690 = extract<63:56>(v5359)
  t691 = extract<55:48>(v5359)
  t692 = extract<47:40>(v5359)
  t693 = extract<39:32>(v5359)
  t694 = extract<31:24>(v5359)
  t695 = extract<23:16>(v5359)
  t696 = extract<15:8>(v5359)
  t697 = extract<63:56>(v5418)
  t698 = extract<55:48>(v5418)
  t699 = extract<47:40>(v5418)
  t700 = extract<39:32>(v5418)
  t701 = extract<31:24>(v5418)
  t702 = extract<23:16>(v5418)
  t703 = extract<15:8>(v5418)
  t704 = concat(v5368, v5369, v5370, v5371, v5372, v5373, v5374, v5375, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t705 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5186, v5187, v5188, v5189, v5190, v5191, v5192, v5193)
  t706 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t707 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t708 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t709 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5122, v5123, v5124, v5125, v5126, v5127, v5128, v5129)
  t710 = concat(v5091, v5092, v5093, v5094, v5095, v5096, v5097, v5098, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t711 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t712 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t713 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t714 = concat(v5058, v5059, v5060, v5061, v5062, v5063, v5064, v5065, v4978, v4979, v4980, v4981, v4982, v4983, v4984, v4985)
  t715 = extract<63:56>(v6419)
  t716 = extract<55:48>(v6419)
  t717 = extract<47:40>(v6419)
  t718 = extract<39:32>(v6419)
  t719 = extract<31:24>(v6419)
  t720 = extract<23:16>(v6419)
  t721 = extract<15:8>(v6419)
  t722 = extract<63:56>(v6440)
  t723 = extract<55:48>(v6440)
  t724 = extract<47:40>(v6440)
  t725 = extract<39:32>(v6440)
  t726 = extract<31:24>(v6440)
  t727 = extract<23:16>(v6440)
  t728 = extract<15:8>(v6440)
  t729 = extract<63:56>(v5574)
  t730 = extract<55:48>(v5574)
  t731 = extract<47:40>(v5574)
  t732 = extract<39:32>(v5574)
  t733 = extract<31:24>(v5574)
  t734 = extract<23:16>(v5574)
  t735 = extract<15:8>(v5574)
  t736 = (v6516 - v6527)
  t737 = extract<63:56>(v6609)
  t738 = extract<55:48>(v6609)
  t739 = extract<47:40>(v6609)
  t740 = extract<39:32>(v6609)
  t741 = extract<31:24>(v6609)
  t742 = extract<23:16>(v6609)
  t743 = extract<15:8>(v6609)
  t744 = extract<63:56>(v6669)
  t745 = extract<55:48>(v6669)
  t746 = extract<47:40>(v6669)
  t747 = extract<39:32>(v6669)
  t748 = extract<31:24>(v6669)
  t749 = extract<23:16>(v6669)
  t750 = extract<15:8>(v6669)
  t751 = extract<63:56>(v6727)
  t752 = extract<55:48>(v6727)
  t753 = extract<47:40>(v6727)
  t754 = extract<39:32>(v6727)
  t755 = extract<31:24>(v6727)
  t756 = extract<23:16>(v6727)
  t757 = extract<15:8>(v6727)
  t758 = extract<63:56>(v6765)
  t759 = extract<55:48>(v6765)
  t760 = extract<47:40>(v6765)
  t761 = extract<39:32>(v6765)
  t762 = extract<31:24>(v6765)
  t763 = extract<23:16>(v6765)
  t764 = extract<15:8>(v6765)
  t765 = extract<63:56>(v7020)
  t766 = extract<55:48>(v7020)
  t767 = extract<47:40>(v7020)
  t768 = extract<39:32>(v7020)
  t769 = extract<31:24>(v7020)
  t770 = extract<23:16>(v7020)
  t771 = extract<15:8>(v7020)
  t772 = (v7115 - v7122)
  t773 = (extract<31:0>(v7134) & extract<31:0>(v7062))
  t774 = extract<63:56>(v7137)
  t775 = extract<55:48>(v7137)
  t776 = extract<47:40>(v7137)
  t777 = extract<39:32>(v7137)
  t778 = extract<31:24>(v7136)
  t779 = extract<23:16>(v7136)
  t780 = extract<15:8>(v7136)
  t781 = extract<31:0>(v6516)
  t782 = (v7346 & extract<31:0>(v6544))
  t783 = extract<63:56>(v7350)
  t784 = extract<55:48>(v7350)
  t785 = extract<47:40>(v7350)
  t786 = extract<39:32>(v7350)
  t787 = extract<31:24>(v7349)
  t788 = extract<23:16>(v7349)
  t789 = extract<15:8>(v7349)
  t790 = extract<63:56>(v6546)
  t791 = extract<55:48>(v6546)
  t792 = extract<47:40>(v6546)
  t793 = extract<39:32>(v6546)
  t794 = extract<31:24>(v6546)
  t795 = extract<23:16>(v6546)
  t796 = extract<15:8>(v6546)
  t797 = (v7460 - v7467)
  t798 = ((((~(v6538) & ~(v6542)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0))
  t799 = zext<?>(v7481)
  t800 = (extract<31:0>(v7479) & v7482)
  t801 = extract<63:56>(v7486)
  t802 = extract<55:48>(v7486)
  t803 = extract<47:40>(v7486)
  t804 = extract<39:32>(v7486)
  t805 = extract<31:24>(v7485)
  t806 = extract<23:16>(v7485)
  t807 = extract<15:8>(v7485)
  t808 = extract<63:56>(v7557)
  t809 = extract<55:48>(v7557)
  t810 = extract<47:40>(v7557)
  t811 = extract<39:32>(v7557)
  t812 = extract<31:24>(v7557)
  t813 = extract<23:16>(v7557)
  t814 = extract<15:8>(v7557)
  t815 = (v6516 - v7609)
  t816 = extract<31:0>(v7626)
  t817 = (v7827 & extract<31:0>(v7628))
  t818 = extract<7:0>(v7830)
  t819 = zext<?>(v7838)
  t820 = extract<63:56>(v7840)
  t821 = extract<55:48>(v7840)
  t822 = extract<47:40>(v7840)
  t823 = extract<39:32>(v7840)
  t824 = extract<31:24>(v7839)
  t825 = extract<23:16>(v7839)
  t826 = extract<15:8>(v7839)
  t827 = extract<63:56>(v6396)
  t828 = extract<55:48>(v6396)
  t829 = extract<47:40>(v6396)
  t830 = extract<39:32>(v6396)
  t831 = extract<31:24>(v6396)
  t832 = extract<23:16>(v6396)
  t833 = extract<15:8>(v6396)
  t834 = extract<63:56>(v7929)
  t835 = extract<55:48>(v7929)
  t836 = extract<47:40>(v7929)
  t837 = extract<39:32>(v7929)
  t838 = extract<31:24>(v7929)
  t839 = extract<23:16>(v7929)
  t840 = extract<15:8>(v7929)
  t841 = extract<63:56>(v7942)
  t842 = extract<55:48>(v7942)
  t843 = extract<47:40>(v7942)
  t844 = extract<39:32>(v7942)
  t845 = extract<31:24>(v7942)
  t846 = extract<23:16>(v7942)
  t847 = extract<15:8>(v7942)
  t848 = extract<63:56>(v7955)
  t849 = extract<55:48>(v7955)
  t850 = extract<47:40>(v7955)
  t851 = extract<39:32>(v7955)
  t852 = extract<31:24>(v7955)
  t853 = extract<23:16>(v7955)
  t854 = extract<15:8>(v7955)
  t855 = extract<63:56>(v7970)
  t856 = extract<55:48>(v7970)
  t857 = extract<47:40>(v7970)
  t858 = extract<39:32>(v7970)
  t859 = extract<31:24>(v7970)
  t860 = extract<23:16>(v7970)
  t861 = extract<15:8>(v7970)
  t862 = (v8001 - v8008)
  t863 = ((((~(v7620) & ~(v7624)) == 1) ? 0x1 : 0x0) & ((v7872 == 1) ? 0x1 : 0x0))
  t864 = zext<?>(v8022)
  t865 = (extract<31:0>(v8020) & v8023)
  t866 = extract<63:56>(v8027)
  t867 = extract<55:48>(v8027)
  t868 = extract<47:40>(v8027)
  t869 = extract<39:32>(v8027)
  t870 = extract<31:24>(v8026)
  t871 = extract<23:16>(v8026)
  t872 = extract<15:8>(v8026)
  t873 = extract<63:56>(v7638)
  t874 = extract<55:48>(v7638)
  t875 = extract<47:40>(v7638)
  t876 = extract<39:32>(v7638)
  t877 = extract<31:24>(v7638)
  t878 = extract<23:16>(v7638)
  t879 = extract<15:8>(v7638)
  t880 = extract<63:56>(v7626)
  t881 = extract<55:48>(v7626)
  t882 = extract<47:40>(v7626)
  t883 = extract<39:32>(v7626)
  t884 = extract<31:24>(v7626)
  t885 = extract<23:16>(v7626)
  t886 = extract<15:8>(v7626)
  t887 = (v7626 - v8146)
  t888 = extract<31:24>(v8213)
  t889 = extract<23:16>(v8213)
  t890 = extract<15:8>(v8213)
  t891 = extract<31:0>(v8213)
  t892 = (extract<7:0>(v7626) & (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0))
  t893 = zext<?>(v8397)
  t894 = extract<63:56>(v8399)
  t895 = extract<55:48>(v8399)
  t896 = extract<47:40>(v8399)
  t897 = extract<39:32>(v8399)
  t898 = extract<31:24>(v8398)
  t899 = extract<23:16>(v8398)
  t900 = extract<15:8>(v8398)
  t901 = extract<63:56>(v8469)
  t902 = extract<55:48>(v8469)
  t903 = extract<47:40>(v8469)
  t904 = extract<39:32>(v8469)
  t905 = extract<31:24>(v8469)
  t906 = extract<23:16>(v8469)
  t907 = extract<15:8>(v8469)
  t908 = (v8500 - v8507)
  t909 = (((v8421 == 1) ? 0x1 : 0x0) & (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0))
  t910 = zext<?>(v8526)
  t911 = (extract<31:0>(v8524) & v8527)
  t912 = extract<63:56>(v8680)
  t913 = extract<55:48>(v8680)
  t914 = extract<47:40>(v8680)
  t915 = extract<39:32>(v8680)
  t916 = extract<31:24>(v8680)
  t917 = extract<23:16>(v8680)
  t918 = extract<15:8>(v8680)
  t919 = extract<63:56>(v8773)
  t920 = extract<55:48>(v8773)
  t921 = extract<47:40>(v8773)
  t922 = extract<39:32>(v8773)
  t923 = extract<31:24>(v8773)
  t924 = extract<23:16>(v8773)
  t925 = extract<15:8>(v8773)
  t926 = extract<63:56>(v8806)
  t927 = extract<55:48>(v8806)
  t928 = extract<47:40>(v8806)
  t929 = extract<39:32>(v8806)
  t930 = extract<31:24>(v8806)
  t931 = extract<23:16>(v8806)
  t932 = extract<15:8>(v8806)
  t933 = extract<63:56>(v8837)
  t934 = extract<55:48>(v8837)
  t935 = extract<47:40>(v8837)
  t936 = extract<39:32>(v8837)
  t937 = extract<31:24>(v8837)
  t938 = extract<23:16>(v8837)
  t939 = extract<15:8>(v8837)
  t940 = extract<63:56>(v8901)
  t941 = extract<55:48>(v8901)
  t942 = extract<47:40>(v8901)
  t943 = extract<39:32>(v8901)
  t944 = extract<31:24>(v8901)
  t945 = extract<23:16>(v8901)
  t946 = extract<15:8>(v8901)
  t947 = extract<63:56>(v9083)
  t948 = extract<55:48>(v9083)
  t949 = extract<47:40>(v9083)
  t950 = extract<39:32>(v9083)
  t951 = extract<31:24>(v9083)
  t952 = extract<23:16>(v9083)
  t953 = extract<15:8>(v9083)
  t954 = extract<63:56>(v9142)
  t955 = extract<55:48>(v9142)
  t956 = extract<47:40>(v9142)
  t957 = extract<39:32>(v9142)
  t958 = extract<31:24>(v9142)
  t959 = extract<23:16>(v9142)
  t960 = extract<15:8>(v9142)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418a468e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14021f564: mov rbp, rsp
    rbp = v2770;

    // 0x14021f56e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14021f576: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14021f585: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14021f5ac: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x14021f5be: mov rsi, rdx
    rsi = v2841;

    // 0x14021f5d1: imul r8, rax
    r8 = v2861;

    // 0x14021f606: mov rsi, rdx
    rsi = v2841;

    // 0x14021f619: imul r8, rax
    r8 = v2940;

    // 0x14021f644: imul rsi, rax
    rsi = v2998;

    // 0x14021f67d: mov r8, r14
    r8 = v2837;

    // 0x14021f680: xor r8, rdx
    r8 = t1;

    // 0x14021f683: imul r8, rdx
    r8 = t2;

    // 0x14021f687: mov rcx, r8
    rcx = v3086;

    // 0x14021f68a: shr rcx, 0x3c
    rcx = t3;

    // 0x14021f68e: mov r11, r8
    r11 = v3086;

    // 0x14021f691: shr r11, 0x20
    r11 = t4;

    // 0x14021f695: shr r11, cl
    r11 = t5;

    // 0x14021f6a2: mov r10, r14
    r10 = v2837;

    // 0x14021f6a5: xor r10, r9
    r10 = t6;

    // 0x14021f6a8: imul r10, r9
    r10 = t7;

    // 0x14021f6ac: mov rcx, r10
    rcx = v3126;

    // 0x14021f6af: shr rcx, 0x3c
    rcx = t8;

    // 0x14021f6b3: mov rsi, r10
    rsi = v3126;

    // 0x14021f6b6: shr rsi, 0x20
    rsi = t9;

    // 0x14021f6ba: shr rsi, cl
    rsi = t10;

    // 0x14021f6bd: xor r11, r8
    r11 = t11;

    // 0x14021f6c0: imul r11, rdx
    r11 = t12;

    // 0x14021f6c4: xor rsi, r10
    rsi = t13;

    // 0x14021f6c7: imul rsi, r9
    rsi = t14;

    // 0x14021f6d5: mov r9, r14
    r9 = v2837;

    // 0x14021f6d8: xor r9, r8
    r9 = t15;

    // 0x14021f6db: imul r9, r8
    r9 = t16;

    // 0x14021f6df: mov rcx, r9
    rcx = v3188;

    // 0x14021f6e2: shr rcx, 0x3c
    rcx = t17;

    // 0x14021f6e6: mov rdx, r9
    rdx = v3188;

    // 0x14021f6e9: shr rdx, 0x20
    rdx = t18;

    // 0x14021f6ed: shr rdx, cl
    rdx = t19;

    // 0x14021f6f0: xor rdx, r9
    rdx = t20;

    // 0x14021f6f3: imul rdx, r8
    rdx = t21;

    // 0x14021f6f7: xor rdx, rsi
    rdx = t22;

    // 0x14021f704: mov r9, r14
    r9 = v2837;

    // 0x14021f707: xor r9, r8
    r9 = t23;

    // 0x14021f70a: imul r9, r8
    r9 = t24;

    // 0x14021f70e: mov rcx, r9
    rcx = v3246;

    // 0x14021f711: shr rcx, 0x3c
    rcx = t25;

    // 0x14021f715: mov r10, r9
    r10 = v3246;

    // 0x14021f718: shr r10, 0x20
    r10 = t26;

    // 0x14021f71c: shr r10, cl
    r10 = t27;

    // 0x14021f729: xor rcx, rdx
    rcx = t28;

    // 0x14021f72c: xor r10, r9
    r10 = t29;

    // 0x14021f72f: imul r10, r8
    r10 = t30;

    // 0x14021f733: xor r10, rsi
    r10 = t31;

    // 0x14021f740: xor r8, r10
    r8 = t32;

    // 0x14021f743: xor r11, rsi
    r11 = t33;

    // 0x14021f757: add rdx, r11
    rdx = t34;

    // 0x14021f75c: or r8, rcx
    r8 = t35;

    // 0x14021f75f: sete bl
    rbx = t36;

    // 0x14021f76c: mov r9, r14
    r9 = v2837;

    // 0x14021f76f: xor r9, r8
    r9 = t37;

    // 0x14021f772: imul r9, r8
    r9 = t38;

    // 0x14021f776: mov rcx, r9
    rcx = v3366;

    // 0x14021f779: shr rcx, 0x3c
    rcx = t39;

    // 0x14021f77d: mov r10, r9
    r10 = v3366;

    // 0x14021f780: shr r10, 0x20
    r10 = t40;

    // 0x14021f784: shr r10, cl
    r10 = t41;

    // 0x14021f787: xor r10, r9
    r10 = t42;

    // 0x14021f78a: imul r10, r8
    r10 = t43;

    // 0x14021f78e: xor r10, rsi
    r10 = t44;

    // 0x14021f7a3: sete cl
    rcx = t45;

    // 0x14021f7a6: and ecx, ebx
    rcx = t46;

    // 0x14021f7a8: mov r13, rcx
    r13 = v3428;

    // 0x14021f7b9: mov r9, r14
    r9 = v2837;

    // 0x14021f7bc: xor r9, r8
    r9 = t47;

    // 0x14021f7bf: imul r9, r8
    r9 = t48;

    // 0x14021f7c3: mov rcx, r9
    rcx = v3459;

    // 0x14021f7c6: shr rcx, 0x3c
    rcx = t49;

    // 0x14021f7ca: mov rsi, r9
    rsi = v3459;

    // 0x14021f7cd: shr rsi, 0x20
    rsi = t50;

    // 0x14021f7d1: shr rsi, cl
    rsi = t51;

    // 0x14021f7de: mov r11, r14
    r11 = v2837;

    // 0x14021f7e1: xor r11, r10
    r11 = t52;

    // 0x14021f7e4: imul r11, r10
    r11 = t53;

    // 0x14021f7e8: mov rcx, r11
    rcx = v3499;

    // 0x14021f7eb: shr rcx, 0x3c
    rcx = t54;

    // 0x14021f7ef: mov rbx, r11
    rbx = v3499;

    // 0x14021f7f2: shr rbx, 0x20
    rbx = t55;

    // 0x14021f7f6: shr rbx, cl
    rbx = t56;

    // 0x14021f7f9: xor rsi, r9
    rsi = t57;

    // 0x14021f7fc: imul rsi, r8
    rsi = t58;

    // 0x14021f800: xor rbx, r11
    rbx = t59;

    // 0x14021f803: imul rbx, r10
    rbx = t60;

    // 0x14021f807: xor rbx, rsi
    rbx = t61;

    // 0x14021f814: xor r9, rbx
    r9 = t62;

    // 0x14021f821: mov r10, r14
    r10 = v2837;

    // 0x14021f824: xor r10, r8
    r10 = t63;

    // 0x14021f827: imul r10, r8
    r10 = t64;

    // 0x14021f82b: mov rcx, r10
    rcx = v3577;

    // 0x14021f82e: shr rcx, 0x3c
    rcx = t65;

    // 0x14021f832: mov r11, r10
    r11 = v3577;

    // 0x14021f835: shr r11, 0x20
    r11 = t66;

    // 0x14021f839: shr r11, cl
    r11 = t67;

    // 0x14021f83c: xor r11, r10
    r11 = t68;

    // 0x14021f83f: imul r11, r8
    r11 = t69;

    // 0x14021f843: xor r11, rsi
    r11 = t70;

    // 0x14021f850: xor rcx, r11
    rcx = t71;

    // 0x14021f853: imul rdx, r13
    rdx = t72;

    // 0x14021f86b: sub r8, rdx
    r8 = t73;

    // 0x14021f86e: imul r8, r10
    r8 = v3659;

    // 0x14021f872: or rcx, r9
    rcx = t74;

    // 0x14021f875: sete bl
    rbx = t75;

    // 0x14021f882: mov r10, r14
    r10 = v2837;

    // 0x14021f889: xor r10, r9
    r10 = t76;

    // 0x14021f88c: imul r10, r9
    r10 = t77;

    // 0x14021f890: mov rcx, r10
    rcx = v3702;

    // 0x14021f893: shr rcx, 0x3c
    rcx = t78;

    // 0x14021f897: mov r11, r10
    r11 = v3702;

    // 0x14021f89a: shr r11, 0x20
    r11 = t79;

    // 0x14021f89e: shr r11, cl
    r11 = t80;

    // 0x14021f8a1: xor r11, r10
    r11 = t81;

    // 0x14021f8a4: imul r11, r9
    r11 = t82;

    // 0x14021f8a8: and al, bl
    rax = t83;

    // 0x14021f8aa: xor r11, rsi
    r11 = t84;

    // 0x14021f8bf: sete cl
    rcx = t85;

    // 0x14021f8c2: movzx eax, al
    rax = t86;

    // 0x14021f8c5: and ecx, eax
    rcx = t87;

    // 0x14021f8c7: mov r10, rcx
    r10 = v3775;

    // 0x14021f8d8: mov r9, r14
    r9 = v2837;

    // 0x14021f8db: xor r9, rax
    r9 = t88;

    // 0x14021f8de: imul r9, rax
    r9 = t89;

    // 0x14021f8e2: mov rcx, r9
    rcx = v3806;

    // 0x14021f8e5: shr rcx, 0x3c
    rcx = t90;

    // 0x14021f8e9: mov r11, r9
    r11 = v3806;

    // 0x14021f8ec: shr r11, 0x20
    r11 = t91;

    // 0x14021f8f0: shr r11, cl
    r11 = t92;

    // 0x14021f8f3: xor r11, r9
    r11 = t93;

    // 0x14021f8f6: imul r11, rax
    r11 = t94;

    // 0x14021f8fa: xor r11, rsi
    r11 = t95;

    // 0x14021f901: add r8, rdx
    r8 = t96;

    // 0x14021f904: mov rax, r11
    rax = v3846;

    // 0x14021f907: sub rax, r8
    rax = t97;

    // 0x14021f914: add rcx, rax
    rcx = t98;

    // 0x14021f917: imul rcx, r10
    rcx = t99;

    // 0x14021f91b: mov rdx, rcx
    rdx = v3892;

    // 0x14021f92d: mov r11, r15
    r11 = v2807;

    // 0x14021f933: add rdx, r8
    rdx = t100;

    // 0x14021f936: mov r14, rdx
    r14 = v3919;

    // 0x14021f939: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14021f94b: mov r10, r13
    r10 = v3929;

    // 0x14021f94e: xor r10, r8
    r10 = v3931;

    // 0x14021f955: mov rcx, r10
    rcx = v3942;

    // 0x14021f95c: mov rsi, r10
    rsi = v3942;

    // 0x14021f970: mov r15, r13
    r15 = v3929;

    // 0x14021f973: xor r15, rbx
    r15 = v3971;

    // 0x14021f97a: mov rcx, r15
    rcx = v3982;

    // 0x14021f981: mov rdx, r15
    rdx = v3982;

    // 0x14021f9b3: mov r10, r13
    r10 = v3929;

    // 0x14021f9b6: xor r10, rsi
    r10 = v4049;

    // 0x14021f9bd: mov rcx, r10
    rcx = v4060;

    // 0x14021f9c4: mov rbx, r10
    rbx = v4060;

    // 0x14021f9fc: sub r15, r14
    r15 = t101;

    // 0x14021f9ff: imul r15, rsi
    r15 = v4140;

    // 0x14021fa14: mov r9, r12
    r9 = v2673;

    // 0x14021fa1b: mov r12, r13
    r12 = v3929;

    // 0x14021fa1e: xor r12, r8
    r12 = v4161;

    // 0x14021fa25: mov rcx, r12
    rcx = v4185;

    // 0x14021fa2c: mov r10, r12
    r10 = v4185;

    // 0x14021fa36: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14021fa3d: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14021fa45: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14021fa5a: mov r9, qword ptr [rbp - 8]
    r9 = v2900;

    // 0x14021fa89: mov r8, rcx
    r8 = v4309;

    // 0x14021fa9a: mov rsi, r13
    rsi = v3929;

    // 0x14021fa9d: xor rsi, rax
    rsi = v4329;

    // 0x14021faa4: mov rcx, rsi
    rcx = v4340;

    // 0x14021faab: mov rdi, rsi
    rdi = v4340;

    // 0x14021fac3: sub rdi, r14
    rdi = t102;

    // 0x14021fac6: sub rdi, r15
    rdi = t103;

    // 0x14021fad3: add r10, rdi
    r10 = t104;

    // 0x14021faf8: mov rdx, r13
    rdx = v3929;

    // 0x14021fafb: xor rdx, rax
    rdx = v4451;

    // 0x14021fb02: mov rcx, rdx
    rcx = v4462;

    // 0x14021fb09: mov rsi, rdx
    rsi = v4462;

    // 0x14021fb1d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2960;

    // 0x14021fb21: mov r8, qword ptr [rbp - 0x20]
    r8 = v4240;

    // 0x14021fb3a: mov rdi, r13
    rdi = v3929;

    // 0x14021fb3d: xor rdi, rax
    rdi = v4515;

    // 0x14021fb44: mov rcx, rdi
    rcx = v4526;

    // 0x14021fb4b: mov rdx, rdi
    rdx = v4526;

    // 0x14021fb69: mov r9, r13
    r9 = v3929;

    // 0x14021fb6c: xor r9, rax
    r9 = v4573;

    // 0x14021fb73: mov rcx, r9
    rcx = v4584;

    // 0x14021fb7a: mov rdi, r9
    rdi = v4584;

    // 0x14021fb81: shr rdi, cl
    rdi = v4599;

    // 0x14021fbae: lea rsi, [r15 + r10]
    rsi = v4148;

    // 0x14021fbb2: add rsi, r14
    rsi = t105;

    // 0x14021fbbf: sub rdi, rsi
    rdi = t106;

    // 0x14021fbca: imul rdi, r8
    rdi = v4670;

    // 0x14021fbde: mov r14, r13
    r14 = v3929;

    // 0x14021fbe1: xor r14, r9
    r14 = v4704;

    // 0x14021fbe8: mov rcx, r14
    rcx = v4715;

    // 0x14021fbef: mov r11, r14
    r11 = v4715;

    // 0x14021fc03: mov r8, qword ptr [rbp - 0x18]
    r8 = v3018;

    // 0x14021fc07: mov r12, qword ptr [rbp - 0x80]
    r12 = v3056;

    // 0x14021fc3f: mov r11, r13
    r11 = v3929;

    // 0x14021fc42: xor r11, r9
    r11 = v4814;

    // 0x14021fc49: mov rcx, r11
    rcx = v4825;

    // 0x14021fc50: mov rax, r11
    rax = v4825;

    // 0x14021fc64: mov rcx, rax
    rcx = v4865;

    // 0x14021fc67: sub rcx, qword ptr [rbp - 0x30]
    rcx = t107;

    // 0x14021fc6b: sub rcx, r15
    rcx = t108;

    // 0x14021fc6e: sub rcx, r10
    rcx = v4882;

    // 0x14021fc71: sub rcx, rdi
    rcx = t109;

    // 0x14021fc7e: add rdx, rcx
    rdx = t110;

    // 0x14021fc81: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4214;

    // 0x14021fc85: add rsi, rcx
    rsi = t111;

    // 0x14021fc88: add rsi, rdi
    rsi = t112;

    // 0x14021fc8f: add rsi, rdx
    rsi = v4926;

    // 0x14021fc9c: add rsi, rdx
    rsi = t113;

    // 0x14021fc9f: add rsi, 0x6cf4
    rsi = t114;

    // 0x14021fcaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x14021fcb2: mov r11, qword ptr [rbp - 0x50]
    r11 = v4227;

    // 0x14021fcb6: mov rdi, r11
    rdi = v4988;

    // 0x14021fcb9: mov r9, qword ptr [rbp - 0x60]
    r9 = v2837;

    // 0x14021fcbd: sub rdi, r9
    rdi = t115;

    // 0x14021fcc0: mov r14, qword ptr [rbp - 0x68]
    r14 = v3639;

    // 0x14021fcc4: mov r10, qword ptr [rbp - 0x58]
    r10 = v3775;

    // 0x14021fcc8: or r14, r10
    r14 = t116;

    // 0x14021fccb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4125;

    // 0x14021fccf: mov r15, qword ptr [rbp - 0x10]
    r15 = v4678;

    // 0x14021fcd3: or rsi, r15
    rsi = v5013;

    // 0x14021fcd6: or rsi, r8
    rsi = v5017;

    // 0x14021fcd9: or rsi, r14
    rsi = t117;

    // 0x14021fcdc: or rsi, qword ptr [rbp - 8]
    rsi = v5031;

    // 0x14021fce0: imul rdi, rsi
    rdi = t118;

    // 0x14021fce4: add rdi, r9
    rdi = t119;

    // 0x14021fcec: mov rdi, r9
    rdi = v4992;

    // 0x14021fcef: sub rdi, r11
    rdi = t120;

    // 0x14021fcf2: imul rdi, rsi
    rdi = t121;

    // 0x14021fcf6: add rdi, r11
    rdi = t122;

    // 0x14021fd01: sub r13, r11
    r13 = t123;

    // 0x14021fd04: imul r13, rsi
    r13 = t124;

    // 0x14021fd08: add r13, r11
    r13 = t125;

    // 0x14021fd1d: mov r11, qword ptr [rbp - 0x40]
    r11 = v3915;

    // 0x14021fd24: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4240;

    // 0x14021fd28: sub rbx, rdi
    rbx = t126;

    // 0x14021fd35: add r9, rbx
    r9 = t127;

    // 0x14021fd38: imul r9, rsi
    r9 = t128;

    // 0x14021fd49: add rsi, r9
    rsi = t129;

    // 0x14021fd61: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3311;

    // 0x14021fd68: add rbx, rcx
    rbx = t130;

    // 0x14021fd6b: sub rdi, rbx
    rdi = t131;

    // 0x14021fd78: add rsi, rdi
    rsi = t132;

    // 0x14021fd85: add rdi, qword ptr [rbp - 0x70]
    rdi = t133;

    // 0x14021fd89: imul rdi, r10
    rdi = t134;

    // 0x14021fd94: sub r9, rdi
    r9 = t135;

    // 0x14021fd97: imul r9, r15
    r9 = v5249;

    // 0x14021fd9b: sub rax, rdi
    rax = t136;

    // 0x14021fd9e: sub rax, r9
    rax = t137;

    // 0x14021fdab: add r10, rax
    r10 = t138;

    // 0x14021fdb2: or r8, r15
    r8 = v5015;

    // 0x14021fdc2: imul rsi, r14
    rsi = t139;

    // 0x14021fdc6: sub rax, rbx
    rax = t140;

    // 0x14021fdc9: sub rax, rsi
    rax = t141;

    // 0x14021fdd6: add r11, rax
    r11 = t142;

    // 0x14021fdd9: add rsi, rbx
    rsi = t143;

    // 0x14021fde6: add rax, rsi
    rax = t144;

    // 0x14021fde9: imul r11, r8
    r11 = v5329;

    // 0x14021fded: add rax, r11
    rax = t145;

    // 0x14021fdf8: mov r11, qword ptr [rbp - 0x90]
    r11 = v2794;

    // 0x14021fdff: mov rax, rcx
    rax = v4916;

    // 0x14021fe05: add rax, rdi
    rax = t146;

    // 0x14021fe08: add rax, r9
    rax = t147;

    // 0x14021fe0b: mov rsi, rax
    rsi = v5398;

    // 0x14021fe18: add rax, rsi
    rax = t148;

    // 0x14021fe1b: add rax, r10
    rax = v5410;

    // 0x14021fe26: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3428;

    // 0x14021fe2a: imul rdx, rsi
    rdx = t149;

    // 0x14021fe38: imul rax, rsi
    rax = t150;

    // 0x14021fe46: add rsi, rax
    rsi = t151;

    // 0x14021fe49: imul rsi, r14
    rsi = t152;

    // 0x14021fe4d: mov r9, qword ptr [rbp - 8]
    r9 = v4309;

    // 0x14021fe51: or r9, qword ptr [rbp - 0x28]
    r9 = v4125;

    // 0x14021fe55: sub rax, rsi
    rax = t153;

    // 0x14021fe62: add rdi, rax
    rdi = t154;

    // 0x14021fe65: imul rdi, r9
    rdi = v5482;

    // 0x14021fe69: sub rax, rdi
    rax = t155;

    // 0x14021fe76: add r9, rax
    r9 = t156;

    // 0x14021fe79: imul r9, r8
    r9 = v5504;

    // 0x14021fe7d: add rdx, r11
    rdx = t157;

    // 0x14021fe80: add rdx, rsi
    rdx = t158;

    // 0x14021fe83: add rdx, rdi
    rdx = t159;

    // 0x14021fe86: add rdx, r9
    rdx = t160;

    // 0x14021fe93: add rax, rdx
    rax = t161;

    // 0x14021fe96: add rax, qword ptr [rbp - 0x18]
    rax = t162;

    // 0x14021fea1: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5359;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5418;

    // 0x14038d534: mov rsp, r12
    rsp = v4975;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t163;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;

    // 0x14038d54f: add rsp, rax
    rsp = t175;

    // 0x14038d56b: mov r12, rsp
    r12 = v6387;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t176;

    // 0x14038d572: sub rsp, 8
    rsp = t177;

    // 0x14019c40d: mov rax, qword ptr [r12]
    rax = v4956;

    // 0x14019c41b: add rcx, rax
    rcx = t178;

    // 0x14019c42c: add rdx, rax
    rdx = t179;

    // 0x14019c437: add rcx, qword ptr [r12 + 0xc0]
    rcx = t180;

    // 0x14019c449: add rax, rcx
    rax = t181;

    // 0x14021f563: push rbp
    rsp = t182;

    // 0x14021f564: mov rbp, rsp
    rbp = v6479;

    // 0x14021f567: sub rsp, 0x98
    rsp = t183;

    // 0x14021f585: mov r15, qword ptr [r12 + 0x198]
    r15 = v6440;

    // 0x14021f597: xor rdi, r15
    rdi = t184;

    // 0x14021f5a9: seta al
    rax = t185;

    // 0x14021f5ac: mov r14, qword ptr [r12 + 0xe8]
    r14 = v5082;

    // 0x14021f5b4: lea rdx, [rbp - 0x98]
    rdx = t186;

    // 0x14021f5bb: sub rdx, rcx
    rdx = t187;

    // 0x14021f5be: mov rsi, rdx
    rsi = v6550;

    // 0x14021f5c1: sub rsi, rdi
    rsi = t188;

    // 0x14021f5ce: add r8, rsi
    r8 = t189;

    // 0x14021f5d1: imul r8, rax
    r8 = t190;

    // 0x14021f5d5: add rdi, rcx
    rdi = t191;

    // 0x14021f5d8: add rdi, r8
    rdi = t192;

    // 0x14021f5e5: xor rsi, r15
    rsi = t193;

    // 0x14021f5f2: add r8, rsi
    r8 = t194;

    // 0x14021f603: xor r11, r15
    r11 = t195;

    // 0x14021f606: mov rsi, rdx
    rsi = v6550;

    // 0x14021f609: sub rsi, r11
    rsi = t196;

    // 0x14021f616: add r8, rsi
    r8 = t197;

    // 0x14021f619: imul r8, rax
    r8 = t198;

    // 0x14021f61d: add r11, rcx
    r11 = t199;

    // 0x14021f620: add r11, r8
    r11 = t200;

    // 0x14021f631: xor r8, r15
    r8 = t201;

    // 0x14021f634: sub rdx, r8
    rdx = t202;

    // 0x14021f641: add rsi, rdx
    rsi = t203;

    // 0x14021f644: imul rsi, rax
    rsi = t204;

    // 0x14021f648: add r8, rcx
    r8 = t205;

    // 0x14021f64b: add r8, rsi
    r8 = t206;

    // 0x14021f65c: xor rcx, r15
    rcx = t207;

    // 0x14021f66c: add rdx, rcx
    rdx = t208;

    // 0x14021f67d: mov r8, r14
    r8 = v6546;

    // 0x14021f680: xor r8, rdx
    r8 = t209;

    // 0x14021f683: imul r8, rdx
    r8 = t210;

    // 0x14021f687: mov rcx, r8
    rcx = v6795;

    // 0x14021f68a: shr rcx, 0x3c
    rcx = t211;

    // 0x14021f68e: mov r11, r8
    r11 = v6795;

    // 0x14021f691: shr r11, 0x20
    r11 = t212;

    // 0x14021f695: shr r11, cl
    r11 = t213;

    // 0x14021f6a2: mov r10, r14
    r10 = v6546;

    // 0x14021f6a5: xor r10, r9
    r10 = t214;

    // 0x14021f6a8: imul r10, r9
    r10 = t215;

    // 0x14021f6ac: mov rcx, r10
    rcx = v6835;

    // 0x14021f6af: shr rcx, 0x3c
    rcx = t216;

    // 0x14021f6b3: mov rsi, r10
    rsi = v6835;

    // 0x14021f6b6: shr rsi, 0x20
    rsi = t217;

    // 0x14021f6ba: shr rsi, cl
    rsi = t218;

    // 0x14021f6bd: xor r11, r8
    r11 = t219;

    // 0x14021f6c0: imul r11, rdx
    r11 = t220;

    // 0x14021f6c4: xor rsi, r10
    rsi = t221;

    // 0x14021f6c7: imul rsi, r9
    rsi = t222;

    // 0x14021f6d5: mov r9, r14
    r9 = v6546;

    // 0x14021f6d8: xor r9, r8
    r9 = t223;

    // 0x14021f6db: imul r9, r8
    r9 = t224;

    // 0x14021f6df: mov rcx, r9
    rcx = v6897;

    // 0x14021f6e2: shr rcx, 0x3c
    rcx = t225;

    // 0x14021f6e6: mov rdx, r9
    rdx = v6897;

    // 0x14021f6e9: shr rdx, 0x20
    rdx = t226;

    // 0x14021f6ed: shr rdx, cl
    rdx = t227;

    // 0x14021f6f0: xor rdx, r9
    rdx = t228;

    // 0x14021f6f3: imul rdx, r8
    rdx = t229;

    // 0x14021f6f7: xor rdx, rsi
    rdx = t230;

    // 0x14021f704: mov r9, r14
    r9 = v6546;

    // 0x14021f707: xor r9, r8
    r9 = t231;

    // 0x14021f70a: imul r9, r8
    r9 = t232;

    // 0x14021f70e: mov rcx, r9
    rcx = v6955;

    // 0x14021f711: shr rcx, 0x3c
    rcx = t233;

    // 0x14021f715: mov r10, r9
    r10 = v6955;

    // 0x14021f718: shr r10, 0x20
    r10 = t234;

    // 0x14021f71c: shr r10, cl
    r10 = t235;

    // 0x14021f729: xor rcx, rdx
    rcx = t236;

    // 0x14021f72c: xor r10, r9
    r10 = t237;

    // 0x14021f72f: imul r10, r8
    r10 = t238;

    // 0x14021f733: xor r10, rsi
    r10 = t239;

    // 0x14021f740: xor r8, r10
    r8 = t240;

    // 0x14021f743: xor r11, rsi
    r11 = t241;

    // 0x14021f757: add rdx, r11
    rdx = t242;

    // 0x14021f75c: or r8, rcx
    r8 = t243;

    // 0x14021f75f: sete bl
    rbx = t244;

    // 0x14021f76c: mov r9, r14
    r9 = v6546;

    // 0x14021f76f: xor r9, r8
    r9 = t245;

    // 0x14021f772: imul r9, r8
    r9 = t246;

    // 0x14021f776: mov rcx, r9
    rcx = v7075;

    // 0x14021f779: shr rcx, 0x3c
    rcx = t247;

    // 0x14021f77d: mov r10, r9
    r10 = v7075;

    // 0x14021f780: shr r10, 0x20
    r10 = t248;

    // 0x14021f784: shr r10, cl
    r10 = t249;

    // 0x14021f787: xor r10, r9
    r10 = t250;

    // 0x14021f78a: imul r10, r8
    r10 = t251;

    // 0x14021f78e: xor r10, rsi
    r10 = t252;

    // 0x14021f7a3: sete cl
    rcx = t253;

    // 0x14021f7a6: and ecx, ebx
    rcx = t254;

    // 0x14021f7a8: mov r13, rcx
    r13 = v7137;

    // 0x14021f7b9: mov r9, r14
    r9 = v6546;

    // 0x14021f7bc: xor r9, r8
    r9 = t255;

    // 0x14021f7bf: imul r9, r8
    r9 = t256;

    // 0x14021f7c3: mov rcx, r9
    rcx = v7168;

    // 0x14021f7c6: shr rcx, 0x3c
    rcx = t257;

    // 0x14021f7ca: mov rsi, r9
    rsi = v7168;

    // 0x14021f7cd: shr rsi, 0x20
    rsi = t258;

    // 0x14021f7d1: shr rsi, cl
    rsi = t259;

    // 0x14021f7de: mov r11, r14
    r11 = v6546;

    // 0x14021f7e1: xor r11, r10
    r11 = t260;

    // 0x14021f7e4: imul r11, r10
    r11 = t261;

    // 0x14021f7e8: mov rcx, r11
    rcx = v7208;

    // 0x14021f7eb: shr rcx, 0x3c
    rcx = t262;

    // 0x14021f7ef: mov rbx, r11
    rbx = v7208;

    // 0x14021f7f2: shr rbx, 0x20
    rbx = t263;

    // 0x14021f7f6: shr rbx, cl
    rbx = t264;

    // 0x14021f7f9: xor rsi, r9
    rsi = t265;

    // 0x14021f7fc: imul rsi, r8
    rsi = t266;

    // 0x14021f800: xor rbx, r11
    rbx = t267;

    // 0x14021f803: imul rbx, r10
    rbx = t268;

    // 0x14021f807: xor rbx, rsi
    rbx = t269;

    // 0x14021f814: xor r9, rbx
    r9 = t270;

    // 0x14021f821: mov r10, r14
    r10 = v6546;

    // 0x14021f824: xor r10, r8
    r10 = t271;

    // 0x14021f827: imul r10, r8
    r10 = t272;

    // 0x14021f82b: mov rcx, r10
    rcx = v7286;

    // 0x14021f82e: shr rcx, 0x3c
    rcx = t273;

    // 0x14021f832: mov r11, r10
    r11 = v7286;

    // 0x14021f835: shr r11, 0x20
    r11 = t274;

    // 0x14021f839: shr r11, cl
    r11 = t275;

    // 0x14021f83c: xor r11, r10
    r11 = t276;

    // 0x14021f83f: imul r11, r8
    r11 = t277;

    // 0x14021f843: xor r11, rsi
    r11 = t278;

    // 0x14021f850: xor rcx, r11
    rcx = t279;

    // 0x14021f853: imul rdx, r13
    rdx = t280;

    // 0x14021f857: mov r10d, r15d
    r10 = t281;

    // 0x14021f85a: and r10d, eax
    r10 = t282;

    // 0x14021f86b: sub r8, rdx
    r8 = t283;

    // 0x14021f86e: imul r8, r10
    r8 = t284;

    // 0x14021f872: or rcx, r9
    rcx = t285;

    // 0x14021f875: sete bl
    rbx = t286;

    // 0x14021f882: mov r10, r14
    r10 = v6546;

    // 0x14021f889: xor r10, r9
    r10 = t287;

    // 0x14021f88c: imul r10, r9
    r10 = t288;

    // 0x14021f890: mov rcx, r10
    rcx = v7413;

    // 0x14021f893: shr rcx, 0x3c
    rcx = t289;

    // 0x14021f897: mov r11, r10
    r11 = v7413;

    // 0x14021f89a: shr r11, 0x20
    r11 = t290;

    // 0x14021f89e: shr r11, cl
    r11 = t291;

    // 0x14021f8a1: xor r11, r10
    r11 = t292;

    // 0x14021f8a4: imul r11, r9
    r11 = t293;

    // 0x14021f8a8: and al, bl
    rax = t294;

    // 0x14021f8aa: xor r11, rsi
    r11 = t295;

    // 0x14021f8bf: sete cl
    rcx = t296;

    // 0x14021f8c2: movzx eax, al
    rax = t297;

    // 0x14021f8c5: and ecx, eax
    rcx = t298;

    // 0x14021f8c7: mov r10, rcx
    r10 = v7486;

    // 0x14021f8d8: mov r9, r14
    r9 = v6546;

    // 0x14021f8db: xor r9, rax
    r9 = t299;

    // 0x14021f8de: imul r9, rax
    r9 = t300;

    // 0x14021f8e2: mov rcx, r9
    rcx = v7517;

    // 0x14021f8e5: shr rcx, 0x3c
    rcx = t301;

    // 0x14021f8e9: mov r11, r9
    r11 = v7517;

    // 0x14021f8ec: shr r11, 0x20
    r11 = t302;

    // 0x14021f8f0: shr r11, cl
    r11 = t303;

    // 0x14021f8f3: xor r11, r9
    r11 = t304;

    // 0x14021f8f6: imul r11, rax
    r11 = t305;

    // 0x14021f8fa: xor r11, rsi
    r11 = t306;

    // 0x14021f901: add r8, rdx
    r8 = t307;

    // 0x14021f904: mov rax, r11
    rax = v7557;

    // 0x14021f907: sub rax, r8
    rax = t308;

    // 0x14021f914: add rcx, rax
    rcx = t309;

    // 0x14021f917: imul rcx, r10
    rcx = t310;

    // 0x14021f91b: mov rdx, rcx
    rdx = v7603;

    // 0x14021f92d: mov r11, r15
    r11 = v6516;

    // 0x14021f930: seta al
    rax = t311;

    // 0x14021f933: add rdx, r8
    rdx = t312;

    // 0x14021f936: mov r14, rdx
    r14 = v7630;

    // 0x14021f939: mov r13, qword ptr [r12 + 0xf0]
    r13 = v5113;

    // 0x14021f94b: mov r10, r13
    r10 = v7640;

    // 0x14021f94e: xor r10, r8
    r10 = t313;

    // 0x14021f951: imul r10, r8
    r10 = t314;

    // 0x14021f955: mov rcx, r10
    rcx = v7653;

    // 0x14021f958: shr rcx, 0x3c
    rcx = t315;

    // 0x14021f95c: mov rsi, r10
    rsi = v7653;

    // 0x14021f95f: shr rsi, 0x20
    rsi = t316;

    // 0x14021f963: shr rsi, cl
    rsi = t317;

    // 0x14021f970: mov r15, r13
    r15 = v7640;

    // 0x14021f973: xor r15, rbx
    r15 = t318;

    // 0x14021f976: imul r15, rbx
    r15 = t319;

    // 0x14021f97a: mov rcx, r15
    rcx = v7693;

    // 0x14021f97d: shr rcx, 0x3c
    rcx = t320;

    // 0x14021f981: mov rdx, r15
    rdx = v7693;

    // 0x14021f984: shr rdx, 0x20
    rdx = t321;

    // 0x14021f988: shr rdx, cl
    rdx = t322;

    // 0x14021f98b: xor rsi, r10
    rsi = t323;

    // 0x14021f98e: imul rsi, r8
    rsi = t324;

    // 0x14021f992: xor rdx, r15
    rdx = t325;

    // 0x14021f995: imul rdx, rbx
    rdx = t326;

    // 0x14021f999: xor rsi, rdx
    rsi = t327;

    // 0x14021f9a6: xor r8, rsi
    r8 = t328;

    // 0x14021f9b3: mov r10, r13
    r10 = v7640;

    // 0x14021f9b6: xor r10, rsi
    r10 = t329;

    // 0x14021f9b9: imul r10, rsi
    r10 = t330;

    // 0x14021f9bd: mov rcx, r10
    rcx = v7771;

    // 0x14021f9c0: shr rcx, 0x3c
    rcx = t331;

    // 0x14021f9c4: mov rbx, r10
    rbx = v7771;

    // 0x14021f9c7: shr rbx, 0x20
    rbx = t332;

    // 0x14021f9cb: shr rbx, cl
    rbx = t333;

    // 0x14021f9ce: xor rbx, r10
    rbx = t334;

    // 0x14021f9d1: imul rbx, rsi
    rbx = t335;

    // 0x14021f9d5: xor rbx, rdx
    rbx = t336;

    // 0x14021f9e2: xor rcx, rbx
    rcx = t337;

    // 0x14021f9e5: mov esi, r11d
    rsi = t338;

    // 0x14021f9e8: and esi, eax
    rsi = t339;

    // 0x14021f9ea: movzx esi, sil
    rsi = t340;

    // 0x14021f9fc: sub r15, r14
    r15 = t341;

    // 0x14021f9ff: imul r15, rsi
    r15 = t342;

    // 0x14021fa03: or rcx, r8
    rcx = t343;

    // 0x14021fa06: sete sil
    rsi = t344;

    // 0x14021fa14: mov r9, r12
    r9 = v6396;

    // 0x14021fa1b: mov r12, r13
    r12 = v7640;

    // 0x14021fa1e: xor r12, r8
    r12 = t345;

    // 0x14021fa21: imul r12, r8
    r12 = t346;

    // 0x14021fa25: mov rcx, r12
    rcx = v7900;

    // 0x14021fa28: shr rcx, 0x3c
    rcx = t347;

    // 0x14021fa2c: mov r10, r12
    r10 = v7900;

    // 0x14021fa2f: shr r10, 0x20
    r10 = t348;

    // 0x14021fa33: shr r10, cl
    r10 = t349;

    // 0x14021fa36: mov rcx, qword ptr [r9]
    rcx = v6419;

    // 0x14021fa3d: mov rcx, qword ptr [r9 + 8]
    rcx = v5049;

    // 0x14021fa45: mov rcx, qword ptr [r9 + 0x170]
    rcx = v5177;

    // 0x14021fa5a: mov r9, qword ptr [rbp - 8]
    r9 = v6609;

    // 0x14021fa62: xor r10, r12
    r10 = t350;

    // 0x14021fa65: imul r10, r8
    r10 = t351;

    // 0x14021fa69: and al, sil
    rax = t352;

    // 0x14021fa6c: xor r10, rdx
    r10 = t353;

    // 0x14021fa81: sete cl
    rcx = t354;

    // 0x14021fa84: movzx eax, al
    rax = t355;

    // 0x14021fa87: and ecx, eax
    rcx = t356;

    // 0x14021fa89: mov r8, rcx
    r8 = v8027;

    // 0x14021fa9a: mov rsi, r13
    rsi = v7640;

    // 0x14021fa9d: xor rsi, rax
    rsi = t357;

    // 0x14021faa0: imul rsi, rax
    rsi = t358;

    // 0x14021faa4: mov rcx, rsi
    rcx = v8058;

    // 0x14021faa7: shr rcx, 0x3c
    rcx = t359;

    // 0x14021faab: mov rdi, rsi
    rdi = v8058;

    // 0x14021faae: shr rdi, 0x20
    rdi = t360;

    // 0x14021fab2: shr rdi, cl
    rdi = t361;

    // 0x14021fab5: xor rdi, rsi
    rdi = t362;

    // 0x14021fab8: imul rdi, rax
    rdi = t363;

    // 0x14021fabc: xor rdi, rdx
    rdi = t364;

    // 0x14021fac3: sub rdi, r14
    rdi = t365;

    // 0x14021fac6: sub rdi, r15
    rdi = t366;

    // 0x14021fad3: add r10, rdi
    r10 = t367;

    // 0x14021fad6: imul r10, r8
    r10 = t368;

    // 0x14021faeb: seta bl
    rbx = t369;

    // 0x14021faf8: mov rdx, r13
    rdx = v7640;

    // 0x14021fafb: xor rdx, rax
    rdx = t370;

    // 0x14021fafe: imul rdx, rax
    rdx = t371;

    // 0x14021fb02: mov rcx, rdx
    rcx = v8180;

    // 0x14021fb05: shr rcx, 0x3c
    rcx = t372;

    // 0x14021fb09: mov rsi, rdx
    rsi = v8180;

    // 0x14021fb0c: shr rsi, 0x20
    rsi = t373;

    // 0x14021fb10: shr rsi, cl
    rsi = t374;

    // 0x14021fb1d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6669;

    // 0x14021fb21: mov r8, qword ptr [rbp - 0x20]
    r8 = v7955;

    // 0x14021fb29: xor rsi, rdx
    rsi = t375;

    // 0x14021fb2c: imul rsi, rax
    rsi = t376;

    // 0x14021fb3a: mov rdi, r13
    rdi = v7640;

    // 0x14021fb3d: xor rdi, rax
    rdi = t377;

    // 0x14021fb40: imul rdi, rax
    rdi = t378;

    // 0x14021fb44: mov rcx, rdi
    rcx = v8244;

    // 0x14021fb47: shr rcx, 0x3c
    rcx = t379;

    // 0x14021fb4b: mov rdx, rdi
    rdx = v8244;

    // 0x14021fb4e: shr rdx, 0x20
    rdx = t380;

    // 0x14021fb52: shr rdx, cl
    rdx = t381;

    // 0x14021fb55: xor rdx, rdi
    rdx = t382;

    // 0x14021fb58: imul rdx, rax
    rdx = t383;

    // 0x14021fb5c: xor rsi, rdx
    rsi = t384;

    // 0x14021fb69: mov r9, r13
    r9 = v7640;

    // 0x14021fb6c: xor r9, rax
    r9 = t385;

    // 0x14021fb6f: imul r9, rax
    r9 = t386;

    // 0x14021fb73: mov rcx, r9
    rcx = v8302;

    // 0x14021fb76: shr rcx, 0x3c
    rcx = t387;

    // 0x14021fb7a: mov rdi, r9
    rdi = v8302;

    // 0x14021fb7d: shr rdi, 0x20
    rdi = t388;

    // 0x14021fb81: shr rdi, cl
    rdi = t389;

    // 0x14021fb8e: xor rcx, rsi
    rcx = t390;

    // 0x14021fb91: xor rdi, r9
    rdi = t391;

    // 0x14021fb94: imul rdi, rax
    rdi = t392;

    // 0x14021fb98: xor rdi, rdx
    rdi = t393;

    // 0x14021fba5: xor rax, rdi
    rax = t394;

    // 0x14021fba8: mov r9d, r11d
    r9 = t395;

    // 0x14021fbab: and r9b, bl
    r9 = t396;

    // 0x14021fbae: lea rsi, [r15 + r10]
    rsi = t397;

    // 0x14021fbb2: add rsi, r14
    rsi = t398;

    // 0x14021fbbf: sub rdi, rsi
    rdi = t399;

    // 0x14021fbc2: movzx r8d, r9b
    r8 = t400;

    // 0x14021fbca: imul rdi, r8
    rdi = t401;

    // 0x14021fbce: or rax, rcx
    rax = t402;

    // 0x14021fbd1: sete al
    rax = t403;

    // 0x14021fbde: mov r14, r13
    r14 = v7640;

    // 0x14021fbe1: xor r14, r9
    r14 = t404;

    // 0x14021fbe4: imul r14, r9
    r14 = t405;

    // 0x14021fbe8: mov rcx, r14
    rcx = v8436;

    // 0x14021fbeb: shr rcx, 0x3c
    rcx = t406;

    // 0x14021fbef: mov r11, r14
    r11 = v8436;

    // 0x14021fbf2: shr r11, 0x20
    r11 = t407;

    // 0x14021fbf6: shr r11, cl
    r11 = t408;

    // 0x14021fc03: mov r8, qword ptr [rbp - 0x18]
    r8 = v6727;

    // 0x14021fc07: mov r12, qword ptr [rbp - 0x80]
    r12 = v6765;

    // 0x14021fc0f: xor r11, r14
    r11 = t409;

    // 0x14021fc12: imul r11, r9
    r11 = t410;

    // 0x14021fc16: and al, bl
    rax = t411;

    // 0x14021fc18: xor r11, rdx
    r11 = t412;

    // 0x14021fc2b: sete r8b
    r8 = t413;

    // 0x14021fc2f: movzx eax, al
    rax = t414;

    // 0x14021fc32: and r8d, eax
    r8 = t415;

    // 0x14021fc3f: mov r11, r13
    r11 = v7640;

    // 0x14021fc42: xor r11, r9
    r11 = t416;

    // 0x14021fc45: imul r11, r9
    r11 = t417;

    // 0x14021fc49: mov rcx, r11
    rcx = v8549;

    // 0x14021fc4c: shr rcx, 0x3c
    rcx = t418;

    // 0x14021fc50: mov rax, r11
    rax = v8549;

    // 0x14021fc53: shr rax, 0x20
    rax = t419;

    // 0x14021fc57: shr rax, cl
    rax = t420;

    // 0x14021fc5a: xor rax, r11
    rax = t421;

    // 0x14021fc5d: imul rax, r9
    rax = t422;

    // 0x14021fc61: xor rax, rdx
    rax = t423;

    // 0x14021fc64: mov rcx, rax
    rcx = v8589;

    // 0x14021fc67: sub rcx, qword ptr [rbp - 0x30]
    rcx = t424;

    // 0x14021fc6b: sub rcx, r15
    rcx = t425;

    // 0x14021fc6e: sub rcx, r10
    rcx = t426;

    // 0x14021fc71: sub rcx, rdi
    rcx = t427;

    // 0x14021fc7e: add rdx, rcx
    rdx = t428;

    // 0x14021fc81: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7929;

    // 0x14021fc85: add rsi, rcx
    rsi = t429;

    // 0x14021fc88: add rsi, rdi
    rsi = t430;

    // 0x14021fc8b: imul rdx, r8
    rdx = t431;

    // 0x14021fc8f: add rsi, rdx
    rsi = t432;

    // 0x14021fc9c: add rsi, rdx
    rsi = t433;

    // 0x14021fc9f: add rsi, 0x6cf4
    rsi = t434;

    // 0x14021fcaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v6396;

    // 0x14021fcb2: mov r11, qword ptr [rbp - 0x50]
    r11 = v7942;

    // 0x14021fcb6: mov rdi, r11
    rdi = v8712;

    // 0x14021fcb9: mov r9, qword ptr [rbp - 0x60]
    r9 = v6546;

    // 0x14021fcbd: sub rdi, r9
    rdi = t435;

    // 0x14021fcc0: mov r14, qword ptr [rbp - 0x68]
    r14 = v7350;

    // 0x14021fcc4: mov r10, qword ptr [rbp - 0x58]
    r10 = v7486;

    // 0x14021fcc8: or r14, r10
    r14 = t436;

    // 0x14021fccb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7840;

    // 0x14021fccf: mov r15, qword ptr [rbp - 0x10]
    r15 = v8399;

    // 0x14021fcd3: or rsi, r15
    rsi = t437;

    // 0x14021fcd6: or rsi, r8
    rsi = t438;

    // 0x14021fcd9: or rsi, r14
    rsi = t439;

    // 0x14021fcdc: or rsi, qword ptr [rbp - 8]
    rsi = t440;

    // 0x14021fce0: imul rdi, rsi
    rdi = t441;

    // 0x14021fce4: add rdi, r9
    rdi = t442;

    // 0x14021fcec: mov rdi, r9
    rdi = v8716;

    // 0x14021fcef: sub rdi, r11
    rdi = t443;

    // 0x14021fcf2: imul rdi, rsi
    rdi = t444;

    // 0x14021fcf6: add rdi, r11
    rdi = t445;

    // 0x14021fd01: sub r13, r11
    r13 = t446;

    // 0x14021fd04: imul r13, rsi
    r13 = t447;

    // 0x14021fd08: add r13, r11
    r13 = t448;

    // 0x14021fd1d: mov r11, qword ptr [rbp - 0x40]
    r11 = v7626;

    // 0x14021fd21: xor rdi, r11
    rdi = t449;

    // 0x14021fd24: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7955;

    // 0x14021fd28: sub rbx, rdi
    rbx = t450;

    // 0x14021fd35: add r9, rbx
    r9 = t451;

    // 0x14021fd38: imul r9, rsi
    r9 = t452;

    // 0x14021fd46: add rsi, rdi
    rsi = t453;

    // 0x14021fd49: add rsi, r9
    rsi = t454;

    // 0x14021fd5e: xor rdi, r11
    rdi = t455;

    // 0x14021fd61: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7020;

    // 0x14021fd68: add rbx, rcx
    rbx = t456;

    // 0x14021fd6b: sub rdi, rbx
    rdi = t457;

    // 0x14021fd78: add rsi, rdi
    rsi = t458;

    // 0x14021fd85: add rdi, qword ptr [rbp - 0x70]
    rdi = t459;

    // 0x14021fd89: imul rdi, r10
    rdi = t460;

    // 0x14021fd94: sub r9, rdi
    r9 = t461;

    // 0x14021fd97: imul r9, r15
    r9 = t462;

    // 0x14021fd9b: sub rax, rdi
    rax = t463;

    // 0x14021fd9e: sub rax, r9
    rax = t464;

    // 0x14021fdab: add r10, rax
    r10 = t465;

    // 0x14021fdae: imul r10, r8
    r10 = t466;

    // 0x14021fdb2: or r8, r15
    r8 = t467;

    // 0x14021fdbf: xor rax, r11
    rax = t468;

    // 0x14021fdc2: imul rsi, r14
    rsi = t469;

    // 0x14021fdc6: sub rax, rbx
    rax = t470;

    // 0x14021fdc9: sub rax, rsi
    rax = t471;

    // 0x14021fdd6: add r11, rax
    r11 = t472;

    // 0x14021fdd9: add rsi, rbx
    rsi = t473;

    // 0x14021fde6: add rax, rsi
    rax = t474;

    // 0x14021fde9: imul r11, r8
    r11 = t475;

    // 0x14021fded: add rax, r11
    rax = t476;

    // 0x14021fdf8: mov r11, qword ptr [rbp - 0x90]
    r11 = v6503;

    // 0x14021fdff: mov rax, rcx
    rax = v8640;

    // 0x14021fe02: add rax, r11
    rax = t477;

    // 0x14021fe05: add rax, rdi
    rax = t478;

    // 0x14021fe08: add rax, r9
    rax = t479;

    // 0x14021fe0b: mov rsi, rax
    rsi = v9122;

    // 0x14021fe18: add rax, rsi
    rax = t480;

    // 0x14021fe1b: add rax, r10
    rax = t481;

    // 0x14021fe26: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7137;

    // 0x14021fe2a: imul rdx, rsi
    rdx = t482;

    // 0x14021fe38: imul rax, rsi
    rax = t483;

    // 0x14021fe46: add rsi, rax
    rsi = t484;

    // 0x14021fe49: imul rsi, r14
    rsi = t485;

    // 0x14021fe4d: mov r9, qword ptr [rbp - 8]
    r9 = v8027;

    // 0x14021fe51: or r9, qword ptr [rbp - 0x28]
    r9 = t486;

    // 0x14021fe55: sub rax, rsi
    rax = t487;

    // 0x14021fe62: add rdi, rax
    rdi = t488;

    // 0x14021fe65: imul rdi, r9
    rdi = t489;

    // 0x14021fe69: sub rax, rdi
    rax = t490;

    // 0x14021fe76: add r9, rax
    r9 = t491;

    // 0x14021fe79: imul r9, r8
    r9 = t492;

    // 0x14021fe7d: add rdx, r11
    rdx = t493;

    // 0x14021fe80: add rdx, rsi
    rdx = t494;

    // 0x14021fe83: add rdx, rdi
    rdx = t495;

    // 0x14021fe86: add rdx, r9
    rdx = t496;

    // 0x14021fe93: add rax, rdx
    rax = t497;

    // 0x14021fe96: add rax, qword ptr [rbp - 0x18]
    rax = t498;

    // 0x14021fe9a: add rsp, 0x98
    rsp = t499;

    // 0x14021fea1: pop rbp
    rbp = v5574;
    rsp = t500;

    // 0x1404416a3: mov rsp, r12
    rsp = v8699;

    // 0x1404416a6: call 0x14038d18e
    rsp = t501;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8773;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v8806;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8837;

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
    rdx = v8901;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t502;

    // 0x1404416ab: lea rsp, [rsp + 0x1c0]
    rsp = t503;

    // 0x1404416b3: ret
    rsp = t504;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t505;
    *(uint8_t*)0x7fff001fee4e = t506;
    *(uint8_t*)0x7fff001fee4d = t507;
    *(uint8_t*)0x7fff001fee4c = t508;
    *(uint8_t*)0x7fff001fee4b = t509;
    *(uint8_t*)0x7fff001fee4a = t510;
    *(uint8_t*)0x7fff001fee49 = t511;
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
    *(uint8_t*)0x7fff001fee77 = t512;
    *(uint8_t*)0x7fff001fee76 = t513;
    *(uint8_t*)0x7fff001fee75 = t514;
    *(uint8_t*)0x7fff001fee74 = t515;
    *(uint8_t*)0x7fff001fee73 = t516;
    *(uint8_t*)0x7fff001fee72 = t517;
    *(uint8_t*)0x7fff001fee71 = t518;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t519;
    *(uint8_t*)0x7fff001fee96 = t520;
    *(uint8_t*)0x7fff001fee95 = t521;
    *(uint8_t*)0x7fff001fee94 = t522;
    *(uint8_t*)0x7fff001fee93 = t523;
    *(uint8_t*)0x7fff001fee92 = t524;
    *(uint8_t*)0x7fff001fee91 = t525;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t526;
    *(uint8_t*)0x7fff001feece = t527;
    *(uint8_t*)0x7fff001feecd = t528;
    *(uint8_t*)0x7fff001feecc = t529;
    *(uint8_t*)0x7fff001feecb = t530;
    *(uint8_t*)0x7fff001feeca = t531;
    *(uint8_t*)0x7fff001feec9 = t532;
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
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t547;
    *(uint8_t*)0x7fff001fef3e = t548;
    *(uint8_t*)0x7fff001fef3d = t549;
    *(uint8_t*)0x7fff001fef3c = t550;
    *(uint8_t*)0x7fff001fef3b = t551;
    *(uint8_t*)0x7fff001fef3a = t552;
    *(uint8_t*)0x7fff001fef39 = t553;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t554;
    *(uint8_t*)0x7fff001fef46 = t555;
    *(uint8_t*)0x7fff001fef45 = t556;
    *(uint8_t*)0x7fff001fef44 = t557;
    *(uint8_t*)0x7fff001fef43 = t558;
    *(uint8_t*)0x7fff001fef42 = t559;
    *(uint8_t*)0x7fff001fef41 = t560;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c6108: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418a469f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418a46b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14021f563: push rbp
    *(uint8_t*)0x7fff001fee37 = t561;
    *(uint8_t*)0x7fff001fee36 = t562;
    *(uint8_t*)0x7fff001fee35 = t563;
    *(uint8_t*)0x7fff001fee34 = t564;
    *(uint8_t*)0x7fff001fee33 = t565;
    *(uint8_t*)0x7fff001fee32 = t566;
    *(uint8_t*)0x7fff001fee31 = t567;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14021f57e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x14021f5a6: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc1d3005911e75478;

    // 0x14021f5f5: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x14021f623: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2960;

    // 0x14021f64e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3018;

    // 0x14021f66f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x3d;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0x8d;
    *(uint8_t*)0x7fff001fedb4 = 0x73;
    *(uint8_t*)0x7fff001fedb3 = 0xb1;
    *(uint8_t*)0x7fff001fedb2 = 0x35;
    *(uint8_t*)0x7fff001fedb1 = 0xa6;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x14021f746: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t589;
    *(uint8_t*)0x7fff001fedae = t590;
    *(uint8_t*)0x7fff001fedad = t591;
    *(uint8_t*)0x7fff001fedac = t592;
    *(uint8_t*)0x7fff001fedab = t593;
    *(uint8_t*)0x7fff001fedaa = t594;
    *(uint8_t*)0x7fff001feda9 = t595;
    *(uint64_t*)0x7fff001feda8 = v3311;

    // 0x14021f79b: cmp r10, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x14021f7a6: and ecx, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x14021f7ab: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t598;
    *(uint8_t*)0x7fff001fedbe = t599;
    *(uint8_t*)0x7fff001fedbd = t600;
    *(uint8_t*)0x7fff001fedbc = t601;
    *(uint8_t*)0x7fff001fedbb = t602;
    *(uint8_t*)0x7fff001fedba = t603;
    *(uint8_t*)0x7fff001fedb9 = t604;
    *(uint64_t*)0x7fff001fedb8 = v3428;

    // 0x14021f85d: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3639;

    // 0x14021f885: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t605;
    *(uint8_t*)0x7fff001fedd6 = t606;
    *(uint8_t*)0x7fff001fedd5 = t607;
    *(uint8_t*)0x7fff001fedd4 = t608;
    *(uint8_t*)0x7fff001fedd3 = t609;
    *(uint8_t*)0x7fff001fedd2 = t610;
    *(uint8_t*)0x7fff001fedd1 = t611;
    *(uint64_t*)0x7fff001fedd0 = v2837;

    // 0x14021f8b7: cmp r11, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x14021f8c2: movzx eax, al
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x14021f8c5: and ecx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x14021f8ca: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t616;
    *(uint8_t*)0x7fff001fedde = t617;
    *(uint8_t*)0x7fff001feddd = t618;
    *(uint8_t*)0x7fff001feddc = t619;
    *(uint8_t*)0x7fff001feddb = t620;
    *(uint8_t*)0x7fff001fedda = t621;
    *(uint8_t*)0x7fff001fedd9 = t622;
    *(uint64_t*)0x7fff001fedd8 = v3775;

    // 0x14021f8fd: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t623;
    *(uint8_t*)0x7fff001fedc6 = t624;
    *(uint8_t*)0x7fff001fedc5 = t625;
    *(uint8_t*)0x7fff001fedc4 = t626;
    *(uint8_t*)0x7fff001fedc3 = t627;
    *(uint8_t*)0x7fff001fedc2 = t628;
    *(uint8_t*)0x7fff001fedc1 = t629;
    *(uint64_t*)0x7fff001fedc0 = v3846;

    // 0x14021f92a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x41332b613353f7c6;

    // 0x14021f9ee: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4125;

    // 0x14021fa17: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x14021fa39: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4214;

    // 0x14021fa41: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t630;
    *(uint8_t*)0x7fff001fede6 = t631;
    *(uint8_t*)0x7fff001fede5 = t632;
    *(uint8_t*)0x7fff001fede4 = t633;
    *(uint8_t*)0x7fff001fede3 = t634;
    *(uint8_t*)0x7fff001fede2 = t635;
    *(uint8_t*)0x7fff001fede1 = t636;
    *(uint64_t*)0x7fff001fede0 = v4227;

    // 0x14021fa4c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t637;
    *(uint8_t*)0x7fff001fee16 = t638;
    *(uint8_t*)0x7fff001fee15 = t639;
    *(uint8_t*)0x7fff001fee14 = t640;
    *(uint8_t*)0x7fff001fee13 = t641;
    *(uint8_t*)0x7fff001fee12 = t642;
    *(uint8_t*)0x7fff001fee11 = t643;
    *(uint64_t*)0x7fff001fee10 = v4240;

    // 0x14021fa5e: mov qword ptr [rcx + rdi], r9
    *(uint64_t*)0x7fff001fed98 = v4255;

    // 0x14021fa79: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x73fadae687000bb7;

    // 0x14021fa8c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4309;

    // 0x14021fabf: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t644;
    *(uint8_t*)0x7fff001fee06 = t645;
    *(uint8_t*)0x7fff001fee05 = t646;
    *(uint8_t*)0x7fff001fee04 = t647;
    *(uint8_t*)0x7fff001fee03 = t648;
    *(uint8_t*)0x7fff001fee02 = t649;
    *(uint8_t*)0x7fff001fee01 = t650;
    *(uint64_t*)0x7fff001fee00 = v3927;

    // 0x14021fae4: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3915;

    // 0x14021fae8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x11f3543427a75a1a;

    // 0x14021fb25: mov dword ptr [rcx + rdi], r8d
    *(uint8_t*)0x7fff001fed9b = t651;
    *(uint8_t*)0x7fff001fed9a = t652;
    *(uint8_t*)0x7fff001fed99 = t653;
    *(uint32_t*)0x7fff001fed98 = t654;

    // 0x14021fbc6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4678;

    // 0x14021fc0b: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x7fff001fed9f = 0x3d;
    *(uint8_t*)0x7fff001fed9e = 0x3c;
    *(uint8_t*)0x7fff001fed9d = 0x8d;
    *(uint8_t*)0x7fff001fed9c = 0x73;
    *(uint8_t*)0x7fff001fed9b = 0xb1;
    *(uint8_t*)0x7fff001fed9a = 0x35;
    *(uint8_t*)0x7fff001fed99 = 0xa6;
    *(uint64_t*)0x7fff001fed98 = v4748;

    // 0x14021fc28: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4eca7955ab5c4399;

    // 0x14021fca6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t655;
    *(uint8_t*)0x7fff001fee1e = t656;
    *(uint8_t*)0x7fff001fee1d = t657;
    *(uint8_t*)0x7fff001fee1c = t658;
    *(uint8_t*)0x7fff001fee1b = t659;
    *(uint8_t*)0x7fff001fee1a = t660;
    *(uint8_t*)0x7fff001fee19 = t661;
    *(uint64_t*)0x7fff001fee18 = v4956;

    // 0x14021fcae: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t655;
    *(uint8_t*)0x7fff001fee46 = t656;
    *(uint8_t*)0x7fff001fee45 = t657;
    *(uint8_t*)0x7fff001fee44 = t658;
    *(uint8_t*)0x7fff001fee43 = t659;
    *(uint8_t*)0x7fff001fee42 = t660;
    *(uint8_t*)0x7fff001fee41 = t661;
    *(uint64_t*)0x7fff001fee40 = v4956;

    // 0x14021fce7: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t662;
    *(uint8_t*)0x7fff001fee4e = t663;
    *(uint8_t*)0x7fff001fee4d = t664;
    *(uint8_t*)0x7fff001fee4c = t665;
    *(uint8_t*)0x7fff001fee4b = t666;
    *(uint8_t*)0x7fff001fee4a = t667;
    *(uint8_t*)0x7fff001fee49 = t668;
    *(uint64_t*)0x7fff001fee48 = v5049;

    // 0x14021fcf9: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t669;
    *(uint8_t*)0x7fff001fef2e = t670;
    *(uint8_t*)0x7fff001fef2d = t671;
    *(uint8_t*)0x7fff001fef2c = t672;
    *(uint8_t*)0x7fff001fef2b = t673;
    *(uint8_t*)0x7fff001fef2a = t674;
    *(uint8_t*)0x7fff001fef29 = t675;
    *(uint64_t*)0x7fff001fef28 = v5082;

    // 0x14021fd0b: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t676;
    *(uint8_t*)0x7fff001fef36 = t677;
    *(uint8_t*)0x7fff001fef35 = t678;
    *(uint8_t*)0x7fff001fef34 = t679;
    *(uint8_t*)0x7fff001fef33 = t680;
    *(uint8_t*)0x7fff001fef32 = t681;
    *(uint8_t*)0x7fff001fef31 = t682;
    *(uint64_t*)0x7fff001fef30 = v5113;

    // 0x14021fd4c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t683;
    *(uint8_t*)0x7fff001fefb6 = t684;
    *(uint8_t*)0x7fff001fefb5 = t685;
    *(uint8_t*)0x7fff001fefb4 = t686;
    *(uint8_t*)0x7fff001fefb3 = t687;
    *(uint8_t*)0x7fff001fefb2 = t688;
    *(uint8_t*)0x7fff001fefb1 = t689;
    *(uint64_t*)0x7fff001fefb0 = v5177;

    // 0x14021fdf0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t690;
    *(uint8_t*)0x7fff001fefde = t691;
    *(uint8_t*)0x7fff001fefdd = t692;
    *(uint8_t*)0x7fff001fefdc = t693;
    *(uint8_t*)0x7fff001fefdb = t694;
    *(uint8_t*)0x7fff001fefda = t695;
    *(uint8_t*)0x7fff001fefd9 = t696;
    *(uint64_t*)0x7fff001fefd8 = v5359;

    // 0x14021fe1e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t697;
    *(uint8_t*)0x7fff001fefe6 = t698;
    *(uint8_t*)0x7fff001fefe5 = t699;
    *(uint8_t*)0x7fff001fefe4 = t700;
    *(uint8_t*)0x7fff001fefe3 = t701;
    *(uint8_t*)0x7fff001fefe2 = t702;
    *(uint8_t*)0x7fff001fefe1 = t703;
    *(uint64_t*)0x7fff001fefe0 = v5418;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5578;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5368;
    *(uint8_t*)0x7fff001ff016 = v5369;
    *(uint8_t*)0x7fff001ff015 = v5370;
    *(uint8_t*)0x7fff001ff014 = v5371;
    *(uint8_t*)0x7fff001ff013 = v5372;
    *(uint8_t*)0x7fff001ff012 = v5373;
    *(uint8_t*)0x7fff001ff011 = v5374;
    *(uint8_t*)0x7fff001ff00f = v2655;
    *(uint8_t*)0x7fff001ff00e = v2656;
    *(uint8_t*)0x7fff001ff00d = v2657;
    *(uint8_t*)0x7fff001ff00c = v2658;
    *(uint8_t*)0x7fff001ff00b = v2659;
    *(uint8_t*)0x7fff001ff00a = v2660;
    *(uint8_t*)0x7fff001ff009 = v2661;
    *(uint128_t*)0x7fff001ff008 = v5604;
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
    *(bytes<0>*)<sym> = t705;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5186;
    *(uint8_t*)0x7fff001fefee = v5187;
    *(uint8_t*)0x7fff001fefed = v5188;
    *(uint8_t*)0x7fff001fefec = v5189;
    *(uint8_t*)0x7fff001fefeb = v5190;
    *(uint8_t*)0x7fff001fefea = v5191;
    *(uint8_t*)0x7fff001fefe9 = v5192;
    *(uint128_t*)0x7fff001fefe8 = v5665;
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
    *(bytes<0>*)<sym> = t706;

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
    *(uint128_t*)0x7fff001fefc8 = v5726;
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
    *(bytes<0>*)<sym> = t707;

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
    *(uint128_t*)0x7fff001fef98 = v5817;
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
    *(bytes<0>*)<sym> = t708;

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
    *(uint128_t*)0x7fff001fef78 = v5878;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t709;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5122;
    *(uint8_t*)0x7fff001fef6e = v5123;
    *(uint8_t*)0x7fff001fef6d = v5124;
    *(uint8_t*)0x7fff001fef6c = v5125;
    *(uint8_t*)0x7fff001fef6b = v5126;
    *(uint8_t*)0x7fff001fef6a = v5127;
    *(uint8_t*)0x7fff001fef69 = v5128;
    *(uint128_t*)0x7fff001fef68 = v5909;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5091;
    *(uint8_t*)0x7fff001fef66 = v5092;
    *(uint8_t*)0x7fff001fef65 = v5093;
    *(uint8_t*)0x7fff001fef64 = v5094;
    *(uint8_t*)0x7fff001fef63 = v5095;
    *(uint8_t*)0x7fff001fef62 = v5096;
    *(uint8_t*)0x7fff001fef61 = v5097;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v5940;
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
    *(bytes<0>*)<sym> = t711;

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
    *(uint128_t*)0x7fff001feef8 = v6121;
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
    *(bytes<0>*)<sym> = t712;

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
    *(uint128_t*)0x7fff001feec8 = v6212;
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
    *(bytes<0>*)<sym> = t713;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v2124;
    *(uint8_t*)0x7fff001feeae = v2125;
    *(uint8_t*)0x7fff001feead = v2126;
    *(uint8_t*)0x7fff001feeac = v2127;
    *(uint8_t*)0x7fff001feeab = v2128;
    *(uint8_t*)0x7fff001feeaa = v2129;
    *(uint8_t*)0x7fff001feea9 = v2130;
    *(uint128_t*)0x7fff001feea8 = v6273;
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
    *(bytes<0>*)<sym> = t714;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5058;
    *(uint8_t*)0x7fff001fee86 = v5059;
    *(uint8_t*)0x7fff001fee85 = v5060;
    *(uint8_t*)0x7fff001fee84 = v5061;
    *(uint8_t*)0x7fff001fee83 = v5062;
    *(uint8_t*)0x7fff001fee82 = v5063;
    *(uint8_t*)0x7fff001fee81 = v5064;
    *(uint8_t*)0x7fff001fee7f = v4978;
    *(uint8_t*)0x7fff001fee7e = v4979;
    *(uint8_t*)0x7fff001fee7d = v4980;
    *(uint8_t*)0x7fff001fee7c = v4981;
    *(uint8_t*)0x7fff001fee7b = v4982;
    *(uint8_t*)0x7fff001fee7a = v4983;
    *(uint8_t*)0x7fff001fee79 = v4984;
    *(uint128_t*)0x7fff001fee78 = v6364;

    // 0x14019c41e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t715;
    *(uint8_t*)0x7fff001fee7e = t716;
    *(uint8_t*)0x7fff001fee7d = t717;
    *(uint8_t*)0x7fff001fee7c = t718;
    *(uint8_t*)0x7fff001fee7b = t719;
    *(uint8_t*)0x7fff001fee7a = t720;
    *(uint8_t*)0x7fff001fee79 = t721;
    *(uint64_t*)0x7fff001fee78 = v6419;

    // 0x14019c42f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t722;
    *(uint8_t*)0x7fff001ff016 = t723;
    *(uint8_t*)0x7fff001ff015 = t724;
    *(uint8_t*)0x7fff001ff014 = t725;
    *(uint8_t*)0x7fff001ff013 = t726;
    *(uint8_t*)0x7fff001ff012 = t727;
    *(uint8_t*)0x7fff001ff011 = t728;
    *(uint64_t*)0x7fff001ff010 = v6440;

    // 0x14021f563: push rbp
    *(uint8_t*)0x7fff001fee67 = t729;
    *(uint8_t*)0x7fff001fee66 = t730;
    *(uint8_t*)0x7fff001fee65 = t731;
    *(uint8_t*)0x7fff001fee64 = t732;
    *(uint8_t*)0x7fff001fee63 = t733;
    *(uint8_t*)0x7fff001fee62 = t734;
    *(uint8_t*)0x7fff001fee61 = t735;
    *(uint64_t*)0x7fff001fee60 = v5574;

    // 0x14021f57e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v6503;

    // 0x14021f5a6: cmp r15, rdx
    *(bytes<0>*)<sym> = t736;

    // 0x14021f5f5: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee5f = t737;
    *(uint8_t*)0x7fff001fee5e = t738;
    *(uint8_t*)0x7fff001fee5d = t739;
    *(uint8_t*)0x7fff001fee5c = t740;
    *(uint8_t*)0x7fff001fee5b = t741;
    *(uint8_t*)0x7fff001fee5a = t742;
    *(uint8_t*)0x7fff001fee59 = t743;
    *(uint64_t*)0x7fff001fee58 = v6609;

    // 0x14021f623: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee57 = t744;
    *(uint8_t*)0x7fff001fee56 = t745;
    *(uint8_t*)0x7fff001fee55 = t746;
    *(uint8_t*)0x7fff001fee54 = t747;
    *(uint8_t*)0x7fff001fee53 = t748;
    *(uint8_t*)0x7fff001fee52 = t749;
    *(uint8_t*)0x7fff001fee51 = t750;
    *(uint64_t*)0x7fff001fee50 = v6669;

    // 0x14021f64e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee4f = t751;
    *(uint8_t*)0x7fff001fee4e = t752;
    *(uint8_t*)0x7fff001fee4d = t753;
    *(uint8_t*)0x7fff001fee4c = t754;
    *(uint8_t*)0x7fff001fee4b = t755;
    *(uint8_t*)0x7fff001fee4a = t756;
    *(uint8_t*)0x7fff001fee49 = t757;
    *(uint64_t*)0x7fff001fee48 = v6727;

    // 0x14021f66f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fede7 = t758;
    *(uint8_t*)0x7fff001fede6 = t759;
    *(uint8_t*)0x7fff001fede5 = t760;
    *(uint8_t*)0x7fff001fede4 = t761;
    *(uint8_t*)0x7fff001fede3 = t762;
    *(uint8_t*)0x7fff001fede2 = t763;
    *(uint8_t*)0x7fff001fede1 = t764;
    *(uint64_t*)0x7fff001fede0 = v6765;

    // 0x14021f746: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001feddf = t765;
    *(uint8_t*)0x7fff001fedde = t766;
    *(uint8_t*)0x7fff001feddd = t767;
    *(uint8_t*)0x7fff001feddc = t768;
    *(uint8_t*)0x7fff001feddb = t769;
    *(uint8_t*)0x7fff001fedda = t770;
    *(uint8_t*)0x7fff001fedd9 = t771;
    *(uint64_t*)0x7fff001fedd8 = v7020;

    // 0x14021f79b: cmp r10, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x14021f7a6: and ecx, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x14021f7ab: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedef = t774;
    *(uint8_t*)0x7fff001fedee = t775;
    *(uint8_t*)0x7fff001feded = t776;
    *(uint8_t*)0x7fff001fedec = t777;
    *(uint8_t*)0x7fff001fedeb = t778;
    *(uint8_t*)0x7fff001fedea = t779;
    *(uint8_t*)0x7fff001fede9 = t780;
    *(uint64_t*)0x7fff001fede8 = v7137;

    // 0x14021f857: mov r10d, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x14021f85a: and r10d, eax
    *(bytes<0>*)<sym> = t782;

    // 0x14021f85d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedff = t783;
    *(uint8_t*)0x7fff001fedfe = t784;
    *(uint8_t*)0x7fff001fedfd = t785;
    *(uint8_t*)0x7fff001fedfc = t786;
    *(uint8_t*)0x7fff001fedfb = t787;
    *(uint8_t*)0x7fff001fedfa = t788;
    *(uint8_t*)0x7fff001fedf9 = t789;
    *(uint64_t*)0x7fff001fedf8 = v7350;

    // 0x14021f885: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fee07 = t790;
    *(uint8_t*)0x7fff001fee06 = t791;
    *(uint8_t*)0x7fff001fee05 = t792;
    *(uint8_t*)0x7fff001fee04 = t793;
    *(uint8_t*)0x7fff001fee03 = t794;
    *(uint8_t*)0x7fff001fee02 = t795;
    *(uint8_t*)0x7fff001fee01 = t796;
    *(uint64_t*)0x7fff001fee00 = v6546;

    // 0x14021f8b7: cmp r11, rcx
    *(bytes<0>*)<sym> = t797;

    // 0x14021f8c2: movzx eax, al
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x14021f8c5: and ecx, eax
    *(bytes<0>*)<sym> = t800;

    // 0x14021f8ca: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t801;
    *(uint8_t*)0x7fff001fee0e = t802;
    *(uint8_t*)0x7fff001fee0d = t803;
    *(uint8_t*)0x7fff001fee0c = t804;
    *(uint8_t*)0x7fff001fee0b = t805;
    *(uint8_t*)0x7fff001fee0a = t806;
    *(uint8_t*)0x7fff001fee09 = t807;
    *(uint64_t*)0x7fff001fee08 = v7486;

    // 0x14021f8fd: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedf7 = t808;
    *(uint8_t*)0x7fff001fedf6 = t809;
    *(uint8_t*)0x7fff001fedf5 = t810;
    *(uint8_t*)0x7fff001fedf4 = t811;
    *(uint8_t*)0x7fff001fedf3 = t812;
    *(uint8_t*)0x7fff001fedf2 = t813;
    *(uint8_t*)0x7fff001fedf1 = t814;
    *(uint64_t*)0x7fff001fedf0 = v7557;

    // 0x14021f92a: cmp r15, rcx
    *(bytes<0>*)<sym> = t815;

    // 0x14021f9e5: mov esi, r11d
    *(bytes<0>*)<sym> = t816;

    // 0x14021f9e8: and esi, eax
    *(bytes<0>*)<sym> = t817;

    // 0x14021f9ea: movzx esi, sil
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x14021f9ee: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee3f = t820;
    *(uint8_t*)0x7fff001fee3e = t821;
    *(uint8_t*)0x7fff001fee3d = t822;
    *(uint8_t*)0x7fff001fee3c = t823;
    *(uint8_t*)0x7fff001fee3b = t824;
    *(uint8_t*)0x7fff001fee3a = t825;
    *(uint8_t*)0x7fff001fee39 = t826;
    *(uint64_t*)0x7fff001fee38 = v7840;

    // 0x14021fa17: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fee2f = t827;
    *(uint8_t*)0x7fff001fee2e = t828;
    *(uint8_t*)0x7fff001fee2d = t829;
    *(uint8_t*)0x7fff001fee2c = t830;
    *(uint8_t*)0x7fff001fee2b = t831;
    *(uint8_t*)0x7fff001fee2a = t832;
    *(uint8_t*)0x7fff001fee29 = t833;
    *(uint64_t*)0x7fff001fee28 = v6396;

    // 0x14021fa39: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = t834;
    *(uint8_t*)0x7fff001fee1e = t835;
    *(uint8_t*)0x7fff001fee1d = t836;
    *(uint8_t*)0x7fff001fee1c = t837;
    *(uint8_t*)0x7fff001fee1b = t838;
    *(uint8_t*)0x7fff001fee1a = t839;
    *(uint8_t*)0x7fff001fee19 = t840;
    *(uint64_t*)0x7fff001fee18 = v7929;

    // 0x14021fa41: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee17 = t841;
    *(uint8_t*)0x7fff001fee16 = t842;
    *(uint8_t*)0x7fff001fee15 = t843;
    *(uint8_t*)0x7fff001fee14 = t844;
    *(uint8_t*)0x7fff001fee13 = t845;
    *(uint8_t*)0x7fff001fee12 = t846;
    *(uint8_t*)0x7fff001fee11 = t847;
    *(uint64_t*)0x7fff001fee10 = v7942;

    // 0x14021fa4c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t848;
    *(uint8_t*)0x7fff001fee46 = t849;
    *(uint8_t*)0x7fff001fee45 = t850;
    *(uint8_t*)0x7fff001fee44 = t851;
    *(uint8_t*)0x7fff001fee43 = t852;
    *(uint8_t*)0x7fff001fee42 = t853;
    *(uint8_t*)0x7fff001fee41 = t854;
    *(uint64_t*)0x7fff001fee40 = v7955;

    // 0x14021fa5e: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001fedcf = t855;
    *(uint8_t*)0x7fff001fedce = t856;
    *(uint8_t*)0x7fff001fedcd = t857;
    *(uint8_t*)0x7fff001fedcc = t858;
    *(uint8_t*)0x7fff001fedcb = t859;
    *(uint8_t*)0x7fff001fedca = t860;
    *(uint8_t*)0x7fff001fedc9 = t861;
    *(uint64_t*)0x7fff001fedc8 = v7970;

    // 0x14021fa79: cmp r10, rcx
    *(bytes<0>*)<sym> = t862;

    // 0x14021fa84: movzx eax, al
    *(bytes<0>*)<sym> = t863;
    *(bytes<0>*)<sym> = t864;

    // 0x14021fa87: and ecx, eax
    *(bytes<0>*)<sym> = t865;

    // 0x14021fa8c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee5f = t866;
    *(uint8_t*)0x7fff001fee5e = t867;
    *(uint8_t*)0x7fff001fee5d = t868;
    *(uint8_t*)0x7fff001fee5c = t869;
    *(uint8_t*)0x7fff001fee5b = t870;
    *(uint8_t*)0x7fff001fee5a = t871;
    *(uint8_t*)0x7fff001fee59 = t872;
    *(uint64_t*)0x7fff001fee58 = v8027;

    // 0x14021fabf: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee37 = t873;
    *(uint8_t*)0x7fff001fee36 = t874;
    *(uint8_t*)0x7fff001fee35 = t875;
    *(uint8_t*)0x7fff001fee34 = t876;
    *(uint8_t*)0x7fff001fee33 = t877;
    *(uint8_t*)0x7fff001fee32 = t878;
    *(uint8_t*)0x7fff001fee31 = t879;
    *(uint64_t*)0x7fff001fee30 = v7638;

    // 0x14021fae4: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fee27 = t880;
    *(uint8_t*)0x7fff001fee26 = t881;
    *(uint8_t*)0x7fff001fee25 = t882;
    *(uint8_t*)0x7fff001fee24 = t883;
    *(uint8_t*)0x7fff001fee23 = t884;
    *(uint8_t*)0x7fff001fee22 = t885;
    *(uint8_t*)0x7fff001fee21 = t886;
    *(uint64_t*)0x7fff001fee20 = v7626;

    // 0x14021fae8: cmp r11, rax
    *(bytes<0>*)<sym> = t887;

    // 0x14021fb25: mov dword ptr [rcx + rdi], r8d
    *(uint8_t*)0x7fff001fedcb = t888;
    *(uint8_t*)0x7fff001fedca = t889;
    *(uint8_t*)0x7fff001fedc9 = t890;
    *(uint32_t*)0x7fff001fedc8 = t891;

    // 0x14021fba8: mov r9d, r11d
    *(bytes<0>*)<sym> = t816;

    // 0x14021fbc2: movzx r8d, r9b
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x14021fbc6: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee57 = t894;
    *(uint8_t*)0x7fff001fee56 = t895;
    *(uint8_t*)0x7fff001fee55 = t896;
    *(uint8_t*)0x7fff001fee54 = t897;
    *(uint8_t*)0x7fff001fee53 = t898;
    *(uint8_t*)0x7fff001fee52 = t899;
    *(uint8_t*)0x7fff001fee51 = t900;
    *(uint64_t*)0x7fff001fee50 = v8399;

    // 0x14021fc0b: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x7fff001fedcf = t901;
    *(uint8_t*)0x7fff001fedce = t902;
    *(uint8_t*)0x7fff001fedcd = t903;
    *(uint8_t*)0x7fff001fedcc = t904;
    *(uint8_t*)0x7fff001fedcb = t905;
    *(uint8_t*)0x7fff001fedca = t906;
    *(uint8_t*)0x7fff001fedc9 = t907;
    *(uint64_t*)0x7fff001fedc8 = v8469;

    // 0x14021fc28: cmp r11, rcx
    *(bytes<0>*)<sym> = t908;

    // 0x14021fc2f: movzx eax, al
    *(bytes<0>*)<sym> = t909;
    *(bytes<0>*)<sym> = t910;

    // 0x14021fc32: and r8d, eax
    *(bytes<0>*)<sym> = t911;

    // 0x14021fca6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee4f = t912;
    *(uint8_t*)0x7fff001fee4e = t913;
    *(uint8_t*)0x7fff001fee4d = t914;
    *(uint8_t*)0x7fff001fee4c = t915;
    *(uint8_t*)0x7fff001fee4b = t916;
    *(uint8_t*)0x7fff001fee4a = t917;
    *(uint8_t*)0x7fff001fee49 = t918;
    *(uint64_t*)0x7fff001fee48 = v8680;

    // 0x14021fcae: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee7f = t912;
    *(uint8_t*)0x7fff001fee7e = t913;
    *(uint8_t*)0x7fff001fee7d = t914;
    *(uint8_t*)0x7fff001fee7c = t915;
    *(uint8_t*)0x7fff001fee7b = t916;
    *(uint8_t*)0x7fff001fee7a = t917;
    *(uint8_t*)0x7fff001fee79 = t918;
    *(uint64_t*)0x7fff001fee78 = v8680;

    // 0x14021fce7: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee87 = t919;
    *(uint8_t*)0x7fff001fee86 = t920;
    *(uint8_t*)0x7fff001fee85 = t921;
    *(uint8_t*)0x7fff001fee84 = t922;
    *(uint8_t*)0x7fff001fee83 = t923;
    *(uint8_t*)0x7fff001fee82 = t924;
    *(uint8_t*)0x7fff001fee81 = t925;
    *(uint64_t*)0x7fff001fee80 = v8773;

    // 0x14021fcf9: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef67 = t926;
    *(uint8_t*)0x7fff001fef66 = t927;
    *(uint8_t*)0x7fff001fef65 = t928;
    *(uint8_t*)0x7fff001fef64 = t929;
    *(uint8_t*)0x7fff001fef63 = t930;
    *(uint8_t*)0x7fff001fef62 = t931;
    *(uint8_t*)0x7fff001fef61 = t932;
    *(uint64_t*)0x7fff001fef60 = v8806;

    // 0x14021fd0b: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef6f = t933;
    *(uint8_t*)0x7fff001fef6e = t934;
    *(uint8_t*)0x7fff001fef6d = t935;
    *(uint8_t*)0x7fff001fef6c = t936;
    *(uint8_t*)0x7fff001fef6b = t937;
    *(uint8_t*)0x7fff001fef6a = t938;
    *(uint8_t*)0x7fff001fef69 = t939;
    *(uint64_t*)0x7fff001fef68 = v8837;

    // 0x14021fd4c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefef = t940;
    *(uint8_t*)0x7fff001fefee = t941;
    *(uint8_t*)0x7fff001fefed = t942;
    *(uint8_t*)0x7fff001fefec = t943;
    *(uint8_t*)0x7fff001fefeb = t944;
    *(uint8_t*)0x7fff001fefea = t945;
    *(uint8_t*)0x7fff001fefe9 = t946;
    *(uint64_t*)0x7fff001fefe8 = v8901;

    // 0x14021fdf0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff017 = t947;
    *(uint8_t*)0x7fff001ff016 = t948;
    *(uint8_t*)0x7fff001ff015 = t949;
    *(uint8_t*)0x7fff001ff014 = t950;
    *(uint8_t*)0x7fff001ff013 = t951;
    *(uint8_t*)0x7fff001ff012 = t952;
    *(uint8_t*)0x7fff001ff011 = t953;
    *(uint64_t*)0x7fff001ff010 = v9083;

    // 0x14021fe1e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t954;
    *(uint8_t*)0x7fff001ff01e = t955;
    *(uint8_t*)0x7fff001ff01d = t956;
    *(uint8_t*)0x7fff001ff01c = t957;
    *(uint8_t*)0x7fff001ff01b = t958;
    *(uint8_t*)0x7fff001ff01a = t959;
    *(uint8_t*)0x7fff001ff019 = t960;
    *(uint64_t*)0x7fff001ff018 = v9142;

    // 0x1404416a6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x44;
    *(uint8_t*)0x7fff001fee71 = 0x16;
    *(uint64_t*)0x7fff001fee70 = 0x1404416ab;
```
