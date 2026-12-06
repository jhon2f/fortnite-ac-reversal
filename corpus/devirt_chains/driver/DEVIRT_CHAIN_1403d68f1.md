# Devirtualized pseudocode — chain driver_1403d68f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d68f1` |
| seed | `0xf289161d1b4297f0` |
| insns_emulated | `4000` |
| expected_insns | `1833` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2563a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1759 |
| raw mem_writes | 5824 |
| stmts after lifting | 3527 |
| constant-only writes before fold | 1694 |
| constant-only writes after fold  | 1694 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1208 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2563c
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2857)
    t2 = (v2850 + v2874)
    t3 = (v2890 + v2882)
    t4 = (v3317 + v2874)
    t5 = (v3332 + v3324)
    t6 = (v3511 + v2861)
    t7 = (v3513 + v3504)
    t8 = (v4464 ^ v4460)
    t9 = (v4466 * v4460)
   t10 = (v4477 >> 0x3c)
   t11 = (v4486 >> 0x20)
   t12 = (v4488 >> (zext<64>(extract<7:0>(v4479)) & 0x3f))
   t13 = (v4504 ^ v4502)
   t14 = (v4508 * v4502)
   t15 = (v4519 >> 0x3c)
   t16 = (v4528 >> 0x20)
   t17 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t18 = (v4495 ^ v4473)
   t19 = (v4544 * v4460)
   t20 = (v4537 ^ v4515)
   t21 = (v4555 * v4502)
   t22 = (v4568 ^ v4566)
   t23 = (v4570 * v4566)
   t24 = (v4581 >> 0x3c)
   t25 = (v4590 >> 0x20)
   t26 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t27 = (v4599 ^ v4577)
   t28 = (v4606 * v4566)
   t29 = (v4613 ^ v4551)
   t30 = (v4626 ^ v4624)
   t31 = (v4628 * v4624)
   t32 = (v4639 >> 0x3c)
   t33 = (v4648 >> 0x20)
   t34 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t35 = (v4664 ^ v4617)
   t36 = (v4657 ^ v4635)
   t37 = (v4673 * v4624)
   t38 = (v4680 ^ v4551)
   t39 = (v4691 ^ v4684)
   t40 = (v4562 ^ v4551)
   t41 = (v4718 + v4700)
   t42 = (v4693 | v4666)
   t43 = concat(0x0, ((v4740 == 1) ? 0x1 : 0x0))
   t44 = (v4746 ^ v4744)
   t45 = (v4748 * v4744)
   t46 = (v4759 >> 0x3c)
   t47 = (v4768 >> 0x20)
   t48 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t49 = (v4777 ^ v4755)
   t50 = (v4784 * v4744)
   t51 = (v4791 ^ v4551)
   t52 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4816)
   t54 = (v4720 * v4824)
   t55 = (v4888 - v4895)
   t56 = (v4907 + v4899)
   t57 = (v5125 - v4921)
   t58 = (v5354 - v4921)
   t59 = (v5372 + v5364)
   t60 = (v5737 - v4921)
   t61 = (v5774 + v5766)
   t62 = (v5817 - v5809)
   t63 = (v5831 ^ v5827)
   t64 = (v5833 * v5827)
   t65 = (v5844 >> 0x3c)
   t66 = (v5853 >> 0x20)
   t67 = (v5855 >> (zext<64>(extract<7:0>(v5846)) & 0x3f))
   t68 = (v5862 ^ v5840)
   t69 = (v5878 ^ v5876)
   t70 = (v5880 * v5876)
   t71 = (v5891 >> 0x3c)
   t72 = (v5900 >> 0x20)
   t73 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t74 = (v5869 * v5827)
   t75 = (v5909 ^ v5887)
   t76 = (v5920 * v5876)
   t77 = (v5927 ^ v5916)
   t78 = (v5940 ^ v5938)
   t79 = (v5942 * v5938)
   t80 = (v5953 >> 0x3c)
   t81 = (v5962 >> 0x20)
   t82 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
   t83 = (v5978 ^ v5931)
   t84 = (v5971 ^ v5949)
   t85 = (v5987 * v5938)
   t86 = (v5994 ^ v5916)
   t87 = (v6005 ^ v5998)
   t88 = (v6007 | v5980)
   t89 = (v6023 ^ v6021)
   t90 = (v6025 * v6021)
   t91 = (v6036 >> 0x3c)
   t92 = (v6045 >> 0x20)
   t93 = (v6047 >> (zext<64>(extract<7:0>(v6038)) & 0x3f))
   t94 = (v6054 ^ v6032)
   t95 = (v6061 * v6021)
   t96 = (v6068 ^ v5916)
   t97 = (v6079 ^ v6072)
   t98 = (v6081 | v6014)
   t99 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
  t100 = (v5829 ^ v6139)
  t101 = (v6141 * v6139)
  t102 = (v6152 >> 0x3c)
  t103 = (v6161 >> 0x20)
  t104 = (v6163 >> (zext<64>(extract<7:0>(v6154)) & 0x3f))
  t105 = (v6170 ^ v6148)
  t106 = (v6177 * v6139)
  t107 = (v6184 ^ v5916)
  t108 = (v6188 - v4921)
  t109 = (v6235 + v6227)
  t110 = (v4921 + v4001)
  t111 = (v6277 + v6269)
  t112 = (v6360 - v6354)
  t113 = (v6431 - v6429)
  t114 = (v6464 - v6466)
  t115 = (v6561 - v6546)
  t116 = (v6579 + v6571)
  t117 = (v6612 + v4700)
  t118 = (v6614 * v6622)
  t119 = (v6634 - v6624)
  t120 = (v6650 + v6642)
  t121 = (v5730 - v6624)
  t122 = (v6680 + v6672)
  t123 = (v6624 + v6632)
  t124 = (v6706 + v6698)
  t125 = (v6741 + v2844)
  t126 = (v6756 - v6748)
  t127 = (v6766 + v6758)
  t128 = (v6776 + v6748)
  t129 = (v6995 * v6622)
  t130 = (v7001 * v6622)
  t131 = (v7007 + v7003)
  t132 = (v7029 + v7021)
  t133 = (v7051 + v7043)
  t134 = (v7073 + v7065)
  t135 = (v7095 + v7087)
  t136 = (v7117 + v7109)
  t137 = (v6997 + v6960)
  t138 = (v7187 + v7179)
  t139 = (v7189 + v6291)
  t140 = (v7244 ^ v7242)
  t141 = (v7264 + v7246)
  t142 = concat(0x0, (((~(v7285) & ~(v7289)) == 1) ? 0x1 : 0x0))
  t143 = (v7306 - v7266)
  t144 = (v7310 + v7318)
  t145 = (v7291 * v7320)
  t146 = (v7343 + v7266)
  t147 = (v7364 ^ v7242)
  t148 = (v7384 - v7366)
  t149 = (v7405 + v7386)
  t150 = concat(0x0, (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0))
  t151 = (v7456 ^ v7242)
  t152 = (v7458 + v7478)
  t153 = (v7494 + v7486)
  t154 = (v7506 ^ v7242)
  t155 = (v7508 + v7478)
  t156 = (v7565 + v7515)
  t157 = (v7577 - v7266)
  t158 = (v7579 + v7318)
  t159 = (v7504 * v7742)
  t160 = (v7567 * v7742)
  t161 = (v7990 ^ v7242)
  t162 = (v7992 - v7246)
  t163 = (v7320 - v8007)
  t164 = (v8011 * v8019)
  t165 = (v7999 - v8007)
  t166 = (v8025 - v8021)
  t167 = (v8041 + v8033)
  t168 = (v8007 + v7964)
  t169 = (v8051 + v8021)
  t170 = (v8043 * v8107)
  t171 = (v8126 ^ v7242)
  t172 = (v8143 - v8128)
  t173 = (v8145 + v8135)
  t174 = (v8145 + v8172)
  t175 = (v8180 - v8166)
  t176 = (v8128 + v7936)
  t177 = (v8196 + v8166)
  t178 = (v8188 * v8019)
  t179 = zext<?>(v8216)
  t180 = concat(extract<63:8>(v8217), (extract<7:0>(v7242) ^ 0x49))
  t181 = concat(extract<63:8>(v8217), ((extract<7:0>(v7242) ^ 0x49) + 0x89))
  t182 = (v8204 + v8212)
  t183 = (v8273 ^ v7242)
  t184 = (v8282 - v8275)
  t185 = (v8135 + v8284)
  t186 = (v8284 + v8172)
  t187 = (v8300 - v8308)
  t188 = (v8308 + v8275)
  t189 = (v8312 * v8019)
  t190 = (v8332 ^ v7242)
  t191 = (v8334 - v8320)
  t192 = (v8341 - v8328)
  t193 = (v8357 + v8349)
  t194 = (v8320 + v7936)
  t195 = (v8367 + v8328)
  t196 = (v8359 * v8107)
  t197 = (v8375 + v8385)
  t198 = (v8397 ^ v7242)
  t199 = (v8406 ^ v7242)
  t200 = (v8408 - v8399)
  t201 = (v8423 + v8415)
  t202 = (v8399 + v8433)
  t203 = (v8443 + v8435)
  t204 = (v8425 * v8383)
  t205 = (v8445 + v8453)
  t206 = (v8480 ^ v7242)
  t207 = (v8501 - v8482)
  t208 = (v8515 + v8505)
  t209 = concat(0x90dabcccbdf0b6, ((v8543 == 1) ? 0x1 : 0x0))
  t210 = concat(0x90dabcccbdf0b6, (((v8543 == 1) ? 0x1 : 0x0) | (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0)))
  t211 = zext<?>(v8563)
  t212 = (v8517 * v8564)
  t213 = (v8513 + v8499)
  t214 = (v8570 + v8566)
  t215 = (v8599 ^ v7242)
  t216 = (v8503 - v8601)
  t217 = (v8618 + v8610)
  t218 = (v8620 * v8564)
  t219 = (v8601 + v8578)
  t220 = (v8640 + v8628)
  t221 = (v8736 ^ v8734)
  t222 = (v8738 * v8734)
  t223 = (v8749 >> 0x3c)
  t224 = (v8758 >> 0x20)
  t225 = (v8760 >> (zext<64>(extract<7:0>(v8751)) & 0x3f))
  t226 = (v8776 ^ v8774)
  t227 = (v8778 * v8774)
  t228 = (v8789 >> 0x3c)
  t229 = (v8798 >> 0x20)
  t230 = (v8800 >> (zext<64>(extract<7:0>(v8791)) & 0x3f))
  t231 = (v8767 ^ v8745)
  t232 = (v8814 * v8734)
  t233 = (v8807 ^ v8785)
  t234 = (v8825 * v8774)
  t235 = (v8821 ^ v8832)
  t236 = (v8843 ^ v8836)
  t237 = (v8854 ^ v8852)
  t238 = (v8856 * v8852)
  t239 = (v8867 >> 0x3c)
  t240 = (v8876 >> 0x20)
  t241 = (v8878 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
  t242 = (v8885 ^ v8863)
  t243 = (v8892 * v8852)
  t244 = (v8899 ^ v8832)
  t245 = (v8910 ^ v8903)
  t246 = (v8912 | v8845)
  t247 = (v7921 ^ v8926)
  t248 = (v8928 * v8926)
  t249 = (v8939 >> 0x3c)
  t250 = (v8948 >> 0x20)
  t251 = (v8950 >> (zext<64>(extract<7:0>(v8941)) & 0x3f))
  t252 = (v8957 ^ v8935)
  t253 = (v8964 * v8926)
  t254 = (v8971 ^ v8832)
  t255 = (v8982 ^ v8975)
  t256 = (v8991 * v8993)
  t257 = (v8984 | v8919)
  t258 = concat(0x0, ((v9032 == 0) ? 0x1 : 0x0))
  t259 = (v9040 ^ v9038)
  t260 = (v9044 * v9038)
  t261 = (v9055 >> 0x3c)
  t262 = (v9064 >> 0x20)
  t263 = (v9066 >> (zext<64>(extract<7:0>(v9057)) & 0x3f))
  t264 = zext<?>(v9080)
  t265 = (v9073 ^ v9051)
  t266 = (v9101 * v9038)
  t267 = (v9114 ^ v9112)
  t268 = (v9118 * v9112)
  t269 = (v9129 >> 0x3c)
  t270 = (v9138 >> 0x20)
  t271 = (v9140 >> (zext<64>(extract<7:0>(v9131)) & 0x3f))
  t272 = (v9147 ^ v9125)
  t273 = (v9154 * v9112)
  t274 = (v9108 ^ v9161)
  t275 = (v9172 ^ v9165)
  t276 = (v9042 ^ v9181)
  t277 = (v9183 * v9181)
  t278 = (v9194 >> 0x3c)
  t279 = (v9203 >> 0x20)
  t280 = (v9205 >> (zext<64>(extract<7:0>(v9196)) & 0x3f))
  t281 = (v9212 ^ v9190)
  t282 = (v9219 * v9181)
  t283 = (v9226 ^ v9161)
  t284 = (v9239 ^ v9237)
  t285 = (v9243 * v9237)
  t286 = (v9254 >> 0x3c)
  t287 = (v9263 >> 0x20)
  t288 = (v9265 >> (zext<64>(extract<7:0>(v9256)) & 0x3f))
  t289 = (v9279 ^ v9230)
  t290 = (v9281 | v9174)
  t291 = (v9272 ^ v9250)
  t292 = (v9295 * v9237)
  t293 = (v9302 ^ v9161)
  t294 = (v9313 ^ v9306)
  t295 = (v9012 * v9088)
  t296 = zext<?>(v9328)
  t297 = zext<?>(v9331)
  t298 = (v9350 - v9322)
  t299 = (v9352 * v9332)
  t300 = (v9315 | v9288)
  t301 = concat(0x0, ((v9376 == 1) ? 0x1 : 0x0))
  t302 = (v9384 ^ v9382)
  t303 = (v9386 * v9382)
  t304 = (v9397 >> 0x3c)
  t305 = (v9406 >> 0x20)
  t306 = (v9408 >> (zext<64>(extract<7:0>(v9399)) & 0x3f))
  t307 = zext<?>(v9422)
  t308 = (v9415 ^ v9393)
  t309 = (v9441 * v9382)
  t310 = (v9448 ^ v9161)
  t311 = (v9360 + v9322)
  t312 = (v9478 - v9470)
  t313 = (v9488 + v9480)
  t314 = (v9490 * v9423)
  t315 = (v9498 + v9470)
  t316 = zext<?>(v9721)
  t317 = concat(0x0, (((~(v8529) & ~(v8533)) == 1) ? 0x1 : 0x0))
  t318 = concat(extract<63:8>(v9722), (extract<7:0>(v9326) & (((~(v8529) & ~(v8533)) == 1) ? 0x1 : 0x0)))
  t319 = (v9733 - v9502)
  t320 = zext<?>(v9744)
  t321 = (v9735 * v9745)
  t322 = (v9927 - v9502)
  t323 = (v9934 - v9758)
  t324 = (v9992 + v9942)
  t325 = zext<?>(v10236)
  t326 = concat(extract<63:8>(v10237), (extract<7:0>(v9326) & (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0)))
  t327 = (v10248 + v9502)
  t328 = (v10258 - v10250)
  t329 = zext<?>(v10269)
  t330 = (v10260 * v10270)
  t331 = (v10363 - v9502)
  t332 = (v10365 - v9758)
  t333 = (v10381 - v10283)
  t334 = (v10397 + v10389)
  t335 = (v10250 + v7869)
  t336 = (v10407 + v10283)
  t337 = (v10423 + v10415)
  t338 = (v10460 - v10458)
  t339 = (v10470 | v9332)
  t340 = (v10481 | v10472)
  t341 = (v10488 | v9081)
  t342 = (v10462 * v10495)
  t343 = zext<?>(v10519)
  t344 = concat(extract<63:8>(v10520), (extract<7:0>(v10506) ^ 0x52))
  t345 = concat(extract<63:8>(v10520), ((extract<7:0>(v10506) ^ 0x52) + 0x43))
  t346 = (v10502 + v10458)
  t347 = -(v10548)
  t348 = (v10562 * v10570)
  t349 = (v10576 - v10572)
  t350 = (v10572 + v10548)
  t351 = (v10688 * v10495)
  t352 = -(v10696)
  t353 = (v10710 * v10720)
  t354 = (v10727 + v10708)
  t355 = zext<?>(v10772)
  t356 = concat(extract<63:8>(v10773), ~(extract<7:0>(v10506)))
  t357 = concat(extract<63:8>(v10744), ((v8543 == 1) ? 0x1 : 0x0))
  t358 = concat(extract<63:8>(v10773), (~(extract<7:0>(v10506)) | ((v8543 == 1) ? 0x1 : 0x0)))
  t359 = (v10795 * v10458)
  t360 = concat(0xfffeffffbbfb7f, (0x1 | ((v8543 == 1) ? 0x1 : 0x0)))
  t361 = concat(0xfffeffffbbfb7f, ((0x1 | ((v8543 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v10506)) | ((v8543 == 1) ? 0x1 : 0x0))))
  t362 = zext<?>(v10816)
  t363 = (v10817 | v10731)
  t364 = (v10797 * v10819)
  t365 = (v10826 + v10830)
  t366 = (v10842 - v10840)
  t367 = (v10844 * v10495)
  t368 = (v10852 + v10840)
  t369 = -(v10856)
  t370 = (v10989 * v10270)
  t371 = (v10856 + v10997)
  t372 = (v11001 - v10997)
  t373 = (v10472 | v9081)
  t374 = zext<?>(v11069)
  t375 = (v11074 ^ v11072)
  t376 = (v11076 * v11072)
  t377 = (v11087 >> 0x3c)
  t378 = (v11096 >> 0x20)
  t379 = (v11098 >> (zext<64>(extract<7:0>(v11089)) & 0x3f))
  t380 = (v11114 ^ v11112)
  t381 = (v11116 * v11112)
  t382 = (v11127 >> 0x3c)
  t383 = (v11136 >> 0x20)
  t384 = (v11138 >> (zext<64>(extract<7:0>(v11129)) & 0x3f))
  t385 = (v11105 ^ v11083)
  t386 = (v11152 * v11072)
  t387 = (v11145 ^ v11123)
  t388 = (v11163 * v11112)
  t389 = (v11170 ^ v11159)
  t390 = (v11181 ^ v11174)
  t391 = (v11192 ^ v11190)
  t392 = (v11194 * v11190)
  t393 = (v11205 >> 0x3c)
  t394 = (v11214 >> 0x20)
  t395 = (v11216 >> (zext<64>(extract<7:0>(v11207)) & 0x3f))
  t396 = (v11223 ^ v11201)
  t397 = (v11230 * v11190)
  t398 = (v11237 ^ v11159)
  t399 = (v11248 ^ v11241)
  t400 = (v11250 | v11183)
  t401 = (v11070 ^ v11264)
  t402 = (v11266 * v11264)
  t403 = (v11277 >> 0x3c)
  t404 = (v11286 >> 0x20)
  t405 = (v11288 >> (zext<64>(extract<7:0>(v11279)) & 0x3f))
  t406 = (v11295 ^ v11273)
  t407 = (v11302 * v11264)
  t408 = (v11309 ^ v11159)
  t409 = (v11320 ^ v11313)
  t410 = (v11322 | v11257)
  t411 = concat(extract<63:8>(v11345), extract<7:0>(v10953))
  t412 = concat(0x0, ((v11341 == 1) ? 0x1 : 0x0))
  t413 = (v11428 ^ v9326)
  t414 = (v11437 * v11421)
  t415 = (v11443 * v11451)
  t416 = (v11457 - v11453)
  t417 = (v11465 - v11453)
  t418 = (v11513 + v11505)
  t419 = (v11515 * v11523)
  t420 = (v11525 + v11497)
  t421 = concat(extract<63:8>(v11550), extract<7:0>(v10953))
  t422 = (v11554 * v11552)
  t423 = (v11556 - v11548)
  t424 = (v11560 * v11451)
  t425 = (v11552 - v11548)
  t426 = (v11572 - v11568)
  t427 = (v11600 * v11548)
  t428 = (v11548 + v11592)
  t429 = (v11602 - v11592)
  t430 = -(v11592)
  t431 = (v11622 * v11630)
  t432 = (v11606 + v11632)
  t433 = (v11614 - v11632)
  t434 = (v10495 * v7407)
  t435 = (v11681 - v11677)
  t436 = (v11683 * v11523)
  t437 = (v11677 + v7366)
  t438 = (v11705 + v11697)
  t439 = (v11707 + v11695)
  t440 = (v11738 * v11746)
  t441 = (v11748 + v11736)
  t442 = -(v11760)
  t443 = (v11770 - v11772)
  t444 = (v11782 + v11774)
  t445 = (v11784 * v11792)
  t446 = (v11762 - v11794)
  t447 = (v11806 + v11798)
  t448 = (v11808 * v11451)
  t449 = (v10356 - v11752)
  t450 = (v11820 - v11794)
  t451 = (v11828 - v11816)
  t452 = (v11844 + v11836)
  t453 = (v11752 + v11772)
  t454 = (v11854 + v11794)
  t455 = (v11862 + v11816)
  t456 = (v11878 + v11870)
  t457 = (v11911 + v11772)
  t458 = (v11913 + v9452)
  t459 = (v11940 * v11942)
  t460 = (v11948 * v11942)
  t461 = (v11954 + v11950)
  t462 = (v11956 * v11746)
  t463 = (v11950 - v11964)
  t464 = (v11976 + v11968)
  t465 = (v11978 * v11792)
  t466 = (v11968 - v11986)
  t467 = (v11998 + v11990)
  t468 = (v12000 * v11451)
  t469 = (v11990 - v12008)
  t470 = (v12020 + v12012)
  t471 = (v12042 + v12034)
  t472 = (v12044 * v11630)
  t473 = (v12034 - v12052)
  t474 = (v12064 + v12056)
  t475 = (v11944 + v7465)
  t476 = (v12078 + v11964)
  t477 = (v12086 + v11986)
  t478 = (v12094 + v12008)
  t479 = (v12110 + v12052)
  t480 = (v12134 + v12126)
  t481 = (v12136 + v10439)
  t482 = (v12318 * v12316)
  t483 = (v12324 >> 0x20)
  t484 = (v12333 >> 0x3c)
  t485 = (v12326 >> (zext<64>(extract<7:0>(v12335)) & 0x3f))
  t486 = (v12342 ^ v12320)
  t487 = (v12351 * v12316)
  t488 = (v12358 ^ v12312)
  t489 = (v12314 << 0x30)
  t490 = (v12369 | v12208)
  t491 = (v12383 * v12362)
  t492 = -(v12385)
  t493 = (v12401 * v12362)
  t494 = (v12407 ^ v12312)
  t495 = (v12409 ^ v12403)
  t496 = (v12423 * v12362)
  t497 = (v12429 - v12425)
  t498 = extract<63:56>(v2048)
  t499 = extract<55:48>(v2048)
  t500 = extract<47:40>(v2048)
  t501 = extract<39:32>(v2048)
  t502 = extract<31:24>(v2048)
  t503 = extract<23:16>(v2048)
  t504 = extract<15:8>(v2048)
  t505 = extract<63:56>(v2050)
  t506 = extract<55:48>(v2050)
  t507 = extract<47:40>(v2050)
  t508 = extract<39:32>(v2050)
  t509 = extract<31:24>(v2050)
  t510 = extract<23:16>(v2050)
  t511 = extract<15:8>(v2050)
  t512 = extract<63:56>(v2054)
  t513 = extract<55:48>(v2054)
  t514 = extract<47:40>(v2054)
  t515 = extract<39:32>(v2054)
  t516 = extract<31:24>(v2054)
  t517 = extract<23:16>(v2054)
  t518 = extract<15:8>(v2054)
  t519 = extract<63:56>(v2058)
  t520 = extract<55:48>(v2058)
  t521 = extract<47:40>(v2058)
  t522 = extract<39:32>(v2058)
  t523 = extract<31:24>(v2058)
  t524 = extract<23:16>(v2058)
  t525 = extract<15:8>(v2058)
  t526 = extract<63:56>(v2056)
  t527 = extract<55:48>(v2056)
  t528 = extract<47:40>(v2056)
  t529 = extract<39:32>(v2056)
  t530 = extract<31:24>(v2056)
  t531 = extract<23:16>(v2056)
  t532 = extract<15:8>(v2056)
  t533 = extract<63:56>(v2051)
  t534 = extract<55:48>(v2051)
  t535 = extract<47:40>(v2051)
  t536 = extract<39:32>(v2051)
  t537 = extract<31:24>(v2051)
  t538 = extract<23:16>(v2051)
  t539 = extract<15:8>(v2051)
  t540 = extract<63:56>(v2053)
  t541 = extract<55:48>(v2053)
  t542 = extract<47:40>(v2053)
  t543 = extract<39:32>(v2053)
  t544 = extract<31:24>(v2053)
  t545 = extract<23:16>(v2053)
  t546 = extract<15:8>(v2053)
  t547 = extract<63:56>(v2055)
  t548 = extract<55:48>(v2055)
  t549 = extract<47:40>(v2055)
  t550 = extract<39:32>(v2055)
  t551 = extract<31:24>(v2055)
  t552 = extract<23:16>(v2055)
  t553 = extract<15:8>(v2055)
  t554 = extract<63:56>(v2057)
  t555 = extract<55:48>(v2057)
  t556 = extract<47:40>(v2057)
  t557 = extract<39:32>(v2057)
  t558 = extract<31:24>(v2057)
  t559 = extract<23:16>(v2057)
  t560 = extract<15:8>(v2057)
  t561 = extract<63:56>(v2403)
  t562 = extract<55:48>(v2403)
  t563 = extract<47:40>(v2403)
  t564 = extract<39:32>(v2403)
  t565 = extract<31:24>(v2403)
  t566 = extract<23:16>(v2403)
  t567 = extract<15:8>(v2403)
  t568 = extract<63:56>(v2059)
  t569 = extract<55:48>(v2059)
  t570 = extract<47:40>(v2059)
  t571 = extract<39:32>(v2059)
  t572 = extract<31:24>(v2059)
  t573 = extract<23:16>(v2059)
  t574 = extract<15:8>(v2059)
  t575 = extract<63:56>(v2049)
  t576 = extract<55:48>(v2049)
  t577 = extract<47:40>(v2049)
  t578 = extract<39:32>(v2049)
  t579 = extract<31:24>(v2049)
  t580 = extract<23:16>(v2049)
  t581 = extract<15:8>(v2049)
  t582 = extract<63:56>(v2844)
  t583 = extract<55:48>(v2844)
  t584 = extract<47:40>(v2844)
  t585 = extract<39:32>(v2844)
  t586 = extract<31:24>(v2844)
  t587 = extract<23:16>(v2844)
  t588 = extract<15:8>(v2844)
  t589 = extract<63:56>(v4014)
  t590 = extract<55:48>(v4014)
  t591 = extract<47:40>(v4014)
  t592 = extract<39:32>(v4014)
  t593 = extract<31:24>(v4014)
  t594 = extract<23:16>(v4014)
  t595 = extract<15:8>(v4014)
  t596 = extract<63:56>(v4027)
  t597 = extract<55:48>(v4027)
  t598 = extract<47:40>(v4027)
  t599 = extract<39:32>(v4027)
  t600 = extract<31:24>(v4027)
  t601 = extract<23:16>(v4027)
  t602 = extract<15:8>(v4027)
  t603 = extract<63:56>(v4040)
  t604 = extract<55:48>(v4040)
  t605 = extract<47:40>(v4040)
  t606 = extract<39:32>(v4040)
  t607 = extract<31:24>(v4040)
  t608 = extract<23:16>(v4040)
  t609 = extract<15:8>(v4040)
  t610 = extract<63:56>(v4053)
  t611 = extract<55:48>(v4053)
  t612 = extract<47:40>(v4053)
  t613 = extract<39:32>(v4053)
  t614 = extract<31:24>(v4053)
  t615 = extract<23:16>(v4053)
  t616 = extract<15:8>(v4053)
  t617 = extract<63:56>(v4079)
  t618 = extract<55:48>(v4079)
  t619 = extract<47:40>(v4079)
  t620 = extract<39:32>(v4079)
  t621 = extract<31:24>(v4079)
  t622 = extract<23:16>(v4079)
  t623 = extract<15:8>(v4079)
  t624 = extract<63:56>(v4092)
  t625 = extract<55:48>(v4092)
  t626 = extract<47:40>(v4092)
  t627 = extract<39:32>(v4092)
  t628 = extract<31:24>(v4092)
  t629 = extract<23:16>(v4092)
  t630 = extract<15:8>(v4092)
  t631 = extract<63:56>(v4105)
  t632 = extract<55:48>(v4105)
  t633 = extract<47:40>(v4105)
  t634 = extract<39:32>(v4105)
  t635 = extract<31:24>(v4105)
  t636 = extract<23:16>(v4105)
  t637 = extract<15:8>(v4105)
  t638 = extract<63:56>(v3521)
  t639 = extract<55:48>(v3521)
  t640 = extract<47:40>(v3521)
  t641 = extract<39:32>(v3521)
  t642 = extract<31:24>(v3521)
  t643 = extract<23:16>(v3521)
  t644 = extract<15:8>(v3521)
  t645 = extract<63:56>(v4700)
  t646 = extract<55:48>(v4700)
  t647 = extract<47:40>(v4700)
  t648 = extract<39:32>(v4700)
  t649 = extract<31:24>(v4700)
  t650 = extract<23:16>(v4700)
  t651 = extract<15:8>(v4700)
  t652 = (v4795 - v4802)
  t653 = (extract<31:0>(v4814) & extract<31:0>(v4742))
  t654 = extract<63:56>(v4817)
  t655 = extract<55:48>(v4817)
  t656 = extract<47:40>(v4817)
  t657 = extract<39:32>(v4817)
  t658 = extract<31:24>(v4816)
  t659 = extract<23:16>(v4816)
  t660 = extract<15:8>(v4816)
  t661 = extract<63:56>(v6291)
  t662 = extract<55:48>(v6291)
  t663 = extract<47:40>(v6291)
  t664 = extract<39:32>(v6291)
  t665 = extract<31:24>(v6291)
  t666 = extract<23:16>(v6291)
  t667 = extract<15:8>(v6291)
  t668 = extract<63:56>(v6397)
  t669 = extract<55:48>(v6397)
  t670 = extract<47:40>(v6397)
  t671 = extract<39:32>(v6397)
  t672 = extract<31:24>(v6397)
  t673 = extract<23:16>(v6397)
  t674 = extract<15:8>(v6397)
  t675 = extract<63:56>(v6445)
  t676 = extract<55:48>(v6445)
  t677 = extract<47:40>(v6445)
  t678 = extract<39:32>(v6445)
  t679 = extract<31:24>(v6445)
  t680 = extract<23:16>(v6445)
  t681 = extract<15:8>(v6445)
  t682 = extract<63:56>(v6480)
  t683 = extract<55:48>(v6480)
  t684 = extract<47:40>(v6480)
  t685 = extract<39:32>(v6480)
  t686 = extract<31:24>(v6480)
  t687 = extract<23:16>(v6480)
  t688 = extract<15:8>(v6480)
  t689 = extract<63:56>(v6593)
  t690 = extract<55:48>(v6593)
  t691 = extract<47:40>(v6593)
  t692 = extract<39:32>(v6593)
  t693 = extract<31:24>(v6593)
  t694 = extract<23:16>(v6593)
  t695 = extract<15:8>(v6593)
  t696 = extract<63:56>(v6720)
  t697 = extract<55:48>(v6720)
  t698 = extract<47:40>(v6720)
  t699 = extract<39:32>(v6720)
  t700 = extract<31:24>(v6720)
  t701 = extract<23:16>(v6720)
  t702 = extract<15:8>(v6720)
  t703 = extract<63:56>(v6792)
  t704 = extract<55:48>(v6792)
  t705 = extract<47:40>(v6792)
  t706 = extract<39:32>(v6792)
  t707 = extract<31:24>(v6792)
  t708 = extract<23:16>(v6792)
  t709 = extract<15:8>(v6792)
  t710 = extract<63:56>(v7215)
  t711 = extract<55:48>(v7215)
  t712 = extract<47:40>(v7215)
  t713 = extract<39:32>(v7215)
  t714 = extract<31:24>(v7215)
  t715 = extract<23:16>(v7215)
  t716 = extract<15:8>(v7215)
  t717 = extract<63:56>(v7246)
  t718 = extract<55:48>(v7246)
  t719 = extract<47:40>(v7246)
  t720 = extract<39:32>(v7246)
  t721 = extract<31:24>(v7246)
  t722 = extract<23:16>(v7246)
  t723 = extract<15:8>(v7246)
  t724 = (v7242 - v7274)
  t725 = extract<63:56>(v7328)
  t726 = extract<55:48>(v7328)
  t727 = extract<47:40>(v7328)
  t728 = extract<39:32>(v7328)
  t729 = extract<31:24>(v7328)
  t730 = extract<23:16>(v7328)
  t731 = extract<15:8>(v7328)
  t732 = extract<63:56>(v7345)
  t733 = extract<55:48>(v7345)
  t734 = extract<47:40>(v7345)
  t735 = extract<39:32>(v7345)
  t736 = extract<31:24>(v7345)
  t737 = extract<23:16>(v7345)
  t738 = extract<15:8>(v7345)
  t739 = extract<63:56>(v7366)
  t740 = extract<55:48>(v7366)
  t741 = extract<47:40>(v7366)
  t742 = extract<39:32>(v7366)
  t743 = extract<31:24>(v7366)
  t744 = extract<23:16>(v7366)
  t745 = extract<15:8>(v7366)
  t746 = extract<63:56>(v7386)
  t747 = extract<55:48>(v7386)
  t748 = extract<47:40>(v7386)
  t749 = extract<39:32>(v7386)
  t750 = extract<31:24>(v7386)
  t751 = extract<23:16>(v7386)
  t752 = extract<15:8>(v7386)
  t753 = extract<63:56>(v7407)
  t754 = extract<55:48>(v7407)
  t755 = extract<47:40>(v7407)
  t756 = extract<39:32>(v7407)
  t757 = extract<31:24>(v7407)
  t758 = extract<23:16>(v7407)
  t759 = extract<15:8>(v7407)
  t760 = (v7242 - v7426)
  t761 = extract<63:56>(v7744)
  t762 = extract<55:48>(v7744)
  t763 = extract<47:40>(v7744)
  t764 = extract<39:32>(v7744)
  t765 = extract<31:24>(v7744)
  t766 = extract<23:16>(v7744)
  t767 = extract<15:8>(v7744)
  t768 = extract<63:56>(v7869)
  t769 = extract<55:48>(v7869)
  t770 = extract<47:40>(v7869)
  t771 = extract<39:32>(v7869)
  t772 = extract<31:24>(v7869)
  t773 = extract<23:16>(v7869)
  t774 = extract<15:8>(v7869)
  t775 = extract<63:56>(v7882)
  t776 = extract<55:48>(v7882)
  t777 = extract<47:40>(v7882)
  t778 = extract<39:32>(v7882)
  t779 = extract<31:24>(v7882)
  t780 = extract<23:16>(v7882)
  t781 = extract<15:8>(v7882)
  t782 = extract<63:56>(v7895)
  t783 = extract<55:48>(v7895)
  t784 = extract<47:40>(v7895)
  t785 = extract<39:32>(v7895)
  t786 = extract<31:24>(v7895)
  t787 = extract<23:16>(v7895)
  t788 = extract<15:8>(v7895)
  t789 = extract<63:56>(v7923)
  t790 = extract<55:48>(v7923)
  t791 = extract<47:40>(v7923)
  t792 = extract<39:32>(v7923)
  t793 = extract<31:24>(v7923)
  t794 = extract<23:16>(v7923)
  t795 = extract<15:8>(v7923)
  t796 = extract<63:56>(v7938)
  t797 = extract<55:48>(v7938)
  t798 = extract<47:40>(v7938)
  t799 = extract<39:32>(v7938)
  t800 = extract<31:24>(v7938)
  t801 = extract<23:16>(v7938)
  t802 = extract<15:8>(v7938)
  t803 = extract<63:56>(v7951)
  t804 = extract<55:48>(v7951)
  t805 = extract<47:40>(v7951)
  t806 = extract<39:32>(v7951)
  t807 = extract<31:24>(v7951)
  t808 = extract<23:16>(v7951)
  t809 = extract<15:8>(v7951)
  t810 = extract<63:56>(v8086)
  t811 = extract<55:48>(v8086)
  t812 = extract<47:40>(v8086)
  t813 = extract<39:32>(v8086)
  t814 = extract<31:24>(v8086)
  t815 = extract<23:16>(v8086)
  t816 = extract<15:8>(v8086)
  t817 = extract<31:0>(v7242)
  t818 = extract<63:56>(v8459)
  t819 = extract<55:48>(v8459)
  t820 = extract<47:40>(v8459)
  t821 = extract<39:32>(v8459)
  t822 = extract<31:24>(v8459)
  t823 = extract<23:16>(v8459)
  t824 = extract<15:8>(v8459)
  t825 = (v7242 - v8525)
  t826 = (v7242 - v8539)
  t827 = ((v8543 == 1) ? 0x1 : 0x0)
  t828 = (((v8543 == 1) ? 0x1 : 0x0) | (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0))
  t829 = zext<?>(v8562)
  t830 = extract<63:56>(v8580)
  t831 = extract<55:48>(v8580)
  t832 = extract<47:40>(v8580)
  t833 = extract<39:32>(v8580)
  t834 = extract<31:24>(v8580)
  t835 = extract<23:16>(v8580)
  t836 = extract<15:8>(v8580)
  t837 = extract<63:56>(v8684)
  t838 = extract<55:48>(v8684)
  t839 = extract<47:40>(v8684)
  t840 = extract<39:32>(v8684)
  t841 = extract<31:24>(v8684)
  t842 = extract<23:16>(v8684)
  t843 = extract<15:8>(v8684)
  t844 = extract<63:56>(v8995)
  t845 = extract<55:48>(v8995)
  t846 = extract<47:40>(v8995)
  t847 = extract<39:32>(v8995)
  t848 = extract<31:24>(v8995)
  t849 = extract<23:16>(v8995)
  t850 = extract<15:8>(v8995)
  t851 = (extract<31:0>(v9036) & 0x1)
  t852 = extract<63:56>(v9081)
  t853 = extract<55:48>(v9081)
  t854 = extract<47:40>(v9081)
  t855 = extract<39:32>(v9081)
  t856 = extract<31:24>(v9080)
  t857 = extract<23:16>(v9080)
  t858 = extract<15:8>(v9080)
  t859 = extract<31:0>(v9326)
  t860 = (v9328 & extract<31:0>(v8019))
  t861 = extract<63:56>(v9332)
  t862 = extract<55:48>(v9332)
  t863 = extract<47:40>(v9332)
  t864 = extract<39:32>(v9332)
  t865 = extract<31:24>(v9331)
  t866 = extract<23:16>(v9331)
  t867 = extract<15:8>(v9331)
  t868 = (extract<31:0>(v9380) & extract<31:0>(v8019))
  t869 = extract<63:56>(v9423)
  t870 = extract<55:48>(v9423)
  t871 = extract<47:40>(v9423)
  t872 = extract<39:32>(v9423)
  t873 = extract<31:24>(v9422)
  t874 = extract<23:16>(v9422)
  t875 = extract<15:8>(v9422)
  t876 = extract<63:56>(v9452)
  t877 = extract<55:48>(v9452)
  t878 = extract<47:40>(v9452)
  t879 = extract<39:32>(v9452)
  t880 = extract<31:24>(v9452)
  t881 = extract<23:16>(v9452)
  t882 = extract<15:8>(v9452)
  t883 = (extract<7:0>(v9326) & (((~(v8529) & ~(v8533)) == 1) ? 0x1 : 0x0))
  t884 = zext<?>(v9743)
  t885 = extract<63:56>(v9745)
  t886 = extract<55:48>(v9745)
  t887 = extract<47:40>(v9745)
  t888 = extract<39:32>(v9745)
  t889 = extract<31:24>(v9744)
  t890 = extract<23:16>(v9744)
  t891 = extract<15:8>(v9744)
  t892 = (extract<7:0>(v9326) & (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0))
  t893 = zext<?>(v10268)
  t894 = extract<63:56>(v10270)
  t895 = extract<55:48>(v10270)
  t896 = extract<47:40>(v10270)
  t897 = extract<39:32>(v10270)
  t898 = extract<31:24>(v10269)
  t899 = extract<23:16>(v10269)
  t900 = extract<15:8>(v10269)
  t901 = extract<63:56>(v10439)
  t902 = extract<55:48>(v10439)
  t903 = extract<47:40>(v10439)
  t904 = extract<39:32>(v10439)
  t905 = extract<31:24>(v10439)
  t906 = extract<23:16>(v10439)
  t907 = extract<15:8>(v10439)
  t908 = extract<63:56>(v9326)
  t909 = extract<55:48>(v9326)
  t910 = extract<47:40>(v9326)
  t911 = extract<39:32>(v9326)
  t912 = extract<31:24>(v9326)
  t913 = extract<23:16>(v9326)
  t914 = extract<15:8>(v9326)
  t915 = extract<31:0>(v10506)
  t916 = extract<63:56>(v10720)
  t917 = extract<55:48>(v10720)
  t918 = extract<47:40>(v10720)
  t919 = extract<39:32>(v10720)
  t920 = extract<63:56>(v10744)
  t921 = extract<55:48>(v10744)
  t922 = extract<47:40>(v10744)
  t923 = extract<39:32>(v10744)
  t924 = extract<31:24>(v10744)
  t925 = extract<23:16>(v10744)
  t926 = extract<15:8>(v10744)
  t927 = ((0x1 | ((v8543 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v10506)) | ((v8543 == 1) ? 0x1 : 0x0)))
  t928 = zext<?>(v10815)
  t929 = extract<7:0>(v10953)
  t930 = zext<?>(v11068)
  t931 = extract<63:56>(v11351)
  t932 = extract<55:48>(v11351)
  t933 = extract<47:40>(v11351)
  t934 = extract<39:32>(v11351)
  t935 = extract<31:24>(v11351)
  t936 = extract<23:16>(v11351)
  t937 = extract<15:8>(v11351)
  t938 = extract<63:56>(v10617)
  t939 = extract<55:48>(v10617)
  t940 = extract<47:40>(v10617)
  t941 = extract<39:32>(v10617)
  t942 = extract<31:24>(v10617)
  t943 = extract<23:16>(v10617)
  t944 = extract<15:8>(v10617)
  t945 = extract<63:56>(v11375)
  t946 = extract<55:48>(v11375)
  t947 = extract<47:40>(v11375)
  t948 = extract<39:32>(v11375)
  t949 = extract<31:24>(v11375)
  t950 = extract<23:16>(v11375)
  t951 = extract<15:8>(v11375)
  t952 = extract<63:56>(v10832)
  t953 = extract<55:48>(v10832)
  t954 = extract<47:40>(v10832)
  t955 = extract<39:32>(v10832)
  t956 = extract<31:24>(v10832)
  t957 = extract<23:16>(v10832)
  t958 = extract<15:8>(v10832)
  t959 = extract<63:56>(v11029)
  t960 = extract<55:48>(v11029)
  t961 = extract<47:40>(v11029)
  t962 = extract<39:32>(v11029)
  t963 = extract<31:24>(v11029)
  t964 = extract<23:16>(v11029)
  t965 = extract<15:8>(v11029)
  t966 = extract<63:56>(v11529)
  t967 = extract<55:48>(v11529)
  t968 = extract<47:40>(v11529)
  t969 = extract<39:32>(v11529)
  t970 = extract<31:24>(v11529)
  t971 = extract<23:16>(v11529)
  t972 = extract<15:8>(v11529)
  t973 = extract<63:56>(v11658)
  t974 = extract<55:48>(v11658)
  t975 = extract<47:40>(v11658)
  t976 = extract<39:32>(v11658)
  t977 = extract<31:24>(v11658)
  t978 = extract<23:16>(v11658)
  t979 = extract<15:8>(v11658)
  t980 = extract<63:56>(v11715)
  t981 = extract<55:48>(v11715)
  t982 = extract<47:40>(v11715)
  t983 = extract<39:32>(v11715)
  t984 = extract<31:24>(v11715)
  t985 = extract<23:16>(v11715)
  t986 = extract<15:8>(v11715)
  t987 = extract<63:56>(v11892)
  t988 = extract<55:48>(v11892)
  t989 = extract<47:40>(v11892)
  t990 = extract<39:32>(v11892)
  t991 = extract<31:24>(v11892)
  t992 = extract<23:16>(v11892)
  t993 = extract<15:8>(v11892)
  t994 = extract<63:56>(v11921)
  t995 = extract<55:48>(v11921)
  t996 = extract<47:40>(v11921)
  t997 = extract<39:32>(v11921)
  t998 = extract<31:24>(v11921)
  t999 = extract<23:16>(v11921)
  t1000 = extract<15:8>(v11921)
  t1001 = extract<63:56>(v12190)
  t1002 = extract<55:48>(v12190)
  t1003 = extract<47:40>(v12190)
  t1004 = extract<39:32>(v12190)
  t1005 = extract<31:24>(v12190)
  t1006 = extract<23:16>(v12190)
  t1007 = extract<15:8>(v12190)
  t1008 = extract<63:56>(v12198)
  t1009 = extract<55:48>(v12198)
  t1010 = extract<47:40>(v12198)
  t1011 = extract<39:32>(v12198)
  t1012 = extract<31:24>(v12198)
  t1013 = extract<23:16>(v12198)
  t1014 = extract<15:8>(v12198)
  t1015 = extract<63:56>(v12230)
  t1016 = extract<55:48>(v12230)
  t1017 = extract<47:40>(v12230)
  t1018 = extract<39:32>(v12230)
  t1019 = extract<31:24>(v12230)
  t1020 = extract<23:16>(v12230)
  t1021 = extract<15:8>(v12230)
  t1022 = extract<63:56>(v12228)
  t1023 = extract<55:48>(v12228)
  t1024 = extract<47:40>(v12228)
  t1025 = extract<39:32>(v12228)
  t1026 = extract<31:24>(v12228)
  t1027 = extract<23:16>(v12228)
  t1028 = extract<15:8>(v12228)
  t1029 = extract<7:0>(v12376)
  t1030 = (0x2 * extract<7:0>(v12376))
  t1031 = (0x3 * extract<7:0>(v12376))
  t1032 = (0x4 * extract<7:0>(v12376))
  t1033 = (0x5 * extract<7:0>(v12376))
  t1034 = (0x6 * extract<7:0>(v12376))
  t1035 = (0x7 * extract<7:0>(v12376))
  t1036 = (0x8 * extract<7:0>(v12376))
  t1037 = (0x9 * extract<7:0>(v12376))
  t1038 = (0xa * extract<7:0>(v12376))
  t1039 = (0xb * extract<7:0>(v12376))
  t1040 = (0xc * extract<7:0>(v12376))
  t1041 = (0xd * extract<7:0>(v12376))
  t1042 = (0xe * extract<7:0>(v12376))
  t1043 = (0xf * extract<7:0>(v12376))
  t1044 = (0x10 * extract<7:0>(v12376))
  t1045 = (0x11 * extract<7:0>(v12376))
  t1046 = (0x12 * extract<7:0>(v12376))
  t1047 = (0x13 * extract<7:0>(v12376))
  t1048 = (0x14 * extract<7:0>(v12376))
  t1049 = (0x15 * extract<7:0>(v12376))
  t1050 = (0x16 * extract<7:0>(v12376))
  t1051 = (0x17 * extract<7:0>(v12376))
  t1052 = (0x18 * extract<7:0>(v12376))
  t1053 = (0x19 * extract<7:0>(v12376))
  t1054 = (0x1a * extract<7:0>(v12376))
  t1055 = (0x1b * extract<7:0>(v12376))
  t1056 = (0x1c * extract<7:0>(v12376))
  t1057 = (0x1d * extract<7:0>(v12376))
  t1058 = (0x1e * extract<7:0>(v12376))
  t1059 = (0x1f * extract<7:0>(v12376))
  t1060 = (0x20 * extract<7:0>(v12376))
  t1061 = (0x21 * extract<7:0>(v12376))
  t1062 = (0x22 * extract<7:0>(v12376))
  t1063 = (0x23 * extract<7:0>(v12376))
  t1064 = (0x24 * extract<7:0>(v12376))
  t1065 = (0x25 * extract<7:0>(v12376))
  t1066 = (0x26 * extract<7:0>(v12376))
  t1067 = (0x27 * extract<7:0>(v12376))
  t1068 = (0x28 * extract<7:0>(v12376))
  t1069 = (0x29 * extract<7:0>(v12376))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14294c2db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14250a672: mov rbp, rsp
    rbp = v2809;

    // 0x14250a67c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14250a688: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14250a690: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2770;

    // 0x14250a6ac: mov rdx, rax
    rdx = v2844;

    // 0x14250a6af: mov r14, rax
    r14 = v2844;

    // 0x14250a6b9: sub rdx, r15
    rdx = t1;

    // 0x14250a6bc: add rcx, rdx
    rcx = t2;

    // 0x14250a6c9: add rax, rcx
    rax = t3;

    // 0x14250a6d8: mov r8, rcx
    r8 = v2900;

    // 0x14250a6db: mov r10, rcx
    r10 = v2900;

    // 0x14250a6de: xor r8, rdi
    r8 = v2902;

    // 0x14250a6e5: mov rcx, r8
    rcx = v2915;

    // 0x14250a6ec: mov rsi, r8
    rsi = v2915;

    // 0x14250a703: mov r9, r10
    r9 = v2906;

    // 0x14250a706: mov r11, r10
    r11 = v2906;

    // 0x14250a709: xor r9, r8
    r9 = v2951;

    // 0x14250a710: mov rcx, r9
    rcx = v2964;

    // 0x14250a717: mov r10, r9
    r10 = v2964;

    // 0x14250a756: mov r8, r11
    r8 = v2955;

    // 0x14250a759: xor r8, rsi
    r8 = v3044;

    // 0x14250a760: mov rcx, r8
    rcx = v3066;

    // 0x14250a767: mov r9, r8
    r9 = v3066;

    // 0x14250a7ac: mov r8, r11
    r8 = v2955;

    // 0x14250a7af: xor r8, rdi
    r8 = v3169;

    // 0x14250a7b6: mov rcx, r8
    rcx = v3180;

    // 0x14250a7bd: mov r9, r8
    r9 = v3180;

    // 0x14250a7fd: mov rsi, rcx
    rsi = v3261;

    // 0x14250a824: add rcx, rdx
    rcx = t4;

    // 0x14250a831: add r11, rcx
    r11 = t5;

    // 0x14250a83b: mov rcx, rdx
    rcx = v3342;

    // 0x14250a83e: mov r9, rdx
    r9 = v3342;

    // 0x14250a844: mov rdx, rcx
    rdx = v3348;

    // 0x14250a847: sub rdx, rax
    rdx = v3356;

    // 0x14250a856: mov rax, rsi
    rax = v3283;

    // 0x14250a860: mov rdx, rcx
    rdx = v3348;

    // 0x14250a863: sub rdx, r11
    rdx = v3398;

    // 0x14250a866: add r11, r15
    r11 = v2857;

    // 0x14250a892: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14250a89a: mov rdi, rdx
    rdi = v3459;

    // 0x14250a8b4: mov r12, r8
    r12 = v3492;

    // 0x14250a8ce: add r10, r14
    r10 = t6;

    // 0x14250a8d1: add r10, rsi
    r10 = t7;

    // 0x14250a93f: mov r14, rbx
    r14 = v2846;

    // 0x14250a949: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3268;

    // 0x14250a94d: add rdx, r15
    rdx = v2857;

    // 0x14250a958: add r15, rdi
    r15 = v2857;

    // 0x14250a95b: sub rcx, rdi
    rcx = v3348;

    // 0x14250a95e: sub rsi, rdi
    rsi = v3643;

    // 0x14250a966: add r15, rcx
    r15 = v3676;

    // 0x14250a96d: sub rsi, rcx
    rsi = v3692;

    // 0x14250a97d: mov rsi, rax
    rsi = v3733;

    // 0x14250a980: mov r15, qword ptr [rbp - 0x80]
    r15 = v2831;

    // 0x14250a984: mov rcx, r15
    rcx = v3743;

    // 0x14250a995: mov rax, rcx
    rax = v3747;

    // 0x14250a99b: mov r9, rax
    r9 = v3758;

    // 0x14250a9ec: mov rdi, rdx
    rdi = v3854;

    // 0x14250a9ef: mov rsi, rax
    rsi = v3853;

    // 0x14250a9f2: add rsi, r9
    rsi = v3763;

    // 0x14250aa25: mov rcx, rsi
    rcx = v3862;

    // 0x14250aa32: mov rax, rsi
    rax = v3862;

    // 0x14250aa4b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x14250aa4f: mov r15, qword ptr [rdx]
    r15 = v2710;

    // 0x14250aa56: mov r15, qword ptr [rdx + 8]
    r15 = v2048;

    // 0x14250aa61: mov r15, qword ptr [rdx + 0x30]
    r15 = v2050;

    // 0x14250aa6c: mov r15, qword ptr [rdx + 0x50]
    r15 = v2054;

    // 0x14250aa77: mov r15, qword ptr [rdx + 0x88]
    r15 = v2058;

    // 0x14250aa82: mov r15, qword ptr [rdx + 0xc0]
    r15 = v2390;

    // 0x14250aa8d: mov r15, qword ptr [rdx + 0xe8]
    r15 = v2051;

    // 0x14250aa9b: mov r15, qword ptr [rdx + 0x158]
    r15 = v2059;

    // 0x14250aaa9: mov r15, qword ptr [rdx + 0x170]
    r15 = v2049;

    // 0x14250aab7: mov r15, qword ptr [rdx + 0x198]
    r15 = v2729;

    // 0x14250aac5: mov r15, qword ptr [rdx + 0x1a0]
    r15 = v2742;

    // 0x14250aad3: mov r15, qword ptr [rdx + 0x1a8]
    r15 = v2755;

    // 0x14250aada: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3366;

    // 0x14250aade: mov r12, qword ptr [rbp - 0x48]
    r12 = v3653;

    // 0x14250aaea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3416;

    // 0x14250ab03: mov r11, qword ptr [rbp - 0x38]
    r11 = v3788;

    // 0x14250ab1e: mov r8, rsi
    r8 = v3862;

    // 0x14250ab82: mov rax, rcx
    rax = v4392;

    // 0x14250aba7: add rax, rcx
    rax = v4440;

    // 0x14250abb4: mov r9, qword ptr [rbp - 0x60]
    r9 = v4053;

    // 0x14250abb8: mov rdi, r9
    rdi = v4462;

    // 0x14250abbb: xor rdi, rsi
    rdi = t8;

    // 0x14250abbe: imul rdi, rsi
    rdi = t9;

    // 0x14250abc2: mov rcx, rdi
    rcx = v4473;

    // 0x14250abc5: shr rcx, 0x3c
    rcx = t10;

    // 0x14250abc9: mov rdx, rdi
    rdx = v4473;

    // 0x14250abcc: shr rdx, 0x20
    rdx = t11;

    // 0x14250abd0: shr rdx, cl
    rdx = t12;

    // 0x14250abdd: mov r10, r9
    r10 = v4462;

    // 0x14250abe0: mov r11, r9
    r11 = v4462;

    // 0x14250abe3: xor r10, r8
    r10 = t13;

    // 0x14250abe6: imul r10, r8
    r10 = t14;

    // 0x14250abea: mov rcx, r10
    rcx = v4515;

    // 0x14250abed: shr rcx, 0x3c
    rcx = t15;

    // 0x14250abf1: mov r9, r10
    r9 = v4515;

    // 0x14250abf4: shr r9, 0x20
    r9 = t16;

    // 0x14250abf8: shr r9, cl
    r9 = t17;

    // 0x14250abfb: xor rdx, rdi
    rdx = t18;

    // 0x14250abfe: imul rdx, rsi
    rdx = t19;

    // 0x14250ac02: xor r9, r10
    r9 = t20;

    // 0x14250ac05: imul r9, r8
    r9 = t21;

    // 0x14250ac13: mov r8, r11
    r8 = v4506;

    // 0x14250ac16: xor r8, rdi
    r8 = t22;

    // 0x14250ac19: imul r8, rdi
    r8 = t23;

    // 0x14250ac1d: mov rcx, r8
    rcx = v4577;

    // 0x14250ac20: shr rcx, 0x3c
    rcx = t24;

    // 0x14250ac24: mov rsi, r8
    rsi = v4577;

    // 0x14250ac27: shr rsi, 0x20
    rsi = t25;

    // 0x14250ac2b: shr rsi, cl
    rsi = t26;

    // 0x14250ac2e: xor rsi, r8
    rsi = t27;

    // 0x14250ac31: imul rsi, rdi
    rsi = t28;

    // 0x14250ac35: xor rsi, rdx
    rsi = t29;

    // 0x14250ac42: mov r8, r11
    r8 = v4506;

    // 0x14250ac45: xor r8, rdi
    r8 = t30;

    // 0x14250ac48: imul r8, rdi
    r8 = t31;

    // 0x14250ac4c: mov rcx, r8
    rcx = v4635;

    // 0x14250ac4f: shr rcx, 0x3c
    rcx = t32;

    // 0x14250ac53: mov r10, r8
    r10 = v4635;

    // 0x14250ac56: shr r10, 0x20
    r10 = t33;

    // 0x14250ac5a: shr r10, cl
    r10 = t34;

    // 0x14250ac67: xor rcx, rsi
    rcx = t35;

    // 0x14250ac6a: xor r10, r8
    r10 = t36;

    // 0x14250ac6d: imul r10, rdi
    r10 = t37;

    // 0x14250ac71: xor r10, rdx
    r10 = t38;

    // 0x14250ac7e: xor r8, r10
    r8 = t39;

    // 0x14250ac81: xor r9, rdx
    r9 = t40;

    // 0x14250ac92: add rsi, r9
    rsi = t41;

    // 0x14250ac97: or r8, rcx
    r8 = t42;

    // 0x14250ac9a: sete dil
    rdi = t43;

    // 0x14250aca8: mov r10, r11
    r10 = v4506;

    // 0x14250acab: xor r10, r8
    r10 = t44;

    // 0x14250acae: imul r10, r8
    r10 = t45;

    // 0x14250acb2: mov rcx, r10
    rcx = v4755;

    // 0x14250acb5: shr rcx, 0x3c
    rcx = t46;

    // 0x14250acb9: mov r11, r10
    r11 = v4755;

    // 0x14250acbc: shr r11, 0x20
    r11 = t47;

    // 0x14250acc0: shr r11, cl
    r11 = t48;

    // 0x14250acc3: xor r11, r10
    r11 = t49;

    // 0x14250acc6: imul r11, r8
    r11 = t50;

    // 0x14250acca: xor r11, rdx
    r11 = t51;

    // 0x14250acdf: sete cl
    rcx = t52;

    // 0x14250ace2: and ecx, edi
    rcx = t53;

    // 0x14250ace4: mov rdi, rcx
    rdi = v4817;

    // 0x14250acf8: mov r9, qword ptr [rbp - 0x18]
    r9 = v2955;

    // 0x14250acfc: xor r9, rdx
    r9 = v4837;

    // 0x14250ad03: mov rcx, r9
    rcx = v4848;

    // 0x14250ad0a: mov r8, r9
    r8 = v4848;

    // 0x14250ad1f: imul rsi, rdi
    rsi = t54;

    // 0x14250ad23: sub r8, rsi
    r8 = t55;

    // 0x14250ad30: add rdi, r8
    rdi = t56;

    // 0x14250ad3b: add rdi, rsi
    rdi = v4895;

    // 0x14250ad48: mov r8, r15
    r8 = v4144;

    // 0x14250ad52: mov rcx, r8
    rcx = v4940;

    // 0x14250ad59: mov rdx, r8
    rdx = v4940;

    // 0x14250ad6d: mov r11, r15
    r11 = v4144;

    // 0x14250ad77: mov rcx, r11
    rcx = v4980;

    // 0x14250ad7e: mov rbx, r11
    rbx = v4980;

    // 0x14250adb0: mov r10, r15
    r10 = v4144;

    // 0x14250adba: mov rcx, r10
    rcx = v5058;

    // 0x14250adc1: mov r11, r10
    r11 = v5058;

    // 0x14250ade2: mov r9, qword ptr [rbp - 0x10]
    r9 = v3302;

    // 0x14250adf7: sub r10, rdi
    r10 = t57;

    // 0x14250ae06: mov r13, r10
    r13 = v5148;

    // 0x14250ae1a: mov r10, r15
    r10 = v4144;

    // 0x14250ae24: mov rcx, r10
    rcx = v5174;

    // 0x14250ae2b: mov r11, r10
    r11 = v5174;

    // 0x14250ae35: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3567;

    // 0x14250ae43: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3803;

    // 0x14250ae4e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3704;

    // 0x14250ae52: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3818;

    // 0x14250ae82: mov r10, rcx
    r10 = v5276;

    // 0x14250ae93: mov rsi, r15
    rsi = v4144;

    // 0x14250ae9d: mov rcx, rsi
    rcx = v5307;

    // 0x14250aea4: mov r12, rsi
    r12 = v5307;

    // 0x14250aeb8: mov rax, r12
    rax = v5347;

    // 0x14250aebb: sub rax, rdi
    rax = t58;

    // 0x14250aebe: sub rax, r13
    rax = v5356;

    // 0x14250aecb: add rbx, rax
    rbx = t59;

    // 0x14250aed8: mov r8, r15
    r8 = v4144;

    // 0x14250aee2: mov rcx, r8
    rcx = v5393;

    // 0x14250aee9: mov rdx, r8
    rdx = v5393;

    // 0x14250aefd: mov r14, r15
    r14 = v4144;

    // 0x14250af07: mov rcx, r14
    rcx = v5433;

    // 0x14250af0e: mov rax, r14
    rax = v5433;

    // 0x14250af40: mov r8, r15
    r8 = v4144;

    // 0x14250af4a: mov rcx, r8
    rcx = v5511;

    // 0x14250af51: mov r11, r8
    r11 = v5511;

    // 0x14250af89: mov r8, r15
    r8 = v4144;

    // 0x14250af93: mov rcx, r8
    rcx = v5598;

    // 0x14250af9a: mov r11, r8
    r11 = v5598;

    // 0x14250afc9: mov r9, rsi
    r9 = v5661;

    // 0x14250afe1: mov rcx, r15
    rcx = v5690;

    // 0x14250afe8: mov rsi, r15
    rsi = v5690;

    // 0x14250affc: mov rax, rsi
    rax = v5730;

    // 0x14250afff: sub rax, rdi
    rax = t60;

    // 0x14250b009: sub rax, r13
    rax = v5739;

    // 0x14250b00c: sub rax, rbx
    rax = v5758;

    // 0x14250b019: add r8, rax
    r8 = t61;

    // 0x14250b028: add rax, rdi
    rax = v4921;

    // 0x14250b02b: add rax, r8
    rax = v5801;

    // 0x14250b038: sub r9, rax
    r9 = t62;

    // 0x14250b045: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4040;

    // 0x14250b04c: mov r15, r10
    r15 = v5829;

    // 0x14250b04f: xor r15, r11
    r15 = t63;

    // 0x14250b052: imul r15, r11
    r15 = t64;

    // 0x14250b056: mov rcx, r15
    rcx = v5840;

    // 0x14250b059: shr rcx, 0x3c
    rcx = t65;

    // 0x14250b05d: mov rdx, r15
    rdx = v5840;

    // 0x14250b060: shr rdx, 0x20
    rdx = t66;

    // 0x14250b064: shr rdx, cl
    rdx = t67;

    // 0x14250b067: xor rdx, r15
    rdx = t68;

    // 0x14250b074: mov rax, r10
    rax = v5829;

    // 0x14250b077: xor rax, r13
    rax = t69;

    // 0x14250b07a: imul rax, r13
    rax = t70;

    // 0x14250b07e: mov rcx, rax
    rcx = v5887;

    // 0x14250b081: shr rcx, 0x3c
    rcx = t71;

    // 0x14250b085: mov r15, rax
    r15 = v5887;

    // 0x14250b088: shr r15, 0x20
    r15 = t72;

    // 0x14250b08c: shr r15, cl
    r15 = t73;

    // 0x14250b08f: imul rdx, r11
    rdx = t74;

    // 0x14250b093: xor r15, rax
    r15 = t75;

    // 0x14250b096: imul r15, r13
    r15 = t76;

    // 0x14250b09a: xor r15, rdx
    r15 = t77;

    // 0x14250b0a7: mov r11, r10
    r11 = v5829;

    // 0x14250b0aa: xor r11, rax
    r11 = t78;

    // 0x14250b0ad: imul r11, rax
    r11 = t79;

    // 0x14250b0b1: mov rcx, r11
    rcx = v5949;

    // 0x14250b0b4: shr rcx, 0x3c
    rcx = t80;

    // 0x14250b0b8: mov r13, r11
    r13 = v5949;

    // 0x14250b0bb: shr r13, 0x20
    r13 = t81;

    // 0x14250b0bf: shr r13, cl
    r13 = t82;

    // 0x14250b0cc: xor rcx, r15
    rcx = t83;

    // 0x14250b0cf: xor r13, r11
    r13 = t84;

    // 0x14250b0d2: imul r13, rax
    r13 = t85;

    // 0x14250b0d6: xor r13, rdx
    r13 = t86;

    // 0x14250b0e3: xor r15, r13
    r15 = t87;

    // 0x14250b0e6: or r15, rcx
    r15 = t88;

    // 0x14250b0f3: mov r11, r10
    r11 = v5829;

    // 0x14250b0f6: xor r11, rax
    r11 = t89;

    // 0x14250b0f9: imul r11, rax
    r11 = t90;

    // 0x14250b0fd: mov rcx, r11
    rcx = v6032;

    // 0x14250b100: shr rcx, 0x3c
    rcx = t91;

    // 0x14250b104: mov r13, r11
    r13 = v6032;

    // 0x14250b107: shr r13, 0x20
    r13 = t92;

    // 0x14250b10b: shr r13, cl
    r13 = t93;

    // 0x14250b10e: xor r13, r11
    r13 = t94;

    // 0x14250b111: imul r13, rax
    r13 = t95;

    // 0x14250b115: xor r13, rdx
    r13 = t96;

    // 0x14250b122: xor rax, r13
    rax = t97;

    // 0x14250b125: mov r14, qword ptr [rbp - 0x70]
    r14 = v3448;

    // 0x14250b13e: or rax, r15
    rax = t98;

    // 0x14250b141: sete r11b
    r11 = t99;

    // 0x14250b152: xor r10, rax
    r10 = t100;

    // 0x14250b155: imul r10, rax
    r10 = t101;

    // 0x14250b159: mov rcx, r10
    rcx = v6148;

    // 0x14250b15c: shr rcx, 0x3c
    rcx = t102;

    // 0x14250b160: mov r15, r10
    r15 = v6148;

    // 0x14250b163: shr r15, 0x20
    r15 = t103;

    // 0x14250b167: shr r15, cl
    r15 = t104;

    // 0x14250b16a: xor r15, r10
    r15 = t105;

    // 0x14250b16d: imul r15, rax
    r15 = t106;

    // 0x14250b171: xor r15, rdx
    r15 = t107;

    // 0x14250b174: sub r15, rdi
    r15 = t108;

    // 0x14250b177: sub r15, qword ptr [rbp - 0xa0]
    r15 = v6195;

    // 0x14250b17e: sub r15, rbx
    r15 = v6203;

    // 0x14250b181: sub r15, r8
    r15 = v6211;

    // 0x14250b184: sub r15, r9
    r15 = v6219;

    // 0x14250b191: add rcx, r15
    rcx = t109;

    // 0x14250b194: add rdi, qword ptr [rbp - 0x68]
    rdi = t110;

    // 0x14250b198: add rdi, qword ptr [rbp - 0x28]
    rdi = v6245;

    // 0x14250b19c: add rdi, r8
    rdi = v6253;

    // 0x14250b19f: add rdi, r9
    rdi = v6261;

    // 0x14250b1ac: add rax, rdi
    rax = t111;

    // 0x14250b1b3: add rax, rcx
    rax = v6279;

    // 0x14250b1b6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3140;

    // 0x14250b1c4: mov r8, qword ptr [rbp - 0x110]
    r8 = v3031;

    // 0x14250b1ce: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4014;

    // 0x14250b1d5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4150;

    // 0x14250b1d9: sub rdx, rdi
    rdx = v6317;

    // 0x14250b1dc: mov rcx, qword ptr [rbp - 8]
    rcx = v5276;

    // 0x14250b1e0: or rcx, qword ptr [rbp - 0x18]
    rcx = v5135;

    // 0x14250b1e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5661;

    // 0x14250b1e8: or r8, r14
    r8 = v6310;

    // 0x14250b1eb: or r8, rcx
    r8 = v6340;

    // 0x14250b1ee: imul rdx, r8
    rdx = v6321;

    // 0x14250b1f2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4092;

    // 0x14250b1f9: sub r9, rdi
    r9 = v6358;

    // 0x14250b1fc: add rdi, rdx
    rdi = v6354;

    // 0x14250b1ff: sub r9, rdx
    r9 = t112;

    // 0x14250b202: mov rdx, r11
    rdx = v6132;

    // 0x14250b205: or rdx, r13
    rdx = v6099;

    // 0x14250b20c: add r9, rdi
    r9 = v6368;

    // 0x14250b20f: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x14250b21a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4027;

    // 0x14250b221: mov r9, qword ptr [rbp - 0x60]
    r9 = v4053;

    // 0x14250b225: sub r9, rdi
    r9 = t113;

    // 0x14250b22c: add r9, rdi
    r9 = v6429;

    // 0x14250b233: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3567;

    // 0x14250b23a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4079;

    // 0x14250b241: sub rdi, r9
    rdi = t114;

    // 0x14250b248: add rdi, r9
    rdi = v6466;

    // 0x14250b252: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2831;

    // 0x14250b256: mov r9, qword ptr [rbp - 0x40]
    r9 = v4392;

    // 0x14250b25a: sub r9, rdi
    r9 = v6501;

    // 0x14250b261: add r9, rdi
    r9 = v6499;

    // 0x14250b26b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4105;

    // 0x14250b272: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4165;

    // 0x14250b276: sub r9, rbx
    r9 = v6534;

    // 0x14250b279: imul r9, r8
    r9 = v6538;

    // 0x14250b287: mov r10, qword ptr [rbp - 0x58]
    r10 = v2846;

    // 0x14250b28e: sub rdi, rbx
    rdi = v6554;

    // 0x14250b291: lea r8, [r9 + rbx]
    r8 = v6546;

    // 0x14250b295: sub rdi, r9
    rdi = t115;

    // 0x14250b2a2: add r9, rdi
    r9 = t116;

    // 0x14250b2a9: add r9, r8
    r9 = v6569;

    // 0x14250b2bd: add rdx, qword ptr [rbp - 0x38]
    rdx = t117;

    // 0x14250b2c1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4817;

    // 0x14250b2c8: imul rdx, r13
    rdx = t118;

    // 0x14250b2cc: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4118;

    // 0x14250b2d3: mov rdi, rbx
    rdi = v6628;

    // 0x14250b2d6: mov r9, qword ptr [rbp - 0x68]
    r9 = v4001;

    // 0x14250b2dd: sub rdi, rdx
    rdi = t119;

    // 0x14250b2ea: add r8, rdi
    r8 = t120;

    // 0x14250b2f1: sub rsi, rdx
    rsi = t121;

    // 0x14250b2f4: sub rsi, r8
    rsi = v6664;

    // 0x14250b301: add rcx, rsi
    rcx = t122;

    // 0x14250b304: add rdx, r9
    rdx = t123;

    // 0x14250b307: add rdx, r8
    rdx = v6690;

    // 0x14250b314: add rsi, rdx
    rsi = t124;

    // 0x14250b31b: add rsi, rcx
    rsi = v6708;

    // 0x14250b332: add rcx, qword ptr [rbp - 0x108]
    rcx = t125;

    // 0x14250b339: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4131;

    // 0x14250b340: sub rsi, rcx
    rsi = t126;

    // 0x14250b34d: add rdx, rsi
    rdx = t127;

    // 0x14250b35a: add rsi, rcx
    rsi = t128;

    // 0x14250b35d: mov r10, qword ptr [rbp - 8]
    r10 = v5276;

    // 0x14250b365: add rsi, rdx
    rsi = v6778;

    // 0x14250b374: mov r8, rbx
    r8 = v6628;

    // 0x14250b377: mov rdx, rbx
    rdx = v6628;

    // 0x14250b3be: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4066;

    // 0x14250b3d2: mov rsi, r9
    rsi = v6632;

    // 0x14250b3d8: mov r12, rdx
    r12 = v6930;

    // 0x14250b3ec: add rdx, rcx
    rdx = v6964;

    // 0x14250b400: imul rcx, r13
    rcx = t129;

    // 0x14250b40e: imul rsi, r13
    rsi = t130;

    // 0x14250b41c: add rdx, rsi
    rdx = t131;

    // 0x14250b427: sub rsi, rdx
    rsi = v7003;

    // 0x14250b434: add rdi, rsi
    rdi = t132;

    // 0x14250b43c: sub rsi, rdi
    rsi = v7021;

    // 0x14250b449: add r8, rsi
    r8 = t133;

    // 0x14250b450: sub rsi, r8
    rsi = v7043;

    // 0x14250b45d: add r9, rsi
    r9 = t134;

    // 0x14250b464: sub rsi, r9
    rsi = v7065;

    // 0x14250b471: add r10, rsi
    r10 = t135;

    // 0x14250b479: sub rsi, r10
    rsi = v7087;

    // 0x14250b486: add rbx, rsi
    rbx = t136;

    // 0x14250b48d: add rcx, r12
    rcx = t137;

    // 0x14250b490: add rcx, rdx
    rcx = v7131;

    // 0x14250b493: add rcx, rdi
    rcx = v7139;

    // 0x14250b496: add rcx, r8
    rcx = v7147;

    // 0x14250b499: add rcx, r9
    rcx = v7155;

    // 0x14250b49c: add rcx, r10
    rcx = v7163;

    // 0x14250b49f: add rcx, rbx
    rcx = v7171;

    // 0x14250b4ac: add rdx, rcx
    rdx = t138;

    // 0x14250b4af: add rdx, rax
    rdx = t139;

    // 0x14250b4b2: mov r12, r15
    r12 = v6405;

    // 0x14250b4bc: pop rbp
    rbp = v2057;

    // 0x14199238f: mov rbp, rsp
    rbp = v7220;

    // 0x141992399: mov r10, qword ptr [r12 + 0x198]
    r10 = v6720;

    // 0x1419923ab: xor rax, r10
    rax = t140;

    // 0x1419923b2: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1419923ba: add rsi, rax
    rsi = t141;

    // 0x1419923cc: seta cl
    rcx = t142;

    // 0x1419923da: mov r14, rax
    r14 = v7304;

    // 0x1419923dd: mov rdx, rax
    rdx = v7304;

    // 0x1419923e0: sub r14, rsi
    r14 = t143;

    // 0x1419923ed: add r14, r8
    r14 = t144;

    // 0x1419923f0: imul rcx, r14
    rcx = t145;

    // 0x141992402: add rax, rsi
    rax = t146;

    // 0x141992413: xor rax, r10
    rax = t147;

    // 0x141992427: sub rcx, rax
    rcx = t148;

    // 0x14199242e: mov rax, qword ptr [r12 + 0x170]
    rax = v6593;

    // 0x141992436: add rax, rcx
    rax = t149;

    // 0x14199244f: seta cl
    rcx = t150;

    // 0x141992460: xor rax, r10
    rax = t151;

    // 0x141992463: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141992472: add rax, rcx
    rax = t152;

    // 0x14199247f: add rdx, rax
    rdx = t153;

    // 0x141992482: mov r13, rdx
    r13 = v7496;

    // 0x14199248f: xor rax, r10
    rax = t154;

    // 0x141992492: add rax, rcx
    rax = t155;

    // 0x141992495: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6515;

    // 0x1419924a7: mov r15, rdx
    r15 = v7523;

    // 0x1419924aa: xor r15, r9
    r15 = v7525;

    // 0x1419924b1: mov rcx, r15
    rcx = v7536;

    // 0x1419924b8: mov r11, r15
    r11 = v7536;

    // 0x1419924cc: add rbx, rax
    rbx = t156;

    // 0x1419924d6: mov rdi, rax
    rdi = v7575;

    // 0x1419924d9: sub rdi, rsi
    rdi = t157;

    // 0x1419924dc: add rdi, r8
    rdi = t158;

    // 0x1419924f0: mov r8, rdx
    r8 = v7523;

    // 0x1419924f3: mov r9, rdx
    r9 = v7523;

    // 0x1419924f6: xor r9, rsi
    r9 = v7606;

    // 0x1419924fd: mov rcx, r9
    rcx = v7619;

    // 0x141992504: mov rdx, r9
    rdx = v7619;

    // 0x141992522: mov r9, r8
    r9 = v7608;

    // 0x141992525: xor r9, rsi
    r9 = v7666;

    // 0x14199252c: mov rcx, r9
    rcx = v7677;

    // 0x141992533: mov r15, r9
    r15 = v7677;

    // 0x141992561: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7443;

    // 0x141992565: imul r13, rdx
    r13 = t159;

    // 0x14199256d: imul rbx, rdx
    rbx = t160;

    // 0x141992573: or rsi, rcx
    rsi = v7708;

    // 0x141992583: mov r15, r8
    r15 = v7608;

    // 0x14199258a: xor r15, rsi
    r15 = v7779;

    // 0x141992591: mov rcx, r15
    rcx = v7801;

    // 0x141992598: mov r9, r15
    r9 = v7801;

    // 0x1419925c0: mov rcx, qword ptr [r12]
    rcx = v6291;

    // 0x1419925c8: mov rcx, qword ptr [r12 + 8]
    rcx = v6397;

    // 0x1419925d4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6445;

    // 0x1419925e9: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1419925ee: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1419925fa: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141992602: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6480;

    // 0x141992611: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14199261d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7345;

    // 0x141992621: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7328;

    // 0x141992640: xor rcx, r10
    rcx = t161;

    // 0x141992643: sub rcx, qword ptr [rbp - 0x28]
    rcx = t162;

    // 0x141992647: imul rdi, r9
    rdi = v7587;

    // 0x14199264b: sub r14, rdi
    r14 = t163;

    // 0x14199264e: mov r12, qword ptr [rbp - 0x38]
    r12 = v7291;

    // 0x141992652: imul r14, r12
    r14 = t164;

    // 0x141992656: sub rcx, rdi
    rcx = t165;

    // 0x141992659: sub rcx, r14
    rcx = t166;

    // 0x141992666: add rdx, rcx
    rdx = t167;

    // 0x141992669: add rdi, rsi
    rdi = t168;

    // 0x14199266c: add rdi, r14
    rdi = t169;

    // 0x141992676: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7744;

    // 0x141992685: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7386;

    // 0x141992689: add rcx, qword ptr [rbx + rsi]
    rcx = v8084;

    // 0x14199268d: mov rbx, rsi
    rbx = v8067;

    // 0x141992694: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7443;

    // 0x141992698: imul rdx, rsi
    rdx = t170;

    // 0x1419926ae: xor rdi, r10
    rdi = t171;

    // 0x1419926be: sub r8, rdi
    r8 = t172;

    // 0x1419926c1: lea rcx, [r8 + rax]
    rcx = t173;

    // 0x1419926c9: imul rcx, r9
    rcx = v8153;

    // 0x1419926cd: mov rdx, rbx
    rdx = v8094;

    // 0x1419926d3: add r8, rdx
    r8 = t174;

    // 0x1419926d6: sub r8, rcx
    r8 = t175;

    // 0x1419926d9: add rdi, r15
    rdi = t176;

    // 0x1419926dc: add rdi, rcx
    rdi = t177;

    // 0x1419926df: imul r8, r12
    r8 = t178;

    // 0x1419926e3: mov ecx, r10d
    rcx = t179;

    // 0x1419926e6: xor cl, 0x49
    rcx = t180;

    // 0x1419926e9: add cl, 0x89
    rcx = t181;

    // 0x1419926f6: add rdi, r8
    rdi = t182;

    // 0x141992711: xor rdi, r10
    rdi = t183;

    // 0x14199271e: sub rcx, rdi
    rcx = t184;

    // 0x141992721: add rax, rcx
    rax = t185;

    // 0x141992724: add rcx, rdx
    rcx = t186;

    // 0x141992727: imul rax, r9
    rax = v8292;

    // 0x14199272b: sub rcx, rax
    rcx = t187;

    // 0x14199272e: add rax, rdi
    rax = t188;

    // 0x141992731: imul rcx, r12
    rcx = t189;

    // 0x14199273f: xor rdx, r10
    rdx = t190;

    // 0x141992742: sub rdx, rax
    rdx = t191;

    // 0x141992745: sub rdx, rcx
    rdx = t192;

    // 0x141992752: add rdi, rdx
    rdi = t193;

    // 0x141992755: add rax, r15
    rax = t194;

    // 0x141992758: add rax, rcx
    rax = t195;

    // 0x14199275b: mov r8, rsi
    r8 = v8107;

    // 0x14199275e: imul rdi, rsi
    rdi = t196;

    // 0x141992762: add rax, rdi
    rax = t197;

    // 0x14199276f: xor rcx, r10
    rcx = t198;

    // 0x14199277c: xor rdx, r10
    rdx = t199;

    // 0x14199277f: sub rdx, rcx
    rdx = t200;

    // 0x14199278c: add rsi, rdx
    rsi = t201;

    // 0x14199278f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7465;

    // 0x141992793: add rcx, rdi
    rcx = t202;

    // 0x1419927a0: add rdx, rcx
    rdx = t203;

    // 0x1419927a3: imul rsi, r8
    rsi = t204;

    // 0x1419927a7: mov r14, r8
    r14 = v8383;

    // 0x1419927aa: add rdx, rsi
    rdx = t205;

    // 0x1419927c5: xor rcx, r10
    rcx = t206;

    // 0x1419927c8: mov rsi, rbx
    rsi = v8094;

    // 0x1419927ce: mov rdx, rdi
    rdx = v8433;

    // 0x1419927d1: mov rax, rsi
    rax = v8491;

    // 0x1419927d4: mov rdi, rsi
    rdi = v8491;

    // 0x1419927d7: sub rax, rcx
    rax = t207;

    // 0x1419927da: mov r8, rcx
    r8 = v8482;

    // 0x1419927e7: add rcx, rax
    rcx = t208;

    // 0x141992808: setb al
    rax = t209;

    // 0x14199280e: or al, r14b
    rax = t210;

    // 0x141992811: movzx eax, al
    rax = t211;

    // 0x141992814: imul rcx, rax
    rcx = t212;

    // 0x141992818: add r8, rdx
    r8 = t213;

    // 0x14199281b: mov rsi, rdx
    rsi = v8499;

    // 0x14199281e: add r8, rcx
    r8 = t214;

    // 0x141992832: xor rcx, r10
    rcx = t215;

    // 0x141992835: mov r14, r10
    r14 = v7242;

    // 0x141992838: sub rdi, rcx
    rdi = t216;

    // 0x141992845: add rdx, rdi
    rdx = t217;

    // 0x141992848: imul rdx, rax
    rdx = t218;

    // 0x14199284c: add rcx, rsi
    rcx = t219;

    // 0x14199284f: mov r10, rcx
    r10 = v8632;

    // 0x14199285c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7608;

    // 0x141992860: mov rsi, rdi
    rsi = v8644;

    // 0x141992863: xor rsi, rax
    rsi = v8642;

    // 0x14199286a: mov rcx, rsi
    rcx = v8655;

    // 0x141992871: mov r8, rsi
    r8 = v8655;

    // 0x14199287b: add r10, rdx
    r10 = t220;

    // 0x14199288f: mov rbx, r8
    rbx = v8714;

    // 0x1419928a3: mov r8, r13
    r8 = v7921;

    // 0x1419928a6: xor r8, rsi
    r8 = t221;

    // 0x1419928a9: imul r8, rsi
    r8 = t222;

    // 0x1419928ad: mov rcx, r8
    rcx = v8745;

    // 0x1419928b0: shr rcx, 0x3c
    rcx = t223;

    // 0x1419928b4: mov rdx, r8
    rdx = v8745;

    // 0x1419928b7: shr rdx, 0x20
    rdx = t224;

    // 0x1419928bb: shr rdx, cl
    rdx = t225;

    // 0x1419928c8: mov r11, r13
    r11 = v7921;

    // 0x1419928cb: xor r11, r10
    r11 = t226;

    // 0x1419928ce: imul r11, r10
    r11 = t227;

    // 0x1419928d2: mov rcx, r11
    rcx = v8785;

    // 0x1419928d5: shr rcx, 0x3c
    rcx = t228;

    // 0x1419928d9: mov rax, r11
    rax = v8785;

    // 0x1419928dc: shr rax, 0x20
    rax = t229;

    // 0x1419928e0: shr rax, cl
    rax = t230;

    // 0x1419928e3: xor rdx, r8
    rdx = t231;

    // 0x1419928e6: imul rdx, rsi
    rdx = t232;

    // 0x1419928ea: xor rax, r11
    rax = t233;

    // 0x1419928ed: imul rax, r10
    rax = t234;

    // 0x1419928f1: xor rdx, rax
    rdx = t235;

    // 0x1419928fe: xor rsi, rdx
    rsi = t236;

    // 0x14199290b: mov r8, r13
    r8 = v7921;

    // 0x14199290e: xor r8, rdx
    r8 = t237;

    // 0x141992911: imul r8, rdx
    r8 = t238;

    // 0x141992915: mov rcx, r8
    rcx = v8863;

    // 0x141992918: shr rcx, 0x3c
    rcx = t239;

    // 0x14199291c: mov r10, r8
    r10 = v8863;

    // 0x14199291f: shr r10, 0x20
    r10 = t240;

    // 0x141992923: shr r10, cl
    r10 = t241;

    // 0x141992926: xor r10, r8
    r10 = t242;

    // 0x141992929: imul r10, rdx
    r10 = t243;

    // 0x14199292d: xor r10, rax
    r10 = t244;

    // 0x14199293a: xor rdx, r10
    rdx = t245;

    // 0x14199293d: or rdx, rsi
    rdx = t246;

    // 0x14199294a: xor r13, rsi
    r13 = t247;

    // 0x14199294d: imul r13, rsi
    r13 = t248;

    // 0x141992951: mov rcx, r13
    rcx = v8935;

    // 0x141992954: shr rcx, 0x3c
    rcx = t249;

    // 0x141992958: mov r8, r13
    r8 = v8935;

    // 0x14199295b: shr r8, 0x20
    r8 = t250;

    // 0x14199295f: shr r8, cl
    r8 = t251;

    // 0x141992962: xor r8, r13
    r8 = t252;

    // 0x141992965: imul r8, rsi
    r8 = t253;

    // 0x141992969: xor r8, rax
    r8 = t254;

    // 0x141992976: xor rcx, r8
    rcx = t255;

    // 0x141992983: mov r8, qword ptr [rbp - 0x68]
    r8 = v7923;

    // 0x141992987: imul rax, r8
    rax = t256;

    // 0x1419929a1: or rcx, rdx
    rcx = t257;

    // 0x1419929a4: setne sil
    rsi = t258;

    // 0x1419929a8: mov r9, rsi
    r9 = v9034;

    // 0x1419929b5: mov rsi, r8
    rsi = v8993;

    // 0x1419929b8: mov r10, r8
    r10 = v8993;

    // 0x1419929bb: xor rsi, rdx
    rsi = t259;

    // 0x1419929be: imul rsi, rdx
    rsi = t260;

    // 0x1419929c2: mov rcx, rsi
    rcx = v9051;

    // 0x1419929c5: shr rcx, 0x3c
    rcx = t261;

    // 0x1419929c9: mov r8, rsi
    r8 = v9051;

    // 0x1419929cc: shr r8, 0x20
    r8 = t262;

    // 0x1419929d0: shr r8, cl
    r8 = t263;

    // 0x1419929d3: and r9d, dword ptr [rbp - 0x40]
    r9 = t264;

    // 0x1419929d7: mov rbx, r9
    rbx = v9081;

    // 0x1419929de: xor r8, rsi
    r8 = t265;

    // 0x1419929e1: imul r8, rdx
    r8 = t266;

    // 0x1419929ef: mov r9, r10
    r9 = v9042;

    // 0x1419929f2: mov r11, r10
    r11 = v9042;

    // 0x1419929f5: xor r9, rsi
    r9 = t267;

    // 0x1419929f8: imul r9, rsi
    r9 = t268;

    // 0x1419929fc: mov rcx, r9
    rcx = v9125;

    // 0x1419929ff: shr rcx, 0x3c
    rcx = t269;

    // 0x141992a03: mov rdx, r9
    rdx = v9125;

    // 0x141992a06: shr rdx, 0x20
    rdx = t270;

    // 0x141992a0a: shr rdx, cl
    rdx = t271;

    // 0x141992a0d: xor rdx, r9
    rdx = t272;

    // 0x141992a10: imul rdx, rsi
    rdx = t273;

    // 0x141992a14: xor r8, rdx
    r8 = t274;

    // 0x141992a21: xor rsi, r8
    rsi = t275;

    // 0x141992a2e: xor r10, r9
    r10 = t276;

    // 0x141992a31: imul r10, r9
    r10 = t277;

    // 0x141992a35: mov rcx, r10
    rcx = v9190;

    // 0x141992a38: shr rcx, 0x3c
    rcx = t278;

    // 0x141992a3c: mov r8, r10
    r8 = v9190;

    // 0x141992a3f: shr r8, 0x20
    r8 = t279;

    // 0x141992a43: shr r8, cl
    r8 = t280;

    // 0x141992a46: xor r8, r10
    r8 = t281;

    // 0x141992a49: imul r8, r9
    r8 = t282;

    // 0x141992a4d: xor r8, rdx
    r8 = t283;

    // 0x141992a5a: mov r10, r11
    r10 = v9116;

    // 0x141992a5d: mov r15, r11
    r15 = v9116;

    // 0x141992a60: xor r10, r9
    r10 = t284;

    // 0x141992a63: imul r10, r9
    r10 = t285;

    // 0x141992a67: mov rcx, r10
    rcx = v9250;

    // 0x141992a6a: shr rcx, 0x3c
    rcx = t286;

    // 0x141992a6e: mov r11, r10
    r11 = v9250;

    // 0x141992a71: shr r11, 0x20
    r11 = t287;

    // 0x141992a75: shr r11, cl
    r11 = t288;

    // 0x141992a82: xor rcx, r8
    rcx = t289;

    // 0x141992a85: or rcx, rsi
    rcx = t290;

    // 0x141992a88: xor r11, r10
    r11 = t291;

    // 0x141992a8b: imul r11, r9
    r11 = t292;

    // 0x141992a8f: xor r11, rdx
    r11 = t293;

    // 0x141992a9c: xor r8, r11
    r8 = t294;

    // 0x141992a9f: imul rax, rbx
    rax = t295;

    // 0x141992aa3: mov r13, r14
    r13 = v8608;

    // 0x141992aa6: mov r9d, r13d
    r9 = t296;

    // 0x141992aa9: and r9d, r12d
    r9 = t297;

    // 0x141992aba: sub rsi, rax
    rsi = t298;

    // 0x141992abd: imul rsi, r9
    rsi = t299;

    // 0x141992ac4: or r8, rcx
    r8 = t300;

    // 0x141992ac7: sete r9b
    r9 = t301;

    // 0x141992acb: mov r10, r9
    r10 = v9378;

    // 0x141992ad8: mov r9, r15
    r9 = v9241;

    // 0x141992adb: xor r9, r8
    r9 = t302;

    // 0x141992ade: imul r9, r8
    r9 = t303;

    // 0x141992ae2: mov rcx, r9
    rcx = v9393;

    // 0x141992ae5: shr rcx, 0x3c
    rcx = t304;

    // 0x141992ae9: mov r11, r9
    r11 = v9393;

    // 0x141992aec: shr r11, 0x20
    r11 = t305;

    // 0x141992af0: shr r11, cl
    r11 = t306;

    // 0x141992af3: and r10d, r12d
    r10 = t307;

    // 0x141992afa: xor r11, r9
    r11 = t308;

    // 0x141992afd: imul r11, r8
    r11 = t309;

    // 0x141992b01: xor r11, rdx
    r11 = t310;

    // 0x141992b0b: add rsi, rax
    rsi = t311;

    // 0x141992b0e: mov rax, r11
    rax = v9452;

    // 0x141992b11: sub rax, rsi
    rax = t312;

    // 0x141992b1e: add rdx, rax
    rdx = t313;

    // 0x141992b21: imul rdx, r10
    rdx = t314;

    // 0x141992b25: add rdx, rsi
    rdx = t315;

    // 0x141992b32: mov rax, rdi
    rax = v8644;

    // 0x141992b35: xor rax, r8
    rax = v9510;

    // 0x141992b3c: mov rcx, rax
    rcx = v9521;

    // 0x141992b43: mov rsi, rax
    rsi = v9521;

    // 0x141992b5a: mov r10, rdi
    r10 = v8644;

    // 0x141992b5d: xor r10, r9
    r10 = v9557;

    // 0x141992b64: mov rcx, r10
    rcx = v9568;

    // 0x141992b6b: mov rax, r10
    rax = v9568;

    // 0x141992b8d: mov r9, rdi
    r9 = v8644;

    // 0x141992b90: mov r11, rdi
    r11 = v8644;

    // 0x141992b93: xor r9, r8
    r9 = v9619;

    // 0x141992b9a: mov rcx, r9
    rcx = v9632;

    // 0x141992ba1: mov r10, r9
    r10 = v9632;

    // 0x141992bb8: mov rbx, rcx
    rbx = v9663;

    // 0x141992be0: mov ecx, r13d
    rcx = t316;

    // 0x141992be3: mov dil, byte ptr [rbp - 0x10]
    rdi = t317;

    // 0x141992be7: and cl, dil
    rcx = t318;

    // 0x141992bf4: sub rsi, rdx
    rsi = t319;

    // 0x141992bf7: movzx ecx, cl
    rcx = t320;

    // 0x141992bfe: imul rsi, rcx
    rsi = t321;

    // 0x141992c02: mov rcx, rbx
    rcx = v9670;

    // 0x141992c15: mov r9, r11
    r9 = v9623;

    // 0x141992c18: xor r9, r8
    r9 = v9773;

    // 0x141992c1f: mov rcx, r9
    rcx = v9784;

    // 0x141992c26: mov r10, r9
    r10 = v9784;

    // 0x141992c62: mov r10, r11
    r10 = v9623;

    // 0x141992c65: xor r10, r8
    r10 = v9867;

    // 0x141992c6c: mov rcx, r10
    rcx = v9878;

    // 0x141992c73: mov rdi, r10
    rdi = v9878;

    // 0x141992c8d: sub rdi, rdx
    rdi = t322;

    // 0x141992c90: sub rdi, rsi
    rdi = t323;

    // 0x141992c9d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7908;

    // 0x141992ca4: mov r10, r9
    r10 = v9952;

    // 0x141992cae: mov rcx, r10
    rcx = v9963;

    // 0x141992cb5: mov r11, r10
    r11 = v9963;

    // 0x141992cc9: add rax, rdi
    rax = t324;

    // 0x141992cdd: mov r10, r9
    r10 = v9952;

    // 0x141992ce7: mov rcx, r10
    rcx = v10024;

    // 0x141992cee: mov rdi, r10
    rdi = v10024;

    // 0x141992cf5: shr rdi, cl
    rdi = v10039;

    // 0x141992d19: mov rbx, r9
    rbx = v9952;

    // 0x141992d23: mov rcx, rbx
    rcx = v10091;

    // 0x141992d2a: mov r11, rbx
    r11 = v10091;

    // 0x141992d48: mov rbx, r9
    rbx = v9952;

    // 0x141992d52: mov rcx, rbx
    rcx = v10149;

    // 0x141992d59: mov r14, rbx
    r14 = v10149;

    // 0x141992d95: mov r10d, r13d
    r10 = t325;

    // 0x141992d98: mov r11, qword ptr [rbp - 0x18]
    r11 = v7443;

    // 0x141992d9c: and r10b, r11b
    r10 = t326;

    // 0x141992d9f: lea rbx, [rsi + rax]
    rbx = v9758;

    // 0x141992da3: add rbx, rdx
    rbx = t327;

    // 0x141992db0: sub r12, rbx
    r12 = t328;

    // 0x141992db3: movzx r10d, r10b
    r10 = t329;

    // 0x141992dbb: imul r12, r10
    r12 = t330;

    // 0x141992dcd: mov r10, rcx
    r10 = v10298;

    // 0x141992de1: mov rcx, r9
    rcx = v10316;

    // 0x141992de8: mov r14, r9
    r14 = v10316;

    // 0x141992dfc: mov rcx, r14
    rcx = v10356;

    // 0x141992dff: sub rcx, rdx
    rcx = t331;

    // 0x141992e02: sub rcx, rsi
    rcx = t332;

    // 0x141992e05: sub rcx, rax
    rcx = v10373;

    // 0x141992e08: sub rcx, r12
    rcx = t333;

    // 0x141992e15: add rax, rcx
    rax = t334;

    // 0x141992e18: add rbx, qword ptr [rbp - 0x80]
    rbx = t335;

    // 0x141992e1c: add rbx, r12
    rbx = t336;

    // 0x141992e29: add rcx, rbx
    rcx = t337;

    // 0x141992e2c: mov rbx, r10
    rbx = v10305;

    // 0x141992e33: add rcx, rax
    rcx = v10425;

    // 0x141992e3a: mov r8, qword ptr [rbp - 0x68]
    r8 = v7923;

    // 0x141992e3e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7882;

    // 0x141992e45: sub rdx, r8
    rdx = t338;

    // 0x141992e48: mov r9, qword ptr [rbp - 0x38]
    r9 = v9423;

    // 0x141992e4c: or r9, qword ptr [rbp - 0x40]
    r9 = t339;

    // 0x141992e50: mov r11, qword ptr [rbp - 0x30]
    r11 = v9745;

    // 0x141992e54: or r11, r15
    r11 = v10479;

    // 0x141992e57: or r11, r9
    r11 = t340;

    // 0x141992e5a: or r11, qword ptr [rbp - 0x28]
    r11 = t341;

    // 0x141992e5e: imul rdx, r11
    rdx = t342;

    // 0x141992e62: mov rdi, r13
    rdi = v9326;

    // 0x141992e6c: mov ecx, edi
    rcx = t343;

    // 0x141992e6e: xor cl, 0x52
    rcx = t344;

    // 0x141992e71: add cl, 0x43
    rcx = t345;

    // 0x141992e74: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8071;

    // 0x141992e7b: mov r10, r12
    r10 = v10537;

    // 0x141992e81: add rdx, r8
    rdx = t346;

    // 0x141992e92: sub r10, rdx
    r10 = t347;

    // 0x141992e95: mov r13, qword ptr [rbp - 0x10]
    r13 = v10270;

    // 0x141992e99: imul r10, r13
    r10 = t348;

    // 0x141992e9d: sub rax, rdx
    rax = t347;

    // 0x141992ea0: sub rax, r10
    rax = t349;

    // 0x141992ea3: add r10, rdx
    r10 = t350;

    // 0x141992eaa: mov r15, rbx
    r15 = v10433;

    // 0x141992eb1: add r10, rax
    r10 = v10592;

    // 0x141992eb4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8113;

    // 0x141992eb8: mov rax, rdx
    rax = v10625;

    // 0x141992edd: or rcx, rax
    rcx = v10663;

    // 0x141992ee0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7895;

    // 0x141992ee4: sub rsi, rcx
    rsi = v10686;

    // 0x141992ee7: imul rsi, r11
    rsi = t351;

    // 0x141992eeb: sub rdx, rcx
    rdx = v10625;

    // 0x141992eee: lea rax, [rsi + rcx]
    rax = v10696;

    // 0x141992ef2: sub rdx, rsi
    rdx = t352;

    // 0x141992ef5: mov rcx, r15
    rcx = v10604;

    // 0x141992ef8: or rcx, r13
    rcx = v10570;

    // 0x141992efb: imul rdx, rcx
    rdx = t353;

    // 0x141992eff: mov rsi, rcx
    rsi = v10720;

    // 0x141992f06: add rdx, rax
    rdx = t354;

    // 0x141992f0d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9847;

    // 0x141992f1b: mov eax, edi
    rax = t355;

    // 0x141992f1d: not al
    rax = t356;

    // 0x141992f1f: mov dl, byte ptr [rbp - 1]
    rdx = t357;

    // 0x141992f22: or al, dl
    rax = t358;

    // 0x141992f38: imul r15, r8
    r15 = t359;

    // 0x141992f3c: or cl, dl
    rcx = t360;

    // 0x141992f3e: and cl, al
    rcx = t361;

    // 0x141992f40: movzx eax, cl
    rax = t362;

    // 0x141992f43: or rax, rsi
    rax = t363;

    // 0x141992f46: imul r15, rax
    r15 = t364;

    // 0x141992f4a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8995;

    // 0x141992f51: add r15, rcx
    r15 = t365;

    // 0x141992f54: mov rax, qword ptr [rbp - 0x70]
    rax = v7951;

    // 0x141992f58: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7938;

    // 0x141992f5f: sub rdx, rax
    rdx = t366;

    // 0x141992f62: imul rdx, r11
    rdx = t367;

    // 0x141992f66: add rdx, rax
    rdx = t368;

    // 0x141992f69: mov rsi, r12
    rsi = v10537;

    // 0x141992f6c: mov rax, r12
    rax = v10537;

    // 0x141992f8b: and r8, r12
    r8 = v10888;

    // 0x141992f9b: mov rax, rsi
    rax = v10864;

    // 0x141992fa4: mov rsi, rax
    rsi = v10924;

    // 0x141992fb4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8580;

    // 0x141992fbb: mov r8, rcx
    r8 = v10830;

    // 0x141992fce: or r13, rsi
    r13 = v10939;

    // 0x141992fdf: sub r13, rdx
    r13 = t369;

    // 0x141992fe2: imul r13, qword ptr [rbp - 0x10]
    r13 = t370;

    // 0x141992fe7: sub rbx, rdx
    rbx = t369;

    // 0x141992fea: add rdx, r13
    rdx = t371;

    // 0x141992fed: sub rbx, r13
    rbx = t372;

    // 0x141992ff5: add rbx, rdx
    rbx = v11009;

    // 0x141992ff8: mov rax, qword ptr [rbp - 0x50]
    rax = v7608;

    // 0x141992ffc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8234;

    // 0x141993003: sub rax, rcx
    rax = v11037;

    // 0x141993006: or r9, qword ptr [rbp - 0x28]
    r9 = t373;

    // 0x14199300e: add r9, rcx
    r9 = v11039;

    // 0x141993011: movzx esi, r8b
    rsi = t374;

    // 0x14199301f: mov r13, rsi
    r13 = v11070;

    // 0x141993022: xor r13, r8
    r13 = t375;

    // 0x141993025: imul r13, r8
    r13 = t376;

    // 0x141993029: mov rcx, r13
    rcx = v11083;

    // 0x14199302c: shr rcx, 0x3c
    rcx = t377;

    // 0x141993030: mov rax, r13
    rax = v11083;

    // 0x141993033: shr rax, 0x20
    rax = t378;

    // 0x141993037: shr rax, cl
    rax = t379;

    // 0x141993044: mov rdx, rsi
    rdx = v11070;

    // 0x141993047: xor rdx, rdi
    rdx = t380;

    // 0x14199304a: imul rdx, rdi
    rdx = t381;

    // 0x14199304e: mov rcx, rdx
    rcx = v11123;

    // 0x141993051: shr rcx, 0x3c
    rcx = t382;

    // 0x141993055: mov r12, rdx
    r12 = v11123;

    // 0x141993058: shr r12, 0x20
    r12 = t383;

    // 0x14199305c: shr r12, cl
    r12 = t384;

    // 0x14199305f: xor rax, r13
    rax = t385;

    // 0x141993062: imul rax, r8
    rax = t386;

    // 0x141993066: xor r12, rdx
    r12 = t387;

    // 0x141993069: imul r12, rdi
    r12 = t388;

    // 0x14199306d: xor r12, rax
    r12 = t389;

    // 0x14199307a: xor rdx, r12
    rdx = t390;

    // 0x141993087: mov r8, rsi
    r8 = v11070;

    // 0x14199308a: xor r8, rdi
    r8 = t391;

    // 0x14199308d: imul r8, rdi
    r8 = t392;

    // 0x141993091: mov rcx, r8
    rcx = v11201;

    // 0x141993094: shr rcx, 0x3c
    rcx = t393;

    // 0x141993098: mov r12, r8
    r12 = v11201;

    // 0x14199309b: shr r12, 0x20
    r12 = t394;

    // 0x14199309f: shr r12, cl
    r12 = t395;

    // 0x1419930a2: xor r12, r8
    r12 = t396;

    // 0x1419930a5: imul r12, rdi
    r12 = t397;

    // 0x1419930a9: xor r12, rax
    r12 = t398;

    // 0x1419930b6: xor r8, r12
    r8 = t399;

    // 0x1419930b9: or r8, rdx
    r8 = t400;

    // 0x1419930c6: xor rsi, rdx
    rsi = t401;

    // 0x1419930c9: imul rsi, rdx
    rsi = t402;

    // 0x1419930cd: mov rcx, rsi
    rcx = v11273;

    // 0x1419930d0: shr rcx, 0x3c
    rcx = t403;

    // 0x1419930d4: mov rdi, rsi
    rdi = v11273;

    // 0x1419930d7: shr rdi, 0x20
    rdi = t404;

    // 0x1419930db: shr rdi, cl
    rdi = t405;

    // 0x1419930de: xor rdi, rsi
    rdi = t406;

    // 0x1419930e1: imul rdi, rdx
    rdi = t407;

    // 0x1419930e5: xor rdi, rax
    rdi = t408;

    // 0x1419930f2: xor rax, rdi
    rax = t409;

    // 0x1419930f7: or rax, r8
    rax = t410;

    // 0x141993104: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8684;

    // 0x14199310b: mov cl, byte ptr [rax + rcx]
    rcx = t411;

    // 0x14199310e: mov r12, qword ptr [rbp - 0x100]
    r12 = v7205;

    // 0x141993115: mov rax, qword ptr [rbp - 0x18]
    rax = v10439;

    // 0x141993122: mov rax, qword ptr [rbp - 0x20]
    rax = v10744;

    // 0x14199313b: sete dil
    rdi = t412;

    // 0x14199313f: mov rax, qword ptr [rbp - 0x50]
    rax = v7608;

    // 0x141993149: or rdi, rax
    rdi = v11410;

    // 0x141993156: xor rax, qword ptr [rbp - 0x88]
    rax = t413;

    // 0x141993167: imul rdx, rdi
    rdx = t414;

    // 0x14199316b: sub rdx, r9
    rdx = v11439;

    // 0x14199316e: mov r13, qword ptr [rbp - 0x30]
    r13 = v9745;

    // 0x141993172: imul rdx, r13
    rdx = t415;

    // 0x141993176: sub rdi, r9
    rdi = v11421;

    // 0x141993179: sub rax, r9
    rax = v11430;

    // 0x14199317c: lea rsi, [r9 + rdx]
    rsi = v11453;

    // 0x141993180: sub rdi, rdx
    rdi = t416;

    // 0x141993183: sub rax, rdx
    rax = t417;

    // 0x141993186: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9909;

    // 0x141993191: add rsi, rdi
    rsi = v11473;

    // 0x141993194: sub rax, rdi
    rax = v11483;

    // 0x1419931a1: add rdx, rax
    rdx = t418;

    // 0x1419931a4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10720;

    // 0x1419931a8: imul rdx, rdi
    rdx = t419;

    // 0x1419931ac: add rdx, rsi
    rdx = t420;

    // 0x1419931b7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7951;

    // 0x1419931bb: mov rax, rdx
    rax = v11548;

    // 0x1419931be: mov al, cl
    rax = t421;

    // 0x1419931ca: imul rcx, rax
    rcx = t422;

    // 0x1419931ce: sub rcx, rdx
    rcx = t423;

    // 0x1419931d1: imul rcx, r13
    rcx = t424;

    // 0x1419931d5: sub rax, rdx
    rax = t425;

    // 0x1419931d8: sub rax, rcx
    rax = t426;

    // 0x1419931df: add rax, rcx
    rax = v11568;

    // 0x1419931ec: imul rcx, rdx
    rcx = t427;

    // 0x1419931f0: add rdx, rax
    rdx = t428;

    // 0x1419931f3: sub rcx, rax
    rcx = t429;

    // 0x1419931f6: neg rax
    rax = t430;

    // 0x1419931f9: mov r10, qword ptr [rbp - 0x10]
    r10 = v10270;

    // 0x1419931fd: imul rax, r10
    rax = t431;

    // 0x141993201: add rdx, rax
    rdx = t432;

    // 0x141993204: sub rcx, rax
    rcx = t433;

    // 0x141993207: mov r15, qword ptr [rbp - 0x60]
    r15 = v10433;

    // 0x14199320f: add rcx, rdx
    rcx = v11636;

    // 0x14199321a: imul r11, qword ptr [rbp - 0x108]
    r11 = t434;

    // 0x141993222: mov rax, qword ptr [rbp - 0x58]
    rax = v8086;

    // 0x141993226: sub rax, r11
    rax = t435;

    // 0x141993229: imul rax, rdi
    rax = t436;

    // 0x14199322d: mov rcx, rax
    rcx = v11691;

    // 0x141993230: add r11, qword ptr [rbp - 0x110]
    r11 = t437;

    // 0x141993241: add rax, r11
    rax = t438;

    // 0x141993244: add rax, rcx
    rax = t439;

    // 0x141993259: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8714;

    // 0x141993263: mov r8, qword ptr [rbp - 0x40]
    r8 = v9332;

    // 0x141993267: imul rax, r8
    rax = t440;

    // 0x14199326b: add rax, rcx
    rax = t441;

    // 0x14199326e: mov rcx, rax
    rcx = v11752;

    // 0x141993271: neg rcx
    rcx = t442;

    // 0x141993274: mov rdx, rcx
    rdx = v11762;

    // 0x141993277: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7869;

    // 0x14199327b: sub rdx, rdi
    rdx = t443;

    // 0x141993288: add rsi, rdx
    rsi = t444;

    // 0x14199328b: mov r9, qword ptr [rbp - 0x38]
    r9 = v9423;

    // 0x14199328f: imul rsi, r9
    rsi = t445;

    // 0x141993293: sub rcx, rsi
    rcx = t446;

    // 0x1419932a0: add rdx, rcx
    rdx = t447;

    // 0x1419932a3: imul rdx, r13
    rdx = t448;

    // 0x1419932a7: sub r14, rax
    r14 = t449;

    // 0x1419932aa: sub r14, rsi
    r14 = t450;

    // 0x1419932ad: sub r14, rdx
    r14 = t451;

    // 0x1419932ba: add rcx, r14
    rcx = t452;

    // 0x1419932bd: add rax, rdi
    rax = t453;

    // 0x1419932c0: add rax, rsi
    rax = t454;

    // 0x1419932c3: add rax, rdx
    rax = t455;

    // 0x1419932d0: add rdx, rax
    rdx = t456;

    // 0x1419932d7: add rdx, rcx
    rdx = v11880;

    // 0x1419932ec: add rax, rdi
    rax = t457;

    // 0x1419932ef: add rax, qword ptr [rbp - 0xd0]
    rax = t458;

    // 0x141993308: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9081;

    // 0x14199330c: imul rax, rcx
    rax = t459;

    // 0x14199331a: imul rdx, rcx
    rdx = t460;

    // 0x141993328: add rcx, rdx
    rcx = t461;

    // 0x14199332b: imul rcx, r8
    rcx = t462;

    // 0x14199332f: sub rdx, rcx
    rdx = t463;

    // 0x14199333c: add rsi, rdx
    rsi = t464;

    // 0x14199333f: imul rsi, r9
    rsi = t465;

    // 0x141993343: sub rdx, rsi
    rdx = t466;

    // 0x141993350: add rdi, rdx
    rdi = t467;

    // 0x141993353: imul rdi, r13
    rdi = t468;

    // 0x141993357: sub rdx, rdi
    rdx = t469;

    // 0x141993364: add r8, rdx
    r8 = t470;

    // 0x14199336b: sub rdx, r8
    rdx = v12012;

    // 0x141993378: add r9, rdx
    r9 = t471;

    // 0x14199337b: imul r9, r10
    r9 = t472;

    // 0x14199337f: sub rdx, r9
    rdx = t473;

    // 0x14199338c: add r10, rdx
    r10 = t474;

    // 0x141993393: add rax, qword ptr [rbp - 0x78]
    rax = t475;

    // 0x141993397: add rax, rcx
    rax = t476;

    // 0x14199339a: add rax, rsi
    rax = t477;

    // 0x14199339d: add rax, rdi
    rax = t478;

    // 0x1419933a0: add rax, r8
    rax = v12102;

    // 0x1419933a3: add rax, r9
    rax = t479;

    // 0x1419933a6: add rax, r10
    rax = v12118;

    // 0x1419933b3: add rcx, rax
    rcx = t480;

    // 0x1419933b6: add rcx, qword ptr [rbp - 0x18]
    rcx = t481;

    // 0x1419933c1: pop rbp
    rbp = v7215;

    // 0x140416fc3: mov rsp, r12
    rsp = v11349;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10617;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11375;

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
    rsi = v10832;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11029;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11529;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11658;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11715;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12184;

    // 0x14014ff7b: mov rax, rcx
    rax = v12178;

    // 0x14014ff88: mov r10, rsi
    r10 = v12312;

    // 0x14014ff8b: imul r10, r8
    r10 = t482;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12320;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t483;

    // 0x14014ff96: mov rcx, r10
    rcx = v12320;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t484;

    // 0x14014ff9d: shr rbx, cl
    rbx = t485;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12234;

    // 0x14014ffa3: xor rbx, r10
    rbx = t486;

    // 0x14014ffa6: imul rbx, r8
    rbx = t487;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t488;

    // 0x14014ffad: shl rax, 0x30
    rax = t489;

    // 0x14014ffb1: or rax, r9
    rax = t490;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t491;

    // 0x14014ffc9: neg rcx
    rcx = t492;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t493;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t494;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t495;

    // 0x14014fff8: imul rdx, rbx
    rdx = t496;

    // 0x140150003: sub r9, rdx
    r9 = t497;

    // 0x140150006: mov rdx, rax
    rdx = v12376;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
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
    *(uint8_t*)0x7fff001fee77 = t505;
    *(uint8_t*)0x7fff001fee76 = t506;
    *(uint8_t*)0x7fff001fee75 = t507;
    *(uint8_t*)0x7fff001fee74 = t508;
    *(uint8_t*)0x7fff001fee73 = t509;
    *(uint8_t*)0x7fff001fee72 = t510;
    *(uint8_t*)0x7fff001fee71 = t511;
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
    *(uint8_t*)0x7fff001fee97 = t512;
    *(uint8_t*)0x7fff001fee96 = t513;
    *(uint8_t*)0x7fff001fee95 = t514;
    *(uint8_t*)0x7fff001fee94 = t515;
    *(uint8_t*)0x7fff001fee93 = t516;
    *(uint8_t*)0x7fff001fee92 = t517;
    *(uint8_t*)0x7fff001fee91 = t518;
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
    *(uint8_t*)0x7fff001feecf = t519;
    *(uint8_t*)0x7fff001feece = t520;
    *(uint8_t*)0x7fff001feecd = t521;
    *(uint8_t*)0x7fff001feecc = t522;
    *(uint8_t*)0x7fff001feecb = t523;
    *(uint8_t*)0x7fff001feeca = t524;
    *(uint8_t*)0x7fff001feec9 = t525;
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
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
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
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t540;
    *(uint8_t*)0x7fff001fef3e = t541;
    *(uint8_t*)0x7fff001fef3d = t542;
    *(uint8_t*)0x7fff001fef3c = t543;
    *(uint8_t*)0x7fff001fef3b = t544;
    *(uint8_t*)0x7fff001fef3a = t545;
    *(uint8_t*)0x7fff001fef39 = t546;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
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
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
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
    *(uint8_t*)0x7fff001fef97 = t561;
    *(uint8_t*)0x7fff001fef96 = t562;
    *(uint8_t*)0x7fff001fef95 = t563;
    *(uint8_t*)0x7fff001fef94 = t564;
    *(uint8_t*)0x7fff001fef93 = t565;
    *(uint8_t*)0x7fff001fef92 = t566;
    *(uint8_t*)0x7fff001fef91 = t567;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t568;
    *(uint8_t*)0x7fff001fef9e = t569;
    *(uint8_t*)0x7fff001fef9d = t570;
    *(uint8_t*)0x7fff001fef9c = t571;
    *(uint8_t*)0x7fff001fef9b = t572;
    *(uint8_t*)0x7fff001fef9a = t573;
    *(uint8_t*)0x7fff001fef99 = t574;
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
    *(uint8_t*)0x7fff001fefb7 = t575;
    *(uint8_t*)0x7fff001fefb6 = t576;
    *(uint8_t*)0x7fff001fefb5 = t577;
    *(uint8_t*)0x7fff001fefb4 = t578;
    *(uint8_t*)0x7fff001fefb3 = t579;
    *(uint8_t*)0x7fff001fefb2 = t580;
    *(uint8_t*)0x7fff001fefb1 = t581;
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

    // 0x1403d6908: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14294c2ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14294c2fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14294c30c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14294c31e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14294c333: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14250a671: push rbp
    *(uint8_t*)0x7fff001fee37 = t554;
    *(uint8_t*)0x7fff001fee36 = t555;
    *(uint8_t*)0x7fff001fee35 = t556;
    *(uint8_t*)0x7fff001fee34 = t557;
    *(uint8_t*)0x7fff001fee33 = t558;
    *(uint8_t*)0x7fff001fee32 = t559;
    *(uint8_t*)0x7fff001fee31 = t560;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14250a684: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x14250a6b2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t582;
    *(uint8_t*)0x7fff001fed2e = t583;
    *(uint8_t*)0x7fff001fed2d = t584;
    *(uint8_t*)0x7fff001fed2c = t585;
    *(uint8_t*)0x7fff001fed2b = t586;
    *(uint8_t*)0x7fff001fed2a = t587;
    *(uint8_t*)0x7fff001fed29 = t588;
    *(uint64_t*)0x7fff001fed28 = v2844;

    // 0x14250a741: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3031;

    // 0x14250a752: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x14250a77b: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3004;

    // 0x14250a792: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3140;

    // 0x14250a7dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b830c00b29afe7;

    // 0x14250a7e4: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3244;

    // 0x14250a7f9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3268;

    // 0x14250a80c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc19789fef10096a8;

    // 0x14250a813: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3302;

    // 0x14250a84e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3366;

    // 0x14250a859: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3283;

    // 0x14250a86d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3416;

    // 0x14250a87e: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x75ddcd5578efffac;

    // 0x14250a8a3: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14250a90b: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3567;

    // 0x14250a942: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x14250a950: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3653;

    // 0x14250a969: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3704;

    // 0x14250a9a6: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3448;

    // 0x14250a9ae: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3788;

    // 0x14250a9b6: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3803;

    // 0x14250a9c1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3818;

    // 0x14250aa41: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250aa48: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x2ecdb7f7;

    // 0x14250aa52: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v4001;

    // 0x14250aa5a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t589;
    *(uint8_t*)0x7fff001fed76 = t590;
    *(uint8_t*)0x7fff001fed75 = t591;
    *(uint8_t*)0x7fff001fed74 = t592;
    *(uint8_t*)0x7fff001fed73 = t593;
    *(uint8_t*)0x7fff001fed72 = t594;
    *(uint8_t*)0x7fff001fed71 = t595;
    *(uint64_t*)0x7fff001fed70 = v4014;

    // 0x14250aa65: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t596;
    *(uint8_t*)0x7fff001fed66 = t597;
    *(uint8_t*)0x7fff001fed65 = t598;
    *(uint8_t*)0x7fff001fed64 = t599;
    *(uint8_t*)0x7fff001fed63 = t600;
    *(uint8_t*)0x7fff001fed62 = t601;
    *(uint8_t*)0x7fff001fed61 = t602;
    *(uint64_t*)0x7fff001fed60 = v4027;

    // 0x14250aa70: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t603;
    *(uint8_t*)0x7fff001fed7e = t604;
    *(uint8_t*)0x7fff001fed7d = t605;
    *(uint8_t*)0x7fff001fed7c = t606;
    *(uint8_t*)0x7fff001fed7b = t607;
    *(uint8_t*)0x7fff001fed7a = t608;
    *(uint8_t*)0x7fff001fed79 = t609;
    *(uint64_t*)0x7fff001fed78 = v4040;

    // 0x14250aa7e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t610;
    *(uint8_t*)0x7fff001fedd6 = t611;
    *(uint8_t*)0x7fff001fedd5 = t612;
    *(uint8_t*)0x7fff001fedd4 = t613;
    *(uint8_t*)0x7fff001fedd3 = t614;
    *(uint8_t*)0x7fff001fedd2 = t615;
    *(uint8_t*)0x7fff001fedd1 = t616;
    *(uint64_t*)0x7fff001fedd0 = v4053;

    // 0x14250aa89: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4066;

    // 0x14250aa94: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t617;
    *(uint8_t*)0x7fff001fed5e = t618;
    *(uint8_t*)0x7fff001fed5d = t619;
    *(uint8_t*)0x7fff001fed5c = t620;
    *(uint8_t*)0x7fff001fed5b = t621;
    *(uint8_t*)0x7fff001fed5a = t622;
    *(uint8_t*)0x7fff001fed59 = t623;
    *(uint64_t*)0x7fff001fed58 = v4079;

    // 0x14250aaa2: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t624;
    *(uint8_t*)0x7fff001fed6e = t625;
    *(uint8_t*)0x7fff001fed6d = t626;
    *(uint8_t*)0x7fff001fed6c = t627;
    *(uint8_t*)0x7fff001fed6b = t628;
    *(uint8_t*)0x7fff001fed6a = t629;
    *(uint8_t*)0x7fff001fed69 = t630;
    *(uint64_t*)0x7fff001fed68 = v4092;

    // 0x14250aab0: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t631;
    *(uint8_t*)0x7fff001fed56 = t632;
    *(uint8_t*)0x7fff001fed55 = t633;
    *(uint8_t*)0x7fff001fed54 = t634;
    *(uint8_t*)0x7fff001fed53 = t635;
    *(uint8_t*)0x7fff001fed52 = t636;
    *(uint8_t*)0x7fff001fed51 = t637;
    *(uint64_t*)0x7fff001fed50 = v4105;

    // 0x14250aabe: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v4118;

    // 0x14250aacc: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v4131;

    // 0x14250aae6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4150;

    // 0x14250aaf2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4165;

    // 0x14250ab07: mov qword ptr [r11 + rdx], r10
    *(uint8_t*)0x7fff001fed9f = t638;
    *(uint8_t*)0x7fff001fed9e = t639;
    *(uint8_t*)0x7fff001fed9d = t640;
    *(uint8_t*)0x7fff001fed9c = t641;
    *(uint8_t*)0x7fff001fed9b = t642;
    *(uint8_t*)0x7fff001fed9a = t643;
    *(uint8_t*)0x7fff001fed99 = t644;
    *(uint64_t*)0x7fff001fed98 = v3521;

    // 0x14250ab39: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ab43: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250ab54: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x8eb39e4;

    // 0x14250ab7a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4392;

    // 0x14250ac84: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t645;
    *(uint8_t*)0x7fff001fedfe = t646;
    *(uint8_t*)0x7fff001fedfd = t647;
    *(uint8_t*)0x7fff001fedfc = t648;
    *(uint8_t*)0x7fff001fedfb = t649;
    *(uint8_t*)0x7fff001fedfa = t650;
    *(uint8_t*)0x7fff001fedf9 = t651;
    *(uint64_t*)0x7fff001fedf8 = v4700;

    // 0x14250acd7: cmp r11, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x14250ace2: and ecx, edi
    *(bytes<0>*)<sym> = t653;

    // 0x14250ace7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t654;
    *(uint8_t*)0x7fff001fed86 = t655;
    *(uint8_t*)0x7fff001fed85 = t656;
    *(uint8_t*)0x7fff001fed84 = t657;
    *(uint8_t*)0x7fff001fed83 = t658;
    *(uint8_t*)0x7fff001fed82 = t659;
    *(uint8_t*)0x7fff001fed81 = t660;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x14250adfe: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x14250ae4a: mov qword ptr [r14 + rbx], rcx
    *(uint64_t*)0x7fff001fed98 = v5203;

    // 0x14250ae56: mov qword ptr [rbx + rcx], rax
    *(uint64_t*)0x7fff001fed18 = v4452;

    // 0x14250ae71: cmp r11, rax
    *(bytes<0>*)<sym> = 0x547a816ca882bc7;

    // 0x14250ae85: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5276;

    // 0x14250afb8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe4b61b79c4685435;

    // 0x14250afcc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5661;

    // 0x14250b002: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5152;

    // 0x14250b024: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5788;

    // 0x14250b137: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v6099;

    // 0x14250b213: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t661;
    *(uint8_t*)0x7fff001fee46 = t662;
    *(uint8_t*)0x7fff001fee45 = t663;
    *(uint8_t*)0x7fff001fee44 = t664;
    *(uint8_t*)0x7fff001fee43 = t665;
    *(uint8_t*)0x7fff001fee42 = t666;
    *(uint8_t*)0x7fff001fee41 = t667;
    *(uint64_t*)0x7fff001fee40 = v6291;

    // 0x14250b216: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t668;
    *(uint8_t*)0x7fff001fee4e = t669;
    *(uint8_t*)0x7fff001fee4d = t670;
    *(uint8_t*)0x7fff001fee4c = t671;
    *(uint8_t*)0x7fff001fee4b = t672;
    *(uint8_t*)0x7fff001fee4a = t673;
    *(uint8_t*)0x7fff001fee49 = t674;
    *(uint64_t*)0x7fff001fee48 = v6397;

    // 0x14250b22f: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t675;
    *(uint8_t*)0x7fff001fee76 = t676;
    *(uint8_t*)0x7fff001fee75 = t677;
    *(uint8_t*)0x7fff001fee74 = t678;
    *(uint8_t*)0x7fff001fee73 = t679;
    *(uint8_t*)0x7fff001fee72 = t680;
    *(uint8_t*)0x7fff001fee71 = t681;
    *(uint64_t*)0x7fff001fee70 = v6445;

    // 0x14250b24b: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t682;
    *(uint8_t*)0x7fff001fef2e = t683;
    *(uint8_t*)0x7fff001fef2d = t684;
    *(uint8_t*)0x7fff001fef2c = t685;
    *(uint8_t*)0x7fff001fef2b = t686;
    *(uint8_t*)0x7fff001fef2a = t687;
    *(uint8_t*)0x7fff001fef29 = t688;
    *(uint64_t*)0x7fff001fef28 = v6480;

    // 0x14250b264: mov qword ptr [r15 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v6515;

    // 0x14250b2ac: mov qword ptr [r15 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v6593;

    // 0x14250b31e: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t696;
    *(uint8_t*)0x7fff001fefde = t697;
    *(uint8_t*)0x7fff001fefdd = t698;
    *(uint8_t*)0x7fff001fefdc = t699;
    *(uint8_t*)0x7fff001fefdb = t700;
    *(uint8_t*)0x7fff001fefda = t701;
    *(uint8_t*)0x7fff001fefd9 = t702;
    *(uint64_t*)0x7fff001fefd8 = v6720;

    // 0x14250b368: mov qword ptr [r15 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t703;
    *(uint8_t*)0x7fff001fefe6 = t704;
    *(uint8_t*)0x7fff001fefe5 = t705;
    *(uint8_t*)0x7fff001fefe4 = t706;
    *(uint8_t*)0x7fff001fefe3 = t707;
    *(uint8_t*)0x7fff001fefe2 = t708;
    *(uint8_t*)0x7fff001fefe1 = t709;
    *(uint64_t*)0x7fff001fefe0 = v6792;

    // 0x14250b39f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x254803d76;

    // 0x14250b3a9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x100;

    // 0x14250b3b7: mov qword ptr [r15 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v6912;

    // 0x14250b3ef: mov qword ptr [r15 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v6976;

    // 0x14199238e: push rbp
    *(uint8_t*)0x7fff001fee37 = t710;
    *(uint8_t*)0x7fff001fee36 = t711;
    *(uint8_t*)0x7fff001fee35 = t712;
    *(uint8_t*)0x7fff001fee34 = t713;
    *(uint8_t*)0x7fff001fee33 = t714;
    *(uint8_t*)0x7fff001fee32 = t715;
    *(uint8_t*)0x7fff001fee31 = t716;
    *(uint64_t*)0x7fff001fee30 = v7215;

    // 0x1419923ae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t717;
    *(uint8_t*)0x7fff001fee0e = t718;
    *(uint8_t*)0x7fff001fee0d = t719;
    *(uint8_t*)0x7fff001fee0c = t720;
    *(uint8_t*)0x7fff001fee0b = t721;
    *(uint8_t*)0x7fff001fee0a = t722;
    *(uint8_t*)0x7fff001fee09 = t723;
    *(uint64_t*)0x7fff001fee08 = v7246;

    // 0x1419923c9: cmp r10, rax
    *(bytes<0>*)<sym> = t724;

    // 0x1419923cf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7291;

    // 0x1419923f4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t725;
    *(uint8_t*)0x7fff001fee16 = t726;
    *(uint8_t*)0x7fff001fee15 = t727;
    *(uint8_t*)0x7fff001fee14 = t728;
    *(uint8_t*)0x7fff001fee13 = t729;
    *(uint8_t*)0x7fff001fee12 = t730;
    *(uint8_t*)0x7fff001fee11 = t731;
    *(uint64_t*)0x7fff001fee10 = v7328;

    // 0x141992405: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t732;
    *(uint8_t*)0x7fff001fee26 = t733;
    *(uint8_t*)0x7fff001fee25 = t734;
    *(uint8_t*)0x7fff001fee24 = t735;
    *(uint8_t*)0x7fff001fee23 = t736;
    *(uint8_t*)0x7fff001fee22 = t737;
    *(uint8_t*)0x7fff001fee21 = t738;
    *(uint64_t*)0x7fff001fee20 = v7345;

    // 0x141992416: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t739;
    *(uint8_t*)0x7fff001fed26 = t740;
    *(uint8_t*)0x7fff001fed25 = t741;
    *(uint8_t*)0x7fff001fed24 = t742;
    *(uint8_t*)0x7fff001fed23 = t743;
    *(uint8_t*)0x7fff001fed22 = t744;
    *(uint8_t*)0x7fff001fed21 = t745;
    *(uint64_t*)0x7fff001fed20 = v7366;

    // 0x14199242a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t746;
    *(uint8_t*)0x7fff001fedde = t747;
    *(uint8_t*)0x7fff001feddd = t748;
    *(uint8_t*)0x7fff001feddc = t749;
    *(uint8_t*)0x7fff001feddb = t750;
    *(uint8_t*)0x7fff001fedda = t751;
    *(uint8_t*)0x7fff001fedd9 = t752;
    *(uint64_t*)0x7fff001fedd8 = v7386;

    // 0x141992439: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t753;
    *(uint8_t*)0x7fff001fed2e = t754;
    *(uint8_t*)0x7fff001fed2d = t755;
    *(uint8_t*)0x7fff001fed2c = t756;
    *(uint8_t*)0x7fff001fed2b = t757;
    *(uint8_t*)0x7fff001fed2a = t758;
    *(uint8_t*)0x7fff001fed29 = t759;
    *(uint64_t*)0x7fff001fed28 = v7407;

    // 0x14199244c: cmp r10, rax
    *(bytes<0>*)<sym> = t760;

    // 0x141992452: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7443;

    // 0x14199246b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v7465;

    // 0x141992569: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t761;
    *(uint8_t*)0x7fff001fee06 = t762;
    *(uint8_t*)0x7fff001fee05 = t763;
    *(uint8_t*)0x7fff001fee04 = t764;
    *(uint8_t*)0x7fff001fee03 = t765;
    *(uint8_t*)0x7fff001fee02 = t766;
    *(uint8_t*)0x7fff001fee01 = t767;
    *(uint64_t*)0x7fff001fee00 = v7744;

    // 0x141992586: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7608;

    // 0x1419925b6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419925b9: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v7205;

    // 0x1419925c4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t768;
    *(uint8_t*)0x7fff001fedb6 = t769;
    *(uint8_t*)0x7fff001fedb5 = t770;
    *(uint8_t*)0x7fff001fedb4 = t771;
    *(uint8_t*)0x7fff001fedb3 = t772;
    *(uint8_t*)0x7fff001fedb2 = t773;
    *(uint8_t*)0x7fff001fedb1 = t774;
    *(uint64_t*)0x7fff001fedb0 = v7869;

    // 0x1419925cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t775;
    *(uint8_t*)0x7fff001fed5e = t776;
    *(uint8_t*)0x7fff001fed5d = t777;
    *(uint8_t*)0x7fff001fed5c = t778;
    *(uint8_t*)0x7fff001fed5b = t779;
    *(uint8_t*)0x7fff001fed5a = t780;
    *(uint8_t*)0x7fff001fed59 = t781;
    *(uint64_t*)0x7fff001fed58 = v7882;

    // 0x1419925d9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t782;
    *(uint8_t*)0x7fff001fedee = t783;
    *(uint8_t*)0x7fff001feded = t784;
    *(uint8_t*)0x7fff001fedec = t785;
    *(uint8_t*)0x7fff001fedeb = t786;
    *(uint8_t*)0x7fff001fedea = t787;
    *(uint8_t*)0x7fff001fede9 = t788;
    *(uint64_t*)0x7fff001fede8 = v7895;

    // 0x1419925e2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v7908;

    // 0x1419925f6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t789;
    *(uint8_t*)0x7fff001fedce = t790;
    *(uint8_t*)0x7fff001fedcd = t791;
    *(uint8_t*)0x7fff001fedcc = t792;
    *(uint8_t*)0x7fff001fedcb = t793;
    *(uint8_t*)0x7fff001fedca = t794;
    *(uint8_t*)0x7fff001fedc9 = t795;
    *(uint64_t*)0x7fff001fedc8 = v7923;

    // 0x14199260a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t796;
    *(uint8_t*)0x7fff001fed3e = t797;
    *(uint8_t*)0x7fff001fed3d = t798;
    *(uint8_t*)0x7fff001fed3c = t799;
    *(uint8_t*)0x7fff001fed3b = t800;
    *(uint8_t*)0x7fff001fed3a = t801;
    *(uint8_t*)0x7fff001fed39 = t802;
    *(uint64_t*)0x7fff001fed38 = v7938;

    // 0x141992619: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t803;
    *(uint8_t*)0x7fff001fedc6 = t804;
    *(uint8_t*)0x7fff001fedc5 = t805;
    *(uint8_t*)0x7fff001fedc4 = t806;
    *(uint8_t*)0x7fff001fedc3 = t807;
    *(uint8_t*)0x7fff001fedc2 = t808;
    *(uint8_t*)0x7fff001fedc1 = t809;
    *(uint64_t*)0x7fff001fedc0 = v7951;

    // 0x141992625: mov qword ptr [rcx + rsi], r8
    *(uint64_t*)0x7fff001fed18 = v7608;

    // 0x14199267e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8071;

    // 0x141992690: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t810;
    *(uint8_t*)0x7fff001fedde = t811;
    *(uint8_t*)0x7fff001feddd = t812;
    *(uint8_t*)0x7fff001feddc = t813;
    *(uint8_t*)0x7fff001feddb = t814;
    *(uint8_t*)0x7fff001fedda = t815;
    *(uint8_t*)0x7fff001fedd9 = t816;
    *(uint64_t*)0x7fff001fedd8 = v8086;

    // 0x1419926a0: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v8113;

    // 0x1419926c5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7983;

    // 0x1419926e3: mov ecx, r10d
    *(bytes<0>*)<sym> = t817;

    // 0x1419926ef: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8234;

    // 0x141992703: mov qword ptr [rcx + rdi], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8234;

    // 0x1419927b7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t818;
    *(uint8_t*)0x7fff001ff00e = t819;
    *(uint8_t*)0x7fff001ff00d = t820;
    *(uint8_t*)0x7fff001ff00c = t821;
    *(uint8_t*)0x7fff001ff00b = t822;
    *(uint8_t*)0x7fff001ff00a = t823;
    *(uint8_t*)0x7fff001ff009 = t824;
    *(uint64_t*)0x7fff001ff008 = v8459;

    // 0x1419927f4: cmp r10, rax
    *(bytes<0>*)<sym> = t825;

    // 0x141992805: cmp r10, rax
    *(bytes<0>*)<sym> = t826;

    // 0x14199280b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t827;
    *(uint8_t*)0x7fff001fee2f = t827;

    // 0x141992811: movzx eax, al
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x141992821: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t830;
    *(uint8_t*)0x7fff001fed76 = t831;
    *(uint8_t*)0x7fff001fed75 = t832;
    *(uint8_t*)0x7fff001fed74 = t833;
    *(uint8_t*)0x7fff001fed73 = t834;
    *(uint8_t*)0x7fff001fed72 = t835;
    *(uint8_t*)0x7fff001fed71 = t836;
    *(uint64_t*)0x7fff001fed70 = v8580;

    // 0x14199287e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t837;
    *(uint8_t*)0x7fff001fed56 = t838;
    *(uint8_t*)0x7fff001fed55 = t839;
    *(uint8_t*)0x7fff001fed54 = t840;
    *(uint8_t*)0x7fff001fed53 = t841;
    *(uint8_t*)0x7fff001fed52 = t842;
    *(uint8_t*)0x7fff001fed51 = t843;
    *(uint64_t*)0x7fff001fed50 = v8684;

    // 0x141992892: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xae;
    *(uint8_t*)0x7fff001fed4e = 0x8;
    *(uint8_t*)0x7fff001fed4d = 0x2a;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0x26;
    *(uint8_t*)0x7fff001fed4a = 0x1e;
    *(uint8_t*)0x7fff001fed49 = 0xb8;
    *(uint64_t*)0x7fff001fed48 = v8714;

    // 0x14199298b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t844;
    *(uint8_t*)0x7fff001fed86 = t845;
    *(uint8_t*)0x7fff001fed85 = t846;
    *(uint8_t*)0x7fff001fed84 = t847;
    *(uint8_t*)0x7fff001fed83 = t848;
    *(uint8_t*)0x7fff001fed82 = t849;
    *(uint8_t*)0x7fff001fed81 = t850;
    *(uint64_t*)0x7fff001fed80 = v8995;

    // 0x1419929d3: and r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t851;

    // 0x1419929da: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t852;
    *(uint8_t*)0x7fff001fee0e = t853;
    *(uint8_t*)0x7fff001fee0d = t854;
    *(uint8_t*)0x7fff001fee0c = t855;
    *(uint8_t*)0x7fff001fee0b = t856;
    *(uint8_t*)0x7fff001fee0a = t857;
    *(uint8_t*)0x7fff001fee09 = t858;
    *(uint64_t*)0x7fff001fee08 = v9081;

    // 0x141992aa6: mov r9d, r13d
    *(bytes<0>*)<sym> = t859;

    // 0x141992aa9: and r9d, r12d
    *(bytes<0>*)<sym> = t860;

    // 0x141992aac: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t861;
    *(uint8_t*)0x7fff001fedf6 = t862;
    *(uint8_t*)0x7fff001fedf5 = t863;
    *(uint8_t*)0x7fff001fedf4 = t864;
    *(uint8_t*)0x7fff001fedf3 = t865;
    *(uint8_t*)0x7fff001fedf2 = t866;
    *(uint8_t*)0x7fff001fedf1 = t867;
    *(uint64_t*)0x7fff001fedf0 = v9332;

    // 0x141992af3: and r10d, r12d
    *(bytes<0>*)<sym> = t868;

    // 0x141992af6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t869;
    *(uint8_t*)0x7fff001fedfe = t870;
    *(uint8_t*)0x7fff001fedfd = t871;
    *(uint8_t*)0x7fff001fedfc = t872;
    *(uint8_t*)0x7fff001fedfb = t873;
    *(uint8_t*)0x7fff001fedfa = t874;
    *(uint8_t*)0x7fff001fedf9 = t875;
    *(uint64_t*)0x7fff001fedf8 = v9423;

    // 0x141992b04: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t876;
    *(uint8_t*)0x7fff001fed66 = t877;
    *(uint8_t*)0x7fff001fed65 = t878;
    *(uint8_t*)0x7fff001fed64 = t879;
    *(uint8_t*)0x7fff001fed63 = t880;
    *(uint8_t*)0x7fff001fed62 = t881;
    *(uint8_t*)0x7fff001fed61 = t882;
    *(uint64_t*)0x7fff001fed60 = v9452;

    // 0x141992bbb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0x7e;
    *(uint8_t*)0x7fff001fed8d = 0x87;
    *(uint8_t*)0x7fff001fed8c = 0x9e;
    *(uint8_t*)0x7fff001fed8b = 0xb9;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v9663;

    // 0x141992bd9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xd;
    *(uint8_t*)0x7fff001fed96 = 0xd2;
    *(uint8_t*)0x7fff001fed95 = 0xc3;
    *(uint8_t*)0x7fff001fed94 = 0x79;
    *(uint8_t*)0x7fff001fed93 = 0x8b;
    *(uint8_t*)0x7fff001fed92 = 0x68;
    *(uint8_t*)0x7fff001fed91 = 0x55;
    *(uint64_t*)0x7fff001fed90 = v9703;

    // 0x141992be0: mov ecx, r13d
    *(bytes<0>*)<sym> = t859;

    // 0x141992bf7: movzx ecx, cl
    *(bytes<0>*)<sym> = t883;
    *(bytes<0>*)<sym> = t884;

    // 0x141992bfa: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t885;
    *(uint8_t*)0x7fff001fee06 = t886;
    *(uint8_t*)0x7fff001fee05 = t887;
    *(uint8_t*)0x7fff001fee04 = t888;
    *(uint8_t*)0x7fff001fee03 = t889;
    *(uint8_t*)0x7fff001fee02 = t890;
    *(uint8_t*)0x7fff001fee01 = t891;
    *(uint64_t*)0x7fff001fee00 = v9745;

    // 0x141992c4d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x6f;
    *(uint8_t*)0x7fff001feda6 = 0xd2;
    *(uint8_t*)0x7fff001feda5 = 0xbd;
    *(uint8_t*)0x7fff001feda4 = 0x19;
    *(uint8_t*)0x7fff001feda3 = 0x22;
    *(uint8_t*)0x7fff001feda2 = 0xca;
    *(uint8_t*)0x7fff001feda1 = 0x5d;
    *(uint64_t*)0x7fff001feda0 = v9847;

    // 0x141992d8e: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9909;

    // 0x141992d95: mov r10d, r13d
    *(bytes<0>*)<sym> = t859;

    // 0x141992db3: movzx r10d, r10b
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x141992db7: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t894;
    *(uint8_t*)0x7fff001fee26 = t895;
    *(uint8_t*)0x7fff001fee25 = t896;
    *(uint8_t*)0x7fff001fee24 = t897;
    *(uint8_t*)0x7fff001fee23 = t898;
    *(uint8_t*)0x7fff001fee22 = t899;
    *(uint8_t*)0x7fff001fee21 = t900;
    *(uint64_t*)0x7fff001fee20 = v10270;

    // 0x141992e36: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t901;
    *(uint8_t*)0x7fff001fee1e = t902;
    *(uint8_t*)0x7fff001fee1d = t903;
    *(uint8_t*)0x7fff001fee1c = t904;
    *(uint8_t*)0x7fff001fee1b = t905;
    *(uint8_t*)0x7fff001fee1a = t906;
    *(uint8_t*)0x7fff001fee19 = t907;
    *(uint64_t*)0x7fff001fee18 = v10439;

    // 0x141992e65: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t908;
    *(uint8_t*)0x7fff001fedae = t909;
    *(uint8_t*)0x7fff001fedad = t910;
    *(uint8_t*)0x7fff001fedac = t911;
    *(uint8_t*)0x7fff001fedab = t912;
    *(uint8_t*)0x7fff001fedaa = t913;
    *(uint8_t*)0x7fff001feda9 = t914;
    *(uint64_t*)0x7fff001feda8 = v9326;

    // 0x141992e6c: mov ecx, edi
    *(bytes<0>*)<sym> = t915;

    // 0x141992ead: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10433;

    // 0x141992f02: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t916;
    *(uint8_t*)0x7fff001fedee = t917;
    *(uint8_t*)0x7fff001feded = t918;
    *(uint8_t*)0x7fff001fedec = t919;
    *(uint8_t*)0x7fff001fedeb = t898;
    *(uint8_t*)0x7fff001fedea = t899;
    *(uint8_t*)0x7fff001fede9 = t900;
    *(uint64_t*)0x7fff001fede8 = v10720;

    // 0x141992f09: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t920;
    *(uint8_t*)0x7fff001fee16 = t921;
    *(uint8_t*)0x7fff001fee15 = t922;
    *(uint8_t*)0x7fff001fee14 = t923;
    *(uint8_t*)0x7fff001fee13 = t924;
    *(uint8_t*)0x7fff001fee12 = t925;
    *(uint8_t*)0x7fff001fee11 = t926;
    *(uint64_t*)0x7fff001fee10 = v10744;

    // 0x141992f1b: mov eax, edi
    *(bytes<0>*)<sym> = t915;

    // 0x141992f40: movzx eax, cl
    *(bytes<0>*)<sym> = t927;
    *(bytes<0>*)<sym> = t928;

    // 0x141992f91: cmp r8, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x141992fa1: cmp r8, rax
    *(bytes<0>*)<sym> = v10890;

    // 0x141993011: movzx esi, r8b
    *(bytes<0>*)<sym> = t929;
    *(bytes<0>*)<sym> = t930;

    // 0x141993119: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t931;
    *(uint8_t*)0x7fff001fee46 = t932;
    *(uint8_t*)0x7fff001fee45 = t933;
    *(uint8_t*)0x7fff001fee44 = t934;
    *(uint8_t*)0x7fff001fee43 = t935;
    *(uint8_t*)0x7fff001fee42 = t936;
    *(uint8_t*)0x7fff001fee41 = t937;
    *(uint64_t*)0x7fff001fee40 = v11351;

    // 0x14199311d: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t938;
    *(uint8_t*)0x7fff001fee4e = t939;
    *(uint8_t*)0x7fff001fee4d = t940;
    *(uint8_t*)0x7fff001fee4c = t941;
    *(uint8_t*)0x7fff001fee4b = t942;
    *(uint8_t*)0x7fff001fee4a = t943;
    *(uint8_t*)0x7fff001fee49 = t944;
    *(uint64_t*)0x7fff001fee48 = v10617;

    // 0x141993126: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t945;
    *(uint8_t*)0x7fff001fee76 = t946;
    *(uint8_t*)0x7fff001fee75 = t947;
    *(uint8_t*)0x7fff001fee74 = t948;
    *(uint8_t*)0x7fff001fee73 = t949;
    *(uint8_t*)0x7fff001fee72 = t950;
    *(uint8_t*)0x7fff001fee71 = t951;
    *(uint64_t*)0x7fff001fee70 = v11375;

    // 0x14199312b: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t952;
    *(uint8_t*)0x7fff001feece = t953;
    *(uint8_t*)0x7fff001feecd = t954;
    *(uint8_t*)0x7fff001feecc = t955;
    *(uint8_t*)0x7fff001feecb = t956;
    *(uint8_t*)0x7fff001feeca = t957;
    *(uint8_t*)0x7fff001feec9 = t958;
    *(uint64_t*)0x7fff001feec8 = v10832;

    // 0x141993133: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t959;
    *(uint8_t*)0x7fff001fef2e = t960;
    *(uint8_t*)0x7fff001fef2d = t961;
    *(uint8_t*)0x7fff001fef2c = t962;
    *(uint8_t*)0x7fff001fef2b = t963;
    *(uint8_t*)0x7fff001fef2a = t964;
    *(uint8_t*)0x7fff001fef29 = t965;
    *(uint64_t*)0x7fff001fef28 = v11029;

    // 0x1419931af: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t966;
    *(uint8_t*)0x7fff001fef36 = t967;
    *(uint8_t*)0x7fff001fef35 = t968;
    *(uint8_t*)0x7fff001fef34 = t969;
    *(uint8_t*)0x7fff001fef33 = t970;
    *(uint8_t*)0x7fff001fef32 = t971;
    *(uint8_t*)0x7fff001fef31 = t972;
    *(uint64_t*)0x7fff001fef30 = v11529;

    // 0x141993212: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t973;
    *(uint8_t*)0x7fff001fef96 = t974;
    *(uint8_t*)0x7fff001fef95 = t975;
    *(uint8_t*)0x7fff001fef94 = t976;
    *(uint8_t*)0x7fff001fef93 = t977;
    *(uint8_t*)0x7fff001fef92 = t978;
    *(uint8_t*)0x7fff001fef91 = t979;
    *(uint64_t*)0x7fff001fef90 = v11658;

    // 0x141993247: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t980;
    *(uint8_t*)0x7fff001fefb6 = t981;
    *(uint8_t*)0x7fff001fefb5 = t982;
    *(uint8_t*)0x7fff001fefb4 = t983;
    *(uint8_t*)0x7fff001fefb3 = t984;
    *(uint8_t*)0x7fff001fefb2 = t985;
    *(uint8_t*)0x7fff001fefb1 = t986;
    *(uint64_t*)0x7fff001fefb0 = v11715;

    // 0x1419932da: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t987;
    *(uint8_t*)0x7fff001fefde = t988;
    *(uint8_t*)0x7fff001fefdd = t989;
    *(uint8_t*)0x7fff001fefdc = t990;
    *(uint8_t*)0x7fff001fefdb = t991;
    *(uint8_t*)0x7fff001fefda = t992;
    *(uint8_t*)0x7fff001fefd9 = t993;
    *(uint64_t*)0x7fff001fefd8 = v11892;

    // 0x1419932f6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t994;
    *(uint8_t*)0x7fff001fefe6 = t995;
    *(uint8_t*)0x7fff001fefe5 = t996;
    *(uint8_t*)0x7fff001fefe4 = t997;
    *(uint8_t*)0x7fff001fefe3 = t998;
    *(uint8_t*)0x7fff001fefe2 = t999;
    *(uint8_t*)0x7fff001fefe1 = t1000;
    *(uint64_t*)0x7fff001fefe0 = v11921;

    // 0x140416fc6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140416fcb;

    // 0x140416fd3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140416fd7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1001;
    *(uint8_t*)0x7fff001feff6 = t1002;
    *(uint8_t*)0x7fff001feff5 = t1003;
    *(uint8_t*)0x7fff001feff4 = t1004;
    *(uint8_t*)0x7fff001feff3 = t1005;
    *(uint8_t*)0x7fff001feff2 = t1006;
    *(uint8_t*)0x7fff001feff1 = t1007;
    *(uint64_t*)0x7fff001feff0 = v12190;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1008;
    *(uint8_t*)0x7fff001fefee = t1009;
    *(uint8_t*)0x7fff001fefed = t1010;
    *(uint8_t*)0x7fff001fefec = t1011;
    *(uint8_t*)0x7fff001fefeb = t1012;
    *(uint8_t*)0x7fff001fefea = t1013;
    *(uint8_t*)0x7fff001fefe9 = t1014;
    *(uint64_t*)0x7fff001fefe8 = v12198;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1015;
    *(uint8_t*)0x7fff001fefe6 = t1016;
    *(uint8_t*)0x7fff001fefe5 = t1017;
    *(uint8_t*)0x7fff001fefe4 = t1018;
    *(uint8_t*)0x7fff001fefe3 = t1019;
    *(uint8_t*)0x7fff001fefe2 = t1020;
    *(uint8_t*)0x7fff001fefe1 = t1021;
    *(uint64_t*)0x7fff001fefe0 = v12230;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1022;
    *(uint8_t*)0x7fff001fefde = t1023;
    *(uint8_t*)0x7fff001fefdd = t1024;
    *(uint8_t*)0x7fff001fefdc = t1025;
    *(uint8_t*)0x7fff001fefdb = t1026;
    *(uint8_t*)0x7fff001fefda = t1027;
    *(uint8_t*)0x7fff001fefd9 = t1028;
    *(uint64_t*)0x7fff001fefd8 = v12228;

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
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;
```
