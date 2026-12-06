# Devirtualized pseudocode — chain bdll_1803b0452

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0452` |
| seed | `0x6de50af16a9765ef` |
| insns_emulated | `1531` |
| expected_insns | `678` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803d5243)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d5243` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1351 |
| raw mem_writes | 1917 |
| stmts after lifting | 3268 |
| constant-only writes before fold | 1553 |
| constant-only writes after fold  | 1553 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1131 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x1803d5236
   rdx = 0xb3152054e57f72ef
   r12 = 0x7fff001fee40
   r13 = 0x5b4dd3facb5a361c
   rsp = 0x7fff001fee38
   rip = 0x1803d5243
```

## CSE common sub-expressions

```
    t1 = (v2957 ^ v2955)
    t2 = (v2959 * v2955)
    t3 = (v2970 >> 0x3c)
    t4 = (v2979 >> 0x20)
    t5 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
    t6 = (v2997 ^ v2995)
    t7 = (v2999 * v2995)
    t8 = (v3010 >> 0x3c)
    t9 = (v3019 >> 0x20)
   t10 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
   t11 = (v2988 ^ v2966)
   t12 = (v3035 * v2955)
   t13 = (v3028 ^ v3006)
   t14 = (v3046 * v2995)
   t15 = (v3042 ^ v3053)
   t16 = (v3064 + v3057)
   t17 = (v3076 ^ v3074)
   t18 = (v3078 * v3074)
   t19 = (v3089 >> 0x3c)
   t20 = (v3098 >> 0x20)
   t21 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
   t22 = (v3107 ^ v3085)
   t23 = (v3114 * v3074)
   t24 = (v3121 ^ v3053)
   t25 = (v3132 ^ v3125)
   t26 = (v3143 ^ v3141)
   t27 = (v3145 * v3141)
   t28 = (v3156 >> 0x3c)
   t29 = (v3165 >> 0x20)
   t30 = (v3167 >> (zext<64>(extract<7:0>(v3158)) & 0x3f))
   t31 = (v3174 ^ v3152)
   t32 = (v3181 * v3141)
   t33 = (v3188 ^ v3053)
   t34 = (v3199 ^ v3192)
   t35 = (v2897 ^ v2058)
   t36 = (v3201 | v3134)
   t37 = concat(0x0, ((v3296 == 1) ? 0x1 : 0x0))
   t38 = (v2816 ^ v3300)
   t39 = (v3302 * v3300)
   t40 = (v3313 >> 0x3c)
   t41 = (v3322 >> 0x20)
   t42 = (v3324 >> (zext<64>(extract<7:0>(v3315)) & 0x3f))
   t43 = (v3331 ^ v3309)
   t44 = (v3338 * v3300)
   t45 = (v3345 ^ v3053)
   t46 = concat(0x0, ((v3364 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3370)
   t48 = (v3371 * v3066)
   t49 = (v3647 - v3382)
   t50 = (v3662 + 0x4a723)
   t51 = concat(extract<63:8>(v3382), 0x0)
   t52 = (v3678 + v3649)
   t53 = (v3906 - v3898)
   t54 = (v3916 + v3908)
   t55 = (v3971 ^ v3969)
   t56 = (v3975 * v3969)
   t57 = (v3986 >> 0x3c)
   t58 = (v3995 >> 0x20)
   t59 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
   t60 = (v4004 ^ v3982)
   t61 = (v4019 * v3969)
   t62 = (v4032 ^ v4030)
   t63 = (v4034 * v4030)
   t64 = (v4045 >> 0x3c)
   t65 = (v4054 >> 0x20)
   t66 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t67 = (v4063 ^ v4041)
   t68 = (v4070 * v4030)
   t69 = (v4077 ^ v4026)
   t70 = (v4090 ^ v4088)
   t71 = (v4094 * v4088)
   t72 = (v4105 >> 0x3c)
   t73 = (v4114 >> 0x20)
   t74 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
   t75 = (v4130 ^ v4081)
   t76 = (v4123 ^ v4101)
   t77 = (v4139 * v4088)
   t78 = (v4146 ^ v4026)
   t79 = (v4157 ^ v4150)
   t80 = (v4159 | v4132)
   t81 = (v4175 ^ v4173)
   t82 = (v4190 * v4173)
   t83 = (v4201 >> 0x3c)
   t84 = (v4210 >> 0x20)
   t85 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t86 = (v4219 ^ v4197)
   t87 = (v4226 * v4173)
   t88 = (v4233 ^ v4026)
   t89 = (v4244 ^ v4237)
   t90 = (v4273 - v4011)
   t91 = (v4246 | v4166)
   t92 = concat(0x0, ((v4312 == 1) ? 0x1 : 0x0))
   t93 = (v4340 ^ v4338)
   t94 = (v4342 * v4338)
   t95 = (v4353 >> 0x3c)
   t96 = (v4362 >> 0x20)
   t97 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t98 = (v4371 ^ v4349)
   t99 = (v4378 * v4338)
  t100 = (v4385 ^ v4026)
  t101 = (v4396 - v4011)
  t102 = (v4590 + v4542)
  t103 = (v4770 - v4762)
  t104 = (v4956 - v4011)
  t105 = (v4995 + v4987)
  t106 = (v4762 + v4409)
  t107 = (v5021 + v5013)
  t108 = -(v5061)
  t109 = (v5083 - v5085)
  t110 = concat(extract<63:8>(v5013), 0x6)
  t111 = zext<?>(v5097)
  t112 = concat(extract<63:8>(v5098), 0x7)
  t113 = (v5131 - v5085)
  t114 = (v5085 + v5127)
  t115 = (v5133 - v5127)
  t116 = -(v5190)
  t117 = (v5236 - v5243)
  t118 = (v5253 + v5245)
  t119 = (v5276 + v5272)
  t120 = (v5288 - v5278)
  t121 = -(v5298)
  t122 = -(v5306)
  t123 = concat(0x0, ((v4312 == 0) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v4312 == 0) ? 0x1 : 0x0) | 0x1))
  t125 = concat(0x0, (0x7 & (((v4312 == 0) ? 0x1 : 0x0) | 0x1)))
  t126 = zext<?>(v5405)
  t127 = (v5408 * v5396)
  t128 = zext<?>(v5455)
  t129 = (v5456 ^ v5430)
  t130 = -(v5460)
  t131 = concat(extract<63:8>(v5467), 0x1)
  t132 = concat(extract<63:8>(v5467), 0x0)
  t133 = (v5861 - v5859)
  t134 = (v5863 - v5762)
  t135 = (v5881 + v5879)
  t136 = (v5776 + v5859)
  t137 = (v5899 + v5891)
  t138 = (v6018 + v5035)
  t139 = concat(extract<63:8>(v6316), 0x0)
  t140 = (v7038 ^ v6102)
  t141 = zext<?>(v7252)
  t142 = concat(extract<63:8>(v7253), 0x1)
  t143 = (v7278 ^ v7276)
  t144 = (v7280 * v7276)
  t145 = (v7291 >> 0x3c)
  t146 = (v7300 >> 0x20)
  t147 = (v7302 >> (zext<64>(extract<7:0>(v7293)) & 0x3f))
  t148 = (v7309 ^ v7287)
  t149 = (v7325 ^ v7323)
  t150 = (v7329 * v7323)
  t151 = (v7340 >> 0x3c)
  t152 = (v7349 >> 0x20)
  t153 = (v7351 >> (zext<64>(extract<7:0>(v7342)) & 0x3f))
  t154 = (v7316 * v7276)
  t155 = (v7358 ^ v7336)
  t156 = (v7369 * v7323)
  t157 = (v7382 ^ v7380)
  t158 = (v7384 * v7380)
  t159 = (v7395 >> 0x3c)
  t160 = (v7404 >> 0x20)
  t161 = (v7406 >> (zext<64>(extract<7:0>(v7397)) & 0x3f))
  t162 = (v7413 ^ v7391)
  t163 = (v7420 * v7380)
  t164 = (v7427 ^ v7365)
  t165 = (v7438 ^ v7431)
  t166 = (v7449 ^ v7447)
  t167 = (v7464 * v7447)
  t168 = (v7475 >> 0x3c)
  t169 = (v7484 >> 0x20)
  t170 = (v7486 >> (zext<64>(extract<7:0>(v7477)) & 0x3f))
  t171 = (v7493 ^ v7471)
  t172 = (v7500 * v7447)
  t173 = (v7507 ^ v7365)
  t174 = (v7518 ^ v7511)
  t175 = (v7376 ^ v7365)
  t176 = (v7545 + v7527)
  t177 = (v7520 | v7440)
  t178 = concat(0x0, ((v7567 == 1) ? 0x1 : 0x0))
  t179 = (v7573 ^ v7571)
  t180 = (v7575 * v7571)
  t181 = (v7586 >> 0x3c)
  t182 = (v7595 >> 0x20)
  t183 = (v7597 >> (zext<64>(extract<7:0>(v7588)) & 0x3f))
  t184 = (v7604 ^ v7582)
  t185 = (v7611 * v7571)
  t186 = (v7618 ^ v7365)
  t187 = concat(0x0, ((v7637 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7645)
  t189 = (v7668 ^ v7666)
  t190 = (v7670 * v7666)
  t191 = (v7681 >> 0x3c)
  t192 = (v7690 >> 0x20)
  t193 = (v7692 >> (zext<64>(extract<7:0>(v7683)) & 0x3f))
  t194 = (v7708 ^ v7706)
  t195 = (v7710 * v7706)
  t196 = (v7721 >> 0x3c)
  t197 = (v7730 >> 0x20)
  t198 = (v7732 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
  t199 = (v7699 ^ v7677)
  t200 = (v7746 * v7666)
  t201 = (v7739 ^ v7717)
  t202 = (v7757 * v7706)
  t203 = (v7753 ^ v7764)
  t204 = (v7775 ^ v7768)
  t205 = (v7786 ^ v7784)
  t206 = (v7788 * v7784)
  t207 = (v7799 >> 0x3c)
  t208 = (v7808 >> 0x20)
  t209 = (v7810 >> (zext<64>(extract<7:0>(v7801)) & 0x3f))
  t210 = (v7817 ^ v7795)
  t211 = (v7824 * v7784)
  t212 = (v7831 ^ v7764)
  t213 = (v7842 ^ v7835)
  t214 = (v7547 * v7653)
  t215 = (v7875 - v7851)
  t216 = (v7844 | v7777)
  t217 = concat(extract<63:8>(v7889), ((v7894 == 1) ? 0x1 : 0x0))
  t218 = (v7911 ^ v7909)
  t219 = (v7926 * v7909)
  t220 = (v7937 >> 0x3c)
  t221 = (v7946 >> 0x20)
  t222 = (v7948 >> (zext<64>(extract<7:0>(v7939)) & 0x3f))
  t223 = (v7955 ^ v7933)
  t224 = (v7962 * v7909)
  t225 = concat(0x0, (0x1 & ((v7894 == 1) ? 0x1 : 0x0)))
  t226 = (v7969 ^ v7764)
  t227 = (v7987 ^ v7980)
  t228 = concat(0x0, ((v8001 == 1) ? 0x1 : 0x0))
  t229 = (v8020 ^ v8018)
  t230 = (v8022 * v8018)
  t231 = (v8033 >> 0x3c)
  t232 = (v8042 >> 0x20)
  t233 = (v8044 >> (zext<64>(extract<7:0>(v8035)) & 0x3f))
  t234 = zext<?>(v8059)
  t235 = zext<?>(v8062)
  t236 = (v8051 ^ v8029)
  t237 = (v8081 * v8018)
  t238 = (v8088 ^ v7764)
  t239 = (v7885 + v7851)
  t240 = (v8118 - v8110)
  t241 = (v8128 + v8120)
  t242 = (v8130 * v8063)
  t243 = (v8138 + v8110)
  t244 = (v8154 ^ v8150)
  t245 = (v8156 * v8150)
  t246 = (v8167 >> 0x3c)
  t247 = (v8176 >> 0x20)
  t248 = (v8178 >> (zext<64>(extract<7:0>(v8169)) & 0x3f))
  t249 = (v8194 ^ v8192)
  t250 = (v8196 * v8192)
  t251 = (v8207 >> 0x3c)
  t252 = (v8216 >> 0x20)
  t253 = (v8218 >> (zext<64>(extract<7:0>(v8209)) & 0x3f))
  t254 = (v8185 ^ v8163)
  t255 = (v8232 * v8150)
  t256 = (v8225 ^ v8203)
  t257 = (v8243 * v8192)
  t258 = (v8250 ^ v8239)
  t259 = (v8261 ^ v8254)
  t260 = (v8272 ^ v8270)
  t261 = (v8274 * v8270)
  t262 = (v8285 >> 0x3c)
  t263 = (v8294 >> 0x20)
  t264 = (v8296 >> (zext<64>(extract<7:0>(v8287)) & 0x3f))
  t265 = (v8303 ^ v8281)
  t266 = (v8310 * v8270)
  t267 = (v8317 ^ v8239)
  t268 = (v8328 ^ v8321)
  t269 = (v8348 - v8142)
  t270 = (v8330 | v8263)
  t271 = concat(extract<63:8>(v8263), ((v8380 == 1) ? 0x1 : 0x0))
  t272 = (v8386 ^ v8384)
  t273 = (v8388 * v8384)
  t274 = (v8399 >> 0x3c)
  t275 = (v8408 >> 0x20)
  t276 = (v8410 >> (zext<64>(extract<7:0>(v8401)) & 0x3f))
  t277 = (v8417 ^ v8395)
  t278 = (v8424 * v8384)
  t279 = concat(extract<63:8>(v8263), (((v8380 == 1) ? 0x1 : 0x0) & 0x1))
  t280 = (v8431 ^ v8239)
  t281 = concat(0x0, ((v8457 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v8464)
  t283 = zext<?>(v8467)
  t284 = (v8490 ^ v8488)
  t285 = (v8492 * v8488)
  t286 = (v8503 >> 0x3c)
  t287 = (v8512 >> 0x20)
  t288 = (v8514 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
  t289 = (v8521 ^ v8499)
  t290 = (v8528 * v8488)
  t291 = (v8535 ^ v8239)
  t292 = (v8557 - v8142)
  t293 = (v8559 - v8371)
  t294 = (v8575 + v8567)
  t295 = (v8577 * v8475)
  t296 = concat(extract<63:8>(v8395), 0x0)
  t297 = (v8616 ^ v8612)
  t298 = (v8618 * v8612)
  t299 = (v8629 >> 0x3c)
  t300 = (v8638 >> 0x20)
  t301 = (v8640 >> (zext<64>(extract<7:0>(v8631)) & 0x3f))
  t302 = (v8647 ^ v8625)
  t303 = (v8654 * v8612)
  t304 = (v8665 ^ v8667)
  t305 = (v8669 * v8667)
  t306 = (v8680 >> 0x3c)
  t307 = (v8689 >> 0x20)
  t308 = (v8691 >> (zext<64>(extract<7:0>(v8682)) & 0x3f))
  t309 = (v8698 ^ v8676)
  t310 = (v8705 * v8667)
  t311 = (v8712 ^ v8661)
  t312 = (v8723 ^ v8725)
  t313 = (v8727 * v8725)
  t314 = (v8738 >> 0x3c)
  t315 = (v8747 >> 0x20)
  t316 = (v8749 >> (zext<64>(extract<7:0>(v8740)) & 0x3f))
  t317 = (v8763 ^ v8716)
  t318 = (v8756 ^ v8734)
  t319 = (v8772 * v8725)
  t320 = (v8779 ^ v8661)
  t321 = (v8790 ^ v8783)
  t322 = (v8371 + v8585)
  t323 = (v8808 + v8142)
  t324 = (v8818 - v8810)
  t325 = (v8792 | v8765)
  t326 = concat(extract<63:8>(v8834), ((v8839 == 1) ? 0x1 : 0x0))
  t327 = (v8843 ^ v8845)
  t328 = (v8847 * v8845)
  t329 = (v8858 >> 0x3c)
  t330 = (v8867 >> 0x20)
  t331 = (v8869 >> (zext<64>(extract<7:0>(v8860)) & 0x3f))
  t332 = (v8876 ^ v8854)
  t333 = (v8883 * v8845)
  t334 = concat(extract<63:8>(v8834), 0x0)
  t335 = (v8890 ^ v8661)
  t336 = concat(0x0, ((v8923 == 1) ? 0x1 : 0x0))
  t337 = (v8936 ^ v8938)
  t338 = (v8940 * v8938)
  t339 = (v8951 >> 0x3c)
  t340 = (v8960 >> 0x20)
  t341 = (v8962 >> (zext<64>(extract<7:0>(v8953)) & 0x3f))
  t342 = (v8969 ^ v8947)
  t343 = (v8976 * v8938)
  t344 = (v8983 ^ v8661)
  t345 = (v8987 - v8142)
  t346 = (v8994 - v8371)
  t347 = (v9002 - v8585)
  t348 = (v9026 + v9018)
  t349 = (v8810 + v6874)
  t350 = (v9052 + v9044)
  t351 = (v9098 | v8358)
  t352 = concat(extract<63:8>(v9044), 0x0)
  t353 = (v9138 | v7889)
  t354 = concat(extract<63:8>(v9140), ((v9145 == 0) ? 0x1 : 0x0))
  t355 = concat(extract<63:8>(v9140), (((v9145 == 0) ? 0x1 : 0x0) & 0xe4))
  t356 = zext<?>(v9164)
  t357 = (v9165 | v9122)
  t358 = (v9185 * v9167)
  t359 = (v9191 + v9187)
  t360 = (v9193 * v6887)
  t361 = (v9218 & v9220)
  t362 = (v9216 + v9235)
  t363 = (v9243 + v9239)
  t364 = (v9239 & v9220)
  t365 = (v9245 & v9220)
  t366 = (v9241 >> 0x27)
  t367 = concat(0x0, (((~(v9290) & ~(v9294)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v9298)
  t369 = zext<?>(v9315)
  t370 = zext<?>(v9324)
  t371 = (v9325 << 0x27)
  t372 = zext<?>(v9341)
  t373 = (v9260 - v9342)
  t374 = (v9344 + v9332)
  t375 = (v9362 | v9364)
  t376 = (v9366 * v9352)
  t377 = (v9377 - v9342)
  t378 = (v9379 - v9373)
  t379 = (v9387 * v9122)
  t380 = (v9395 + v9373)
  t381 = (v9399 + v9342)
  t382 = (v9443 - v9451)
  t383 = (v9461 + v9453)
  t384 = (v9471 + v9451)
  t385 = (v9485 - v9477)
  t386 = (v9495 * v9487)
  t387 = (v9507 - v9477)
  t388 = (v9516 - v9499)
  t389 = (v9532 + v9524)
  t390 = (v9477 + v9499)
  t391 = (v9550 - v9499)
  t392 = (v9534 * v9109)
  t393 = (v9542 + v9560)
  t394 = (v9552 - v9560)
  t395 = zext<?>(v9623)
  t396 = (v9616 - v9624)
  t397 = (v9634 + v9626)
  t398 = (v9648 - v9624)
  t399 = (v9650 - v9644)
  t400 = (v9666 | v9122)
  t401 = (v9668 * v9658)
  t402 = (v9675 + v9644)
  t403 = (v9679 + v9624)
  t404 = (v9702 * v9167)
  t405 = (v9706 + v9439)
  t406 = (v9722 ^ v9718)
  t407 = (v9724 * v9718)
  t408 = (v9735 >> 0x3c)
  t409 = (v9744 >> 0x20)
  t410 = (v9746 >> (zext<64>(extract<7:0>(v9737)) & 0x3f))
  t411 = (v9339 ^ v9760)
  t412 = (v9762 * v9760)
  t413 = (v9773 >> 0x3c)
  t414 = (v9782 >> 0x20)
  t415 = (v9784 >> (zext<64>(extract<7:0>(v9775)) & 0x3f))
  t416 = (v9753 ^ v9731)
  t417 = (v9798 * v9718)
  t418 = (v9791 ^ v9769)
  t419 = (v9809 * v9760)
  t420 = (v9816 ^ v9805)
  t421 = (v9827 ^ v9820)
  t422 = (v9838 ^ v9836)
  t423 = (v9840 * v9836)
  t424 = (v9851 >> 0x3c)
  t425 = (v9860 >> 0x20)
  t426 = (v9862 >> (zext<64>(extract<7:0>(v9853)) & 0x3f))
  t427 = (v9869 ^ v9847)
  t428 = (v9876 * v9836)
  t429 = (v9883 ^ v9805)
  t430 = (v9894 ^ v9887)
  t431 = (v9905 - v9907)
  t432 = (v9929 - v9907)
  t433 = (v9896 | v9829)
  t434 = concat(0x0, ((v9953 == 1) ? 0x1 : 0x0))
  t435 = (v9959 ^ v9957)
  t436 = (v9961 * v9957)
  t437 = (v9972 >> 0x3c)
  t438 = (v9981 >> 0x20)
  t439 = zext<?>(v9990)
  t440 = (v9983 >> (zext<64>(extract<7:0>(v9974)) & 0x3f))
  t441 = (v9993 ^ v9968)
  t442 = (v10000 * v9957)
  t443 = (v10007 ^ v9805)
  t444 = concat(0x0, ((v10033 == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v10126)
  t446 = (v10127 * v9931)
  t447 = (v10138 - v9939)
  t448 = (v10134 + v9939)
  t449 = (v10140 - v10134)
  t450 = (v9122 | v10158)
  t451 = (v10160 | v10167)
  t452 = (v10169 * v10150)
  t453 = (v10176 + v10148)
  t454 = (v10199 - v9903)
  t455 = (v10201 * v9167)
  t456 = (v10209 + v9903)
  t457 = (v10232 * v10234)
  t458 = (v10236 + v10240)
  t459 = (v10240 - v10250)
  t460 = (v10250 + v10260)
  t461 = (v10270 - v10262)
  t462 = (v10272 * v10167)
  t463 = (v10286 - v10282)
  t464 = (v10296 + v10288)
  t465 = (v10252 + v8539)
  t466 = (v10310 - v10282)
  t467 = (v10318 - v10306)
  t468 = (v10334 + v10326)
  t469 = (v10336 * v8468)
  t470 = (v10282 + v10262)
  t471 = (v10348 + v10306)
  t472 = (v10364 + v10356)
  t473 = (v10366 + v10344)
  t474 = (v10395 + v8092)
  t475 = (v10422 * v10234)
  t476 = (v10428 + v10424)
  t477 = (v10424 - v10438)
  t478 = (v10450 + v10442)
  t479 = (v10452 * v10280)
  t480 = (v10442 - v10460)
  t481 = (v10472 + v10464)
  t482 = (v10474 * v9100)
  t483 = (v10464 - v10482)
  t484 = (v10494 + v10486)
  t485 = (v10242 + v10438)
  t486 = (v10508 + v10460)
  t487 = (v10516 + v10482)
  t488 = (v10540 + v10532)
  t489 = (v10542 + v10035)
  t490 = extract<63:56>(v2059)
  t491 = extract<55:48>(v2059)
  t492 = extract<47:40>(v2059)
  t493 = extract<39:32>(v2059)
  t494 = extract<31:24>(v2059)
  t495 = extract<23:16>(v2059)
  t496 = extract<15:8>(v2059)
  t497 = extract<63:56>(v2050)
  t498 = extract<55:48>(v2050)
  t499 = extract<47:40>(v2050)
  t500 = extract<39:32>(v2050)
  t501 = extract<31:24>(v2050)
  t502 = extract<23:16>(v2050)
  t503 = extract<15:8>(v2050)
  t504 = extract<63:56>(v2056)
  t505 = extract<55:48>(v2056)
  t506 = extract<47:40>(v2056)
  t507 = extract<39:32>(v2056)
  t508 = extract<31:24>(v2056)
  t509 = extract<23:16>(v2056)
  t510 = extract<15:8>(v2056)
  t511 = extract<63:56>(v2048)
  t512 = extract<55:48>(v2048)
  t513 = extract<47:40>(v2048)
  t514 = extract<39:32>(v2048)
  t515 = extract<31:24>(v2048)
  t516 = extract<23:16>(v2048)
  t517 = extract<15:8>(v2048)
  t518 = extract<63:56>(v2049)
  t519 = extract<55:48>(v2049)
  t520 = extract<47:40>(v2049)
  t521 = extract<39:32>(v2049)
  t522 = extract<31:24>(v2049)
  t523 = extract<23:16>(v2049)
  t524 = extract<15:8>(v2049)
  t525 = extract<63:56>(v2055)
  t526 = extract<55:48>(v2055)
  t527 = extract<47:40>(v2055)
  t528 = extract<39:32>(v2055)
  t529 = extract<31:24>(v2055)
  t530 = extract<23:16>(v2055)
  t531 = extract<15:8>(v2055)
  t532 = extract<63:56>(v2054)
  t533 = extract<55:48>(v2054)
  t534 = extract<47:40>(v2054)
  t535 = extract<39:32>(v2054)
  t536 = extract<31:24>(v2054)
  t537 = extract<23:16>(v2054)
  t538 = extract<15:8>(v2054)
  t539 = extract<63:56>(v2051)
  t540 = extract<55:48>(v2051)
  t541 = extract<47:40>(v2051)
  t542 = extract<39:32>(v2051)
  t543 = extract<31:24>(v2051)
  t544 = extract<23:16>(v2051)
  t545 = extract<15:8>(v2051)
  t546 = extract<63:56>(v2247)
  t547 = extract<55:48>(v2247)
  t548 = extract<47:40>(v2247)
  t549 = extract<39:32>(v2247)
  t550 = extract<31:24>(v2247)
  t551 = extract<23:16>(v2247)
  t552 = extract<15:8>(v2247)
  t553 = extract<63:56>(v2058)
  t554 = extract<55:48>(v2058)
  t555 = extract<47:40>(v2058)
  t556 = extract<39:32>(v2058)
  t557 = extract<31:24>(v2058)
  t558 = extract<23:16>(v2058)
  t559 = extract<15:8>(v2058)
  t560 = extract<63:56>(v2053)
  t561 = extract<55:48>(v2053)
  t562 = extract<47:40>(v2053)
  t563 = extract<39:32>(v2053)
  t564 = extract<31:24>(v2053)
  t565 = extract<23:16>(v2053)
  t566 = extract<15:8>(v2053)
  t567 = extract<63:56>(v2057)
  t568 = extract<55:48>(v2057)
  t569 = extract<47:40>(v2057)
  t570 = extract<39:32>(v2057)
  t571 = extract<31:24>(v2057)
  t572 = extract<23:16>(v2057)
  t573 = extract<15:8>(v2057)
  t574 = extract<63:56>(v3236)
  t575 = extract<55:48>(v3236)
  t576 = extract<47:40>(v3236)
  t577 = extract<39:32>(v3236)
  t578 = extract<31:24>(v3236)
  t579 = extract<23:16>(v3236)
  t580 = extract<15:8>(v3236)
  t581 = (v3349 - v3356)
  t582 = (extract<31:0>(v3368) & extract<31:0>(v3298))
  t583 = extract<63:56>(v3382)
  t584 = extract<55:48>(v3382)
  t585 = extract<47:40>(v3382)
  t586 = extract<39:32>(v3382)
  t587 = extract<31:24>(v3382)
  t588 = extract<23:16>(v3382)
  t589 = extract<15:8>(v3382)
  t590 = extract<63:56>(v4092)
  t591 = extract<55:48>(v4092)
  t592 = extract<47:40>(v4092)
  t593 = extract<39:32>(v4092)
  t594 = extract<31:24>(v4092)
  t595 = extract<23:16>(v4092)
  t596 = extract<15:8>(v4092)
  t597 = ((v4312 == 0) ? 0x1 : 0x0)
  t598 = extract<63:56>(v4389)
  t599 = extract<55:48>(v4389)
  t600 = extract<47:40>(v4389)
  t601 = extract<39:32>(v4389)
  t602 = extract<31:24>(v4389)
  t603 = extract<23:16>(v4389)
  t604 = extract<15:8>(v4389)
  t605 = extract<63:56>(v4422)
  t606 = extract<55:48>(v4422)
  t607 = extract<47:40>(v4422)
  t608 = extract<39:32>(v4422)
  t609 = extract<31:24>(v4422)
  t610 = extract<23:16>(v4422)
  t611 = extract<15:8>(v4422)
  t612 = extract<63:56>(v4437)
  t613 = extract<55:48>(v4437)
  t614 = extract<47:40>(v4437)
  t615 = extract<39:32>(v4437)
  t616 = extract<31:24>(v4437)
  t617 = extract<23:16>(v4437)
  t618 = extract<15:8>(v4437)
  t619 = extract<63:56>(v4450)
  t620 = extract<55:48>(v4450)
  t621 = extract<47:40>(v4450)
  t622 = extract<39:32>(v4450)
  t623 = extract<31:24>(v4450)
  t624 = extract<23:16>(v4450)
  t625 = extract<15:8>(v4450)
  t626 = extract<63:56>(v4463)
  t627 = extract<55:48>(v4463)
  t628 = extract<47:40>(v4463)
  t629 = extract<39:32>(v4463)
  t630 = extract<31:24>(v4463)
  t631 = extract<23:16>(v4463)
  t632 = extract<15:8>(v4463)
  t633 = extract<63:56>(v4476)
  t634 = extract<55:48>(v4476)
  t635 = extract<47:40>(v4476)
  t636 = extract<39:32>(v4476)
  t637 = extract<31:24>(v4476)
  t638 = extract<23:16>(v4476)
  t639 = extract<15:8>(v4476)
  t640 = extract<63:56>(v4011)
  t641 = extract<55:48>(v4011)
  t642 = extract<47:40>(v4011)
  t643 = extract<39:32>(v4011)
  t644 = extract<31:24>(v4011)
  t645 = extract<23:16>(v4011)
  t646 = extract<15:8>(v4011)
  t647 = extract<63:56>(v5035)
  t648 = extract<55:48>(v5035)
  t649 = extract<47:40>(v5035)
  t650 = extract<39:32>(v5035)
  t651 = extract<31:24>(v5035)
  t652 = extract<23:16>(v5035)
  t653 = extract<15:8>(v5035)
  t654 = extract<31:0>(v5095)
  t655 = extract<63:56>(v5161)
  t656 = extract<55:48>(v5161)
  t657 = extract<47:40>(v5161)
  t658 = extract<39:32>(v5161)
  t659 = extract<31:24>(v5161)
  t660 = extract<23:16>(v5161)
  t661 = extract<15:8>(v5161)
  t662 = (0x7 & (((v4312 == 0) ? 0x1 : 0x0) | 0x1))
  t663 = zext<?>(v5404)
  t664 = (extract<31:0>(v5286) * 0xe5037757)
  t665 = extract<63:56>(v5501)
  t666 = extract<55:48>(v5501)
  t667 = extract<47:40>(v5501)
  t668 = extract<39:32>(v5501)
  t669 = extract<31:24>(v5501)
  t670 = extract<23:16>(v5501)
  t671 = extract<15:8>(v5501)
  t672 = extract<63:56>(v5075)
  t673 = extract<55:48>(v5075)
  t674 = extract<47:40>(v5075)
  t675 = extract<39:32>(v5075)
  t676 = extract<31:24>(v5075)
  t677 = extract<23:16>(v5075)
  t678 = extract<15:8>(v5075)
  t679 = extract<63:56>(v5527)
  t680 = extract<55:48>(v5527)
  t681 = extract<47:40>(v5527)
  t682 = extract<39:32>(v5527)
  t683 = extract<31:24>(v5527)
  t684 = extract<23:16>(v5527)
  t685 = extract<15:8>(v5527)
  t686 = extract<63:56>(v5224)
  t687 = extract<55:48>(v5224)
  t688 = extract<47:40>(v5224)
  t689 = extract<39:32>(v5224)
  t690 = extract<31:24>(v5224)
  t691 = extract<23:16>(v5224)
  t692 = extract<15:8>(v5224)
  t693 = extract<63:56>(v5370)
  t694 = extract<55:48>(v5370)
  t695 = extract<47:40>(v5370)
  t696 = extract<39:32>(v5370)
  t697 = extract<31:24>(v5370)
  t698 = extract<23:16>(v5370)
  t699 = extract<15:8>(v5370)
  t700 = extract<63:56>(v5467)
  t701 = extract<55:48>(v5467)
  t702 = extract<47:40>(v5467)
  t703 = extract<39:32>(v5467)
  t704 = extract<31:24>(v5467)
  t705 = extract<23:16>(v5467)
  t706 = extract<15:8>(v5467)
  t707 = extract<63:56>(v5672)
  t708 = extract<55:48>(v5672)
  t709 = extract<47:40>(v5672)
  t710 = extract<39:32>(v5672)
  t711 = extract<31:24>(v5672)
  t712 = extract<23:16>(v5672)
  t713 = extract<15:8>(v5672)
  t714 = extract<63:56>(v5913)
  t715 = extract<55:48>(v5913)
  t716 = extract<47:40>(v5913)
  t717 = extract<39:32>(v5913)
  t718 = extract<31:24>(v5913)
  t719 = extract<23:16>(v5913)
  t720 = extract<15:8>(v5913)
  t721 = extract<63:56>(v6060)
  t722 = extract<55:48>(v6060)
  t723 = extract<47:40>(v6060)
  t724 = extract<39:32>(v6060)
  t725 = extract<31:24>(v6060)
  t726 = extract<23:16>(v6060)
  t727 = extract<15:8>(v6060)
  t728 = extract<63:56>(v6114)
  t729 = extract<55:48>(v6114)
  t730 = extract<47:40>(v6114)
  t731 = extract<39:32>(v6114)
  t732 = extract<31:24>(v6114)
  t733 = extract<23:16>(v6114)
  t734 = extract<15:8>(v6114)
  t735 = extract<63:56>(v6066)
  t736 = extract<55:48>(v6066)
  t737 = extract<47:40>(v6066)
  t738 = extract<39:32>(v6066)
  t739 = extract<31:24>(v6066)
  t740 = extract<23:16>(v6066)
  t741 = extract<15:8>(v6066)
  t742 = extract<63:56>(v6192)
  t743 = extract<55:48>(v6192)
  t744 = extract<47:40>(v6192)
  t745 = extract<39:32>(v6192)
  t746 = extract<31:24>(v6192)
  t747 = extract<23:16>(v6192)
  t748 = extract<15:8>(v6192)
  t749 = extract<63:56>(v6094)
  t750 = extract<55:48>(v6094)
  t751 = extract<47:40>(v6094)
  t752 = extract<39:32>(v6094)
  t753 = extract<31:24>(v6094)
  t754 = extract<23:16>(v6094)
  t755 = extract<15:8>(v6094)
  t756 = extract<63:56>(v6076)
  t757 = extract<55:48>(v6076)
  t758 = extract<47:40>(v6076)
  t759 = extract<39:32>(v6076)
  t760 = extract<31:24>(v6076)
  t761 = extract<23:16>(v6076)
  t762 = extract<15:8>(v6076)
  t763 = extract<63:56>(v6082)
  t764 = extract<55:48>(v6082)
  t765 = extract<47:40>(v6082)
  t766 = extract<39:32>(v6082)
  t767 = extract<31:24>(v6082)
  t768 = extract<23:16>(v6082)
  t769 = extract<15:8>(v6082)
  t770 = extract<63:56>(v6086)
  t771 = extract<55:48>(v6086)
  t772 = extract<47:40>(v6086)
  t773 = extract<39:32>(v6086)
  t774 = extract<31:24>(v6086)
  t775 = extract<23:16>(v6086)
  t776 = extract<15:8>(v6086)
  t777 = extract<63:56>(v6319)
  t778 = extract<55:48>(v6319)
  t779 = extract<47:40>(v6319)
  t780 = extract<39:32>(v6319)
  t781 = extract<31:24>(v6319)
  t782 = extract<23:16>(v6319)
  t783 = extract<15:8>(v6319)
  t784 = extract<63:56>(v6088)
  t785 = extract<55:48>(v6088)
  t786 = extract<47:40>(v6088)
  t787 = extract<39:32>(v6088)
  t788 = extract<31:24>(v6088)
  t789 = extract<23:16>(v6088)
  t790 = extract<15:8>(v6088)
  t791 = extract<63:56>(v6316)
  t792 = extract<55:48>(v6316)
  t793 = extract<47:40>(v6316)
  t794 = extract<39:32>(v6316)
  t795 = extract<31:24>(v6316)
  t796 = extract<23:16>(v6316)
  t797 = extract<15:8>(v6316)
  t798 = extract<63:56>(v6102)
  t799 = extract<55:48>(v6102)
  t800 = extract<47:40>(v6102)
  t801 = extract<39:32>(v6102)
  t802 = extract<31:24>(v6102)
  t803 = extract<23:16>(v6102)
  t804 = extract<15:8>(v6102)
  t805 = extract<63:56>(v6106)
  t806 = extract<55:48>(v6106)
  t807 = extract<47:40>(v6106)
  t808 = extract<39:32>(v6106)
  t809 = extract<31:24>(v6106)
  t810 = extract<23:16>(v6106)
  t811 = extract<15:8>(v6106)
  t812 = extract<63:56>(v6480)
  t813 = extract<55:48>(v6480)
  t814 = extract<47:40>(v6480)
  t815 = extract<39:32>(v6480)
  t816 = extract<31:24>(v6480)
  t817 = extract<23:16>(v6480)
  t818 = extract<15:8>(v6480)
  t819 = extract<63:56>(v6116)
  t820 = extract<55:48>(v6116)
  t821 = extract<47:40>(v6116)
  t822 = extract<39:32>(v6116)
  t823 = extract<31:24>(v6116)
  t824 = extract<23:16>(v6116)
  t825 = extract<15:8>(v6116)
  t826 = extract<63:56>(v6887)
  t827 = extract<55:48>(v6887)
  t828 = extract<47:40>(v6887)
  t829 = extract<39:32>(v6887)
  t830 = extract<31:24>(v6887)
  t831 = extract<23:16>(v6887)
  t832 = extract<15:8>(v6887)
  t833 = extract<63:56>(v6900)
  t834 = extract<55:48>(v6900)
  t835 = extract<47:40>(v6900)
  t836 = extract<39:32>(v6900)
  t837 = extract<31:24>(v6900)
  t838 = extract<23:16>(v6900)
  t839 = extract<15:8>(v6900)
  t840 = extract<63:56>(v7057)
  t841 = extract<55:48>(v7057)
  t842 = extract<47:40>(v7057)
  t843 = extract<39:32>(v7057)
  t844 = extract<31:24>(v7057)
  t845 = extract<23:16>(v7057)
  t846 = extract<15:8>(v7057)
  t847 = extract<63:56>(v7088)
  t848 = extract<55:48>(v7088)
  t849 = extract<47:40>(v7088)
  t850 = extract<39:32>(v7088)
  t851 = extract<31:24>(v7088)
  t852 = extract<23:16>(v7088)
  t853 = extract<15:8>(v7088)
  t854 = extract<63:56>(v7101)
  t855 = extract<55:48>(v7101)
  t856 = extract<47:40>(v7101)
  t857 = extract<39:32>(v7101)
  t858 = extract<31:24>(v7101)
  t859 = extract<23:16>(v7101)
  t860 = extract<15:8>(v7101)
  t861 = extract<63:56>(v7114)
  t862 = extract<55:48>(v7114)
  t863 = extract<47:40>(v7114)
  t864 = extract<39:32>(v7114)
  t865 = extract<31:24>(v7114)
  t866 = extract<23:16>(v7114)
  t867 = extract<15:8>(v7114)
  t868 = extract<63:56>(v7127)
  t869 = extract<55:48>(v7127)
  t870 = extract<47:40>(v7127)
  t871 = extract<39:32>(v7127)
  t872 = extract<31:24>(v7127)
  t873 = extract<23:16>(v7127)
  t874 = extract<15:8>(v7127)
  t875 = extract<63:56>(v7142)
  t876 = extract<55:48>(v7142)
  t877 = extract<47:40>(v7142)
  t878 = extract<39:32>(v7142)
  t879 = extract<31:24>(v7142)
  t880 = extract<23:16>(v7142)
  t881 = extract<15:8>(v7142)
  t882 = extract<31:0>(v6960)
  t883 = extract<63:56>(v7327)
  t884 = extract<55:48>(v7327)
  t885 = extract<47:40>(v7327)
  t886 = extract<39:32>(v7327)
  t887 = extract<31:24>(v7327)
  t888 = extract<23:16>(v7327)
  t889 = extract<15:8>(v7327)
  t890 = extract<63:56>(v7527)
  t891 = extract<55:48>(v7527)
  t892 = extract<47:40>(v7527)
  t893 = extract<39:32>(v7527)
  t894 = extract<31:24>(v7527)
  t895 = extract<23:16>(v7527)
  t896 = extract<15:8>(v7527)
  t897 = (v7622 - v7629)
  t898 = (extract<31:0>(v7643) & extract<31:0>(v7569))
  t899 = extract<63:56>(v7646)
  t900 = extract<55:48>(v7646)
  t901 = extract<47:40>(v7646)
  t902 = extract<39:32>(v7646)
  t903 = extract<31:24>(v7645)
  t904 = extract<23:16>(v7645)
  t905 = extract<15:8>(v7645)
  t906 = extract<63:56>(v7889)
  t907 = extract<55:48>(v7889)
  t908 = extract<47:40>(v7889)
  t909 = extract<39:32>(v7889)
  t910 = extract<31:24>(v7889)
  t911 = extract<23:16>(v7889)
  t912 = extract<15:8>(v7889)
  t913 = extract<63:56>(v7639)
  t914 = extract<55:48>(v7639)
  t915 = extract<47:40>(v7639)
  t916 = extract<39:32>(v7639)
  t917 = extract<31:24>(v7639)
  t918 = extract<23:16>(v7639)
  t919 = extract<15:8>(v7639)
  t920 = extract<63:56>(v7996)
  t921 = extract<55:48>(v7996)
  t922 = extract<47:40>(v7996)
  t923 = extract<39:32>(v7996)
  t924 = extract<31:24>(v7996)
  t925 = extract<23:16>(v7996)
  t926 = extract<15:8>(v7996)
  t927 = (0x1 & ((v7894 == 1) ? 0x1 : 0x0))
  t928 = zext<?>(v8058)
  t929 = (extract<31:0>(v8016) & v8059)
  t930 = extract<63:56>(v8063)
  t931 = extract<55:48>(v8063)
  t932 = extract<47:40>(v8063)
  t933 = extract<39:32>(v8063)
  t934 = extract<31:24>(v8062)
  t935 = extract<23:16>(v8062)
  t936 = extract<15:8>(v8062)
  t937 = extract<63:56>(v8092)
  t938 = extract<55:48>(v8092)
  t939 = extract<47:40>(v8092)
  t940 = extract<39:32>(v8092)
  t941 = extract<31:24>(v8092)
  t942 = extract<23:16>(v8092)
  t943 = extract<15:8>(v8092)
  t944 = (v8442 - v8449)
  t945 = (((v8380 == 1) ? 0x1 : 0x0) & 0x1)
  t946 = zext<?>(v8463)
  t947 = (extract<31:0>(v8461) & v8464)
  t948 = extract<63:56>(v8468)
  t949 = extract<55:48>(v8468)
  t950 = extract<47:40>(v8468)
  t951 = extract<39:32>(v8468)
  t952 = extract<31:24>(v8467)
  t953 = extract<23:16>(v8467)
  t954 = extract<15:8>(v8467)
  t955 = extract<63:56>(v8539)
  t956 = extract<55:48>(v8539)
  t957 = extract<47:40>(v8539)
  t958 = extract<39:32>(v8539)
  t959 = extract<31:24>(v8539)
  t960 = extract<23:16>(v8539)
  t961 = extract<15:8>(v8539)
  t962 = (v8901 - v8908)
  t963 = extract<63:56>(v9066)
  t964 = extract<55:48>(v9066)
  t965 = extract<47:40>(v9066)
  t966 = extract<39:32>(v9066)
  t967 = extract<31:24>(v9066)
  t968 = extract<23:16>(v9066)
  t969 = extract<15:8>(v9066)
  t970 = extract<63:56>(v9100)
  t971 = extract<55:48>(v9100)
  t972 = extract<47:40>(v9100)
  t973 = extract<39:32>(v9100)
  t974 = extract<31:24>(v9100)
  t975 = extract<23:16>(v9100)
  t976 = extract<15:8>(v9100)
  t977 = (((v9145 == 0) ? 0x1 : 0x0) & 0xe4)
  t978 = zext<?>(v9163)
  t979 = extract<63:56>(v9167)
  t980 = extract<55:48>(v9167)
  t981 = extract<47:40>(v9167)
  t982 = extract<39:32>(v9167)
  t983 = extract<31:24>(v9167)
  t984 = extract<23:16>(v9167)
  t985 = extract<15:8>(v9167)
  t986 = extract<63:56>(v9201)
  t987 = extract<55:48>(v9201)
  t988 = extract<47:40>(v9201)
  t989 = extract<39:32>(v9201)
  t990 = extract<31:24>(v9201)
  t991 = extract<23:16>(v9201)
  t992 = extract<15:8>(v9201)
  t993 = (v9222 - v9253)
  t994 = (0x95a27d + extract<31:0>(v9267))
  t995 = (v9260 - v9253)
  t996 = ((v9298 + extract<31:0>(v9296)) + zext<?>(v9309))
  t997 = (v9315 - 0x1)
  t998 = extract<31:0>(v9339)
  t999 = extract<63:56>(v9407)
  t1000 = extract<55:48>(v9407)
  t1001 = extract<47:40>(v9407)
  t1002 = extract<39:32>(v9407)
  t1003 = extract<31:24>(v9407)
  t1004 = extract<23:16>(v9407)
  t1005 = extract<15:8>(v9407)
  t1006 = extract<63:56>(v9595)
  t1007 = extract<55:48>(v9595)
  t1008 = extract<47:40>(v9595)
  t1009 = extract<39:32>(v9595)
  t1010 = extract<31:24>(v9595)
  t1011 = extract<23:16>(v9595)
  t1012 = extract<15:8>(v9595)
  t1013 = extract<31:0>(v7142)
  t1014 = extract<31:0>(v9974)
  t1015 = (v10011 - v10018)
  t1016 = extract<63:56>(v10035)
  t1017 = extract<55:48>(v10035)
  t1018 = extract<47:40>(v10035)
  t1019 = extract<39:32>(v10035)
  t1020 = extract<31:24>(v10035)
  t1021 = extract<23:16>(v10035)
  t1022 = extract<15:8>(v10035)
  t1023 = extract<63:56>(v10050)
  t1024 = extract<55:48>(v10050)
  t1025 = extract<47:40>(v10050)
  t1026 = extract<39:32>(v10050)
  t1027 = extract<31:24>(v10050)
  t1028 = extract<23:16>(v10050)
  t1029 = extract<15:8>(v10050)
  t1030 = extract<63:56>(v10063)
  t1031 = extract<55:48>(v10063)
  t1032 = extract<47:40>(v10063)
  t1033 = extract<39:32>(v10063)
  t1034 = extract<31:24>(v10063)
  t1035 = extract<23:16>(v10063)
  t1036 = extract<15:8>(v10063)
  t1037 = extract<63:56>(v10076)
  t1038 = extract<55:48>(v10076)
  t1039 = extract<47:40>(v10076)
  t1040 = extract<39:32>(v10076)
  t1041 = extract<31:24>(v10076)
  t1042 = extract<23:16>(v10076)
  t1043 = extract<15:8>(v10076)
  t1044 = extract<63:56>(v9687)
  t1045 = extract<55:48>(v9687)
  t1046 = extract<47:40>(v9687)
  t1047 = extract<39:32>(v9687)
  t1048 = extract<31:24>(v9687)
  t1049 = extract<23:16>(v9687)
  t1050 = extract<15:8>(v9687)
  t1051 = extract<63:56>(v9921)
  t1052 = extract<55:48>(v9921)
  t1053 = extract<47:40>(v9921)
  t1054 = extract<39:32>(v9921)
  t1055 = extract<31:24>(v9921)
  t1056 = extract<23:16>(v9921)
  t1057 = extract<15:8>(v9921)
  t1058 = extract<63:56>(v9710)
  t1059 = extract<55:48>(v9710)
  t1060 = extract<47:40>(v9710)
  t1061 = extract<39:32>(v9710)
  t1062 = extract<31:24>(v9710)
  t1063 = extract<23:16>(v9710)
  t1064 = extract<15:8>(v9710)
  t1065 = (extract<31:0>(v10124) & extract<31:0>(v9955))
  t1066 = extract<63:56>(v10180)
  t1067 = extract<55:48>(v10180)
  t1068 = extract<47:40>(v10180)
  t1069 = extract<39:32>(v10180)
  t1070 = extract<31:24>(v10180)
  t1071 = extract<23:16>(v10180)
  t1072 = extract<15:8>(v10180)
  t1073 = extract<63:56>(v10213)
  t1074 = extract<55:48>(v10213)
  t1075 = extract<47:40>(v10213)
  t1076 = extract<39:32>(v10213)
  t1077 = extract<31:24>(v10213)
  t1078 = extract<23:16>(v10213)
  t1079 = extract<15:8>(v10213)
  t1080 = extract<63:56>(v10374)
  t1081 = extract<55:48>(v10374)
  t1082 = extract<47:40>(v10374)
  t1083 = extract<39:32>(v10374)
  t1084 = extract<31:24>(v10374)
  t1085 = extract<23:16>(v10374)
  t1086 = extract<15:8>(v10374)
  t1087 = extract<63:56>(v10403)
  t1088 = extract<55:48>(v10403)
  t1089 = extract<47:40>(v10403)
  t1090 = extract<39:32>(v10403)
  t1091 = extract<31:24>(v10403)
  t1092 = extract<23:16>(v10403)
  t1093 = extract<15:8>(v10403)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b08ff4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805e96b8: mov rbp, rsp
    rbp = v2770;

    // 0x1805e96c6: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1805e96d2: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1805e96da: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1805e9707: mov rcx, rsi
    rcx = v2803;

    // 0x1805e9737: mov rbx, rsi
    rbx = v2889;

    // 0x1805e9774: mov r15, rcx
    r15 = v2945;

    // 0x1805e9781: mov r8, rax
    r8 = v2816;

    // 0x1805e9784: xor r8, rsi
    r8 = t1;

    // 0x1805e9787: imul r8, rsi
    r8 = t2;

    // 0x1805e978b: mov rcx, r8
    rcx = v2966;

    // 0x1805e978e: shr rcx, 0x3c
    rcx = t3;

    // 0x1805e9792: mov rdi, r8
    rdi = v2966;

    // 0x1805e9795: shr rdi, 0x20
    rdi = t4;

    // 0x1805e9799: shr rdi, cl
    rdi = t5;

    // 0x1805e97a6: mov r10, rax
    r10 = v2816;

    // 0x1805e97a9: xor r10, r9
    r10 = t6;

    // 0x1805e97ac: imul r10, r9
    r10 = t7;

    // 0x1805e97b0: mov rcx, r10
    rcx = v3006;

    // 0x1805e97b3: shr rcx, 0x3c
    rcx = t8;

    // 0x1805e97b7: mov rdx, r10
    rdx = v3006;

    // 0x1805e97ba: shr rdx, 0x20
    rdx = t9;

    // 0x1805e97be: shr rdx, cl
    rdx = t10;

    // 0x1805e97c1: xor rdi, r8
    rdi = t11;

    // 0x1805e97c4: imul rdi, rsi
    rdi = t12;

    // 0x1805e97c8: xor rdx, r10
    rdx = t13;

    // 0x1805e97cb: imul rdx, r9
    rdx = t14;

    // 0x1805e97cf: xor rdi, rdx
    rdi = t15;

    // 0x1805e97dc: add rsi, rdi
    rsi = t16;

    // 0x1805e97e9: mov r8, rax
    r8 = v2816;

    // 0x1805e97ec: xor r8, rdi
    r8 = t17;

    // 0x1805e97ef: imul r8, rdi
    r8 = t18;

    // 0x1805e97f3: mov rcx, r8
    rcx = v3085;

    // 0x1805e97f6: shr rcx, 0x3c
    rcx = t19;

    // 0x1805e97fa: mov r9, r8
    r9 = v3085;

    // 0x1805e97fd: shr r9, 0x20
    r9 = t20;

    // 0x1805e9801: shr r9, cl
    r9 = t21;

    // 0x1805e9804: xor r9, r8
    r9 = t22;

    // 0x1805e9807: imul r9, rdi
    r9 = t23;

    // 0x1805e980b: xor r9, rdx
    r9 = t24;

    // 0x1805e9818: xor r8, r9
    r8 = t25;

    // 0x1805e9825: mov r9, rax
    r9 = v2816;

    // 0x1805e9828: xor r9, rdi
    r9 = t26;

    // 0x1805e982b: imul r9, rdi
    r9 = t27;

    // 0x1805e982f: mov rcx, r9
    rcx = v3152;

    // 0x1805e9832: shr rcx, 0x3c
    rcx = t28;

    // 0x1805e9836: mov r10, r9
    r10 = v3152;

    // 0x1805e9839: shr r10, 0x20
    r10 = t29;

    // 0x1805e983d: shr r10, cl
    r10 = t30;

    // 0x1805e9840: xor r10, r9
    r10 = t31;

    // 0x1805e9843: imul r10, rdi
    r10 = t32;

    // 0x1805e9847: xor r10, rdx
    r10 = t33;

    // 0x1805e9854: xor rcx, r10
    rcx = t34;

    // 0x1805e9866: mov r10, qword ptr [rbp - 0x38]
    r10 = v2673;

    // 0x1805e986a: xor rbx, qword ptr [r10 + 0x120]
    rbx = t35;

    // 0x1805e9887: or rcx, r8
    rcx = t36;

    // 0x1805e988a: sete dil
    rdi = t37;

    // 0x1805e9898: xor rax, r8
    rax = t38;

    // 0x1805e989b: imul rax, r8
    rax = t39;

    // 0x1805e989f: mov rcx, rax
    rcx = v3309;

    // 0x1805e98a2: shr rcx, 0x3c
    rcx = t40;

    // 0x1805e98a6: mov r9, rax
    r9 = v3309;

    // 0x1805e98a9: shr r9, 0x20
    r9 = t41;

    // 0x1805e98ad: shr r9, cl
    r9 = t42;

    // 0x1805e98b0: xor r9, rax
    r9 = t43;

    // 0x1805e98b3: imul r9, r8
    r9 = t44;

    // 0x1805e98b7: xor r9, rdx
    r9 = t45;

    // 0x1805e98cc: sete al
    rax = t46;

    // 0x1805e98cf: and eax, edi
    rax = t47;

    // 0x1805e98d1: imul rax, rsi
    rax = t48;

    // 0x1805e98d5: mov rbx, rax
    rbx = v3378;

    // 0x1805e98f8: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2411;

    // 0x1805e98ff: mov r12, r10
    r12 = v3234;

    // 0x1805e990f: mov rdi, rcx
    rdi = v3415;

    // 0x1805e9912: mov r9, rcx
    r9 = v3415;

    // 0x1805e9915: xor rdi, rsi
    rdi = v3421;

    // 0x1805e991c: mov rcx, rdi
    rcx = v3434;

    // 0x1805e9923: mov rdx, rdi
    rdx = v3434;

    // 0x1805e993e: mov r8, r9
    r8 = v3425;

    // 0x1805e9941: xor r8, rdi
    r8 = v3474;

    // 0x1805e9948: mov rcx, r8
    rcx = v3485;

    // 0x1805e994f: mov rsi, r8
    rsi = v3485;

    // 0x1805e997a: mov r8, r9
    r8 = v3425;

    // 0x1805e997d: mov r15, r9
    r15 = v3425;

    // 0x1805e9980: xor r8, rdx
    r8 = v3541;

    // 0x1805e9987: mov rcx, r8
    rcx = v3554;

    // 0x1805e998e: mov r9, r8
    r9 = v3554;

    // 0x1805e99af: mov r9, rcx
    r9 = v3603;

    // 0x1805e99b2: mov r14, r11
    r14 = v2818;

    // 0x1805e99d1: mov r10, rbx
    r10 = v3382;

    // 0x1805e99db: sub rdx, rbx
    rdx = t49;

    // 0x1805e99de: add rdx, 0x4a723
    rdx = t50;

    // 0x1805e99e5: imul rdx, rcx
    rdx = v3670;

    // 0x1805e99f3: sete bl
    rbx = t51;

    // 0x1805e9a00: mov r8, r15
    r8 = v3545;

    // 0x1805e9a0a: xor r8, rdi
    r8 = v3702;

    // 0x1805e9a11: mov rcx, r8
    rcx = v3724;

    // 0x1805e9a18: mov r9, r8
    r9 = v3724;

    // 0x1805e9a47: mov r9, rcx
    r9 = v3805;

    // 0x1805e9a54: mov r8, r15
    r8 = v3545;

    // 0x1805e9a57: xor r8, rdi
    r8 = v3809;

    // 0x1805e9a5e: mov rcx, r8
    rcx = v3820;

    // 0x1805e9a65: mov rbx, r8
    rbx = v3820;

    // 0x1805e9a8a: add rdx, r10
    rdx = t52;

    // 0x1805e9a8d: mov rax, rbx
    rax = v3880;

    // 0x1805e9a90: sub rax, rdx
    rax = t53;

    // 0x1805e9a9d: add rcx, rax
    rcx = t54;

    // 0x1805e9aa4: mov r10, rcx
    r10 = v3926;

    // 0x1805e9aca: mov r9, rcx
    r9 = v3963;

    // 0x1805e9acd: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805e9adc: mov rdi, rax
    rdi = v3967;

    // 0x1805e9adf: mov r8, rax
    r8 = v3967;

    // 0x1805e9ae2: xor rdi, rsi
    rdi = t55;

    // 0x1805e9ae5: imul rdi, rsi
    rdi = t56;

    // 0x1805e9ae9: mov rcx, rdi
    rcx = v3982;

    // 0x1805e9aec: shr rcx, 0x3c
    rcx = t57;

    // 0x1805e9af0: mov rax, rdi
    rax = v3982;

    // 0x1805e9af3: shr rax, 0x20
    rax = t58;

    // 0x1805e9af7: shr rax, cl
    rax = t59;

    // 0x1805e9afa: add r10, rdx
    r10 = v3898;

    // 0x1805e9afd: xor rax, rdi
    rax = t60;

    // 0x1805e9b00: imul rax, rsi
    rax = t61;

    // 0x1805e9b0e: mov rdi, r8
    rdi = v3973;

    // 0x1805e9b11: xor rdi, rsi
    rdi = t62;

    // 0x1805e9b14: imul rdi, rsi
    rdi = t63;

    // 0x1805e9b18: mov rcx, rdi
    rcx = v4041;

    // 0x1805e9b1b: shr rcx, 0x3c
    rcx = t64;

    // 0x1805e9b1f: mov rdx, rdi
    rdx = v4041;

    // 0x1805e9b22: shr rdx, 0x20
    rdx = t65;

    // 0x1805e9b26: shr rdx, cl
    rdx = t66;

    // 0x1805e9b29: xor rdx, rdi
    rdx = t67;

    // 0x1805e9b2c: imul rdx, rsi
    rdx = t68;

    // 0x1805e9b30: xor rdx, rax
    rdx = t69;

    // 0x1805e9b3d: mov rdi, r8
    rdi = v3973;

    // 0x1805e9b40: mov rbx, r8
    rbx = v3973;

    // 0x1805e9b43: xor rdi, rsi
    rdi = t70;

    // 0x1805e9b46: imul rdi, rsi
    rdi = t71;

    // 0x1805e9b4a: mov rcx, rdi
    rcx = v4101;

    // 0x1805e9b4d: shr rcx, 0x3c
    rcx = t72;

    // 0x1805e9b51: mov r8, rdi
    r8 = v4101;

    // 0x1805e9b54: shr r8, 0x20
    r8 = t73;

    // 0x1805e9b58: shr r8, cl
    r8 = t74;

    // 0x1805e9b65: xor rcx, rdx
    rcx = t75;

    // 0x1805e9b68: xor r8, rdi
    r8 = t76;

    // 0x1805e9b6b: imul r8, rsi
    r8 = t77;

    // 0x1805e9b6f: xor r8, rax
    r8 = t78;

    // 0x1805e9b7c: xor rdx, r8
    rdx = t79;

    // 0x1805e9b7f: or rdx, rcx
    rdx = t80;

    // 0x1805e9b8c: mov rdi, rbx
    rdi = v4092;

    // 0x1805e9b8f: mov r15, rbx
    r15 = v4092;

    // 0x1805e9b96: xor rdi, rsi
    rdi = t81;

    // 0x1805e9b99: imul rdi, rsi
    rdi = t82;

    // 0x1805e9b9d: mov rcx, rdi
    rcx = v4197;

    // 0x1805e9ba0: shr rcx, 0x3c
    rcx = t83;

    // 0x1805e9ba4: mov r8, rdi
    r8 = v4197;

    // 0x1805e9ba7: shr r8, 0x20
    r8 = t84;

    // 0x1805e9bab: shr r8, cl
    r8 = t85;

    // 0x1805e9bae: xor r8, rdi
    r8 = t86;

    // 0x1805e9bb1: imul r8, rsi
    r8 = t87;

    // 0x1805e9bb5: xor r8, rax
    r8 = t88;

    // 0x1805e9bc2: xor rcx, r8
    rcx = t89;

    // 0x1805e9bd9: sub rbx, r10
    rbx = t90;

    // 0x1805e9bed: or rcx, rdx
    rcx = t91;

    // 0x1805e9bf0: sete sil
    rsi = t92;

    // 0x1805e9c09: mov rsi, r15
    rsi = v4177;

    // 0x1805e9c0c: xor rsi, rdx
    rsi = t93;

    // 0x1805e9c0f: imul rsi, rdx
    rsi = t94;

    // 0x1805e9c13: mov rcx, rsi
    rcx = v4349;

    // 0x1805e9c16: shr rcx, 0x3c
    rcx = t95;

    // 0x1805e9c1a: mov rdi, rsi
    rdi = v4349;

    // 0x1805e9c1d: shr rdi, 0x20
    rdi = t96;

    // 0x1805e9c21: shr rdi, cl
    rdi = t97;

    // 0x1805e9c24: xor rdi, rsi
    rdi = t98;

    // 0x1805e9c27: imul rdi, rdx
    rdi = t99;

    // 0x1805e9c2b: xor rdi, rax
    rdi = t100;

    // 0x1805e9c2e: mov rax, rdi
    rax = v4389;

    // 0x1805e9c38: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805e9c40: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805e9c49: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x1805e9c4e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805e9c5d: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1805e9c6c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805e9c78: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1805e9c9a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3219;

    // 0x1805e9ca6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3254;

    // 0x1805e9cae: sub rax, r10
    rax = t101;

    // 0x1805e9cb5: sub rax, rbx
    rax = v4523;

    // 0x1805e9cc2: mov r13, r12
    r13 = v4521;

    // 0x1805e9cc5: xor r13, rsi
    r13 = v4550;

    // 0x1805e9ccc: mov rcx, r13
    rcx = v4561;

    // 0x1805e9cd3: mov rdx, r13
    rdx = v4561;

    // 0x1805e9ce7: add r11, rax
    r11 = t102;

    // 0x1805e9cfb: mov r13, r12
    r13 = v4521;

    // 0x1805e9cfe: xor r13, rsi
    r13 = v4611;

    // 0x1805e9d05: mov rcx, r13
    rcx = v4622;

    // 0x1805e9d0c: mov rax, r13
    rax = v4622;

    // 0x1805e9d37: mov r8, r12
    r8 = v4521;

    // 0x1805e9d3a: xor r8, rdx
    r8 = v4678;

    // 0x1805e9d41: mov rcx, r8
    rcx = v4689;

    // 0x1805e9d48: mov r13, r8
    r13 = v4689;

    // 0x1805e9d6d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2837;

    // 0x1805e9d7e: add r13, r10
    r13 = v4011;

    // 0x1805e9d8b: sub rdx, r13
    rdx = t103;

    // 0x1805e9dab: mov r10, r12
    r10 = v4521;

    // 0x1805e9dae: xor r10, rsi
    r10 = v4806;

    // 0x1805e9db5: mov rcx, r10
    rcx = v4817;

    // 0x1805e9dbc: mov r9, r10
    r9 = v4817;

    // 0x1805e9de3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3269;

    // 0x1805e9e04: mov r9, r12
    r9 = v4521;

    // 0x1805e9e07: xor r9, r8
    r9 = v4905;

    // 0x1805e9e0e: mov rcx, r9
    rcx = v4916;

    // 0x1805e9e15: mov r10, r9
    r10 = v4916;

    // 0x1805e9e29: sub r10, qword ptr [rbp - 0x60]
    r10 = t104;

    // 0x1805e9e2d: sub r10, rbx
    r10 = v4963;

    // 0x1805e9e30: sub r10, r11
    r10 = v4971;

    // 0x1805e9e33: sub r10, rdx
    r10 = v4979;

    // 0x1805e9e40: add rax, r10
    rax = t105;

    // 0x1805e9e43: add r13, qword ptr [rbp - 0x40]
    r13 = t106;

    // 0x1805e9e47: add r13, rdx
    r13 = v5005;

    // 0x1805e9e54: add rcx, r13
    rcx = t107;

    // 0x1805e9e5b: add rcx, rax
    rcx = v5023;

    // 0x1805e9e62: or r14, qword ptr [rbp - 0x18]
    r14 = v4780;

    // 0x1805e9e66: mov rax, qword ptr [rbp - 0x80]
    rax = v4092;

    // 0x1805e9e6a: sub r12, rax
    r12 = t108;

    // 0x1805e9e71: add r12, rax
    r12 = v5061;

    // 0x1805e9e74: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4422;

    // 0x1805e9e78: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4463;

    // 0x1805e9e7c: sub rcx, rdi
    rcx = t109;

    // 0x1805e9e7f: mov r13b, byte ptr [rbp - 3]
    r13 = t110;

    // 0x1805e9e83: mov eax, r13d
    rax = t111;

    // 0x1805e9e86: or al, byte ptr [rbp - 1]
    rax = t112;

    // 0x1805e9e91: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4320;

    // 0x1805e9e95: or rdx, rbx
    rdx = v5111;

    // 0x1805e9e98: imul rcx, rdx
    rcx = v5087;

    // 0x1805e9e9c: mov r8, qword ptr [rbp - 0x28]
    r8 = v3236;

    // 0x1805e9ea0: sub r8, rdi
    r8 = t113;

    // 0x1805e9ea3: add rdi, rcx
    rdi = t114;

    // 0x1805e9ea6: sub r8, rcx
    r8 = t115;

    // 0x1805e9ead: add r8, rdi
    r8 = v5141;

    // 0x1805e9eb4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3545;

    // 0x1805e9ebb: sub r15, r10
    r15 = v4435;

    // 0x1805e9ebe: imul r15, rdx
    r15 = v5182;

    // 0x1805e9ec2: mov r9, qword ptr [rbp - 0x20]
    r9 = v4506;

    // 0x1805e9ec6: sub r9, r10
    r9 = v5194;

    // 0x1805e9ec9: sub r9, r15
    r9 = t116;

    // 0x1805e9ecc: add r15, r10
    r15 = v5190;

    // 0x1805e9ed3: add r9, r15
    r9 = v5212;

    // 0x1805e9ee0: mov r15, qword ptr [rbp - 0x68]
    r15 = v2818;

    // 0x1805e9ee7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4437;

    // 0x1805e9eee: sub rdx, rcx
    rdx = t117;

    // 0x1805e9efb: add r8, rdx
    r8 = t118;

    // 0x1805e9efe: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3851;

    // 0x1805e9f02: or rdi, qword ptr [rbp - 0x48]
    rdi = v3629;

    // 0x1805e9f06: imul rdi, r8
    rdi = v5255;

    // 0x1805e9f0a: mov r8, rcx
    r8 = v5243;

    // 0x1805e9f0d: add r8, rdi
    r8 = t119;

    // 0x1805e9f10: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4476;

    // 0x1805e9f17: mov rdx, rcx
    rdx = v5286;

    // 0x1805e9f1a: sub rdx, r8
    rdx = t120;

    // 0x1805e9f1d: mov r11, r8
    r11 = v5278;

    // 0x1805e9f20: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4283;

    // 0x1805e9f2b: add rdi, rdx
    rdi = v5272;

    // 0x1805e9f2e: sub rsi, r11
    rsi = t121;

    // 0x1805e9f31: sub rsi, rdx
    rsi = v5314;

    // 0x1805e9f34: add rdx, r11
    rdx = v5298;

    // 0x1805e9f37: neg rdi
    rdi = t122;

    // 0x1805e9f3e: sub rsi, rdi
    rsi = v5322;

    // 0x1805e9f41: add rdx, rdi
    rdx = v5330;

    // 0x1805e9f48: add rdx, rsi
    rdx = v5358;

    // 0x1805e9f4b: mov bl, byte ptr [rbp - 2]
    rbx = t123;

    // 0x1805e9f4e: or bl, byte ptr [rbp - 1]
    rbx = t124;

    // 0x1805e9f51: and al, bl
    rax = t125;

    // 0x1805e9f53: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4450;

    // 0x1805e9f5a: sub rsi, r10
    rsi = v5394;

    // 0x1805e9f5d: movzx eax, al
    rax = t126;

    // 0x1805e9f60: or rax, r14
    rax = v5406;

    // 0x1805e9f63: imul rax, rsi
    rax = t127;

    // 0x1805e9f90: imul ecx, esi
    rcx = t128;

    // 0x1805e9f93: xor rcx, rdi
    rcx = t129;

    // 0x1805e9f96: add rax, r10
    rax = v5415;

    // 0x1805e9f99: sub r10, rcx
    r10 = t130;

    // 0x1805e9f9f: or r13b, bl
    r13 = t110;

    // 0x1805e9fa2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3787;

    // 0x1805e9fb0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5035;

    // 0x1805e9fb4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x1805e9fbf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5161;

    // 0x1805e9fd9: mov r12, rdi
    r12 = v5503;

    // 0x1805e9fdc: setne al
    rax = t131;

    // 0x1805e9fe9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3629;

    // 0x1805e9fed: imul rdx, r11
    rdx = v5577;

    // 0x1805e9ffb: imul r11, rsi
    r11 = v5585;

    // 0x1805e9fff: or al, bl
    rax = t131;

    // 0x1805ea001: and al, r13b
    rax = t132;

    // 0x1805ea011: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3851;

    // 0x1805ea019: sub r11, rsi
    r11 = v5587;

    // 0x1805ea02d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4320;

    // 0x1805ea031: or r8, r13
    r8 = v5643;

    // 0x1805ea037: or r8, rax
    r8 = v5652;

    // 0x1805ea03a: or r8, r14
    r8 = v5054;

    // 0x1805ea041: add r10, rcx
    r10 = v5460;

    // 0x1805ea059: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4489;

    // 0x1805ea081: add r8, r9
    r8 = v5726;

    // 0x1805ea099: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2803;

    // 0x1805ea0a0: mov r9, qword ptr [rbp - 0x40]
    r9 = v4409;

    // 0x1805ea0a7: mov r8, r9
    r8 = v5766;

    // 0x1805ea0aa: mov r15, r9
    r15 = v5766;

    // 0x1805ea0c8: add r9, rax
    r9 = v5755;

    // 0x1805ea0e9: add r8, rax
    r8 = v5828;

    // 0x1805ea0f4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3382;

    // 0x1805ea0fb: mov rax, qword ptr [rbp - 0xc0]
    rax = v4389;

    // 0x1805ea102: sub rax, r8
    rax = t133;

    // 0x1805ea105: sub rax, r10
    rax = t134;

    // 0x1805ea108: mov rbx, rax
    rbx = v5871;

    // 0x1805ea115: add rax, rbx
    rax = t135;

    // 0x1805ea118: add r15, r8
    r15 = t136;

    // 0x1805ea125: add r8, r15
    r8 = t137;

    // 0x1805ea12c: add r8, rax
    r8 = v5901;

    // 0x1805ea137: sub r11, rdi
    r11 = v5621;

    // 0x1805ea14b: sub r11, rax
    r11 = v5932;

    // 0x1805ea162: add rdx, rsi
    rdx = v5976;

    // 0x1805ea165: add rdx, rdi
    rdx = v5984;

    // 0x1805ea168: add rdx, rax
    rdx = v5992;

    // 0x1805ea16b: add rdx, r8
    rdx = v6000;

    // 0x1805ea17b: add rax, qword ptr [rbp - 0x10]
    rax = t138;

    // 0x1805ea186: pop rbp
    rbp = v2057;

    // 0x1803dacab: mov rsp, r12
    rsp = v5573;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5075;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5527;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5224;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5370;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5467;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v2058;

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
    rax = v5672;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5734;

    // 0x180390143: pop rax
    rax = v6114;

    // 0x18039025e: pop rbx
    rbx = v6094;

    // 0x18039025f: pop rax
    rax = v6192;

    // 0x1803901b4: pop rax
    rax = v6319;

    // 0x180c13e7c: mov rax, qword ptr [r12]
    rax = v6746;

    // 0x18173d9f6: mov rbp, rsp
    rbp = v6852;

    // 0x18173da00: mov rax, qword ptr [r12]
    rax = v6779;

    // 0x18173da08: mov r11, qword ptr [r12 + 8]
    r11 = v6060;

    // 0x18173da11: mov rax, qword ptr [r12 + 0x38]
    rax = v6066;

    // 0x18173da1a: mov rax, qword ptr [r12 + 0x50]
    rax = v6303;

    // 0x18173da26: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v6467;

    // 0x18173da32: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v6813;

    // 0x18173da54: setb bl
    rbx = t139;

    // 0x18173da78: mov rcx, rsi
    rcx = v6993;

    // 0x18173da8b: imul rdx, r8
    rdx = v7007;

    // 0x18173dab0: xor rcx, qword ptr [r12 + 0x120]
    rcx = t140;

    // 0x18173dabf: mov rax, qword ptr [r12 + 0x78]
    rax = v6126;

    // 0x18173dac8: mov rax, qword ptr [r12 + 0x80]
    rax = v6076;

    // 0x18173dad7: mov rax, qword ptr [r12 + 0xa0]
    rax = v6082;

    // 0x18173dae6: mov rax, qword ptr [r12 + 0xb8]
    rax = v6086;

    // 0x18173daf2: mov rax, qword ptr [r12 + 0xc8]
    rax = v6088;

    // 0x18173db01: mov r10, qword ptr [r12 + 0x170]
    r10 = v6480;

    // 0x18173db09: mov rax, qword ptr [r12 + 0x178]
    rax = v6116;

    // 0x18173db15: mov rdi, qword ptr [r12 + 0x198]
    rdi = v6798;

    // 0x18173db3c: mov rax, rdi
    rax = v7155;

    // 0x18173db67: mov r12, r9
    r12 = v6939;

    // 0x18173db6d: mov ecx, ebx
    rcx = t141;

    // 0x18173db6f: or cl, al
    rcx = t142;

    // 0x18173db77: imul rsi, rcx
    rsi = v7262;

    // 0x18173db85: mov r11, r10
    r11 = v7140;

    // 0x18173db88: xor r11, rdx
    r11 = t143;

    // 0x18173db8b: imul r11, rdx
    r11 = t144;

    // 0x18173db8f: mov rcx, r11
    rcx = v7287;

    // 0x18173db92: shr rcx, 0x3c
    rcx = t145;

    // 0x18173db96: mov r9, r11
    r9 = v7287;

    // 0x18173db99: shr r9, 0x20
    r9 = t146;

    // 0x18173db9d: shr r9, cl
    r9 = t147;

    // 0x18173dba0: xor r9, r11
    r9 = t148;

    // 0x18173dbad: mov rbx, r10
    rbx = v7140;

    // 0x18173dbb0: mov r14, r10
    r14 = v7140;

    // 0x18173dbb3: xor rbx, r11
    rbx = t149;

    // 0x18173dbb6: imul rbx, r11
    rbx = t150;

    // 0x18173dbba: mov rcx, rbx
    rcx = v7336;

    // 0x18173dbbd: shr rcx, 0x3c
    rcx = t151;

    // 0x18173dbc1: mov r10, rbx
    r10 = v7336;

    // 0x18173dbc4: shr r10, 0x20
    r10 = t152;

    // 0x18173dbc8: shr r10, cl
    r10 = t153;

    // 0x18173dbcb: imul r9, rdx
    r9 = t154;

    // 0x18173dbcf: xor r10, rbx
    r10 = t155;

    // 0x18173dbd2: imul r10, r11
    r10 = t156;

    // 0x18173dbe0: mov r11, r14
    r11 = v7327;

    // 0x18173dbe3: xor r11, rdx
    r11 = t157;

    // 0x18173dbe6: imul r11, rdx
    r11 = t158;

    // 0x18173dbea: mov rcx, r11
    rcx = v7391;

    // 0x18173dbed: shr rcx, 0x3c
    rcx = t159;

    // 0x18173dbf1: mov rbx, r11
    rbx = v7391;

    // 0x18173dbf4: shr rbx, 0x20
    rbx = t160;

    // 0x18173dbf8: shr rbx, cl
    rbx = t161;

    // 0x18173dbfb: xor rbx, r11
    rbx = t162;

    // 0x18173dbfe: imul rbx, rdx
    rbx = t163;

    // 0x18173dc02: xor rbx, r9
    rbx = t164;

    // 0x18173dc0f: xor r11, rbx
    r11 = t165;

    // 0x18173dc1c: mov rbx, r14
    rbx = v7327;

    // 0x18173dc1f: mov r13, r14
    r13 = v7327;

    // 0x18173dc29: xor rbx, rdx
    rbx = t166;

    // 0x18173dc2c: imul rbx, rdx
    rbx = t167;

    // 0x18173dc30: mov rcx, rbx
    rcx = v7471;

    // 0x18173dc33: shr rcx, 0x3c
    rcx = t168;

    // 0x18173dc37: mov r14, rbx
    r14 = v7471;

    // 0x18173dc3a: shr r14, 0x20
    r14 = t169;

    // 0x18173dc3e: shr r14, cl
    r14 = t170;

    // 0x18173dc41: xor r14, rbx
    r14 = t171;

    // 0x18173dc44: imul r14, rdx
    r14 = t172;

    // 0x18173dc48: xor r14, r9
    r14 = t173;

    // 0x18173dc55: xor rcx, r14
    rcx = t174;

    // 0x18173dc58: xor r10, r9
    r10 = t175;

    // 0x18173dc6c: add rdx, r10
    rdx = t176;

    // 0x18173dc71: or rcx, r11
    rcx = t177;

    // 0x18173dc74: sete bl
    rbx = t178;

    // 0x18173dc81: mov r14, r13
    r14 = v7451;

    // 0x18173dc84: xor r14, r11
    r14 = t179;

    // 0x18173dc87: imul r14, r11
    r14 = t180;

    // 0x18173dc8b: mov rcx, r14
    rcx = v7582;

    // 0x18173dc8e: shr rcx, 0x3c
    rcx = t181;

    // 0x18173dc92: mov r13, r14
    r13 = v7582;

    // 0x18173dc95: shr r13, 0x20
    r13 = t182;

    // 0x18173dc99: shr r13, cl
    r13 = t183;

    // 0x18173dc9c: xor r13, r14
    r13 = t184;

    // 0x18173dc9f: imul r13, r11
    r13 = t185;

    // 0x18173dca3: xor r13, r9
    r13 = t186;

    // 0x18173dcb3: mov r10, qword ptr [rsi + rdi]
    r10 = v6887;

    // 0x18173dcbc: sete cl
    rcx = t187;

    // 0x18173dcbf: and ecx, ebx
    rcx = t188;

    // 0x18173dcc1: mov r9, rcx
    r9 = v7646;

    // 0x18173dcd5: mov rbx, r10
    rbx = v7639;

    // 0x18173dcd8: xor rbx, r11
    rbx = t189;

    // 0x18173dcdb: imul rbx, r11
    rbx = t190;

    // 0x18173dcdf: mov rcx, rbx
    rcx = v7677;

    // 0x18173dce2: shr rcx, 0x3c
    rcx = t191;

    // 0x18173dce6: mov rdi, rbx
    rdi = v7677;

    // 0x18173dce9: shr rdi, 0x20
    rdi = t192;

    // 0x18173dced: shr rdi, cl
    rdi = t193;

    // 0x18173dcfa: mov r13, r10
    r13 = v7639;

    // 0x18173dcfd: xor r13, r14
    r13 = t194;

    // 0x18173dd00: imul r13, r14
    r13 = t195;

    // 0x18173dd04: mov rcx, r13
    rcx = v7717;

    // 0x18173dd07: shr rcx, 0x3c
    rcx = t196;

    // 0x18173dd0b: mov rsi, r13
    rsi = v7717;

    // 0x18173dd0e: shr rsi, 0x20
    rsi = t197;

    // 0x18173dd12: shr rsi, cl
    rsi = t198;

    // 0x18173dd15: xor rdi, rbx
    rdi = t199;

    // 0x18173dd18: imul rdi, r11
    rdi = t200;

    // 0x18173dd1c: xor rsi, r13
    rsi = t201;

    // 0x18173dd1f: imul rsi, r14
    rsi = t202;

    // 0x18173dd23: xor rdi, rsi
    rdi = t203;

    // 0x18173dd30: xor r11, rdi
    r11 = t204;

    // 0x18173dd3d: mov rbx, r10
    rbx = v7639;

    // 0x18173dd40: xor rbx, rdi
    rbx = t205;

    // 0x18173dd43: imul rbx, rdi
    rbx = t206;

    // 0x18173dd47: mov rcx, rbx
    rcx = v7795;

    // 0x18173dd4a: shr rcx, 0x3c
    rcx = t207;

    // 0x18173dd4e: mov r14, rbx
    r14 = v7795;

    // 0x18173dd51: shr r14, 0x20
    r14 = t208;

    // 0x18173dd55: shr r14, cl
    r14 = t209;

    // 0x18173dd58: xor r14, rbx
    r14 = t210;

    // 0x18173dd5b: imul r14, rdi
    r14 = t211;

    // 0x18173dd5f: xor r14, rsi
    r14 = t212;

    // 0x18173dd6c: xor rbx, r14
    rbx = t213;

    // 0x18173dd6f: imul rdx, r9
    rdx = t214;

    // 0x18173dd87: sub rdi, rdx
    rdi = t215;

    // 0x18173dd8a: imul rdi, rcx
    rdi = v7877;

    // 0x18173dd8e: or rbx, r11
    rbx = t216;

    // 0x18173dd98: sete bl
    rbx = t217;

    // 0x18173dda5: mov r14, r10
    r14 = v7639;

    // 0x18173dda8: mov r9, r10
    r9 = v7639;

    // 0x18173ddb2: xor r14, r11
    r14 = t218;

    // 0x18173ddb5: imul r14, r11
    r14 = t219;

    // 0x18173ddb9: mov rcx, r14
    rcx = v7933;

    // 0x18173ddbc: shr rcx, 0x3c
    rcx = t220;

    // 0x18173ddc0: mov r13, r14
    r13 = v7933;

    // 0x18173ddc3: shr r13, 0x20
    r13 = t221;

    // 0x18173ddc7: shr r13, cl
    r13 = t222;

    // 0x18173ddca: xor r13, r14
    r13 = t223;

    // 0x18173ddcd: imul r13, r11
    r13 = t224;

    // 0x18173ddd1: and r8b, bl
    r8 = t225;

    // 0x18173ddd4: xor r13, rsi
    r13 = t226;

    // 0x18173dde3: xor r10, r13
    r10 = t227;

    // 0x18173dded: sete cl
    rcx = t228;

    // 0x18173ddf0: mov r10, rcx
    r10 = v8014;

    // 0x18173ddfd: mov rbx, r9
    rbx = v7913;

    // 0x18173de00: xor rbx, r11
    rbx = t229;

    // 0x18173de03: imul rbx, r11
    rbx = t230;

    // 0x18173de07: mov rcx, rbx
    rcx = v8029;

    // 0x18173de0a: shr rcx, 0x3c
    rcx = t231;

    // 0x18173de0e: mov r9, rbx
    r9 = v8029;

    // 0x18173de11: shr r9, 0x20
    r9 = t232;

    // 0x18173de15: shr r9, cl
    r9 = t233;

    // 0x18173de18: movzx ecx, r8b
    rcx = t234;

    // 0x18173de1c: and r10d, ecx
    r10 = t235;

    // 0x18173de23: xor r9, rbx
    r9 = t236;

    // 0x18173de26: imul r9, r11
    r9 = t237;

    // 0x18173de2a: xor r9, rsi
    r9 = t238;

    // 0x18173de34: add rdi, rdx
    rdi = t239;

    // 0x18173de37: mov rcx, r9
    rcx = v8092;

    // 0x18173de3a: sub rcx, rdi
    rcx = t240;

    // 0x18173de47: add r15, rcx
    r15 = t241;

    // 0x18173de4a: imul r15, r10
    r15 = t242;

    // 0x18173de4e: add r15, rdi
    r15 = t243;

    // 0x18173de5b: mov r9, qword ptr [rbp - 0x28]
    r9 = v7114;

    // 0x18173de5f: mov rdi, r9
    rdi = v8152;

    // 0x18173de62: xor rdi, rdx
    rdi = t244;

    // 0x18173de65: imul rdi, rdx
    rdi = t245;

    // 0x18173de69: mov rcx, rdi
    rcx = v8163;

    // 0x18173de6c: shr rcx, 0x3c
    rcx = t246;

    // 0x18173de70: mov rsi, rdi
    rsi = v8163;

    // 0x18173de73: shr rsi, 0x20
    rsi = t247;

    // 0x18173de77: shr rsi, cl
    rsi = t248;

    // 0x18173de84: mov rbx, r9
    rbx = v8152;

    // 0x18173de87: xor rbx, r8
    rbx = t249;

    // 0x18173de8a: imul rbx, r8
    rbx = t250;

    // 0x18173de8e: mov rcx, rbx
    rcx = v8203;

    // 0x18173de91: shr rcx, 0x3c
    rcx = t251;

    // 0x18173de95: mov r14, rbx
    r14 = v8203;

    // 0x18173de98: shr r14, 0x20
    r14 = t252;

    // 0x18173de9c: shr r14, cl
    r14 = t253;

    // 0x18173de9f: xor rsi, rdi
    rsi = t254;

    // 0x18173dea2: imul rsi, rdx
    rsi = t255;

    // 0x18173dea6: xor r14, rbx
    r14 = t256;

    // 0x18173dea9: imul r14, r8
    r14 = t257;

    // 0x18173dead: xor r14, rsi
    r14 = t258;

    // 0x18173deba: xor rdx, r14
    rdx = t259;

    // 0x18173dec7: mov r8, r9
    r8 = v8152;

    // 0x18173deca: xor r8, rdi
    r8 = t260;

    // 0x18173decd: imul r8, rdi
    r8 = t261;

    // 0x18173ded1: mov rcx, r8
    rcx = v8281;

    // 0x18173ded4: shr rcx, 0x3c
    rcx = t262;

    // 0x18173ded8: mov rbx, r8
    rbx = v8281;

    // 0x18173dedb: shr rbx, 0x20
    rbx = t263;

    // 0x18173dedf: shr rbx, cl
    rbx = t264;

    // 0x18173dee2: xor rbx, r8
    rbx = t265;

    // 0x18173dee5: imul rbx, rdi
    rbx = t266;

    // 0x18173dee9: xor rbx, rsi
    rbx = t267;

    // 0x18173def6: xor rcx, rbx
    rcx = t268;

    // 0x18173def9: mov r8, r12
    r8 = v7248;

    // 0x18173df0b: sub r12, r15
    r12 = t269;

    // 0x18173df15: imul r12, rdi
    r12 = v8350;

    // 0x18173df19: or rcx, rdx
    rcx = t270;

    // 0x18173df1c: sete dl
    rdx = t271;

    // 0x18173df29: mov rbx, r9
    rbx = v8152;

    // 0x18173df2c: xor rbx, rdi
    rbx = t272;

    // 0x18173df2f: imul rbx, rdi
    rbx = t273;

    // 0x18173df33: mov rcx, rbx
    rcx = v8395;

    // 0x18173df36: shr rcx, 0x3c
    rcx = t274;

    // 0x18173df3a: mov r14, rbx
    r14 = v8395;

    // 0x18173df3d: shr r14, 0x20
    r14 = t275;

    // 0x18173df41: shr r14, cl
    r14 = t276;

    // 0x18173df44: xor r14, rbx
    r14 = t277;

    // 0x18173df47: imul r14, rdi
    r14 = t278;

    // 0x18173df4b: and dl, al
    rdx = t279;

    // 0x18173df4d: xor r14, rsi
    r14 = t280;

    // 0x18173df62: sete cl
    rcx = t281;

    // 0x18173df65: movzx eax, dl
    rax = t282;

    // 0x18173df68: and ecx, eax
    rcx = t283;

    // 0x18173df6a: mov rdi, rcx
    rdi = v8468;

    // 0x18173df7b: mov rdx, r9
    rdx = v8152;

    // 0x18173df7e: xor rdx, rax
    rdx = t284;

    // 0x18173df81: imul rdx, rax
    rdx = t285;

    // 0x18173df85: mov rcx, rdx
    rcx = v8499;

    // 0x18173df88: shr rcx, 0x3c
    rcx = t286;

    // 0x18173df8c: mov r9, rdx
    r9 = v8499;

    // 0x18173df8f: shr r9, 0x20
    r9 = t287;

    // 0x18173df93: shr r9, cl
    r9 = t288;

    // 0x18173df96: xor r9, rdx
    r9 = t289;

    // 0x18173df99: imul r9, rax
    r9 = t290;

    // 0x18173df9d: xor r9, rsi
    r9 = t291;

    // 0x18173dfa7: mov rax, r9
    rax = v8539;

    // 0x18173dfaa: sub rax, r15
    rax = t292;

    // 0x18173dfad: sub rax, r12
    rax = t293;

    // 0x18173dfba: add r11, rax
    r11 = t294;

    // 0x18173dfbd: imul r11, rdi
    r11 = t295;

    // 0x18173dfd2: seta bl
    rbx = t296;

    // 0x18173dfdf: mov r9, qword ptr [rbp - 0x40]
    r9 = v7142;

    // 0x18173dfe3: mov rdx, r9
    rdx = v8614;

    // 0x18173dfe6: xor rdx, rax
    rdx = t297;

    // 0x18173dfe9: imul rdx, rax
    rdx = t298;

    // 0x18173dfed: mov rcx, rdx
    rcx = v8625;

    // 0x18173dff0: shr rcx, 0x3c
    rcx = t299;

    // 0x18173dff4: mov rdi, rdx
    rdi = v8625;

    // 0x18173dff7: shr rdi, 0x20
    rdi = t300;

    // 0x18173dffb: shr rdi, cl
    rdi = t301;

    // 0x18173dffe: xor rdi, rdx
    rdi = t302;

    // 0x18173e001: imul rdi, rax
    rdi = t303;

    // 0x18173e005: mov rdx, r9
    rdx = v8614;

    // 0x18173e012: xor rdx, r13
    rdx = t304;

    // 0x18173e015: imul rdx, r13
    rdx = t305;

    // 0x18173e019: mov rcx, rdx
    rcx = v8676;

    // 0x18173e01c: shr rcx, 0x3c
    rcx = t306;

    // 0x18173e020: mov rax, rdx
    rax = v8676;

    // 0x18173e023: shr rax, 0x20
    rax = t307;

    // 0x18173e027: shr rax, cl
    rax = t308;

    // 0x18173e02a: xor rax, rdx
    rax = t309;

    // 0x18173e02d: imul rax, r13
    rax = t310;

    // 0x18173e031: xor rax, rdi
    rax = t311;

    // 0x18173e034: mov rsi, r9
    rsi = v8614;

    // 0x18173e041: xor rsi, r13
    rsi = t312;

    // 0x18173e044: imul rsi, r13
    rsi = t313;

    // 0x18173e048: mov rcx, rsi
    rcx = v8734;

    // 0x18173e04b: shr rcx, 0x3c
    rcx = t314;

    // 0x18173e04f: mov rdx, rsi
    rdx = v8734;

    // 0x18173e052: shr rdx, 0x20
    rdx = t315;

    // 0x18173e056: shr rdx, cl
    rdx = t316;

    // 0x18173e063: xor rcx, rax
    rcx = t317;

    // 0x18173e066: xor rdx, rsi
    rdx = t318;

    // 0x18173e069: imul rdx, r13
    rdx = t319;

    // 0x18173e06d: xor rdx, rdi
    rdx = t320;

    // 0x18173e07a: xor rsi, rdx
    rsi = t321;

    // 0x18173e083: lea rdx, [r12 + r11]
    rdx = t322;

    // 0x18173e087: add rdx, r15
    rdx = t323;

    // 0x18173e094: sub r8, rdx
    r8 = t324;

    // 0x18173e09f: or rsi, rcx
    rsi = t325;

    // 0x18173e0a2: sete sil
    rsi = t326;

    // 0x18173e0a6: mov rax, r9
    rax = v8614;

    // 0x18173e0b3: xor rax, r10
    rax = t327;

    // 0x18173e0b6: imul rax, r10
    rax = t328;

    // 0x18173e0ba: mov rcx, rax
    rcx = v8854;

    // 0x18173e0bd: shr rcx, 0x3c
    rcx = t329;

    // 0x18173e0c1: mov r13, rax
    r13 = v8854;

    // 0x18173e0c4: shr r13, 0x20
    r13 = t330;

    // 0x18173e0c8: shr r13, cl
    r13 = t331;

    // 0x18173e0cb: xor r13, rax
    r13 = t332;

    // 0x18173e0ce: imul r13, r10
    r13 = t333;

    // 0x18173e0d2: and sil, bl
    rsi = t334;

    // 0x18173e0d5: xor r13, rdi
    r13 = t335;

    // 0x18173e0e7: sete bl
    rbx = t336;

    // 0x18173e0f0: mov rax, r9
    rax = v8614;

    // 0x18173e0fd: xor rax, rsi
    rax = t337;

    // 0x18173e100: imul rax, rsi
    rax = t338;

    // 0x18173e104: mov rcx, rax
    rcx = v8947;

    // 0x18173e107: shr rcx, 0x3c
    rcx = t339;

    // 0x18173e10b: mov r9, rax
    r9 = v8947;

    // 0x18173e10e: shr r9, 0x20
    r9 = t340;

    // 0x18173e112: shr r9, cl
    r9 = t341;

    // 0x18173e115: xor r9, rax
    r9 = t342;

    // 0x18173e118: imul r9, rsi
    r9 = t343;

    // 0x18173e11c: xor r9, rdi
    r9 = t344;

    // 0x18173e11f: sub r9, r15
    r9 = t345;

    // 0x18173e122: sub r9, r12
    r9 = t346;

    // 0x18173e125: sub r9, r11
    r9 = t347;

    // 0x18173e128: sub r9, r8
    r9 = v9010;

    // 0x18173e135: add rax, r9
    rax = t348;

    // 0x18173e138: add rdx, qword ptr [rbp - 0x60]
    rdx = t349;

    // 0x18173e13c: add rdx, r8
    rdx = v9036;

    // 0x18173e149: add rcx, rdx
    rcx = t350;

    // 0x18173e150: add rcx, rax
    rcx = v9054;

    // 0x18173e157: or r14, rbx
    r14 = v8929;

    // 0x18173e15a: mov r13, qword ptr [rbp - 0x68]
    r13 = v8337;

    // 0x18173e163: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8468;

    // 0x18173e167: or rcx, qword ptr [rbp - 0x50]
    rcx = t351;

    // 0x18173e16b: mov r11, rcx
    r11 = v9100;

    // 0x18173e16e: mov r15, rcx
    r15 = v9100;

    // 0x18173e178: or r11, r14
    r11 = v9107;

    // 0x18173e17b: mov dl, byte ptr [rbp - 8]
    rdx = t352;

    // 0x18173e180: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7996;

    // 0x18173e187: or rcx, qword ptr [rbp - 0xa0]
    rcx = t353;

    // 0x18173e18e: setne cl
    rcx = t354;

    // 0x18173e191: or cl, dl
    rcx = t354;

    // 0x18173e193: and cl, al
    rcx = t355;

    // 0x18173e195: movzx ecx, cl
    rcx = t356;

    // 0x18173e198: or rcx, r11
    rcx = t357;

    // 0x18173e1a9: imul rax, rcx
    rax = t358;

    // 0x18173e1b7: add rcx, rax
    rcx = t359;

    // 0x18173e1ba: imul rcx, qword ptr [rbp - 0x10]
    rcx = t360;

    // 0x18173e1c3: mov rax, qword ptr [rbp - 0x98]
    rax = v7639;

    // 0x18173e1ca: mov rdx, rax
    rdx = v9216;

    // 0x18173e1d7: and rdx, rdi
    rdx = t361;

    // 0x18173e1e4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6926;

    // 0x18173e1e8: mov rcx, rsi
    rcx = v9231;

    // 0x18173e1ef: lea r8, [rax + rcx]
    r8 = t362;

    // 0x18173e1f3: mov r9, rax
    r9 = v9216;

    // 0x18173e200: add rax, r8
    rax = t363;

    // 0x18173e203: and r8, rdi
    r8 = t364;

    // 0x18173e206: and rax, rdi
    rax = t365;

    // 0x18173e209: shr r9, 0x27
    r9 = t366;

    // 0x18173e216: seta bl
    rbx = t367;

    // 0x18173e219: add ecx, r9d
    rcx = t368;

    // 0x18173e21f: adc ecx, ebx
    rcx = t369;

    // 0x18173e221: dec ecx
    rcx = t370;

    // 0x18173e223: shl rcx, 0x27
    rcx = t371;

    // 0x18173e227: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7114;

    // 0x18173e22b: mov edx, ebx
    rdx = t372;

    // 0x18173e22d: sub rax, rdx
    rax = t373;

    // 0x18173e230: add rax, rcx
    rax = t374;

    // 0x18173e233: mov r10, qword ptr [rbp - 0x30]
    r10 = v8063;

    // 0x18173e237: mov rcx, r10
    rcx = v9360;

    // 0x18173e23a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7857;

    // 0x18173e23e: or rcx, rdi
    rcx = t375;

    // 0x18173e241: imul rcx, rax
    rcx = t376;

    // 0x18173e245: mov r8, qword ptr [rbp - 0x20]
    r8 = v6900;

    // 0x18173e249: sub r8, rdx
    r8 = t377;

    // 0x18173e24c: sub r8, rcx
    r8 = t378;

    // 0x18173e24f: imul r8, r11
    r8 = t379;

    // 0x18173e253: add r8, rcx
    r8 = t380;

    // 0x18173e256: add r8, rdx
    r8 = t381;

    // 0x18173e267: mov r9, r13
    r9 = v9092;

    // 0x18173e27e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7057;

    // 0x18173e285: sub rax, rdx
    rax = t382;

    // 0x18173e292: add r8, rax
    r8 = t383;

    // 0x18173e295: imul r8, rdi
    r8 = v9463;

    // 0x18173e299: mov r13, rdi
    r13 = v9364;

    // 0x18173e29c: add r8, rdx
    r8 = t384;

    // 0x18173e29f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7075;

    // 0x18173e2a3: sub rdx, r8
    rdx = t385;

    // 0x18173e2a6: mov rax, r10
    rax = v9360;

    // 0x18173e2a9: mov rsi, r10
    rsi = v9360;

    // 0x18173e2ac: imul rax, rdx
    rax = t386;

    // 0x18173e2b0: mov r10, rdx
    r10 = v9487;

    // 0x18173e2c0: mov rdi, r9
    rdi = v9428;

    // 0x18173e2c3: sub rdx, r8
    rdx = t387;

    // 0x18173e2c6: sub rdx, rax
    rdx = t388;

    // 0x18173e2d3: add r9, rdx
    r9 = t389;

    // 0x18173e2d6: add r8, rax
    r8 = t390;

    // 0x18173e2d9: mov rdx, r10
    rdx = v9503;

    // 0x18173e2dc: sub rdx, rax
    rdx = t391;

    // 0x18173e2df: imul r9, r15
    r9 = t392;

    // 0x18173e2e3: add r8, r9
    r8 = t393;

    // 0x18173e2e6: sub rdx, r9
    rdx = t394;

    // 0x18173e2f1: add rdx, r8
    rdx = v9564;

    // 0x18173e305: mov edx, dword ptr [rbp - 0x40]
    rdx = t395;

    // 0x18173e308: sub rax, rdx
    rax = t396;

    // 0x18173e315: add r8, rax
    r8 = t397;

    // 0x18173e318: imul r8, r13
    r8 = v9636;

    // 0x18173e31c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7088;

    // 0x18173e323: sub rdi, rdx
    rdi = t398;

    // 0x18173e326: sub rdi, r8
    rdi = t399;

    // 0x18173e329: mov r9, rsi
    r9 = v9497;

    // 0x18173e32c: or r9, r11
    r9 = t400;

    // 0x18173e32f: imul r9, rdi
    r9 = t401;

    // 0x18173e333: add r9, r8
    r9 = t402;

    // 0x18173e336: add r9, rdx
    r9 = t403;

    // 0x18173e341: imul r12, qword ptr [rbp - 8]
    r12 = t404;

    // 0x18173e346: add r12, rcx
    r12 = t405;

    // 0x18173e353: mov rax, rbx
    rax = v9339;

    // 0x18173e356: mov rdx, rbx
    rdx = v9339;

    // 0x18173e359: xor rdx, rsi
    rdx = t406;

    // 0x18173e35c: imul rdx, rsi
    rdx = t407;

    // 0x18173e360: mov rcx, rdx
    rcx = v9731;

    // 0x18173e363: shr rcx, 0x3c
    rcx = t408;

    // 0x18173e367: mov r10, rdx
    r10 = v9731;

    // 0x18173e36a: shr r10, 0x20
    r10 = t409;

    // 0x18173e36e: shr r10, cl
    r10 = t410;

    // 0x18173e37b: xor rbx, r8
    rbx = t411;

    // 0x18173e37e: imul rbx, r8
    rbx = t412;

    // 0x18173e382: mov rcx, rbx
    rcx = v9769;

    // 0x18173e385: shr rcx, 0x3c
    rcx = t413;

    // 0x18173e389: mov r15, rbx
    r15 = v9769;

    // 0x18173e38c: shr r15, 0x20
    r15 = t414;

    // 0x18173e390: shr r15, cl
    r15 = t415;

    // 0x18173e393: xor r10, rdx
    r10 = t416;

    // 0x18173e396: imul r10, rsi
    r10 = t417;

    // 0x18173e39a: xor r15, rbx
    r15 = t418;

    // 0x18173e39d: imul r15, r8
    r15 = t419;

    // 0x18173e3a1: xor r15, r10
    r15 = t420;

    // 0x18173e3ae: xor rdx, r15
    rdx = t421;

    // 0x18173e3bb: mov r8, rax
    r8 = v9720;

    // 0x18173e3be: xor r8, rsi
    r8 = t422;

    // 0x18173e3c1: imul r8, rsi
    r8 = t423;

    // 0x18173e3c5: mov rcx, r8
    rcx = v9847;

    // 0x18173e3c8: shr rcx, 0x3c
    rcx = t424;

    // 0x18173e3cc: mov rbx, r8
    rbx = v9847;

    // 0x18173e3cf: shr rbx, 0x20
    rbx = t425;

    // 0x18173e3d3: shr rbx, cl
    rbx = t426;

    // 0x18173e3d6: xor rbx, r8
    rbx = t427;

    // 0x18173e3d9: imul rbx, rsi
    rbx = t428;

    // 0x18173e3dd: xor rbx, r10
    rbx = t429;

    // 0x18173e3ea: xor rcx, rbx
    rcx = t430;

    // 0x18173e3ed: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7155;

    // 0x18173e3f4: mov rsi, r13
    rsi = v9903;

    // 0x18173e3f7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7101;

    // 0x18173e3fe: sub rsi, rdi
    rsi = t431;

    // 0x18173e405: add rsi, rdi
    rsi = v9907;

    // 0x18173e408: mov r8, rax
    r8 = v9720;

    // 0x18173e40b: sub r8, rdi
    r8 = t432;

    // 0x18173e40e: mov r14, rdi
    r14 = v9907;

    // 0x18173e413: or rcx, rdx
    rcx = t433;

    // 0x18173e416: sete bl
    rbx = t434;

    // 0x18173e423: mov rdx, rax
    rdx = v9720;

    // 0x18173e426: xor rdx, rdi
    rdx = t435;

    // 0x18173e429: imul rdx, rdi
    rdx = t436;

    // 0x18173e42d: mov rax, rdx
    rax = v9968;

    // 0x18173e430: shr rax, 0x3c
    rax = t437;

    // 0x18173e434: mov r15, rdx
    r15 = v9968;

    // 0x18173e437: shr r15, 0x20
    r15 = t438;

    // 0x18173e43b: mov ecx, eax
    rcx = t439;

    // 0x18173e43d: shr r15, cl
    r15 = t440;

    // 0x18173e440: xor r15, rdx
    r15 = t441;

    // 0x18173e443: imul r15, rdi
    r15 = t442;

    // 0x18173e447: xor r15, r10
    r15 = t443;

    // 0x18173e459: mov r15, qword ptr [rbp - 0x80]
    r15 = v9066;

    // 0x18173e45d: mov rax, qword ptr [rbp - 0x78]
    rax = v6742;

    // 0x18173e464: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9201;

    // 0x18173e46c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9407;

    // 0x18173e474: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9595;

    // 0x18173e491: mov r12, rax
    r12 = v10037;

    // 0x18173e494: sete dl
    rdx = t444;

    // 0x18173e497: and edx, ebx
    rdx = t445;

    // 0x18173e499: imul rdx, r8
    rdx = t446;

    // 0x18173e49d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7127;

    // 0x18173e4a4: sub rcx, r14
    rcx = t447;

    // 0x18173e4a7: lea rax, [rdx + r14]
    rax = t448;

    // 0x18173e4ab: sub rcx, rdx
    rcx = t449;

    // 0x18173e4ae: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7857;

    // 0x18173e4b2: or r11, rbx
    r11 = t450;

    // 0x18173e4b5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8063;

    // 0x18173e4b9: or r11, rdi
    r11 = t451;

    // 0x18173e4bc: imul r11, rcx
    r11 = t452;

    // 0x18173e4c0: add r11, rax
    r11 = t453;

    // 0x18173e4cb: mov rax, qword ptr [rbp - 0xd0]
    rax = v7327;

    // 0x18173e4d2: sub rax, r13
    rax = t454;

    // 0x18173e4d5: imul rax, qword ptr [rbp - 8]
    rax = t455;

    // 0x18173e4da: add rax, r13
    rax = t456;

    // 0x18173e4ef: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7646;

    // 0x18173e4f6: imul rax, r10
    rax = t457;

    // 0x18173e4fa: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6913;

    // 0x18173e501: add rax, rcx
    rax = t458;

    // 0x18173e504: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7527;

    // 0x18173e50b: sub rcx, rdx
    rcx = t459;

    // 0x18173e50e: mov r9, qword ptr [rbp - 0x60]
    r9 = v6874;

    // 0x18173e512: add rdx, r9
    rdx = t460;

    // 0x18173e51f: sub rsi, rdx
    rsi = t461;

    // 0x18173e522: mov r11, rdi
    r11 = v10167;

    // 0x18173e525: imul rsi, rdi
    rsi = t462;

    // 0x18173e529: mov rdi, rcx
    rdi = v10252;

    // 0x18173e52c: sub rdi, rsi
    rdi = t463;

    // 0x18173e539: add r8, rdi
    r8 = t464;

    // 0x18173e53c: imul r8, qword ptr [rbp - 0x50]
    r8 = v10298;

    // 0x18173e541: add rcx, qword ptr [rbp - 0xa8]
    rcx = t465;

    // 0x18173e548: sub rcx, rsi
    rcx = t466;

    // 0x18173e54b: sub rcx, r8
    rcx = t467;

    // 0x18173e558: add rdi, rcx
    rdi = t468;

    // 0x18173e55b: imul rdi, qword ptr [rbp - 0x48]
    rdi = t469;

    // 0x18173e560: add rsi, rdx
    rsi = t470;

    // 0x18173e563: add rsi, r8
    rsi = t471;

    // 0x18173e570: add rcx, rsi
    rcx = t472;

    // 0x18173e573: add rcx, rdi
    rcx = t473;

    // 0x18173e58b: add rcx, qword ptr [rbp - 0xb8]
    rcx = t474;

    // 0x18173e5a4: imul rcx, r10
    rcx = t475;

    // 0x18173e5b2: add rdx, rcx
    rdx = t476;

    // 0x18173e5b5: imul rdx, rbx
    rdx = v10430;

    // 0x18173e5b9: sub rcx, rdx
    rcx = t477;

    // 0x18173e5c6: add rsi, rcx
    rsi = t478;

    // 0x18173e5c9: imul rsi, r11
    rsi = t479;

    // 0x18173e5cd: sub rcx, rsi
    rcx = t480;

    // 0x18173e5da: add rdi, rcx
    rdi = t481;

    // 0x18173e5dd: imul rdi, qword ptr [rbp - 0x88]
    rdi = t482;

    // 0x18173e5e5: sub rcx, rdi
    rcx = t483;

    // 0x18173e5f2: add r8, rcx
    r8 = t484;

    // 0x18173e5f5: imul r8, qword ptr [rbp - 0x70]
    r8 = 0x0;

    // 0x18173e5fa: add rax, rdx
    rax = t485;

    // 0x18173e5fd: add rax, rsi
    rax = t486;

    // 0x18173e600: add rax, rdi
    rax = t487;

    // 0x18173e603: add rax, r8
    rax = v10524;

    // 0x18173e610: add rcx, rax
    rcx = t488;

    // 0x18173e613: add rcx, r15
    rcx = t489;

    // 0x18173e61d: pop rbp
    rbp = v6116;
    rsp = 0x7fff001fee38;

    // 0x1803d5236: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10374;

    // 0x1803d523e: mov rax, qword ptr [r12 + 0x78]
    rax = v10076;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t497;
    *(uint8_t*)0x7fff001fee7e = t498;
    *(uint8_t*)0x7fff001fee7d = t499;
    *(uint8_t*)0x7fff001fee7c = t500;
    *(uint8_t*)0x7fff001fee7b = t501;
    *(uint8_t*)0x7fff001fee7a = t502;
    *(uint8_t*)0x7fff001fee79 = t503;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t504;
    *(uint8_t*)0x7fff001fee26 = t505;
    *(uint8_t*)0x7fff001fee25 = t506;
    *(uint8_t*)0x7fff001fee24 = t507;
    *(uint8_t*)0x7fff001fee23 = t508;
    *(uint8_t*)0x7fff001fee22 = t509;
    *(uint8_t*)0x7fff001fee21 = t510;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t511;
    *(uint8_t*)0x7fff001feebe = t512;
    *(uint8_t*)0x7fff001feebd = t513;
    *(uint8_t*)0x7fff001feebc = t514;
    *(uint8_t*)0x7fff001feebb = t515;
    *(uint8_t*)0x7fff001feeba = t516;
    *(uint8_t*)0x7fff001feeb9 = t517;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t518;
    *(uint8_t*)0x7fff001feec6 = t519;
    *(uint8_t*)0x7fff001feec5 = t520;
    *(uint8_t*)0x7fff001feec4 = t521;
    *(uint8_t*)0x7fff001feec3 = t522;
    *(uint8_t*)0x7fff001feec2 = t523;
    *(uint8_t*)0x7fff001feec1 = t524;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t525;
    *(uint8_t*)0x7fff001feee6 = t526;
    *(uint8_t*)0x7fff001feee5 = t527;
    *(uint8_t*)0x7fff001feee4 = t528;
    *(uint8_t*)0x7fff001feee3 = t529;
    *(uint8_t*)0x7fff001feee2 = t530;
    *(uint8_t*)0x7fff001feee1 = t531;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t532;
    *(uint8_t*)0x7fff001feefe = t533;
    *(uint8_t*)0x7fff001feefd = t534;
    *(uint8_t*)0x7fff001feefc = t535;
    *(uint8_t*)0x7fff001feefb = t536;
    *(uint8_t*)0x7fff001feefa = t537;
    *(uint8_t*)0x7fff001feef9 = t538;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t539;
    *(uint8_t*)0x7fff001fef0e = t540;
    *(uint8_t*)0x7fff001fef0d = t541;
    *(uint8_t*)0x7fff001fef0c = t542;
    *(uint8_t*)0x7fff001fef0b = t543;
    *(uint8_t*)0x7fff001fef0a = t544;
    *(uint8_t*)0x7fff001fef09 = t545;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t546;
    *(uint8_t*)0x7fff001fef36 = t547;
    *(uint8_t*)0x7fff001fef35 = t548;
    *(uint8_t*)0x7fff001fef34 = t549;
    *(uint8_t*)0x7fff001fef33 = t550;
    *(uint8_t*)0x7fff001fef32 = t551;
    *(uint8_t*)0x7fff001fef31 = t552;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t553;
    *(uint8_t*)0x7fff001fef66 = t554;
    *(uint8_t*)0x7fff001fef65 = t555;
    *(uint8_t*)0x7fff001fef64 = t556;
    *(uint8_t*)0x7fff001fef63 = t557;
    *(uint8_t*)0x7fff001fef62 = t558;
    *(uint8_t*)0x7fff001fef61 = t559;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t560;
    *(uint8_t*)0x7fff001fef7e = t561;
    *(uint8_t*)0x7fff001fef7d = t562;
    *(uint8_t*)0x7fff001fef7c = t563;
    *(uint8_t*)0x7fff001fef7b = t564;
    *(uint8_t*)0x7fff001fef7a = t565;
    *(uint8_t*)0x7fff001fef79 = t566;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t567;
    *(uint8_t*)0x7fff001fefbe = t568;
    *(uint8_t*)0x7fff001fefbd = t569;
    *(uint8_t*)0x7fff001fefbc = t570;
    *(uint8_t*)0x7fff001fefbb = t571;
    *(uint8_t*)0x7fff001fefba = t572;
    *(uint8_t*)0x7fff001fefb9 = t573;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803b0469: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b09005: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b09016: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805e96b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t567;
    *(uint8_t*)0x7fff001fee36 = t568;
    *(uint8_t*)0x7fff001fee35 = t569;
    *(uint8_t*)0x7fff001fee34 = t570;
    *(uint8_t*)0x7fff001fee33 = t571;
    *(uint8_t*)0x7fff001fee32 = t572;
    *(uint8_t*)0x7fff001fee31 = t573;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805e96c2: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1805e96cb: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2803;

    // 0x1805e96ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9e1802f40d45af60;

    // 0x1805e9857: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2837;

    // 0x1805e9862: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3219;

    // 0x1805e9871: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t574;
    *(uint8_t*)0x7fff001fee0e = t575;
    *(uint8_t*)0x7fff001fee0d = t576;
    *(uint8_t*)0x7fff001fee0c = t577;
    *(uint8_t*)0x7fff001fee0b = t578;
    *(uint8_t*)0x7fff001fee0a = t579;
    *(uint8_t*)0x7fff001fee09 = t580;
    *(uint64_t*)0x7fff001fee08 = v3236;

    // 0x1805e9879: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3254;

    // 0x1805e9881: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3269;

    // 0x1805e98c4: cmp r9, rax
    *(bytes<0>*)<sym> = t581;

    // 0x1805e98cf: and eax, edi
    *(bytes<0>*)<sym> = t582;

    // 0x1805e98e2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2635d7204db50b51;

    // 0x1805e98f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2635d7204db50b52;

    // 0x1805e99c3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3629;

    // 0x1805e99d4: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t583;
    *(uint8_t*)0x7fff001fed56 = t584;
    *(uint8_t*)0x7fff001fed55 = t585;
    *(uint8_t*)0x7fff001fed54 = t586;
    *(uint8_t*)0x7fff001fed53 = t587;
    *(uint8_t*)0x7fff001fed52 = t588;
    *(uint8_t*)0x7fff001fed51 = t589;
    *(uint64_t*)0x7fff001fed50 = v3382;

    // 0x1805e99ec: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3682;

    // 0x1805e9a03: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3545;

    // 0x1805e9a3d: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3787;

    // 0x1805e9a75: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3851;

    // 0x1805e9a83: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3880;

    // 0x1805e9ab1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe16f50f38a1a386d;

    // 0x1805e9ac4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe16f50f38a1a386e;

    // 0x1805e9b92: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t590;
    *(uint8_t*)0x7fff001fedb6 = t591;
    *(uint8_t*)0x7fff001fedb5 = t592;
    *(uint8_t*)0x7fff001fedb4 = t593;
    *(uint8_t*)0x7fff001fedb3 = t594;
    *(uint8_t*)0x7fff001fedb2 = t595;
    *(uint8_t*)0x7fff001fedb1 = t596;
    *(uint64_t*)0x7fff001fedb0 = v4092;

    // 0x1805e9bc8: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1805e9be0: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4283;

    // 0x1805e9bf4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t597;
    *(uint8_t*)0x7fff001fee2e = t597;

    // 0x1805e9bfb: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4320;

    // 0x1805e9c31: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t598;
    *(uint8_t*)0x7fff001fed76 = t599;
    *(uint8_t*)0x7fff001fed75 = t600;
    *(uint8_t*)0x7fff001fed74 = t601;
    *(uint8_t*)0x7fff001fed73 = t602;
    *(uint8_t*)0x7fff001fed72 = t603;
    *(uint8_t*)0x7fff001fed71 = t604;
    *(uint64_t*)0x7fff001fed70 = v4389;

    // 0x1805e9c3c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4409;

    // 0x1805e9c45: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t605;
    *(uint8_t*)0x7fff001fedbe = t606;
    *(uint8_t*)0x7fff001fedbd = t607;
    *(uint8_t*)0x7fff001fedbc = t608;
    *(uint8_t*)0x7fff001fedbb = t609;
    *(uint8_t*)0x7fff001fedba = t610;
    *(uint8_t*)0x7fff001fedb9 = t611;
    *(uint64_t*)0x7fff001fedb8 = v4422;

    // 0x1805e9c56: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t612;
    *(uint8_t*)0x7fff001fedae = t613;
    *(uint8_t*)0x7fff001fedad = t614;
    *(uint8_t*)0x7fff001fedac = t615;
    *(uint8_t*)0x7fff001fedab = t616;
    *(uint8_t*)0x7fff001fedaa = t617;
    *(uint8_t*)0x7fff001feda9 = t618;
    *(uint64_t*)0x7fff001feda8 = v4437;

    // 0x1805e9c65: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t619;
    *(uint8_t*)0x7fff001fed96 = t620;
    *(uint8_t*)0x7fff001fed95 = t621;
    *(uint8_t*)0x7fff001fed94 = t622;
    *(uint8_t*)0x7fff001fed93 = t623;
    *(uint8_t*)0x7fff001fed92 = t624;
    *(uint8_t*)0x7fff001fed91 = t625;
    *(uint64_t*)0x7fff001fed90 = v4450;

    // 0x1805e9c74: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t626;
    *(uint8_t*)0x7fff001fedc6 = t627;
    *(uint8_t*)0x7fff001fedc5 = t628;
    *(uint8_t*)0x7fff001fedc4 = t629;
    *(uint8_t*)0x7fff001fedc3 = t630;
    *(uint8_t*)0x7fff001fedc2 = t631;
    *(uint8_t*)0x7fff001fedc1 = t632;
    *(uint64_t*)0x7fff001fedc0 = v4463;

    // 0x1805e9c80: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t633;
    *(uint8_t*)0x7fff001feda6 = t634;
    *(uint8_t*)0x7fff001feda5 = t635;
    *(uint8_t*)0x7fff001feda4 = t636;
    *(uint8_t*)0x7fff001feda3 = t637;
    *(uint8_t*)0x7fff001feda2 = t638;
    *(uint8_t*)0x7fff001feda1 = t639;
    *(uint64_t*)0x7fff001feda0 = v4476;

    // 0x1805e9c8f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4489;

    // 0x1805e9ca2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4506;

    // 0x1805e9cb1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t640;
    *(uint8_t*)0x7fff001fedd6 = t641;
    *(uint8_t*)0x7fff001fedd5 = t642;
    *(uint8_t*)0x7fff001fedd4 = t643;
    *(uint8_t*)0x7fff001fedd3 = t644;
    *(uint8_t*)0x7fff001fedd2 = t645;
    *(uint8_t*)0x7fff001fedd1 = t646;
    *(uint64_t*)0x7fff001fedd0 = v4011;

    // 0x1805e9d92: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4780;

    // 0x1805e9de0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa588708331eb137c;

    // 0x1805e9e5e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t647;
    *(uint8_t*)0x7fff001fee26 = t648;
    *(uint8_t*)0x7fff001fee25 = t649;
    *(uint8_t*)0x7fff001fee24 = t650;
    *(uint8_t*)0x7fff001fee23 = t651;
    *(uint8_t*)0x7fff001fee22 = t652;
    *(uint8_t*)0x7fff001fee21 = t653;
    *(uint64_t*)0x7fff001fee20 = v5035;

    // 0x1805e9e83: mov eax, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x1805e9eb0: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t655;
    *(uint8_t*)0x7fff001fee0e = t656;
    *(uint8_t*)0x7fff001fee0d = t657;
    *(uint8_t*)0x7fff001fee0c = t658;
    *(uint8_t*)0x7fff001fee0b = t659;
    *(uint8_t*)0x7fff001fee0a = t660;
    *(uint8_t*)0x7fff001fee09 = t661;
    *(uint64_t*)0x7fff001fee08 = v5161;

    // 0x1805e9f5d: movzx eax, al
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x1805e9f90: imul ecx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1805e9fb8: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t665;
    *(uint8_t*)0x7fff001fee46 = t666;
    *(uint8_t*)0x7fff001fee45 = t667;
    *(uint8_t*)0x7fff001fee44 = t668;
    *(uint8_t*)0x7fff001fee43 = t669;
    *(uint8_t*)0x7fff001fee42 = t670;
    *(uint8_t*)0x7fff001fee41 = t671;
    *(uint64_t*)0x7fff001fee40 = v5501;

    // 0x1805e9fbb: mov qword ptr [rdi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t672;
    *(uint8_t*)0x7fff001fee4e = t673;
    *(uint8_t*)0x7fff001fee4d = t674;
    *(uint8_t*)0x7fff001fee4c = t675;
    *(uint8_t*)0x7fff001fee4b = t676;
    *(uint8_t*)0x7fff001fee4a = t677;
    *(uint8_t*)0x7fff001fee49 = t678;
    *(uint64_t*)0x7fff001fee48 = v5075;

    // 0x1805e9fc3: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t679;
    *(uint8_t*)0x7fff001fee7e = t680;
    *(uint8_t*)0x7fff001fee7d = t681;
    *(uint8_t*)0x7fff001fee7c = t682;
    *(uint8_t*)0x7fff001fee7b = t683;
    *(uint8_t*)0x7fff001fee7a = t684;
    *(uint8_t*)0x7fff001fee79 = t685;
    *(uint64_t*)0x7fff001fee78 = v5527;

    // 0x1805e9fc7: mov qword ptr [rdi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t686;
    *(uint8_t*)0x7fff001feebe = t687;
    *(uint8_t*)0x7fff001feebd = t688;
    *(uint8_t*)0x7fff001feebc = t689;
    *(uint8_t*)0x7fff001feebb = t690;
    *(uint8_t*)0x7fff001feeba = t691;
    *(uint8_t*)0x7fff001feeb9 = t692;
    *(uint64_t*)0x7fff001feeb8 = v5224;

    // 0x1805e9fcb: mov qword ptr [rdi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t693;
    *(uint8_t*)0x7fff001feec6 = t694;
    *(uint8_t*)0x7fff001feec5 = t695;
    *(uint8_t*)0x7fff001feec4 = t696;
    *(uint8_t*)0x7fff001feec3 = t697;
    *(uint8_t*)0x7fff001feec2 = t698;
    *(uint8_t*)0x7fff001feec1 = t699;
    *(uint64_t*)0x7fff001feec0 = v5370;

    // 0x1805e9fd2: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t700;
    *(uint8_t*)0x7fff001feee6 = t701;
    *(uint8_t*)0x7fff001feee5 = t702;
    *(uint8_t*)0x7fff001feee4 = t703;
    *(uint8_t*)0x7fff001feee3 = t704;
    *(uint8_t*)0x7fff001feee2 = t705;
    *(uint8_t*)0x7fff001feee1 = t706;
    *(uint64_t*)0x7fff001feee0 = v5467;

    // 0x1805ea044: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t707;
    *(uint8_t*)0x7fff001fefb6 = t708;
    *(uint8_t*)0x7fff001fefb5 = t709;
    *(uint8_t*)0x7fff001fefb4 = t710;
    *(uint8_t*)0x7fff001fefb3 = t711;
    *(uint8_t*)0x7fff001fefb2 = t712;
    *(uint8_t*)0x7fff001fefb1 = t713;
    *(uint64_t*)0x7fff001fefb0 = v5672;

    // 0x1805ea084: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v5734;

    // 0x1805ea0ec: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v5840;

    // 0x1805ea12f: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t714;
    *(uint8_t*)0x7fff001fefe6 = t715;
    *(uint8_t*)0x7fff001fefe5 = t716;
    *(uint8_t*)0x7fff001fefe4 = t717;
    *(uint8_t*)0x7fff001fefe3 = t718;
    *(uint8_t*)0x7fff001fefe2 = t719;
    *(uint8_t*)0x7fff001fefe1 = t720;
    *(uint64_t*)0x7fff001fefe0 = v5913;

    // 0x1803dacc5: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1803dacca;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t721;
    *(uint8_t*)0x7fff001fee4e = t722;
    *(uint8_t*)0x7fff001fee4d = t723;
    *(uint8_t*)0x7fff001fee4c = t724;
    *(uint8_t*)0x7fff001fee4b = t725;
    *(uint8_t*)0x7fff001fee4a = t726;
    *(uint8_t*)0x7fff001fee49 = t727;
    *(uint64_t*)0x7fff001fee48 = v6060;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t728;
    *(uint8_t*)0x7fff001fee36 = t729;
    *(uint8_t*)0x7fff001fee35 = t730;
    *(uint8_t*)0x7fff001fee34 = t731;
    *(uint8_t*)0x7fff001fee33 = t732;
    *(uint8_t*)0x7fff001fee32 = t733;
    *(uint8_t*)0x7fff001fee31 = t734;
    *(uint64_t*)0x7fff001fee30 = v6114;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6178;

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
    *(uint8_t*)0x7fff001fee7f = t735;
    *(uint8_t*)0x7fff001fee7e = t736;
    *(uint8_t*)0x7fff001fee7d = t737;
    *(uint8_t*)0x7fff001fee7c = t738;
    *(uint8_t*)0x7fff001fee7b = t739;
    *(uint8_t*)0x7fff001fee7a = t740;
    *(uint8_t*)0x7fff001fee79 = t741;
    *(uint64_t*)0x7fff001fee78 = v6066;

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
    *(uint8_t*)0x7fff001fee2f = t742;
    *(uint8_t*)0x7fff001fee2e = t743;
    *(uint8_t*)0x7fff001fee2d = t744;
    *(uint8_t*)0x7fff001fee2c = t745;
    *(uint8_t*)0x7fff001fee2b = t746;
    *(uint8_t*)0x7fff001fee2a = t747;
    *(uint8_t*)0x7fff001fee29 = t748;
    *(uint64_t*)0x7fff001fee28 = v6192;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t749;
    *(uint8_t*)0x7fff001fee26 = t750;
    *(uint8_t*)0x7fff001fee25 = t751;
    *(uint8_t*)0x7fff001fee24 = t752;
    *(uint8_t*)0x7fff001fee23 = t753;
    *(uint8_t*)0x7fff001fee22 = t754;
    *(uint8_t*)0x7fff001fee21 = t755;
    *(uint64_t*)0x7fff001fee20 = v6094;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6303;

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
    *(uint64_t*)0x7fff001feeb8 = v6126;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t756;
    *(uint8_t*)0x7fff001feec6 = t757;
    *(uint8_t*)0x7fff001feec5 = t758;
    *(uint8_t*)0x7fff001feec4 = t759;
    *(uint8_t*)0x7fff001feec3 = t760;
    *(uint8_t*)0x7fff001feec2 = t761;
    *(uint8_t*)0x7fff001feec1 = t762;
    *(uint64_t*)0x7fff001feec0 = v6076;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6127;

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
    *(uint8_t*)0x7fff001feee7 = t763;
    *(uint8_t*)0x7fff001feee6 = t764;
    *(uint8_t*)0x7fff001feee5 = t765;
    *(uint8_t*)0x7fff001feee4 = t766;
    *(uint8_t*)0x7fff001feee3 = t767;
    *(uint8_t*)0x7fff001feee2 = t768;
    *(uint8_t*)0x7fff001feee1 = t769;
    *(uint64_t*)0x7fff001feee0 = v6082;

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
    *(uint8_t*)0x7fff001feeff = t770;
    *(uint8_t*)0x7fff001feefe = t771;
    *(uint8_t*)0x7fff001feefd = t772;
    *(uint8_t*)0x7fff001feefc = t773;
    *(uint8_t*)0x7fff001feefb = t774;
    *(uint8_t*)0x7fff001feefa = t775;
    *(uint8_t*)0x7fff001feef9 = t776;
    *(uint64_t*)0x7fff001feef8 = v6086;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t777;
    *(uint8_t*)0x7fff001fee36 = t778;
    *(uint8_t*)0x7fff001fee35 = t779;
    *(uint8_t*)0x7fff001fee34 = t780;
    *(uint8_t*)0x7fff001fee33 = t781;
    *(uint8_t*)0x7fff001fee32 = t782;
    *(uint8_t*)0x7fff001fee31 = t783;
    *(uint64_t*)0x7fff001fee30 = v6319;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v6467;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t784;
    *(uint8_t*)0x7fff001fef0e = t785;
    *(uint8_t*)0x7fff001fef0d = t786;
    *(uint8_t*)0x7fff001fef0c = t787;
    *(uint8_t*)0x7fff001fef0b = t788;
    *(uint8_t*)0x7fff001fef0a = t789;
    *(uint8_t*)0x7fff001fef09 = t790;
    *(uint64_t*)0x7fff001fef08 = v6088;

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
    *(uint8_t*)0x7fff001fef37 = t791;
    *(uint8_t*)0x7fff001fef36 = t792;
    *(uint8_t*)0x7fff001fef35 = t793;
    *(uint8_t*)0x7fff001fef34 = t794;
    *(uint8_t*)0x7fff001fef33 = t795;
    *(uint8_t*)0x7fff001fef32 = t796;
    *(uint8_t*)0x7fff001fef31 = t797;
    *(uint64_t*)0x7fff001fef30 = v6316;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6096;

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
    *(uint8_t*)0x7fff001fef67 = t798;
    *(uint8_t*)0x7fff001fef66 = t799;
    *(uint8_t*)0x7fff001fef65 = t800;
    *(uint8_t*)0x7fff001fef64 = t801;
    *(uint8_t*)0x7fff001fef63 = t802;
    *(uint8_t*)0x7fff001fef62 = t803;
    *(uint8_t*)0x7fff001fef61 = t804;
    *(uint64_t*)0x7fff001fef60 = v6102;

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
    *(uint8_t*)0x7fff001fef7f = t805;
    *(uint8_t*)0x7fff001fef7e = t806;
    *(uint8_t*)0x7fff001fef7d = t807;
    *(uint8_t*)0x7fff001fef7c = t808;
    *(uint8_t*)0x7fff001fef7b = t809;
    *(uint8_t*)0x7fff001fef7a = t810;
    *(uint8_t*)0x7fff001fef79 = t811;
    *(uint64_t*)0x7fff001fef78 = v6106;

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
    *(uint8_t*)0x7fff001fefb7 = t812;
    *(uint8_t*)0x7fff001fefb6 = t813;
    *(uint8_t*)0x7fff001fefb5 = t814;
    *(uint8_t*)0x7fff001fefb4 = t815;
    *(uint8_t*)0x7fff001fefb3 = t816;
    *(uint8_t*)0x7fff001fefb2 = t817;
    *(uint8_t*)0x7fff001fefb1 = t818;
    *(uint64_t*)0x7fff001fefb0 = v6480;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t819;
    *(uint8_t*)0x7fff001fefbe = t820;
    *(uint8_t*)0x7fff001fefbd = t821;
    *(uint8_t*)0x7fff001fefbc = t822;
    *(uint8_t*)0x7fff001fefbb = t823;
    *(uint8_t*)0x7fff001fefba = t824;
    *(uint8_t*)0x7fff001fefb9 = t825;
    *(uint64_t*)0x7fff001fefb8 = v6116;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6120;

    // 0x1803dacd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6746;

    // 0x180c13e8d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6779;

    // 0x180c13e9b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6798;

    // 0x180c13eb0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6813;

    // 0x18173d9f5: push rbp
    *(uint8_t*)0x7fff001fee37 = t819;
    *(uint8_t*)0x7fff001fee36 = t820;
    *(uint8_t*)0x7fff001fee35 = t821;
    *(uint8_t*)0x7fff001fee34 = t822;
    *(uint8_t*)0x7fff001fee33 = t823;
    *(uint8_t*)0x7fff001fee32 = t824;
    *(uint8_t*)0x7fff001fee31 = t825;
    *(uint64_t*)0x7fff001fee30 = v6116;

    // 0x18173da04: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x61;
    *(uint8_t*)0x7fff001fedd6 = 0xba;
    *(uint8_t*)0x7fff001fedd5 = 0x4a;
    *(uint8_t*)0x7fff001fedd4 = 0x37;
    *(uint8_t*)0x7fff001fedd3 = 0x87;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0xde;
    *(uint64_t*)0x7fff001fedd0 = v6874;

    // 0x18173da0d: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t826;
    *(uint8_t*)0x7fff001fee26 = t827;
    *(uint8_t*)0x7fff001fee25 = t828;
    *(uint8_t*)0x7fff001fee24 = t829;
    *(uint8_t*)0x7fff001fee23 = t830;
    *(uint8_t*)0x7fff001fee22 = t831;
    *(uint8_t*)0x7fff001fee21 = t832;
    *(uint64_t*)0x7fff001fee20 = v6887;

    // 0x18173da16: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t833;
    *(uint8_t*)0x7fff001fee16 = t834;
    *(uint8_t*)0x7fff001fee15 = t835;
    *(uint8_t*)0x7fff001fee14 = t836;
    *(uint8_t*)0x7fff001fee13 = t837;
    *(uint8_t*)0x7fff001fee12 = t838;
    *(uint8_t*)0x7fff001fee11 = t839;
    *(uint64_t*)0x7fff001fee10 = v6900;

    // 0x18173da1f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v6913;

    // 0x18173da2e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v6926;

    // 0x18173da51: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5e43402ea9a9f7c9;

    // 0x18173da67: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5e43402ea9a9f7ca;

    // 0x18173daac: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v6742;

    // 0x18173dab8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t840;
    *(uint8_t*)0x7fff001fed86 = t841;
    *(uint8_t*)0x7fff001fed85 = t842;
    *(uint8_t*)0x7fff001fed84 = t843;
    *(uint8_t*)0x7fff001fed83 = t844;
    *(uint8_t*)0x7fff001fed82 = t845;
    *(uint8_t*)0x7fff001fed81 = t846;
    *(uint64_t*)0x7fff001fed80 = v7057;

    // 0x18173dac4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7075;

    // 0x18173dad0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t847;
    *(uint8_t*)0x7fff001fed6e = t848;
    *(uint8_t*)0x7fff001fed6d = t849;
    *(uint8_t*)0x7fff001fed6c = t850;
    *(uint8_t*)0x7fff001fed6b = t851;
    *(uint8_t*)0x7fff001fed6a = t852;
    *(uint8_t*)0x7fff001fed69 = t853;
    *(uint64_t*)0x7fff001fed68 = v7088;

    // 0x18173dadf: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t854;
    *(uint8_t*)0x7fff001fed56 = t855;
    *(uint8_t*)0x7fff001fed55 = t856;
    *(uint8_t*)0x7fff001fed54 = t857;
    *(uint8_t*)0x7fff001fed53 = t858;
    *(uint8_t*)0x7fff001fed52 = t859;
    *(uint8_t*)0x7fff001fed51 = t860;
    *(uint64_t*)0x7fff001fed50 = v7101;

    // 0x18173daee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t861;
    *(uint8_t*)0x7fff001fee0e = t862;
    *(uint8_t*)0x7fff001fee0d = t863;
    *(uint8_t*)0x7fff001fee0c = t864;
    *(uint8_t*)0x7fff001fee0b = t865;
    *(uint8_t*)0x7fff001fee0a = t866;
    *(uint8_t*)0x7fff001fee09 = t867;
    *(uint64_t*)0x7fff001fee08 = v7114;

    // 0x18173dafa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t868;
    *(uint8_t*)0x7fff001fed46 = t869;
    *(uint8_t*)0x7fff001fed45 = t870;
    *(uint8_t*)0x7fff001fed44 = t871;
    *(uint8_t*)0x7fff001fed43 = t872;
    *(uint8_t*)0x7fff001fed42 = t873;
    *(uint8_t*)0x7fff001fed41 = t874;
    *(uint64_t*)0x7fff001fed40 = v7127;

    // 0x18173db11: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t875;
    *(uint8_t*)0x7fff001fedf6 = t876;
    *(uint8_t*)0x7fff001fedf5 = t877;
    *(uint8_t*)0x7fff001fedf4 = t878;
    *(uint8_t*)0x7fff001fedf3 = t879;
    *(uint8_t*)0x7fff001fedf2 = t880;
    *(uint8_t*)0x7fff001fedf1 = t881;
    *(uint64_t*)0x7fff001fedf0 = v7142;

    // 0x18173db27: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001fed37 = t826;
    *(uint8_t*)0x7fff001fed36 = t827;
    *(uint8_t*)0x7fff001fed35 = t828;
    *(uint8_t*)0x7fff001fed34 = t829;
    *(uint8_t*)0x7fff001fed33 = t830;
    *(uint8_t*)0x7fff001fed32 = t831;
    *(uint8_t*)0x7fff001fed31 = t832;
    *(uint64_t*)0x7fff001fed30 = v6887;

    // 0x18173db35: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x5b;
    *(uint8_t*)0x7fff001fed5e = 0x4d;
    *(uint8_t*)0x7fff001fed5d = 0xd3;
    *(uint8_t*)0x7fff001fed5c = 0xfa;
    *(uint8_t*)0x7fff001fed5b = 0xcb;
    *(uint8_t*)0x7fff001fed5a = 0x5a;
    *(uint8_t*)0x7fff001fed59 = 0x36;
    *(uint64_t*)0x7fff001fed58 = v7155;

    // 0x18173db4d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8;

    // 0x18173db64: cmp r9, rax
    *(bytes<0>*)<sym> = 0x81363810af59a9c;

    // 0x18173db6d: mov ecx, ebx
    *(bytes<0>*)<sym> = t882;

    // 0x18173dc22: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t883;
    *(uint8_t*)0x7fff001fed66 = t884;
    *(uint8_t*)0x7fff001fed65 = t885;
    *(uint8_t*)0x7fff001fed64 = t886;
    *(uint8_t*)0x7fff001fed63 = t887;
    *(uint8_t*)0x7fff001fed62 = t888;
    *(uint8_t*)0x7fff001fed61 = t889;
    *(uint64_t*)0x7fff001fed60 = v7327;

    // 0x18173dc5b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t890;
    *(uint8_t*)0x7fff001fed4e = t891;
    *(uint8_t*)0x7fff001fed4d = t892;
    *(uint8_t*)0x7fff001fed4c = t893;
    *(uint8_t*)0x7fff001fed4b = t894;
    *(uint8_t*)0x7fff001fed4a = t895;
    *(uint8_t*)0x7fff001fed49 = t896;
    *(uint64_t*)0x7fff001fed48 = v7527;

    // 0x18173dcb0: cmp r13, rcx
    *(bytes<0>*)<sym> = t897;

    // 0x18173dcbf: and ecx, ebx
    *(bytes<0>*)<sym> = t898;

    // 0x18173dcc4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t899;
    *(uint8_t*)0x7fff001fed76 = t900;
    *(uint8_t*)0x7fff001fed75 = t901;
    *(uint8_t*)0x7fff001fed74 = t902;
    *(uint8_t*)0x7fff001fed73 = t903;
    *(uint8_t*)0x7fff001fed72 = t904;
    *(uint8_t*)0x7fff001fed71 = t905;
    *(uint64_t*)0x7fff001fed70 = v7646;

    // 0x18173dd79: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7857;

    // 0x18173dd91: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t906;
    *(uint8_t*)0x7fff001fed96 = t907;
    *(uint8_t*)0x7fff001fed95 = t908;
    *(uint8_t*)0x7fff001fed94 = t909;
    *(uint8_t*)0x7fff001fed93 = t910;
    *(uint8_t*)0x7fff001fed92 = t911;
    *(uint8_t*)0x7fff001fed91 = t912;
    *(uint64_t*)0x7fff001fed90 = v7889;

    // 0x18173ddab: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t913;
    *(uint8_t*)0x7fff001fed9e = t914;
    *(uint8_t*)0x7fff001fed9d = t915;
    *(uint8_t*)0x7fff001fed9c = t916;
    *(uint8_t*)0x7fff001fed9b = t917;
    *(uint8_t*)0x7fff001fed9a = t918;
    *(uint8_t*)0x7fff001fed99 = t919;
    *(uint64_t*)0x7fff001fed98 = v7639;

    // 0x18173dde6: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t920;
    *(uint8_t*)0x7fff001feda6 = t921;
    *(uint8_t*)0x7fff001feda5 = t922;
    *(uint8_t*)0x7fff001feda4 = t923;
    *(uint8_t*)0x7fff001feda3 = t924;
    *(uint8_t*)0x7fff001feda2 = t925;
    *(uint8_t*)0x7fff001feda1 = t926;
    *(uint64_t*)0x7fff001feda0 = v7996;

    // 0x18173de18: movzx ecx, r8b
    *(bytes<0>*)<sym> = t927;
    *(bytes<0>*)<sym> = t928;

    // 0x18173de1c: and r10d, ecx
    *(bytes<0>*)<sym> = t929;

    // 0x18173de1f: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t930;
    *(uint8_t*)0x7fff001fee06 = t931;
    *(uint8_t*)0x7fff001fee05 = t932;
    *(uint8_t*)0x7fff001fee04 = t933;
    *(uint8_t*)0x7fff001fee03 = t934;
    *(uint8_t*)0x7fff001fee02 = t935;
    *(uint8_t*)0x7fff001fee01 = t936;
    *(uint64_t*)0x7fff001fee00 = v8063;

    // 0x18173de2d: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t937;
    *(uint8_t*)0x7fff001fed7e = t938;
    *(uint8_t*)0x7fff001fed7d = t939;
    *(uint8_t*)0x7fff001fed7c = t940;
    *(uint8_t*)0x7fff001fed7b = t941;
    *(uint8_t*)0x7fff001fed7a = t942;
    *(uint8_t*)0x7fff001fed79 = t943;
    *(uint64_t*)0x7fff001fed78 = v8092;

    // 0x18173df11: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8358;

    // 0x18173df5a: cmp r14, rax
    *(bytes<0>*)<sym> = t944;

    // 0x18173df65: movzx eax, dl
    *(bytes<0>*)<sym> = t945;
    *(bytes<0>*)<sym> = t946;

    // 0x18173df68: and ecx, eax
    *(bytes<0>*)<sym> = t947;

    // 0x18173df6d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t948;
    *(uint8_t*)0x7fff001fedee = t949;
    *(uint8_t*)0x7fff001feded = t950;
    *(uint8_t*)0x7fff001fedec = t951;
    *(uint8_t*)0x7fff001fedeb = t952;
    *(uint8_t*)0x7fff001fedea = t953;
    *(uint8_t*)0x7fff001fede9 = t954;
    *(uint64_t*)0x7fff001fede8 = v8468;

    // 0x18173dfa0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t955;
    *(uint8_t*)0x7fff001fed8e = t956;
    *(uint8_t*)0x7fff001fed8d = t957;
    *(uint8_t*)0x7fff001fed8c = t958;
    *(uint8_t*)0x7fff001fed8b = t959;
    *(uint8_t*)0x7fff001fed8a = t960;
    *(uint8_t*)0x7fff001fed89 = t961;
    *(uint64_t*)0x7fff001fed88 = v8539;

    // 0x18173dfcb: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf9827b3e30d16d58;

    // 0x18173dfce: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xca;
    *(uint8_t*)0x7fff001fedce = 0xdb;
    *(uint8_t*)0x7fff001fedcd = 0x48;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0xe5;
    *(uint8_t*)0x7fff001fedca = 0x8b;
    *(uint8_t*)0x7fff001fedc9 = 0xb3;
    *(uint64_t*)0x7fff001fedc8 = v8337;

    // 0x18173e0e4: cmp r13, rax
    *(bytes<0>*)<sym> = t962;

    // 0x18173e153: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t963;
    *(uint8_t*)0x7fff001fedb6 = t964;
    *(uint8_t*)0x7fff001fedb5 = t965;
    *(uint8_t*)0x7fff001fedb4 = t966;
    *(uint8_t*)0x7fff001fedb3 = t967;
    *(uint8_t*)0x7fff001fedb2 = t968;
    *(uint8_t*)0x7fff001fedb1 = t969;
    *(uint64_t*)0x7fff001fedb0 = v9066;

    // 0x18173e171: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t970;
    *(uint8_t*)0x7fff001fedae = t971;
    *(uint8_t*)0x7fff001fedad = t972;
    *(uint8_t*)0x7fff001fedac = t973;
    *(uint8_t*)0x7fff001fedab = t974;
    *(uint8_t*)0x7fff001fedaa = t975;
    *(uint8_t*)0x7fff001feda9 = t976;
    *(uint64_t*)0x7fff001feda8 = v9100;

    // 0x18173e195: movzx ecx, cl
    *(bytes<0>*)<sym> = t977;
    *(bytes<0>*)<sym> = t978;

    // 0x18173e19b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t979;
    *(uint8_t*)0x7fff001fee2e = t980;
    *(uint8_t*)0x7fff001fee2d = t981;
    *(uint8_t*)0x7fff001fee2c = t982;
    *(uint8_t*)0x7fff001fee2b = t983;
    *(uint8_t*)0x7fff001fee2a = t984;
    *(uint8_t*)0x7fff001fee29 = t985;
    *(uint64_t*)0x7fff001fee28 = v9167;

    // 0x18173e1bf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t986;
    *(uint8_t*)0x7fff001fee26 = t987;
    *(uint8_t*)0x7fff001fee25 = t988;
    *(uint8_t*)0x7fff001fee24 = t989;
    *(uint8_t*)0x7fff001fee23 = t990;
    *(uint8_t*)0x7fff001fee22 = t991;
    *(uint8_t*)0x7fff001fee21 = t992;
    *(uint64_t*)0x7fff001fee20 = v9201;

    // 0x18173e213: cmp rdx, r8
    *(bytes<0>*)<sym> = t993;

    // 0x18173e219: add ecx, r9d
    *(bytes<0>*)<sym> = t994;

    // 0x18173e21c: cmp rax, r8
    *(bytes<0>*)<sym> = t995;

    // 0x18173e21f: adc ecx, ebx
    *(bytes<0>*)<sym> = t996;

    // 0x18173e221: dec ecx
    *(bytes<0>*)<sym> = t997;

    // 0x18173e22b: mov edx, ebx
    *(bytes<0>*)<sym> = t998;

    // 0x18173e259: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t999;
    *(uint8_t*)0x7fff001fee16 = t1000;
    *(uint8_t*)0x7fff001fee15 = t1001;
    *(uint8_t*)0x7fff001fee14 = t1002;
    *(uint8_t*)0x7fff001fee13 = t1003;
    *(uint8_t*)0x7fff001fee12 = t1004;
    *(uint8_t*)0x7fff001fee11 = t1005;
    *(uint64_t*)0x7fff001fee10 = v9407;

    // 0x18173e2ed: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9085;

    // 0x18173e2f4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t1006;
    *(uint8_t*)0x7fff001fee1e = t1007;
    *(uint8_t*)0x7fff001fee1d = t1008;
    *(uint8_t*)0x7fff001fee1c = t1009;
    *(uint8_t*)0x7fff001fee1b = t1010;
    *(uint8_t*)0x7fff001fee1a = t1011;
    *(uint8_t*)0x7fff001fee19 = t1012;
    *(uint64_t*)0x7fff001fee18 = v9595;

    // 0x18173e305: mov edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1013;

    // 0x18173e43b: mov ecx, eax
    *(bytes<0>*)<sym> = t1014;

    // 0x18173e456: cmp r15, rcx
    *(bytes<0>*)<sym> = t1015;

    // 0x18173e461: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t1016;
    *(uint8_t*)0x7fff001fee46 = t1017;
    *(uint8_t*)0x7fff001fee45 = t1018;
    *(uint8_t*)0x7fff001fee44 = t1019;
    *(uint8_t*)0x7fff001fee43 = t1020;
    *(uint8_t*)0x7fff001fee42 = t1021;
    *(uint8_t*)0x7fff001fee41 = t1022;
    *(uint64_t*)0x7fff001fee40 = v10035;

    // 0x18173e468: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1023;
    *(uint8_t*)0x7fff001fee4e = t1024;
    *(uint8_t*)0x7fff001fee4d = t1025;
    *(uint8_t*)0x7fff001fee4c = t1026;
    *(uint8_t*)0x7fff001fee4b = t1027;
    *(uint8_t*)0x7fff001fee4a = t1028;
    *(uint8_t*)0x7fff001fee49 = t1029;
    *(uint64_t*)0x7fff001fee48 = v10050;

    // 0x18173e470: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1030;
    *(uint8_t*)0x7fff001fee7e = t1031;
    *(uint8_t*)0x7fff001fee7d = t1032;
    *(uint8_t*)0x7fff001fee7c = t1033;
    *(uint8_t*)0x7fff001fee7b = t1034;
    *(uint8_t*)0x7fff001fee7a = t1035;
    *(uint8_t*)0x7fff001fee79 = t1036;
    *(uint64_t*)0x7fff001fee78 = v10063;

    // 0x18173e478: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1037;
    *(uint8_t*)0x7fff001feebe = t1038;
    *(uint8_t*)0x7fff001feebd = t1039;
    *(uint8_t*)0x7fff001feebc = t1040;
    *(uint8_t*)0x7fff001feebb = t1041;
    *(uint8_t*)0x7fff001feeba = t1042;
    *(uint8_t*)0x7fff001feeb9 = t1043;
    *(uint64_t*)0x7fff001feeb8 = v10076;

    // 0x18173e47c: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t1044;
    *(uint8_t*)0x7fff001feec6 = t1045;
    *(uint8_t*)0x7fff001feec5 = t1046;
    *(uint8_t*)0x7fff001feec4 = t1047;
    *(uint8_t*)0x7fff001feec3 = t1048;
    *(uint8_t*)0x7fff001feec2 = t1049;
    *(uint8_t*)0x7fff001feec1 = t1050;
    *(uint64_t*)0x7fff001feec0 = v9687;

    // 0x18173e483: mov qword ptr [rax + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t1051;
    *(uint8_t*)0x7fff001feee6 = t1052;
    *(uint8_t*)0x7fff001feee5 = t1053;
    *(uint8_t*)0x7fff001feee4 = t1054;
    *(uint8_t*)0x7fff001feee3 = t1055;
    *(uint8_t*)0x7fff001feee2 = t1056;
    *(uint8_t*)0x7fff001feee1 = t1057;
    *(uint64_t*)0x7fff001feee0 = v9921;

    // 0x18173e48a: mov qword ptr [rax + 0xc0], r12
    *(uint8_t*)0x7fff001fef07 = t1058;
    *(uint8_t*)0x7fff001fef06 = t1059;
    *(uint8_t*)0x7fff001fef05 = t1060;
    *(uint8_t*)0x7fff001fef04 = t1061;
    *(uint8_t*)0x7fff001fef03 = t1062;
    *(uint8_t*)0x7fff001fef02 = t1063;
    *(uint8_t*)0x7fff001fef01 = t1064;
    *(uint64_t*)0x7fff001fef00 = v9710;

    // 0x18173e497: and edx, ebx
    *(bytes<0>*)<sym> = t1065;

    // 0x18173e4c3: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t1066;
    *(uint8_t*)0x7fff001fef0e = t1067;
    *(uint8_t*)0x7fff001fef0d = t1068;
    *(uint8_t*)0x7fff001fef0c = t1069;
    *(uint8_t*)0x7fff001fef0b = t1070;
    *(uint8_t*)0x7fff001fef0a = t1071;
    *(uint8_t*)0x7fff001fef09 = t1072;
    *(uint64_t*)0x7fff001fef08 = v10180;

    // 0x18173e4dd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1073;
    *(uint8_t*)0x7fff001fefb6 = t1074;
    *(uint8_t*)0x7fff001fefb5 = t1075;
    *(uint8_t*)0x7fff001fefb4 = t1076;
    *(uint8_t*)0x7fff001fefb3 = t1077;
    *(uint8_t*)0x7fff001fefb2 = t1078;
    *(uint8_t*)0x7fff001fefb1 = t1079;
    *(uint64_t*)0x7fff001fefb0 = v10213;

    // 0x18173e576: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1080;
    *(uint8_t*)0x7fff001fefde = t1081;
    *(uint8_t*)0x7fff001fefdd = t1082;
    *(uint8_t*)0x7fff001fefdc = t1083;
    *(uint8_t*)0x7fff001fefdb = t1084;
    *(uint8_t*)0x7fff001fefda = t1085;
    *(uint8_t*)0x7fff001fefd9 = t1086;
    *(uint64_t*)0x7fff001fefd8 = v10374;

    // 0x18173e592: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1087;
    *(uint8_t*)0x7fff001fefe6 = t1088;
    *(uint8_t*)0x7fff001fefe5 = t1089;
    *(uint8_t*)0x7fff001fefe4 = t1090;
    *(uint8_t*)0x7fff001fefe3 = t1091;
    *(uint8_t*)0x7fff001fefe2 = t1092;
    *(uint8_t*)0x7fff001fefe1 = t1093;
    *(uint64_t*)0x7fff001fefe0 = v10403;
```
