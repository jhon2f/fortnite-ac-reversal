# Devirtualized pseudocode — chain driver_1404443be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404443be` |
| seed | `0x586ad51c359324f3` |
| insns_emulated | `1397` |
| expected_insns | `1336` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403e5a08` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 1711 |
| stmts after lifting | 2918 |
| constant-only writes before fold | 1281 |
| constant-only writes after fold  | 1281 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 912 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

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
    t1 = (v2961 ^ v2959)
    t2 = (v2963 * v2959)
    t3 = (v2974 >> 0x3c)
    t4 = (v2983 >> 0x20)
    t5 = (v2985 >> (zext<64>(extract<7:0>(v2976)) & 0x3f))
    t6 = (v2992 ^ v2970)
    t7 = (v3009 * v2959)
    t8 = (v3022 ^ v3020)
    t9 = (v3024 * v3020)
   t10 = (v3035 >> 0x3c)
   t11 = (v3044 >> 0x20)
   t12 = (v3046 >> (zext<64>(extract<7:0>(v3037)) & 0x3f))
   t13 = (v3053 ^ v3031)
   t14 = (v3060 * v3020)
   t15 = (v3067 ^ v3016)
   t16 = (v3078 + v3071)
   t17 = (v3090 ^ v3088)
   t18 = (v3092 * v3088)
   t19 = (v3103 >> 0x3c)
   t20 = (v3112 >> 0x20)
   t21 = (v3114 >> (zext<64>(extract<7:0>(v3105)) & 0x3f))
   t22 = (v3121 ^ v3099)
   t23 = (v3128 * v3088)
   t24 = (v3135 ^ v3016)
   t25 = (v3148 ^ v3146)
   t26 = (v3150 * v3146)
   t27 = (v3161 >> 0x3c)
   t28 = (v3170 >> 0x20)
   t29 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
   t30 = (v3186 ^ v3139)
   t31 = (v3179 ^ v3157)
   t32 = (v3195 * v3146)
   t33 = (v3202 ^ v3016)
   t34 = (v3213 ^ v3206)
   t35 = (v3215 | v3188)
   t36 = concat(0x0, ((v3234 == 1) ? 0x1 : 0x0))
   t37 = (v2821 ^ v3238)
   t38 = (v3240 * v3238)
   t39 = (v3251 >> 0x3c)
   t40 = (v3260 >> 0x20)
   t41 = (v3262 >> (zext<64>(extract<7:0>(v3253)) & 0x3f))
   t42 = (v3269 ^ v3247)
   t43 = (v3371 * v3238)
   t44 = (v3378 ^ v3016)
   t45 = concat(0x0, ((v3397 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3403)
   t47 = (v3404 * v3080)
   t48 = (v3356 + v3415)
   t49 = (v3811 - v3585)
   t50 = (v3824 + 0x584db)
   t51 = (v4032 - v4039)
   t52 = (v4053 ^ v4049)
   t53 = (v4055 * v4049)
   t54 = (v4066 >> 0x3c)
   t55 = (v4075 >> 0x20)
   t56 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t57 = (v4091 + v4041)
   t58 = (v4084 ^ v4062)
   t59 = (v4101 * v4049)
   t60 = (v4114 ^ v4112)
   t61 = (v4116 * v4112)
   t62 = (v4127 >> 0x3c)
   t63 = (v4136 >> 0x20)
   t64 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t65 = (v4145 ^ v4123)
   t66 = (v4152 * v4112)
   t67 = (v4159 ^ v4108)
   t68 = (v4170 ^ v4163)
   t69 = (v4194 ^ v4192)
   t70 = (v4196 * v4192)
   t71 = (v4207 >> 0x3c)
   t72 = (v4216 >> 0x20)
   t73 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t74 = (v4225 ^ v4203)
   t75 = (v4232 * v4192)
   t76 = (v4239 ^ v4108)
   t77 = (v4252 ^ v4250)
   t78 = (v4254 * v4250)
   t79 = (v4265 >> 0x3c)
   t80 = (v4274 >> 0x20)
   t81 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t82 = (v4290 ^ v4243)
   t83 = (v4283 ^ v4261)
   t84 = (v4310 * v4250)
   t85 = (v4317 ^ v4108)
   t86 = (v4328 ^ v4321)
   t87 = (v4384 - v4376)
   t88 = (v4411 | v4179)
   t89 = (v4413 | v4330)
   t90 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t91 = (v4438 ^ v4436)
   t92 = (v4440 * v4436)
   t93 = (v4451 >> 0x3c)
   t94 = (v4460 >> 0x20)
   t95 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
   t96 = (v4469 ^ v4447)
   t97 = (v4502 * v4436)
   t98 = (v4509 ^ v4108)
   t99 = (v4513 - v4376)
  t100 = (v4536 + v4528)
  t101 = (v4575 ^ v4571)
  t102 = (v4577 * v4571)
  t103 = (v4588 >> 0x3c)
  t104 = (v4597 >> 0x20)
  t105 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
  t106 = (v4613 - v4563)
  t107 = (v4606 ^ v4584)
  t108 = (v4623 * v4571)
  t109 = (v4636 ^ v4634)
  t110 = (v4638 * v4634)
  t111 = (v4649 >> 0x3c)
  t112 = (v4658 >> 0x20)
  t113 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
  t114 = (v4667 ^ v4645)
  t115 = (v4674 * v4634)
  t116 = (v4681 ^ v4630)
  t117 = (v4694 ^ v4692)
  t118 = (v4696 * v4692)
  t119 = (v4707 >> 0x3c)
  t120 = (v4716 >> 0x20)
  t121 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
  t122 = (v4732 ^ v4685)
  t123 = (v4725 ^ v4703)
  t124 = (v4741 * v4692)
  t125 = (v4748 ^ v4630)
  t126 = (v4759 ^ v4752)
  t127 = (v4761 | v4734)
  t128 = concat(extract<63:8>(v4796), ((v4801 == 1) ? 0x1 : 0x0))
  t129 = (v4807 ^ v4805)
  t130 = (v4811 * v4805)
  t131 = (v4822 >> 0x3c)
  t132 = (v4831 >> 0x20)
  t133 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
  t134 = (v4840 ^ v4818)
  t135 = (v4864 * v4805)
  t136 = concat(extract<63:8>(v4796), 0x0)
  t137 = (v4871 ^ v4630)
  t138 = concat(0x0, ((v4904 == 1) ? 0x1 : 0x0))
  t139 = (v4809 ^ v4917)
  t140 = (v4919 * v4917)
  t141 = (v4930 >> 0x3c)
  t142 = (v4939 >> 0x20)
  t143 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
  t144 = (v4948 ^ v4926)
  t145 = (v4955 * v4917)
  t146 = (v4962 ^ v4630)
  t147 = (v4966 - v3585)
  t148 = (v5025 + v5017)
  t149 = (v5061 + v5053)
  t150 = (v4330 | v4172)
  t151 = (v5098 - v5096)
  t152 = (v5083 | v4292)
  t153 = concat(0x0, ((v5131 == 0) ? 0x1 : 0x0))
  t154 = concat(0x0, (((v5131 == 0) ? 0x1 : 0x0) | 0x1))
  t155 = concat(0x0, ((((v5131 == 0) ? 0x1 : 0x0) | 0x1) & 0xe5))
  t156 = zext<?>(v5150)
  t157 = (v5160 * v5153)
  t158 = (v5162 + v5096)
  t159 = zext<?>(v5178)
  t160 = (v5183 | v5181)
  t161 = -(v5185)
  t162 = (v5192 + v5179)
  t163 = (v5200 + 0x1fff)
  t164 = (v5179 + v5181)
  t165 = concat(0x0, ((v5233 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v5262)
  t167 = (v5282 & v5208)
  t168 = (v5263 << 0x23)
  t169 = (v5284 | v5291)
  t170 = -(v5096)
  t171 = (v5309 * v5153)
  t172 = (v5317 + v5096)
  t173 = (v5331 - v5298)
  t174 = (v5333 * v5153)
  t175 = (v5341 + v5298)
  t176 = (v5375 - v5366)
  t177 = (v5385 + v5377)
  t178 = (v5387 * v5153)
  t179 = (v5397 + v5405)
  t180 = (v5373 >> 0x3)
  t181 = (v5483 - v5481)
  t182 = (v5485 * v5153)
  t183 = (v5493 + v5481)
  t184 = (v5567 - v3585)
  t185 = (v5589 + v5581)
  t186 = (v5605 + v5603)
  t187 = (v5623 + v5615)
  t188 = (v5746 + v5075)
  t189 = zext<?>(v5860)
  t190 = zext<?>(v5921)
  t191 = zext<?>(v6012)
  t192 = zext<?>(v6073)
  t193 = zext<?>(v6104)
  t194 = zext<?>(v6135)
  t195 = zext<?>(v6316)
  t196 = zext<?>(v6407)
  t197 = zext<?>(v6468)
  t198 = zext<?>(v6559)
  t199 = (v6612 + v6610)
  t200 = (v6633 + v6610)
  t201 = (v6614 + 0x140003dc3)
  t202 = (v6662 + v6654)
  t203 = (v6700 ^ v6698)
  t204 = concat(extract<63:8>(v6635), (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))
  t206 = concat(0xd2dfd5683baf2d, ((v6761 == 1) ? 0x1 : 0x0))
  t207 = concat(0xd2dfd5683baf2d, (((v6761 == 1) ? 0x1 : 0x0) | (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0)))
  t208 = zext<?>(v6781)
  t209 = (v6816 - v6702)
  t210 = (v6826 + v6818)
  t211 = (v6828 * v6782)
  t212 = (v6702 + v6696)
  t213 = (v6840 + v6836)
  t214 = (v6856 ^ v6698)
  t215 = (v6867 ^ v6865)
  t216 = (v6869 * v6865)
  t217 = (v6880 >> 0x3c)
  t218 = (v6889 >> 0x20)
  t219 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t220 = (v6905 + v6858)
  t221 = (v6898 ^ v6876)
  t222 = (v6915 * v6865)
  t223 = (v6928 ^ v6926)
  t224 = (v6930 * v6926)
  t225 = (v6941 >> 0x3c)
  t226 = (v6950 >> 0x20)
  t227 = (v6952 >> (zext<64>(extract<7:0>(v6943)) & 0x3f))
  t228 = (v6959 ^ v6937)
  t229 = (v6966 * v6926)
  t230 = (v6973 ^ v6922)
  t231 = (v6984 + v6977)
  t232 = (v6996 ^ v6994)
  t233 = (v6998 * v6994)
  t234 = (v7009 >> 0x3c)
  t235 = (v7018 >> 0x20)
  t236 = (v7020 >> (zext<64>(extract<7:0>(v7011)) & 0x3f))
  t237 = (v7027 ^ v7005)
  t238 = (v7034 * v6994)
  t239 = (v7041 ^ v6922)
  t240 = (v7054 ^ v7052)
  t241 = (v7056 * v7052)
  t242 = (v7067 >> 0x3c)
  t243 = (v7076 >> 0x20)
  t244 = (v7078 >> (zext<64>(extract<7:0>(v7069)) & 0x3f))
  t245 = (v7092 ^ v7045)
  t246 = (v7085 ^ v7063)
  t247 = (v7101 * v7052)
  t248 = (v7108 ^ v6922)
  t249 = (v7119 ^ v7112)
  t250 = (v7121 | v7094)
  t251 = concat(0x0, ((v7140 == 1) ? 0x1 : 0x0))
  t252 = (v6725 ^ v7144)
  t253 = (v7146 * v7144)
  t254 = (v7157 >> 0x3c)
  t255 = (v7166 >> 0x20)
  t256 = (v7168 >> (zext<64>(extract<7:0>(v7159)) & 0x3f))
  t257 = (v7175 ^ v7153)
  t258 = (v7277 * v7144)
  t259 = (v7284 ^ v6922)
  t260 = concat(0x0, ((v7303 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v7309)
  t262 = (v7310 * v6986)
  t263 = (v7323 ^ v6698)
  t264 = (v7332 - v7325)
  t265 = (v7342 + v7334)
  t266 = (v7344 * v7352)
  t267 = (v7325 + v7358)
  t268 = (v7360 + v7354)
  t269 = (v7376 ^ v6698)
  t270 = (v6808 - v7378)
  t271 = (v7393 + v7385)
  t272 = (v7395 * v7352)
  t273 = (v7378 + v7358)
  t274 = (v7407 + v7403)
  t275 = (v7434 ^ v6698)
  t276 = (v7445 + v7436)
  t277 = (v7262 + v7321)
  t278 = concat(0x0, (((~(v7504) & ~(v7508)) == 1) ? 0x1 : 0x0))
  t279 = (v7514 ^ v7512)
  t280 = (v7516 * v7512)
  t281 = (v7527 >> 0x3c)
  t282 = (v7536 >> 0x20)
  t283 = (v7538 >> (zext<64>(extract<7:0>(v7529)) & 0x3f))
  t284 = (v7545 ^ v7523)
  t285 = (v7561 ^ v7559)
  t286 = (v7563 * v7559)
  t287 = (v7574 >> 0x3c)
  t288 = (v7583 >> 0x20)
  t289 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t290 = (v7552 * v7512)
  t291 = (v7592 ^ v7570)
  t292 = (v7603 * v7559)
  t293 = (v7599 ^ v7610)
  t294 = (v7623 ^ v7621)
  t295 = (v7625 * v7621)
  t296 = (v7636 >> 0x3c)
  t297 = (v7645 >> 0x20)
  t298 = (v7647 >> (zext<64>(extract<7:0>(v7638)) & 0x3f))
  t299 = (v7661 ^ v7614)
  t300 = (v7654 ^ v7632)
  t301 = (v7670 * v7621)
  t302 = (v7677 ^ v7610)
  t303 = (v7688 ^ v7681)
  t304 = zext<?>(v7697)
  t305 = zext<?>(v7700)
  t306 = (v7719 - v7491)
  t307 = (v7732 + 0x584db)
  t308 = (v7740 * v7701)
  t309 = (v7690 | v7663)
  t310 = concat(0x0, ((v7770 == 1) ? 0x1 : 0x0))
  t311 = (v7787 ^ v7774)
  t312 = (v7789 * v7774)
  t313 = (v7800 >> 0x3c)
  t314 = (v7809 >> 0x20)
  t315 = (v7811 >> (zext<64>(extract<7:0>(v7802)) & 0x3f))
  t316 = (v7818 ^ v7796)
  t317 = (v7825 * v7774)
  t318 = concat(0x0, ((((~(v7504) & ~(v7508)) == 1) ? 0x1 : 0x0) & ((v7770 == 1) ? 0x1 : 0x0)))
  t319 = (v7832 ^ v7610)
  t320 = concat(0x0, ((v7865 == 1) ? 0x1 : 0x0))
  t321 = (v7871 ^ v7869)
  t322 = (v7873 * v7869)
  t323 = (v7884 >> 0x3c)
  t324 = (v7893 >> 0x20)
  t325 = (v7895 >> (zext<64>(extract<7:0>(v7886)) & 0x3f))
  t326 = zext<?>(v7910)
  t327 = zext<?>(v7913)
  t328 = (v7902 ^ v7880)
  t329 = (v7932 * v7869)
  t330 = (v7939 ^ v7610)
  t331 = (v7491 + v7752)
  t332 = (v7943 - v7950)
  t333 = (v7964 ^ v7960)
  t334 = (v7966 * v7960)
  t335 = (v7977 >> 0x3c)
  t336 = (v7986 >> 0x20)
  t337 = (v7988 >> (zext<64>(extract<7:0>(v7979)) & 0x3f))
  t338 = (v8002 + v7952)
  t339 = (v7995 ^ v7973)
  t340 = (v8012 * v7960)
  t341 = (v8025 ^ v8023)
  t342 = (v8027 * v8023)
  t343 = (v8038 >> 0x3c)
  t344 = (v8047 >> 0x20)
  t345 = (v8049 >> (zext<64>(extract<7:0>(v8040)) & 0x3f))
  t346 = (v8056 ^ v8034)
  t347 = (v8063 * v8023)
  t348 = (v8070 ^ v8019)
  t349 = (v8081 ^ v8074)
  t350 = (v8105 ^ v8103)
  t351 = (v8107 * v8103)
  t352 = (v8118 >> 0x3c)
  t353 = (v8127 >> 0x20)
  t354 = (v8129 >> (zext<64>(extract<7:0>(v8120)) & 0x3f))
  t355 = (v8136 ^ v8114)
  t356 = (v8143 * v8103)
  t357 = (v8150 ^ v8019)
  t358 = (v8163 ^ v8161)
  t359 = (v8165 * v8161)
  t360 = (v8176 >> 0x3c)
  t361 = (v8185 >> 0x20)
  t362 = (v8187 >> (zext<64>(extract<7:0>(v8178)) & 0x3f))
  t363 = (v8201 ^ v8154)
  t364 = (v8194 ^ v8172)
  t365 = (v8221 * v8161)
  t366 = (v8228 ^ v8019)
  t367 = (v8239 ^ v8232)
  t368 = (v8004 * v7914)
  t369 = zext<?>(v8276)
  t370 = concat(extract<63:8>(v8277), (extract<7:0>(v8263) & (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0)))
  t371 = (v7950 + v8248)
  t372 = (v8296 - v8288)
  t373 = zext<?>(v8307)
  t374 = (v8298 * v8308)
  t375 = (v8325 | v8090)
  t376 = (v8327 | v8241)
  t377 = concat(0x0, ((v8346 == 1) ? 0x1 : 0x0))
  t378 = (v8352 ^ v8350)
  t379 = (v8354 * v8350)
  t380 = (v8365 >> 0x3c)
  t381 = (v8374 >> 0x20)
  t382 = (v8376 >> (zext<64>(extract<7:0>(v8367)) & 0x3f))
  t383 = zext<?>(v8398)
  t384 = (v8383 ^ v8361)
  t385 = (v8417 * v8350)
  t386 = (v8424 ^ v8019)
  t387 = (v8428 - v8288)
  t388 = (v8435 - v8321)
  t389 = (v8451 + v8443)
  t390 = (v8453 * v8399)
  t391 = (v8321 + v8461)
  t392 = (v8288 + v8465)
  t393 = (v8490 ^ v8486)
  t394 = (v8492 * v8486)
  t395 = (v8503 >> 0x3c)
  t396 = (v8512 >> 0x20)
  t397 = (v8514 >> (zext<64>(extract<7:0>(v8505)) & 0x3f))
  t398 = (v8528 - v8478)
  t399 = (v8521 ^ v8499)
  t400 = (v8538 * v8486)
  t401 = (v8551 ^ v8549)
  t402 = (v8553 * v8549)
  t403 = (v8564 >> 0x3c)
  t404 = (v8573 >> 0x20)
  t405 = (v8575 >> (zext<64>(extract<7:0>(v8566)) & 0x3f))
  t406 = (v8582 ^ v8560)
  t407 = (v8589 * v8549)
  t408 = (v8596 ^ v8545)
  t409 = (v8609 ^ v8607)
  t410 = (v8611 * v8607)
  t411 = (v8622 >> 0x3c)
  t412 = (v8631 >> 0x20)
  t413 = (v8633 >> (zext<64>(extract<7:0>(v8624)) & 0x3f))
  t414 = (v8647 ^ v8600)
  t415 = (v8640 ^ v8618)
  t416 = (v8656 * v8607)
  t417 = (v8663 ^ v8545)
  t418 = (v8674 ^ v8667)
  t419 = zext<?>(v8683)
  t420 = concat(extract<63:8>(v8263), (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
  t421 = concat(extract<63:8>(v8684), (extract<7:0>(v8263) & (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0)))
  t422 = zext<?>(v8696)
  t423 = (v8530 * v8697)
  t424 = (v8676 | v8649)
  t425 = concat(extract<63:8>(v8714), ((v8719 == 1) ? 0x1 : 0x0))
  t426 = (v8725 ^ v8723)
  t427 = (v8729 * v8723)
  t428 = (v8740 >> 0x3c)
  t429 = (v8749 >> 0x20)
  t430 = (v8751 >> (zext<64>(extract<7:0>(v8742)) & 0x3f))
  t431 = (v8758 ^ v8736)
  t432 = (v8782 * v8723)
  t433 = concat(extract<63:8>(v8714), (((v8719 == 1) ? 0x1 : 0x0) & (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0)))
  t434 = (v8789 ^ v8545)
  t435 = concat(0x0, ((v8822 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v8827)
  t437 = zext<?>(v8830)
  t438 = (v8727 ^ v8838)
  t439 = (v8840 * v8838)
  t440 = (v8851 >> 0x3c)
  t441 = (v8860 >> 0x20)
  t442 = (v8862 >> (zext<64>(extract<7:0>(v8853)) & 0x3f))
  t443 = (v8869 ^ v8847)
  t444 = (v8876 * v8838)
  t445 = (v8883 ^ v8545)
  t446 = (v8894 + v7748)
  t447 = (v8887 - v7491)
  t448 = (v8912 - v8896)
  t449 = (v8914 - v8321)
  t450 = (v8922 - v8461)
  t451 = (v8930 - v8710)
  t452 = (v8946 + v8938)
  t453 = (v8956 + v7472)
  t454 = (v8958 + v8465)
  t455 = (v8966 + v8710)
  t456 = (v8982 + v8974)
  t457 = (v8948 * v8831)
  t458 = (v8984 + v8992)
  t459 = (v8241 | v8083)
  t460 = zext<?>(v9013)
  t461 = concat(extract<63:8>(v9014), ~(extract<7:0>(v9011)))
  t462 = (v9020 - v9018)
  t463 = (v9030 | v8697)
  t464 = concat(extract<63:8>(v8321), ((v6761 == 1) ? 0x1 : 0x0))
  t465 = concat(extract<63:8>(v9014), (~(extract<7:0>(v9011)) | ((v6761 == 1) ? 0x1 : 0x0)))
  t466 = (v9004 | v8203)
  t467 = concat(extract<63:8>(v8896), ((v9053 == 0) ? 0x1 : 0x0))
  t468 = concat(extract<63:8>(v8896), (((v9053 == 0) ? 0x1 : 0x0) | ((v6761 == 1) ? 0x1 : 0x0)))
  t469 = concat(extract<63:8>(v8896), ((((v9053 == 0) ? 0x1 : 0x0) | ((v6761 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v9011)) | ((v6761 == 1) ? 0x1 : 0x0))))
  t470 = zext<?>(v9072)
  t471 = (v9073 | v9032)
  t472 = (v9082 * v9075)
  t473 = (v9084 + v9018)
  t474 = zext<?>(v9100)
  t475 = (v9105 | v9103)
  t476 = -(v9107)
  t477 = (v9114 + v9101)
  t478 = (v9122 + 0x1fff)
  t479 = (v9101 + v9103)
  t480 = concat(0x0, ((v9155 == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v9184)
  t482 = (v9204 & v9130)
  t483 = (v9185 << 0x23)
  t484 = (v9206 | v9213)
  t485 = (v9227 - v9018)
  t486 = (v9231 * v9075)
  t487 = (v9239 + v9018)
  t488 = (v9253 - v9220)
  t489 = (v9255 * v9075)
  t490 = (v9263 + v9220)
  t491 = (v9286 ^ v9011)
  t492 = (v9297 - v9288)
  t493 = (v9307 + v9299)
  t494 = (v9317 + v9288)
  t495 = (v9309 * v9075)
  t496 = (v9319 + v9327)
  t497 = (v9361 ^ v9011)
  t498 = (v9370 ^ v9011)
  t499 = zext<?>(v9379)
  t500 = concat(extract<63:8>(v9380), (extract<7:0>(v9011) ^ 0x19))
  t501 = concat(extract<63:8>(v9380), ((extract<7:0>(v9011) ^ 0x19) + 0x81))
  t502 = (v9295 >> (zext<64>(((extract<7:0>(v9011) ^ 0x19) + 0x81)) & 0x3f))
  t503 = (v9406 - v9404)
  t504 = (v9408 * v9075)
  t505 = (v9416 + v9404)
  t506 = (v9372 - v9363)
  t507 = (v9447 + v9439)
  t508 = (v9457 + v9363)
  t509 = (v9449 * v9032)
  t510 = (v9459 + v9467)
  t511 = (v9490 - v7491)
  t512 = (v9492 * v8697)
  t513 = (v8904 - v9500)
  t514 = (v9512 + v9504)
  t515 = (v9514 * v8831)
  t516 = (v9528 + v9526)
  t517 = (v9530 + v9500)
  t518 = (v9546 + v9538)
  t519 = (v9548 + v9522)
  t520 = (v9575 | v7701)
  t521 = (v9584 | v8308)
  t522 = (v9593 * v9577)
  t523 = (v9577 * v9599)
  t524 = (v9605 + v9601)
  t525 = (v9607 * v9586)
  t526 = (v9601 - v9615)
  t527 = (v9629 + v9627)
  t528 = (v9631 * v9032)
  t529 = (v9595 + v9526)
  t530 = (v9643 + v9615)
  t531 = (v9651 + v9639)
  t532 = (v9667 + v9659)
  t533 = (v9669 + v8996)
  t534 = extract<63:56>(v2048)
  t535 = extract<55:48>(v2048)
  t536 = extract<47:40>(v2048)
  t537 = extract<39:32>(v2048)
  t538 = extract<31:24>(v2048)
  t539 = extract<23:16>(v2048)
  t540 = extract<15:8>(v2048)
  t541 = extract<63:56>(v2050)
  t542 = extract<55:48>(v2050)
  t543 = extract<47:40>(v2050)
  t544 = extract<39:32>(v2050)
  t545 = extract<31:24>(v2050)
  t546 = extract<23:16>(v2050)
  t547 = extract<15:8>(v2050)
  t548 = extract<63:56>(v2054)
  t549 = extract<55:48>(v2054)
  t550 = extract<47:40>(v2054)
  t551 = extract<39:32>(v2054)
  t552 = extract<31:24>(v2054)
  t553 = extract<23:16>(v2054)
  t554 = extract<15:8>(v2054)
  t555 = extract<63:56>(v2058)
  t556 = extract<55:48>(v2058)
  t557 = extract<47:40>(v2058)
  t558 = extract<39:32>(v2058)
  t559 = extract<31:24>(v2058)
  t560 = extract<23:16>(v2058)
  t561 = extract<15:8>(v2058)
  t562 = extract<63:56>(v2056)
  t563 = extract<55:48>(v2056)
  t564 = extract<47:40>(v2056)
  t565 = extract<39:32>(v2056)
  t566 = extract<31:24>(v2056)
  t567 = extract<23:16>(v2056)
  t568 = extract<15:8>(v2056)
  t569 = extract<63:56>(v2051)
  t570 = extract<55:48>(v2051)
  t571 = extract<47:40>(v2051)
  t572 = extract<39:32>(v2051)
  t573 = extract<31:24>(v2051)
  t574 = extract<23:16>(v2051)
  t575 = extract<15:8>(v2051)
  t576 = extract<63:56>(v2053)
  t577 = extract<55:48>(v2053)
  t578 = extract<47:40>(v2053)
  t579 = extract<39:32>(v2053)
  t580 = extract<31:24>(v2053)
  t581 = extract<23:16>(v2053)
  t582 = extract<15:8>(v2053)
  t583 = extract<63:56>(v2055)
  t584 = extract<55:48>(v2055)
  t585 = extract<47:40>(v2055)
  t586 = extract<39:32>(v2055)
  t587 = extract<31:24>(v2055)
  t588 = extract<23:16>(v2055)
  t589 = extract<15:8>(v2055)
  t590 = extract<63:56>(v2057)
  t591 = extract<55:48>(v2057)
  t592 = extract<47:40>(v2057)
  t593 = extract<39:32>(v2057)
  t594 = extract<31:24>(v2057)
  t595 = extract<23:16>(v2057)
  t596 = extract<15:8>(v2057)
  t597 = extract<63:56>(v2403)
  t598 = extract<55:48>(v2403)
  t599 = extract<47:40>(v2403)
  t600 = extract<39:32>(v2403)
  t601 = extract<31:24>(v2403)
  t602 = extract<23:16>(v2403)
  t603 = extract<15:8>(v2403)
  t604 = extract<63:56>(v2059)
  t605 = extract<55:48>(v2059)
  t606 = extract<47:40>(v2059)
  t607 = extract<39:32>(v2059)
  t608 = extract<31:24>(v2059)
  t609 = extract<23:16>(v2059)
  t610 = extract<15:8>(v2059)
  t611 = extract<63:56>(v2049)
  t612 = extract<55:48>(v2049)
  t613 = extract<47:40>(v2049)
  t614 = extract<39:32>(v2049)
  t615 = extract<31:24>(v2049)
  t616 = extract<23:16>(v2049)
  t617 = extract<15:8>(v2049)
  t618 = extract<63:56>(v3278)
  t619 = extract<55:48>(v3278)
  t620 = extract<47:40>(v3278)
  t621 = extract<39:32>(v3278)
  t622 = extract<31:24>(v3278)
  t623 = extract<23:16>(v3278)
  t624 = extract<15:8>(v3278)
  t625 = extract<63:56>(v3291)
  t626 = extract<55:48>(v3291)
  t627 = extract<47:40>(v3291)
  t628 = extract<39:32>(v3291)
  t629 = extract<31:24>(v3291)
  t630 = extract<23:16>(v3291)
  t631 = extract<15:8>(v3291)
  t632 = extract<63:56>(v3317)
  t633 = extract<55:48>(v3317)
  t634 = extract<47:40>(v3317)
  t635 = extract<39:32>(v3317)
  t636 = extract<31:24>(v3317)
  t637 = extract<23:16>(v3317)
  t638 = extract<15:8>(v3317)
  t639 = extract<63:56>(v3332)
  t640 = extract<55:48>(v3332)
  t641 = extract<47:40>(v3332)
  t642 = extract<39:32>(v3332)
  t643 = extract<31:24>(v3332)
  t644 = extract<23:16>(v3332)
  t645 = extract<15:8>(v3332)
  t646 = (v3382 - v3389)
  t647 = (extract<31:0>(v3401) & extract<31:0>(v3236))
  t648 = extract<63:56>(v3566)
  t649 = extract<55:48>(v3566)
  t650 = extract<47:40>(v3566)
  t651 = extract<39:32>(v3566)
  t652 = extract<31:24>(v3566)
  t653 = extract<23:16>(v3566)
  t654 = extract<15:8>(v3566)
  t655 = extract<63:56>(v3585)
  t656 = extract<55:48>(v3585)
  t657 = extract<47:40>(v3585)
  t658 = extract<39:32>(v3585)
  t659 = extract<31:24>(v3585)
  t660 = extract<23:16>(v3585)
  t661 = extract<15:8>(v3585)
  t662 = extract<63:56>(v4172)
  t663 = extract<55:48>(v4172)
  t664 = extract<47:40>(v4172)
  t665 = extract<39:32>(v4172)
  t666 = extract<31:24>(v4172)
  t667 = extract<23:16>(v4172)
  t668 = extract<15:8>(v4172)
  t669 = extract<63:56>(v4292)
  t670 = extract<55:48>(v4292)
  t671 = extract<47:40>(v4292)
  t672 = extract<39:32>(v4292)
  t673 = extract<31:24>(v4292)
  t674 = extract<23:16>(v4292)
  t675 = extract<15:8>(v4292)
  t676 = (v4882 - v4889)
  t677 = ((((v5131 == 0) ? 0x1 : 0x0) | 0x1) & 0xe5)
  t678 = zext<?>(v5149)
  t679 = extract<31:0>(v5176)
  t680 = (v5216 - v5181)
  t681 = (v5216 - v5208)
  t682 = extract<63:56>(v5075)
  t683 = extract<55:48>(v5075)
  t684 = extract<47:40>(v5075)
  t685 = extract<39:32>(v5075)
  t686 = extract<31:24>(v5075)
  t687 = extract<23:16>(v5075)
  t688 = extract<15:8>(v5075)
  t689 = (extract<31:0>(v5239) - zext<?>(v5243))
  t690 = extract<63:56>(v5174)
  t691 = extract<55:48>(v5174)
  t692 = extract<47:40>(v5174)
  t693 = extract<39:32>(v5174)
  t694 = extract<31:24>(v5174)
  t695 = extract<23:16>(v5174)
  t696 = extract<15:8>(v5174)
  t697 = extract<63:56>(v5345)
  t698 = extract<55:48>(v5345)
  t699 = extract<47:40>(v5345)
  t700 = extract<39:32>(v5345)
  t701 = extract<31:24>(v5345)
  t702 = extract<23:16>(v5345)
  t703 = extract<15:8>(v5345)
  t704 = extract<63:56>(v5409)
  t705 = extract<55:48>(v5409)
  t706 = extract<47:40>(v5409)
  t707 = extract<39:32>(v5409)
  t708 = extract<31:24>(v5409)
  t709 = extract<23:16>(v5409)
  t710 = extract<15:8>(v5409)
  t711 = extract<63:56>(v5329)
  t712 = extract<55:48>(v5329)
  t713 = extract<47:40>(v5329)
  t714 = extract<39:32>(v5329)
  t715 = extract<31:24>(v5329)
  t716 = extract<23:16>(v5329)
  t717 = extract<15:8>(v5329)
  t718 = extract<63:56>(v5497)
  t719 = extract<55:48>(v5497)
  t720 = extract<47:40>(v5497)
  t721 = extract<39:32>(v5497)
  t722 = extract<31:24>(v5497)
  t723 = extract<23:16>(v5497)
  t724 = extract<15:8>(v5497)
  t725 = extract<63:56>(v5633)
  t726 = extract<55:48>(v5633)
  t727 = extract<47:40>(v5633)
  t728 = extract<39:32>(v5633)
  t729 = extract<31:24>(v5633)
  t730 = extract<23:16>(v5633)
  t731 = extract<15:8>(v5633)
  t732 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5506, v5507, v5508, v5509, v5510, v5511, v5512, v5513)
  t733 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t734 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t735 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t736 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5429, v5430, v5431, v5432, v5433, v5434, v5435, v5436)
  t737 = concat(v5418, v5419, v5420, v5421, v5422, v5423, v5424, v5425, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t738 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t739 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t740 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5354, v5355, v5356, v5357, v5358, v5359, v5360, v5361)
  t741 = concat(v5272, v5273, v5274, v5275, v5276, v5277, v5278, v5279, v5252, v5253, v5254, v5255, v5256, v5257, v5258, v5259)
  t742 = extract<63:56>(v6614)
  t743 = extract<55:48>(v6614)
  t744 = extract<47:40>(v6614)
  t745 = extract<39:32>(v6614)
  t746 = extract<31:24>(v6614)
  t747 = extract<23:16>(v6614)
  t748 = extract<15:8>(v6614)
  t749 = extract<63:56>(v6635)
  t750 = extract<55:48>(v6635)
  t751 = extract<47:40>(v6635)
  t752 = extract<39:32>(v6635)
  t753 = extract<31:24>(v6635)
  t754 = extract<23:16>(v6635)
  t755 = extract<15:8>(v6635)
  t756 = extract<63:56>(v5770)
  t757 = extract<55:48>(v5770)
  t758 = extract<47:40>(v5770)
  t759 = extract<39:32>(v5770)
  t760 = extract<31:24>(v5770)
  t761 = extract<23:16>(v5770)
  t762 = extract<15:8>(v5770)
  t763 = (v6698 - v6709)
  t764 = (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0)
  t765 = (v6698 - v6727)
  t766 = (v6698 - v6757)
  t767 = ((v6761 == 1) ? 0x1 : 0x0)
  t768 = (((v6761 == 1) ? 0x1 : 0x0) | (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
  t769 = zext<?>(v6780)
  t770 = extract<63:56>(v6782)
  t771 = extract<55:48>(v6782)
  t772 = extract<47:40>(v6782)
  t773 = extract<39:32>(v6782)
  t774 = extract<31:24>(v6781)
  t775 = extract<23:16>(v6781)
  t776 = extract<15:8>(v6781)
  t777 = extract<63:56>(v7184)
  t778 = extract<55:48>(v7184)
  t779 = extract<47:40>(v7184)
  t780 = extract<39:32>(v7184)
  t781 = extract<31:24>(v7184)
  t782 = extract<23:16>(v7184)
  t783 = extract<15:8>(v7184)
  t784 = extract<63:56>(v7197)
  t785 = extract<55:48>(v7197)
  t786 = extract<47:40>(v7197)
  t787 = extract<39:32>(v7197)
  t788 = extract<31:24>(v7197)
  t789 = extract<23:16>(v7197)
  t790 = extract<15:8>(v7197)
  t791 = extract<63:56>(v7223)
  t792 = extract<55:48>(v7223)
  t793 = extract<47:40>(v7223)
  t794 = extract<39:32>(v7223)
  t795 = extract<31:24>(v7223)
  t796 = extract<23:16>(v7223)
  t797 = extract<15:8>(v7223)
  t798 = extract<63:56>(v7238)
  t799 = extract<55:48>(v7238)
  t800 = extract<47:40>(v7238)
  t801 = extract<39:32>(v7238)
  t802 = extract<31:24>(v7238)
  t803 = extract<23:16>(v7238)
  t804 = extract<15:8>(v7238)
  t805 = extract<63:56>(v6907)
  t806 = extract<55:48>(v6907)
  t807 = extract<47:40>(v6907)
  t808 = extract<39:32>(v6907)
  t809 = extract<31:24>(v6907)
  t810 = extract<23:16>(v6907)
  t811 = extract<15:8>(v6907)
  t812 = (v7288 - v7295)
  t813 = (extract<31:0>(v7307) & extract<31:0>(v7142))
  t814 = extract<63:56>(v7415)
  t815 = extract<55:48>(v7415)
  t816 = extract<47:40>(v7415)
  t817 = extract<39:32>(v7415)
  t818 = extract<31:24>(v7415)
  t819 = extract<23:16>(v7415)
  t820 = extract<15:8>(v7415)
  t821 = extract<63:56>(v7453)
  t822 = extract<55:48>(v7453)
  t823 = extract<47:40>(v7453)
  t824 = extract<39:32>(v7453)
  t825 = extract<31:24>(v7453)
  t826 = extract<23:16>(v7453)
  t827 = extract<15:8>(v7453)
  t828 = extract<63:56>(v7472)
  t829 = extract<55:48>(v7472)
  t830 = extract<47:40>(v7472)
  t831 = extract<39:32>(v7472)
  t832 = extract<31:24>(v7472)
  t833 = extract<23:16>(v7472)
  t834 = extract<15:8>(v7472)
  t835 = (v6698 - v7493)
  t836 = extract<31:0>(v6698)
  t837 = (v7697 & extract<31:0>(v7510))
  t838 = extract<63:56>(v7701)
  t839 = extract<55:48>(v7701)
  t840 = extract<47:40>(v7701)
  t841 = extract<39:32>(v7701)
  t842 = extract<31:24>(v7700)
  t843 = extract<23:16>(v7700)
  t844 = extract<15:8>(v7700)
  t845 = extract<63:56>(v7491)
  t846 = extract<55:48>(v7491)
  t847 = extract<47:40>(v7491)
  t848 = extract<39:32>(v7491)
  t849 = extract<31:24>(v7491)
  t850 = extract<23:16>(v7491)
  t851 = extract<15:8>(v7491)
  t852 = extract<63:56>(v7748)
  t853 = extract<55:48>(v7748)
  t854 = extract<47:40>(v7748)
  t855 = extract<39:32>(v7748)
  t856 = extract<31:24>(v7748)
  t857 = extract<23:16>(v7748)
  t858 = extract<15:8>(v7748)
  t859 = extract<63:56>(v7236)
  t860 = extract<55:48>(v7236)
  t861 = extract<47:40>(v7236)
  t862 = extract<39:32>(v7236)
  t863 = extract<31:24>(v7236)
  t864 = extract<23:16>(v7236)
  t865 = extract<15:8>(v7236)
  t866 = (v7843 - v7850)
  t867 = ((((~(v7504) & ~(v7508)) == 1) ? 0x1 : 0x0) & ((v7770 == 1) ? 0x1 : 0x0))
  t868 = zext<?>(v7909)
  t869 = (extract<31:0>(v7867) & v7910)
  t870 = extract<63:56>(v7914)
  t871 = extract<55:48>(v7914)
  t872 = extract<47:40>(v7914)
  t873 = extract<39:32>(v7914)
  t874 = extract<31:24>(v7913)
  t875 = extract<23:16>(v7913)
  t876 = extract<15:8>(v7913)
  t877 = extract<63:56>(v8083)
  t878 = extract<55:48>(v8083)
  t879 = extract<47:40>(v8083)
  t880 = extract<39:32>(v8083)
  t881 = extract<31:24>(v8083)
  t882 = extract<23:16>(v8083)
  t883 = extract<15:8>(v8083)
  t884 = extract<63:56>(v8203)
  t885 = extract<55:48>(v8203)
  t886 = extract<47:40>(v8203)
  t887 = extract<39:32>(v8203)
  t888 = extract<31:24>(v8203)
  t889 = extract<23:16>(v8203)
  t890 = extract<15:8>(v8203)
  t891 = extract<63:56>(v8248)
  t892 = extract<55:48>(v8248)
  t893 = extract<47:40>(v8248)
  t894 = extract<39:32>(v8248)
  t895 = extract<31:24>(v8248)
  t896 = extract<23:16>(v8248)
  t897 = extract<15:8>(v8248)
  t898 = extract<63:56>(v6698)
  t899 = extract<55:48>(v6698)
  t900 = extract<47:40>(v6698)
  t901 = extract<39:32>(v6698)
  t902 = extract<31:24>(v6698)
  t903 = extract<23:16>(v6698)
  t904 = extract<15:8>(v6698)
  t905 = extract<31:0>(v8263)
  t906 = (extract<7:0>(v8263) & (((~(v6738) & ~(v6742)) == 1) ? 0x1 : 0x0))
  t907 = zext<?>(v8306)
  t908 = extract<63:56>(v8308)
  t909 = extract<55:48>(v8308)
  t910 = extract<47:40>(v8308)
  t911 = extract<39:32>(v8308)
  t912 = extract<31:24>(v8307)
  t913 = extract<23:16>(v8307)
  t914 = extract<15:8>(v8307)
  t915 = (extract<31:0>(v8396) & extract<31:0>(v8348))
  t916 = extract<63:56>(v8399)
  t917 = extract<55:48>(v8399)
  t918 = extract<47:40>(v8399)
  t919 = extract<39:32>(v8399)
  t920 = extract<31:24>(v8398)
  t921 = extract<23:16>(v8398)
  t922 = extract<15:8>(v8398)
  t923 = extract<63:56>(v8465)
  t924 = extract<55:48>(v8465)
  t925 = extract<47:40>(v8465)
  t926 = extract<39:32>(v8465)
  t927 = extract<31:24>(v8465)
  t928 = extract<23:16>(v8465)
  t929 = extract<15:8>(v8465)
  t930 = (extract<7:0>(v8263) & (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
  t931 = zext<?>(v8695)
  t932 = extract<63:56>(v8697)
  t933 = extract<55:48>(v8697)
  t934 = extract<47:40>(v8697)
  t935 = extract<39:32>(v8697)
  t936 = extract<31:24>(v8696)
  t937 = extract<23:16>(v8696)
  t938 = extract<15:8>(v8696)
  t939 = extract<63:56>(v8769)
  t940 = extract<55:48>(v8769)
  t941 = extract<47:40>(v8769)
  t942 = extract<39:32>(v8769)
  t943 = extract<31:24>(v8769)
  t944 = extract<23:16>(v8769)
  t945 = extract<15:8>(v8769)
  t946 = (v8800 - v8807)
  t947 = (((v8719 == 1) ? 0x1 : 0x0) & (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
  t948 = zext<?>(v8826)
  t949 = (extract<31:0>(v8824) & v8827)
  t950 = extract<31:0>(v9011)
  t951 = ((((v9053 == 0) ? 0x1 : 0x0) | ((v6761 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v9011)) | ((v6761 == 1) ? 0x1 : 0x0)))
  t952 = zext<?>(v9071)
  t953 = extract<31:0>(v9098)
  t954 = (v9138 - v9103)
  t955 = (v9138 - v9130)
  t956 = extract<63:56>(v8996)
  t957 = extract<55:48>(v8996)
  t958 = extract<47:40>(v8996)
  t959 = extract<39:32>(v8996)
  t960 = extract<31:24>(v8996)
  t961 = extract<23:16>(v8996)
  t962 = extract<15:8>(v8996)
  t963 = (extract<31:0>(v9161) - zext<?>(v9165))
  t964 = extract<63:56>(v9096)
  t965 = extract<55:48>(v9096)
  t966 = extract<47:40>(v9096)
  t967 = extract<39:32>(v9096)
  t968 = extract<31:24>(v9096)
  t969 = extract<23:16>(v9096)
  t970 = extract<15:8>(v9096)
  t971 = extract<63:56>(v9267)
  t972 = extract<55:48>(v9267)
  t973 = extract<47:40>(v9267)
  t974 = extract<39:32>(v9267)
  t975 = extract<31:24>(v9267)
  t976 = extract<23:16>(v9267)
  t977 = extract<15:8>(v9267)
  t978 = extract<63:56>(v9331)
  t979 = extract<55:48>(v9331)
  t980 = extract<47:40>(v9331)
  t981 = extract<39:32>(v9331)
  t982 = extract<31:24>(v9331)
  t983 = extract<23:16>(v9331)
  t984 = extract<15:8>(v9331)
  t985 = extract<63:56>(v9251)
  t986 = extract<55:48>(v9251)
  t987 = extract<47:40>(v9251)
  t988 = extract<39:32>(v9251)
  t989 = extract<31:24>(v9251)
  t990 = extract<23:16>(v9251)
  t991 = extract<15:8>(v9251)
  t992 = extract<63:56>(v9420)
  t993 = extract<55:48>(v9420)
  t994 = extract<47:40>(v9420)
  t995 = extract<39:32>(v9420)
  t996 = extract<31:24>(v9420)
  t997 = extract<23:16>(v9420)
  t998 = extract<15:8>(v9420)
  t999 = extract<63:56>(v9471)
  t1000 = extract<55:48>(v9471)
  t1001 = extract<47:40>(v9471)
  t1002 = extract<39:32>(v9471)
  t1003 = extract<31:24>(v9471)
  t1004 = extract<23:16>(v9471)
  t1005 = extract<15:8>(v9471)
  t1006 = extract<63:56>(v9556)
  t1007 = extract<55:48>(v9556)
  t1008 = extract<47:40>(v9556)
  t1009 = extract<39:32>(v9556)
  t1010 = extract<31:24>(v9556)
  t1011 = extract<23:16>(v9556)
  t1012 = extract<15:8>(v9556)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140205372: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c12c74: mov rbp, rsp
    rbp = v2770;

    // 0x140c12c7e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140c12c86: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c12cae: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c12cf7: mov rcx, rdi
    rcx = v2902;

    // 0x140c12d0a: imul rsi, rdx
    rsi = v2922;

    // 0x140c12d2b: mov rbx, rax
    rbx = v2821;

    // 0x140c12d2e: xor rbx, r9
    rbx = t1;

    // 0x140c12d31: imul rbx, r9
    rbx = t2;

    // 0x140c12d35: mov rcx, rbx
    rcx = v2970;

    // 0x140c12d38: shr rcx, 0x3c
    rcx = t3;

    // 0x140c12d3c: mov rsi, rbx
    rsi = v2970;

    // 0x140c12d3f: shr rsi, 0x20
    rsi = t4;

    // 0x140c12d43: shr rsi, cl
    rsi = t5;

    // 0x140c12d53: xor rsi, rbx
    rsi = t6;

    // 0x140c12d56: imul rsi, r9
    rsi = t7;

    // 0x140c12d64: mov r9, rax
    r9 = v2821;

    // 0x140c12d67: xor r9, r8
    r9 = t8;

    // 0x140c12d6a: imul r9, r8
    r9 = t9;

    // 0x140c12d6e: mov rcx, r9
    rcx = v3031;

    // 0x140c12d71: shr rcx, 0x3c
    rcx = t10;

    // 0x140c12d75: mov rbx, r9
    rbx = v3031;

    // 0x140c12d78: shr rbx, 0x20
    rbx = t11;

    // 0x140c12d7c: shr rbx, cl
    rbx = t12;

    // 0x140c12d7f: xor rbx, r9
    rbx = t13;

    // 0x140c12d82: imul rbx, r8
    rbx = t14;

    // 0x140c12d86: xor rbx, rsi
    rbx = t15;

    // 0x140c12d93: add r9, rbx
    r9 = t16;

    // 0x140c12da0: mov r14, rax
    r14 = v2821;

    // 0x140c12da3: xor r14, rbx
    r14 = t17;

    // 0x140c12da6: imul r14, rbx
    r14 = t18;

    // 0x140c12daa: mov rcx, r14
    rcx = v3099;

    // 0x140c12dad: shr rcx, 0x3c
    rcx = t19;

    // 0x140c12db1: mov r8, r14
    r8 = v3099;

    // 0x140c12db4: shr r8, 0x20
    r8 = t20;

    // 0x140c12db8: shr r8, cl
    r8 = t21;

    // 0x140c12dbb: xor r8, r14
    r8 = t22;

    // 0x140c12dbe: imul r8, rbx
    r8 = t23;

    // 0x140c12dc2: xor r8, rsi
    r8 = t24;

    // 0x140c12dcf: mov r14, rax
    r14 = v2821;

    // 0x140c12dd2: xor r14, rbx
    r14 = t25;

    // 0x140c12dd5: imul r14, rbx
    r14 = t26;

    // 0x140c12dd9: mov rcx, r14
    rcx = v3157;

    // 0x140c12ddc: shr rcx, 0x3c
    rcx = t27;

    // 0x140c12de0: mov r13, r14
    r13 = v3157;

    // 0x140c12de3: shr r13, 0x20
    r13 = t28;

    // 0x140c12de7: shr r13, cl
    r13 = t29;

    // 0x140c12df4: xor rcx, r8
    rcx = t30;

    // 0x140c12df7: xor r13, r14
    r13 = t31;

    // 0x140c12dfa: imul r13, rbx
    r13 = t32;

    // 0x140c12dfe: xor r13, rsi
    r13 = t33;

    // 0x140c12e0b: xor r8, r13
    r8 = t34;

    // 0x140c12e10: or r8, rcx
    r8 = t35;

    // 0x140c12e13: sete bl
    rbx = t36;

    // 0x140c12e20: xor rax, r14
    rax = t37;

    // 0x140c12e23: imul rax, r14
    rax = t38;

    // 0x140c12e27: mov rcx, rax
    rcx = v3247;

    // 0x140c12e2a: shr rcx, 0x3c
    rcx = t39;

    // 0x140c12e2e: mov r8, rax
    r8 = v3247;

    // 0x140c12e31: shr r8, 0x20
    r8 = t40;

    // 0x140c12e35: shr r8, cl
    r8 = t41;

    // 0x140c12e38: mov rcx, r12
    rcx = v2673;

    // 0x140c12e3b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140c12e44: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140c12e50: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x140c12e5f: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140c12e6d: mov r13, qword ptr [rcx + 0xf0]
    r13 = v2406;

    // 0x140c12e74: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140c12e86: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140c12e97: xor r8, rax
    r8 = t42;

    // 0x140c12e9a: imul r8, r14
    r8 = t43;

    // 0x140c12e9e: xor r8, rsi
    r8 = t44;

    // 0x140c12eb3: sete al
    rax = t45;

    // 0x140c12eb6: and eax, ebx
    rax = t46;

    // 0x140c12eb8: imul rax, r9
    rax = t47;

    // 0x140c12ebc: mov rsi, rax
    rsi = v3411;

    // 0x140c12ecc: mov rax, rdi
    rax = v2902;

    // 0x140c12edf: mov r9, qword ptr [rbp - 0x10]
    r9 = v2876;

    // 0x140c12ee3: imul rcx, r9
    rcx = v3438;

    // 0x140c12ee7: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x140c12f0e: imul rax, r9
    rax = v3489;

    // 0x140c12f40: add rdx, rsi
    rdx = t48;

    // 0x140c12f47: mov r11, rsi
    r11 = v3415;

    // 0x140c12f66: mov rsi, r13
    rsi = v3330;

    // 0x140c12f69: xor rsi, r8
    rsi = v3606;

    // 0x140c12f70: mov rcx, rsi
    rcx = v3617;

    // 0x140c12f77: mov rdi, rsi
    rdi = v3617;

    // 0x140c12f8e: mov r10, r13
    r10 = v3330;

    // 0x140c12f91: xor r10, r9
    r10 = v3653;

    // 0x140c12f98: mov rcx, r10
    rcx = v3664;

    // 0x140c12f9f: mov rsi, r10
    rsi = v3664;

    // 0x140c12fc1: mov r9, r13
    r9 = v3330;

    // 0x140c12fc4: xor r9, r8
    r9 = v3715;

    // 0x140c12fcb: mov rcx, r9
    rcx = v3726;

    // 0x140c12fd2: mov r10, r9
    r10 = v3726;

    // 0x140c1301b: sub rdx, r11
    rdx = t49;

    // 0x140c1301e: add rdx, 0x584db
    rdx = t50;

    // 0x140c13029: mov r10, rdx
    r10 = v3840;

    // 0x140c13047: mov r8, r13
    r8 = v3330;

    // 0x140c1304a: xor r8, rdi
    r8 = v3866;

    // 0x140c13051: mov rcx, r8
    rcx = v3888;

    // 0x140c13058: mov r9, r8
    r9 = v3888;

    // 0x140c1308a: mov r8, r13
    r8 = v3330;

    // 0x140c1308d: xor r8, rdi
    r8 = v3961;

    // 0x140c13094: mov rcx, r8
    rcx = v3972;

    // 0x140c1309b: mov r9, r8
    r9 = v3972;

    // 0x140c130b8: lea r8, [r11 + r10]
    r8 = v3585;

    // 0x140c130bc: sub r9, r8
    r9 = t51;

    // 0x140c130c9: mov r12, qword ptr [rbp - 0x28]
    r12 = v3278;

    // 0x140c130cd: mov r10, r12
    r10 = v4051;

    // 0x140c130d0: xor r10, rax
    r10 = t52;

    // 0x140c130d3: imul r10, rax
    r10 = t53;

    // 0x140c130d7: mov rcx, r10
    rcx = v4062;

    // 0x140c130da: shr rcx, 0x3c
    rcx = t54;

    // 0x140c130de: mov rdi, r10
    rdi = v4062;

    // 0x140c130e1: shr rdi, 0x20
    rdi = t55;

    // 0x140c130e5: shr rdi, cl
    rdi = t56;

    // 0x140c130f2: add rsi, r9
    rsi = t57;

    // 0x140c130f5: xor rdi, r10
    rdi = t58;

    // 0x140c130f8: imul rdi, rax
    rdi = t59;

    // 0x140c13106: mov r9, r12
    r9 = v4051;

    // 0x140c13109: xor r9, rax
    r9 = t60;

    // 0x140c1310c: imul r9, rax
    r9 = t61;

    // 0x140c13110: mov rcx, r9
    rcx = v4123;

    // 0x140c13113: shr rcx, 0x3c
    rcx = t62;

    // 0x140c13117: mov r10, r9
    r10 = v4123;

    // 0x140c1311a: shr r10, 0x20
    r10 = t63;

    // 0x140c1311e: shr r10, cl
    r10 = t64;

    // 0x140c13121: xor r10, r9
    r10 = t65;

    // 0x140c13124: imul r10, rax
    r10 = t66;

    // 0x140c13128: xor r10, rdi
    r10 = t67;

    // 0x140c13135: xor rax, r10
    rax = t68;

    // 0x140c13138: mov r13, rax
    r13 = v4172;

    // 0x140c13149: mov r10, r12
    r10 = v4051;

    // 0x140c1314c: xor r10, r9
    r10 = t69;

    // 0x140c1314f: imul r10, r9
    r10 = t70;

    // 0x140c13153: mov rcx, r10
    rcx = v4203;

    // 0x140c13156: shr rcx, 0x3c
    rcx = t71;

    // 0x140c1315a: mov rax, r10
    rax = v4203;

    // 0x140c1315d: shr rax, 0x20
    rax = t72;

    // 0x140c13161: shr rax, cl
    rax = t73;

    // 0x140c13164: xor rax, r10
    rax = t74;

    // 0x140c13167: imul rax, r9
    rax = t75;

    // 0x140c1316b: xor rax, rdi
    rax = t76;

    // 0x140c13178: mov r11, r12
    r11 = v4051;

    // 0x140c1317b: xor r11, r9
    r11 = t77;

    // 0x140c1317e: imul r11, r9
    r11 = t78;

    // 0x140c13182: mov rcx, r11
    rcx = v4261;

    // 0x140c13185: shr rcx, 0x3c
    rcx = t79;

    // 0x140c13189: mov r10, r11
    r10 = v4261;

    // 0x140c1318c: shr r10, 0x20
    r10 = t80;

    // 0x140c13190: shr r10, cl
    r10 = t81;

    // 0x140c1319d: xor rcx, rax
    rcx = t82;

    // 0x140c131a4: xor r10, r11
    r10 = t83;

    // 0x140c131a7: imul r10, r9
    r10 = t84;

    // 0x140c131ab: xor r10, rdi
    r10 = t85;

    // 0x140c131b8: xor r11, r10
    r11 = t86;

    // 0x140c131c3: mov rbx, r15
    rbx = v2794;

    // 0x140c131cc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2840;

    // 0x140c131d2: add r8, rsi
    r8 = v4039;

    // 0x140c131df: sub r9, r8
    r9 = t87;

    // 0x140c131ed: mov rax, rcx
    rax = v4292;

    // 0x140c131f0: or rax, r13
    rax = t88;

    // 0x140c131f6: or rax, r11
    rax = t89;

    // 0x140c131f9: sete r10b
    r10 = t90;

    // 0x140c13207: mov r15, r12
    r15 = v4051;

    // 0x140c1320a: xor r15, rax
    r15 = t91;

    // 0x140c1320d: imul r15, rax
    r15 = t92;

    // 0x140c13211: mov rcx, r15
    rcx = v4447;

    // 0x140c13214: shr rcx, 0x3c
    rcx = t93;

    // 0x140c13218: mov r13, r15
    r13 = v4447;

    // 0x140c1321b: shr r13, 0x20
    r13 = t94;

    // 0x140c1321f: shr r13, cl
    r13 = t95;

    // 0x140c13230: mov rcx, rdx
    rcx = v4367;

    // 0x140c1323a: xor r13, r15
    r13 = t96;

    // 0x140c1323d: imul r13, rax
    r13 = t97;

    // 0x140c13241: xor r13, rdi
    r13 = t98;

    // 0x140c13244: sub r13, r8
    r13 = t99;

    // 0x140c13247: sub r13, r9
    r13 = v4520;

    // 0x140c13254: add r10, r13
    r10 = t100;

    // 0x140c13263: add r8, rax
    r8 = v4376;

    // 0x140c13270: mov r14, qword ptr [rbp - 0x30]
    r14 = v3332;

    // 0x140c13274: mov r15, r14
    r15 = v4573;

    // 0x140c13277: xor r15, rdx
    r15 = t101;

    // 0x140c1327a: imul r15, rdx
    r15 = t102;

    // 0x140c1327e: mov rcx, r15
    rcx = v4584;

    // 0x140c13281: shr rcx, 0x3c
    rcx = t103;

    // 0x140c13285: mov rax, r15
    rax = v4584;

    // 0x140c13288: shr rax, 0x20
    rax = t104;

    // 0x140c1328c: shr rax, cl
    rax = t105;

    // 0x140c13299: sub rdi, r8
    rdi = t106;

    // 0x140c1329c: xor rax, r15
    rax = t107;

    // 0x140c1329f: imul rax, rdx
    rax = t108;

    // 0x140c132ad: mov r15, r14
    r15 = v4573;

    // 0x140c132b0: xor r15, r8
    r15 = t109;

    // 0x140c132b3: imul r15, r8
    r15 = t110;

    // 0x140c132b7: mov rcx, r15
    rcx = v4645;

    // 0x140c132ba: shr rcx, 0x3c
    rcx = t111;

    // 0x140c132be: mov rdx, r15
    rdx = v4645;

    // 0x140c132c1: shr rdx, 0x20
    rdx = t112;

    // 0x140c132c5: shr rdx, cl
    rdx = t113;

    // 0x140c132c8: xor rdx, r15
    rdx = t114;

    // 0x140c132cb: imul rdx, r8
    rdx = t115;

    // 0x140c132cf: xor rdx, rax
    rdx = t116;

    // 0x140c132dc: mov r15, r14
    r15 = v4573;

    // 0x140c132df: xor r15, r8
    r15 = t117;

    // 0x140c132e2: imul r15, r8
    r15 = t118;

    // 0x140c132e6: mov rcx, r15
    rcx = v4703;

    // 0x140c132e9: shr rcx, 0x3c
    rcx = t119;

    // 0x140c132ed: mov r13, r15
    r13 = v4703;

    // 0x140c132f0: shr r13, 0x20
    r13 = t120;

    // 0x140c132f4: shr r13, cl
    r13 = t121;

    // 0x140c13301: xor rcx, rdx
    rcx = t122;

    // 0x140c13304: xor r13, r15
    r13 = t123;

    // 0x140c13307: imul r13, r8
    r13 = t124;

    // 0x140c1330b: xor r13, rax
    r13 = t125;

    // 0x140c13318: xor rdx, r13
    rdx = t126;

    // 0x140c13330: or rdx, rcx
    rdx = t127;

    // 0x140c13333: sete dl
    rdx = t128;

    // 0x140c13340: mov r15, r14
    r15 = v4573;

    // 0x140c13343: mov rsi, r14
    rsi = v4573;

    // 0x140c13346: xor r15, r8
    r15 = t129;

    // 0x140c13349: imul r15, r8
    r15 = t130;

    // 0x140c1334d: mov rcx, r15
    rcx = v4818;

    // 0x140c13350: shr rcx, 0x3c
    rcx = t131;

    // 0x140c13354: mov r13, r15
    r13 = v4818;

    // 0x140c13357: shr r13, 0x20
    r13 = t132;

    // 0x140c1335b: shr r13, cl
    r13 = t133;

    // 0x140c13368: mov r14, qword ptr [rbp - 0x88]
    r14 = v3509;

    // 0x140c1336f: mov r12, qword ptr [rbp - 0x80]
    r12 = v3547;

    // 0x140c13377: xor r13, r15
    r13 = t134;

    // 0x140c1337a: imul r13, r8
    r13 = t135;

    // 0x140c1337e: and dl, bl
    rdx = t136;

    // 0x140c13380: xor r13, rax
    r13 = t137;

    // 0x140c13393: sete r8b
    r8 = t138;

    // 0x140c133a7: xor rsi, r15
    rsi = t139;

    // 0x140c133aa: imul rsi, r15
    rsi = t140;

    // 0x140c133ae: mov rcx, rsi
    rcx = v4926;

    // 0x140c133b1: shr rcx, 0x3c
    rcx = t141;

    // 0x140c133b5: mov rdx, rsi
    rdx = v4926;

    // 0x140c133b8: shr rdx, 0x20
    rdx = t142;

    // 0x140c133bc: shr rdx, cl
    rdx = t143;

    // 0x140c133bf: xor rdx, rsi
    rdx = t144;

    // 0x140c133c2: imul rdx, r15
    rdx = t145;

    // 0x140c133c6: xor rdx, rax
    rdx = t146;

    // 0x140c133c9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4337;

    // 0x140c133cd: add rsi, qword ptr [rbp - 0x68]
    rsi = v3840;

    // 0x140c133d1: sub rdx, qword ptr [rbp - 0x38]
    rdx = t147;

    // 0x140c133d5: mov rax, rdx
    rax = v4983;

    // 0x140c133d8: sub rax, rsi
    rax = v4991;

    // 0x140c133db: sub rax, r9
    rax = v4993;

    // 0x140c133de: sub rax, r10
    rax = v5001;

    // 0x140c133e1: sub rax, rdi
    rax = v5009;

    // 0x140c133ee: add rcx, rax
    rcx = t148;

    // 0x140c133f1: mov rax, rsi
    rax = v4975;

    // 0x140c133f4: add rax, qword ptr [rbp - 0x18]
    rax = v3566;

    // 0x140c133f8: add rax, qword ptr [rbp - 0x48]
    rax = v5037;

    // 0x140c133fc: add rax, rdi
    rax = v5045;

    // 0x140c13409: add rdi, rax
    rdi = t149;

    // 0x140c13410: add rdi, rcx
    rdi = v5063;

    // 0x140c13413: or r11, qword ptr [rbp - 0x58]
    r11 = t150;

    // 0x140c13417: mov r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x140c13420: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3291;

    // 0x140c13427: mov r10, qword ptr [rbp - 0x28]
    r10 = v3278;

    // 0x140c1342b: sub r10, r15
    r10 = t151;

    // 0x140c1342e: mov rax, r8
    rax = v4910;

    // 0x140c13431: or rax, qword ptr [rbp - 0x10]
    rax = v4779;

    // 0x140c1343c: or r11, qword ptr [rbp - 0x60]
    r11 = t152;

    // 0x140c13440: setne sil
    rsi = t153;

    // 0x140c13444: or sil, r9b
    rsi = t154;

    // 0x140c13447: and sil, cl
    rsi = t155;

    // 0x140c1344a: movzx esi, sil
    rsi = t156;

    // 0x140c1344e: or rsi, rax
    rsi = v5151;

    // 0x140c13451: mov rcx, r10
    rcx = v5100;

    // 0x140c13454: imul rcx, rsi
    rcx = t157;

    // 0x140c13458: add rcx, r15
    rcx = t158;

    // 0x140c1345b: mov rbx, rcx
    rbx = v5166;

    // 0x140c1345e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3317;

    // 0x140c13465: mov ecx, r13d
    rcx = t159;

    // 0x140c1346e: mov r10, rcx
    r10 = v5179;

    // 0x140c13471: or r10, r9
    r10 = t160;

    // 0x140c13474: neg r10
    r10 = t161;

    // 0x140c13477: add r10, rcx
    r10 = t162;

    // 0x140c1347a: add r10, 0x1fff
    r10 = t163;

    // 0x140c13481: add rcx, r9
    rcx = t164;

    // 0x140c1348a: setb r11b
    r11 = t165;

    // 0x140c13491: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3276;

    // 0x140c1349c: sbb r11d, 0
    r11 = t166;

    // 0x140c134af: and rcx, r10
    rcx = t167;

    // 0x140c134b2: shl r11, 0x23
    r11 = t168;

    // 0x140c134b6: or rcx, r11
    rcx = t169;

    // 0x140c134b9: mov r9, qword ptr [rbp - 0x90]
    r9 = v3330;

    // 0x140c134c0: mov r10, r15
    r10 = v5096;

    // 0x140c134c3: sub r9, r15
    r9 = t170;

    // 0x140c134c6: imul r9, rsi
    r9 = t171;

    // 0x140c134ca: add r9, r15
    r9 = t172;

    // 0x140c134cd: mov r15, r9
    r15 = v5321;

    // 0x140c134d0: mov r9, r10
    r9 = v5307;

    // 0x140c134d3: sub r9, rcx
    r9 = t173;

    // 0x140c134d6: imul r9, rsi
    r9 = t174;

    // 0x140c134da: add r9, rcx
    r9 = t175;

    // 0x140c134ef: mov r11, r13
    r11 = v5176;

    // 0x140c134f2: mov r9, r13
    r9 = v5176;

    // 0x140c134f5: sub r9, rcx
    r9 = t176;

    // 0x140c13502: add r10, r9
    r10 = t177;

    // 0x140c13512: imul r10, rsi
    r10 = t178;

    // 0x140c13516: add r9, r10
    r9 = t179;

    // 0x140c1354c: shr r11, cl
    r11 = t180;

    // 0x140c1354f: mov rcx, r11
    rcx = v5474;

    // 0x140c13552: mov r11, qword ptr [rbp - 0x30]
    r11 = v3332;

    // 0x140c13556: sub r11, rcx
    r11 = t181;

    // 0x140c13559: imul r11, rsi
    r11 = t182;

    // 0x140c1355d: add r11, rcx
    r11 = t183;

    // 0x140c13589: add rsi, rcx
    rsi = v5536;

    // 0x140c13599: sub rcx, qword ptr [rbp - 0x38]
    rcx = t184;

    // 0x140c135a2: sub rdx, rcx
    rdx = v4983;

    // 0x140c135af: add rsi, rdx
    rsi = t185;

    // 0x140c135b6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3304;

    // 0x140c135bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3566;

    // 0x140c135c1: add rdx, r8
    rdx = t186;

    // 0x140c135c4: add rdx, rcx
    rdx = v5607;

    // 0x140c135d1: add rcx, rdx
    rcx = t187;

    // 0x140c135d4: add rcx, rsi
    rcx = v5625;

    // 0x140c135df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4003;

    // 0x140c135e3: or rsi, qword ptr [rbp - 0x98]
    rsi = v3793;

    // 0x140c135ea: mov r9, qword ptr [rbp - 0x20]
    r9 = v4484;

    // 0x140c135ee: or r9, qword ptr [rbp - 0x70]
    r9 = v4394;

    // 0x140c13618: add rdx, rsi
    rdx = v5682;

    // 0x140c1361f: sub rsi, rdx
    rsi = v5678;

    // 0x140c13622: mov r9, rsi
    r9 = v5696;

    // 0x140c1362f: add rsi, r9
    rsi = v5706;

    // 0x140c13636: add rcx, r8
    rcx = v5603;

    // 0x140c13639: add rcx, rdx
    rcx = v5720;

    // 0x140c1363c: add rcx, rsi
    rcx = v5728;

    // 0x140c1364c: add rax, rdi
    rax = t188;

    // 0x140c13656: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5548;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5633;

    // 0x14038d534: mov rsp, r12
    rsp = v5249;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;

    // 0x14038d56b: mov r12, rsp
    r12 = v6582;

    // 0x14116d6b0: mov rax, qword ptr [r12]
    rax = v5075;

    // 0x14116d6be: add rcx, rax
    rcx = t199;

    // 0x14116d6cf: add rdx, rax
    rdx = t200;

    // 0x14116d6da: add rcx, qword ptr [r12 + 0xc0]
    rcx = t201;

    // 0x14116d6ec: add rax, rcx
    rax = t202;

    // 0x140c12c74: mov rbp, rsp
    rbp = v6674;

    // 0x140c12c86: mov r15, qword ptr [r12 + 0x198]
    r15 = v6635;

    // 0x140c12c98: xor r10, r15
    r10 = t203;

    // 0x140c12ca8: seta dl
    rdx = t204;

    // 0x140c12cae: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c12cc5: seta sil
    rsi = t205;

    // 0x140c12cda: setb cl
    rcx = t206;

    // 0x140c12ce0: or cl, dl
    rcx = t207;

    // 0x140c12ce2: movzx edx, cl
    rdx = t208;

    // 0x140c12cf7: mov rcx, rdi
    rcx = v6808;

    // 0x140c12cfa: sub rcx, r10
    rcx = t209;

    // 0x140c12d07: add rsi, rcx
    rsi = t210;

    // 0x140c12d0a: imul rsi, rdx
    rsi = t211;

    // 0x140c12d0e: add r10, r8
    r10 = t212;

    // 0x140c12d11: add r10, rsi
    r10 = t213;

    // 0x140c12d1e: xor r8, r15
    r8 = t214;

    // 0x140c12d2b: mov rbx, rax
    rbx = v6725;

    // 0x140c12d2e: xor rbx, r9
    rbx = t215;

    // 0x140c12d31: imul rbx, r9
    rbx = t216;

    // 0x140c12d35: mov rcx, rbx
    rcx = v6876;

    // 0x140c12d38: shr rcx, 0x3c
    rcx = t217;

    // 0x140c12d3c: mov rsi, rbx
    rsi = v6876;

    // 0x140c12d3f: shr rsi, 0x20
    rsi = t218;

    // 0x140c12d43: shr rsi, cl
    rsi = t219;

    // 0x140c12d50: add r11, r8
    r11 = t220;

    // 0x140c12d53: xor rsi, rbx
    rsi = t221;

    // 0x140c12d56: imul rsi, r9
    rsi = t222;

    // 0x140c12d64: mov r9, rax
    r9 = v6725;

    // 0x140c12d67: xor r9, r8
    r9 = t223;

    // 0x140c12d6a: imul r9, r8
    r9 = t224;

    // 0x140c12d6e: mov rcx, r9
    rcx = v6937;

    // 0x140c12d71: shr rcx, 0x3c
    rcx = t225;

    // 0x140c12d75: mov rbx, r9
    rbx = v6937;

    // 0x140c12d78: shr rbx, 0x20
    rbx = t226;

    // 0x140c12d7c: shr rbx, cl
    rbx = t227;

    // 0x140c12d7f: xor rbx, r9
    rbx = t228;

    // 0x140c12d82: imul rbx, r8
    rbx = t229;

    // 0x140c12d86: xor rbx, rsi
    rbx = t230;

    // 0x140c12d93: add r9, rbx
    r9 = t231;

    // 0x140c12da0: mov r14, rax
    r14 = v6725;

    // 0x140c12da3: xor r14, rbx
    r14 = t232;

    // 0x140c12da6: imul r14, rbx
    r14 = t233;

    // 0x140c12daa: mov rcx, r14
    rcx = v7005;

    // 0x140c12dad: shr rcx, 0x3c
    rcx = t234;

    // 0x140c12db1: mov r8, r14
    r8 = v7005;

    // 0x140c12db4: shr r8, 0x20
    r8 = t235;

    // 0x140c12db8: shr r8, cl
    r8 = t236;

    // 0x140c12dbb: xor r8, r14
    r8 = t237;

    // 0x140c12dbe: imul r8, rbx
    r8 = t238;

    // 0x140c12dc2: xor r8, rsi
    r8 = t239;

    // 0x140c12dcf: mov r14, rax
    r14 = v6725;

    // 0x140c12dd2: xor r14, rbx
    r14 = t240;

    // 0x140c12dd5: imul r14, rbx
    r14 = t241;

    // 0x140c12dd9: mov rcx, r14
    rcx = v7063;

    // 0x140c12ddc: shr rcx, 0x3c
    rcx = t242;

    // 0x140c12de0: mov r13, r14
    r13 = v7063;

    // 0x140c12de3: shr r13, 0x20
    r13 = t243;

    // 0x140c12de7: shr r13, cl
    r13 = t244;

    // 0x140c12df4: xor rcx, r8
    rcx = t245;

    // 0x140c12df7: xor r13, r14
    r13 = t246;

    // 0x140c12dfa: imul r13, rbx
    r13 = t247;

    // 0x140c12dfe: xor r13, rsi
    r13 = t248;

    // 0x140c12e0b: xor r8, r13
    r8 = t249;

    // 0x140c12e10: or r8, rcx
    r8 = t250;

    // 0x140c12e13: sete bl
    rbx = t251;

    // 0x140c12e20: xor rax, r14
    rax = t252;

    // 0x140c12e23: imul rax, r14
    rax = t253;

    // 0x140c12e27: mov rcx, rax
    rcx = v7153;

    // 0x140c12e2a: shr rcx, 0x3c
    rcx = t254;

    // 0x140c12e2e: mov r8, rax
    r8 = v7153;

    // 0x140c12e31: shr r8, 0x20
    r8 = t255;

    // 0x140c12e35: shr r8, cl
    r8 = t256;

    // 0x140c12e38: mov rcx, r12
    rcx = v6591;

    // 0x140c12e3b: mov rdx, qword ptr [r12 + 8]
    rdx = v5174;

    // 0x140c12e44: mov rdx, qword ptr [r12 + 0x30]
    rdx = v5345;

    // 0x140c12e5f: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v5409;

    // 0x140c12e6d: mov r13, qword ptr [rcx + 0xf0]
    r13 = v5329;

    // 0x140c12e74: mov rdx, qword ptr [rcx + 0x170]
    rdx = v5497;

    // 0x140c12e86: mov rdx, qword ptr [rcx]
    rdx = v6614;

    // 0x140c12e97: xor r8, rax
    r8 = t257;

    // 0x140c12e9a: imul r8, r14
    r8 = t258;

    // 0x140c12e9e: xor r8, rsi
    r8 = t259;

    // 0x140c12eb3: sete al
    rax = t260;

    // 0x140c12eb6: and eax, ebx
    rax = t261;

    // 0x140c12eb8: imul rax, r9
    rax = t262;

    // 0x140c12ebc: mov rsi, rax
    rsi = v7317;

    // 0x140c12ec9: xor r14, r15
    r14 = t263;

    // 0x140c12ecc: mov rax, rdi
    rax = v6808;

    // 0x140c12ecf: sub rax, r14
    rax = t264;

    // 0x140c12edc: add rcx, rax
    rcx = t265;

    // 0x140c12edf: mov r9, qword ptr [rbp - 0x10]
    r9 = v6782;

    // 0x140c12ee3: imul rcx, r9
    rcx = t266;

    // 0x140c12ee7: mov r8, qword ptr [rbp - 0x18]
    r8 = v6696;

    // 0x140c12eeb: add r14, r8
    r14 = t267;

    // 0x140c12eee: add r14, rcx
    r14 = t268;

    // 0x140c12efb: xor rcx, r15
    rcx = t269;

    // 0x140c12efe: sub rdi, rcx
    rdi = t270;

    // 0x140c12f0b: add rax, rdi
    rax = t271;

    // 0x140c12f0e: imul rax, r9
    rax = t272;

    // 0x140c12f12: add rcx, r8
    rcx = t273;

    // 0x140c12f15: add rcx, rax
    rcx = t274;

    // 0x140c12f29: xor rax, r15
    rax = t275;

    // 0x140c12f39: add rcx, rax
    rcx = t276;

    // 0x140c12f40: add rdx, rsi
    rdx = t277;

    // 0x140c12f47: mov r11, rsi
    r11 = v7321;

    // 0x140c12f59: seta al
    rax = t278;

    // 0x140c12f66: mov rsi, r13
    rsi = v7236;

    // 0x140c12f69: xor rsi, r8
    rsi = t279;

    // 0x140c12f6c: imul rsi, r8
    rsi = t280;

    // 0x140c12f70: mov rcx, rsi
    rcx = v7523;

    // 0x140c12f73: shr rcx, 0x3c
    rcx = t281;

    // 0x140c12f77: mov rdi, rsi
    rdi = v7523;

    // 0x140c12f7a: shr rdi, 0x20
    rdi = t282;

    // 0x140c12f7e: shr rdi, cl
    rdi = t283;

    // 0x140c12f81: xor rdi, rsi
    rdi = t284;

    // 0x140c12f8e: mov r10, r13
    r10 = v7236;

    // 0x140c12f91: xor r10, r9
    r10 = t285;

    // 0x140c12f94: imul r10, r9
    r10 = t286;

    // 0x140c12f98: mov rcx, r10
    rcx = v7570;

    // 0x140c12f9b: shr rcx, 0x3c
    rcx = t287;

    // 0x140c12f9f: mov rsi, r10
    rsi = v7570;

    // 0x140c12fa2: shr rsi, 0x20
    rsi = t288;

    // 0x140c12fa6: shr rsi, cl
    rsi = t289;

    // 0x140c12fa9: imul rdi, r8
    rdi = t290;

    // 0x140c12fad: xor rsi, r10
    rsi = t291;

    // 0x140c12fb0: imul rsi, r9
    rsi = t292;

    // 0x140c12fb4: xor rdi, rsi
    rdi = t293;

    // 0x140c12fc1: mov r9, r13
    r9 = v7236;

    // 0x140c12fc4: xor r9, r8
    r9 = t294;

    // 0x140c12fc7: imul r9, r8
    r9 = t295;

    // 0x140c12fcb: mov rcx, r9
    rcx = v7632;

    // 0x140c12fce: shr rcx, 0x3c
    rcx = t296;

    // 0x140c12fd2: mov r10, r9
    r10 = v7632;

    // 0x140c12fd5: shr r10, 0x20
    r10 = t297;

    // 0x140c12fd9: shr r10, cl
    r10 = t298;

    // 0x140c12fe6: xor rcx, rdi
    rcx = t299;

    // 0x140c12fe9: xor r10, r9
    r10 = t300;

    // 0x140c12fec: imul r10, r8
    r10 = t301;

    // 0x140c12ff0: xor r10, rsi
    r10 = t302;

    // 0x140c12ffd: xor rdi, r10
    rdi = t303;

    // 0x140c13000: mov r8d, r15d
    r8 = t304;

    // 0x140c13003: and r8d, eax
    r8 = t305;

    // 0x140c1301b: sub rdx, r11
    rdx = t306;

    // 0x140c1301e: add rdx, 0x584db
    rdx = t307;

    // 0x140c13025: imul rdx, r8
    rdx = t308;

    // 0x140c13029: mov r10, rdx
    r10 = v7748;

    // 0x140c13030: or rdi, rcx
    rdi = t309;

    // 0x140c13033: sete bl
    rbx = t310;

    // 0x140c13047: mov r8, r13
    r8 = v7236;

    // 0x140c1304a: xor r8, rdi
    r8 = t311;

    // 0x140c1304d: imul r8, rdi
    r8 = t312;

    // 0x140c13051: mov rcx, r8
    rcx = v7796;

    // 0x140c13054: shr rcx, 0x3c
    rcx = t313;

    // 0x140c13058: mov r9, r8
    r9 = v7796;

    // 0x140c1305b: shr r9, 0x20
    r9 = t314;

    // 0x140c1305f: shr r9, cl
    r9 = t315;

    // 0x140c13062: xor r9, r8
    r9 = t316;

    // 0x140c13065: imul r9, rdi
    r9 = t317;

    // 0x140c13069: and al, bl
    rax = t318;

    // 0x140c1306b: xor r9, rsi
    r9 = t319;

    // 0x140c1307d: sete dl
    rdx = t320;

    // 0x140c1308a: mov r8, r13
    r8 = v7236;

    // 0x140c1308d: xor r8, rdi
    r8 = t321;

    // 0x140c13090: imul r8, rdi
    r8 = t322;

    // 0x140c13094: mov rcx, r8
    rcx = v7880;

    // 0x140c13097: shr rcx, 0x3c
    rcx = t323;

    // 0x140c1309b: mov r9, r8
    r9 = v7880;

    // 0x140c1309e: shr r9, 0x20
    r9 = t324;

    // 0x140c130a2: shr r9, cl
    r9 = t325;

    // 0x140c130a5: movzx eax, al
    rax = t326;

    // 0x140c130a8: and edx, eax
    rdx = t327;

    // 0x140c130ae: xor r9, r8
    r9 = t328;

    // 0x140c130b1: imul r9, rdi
    r9 = t329;

    // 0x140c130b5: xor r9, rsi
    r9 = t330;

    // 0x140c130b8: lea r8, [r11 + r10]
    r8 = t331;

    // 0x140c130bc: sub r9, r8
    r9 = t332;

    // 0x140c130c9: mov r12, qword ptr [rbp - 0x28]
    r12 = v7184;

    // 0x140c130cd: mov r10, r12
    r10 = v7962;

    // 0x140c130d0: xor r10, rax
    r10 = t333;

    // 0x140c130d3: imul r10, rax
    r10 = t334;

    // 0x140c130d7: mov rcx, r10
    rcx = v7973;

    // 0x140c130da: shr rcx, 0x3c
    rcx = t335;

    // 0x140c130de: mov rdi, r10
    rdi = v7973;

    // 0x140c130e1: shr rdi, 0x20
    rdi = t336;

    // 0x140c130e5: shr rdi, cl
    rdi = t337;

    // 0x140c130f2: add rsi, r9
    rsi = t338;

    // 0x140c130f5: xor rdi, r10
    rdi = t339;

    // 0x140c130f8: imul rdi, rax
    rdi = t340;

    // 0x140c13106: mov r9, r12
    r9 = v7962;

    // 0x140c13109: xor r9, rax
    r9 = t341;

    // 0x140c1310c: imul r9, rax
    r9 = t342;

    // 0x140c13110: mov rcx, r9
    rcx = v8034;

    // 0x140c13113: shr rcx, 0x3c
    rcx = t343;

    // 0x140c13117: mov r10, r9
    r10 = v8034;

    // 0x140c1311a: shr r10, 0x20
    r10 = t344;

    // 0x140c1311e: shr r10, cl
    r10 = t345;

    // 0x140c13121: xor r10, r9
    r10 = t346;

    // 0x140c13124: imul r10, rax
    r10 = t347;

    // 0x140c13128: xor r10, rdi
    r10 = t348;

    // 0x140c13135: xor rax, r10
    rax = t349;

    // 0x140c13138: mov r13, rax
    r13 = v8083;

    // 0x140c13149: mov r10, r12
    r10 = v7962;

    // 0x140c1314c: xor r10, r9
    r10 = t350;

    // 0x140c1314f: imul r10, r9
    r10 = t351;

    // 0x140c13153: mov rcx, r10
    rcx = v8114;

    // 0x140c13156: shr rcx, 0x3c
    rcx = t352;

    // 0x140c1315a: mov rax, r10
    rax = v8114;

    // 0x140c1315d: shr rax, 0x20
    rax = t353;

    // 0x140c13161: shr rax, cl
    rax = t354;

    // 0x140c13164: xor rax, r10
    rax = t355;

    // 0x140c13167: imul rax, r9
    rax = t356;

    // 0x140c1316b: xor rax, rdi
    rax = t357;

    // 0x140c13178: mov r11, r12
    r11 = v7962;

    // 0x140c1317b: xor r11, r9
    r11 = t358;

    // 0x140c1317e: imul r11, r9
    r11 = t359;

    // 0x140c13182: mov rcx, r11
    rcx = v8172;

    // 0x140c13185: shr rcx, 0x3c
    rcx = t360;

    // 0x140c13189: mov r10, r11
    r10 = v8172;

    // 0x140c1318c: shr r10, 0x20
    r10 = t361;

    // 0x140c13190: shr r10, cl
    r10 = t362;

    // 0x140c1319d: xor rcx, rax
    rcx = t363;

    // 0x140c131a4: xor r10, r11
    r10 = t364;

    // 0x140c131a7: imul r10, r9
    r10 = t365;

    // 0x140c131ab: xor r10, rdi
    r10 = t366;

    // 0x140c131b8: xor r11, r10
    r11 = t367;

    // 0x140c131bb: imul rsi, rdx
    rsi = t368;

    // 0x140c131c3: mov rbx, r15
    rbx = v6698;

    // 0x140c131ca: mov eax, ebx
    rax = t369;

    // 0x140c131cc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6744;

    // 0x140c131d0: and al, dl
    rax = t370;

    // 0x140c131d2: add r8, rsi
    r8 = t371;

    // 0x140c131df: sub r9, r8
    r9 = t372;

    // 0x140c131e2: movzx eax, al
    rax = t373;

    // 0x140c131e9: imul r9, rax
    r9 = t374;

    // 0x140c131ed: mov rax, rcx
    rax = v8203;

    // 0x140c131f0: or rax, r13
    rax = t375;

    // 0x140c131f6: or rax, r11
    rax = t376;

    // 0x140c131f9: sete r10b
    r10 = t377;

    // 0x140c13207: mov r15, r12
    r15 = v7962;

    // 0x140c1320a: xor r15, rax
    r15 = t378;

    // 0x140c1320d: imul r15, rax
    r15 = t379;

    // 0x140c13211: mov rcx, r15
    rcx = v8361;

    // 0x140c13214: shr rcx, 0x3c
    rcx = t380;

    // 0x140c13218: mov r13, r15
    r13 = v8361;

    // 0x140c1321b: shr r13, 0x20
    r13 = t381;

    // 0x140c1321f: shr r13, cl
    r13 = t382;

    // 0x140c13230: mov rcx, rdx
    rcx = v8279;

    // 0x140c13233: and ecx, r10d
    rcx = t383;

    // 0x140c1323a: xor r13, r15
    r13 = t384;

    // 0x140c1323d: imul r13, rax
    r13 = t385;

    // 0x140c13241: xor r13, rdi
    r13 = t386;

    // 0x140c13244: sub r13, r8
    r13 = t387;

    // 0x140c13247: sub r13, r9
    r13 = t388;

    // 0x140c13254: add r10, r13
    r10 = t389;

    // 0x140c13257: imul r10, rcx
    r10 = t390;

    // 0x140c1325b: lea rax, [r9 + r10]
    rax = t391;

    // 0x140c13263: add r8, rax
    r8 = t392;

    // 0x140c13270: mov r14, qword ptr [rbp - 0x30]
    r14 = v7238;

    // 0x140c13274: mov r15, r14
    r15 = v8488;

    // 0x140c13277: xor r15, rdx
    r15 = t393;

    // 0x140c1327a: imul r15, rdx
    r15 = t394;

    // 0x140c1327e: mov rcx, r15
    rcx = v8499;

    // 0x140c13281: shr rcx, 0x3c
    rcx = t395;

    // 0x140c13285: mov rax, r15
    rax = v8499;

    // 0x140c13288: shr rax, 0x20
    rax = t396;

    // 0x140c1328c: shr rax, cl
    rax = t397;

    // 0x140c13299: sub rdi, r8
    rdi = t398;

    // 0x140c1329c: xor rax, r15
    rax = t399;

    // 0x140c1329f: imul rax, rdx
    rax = t400;

    // 0x140c132ad: mov r15, r14
    r15 = v8488;

    // 0x140c132b0: xor r15, r8
    r15 = t401;

    // 0x140c132b3: imul r15, r8
    r15 = t402;

    // 0x140c132b7: mov rcx, r15
    rcx = v8560;

    // 0x140c132ba: shr rcx, 0x3c
    rcx = t403;

    // 0x140c132be: mov rdx, r15
    rdx = v8560;

    // 0x140c132c1: shr rdx, 0x20
    rdx = t404;

    // 0x140c132c5: shr rdx, cl
    rdx = t405;

    // 0x140c132c8: xor rdx, r15
    rdx = t406;

    // 0x140c132cb: imul rdx, r8
    rdx = t407;

    // 0x140c132cf: xor rdx, rax
    rdx = t408;

    // 0x140c132dc: mov r15, r14
    r15 = v8488;

    // 0x140c132df: xor r15, r8
    r15 = t409;

    // 0x140c132e2: imul r15, r8
    r15 = t410;

    // 0x140c132e6: mov rcx, r15
    rcx = v8618;

    // 0x140c132e9: shr rcx, 0x3c
    rcx = t411;

    // 0x140c132ed: mov r13, r15
    r13 = v8618;

    // 0x140c132f0: shr r13, 0x20
    r13 = t412;

    // 0x140c132f4: shr r13, cl
    r13 = t413;

    // 0x140c13301: xor rcx, rdx
    rcx = t414;

    // 0x140c13304: xor r13, r15
    r13 = t415;

    // 0x140c13307: imul r13, r8
    r13 = t416;

    // 0x140c1330b: xor r13, rax
    r13 = t417;

    // 0x140c13318: xor rdx, r13
    rdx = t418;

    // 0x140c1331b: mov r8d, ebx
    r8 = t419;

    // 0x140c1331e: mov bl, byte ptr [rbp - 1]
    rbx = t420;

    // 0x140c13321: and r8b, bl
    r8 = t421;

    // 0x140c13324: movzx esi, r8b
    rsi = t422;

    // 0x140c1332c: imul rdi, rsi
    rdi = t423;

    // 0x140c13330: or rdx, rcx
    rdx = t424;

    // 0x140c13333: sete dl
    rdx = t425;

    // 0x140c13340: mov r15, r14
    r15 = v8488;

    // 0x140c13343: mov rsi, r14
    rsi = v8488;

    // 0x140c13346: xor r15, r8
    r15 = t426;

    // 0x140c13349: imul r15, r8
    r15 = t427;

    // 0x140c1334d: mov rcx, r15
    rcx = v8736;

    // 0x140c13350: shr rcx, 0x3c
    rcx = t428;

    // 0x140c13354: mov r13, r15
    r13 = v8736;

    // 0x140c13357: shr r13, 0x20
    r13 = t429;

    // 0x140c1335b: shr r13, cl
    r13 = t430;

    // 0x140c13368: mov r14, qword ptr [rbp - 0x88]
    r14 = v7415;

    // 0x140c1336f: mov r12, qword ptr [rbp - 0x80]
    r12 = v7453;

    // 0x140c13377: xor r13, r15
    r13 = t431;

    // 0x140c1337a: imul r13, r8
    r13 = t432;

    // 0x140c1337e: and dl, bl
    rdx = t433;

    // 0x140c13380: xor r13, rax
    r13 = t434;

    // 0x140c13393: sete r8b
    r8 = t435;

    // 0x140c13397: movzx ecx, dl
    rcx = t436;

    // 0x140c1339a: and r8d, ecx
    r8 = t437;

    // 0x140c133a7: xor rsi, r15
    rsi = t438;

    // 0x140c133aa: imul rsi, r15
    rsi = t439;

    // 0x140c133ae: mov rcx, rsi
    rcx = v8847;

    // 0x140c133b1: shr rcx, 0x3c
    rcx = t440;

    // 0x140c133b5: mov rdx, rsi
    rdx = v8847;

    // 0x140c133b8: shr rdx, 0x20
    rdx = t441;

    // 0x140c133bc: shr rdx, cl
    rdx = t442;

    // 0x140c133bf: xor rdx, rsi
    rdx = t443;

    // 0x140c133c2: imul rdx, r15
    rdx = t444;

    // 0x140c133c6: xor rdx, rax
    rdx = t445;

    // 0x140c133c9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8248;

    // 0x140c133cd: add rsi, qword ptr [rbp - 0x68]
    rsi = t446;

    // 0x140c133d1: sub rdx, qword ptr [rbp - 0x38]
    rdx = t447;

    // 0x140c133d5: mov rax, rdx
    rax = v8904;

    // 0x140c133d8: sub rax, rsi
    rax = t448;

    // 0x140c133db: sub rax, r9
    rax = t449;

    // 0x140c133de: sub rax, r10
    rax = t450;

    // 0x140c133e1: sub rax, rdi
    rax = t451;

    // 0x140c133ee: add rcx, rax
    rcx = t452;

    // 0x140c133f1: mov rax, rsi
    rax = v8896;

    // 0x140c133f4: add rax, qword ptr [rbp - 0x18]
    rax = t453;

    // 0x140c133f8: add rax, qword ptr [rbp - 0x48]
    rax = t454;

    // 0x140c133fc: add rax, rdi
    rax = t455;

    // 0x140c13409: add rdi, rax
    rdi = t456;

    // 0x140c1340c: imul rcx, r8
    rcx = t457;

    // 0x140c13410: add rdi, rcx
    rdi = t458;

    // 0x140c13413: or r11, qword ptr [rbp - 0x58]
    r11 = t459;

    // 0x140c13417: mov r14, qword ptr [rbp - 0x40]
    r14 = v6698;

    // 0x140c1341b: mov ecx, r14d
    rcx = t460;

    // 0x140c1341e: not cl
    rcx = t461;

    // 0x140c13420: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7197;

    // 0x140c13427: mov r10, qword ptr [rbp - 0x28]
    r10 = v7184;

    // 0x140c1342b: sub r10, r15
    r10 = t462;

    // 0x140c1342e: mov rax, r8
    rax = v8831;

    // 0x140c13431: or rax, qword ptr [rbp - 0x10]
    rax = t463;

    // 0x140c13435: mov r9b, byte ptr [rbp - 2]
    r9 = t464;

    // 0x140c13439: or cl, r9b
    rcx = t465;

    // 0x140c1343c: or r11, qword ptr [rbp - 0x60]
    r11 = t466;

    // 0x140c13440: setne sil
    rsi = t467;

    // 0x140c13444: or sil, r9b
    rsi = t468;

    // 0x140c13447: and sil, cl
    rsi = t469;

    // 0x140c1344a: movzx esi, sil
    rsi = t470;

    // 0x140c1344e: or rsi, rax
    rsi = t471;

    // 0x140c13451: mov rcx, r10
    rcx = v9022;

    // 0x140c13454: imul rcx, rsi
    rcx = t472;

    // 0x140c13458: add rcx, r15
    rcx = t473;

    // 0x140c1345b: mov rbx, rcx
    rbx = v9088;

    // 0x140c1345e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v7223;

    // 0x140c13465: mov ecx, r13d
    rcx = t474;

    // 0x140c1346e: mov r10, rcx
    r10 = v9101;

    // 0x140c13471: or r10, r9
    r10 = t475;

    // 0x140c13474: neg r10
    r10 = t476;

    // 0x140c13477: add r10, rcx
    r10 = t477;

    // 0x140c1347a: add r10, 0x1fff
    r10 = t478;

    // 0x140c13481: add rcx, r9
    rcx = t479;

    // 0x140c1348a: setb r11b
    r11 = t480;

    // 0x140c13491: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7182;

    // 0x140c1349c: sbb r11d, 0
    r11 = t481;

    // 0x140c134af: and rcx, r10
    rcx = t482;

    // 0x140c134b2: shl r11, 0x23
    r11 = t483;

    // 0x140c134b6: or rcx, r11
    rcx = t484;

    // 0x140c134b9: mov r9, qword ptr [rbp - 0x90]
    r9 = v7236;

    // 0x140c134c0: mov r10, r15
    r10 = v9018;

    // 0x140c134c3: sub r9, r15
    r9 = t485;

    // 0x140c134c6: imul r9, rsi
    r9 = t486;

    // 0x140c134ca: add r9, r15
    r9 = t487;

    // 0x140c134cd: mov r15, r9
    r15 = v9243;

    // 0x140c134d0: mov r9, r10
    r9 = v9229;

    // 0x140c134d3: sub r9, rcx
    r9 = t488;

    // 0x140c134d6: imul r9, rsi
    r9 = t489;

    // 0x140c134da: add r9, rcx
    r9 = t490;

    // 0x140c134ec: xor rcx, r14
    rcx = t491;

    // 0x140c134ef: mov r11, r13
    r11 = v9098;

    // 0x140c134f2: mov r9, r13
    r9 = v9098;

    // 0x140c134f5: sub r9, rcx
    r9 = t492;

    // 0x140c13502: add r10, r9
    r10 = t493;

    // 0x140c1350f: add r9, rcx
    r9 = t494;

    // 0x140c13512: imul r10, rsi
    r10 = t495;

    // 0x140c13516: add r9, r10
    r9 = t496;

    // 0x140c13533: xor r9, r14
    r9 = t497;

    // 0x140c13540: xor r10, r14
    r10 = t498;

    // 0x140c13543: mov ecx, r14d
    rcx = t499;

    // 0x140c13546: xor cl, 0x19
    rcx = t500;

    // 0x140c13549: add cl, 0x81
    rcx = t501;

    // 0x140c1354c: shr r11, cl
    r11 = t502;

    // 0x140c1354f: mov rcx, r11
    rcx = v9397;

    // 0x140c13552: mov r11, qword ptr [rbp - 0x30]
    r11 = v7238;

    // 0x140c13556: sub r11, rcx
    r11 = t503;

    // 0x140c13559: imul r11, rsi
    r11 = t504;

    // 0x140c1355d: add r11, rcx
    r11 = t505;

    // 0x140c13568: sub r10, r9
    r10 = t506;

    // 0x140c13575: add rcx, r10
    rcx = t507;

    // 0x140c13582: add rsi, r9
    rsi = t508;

    // 0x140c13585: imul rcx, rax
    rcx = t509;

    // 0x140c13589: add rsi, rcx
    rsi = t510;

    // 0x140c13599: sub rcx, qword ptr [rbp - 0x38]
    rcx = t511;

    // 0x140c1359d: imul rcx, qword ptr [rbp - 0x10]
    rcx = t512;

    // 0x140c135a2: sub rdx, rcx
    rdx = t513;

    // 0x140c135af: add rsi, rdx
    rsi = t514;

    // 0x140c135b2: imul rsi, r8
    rsi = t515;

    // 0x140c135b6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v7210;

    // 0x140c135bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7472;

    // 0x140c135c1: add rdx, r8
    rdx = t516;

    // 0x140c135c4: add rdx, rcx
    rdx = t517;

    // 0x140c135d1: add rcx, rdx
    rcx = t518;

    // 0x140c135d4: add rcx, rsi
    rcx = t519;

    // 0x140c135df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7914;

    // 0x140c135e3: or rsi, qword ptr [rbp - 0x98]
    rsi = t520;

    // 0x140c135ea: mov r9, qword ptr [rbp - 0x20]
    r9 = v8399;

    // 0x140c135ee: or r9, qword ptr [rbp - 0x70]
    r9 = t521;

    // 0x140c135fc: imul rcx, rsi
    rcx = t522;

    // 0x140c1360a: imul rsi, rdx
    rsi = t523;

    // 0x140c13618: add rdx, rsi
    rdx = t524;

    // 0x140c1361b: imul rdx, r9
    rdx = t525;

    // 0x140c1361f: sub rsi, rdx
    rsi = t526;

    // 0x140c13622: mov r9, rsi
    r9 = v9619;

    // 0x140c1362f: add rsi, r9
    rsi = t527;

    // 0x140c13632: imul rsi, rax
    rsi = t528;

    // 0x140c13636: add rcx, r8
    rcx = t529;

    // 0x140c13639: add rcx, rdx
    rcx = t530;

    // 0x140c1363c: add rcx, rsi
    rcx = t531;

    // 0x140c13649: add rax, rcx
    rax = t532;

    // 0x140c1364c: add rax, rdi
    rax = t533;

    // 0x140c13656: pop rbp
    rbp = v5770;

    // 0x1403e59f8: mov rsp, r12
    rsp = v9171;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9096;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9267;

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
    r9 = v9331;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9251;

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
    rdx = v9420;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e5a08: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t548;
    *(uint8_t*)0x7fff001fee96 = t549;
    *(uint8_t*)0x7fff001fee95 = t550;
    *(uint8_t*)0x7fff001fee94 = t551;
    *(uint8_t*)0x7fff001fee93 = t552;
    *(uint8_t*)0x7fff001fee92 = t553;
    *(uint8_t*)0x7fff001fee91 = t554;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t555;
    *(uint8_t*)0x7fff001feece = t556;
    *(uint8_t*)0x7fff001feecd = t557;
    *(uint8_t*)0x7fff001feecc = t558;
    *(uint8_t*)0x7fff001feecb = t559;
    *(uint8_t*)0x7fff001feeca = t560;
    *(uint8_t*)0x7fff001feec9 = t561;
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
    *(uint8_t*)0x7fff001fee27 = t562;
    *(uint8_t*)0x7fff001fee26 = t563;
    *(uint8_t*)0x7fff001fee25 = t564;
    *(uint8_t*)0x7fff001fee24 = t565;
    *(uint8_t*)0x7fff001fee23 = t566;
    *(uint8_t*)0x7fff001fee22 = t567;
    *(uint8_t*)0x7fff001fee21 = t568;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t569;
    *(uint8_t*)0x7fff001fef2e = t570;
    *(uint8_t*)0x7fff001fef2d = t571;
    *(uint8_t*)0x7fff001fef2c = t572;
    *(uint8_t*)0x7fff001fef2b = t573;
    *(uint8_t*)0x7fff001fef2a = t574;
    *(uint8_t*)0x7fff001fef29 = t575;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t576;
    *(uint8_t*)0x7fff001fef3e = t577;
    *(uint8_t*)0x7fff001fef3d = t578;
    *(uint8_t*)0x7fff001fef3c = t579;
    *(uint8_t*)0x7fff001fef3b = t580;
    *(uint8_t*)0x7fff001fef3a = t581;
    *(uint8_t*)0x7fff001fef39 = t582;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t583;
    *(uint8_t*)0x7fff001fef46 = t584;
    *(uint8_t*)0x7fff001fef45 = t585;
    *(uint8_t*)0x7fff001fef44 = t586;
    *(uint8_t*)0x7fff001fef43 = t587;
    *(uint8_t*)0x7fff001fef42 = t588;
    *(uint8_t*)0x7fff001fef41 = t589;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t590;
    *(uint8_t*)0x7fff001fef66 = t591;
    *(uint8_t*)0x7fff001fef65 = t592;
    *(uint8_t*)0x7fff001fef64 = t593;
    *(uint8_t*)0x7fff001fef63 = t594;
    *(uint8_t*)0x7fff001fef62 = t595;
    *(uint8_t*)0x7fff001fef61 = t596;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t597;
    *(uint8_t*)0x7fff001fef96 = t598;
    *(uint8_t*)0x7fff001fef95 = t599;
    *(uint8_t*)0x7fff001fef94 = t600;
    *(uint8_t*)0x7fff001fef93 = t601;
    *(uint8_t*)0x7fff001fef92 = t602;
    *(uint8_t*)0x7fff001fef91 = t603;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t604;
    *(uint8_t*)0x7fff001fef9e = t605;
    *(uint8_t*)0x7fff001fef9d = t606;
    *(uint8_t*)0x7fff001fef9c = t607;
    *(uint8_t*)0x7fff001fef9b = t608;
    *(uint8_t*)0x7fff001fef9a = t609;
    *(uint8_t*)0x7fff001fef99 = t610;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t611;
    *(uint8_t*)0x7fff001fefb6 = t612;
    *(uint8_t*)0x7fff001fefb5 = t613;
    *(uint8_t*)0x7fff001fefb4 = t614;
    *(uint8_t*)0x7fff001fefb3 = t615;
    *(uint8_t*)0x7fff001fefb2 = t616;
    *(uint8_t*)0x7fff001fefb1 = t617;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404443d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140205383: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140205394: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c12c73: push rbp
    *(uint8_t*)0x7fff001fee37 = t590;
    *(uint8_t*)0x7fff001fee36 = t591;
    *(uint8_t*)0x7fff001fee35 = t592;
    *(uint8_t*)0x7fff001fee34 = t593;
    *(uint8_t*)0x7fff001fee33 = t594;
    *(uint8_t*)0x7fff001fee32 = t595;
    *(uint8_t*)0x7fff001fee31 = t596;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c12ca5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9a1d7019b83eeec2;

    // 0x140c12cc2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa4333c6b71b344a2;

    // 0x140c12cc9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x140c12cd7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa4333c6b71b344a1;

    // 0x140c12ce5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x140c12cf0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x140c12e40: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v3278;

    // 0x140c12e49: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t625;
    *(uint8_t*)0x7fff001fed96 = t626;
    *(uint8_t*)0x7fff001fed95 = t627;
    *(uint8_t*)0x7fff001fed94 = t628;
    *(uint8_t*)0x7fff001fed93 = t629;
    *(uint8_t*)0x7fff001fed92 = t630;
    *(uint8_t*)0x7fff001fed91 = t631;
    *(uint64_t*)0x7fff001fed90 = v3291;

    // 0x140c12e58: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3304;

    // 0x140c12e66: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t632;
    *(uint8_t*)0x7fff001fed86 = t633;
    *(uint8_t*)0x7fff001fed85 = t634;
    *(uint8_t*)0x7fff001fed84 = t635;
    *(uint8_t*)0x7fff001fed83 = t636;
    *(uint8_t*)0x7fff001fed82 = t637;
    *(uint8_t*)0x7fff001fed81 = t638;
    *(uint64_t*)0x7fff001fed80 = v3317;

    // 0x140c12e7b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t639;
    *(uint8_t*)0x7fff001fee06 = t640;
    *(uint8_t*)0x7fff001fee05 = t641;
    *(uint8_t*)0x7fff001fee04 = t642;
    *(uint8_t*)0x7fff001fee03 = t643;
    *(uint8_t*)0x7fff001fee02 = t644;
    *(uint8_t*)0x7fff001fee01 = t645;
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x140c12e7f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v3276;

    // 0x140c12e93: mov qword ptr [rcx + r10], r11
    *(uint64_t*)0x7fff001fed70 = v3001;

    // 0x140c12eab: cmp r8, rax
    *(bytes<0>*)<sym> = t646;

    // 0x140c12eb6: and eax, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x140c12f18: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3509;

    // 0x140c12f3c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3547;

    // 0x140c12f43: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t648;
    *(uint8_t*)0x7fff001fee1e = t649;
    *(uint8_t*)0x7fff001fee1d = t650;
    *(uint8_t*)0x7fff001fee1c = t651;
    *(uint8_t*)0x7fff001fee1b = t652;
    *(uint8_t*)0x7fff001fee1a = t653;
    *(uint8_t*)0x7fff001fee19 = t654;
    *(uint64_t*)0x7fff001fee18 = v3566;

    // 0x140c12f56: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfb49155a45aaa75e;

    // 0x140c13006: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3793;

    // 0x140c13017: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t655;
    *(uint8_t*)0x7fff001fedfe = t656;
    *(uint8_t*)0x7fff001fedfd = t657;
    *(uint8_t*)0x7fff001fedfc = t658;
    *(uint8_t*)0x7fff001fedfb = t659;
    *(uint8_t*)0x7fff001fedfa = t660;
    *(uint8_t*)0x7fff001fedf9 = t661;
    *(uint64_t*)0x7fff001fedf8 = v3585;

    // 0x140c1302c: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3840;

    // 0x140c13040: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3330;

    // 0x140c1307a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x31199725f37d2c37;

    // 0x140c130aa: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4003;

    // 0x140c1313b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t662;
    *(uint8_t*)0x7fff001fedde = t663;
    *(uint8_t*)0x7fff001feddd = t664;
    *(uint8_t*)0x7fff001feddc = t665;
    *(uint8_t*)0x7fff001feddb = t666;
    *(uint8_t*)0x7fff001fedda = t667;
    *(uint8_t*)0x7fff001fedd9 = t668;
    *(uint64_t*)0x7fff001fedd8 = v4172;

    // 0x140c131a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t669;
    *(uint8_t*)0x7fff001fedd6 = t670;
    *(uint8_t*)0x7fff001fedd5 = t671;
    *(uint8_t*)0x7fff001fedd4 = t672;
    *(uint8_t*)0x7fff001fedd3 = t673;
    *(uint8_t*)0x7fff001fedd2 = t674;
    *(uint8_t*)0x7fff001fedd1 = t675;
    *(uint64_t*)0x7fff001fedd0 = v4292;

    // 0x140c131bf: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4337;

    // 0x140c131c6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x140c131e5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4394;

    // 0x140c13236: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4484;

    // 0x140c1325f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4550;

    // 0x140c13328: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4779;

    // 0x140c13373: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0xfc;
    *(uint8_t*)0x7fff001fed75 = 0xf0;
    *(uint8_t*)0x7fff001fed74 = 0xe0;
    *(uint8_t*)0x7fff001fed73 = 0x92;
    *(uint8_t*)0x7fff001fed72 = 0x9d;
    *(uint8_t*)0x7fff001fed71 = 0x9c;
    *(uint64_t*)0x7fff001fed70 = v4851;

    // 0x140c13390: cmp r13, rcx
    *(bytes<0>*)<sym> = t676;

    // 0x140c1344a: movzx esi, sil
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x140c13465: mov ecx, r13d
    *(bytes<0>*)<sym> = t679;

    // 0x140c13487: cmp rcx, r9
    *(bytes<0>*)<sym> = t680;

    // 0x140c1348e: cmp rcx, r10
    *(bytes<0>*)<sym> = t681;

    // 0x140c13498: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t682;
    *(uint8_t*)0x7fff001fee46 = t683;
    *(uint8_t*)0x7fff001fee45 = t684;
    *(uint8_t*)0x7fff001fee44 = t685;
    *(uint8_t*)0x7fff001fee43 = t686;
    *(uint8_t*)0x7fff001fee42 = t687;
    *(uint8_t*)0x7fff001fee41 = t688;
    *(uint64_t*)0x7fff001fee40 = v5075;

    // 0x140c1349c: sbb r11d, 0
    *(bytes<0>*)<sym> = t689;

    // 0x140c134a0: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t690;
    *(uint8_t*)0x7fff001fee4e = t691;
    *(uint8_t*)0x7fff001fee4d = t692;
    *(uint8_t*)0x7fff001fee4c = t693;
    *(uint8_t*)0x7fff001fee4b = t694;
    *(uint8_t*)0x7fff001fee4a = t695;
    *(uint8_t*)0x7fff001fee49 = t696;
    *(uint64_t*)0x7fff001fee48 = v5174;

    // 0x140c134dd: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t697;
    *(uint8_t*)0x7fff001fee76 = t698;
    *(uint8_t*)0x7fff001fee75 = t699;
    *(uint8_t*)0x7fff001fee74 = t700;
    *(uint8_t*)0x7fff001fee73 = t701;
    *(uint8_t*)0x7fff001fee72 = t702;
    *(uint8_t*)0x7fff001fee71 = t703;
    *(uint64_t*)0x7fff001fee70 = v5345;

    // 0x140c13519: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t704;
    *(uint8_t*)0x7fff001fef2e = t705;
    *(uint8_t*)0x7fff001fef2d = t706;
    *(uint8_t*)0x7fff001fef2c = t707;
    *(uint8_t*)0x7fff001fef2b = t708;
    *(uint8_t*)0x7fff001fef2a = t709;
    *(uint8_t*)0x7fff001fef29 = t710;
    *(uint64_t*)0x7fff001fef28 = v5409;

    // 0x140c13521: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t711;
    *(uint8_t*)0x7fff001fef36 = t712;
    *(uint8_t*)0x7fff001fef35 = t713;
    *(uint8_t*)0x7fff001fef34 = t714;
    *(uint8_t*)0x7fff001fef33 = t715;
    *(uint8_t*)0x7fff001fef32 = t716;
    *(uint8_t*)0x7fff001fef31 = t717;
    *(uint64_t*)0x7fff001fef30 = v5329;

    // 0x140c13560: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t718;
    *(uint8_t*)0x7fff001fefb6 = t719;
    *(uint8_t*)0x7fff001fefb5 = t720;
    *(uint8_t*)0x7fff001fefb4 = t721;
    *(uint8_t*)0x7fff001fefb3 = t722;
    *(uint8_t*)0x7fff001fefb2 = t723;
    *(uint8_t*)0x7fff001fefb1 = t724;
    *(uint64_t*)0x7fff001fefb0 = v5497;

    // 0x140c1358c: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5548;

    // 0x140c135d7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t725;
    *(uint8_t*)0x7fff001fefe6 = t726;
    *(uint8_t*)0x7fff001fefe5 = t727;
    *(uint8_t*)0x7fff001fefe4 = t728;
    *(uint8_t*)0x7fff001fefe3 = t729;
    *(uint8_t*)0x7fff001fefe2 = t730;
    *(uint8_t*)0x7fff001fefe1 = t731;
    *(uint64_t*)0x7fff001fefe0 = v5633;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5774;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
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
    *(bytes<0>*)<sym> = t732;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5506;
    *(uint8_t*)0x7fff001fefee = v5507;
    *(uint8_t*)0x7fff001fefed = v5508;
    *(uint8_t*)0x7fff001fefec = v5509;
    *(uint8_t*)0x7fff001fefeb = v5510;
    *(uint8_t*)0x7fff001fefea = v5511;
    *(uint8_t*)0x7fff001fefe9 = v5512;
    *(uint128_t*)0x7fff001fefe8 = v5860;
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
    *(bytes<0>*)<sym> = t733;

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
    *(uint128_t*)0x7fff001fefc8 = v5921;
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
    *(bytes<0>*)<sym> = t734;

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
    *(uint128_t*)0x7fff001fef98 = v6012;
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
    *(bytes<0>*)<sym> = t735;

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
    *(uint128_t*)0x7fff001fef78 = v6073;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t736;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5429;
    *(uint8_t*)0x7fff001fef6e = v5430;
    *(uint8_t*)0x7fff001fef6d = v5431;
    *(uint8_t*)0x7fff001fef6c = v5432;
    *(uint8_t*)0x7fff001fef6b = v5433;
    *(uint8_t*)0x7fff001fef6a = v5434;
    *(uint8_t*)0x7fff001fef69 = v5435;
    *(uint128_t*)0x7fff001fef68 = v6104;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t737;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5418;
    *(uint8_t*)0x7fff001fef66 = v5419;
    *(uint8_t*)0x7fff001fef65 = v5420;
    *(uint8_t*)0x7fff001fef64 = v5421;
    *(uint8_t*)0x7fff001fef63 = v5422;
    *(uint8_t*)0x7fff001fef62 = v5423;
    *(uint8_t*)0x7fff001fef61 = v5424;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6135;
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
    *(bytes<0>*)<sym> = t738;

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
    *(uint128_t*)0x7fff001feef8 = v6316;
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
    *(bytes<0>*)<sym> = t739;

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
    *(uint128_t*)0x7fff001feec8 = v6407;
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
    *(bytes<0>*)<sym> = t740;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5354;
    *(uint8_t*)0x7fff001feeae = v5355;
    *(uint8_t*)0x7fff001feead = v5356;
    *(uint8_t*)0x7fff001feeac = v5357;
    *(uint8_t*)0x7fff001feeab = v5358;
    *(uint8_t*)0x7fff001feeaa = v5359;
    *(uint8_t*)0x7fff001feea9 = v5360;
    *(uint128_t*)0x7fff001feea8 = v6468;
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
    *(bytes<0>*)<sym> = t741;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5272;
    *(uint8_t*)0x7fff001fee86 = v5273;
    *(uint8_t*)0x7fff001fee85 = v5274;
    *(uint8_t*)0x7fff001fee84 = v5275;
    *(uint8_t*)0x7fff001fee83 = v5276;
    *(uint8_t*)0x7fff001fee82 = v5277;
    *(uint8_t*)0x7fff001fee81 = v5278;
    *(uint8_t*)0x7fff001fee7f = v5252;
    *(uint8_t*)0x7fff001fee7e = v5253;
    *(uint8_t*)0x7fff001fee7d = v5254;
    *(uint8_t*)0x7fff001fee7c = v5255;
    *(uint8_t*)0x7fff001fee7b = v5256;
    *(uint8_t*)0x7fff001fee7a = v5257;
    *(uint8_t*)0x7fff001fee79 = v5258;
    *(uint128_t*)0x7fff001fee78 = v6559;

    // 0x14116d6c1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t742;
    *(uint8_t*)0x7fff001fee7e = t743;
    *(uint8_t*)0x7fff001fee7d = t744;
    *(uint8_t*)0x7fff001fee7c = t745;
    *(uint8_t*)0x7fff001fee7b = t746;
    *(uint8_t*)0x7fff001fee7a = t747;
    *(uint8_t*)0x7fff001fee79 = t748;
    *(uint64_t*)0x7fff001fee78 = v6614;

    // 0x14116d6d2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t749;
    *(uint8_t*)0x7fff001ff016 = t750;
    *(uint8_t*)0x7fff001ff015 = t751;
    *(uint8_t*)0x7fff001ff014 = t752;
    *(uint8_t*)0x7fff001ff013 = t753;
    *(uint8_t*)0x7fff001ff012 = t754;
    *(uint8_t*)0x7fff001ff011 = t755;
    *(uint64_t*)0x7fff001ff010 = v6635;

    // 0x140c12c73: push rbp
    *(uint8_t*)0x7fff001fee67 = t756;
    *(uint8_t*)0x7fff001fee66 = t757;
    *(uint8_t*)0x7fff001fee65 = t758;
    *(uint8_t*)0x7fff001fee64 = t759;
    *(uint8_t*)0x7fff001fee63 = t760;
    *(uint8_t*)0x7fff001fee62 = t761;
    *(uint8_t*)0x7fff001fee61 = t762;
    *(uint64_t*)0x7fff001fee60 = v5770;

    // 0x140c12ca5: cmp r15, rax
    *(bytes<0>*)<sym> = t763;

    // 0x140c12cab: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee5f = t764;
    *(uint8_t*)0x7fff001fee5f = t764;

    // 0x140c12cc2: cmp r15, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x140c12cc9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee40 = v6744;

    // 0x140c12cd7: cmp r15, rcx
    *(bytes<0>*)<sym> = t766;

    // 0x140c12cdd: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee5e = t767;
    *(uint8_t*)0x7fff001fee5e = t767;

    // 0x140c12ce2: movzx edx, cl
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x140c12ce5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = t770;
    *(uint8_t*)0x7fff001fee56 = t771;
    *(uint8_t*)0x7fff001fee55 = t772;
    *(uint8_t*)0x7fff001fee54 = t773;
    *(uint8_t*)0x7fff001fee53 = t774;
    *(uint8_t*)0x7fff001fee52 = t775;
    *(uint8_t*)0x7fff001fee51 = t776;
    *(uint64_t*)0x7fff001fee50 = v6782;

    // 0x140c12cf0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee48 = v6696;

    // 0x140c12e40: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee3f = t777;
    *(uint8_t*)0x7fff001fee3e = t778;
    *(uint8_t*)0x7fff001fee3d = t779;
    *(uint8_t*)0x7fff001fee3c = t780;
    *(uint8_t*)0x7fff001fee3b = t781;
    *(uint8_t*)0x7fff001fee3a = t782;
    *(uint8_t*)0x7fff001fee39 = t783;
    *(uint64_t*)0x7fff001fee38 = v7184;

    // 0x140c12e49: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fedc7 = t784;
    *(uint8_t*)0x7fff001fedc6 = t785;
    *(uint8_t*)0x7fff001fedc5 = t786;
    *(uint8_t*)0x7fff001fedc4 = t787;
    *(uint8_t*)0x7fff001fedc3 = t788;
    *(uint8_t*)0x7fff001fedc2 = t789;
    *(uint8_t*)0x7fff001fedc1 = t790;
    *(uint64_t*)0x7fff001fedc0 = v7197;

    // 0x140c12e58: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v7210;

    // 0x140c12e66: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fedb7 = t791;
    *(uint8_t*)0x7fff001fedb6 = t792;
    *(uint8_t*)0x7fff001fedb5 = t793;
    *(uint8_t*)0x7fff001fedb4 = t794;
    *(uint8_t*)0x7fff001fedb3 = t795;
    *(uint8_t*)0x7fff001fedb2 = t796;
    *(uint8_t*)0x7fff001fedb1 = t797;
    *(uint64_t*)0x7fff001fedb0 = v7223;

    // 0x140c12e7b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee37 = t798;
    *(uint8_t*)0x7fff001fee36 = t799;
    *(uint8_t*)0x7fff001fee35 = t800;
    *(uint8_t*)0x7fff001fee34 = t801;
    *(uint8_t*)0x7fff001fee33 = t802;
    *(uint8_t*)0x7fff001fee32 = t803;
    *(uint8_t*)0x7fff001fee31 = t804;
    *(uint64_t*)0x7fff001fee30 = v7238;

    // 0x140c12e7f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v7182;

    // 0x140c12e93: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001feda7 = t805;
    *(uint8_t*)0x7fff001feda6 = t806;
    *(uint8_t*)0x7fff001feda5 = t807;
    *(uint8_t*)0x7fff001feda4 = t808;
    *(uint8_t*)0x7fff001feda3 = t809;
    *(uint8_t*)0x7fff001feda2 = t810;
    *(uint8_t*)0x7fff001feda1 = t811;
    *(uint64_t*)0x7fff001feda0 = v6907;

    // 0x140c12eab: cmp r8, rax
    *(bytes<0>*)<sym> = t812;

    // 0x140c12eb6: and eax, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x140c12f18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001feddf = t814;
    *(uint8_t*)0x7fff001fedde = t815;
    *(uint8_t*)0x7fff001feddd = t816;
    *(uint8_t*)0x7fff001feddc = t817;
    *(uint8_t*)0x7fff001feddb = t818;
    *(uint8_t*)0x7fff001fedda = t819;
    *(uint8_t*)0x7fff001fedd9 = t820;
    *(uint64_t*)0x7fff001fedd8 = v7415;

    // 0x140c12f3c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = t821;
    *(uint8_t*)0x7fff001fede6 = t822;
    *(uint8_t*)0x7fff001fede5 = t823;
    *(uint8_t*)0x7fff001fede4 = t824;
    *(uint8_t*)0x7fff001fede3 = t825;
    *(uint8_t*)0x7fff001fede2 = t826;
    *(uint8_t*)0x7fff001fede1 = t827;
    *(uint64_t*)0x7fff001fede0 = v7453;

    // 0x140c12f43: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = t828;
    *(uint8_t*)0x7fff001fee4e = t829;
    *(uint8_t*)0x7fff001fee4d = t830;
    *(uint8_t*)0x7fff001fee4c = t831;
    *(uint8_t*)0x7fff001fee4b = t832;
    *(uint8_t*)0x7fff001fee4a = t833;
    *(uint8_t*)0x7fff001fee49 = t834;
    *(uint64_t*)0x7fff001fee48 = v7472;

    // 0x140c12f56: cmp r15, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x140c13000: mov r8d, r15d
    *(bytes<0>*)<sym> = t836;

    // 0x140c13003: and r8d, eax
    *(bytes<0>*)<sym> = t837;

    // 0x140c13006: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fedcf = t838;
    *(uint8_t*)0x7fff001fedce = t839;
    *(uint8_t*)0x7fff001fedcd = t840;
    *(uint8_t*)0x7fff001fedcc = t841;
    *(uint8_t*)0x7fff001fedcb = t842;
    *(uint8_t*)0x7fff001fedca = t843;
    *(uint8_t*)0x7fff001fedc9 = t844;
    *(uint64_t*)0x7fff001fedc8 = v7701;

    // 0x140c13017: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fee2f = t845;
    *(uint8_t*)0x7fff001fee2e = t846;
    *(uint8_t*)0x7fff001fee2d = t847;
    *(uint8_t*)0x7fff001fee2c = t848;
    *(uint8_t*)0x7fff001fee2b = t849;
    *(uint8_t*)0x7fff001fee2a = t850;
    *(uint8_t*)0x7fff001fee29 = t851;
    *(uint64_t*)0x7fff001fee28 = v7491;

    // 0x140c1302c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedff = t852;
    *(uint8_t*)0x7fff001fedfe = t853;
    *(uint8_t*)0x7fff001fedfd = t854;
    *(uint8_t*)0x7fff001fedfc = t855;
    *(uint8_t*)0x7fff001fedfb = t856;
    *(uint8_t*)0x7fff001fedfa = t857;
    *(uint8_t*)0x7fff001fedf9 = t858;
    *(uint64_t*)0x7fff001fedf8 = v7748;

    // 0x140c13040: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001fedd7 = t859;
    *(uint8_t*)0x7fff001fedd6 = t860;
    *(uint8_t*)0x7fff001fedd5 = t861;
    *(uint8_t*)0x7fff001fedd4 = t862;
    *(uint8_t*)0x7fff001fedd3 = t863;
    *(uint8_t*)0x7fff001fedd2 = t864;
    *(uint8_t*)0x7fff001fedd1 = t865;
    *(uint64_t*)0x7fff001fedd0 = v7236;

    // 0x140c1307a: cmp r9, rcx
    *(bytes<0>*)<sym> = t866;

    // 0x140c130a5: movzx eax, al
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x140c130a8: and edx, eax
    *(bytes<0>*)<sym> = t869;

    // 0x140c130aa: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedef = t870;
    *(uint8_t*)0x7fff001fedee = t871;
    *(uint8_t*)0x7fff001feded = t872;
    *(uint8_t*)0x7fff001fedec = t873;
    *(uint8_t*)0x7fff001fedeb = t874;
    *(uint8_t*)0x7fff001fedea = t875;
    *(uint8_t*)0x7fff001fede9 = t876;
    *(uint64_t*)0x7fff001fede8 = v7914;

    // 0x140c1313b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee0f = t877;
    *(uint8_t*)0x7fff001fee0e = t878;
    *(uint8_t*)0x7fff001fee0d = t879;
    *(uint8_t*)0x7fff001fee0c = t880;
    *(uint8_t*)0x7fff001fee0b = t881;
    *(uint8_t*)0x7fff001fee0a = t882;
    *(uint8_t*)0x7fff001fee09 = t883;
    *(uint64_t*)0x7fff001fee08 = v8083;

    // 0x140c131a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = t884;
    *(uint8_t*)0x7fff001fee06 = t885;
    *(uint8_t*)0x7fff001fee05 = t886;
    *(uint8_t*)0x7fff001fee04 = t887;
    *(uint8_t*)0x7fff001fee03 = t888;
    *(uint8_t*)0x7fff001fee02 = t889;
    *(uint8_t*)0x7fff001fee01 = t890;
    *(uint64_t*)0x7fff001fee00 = v8203;

    // 0x140c131bf: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fee17 = t891;
    *(uint8_t*)0x7fff001fee16 = t892;
    *(uint8_t*)0x7fff001fee15 = t893;
    *(uint8_t*)0x7fff001fee14 = t894;
    *(uint8_t*)0x7fff001fee13 = t895;
    *(uint8_t*)0x7fff001fee12 = t896;
    *(uint8_t*)0x7fff001fee11 = t897;
    *(uint64_t*)0x7fff001fee10 = v8248;

    // 0x140c131c6: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fee27 = t898;
    *(uint8_t*)0x7fff001fee26 = t899;
    *(uint8_t*)0x7fff001fee25 = t900;
    *(uint8_t*)0x7fff001fee24 = t901;
    *(uint8_t*)0x7fff001fee23 = t902;
    *(uint8_t*)0x7fff001fee22 = t903;
    *(uint8_t*)0x7fff001fee21 = t904;
    *(uint64_t*)0x7fff001fee20 = v6698;

    // 0x140c131ca: mov eax, ebx
    *(bytes<0>*)<sym> = t905;

    // 0x140c131e2: movzx eax, al
    *(bytes<0>*)<sym> = t906;
    *(bytes<0>*)<sym> = t907;

    // 0x140c131e5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedf7 = t908;
    *(uint8_t*)0x7fff001fedf6 = t909;
    *(uint8_t*)0x7fff001fedf5 = t910;
    *(uint8_t*)0x7fff001fedf4 = t911;
    *(uint8_t*)0x7fff001fedf3 = t912;
    *(uint8_t*)0x7fff001fedf2 = t913;
    *(uint8_t*)0x7fff001fedf1 = t914;
    *(uint64_t*)0x7fff001fedf0 = v8308;

    // 0x140c13233: and ecx, r10d
    *(bytes<0>*)<sym> = t915;

    // 0x140c13236: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee47 = t916;
    *(uint8_t*)0x7fff001fee46 = t917;
    *(uint8_t*)0x7fff001fee45 = t918;
    *(uint8_t*)0x7fff001fee44 = t919;
    *(uint8_t*)0x7fff001fee43 = t920;
    *(uint8_t*)0x7fff001fee42 = t921;
    *(uint8_t*)0x7fff001fee41 = t922;
    *(uint64_t*)0x7fff001fee40 = v8399;

    // 0x140c1325f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee1f = t923;
    *(uint8_t*)0x7fff001fee1e = t924;
    *(uint8_t*)0x7fff001fee1d = t925;
    *(uint8_t*)0x7fff001fee1c = t926;
    *(uint8_t*)0x7fff001fee1b = t927;
    *(uint8_t*)0x7fff001fee1a = t928;
    *(uint8_t*)0x7fff001fee19 = t929;
    *(uint64_t*)0x7fff001fee18 = v8465;

    // 0x140c1331b: mov r8d, ebx
    *(bytes<0>*)<sym> = t905;

    // 0x140c13324: movzx esi, r8b
    *(bytes<0>*)<sym> = t930;
    *(bytes<0>*)<sym> = t931;

    // 0x140c13328: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = t932;
    *(uint8_t*)0x7fff001fee56 = t933;
    *(uint8_t*)0x7fff001fee55 = t934;
    *(uint8_t*)0x7fff001fee54 = t935;
    *(uint8_t*)0x7fff001fee53 = t936;
    *(uint8_t*)0x7fff001fee52 = t937;
    *(uint8_t*)0x7fff001fee51 = t938;
    *(uint64_t*)0x7fff001fee50 = v8697;

    // 0x140c13373: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001feda7 = t939;
    *(uint8_t*)0x7fff001feda6 = t940;
    *(uint8_t*)0x7fff001feda5 = t941;
    *(uint8_t*)0x7fff001feda4 = t942;
    *(uint8_t*)0x7fff001feda3 = t943;
    *(uint8_t*)0x7fff001feda2 = t944;
    *(uint8_t*)0x7fff001feda1 = t945;
    *(uint64_t*)0x7fff001feda0 = v8769;

    // 0x140c13390: cmp r13, rcx
    *(bytes<0>*)<sym> = t946;

    // 0x140c13397: movzx ecx, dl
    *(bytes<0>*)<sym> = t947;
    *(bytes<0>*)<sym> = t948;

    // 0x140c1339a: and r8d, ecx
    *(bytes<0>*)<sym> = t949;

    // 0x140c1341b: mov ecx, r14d
    *(bytes<0>*)<sym> = t950;

    // 0x140c1344a: movzx esi, sil
    *(bytes<0>*)<sym> = t951;
    *(bytes<0>*)<sym> = t952;

    // 0x140c13465: mov ecx, r13d
    *(bytes<0>*)<sym> = t953;

    // 0x140c13487: cmp rcx, r9
    *(bytes<0>*)<sym> = t954;

    // 0x140c1348e: cmp rcx, r10
    *(bytes<0>*)<sym> = t955;

    // 0x140c13498: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee7f = t956;
    *(uint8_t*)0x7fff001fee7e = t957;
    *(uint8_t*)0x7fff001fee7d = t958;
    *(uint8_t*)0x7fff001fee7c = t959;
    *(uint8_t*)0x7fff001fee7b = t960;
    *(uint8_t*)0x7fff001fee7a = t961;
    *(uint8_t*)0x7fff001fee79 = t962;
    *(uint64_t*)0x7fff001fee78 = v8996;

    // 0x140c1349c: sbb r11d, 0
    *(bytes<0>*)<sym> = t963;

    // 0x140c134a0: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee87 = t964;
    *(uint8_t*)0x7fff001fee86 = t965;
    *(uint8_t*)0x7fff001fee85 = t966;
    *(uint8_t*)0x7fff001fee84 = t967;
    *(uint8_t*)0x7fff001fee83 = t968;
    *(uint8_t*)0x7fff001fee82 = t969;
    *(uint8_t*)0x7fff001fee81 = t970;
    *(uint64_t*)0x7fff001fee80 = v9096;

    // 0x140c134dd: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001feeaf = t971;
    *(uint8_t*)0x7fff001feeae = t972;
    *(uint8_t*)0x7fff001feead = t973;
    *(uint8_t*)0x7fff001feeac = t974;
    *(uint8_t*)0x7fff001feeab = t975;
    *(uint8_t*)0x7fff001feeaa = t976;
    *(uint8_t*)0x7fff001feea9 = t977;
    *(uint64_t*)0x7fff001feea8 = v9267;

    // 0x140c13519: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef67 = t978;
    *(uint8_t*)0x7fff001fef66 = t979;
    *(uint8_t*)0x7fff001fef65 = t980;
    *(uint8_t*)0x7fff001fef64 = t981;
    *(uint8_t*)0x7fff001fef63 = t982;
    *(uint8_t*)0x7fff001fef62 = t983;
    *(uint8_t*)0x7fff001fef61 = t984;
    *(uint64_t*)0x7fff001fef60 = v9331;

    // 0x140c13521: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef6f = t985;
    *(uint8_t*)0x7fff001fef6e = t986;
    *(uint8_t*)0x7fff001fef6d = t987;
    *(uint8_t*)0x7fff001fef6c = t988;
    *(uint8_t*)0x7fff001fef6b = t989;
    *(uint8_t*)0x7fff001fef6a = t990;
    *(uint8_t*)0x7fff001fef69 = t991;
    *(uint64_t*)0x7fff001fef68 = v9251;

    // 0x140c13543: mov ecx, r14d
    *(bytes<0>*)<sym> = t950;

    // 0x140c13560: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefef = t992;
    *(uint8_t*)0x7fff001fefee = t993;
    *(uint8_t*)0x7fff001fefed = t994;
    *(uint8_t*)0x7fff001fefec = t995;
    *(uint8_t*)0x7fff001fefeb = t996;
    *(uint8_t*)0x7fff001fefea = t997;
    *(uint8_t*)0x7fff001fefe9 = t998;
    *(uint64_t*)0x7fff001fefe8 = v9420;

    // 0x140c1358c: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff017 = t999;
    *(uint8_t*)0x7fff001ff016 = t1000;
    *(uint8_t*)0x7fff001ff015 = t1001;
    *(uint8_t*)0x7fff001ff014 = t1002;
    *(uint8_t*)0x7fff001ff013 = t1003;
    *(uint8_t*)0x7fff001ff012 = t1004;
    *(uint8_t*)0x7fff001ff011 = t1005;
    *(uint64_t*)0x7fff001ff010 = v9471;

    // 0x140c135d7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff01f = t1006;
    *(uint8_t*)0x7fff001ff01e = t1007;
    *(uint8_t*)0x7fff001ff01d = t1008;
    *(uint8_t*)0x7fff001ff01c = t1009;
    *(uint8_t*)0x7fff001ff01b = t1010;
    *(uint8_t*)0x7fff001ff01a = t1011;
    *(uint8_t*)0x7fff001ff019 = t1012;
    *(uint64_t*)0x7fff001ff018 = v9556;

    // 0x1403e59fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x3e;
    *(uint8_t*)0x7fff001fee71 = 0x5a;
    *(uint64_t*)0x7fff001fee70 = 0x1403e5a00;
```
