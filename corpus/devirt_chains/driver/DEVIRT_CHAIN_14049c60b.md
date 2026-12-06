# Devirtualized pseudocode — chain driver_14049c60b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c60b` |
| seed | `0x54bf7259c6b46687` |
| insns_emulated | `4000` |
| expected_insns | `537` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2583e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1516 |
| raw mem_writes | 6216 |
| stmts after lifting | 3160 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 940 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25840
```

## CSE common sub-expressions

```
    t1 = (v3280 ^ v2403)
    t2 = (v3418 + v3457)
    t3 = (v4150 ^ v4146)
    t4 = (v4152 * v4146)
    t5 = (v4163 >> 0x3c)
    t6 = (v4172 >> 0x20)
    t7 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
    t8 = (v4181 ^ v4159)
    t9 = (v4219 * v4146)
   t10 = (v4232 ^ v4230)
   t11 = (v4236 * v4230)
   t12 = (v4247 >> 0x3c)
   t13 = (v4256 >> 0x20)
   t14 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t15 = (v4265 ^ v4243)
   t16 = (v4272 * v4230)
   t17 = (v4279 ^ v4226)
   t18 = (v4292 ^ v4290)
   t19 = (v4294 * v4290)
   t20 = (v4305 >> 0x3c)
   t21 = (v4314 >> 0x20)
   t22 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t23 = (v4330 ^ v4283)
   t24 = (v4323 ^ v4301)
   t25 = (v4339 * v4290)
   t26 = (v4346 ^ v4226)
   t27 = (v4357 ^ v4350)
   t28 = (v4359 | v4332)
   t29 = (v4375 ^ v4373)
   t30 = (v4377 * v4373)
   t31 = (v4388 >> 0x3c)
   t32 = (v4397 >> 0x20)
   t33 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t34 = (v4406 ^ v4384)
   t35 = (v4413 * v4373)
   t36 = (v4420 ^ v4226)
   t37 = (v4431 ^ v4424)
   t38 = (v4433 | v4366)
   t39 = concat(0x0, ((v4494 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v4507)
   t41 = zext<?>(v4515)
   t42 = (v4584 * v4573)
   t43 = (v4711 * v4516)
   t44 = (v4739 + v4747)
   t45 = (v4761 - v4759)
   t46 = (v4763 - v4548)
   t47 = (v4779 + v4771)
   t48 = (v4781 * v4573)
   t49 = (v4820 + v4799)
   t50 = (v4845 - v4843)
   t51 = (v4847 * v4573)
   t52 = (v4855 + v4843)
   t53 = (v4882 * v4516)
   t54 = (v4886 + v4880)
   t55 = (v4573 * v3465)
   t56 = (v4930 + v4922)
   t57 = (v4799 - v5077)
   t58 = (v5093 * v5077)
   t59 = (v5077 + v5089)
   t60 = (v5095 - v5089)
   t61 = (v5107 * v4516)
   t62 = (v5115 + v5099)
   t63 = (v5164 * v4516)
   t64 = (v5182 + v5190)
   t65 = (v5249 * v4516)
   t66 = (v5269 + v5257)
   t67 = (v5277 + v4751)
   t68 = (v5293 + v5285)
   t69 = (v5361 ^ v5342)
   t70 = concat(0x0, ((v5381 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, (((~(v5411) & ~(v5415)) == 1) ? 0x1 : 0x0))
   t72 = (v5461 - v5363)
   t73 = (v5477 + v5469)
   t74 = (v5479 * v5419)
   t75 = (v5363 + v5429)
   t76 = (v5501 + v5487)
   t77 = (v5532 ^ v5342)
   t78 = (v5554 + v5534)
   t79 = (v5564 >> 0x3f)
   t80 = zext<?>(v5865)
   t81 = zext<?>(v5868)
   t82 = (v5911 ^ v5909)
   t83 = (v5913 * v5909)
   t84 = (v5924 >> 0x3c)
   t85 = (v5933 >> 0x20)
   t86 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
   t87 = (v5942 ^ v5920)
   t88 = (v5958 ^ v5956)
   t89 = (v5960 * v5956)
   t90 = (v5971 >> 0x3c)
   t91 = (v5980 >> 0x20)
   t92 = (v5982 >> (zext<64>(extract<7:0>(v5973)) & 0x3f))
   t93 = (v5949 * v5909)
   t94 = (v5989 ^ v5967)
   t95 = (v6000 * v5956)
   t96 = (v5996 ^ v6007)
   t97 = (v6020 ^ v6018)
   t98 = (v6033 * v6018)
   t99 = (v6044 >> 0x3c)
  t100 = (v6053 >> 0x20)
  t101 = (v6055 >> (zext<64>(extract<7:0>(v6046)) & 0x3f))
  t102 = (v6069 ^ v6011)
  t103 = (v6062 ^ v6040)
  t104 = (v6078 * v6018)
  t105 = (v6085 ^ v6007)
  t106 = (v6107 ^ v6089)
  t107 = (v6109 | v6071)
  t108 = (v6125 ^ v6123)
  t109 = (v6127 * v6123)
  t110 = (v6138 >> 0x3c)
  t111 = (v6147 >> 0x20)
  t112 = (v6149 >> (zext<64>(extract<7:0>(v6140)) & 0x3f))
  t113 = (v6156 ^ v6134)
  t114 = (v6163 * v6123)
  t115 = (v6170 ^ v6007)
  t116 = (v6181 ^ v6174)
  t117 = concat(extract<63:8>(v5572), (extract<7:0>(v5572) & 0x1))
  t118 = concat(extract<63:8>(v5572), ((extract<7:0>(v5572) & 0x1) ^ 0x1))
  t119 = zext<?>(v6212)
  t120 = (v6213 | v5878)
  t121 = (v6183 | v6116)
  t122 = concat(0x0, ((v6249 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6255)
  t124 = (v6276 ^ v6278)
  t125 = (v6287 + v6280)
  t126 = (v6289 ^ v2403)
  t127 = zext<?>(v6410)
  t128 = (v6522 ^ v6278)
  t129 = (v6542 - v6524)
  t130 = (v6439 + v6544)
  t131 = (v6582 | v6263)
  t132 = (v6584 * v6602)
  t133 = (v6621 * v6602)
  t134 = (v6604 * v6632)
  t135 = (v6628 + v6634)
  t136 = (v6441 + v6649)
  t137 = (v6869 ^ v6278)
  t138 = (v6882 - v6873)
  t139 = (v6892 + v6884)
  t140 = concat(0x0, (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((~(v6932) & ~(v6936)) == 1) ? 0x1 : 0x0))
  t142 = concat(0xc8395070480c27, ((v6944 == 1) ? 0x1 : 0x0))
  t143 = concat(0xc8395070480c27, (((v6944 == 1) ? 0x1 : 0x0) | (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0)))
  t144 = zext<?>(v6964)
  t145 = (v6894 * v6965)
  t146 = (v6873 + v6971)
  t147 = (v6973 + v6967)
  t148 = (v6989 ^ v6278)
  t149 = (v6998 - v6991)
  t150 = (v7008 + v7000)
  t151 = (v7010 * v6965)
  t152 = (v6991 + v6971)
  t153 = (v7022 + v7018)
  t154 = (v7080 ^ v6278)
  t155 = (v7089 - v7082)
  t156 = (v7099 + v7091)
  t157 = (v7101 * v6965)
  t158 = (v7082 + v6971)
  t159 = (v7113 + v7109)
  t160 = zext<?>(v7150)
  t161 = zext<?>(v7153)
  t162 = zext<?>(v7161)
  t163 = (v7177 ^ v6278)
  t164 = (v7186 - v7179)
  t165 = (v7196 + v7188)
  t166 = (v7198 * v6965)
  t167 = (v7179 + v6971)
  t168 = (v7210 + v7206)
  t169 = (v7241 ^ v6871)
  t170 = (v7250 - v7243)
  t171 = (v7260 + v7252)
  t172 = (v7262 * v6965)
  t173 = (v7243 + v6971)
  t174 = (v7274 + v7270)
  t175 = (v7290 ^ v6871)
  t176 = (v7299 + v7292)
  t177 = (v7322 ^ v6871)
  t178 = (v6880 - v7324)
  t179 = (v7339 + v7331)
  t180 = (v7341 * v6965)
  t181 = (v7324 + v6971)
  t182 = (v7353 + v7349)
  t183 = (v7371 ^ v7369)
  t184 = (v7373 * v7369)
  t185 = (v7384 >> 0x3c)
  t186 = (v7393 >> 0x20)
  t187 = (v7395 >> (zext<64>(extract<7:0>(v7386)) & 0x3f))
  t188 = (v7402 ^ v7380)
  t189 = (v7418 ^ v7416)
  t190 = (v7420 * v7416)
  t191 = (v7431 >> 0x3c)
  t192 = (v7440 >> 0x20)
  t193 = (v7442 >> (zext<64>(extract<7:0>(v7433)) & 0x3f))
  t194 = (v7409 * v7369)
  t195 = (v7449 ^ v7427)
  t196 = (v7460 * v7416)
  t197 = (v7456 ^ v7467)
  t198 = (v7480 ^ v7478)
  t199 = (v7482 * v7478)
  t200 = (v7493 >> 0x3c)
  t201 = (v7502 >> 0x20)
  t202 = (v7504 >> (zext<64>(extract<7:0>(v7495)) & 0x3f))
  t203 = (v7518 ^ v7471)
  t204 = (v7511 ^ v7489)
  t205 = (v7527 * v7478)
  t206 = (v7534 ^ v7467)
  t207 = (v7545 ^ v7538)
  t208 = (v7547 | v7520)
  t209 = (v6411 ^ v7561)
  t210 = (v7563 * v7561)
  t211 = (v7574 >> 0x3c)
  t212 = (v7583 >> 0x20)
  t213 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t214 = (v7592 ^ v7570)
  t215 = (v7599 * v7561)
  t216 = (v7606 ^ v7467)
  t217 = (v7617 ^ v7610)
  t218 = zext<?>(v7626)
  t219 = concat(extract<63:8>(v7627), (extract<7:0>(v6871) ^ 0x1f))
  t220 = zext<?>(v7636)
  t221 = concat(extract<63:8>(v7637), (extract<7:0>(v6871) ^ 0x9a))
  t222 = concat(extract<63:8>(v7637), ((extract<7:0>(v6871) ^ 0x9a) - (extract<7:0>(v6871) ^ 0x1f)))
  t223 = concat(extract<63:8>(v7637), (((extract<7:0>(v6871) ^ 0x9a) - (extract<7:0>(v6871) ^ 0x1f)) + 0xc6))
  t224 = (v7619 | v7554)
  t225 = concat(extract<63:8>(v7554), ((v7667 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:16>(v7554), (zext<16>(((v7667 == 1) ? 0x1 : 0x0)) * zext<16>((((extract<7:0>(v6871) ^ 0x9a) - (extract<7:0>(v6871) ^ 0x1f)) + 0xc6))))
  t227 = concat(extract<63:8>(v7671), (extract<7:0>((zext<16>(((v7667 == 1) ? 0x1 : 0x0)) * zext<16>((((extract<7:0>(v6871) ^ 0x9a) - (extract<7:0>(v6871) ^ 0x1f)) + 0xc6)))) + (extract<7:0>(v6871) ^ 0x1f)))
  t228 = concat(extract<63:8>(v7671), ((extract<7:0>((zext<16>(((v7667 == 1) ? 0x1 : 0x0)) * zext<16>((((extract<7:0>(v6871) ^ 0x9a) - (extract<7:0>(v6871) ^ 0x1f)) + 0xc6)))) + (extract<7:0>(v6871) ^ 0x1f)) + 0x57))
  t229 = (v7711 ^ v6871)
  t230 = (v7713 + v7703)
  t231 = (v7728 + v7720)
  t232 = (v7738 ^ v6871)
  t233 = (v7740 + v7703)
  t234 = (v7755 + v7747)
  t235 = (v7775 ^ v6871)
  t236 = (v7777 + v7767)
  t237 = (v7794 + v7784)
  t238 = (v7804 ^ v6871)
  t239 = (v7806 + v7792)
  t240 = (v7796 * v6938)
  t241 = (v7813 - v7821)
  t242 = (v7833 + v7825)
  t243 = (v7843 ^ v6871)
  t244 = (v7852 ^ v6871)
  t245 = (v7854 - v7845)
  t246 = (v7869 + v7861)
  t247 = (v7845 + v7697)
  t248 = (v7887 + v7879)
  t249 = (v7871 * v6919)
  t250 = (v7889 + v7908)
  t251 = (v7730 * v6919)
  t252 = (v7757 * v6919)
  t253 = (v7821 + v7701)
  t254 = (v7835 * v6919)
  t255 = (v7968 ^ v7966)
  t256 = (v7970 * v7966)
  t257 = (v7981 >> 0x3c)
  t258 = (v7990 >> 0x20)
  t259 = (v7992 >> (zext<64>(extract<7:0>(v7983)) & 0x3f))
  t260 = (v7999 ^ v7977)
  t261 = (v8006 * v7966)
  t262 = (v8013 ^ v6007)
  t263 = (v8024 + v8017)
  t264 = (v8038 ^ v8034)
  t265 = (v8040 * v8034)
  t266 = (v8051 >> 0x3c)
  t267 = (v8060 >> 0x20)
  t268 = (v8062 >> (zext<64>(extract<7:0>(v8053)) & 0x3f))
  t269 = (v8078 ^ v8076)
  t270 = (v8080 * v8076)
  t271 = (v8091 >> 0x3c)
  t272 = (v8100 >> 0x20)
  t273 = (v8102 >> (zext<64>(extract<7:0>(v8093)) & 0x3f))
  t274 = (v8069 ^ v8047)
  t275 = (v8116 * v8034)
  t276 = (v8109 ^ v8087)
  t277 = (v8127 * v8076)
  t278 = (v8123 ^ v8134)
  t279 = (v8145 ^ v8138)
  t280 = (v8156 ^ v8154)
  t281 = (v8158 * v8154)
  t282 = (v8169 >> 0x3c)
  t283 = (v8178 >> 0x20)
  t284 = (v8180 >> (zext<64>(extract<7:0>(v8171)) & 0x3f))
  t285 = (v8187 ^ v8165)
  t286 = (v8194 * v8154)
  t287 = (v8201 ^ v8134)
  t288 = (v8212 ^ v8205)
  t289 = (v8223 ^ v8221)
  t290 = (v8225 * v8221)
  t291 = (v8236 >> 0x3c)
  t292 = (v8245 >> 0x20)
  t293 = (v8247 >> (zext<64>(extract<7:0>(v8238)) & 0x3f))
  t294 = (v8214 | v8147)
  t295 = (v8254 ^ v8232)
  t296 = (v8268 * v8221)
  t297 = (v8275 ^ v8134)
  t298 = (v8286 ^ v8279)
  t299 = (v8318 * v8326)
  t300 = (v8326 * v8343)
  t301 = (v8026 + v8345)
  t302 = (v8349 * v6256)
  t303 = zext<?>(v8361)
  t304 = concat(extract<63:8>(v8362), ((((~(v6932) & ~(v6936)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6871)))
  t305 = (v8345 - v8357)
  t306 = (v8381 + v8373)
  t307 = zext<?>(v8392)
  t308 = (v8383 * v8393)
  t309 = (v8288 | v8261)
  t310 = concat(0x0, ((v8415 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v8425)
  t312 = (v8448 ^ v8446)
  t313 = (v8450 * v8446)
  t314 = (v8461 >> 0x3c)
  t315 = (v8470 >> 0x20)
  t316 = (v8472 >> (zext<64>(extract<7:0>(v8463)) & 0x3f))
  t317 = (v8479 ^ v8457)
  t318 = (v8486 * v8446)
  t319 = (v8493 ^ v8134)
  t320 = (v8373 + v8497)
  t321 = (v8515 - v8406)
  t322 = (v8525 + v8517)
  t323 = (v8527 * v8433)
  t324 = (v8406 + v8535)
  t325 = (v8552 - v8539)
  t326 = (v8562 + v8554)
  t327 = zext<?>(v8765)
  t328 = concat(extract<63:8>(v8766), (extract<7:0>(v8763) ^ 0x1))
  t329 = zext<?>(v8779)
  t330 = concat(extract<63:8>(v8780), (extract<7:0>(v8763) & (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0)))
  t331 = zext<?>(v8792)
  t332 = (v8564 * v8793)
  t333 = (v8965 + v8373)
  t334 = (v8972 - v8406)
  t335 = (v8980 - v8535)
  t336 = (v8988 - v8806)
  t337 = (v9004 + v8996)
  t338 = (v9014 + v6319)
  t339 = (v9016 + v8357)
  t340 = (v9024 + v8539)
  t341 = (v9032 + v8806)
  t342 = (v9040 + v9052)
  t343 = (v9087 & v9083)
  t344 = (0x14 + v9085)
  t345 = zext<?>(v9110)
  t346 = (v9107 & v9083)
  t347 = (v9133 * v9131)
  t348 = (v9139 - v9135)
  t349 = (v9111 + v9141)
  t350 = zext<?>(v9159)
  t351 = concat(extract<63:8>(v9160), (extract<7:0>(v9157) ^ 0xfe))
  t352 = concat(extract<63:8>(v9160), ((extract<7:0>(v9157) ^ 0xfe) + 0xb5))
  t353 = (v9192 | v8393)
  t354 = (v9149 * v9194)
  t355 = (v9184 - v9201)
  t356 = (v9131 - v9135)
  t357 = (v9217 - v9201)
  t358 = (v9233 + v6524)
  t359 = (v9215 + v9235)
  t360 = (v9254 + v9201)
  t361 = (v9207 * v9270)
  t362 = (v9225 - v9272)
  t363 = (v9262 + v9272)
  t364 = (v9330 * v9337)
  t365 = (v9345 * v9347)
  t366 = (v9349 + v9343)
  t367 = (v9363 + v6301)
  t368 = (v9337 * v9347)
  t369 = (v9365 * v9205)
  t370 = (v9385 - v9381)
  t371 = (v9387 + v9377)
  t372 = (v9403 - v9381)
  t373 = (v9381 + v9361)
  t374 = (v9405 * v9270)
  t375 = (v9395 - v9421)
  t376 = (v9413 + v9421)
  t377 = (v9485 & 0xffffffffffffff00)
  t378 = (v9487 | v9481)
  t379 = (v9501 * v9494)
  t380 = (v9503 - v9483)
  t381 = (v9507 * v9515)
  t382 = (v9494 - v9483)
  t383 = (v9521 - v9517)
  t384 = (v9529 * v9537)
  t385 = (v9539 + v9517)
  t386 = (v9551 * v9483)
  t387 = (v9543 + v9483)
  t388 = (v9553 - v9543)
  t389 = -(v9543)
  t390 = (v9567 * v9379)
  t391 = (v9557 + v9575)
  t392 = (v9559 - v9575)
  t393 = (v9589 * v9610)
  t394 = (v9617 + v9581)
  t395 = (v9640 ^ v9157)
  t396 = (v9642 - v9651)
  t397 = (v9661 + v9653)
  t398 = (v9663 * v9579)
  t399 = (v9651 + v9722)
  t400 = -(v9728)
  t401 = (v9751 * v9270)
  t402 = (v9728 + v9759)
  t403 = (v9759 + v9722)
  t404 = -(v9771)
  t405 = -(v9824)
  t406 = (v9834 + v9826)
  t407 = (v9836 * v6213)
  t408 = (v9850 - v9844)
  t409 = (v9858 * v9515)
  t410 = (v9826 - v9844)
  t411 = (v9870 - v9866)
  t412 = (v9878 + v9886)
  t413 = (v9896 ^ v9649)
  t414 = (v9824 + v9844)
  t415 = (v9898 - v9905)
  t416 = (v9888 * v9537)
  t417 = (v9913 - v9866)
  t418 = (v9927 - v9921)
  t419 = (v9943 + v9935)
  t420 = (v9953 - v9844)
  t421 = (v9963 - v9866)
  t422 = (v9844 + v9235)
  t423 = (v9979 + v9866)
  t424 = (v9971 - v9921)
  t425 = (v9987 + v9921)
  t426 = (v9945 * v9726)
  t427 = (v9995 - v10013)
  t428 = (v10003 + v10013)
  t429 = (v10017 * v9610)
  t430 = (v10025 + v10033)
  t431 = (v10045 >> 0x22)
  t432 = zext<?>(v10064)
  t433 = (v10065 << 0x22)
  t434 = (v10084 | v10054)
  t435 = zext<?>(v10099)
  t436 = concat(extract<63:8>(v9848), ((v6944 == 1) ? 0x1 : 0x0))
  t437 = concat(extract<63:8>(v10100), (v10098 | ((v6944 == 1) ? 0x1 : 0x0)))
  t438 = concat(extract<63:8>(v10037), ((v8415 == 0) ? 0x1 : 0x0))
  t439 = concat(extract<63:8>(v10037), (((v8415 == 0) ? 0x1 : 0x0) | ((v6944 == 1) ? 0x1 : 0x0)))
  t440 = concat(extract<63:8>(v10037), ((((v8415 == 0) ? 0x1 : 0x0) | ((v6944 == 1) ? 0x1 : 0x0)) & (v10098 | ((v6944 == 1) ? 0x1 : 0x0))))
  t441 = zext<?>(v10129)
  t442 = (v10132 - v10091)
  t443 = zext<?>(v10143)
  t444 = (v10144 | v9610)
  t445 = (v10146 * v10134)
  t446 = (v10153 + v10091)
  t447 = zext<?>(v10176)
  t448 = (v10184 | v10177)
  t449 = (v10186 | v9925)
  t450 = (v10203 | v9726)
  t451 = (v10276 * v10278)
  t452 = (v10284 * v10278)
  t453 = (v9961 + v10290)
  t454 = (v10278 * v10292)
  t455 = (v10298 * v10290)
  t456 = (v10300 + v9961)
  t457 = (v10304 - v10294)
  t458 = (v10312 * v10320)
  t459 = (v10292 - v10294)
  t460 = (v10326 - v10322)
  t461 = concat(extract<63:8>(v10342), (extract<7:0>(v10342) ^ 0xd4))
  t462 = concat(extract<63:8>(v10342), ((extract<7:0>(v10342) ^ 0xd4) + 0x87))
  t463 = (v10091 >> (zext<64>(((extract<7:0>(v10342) ^ 0xd4) + 0x87)) & 0x3f))
  t464 = (v10334 * v9925)
  t465 = (v10372 + v9961)
  t466 = (v10374 - v10294)
  t467 = (v10382 - v10322)
  t468 = (v10390 - v10366)
  t469 = (v10398 * v10011)
  t470 = (v10412 * v10290)
  t471 = (v10414 + v9961)
  t472 = (v10426 - v10294)
  t473 = (v10418 - v10294)
  t474 = (v10294 + v9235)
  t475 = (v10428 - v10322)
  t476 = (v10436 - v10322)
  t477 = (v10444 + v10322)
  t478 = (v10452 - v10366)
  t479 = (v10460 - v10366)
  t480 = (v10468 + v10366)
  t481 = (v10476 - v10410)
  t482 = (v10484 - v10410)
  t483 = (v10492 + v10410)
  t484 = (v10500 * v10524)
  t485 = (v10508 - v10526)
  t486 = (v10516 + v10526)
  t487 = (v10571 + v10286)
  t488 = (v10573 * v10320)
  t489 = (v10286 + v8497)
  t490 = (v10585 - v10581)
  t491 = (v10601 + v10593)
  t492 = (v10280 + v6319)
  t493 = (v10611 + v10581)
  t494 = (v10627 + v10619)
  t495 = (v10603 * v10637)
  t496 = (v10629 + v10639)
  t497 = (v10666 * v10674)
  t498 = (v10674 * v10680)
  t499 = (v10682 + v10686)
  t500 = (v10688 * v10370)
  t501 = (v10682 - v10690)
  t502 = (v10702 + v10694)
  t503 = (v10704 * v8393)
  t504 = (v10694 - v10712)
  t505 = (v10724 + v10716)
  t506 = (v10726 * v10637)
  t507 = (v10716 - v10734)
  t508 = (v10686 + v10738)
  t509 = (v10746 * v10524)
  t510 = (v10738 - v10754)
  t511 = (v10768 + v10766)
  t512 = (v10676 + v6371)
  t513 = (v10782 + v10690)
  t514 = (v10790 + v10712)
  t515 = (v10798 + v10734)
  t516 = (v10806 + v10754)
  t517 = (v10830 + v10822)
  t518 = (v10832 + v9062)
  t519 = (v11014 * v11012)
  t520 = (v11020 >> 0x20)
  t521 = (v11029 >> 0x3c)
  t522 = (v11022 >> (zext<64>(extract<7:0>(v11031)) & 0x3f))
  t523 = (v11038 ^ v11016)
  t524 = (v11047 * v11012)
  t525 = (v11054 ^ v11008)
  t526 = (v11010 << 0x30)
  t527 = (v11065 | v10904)
  t528 = (v11079 * v11058)
  t529 = -(v11081)
  t530 = (v11097 * v11058)
  t531 = (v11103 ^ v11008)
  t532 = (v11105 ^ v11099)
  t533 = (v11119 * v11058)
  t534 = (v11125 - v11121)
  t535 = extract<63:56>(v2048)
  t536 = extract<55:48>(v2048)
  t537 = extract<47:40>(v2048)
  t538 = extract<39:32>(v2048)
  t539 = extract<31:24>(v2048)
  t540 = extract<23:16>(v2048)
  t541 = extract<15:8>(v2048)
  t542 = extract<63:56>(v2050)
  t543 = extract<55:48>(v2050)
  t544 = extract<47:40>(v2050)
  t545 = extract<39:32>(v2050)
  t546 = extract<31:24>(v2050)
  t547 = extract<23:16>(v2050)
  t548 = extract<15:8>(v2050)
  t549 = extract<63:56>(v2054)
  t550 = extract<55:48>(v2054)
  t551 = extract<47:40>(v2054)
  t552 = extract<39:32>(v2054)
  t553 = extract<31:24>(v2054)
  t554 = extract<23:16>(v2054)
  t555 = extract<15:8>(v2054)
  t556 = extract<63:56>(v2058)
  t557 = extract<55:48>(v2058)
  t558 = extract<47:40>(v2058)
  t559 = extract<39:32>(v2058)
  t560 = extract<31:24>(v2058)
  t561 = extract<23:16>(v2058)
  t562 = extract<15:8>(v2058)
  t563 = extract<63:56>(v2056)
  t564 = extract<55:48>(v2056)
  t565 = extract<47:40>(v2056)
  t566 = extract<39:32>(v2056)
  t567 = extract<31:24>(v2056)
  t568 = extract<23:16>(v2056)
  t569 = extract<15:8>(v2056)
  t570 = extract<63:56>(v2051)
  t571 = extract<55:48>(v2051)
  t572 = extract<47:40>(v2051)
  t573 = extract<39:32>(v2051)
  t574 = extract<31:24>(v2051)
  t575 = extract<23:16>(v2051)
  t576 = extract<15:8>(v2051)
  t577 = extract<63:56>(v2053)
  t578 = extract<55:48>(v2053)
  t579 = extract<47:40>(v2053)
  t580 = extract<39:32>(v2053)
  t581 = extract<31:24>(v2053)
  t582 = extract<23:16>(v2053)
  t583 = extract<15:8>(v2053)
  t584 = extract<63:56>(v2055)
  t585 = extract<55:48>(v2055)
  t586 = extract<47:40>(v2055)
  t587 = extract<39:32>(v2055)
  t588 = extract<31:24>(v2055)
  t589 = extract<23:16>(v2055)
  t590 = extract<15:8>(v2055)
  t591 = extract<63:56>(v2057)
  t592 = extract<55:48>(v2057)
  t593 = extract<47:40>(v2057)
  t594 = extract<39:32>(v2057)
  t595 = extract<31:24>(v2057)
  t596 = extract<23:16>(v2057)
  t597 = extract<15:8>(v2057)
  t598 = extract<63:56>(v2403)
  t599 = extract<55:48>(v2403)
  t600 = extract<47:40>(v2403)
  t601 = extract<39:32>(v2403)
  t602 = extract<31:24>(v2403)
  t603 = extract<23:16>(v2403)
  t604 = extract<15:8>(v2403)
  t605 = extract<63:56>(v2059)
  t606 = extract<55:48>(v2059)
  t607 = extract<47:40>(v2059)
  t608 = extract<39:32>(v2059)
  t609 = extract<31:24>(v2059)
  t610 = extract<23:16>(v2059)
  t611 = extract<15:8>(v2059)
  t612 = extract<63:56>(v2049)
  t613 = extract<55:48>(v2049)
  t614 = extract<47:40>(v2049)
  t615 = extract<39:32>(v2049)
  t616 = extract<31:24>(v2049)
  t617 = extract<23:16>(v2049)
  t618 = extract<15:8>(v2049)
  t619 = extract<63:56>(v3294)
  t620 = extract<55:48>(v3294)
  t621 = extract<47:40>(v3294)
  t622 = extract<39:32>(v3294)
  t623 = extract<31:24>(v3294)
  t624 = extract<23:16>(v3294)
  t625 = extract<15:8>(v3294)
  t626 = extract<63:56>(v3325)
  t627 = extract<55:48>(v3325)
  t628 = extract<47:40>(v3325)
  t629 = extract<39:32>(v3325)
  t630 = extract<31:24>(v3325)
  t631 = extract<23:16>(v3325)
  t632 = extract<15:8>(v3325)
  t633 = extract<63:56>(v3338)
  t634 = extract<55:48>(v3338)
  t635 = extract<47:40>(v3338)
  t636 = extract<39:32>(v3338)
  t637 = extract<31:24>(v3338)
  t638 = extract<23:16>(v3338)
  t639 = extract<15:8>(v3338)
  t640 = extract<63:56>(v3364)
  t641 = extract<55:48>(v3364)
  t642 = extract<47:40>(v3364)
  t643 = extract<39:32>(v3364)
  t644 = extract<31:24>(v3364)
  t645 = extract<23:16>(v3364)
  t646 = extract<15:8>(v3364)
  t647 = extract<63:56>(v3405)
  t648 = extract<55:48>(v3405)
  t649 = extract<47:40>(v3405)
  t650 = extract<39:32>(v3405)
  t651 = extract<31:24>(v3405)
  t652 = extract<23:16>(v3405)
  t653 = extract<15:8>(v3405)
  t654 = extract<63:56>(v3390)
  t655 = extract<55:48>(v3390)
  t656 = extract<47:40>(v3390)
  t657 = extract<39:32>(v3390)
  t658 = extract<31:24>(v3390)
  t659 = extract<23:16>(v3390)
  t660 = extract<15:8>(v3390)
  t661 = extract<63:56>(v3465)
  t662 = extract<55:48>(v3465)
  t663 = extract<47:40>(v3465)
  t664 = extract<39:32>(v3465)
  t665 = extract<31:24>(v3465)
  t666 = extract<23:16>(v3465)
  t667 = extract<15:8>(v3465)
  t668 = (extract<31:0>(v4496) & 0x1)
  t669 = (v4507 & 0x1)
  t670 = extract<63:56>(v4596)
  t671 = extract<55:48>(v4596)
  t672 = extract<47:40>(v4596)
  t673 = extract<39:32>(v4596)
  t674 = extract<31:24>(v4596)
  t675 = extract<23:16>(v4596)
  t676 = extract<15:8>(v4596)
  t677 = extract<63:56>(v4751)
  t678 = extract<55:48>(v4751)
  t679 = extract<47:40>(v4751)
  t680 = extract<39:32>(v4751)
  t681 = extract<31:24>(v4751)
  t682 = extract<23:16>(v4751)
  t683 = extract<15:8>(v4751)
  t684 = extract<63:56>(v4824)
  t685 = extract<55:48>(v4824)
  t686 = extract<47:40>(v4824)
  t687 = extract<39:32>(v4824)
  t688 = extract<31:24>(v4824)
  t689 = extract<23:16>(v4824)
  t690 = extract<15:8>(v4824)
  t691 = extract<63:56>(v4859)
  t692 = extract<55:48>(v4859)
  t693 = extract<47:40>(v4859)
  t694 = extract<39:32>(v4859)
  t695 = extract<31:24>(v4859)
  t696 = extract<23:16>(v4859)
  t697 = extract<15:8>(v4859)
  t698 = extract<63:56>(v4890)
  t699 = extract<55:48>(v4890)
  t700 = extract<47:40>(v4890)
  t701 = extract<39:32>(v4890)
  t702 = extract<31:24>(v4890)
  t703 = extract<23:16>(v4890)
  t704 = extract<15:8>(v4890)
  t705 = extract<63:56>(v4909)
  t706 = extract<55:48>(v4909)
  t707 = extract<47:40>(v4909)
  t708 = extract<39:32>(v4909)
  t709 = extract<31:24>(v4909)
  t710 = extract<23:16>(v4909)
  t711 = extract<15:8>(v4909)
  t712 = extract<63:56>(v4938)
  t713 = extract<55:48>(v4938)
  t714 = extract<47:40>(v4938)
  t715 = extract<39:32>(v4938)
  t716 = extract<31:24>(v4938)
  t717 = extract<23:16>(v4938)
  t718 = extract<15:8>(v4938)
  t719 = extract<63:56>(v5119)
  t720 = extract<55:48>(v5119)
  t721 = extract<47:40>(v5119)
  t722 = extract<39:32>(v5119)
  t723 = extract<31:24>(v5119)
  t724 = extract<23:16>(v5119)
  t725 = extract<15:8>(v5119)
  t726 = extract<63:56>(v5194)
  t727 = extract<55:48>(v5194)
  t728 = extract<47:40>(v5194)
  t729 = extract<39:32>(v5194)
  t730 = extract<31:24>(v5194)
  t731 = extract<23:16>(v5194)
  t732 = extract<15:8>(v5194)
  t733 = extract<63:56>(v5311)
  t734 = extract<55:48>(v5311)
  t735 = extract<47:40>(v5311)
  t736 = extract<39:32>(v5311)
  t737 = extract<31:24>(v5311)
  t738 = extract<23:16>(v5311)
  t739 = extract<15:8>(v5311)
  t740 = (v5342 - v5370)
  t741 = (v5342 - v5400)
  t742 = extract<63:56>(v5342)
  t743 = extract<55:48>(v5342)
  t744 = extract<47:40>(v5342)
  t745 = extract<39:32>(v5342)
  t746 = extract<31:24>(v5342)
  t747 = extract<23:16>(v5342)
  t748 = extract<15:8>(v5342)
  t749 = extract<31:0>(v5541)
  t750 = (v5865 & extract<31:0>(v5491))
  t751 = extract<63:56>(v5869)
  t752 = extract<55:48>(v5869)
  t753 = extract<47:40>(v5869)
  t754 = extract<39:32>(v5869)
  t755 = extract<31:24>(v5868)
  t756 = extract<23:16>(v5868)
  t757 = extract<15:8>(v5868)
  t758 = extract<63:56>(v5905)
  t759 = extract<55:48>(v5905)
  t760 = extract<47:40>(v5905)
  t761 = extract<39:32>(v5905)
  t762 = extract<31:24>(v5905)
  t763 = extract<23:16>(v5905)
  t764 = extract<15:8>(v5905)
  t765 = extract<63:56>(v6007)
  t766 = extract<55:48>(v6007)
  t767 = extract<47:40>(v6007)
  t768 = extract<39:32>(v6007)
  t769 = extract<31:24>(v6007)
  t770 = extract<23:16>(v6007)
  t771 = extract<15:8>(v6007)
  t772 = ((extract<7:0>(v5572) & 0x1) ^ 0x1)
  t773 = zext<?>(v6211)
  t774 = extract<63:56>(v6213)
  t775 = extract<55:48>(v6213)
  t776 = extract<47:40>(v6213)
  t777 = extract<39:32>(v6213)
  t778 = extract<31:24>(v6212)
  t779 = extract<23:16>(v6212)
  t780 = extract<15:8>(v6212)
  t781 = extract<63:56>(v6226)
  t782 = extract<55:48>(v6226)
  t783 = extract<47:40>(v6226)
  t784 = extract<39:32>(v6226)
  t785 = extract<31:24>(v6226)
  t786 = extract<23:16>(v6226)
  t787 = extract<15:8>(v6226)
  t788 = (extract<31:0>(v6253) & extract<31:0>(v5876))
  t789 = extract<63:56>(v6256)
  t790 = extract<55:48>(v6256)
  t791 = extract<47:40>(v6256)
  t792 = extract<39:32>(v6256)
  t793 = extract<31:24>(v6255)
  t794 = extract<23:16>(v6255)
  t795 = extract<15:8>(v6255)
  t796 = extract<63:56>(v6301)
  t797 = extract<55:48>(v6301)
  t798 = extract<47:40>(v6301)
  t799 = extract<39:32>(v6301)
  t800 = extract<31:24>(v6301)
  t801 = extract<23:16>(v6301)
  t802 = extract<15:8>(v6301)
  t803 = extract<63:56>(v6319)
  t804 = extract<55:48>(v6319)
  t805 = extract<47:40>(v6319)
  t806 = extract<39:32>(v6319)
  t807 = extract<31:24>(v6319)
  t808 = extract<23:16>(v6319)
  t809 = extract<15:8>(v6319)
  t810 = extract<63:56>(v6332)
  t811 = extract<55:48>(v6332)
  t812 = extract<47:40>(v6332)
  t813 = extract<39:32>(v6332)
  t814 = extract<31:24>(v6332)
  t815 = extract<23:16>(v6332)
  t816 = extract<15:8>(v6332)
  t817 = extract<63:56>(v6345)
  t818 = extract<55:48>(v6345)
  t819 = extract<47:40>(v6345)
  t820 = extract<39:32>(v6345)
  t821 = extract<31:24>(v6345)
  t822 = extract<23:16>(v6345)
  t823 = extract<15:8>(v6345)
  t824 = extract<63:56>(v6358)
  t825 = extract<55:48>(v6358)
  t826 = extract<47:40>(v6358)
  t827 = extract<39:32>(v6358)
  t828 = extract<31:24>(v6358)
  t829 = extract<23:16>(v6358)
  t830 = extract<15:8>(v6358)
  t831 = extract<63:56>(v6384)
  t832 = extract<55:48>(v6384)
  t833 = extract<47:40>(v6384)
  t834 = extract<39:32>(v6384)
  t835 = extract<31:24>(v6384)
  t836 = extract<23:16>(v6384)
  t837 = extract<15:8>(v6384)
  t838 = extract<63:56>(v6397)
  t839 = extract<55:48>(v6397)
  t840 = extract<47:40>(v6397)
  t841 = extract<39:32>(v6397)
  t842 = extract<31:24>(v6397)
  t843 = extract<23:16>(v6397)
  t844 = extract<15:8>(v6397)
  t845 = zext<?>(v2531)
  t846 = extract<63:56>(v6426)
  t847 = extract<55:48>(v6426)
  t848 = extract<47:40>(v6426)
  t849 = extract<39:32>(v6426)
  t850 = extract<31:24>(v6426)
  t851 = extract<23:16>(v6426)
  t852 = extract<15:8>(v6426)
  t853 = extract<63:56>(v6524)
  t854 = extract<55:48>(v6524)
  t855 = extract<47:40>(v6524)
  t856 = extract<39:32>(v6524)
  t857 = extract<31:24>(v6524)
  t858 = extract<23:16>(v6524)
  t859 = extract<15:8>(v6524)
  t860 = extract<63:56>(v6544)
  t861 = extract<55:48>(v6544)
  t862 = extract<47:40>(v6544)
  t863 = extract<39:32>(v6544)
  t864 = extract<31:24>(v6544)
  t865 = extract<23:16>(v6544)
  t866 = extract<15:8>(v6544)
  t867 = extract<63:56>(v6563)
  t868 = extract<55:48>(v6563)
  t869 = extract<47:40>(v6563)
  t870 = extract<39:32>(v6563)
  t871 = extract<31:24>(v6563)
  t872 = extract<23:16>(v6563)
  t873 = extract<15:8>(v6563)
  t874 = extract<63:56>(v6584)
  t875 = extract<55:48>(v6584)
  t876 = extract<47:40>(v6584)
  t877 = extract<39:32>(v6584)
  t878 = extract<31:24>(v6584)
  t879 = extract<23:16>(v6584)
  t880 = extract<15:8>(v6584)
  t881 = extract<63:56>(v6604)
  t882 = extract<55:48>(v6604)
  t883 = extract<47:40>(v6604)
  t884 = extract<39:32>(v6604)
  t885 = extract<31:24>(v6604)
  t886 = extract<23:16>(v6604)
  t887 = extract<15:8>(v6604)
  t888 = extract<63:56>(v6634)
  t889 = extract<55:48>(v6634)
  t890 = extract<47:40>(v6634)
  t891 = extract<39:32>(v6634)
  t892 = extract<31:24>(v6634)
  t893 = extract<23:16>(v6634)
  t894 = extract<15:8>(v6634)
  t895 = extract<63:56>(v6649)
  t896 = extract<55:48>(v6649)
  t897 = extract<47:40>(v6649)
  t898 = extract<39:32>(v6649)
  t899 = extract<31:24>(v6649)
  t900 = extract<23:16>(v6649)
  t901 = extract<15:8>(v6649)
  t902 = extract<63:56>(v6668)
  t903 = extract<55:48>(v6668)
  t904 = extract<47:40>(v6668)
  t905 = extract<39:32>(v6668)
  t906 = extract<31:24>(v6668)
  t907 = extract<23:16>(v6668)
  t908 = extract<15:8>(v6668)
  t909 = (v6278 - v6902)
  t910 = (v6278 - v6921)
  t911 = (v6278 - v6940)
  t912 = ((v6944 == 1) ? 0x1 : 0x0)
  t913 = (((v6944 == 1) ? 0x1 : 0x0) | (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v6963)
  t915 = extract<31:0>(v6871)
  t916 = (v7150 ^ 0x679cfa0b)
  t917 = (v7153 + 0x324d33d2)
  t918 = extract<31:24>(v7161)
  t919 = extract<23:16>(v7161)
  t920 = extract<15:8>(v7161)
  t921 = extract<63:56>(v7228)
  t922 = extract<55:48>(v7228)
  t923 = extract<47:40>(v7228)
  t924 = extract<39:32>(v7228)
  t925 = extract<31:24>(v7228)
  t926 = extract<23:16>(v7228)
  t927 = extract<15:8>(v7228)
  t928 = extract<63:56>(v7301)
  t929 = extract<55:48>(v7301)
  t930 = extract<47:40>(v7301)
  t931 = extract<39:32>(v7301)
  t932 = extract<31:24>(v7301)
  t933 = extract<23:16>(v7301)
  t934 = extract<15:8>(v7301)
  t935 = extract<63:56>(v7912)
  t936 = extract<55:48>(v7912)
  t937 = extract<47:40>(v7912)
  t938 = extract<39:32>(v7912)
  t939 = extract<31:24>(v7912)
  t940 = extract<23:16>(v7912)
  t941 = extract<15:8>(v7912)
  t942 = extract<63:56>(v8295)
  t943 = extract<55:48>(v8295)
  t944 = extract<47:40>(v8295)
  t945 = extract<39:32>(v8295)
  t946 = extract<31:24>(v8295)
  t947 = extract<23:16>(v8295)
  t948 = extract<15:8>(v8295)
  t949 = extract<63:56>(v8328)
  t950 = extract<55:48>(v8328)
  t951 = extract<47:40>(v8328)
  t952 = extract<39:32>(v8328)
  t953 = extract<31:24>(v8328)
  t954 = extract<23:16>(v8328)
  t955 = extract<15:8>(v8328)
  t956 = extract<31:0>(v6938)
  t957 = ((((~(v6932) & ~(v6936)) == 1) ? 0x1 : 0x0) & extract<7:0>(v6871))
  t958 = zext<?>(v8391)
  t959 = extract<63:56>(v8393)
  t960 = extract<55:48>(v8393)
  t961 = extract<47:40>(v8393)
  t962 = extract<39:32>(v8393)
  t963 = extract<31:24>(v8392)
  t964 = extract<23:16>(v8392)
  t965 = extract<15:8>(v8392)
  t966 = ((v8415 == 0) ? 0x1 : 0x0)
  t967 = (extract<31:0>(v8419) & extract<31:0>(v6938))
  t968 = extract<63:56>(v8426)
  t969 = extract<55:48>(v8426)
  t970 = extract<47:40>(v8426)
  t971 = extract<39:32>(v8426)
  t972 = extract<31:24>(v8425)
  t973 = extract<23:16>(v8425)
  t974 = extract<15:8>(v8425)
  t975 = extract<63:56>(v8497)
  t976 = extract<55:48>(v8497)
  t977 = extract<47:40>(v8497)
  t978 = extract<39:32>(v8497)
  t979 = extract<31:24>(v8497)
  t980 = extract<23:16>(v8497)
  t981 = extract<15:8>(v8497)
  t982 = extract<63:56>(v8539)
  t983 = extract<55:48>(v8539)
  t984 = extract<47:40>(v8539)
  t985 = extract<39:32>(v8539)
  t986 = extract<31:24>(v8539)
  t987 = extract<23:16>(v8539)
  t988 = extract<15:8>(v8539)
  t989 = extract<31:0>(v8763)
  t990 = (extract<7:0>(v8763) ^ 0x1)
  t991 = (extract<7:0>(v8763) & (((~(v6913) & ~(v6917)) == 1) ? 0x1 : 0x0))
  t992 = zext<?>(v8791)
  t993 = extract<63:56>(v8793)
  t994 = extract<55:48>(v8793)
  t995 = extract<47:40>(v8793)
  t996 = extract<39:32>(v8793)
  t997 = extract<31:24>(v8792)
  t998 = extract<23:16>(v8792)
  t999 = extract<15:8>(v8792)
  t1000 = extract<63:56>(v9062)
  t1001 = extract<55:48>(v9062)
  t1002 = extract<47:40>(v9062)
  t1003 = extract<39:32>(v9062)
  t1004 = extract<31:24>(v9062)
  t1005 = extract<23:16>(v9062)
  t1006 = extract<15:8>(v9062)
  t1007 = extract<63:56>(v9089)
  t1008 = extract<55:48>(v9089)
  t1009 = extract<47:40>(v9089)
  t1010 = extract<39:32>(v9089)
  t1011 = extract<31:24>(v9089)
  t1012 = extract<23:16>(v9089)
  t1013 = extract<15:8>(v9089)
  t1014 = extract<7:0>(v9107)
  t1015 = zext<?>(v9109)
  t1016 = extract<63:56>(v9113)
  t1017 = extract<55:48>(v9113)
  t1018 = extract<47:40>(v9113)
  t1019 = extract<39:32>(v9113)
  t1020 = extract<31:24>(v9113)
  t1021 = extract<23:16>(v9113)
  t1022 = extract<15:8>(v9113)
  t1023 = extract<31:0>(v9157)
  t1024 = extract<63:56>(v9235)
  t1025 = extract<55:48>(v9235)
  t1026 = extract<47:40>(v9235)
  t1027 = extract<39:32>(v9235)
  t1028 = extract<31:24>(v9235)
  t1029 = extract<23:16>(v9235)
  t1030 = extract<15:8>(v9235)
  t1031 = extract<63:56>(v9070)
  t1032 = extract<55:48>(v9070)
  t1033 = extract<47:40>(v9070)
  t1034 = extract<39:32>(v9070)
  t1035 = extract<31:24>(v9070)
  t1036 = extract<23:16>(v9070)
  t1037 = extract<15:8>(v9070)
  t1038 = extract<63:56>(v9296)
  t1039 = extract<55:48>(v9296)
  t1040 = extract<47:40>(v9296)
  t1041 = extract<39:32>(v9296)
  t1042 = extract<31:24>(v9296)
  t1043 = extract<23:16>(v9296)
  t1044 = extract<15:8>(v9296)
  t1045 = extract<63:56>(v9447)
  t1046 = extract<55:48>(v9447)
  t1047 = extract<47:40>(v9447)
  t1048 = extract<39:32>(v9447)
  t1049 = extract<31:24>(v9447)
  t1050 = extract<23:16>(v9447)
  t1051 = extract<15:8>(v9447)
  t1052 = extract<63:56>(v9621)
  t1053 = extract<55:48>(v9621)
  t1054 = extract<47:40>(v9621)
  t1055 = extract<39:32>(v9621)
  t1056 = extract<31:24>(v9621)
  t1057 = extract<23:16>(v9621)
  t1058 = extract<15:8>(v9621)
  t1059 = extract<63:56>(v9791)
  t1060 = extract<55:48>(v9791)
  t1061 = extract<47:40>(v9791)
  t1062 = extract<39:32>(v9791)
  t1063 = extract<31:24>(v9791)
  t1064 = extract<23:16>(v9791)
  t1065 = extract<15:8>(v9791)
  t1066 = (v10054 - v9089)
  t1067 = (extract<31:0>(v10047) + zext<?>(v10058))
  t1068 = extract<63:56>(v10037)
  t1069 = extract<55:48>(v10037)
  t1070 = extract<47:40>(v10037)
  t1071 = extract<39:32>(v10037)
  t1072 = extract<31:24>(v10037)
  t1073 = extract<23:16>(v10037)
  t1074 = extract<15:8>(v10037)
  t1075 = zext<?>(v10098)
  t1076 = extract<31:0>(v10122)
  t1077 = ((((v8415 == 0) ? 0x1 : 0x0) | ((v6944 == 1) ? 0x1 : 0x0)) & (v10098 | ((v6944 == 1) ? 0x1 : 0x0)))
  t1078 = zext<?>(v10142)
  t1079 = extract<63:56>(v10157)
  t1080 = extract<55:48>(v10157)
  t1081 = extract<47:40>(v10157)
  t1082 = extract<39:32>(v10157)
  t1083 = extract<31:24>(v10157)
  t1084 = extract<23:16>(v10157)
  t1085 = extract<15:8>(v10157)
  t1086 = (v10099 & 0x1)
  t1087 = extract<63:56>(v10552)
  t1088 = extract<55:48>(v10552)
  t1089 = extract<47:40>(v10552)
  t1090 = extract<39:32>(v10552)
  t1091 = extract<31:24>(v10552)
  t1092 = extract<23:16>(v10552)
  t1093 = extract<15:8>(v10552)
  t1094 = extract<63:56>(v10643)
  t1095 = extract<55:48>(v10643)
  t1096 = extract<47:40>(v10643)
  t1097 = extract<39:32>(v10643)
  t1098 = extract<31:24>(v10643)
  t1099 = extract<23:16>(v10643)
  t1100 = extract<15:8>(v10643)
  t1101 = extract<63:56>(v10886)
  t1102 = extract<55:48>(v10886)
  t1103 = extract<47:40>(v10886)
  t1104 = extract<39:32>(v10886)
  t1105 = extract<31:24>(v10886)
  t1106 = extract<23:16>(v10886)
  t1107 = extract<15:8>(v10886)
  t1108 = extract<63:56>(v10894)
  t1109 = extract<55:48>(v10894)
  t1110 = extract<47:40>(v10894)
  t1111 = extract<39:32>(v10894)
  t1112 = extract<31:24>(v10894)
  t1113 = extract<23:16>(v10894)
  t1114 = extract<15:8>(v10894)
  t1115 = extract<63:56>(v10926)
  t1116 = extract<55:48>(v10926)
  t1117 = extract<47:40>(v10926)
  t1118 = extract<39:32>(v10926)
  t1119 = extract<31:24>(v10926)
  t1120 = extract<23:16>(v10926)
  t1121 = extract<15:8>(v10926)
  t1122 = extract<63:56>(v10924)
  t1123 = extract<55:48>(v10924)
  t1124 = extract<47:40>(v10924)
  t1125 = extract<39:32>(v10924)
  t1126 = extract<31:24>(v10924)
  t1127 = extract<23:16>(v10924)
  t1128 = extract<15:8>(v10924)
  t1129 = extract<7:0>(v11072)
  t1130 = (0x2 * extract<7:0>(v11072))
  t1131 = (0x3 * extract<7:0>(v11072))
  t1132 = (0x4 * extract<7:0>(v11072))
  t1133 = (0x5 * extract<7:0>(v11072))
  t1134 = (0x6 * extract<7:0>(v11072))
  t1135 = (0x7 * extract<7:0>(v11072))
  t1136 = (0x8 * extract<7:0>(v11072))
  t1137 = (0x9 * extract<7:0>(v11072))
  t1138 = (0xa * extract<7:0>(v11072))
  t1139 = (0xb * extract<7:0>(v11072))
  t1140 = (0xc * extract<7:0>(v11072))
  t1141 = (0xd * extract<7:0>(v11072))
  t1142 = (0xe * extract<7:0>(v11072))
  t1143 = (0xf * extract<7:0>(v11072))
  t1144 = (0x10 * extract<7:0>(v11072))
  t1145 = (0x11 * extract<7:0>(v11072))
  t1146 = (0x12 * extract<7:0>(v11072))
  t1147 = (0x13 * extract<7:0>(v11072))
  t1148 = (0x14 * extract<7:0>(v11072))
  t1149 = (0x15 * extract<7:0>(v11072))
  t1150 = (0x16 * extract<7:0>(v11072))
  t1151 = (0x17 * extract<7:0>(v11072))
  t1152 = (0x18 * extract<7:0>(v11072))
  t1153 = (0x19 * extract<7:0>(v11072))
  t1154 = (0x1a * extract<7:0>(v11072))
  t1155 = (0x1b * extract<7:0>(v11072))
  t1156 = (0x1c * extract<7:0>(v11072))
  t1157 = (0x1d * extract<7:0>(v11072))
  t1158 = (0x1e * extract<7:0>(v11072))
  t1159 = (0x1f * extract<7:0>(v11072))
  t1160 = (0x20 * extract<7:0>(v11072))
  t1161 = (0x21 * extract<7:0>(v11072))
  t1162 = (0x22 * extract<7:0>(v11072))
  t1163 = (0x23 * extract<7:0>(v11072))
  t1164 = (0x24 * extract<7:0>(v11072))
  t1165 = (0x25 * extract<7:0>(v11072))
  t1166 = (0x26 * extract<7:0>(v11072))
  t1167 = (0x27 * extract<7:0>(v11072))
  t1168 = (0x28 * extract<7:0>(v11072))
  t1169 = (0x29 * extract<7:0>(v11072))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425dc8a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d7416d: mov rbp, rsp
    rbp = v2770;

    // 0x140d74177: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140d7417f: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140d74187: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140d741d9: mov rcx, rax
    rcx = v2864;

    // 0x140d741f6: mov r8, r13
    r8 = v2794;

    // 0x140d741f9: xor r8, rdx
    r8 = v2903;

    // 0x140d74200: mov rcx, r8
    rcx = v2914;

    // 0x140d74207: mov r10, r8
    r10 = v2914;

    // 0x140d7421e: mov r11, r13
    r11 = v2794;

    // 0x140d74221: xor r11, r8
    r11 = v2950;

    // 0x140d74228: mov rcx, r11
    rcx = v2961;

    // 0x140d7422f: mov r14, r11
    r14 = v2961;

    // 0x140d74248: mov rdx, r9
    rdx = v2792;

    // 0x140d7426d: mov r11, r13
    r11 = v2794;

    // 0x140d74270: xor r11, r8
    r11 = v3043;

    // 0x140d74277: mov rcx, r11
    rcx = v3054;

    // 0x140d7427e: mov r15, r11
    r15 = v3054;

    // 0x140d742c0: mov r11, r13
    r11 = v2794;

    // 0x140d742c3: xor r11, r8
    r11 = v3142;

    // 0x140d742ca: mov rcx, r11
    rcx = v3153;

    // 0x140d742d1: mov rbx, r11
    rbx = v3153;

    // 0x140d74315: imul rdi, rcx
    rdi = v2895;

    // 0x140d74326: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2796;

    // 0x140d7433a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2840;

    // 0x140d7433e: imul r8, r15
    r8 = v3259;

    // 0x140d74342: xor rdi, qword ptr [r12 + 0x150]
    rdi = t1;

    // 0x140d74351: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x140d74359: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140d74362: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140d7437a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140d74383: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140d74392: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140d743a9: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140d743b8: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140d743d2: mov r8, rbx
    r8 = v3269;

    // 0x140d743e9: add rdi, rsi
    rdi = t2;

    // 0x140d743f3: imul rsi, rcx
    rsi = v3484;

    // 0x140d7440b: imul rdi, r15
    rdi = v3508;

    // 0x140d7442f: mov r10, rbx
    r10 = v3269;

    // 0x140d74432: mov rdi, rax
    rdi = v2864;

    // 0x140d74455: imul r8, rcx
    r8 = v3567;

    // 0x140d74479: imul rdi, rcx
    rdi = v3624;

    // 0x140d744b4: mov rdi, r13
    rdi = v2794;

    // 0x140d744b7: xor rdi, rdx
    rdi = v3681;

    // 0x140d744be: mov rcx, rdi
    rcx = v3692;

    // 0x140d744c5: mov rsi, rdi
    rsi = v3692;

    // 0x140d744e3: mov rdi, r13
    rdi = v2794;

    // 0x140d744e6: mov r9, r13
    r9 = v2794;

    // 0x140d744e9: xor rdi, rax
    rdi = v3740;

    // 0x140d744f0: mov rcx, rdi
    rcx = v3753;

    // 0x140d744f7: mov rdx, rdi
    rdx = v3753;

    // 0x140d7450e: mov rbx, r13
    rbx = v2794;

    // 0x140d74511: xor rbx, rdi
    rbx = v3789;

    // 0x140d74518: mov rcx, rbx
    rcx = v3800;

    // 0x140d7451f: mov r13, rbx
    r13 = v3800;

    // 0x140d74534: imul r11, r15
    r11 = v3597;

    // 0x140d74547: imul r8, r15
    r8 = v3654;

    // 0x140d74586: mov r10, r9
    r10 = v3744;

    // 0x140d7458d: mov rax, r9
    rax = v3744;

    // 0x140d74590: xor rax, r13
    rax = v3944;

    // 0x140d74597: mov rcx, rax
    rcx = v3968;

    // 0x140d7459e: mov r9, rax
    r9 = v3968;

    // 0x140d745e1: mov rsi, r10
    rsi = v3946;

    // 0x140d745e4: xor rsi, rax
    rsi = v4058;

    // 0x140d745eb: mov rcx, rsi
    rcx = v4069;

    // 0x140d745f2: mov r9, rsi
    r9 = v4069;

    // 0x140d745f9: shr r9, cl
    r9 = v4084;

    // 0x140d7461d: mov r9, rcx
    r9 = v4142;

    // 0x140d7462a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3364;

    // 0x140d7462e: mov rsi, rdx
    rsi = v4148;

    // 0x140d74631: xor rsi, rax
    rsi = t3;

    // 0x140d74634: imul rsi, rax
    rsi = t4;

    // 0x140d74638: mov rcx, rsi
    rcx = v4159;

    // 0x140d7463b: shr rcx, 0x3c
    rcx = t5;

    // 0x140d7463f: mov r11, rsi
    r11 = v4159;

    // 0x140d74642: shr r11, 0x20
    r11 = t6;

    // 0x140d74646: shr r11, cl
    r11 = t7;

    // 0x140d74658: xor r11, rsi
    r11 = t8;

    // 0x140d7465b: imul r11, rax
    r11 = t9;

    // 0x140d74669: mov rdi, rdx
    rdi = v4148;

    // 0x140d7466c: mov r10, rdx
    r10 = v4148;

    // 0x140d7466f: xor rdi, rsi
    rdi = t10;

    // 0x140d74672: imul rdi, rsi
    rdi = t11;

    // 0x140d74676: mov rcx, rdi
    rcx = v4243;

    // 0x140d74679: shr rcx, 0x3c
    rcx = t12;

    // 0x140d7467d: mov rax, rdi
    rax = v4243;

    // 0x140d74680: shr rax, 0x20
    rax = t13;

    // 0x140d74684: shr rax, cl
    rax = t14;

    // 0x140d74687: xor rax, rdi
    rax = t15;

    // 0x140d7468a: imul rax, rsi
    rax = t16;

    // 0x140d7468e: xor rax, r11
    rax = t17;

    // 0x140d7469b: mov rdi, rdx
    rdi = v4148;

    // 0x140d7469e: xor rdi, rsi
    rdi = t18;

    // 0x140d746a1: imul rdi, rsi
    rdi = t19;

    // 0x140d746a5: mov rcx, rdi
    rcx = v4301;

    // 0x140d746a8: shr rcx, 0x3c
    rcx = t20;

    // 0x140d746ac: mov r8, rdi
    r8 = v4301;

    // 0x140d746af: shr r8, 0x20
    r8 = t21;

    // 0x140d746b3: shr r8, cl
    r8 = t22;

    // 0x140d746c0: xor rcx, rax
    rcx = t23;

    // 0x140d746c3: xor r8, rdi
    r8 = t24;

    // 0x140d746c6: imul r8, rsi
    r8 = t25;

    // 0x140d746ca: xor r8, r11
    r8 = t26;

    // 0x140d746d7: xor rax, r8
    rax = t27;

    // 0x140d746da: or rax, rcx
    rax = t28;

    // 0x140d746e7: mov rdi, rdx
    rdi = v4148;

    // 0x140d746ea: xor rdi, rsi
    rdi = t29;

    // 0x140d746ed: imul rdi, rsi
    rdi = t30;

    // 0x140d746f1: mov rcx, rdi
    rcx = v4384;

    // 0x140d746f4: shr rcx, 0x3c
    rcx = t31;

    // 0x140d746f8: mov r8, rdi
    r8 = v4384;

    // 0x140d746fb: shr r8, 0x20
    r8 = t32;

    // 0x140d746ff: shr r8, cl
    r8 = t33;

    // 0x140d74702: xor r8, rdi
    r8 = t34;

    // 0x140d74705: imul r8, rsi
    r8 = t35;

    // 0x140d74709: xor r8, r11
    r8 = t36;

    // 0x140d74716: xor rcx, r8
    rcx = t37;

    // 0x140d7471d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2796;

    // 0x140d74723: mov rdi, r15
    rdi = v3288;

    // 0x140d74732: sub r15, r12
    r15 = v4457;

    // 0x140d74735: imul r15, rdx
    r15 = v4459;

    // 0x140d74740: or rcx, rax
    rcx = t38;

    // 0x140d74743: setne r8b
    r8 = t39;

    // 0x140d7474c: and r8d, eax
    r8 = t40;

    // 0x140d7474f: and r8d, dword ptr [rbp - 0x20]
    r8 = t41;

    // 0x140d74753: or rbx, qword ptr [rbp - 0x50]
    rbx = v4140;

    // 0x140d74757: or r13, rdx
    r13 = v4040;

    // 0x140d7475a: or rbx, r13
    rbx = v4523;

    // 0x140d74767: mov rax, rsi
    rax = v4444;

    // 0x140d7477a: or r14, r8
    r14 = v4516;

    // 0x140d7477d: mov r9, qword ptr [rbp - 0x48]
    r9 = v3744;

    // 0x140d74781: mov rax, r10
    rax = v4234;

    // 0x140d74784: sub rax, r9
    rax = v4582;

    // 0x140d74787: imul rax, r14
    rax = t42;

    // 0x140d7478b: add rax, r9
    rax = v4592;

    // 0x140d747a4: mov r10, rbx
    r10 = v4537;

    // 0x140d747c3: xor r9, rsi
    r9 = v4635;

    // 0x140d747ca: mov rcx, r9
    rcx = v4644;

    // 0x140d747d1: mov rax, r9
    rax = v4644;

    // 0x140d747e9: mov rcx, rax
    rcx = v4684;

    // 0x140d747ec: sub rcx, r12
    rcx = v4691;

    // 0x140d747ff: mov r13, qword ptr [rbp - 0x68]
    r13 = v3312;

    // 0x140d74803: add r12, r13
    r12 = v4719;

    // 0x140d74816: imul rsi, r8
    rsi = t43;

    // 0x140d7481a: add rcx, rsi
    rcx = t44;

    // 0x140d7481d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2792;

    // 0x140d74824: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3325;

    // 0x140d74828: sub rsi, r15
    rsi = t45;

    // 0x140d7482b: sub rsi, rdx
    rsi = t46;

    // 0x140d74838: add r9, rsi
    r9 = t47;

    // 0x140d7484b: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x140d74853: imul r9, r14
    r9 = t48;

    // 0x140d74857: add r9, rsi
    r9 = t49;

    // 0x140d7485f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3294;

    // 0x140d74866: mov r9, qword ptr [rbp - 0x88]
    r9 = v3338;

    // 0x140d7486d: sub r9, rdx
    r9 = t50;

    // 0x140d74870: imul r9, r14
    r9 = t51;

    // 0x140d74874: add r9, rdx
    r9 = t52;

    // 0x140d74886: mov r9, qword ptr [rbp - 0x98]
    r9 = v3351;

    // 0x140d74891: imul rdx, r8
    rdx = t53;

    // 0x140d74895: add rdx, r9
    rdx = t54;

    // 0x140d7489d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4596;

    // 0x140d748a6: imul r14, qword ptr [rbp - 0x80]
    r14 = t55;

    // 0x140d748ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3437;

    // 0x140d748bc: add rdx, r14
    rdx = t56;

    // 0x140d748d5: add rdx, r11
    rdx = v4619;

    // 0x140d748e6: add r10, rdi
    r10 = v4631;

    // 0x140d748ed: add r10, rdx
    r10 = v4963;

    // 0x140d74906: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3392;

    // 0x140d74923: add r9, rdi
    r9 = v5014;

    // 0x140d74938: add rbx, rdi
    rbx = v5038;

    // 0x140d7493f: add rbx, r9
    rbx = v5028;

    // 0x140d7494a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3405;

    // 0x140d74951: sub rsi, rdi
    rsi = t57;

    // 0x140d74954: mov r9, qword ptr [rbp - 0x30]
    r9 = v4450;

    // 0x140d74958: imul rsi, r9
    rsi = v5079;

    // 0x140d74966: imul rdx, rdi
    rdx = t58;

    // 0x140d7496a: add rdi, rsi
    rdi = t59;

    // 0x140d7496d: sub rdx, rsi
    rdx = t60;

    // 0x140d74970: imul rdx, r8
    rdx = t61;

    // 0x140d74974: add rdx, rdi
    rdx = t62;

    // 0x140d7498d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4201;

    // 0x140d74995: sub rax, rdx
    rax = v4684;

    // 0x140d749a5: add rdx, r13
    rdx = v4719;

    // 0x140d749b5: imul rsi, r8
    rsi = t63;

    // 0x140d749b9: add rax, rsi
    rax = t64;

    // 0x140d749ea: add rsi, rdx
    rsi = v5225;

    // 0x140d749ed: imul rsi, r9
    rsi = v5227;

    // 0x140d74a01: imul rdi, r8
    rdi = t65;

    // 0x140d74a05: add rax, qword ptr [rbp - 0xa8]
    rax = v3377;

    // 0x140d74a0f: add rax, rdi
    rax = t66;

    // 0x140d74a12: add rax, rcx
    rax = t67;

    // 0x140d74a1f: add rcx, rax
    rcx = t68;

    // 0x140d74a29: pop rbp
    rbp = v2057;

    // 0x1420d1655: mov rbp, rsp
    rbp = v5316;

    // 0x1420d165f: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1420d1667: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v4989;

    // 0x1420d166f: mov r10, qword ptr [r12 + 0x198]
    r10 = v5194;

    // 0x1420d1696: xor r8, r10
    r8 = t69;

    // 0x1420d16a8: setb cl
    rcx = t70;

    // 0x1420d16c1: seta al
    rax = t71;

    // 0x1420d16c4: mov r9, rax
    r9 = v5417;

    // 0x1420d16dc: mov rax, rdi
    rax = v5338;

    // 0x1420d16ea: add rdx, rcx
    rdx = v5442;

    // 0x1420d16ed: sub rdx, r8
    rdx = t72;

    // 0x1420d16fa: add rdi, rdx
    rdi = t73;

    // 0x1420d16fd: imul rdi, r9
    rdi = t74;

    // 0x1420d1701: mov r15, r9
    r15 = v5419;

    // 0x1420d1704: add r8, rax
    r8 = t75;

    // 0x1420d1707: add r8, rsi
    r8 = v5493;

    // 0x1420d170a: add r8, rdi
    r8 = t76;

    // 0x1420d171f: xor rdx, r10
    rdx = t77;

    // 0x1420d1722: mov r14, r10
    r14 = v5342;

    // 0x1420d1733: add rdi, rdx
    rdi = t78;

    // 0x1420d1736: add rdi, rsi
    rdi = v5556;

    // 0x1420d1739: shr rdi, 0x3f
    rdi = t79;

    // 0x1420d174e: mov r10, rsi
    r10 = v5346;

    // 0x1420d1751: xor r10, rdx
    r10 = v5595;

    // 0x1420d1758: mov rcx, r10
    rcx = v5606;

    // 0x1420d175f: mov r9, r10
    r9 = v5606;

    // 0x1420d1773: mov rax, r12
    rax = v4807;

    // 0x1420d177a: mov r12, rsi
    r12 = v5346;

    // 0x1420d177d: xor r12, r11
    r12 = v5635;

    // 0x1420d1784: mov rcx, r12
    rcx = v5659;

    // 0x1420d178b: mov r13, r12
    r13 = v5659;

    // 0x1420d17bd: mov r11, rsi
    r11 = v5346;

    // 0x1420d17c0: xor r11, rdx
    r11 = v5726;

    // 0x1420d17c7: mov rcx, r11
    rcx = v5737;

    // 0x1420d17ce: mov r12, r11
    r12 = v5737;

    // 0x1420d17fc: xor rsi, r10
    rsi = v5800;

    // 0x1420d1803: mov rcx, rsi
    rcx = v5809;

    // 0x1420d180a: mov r11, rsi
    r11 = v5809;

    // 0x1420d182b: mov esi, r14d
    rsi = t80;

    // 0x1420d182e: and esi, r15d
    rsi = t81;

    // 0x1420d1831: mov r12, r15
    r12 = v5491;

    // 0x1420d1834: mov r15, rsi
    r15 = v5869;

    // 0x1420d1844: mov r14, qword ptr [rax + 0x88]
    r14 = v2058;

    // 0x1420d1859: mov rsi, r14
    rsi = v5905;

    // 0x1420d185c: xor rsi, r10
    rsi = t82;

    // 0x1420d185f: imul rsi, r10
    rsi = t83;

    // 0x1420d1863: mov rcx, rsi
    rcx = v5920;

    // 0x1420d1866: shr rcx, 0x3c
    rcx = t84;

    // 0x1420d186a: mov rdx, rsi
    rdx = v5920;

    // 0x1420d186d: shr rdx, 0x20
    rdx = t85;

    // 0x1420d1871: shr rdx, cl
    rdx = t86;

    // 0x1420d1874: xor rdx, rsi
    rdx = t87;

    // 0x1420d1881: mov r13, r14
    r13 = v5905;

    // 0x1420d1884: xor r13, r11
    r13 = t88;

    // 0x1420d1887: imul r13, r11
    r13 = t89;

    // 0x1420d188b: mov rcx, r13
    rcx = v5967;

    // 0x1420d188e: shr rcx, 0x3c
    rcx = t90;

    // 0x1420d1892: mov rsi, r13
    rsi = v5967;

    // 0x1420d1895: shr rsi, 0x20
    rsi = t91;

    // 0x1420d1899: shr rsi, cl
    rsi = t92;

    // 0x1420d189c: imul rdx, r10
    rdx = t93;

    // 0x1420d18a0: xor rsi, r13
    rsi = t94;

    // 0x1420d18a3: imul rsi, r11
    rsi = t95;

    // 0x1420d18a7: xor rdx, rsi
    rdx = t96;

    // 0x1420d18b4: mov r11, r14
    r11 = v5905;

    // 0x1420d18bb: xor r11, r10
    r11 = t97;

    // 0x1420d18be: imul r11, r10
    r11 = t98;

    // 0x1420d18c2: mov rcx, r11
    rcx = v6040;

    // 0x1420d18c5: shr rcx, 0x3c
    rcx = t99;

    // 0x1420d18c9: mov r13, r11
    r13 = v6040;

    // 0x1420d18cc: shr r13, 0x20
    r13 = t100;

    // 0x1420d18d0: shr r13, cl
    r13 = t101;

    // 0x1420d18dd: xor rcx, rdx
    rcx = t102;

    // 0x1420d18e0: xor r13, r11
    r13 = t103;

    // 0x1420d18e3: imul r13, r10
    r13 = t104;

    // 0x1420d18e7: xor r13, rsi
    r13 = t105;

    // 0x1420d18f8: xor rdx, r13
    rdx = t106;

    // 0x1420d18fb: or rdx, rcx
    rdx = t107;

    // 0x1420d1908: mov r11, r14
    r11 = v5905;

    // 0x1420d190b: xor r11, r10
    r11 = t108;

    // 0x1420d190e: imul r11, r10
    r11 = t109;

    // 0x1420d1912: mov rcx, r11
    rcx = v6134;

    // 0x1420d1915: shr rcx, 0x3c
    rcx = t110;

    // 0x1420d1919: mov r13, r11
    r13 = v6134;

    // 0x1420d191c: shr r13, 0x20
    r13 = t111;

    // 0x1420d1920: shr r13, cl
    r13 = t112;

    // 0x1420d1923: xor r13, r11
    r13 = t113;

    // 0x1420d1926: imul r13, r10
    r13 = t114;

    // 0x1420d192a: xor r13, rsi
    r13 = t115;

    // 0x1420d1937: xor rcx, r13
    rcx = t116;

    // 0x1420d193d: and dil, r9b
    rdi = t117;

    // 0x1420d1940: xor dil, r9b
    rdi = t118;

    // 0x1420d1943: movzx edi, dil
    rdi = t119;

    // 0x1420d194e: or rdi, r15
    rdi = t120;

    // 0x1420d1955: or rcx, rdx
    rcx = t121;

    // 0x1420d195d: sete cl
    rcx = t122;

    // 0x1420d1960: and ecx, r12d
    rcx = t123;

    // 0x1420d1963: mov r11, rcx
    r11 = v6256;

    // 0x1420d1974: mov r12, qword ptr [rbp - 0x48]
    r12 = v5342;

    // 0x1420d1978: xor rax, r12
    rax = t124;

    // 0x1420d1985: add rcx, rax
    rcx = t125;

    // 0x1420d1988: mov r15, qword ptr [rbp - 0x78]
    r15 = v4807;

    // 0x1420d1994: xor rcx, qword ptr [r15 + 0x150]
    rcx = t126;

    // 0x1420d19a2: mov rax, qword ptr [r15]
    rax = v4751;

    // 0x1420d19ac: mov rax, qword ptr [r15 + 0x30]
    rax = v4859;

    // 0x1420d19b4: mov rax, qword ptr [r15 + 0x48]
    rax = v4890;

    // 0x1420d19bf: mov rax, qword ptr [r15 + 0x50]
    rax = v4909;

    // 0x1420d19c7: mov rax, qword ptr [r15 + 0xc0]
    rax = v2390;

    // 0x1420d19d5: mov rax, qword ptr [r15 + 0xe8]
    rax = v4938;

    // 0x1420d19e3: mov rax, qword ptr [r15 + 0x100]
    rax = v2055;

    // 0x1420d19f1: movzx r14d, byte ptr [r15 + 0x120]
    r14 = t127;

    // 0x1420d19f9: mov rax, qword ptr [r15 + 0x128]
    rax = v5058;

    // 0x1420d1a07: mov rax, qword ptr [r15 + 0x170]
    rax = v5119;

    // 0x1420d1a15: mov rax, qword ptr [r15 + 8]
    rax = v4824;

    // 0x1420d1a19: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x1420d1a70: xor rbx, r12
    rbx = t128;

    // 0x1420d1a84: sub rcx, rbx
    rcx = t129;

    // 0x1420d1a8b: add rax, rcx
    rax = t130;

    // 0x1420d1a92: mov rax, qword ptr [rbp - 0x60]
    rax = v6226;

    // 0x1420d1a96: or rax, r11
    rax = t131;

    // 0x1420d1aa0: mov r10, qword ptr [rbp - 0x70]
    r10 = v6332;

    // 0x1420d1aa4: imul rax, r10
    rax = t132;

    // 0x1420d1abc: imul rcx, r10
    rcx = t133;

    // 0x1420d1aca: imul rax, r11
    rax = t134;

    // 0x1420d1ad5: add rcx, rax
    rcx = t135;

    // 0x1420d1adf: add r15, rcx
    r15 = t136;

    // 0x1420d1b5d: mov rbx, r12
    rbx = v6278;

    // 0x1420d1b60: xor rdi, r12
    rdi = t137;

    // 0x1420d1b63: mov r8, qword ptr [rbp - 0x28]
    r8 = v5442;

    // 0x1420d1b67: mov rax, r8
    rax = v6880;

    // 0x1420d1b6a: sub rax, rdi
    rax = t138;

    // 0x1420d1b77: add r9, rax
    r9 = t139;

    // 0x1420d1b8a: seta r15b
    r15 = t140;

    // 0x1420d1b9e: seta r13b
    r13 = t141;

    // 0x1420d1baf: setb al
    rax = t142;

    // 0x1420d1bb5: or al, r15b
    rax = t143;

    // 0x1420d1bb8: movzx ecx, al
    rcx = t144;

    // 0x1420d1bbb: imul r9, rcx
    r9 = t145;

    // 0x1420d1bbf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5338;

    // 0x1420d1bc3: add rdi, rsi
    rdi = t146;

    // 0x1420d1bc6: add rdi, r9
    rdi = t147;

    // 0x1420d1bd3: xor rax, r12
    rax = t148;

    // 0x1420d1bd6: mov r9, r8
    r9 = v6880;

    // 0x1420d1bd9: sub r9, rax
    r9 = t149;

    // 0x1420d1be6: add r10, r9
    r10 = t150;

    // 0x1420d1be9: imul r10, rcx
    r10 = t151;

    // 0x1420d1bed: add rax, rsi
    rax = t152;

    // 0x1420d1bf0: add rax, r10
    rax = t153;

    // 0x1420d1c1b: xor rax, r12
    rax = t154;

    // 0x1420d1c1e: mov r10, r8
    r10 = v6880;

    // 0x1420d1c21: sub r10, rax
    r10 = t155;

    // 0x1420d1c2e: add r11, r10
    r11 = t156;

    // 0x1420d1c31: imul r11, rcx
    r11 = t157;

    // 0x1420d1c35: add rax, rsi
    rax = t158;

    // 0x1420d1c38: add rax, r11
    rax = t159;

    // 0x1420d1c4a: mov eax, ebx
    rax = t160;

    // 0x1420d1c4c: xor eax, 0x679cfa0b
    rax = t161;

    // 0x1420d1c51: add eax, 0x324d33d2
    rax = t162;

    // 0x1420d1c64: xor rax, r12
    rax = t163;

    // 0x1420d1c67: mov rdi, r8
    rdi = v6880;

    // 0x1420d1c6a: sub rdi, rax
    rdi = t164;

    // 0x1420d1c77: add r9, rdi
    r9 = t165;

    // 0x1420d1c7a: imul r9, rcx
    r9 = t166;

    // 0x1420d1c7e: add rax, rsi
    rax = t167;

    // 0x1420d1c81: add rax, r9
    rax = t168;

    // 0x1420d1c8e: mov r12, qword ptr [rbp - 0x50]
    r12 = v5905;

    // 0x1420d1ca0: xor rax, rbx
    rax = t169;

    // 0x1420d1ca3: mov rdi, r8
    rdi = v6880;

    // 0x1420d1ca6: sub rdi, rax
    rdi = t170;

    // 0x1420d1cb3: add r9, rdi
    r9 = t171;

    // 0x1420d1cb6: imul r9, rcx
    r9 = t172;

    // 0x1420d1cba: add rax, rsi
    rax = t173;

    // 0x1420d1cbd: add rax, r9
    rax = t174;

    // 0x1420d1cca: xor rdi, rbx
    rdi = t175;

    // 0x1420d1cd7: add r9, rdi
    r9 = t176;

    // 0x1420d1cf2: xor rdi, rbx
    rdi = t177;

    // 0x1420d1cf5: sub r8, rdi
    r8 = t178;

    // 0x1420d1d02: add rax, r8
    rax = t179;

    // 0x1420d1d05: imul rax, rcx
    rax = t180;

    // 0x1420d1d09: add rdi, rsi
    rdi = t181;

    // 0x1420d1d0c: add rdi, rax
    rdi = t182;

    // 0x1420d1d19: mov r8, r14
    r8 = v6411;

    // 0x1420d1d1c: xor r8, r9
    r8 = t183;

    // 0x1420d1d1f: imul r8, r9
    r8 = t184;

    // 0x1420d1d23: mov rcx, r8
    rcx = v7380;

    // 0x1420d1d26: shr rcx, 0x3c
    rcx = t185;

    // 0x1420d1d2a: mov rax, r8
    rax = v7380;

    // 0x1420d1d2d: shr rax, 0x20
    rax = t186;

    // 0x1420d1d31: shr rax, cl
    rax = t187;

    // 0x1420d1d34: xor rax, r8
    rax = t188;

    // 0x1420d1d41: mov r11, r14
    r11 = v6411;

    // 0x1420d1d44: xor r11, r10
    r11 = t189;

    // 0x1420d1d47: imul r11, r10
    r11 = t190;

    // 0x1420d1d4b: mov rcx, r11
    rcx = v7427;

    // 0x1420d1d4e: shr rcx, 0x3c
    rcx = t191;

    // 0x1420d1d52: mov r8, r11
    r8 = v7427;

    // 0x1420d1d55: shr r8, 0x20
    r8 = t192;

    // 0x1420d1d59: shr r8, cl
    r8 = t193;

    // 0x1420d1d5c: imul rax, r9
    rax = t194;

    // 0x1420d1d60: xor r8, r11
    r8 = t195;

    // 0x1420d1d63: imul r8, r10
    r8 = t196;

    // 0x1420d1d67: xor rax, r8
    rax = t197;

    // 0x1420d1d74: mov r10, r14
    r10 = v6411;

    // 0x1420d1d77: xor r10, r9
    r10 = t198;

    // 0x1420d1d7a: imul r10, r9
    r10 = t199;

    // 0x1420d1d7e: mov rcx, r10
    rcx = v7489;

    // 0x1420d1d81: shr rcx, 0x3c
    rcx = t200;

    // 0x1420d1d85: mov r11, r10
    r11 = v7489;

    // 0x1420d1d88: shr r11, 0x20
    r11 = t201;

    // 0x1420d1d8c: shr r11, cl
    r11 = t202;

    // 0x1420d1d99: xor rcx, rax
    rcx = t203;

    // 0x1420d1d9c: xor r11, r10
    r11 = t204;

    // 0x1420d1d9f: imul r11, r9
    r11 = t205;

    // 0x1420d1da3: xor r11, r8
    r11 = t206;

    // 0x1420d1db0: xor rax, r11
    rax = t207;

    // 0x1420d1db3: or rax, rcx
    rax = t208;

    // 0x1420d1dc0: xor r14, r9
    r14 = t209;

    // 0x1420d1dc3: imul r14, r9
    r14 = t210;

    // 0x1420d1dc7: mov rcx, r14
    rcx = v7570;

    // 0x1420d1dca: shr rcx, 0x3c
    rcx = t211;

    // 0x1420d1dce: mov r10, r14
    r10 = v7570;

    // 0x1420d1dd1: shr r10, 0x20
    r10 = t212;

    // 0x1420d1dd5: shr r10, cl
    r10 = t213;

    // 0x1420d1dd8: xor r10, r14
    r10 = t214;

    // 0x1420d1ddb: imul r10, r9
    r10 = t215;

    // 0x1420d1ddf: xor r10, r8
    r10 = t216;

    // 0x1420d1dec: xor rcx, r10
    rcx = t217;

    // 0x1420d1def: mov edx, ebx
    rdx = t218;

    // 0x1420d1df1: xor dl, 0x1f
    rdx = t219;

    // 0x1420d1df4: mov r8d, ebx
    r8 = t220;

    // 0x1420d1df7: xor r8b, 0x9a
    r8 = t221;

    // 0x1420d1dfb: sub r8b, dl
    r8 = t222;

    // 0x1420d1dfe: add r8b, 0xc6
    r8 = t223;

    // 0x1420d1e02: or rcx, rax
    rcx = t224;

    // 0x1420d1e05: sete al
    rax = t225;

    // 0x1420d1e08: mul r8b
    rax = t226;

    // 0x1420d1e0b: add al, dl
    rax = t227;

    // 0x1420d1e0d: add al, 0x57
    rax = t228;

    // 0x1420d1e1c: mov r11, qword ptr [rbp - 0x88]
    r11 = v6371;

    // 0x1420d1e23: mov rcx, r11
    rcx = v7697;

    // 0x1420d1e3a: xor rdx, rbx
    rdx = t229;

    // 0x1420d1e3d: add rdx, rcx
    rdx = t230;

    // 0x1420d1e4a: add rax, rdx
    rax = t231;

    // 0x1420d1e57: xor rdx, rbx
    rdx = t232;

    // 0x1420d1e5a: add rdx, rcx
    rdx = t233;

    // 0x1420d1e67: add rcx, rdx
    rcx = t234;

    // 0x1420d1e6a: mov rdx, rsi
    rdx = v6971;

    // 0x1420d1e7a: xor rdi, rbx
    rdi = t235;

    // 0x1420d1e7d: add rdi, rdx
    rdi = t236;

    // 0x1420d1e80: mov rsi, rdx
    rsi = v7767;

    // 0x1420d1e8d: add rdx, rdi
    rdx = t237;

    // 0x1420d1e9a: xor r8, rbx
    r8 = t238;

    // 0x1420d1e9d: add r8, rsi
    r8 = t239;

    // 0x1420d1ea0: imul rdx, r13
    rdx = t240;

    // 0x1420d1ea4: sub r8, rdx
    r8 = t241;

    // 0x1420d1eb1: add rdi, r8
    rdi = t242;

    // 0x1420d1ebe: xor r8, rbx
    r8 = t243;

    // 0x1420d1ecb: xor r9, rbx
    r9 = t244;

    // 0x1420d1ece: sub r9, r8
    r9 = t245;

    // 0x1420d1edb: add r10, r9
    r10 = t246;

    // 0x1420d1ede: add r8, r11
    r8 = t247;

    // 0x1420d1eeb: add r9, r8
    r9 = t248;

    // 0x1420d1ef2: imul r10, r15
    r10 = t249;

    // 0x1420d1ef6: add r9, r10
    r9 = t250;

    // 0x1420d1ef9: imul rax, r15
    rax = t251;

    // 0x1420d1f05: imul rcx, r15
    rcx = t252;

    // 0x1420d1f09: add rdx, r14
    rdx = t253;

    // 0x1420d1f10: imul rdi, r15
    rdi = t254;

    // 0x1420d1f22: mov rdx, r12
    rdx = v7228;

    // 0x1420d1f25: xor rdx, rax
    rdx = t255;

    // 0x1420d1f28: imul rdx, rax
    rdx = t256;

    // 0x1420d1f2c: mov rcx, rdx
    rcx = v7977;

    // 0x1420d1f2f: shr rcx, 0x3c
    rcx = t257;

    // 0x1420d1f33: mov rdi, rdx
    rdi = v7977;

    // 0x1420d1f36: shr rdi, 0x20
    rdi = t258;

    // 0x1420d1f3a: shr rdi, cl
    rdi = t259;

    // 0x1420d1f3d: xor rdi, rdx
    rdi = t260;

    // 0x1420d1f40: imul rdi, rax
    rdi = t261;

    // 0x1420d1f44: xor rdi, qword ptr [rbp - 0x10]
    rdi = t262;

    // 0x1420d1f52: add r12, rdi
    r12 = t263;

    // 0x1420d1f5f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6358;

    // 0x1420d1f63: mov rdi, r14
    rdi = v8036;

    // 0x1420d1f66: xor rdi, rdx
    rdi = t264;

    // 0x1420d1f69: imul rdi, rdx
    rdi = t265;

    // 0x1420d1f6d: mov rcx, rdi
    rcx = v8047;

    // 0x1420d1f70: shr rcx, 0x3c
    rcx = t266;

    // 0x1420d1f74: mov rsi, rdi
    rsi = v8047;

    // 0x1420d1f77: shr rsi, 0x20
    rsi = t267;

    // 0x1420d1f7b: shr rsi, cl
    rsi = t268;

    // 0x1420d1f88: mov r9, r14
    r9 = v8036;

    // 0x1420d1f8b: xor r9, r8
    r9 = t269;

    // 0x1420d1f8e: imul r9, r8
    r9 = t270;

    // 0x1420d1f92: mov rcx, r9
    rcx = v8087;

    // 0x1420d1f95: shr rcx, 0x3c
    rcx = t271;

    // 0x1420d1f99: mov rax, r9
    rax = v8087;

    // 0x1420d1f9c: shr rax, 0x20
    rax = t272;

    // 0x1420d1fa0: shr rax, cl
    rax = t273;

    // 0x1420d1fa3: xor rsi, rdi
    rsi = t274;

    // 0x1420d1fa6: imul rsi, rdx
    rsi = t275;

    // 0x1420d1faa: xor rax, r9
    rax = t276;

    // 0x1420d1fad: imul rax, r8
    rax = t277;

    // 0x1420d1fb1: xor rsi, rax
    rsi = t278;

    // 0x1420d1fbe: xor rdx, rsi
    rdx = t279;

    // 0x1420d1fcb: mov rdi, r14
    rdi = v8036;

    // 0x1420d1fce: xor rdi, rsi
    rdi = t280;

    // 0x1420d1fd1: imul rdi, rsi
    rdi = t281;

    // 0x1420d1fd5: mov rcx, rdi
    rcx = v8165;

    // 0x1420d1fd8: shr rcx, 0x3c
    rcx = t282;

    // 0x1420d1fdc: mov r8, rdi
    r8 = v8165;

    // 0x1420d1fdf: shr r8, 0x20
    r8 = t283;

    // 0x1420d1fe3: shr r8, cl
    r8 = t284;

    // 0x1420d1fe6: xor r8, rdi
    r8 = t285;

    // 0x1420d1fe9: imul r8, rsi
    r8 = t286;

    // 0x1420d1fed: xor r8, rax
    r8 = t287;

    // 0x1420d1ffa: xor rsi, r8
    rsi = t288;

    // 0x1420d2007: mov r8, r14
    r8 = v8036;

    // 0x1420d200a: xor r8, rdi
    r8 = t289;

    // 0x1420d200d: imul r8, rdi
    r8 = t290;

    // 0x1420d2011: mov rcx, r8
    rcx = v8232;

    // 0x1420d2014: shr rcx, 0x3c
    rcx = t291;

    // 0x1420d2018: mov r9, r8
    r9 = v8232;

    // 0x1420d201b: shr r9, 0x20
    r9 = t292;

    // 0x1420d201f: shr r9, cl
    r9 = t293;

    // 0x1420d2022: or rsi, rdx
    rsi = t294;

    // 0x1420d2025: xor r9, r8
    r9 = t295;

    // 0x1420d2028: imul r9, rdi
    r9 = t296;

    // 0x1420d202c: xor r9, rax
    r9 = t297;

    // 0x1420d2039: xor rcx, r9
    rcx = t298;

    // 0x1420d203c: add r10, qword ptr [rbp - 0x58]
    r10 = v6544;

    // 0x1420d2059: mov r10, qword ptr [rbp - 0x60]
    r10 = v6226;

    // 0x1420d205d: imul rdx, r10
    rdx = t299;

    // 0x1420d206f: imul r10, rdx
    r10 = t300;

    // 0x1420d2073: add r12, r10
    r12 = t301;

    // 0x1420d2076: imul r12, qword ptr [rbp - 0x80]
    r12 = t302;

    // 0x1420d207b: mov edx, r13d
    rdx = t303;

    // 0x1420d207e: and dl, bl
    rdx = t304;

    // 0x1420d2080: mov r15, rbx
    r15 = v6871;

    // 0x1420d2083: sub r10, r12
    r10 = t305;

    // 0x1420d2090: add rbx, r10
    rbx = t306;

    // 0x1420d2093: movzx edx, dl
    rdx = t307;

    // 0x1420d209a: imul rbx, rdx
    rbx = t308;

    // 0x1420d209e: or rcx, rsi
    rcx = t309;

    // 0x1420d20a6: sete cl
    rcx = t310;

    // 0x1420d20ad: and ecx, r13d
    rcx = t311;

    // 0x1420d20b0: mov rsi, rcx
    rsi = v8426;

    // 0x1420d20c1: mov r9, r14
    r9 = v8036;

    // 0x1420d20c4: xor r9, rdx
    r9 = t312;

    // 0x1420d20c7: imul r9, rdx
    r9 = t313;

    // 0x1420d20cb: mov rcx, r9
    rcx = v8457;

    // 0x1420d20ce: shr rcx, 0x3c
    rcx = t314;

    // 0x1420d20d2: mov rdi, r9
    rdi = v8457;

    // 0x1420d20d5: shr rdi, 0x20
    rdi = t315;

    // 0x1420d20d9: shr rdi, cl
    rdi = t316;

    // 0x1420d20dc: xor rdi, r9
    rdi = t317;

    // 0x1420d20df: imul rdi, rdx
    rdi = t318;

    // 0x1420d20e3: xor rdi, rax
    rdi = t319;

    // 0x1420d20ed: lea rax, [r10 + rdi]
    rax = t320;

    // 0x1420d20f1: sub rax, rbx
    rax = t321;

    // 0x1420d20fe: add r11, rax
    r11 = t322;

    // 0x1420d2101: imul r11, rsi
    r11 = t323;

    // 0x1420d2105: lea rcx, [rbx + r11]
    rcx = t324;

    // 0x1420d210d: mov rax, r10
    rax = v8373;

    // 0x1420d2110: sub rax, rcx
    rax = t325;

    // 0x1420d211d: add r13, rax
    r13 = t326;

    // 0x1420d212a: mov rax, qword ptr [rbp - 0x68]
    rax = v7924;

    // 0x1420d212e: mov rsi, rax
    rsi = v8574;

    // 0x1420d2131: xor rsi, r8
    rsi = v8572;

    // 0x1420d2138: mov rcx, rsi
    rcx = v8585;

    // 0x1420d213f: mov rdi, rsi
    rdi = v8585;

    // 0x1420d2153: mov rdx, rax
    rdx = v8574;

    // 0x1420d2156: mov r14, rax
    r14 = v8574;

    // 0x1420d2159: xor rdx, r9
    rdx = v8614;

    // 0x1420d2160: mov rcx, rdx
    rcx = v8627;

    // 0x1420d2167: mov rax, rdx
    rax = v8627;

    // 0x1420d2199: mov rsi, r14
    rsi = v8618;

    // 0x1420d219c: mov r8, r14
    r8 = v8618;

    // 0x1420d219f: xor rsi, rax
    rsi = v8694;

    // 0x1420d21a6: mov rcx, rsi
    rcx = v8707;

    // 0x1420d21ad: mov r9, rsi
    r9 = v8707;

    // 0x1420d21ce: mov rsi, r15
    rsi = v8371;

    // 0x1420d21d1: mov ecx, esi
    rcx = t327;

    // 0x1420d21d3: xor cl, 1
    rcx = t328;

    // 0x1420d21d9: mov ecx, esi
    rcx = t329;

    // 0x1420d21db: mov r14, qword ptr [rbp - 0x40]
    r14 = v6919;

    // 0x1420d21df: and cl, r14b
    rcx = t330;

    // 0x1420d21e2: movzx ecx, cl
    rcx = t331;

    // 0x1420d21e9: imul r13, rcx
    r13 = t332;

    // 0x1420d21fd: mov rsi, r8
    rsi = v8698;

    // 0x1420d2200: mov r15, r8
    r15 = v8698;

    // 0x1420d2203: xor rsi, rdx
    rsi = v8819;

    // 0x1420d220a: mov rcx, rsi
    rcx = v8832;

    // 0x1420d2211: mov r9, rsi
    r9 = v8832;

    // 0x1420d2246: mov rsi, r8
    rsi = v8698;

    // 0x1420d2249: xor rsi, rdx
    rsi = v8905;

    // 0x1420d2250: mov rcx, rsi
    rcx = v8916;

    // 0x1420d2257: mov r9, rsi
    r9 = v8916;

    // 0x1420d2271: add r9, r10
    r9 = t333;

    // 0x1420d2274: sub r9, rbx
    r9 = t334;

    // 0x1420d2277: sub r9, r11
    r9 = t335;

    // 0x1420d227a: sub r9, r13
    r9 = t336;

    // 0x1420d2287: add rax, r9
    rax = t337;

    // 0x1420d228a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8328;

    // 0x1420d228e: add rcx, qword ptr [rbp - 0xb0]
    rcx = t338;

    // 0x1420d2295: add rcx, r12
    rcx = t339;

    // 0x1420d2298: add rcx, qword ptr [rbp - 0x38]
    rcx = t340;

    // 0x1420d229c: add rcx, r13
    rcx = t341;

    // 0x1420d22ad: add rcx, rdx
    rcx = t342;

    // 0x1420d22b0: add rcx, rax
    rcx = v9054;

    // 0x1420d22b3: mov r9, rcx
    r9 = v9062;

    // 0x1420d22c4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5905;

    // 0x1420d22c8: mov rax, rdx
    rax = v9085;

    // 0x1420d22cb: and rax, rcx
    rax = t343;

    // 0x1420d22d2: lea rax, [rdx + 0x14]
    rax = t344;

    // 0x1420d22d6: movzx edx, al
    rdx = t345;

    // 0x1420d22d9: and rax, rcx
    rax = t346;

    // 0x1420d22e0: mov rax, qword ptr [rbp - 0x20]
    rax = v6563;

    // 0x1420d22e4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6584;

    // 0x1420d22eb: imul r8, rax
    r8 = t347;

    // 0x1420d22ef: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6544;

    // 0x1420d22f3: sub rdi, r8
    rdi = t348;

    // 0x1420d22f6: add rdx, rdi
    rdx = t349;

    // 0x1420d22f9: mov r13, qword ptr [rbp - 0x48]
    r13 = v5342;

    // 0x1420d22fd: mov ecx, r13d
    rcx = t350;

    // 0x1420d2300: xor cl, 0xfe
    rcx = t351;

    // 0x1420d2303: add cl, 0xb5
    rcx = t352;

    // 0x1420d2309: add r15, rdi
    r15 = v9141;

    // 0x1420d230c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8426;

    // 0x1420d2310: or rcx, qword ptr [rbp - 0x30]
    rcx = t353;

    // 0x1420d2314: imul rdx, rcx
    rdx = t354;

    // 0x1420d2318: mov r11, rcx
    r11 = v9194;

    // 0x1420d231b: sub r15, rdx
    r15 = t355;

    // 0x1420d231e: mov rcx, r8
    rcx = v9135;

    // 0x1420d2321: sub rax, r8
    rax = t356;

    // 0x1420d2324: sub rax, rdx
    rax = t357;

    // 0x1420d2331: add rdi, qword ptr [rbp - 0x98]
    rdi = t358;

    // 0x1420d233c: add rcx, rdi
    rcx = t359;

    // 0x1420d233f: add rcx, rdx
    rcx = t360;

    // 0x1420d2342: mov r10, qword ptr [rbp - 0x18]
    r10 = v8793;

    // 0x1420d2346: imul r15, r10
    r15 = t361;

    // 0x1420d234a: sub rax, r15
    rax = t362;

    // 0x1420d234d: add rcx, r15
    rcx = t363;

    // 0x1420d2354: add rcx, rax
    rcx = v9284;

    // 0x1420d2357: mov r12, qword ptr [rbp - 0x78]
    r12 = v4807;

    // 0x1420d2371: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6332;

    // 0x1420d2375: imul rax, rdx
    rax = t364;

    // 0x1420d2379: mov rcx, rax
    rcx = v9339;

    // 0x1420d237c: mov rax, qword ptr [rbp - 0xd8]
    rax = v6604;

    // 0x1420d238d: imul rax, rdi
    rax = t365;

    // 0x1420d2391: add rax, rcx
    rax = t366;

    // 0x1420d2394: mov rsi, rax
    rsi = v9353;

    // 0x1420d2397: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6649;

    // 0x1420d239e: add rcx, qword ptr [rbp - 0xf8]
    rcx = t367;

    // 0x1420d23a5: imul rdx, rdi
    rdx = t368;

    // 0x1420d23a9: mov rax, rdx
    rax = v9373;

    // 0x1420d23ac: mov r9, r11
    r9 = v9205;

    // 0x1420d23af: imul rcx, r11
    rcx = t369;

    // 0x1420d23b3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6634;

    // 0x1420d23ba: sub rdx, rcx
    rdx = t370;

    // 0x1420d23bd: add rdx, rax
    rdx = t371;

    // 0x1420d23c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v6668;

    // 0x1420d23c7: sub rax, rcx
    rax = t372;

    // 0x1420d23ca: add rcx, rsi
    rcx = t373;

    // 0x1420d23cd: imul rax, r10
    rax = t374;

    // 0x1420d23d1: sub rdx, rax
    rdx = t375;

    // 0x1420d23d4: add rcx, rax
    rcx = t376;

    // 0x1420d23db: mov rbx, r14
    rbx = v8947;

    // 0x1420d23de: add rcx, rdx
    rcx = v9433;

    // 0x1420d23f2: mov rax, qword ptr [rbp - 0x100]
    rax = v6345;

    // 0x1420d23f9: mov rcx, rax
    rcx = v9483;

    // 0x1420d23fc: and rcx, 0xffffffffffffff00
    rcx = t377;

    // 0x1420d2403: or rcx, rdx
    rcx = t378;

    // 0x1420d2410: imul rdx, rcx
    rdx = t379;

    // 0x1420d2414: sub rdx, rax
    rdx = t380;

    // 0x1420d2417: mov r11, qword ptr [rbp - 0x90]
    r11 = v5869;

    // 0x1420d241e: imul rdx, r11
    rdx = t381;

    // 0x1420d2422: sub rcx, rax
    rcx = t382;

    // 0x1420d2425: sub rcx, rdx
    rcx = t383;

    // 0x1420d2428: mov r14, qword ptr [rbp - 0x80]
    r14 = v6256;

    // 0x1420d242c: imul rcx, r14
    rcx = t384;

    // 0x1420d2430: add rcx, rdx
    rcx = t385;

    // 0x1420d243d: imul rdx, rax
    rdx = t386;

    // 0x1420d2441: lea rsi, [rcx + rax]
    rsi = t387;

    // 0x1420d2445: sub rdx, rcx
    rdx = t388;

    // 0x1420d2448: neg rcx
    rcx = t389;

    // 0x1420d244b: imul rcx, r9
    rcx = t390;

    // 0x1420d244f: mov r8, r9
    r8 = v9379;

    // 0x1420d2452: add rsi, rcx
    rsi = t391;

    // 0x1420d2455: sub rdx, rcx
    rdx = t392;

    // 0x1420d2458: mov rcx, rbx
    rcx = v9445;

    // 0x1420d2462: or rbx, r10
    rbx = v9270;

    // 0x1420d2465: imul rdx, rbx
    rdx = t393;

    // 0x1420d2469: add rdx, rsi
    rdx = t394;

    // 0x1420d247b: xor rsi, r13
    rsi = t395;

    // 0x1420d247e: mov r15, r13
    r15 = v9157;

    // 0x1420d2481: mov rax, qword ptr [rbp - 0x108]
    rax = v6384;

    // 0x1420d2488: sub rsi, rax
    rsi = t396;

    // 0x1420d2495: add rdx, rsi
    rdx = t397;

    // 0x1420d24a2: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7924;

    // 0x1420d24bd: imul rdx, r8
    rdx = t398;

    // 0x1420d24c1: mov r13, r8
    r13 = v9579;

    // 0x1420d24c4: add rax, rdx
    rax = t399;

    // 0x1420d24cb: sub rsi, rax
    rsi = t400;

    // 0x1420d24ce: add rsi, rdi
    rsi = v9743;

    // 0x1420d24d1: imul rsi, r10
    rsi = t401;

    // 0x1420d24d5: add rax, rsi
    rax = t402;

    // 0x1420d24d8: add rsi, rdx
    rsi = t403;

    // 0x1420d24db: neg rsi
    rsi = t404;

    // 0x1420d24e2: add rsi, rax
    rsi = v9763;

    // 0x1420d24f7: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5340;

    // 0x1420d2510: mov rax, qword ptr [rbp - 0x98]
    rax = v6524;

    // 0x1420d2517: sub r9, rax
    r9 = t405;

    // 0x1420d2524: add rsi, r9
    rsi = t406;

    // 0x1420d2527: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t407;

    // 0x1420d252f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6544;

    // 0x1420d2533: add rdx, rcx
    rdx = v9848;

    // 0x1420d2536: sub rdx, rsi
    rdx = t408;

    // 0x1420d2539: imul rdx, r11
    rdx = t409;

    // 0x1420d253d: sub r9, rsi
    r9 = t410;

    // 0x1420d2540: sub r9, rdx
    r9 = t411;

    // 0x1420d254d: add r9, r10
    r9 = t412;

    // 0x1420d255a: xor r10, r15
    r10 = t413;

    // 0x1420d255d: add rax, rsi
    rax = t414;

    // 0x1420d2560: sub r10, rax
    r10 = t415;

    // 0x1420d2563: imul r9, r14
    r9 = t416;

    // 0x1420d2567: mov r8, r14
    r8 = v9537;

    // 0x1420d256a: sub r10, rdx
    r10 = t417;

    // 0x1420d256d: sub r10, r9
    r10 = t418;

    // 0x1420d257a: add r11, r10
    r11 = t419;

    // 0x1420d257d: add rdi, rcx
    rdi = v9848;

    // 0x1420d2580: mov r10, rcx
    r10 = v9848;

    // 0x1420d2583: sub rdi, rsi
    rdi = t420;

    // 0x1420d2586: sub rdi, rdx
    rdi = t421;

    // 0x1420d2589: add rsi, qword ptr [rbp - 0x20]
    rsi = t422;

    // 0x1420d258d: add rsi, rdx
    rsi = t423;

    // 0x1420d2590: sub rdi, r9
    rdi = t424;

    // 0x1420d2593: add rsi, r9
    rsi = t425;

    // 0x1420d2596: mov r14, r13
    r14 = v9726;

    // 0x1420d2599: imul r11, r13
    r11 = t426;

    // 0x1420d259d: sub rdi, r11
    rdi = t427;

    // 0x1420d25a0: add rsi, r11
    rsi = t428;

    // 0x1420d25a3: imul rdi, rbx
    rdi = t429;

    // 0x1420d25a7: add rsi, rdi
    rsi = t430;

    // 0x1420d25aa: mov r15, qword ptr [rbp - 0x50]
    r15 = v5905;

    // 0x1420d25ae: shr r15, 0x22
    r15 = t431;

    // 0x1420d25b2: mov rax, qword ptr [rbp - 0x38]
    rax = v9113;

    // 0x1420d25ba: adc r15d, 0
    r15 = t432;

    // 0x1420d25c6: shl r15, 0x22
    r15 = t433;

    // 0x1420d25ca: or r15, rax
    r15 = t434;

    // 0x1420d25cd: movzx edx, byte ptr [rbp - 1]
    rdx = t435;

    // 0x1420d25d1: mov eax, edx
    rax = t435;

    // 0x1420d25d3: mov cl, byte ptr [rbp - 3]
    rcx = t436;

    // 0x1420d25d6: or dl, cl
    rdx = t437;

    // 0x1420d25d8: mov sil, byte ptr [rbp - 2]
    rsi = t438;

    // 0x1420d25dc: or sil, cl
    rsi = t439;

    // 0x1420d25df: and sil, dl
    rsi = t440;

    // 0x1420d25e2: mov ecx, esi
    rcx = t441;

    // 0x1420d25e4: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6397;

    // 0x1420d25eb: sub rsi, r15
    rsi = t442;

    // 0x1420d25ee: movzx edx, cl
    rdx = t443;

    // 0x1420d25f1: or rdx, rbx
    rdx = t444;

    // 0x1420d25f4: imul rdx, rsi
    rdx = t445;

    // 0x1420d25f8: add rdx, r15
    rdx = t446;

    // 0x1420d2603: and eax, 1
    rax = t447;

    // 0x1420d2606: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5387;

    // 0x1420d260d: or rdi, rax
    rdi = t448;

    // 0x1420d261e: mov r9, qword ptr [rbp - 0x118]
    r9 = v6413;

    // 0x1420d2629: or rdi, r8
    rdi = t449;

    // 0x1420d262c: or rdi, r13
    rdi = t450;

    // 0x1420d2641: add rsi, rdx
    rsi = v10199;

    // 0x1420d2656: add rdi, rdx
    rdi = v10237;

    // 0x1420d265d: add rdi, rsi
    rdi = v10227;

    // 0x1420d2672: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6213;

    // 0x1420d2679: imul rax, rsi
    rax = t451;

    // 0x1420d2687: imul rdx, rsi
    rdx = t452;

    // 0x1420d268b: mov r13, qword ptr [rbp - 0x120]
    r13 = v6426;

    // 0x1420d2692: lea rdi, [r10 + r13]
    rdi = t453;

    // 0x1420d2696: imul rsi, rdi
    rsi = t454;

    // 0x1420d26a4: imul r9, r13
    r9 = t455;

    // 0x1420d26a8: add r9, r10
    r9 = t456;

    // 0x1420d26ab: sub r9, rsi
    r9 = t457;

    // 0x1420d26ae: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5869;

    // 0x1420d26b5: imul r9, rbx
    r9 = t458;

    // 0x1420d26b9: sub rdi, rsi
    rdi = t459;

    // 0x1420d26bc: sub rdi, r9
    rdi = t460;

    // 0x1420d26bf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5342;

    // 0x1420d26c3: xor cl, 0xd4
    rcx = t461;

    // 0x1420d26c6: add cl, 0x87
    rcx = t462;

    // 0x1420d26c9: shr r15, cl
    r15 = t463;

    // 0x1420d26cc: imul rdi, r8
    rdi = t464;

    // 0x1420d26d0: mov r11, r8
    r11 = v9925;

    // 0x1420d26d3: mov rcx, r15
    rcx = v10359;

    // 0x1420d26d6: add rcx, r10
    rcx = t465;

    // 0x1420d26d9: sub rcx, rsi
    rcx = t466;

    // 0x1420d26dc: sub rcx, r9
    rcx = t467;

    // 0x1420d26df: sub rcx, rdi
    rcx = t468;

    // 0x1420d26e2: imul rcx, r14
    rcx = t469;

    // 0x1420d26e6: mov r15, rcx
    r15 = v10406;

    // 0x1420d26f3: imul rcx, r13
    rcx = t470;

    // 0x1420d26f7: add rcx, r10
    rcx = t471;

    // 0x1420d26fa: mov r8, qword ptr [rbp - 0xc8]
    r8 = v8295;

    // 0x1420d2701: sub r8, rsi
    r8 = t472;

    // 0x1420d2704: sub rcx, rsi
    rcx = t473;

    // 0x1420d2707: add rsi, qword ptr [rbp - 0x20]
    rsi = t474;

    // 0x1420d270b: sub r8, r9
    r8 = t475;

    // 0x1420d270e: sub rcx, r9
    rcx = t476;

    // 0x1420d2711: add rsi, r9
    rsi = t477;

    // 0x1420d2714: sub r8, rdi
    r8 = t478;

    // 0x1420d2717: sub rcx, rdi
    rcx = t479;

    // 0x1420d271a: add rsi, rdi
    rsi = t480;

    // 0x1420d271d: sub r8, r15
    r8 = t481;

    // 0x1420d2720: sub rcx, r15
    rcx = t482;

    // 0x1420d2723: add rsi, r15
    rsi = t483;

    // 0x1420d2726: mov r10, qword ptr [rbp - 0x18]
    r10 = v8793;

    // 0x1420d272a: imul r8, r10
    r8 = t484;

    // 0x1420d272e: sub rcx, r8
    rcx = t485;

    // 0x1420d2731: add rsi, r8
    rsi = t486;

    // 0x1420d2734: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9445;

    // 0x1420d273f: add rsi, rcx
    rsi = v10538;

    // 0x1420d2754: add rcx, rdx
    rcx = t487;

    // 0x1420d2757: imul rcx, rbx
    rcx = t488;

    // 0x1420d275b: add rdx, qword ptr [rbp - 0xc0]
    rdx = t489;

    // 0x1420d2762: sub rdx, rcx
    rdx = t490;

    // 0x1420d276f: add rsi, rdx
    rsi = t491;

    // 0x1420d2772: add rax, qword ptr [rbp - 0xb0]
    rax = t492;

    // 0x1420d2779: add rax, rcx
    rax = t493;

    // 0x1420d2786: add rcx, rax
    rcx = t494;

    // 0x1420d2789: mov r8, qword ptr [rbp - 0x28]
    r8 = v8426;

    // 0x1420d278d: imul rsi, r8
    rsi = t495;

    // 0x1420d2791: add rcx, rsi
    rcx = t496;

    // 0x1420d27ae: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6226;

    // 0x1420d27b2: imul rbx, rdi
    rbx = t497;

    // 0x1420d27c0: imul rdi, rax
    rdi = t498;

    // 0x1420d27ce: lea rcx, [rdi + rax]
    rcx = t499;

    // 0x1420d27d2: imul rcx, r11
    rcx = t500;

    // 0x1420d27d6: sub rdi, rcx
    rdi = t501;

    // 0x1420d27e3: add rdx, rdi
    rdx = t502;

    // 0x1420d27e6: imul rdx, qword ptr [rbp - 0x30]
    rdx = t503;

    // 0x1420d27eb: sub rdi, rdx
    rdi = t504;

    // 0x1420d27f8: add rsi, rdi
    rsi = t505;

    // 0x1420d27fb: imul rsi, r8
    rsi = t506;

    // 0x1420d27ff: sub rdi, rsi
    rdi = t507;

    // 0x1420d2802: add rax, rdi
    rax = t508;

    // 0x1420d2805: imul rax, r10
    rax = t509;

    // 0x1420d2809: sub rdi, rax
    rdi = t510;

    // 0x1420d280c: mov r8, rdi
    r8 = v10758;

    // 0x1420d2819: add rdi, r8
    rdi = t511;

    // 0x1420d2820: add rbx, qword ptr [rbp - 0x88]
    rbx = t512;

    // 0x1420d2827: add rbx, rcx
    rbx = t513;

    // 0x1420d282a: add rbx, rdx
    rbx = t514;

    // 0x1420d282d: add rbx, rsi
    rbx = t515;

    // 0x1420d2830: add rbx, rax
    rbx = t516;

    // 0x1420d2833: add rbx, rdi
    rbx = v10814;

    // 0x1420d2840: add rax, rbx
    rax = t517;

    // 0x1420d2843: add rax, qword ptr [rbp - 0x10]
    rax = t518;

    // 0x1420d284e: pop rbp
    rbp = v5311;

    // 0x14043b0d3: mov rsp, r12
    rsp = v9304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9296;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9447;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9621;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v4909;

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
    r9 = v9791;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10037;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10157;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10257;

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
    rdx = v10552;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10880;

    // 0x14014ff7b: mov rax, rcx
    rax = v10874;

    // 0x14014ff88: mov r10, rsi
    r10 = v11008;

    // 0x14014ff8b: imul r10, r8
    r10 = t519;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11016;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t520;

    // 0x14014ff96: mov rcx, r10
    rcx = v11016;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t521;

    // 0x14014ff9d: shr rbx, cl
    rbx = t522;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10930;

    // 0x14014ffa3: xor rbx, r10
    rbx = t523;

    // 0x14014ffa6: imul rbx, r8
    rbx = t524;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t525;

    // 0x14014ffad: shl rax, 0x30
    rax = t526;

    // 0x14014ffb1: or rax, r9
    rax = t527;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t528;

    // 0x14014ffc9: neg rcx
    rcx = t529;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t530;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t531;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t532;

    // 0x14014fff8: imul rdx, rbx
    rdx = t533;

    // 0x140150003: sub r9, rdx
    r9 = t534;

    // 0x140150006: mov rdx, rax
    rdx = v11072;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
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
    *(uint8_t*)0x7fff001fee77 = t542;
    *(uint8_t*)0x7fff001fee76 = t543;
    *(uint8_t*)0x7fff001fee75 = t544;
    *(uint8_t*)0x7fff001fee74 = t545;
    *(uint8_t*)0x7fff001fee73 = t546;
    *(uint8_t*)0x7fff001fee72 = t547;
    *(uint8_t*)0x7fff001fee71 = t548;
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
    *(uint8_t*)0x7fff001fee97 = t549;
    *(uint8_t*)0x7fff001fee96 = t550;
    *(uint8_t*)0x7fff001fee95 = t551;
    *(uint8_t*)0x7fff001fee94 = t552;
    *(uint8_t*)0x7fff001fee93 = t553;
    *(uint8_t*)0x7fff001fee92 = t554;
    *(uint8_t*)0x7fff001fee91 = t555;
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
    *(uint8_t*)0x7fff001feecf = t556;
    *(uint8_t*)0x7fff001feece = t557;
    *(uint8_t*)0x7fff001feecd = t558;
    *(uint8_t*)0x7fff001feecc = t559;
    *(uint8_t*)0x7fff001feecb = t560;
    *(uint8_t*)0x7fff001feeca = t561;
    *(uint8_t*)0x7fff001feec9 = t562;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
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
    *(uint8_t*)0x7fff001fef2f = t570;
    *(uint8_t*)0x7fff001fef2e = t571;
    *(uint8_t*)0x7fff001fef2d = t572;
    *(uint8_t*)0x7fff001fef2c = t573;
    *(uint8_t*)0x7fff001fef2b = t574;
    *(uint8_t*)0x7fff001fef2a = t575;
    *(uint8_t*)0x7fff001fef29 = t576;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t577;
    *(uint8_t*)0x7fff001fef3e = t578;
    *(uint8_t*)0x7fff001fef3d = t579;
    *(uint8_t*)0x7fff001fef3c = t580;
    *(uint8_t*)0x7fff001fef3b = t581;
    *(uint8_t*)0x7fff001fef3a = t582;
    *(uint8_t*)0x7fff001fef39 = t583;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t584;
    *(uint8_t*)0x7fff001fef46 = t585;
    *(uint8_t*)0x7fff001fef45 = t586;
    *(uint8_t*)0x7fff001fef44 = t587;
    *(uint8_t*)0x7fff001fef43 = t588;
    *(uint8_t*)0x7fff001fef42 = t589;
    *(uint8_t*)0x7fff001fef41 = t590;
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
    *(uint8_t*)0x7fff001fef67 = t591;
    *(uint8_t*)0x7fff001fef66 = t592;
    *(uint8_t*)0x7fff001fef65 = t593;
    *(uint8_t*)0x7fff001fef64 = t594;
    *(uint8_t*)0x7fff001fef63 = t595;
    *(uint8_t*)0x7fff001fef62 = t596;
    *(uint8_t*)0x7fff001fef61 = t597;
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
    *(uint8_t*)0x7fff001fef97 = t598;
    *(uint8_t*)0x7fff001fef96 = t599;
    *(uint8_t*)0x7fff001fef95 = t600;
    *(uint8_t*)0x7fff001fef94 = t601;
    *(uint8_t*)0x7fff001fef93 = t602;
    *(uint8_t*)0x7fff001fef92 = t603;
    *(uint8_t*)0x7fff001fef91 = t604;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t605;
    *(uint8_t*)0x7fff001fef9e = t606;
    *(uint8_t*)0x7fff001fef9d = t607;
    *(uint8_t*)0x7fff001fef9c = t608;
    *(uint8_t*)0x7fff001fef9b = t609;
    *(uint8_t*)0x7fff001fef9a = t610;
    *(uint8_t*)0x7fff001fef99 = t611;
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
    *(uint8_t*)0x7fff001fefb7 = t612;
    *(uint8_t*)0x7fff001fefb6 = t613;
    *(uint8_t*)0x7fff001fefb5 = t614;
    *(uint8_t*)0x7fff001fefb4 = t615;
    *(uint8_t*)0x7fff001fefb3 = t616;
    *(uint8_t*)0x7fff001fefb2 = t617;
    *(uint8_t*)0x7fff001fefb1 = t618;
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

    // 0x14049c622: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425dc8b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425dc8c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d7416c: push rbp
    *(uint8_t*)0x7fff001fee37 = t591;
    *(uint8_t*)0x7fff001fee36 = t592;
    *(uint8_t*)0x7fff001fee35 = t593;
    *(uint8_t*)0x7fff001fee34 = t594;
    *(uint8_t*)0x7fff001fee33 = t595;
    *(uint8_t*)0x7fff001fee32 = t596;
    *(uint8_t*)0x7fff001fee31 = t597;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d74199: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6f2c86da6b22fd19;

    // 0x140d741ac: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6f2c86da6b22fd1a;

    // 0x140d741af: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x140d741b7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2840;

    // 0x140d741d2: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140d7425d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74292: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x140d742a3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d742b3: mov dword ptr [rbp - 0x1c], ecx
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x140d742f2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d742fc: mov dword ptr [rbp - 0x20], r8d
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140d7434a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t619;
    *(uint8_t*)0x7fff001feda6 = t620;
    *(uint8_t*)0x7fff001feda5 = t621;
    *(uint8_t*)0x7fff001feda4 = t622;
    *(uint8_t*)0x7fff001feda3 = t623;
    *(uint8_t*)0x7fff001feda2 = t624;
    *(uint8_t*)0x7fff001feda1 = t625;
    *(uint64_t*)0x7fff001feda0 = v3294;

    // 0x140d74355: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3312;

    // 0x140d7435e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t626;
    *(uint8_t*)0x7fff001fedc6 = t627;
    *(uint8_t*)0x7fff001fedc5 = t628;
    *(uint8_t*)0x7fff001fedc4 = t629;
    *(uint8_t*)0x7fff001fedc3 = t630;
    *(uint8_t*)0x7fff001fedc2 = t631;
    *(uint8_t*)0x7fff001fedc1 = t632;
    *(uint64_t*)0x7fff001fedc0 = v3325;

    // 0x140d74367: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t633;
    *(uint8_t*)0x7fff001fedae = t634;
    *(uint8_t*)0x7fff001fedad = t635;
    *(uint8_t*)0x7fff001fedac = t636;
    *(uint8_t*)0x7fff001fedab = t637;
    *(uint8_t*)0x7fff001fedaa = t638;
    *(uint8_t*)0x7fff001feda9 = t639;
    *(uint64_t*)0x7fff001feda8 = v3338;

    // 0x140d74373: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3351;

    // 0x140d7437f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t640;
    *(uint8_t*)0x7fff001fee26 = t641;
    *(uint8_t*)0x7fff001fee25 = t642;
    *(uint8_t*)0x7fff001fee24 = t643;
    *(uint8_t*)0x7fff001fee23 = t644;
    *(uint8_t*)0x7fff001fee22 = t645;
    *(uint8_t*)0x7fff001fee21 = t646;
    *(uint64_t*)0x7fff001fee20 = v3364;

    // 0x140d7438b: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3377;

    // 0x140d743a2: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3392;

    // 0x140d743b1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t647;
    *(uint8_t*)0x7fff001fed7e = t648;
    *(uint8_t*)0x7fff001fed7d = t649;
    *(uint8_t*)0x7fff001fed7c = t650;
    *(uint8_t*)0x7fff001fed7b = t651;
    *(uint8_t*)0x7fff001fed7a = t652;
    *(uint8_t*)0x7fff001fed79 = t653;
    *(uint64_t*)0x7fff001fed78 = v3405;

    // 0x140d743c4: mov qword ptr [r8 + r11], rsi
    *(uint8_t*)0x7fff001fed6f = t654;
    *(uint8_t*)0x7fff001fed6e = t655;
    *(uint8_t*)0x7fff001fed6d = t656;
    *(uint8_t*)0x7fff001fed6c = t657;
    *(uint8_t*)0x7fff001fed6b = t658;
    *(uint8_t*)0x7fff001fed6a = t659;
    *(uint8_t*)0x7fff001fed69 = t660;
    *(uint64_t*)0x7fff001fed68 = v3390;

    // 0x140d743d8: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3437;

    // 0x140d743ec: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t661;
    *(uint8_t*)0x7fff001fedb6 = t662;
    *(uint8_t*)0x7fff001fedb5 = t663;
    *(uint8_t*)0x7fff001fedb4 = t664;
    *(uint8_t*)0x7fff001fedb3 = t665;
    *(uint8_t*)0x7fff001fedb2 = t666;
    *(uint8_t*)0x7fff001fedb1 = t667;
    *(uint64_t*)0x7fff001fedb0 = v3465;

    // 0x140d7454e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3869;

    // 0x140d74552: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140d74578: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3931;

    // 0x140d74589: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3744;

    // 0x140d745ac: mov dword ptr [r11 + rcx], edi
    *(uint32_t*)0x7fff001fed68 = 0x30;

    // 0x140d74614: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4a3df03986aeaa8a;

    // 0x140d7464d: mov qword ptr [r8 + rcx], r14
    *(uint64_t*)0x7fff001fed68 = v3721;

    // 0x140d74654: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4201;

    // 0x140d74739: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4450;

    // 0x140d7474c: and r8d, eax
    *(bytes<0>*)<sym> = t668;

    // 0x140d7474f: and r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t669;

    // 0x140d7478e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v4596;

    // 0x140d7484f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v4751;

    // 0x140d7485a: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t684;
    *(uint8_t*)0x7fff001fee4e = t685;
    *(uint8_t*)0x7fff001fee4d = t686;
    *(uint8_t*)0x7fff001fee4c = t687;
    *(uint8_t*)0x7fff001fee4b = t688;
    *(uint8_t*)0x7fff001fee4a = t689;
    *(uint8_t*)0x7fff001fee49 = t690;
    *(uint64_t*)0x7fff001fee48 = v4824;

    // 0x140d74877: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t691;
    *(uint8_t*)0x7fff001fee76 = t692;
    *(uint8_t*)0x7fff001fee75 = t693;
    *(uint8_t*)0x7fff001fee74 = t694;
    *(uint8_t*)0x7fff001fee73 = t695;
    *(uint8_t*)0x7fff001fee72 = t696;
    *(uint8_t*)0x7fff001fee71 = t697;
    *(uint64_t*)0x7fff001fee70 = v4859;

    // 0x140d74898: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t698;
    *(uint8_t*)0x7fff001fee8e = t699;
    *(uint8_t*)0x7fff001fee8d = t700;
    *(uint8_t*)0x7fff001fee8c = t701;
    *(uint8_t*)0x7fff001fee8b = t702;
    *(uint8_t*)0x7fff001fee8a = t703;
    *(uint8_t*)0x7fff001fee89 = t704;
    *(uint64_t*)0x7fff001fee88 = v4890;

    // 0x140d748a1: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t705;
    *(uint8_t*)0x7fff001fee96 = t706;
    *(uint8_t*)0x7fff001fee95 = t707;
    *(uint8_t*)0x7fff001fee94 = t708;
    *(uint8_t*)0x7fff001fee93 = t709;
    *(uint8_t*)0x7fff001fee92 = t710;
    *(uint8_t*)0x7fff001fee91 = t711;
    *(uint64_t*)0x7fff001fee90 = v4909;

    // 0x140d748bf: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t712;
    *(uint8_t*)0x7fff001fef2e = t713;
    *(uint8_t*)0x7fff001fef2d = t714;
    *(uint8_t*)0x7fff001fef2c = t715;
    *(uint8_t*)0x7fff001fef2b = t716;
    *(uint8_t*)0x7fff001fef2a = t717;
    *(uint8_t*)0x7fff001fef29 = t718;
    *(uint64_t*)0x7fff001fef28 = v4938;

    // 0x140d748f0: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v4989;

    // 0x140d74942: mov qword ptr [r12 + 0x128], rbx
    *(uint64_t*)0x7fff001fef68 = v5058;

    // 0x140d74977: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t719;
    *(uint8_t*)0x7fff001fefb6 = t720;
    *(uint8_t*)0x7fff001fefb5 = t721;
    *(uint8_t*)0x7fff001fefb4 = t722;
    *(uint8_t*)0x7fff001fefb3 = t723;
    *(uint8_t*)0x7fff001fefb2 = t724;
    *(uint8_t*)0x7fff001fefb1 = t725;
    *(uint64_t*)0x7fff001fefb0 = v5119;

    // 0x140d749bc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t726;
    *(uint8_t*)0x7fff001fefde = t727;
    *(uint8_t*)0x7fff001fefdd = t728;
    *(uint8_t*)0x7fff001fefdc = t729;
    *(uint8_t*)0x7fff001fefdb = t730;
    *(uint8_t*)0x7fff001fefda = t731;
    *(uint8_t*)0x7fff001fefd9 = t732;
    *(uint64_t*)0x7fff001fefd8 = v5194;

    // 0x1420d1654: push rbp
    *(uint8_t*)0x7fff001fee37 = t733;
    *(uint8_t*)0x7fff001fee36 = t734;
    *(uint8_t*)0x7fff001fee35 = t735;
    *(uint8_t*)0x7fff001fee34 = t736;
    *(uint8_t*)0x7fff001fee33 = t737;
    *(uint8_t*)0x7fff001fee32 = t738;
    *(uint8_t*)0x7fff001fee31 = t739;
    *(uint64_t*)0x7fff001fee30 = v5311;

    // 0x1420d1685: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5340;

    // 0x1420d16a5: cmp r10, rax
    *(bytes<0>*)<sym> = t740;

    // 0x1420d16ab: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5387;

    // 0x1420d16be: cmp r10, rcx
    *(bytes<0>*)<sym> = t741;

    // 0x1420d16df: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5338;

    // 0x1420d16e6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5442;

    // 0x1420d1725: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t742;
    *(uint8_t*)0x7fff001fedee = t743;
    *(uint8_t*)0x7fff001feded = t744;
    *(uint8_t*)0x7fff001fedec = t745;
    *(uint8_t*)0x7fff001fedeb = t746;
    *(uint8_t*)0x7fff001fedea = t747;
    *(uint8_t*)0x7fff001fede9 = t748;
    *(uint64_t*)0x7fff001fede8 = v5342;

    // 0x1420d1776: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v4807;

    // 0x1420d182b: mov esi, r14d
    *(bytes<0>*)<sym> = t749;

    // 0x1420d182e: and esi, r15d
    *(bytes<0>*)<sym> = t750;

    // 0x1420d1837: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t751;
    *(uint8_t*)0x7fff001feda6 = t752;
    *(uint8_t*)0x7fff001feda5 = t753;
    *(uint8_t*)0x7fff001feda4 = t754;
    *(uint8_t*)0x7fff001feda3 = t755;
    *(uint8_t*)0x7fff001feda2 = t756;
    *(uint8_t*)0x7fff001feda1 = t757;
    *(uint64_t*)0x7fff001feda0 = v5869;

    // 0x1420d18b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t758;
    *(uint8_t*)0x7fff001fede6 = t759;
    *(uint8_t*)0x7fff001fede5 = t760;
    *(uint8_t*)0x7fff001fede4 = t761;
    *(uint8_t*)0x7fff001fede3 = t762;
    *(uint8_t*)0x7fff001fede2 = t763;
    *(uint8_t*)0x7fff001fede1 = t764;
    *(uint64_t*)0x7fff001fede0 = v5905;

    // 0x1420d18ea: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t765;
    *(uint8_t*)0x7fff001fee26 = t766;
    *(uint8_t*)0x7fff001fee25 = t767;
    *(uint8_t*)0x7fff001fee24 = t768;
    *(uint8_t*)0x7fff001fee23 = t769;
    *(uint8_t*)0x7fff001fee22 = t770;
    *(uint8_t*)0x7fff001fee21 = t771;
    *(uint64_t*)0x7fff001fee20 = v6007;

    // 0x1420d1943: movzx edi, dil
    *(bytes<0>*)<sym> = t772;
    *(bytes<0>*)<sym> = t773;

    // 0x1420d1947: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t774;
    *(uint8_t*)0x7fff001fed8e = t775;
    *(uint8_t*)0x7fff001fed8d = t776;
    *(uint8_t*)0x7fff001fed8c = t777;
    *(uint8_t*)0x7fff001fed8b = t778;
    *(uint8_t*)0x7fff001fed8a = t779;
    *(uint8_t*)0x7fff001fed89 = t780;
    *(uint64_t*)0x7fff001fed88 = v6213;

    // 0x1420d1951: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t781;
    *(uint8_t*)0x7fff001fedd6 = t782;
    *(uint8_t*)0x7fff001fedd5 = t783;
    *(uint8_t*)0x7fff001fedd4 = t784;
    *(uint8_t*)0x7fff001fedd3 = t785;
    *(uint8_t*)0x7fff001fedd2 = t786;
    *(uint8_t*)0x7fff001fedd1 = t787;
    *(uint64_t*)0x7fff001fedd0 = v6226;

    // 0x1420d1960: and ecx, r12d
    *(bytes<0>*)<sym> = t788;

    // 0x1420d1966: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t789;
    *(uint8_t*)0x7fff001fedb6 = t790;
    *(uint8_t*)0x7fff001fedb5 = t791;
    *(uint8_t*)0x7fff001fedb4 = t792;
    *(uint8_t*)0x7fff001fedb3 = t793;
    *(uint8_t*)0x7fff001fedb2 = t794;
    *(uint8_t*)0x7fff001fedb1 = t795;
    *(uint64_t*)0x7fff001fedb0 = v6256;

    // 0x1420d199b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t796;
    *(uint8_t*)0x7fff001fed3e = t797;
    *(uint8_t*)0x7fff001fed3d = t798;
    *(uint8_t*)0x7fff001fed3c = t799;
    *(uint8_t*)0x7fff001fed3b = t800;
    *(uint8_t*)0x7fff001fed3a = t801;
    *(uint8_t*)0x7fff001fed39 = t802;
    *(uint64_t*)0x7fff001fed38 = v6301;

    // 0x1420d19a5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t803;
    *(uint8_t*)0x7fff001fed86 = t804;
    *(uint8_t*)0x7fff001fed85 = t805;
    *(uint8_t*)0x7fff001fed84 = t806;
    *(uint8_t*)0x7fff001fed83 = t807;
    *(uint8_t*)0x7fff001fed82 = t808;
    *(uint8_t*)0x7fff001fed81 = t809;
    *(uint64_t*)0x7fff001fed80 = v6319;

    // 0x1420d19b0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t810;
    *(uint8_t*)0x7fff001fedc6 = t811;
    *(uint8_t*)0x7fff001fedc5 = t812;
    *(uint8_t*)0x7fff001fedc4 = t813;
    *(uint8_t*)0x7fff001fedc3 = t814;
    *(uint8_t*)0x7fff001fedc2 = t815;
    *(uint8_t*)0x7fff001fedc1 = t816;
    *(uint64_t*)0x7fff001fedc0 = v6332;

    // 0x1420d19b8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t817;
    *(uint8_t*)0x7fff001fed36 = t818;
    *(uint8_t*)0x7fff001fed35 = t819;
    *(uint8_t*)0x7fff001fed34 = t820;
    *(uint8_t*)0x7fff001fed33 = t821;
    *(uint8_t*)0x7fff001fed32 = t822;
    *(uint8_t*)0x7fff001fed31 = t823;
    *(uint64_t*)0x7fff001fed30 = v6345;

    // 0x1420d19c3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t824;
    *(uint8_t*)0x7fff001fee1e = t825;
    *(uint8_t*)0x7fff001fee1d = t826;
    *(uint8_t*)0x7fff001fee1c = t827;
    *(uint8_t*)0x7fff001fee1b = t828;
    *(uint8_t*)0x7fff001fee1a = t829;
    *(uint8_t*)0x7fff001fee19 = t830;
    *(uint64_t*)0x7fff001fee18 = v6358;

    // 0x1420d19ce: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v6371;

    // 0x1420d19dc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t831;
    *(uint8_t*)0x7fff001fed2e = t832;
    *(uint8_t*)0x7fff001fed2d = t833;
    *(uint8_t*)0x7fff001fed2c = t834;
    *(uint8_t*)0x7fff001fed2b = t835;
    *(uint8_t*)0x7fff001fed2a = t836;
    *(uint8_t*)0x7fff001fed29 = t837;
    *(uint64_t*)0x7fff001fed28 = v6384;

    // 0x1420d19ea: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t838;
    *(uint8_t*)0x7fff001fed26 = t839;
    *(uint8_t*)0x7fff001fed25 = t840;
    *(uint8_t*)0x7fff001fed24 = t841;
    *(uint8_t*)0x7fff001fed23 = t842;
    *(uint8_t*)0x7fff001fed22 = t843;
    *(uint8_t*)0x7fff001fed21 = t844;
    *(uint64_t*)0x7fff001fed20 = v6397;

    // 0x1420d19f1: movzx r14d, byte ptr [r15 + 0x120]
    *(bytes<0>*)<sym> = t845;

    // 0x1420d1a00: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6413;

    // 0x1420d1a0e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t846;
    *(uint8_t*)0x7fff001fed16 = t847;
    *(uint8_t*)0x7fff001fed15 = t848;
    *(uint8_t*)0x7fff001fed14 = t849;
    *(uint8_t*)0x7fff001fed13 = t850;
    *(uint8_t*)0x7fff001fed12 = t851;
    *(uint8_t*)0x7fff001fed11 = t852;
    *(uint64_t*)0x7fff001fed10 = v6426;

    // 0x1420d1a73: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t853;
    *(uint8_t*)0x7fff001fed9e = t854;
    *(uint8_t*)0x7fff001fed9d = t855;
    *(uint8_t*)0x7fff001fed9c = t856;
    *(uint8_t*)0x7fff001fed9b = t857;
    *(uint8_t*)0x7fff001fed9a = t858;
    *(uint8_t*)0x7fff001fed99 = t859;
    *(uint64_t*)0x7fff001fed98 = v6524;

    // 0x1420d1a87: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t860;
    *(uint8_t*)0x7fff001fedde = t861;
    *(uint8_t*)0x7fff001feddd = t862;
    *(uint8_t*)0x7fff001feddc = t863;
    *(uint8_t*)0x7fff001feddb = t864;
    *(uint8_t*)0x7fff001fedda = t865;
    *(uint8_t*)0x7fff001fedd9 = t866;
    *(uint64_t*)0x7fff001fedd8 = v6544;

    // 0x1420d1a8e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t867;
    *(uint8_t*)0x7fff001fee16 = t868;
    *(uint8_t*)0x7fff001fee15 = t869;
    *(uint8_t*)0x7fff001fee14 = t870;
    *(uint8_t*)0x7fff001fee13 = t871;
    *(uint8_t*)0x7fff001fee12 = t872;
    *(uint8_t*)0x7fff001fee11 = t873;
    *(uint64_t*)0x7fff001fee10 = v6563;

    // 0x1420d1a99: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t874;
    *(uint8_t*)0x7fff001fed66 = t875;
    *(uint8_t*)0x7fff001fed65 = t876;
    *(uint8_t*)0x7fff001fed64 = t877;
    *(uint8_t*)0x7fff001fed63 = t878;
    *(uint8_t*)0x7fff001fed62 = t879;
    *(uint8_t*)0x7fff001fed61 = t880;
    *(uint64_t*)0x7fff001fed60 = v6584;

    // 0x1420d1aa8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t881;
    *(uint8_t*)0x7fff001fed5e = t882;
    *(uint8_t*)0x7fff001fed5d = t883;
    *(uint8_t*)0x7fff001fed5c = t884;
    *(uint8_t*)0x7fff001fed5b = t885;
    *(uint8_t*)0x7fff001fed5a = t886;
    *(uint8_t*)0x7fff001fed59 = t887;
    *(uint64_t*)0x7fff001fed58 = v6604;

    // 0x1420d1ace: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t888;
    *(uint8_t*)0x7fff001fed4e = t889;
    *(uint8_t*)0x7fff001fed4d = t890;
    *(uint8_t*)0x7fff001fed4c = t891;
    *(uint8_t*)0x7fff001fed4b = t892;
    *(uint8_t*)0x7fff001fed4a = t893;
    *(uint8_t*)0x7fff001fed49 = t894;
    *(uint64_t*)0x7fff001fed48 = v6634;

    // 0x1420d1ad8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t895;
    *(uint8_t*)0x7fff001fed56 = t896;
    *(uint8_t*)0x7fff001fed55 = t897;
    *(uint8_t*)0x7fff001fed54 = t898;
    *(uint8_t*)0x7fff001fed53 = t899;
    *(uint8_t*)0x7fff001fed52 = t900;
    *(uint8_t*)0x7fff001fed51 = t901;
    *(uint64_t*)0x7fff001fed50 = v6649;

    // 0x1420d1ae2: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t902;
    *(uint8_t*)0x7fff001fed46 = t903;
    *(uint8_t*)0x7fff001fed45 = t904;
    *(uint8_t*)0x7fff001fed44 = t905;
    *(uint8_t*)0x7fff001fed43 = t906;
    *(uint8_t*)0x7fff001fed42 = t907;
    *(uint8_t*)0x7fff001fed41 = t908;
    *(uint64_t*)0x7fff001fed40 = v6668;

    // 0x1420d1b03: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d1b2e: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d1b4e: mov word ptr [rax + r8], di
    *(uint16_t*)0x7fff001fecf0 = 0x0;

    // 0x1420d1b87: cmp r12, rax
    *(bytes<0>*)<sym> = t909;

    // 0x1420d1b9b: cmp r12, rax
    *(bytes<0>*)<sym> = t910;

    // 0x1420d1bac: cmp r12, rax
    *(bytes<0>*)<sym> = t911;

    // 0x1420d1bb2: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t912;
    *(uint8_t*)0x7fff001fee2d = t912;

    // 0x1420d1bb8: movzx ecx, al
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x1420d1c45: movups xmmword ptr [r10 + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1420d1c4a: mov eax, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x1420d1c4c: xor eax, 0x679cfa0b
    *(bytes<0>*)<sym> = t916;

    // 0x1420d1c51: add eax, 0x324d33d2
    *(bytes<0>*)<sym> = t917;

    // 0x1420d1c56: mov dword ptr [r9 + rdi], eax
    *(uint8_t*)0x7fff001fecf3 = t918;
    *(uint8_t*)0x7fff001fecf2 = t919;
    *(uint8_t*)0x7fff001fecf1 = t920;
    *(uint32_t*)0x7fff001fecf0 = v7161;

    // 0x1420d1c92: mov qword ptr [rdi + rax], r12
    *(uint8_t*)0x7fff001fecf7 = t921;
    *(uint8_t*)0x7fff001fecf6 = t922;
    *(uint8_t*)0x7fff001fecf5 = t923;
    *(uint8_t*)0x7fff001fecf4 = t924;
    *(uint8_t*)0x7fff001fecf3 = t925;
    *(uint8_t*)0x7fff001fecf2 = t926;
    *(uint8_t*)0x7fff001fecf1 = t927;
    *(uint64_t*)0x7fff001fecf0 = v7228;

    // 0x1420d1ce4: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001fecf7 = t928;
    *(uint8_t*)0x7fff001fecf6 = t929;
    *(uint8_t*)0x7fff001fecf5 = t930;
    *(uint8_t*)0x7fff001fecf4 = t931;
    *(uint8_t*)0x7fff001fecf3 = t932;
    *(uint8_t*)0x7fff001fecf2 = t933;
    *(uint8_t*)0x7fff001fecf1 = t934;
    *(uint64_t*)0x7fff001fecf0 = v7301;

    // 0x1420d1def: mov edx, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x1420d1df4: mov r8d, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x1420d1eee: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v6919;

    // 0x1420d1f01: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7924;

    // 0x1420d1f14: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001ff00f = t935;
    *(uint8_t*)0x7fff001ff00e = t936;
    *(uint8_t*)0x7fff001ff00d = t937;
    *(uint8_t*)0x7fff001ff00c = t938;
    *(uint8_t*)0x7fff001ff00b = t939;
    *(uint8_t*)0x7fff001ff00a = t940;
    *(uint8_t*)0x7fff001ff009 = t941;
    *(uint64_t*)0x7fff001ff008 = v7912;

    // 0x1420d2040: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t942;
    *(uint8_t*)0x7fff001fed6e = t943;
    *(uint8_t*)0x7fff001fed6d = t944;
    *(uint8_t*)0x7fff001fed6c = t945;
    *(uint8_t*)0x7fff001fed6b = t946;
    *(uint8_t*)0x7fff001fed6a = t947;
    *(uint8_t*)0x7fff001fed69 = t948;
    *(uint64_t*)0x7fff001fed68 = v8295;

    // 0x1420d2061: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t949;
    *(uint8_t*)0x7fff001fee26 = t950;
    *(uint8_t*)0x7fff001fee25 = t951;
    *(uint8_t*)0x7fff001fee24 = t952;
    *(uint8_t*)0x7fff001fee23 = t953;
    *(uint8_t*)0x7fff001fee22 = t954;
    *(uint8_t*)0x7fff001fee21 = t955;
    *(uint64_t*)0x7fff001fee20 = v8328;

    // 0x1420d207b: mov edx, r13d
    *(bytes<0>*)<sym> = t956;

    // 0x1420d2093: movzx edx, dl
    *(bytes<0>*)<sym> = t957;
    *(bytes<0>*)<sym> = t958;

    // 0x1420d2096: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t959;
    *(uint8_t*)0x7fff001fee06 = t960;
    *(uint8_t*)0x7fff001fee05 = t961;
    *(uint8_t*)0x7fff001fee04 = t962;
    *(uint8_t*)0x7fff001fee03 = t963;
    *(uint8_t*)0x7fff001fee02 = t964;
    *(uint8_t*)0x7fff001fee01 = t965;
    *(uint64_t*)0x7fff001fee00 = v8393;

    // 0x1420d20a9: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t966;
    *(uint8_t*)0x7fff001fee2e = t966;

    // 0x1420d20ad: and ecx, r13d
    *(bytes<0>*)<sym> = t967;

    // 0x1420d20b3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t968;
    *(uint8_t*)0x7fff001fee0e = t969;
    *(uint8_t*)0x7fff001fee0d = t970;
    *(uint8_t*)0x7fff001fee0c = t971;
    *(uint8_t*)0x7fff001fee0b = t972;
    *(uint8_t*)0x7fff001fee0a = t973;
    *(uint8_t*)0x7fff001fee09 = t974;
    *(uint64_t*)0x7fff001fee08 = v8426;

    // 0x1420d20e6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t975;
    *(uint8_t*)0x7fff001fed76 = t976;
    *(uint8_t*)0x7fff001fed75 = t977;
    *(uint8_t*)0x7fff001fed74 = t978;
    *(uint8_t*)0x7fff001fed73 = t979;
    *(uint8_t*)0x7fff001fed72 = t980;
    *(uint8_t*)0x7fff001fed71 = t981;
    *(uint64_t*)0x7fff001fed70 = v8497;

    // 0x1420d2109: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t982;
    *(uint8_t*)0x7fff001fedfe = t983;
    *(uint8_t*)0x7fff001fedfd = t984;
    *(uint8_t*)0x7fff001fedfc = t985;
    *(uint8_t*)0x7fff001fedfb = t986;
    *(uint8_t*)0x7fff001fedfa = t987;
    *(uint8_t*)0x7fff001fedf9 = t988;
    *(uint64_t*)0x7fff001fedf8 = v8539;

    // 0x1420d21d1: mov ecx, esi
    *(bytes<0>*)<sym> = t989;

    // 0x1420d21d6: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t990;
    *(uint8_t*)0x7fff001fee2f = t990;

    // 0x1420d21d9: mov ecx, esi
    *(bytes<0>*)<sym> = t989;

    // 0x1420d21e2: movzx ecx, cl
    *(bytes<0>*)<sym> = t991;
    *(bytes<0>*)<sym> = t992;

    // 0x1420d21e5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t993;
    *(uint8_t*)0x7fff001fee1e = t994;
    *(uint8_t*)0x7fff001fee1d = t995;
    *(uint8_t*)0x7fff001fee1c = t996;
    *(uint8_t*)0x7fff001fee1b = t997;
    *(uint8_t*)0x7fff001fee1a = t998;
    *(uint8_t*)0x7fff001fee19 = t999;
    *(uint64_t*)0x7fff001fee18 = v8793;

    // 0x1420d2235: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9fdcf5e7bff959a9;

    // 0x1420d22b6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1000;
    *(uint8_t*)0x7fff001fee26 = t1001;
    *(uint8_t*)0x7fff001fee25 = t1002;
    *(uint8_t*)0x7fff001fee24 = t1003;
    *(uint8_t*)0x7fff001fee23 = t1004;
    *(uint8_t*)0x7fff001fee22 = t1005;
    *(uint8_t*)0x7fff001fee21 = t1006;
    *(uint64_t*)0x7fff001fee20 = v9062;

    // 0x1420d22ce: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1007;
    *(uint8_t*)0x7fff001fedf6 = t1008;
    *(uint8_t*)0x7fff001fedf5 = t1009;
    *(uint8_t*)0x7fff001fedf4 = t1010;
    *(uint8_t*)0x7fff001fedf3 = t1011;
    *(uint8_t*)0x7fff001fedf2 = t1012;
    *(uint8_t*)0x7fff001fedf1 = t1013;
    *(uint64_t*)0x7fff001fedf0 = v9089;

    // 0x1420d22d6: movzx edx, al
    *(bytes<0>*)<sym> = t1014;
    *(bytes<0>*)<sym> = t1015;

    // 0x1420d22dc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1016;
    *(uint8_t*)0x7fff001fedfe = t1017;
    *(uint8_t*)0x7fff001fedfd = t1018;
    *(uint8_t*)0x7fff001fedfc = t1019;
    *(uint8_t*)0x7fff001fedfb = t1020;
    *(uint8_t*)0x7fff001fedfa = t1021;
    *(uint8_t*)0x7fff001fedf9 = t1022;
    *(uint64_t*)0x7fff001fedf8 = v9113;

    // 0x1420d22fd: mov ecx, r13d
    *(bytes<0>*)<sym> = t1023;

    // 0x1420d2338: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t1024;
    *(uint8_t*)0x7fff001fee16 = t1025;
    *(uint8_t*)0x7fff001fee15 = t1026;
    *(uint8_t*)0x7fff001fee14 = t1027;
    *(uint8_t*)0x7fff001fee13 = t1028;
    *(uint8_t*)0x7fff001fee12 = t1029;
    *(uint8_t*)0x7fff001fee11 = t1030;
    *(uint64_t*)0x7fff001fee10 = v9235;

    // 0x1420d235b: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t1031;
    *(uint8_t*)0x7fff001fee46 = t1032;
    *(uint8_t*)0x7fff001fee45 = t1033;
    *(uint8_t*)0x7fff001fee44 = t1034;
    *(uint8_t*)0x7fff001fee43 = t1035;
    *(uint8_t*)0x7fff001fee42 = t1036;
    *(uint8_t*)0x7fff001fee41 = t1037;
    *(uint64_t*)0x7fff001fee40 = v9070;

    // 0x1420d235f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1038;
    *(uint8_t*)0x7fff001fee4e = t1039;
    *(uint8_t*)0x7fff001fee4d = t1040;
    *(uint8_t*)0x7fff001fee4c = t1041;
    *(uint8_t*)0x7fff001fee4b = t1042;
    *(uint8_t*)0x7fff001fee4a = t1043;
    *(uint8_t*)0x7fff001fee49 = t1044;
    *(uint64_t*)0x7fff001fee48 = v9296;

    // 0x1420d23e1: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1045;
    *(uint8_t*)0x7fff001fee76 = t1046;
    *(uint8_t*)0x7fff001fee75 = t1047;
    *(uint8_t*)0x7fff001fee74 = t1048;
    *(uint8_t*)0x7fff001fee73 = t1049;
    *(uint8_t*)0x7fff001fee72 = t1050;
    *(uint8_t*)0x7fff001fee71 = t1051;
    *(uint64_t*)0x7fff001fee70 = v9447;

    // 0x1420d23e8: cmp dword ptr [rbp - 0xa0], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d245b: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9445;

    // 0x1420d246c: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t1052;
    *(uint8_t*)0x7fff001fee8e = t1053;
    *(uint8_t*)0x7fff001fee8d = t1054;
    *(uint8_t*)0x7fff001fee8c = t1055;
    *(uint8_t*)0x7fff001fee8b = t1056;
    *(uint8_t*)0x7fff001fee8a = t1057;
    *(uint8_t*)0x7fff001fee89 = t1058;
    *(uint64_t*)0x7fff001fee88 = v9621;

    // 0x1420d24e5: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1059;
    *(uint8_t*)0x7fff001fef2e = t1060;
    *(uint8_t*)0x7fff001fef2d = t1061;
    *(uint8_t*)0x7fff001fef2c = t1062;
    *(uint8_t*)0x7fff001fef2b = t1063;
    *(uint8_t*)0x7fff001fef2a = t1064;
    *(uint8_t*)0x7fff001fef29 = t1065;
    *(uint64_t*)0x7fff001fef28 = v9791;

    // 0x1420d25b6: cmp rax, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1066;

    // 0x1420d25ba: adc r15d, 0
    *(bytes<0>*)<sym> = t1067;

    // 0x1420d25be: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1068;
    *(uint8_t*)0x7fff001fef36 = t1069;
    *(uint8_t*)0x7fff001fef35 = t1070;
    *(uint8_t*)0x7fff001fef34 = t1071;
    *(uint8_t*)0x7fff001fef33 = t1072;
    *(uint8_t*)0x7fff001fef32 = t1073;
    *(uint8_t*)0x7fff001fef31 = t1074;
    *(uint64_t*)0x7fff001fef30 = v10037;

    // 0x1420d25cd: movzx edx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t990;
    *(bytes<0>*)<sym> = t1075;

    // 0x1420d25e2: mov ecx, esi
    *(bytes<0>*)<sym> = t1076;

    // 0x1420d25ee: movzx edx, cl
    *(bytes<0>*)<sym> = t1077;
    *(bytes<0>*)<sym> = t1078;

    // 0x1420d25fb: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1079;
    *(uint8_t*)0x7fff001fef46 = t1080;
    *(uint8_t*)0x7fff001fef45 = t1081;
    *(uint8_t*)0x7fff001fef44 = t1082;
    *(uint8_t*)0x7fff001fef43 = t1083;
    *(uint8_t*)0x7fff001fef42 = t1084;
    *(uint8_t*)0x7fff001fef41 = t1085;
    *(uint64_t*)0x7fff001fef40 = v10157;

    // 0x1420d2603: and eax, 1
    *(bytes<0>*)<sym> = t1086;

    // 0x1420d2660: mov qword ptr [r12 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10257;

    // 0x1420d2742: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1087;
    *(uint8_t*)0x7fff001fefb6 = t1088;
    *(uint8_t*)0x7fff001fefb5 = t1089;
    *(uint8_t*)0x7fff001fefb4 = t1090;
    *(uint8_t*)0x7fff001fefb3 = t1091;
    *(uint8_t*)0x7fff001fefb2 = t1092;
    *(uint8_t*)0x7fff001fefb1 = t1093;
    *(uint64_t*)0x7fff001fefb0 = v10552;

    // 0x1420d2794: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1094;
    *(uint8_t*)0x7fff001fefde = t1095;
    *(uint8_t*)0x7fff001fefdd = t1096;
    *(uint8_t*)0x7fff001fefdc = t1097;
    *(uint8_t*)0x7fff001fefdb = t1098;
    *(uint8_t*)0x7fff001fefda = t1099;
    *(uint8_t*)0x7fff001fefd9 = t1100;
    *(uint64_t*)0x7fff001fefd8 = v10643;

    // 0x14043b0d6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14043b0db;

    // 0x14043b0e3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14043b0e7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1101;
    *(uint8_t*)0x7fff001feff6 = t1102;
    *(uint8_t*)0x7fff001feff5 = t1103;
    *(uint8_t*)0x7fff001feff4 = t1104;
    *(uint8_t*)0x7fff001feff3 = t1105;
    *(uint8_t*)0x7fff001feff2 = t1106;
    *(uint8_t*)0x7fff001feff1 = t1107;
    *(uint64_t*)0x7fff001feff0 = v10886;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1108;
    *(uint8_t*)0x7fff001fefee = t1109;
    *(uint8_t*)0x7fff001fefed = t1110;
    *(uint8_t*)0x7fff001fefec = t1111;
    *(uint8_t*)0x7fff001fefeb = t1112;
    *(uint8_t*)0x7fff001fefea = t1113;
    *(uint8_t*)0x7fff001fefe9 = t1114;
    *(uint64_t*)0x7fff001fefe8 = v10894;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1115;
    *(uint8_t*)0x7fff001fefe6 = t1116;
    *(uint8_t*)0x7fff001fefe5 = t1117;
    *(uint8_t*)0x7fff001fefe4 = t1118;
    *(uint8_t*)0x7fff001fefe3 = t1119;
    *(uint8_t*)0x7fff001fefe2 = t1120;
    *(uint8_t*)0x7fff001fefe1 = t1121;
    *(uint64_t*)0x7fff001fefe0 = v10926;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1122;
    *(uint8_t*)0x7fff001fefde = t1123;
    *(uint8_t*)0x7fff001fefdd = t1124;
    *(uint8_t*)0x7fff001fefdc = t1125;
    *(uint8_t*)0x7fff001fefdb = t1126;
    *(uint8_t*)0x7fff001fefda = t1127;
    *(uint8_t*)0x7fff001fefd9 = t1128;
    *(uint64_t*)0x7fff001fefd8 = v10924;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;
```
