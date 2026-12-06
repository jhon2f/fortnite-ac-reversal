# Devirtualized pseudocode — chain bdll_1803c3607

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3607` |
| seed | `0x6102905b128a5e23` |
| insns_emulated | `1359` |
| expected_insns | `1298` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180402245` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1181 |
| raw mem_writes | 1649 |
| stmts after lifting | 2830 |
| constant-only writes before fold | 1193 |
| constant-only writes after fold  | 1193 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 883 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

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
    t1 = (v2794 >> 0x1)
    t2 = (v3016 ^ v3014)
    t3 = (v3018 * v3014)
    t4 = (v3029 >> 0x3c)
    t5 = (v3038 >> 0x20)
    t6 = (v3040 >> (zext<64>(extract<7:0>(v3031)) & 0x3f))
    t7 = (v3047 ^ v3025)
    t8 = (v3063 ^ v3061)
    t9 = (v3067 * v3061)
   t10 = (v3078 >> 0x3c)
   t11 = (v3087 >> 0x20)
   t12 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t13 = (v3054 * v3014)
   t14 = (v3096 ^ v3074)
   t15 = (v3107 * v3061)
   t16 = (v3122 ^ v3120)
   t17 = (v3124 * v3120)
   t18 = (v3135 >> 0x3c)
   t19 = (v3144 >> 0x20)
   t20 = (v3146 >> (zext<64>(extract<7:0>(v3137)) & 0x3f))
   t21 = (v3153 ^ v3131)
   t22 = (v3160 * v3120)
   t23 = (v3167 ^ v3103)
   t24 = (v3178 ^ v3171)
   t25 = (v3189 ^ v3187)
   t26 = (v3202 * v3187)
   t27 = (v3213 >> 0x3c)
   t28 = (v3222 >> 0x20)
   t29 = (v3224 >> (zext<64>(extract<7:0>(v3215)) & 0x3f))
   t30 = (v3231 ^ v3209)
   t31 = (v3238 * v3187)
   t32 = (v3245 ^ v3103)
   t33 = (v3256 ^ v3249)
   t34 = (v3118 ^ v3103)
   t35 = (v3283 + v3265)
   t36 = (v3258 | v3180)
   t37 = concat(0x0, ((v3305 == 1) ? 0x1 : 0x0))
   t38 = (v3311 ^ v3309)
   t39 = (v3313 * v3309)
   t40 = (v3324 >> 0x3c)
   t41 = (v3333 >> 0x20)
   t42 = (v3335 >> (zext<64>(extract<7:0>(v3326)) & 0x3f))
   t43 = (v3342 ^ v3320)
   t44 = (v3349 * v3309)
   t45 = (v3356 ^ v3103)
   t46 = concat(0x0, ((v3375 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3381)
   t48 = (v3285 * v3389)
   t49 = (v3613 - v3589)
   t50 = (v3623 + v3589)
   t51 = (v3814 - v3806)
   t52 = (v3837 + v3816)
   t53 = (v3886 ^ v3884)
   t54 = (v3890 * v3884)
   t55 = (v3901 >> 0x3c)
   t56 = (v3910 >> 0x20)
   t57 = (v3912 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t58 = (v3928 ^ v3926)
   t59 = (v3930 * v3926)
   t60 = (v3941 >> 0x3c)
   t61 = (v3950 >> 0x20)
   t62 = (v3952 >> (zext<64>(extract<7:0>(v3943)) & 0x3f))
   t63 = (v3919 ^ v3897)
   t64 = (v3966 * v3884)
   t65 = (v3959 ^ v3937)
   t66 = (v3977 * v3926)
   t67 = (v3984 ^ v3973)
   t68 = (v3995 ^ v3988)
   t69 = (v4006 ^ v4004)
   t70 = (v4008 * v4004)
   t71 = (v4019 >> 0x3c)
   t72 = (v4028 >> 0x20)
   t73 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t74 = (v4037 ^ v4015)
   t75 = (v4044 * v4004)
   t76 = (v4051 ^ v3973)
   t77 = (v4062 ^ v4055)
   t78 = (v4093 - v3880)
   t79 = (v4064 | v3997)
   t80 = concat(extract<63:8>(v3988), ((v4123 == 1) ? 0x1 : 0x0))
   t81 = (v4129 ^ v4127)
   t82 = (v4142 * v4127)
   t83 = (v4153 >> 0x3c)
   t84 = (v4162 >> 0x20)
   t85 = (v4164 >> (zext<64>(extract<7:0>(v4155)) & 0x3f))
   t86 = (v4171 ^ v4149)
   t87 = (v4178 * v4127)
   t88 = (v4185 ^ v3973)
   t89 = concat(0x0, ((v4211 == 1) ? 0x1 : 0x0))
   t90 = (v4241 ^ v4239)
   t91 = (v4243 * v4239)
   t92 = (v4254 >> 0x3c)
   t93 = (v4263 >> 0x20)
   t94 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
   t95 = (v4272 ^ v4250)
   t96 = (v4279 * v4239)
   t97 = (v4286 ^ v3973)
   t98 = (v4297 - v3880)
   t99 = (v4328 + v4307)
  t100 = concat(extract<63:8>(v3880), 0x0)
  t101 = (v4614 - v4606)
  t102 = (v4830 - v3880)
  t103 = (v4869 + v4861)
  t104 = (v4606 + v4409)
  t105 = (v4887 + v4899)
  t106 = (v4930 >> 0x27)
  t107 = zext<?>(v4941)
  t108 = zext<?>(v4944)
  t109 = (0xffffffffffffffff + v4928)
  t110 = (v4952 & v4954)
  t111 = concat(0x0, ((v4976 == 0) ? 0x1 : 0x0))
  t112 = zext<?>(v4980)
  t113 = (v4954 & v4928)
  t114 = zext<?>(v5004)
  t115 = zext<?>(v5013)
  t116 = (v5014 << 0x27)
  t117 = (v5022 | v4989)
  t118 = (v5084 + v5076)
  t119 = (v5111 | v3382)
  t120 = (v5146 - v5148)
  t121 = (v5150 * v5139)
  t122 = (v5158 + v5148)
  t123 = -(v5148)
  t124 = (v5174 * v5139)
  t125 = (v5182 + v5148)
  t126 = (v5194 - v5029)
  t127 = (v5196 * v5139)
  t128 = (v5204 + v5029)
  t129 = (v5264 - v5257)
  t130 = (v5274 + v5266)
  t131 = (v5276 * v5139)
  t132 = (v5290 + v5284)
  t133 = (v5337 + v5339)
  t134 = (v5330 - v5341)
  t135 = (v5357 + v5349)
  t136 = (v5376 - v5341)
  t137 = (v5387 - v5383)
  t138 = (v5405 + v5397)
  t139 = (v5383 + v5395)
  t140 = (v5423 + v5415)
  t141 = (v5513 * v5521)
  t142 = (v5527 * v5521)
  t143 = (v5533 + v5529)
  t144 = (v5529 - v5543)
  t145 = (v5555 + v5547)
  t146 = (v5586 + v5578)
  t147 = (v5523 + v5456)
  t148 = (v5600 + v5543)
  t149 = (v5632 + v5624)
  t150 = (v5634 + v4909)
  t151 = (v5650 + v5664)
  t152 = zext<?>(v5690)
  t153 = zext<?>(v5751)
  t154 = zext<?>(v5872)
  t155 = zext<?>(v5903)
  t156 = zext<?>(v5994)
  t157 = zext<?>(v6085)
  t158 = zext<?>(v6116)
  t159 = zext<?>(v6147)
  t160 = zext<?>(v6208)
  t161 = zext<?>(v6239)
  t162 = zext<?>(v6360)
  t163 = zext<?>(v6451)
  t164 = (v5670 + v5664)
  t165 = (v6474 & 0xfffffffffffffff0)
  t166 = (v6485 - 0x8)
  t167 = (v6504 + v6502)
  t168 = (v6525 + v6502)
  t169 = (v6506 + 0x17fffb669)
  t170 = (v6554 + v6546)
  t171 = (v6492 - 0x8)
  t172 = (v6566 - 0xa8)
  t173 = (v6607 ^ v6605)
  t174 = concat(0x0, (((~(v6627) & ~(v6631)) == 1) ? 0x1 : 0x0))
  t175 = (0xffffffffffffff58 + v6578)
  t176 = (v6635 - v6603)
  t177 = (v6645 - v6609)
  t178 = (v6655 + v6647)
  t179 = (v6657 * v6633)
  t180 = (v6609 + v6603)
  t181 = (v6669 + v6665)
  t182 = (v6685 ^ v6605)
  t183 = (v6694 + v6687)
  t184 = (v6715 ^ v6605)
  t185 = (v6637 - v6717)
  t186 = (v6732 + v6724)
  t187 = (v6734 * v6633)
  t188 = (v6717 + v6603)
  t189 = (v6746 + v6742)
  t190 = zext<?>(v6773)
  t191 = concat(extract<63:8>(v6774), (extract<7:0>(v6605) ^ 0xe1))
  t192 = concat(extract<63:8>(v6774), ((extract<7:0>(v6605) ^ 0xe1) + 0xd9))
  t193 = (v6590 >> (zext<64>(((extract<7:0>(v6605) ^ 0xe1) + 0xd9)) & 0x3f))
  t194 = (v6813 ^ v6811)
  t195 = (v6815 * v6811)
  t196 = (v6826 >> 0x3c)
  t197 = (v6835 >> 0x20)
  t198 = (v6837 >> (zext<64>(extract<7:0>(v6828)) & 0x3f))
  t199 = (v6844 ^ v6822)
  t200 = (v6860 ^ v6858)
  t201 = (v6864 * v6858)
  t202 = (v6875 >> 0x3c)
  t203 = (v6884 >> 0x20)
  t204 = (v6886 >> (zext<64>(extract<7:0>(v6877)) & 0x3f))
  t205 = (v6851 * v6811)
  t206 = (v6893 ^ v6871)
  t207 = (v6904 * v6858)
  t208 = (v6919 ^ v6917)
  t209 = (v6921 * v6917)
  t210 = (v6932 >> 0x3c)
  t211 = (v6941 >> 0x20)
  t212 = (v6943 >> (zext<64>(extract<7:0>(v6934)) & 0x3f))
  t213 = (v6950 ^ v6928)
  t214 = (v6957 * v6917)
  t215 = (v6964 ^ v6900)
  t216 = (v6975 ^ v6968)
  t217 = (v6986 ^ v6984)
  t218 = (v6999 * v6984)
  t219 = (v7010 >> 0x3c)
  t220 = (v7019 >> 0x20)
  t221 = (v7021 >> (zext<64>(extract<7:0>(v7012)) & 0x3f))
  t222 = (v7028 ^ v7006)
  t223 = (v7035 * v6984)
  t224 = (v7042 ^ v6900)
  t225 = (v7053 ^ v7046)
  t226 = (v6915 ^ v6900)
  t227 = (v7080 + v7062)
  t228 = (v7055 | v6977)
  t229 = concat(0x0, ((v7102 == 1) ? 0x1 : 0x0))
  t230 = (v7108 ^ v7106)
  t231 = (v7110 * v7106)
  t232 = (v7121 >> 0x3c)
  t233 = (v7130 >> 0x20)
  t234 = (v7132 >> (zext<64>(extract<7:0>(v7123)) & 0x3f))
  t235 = (v7139 ^ v7117)
  t236 = (v7146 * v7106)
  t237 = (v7153 ^ v6900)
  t238 = concat(0x0, ((v7172 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7178)
  t240 = (v7203 ^ v7201)
  t241 = (v7205 * v7201)
  t242 = (v7216 >> 0x3c)
  t243 = (v7225 >> 0x20)
  t244 = (v7227 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
  t245 = (v7243 ^ v7241)
  t246 = (v7245 * v7241)
  t247 = (v7256 >> 0x3c)
  t248 = (v7265 >> 0x20)
  t249 = (v7267 >> (zext<64>(extract<7:0>(v7258)) & 0x3f))
  t250 = (v7234 ^ v7212)
  t251 = (v7281 * v7201)
  t252 = (v7274 ^ v7252)
  t253 = (v7292 * v7241)
  t254 = (v7288 ^ v7299)
  t255 = (v7310 ^ v7303)
  t256 = (v7321 ^ v7319)
  t257 = (v7323 * v7319)
  t258 = (v7334 >> 0x3c)
  t259 = (v7343 >> 0x20)
  t260 = (v7345 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t261 = (v7352 ^ v7330)
  t262 = (v7359 * v7319)
  t263 = (v7366 ^ v7299)
  t264 = (v7377 ^ v7370)
  t265 = (v7082 * v7186)
  t266 = zext<?>(v7390)
  t267 = zext<?>(v7393)
  t268 = (v7412 - v7386)
  t269 = (v7414 * v7394)
  t270 = (v7379 | v7312)
  t271 = concat(extract<63:8>(v7252), ((v7431 == 1) ? 0x1 : 0x0))
  t272 = (v7437 ^ v7435)
  t273 = (v7439 * v7435)
  t274 = (v7450 >> 0x3c)
  t275 = (v7459 >> 0x20)
  t276 = (v7461 >> (zext<64>(extract<7:0>(v7452)) & 0x3f))
  t277 = (v7468 ^ v7446)
  t278 = (v7475 * v7435)
  t279 = concat(0x0, ((((~(v6627) & ~(v6631)) == 1) ? 0x1 : 0x0) & ((v7431 == 1) ? 0x1 : 0x0)))
  t280 = (v7482 ^ v7299)
  t281 = concat(0x0, ((v7508 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v7515)
  t283 = zext<?>(v7518)
  t284 = (v7541 ^ v7539)
  t285 = (v7543 * v7539)
  t286 = (v7554 >> 0x3c)
  t287 = (v7563 >> 0x20)
  t288 = (v7565 >> (zext<64>(extract<7:0>(v7556)) & 0x3f))
  t289 = (v7572 ^ v7550)
  t290 = (v7579 * v7539)
  t291 = (v7586 ^ v7299)
  t292 = (v7422 + v7386)
  t293 = (v7616 - v7608)
  t294 = (v7639 + v7618)
  t295 = (v7641 * v7526)
  t296 = concat(0x0, (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0))
  t297 = (v7653 + v7608)
  t298 = (v7688 ^ v7686)
  t299 = (v7692 * v7686)
  t300 = (v7703 >> 0x3c)
  t301 = (v7712 >> 0x20)
  t302 = (v7714 >> (zext<64>(extract<7:0>(v7705)) & 0x3f))
  t303 = (v7730 ^ v7728)
  t304 = (v7732 * v7728)
  t305 = (v7743 >> 0x3c)
  t306 = (v7752 >> 0x20)
  t307 = (v7754 >> (zext<64>(extract<7:0>(v7745)) & 0x3f))
  t308 = (v7721 ^ v7699)
  t309 = (v7768 * v7686)
  t310 = (v7761 ^ v7739)
  t311 = (v7779 * v7728)
  t312 = (v7786 ^ v7775)
  t313 = (v7797 ^ v7790)
  t314 = (v7808 ^ v7806)
  t315 = (v7810 * v7806)
  t316 = (v7821 >> 0x3c)
  t317 = (v7830 >> 0x20)
  t318 = (v7832 >> (zext<64>(extract<7:0>(v7823)) & 0x3f))
  t319 = (v7839 ^ v7817)
  t320 = (v7846 * v7806)
  t321 = (v7853 ^ v7775)
  t322 = (v7864 ^ v7857)
  t323 = zext<?>(v7873)
  t324 = zext<?>(v7876)
  t325 = zext<?>(v7885)
  t326 = (v7899 - v7682)
  t327 = (v7901 * v7886)
  t328 = (v7866 | v7799)
  t329 = concat(extract<63:8>(v7790), ((v7929 == 1) ? 0x1 : 0x0))
  t330 = (v7935 ^ v7933)
  t331 = (v7948 * v7933)
  t332 = (v7959 >> 0x3c)
  t333 = (v7968 >> 0x20)
  t334 = (v7970 >> (zext<64>(extract<7:0>(v7961)) & 0x3f))
  t335 = (v7977 ^ v7955)
  t336 = (v7984 * v7933)
  t337 = concat(0x0, ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0)))
  t338 = (v7991 ^ v7775)
  t339 = concat(0x0, ((v8017 == 1) ? 0x1 : 0x0))
  t340 = zext<?>(v8024)
  t341 = zext<?>(v8027)
  t342 = (v8050 ^ v8048)
  t343 = (v8052 * v8048)
  t344 = (v8063 >> 0x3c)
  t345 = (v8072 >> 0x20)
  t346 = (v8074 >> (zext<64>(extract<7:0>(v8065)) & 0x3f))
  t347 = (v8081 ^ v8059)
  t348 = (v8088 * v8048)
  t349 = (v8095 ^ v7775)
  t350 = (v8106 - v7682)
  t351 = (v8108 - v7920)
  t352 = (v8137 + v8116)
  t353 = (v8139 * v8035)
  t354 = concat(extract<63:8>(v7682), (((~(v8168) & ~(v8172)) == 1) ? 0x1 : 0x0))
  t355 = (v8178 ^ v8176)
  t356 = (v8180 * v8176)
  t357 = (v8191 >> 0x3c)
  t358 = (v8200 >> 0x20)
  t359 = (v8202 >> (zext<64>(extract<7:0>(v8193)) & 0x3f))
  t360 = (v8209 ^ v8187)
  t361 = (v8259 * v8176)
  t362 = (v8272 ^ v8270)
  t363 = (v8274 * v8270)
  t364 = (v8285 >> 0x3c)
  t365 = (v8294 >> 0x20)
  t366 = (v8296 >> (zext<64>(extract<7:0>(v8287)) & 0x3f))
  t367 = (v8303 ^ v8281)
  t368 = (v8310 * v8270)
  t369 = (v8317 ^ v8266)
  t370 = (v8330 ^ v8328)
  t371 = (v8332 * v8328)
  t372 = (v8343 >> 0x3c)
  t373 = (v8352 >> 0x20)
  t374 = (v8354 >> (zext<64>(extract<7:0>(v8345)) & 0x3f))
  t375 = (v8368 ^ v8321)
  t376 = (v8361 ^ v8339)
  t377 = (v8377 * v8328)
  t378 = (v8384 ^ v8266)
  t379 = (v8395 ^ v8388)
  t380 = zext<?>(v8404)
  t381 = concat(extract<63:8>(v8405), (extract<7:0>(v8153) & (((~(v8168) & ~(v8172)) == 1) ? 0x1 : 0x0)))
  t382 = (v8124 + v8147)
  t383 = (v8414 + v7682)
  t384 = (v8424 - v8416)
  t385 = zext<?>(v8435)
  t386 = (v8426 * v8436)
  t387 = (v8397 | v8370)
  t388 = concat(extract<63:8>(v8453), ((v8458 == 1) ? 0x1 : 0x0))
  t389 = (v8464 ^ v8462)
  t390 = (v8479 * v8462)
  t391 = (v8490 >> 0x3c)
  t392 = (v8499 >> 0x20)
  t393 = (v8501 >> (zext<64>(extract<7:0>(v8492)) & 0x3f))
  t394 = (v8508 ^ v8486)
  t395 = (v8532 * v8462)
  t396 = concat(extract<63:8>(v8453), (((v8458 == 1) ? 0x1 : 0x0) & (((~(v8168) & ~(v8172)) == 1) ? 0x1 : 0x0)))
  t397 = (v8539 ^ v8266)
  t398 = concat(0x0, ((v8565 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v8572)
  t400 = zext<?>(v8575)
  t401 = (v8466 ^ v8596)
  t402 = (v8598 * v8596)
  t403 = (v8609 >> 0x3c)
  t404 = (v8618 >> 0x20)
  t405 = (v8620 >> (zext<64>(extract<7:0>(v8611)) & 0x3f))
  t406 = (v8627 ^ v8605)
  t407 = (v8634 * v8596)
  t408 = (v8641 ^ v8266)
  t409 = (v8645 - v7682)
  t410 = (v8652 - v7920)
  t411 = (v8660 - v8147)
  t412 = (v8668 - v8449)
  t413 = (v8684 + v8676)
  t414 = (v8416 + v8218)
  t415 = (v8694 + v8449)
  t416 = (v8686 * v8583)
  t417 = (v8702 + v8714)
  t418 = (v8716 + v8710)
  t419 = (v8745 >> 0x27)
  t420 = zext<?>(v8756)
  t421 = zext<?>(v8759)
  t422 = (0xffffffffffffffff + v8743)
  t423 = (v8767 & v8769)
  t424 = concat(0x0, ((v8791 == 0) ? 0x1 : 0x0))
  t425 = zext<?>(v8795)
  t426 = (v8769 & v8743)
  t427 = zext<?>(v8819)
  t428 = zext<?>(v8828)
  t429 = (v8829 << 0x27)
  t430 = (v8837 | v8804)
  t431 = (v8851 + v7590)
  t432 = (v8853 * v8861)
  t433 = (v8867 - v8863)
  t434 = (v8869 * v8877)
  t435 = (v8099 - v8863)
  t436 = (v8883 - v8879)
  t437 = (v8899 + v8891)
  t438 = (v8901 * v8909)
  t439 = (v8909 | v8877)
  t440 = (v8924 | v8436)
  t441 = (v8926 | v7179)
  t442 = (v8933 | v8861)
  t443 = (v8940 | v8915)
  t444 = (v8947 | v8576)
  t445 = (v8961 - v8963)
  t446 = (v8965 * v8954)
  t447 = (v8973 + v8963)
  t448 = (v8987 - v8963)
  t449 = (v8989 * v8954)
  t450 = (v8997 + v8963)
  t451 = (v9009 - v8844)
  t452 = (v9011 * v8954)
  t453 = (v9019 + v8844)
  t454 = (v9068 ^ v9070)
  t455 = (v9079 - v9072)
  t456 = (v9089 + v9081)
  t457 = (v9091 * v8954)
  t458 = (v9103 + v9072)
  t459 = (v9105 + v9099)
  t460 = (v9143 ^ v9070)
  t461 = (v9152 + v9154)
  t462 = (v9145 - v9156)
  t463 = (v9172 + v9164)
  t464 = (v8922 | v8861)
  t465 = (v9189 ^ v9070)
  t466 = (v9174 * v9182)
  t467 = (v9191 - v9156)
  t468 = (v9202 - v9198)
  t469 = (v9220 + v9212)
  t470 = (v9198 + v9210)
  t471 = (v9238 + v9230)
  t472 = (v9222 * v8915)
  t473 = (v9240 + v9248)
  t474 = (v9154 + v9271)
  t475 = (v9273 + v8863)
  t476 = (v9281 + v8879)
  t477 = (v9299 + v9297)
  t478 = (v9301 + v8911)
  t479 = (v9328 * v9336)
  t480 = (v9342 * v9336)
  t481 = (v9348 + v9344)
  t482 = (v9350 * v9182)
  t483 = (v9344 - v9358)
  t484 = (v9370 + v9362)
  t485 = (v9372 * v8915)
  t486 = (v9384 | v8436)
  t487 = (v9362 - v9380)
  t488 = (v9401 + v9393)
  t489 = (v9403 * v9386)
  t490 = (v9338 + v9271)
  t491 = (v9415 + v9358)
  t492 = (v9423 + v9380)
  t493 = (v9431 + v9411)
  t494 = (v9447 + v9439)
  t495 = (v9449 + v8724)
  t496 = (v6580 + 0xa8)
  t497 = (v9467 + 0x8)
  t498 = (v9479 - 0x8)
  t499 = (v9481 + 0x8)
  t500 = (0x1c0 + v9556)
  t501 = (v9557 + 0x8)
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2050)
  t510 = extract<55:48>(v2050)
  t511 = extract<47:40>(v2050)
  t512 = extract<39:32>(v2050)
  t513 = extract<31:24>(v2050)
  t514 = extract<23:16>(v2050)
  t515 = extract<15:8>(v2050)
  t516 = extract<63:56>(v2056)
  t517 = extract<55:48>(v2056)
  t518 = extract<47:40>(v2056)
  t519 = extract<39:32>(v2056)
  t520 = extract<31:24>(v2056)
  t521 = extract<23:16>(v2056)
  t522 = extract<15:8>(v2056)
  t523 = extract<63:56>(v2048)
  t524 = extract<55:48>(v2048)
  t525 = extract<47:40>(v2048)
  t526 = extract<39:32>(v2048)
  t527 = extract<31:24>(v2048)
  t528 = extract<23:16>(v2048)
  t529 = extract<15:8>(v2048)
  t530 = extract<63:56>(v2049)
  t531 = extract<55:48>(v2049)
  t532 = extract<47:40>(v2049)
  t533 = extract<39:32>(v2049)
  t534 = extract<31:24>(v2049)
  t535 = extract<23:16>(v2049)
  t536 = extract<15:8>(v2049)
  t537 = extract<63:56>(v2055)
  t538 = extract<55:48>(v2055)
  t539 = extract<47:40>(v2055)
  t540 = extract<39:32>(v2055)
  t541 = extract<31:24>(v2055)
  t542 = extract<23:16>(v2055)
  t543 = extract<15:8>(v2055)
  t544 = extract<63:56>(v2054)
  t545 = extract<55:48>(v2054)
  t546 = extract<47:40>(v2054)
  t547 = extract<39:32>(v2054)
  t548 = extract<31:24>(v2054)
  t549 = extract<23:16>(v2054)
  t550 = extract<15:8>(v2054)
  t551 = extract<63:56>(v2051)
  t552 = extract<55:48>(v2051)
  t553 = extract<47:40>(v2051)
  t554 = extract<39:32>(v2051)
  t555 = extract<31:24>(v2051)
  t556 = extract<23:16>(v2051)
  t557 = extract<15:8>(v2051)
  t558 = extract<63:56>(v2247)
  t559 = extract<55:48>(v2247)
  t560 = extract<47:40>(v2247)
  t561 = extract<39:32>(v2247)
  t562 = extract<31:24>(v2247)
  t563 = extract<23:16>(v2247)
  t564 = extract<15:8>(v2247)
  t565 = extract<63:56>(v2058)
  t566 = extract<55:48>(v2058)
  t567 = extract<47:40>(v2058)
  t568 = extract<39:32>(v2058)
  t569 = extract<31:24>(v2058)
  t570 = extract<23:16>(v2058)
  t571 = extract<15:8>(v2058)
  t572 = extract<63:56>(v2053)
  t573 = extract<55:48>(v2053)
  t574 = extract<47:40>(v2053)
  t575 = extract<39:32>(v2053)
  t576 = extract<31:24>(v2053)
  t577 = extract<23:16>(v2053)
  t578 = extract<15:8>(v2053)
  t579 = extract<63:56>(v2057)
  t580 = extract<55:48>(v2057)
  t581 = extract<47:40>(v2057)
  t582 = extract<39:32>(v2057)
  t583 = extract<31:24>(v2057)
  t584 = extract<23:16>(v2057)
  t585 = extract<15:8>(v2057)
  t586 = extract<63:56>(v2794)
  t587 = extract<55:48>(v2794)
  t588 = extract<47:40>(v2794)
  t589 = extract<39:32>(v2794)
  t590 = extract<31:24>(v2794)
  t591 = extract<23:16>(v2794)
  t592 = extract<15:8>(v2794)
  t593 = extract<63:56>(v2996)
  t594 = extract<55:48>(v2996)
  t595 = extract<47:40>(v2996)
  t596 = extract<39:32>(v2996)
  t597 = extract<31:24>(v2996)
  t598 = extract<23:16>(v2996)
  t599 = extract<15:8>(v2996)
  t600 = extract<63:56>(v3065)
  t601 = extract<55:48>(v3065)
  t602 = extract<47:40>(v3065)
  t603 = extract<39:32>(v3065)
  t604 = extract<31:24>(v3065)
  t605 = extract<23:16>(v3065)
  t606 = extract<15:8>(v3065)
  t607 = extract<63:56>(v3265)
  t608 = extract<55:48>(v3265)
  t609 = extract<47:40>(v3265)
  t610 = extract<39:32>(v3265)
  t611 = extract<31:24>(v3265)
  t612 = extract<23:16>(v3265)
  t613 = extract<15:8>(v3265)
  t614 = (v3360 - v3367)
  t615 = (extract<31:0>(v3379) & extract<31:0>(v3307))
  t616 = extract<63:56>(v3382)
  t617 = extract<55:48>(v3382)
  t618 = extract<47:40>(v3382)
  t619 = extract<39:32>(v3382)
  t620 = extract<31:24>(v3381)
  t621 = extract<23:16>(v3381)
  t622 = extract<15:8>(v3381)
  t623 = extract<63:56>(v3880)
  t624 = extract<55:48>(v3880)
  t625 = extract<47:40>(v3880)
  t626 = extract<39:32>(v3880)
  t627 = extract<31:24>(v3880)
  t628 = extract<23:16>(v3880)
  t629 = extract<15:8>(v3880)
  t630 = extract<63:56>(v3888)
  t631 = extract<55:48>(v3888)
  t632 = extract<47:40>(v3888)
  t633 = extract<39:32>(v3888)
  t634 = extract<31:24>(v3888)
  t635 = extract<23:16>(v3888)
  t636 = extract<15:8>(v3888)
  t637 = (v4196 - v4203)
  t638 = extract<63:56>(v4707)
  t639 = extract<55:48>(v4707)
  t640 = extract<47:40>(v4707)
  t641 = extract<39:32>(v4707)
  t642 = extract<31:24>(v4707)
  t643 = extract<23:16>(v4707)
  t644 = extract<15:8>(v4707)
  t645 = extract<63:56>(v4909)
  t646 = extract<55:48>(v4909)
  t647 = extract<47:40>(v4909)
  t648 = extract<39:32>(v4909)
  t649 = extract<31:24>(v4909)
  t650 = extract<23:16>(v4909)
  t651 = extract<15:8>(v4909)
  t652 = extract<31:0>(v4932)
  t653 = (v4941 | 0xffff)
  t654 = (v4956 - v4954)
  t655 = (extract<31:0>(v4978) + extract<31:0>(v4932))
  t656 = (v4956 - v4989)
  t657 = (v4980 - (v4944 + zext<?>(v4998)))
  t658 = (v5004 + 0xffff)
  t659 = extract<63:56>(v5218)
  t660 = extract<55:48>(v5218)
  t661 = extract<47:40>(v5218)
  t662 = extract<39:32>(v5218)
  t663 = extract<31:24>(v5218)
  t664 = extract<23:16>(v5218)
  t665 = extract<15:8>(v5218)
  t666 = extract<63:56>(v5208)
  t667 = extract<55:48>(v5208)
  t668 = extract<47:40>(v5208)
  t669 = extract<39:32>(v5208)
  t670 = extract<31:24>(v5208)
  t671 = extract<23:16>(v5208)
  t672 = extract<15:8>(v5208)
  t673 = extract<63:56>(v5170)
  t674 = extract<55:48>(v5170)
  t675 = extract<47:40>(v5170)
  t676 = extract<39:32>(v5170)
  t677 = extract<31:24>(v5170)
  t678 = extract<23:16>(v5170)
  t679 = extract<15:8>(v5170)
  t680 = extract<63:56>(v5298)
  t681 = extract<55:48>(v5298)
  t682 = extract<47:40>(v5298)
  t683 = extract<39:32>(v5298)
  t684 = extract<31:24>(v5298)
  t685 = extract<23:16>(v5298)
  t686 = extract<15:8>(v5298)
  t687 = extract<63:56>(v5186)
  t688 = extract<55:48>(v5186)
  t689 = extract<47:40>(v5186)
  t690 = extract<39:32>(v5186)
  t691 = extract<31:24>(v5186)
  t692 = extract<23:16>(v5186)
  t693 = extract<15:8>(v5186)
  t694 = extract<63:56>(v5437)
  t695 = extract<55:48>(v5437)
  t696 = extract<47:40>(v5437)
  t697 = extract<39:32>(v5437)
  t698 = extract<31:24>(v5437)
  t699 = extract<23:16>(v5437)
  t700 = extract<15:8>(v5437)
  t701 = concat(v5446, v5447, v5448, v5449, v5450, v5451, v5452, v5453, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t702 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5318, v5319, v5320, v5321, v5322, v5323, v5324, v5325)
  t703 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t704 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t705 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t706 = concat(v5307, v5308, v5309, v5310, v5311, v5312, v5313, v5314, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t707 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t708 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t709 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5243, v5244, v5245, v5246, v5247, v5248, v5249, v5250)
  t710 = concat(v5232, v5233, v5234, v5235, v5236, v5237, v5238, v5239, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t711 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t712 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5221, v5222, v5223, v5224, v5225, v5226, v5227, v5228)
  t713 = extract<63:56>(v6506)
  t714 = extract<55:48>(v6506)
  t715 = extract<47:40>(v6506)
  t716 = extract<39:32>(v6506)
  t717 = extract<31:24>(v6506)
  t718 = extract<23:16>(v6506)
  t719 = extract<15:8>(v6506)
  t720 = extract<63:56>(v6527)
  t721 = extract<55:48>(v6527)
  t722 = extract<47:40>(v6527)
  t723 = extract<39:32>(v6527)
  t724 = extract<31:24>(v6527)
  t725 = extract<23:16>(v6527)
  t726 = extract<15:8>(v6527)
  t727 = extract<63:56>(v5660)
  t728 = extract<55:48>(v5660)
  t729 = extract<47:40>(v5660)
  t730 = extract<39:32>(v5660)
  t731 = extract<31:24>(v5660)
  t732 = extract<23:16>(v5660)
  t733 = extract<15:8>(v5660)
  t734 = extract<63:56>(v6590)
  t735 = extract<55:48>(v6590)
  t736 = extract<47:40>(v6590)
  t737 = extract<39:32>(v6590)
  t738 = extract<31:24>(v6590)
  t739 = extract<23:16>(v6590)
  t740 = extract<15:8>(v6590)
  t741 = (v6605 - v6616)
  t742 = extract<63:56>(v6696)
  t743 = extract<55:48>(v6696)
  t744 = extract<47:40>(v6696)
  t745 = extract<39:32>(v6696)
  t746 = extract<31:24>(v6696)
  t747 = extract<23:16>(v6696)
  t748 = extract<15:8>(v6696)
  t749 = extract<63:56>(v6754)
  t750 = extract<55:48>(v6754)
  t751 = extract<47:40>(v6754)
  t752 = extract<39:32>(v6754)
  t753 = extract<31:24>(v6754)
  t754 = extract<23:16>(v6754)
  t755 = extract<15:8>(v6754)
  t756 = extract<31:0>(v6605)
  t757 = extract<63:56>(v6793)
  t758 = extract<55:48>(v6793)
  t759 = extract<47:40>(v6793)
  t760 = extract<39:32>(v6793)
  t761 = extract<31:24>(v6793)
  t762 = extract<23:16>(v6793)
  t763 = extract<15:8>(v6793)
  t764 = extract<63:56>(v6862)
  t765 = extract<55:48>(v6862)
  t766 = extract<47:40>(v6862)
  t767 = extract<39:32>(v6862)
  t768 = extract<31:24>(v6862)
  t769 = extract<23:16>(v6862)
  t770 = extract<15:8>(v6862)
  t771 = extract<63:56>(v7062)
  t772 = extract<55:48>(v7062)
  t773 = extract<47:40>(v7062)
  t774 = extract<39:32>(v7062)
  t775 = extract<31:24>(v7062)
  t776 = extract<23:16>(v7062)
  t777 = extract<15:8>(v7062)
  t778 = (v7157 - v7164)
  t779 = (extract<31:0>(v7176) & extract<31:0>(v7104))
  t780 = extract<63:56>(v7179)
  t781 = extract<55:48>(v7179)
  t782 = extract<47:40>(v7179)
  t783 = extract<39:32>(v7179)
  t784 = extract<31:24>(v7178)
  t785 = extract<23:16>(v7178)
  t786 = extract<15:8>(v7178)
  t787 = extract<31:0>(v6776)
  t788 = (v7390 & extract<31:0>(v6633))
  t789 = extract<63:56>(v7394)
  t790 = extract<55:48>(v7394)
  t791 = extract<47:40>(v7394)
  t792 = extract<39:32>(v7394)
  t793 = extract<31:24>(v7393)
  t794 = extract<23:16>(v7393)
  t795 = extract<15:8>(v7393)
  t796 = (v7493 - v7500)
  t797 = ((((~(v6627) & ~(v6631)) == 1) ? 0x1 : 0x0) & ((v7431 == 1) ? 0x1 : 0x0))
  t798 = zext<?>(v7514)
  t799 = (extract<31:0>(v7512) & v7515)
  t800 = extract<63:56>(v7519)
  t801 = extract<55:48>(v7519)
  t802 = extract<47:40>(v7519)
  t803 = extract<39:32>(v7519)
  t804 = extract<31:24>(v7518)
  t805 = extract<23:16>(v7518)
  t806 = extract<15:8>(v7518)
  t807 = extract<63:56>(v7590)
  t808 = extract<55:48>(v7590)
  t809 = extract<47:40>(v7590)
  t810 = extract<39:32>(v7590)
  t811 = extract<31:24>(v7590)
  t812 = extract<23:16>(v7590)
  t813 = extract<15:8>(v7590)
  t814 = extract<63:56>(v6483)
  t815 = extract<55:48>(v6483)
  t816 = extract<47:40>(v6483)
  t817 = extract<39:32>(v6483)
  t818 = extract<31:24>(v6483)
  t819 = extract<23:16>(v6483)
  t820 = extract<15:8>(v6483)
  t821 = (v6776 - v7655)
  t822 = (v7873 & extract<31:0>(v7672))
  t823 = extract<7:0>(v7876)
  t824 = zext<?>(v7884)
  t825 = extract<63:56>(v7886)
  t826 = extract<55:48>(v7886)
  t827 = extract<47:40>(v7886)
  t828 = extract<39:32>(v7886)
  t829 = extract<31:24>(v7885)
  t830 = extract<23:16>(v7885)
  t831 = extract<15:8>(v7885)
  t832 = extract<63:56>(v7682)
  t833 = extract<55:48>(v7682)
  t834 = extract<47:40>(v7682)
  t835 = extract<39:32>(v7682)
  t836 = extract<31:24>(v7682)
  t837 = extract<23:16>(v7682)
  t838 = extract<15:8>(v7682)
  t839 = extract<63:56>(v7690)
  t840 = extract<55:48>(v7690)
  t841 = extract<47:40>(v7690)
  t842 = extract<39:32>(v7690)
  t843 = extract<31:24>(v7690)
  t844 = extract<23:16>(v7690)
  t845 = extract<15:8>(v7690)
  t846 = (v8002 - v8009)
  t847 = ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7929 == 1) ? 0x1 : 0x0))
  t848 = zext<?>(v8023)
  t849 = (extract<31:0>(v8021) & v8024)
  t850 = extract<63:56>(v8028)
  t851 = extract<55:48>(v8028)
  t852 = extract<47:40>(v8028)
  t853 = extract<39:32>(v8028)
  t854 = extract<31:24>(v8027)
  t855 = extract<23:16>(v8027)
  t856 = extract<15:8>(v8027)
  t857 = extract<63:56>(v7920)
  t858 = extract<55:48>(v7920)
  t859 = extract<47:40>(v7920)
  t860 = extract<39:32>(v7920)
  t861 = extract<31:24>(v7920)
  t862 = extract<23:16>(v7920)
  t863 = extract<15:8>(v7920)
  t864 = extract<63:56>(v6776)
  t865 = extract<55:48>(v6776)
  t866 = extract<47:40>(v6776)
  t867 = extract<39:32>(v6776)
  t868 = extract<31:24>(v6776)
  t869 = extract<23:16>(v6776)
  t870 = extract<15:8>(v6776)
  t871 = (v6776 - v8151)
  t872 = extract<63:56>(v8218)
  t873 = extract<55:48>(v8218)
  t874 = extract<47:40>(v8218)
  t875 = extract<39:32>(v8218)
  t876 = extract<31:24>(v8218)
  t877 = extract<23:16>(v8218)
  t878 = extract<15:8>(v8218)
  t879 = extract<63:56>(v8246)
  t880 = extract<55:48>(v8246)
  t881 = extract<47:40>(v8246)
  t882 = extract<39:32>(v8246)
  t883 = extract<31:24>(v8246)
  t884 = extract<23:16>(v8246)
  t885 = extract<15:8>(v8246)
  t886 = extract<31:0>(v8153)
  t887 = (extract<7:0>(v8153) & (((~(v8168) & ~(v8172)) == 1) ? 0x1 : 0x0))
  t888 = zext<?>(v8434)
  t889 = extract<63:56>(v8436)
  t890 = extract<55:48>(v8436)
  t891 = extract<47:40>(v8436)
  t892 = extract<39:32>(v8436)
  t893 = extract<31:24>(v8435)
  t894 = extract<23:16>(v8435)
  t895 = extract<15:8>(v8435)
  t896 = extract<63:56>(v7199)
  t897 = extract<55:48>(v7199)
  t898 = extract<47:40>(v7199)
  t899 = extract<39:32>(v7199)
  t900 = extract<31:24>(v7199)
  t901 = extract<23:16>(v7199)
  t902 = extract<15:8>(v7199)
  t903 = extract<63:56>(v8519)
  t904 = extract<55:48>(v8519)
  t905 = extract<47:40>(v8519)
  t906 = extract<39:32>(v8519)
  t907 = extract<31:24>(v8519)
  t908 = extract<23:16>(v8519)
  t909 = extract<15:8>(v8519)
  t910 = (v8550 - v8557)
  t911 = (((v8458 == 1) ? 0x1 : 0x0) & (((~(v8168) & ~(v8172)) == 1) ? 0x1 : 0x0))
  t912 = zext<?>(v8571)
  t913 = (extract<31:0>(v8569) & v8572)
  t914 = extract<63:56>(v8576)
  t915 = extract<55:48>(v8576)
  t916 = extract<47:40>(v8576)
  t917 = extract<39:32>(v8576)
  t918 = extract<31:24>(v8575)
  t919 = extract<23:16>(v8575)
  t920 = extract<15:8>(v8575)
  t921 = extract<63:56>(v8724)
  t922 = extract<55:48>(v8724)
  t923 = extract<47:40>(v8724)
  t924 = extract<39:32>(v8724)
  t925 = extract<31:24>(v8724)
  t926 = extract<23:16>(v8724)
  t927 = extract<15:8>(v8724)
  t928 = extract<31:0>(v8747)
  t929 = (v8756 | 0xffff)
  t930 = (v8771 - v8769)
  t931 = (extract<31:0>(v8793) + extract<31:0>(v8747))
  t932 = (v8771 - v8804)
  t933 = (v8795 - (v8759 + zext<?>(v8813)))
  t934 = (v8819 + 0xffff)
  t935 = extract<63:56>(v9033)
  t936 = extract<55:48>(v9033)
  t937 = extract<47:40>(v9033)
  t938 = extract<39:32>(v9033)
  t939 = extract<31:24>(v9033)
  t940 = extract<23:16>(v9033)
  t941 = extract<15:8>(v9033)
  t942 = extract<63:56>(v9023)
  t943 = extract<55:48>(v9023)
  t944 = extract<47:40>(v9023)
  t945 = extract<39:32>(v9023)
  t946 = extract<31:24>(v9023)
  t947 = extract<23:16>(v9023)
  t948 = extract<15:8>(v9023)
  t949 = extract<63:56>(v8985)
  t950 = extract<55:48>(v8985)
  t951 = extract<47:40>(v8985)
  t952 = extract<39:32>(v8985)
  t953 = extract<31:24>(v8985)
  t954 = extract<23:16>(v8985)
  t955 = extract<15:8>(v8985)
  t956 = extract<63:56>(v9113)
  t957 = extract<55:48>(v9113)
  t958 = extract<47:40>(v9113)
  t959 = extract<39:32>(v9113)
  t960 = extract<31:24>(v9113)
  t961 = extract<23:16>(v9113)
  t962 = extract<15:8>(v9113)
  t963 = extract<63:56>(v9001)
  t964 = extract<55:48>(v9001)
  t965 = extract<47:40>(v9001)
  t966 = extract<39:32>(v9001)
  t967 = extract<31:24>(v9001)
  t968 = extract<23:16>(v9001)
  t969 = extract<15:8>(v9001)
  t970 = extract<63:56>(v9252)
  t971 = extract<55:48>(v9252)
  t972 = extract<47:40>(v9252)
  t973 = extract<39:32>(v9252)
  t974 = extract<31:24>(v9252)
  t975 = extract<23:16>(v9252)
  t976 = extract<15:8>(v9252)
  t977 = extract<63:56>(v9309)
  t978 = extract<55:48>(v9309)
  t979 = extract<47:40>(v9309)
  t980 = extract<39:32>(v9309)
  t981 = extract<31:24>(v9309)
  t982 = extract<23:16>(v9309)
  t983 = extract<15:8>(v9309)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816174be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181206433: mov rbp, rsp
    rbp = v2770;

    // 0x18120643d: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x181206442: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x181206451: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x181206459: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18120648a: mov rsi, rdx
    rsi = v2841;

    // 0x18120649d: imul rdi, rax
    rdi = v2861;

    // 0x1812064e2: imul rsi, rax
    rsi = v2938;

    // 0x1812064f3: mov r11, r8
    r11 = v2809;

    // 0x1812064fc: shr r10, cl
    r10 = t1;

    // 0x181206510: mov rdi, r9
    rdi = v2792;

    // 0x181206513: xor rdi, rdx
    rdi = t2;

    // 0x181206516: imul rdi, rdx
    rdi = t3;

    // 0x18120651a: mov rcx, rdi
    rcx = v3025;

    // 0x18120651d: shr rcx, 0x3c
    rcx = t4;

    // 0x181206521: mov rsi, rdi
    rsi = v3025;

    // 0x181206524: shr rsi, 0x20
    rsi = t5;

    // 0x181206528: shr rsi, cl
    rsi = t6;

    // 0x18120652b: xor rsi, rdi
    rsi = t7;

    // 0x181206538: mov r8, r9
    r8 = v2792;

    // 0x18120653b: mov rbx, r9
    rbx = v2792;

    // 0x18120653e: xor r8, rdi
    r8 = t8;

    // 0x181206541: imul r8, rdi
    r8 = t9;

    // 0x181206545: mov rcx, r8
    rcx = v3074;

    // 0x181206548: shr rcx, 0x3c
    rcx = t10;

    // 0x18120654c: mov r9, r8
    r9 = v3074;

    // 0x18120654f: shr r9, 0x20
    r9 = t11;

    // 0x181206553: shr r9, cl
    r9 = t12;

    // 0x181206556: imul rsi, rdx
    rsi = t13;

    // 0x18120655a: xor r9, r8
    r9 = t14;

    // 0x18120655d: imul r9, rdi
    r9 = t15;

    // 0x181206561: mov r10, r9
    r10 = v3114;

    // 0x18120656e: mov rdi, rbx
    rdi = v3065;

    // 0x181206571: xor rdi, rdx
    rdi = t16;

    // 0x181206574: imul rdi, rdx
    rdi = t17;

    // 0x181206578: mov rcx, rdi
    rcx = v3131;

    // 0x18120657b: shr rcx, 0x3c
    rcx = t18;

    // 0x18120657f: mov r9, rdi
    r9 = v3131;

    // 0x181206582: shr r9, 0x20
    r9 = t19;

    // 0x181206586: shr r9, cl
    r9 = t20;

    // 0x181206589: xor r9, rdi
    r9 = t21;

    // 0x18120658c: imul r9, rdx
    r9 = t22;

    // 0x181206590: xor r9, rsi
    r9 = t23;

    // 0x18120659d: xor r8, r9
    r8 = t24;

    // 0x1812065aa: mov rdi, rbx
    rdi = v3065;

    // 0x1812065b4: xor rdi, rdx
    rdi = t25;

    // 0x1812065b7: imul rdi, rdx
    rdi = t26;

    // 0x1812065bb: mov rcx, rdi
    rcx = v3209;

    // 0x1812065be: shr rcx, 0x3c
    rcx = t27;

    // 0x1812065c2: mov r9, rdi
    r9 = v3209;

    // 0x1812065c5: shr r9, 0x20
    r9 = t28;

    // 0x1812065c9: shr r9, cl
    r9 = t29;

    // 0x1812065cc: xor r9, rdi
    r9 = t30;

    // 0x1812065cf: imul r9, rdx
    r9 = t31;

    // 0x1812065d3: xor r9, rsi
    r9 = t32;

    // 0x1812065e0: xor rcx, r9
    rcx = t33;

    // 0x1812065e3: xor r10, rsi
    r10 = t34;

    // 0x1812065f7: add rdx, r10
    rdx = t35;

    // 0x1812065fc: or rcx, r8
    rcx = t36;

    // 0x1812065ff: sete dil
    rdi = t37;

    // 0x18120660d: mov r9, rbx
    r9 = v3065;

    // 0x181206610: xor r9, r8
    r9 = t38;

    // 0x181206613: imul r9, r8
    r9 = t39;

    // 0x181206617: mov rcx, r9
    rcx = v3320;

    // 0x18120661a: shr rcx, 0x3c
    rcx = t40;

    // 0x18120661e: mov r10, r9
    r10 = v3320;

    // 0x181206621: shr r10, 0x20
    r10 = t41;

    // 0x181206625: shr r10, cl
    r10 = t42;

    // 0x181206628: xor r10, r9
    r10 = t43;

    // 0x18120662b: imul r10, r8
    r10 = t44;

    // 0x18120662f: xor r10, rsi
    r10 = t45;

    // 0x181206644: sete cl
    rcx = t46;

    // 0x181206647: and ecx, edi
    rcx = t47;

    // 0x181206649: mov r13, rcx
    r13 = v3382;

    // 0x181206650: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x181206662: mov r9, r14
    r9 = v3402;

    // 0x181206665: xor r9, r8
    r9 = v3404;

    // 0x18120666c: mov rcx, r9
    rcx = v3415;

    // 0x181206673: mov rdi, r9
    rdi = v3415;

    // 0x181206687: mov rbx, r14
    rbx = v3402;

    // 0x18120668a: xor rbx, r10
    rbx = v3444;

    // 0x181206691: mov rcx, rbx
    rcx = v3455;

    // 0x181206698: mov rsi, rbx
    rsi = v3455;

    // 0x1812066ca: mov r8, r14
    r8 = v3402;

    // 0x1812066cd: xor r8, rdi
    r8 = v3522;

    // 0x1812066d4: mov rcx, r8
    rcx = v3533;

    // 0x1812066db: mov r10, r8
    r10 = v3533;

    // 0x1812066fc: imul rdx, r13
    rdx = t48;

    // 0x181206713: sub r8, rdx
    r8 = t49;

    // 0x181206716: imul r8, rdi
    r8 = v3615;

    // 0x18120672a: mov r9, r14
    r9 = v3402;

    // 0x18120672d: xor r9, rdi
    r9 = v3636;

    // 0x181206734: mov rcx, r9
    rcx = v3647;

    // 0x18120673b: mov r10, r9
    r10 = v3647;

    // 0x181206742: shr r10, cl
    r10 = v3662;

    // 0x18120676b: mov r9, rcx
    r9 = v3717;

    // 0x18120677c: mov rdi, r14
    rdi = v3402;

    // 0x18120677f: xor rdi, rax
    rdi = v3737;

    // 0x181206786: mov rcx, rdi
    rcx = v3748;

    // 0x18120678d: mov r10, rdi
    r10 = v3748;

    // 0x1812067a5: add r8, rdx
    r8 = t50;

    // 0x1812067a8: mov rax, r10
    rax = v3788;

    // 0x1812067ab: sub rax, r8
    rax = t51;

    // 0x1812067ae: mov rdx, r12
    rdx = v2673;

    // 0x1812067bf: add rcx, rax
    rcx = t52;

    // 0x1812067c6: mov rsi, rcx
    rsi = v3847;

    // 0x1812067db: add rsi, r8
    rsi = v3806;

    // 0x1812067de: mov r12, rsi
    r12 = v3872;

    // 0x1812067e1: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x1812067f2: mov r8, rcx
    r8 = v3882;

    // 0x1812067f5: mov r9, rcx
    r9 = v3882;

    // 0x1812067f8: xor r8, rsi
    r8 = t53;

    // 0x1812067fb: imul r8, rsi
    r8 = t54;

    // 0x1812067ff: mov rcx, r8
    rcx = v3897;

    // 0x181206802: shr rcx, 0x3c
    rcx = t55;

    // 0x181206806: mov rdx, r8
    rdx = v3897;

    // 0x181206809: shr rdx, 0x20
    rdx = t56;

    // 0x18120680d: shr rdx, cl
    rdx = t57;

    // 0x18120681a: mov r10, r9
    r10 = v3888;

    // 0x18120681d: xor r10, rdi
    r10 = t58;

    // 0x181206820: imul r10, rdi
    r10 = t59;

    // 0x181206824: mov rcx, r10
    rcx = v3937;

    // 0x181206827: shr rcx, 0x3c
    rcx = t60;

    // 0x18120682b: mov rbx, r10
    rbx = v3937;

    // 0x18120682e: shr rbx, 0x20
    rbx = t61;

    // 0x181206832: shr rbx, cl
    rbx = t62;

    // 0x181206835: xor rdx, r8
    rdx = t63;

    // 0x181206838: imul rdx, rsi
    rdx = t64;

    // 0x18120683c: xor rbx, r10
    rbx = t65;

    // 0x18120683f: imul rbx, rdi
    rbx = t66;

    // 0x181206843: xor rbx, rdx
    rbx = t67;

    // 0x181206850: xor rsi, rbx
    rsi = t68;

    // 0x18120685d: mov r8, r9
    r8 = v3888;

    // 0x181206860: xor r8, rdi
    r8 = t69;

    // 0x181206863: imul r8, rdi
    r8 = t70;

    // 0x181206867: mov rcx, r8
    rcx = v4015;

    // 0x18120686a: shr rcx, 0x3c
    rcx = t71;

    // 0x18120686e: mov r10, r8
    r10 = v4015;

    // 0x181206871: shr r10, 0x20
    r10 = t72;

    // 0x181206875: shr r10, cl
    r10 = t73;

    // 0x181206878: xor r10, r8
    r10 = t74;

    // 0x18120687b: imul r10, rdi
    r10 = t75;

    // 0x18120687f: xor r10, rdx
    r10 = t76;

    // 0x18120688c: xor rcx, r10
    rcx = t77;

    // 0x1812068a6: sub r8, r12
    r8 = t78;

    // 0x1812068b1: or rcx, rsi
    rcx = t79;

    // 0x1812068b4: sete bl
    rbx = t80;

    // 0x1812068c1: mov rdi, r9
    rdi = v3888;

    // 0x1812068c8: xor rdi, rsi
    rdi = t81;

    // 0x1812068cb: imul rdi, rsi
    rdi = t82;

    // 0x1812068cf: mov rcx, rdi
    rcx = v4149;

    // 0x1812068d2: shr rcx, 0x3c
    rcx = t83;

    // 0x1812068d6: mov r10, rdi
    r10 = v4149;

    // 0x1812068d9: shr r10, 0x20
    r10 = t84;

    // 0x1812068dd: shr r10, cl
    r10 = t85;

    // 0x1812068e0: xor r10, rdi
    r10 = t86;

    // 0x1812068e3: imul r10, rsi
    r10 = t87;

    // 0x1812068e9: xor r10, rdx
    r10 = t88;

    // 0x1812068fe: sete cl
    rcx = t89;

    // 0x181206906: mov rsi, rcx
    rsi = v4219;

    // 0x181206917: mov rdi, r9
    rdi = v3888;

    // 0x18120691a: xor rdi, rax
    rdi = t90;

    // 0x18120691d: imul rdi, rax
    rdi = t91;

    // 0x181206921: mov rcx, rdi
    rcx = v4250;

    // 0x181206924: shr rcx, 0x3c
    rcx = t92;

    // 0x181206928: mov r9, rdi
    r9 = v4250;

    // 0x18120692b: shr r9, 0x20
    r9 = t93;

    // 0x18120692f: shr r9, cl
    r9 = t94;

    // 0x181206932: xor r9, rdi
    r9 = t95;

    // 0x181206935: imul r9, rax
    r9 = t96;

    // 0x181206939: xor r9, rdx
    r9 = t97;

    // 0x18120693c: mov rax, r9
    rax = v4290;

    // 0x18120693f: sub rax, r12
    rax = t98;

    // 0x181206942: sub rax, r8
    rax = v4299;

    // 0x181206945: mov rdi, r8
    rdi = v4114;

    // 0x181206956: add r8, rax
    r8 = t99;

    // 0x181206967: mov r10, r11
    r10 = v2979;

    // 0x181206971: seta r12b
    r12 = t100;

    // 0x18120697f: mov r13, r14
    r13 = v3402;

    // 0x181206982: xor r13, rdx
    r13 = v4367;

    // 0x181206989: mov rcx, r13
    rcx = v4378;

    // 0x181206990: mov rsi, r13
    rsi = v4378;

    // 0x18120699a: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x18120699e: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1812069a5: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1812069b7: mov rax, qword ptr [rbp - 0x18]
    rax = v2900;

    // 0x1812069d0: mov r13, r14
    r13 = v3402;

    // 0x1812069d3: xor r13, rdx
    r13 = v4461;

    // 0x1812069da: mov rcx, r13
    rcx = v4472;

    // 0x1812069e1: mov r15, r13
    r15 = v4472;

    // 0x1812069e8: shr r15, cl
    r15 = v4487;

    // 0x1812069ff: mov r11, r14
    r11 = v3402;

    // 0x181206a02: xor r11, rdx
    r11 = v4519;

    // 0x181206a09: mov rcx, r11
    rcx = v4530;

    // 0x181206a10: mov r13, r11
    r13 = v4530;

    // 0x181206a48: add r15, qword ptr [rbp - 8]
    r15 = v3880;

    // 0x181206a56: sub r13, r15
    r13 = t101;

    // 0x181206a75: mov rax, r14
    rax = v3402;

    // 0x181206a78: mov rdi, r14
    rdi = v3402;

    // 0x181206a7f: xor rax, r11
    rax = v4650;

    // 0x181206a86: mov rcx, rax
    rcx = v4674;

    // 0x181206a8d: mov r14, rax
    r14 = v4674;

    // 0x181206aa1: mov r10, qword ptr [rbp - 0x10]
    r10 = v2958;

    // 0x181206aa5: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2996;

    // 0x181206ad7: mov r10, rcx
    r10 = v4761;

    // 0x181206ae8: xor rdi, rax
    rdi = v4781;

    // 0x181206aef: mov rcx, rdi
    rcx = v4790;

    // 0x181206af6: mov r11, rdi
    r11 = v4790;

    // 0x181206b0a: sub r11, qword ptr [rbp - 8]
    r11 = t102;

    // 0x181206b0e: sub r11, qword ptr [rbp - 0x38]
    r11 = v4837;

    // 0x181206b12: sub r11, r8
    r11 = v4845;

    // 0x181206b15: sub r11, r13
    r11 = v4853;

    // 0x181206b22: add rax, r11
    rax = t103;

    // 0x181206b25: add r15, qword ptr [rbp - 0x28]
    r15 = t104;

    // 0x181206b29: add r15, r13
    r15 = v4879;

    // 0x181206b3a: add r15, rbx
    r15 = t105;

    // 0x181206b3d: add r15, rax
    r15 = v4901;

    // 0x181206b44: mov r14, qword ptr [rbp - 0x90]
    r14 = v2794;

    // 0x181206b4b: mov rax, r14
    rax = v4928;

    // 0x181206b4e: shr rax, 0x27
    rax = t106;

    // 0x181206b57: mov edi, eax
    rdi = t107;

    // 0x181206b59: or edi, esi
    rdi = t108;

    // 0x181206b5b: lea r8, [r14 - 1]
    r8 = t109;

    // 0x181206b69: and r8, r11
    r8 = t110;

    // 0x181206b71: setne dl
    rdx = t111;

    // 0x181206b74: add edx, eax
    rdx = t112;

    // 0x181206b76: and r11, r14
    r11 = t113;

    // 0x181206b7c: sbb edx, edi
    rdx = t114;

    // 0x181206b7e: add edx, esi
    rdx = t115;

    // 0x181206b80: shl rdx, 0x27
    rdx = t116;

    // 0x181206b84: or rdx, r11
    rdx = t117;

    // 0x181206b95: mov r13, qword ptr [rbp - 0x70]
    r13 = v3717;

    // 0x181206ba4: sub rdi, rcx
    rdi = v5052;

    // 0x181206ba7: mov rax, qword ptr [rbp - 0x68]
    rax = v4080;

    // 0x181206baf: sub r9, rcx
    r9 = v4290;

    // 0x181206bb2: sub r9, rdi
    r9 = v5068;

    // 0x181206bbf: add r8, r9
    r8 = t118;

    // 0x181206bc2: mov r12, qword ptr [rbp - 0x50]
    r12 = v4219;

    // 0x181206bca: or r12, rax
    r12 = v5062;

    // 0x181206bcd: mov r10, qword ptr [rbp - 0x80]
    r10 = v3595;

    // 0x181206bd1: mov rsi, r10
    rsi = v5107;

    // 0x181206bd4: or rsi, qword ptr [rbp - 0x18]
    rsi = v5109;

    // 0x181206bd8: or rsi, qword ptr [rbp - 0x30]
    rsi = t119;

    // 0x181206bdc: or rsi, r13
    rsi = v5118;

    // 0x181206bdf: or rsi, r12
    rsi = v5125;

    // 0x181206be2: or rsi, qword ptr [rbp - 0x10]
    rsi = v5132;

    // 0x181206be6: mov r9, r14
    r9 = v4928;

    // 0x181206be9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3065;

    // 0x181206bf0: sub r9, r14
    r9 = t120;

    // 0x181206bf3: imul r9, rsi
    r9 = t121;

    // 0x181206bf7: add r9, r14
    r9 = t122;

    // 0x181206bfa: mov r11, r9
    r11 = v5162;

    // 0x181206bfd: mov r15, qword ptr [rbp - 0x40]
    r15 = v3402;

    // 0x181206c01: sub r15, r14
    r15 = t123;

    // 0x181206c04: imul r15, rsi
    r15 = t124;

    // 0x181206c08: add r15, r14
    r15 = t125;

    // 0x181206c0b: mov r9, r14
    r9 = v5148;

    // 0x181206c0e: sub r9, rdx
    r9 = t126;

    // 0x181206c11: imul r9, rsi
    r9 = t127;

    // 0x181206c15: add r9, rdx
    r9 = t128;

    // 0x181206c18: mov r14, qword ptr [rbp - 0x20]
    r14 = v2673;

    // 0x181206c1c: mov rax, qword ptr [rbp - 8]
    rax = v4909;

    // 0x181206c38: mov r11, qword ptr [rbp - 0x48]
    r11 = v2979;

    // 0x181206c3f: mov rax, qword ptr [rbp - 0x60]
    rax = v3888;

    // 0x181206c43: sub rax, rdx
    rax = t129;

    // 0x181206c50: add r9, rax
    r9 = t130;

    // 0x181206c53: imul r9, rsi
    r9 = t131;

    // 0x181206c64: add rsi, r9
    rsi = t132;

    // 0x181206c82: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3265;

    // 0x181206c89: mov rax, qword ptr [rbp - 0x28]
    rax = v4409;

    // 0x181206c8d: add r9, rax
    r9 = t133;

    // 0x181206c90: sub rdx, r9
    rdx = t134;

    // 0x181206c9d: add rsi, rdx
    rsi = t135;

    // 0x181206ca0: or r10, r13
    r10 = v5107;

    // 0x181206cb0: imul rsi, r10
    rsi = v5359;

    // 0x181206cb4: sub rdx, r9
    rdx = t136;

    // 0x181206cb7: mov r11, r9
    r11 = v5341;

    // 0x181206cba: sub rdx, rsi
    rdx = t137;

    // 0x181206cc7: add r9, rdx
    r9 = t138;

    // 0x181206cca: add rsi, r11
    rsi = t139;

    // 0x181206cd7: add rdx, rsi
    rdx = t140;

    // 0x181206cde: add rdx, r9
    rdx = v5425;

    // 0x181206ce8: mov r9, qword ptr [rbp - 0x58]
    r9 = v4422;

    // 0x181206cef: add rax, rcx
    rax = v5458;

    // 0x181206cf2: add rax, rdi
    rax = v5466;

    // 0x181206cf5: mov rcx, rax
    rcx = v5474;

    // 0x181206d05: add rax, r8
    rax = v5486;

    // 0x181206d16: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3382;

    // 0x181206d1a: imul rbx, rdx
    rbx = t141;

    // 0x181206d28: imul rax, rdx
    rax = t142;

    // 0x181206d36: add rdx, rax
    rdx = t143;

    // 0x181206d39: imul rdx, r10
    rdx = v5535;

    // 0x181206d3d: sub rax, rdx
    rax = t144;

    // 0x181206d4a: add rsi, rax
    rsi = t145;

    // 0x181206d51: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4761;

    // 0x181206d55: or rcx, qword ptr [rbp - 0x18]
    rcx = v4624;

    // 0x181206d59: sub rax, rsi
    rax = v5547;

    // 0x181206d66: add rdi, rax
    rdi = t146;

    // 0x181206d6d: add rbx, r9
    rbx = t147;

    // 0x181206d70: add rbx, rdx
    rbx = t148;

    // 0x181206d73: add rbx, rsi
    rbx = v5608;

    // 0x181206d76: add rbx, rdi
    rbx = v5616;

    // 0x181206d83: add rax, rbx
    rax = t149;

    // 0x181206d86: add rax, qword ptr [rbp - 8]
    rax = t150;

    // 0x181206d8a: mov r12, r14
    r12 = v5216;

    // 0x181206d94: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5437;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5494;

    // 0x18039059f: mov rsp, r12
    rsp = v5650;

    // 0x1803905a2: lea rdx, [r12 + rax]
    rdx = t151;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;

    // 0x1803905ba: add rsp, rax
    rsp = t164;

    // 0x1803905d6: mov r12, rsp
    r12 = v6474;

    // 0x1803905d9: and rsp, 0xfffffffffffffff0
    rsp = t165;

    // 0x1803905dd: sub rsp, 8
    rsp = t166;

    // 0x18152f596: mov rax, qword ptr [r12]
    rax = v5218;

    // 0x18152f5a4: add rcx, rax
    rcx = t167;

    // 0x18152f5b5: add rdx, rax
    rdx = t168;

    // 0x18152f5c0: add rcx, qword ptr [r12 + 0x50]
    rcx = t169;

    // 0x18152f5cf: add rax, rcx
    rax = t170;

    // 0x181206432: push rbp
    rsp = t171;

    // 0x181206433: mov rbp, rsp
    rbp = v6566;

    // 0x181206436: sub rsp, 0xa8
    rsp = t172;

    // 0x18120643d: mov r9, qword ptr [r12 + 0x78]
    r9 = v5208;

    // 0x181206442: mov r10, qword ptr [r12 + 0x80]
    r10 = v5170;

    // 0x181206459: mov r8, qword ptr [r12 + 0x198]
    r8 = v6527;

    // 0x18120646b: xor r15, r8
    r15 = t173;

    // 0x18120647d: seta al
    rax = t174;

    // 0x181206480: lea rdx, [rbp - 0xa8]
    rdx = t175;

    // 0x181206487: sub rdx, rcx
    rdx = t176;

    // 0x18120648a: mov rsi, rdx
    rsi = v6637;

    // 0x18120648d: sub rsi, r15
    rsi = t177;

    // 0x18120649a: add rdi, rsi
    rdi = t178;

    // 0x18120649d: imul rdi, rax
    rdi = t179;

    // 0x1812064a1: add r15, rcx
    r15 = t180;

    // 0x1812064a4: add r15, rdi
    r15 = t181;

    // 0x1812064b1: xor rsi, r8
    rsi = t182;

    // 0x1812064be: add rdi, rsi
    rdi = t183;

    // 0x1812064cf: xor rdi, r8
    rdi = t184;

    // 0x1812064d2: sub rdx, rdi
    rdx = t185;

    // 0x1812064df: add rsi, rdx
    rsi = t186;

    // 0x1812064e2: imul rsi, rax
    rsi = t187;

    // 0x1812064e6: add rdi, rcx
    rdi = t188;

    // 0x1812064e9: add rdi, rsi
    rdi = t189;

    // 0x1812064f0: mov ecx, r8d
    rcx = t190;

    // 0x1812064f3: mov r11, r8
    r11 = v6605;

    // 0x1812064f6: xor cl, 0xe1
    rcx = t191;

    // 0x1812064f9: add cl, 0xd9
    rcx = t192;

    // 0x1812064fc: shr r10, cl
    r10 = t193;

    // 0x181206510: mov rdi, r9
    rdi = v6588;

    // 0x181206513: xor rdi, rdx
    rdi = t194;

    // 0x181206516: imul rdi, rdx
    rdi = t195;

    // 0x18120651a: mov rcx, rdi
    rcx = v6822;

    // 0x18120651d: shr rcx, 0x3c
    rcx = t196;

    // 0x181206521: mov rsi, rdi
    rsi = v6822;

    // 0x181206524: shr rsi, 0x20
    rsi = t197;

    // 0x181206528: shr rsi, cl
    rsi = t198;

    // 0x18120652b: xor rsi, rdi
    rsi = t199;

    // 0x181206538: mov r8, r9
    r8 = v6588;

    // 0x18120653b: mov rbx, r9
    rbx = v6588;

    // 0x18120653e: xor r8, rdi
    r8 = t200;

    // 0x181206541: imul r8, rdi
    r8 = t201;

    // 0x181206545: mov rcx, r8
    rcx = v6871;

    // 0x181206548: shr rcx, 0x3c
    rcx = t202;

    // 0x18120654c: mov r9, r8
    r9 = v6871;

    // 0x18120654f: shr r9, 0x20
    r9 = t203;

    // 0x181206553: shr r9, cl
    r9 = t204;

    // 0x181206556: imul rsi, rdx
    rsi = t205;

    // 0x18120655a: xor r9, r8
    r9 = t206;

    // 0x18120655d: imul r9, rdi
    r9 = t207;

    // 0x181206561: mov r10, r9
    r10 = v6911;

    // 0x18120656e: mov rdi, rbx
    rdi = v6862;

    // 0x181206571: xor rdi, rdx
    rdi = t208;

    // 0x181206574: imul rdi, rdx
    rdi = t209;

    // 0x181206578: mov rcx, rdi
    rcx = v6928;

    // 0x18120657b: shr rcx, 0x3c
    rcx = t210;

    // 0x18120657f: mov r9, rdi
    r9 = v6928;

    // 0x181206582: shr r9, 0x20
    r9 = t211;

    // 0x181206586: shr r9, cl
    r9 = t212;

    // 0x181206589: xor r9, rdi
    r9 = t213;

    // 0x18120658c: imul r9, rdx
    r9 = t214;

    // 0x181206590: xor r9, rsi
    r9 = t215;

    // 0x18120659d: xor r8, r9
    r8 = t216;

    // 0x1812065aa: mov rdi, rbx
    rdi = v6862;

    // 0x1812065b4: xor rdi, rdx
    rdi = t217;

    // 0x1812065b7: imul rdi, rdx
    rdi = t218;

    // 0x1812065bb: mov rcx, rdi
    rcx = v7006;

    // 0x1812065be: shr rcx, 0x3c
    rcx = t219;

    // 0x1812065c2: mov r9, rdi
    r9 = v7006;

    // 0x1812065c5: shr r9, 0x20
    r9 = t220;

    // 0x1812065c9: shr r9, cl
    r9 = t221;

    // 0x1812065cc: xor r9, rdi
    r9 = t222;

    // 0x1812065cf: imul r9, rdx
    r9 = t223;

    // 0x1812065d3: xor r9, rsi
    r9 = t224;

    // 0x1812065e0: xor rcx, r9
    rcx = t225;

    // 0x1812065e3: xor r10, rsi
    r10 = t226;

    // 0x1812065f7: add rdx, r10
    rdx = t227;

    // 0x1812065fc: or rcx, r8
    rcx = t228;

    // 0x1812065ff: sete dil
    rdi = t229;

    // 0x18120660d: mov r9, rbx
    r9 = v6862;

    // 0x181206610: xor r9, r8
    r9 = t230;

    // 0x181206613: imul r9, r8
    r9 = t231;

    // 0x181206617: mov rcx, r9
    rcx = v7117;

    // 0x18120661a: shr rcx, 0x3c
    rcx = t232;

    // 0x18120661e: mov r10, r9
    r10 = v7117;

    // 0x181206621: shr r10, 0x20
    r10 = t233;

    // 0x181206625: shr r10, cl
    r10 = t234;

    // 0x181206628: xor r10, r9
    r10 = t235;

    // 0x18120662b: imul r10, r8
    r10 = t236;

    // 0x18120662f: xor r10, rsi
    r10 = t237;

    // 0x181206644: sete cl
    rcx = t238;

    // 0x181206647: and ecx, edi
    rcx = t239;

    // 0x181206649: mov r13, rcx
    r13 = v7179;

    // 0x181206650: mov r14, qword ptr [r12 + 0x170]
    r14 = v5186;

    // 0x181206662: mov r9, r14
    r9 = v7199;

    // 0x181206665: xor r9, r8
    r9 = t240;

    // 0x181206668: imul r9, r8
    r9 = t241;

    // 0x18120666c: mov rcx, r9
    rcx = v7212;

    // 0x18120666f: shr rcx, 0x3c
    rcx = t242;

    // 0x181206673: mov rdi, r9
    rdi = v7212;

    // 0x181206676: shr rdi, 0x20
    rdi = t243;

    // 0x18120667a: shr rdi, cl
    rdi = t244;

    // 0x181206687: mov rbx, r14
    rbx = v7199;

    // 0x18120668a: xor rbx, r10
    rbx = t245;

    // 0x18120668d: imul rbx, r10
    rbx = t246;

    // 0x181206691: mov rcx, rbx
    rcx = v7252;

    // 0x181206694: shr rcx, 0x3c
    rcx = t247;

    // 0x181206698: mov rsi, rbx
    rsi = v7252;

    // 0x18120669b: shr rsi, 0x20
    rsi = t248;

    // 0x18120669f: shr rsi, cl
    rsi = t249;

    // 0x1812066a2: xor rdi, r9
    rdi = t250;

    // 0x1812066a5: imul rdi, r8
    rdi = t251;

    // 0x1812066a9: xor rsi, rbx
    rsi = t252;

    // 0x1812066ac: imul rsi, r10
    rsi = t253;

    // 0x1812066b0: xor rdi, rsi
    rdi = t254;

    // 0x1812066bd: xor r9, rdi
    r9 = t255;

    // 0x1812066ca: mov r8, r14
    r8 = v7199;

    // 0x1812066cd: xor r8, rdi
    r8 = t256;

    // 0x1812066d0: imul r8, rdi
    r8 = t257;

    // 0x1812066d4: mov rcx, r8
    rcx = v7330;

    // 0x1812066d7: shr rcx, 0x3c
    rcx = t258;

    // 0x1812066db: mov r10, r8
    r10 = v7330;

    // 0x1812066de: shr r10, 0x20
    r10 = t259;

    // 0x1812066e2: shr r10, cl
    r10 = t260;

    // 0x1812066e5: xor r10, r8
    r10 = t261;

    // 0x1812066e8: imul r10, rdi
    r10 = t262;

    // 0x1812066ec: xor r10, rsi
    r10 = t263;

    // 0x1812066f9: xor rcx, r10
    rcx = t264;

    // 0x1812066fc: imul rdx, r13
    rdx = t265;

    // 0x181206700: mov edi, r11d
    rdi = t266;

    // 0x181206703: and edi, eax
    rdi = t267;

    // 0x181206713: sub r8, rdx
    r8 = t268;

    // 0x181206716: imul r8, rdi
    r8 = t269;

    // 0x18120671a: or rcx, r9
    rcx = t270;

    // 0x18120671d: sete bl
    rbx = t271;

    // 0x18120672a: mov r9, r14
    r9 = v7199;

    // 0x18120672d: xor r9, rdi
    r9 = t272;

    // 0x181206730: imul r9, rdi
    r9 = t273;

    // 0x181206734: mov rcx, r9
    rcx = v7446;

    // 0x181206737: shr rcx, 0x3c
    rcx = t274;

    // 0x18120673b: mov r10, r9
    r10 = v7446;

    // 0x18120673e: shr r10, 0x20
    r10 = t275;

    // 0x181206742: shr r10, cl
    r10 = t276;

    // 0x181206745: xor r10, r9
    r10 = t277;

    // 0x181206748: imul r10, rdi
    r10 = t278;

    // 0x18120674c: and al, bl
    rax = t279;

    // 0x18120674e: xor r10, rsi
    r10 = t280;

    // 0x181206763: sete cl
    rcx = t281;

    // 0x181206766: movzx eax, al
    rax = t282;

    // 0x181206769: and ecx, eax
    rcx = t283;

    // 0x18120676b: mov r9, rcx
    r9 = v7519;

    // 0x18120677c: mov rdi, r14
    rdi = v7199;

    // 0x18120677f: xor rdi, rax
    rdi = t284;

    // 0x181206782: imul rdi, rax
    rdi = t285;

    // 0x181206786: mov rcx, rdi
    rcx = v7550;

    // 0x181206789: shr rcx, 0x3c
    rcx = t286;

    // 0x18120678d: mov r10, rdi
    r10 = v7550;

    // 0x181206790: shr r10, 0x20
    r10 = t287;

    // 0x181206794: shr r10, cl
    r10 = t288;

    // 0x181206797: xor r10, rdi
    r10 = t289;

    // 0x18120679a: imul r10, rax
    r10 = t290;

    // 0x18120679e: xor r10, rsi
    r10 = t291;

    // 0x1812067a5: add r8, rdx
    r8 = t292;

    // 0x1812067a8: mov rax, r10
    rax = v7590;

    // 0x1812067ab: sub rax, r8
    rax = t293;

    // 0x1812067ae: mov rdx, r12
    rdx = v6483;

    // 0x1812067bf: add rcx, rax
    rcx = t294;

    // 0x1812067c2: imul rcx, r9
    rcx = t295;

    // 0x1812067c6: mov rsi, rcx
    rsi = v7649;

    // 0x1812067d8: seta al
    rax = t296;

    // 0x1812067db: add rsi, r8
    rsi = t297;

    // 0x1812067de: mov r12, rsi
    r12 = v7674;

    // 0x1812067e1: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v5298;

    // 0x1812067f2: mov r8, rcx
    r8 = v7684;

    // 0x1812067f5: mov r9, rcx
    r9 = v7684;

    // 0x1812067f8: xor r8, rsi
    r8 = t298;

    // 0x1812067fb: imul r8, rsi
    r8 = t299;

    // 0x1812067ff: mov rcx, r8
    rcx = v7699;

    // 0x181206802: shr rcx, 0x3c
    rcx = t300;

    // 0x181206806: mov rdx, r8
    rdx = v7699;

    // 0x181206809: shr rdx, 0x20
    rdx = t301;

    // 0x18120680d: shr rdx, cl
    rdx = t302;

    // 0x18120681a: mov r10, r9
    r10 = v7690;

    // 0x18120681d: xor r10, rdi
    r10 = t303;

    // 0x181206820: imul r10, rdi
    r10 = t304;

    // 0x181206824: mov rcx, r10
    rcx = v7739;

    // 0x181206827: shr rcx, 0x3c
    rcx = t305;

    // 0x18120682b: mov rbx, r10
    rbx = v7739;

    // 0x18120682e: shr rbx, 0x20
    rbx = t306;

    // 0x181206832: shr rbx, cl
    rbx = t307;

    // 0x181206835: xor rdx, r8
    rdx = t308;

    // 0x181206838: imul rdx, rsi
    rdx = t309;

    // 0x18120683c: xor rbx, r10
    rbx = t310;

    // 0x18120683f: imul rbx, rdi
    rbx = t311;

    // 0x181206843: xor rbx, rdx
    rbx = t312;

    // 0x181206850: xor rsi, rbx
    rsi = t313;

    // 0x18120685d: mov r8, r9
    r8 = v7690;

    // 0x181206860: xor r8, rdi
    r8 = t314;

    // 0x181206863: imul r8, rdi
    r8 = t315;

    // 0x181206867: mov rcx, r8
    rcx = v7817;

    // 0x18120686a: shr rcx, 0x3c
    rcx = t316;

    // 0x18120686e: mov r10, r8
    r10 = v7817;

    // 0x181206871: shr r10, 0x20
    r10 = t317;

    // 0x181206875: shr r10, cl
    r10 = t318;

    // 0x181206878: xor r10, r8
    r10 = t319;

    // 0x18120687b: imul r10, rdi
    r10 = t320;

    // 0x18120687f: xor r10, rdx
    r10 = t321;

    // 0x18120688c: xor rcx, r10
    rcx = t322;

    // 0x18120688f: mov edi, r11d
    rdi = t323;

    // 0x181206892: and edi, eax
    rdi = t324;

    // 0x181206894: movzx edi, dil
    rdi = t325;

    // 0x1812068a6: sub r8, r12
    r8 = t326;

    // 0x1812068ad: imul r8, rdi
    r8 = t327;

    // 0x1812068b1: or rcx, rsi
    rcx = t328;

    // 0x1812068b4: sete bl
    rbx = t329;

    // 0x1812068c1: mov rdi, r9
    rdi = v7690;

    // 0x1812068c8: xor rdi, rsi
    rdi = t330;

    // 0x1812068cb: imul rdi, rsi
    rdi = t331;

    // 0x1812068cf: mov rcx, rdi
    rcx = v7955;

    // 0x1812068d2: shr rcx, 0x3c
    rcx = t332;

    // 0x1812068d6: mov r10, rdi
    r10 = v7955;

    // 0x1812068d9: shr r10, 0x20
    r10 = t333;

    // 0x1812068dd: shr r10, cl
    r10 = t334;

    // 0x1812068e0: xor r10, rdi
    r10 = t335;

    // 0x1812068e3: imul r10, rsi
    r10 = t336;

    // 0x1812068e7: and al, bl
    rax = t337;

    // 0x1812068e9: xor r10, rdx
    r10 = t338;

    // 0x1812068fe: sete cl
    rcx = t339;

    // 0x181206901: movzx eax, al
    rax = t340;

    // 0x181206904: and ecx, eax
    rcx = t341;

    // 0x181206906: mov rsi, rcx
    rsi = v8028;

    // 0x181206917: mov rdi, r9
    rdi = v7690;

    // 0x18120691a: xor rdi, rax
    rdi = t342;

    // 0x18120691d: imul rdi, rax
    rdi = t343;

    // 0x181206921: mov rcx, rdi
    rcx = v8059;

    // 0x181206924: shr rcx, 0x3c
    rcx = t344;

    // 0x181206928: mov r9, rdi
    r9 = v8059;

    // 0x18120692b: shr r9, 0x20
    r9 = t345;

    // 0x18120692f: shr r9, cl
    r9 = t346;

    // 0x181206932: xor r9, rdi
    r9 = t347;

    // 0x181206935: imul r9, rax
    r9 = t348;

    // 0x181206939: xor r9, rdx
    r9 = t349;

    // 0x18120693c: mov rax, r9
    rax = v8099;

    // 0x18120693f: sub rax, r12
    rax = t350;

    // 0x181206942: sub rax, r8
    rax = t351;

    // 0x181206945: mov rdi, r8
    rdi = v7920;

    // 0x181206956: add r8, rax
    r8 = t352;

    // 0x181206959: imul r8, rsi
    r8 = t353;

    // 0x181206967: mov r10, r11
    r10 = v6776;

    // 0x181206971: seta r12b
    r12 = t354;

    // 0x18120697f: mov r13, r14
    r13 = v7199;

    // 0x181206982: xor r13, rdx
    r13 = t355;

    // 0x181206985: imul r13, rdx
    r13 = t356;

    // 0x181206989: mov rcx, r13
    rcx = v8187;

    // 0x18120698c: shr rcx, 0x3c
    rcx = t357;

    // 0x181206990: mov rsi, r13
    rsi = v8187;

    // 0x181206993: shr rsi, 0x20
    rsi = t358;

    // 0x181206997: shr rsi, cl
    rsi = t359;

    // 0x18120699a: mov rax, qword ptr [rbp - 0x20]
    rax = v6483;

    // 0x18120699e: mov rcx, qword ptr [rax]
    rcx = v6506;

    // 0x1812069b7: mov rax, qword ptr [rbp - 0x18]
    rax = v6696;

    // 0x1812069bf: xor rsi, r13
    rsi = t360;

    // 0x1812069c2: imul rsi, rdx
    rsi = t361;

    // 0x1812069d0: mov r13, r14
    r13 = v7199;

    // 0x1812069d3: xor r13, rdx
    r13 = t362;

    // 0x1812069d6: imul r13, rdx
    r13 = t363;

    // 0x1812069da: mov rcx, r13
    rcx = v8281;

    // 0x1812069dd: shr rcx, 0x3c
    rcx = t364;

    // 0x1812069e1: mov r15, r13
    r15 = v8281;

    // 0x1812069e4: shr r15, 0x20
    r15 = t365;

    // 0x1812069e8: shr r15, cl
    r15 = t366;

    // 0x1812069eb: xor r15, r13
    r15 = t367;

    // 0x1812069ee: imul r15, rdx
    r15 = t368;

    // 0x1812069f2: xor r15, rsi
    r15 = t369;

    // 0x1812069ff: mov r11, r14
    r11 = v7199;

    // 0x181206a02: xor r11, rdx
    r11 = t370;

    // 0x181206a05: imul r11, rdx
    r11 = t371;

    // 0x181206a09: mov rcx, r11
    rcx = v8339;

    // 0x181206a0c: shr rcx, 0x3c
    rcx = t372;

    // 0x181206a10: mov r13, r11
    r13 = v8339;

    // 0x181206a13: shr r13, 0x20
    r13 = t373;

    // 0x181206a17: shr r13, cl
    r13 = t374;

    // 0x181206a24: xor rcx, r15
    rcx = t375;

    // 0x181206a27: xor r13, r11
    r13 = t376;

    // 0x181206a2a: imul r13, rdx
    r13 = t377;

    // 0x181206a2e: xor r13, rsi
    r13 = t378;

    // 0x181206a3b: xor rdx, r13
    rdx = t379;

    // 0x181206a3e: mov r11d, r10d
    r11 = t380;

    // 0x181206a41: and r11b, r12b
    r11 = t381;

    // 0x181206a44: lea r15, [rdi + r8]
    r15 = t382;

    // 0x181206a48: add r15, qword ptr [rbp - 8]
    r15 = t383;

    // 0x181206a56: sub r13, r15
    r13 = t384;

    // 0x181206a59: movzx eax, r11b
    rax = t385;

    // 0x181206a61: imul r13, rax
    r13 = t386;

    // 0x181206a65: or rdx, rcx
    rdx = t387;

    // 0x181206a68: sete dl
    rdx = t388;

    // 0x181206a75: mov rax, r14
    rax = v7199;

    // 0x181206a78: mov rdi, r14
    rdi = v7199;

    // 0x181206a7f: xor rax, r11
    rax = t389;

    // 0x181206a82: imul rax, r11
    rax = t390;

    // 0x181206a86: mov rcx, rax
    rcx = v8486;

    // 0x181206a89: shr rcx, 0x3c
    rcx = t391;

    // 0x181206a8d: mov r14, rax
    r14 = v8486;

    // 0x181206a90: shr r14, 0x20
    r14 = t392;

    // 0x181206a94: shr r14, cl
    r14 = t393;

    // 0x181206aa1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6754;

    // 0x181206aa5: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6793;

    // 0x181206ab0: xor r14, rax
    r14 = t394;

    // 0x181206ab3: imul r14, r11
    r14 = t395;

    // 0x181206ab7: and dl, r12b
    rdx = t396;

    // 0x181206aba: xor r14, rsi
    r14 = t397;

    // 0x181206acf: sete cl
    rcx = t398;

    // 0x181206ad2: movzx eax, dl
    rax = t399;

    // 0x181206ad5: and ecx, eax
    rcx = t400;

    // 0x181206ad7: mov r10, rcx
    r10 = v8576;

    // 0x181206ae8: xor rdi, rax
    rdi = t401;

    // 0x181206aeb: imul rdi, rax
    rdi = t402;

    // 0x181206aef: mov rcx, rdi
    rcx = v8605;

    // 0x181206af2: shr rcx, 0x3c
    rcx = t403;

    // 0x181206af6: mov r11, rdi
    r11 = v8605;

    // 0x181206af9: shr r11, 0x20
    r11 = t404;

    // 0x181206afd: shr r11, cl
    r11 = t405;

    // 0x181206b00: xor r11, rdi
    r11 = t406;

    // 0x181206b03: imul r11, rax
    r11 = t407;

    // 0x181206b07: xor r11, rsi
    r11 = t408;

    // 0x181206b0a: sub r11, qword ptr [rbp - 8]
    r11 = t409;

    // 0x181206b0e: sub r11, qword ptr [rbp - 0x38]
    r11 = t410;

    // 0x181206b12: sub r11, r8
    r11 = t411;

    // 0x181206b15: sub r11, r13
    r11 = t412;

    // 0x181206b22: add rax, r11
    rax = t413;

    // 0x181206b25: add r15, qword ptr [rbp - 0x28]
    r15 = t414;

    // 0x181206b29: add r15, r13
    r15 = t415;

    // 0x181206b2c: imul rax, r10
    rax = t416;

    // 0x181206b3a: add r15, rbx
    r15 = t417;

    // 0x181206b3d: add r15, rax
    r15 = t418;

    // 0x181206b44: mov r14, qword ptr [rbp - 0x90]
    r14 = v6590;

    // 0x181206b4b: mov rax, r14
    rax = v8743;

    // 0x181206b4e: shr rax, 0x27
    rax = t419;

    // 0x181206b57: mov edi, eax
    rdi = t420;

    // 0x181206b59: or edi, esi
    rdi = t421;

    // 0x181206b5b: lea r8, [r14 - 1]
    r8 = t422;

    // 0x181206b69: and r8, r11
    r8 = t423;

    // 0x181206b71: setne dl
    rdx = t424;

    // 0x181206b74: add edx, eax
    rdx = t425;

    // 0x181206b76: and r11, r14
    r11 = t426;

    // 0x181206b7c: sbb edx, edi
    rdx = t427;

    // 0x181206b7e: add edx, esi
    rdx = t428;

    // 0x181206b80: shl rdx, 0x27
    rdx = t429;

    // 0x181206b84: or rdx, r11
    rdx = t430;

    // 0x181206b91: add rcx, qword ptr [rbp - 0x78]
    rcx = t431;

    // 0x181206b95: mov r13, qword ptr [rbp - 0x70]
    r13 = v7519;

    // 0x181206b99: imul rcx, r13
    rcx = t432;

    // 0x181206ba4: sub rdi, rcx
    rdi = t433;

    // 0x181206ba7: mov rax, qword ptr [rbp - 0x68]
    rax = v7886;

    // 0x181206bab: imul rdi, rax
    rdi = t434;

    // 0x181206baf: sub r9, rcx
    r9 = t435;

    // 0x181206bb2: sub r9, rdi
    r9 = t436;

    // 0x181206bbf: add r8, r9
    r8 = t437;

    // 0x181206bc2: mov r12, qword ptr [rbp - 0x50]
    r12 = v8028;

    // 0x181206bc6: imul r8, r12
    r8 = t438;

    // 0x181206bca: or r12, rax
    r12 = t439;

    // 0x181206bcd: mov r10, qword ptr [rbp - 0x80]
    r10 = v7394;

    // 0x181206bd1: mov rsi, r10
    rsi = v8922;

    // 0x181206bd4: or rsi, qword ptr [rbp - 0x18]
    rsi = t440;

    // 0x181206bd8: or rsi, qword ptr [rbp - 0x30]
    rsi = t441;

    // 0x181206bdc: or rsi, r13
    rsi = t442;

    // 0x181206bdf: or rsi, r12
    rsi = t443;

    // 0x181206be2: or rsi, qword ptr [rbp - 0x10]
    rsi = t444;

    // 0x181206be6: mov r9, r14
    r9 = v8743;

    // 0x181206be9: mov r14, qword ptr [rbp - 0x98]
    r14 = v6862;

    // 0x181206bf0: sub r9, r14
    r9 = t445;

    // 0x181206bf3: imul r9, rsi
    r9 = t446;

    // 0x181206bf7: add r9, r14
    r9 = t447;

    // 0x181206bfa: mov r11, r9
    r11 = v8977;

    // 0x181206bfd: mov r15, qword ptr [rbp - 0x40]
    r15 = v7199;

    // 0x181206c01: sub r15, r14
    r15 = t448;

    // 0x181206c04: imul r15, rsi
    r15 = t449;

    // 0x181206c08: add r15, r14
    r15 = t450;

    // 0x181206c0b: mov r9, r14
    r9 = v8963;

    // 0x181206c0e: sub r9, rdx
    r9 = t451;

    // 0x181206c11: imul r9, rsi
    r9 = t452;

    // 0x181206c15: add r9, rdx
    r9 = t453;

    // 0x181206c18: mov r14, qword ptr [rbp - 0x20]
    r14 = v6483;

    // 0x181206c1c: mov rax, qword ptr [rbp - 8]
    rax = v8724;

    // 0x181206c38: mov r11, qword ptr [rbp - 0x48]
    r11 = v6776;

    // 0x181206c3c: xor rdx, r11
    rdx = t454;

    // 0x181206c3f: mov rax, qword ptr [rbp - 0x60]
    rax = v7690;

    // 0x181206c43: sub rax, rdx
    rax = t455;

    // 0x181206c50: add r9, rax
    r9 = t456;

    // 0x181206c53: imul r9, rsi
    r9 = t457;

    // 0x181206c61: add rsi, rdx
    rsi = t458;

    // 0x181206c64: add rsi, r9
    rsi = t459;

    // 0x181206c7f: xor rdx, r11
    rdx = t460;

    // 0x181206c82: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7062;

    // 0x181206c89: mov rax, qword ptr [rbp - 0x28]
    rax = v8218;

    // 0x181206c8d: add r9, rax
    r9 = t461;

    // 0x181206c90: sub rdx, r9
    rdx = t462;

    // 0x181206c9d: add rsi, rdx
    rsi = t463;

    // 0x181206ca0: or r10, r13
    r10 = t464;

    // 0x181206cad: xor rdx, r11
    rdx = t465;

    // 0x181206cb0: imul rsi, r10
    rsi = t466;

    // 0x181206cb4: sub rdx, r9
    rdx = t467;

    // 0x181206cb7: mov r11, r9
    r11 = v9156;

    // 0x181206cba: sub rdx, rsi
    rdx = t468;

    // 0x181206cc7: add r9, rdx
    r9 = t469;

    // 0x181206cca: add rsi, r11
    rsi = t470;

    // 0x181206cd7: add rdx, rsi
    rdx = t471;

    // 0x181206cda: imul r9, r12
    r9 = t472;

    // 0x181206cde: add rdx, r9
    rdx = t473;

    // 0x181206ce8: mov r9, qword ptr [rbp - 0x58]
    r9 = v8231;

    // 0x181206cec: add rax, r9
    rax = t474;

    // 0x181206cef: add rax, rcx
    rax = t475;

    // 0x181206cf2: add rax, rdi
    rax = t476;

    // 0x181206cf5: mov rcx, rax
    rcx = v9289;

    // 0x181206d02: add rax, rcx
    rax = t477;

    // 0x181206d05: add rax, r8
    rax = t478;

    // 0x181206d16: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7179;

    // 0x181206d1a: imul rbx, rdx
    rbx = t479;

    // 0x181206d28: imul rax, rdx
    rax = t480;

    // 0x181206d36: add rdx, rax
    rdx = t481;

    // 0x181206d39: imul rdx, r10
    rdx = t482;

    // 0x181206d3d: sub rax, rdx
    rax = t483;

    // 0x181206d4a: add rsi, rax
    rsi = t484;

    // 0x181206d4d: imul rsi, r12
    rsi = t485;

    // 0x181206d51: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8576;

    // 0x181206d55: or rcx, qword ptr [rbp - 0x18]
    rcx = t486;

    // 0x181206d59: sub rax, rsi
    rax = t487;

    // 0x181206d66: add rdi, rax
    rdi = t488;

    // 0x181206d69: imul rdi, rcx
    rdi = t489;

    // 0x181206d6d: add rbx, r9
    rbx = t490;

    // 0x181206d70: add rbx, rdx
    rbx = t491;

    // 0x181206d73: add rbx, rsi
    rbx = t492;

    // 0x181206d76: add rbx, rdi
    rbx = t493;

    // 0x181206d83: add rax, rbx
    rax = t494;

    // 0x181206d86: add rax, qword ptr [rbp - 8]
    rax = t495;

    // 0x181206d8a: mov r12, r14
    r12 = v9031;

    // 0x181206d8d: add rsp, 0xa8
    rsp = t496;

    // 0x181206d94: pop rbp
    rbp = v5660;
    rsp = t497;

    // 0x180402235: mov rsp, r12
    rsp = v9465;

    // 0x180402238: call 0x180390039
    rsp = t498;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9023;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8985;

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
    r9 = v9113;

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
    rax = v9001;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180390124: ret
    rsp = t499;

    // 0x18040223d: lea rsp, [rsp + 0x1c0]
    rsp = t500;

    // 0x180402245: ret
    rsp = t501;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t509;
    *(uint8_t*)0x7fff001fee7e = t510;
    *(uint8_t*)0x7fff001fee7d = t511;
    *(uint8_t*)0x7fff001fee7c = t512;
    *(uint8_t*)0x7fff001fee7b = t513;
    *(uint8_t*)0x7fff001fee7a = t514;
    *(uint8_t*)0x7fff001fee79 = t515;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t523;
    *(uint8_t*)0x7fff001feebe = t524;
    *(uint8_t*)0x7fff001feebd = t525;
    *(uint8_t*)0x7fff001feebc = t526;
    *(uint8_t*)0x7fff001feebb = t527;
    *(uint8_t*)0x7fff001feeba = t528;
    *(uint8_t*)0x7fff001feeb9 = t529;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t537;
    *(uint8_t*)0x7fff001feee6 = t538;
    *(uint8_t*)0x7fff001feee5 = t539;
    *(uint8_t*)0x7fff001feee4 = t540;
    *(uint8_t*)0x7fff001feee3 = t541;
    *(uint8_t*)0x7fff001feee2 = t542;
    *(uint8_t*)0x7fff001feee1 = t543;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t544;
    *(uint8_t*)0x7fff001feefe = t545;
    *(uint8_t*)0x7fff001feefd = t546;
    *(uint8_t*)0x7fff001feefc = t547;
    *(uint8_t*)0x7fff001feefb = t548;
    *(uint8_t*)0x7fff001feefa = t549;
    *(uint8_t*)0x7fff001feef9 = t550;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t551;
    *(uint8_t*)0x7fff001fef0e = t552;
    *(uint8_t*)0x7fff001fef0d = t553;
    *(uint8_t*)0x7fff001fef0c = t554;
    *(uint8_t*)0x7fff001fef0b = t555;
    *(uint8_t*)0x7fff001fef0a = t556;
    *(uint8_t*)0x7fff001fef09 = t557;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t558;
    *(uint8_t*)0x7fff001fef36 = t559;
    *(uint8_t*)0x7fff001fef35 = t560;
    *(uint8_t*)0x7fff001fef34 = t561;
    *(uint8_t*)0x7fff001fef33 = t562;
    *(uint8_t*)0x7fff001fef32 = t563;
    *(uint8_t*)0x7fff001fef31 = t564;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t565;
    *(uint8_t*)0x7fff001fef66 = t566;
    *(uint8_t*)0x7fff001fef65 = t567;
    *(uint8_t*)0x7fff001fef64 = t568;
    *(uint8_t*)0x7fff001fef63 = t569;
    *(uint8_t*)0x7fff001fef62 = t570;
    *(uint8_t*)0x7fff001fef61 = t571;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t572;
    *(uint8_t*)0x7fff001fef7e = t573;
    *(uint8_t*)0x7fff001fef7d = t574;
    *(uint8_t*)0x7fff001fef7c = t575;
    *(uint8_t*)0x7fff001fef7b = t576;
    *(uint8_t*)0x7fff001fef7a = t577;
    *(uint8_t*)0x7fff001fef79 = t578;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t579;
    *(uint8_t*)0x7fff001fefbe = t580;
    *(uint8_t*)0x7fff001fefbd = t581;
    *(uint8_t*)0x7fff001fefbc = t582;
    *(uint8_t*)0x7fff001fefbb = t583;
    *(uint8_t*)0x7fff001fefba = t584;
    *(uint8_t*)0x7fff001fefb9 = t585;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c361e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816174cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816174e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181206432: push rbp
    *(uint8_t*)0x7fff001fee37 = t579;
    *(uint8_t*)0x7fff001fee36 = t580;
    *(uint8_t*)0x7fff001fee35 = t581;
    *(uint8_t*)0x7fff001fee34 = t582;
    *(uint8_t*)0x7fff001fee33 = t583;
    *(uint8_t*)0x7fff001fee32 = t584;
    *(uint8_t*)0x7fff001fee31 = t585;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18120644a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t586;
    *(uint8_t*)0x7fff001feda6 = t587;
    *(uint8_t*)0x7fff001feda5 = t588;
    *(uint8_t*)0x7fff001feda4 = t589;
    *(uint8_t*)0x7fff001feda3 = t590;
    *(uint8_t*)0x7fff001feda2 = t591;
    *(uint8_t*)0x7fff001feda1 = t592;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x18120647a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x28cb61a13ea14ad2;

    // 0x1812064c1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2900;

    // 0x1812064ec: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2958;

    // 0x1812064ff: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t593;
    *(uint8_t*)0x7fff001fedae = t594;
    *(uint8_t*)0x7fff001fedad = t595;
    *(uint8_t*)0x7fff001fedac = t596;
    *(uint8_t*)0x7fff001fedab = t597;
    *(uint8_t*)0x7fff001fedaa = t598;
    *(uint8_t*)0x7fff001feda9 = t599;
    *(uint64_t*)0x7fff001feda8 = v2996;

    // 0x1812065ad: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t600;
    *(uint8_t*)0x7fff001fed9e = t601;
    *(uint8_t*)0x7fff001fed9d = t602;
    *(uint8_t*)0x7fff001fed9c = t603;
    *(uint8_t*)0x7fff001fed9b = t604;
    *(uint8_t*)0x7fff001fed9a = t605;
    *(uint8_t*)0x7fff001fed99 = t606;
    *(uint64_t*)0x7fff001fed98 = v3065;

    // 0x1812065e6: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t607;
    *(uint8_t*)0x7fff001fed96 = t608;
    *(uint8_t*)0x7fff001fed95 = t609;
    *(uint8_t*)0x7fff001fed94 = t610;
    *(uint8_t*)0x7fff001fed93 = t611;
    *(uint8_t*)0x7fff001fed92 = t612;
    *(uint8_t*)0x7fff001fed91 = t613;
    *(uint64_t*)0x7fff001fed90 = v3265;

    // 0x18120663c: cmp r10, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x181206647: and ecx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x18120664c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v3382;

    // 0x181206705: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3595;

    // 0x18120675b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc2b07c15e8c8f664;

    // 0x18120676e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3717;

    // 0x1812067a1: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3788;

    // 0x1812067b1: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x1812067d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb2c6de5688e5883e;

    // 0x181206898: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4080;

    // 0x1812068a9: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t623;
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2d = t625;
    *(uint8_t*)0x7fff001fee2c = t626;
    *(uint8_t*)0x7fff001fee2b = t627;
    *(uint8_t*)0x7fff001fee2a = t628;
    *(uint8_t*)0x7fff001fee29 = t629;
    *(uint64_t*)0x7fff001fee28 = v3880;

    // 0x1812068c4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t630;
    *(uint8_t*)0x7fff001fedd6 = t631;
    *(uint8_t*)0x7fff001fedd5 = t632;
    *(uint8_t*)0x7fff001fedd4 = t633;
    *(uint8_t*)0x7fff001fedd3 = t634;
    *(uint8_t*)0x7fff001fedd2 = t635;
    *(uint8_t*)0x7fff001fedd1 = t636;
    *(uint64_t*)0x7fff001fedd0 = v3888;

    // 0x1812068f6: cmp r10, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x181206909: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4219;

    // 0x181206948: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4114;

    // 0x18120696a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2979;

    // 0x18120696e: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7ab2f626eb8d7446;

    // 0x1812069a1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4409;

    // 0x1812069a9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4422;

    // 0x1812069bb: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed88 = v4437;

    // 0x181206a5d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4624;

    // 0x181206a7b: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3402;

    // 0x181206aac: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fed8f = t638;
    *(uint8_t*)0x7fff001fed8e = t639;
    *(uint8_t*)0x7fff001fed8d = t640;
    *(uint8_t*)0x7fff001fed8c = t641;
    *(uint8_t*)0x7fff001fed8b = t642;
    *(uint8_t*)0x7fff001fed8a = t643;
    *(uint8_t*)0x7fff001fed89 = t644;
    *(uint64_t*)0x7fff001fed88 = v4707;

    // 0x181206ac7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9071084a7dcc35dd;

    // 0x181206ada: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4761;

    // 0x181206b40: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t645;
    *(uint8_t*)0x7fff001fee2e = t646;
    *(uint8_t*)0x7fff001fee2d = t647;
    *(uint8_t*)0x7fff001fee2c = t648;
    *(uint8_t*)0x7fff001fee2b = t649;
    *(uint8_t*)0x7fff001fee2a = t650;
    *(uint8_t*)0x7fff001fee29 = t651;
    *(uint64_t*)0x7fff001fee28 = v4909;

    // 0x181206b57: mov edi, eax
    *(bytes<0>*)<sym> = t652;

    // 0x181206b59: or edi, esi
    *(bytes<0>*)<sym> = t653;

    // 0x181206b6e: cmp r8, r11
    *(bytes<0>*)<sym> = t654;

    // 0x181206b74: add edx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x181206b79: cmp r8, r11
    *(bytes<0>*)<sym> = t656;

    // 0x181206b7c: sbb edx, edi
    *(bytes<0>*)<sym> = t657;

    // 0x181206b7e: add edx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x181206c20: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v5218;

    // 0x181206c23: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t666;
    *(uint8_t*)0x7fff001feebe = t667;
    *(uint8_t*)0x7fff001feebd = t668;
    *(uint8_t*)0x7fff001feebc = t669;
    *(uint8_t*)0x7fff001feebb = t670;
    *(uint8_t*)0x7fff001feeba = t671;
    *(uint8_t*)0x7fff001feeb9 = t672;
    *(uint64_t*)0x7fff001feeb8 = v5208;

    // 0x181206c27: mov qword ptr [r14 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t673;
    *(uint8_t*)0x7fff001feec6 = t674;
    *(uint8_t*)0x7fff001feec5 = t675;
    *(uint8_t*)0x7fff001feec4 = t676;
    *(uint8_t*)0x7fff001feec3 = t677;
    *(uint8_t*)0x7fff001feec2 = t678;
    *(uint8_t*)0x7fff001feec1 = t679;
    *(uint64_t*)0x7fff001feec0 = v5170;

    // 0x181206c67: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t680;
    *(uint8_t*)0x7fff001fef0e = t681;
    *(uint8_t*)0x7fff001fef0d = t682;
    *(uint8_t*)0x7fff001fef0c = t683;
    *(uint8_t*)0x7fff001fef0b = t684;
    *(uint8_t*)0x7fff001fef0a = t685;
    *(uint8_t*)0x7fff001fef09 = t686;
    *(uint64_t*)0x7fff001fef08 = v5298;

    // 0x181206c6e: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t687;
    *(uint8_t*)0x7fff001fefb6 = t688;
    *(uint8_t*)0x7fff001fefb5 = t689;
    *(uint8_t*)0x7fff001fefb4 = t690;
    *(uint8_t*)0x7fff001fefb3 = t691;
    *(uint8_t*)0x7fff001fefb2 = t692;
    *(uint8_t*)0x7fff001fefb1 = t693;
    *(uint64_t*)0x7fff001fefb0 = v5186;

    // 0x181206ce1: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t694;
    *(uint8_t*)0x7fff001fefde = t695;
    *(uint8_t*)0x7fff001fefdd = t696;
    *(uint8_t*)0x7fff001fefdc = t697;
    *(uint8_t*)0x7fff001fefdb = t698;
    *(uint8_t*)0x7fff001fefda = t699;
    *(uint8_t*)0x7fff001fefd9 = t700;
    *(uint64_t*)0x7fff001fefd8 = v5437;

    // 0x181206d08: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5494;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5664;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5446;
    *(uint8_t*)0x7fff001ff016 = v5447;
    *(uint8_t*)0x7fff001ff015 = v5448;
    *(uint8_t*)0x7fff001ff014 = v5449;
    *(uint8_t*)0x7fff001ff013 = v5450;
    *(uint8_t*)0x7fff001ff012 = v5451;
    *(uint8_t*)0x7fff001ff011 = v5452;
    *(uint8_t*)0x7fff001ff00f = v2663;
    *(uint8_t*)0x7fff001ff00e = v2664;
    *(uint8_t*)0x7fff001ff00d = v2665;
    *(uint8_t*)0x7fff001ff00c = v2666;
    *(uint8_t*)0x7fff001ff00b = v2667;
    *(uint8_t*)0x7fff001ff00a = v2668;
    *(uint8_t*)0x7fff001ff009 = v2669;
    *(uint128_t*)0x7fff001ff008 = v5690;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5318;
    *(uint8_t*)0x7fff001fefee = v5319;
    *(uint8_t*)0x7fff001fefed = v5320;
    *(uint8_t*)0x7fff001fefec = v5321;
    *(uint8_t*)0x7fff001fefeb = v5322;
    *(uint8_t*)0x7fff001fefea = v5323;
    *(uint8_t*)0x7fff001fefe9 = v5324;
    *(uint128_t*)0x7fff001fefe8 = v5751;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5872;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5903;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v5994;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5307;
    *(uint8_t*)0x7fff001fef46 = v5308;
    *(uint8_t*)0x7fff001fef45 = v5309;
    *(uint8_t*)0x7fff001fef44 = v5310;
    *(uint8_t*)0x7fff001fef43 = v5311;
    *(uint8_t*)0x7fff001fef42 = v5312;
    *(uint8_t*)0x7fff001fef41 = v5313;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v6085;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v6116;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v6147;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t709;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v5243;
    *(uint8_t*)0x7fff001feefe = v5244;
    *(uint8_t*)0x7fff001feefd = v5245;
    *(uint8_t*)0x7fff001feefc = v5246;
    *(uint8_t*)0x7fff001feefb = v5247;
    *(uint8_t*)0x7fff001feefa = v5248;
    *(uint8_t*)0x7fff001feef9 = v5249;
    *(uint128_t*)0x7fff001feef8 = v6208;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5232;
    *(uint8_t*)0x7fff001feef6 = v5233;
    *(uint8_t*)0x7fff001feef5 = v5234;
    *(uint8_t*)0x7fff001feef4 = v5235;
    *(uint8_t*)0x7fff001feef3 = v5236;
    *(uint8_t*)0x7fff001feef2 = v5237;
    *(uint8_t*)0x7fff001feef1 = v5238;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v6239;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t711;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2165;
    *(uint8_t*)0x7fff001feeb6 = v2166;
    *(uint8_t*)0x7fff001feeb5 = v2167;
    *(uint8_t*)0x7fff001feeb4 = v2168;
    *(uint8_t*)0x7fff001feeb3 = v2169;
    *(uint8_t*)0x7fff001feeb2 = v2170;
    *(uint8_t*)0x7fff001feeb1 = v2171;
    *(uint8_t*)0x7fff001feeb0 = v2172;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6360;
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
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t712;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5221;
    *(uint8_t*)0x7fff001fee7e = v5222;
    *(uint8_t*)0x7fff001fee7d = v5223;
    *(uint8_t*)0x7fff001fee7c = v5224;
    *(uint8_t*)0x7fff001fee7b = v5225;
    *(uint8_t*)0x7fff001fee7a = v5226;
    *(uint8_t*)0x7fff001fee79 = v5227;
    *(uint128_t*)0x7fff001fee78 = v6451;

    // 0x18152f5a7: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t713;
    *(uint8_t*)0x7fff001fee7e = t714;
    *(uint8_t*)0x7fff001fee7d = t715;
    *(uint8_t*)0x7fff001fee7c = t716;
    *(uint8_t*)0x7fff001fee7b = t717;
    *(uint8_t*)0x7fff001fee7a = t718;
    *(uint8_t*)0x7fff001fee79 = t719;
    *(uint64_t*)0x7fff001fee78 = v6506;

    // 0x18152f5b8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t720;
    *(uint8_t*)0x7fff001ff016 = t721;
    *(uint8_t*)0x7fff001ff015 = t722;
    *(uint8_t*)0x7fff001ff014 = t723;
    *(uint8_t*)0x7fff001ff013 = t724;
    *(uint8_t*)0x7fff001ff012 = t725;
    *(uint8_t*)0x7fff001ff011 = t726;
    *(uint64_t*)0x7fff001ff010 = v6527;

    // 0x181206432: push rbp
    *(uint8_t*)0x7fff001fee67 = t727;
    *(uint8_t*)0x7fff001fee66 = t728;
    *(uint8_t*)0x7fff001fee65 = t729;
    *(uint8_t*)0x7fff001fee64 = t730;
    *(uint8_t*)0x7fff001fee63 = t731;
    *(uint8_t*)0x7fff001fee62 = t732;
    *(uint8_t*)0x7fff001fee61 = t733;
    *(uint64_t*)0x7fff001fee60 = v5660;

    // 0x18120644a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fedd7 = t734;
    *(uint8_t*)0x7fff001fedd6 = t735;
    *(uint8_t*)0x7fff001fedd5 = t736;
    *(uint8_t*)0x7fff001fedd4 = t737;
    *(uint8_t*)0x7fff001fedd3 = t738;
    *(uint8_t*)0x7fff001fedd2 = t739;
    *(uint8_t*)0x7fff001fedd1 = t740;
    *(uint64_t*)0x7fff001fedd0 = v6590;

    // 0x18120647a: cmp r8, rdx
    *(bytes<0>*)<sym> = t741;

    // 0x1812064c1: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v6696;

    // 0x1812064ec: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = t749;
    *(uint8_t*)0x7fff001fee56 = t750;
    *(uint8_t*)0x7fff001fee55 = t751;
    *(uint8_t*)0x7fff001fee54 = t752;
    *(uint8_t*)0x7fff001fee53 = t753;
    *(uint8_t*)0x7fff001fee52 = t754;
    *(uint8_t*)0x7fff001fee51 = t755;
    *(uint64_t*)0x7fff001fee50 = v6754;

    // 0x1812064f0: mov ecx, r8d
    *(bytes<0>*)<sym> = t756;

    // 0x1812064ff: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001feddf = t757;
    *(uint8_t*)0x7fff001fedde = t758;
    *(uint8_t*)0x7fff001feddd = t759;
    *(uint8_t*)0x7fff001feddc = t760;
    *(uint8_t*)0x7fff001feddb = t761;
    *(uint8_t*)0x7fff001fedda = t762;
    *(uint8_t*)0x7fff001fedd9 = t763;
    *(uint64_t*)0x7fff001fedd8 = v6793;

    // 0x1812065ad: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fedcf = t764;
    *(uint8_t*)0x7fff001fedce = t765;
    *(uint8_t*)0x7fff001fedcd = t766;
    *(uint8_t*)0x7fff001fedcc = t767;
    *(uint8_t*)0x7fff001fedcb = t768;
    *(uint8_t*)0x7fff001fedca = t769;
    *(uint8_t*)0x7fff001fedc9 = t770;
    *(uint64_t*)0x7fff001fedc8 = v6862;

    // 0x1812065e6: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fedc7 = t771;
    *(uint8_t*)0x7fff001fedc6 = t772;
    *(uint8_t*)0x7fff001fedc5 = t773;
    *(uint8_t*)0x7fff001fedc4 = t774;
    *(uint8_t*)0x7fff001fedc3 = t775;
    *(uint8_t*)0x7fff001fedc2 = t776;
    *(uint8_t*)0x7fff001fedc1 = t777;
    *(uint64_t*)0x7fff001fedc0 = v7062;

    // 0x18120663c: cmp r10, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x181206647: and ecx, edi
    *(bytes<0>*)<sym> = t779;

    // 0x18120664c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee37 = t780;
    *(uint8_t*)0x7fff001fee36 = t781;
    *(uint8_t*)0x7fff001fee35 = t782;
    *(uint8_t*)0x7fff001fee34 = t783;
    *(uint8_t*)0x7fff001fee33 = t784;
    *(uint8_t*)0x7fff001fee32 = t785;
    *(uint8_t*)0x7fff001fee31 = t786;
    *(uint64_t*)0x7fff001fee30 = v7179;

    // 0x181206700: mov edi, r11d
    *(bytes<0>*)<sym> = t787;

    // 0x181206703: and edi, eax
    *(bytes<0>*)<sym> = t788;

    // 0x181206705: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fede7 = t789;
    *(uint8_t*)0x7fff001fede6 = t790;
    *(uint8_t*)0x7fff001fede5 = t791;
    *(uint8_t*)0x7fff001fede4 = t792;
    *(uint8_t*)0x7fff001fede3 = t793;
    *(uint8_t*)0x7fff001fede2 = t794;
    *(uint8_t*)0x7fff001fede1 = t795;
    *(uint64_t*)0x7fff001fede0 = v7394;

    // 0x18120675b: cmp r10, rcx
    *(bytes<0>*)<sym> = t796;

    // 0x181206766: movzx eax, al
    *(bytes<0>*)<sym> = t797;
    *(bytes<0>*)<sym> = t798;

    // 0x181206769: and ecx, eax
    *(bytes<0>*)<sym> = t799;

    // 0x18120676e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedf7 = t800;
    *(uint8_t*)0x7fff001fedf6 = t801;
    *(uint8_t*)0x7fff001fedf5 = t802;
    *(uint8_t*)0x7fff001fedf4 = t803;
    *(uint8_t*)0x7fff001fedf3 = t804;
    *(uint8_t*)0x7fff001fedf2 = t805;
    *(uint8_t*)0x7fff001fedf1 = t806;
    *(uint64_t*)0x7fff001fedf0 = v7519;

    // 0x1812067a1: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedef = t807;
    *(uint8_t*)0x7fff001fedee = t808;
    *(uint8_t*)0x7fff001feded = t809;
    *(uint8_t*)0x7fff001fedec = t810;
    *(uint8_t*)0x7fff001fedeb = t811;
    *(uint8_t*)0x7fff001fedea = t812;
    *(uint8_t*)0x7fff001fede9 = t813;
    *(uint64_t*)0x7fff001fede8 = v7590;

    // 0x1812067b1: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee47 = t814;
    *(uint8_t*)0x7fff001fee46 = t815;
    *(uint8_t*)0x7fff001fee45 = t816;
    *(uint8_t*)0x7fff001fee44 = t817;
    *(uint8_t*)0x7fff001fee43 = t818;
    *(uint8_t*)0x7fff001fee42 = t819;
    *(uint8_t*)0x7fff001fee41 = t820;
    *(uint64_t*)0x7fff001fee40 = v6483;

    // 0x1812067d5: cmp r11, rcx
    *(bytes<0>*)<sym> = t821;

    // 0x18120688f: mov edi, r11d
    *(bytes<0>*)<sym> = t787;

    // 0x181206892: and edi, eax
    *(bytes<0>*)<sym> = t822;

    // 0x181206894: movzx edi, dil
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x181206898: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedff = t825;
    *(uint8_t*)0x7fff001fedfe = t826;
    *(uint8_t*)0x7fff001fedfd = t827;
    *(uint8_t*)0x7fff001fedfc = t828;
    *(uint8_t*)0x7fff001fedfb = t829;
    *(uint8_t*)0x7fff001fedfa = t830;
    *(uint8_t*)0x7fff001fedf9 = t831;
    *(uint64_t*)0x7fff001fedf8 = v7886;

    // 0x1812068a9: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee5f = t832;
    *(uint8_t*)0x7fff001fee5e = t833;
    *(uint8_t*)0x7fff001fee5d = t834;
    *(uint8_t*)0x7fff001fee5c = t835;
    *(uint8_t*)0x7fff001fee5b = t836;
    *(uint8_t*)0x7fff001fee5a = t837;
    *(uint8_t*)0x7fff001fee59 = t838;
    *(uint64_t*)0x7fff001fee58 = v7682;

    // 0x1812068c4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fee07 = t839;
    *(uint8_t*)0x7fff001fee06 = t840;
    *(uint8_t*)0x7fff001fee05 = t841;
    *(uint8_t*)0x7fff001fee04 = t842;
    *(uint8_t*)0x7fff001fee03 = t843;
    *(uint8_t*)0x7fff001fee02 = t844;
    *(uint8_t*)0x7fff001fee01 = t845;
    *(uint64_t*)0x7fff001fee00 = v7690;

    // 0x1812068f6: cmp r10, rcx
    *(bytes<0>*)<sym> = t846;

    // 0x181206901: movzx eax, al
    *(bytes<0>*)<sym> = t847;
    *(bytes<0>*)<sym> = t848;

    // 0x181206904: and ecx, eax
    *(bytes<0>*)<sym> = t849;

    // 0x181206909: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee17 = t850;
    *(uint8_t*)0x7fff001fee16 = t851;
    *(uint8_t*)0x7fff001fee15 = t852;
    *(uint8_t*)0x7fff001fee14 = t853;
    *(uint8_t*)0x7fff001fee13 = t854;
    *(uint8_t*)0x7fff001fee12 = t855;
    *(uint8_t*)0x7fff001fee11 = t856;
    *(uint64_t*)0x7fff001fee10 = v8028;

    // 0x181206948: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fee2f = t857;
    *(uint8_t*)0x7fff001fee2e = t858;
    *(uint8_t*)0x7fff001fee2d = t859;
    *(uint8_t*)0x7fff001fee2c = t860;
    *(uint8_t*)0x7fff001fee2b = t861;
    *(uint8_t*)0x7fff001fee2a = t862;
    *(uint8_t*)0x7fff001fee29 = t863;
    *(uint64_t*)0x7fff001fee28 = v7920;

    // 0x18120696a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee1f = t864;
    *(uint8_t*)0x7fff001fee1e = t865;
    *(uint8_t*)0x7fff001fee1d = t866;
    *(uint8_t*)0x7fff001fee1c = t867;
    *(uint8_t*)0x7fff001fee1b = t868;
    *(uint8_t*)0x7fff001fee1a = t869;
    *(uint8_t*)0x7fff001fee19 = t870;
    *(uint64_t*)0x7fff001fee18 = v6776;

    // 0x18120696e: cmp r11, rax
    *(bytes<0>*)<sym> = t871;

    // 0x1812069a1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee3f = t872;
    *(uint8_t*)0x7fff001fee3e = t873;
    *(uint8_t*)0x7fff001fee3d = t874;
    *(uint8_t*)0x7fff001fee3c = t875;
    *(uint8_t*)0x7fff001fee3b = t876;
    *(uint8_t*)0x7fff001fee3a = t877;
    *(uint8_t*)0x7fff001fee39 = t878;
    *(uint64_t*)0x7fff001fee38 = v8218;

    // 0x1812069a9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v8231;

    // 0x1812069bb: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fedbf = t879;
    *(uint8_t*)0x7fff001fedbe = t880;
    *(uint8_t*)0x7fff001fedbd = t881;
    *(uint8_t*)0x7fff001fedbc = t882;
    *(uint8_t*)0x7fff001fedbb = t883;
    *(uint8_t*)0x7fff001fedba = t884;
    *(uint8_t*)0x7fff001fedb9 = t885;
    *(uint64_t*)0x7fff001fedb8 = v8246;

    // 0x181206a3e: mov r11d, r10d
    *(bytes<0>*)<sym> = t886;

    // 0x181206a59: movzx eax, r11b
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x181206a5d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee4f = t889;
    *(uint8_t*)0x7fff001fee4e = t890;
    *(uint8_t*)0x7fff001fee4d = t891;
    *(uint8_t*)0x7fff001fee4c = t892;
    *(uint8_t*)0x7fff001fee4b = t893;
    *(uint8_t*)0x7fff001fee4a = t894;
    *(uint8_t*)0x7fff001fee49 = t895;
    *(uint64_t*)0x7fff001fee48 = v8436;

    // 0x181206a7b: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fee27 = t896;
    *(uint8_t*)0x7fff001fee26 = t897;
    *(uint8_t*)0x7fff001fee25 = t898;
    *(uint8_t*)0x7fff001fee24 = t899;
    *(uint8_t*)0x7fff001fee23 = t900;
    *(uint8_t*)0x7fff001fee22 = t901;
    *(uint8_t*)0x7fff001fee21 = t902;
    *(uint64_t*)0x7fff001fee20 = v7199;

    // 0x181206aac: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fedbf = t903;
    *(uint8_t*)0x7fff001fedbe = t904;
    *(uint8_t*)0x7fff001fedbd = t905;
    *(uint8_t*)0x7fff001fedbc = t906;
    *(uint8_t*)0x7fff001fedbb = t907;
    *(uint8_t*)0x7fff001fedba = t908;
    *(uint8_t*)0x7fff001fedb9 = t909;
    *(uint64_t*)0x7fff001fedb8 = v8519;

    // 0x181206ac7: cmp r14, rax
    *(bytes<0>*)<sym> = t910;

    // 0x181206ad2: movzx eax, dl
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x181206ad5: and ecx, eax
    *(bytes<0>*)<sym> = t913;

    // 0x181206ada: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t914;
    *(uint8_t*)0x7fff001fee56 = t915;
    *(uint8_t*)0x7fff001fee55 = t916;
    *(uint8_t*)0x7fff001fee54 = t917;
    *(uint8_t*)0x7fff001fee53 = t918;
    *(uint8_t*)0x7fff001fee52 = t919;
    *(uint8_t*)0x7fff001fee51 = t920;
    *(uint64_t*)0x7fff001fee50 = v8576;

    // 0x181206b40: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee5f = t921;
    *(uint8_t*)0x7fff001fee5e = t922;
    *(uint8_t*)0x7fff001fee5d = t923;
    *(uint8_t*)0x7fff001fee5c = t924;
    *(uint8_t*)0x7fff001fee5b = t925;
    *(uint8_t*)0x7fff001fee5a = t926;
    *(uint8_t*)0x7fff001fee59 = t927;
    *(uint64_t*)0x7fff001fee58 = v8724;

    // 0x181206b57: mov edi, eax
    *(bytes<0>*)<sym> = t928;

    // 0x181206b59: or edi, esi
    *(bytes<0>*)<sym> = t929;

    // 0x181206b6e: cmp r8, r11
    *(bytes<0>*)<sym> = t930;

    // 0x181206b74: add edx, eax
    *(bytes<0>*)<sym> = t931;

    // 0x181206b79: cmp r8, r11
    *(bytes<0>*)<sym> = t932;

    // 0x181206b7c: sbb edx, edi
    *(bytes<0>*)<sym> = t933;

    // 0x181206b7e: add edx, esi
    *(bytes<0>*)<sym> = t934;

    // 0x181206c20: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee7f = t935;
    *(uint8_t*)0x7fff001fee7e = t936;
    *(uint8_t*)0x7fff001fee7d = t937;
    *(uint8_t*)0x7fff001fee7c = t938;
    *(uint8_t*)0x7fff001fee7b = t939;
    *(uint8_t*)0x7fff001fee7a = t940;
    *(uint8_t*)0x7fff001fee79 = t941;
    *(uint64_t*)0x7fff001fee78 = v9033;

    // 0x181206c23: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001feef7 = t942;
    *(uint8_t*)0x7fff001feef6 = t943;
    *(uint8_t*)0x7fff001feef5 = t944;
    *(uint8_t*)0x7fff001feef4 = t945;
    *(uint8_t*)0x7fff001feef3 = t946;
    *(uint8_t*)0x7fff001feef2 = t947;
    *(uint8_t*)0x7fff001feef1 = t948;
    *(uint64_t*)0x7fff001feef0 = v9023;

    // 0x181206c27: mov qword ptr [r14 + 0x80], r11
    *(uint8_t*)0x7fff001feeff = t949;
    *(uint8_t*)0x7fff001feefe = t950;
    *(uint8_t*)0x7fff001feefd = t951;
    *(uint8_t*)0x7fff001feefc = t952;
    *(uint8_t*)0x7fff001feefb = t953;
    *(uint8_t*)0x7fff001feefa = t954;
    *(uint8_t*)0x7fff001feef9 = t955;
    *(uint64_t*)0x7fff001feef8 = v8985;

    // 0x181206c67: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef47 = t956;
    *(uint8_t*)0x7fff001fef46 = t957;
    *(uint8_t*)0x7fff001fef45 = t958;
    *(uint8_t*)0x7fff001fef44 = t959;
    *(uint8_t*)0x7fff001fef43 = t960;
    *(uint8_t*)0x7fff001fef42 = t961;
    *(uint8_t*)0x7fff001fef41 = t962;
    *(uint64_t*)0x7fff001fef40 = v9113;

    // 0x181206c6e: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefef = t963;
    *(uint8_t*)0x7fff001fefee = t964;
    *(uint8_t*)0x7fff001fefed = t965;
    *(uint8_t*)0x7fff001fefec = t966;
    *(uint8_t*)0x7fff001fefeb = t967;
    *(uint8_t*)0x7fff001fefea = t968;
    *(uint8_t*)0x7fff001fefe9 = t969;
    *(uint64_t*)0x7fff001fefe8 = v9001;

    // 0x181206ce1: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t970;
    *(uint8_t*)0x7fff001ff016 = t971;
    *(uint8_t*)0x7fff001ff015 = t972;
    *(uint8_t*)0x7fff001ff014 = t973;
    *(uint8_t*)0x7fff001ff013 = t974;
    *(uint8_t*)0x7fff001ff012 = t975;
    *(uint8_t*)0x7fff001ff011 = t976;
    *(uint64_t*)0x7fff001ff010 = v9252;

    // 0x181206d08: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t977;
    *(uint8_t*)0x7fff001ff01e = t978;
    *(uint8_t*)0x7fff001ff01d = t979;
    *(uint8_t*)0x7fff001ff01c = t980;
    *(uint8_t*)0x7fff001ff01b = t981;
    *(uint8_t*)0x7fff001ff01a = t982;
    *(uint8_t*)0x7fff001ff019 = t983;
    *(uint64_t*)0x7fff001ff018 = v9309;

    // 0x180402238: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x40;
    *(uint8_t*)0x7fff001fee71 = 0x22;
    *(uint64_t*)0x7fff001fee70 = 0x18040223d;
```
