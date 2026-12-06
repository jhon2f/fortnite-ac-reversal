# Devirtualized pseudocode — chain driver_1403ee09d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ee09d` |
| seed | `0xb33de89c6e6a7` |
| insns_emulated | `4000` |
| expected_insns | `1802` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ea90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1673 |
| raw mem_writes | 5809 |
| stmts after lifting | 3290 |
| constant-only writes before fold | 1738 |
| constant-only writes after fold  | 1738 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 1124 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.15 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032d534
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ea92
```

## CSE common sub-expressions

```
    t1 = (v3453 * v3055)
    t2 = zext<?>(v3472)
    t3 = zext<?>(v3475)
    t4 = zext<?>(v3483)
    t5 = zext<?>(v3493)
    t6 = (v3455 >> 0x1f)
    t7 = concat(0x0, (((~(v3510) & ~(v3514)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3527)
    t9 = zext<?>(v3547)
   t10 = zext<?>(v3555)
   t11 = zext<?>(v3570)
   t12 = zext<?>(v3579)
   t13 = (v3869 & v3865)
   t14 = (v3867 >> 0x1c)
   t15 = (v3903 & v3865)
   t16 = zext<?>(v4036)
   t17 = (v4087 >> 0x15)
   t18 = zext<?>(v4114)
   t19 = zext<?>(v4117)
   t20 = zext<?>(v4125)
   t21 = zext<?>(v4133)
   t22 = (v4141 >> 0x16)
   t23 = zext<?>(v4157)
   t24 = zext<?>(v4160)
   t25 = zext<?>(v4212)
   t26 = zext<?>(v4236)
   t27 = (v4228 << 0x16)
   t28 = (v4134 | v4244)
   t29 = (v4019 >> 0x2c)
   t30 = concat(0x0, (((~(v4296) & ~(v4300)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4335)
   t32 = (v4347 >> 0x38)
   t33 = (v4488 >> 0x2b)
   t34 = zext<?>(v4582)
   t35 = zext<?>(v4599)
   t36 = (v4616 & v4251)
   t37 = (v4608 << 0x2c)
   t38 = (v4618 | v4625)
   t39 = (v4632 - v4650)
   t40 = (v4662 + v4650)
   t41 = (v5116 - v4666)
   t42 = (v5126 + v4666)
   t43 = (v6700 - v6702)
   t44 = (v6847 + v6702)
   t45 = (v6874 - v6853)
   t46 = (v6876 + v6865)
   t47 = (v6495 - v6853)
   t48 = (v6884 - v6902)
   t49 = (v6914 + v6906)
   t50 = (v6902 + v6853)
   t51 = (v7297 ^ v7295)
   t52 = (v7299 * v7295)
   t53 = (v7310 >> 0x3c)
   t54 = (v7319 >> 0x20)
   t55 = (v7321 >> (zext<64>(extract<7:0>(v7312)) & 0x3f))
   t56 = (v7328 ^ v7306)
   t57 = (v7353 * v7295)
   t58 = (v7366 ^ v7364)
   t59 = (v7368 * v7364)
   t60 = (v7379 >> 0x3c)
   t61 = (v7388 >> 0x20)
   t62 = (v7390 >> (zext<64>(extract<7:0>(v7381)) & 0x3f))
   t63 = (v7397 ^ v7375)
   t64 = (v7404 * v7364)
   t65 = (v7360 ^ v7411)
   t66 = (v7422 ^ v7415)
   t67 = (v7433 ^ v7431)
   t68 = (v7435 * v7431)
   t69 = (v7446 >> 0x3c)
   t70 = (v7455 >> 0x20)
   t71 = (v7457 >> (zext<64>(extract<7:0>(v7448)) & 0x3f))
   t72 = (v7464 ^ v7442)
   t73 = (v7471 * v7431)
   t74 = (v7478 ^ v7411)
   t75 = (v7491 ^ v7489)
   t76 = (v7493 * v7489)
   t77 = (v7504 >> 0x3c)
   t78 = (v7513 >> 0x20)
   t79 = (v7515 >> (zext<64>(extract<7:0>(v7506)) & 0x3f))
   t80 = (v7529 ^ v7482)
   t81 = (v7531 | v7424)
   t82 = (v7522 ^ v7500)
   t83 = (v7545 * v7489)
   t84 = (v7552 ^ v7411)
   t85 = (v7563 ^ v7556)
   t86 = (v7565 | v7538)
   t87 = concat(0x0, ((v7688 == 1) ? 0x1 : 0x0))
   t88 = (v7709 ^ v7707)
   t89 = (v7711 * v7707)
   t90 = (v7722 >> 0x3c)
   t91 = (v7731 >> 0x20)
   t92 = (v7733 >> (zext<64>(extract<7:0>(v7724)) & 0x3f))
   t93 = zext<?>(v7760)
   t94 = (v7740 ^ v7718)
   t95 = (v7781 * v7707)
   t96 = (v7796 ^ v7792)
   t97 = (v7798 * v7792)
   t98 = (v7809 >> 0x3c)
   t99 = (v7818 >> 0x20)
  t100 = (v7820 >> (zext<64>(extract<7:0>(v7811)) & 0x3f))
  t101 = (v7788 ^ v7411)
  t102 = (v7827 ^ v7805)
  t103 = (v7854 * v7792)
  t104 = (v7867 ^ v7865)
  t105 = (v7869 * v7865)
  t106 = (v7880 >> 0x3c)
  t107 = (v7889 >> 0x20)
  t108 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t109 = (v7898 ^ v7876)
  t110 = (v7905 * v7865)
  t111 = (v7912 ^ v7861)
  t112 = (v7923 ^ v7916)
  t113 = (v7934 ^ v7932)
  t114 = (v7938 * v7932)
  t115 = (v7949 >> 0x3c)
  t116 = (v7958 >> 0x20)
  t117 = (v7960 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t118 = (v7967 ^ v7945)
  t119 = (v7974 * v7932)
  t120 = (v7981 ^ v7861)
  t121 = (v7992 ^ v7985)
  t122 = (v8009 + v7841)
  t123 = (v8011 + v8001)
  t124 = (v8019 * v7768)
  t125 = (v8001 - v8027)
  t126 = (v8052 + v8044)
  t127 = (v7994 | v7925)
  t128 = concat(extract<63:8>(v7925), ((v8084 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v7925), (((v8084 == 1) ? 0x1 : 0x0) & 0x1))
  t130 = (v8097 ^ v8095)
  t131 = (v8099 * v8095)
  t132 = (v8110 >> 0x3c)
  t133 = (v8119 >> 0x20)
  t134 = (v8121 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t135 = (v8128 ^ v8106)
  t136 = (v8135 * v8095)
  t137 = (v8142 ^ v7861)
  t138 = concat(0x0, ((v8168 == 1) ? 0x1 : 0x0))
  t139 = (v8174 ^ v8172)
  t140 = (v8176 * v8172)
  t141 = (v8187 >> 0x3c)
  t142 = (v8196 >> 0x20)
  t143 = (v8198 >> (zext<64>(extract<7:0>(v8189)) & 0x3f))
  t144 = zext<?>(v8213)
  t145 = zext<?>(v8216)
  t146 = (v8205 ^ v8183)
  t147 = (v8235 * v8172)
  t148 = (v8242 ^ v7861)
  t149 = (v8044 + v8246)
  t150 = (v8264 - v8075)
  t151 = (v8274 + v8266)
  t152 = (v8276 * v8217)
  t153 = (v8075 + v8284)
  t154 = (v8290 - v8288)
  t155 = (v8342 + v8292)
  t156 = (v8044 + v8706)
  t157 = (v8724 - v8075)
  t158 = (v8732 - v8284)
  t159 = (v8756 + v8748)
  t160 = (v8794 + v8027)
  t161 = (v8802 + v8288)
  t162 = (v8940 * v8942)
  t163 = (v8944 + v8936)
  t164 = (v8930 + v8958)
  t165 = (v8936 - v8958)
  t166 = (v8991 + v8970)
  t167 = (v8970 + v8942)
  t168 = (v9013 - v9009)
  t169 = (v9023 * v7761)
  t170 = (v9038 + v8970)
  t171 = (v9046 - v9009)
  t172 = (v9054 - v9025)
  t173 = (v9070 + v9062)
  t174 = (v8962 + v9009)
  t175 = (v9025 + v9090)
  t176 = (v9080 + v9094)
  t177 = (v9015 - v9094)
  t178 = (v9138 * v8942)
  t179 = (v9131 + v8970)
  t180 = (v9140 + v8970)
  t181 = (v9144 - v9009)
  t182 = (v9152 - v9009)
  t183 = (v9160 - v9025)
  t184 = (v9168 - v9025)
  t185 = (v9176 - v9090)
  t186 = (v9184 - v9090)
  t187 = (v9104 * v9208)
  t188 = (v9096 + v9210)
  t189 = (v9192 - v9210)
  t190 = (v9200 - v9210)
  t191 = (v9285 * v9287)
  t192 = (v9299 * v9295)
  t193 = (v9301 + v9289)
  t194 = (v9313 * v9295)
  t195 = (v9321 * v9319)
  t196 = (v9329 + v9323)
  t197 = (v9344 + v9336)
  t198 = (v9323 + v2907)
  t199 = (v9362 * v9287)
  t200 = (v9373 * v9287)
  t201 = (v9346 + v9315)
  t202 = (v9315 - v9387)
  t203 = (v9369 + v9393)
  t204 = (v9354 + v9393)
  t205 = (v9375 + v9393)
  t206 = (v9387 + v9305)
  t207 = (v9433 | v9088)
  t208 = (v9435 | v9208)
  t209 = (v9401 * v9442)
  t210 = (v9409 - v9449)
  t211 = (v9417 - v9449)
  t212 = (v9425 + v9449)
  t213 = (v9670 * v9672)
  t214 = (v9672 + v9662)
  t215 = (v9674 + v9662)
  t216 = (v9678 - v9708)
  t217 = (v9686 - v9708)
  t218 = (v9736 | v9391)
  t219 = (v9712 * v9742)
  t220 = (v9720 - v9760)
  t221 = (v9728 + v9760)
  t222 = (v9827 * v9831)
  t223 = (v9839 * v9825)
  t224 = (v9833 * v9861)
  t225 = (v9878 * v9825)
  t226 = (v9825 * v9861)
  t227 = (v9880 + v9835)
  t228 = (v9918 + v9908)
  t229 = (v9835 - v9934)
  t230 = (v9938 + v9884)
  t231 = zext<?>(v9960)
  t232 = zext<?>(v9968)
  t233 = zext<?>(v9973)
  t234 = (v9738 * v9946)
  t235 = zext<?>(v10008)
  t236 = zext<?>(v10016)
  t237 = (v10026 >> 0x1f)
  t238 = zext<?>(v10053)
  t239 = zext<?>(v10056)
  t240 = concat(0x0, (((~(v10073) & ~(v10077)) == 1) ? 0x1 : 0x0))
  t241 = concat(0x0, (((~(v10090) & ~(v10094)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v10098)
  t243 = zext<?>(v10109)
  t244 = zext<?>(v10117)
  t245 = zext<?>(v10126)
  t246 = zext<?>(v10135)
  t247 = (v10127 << 0x1f)
  t248 = (v10017 | v10143)
  t249 = (v9958 >> 0x3e)
  t250 = concat(0x0, (0x1 | extract<7:0>(v10157)))
  t251 = concat(0x11d1ee, (((~(v10182) & ~(v10186)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v10190)
  t253 = concat(extract<63:8>(v10191), ((v10204 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((((~(v10073) & ~(v10077)) == 1) ? 0x1 : 0x0) & ((v10204 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v10073) & ~(v10077)) == 1) ? 0x1 : 0x0) & ((v10204 == 1) ? 0x1 : 0x0)) | (((~(v10182) & ~(v10186)) == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v10110), (((~(v10224) & ~(v10228)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v10232)
  t258 = zext<?>(v10241)
  t259 = concat(extract<63:8>(v10242), ((v10255 == 1) ? 0x1 : 0x0))
  t260 = concat(0x0, (0x1 + extract<7:0>(v10157)))
  t261 = concat(0x0, ((0x1 + extract<7:0>(v10157)) + (((((~(v10073) & ~(v10077)) == 1) ? 0x1 : 0x0) & ((v10204 == 1) ? 0x1 : 0x0)) | (((~(v10182) & ~(v10186)) == 1) ? 0x1 : 0x0))))
  t262 = concat(0x0, ((((~(v10090) & ~(v10094)) == 1) ? 0x1 : 0x0) & ((v10255 == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, (((((~(v10090) & ~(v10094)) == 1) ? 0x1 : 0x0) & ((v10255 == 1) ? 0x1 : 0x0)) | (((~(v10224) & ~(v10228)) == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((((~(v10090) & ~(v10094)) == 1) ? 0x1 : 0x0) & ((v10255 == 1) ? 0x1 : 0x0)) | (((~(v10224) & ~(v10228)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v10157))))
  t265 = concat(0x0, (((0x1 + extract<7:0>(v10157)) + (((((~(v10073) & ~(v10077)) == 1) ? 0x1 : 0x0) & ((v10204 == 1) ? 0x1 : 0x0)) | (((~(v10182) & ~(v10186)) == 1) ? 0x1 : 0x0))) - ((((((~(v10090) & ~(v10094)) == 1) ? 0x1 : 0x0) & ((v10255 == 1) ? 0x1 : 0x0)) | (((~(v10224) & ~(v10228)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v10157)))))
  t266 = (v10305 & v10150)
  t267 = zext<?>(v10315)
  t268 = (v10316 << 0x3e)
  t269 = (v10307 + v10318)
  t270 = (v9908 - v9934)
  t271 = (v10333 + v10325)
  t272 = (v10349 + v9846)
  t273 = (v10351 + v9934)
  t274 = (v10341 - v10367)
  t275 = (v9946 - v10367)
  t276 = (v10359 + v10367)
  t277 = (v10457 + v10479)
  t278 = (v10435 + v10483)
  t279 = (v10447 - v10483)
  t280 = (v10509 * v7761)
  t281 = (v10479 + v10511)
  t282 = (v10523 - v10515)
  t283 = (v10511 + v10541)
  t284 = (v10493 + v10545)
  t285 = (v10501 - v10545)
  t286 = sext<?>(v3555)
  t287 = (v10565 - v10491)
  t288 = (v10573 - v10511)
  t289 = (v10581 - v10541)
  t290 = (v10597 * v8217)
  t291 = (v10547 + v10599)
  t292 = (v10589 - v10599)
  t293 = (v10555 - v10599)
  t294 = (v10681 | v9742)
  t295 = zext<?>(v10706)
  t296 = zext<?>(v10716)
  t297 = concat(extract<63:8>(v10707), (extract<7:0>(v10706) | extract<7:0>((v10714 + v10714))))
  t298 = zext<?>(v10727)
  t299 = zext<?>(v10730)
  t300 = zext<?>(v10738)
  t301 = zext<?>(v10746)
  t302 = zext<?>(v10751)
  t303 = zext<?>(v10759)
  t304 = zext<?>(v10773)
  t305 = zext<?>(v10781)
  t306 = zext<?>(v10791)
  t307 = zext<?>(v10799)
  t308 = zext<?>(v10809)
  t309 = (v10817 - v10674)
  t310 = (v10819 + v10827)
  t311 = (v10697 * v10829)
  t312 = zext<?>(v10841)
  t313 = zext<?>(v10849)
  t314 = zext<?>(v10857)
  t315 = zext<?>(v10865)
  t316 = zext<?>(v10868)
  t317 = zext<?>(v10884)
  t318 = zext<?>(v10895)
  t319 = zext<?>(v10903)
  t320 = zext<?>(v10906)
  t321 = zext<?>(v10915)
  t322 = zext<?>(v10923)
  t323 = concat(0x0, ((v10940 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v10950)
  t325 = concat(extract<63:8>(v10958), (extract<7:0>(v3527) & 0x1))
  t326 = concat(extract<63:8>(v10958), -((extract<7:0>(v3527) & 0x1)))
  t327 = zext<?>(v10976)
  t328 = zext<?>(v10979)
  t329 = zext<?>(v10987)
  t330 = concat(0x0, (((~(v11004) & ~(v11008)) == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v11100)
  t332 = zext<?>(v11103)
  t333 = zext<?>(v11114)
  t334 = zext<?>(v11122)
  t335 = zext<?>(v11131)
  t336 = (v11140 << 0x1f)
  t337 = (v10924 | v11142)
  t338 = concat(extract<63:8>(v11104), (extract<7:0>(v11103) >> 0x2))
  t339 = concat(extract<63:8>(v11132), ((v11168 == 1) ? 0x1 : 0x0))
  t340 = concat(0x0, (((v10940 == 1) ? 0x1 : 0x0) & ((v11168 == 1) ? 0x1 : 0x0)))
  t341 = concat(0x0, ((((v10940 == 1) ? 0x1 : 0x0) & ((v11168 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v11103) >> 0x2)))
  t342 = (v11187 & v11149)
  t343 = zext<?>(v11197)
  t344 = (v11198 << 0x3e)
  t345 = (v11200 + v10827)
  t346 = (v10674 + v10837)
  t347 = (v11189 - v11215)
  t348 = (v11207 + v11223)
  t349 = (v10829 - v10837)
  t350 = (v11269 + v11261)
  t351 = (v11350 * v11352)
  t352 = (v11352 + v11342)
  t353 = (v11354 + v11342)
  t354 = (v11358 * v11374)
  t355 = (v11328 + v11376)
  t356 = (v11366 - v11376)
  t357 = (v11469 + v11461)
  t358 = (v11471 * v11374)
  t359 = (v11461 + v3455)
  t360 = (v11483 - v11479)
  t361 = (v11479 + v11441)
  t362 = (v11530 * v11532)
  t363 = (v11534 - v11538)
  t364 = (v11540 + v11548)
  t365 = (v11538 + v11558)
  t366 = (v11570 - v11562)
  t367 = (v11580 + v11572)
  t368 = (v11590 & 0xffffffffffffff00)
  t369 = (v11613 * v11532)
  t370 = (v11532 - v11562)
  t371 = (v11619 - v11609)
  t372 = (v11627 + v11548)
  t373 = (v11548 - v11562)
  t374 = (v11599 + v11643)
  t375 = (v11643 - v11609)
  t376 = (v11667 + v11659)
  t377 = (v11615 + v11659)
  t378 = (v11558 + v3158)
  t379 = (v11651 - v11609)
  t380 = (v11685 + v11609)
  t381 = (v11709 * v11711)
  t382 = (v11693 - v11713)
  t383 = (v11635 - v11713)
  t384 = (v11733 - v11713)
  t385 = (v11677 - v11713)
  t386 = (v11701 + v11713)
  t387 = (v11725 - v11761)
  t388 = (v11735 - v11761)
  t389 = (v11743 - v11761)
  t390 = (v11751 + v11761)
  t391 = (v11765 * v11797)
  t392 = (v11773 - v11799)
  t393 = (v11781 - v11799)
  t394 = (v11789 + v11799)
  t395 = (v11872 + v7834)
  t396 = (v11874 + v11884)
  t397 = (v11888 * v11711)
  t398 = (v11884 - v11896)
  t399 = (v11908 - v11910)
  t400 = (v11920 + v11912)
  t401 = (v11900 + v8706)
  t402 = (v11922 * v11797)
  t403 = (v11930 - v11938)
  t404 = (v11950 + v11942)
  t405 = (v11966 + v11896)
  t406 = (v11974 + v11938)
  t407 = (v11990 + v11982)
  t408 = (v12025 + v8246)
  t409 = (v12098 * v11711)
  t410 = (v12090 - v12106)
  t411 = (v12118 + v12110)
  t412 = (v12110 - v12128)
  t413 = (v12140 + v12132)
  t414 = (v12142 * v11797)
  t415 = (v12132 - v12150)
  t416 = (v12162 + v12154)
  t417 = (v12186 + v12184)
  t418 = (v12208 + v12106)
  t419 = (v12216 + v12128)
  t420 = (v12224 + v12150)
  t421 = (v12256 + v12248)
  t422 = (v12258 + v8830)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v2805)
  t508 = extract<55:48>(v2805)
  t509 = extract<47:40>(v2805)
  t510 = extract<39:32>(v2805)
  t511 = extract<31:24>(v2805)
  t512 = extract<23:16>(v2805)
  t513 = extract<15:8>(v2805)
  t514 = extract<63:56>(v2818)
  t515 = extract<55:48>(v2818)
  t516 = extract<47:40>(v2818)
  t517 = extract<39:32>(v2818)
  t518 = extract<31:24>(v2818)
  t519 = extract<23:16>(v2818)
  t520 = extract<15:8>(v2818)
  t521 = extract<63:56>(v2951)
  t522 = extract<55:48>(v2951)
  t523 = extract<47:40>(v2951)
  t524 = extract<39:32>(v2951)
  t525 = extract<31:24>(v2951)
  t526 = extract<23:16>(v2951)
  t527 = extract<15:8>(v2951)
  t528 = extract<63:56>(v2964)
  t529 = extract<55:48>(v2964)
  t530 = extract<47:40>(v2964)
  t531 = extract<39:32>(v2964)
  t532 = extract<31:24>(v2964)
  t533 = extract<23:16>(v2964)
  t534 = extract<15:8>(v2964)
  t535 = extract<63:56>(v2990)
  t536 = extract<55:48>(v2990)
  t537 = extract<47:40>(v2990)
  t538 = extract<39:32>(v2990)
  t539 = extract<31:24>(v2990)
  t540 = extract<23:16>(v2990)
  t541 = extract<15:8>(v2990)
  t542 = extract<63:56>(v3016)
  t543 = extract<55:48>(v3016)
  t544 = extract<47:40>(v3016)
  t545 = extract<39:32>(v3016)
  t546 = extract<31:24>(v3016)
  t547 = extract<23:16>(v3016)
  t548 = extract<15:8>(v3016)
  t549 = extract<63:56>(v3029)
  t550 = extract<55:48>(v3029)
  t551 = extract<47:40>(v3029)
  t552 = extract<39:32>(v3029)
  t553 = extract<31:24>(v3029)
  t554 = extract<23:16>(v3029)
  t555 = extract<15:8>(v3029)
  t556 = extract<63:56>(v3042)
  t557 = extract<55:48>(v3042)
  t558 = extract<47:40>(v3042)
  t559 = extract<39:32>(v3042)
  t560 = extract<31:24>(v3042)
  t561 = extract<23:16>(v3042)
  t562 = extract<15:8>(v3042)
  t563 = extract<63:56>(v3055)
  t564 = extract<55:48>(v3055)
  t565 = extract<47:40>(v3055)
  t566 = extract<39:32>(v3055)
  t567 = extract<31:24>(v3055)
  t568 = extract<23:16>(v3055)
  t569 = extract<15:8>(v3055)
  t570 = extract<63:56>(v3068)
  t571 = extract<55:48>(v3068)
  t572 = extract<47:40>(v3068)
  t573 = extract<39:32>(v3068)
  t574 = extract<31:24>(v3068)
  t575 = extract<23:16>(v3068)
  t576 = extract<15:8>(v3068)
  t577 = extract<63:56>(v3455)
  t578 = extract<55:48>(v3455)
  t579 = extract<47:40>(v3455)
  t580 = extract<39:32>(v3455)
  t581 = extract<31:24>(v3455)
  t582 = extract<23:16>(v3455)
  t583 = extract<15:8>(v3455)
  t584 = extract<31:0>(v3455)
  t585 = (v3472 & 0x7fffffff)
  t586 = extract<31:0>((0x1 + v3455))
  t587 = extract<31:24>((0x1 + v3455))
  t588 = extract<23:16>((0x1 + v3455))
  t589 = extract<15:8>((0x1 + v3455))
  t590 = extract<7:0>((0x1 + v3455))
  t591 = (v3483 & 0x7fffffff)
  t592 = (v3475 - v3493)
  t593 = extract<31:24>(v3493)
  t594 = extract<23:16>(v3493)
  t595 = extract<15:8>(v3493)
  t596 = extract<7:0>(v3493)
  t597 = (extract<31:0>(v3525) + extract<31:0>(v3501))
  t598 = extract<63:56>(v3528)
  t599 = extract<55:48>(v3528)
  t600 = extract<47:40>(v3528)
  t601 = extract<39:32>(v3528)
  t602 = extract<31:24>(v3527)
  t603 = extract<23:16>(v3527)
  t604 = extract<15:8>(v3527)
  t605 = (v3527 << 0x1f)
  t606 = (v3547 | v3493)
  t607 = extract<31:24>(v3555)
  t608 = extract<23:16>(v3555)
  t609 = extract<15:8>(v3555)
  t610 = extract<7:0>(v3555)
  t611 = (v3555 - 0x62c3c1d3)
  t612 = (v3570 + 0xc0acd62d)
  t613 = extract<63:56>(v3871)
  t614 = extract<55:48>(v3871)
  t615 = extract<47:40>(v3871)
  t616 = extract<39:32>(v3871)
  t617 = extract<31:24>(v3871)
  t618 = extract<23:16>(v3871)
  t619 = extract<15:8>(v3871)
  t620 = extract<31:0>(v4019)
  t621 = (v4114 & 0x3fffff)
  t622 = (v4036 & 0x3fffff)
  t623 = extract<31:0>(v4143)
  t624 = (extract<31:0>(v4143) & 0x3fffff)
  t625 = (v4157 & 0x3fffff)
  t626 = (0x3fffff & v4157)
  t627 = extract<63:56>(v4251)
  t628 = extract<55:48>(v4251)
  t629 = extract<47:40>(v4251)
  t630 = extract<39:32>(v4251)
  t631 = extract<31:24>(v4251)
  t632 = extract<23:16>(v4251)
  t633 = extract<15:8>(v4251)
  t634 = extract<63:56>(v4269)
  t635 = extract<55:48>(v4269)
  t636 = extract<47:40>(v4269)
  t637 = extract<39:32>(v4269)
  t638 = extract<31:24>(v4269)
  t639 = extract<23:16>(v4269)
  t640 = extract<15:8>(v4269)
  t641 = (v4160 - v4212)
  t642 = extract<31:0>(v4302)
  t643 = extract<31:0>(v4269)
  t644 = (v4582 + v4335)
  t645 = extract<63:56>(v4632)
  t646 = extract<55:48>(v4632)
  t647 = extract<47:40>(v4632)
  t648 = extract<39:32>(v4632)
  t649 = extract<31:24>(v4632)
  t650 = extract<23:16>(v4632)
  t651 = extract<15:8>(v4632)
  t652 = extract<63:56>(v5130)
  t653 = extract<55:48>(v5130)
  t654 = extract<47:40>(v5130)
  t655 = extract<39:32>(v5130)
  t656 = extract<31:24>(v5130)
  t657 = extract<23:16>(v5130)
  t658 = extract<15:8>(v5130)
  t659 = (extract<31:0>(v7705) & 0x1)
  t660 = extract<63:56>(v7761)
  t661 = extract<55:48>(v7761)
  t662 = extract<47:40>(v7761)
  t663 = extract<39:32>(v7761)
  t664 = extract<31:24>(v7760)
  t665 = extract<23:16>(v7760)
  t666 = extract<15:8>(v7760)
  t667 = extract<63:56>(v7834)
  t668 = extract<55:48>(v7834)
  t669 = extract<47:40>(v7834)
  t670 = extract<39:32>(v7834)
  t671 = extract<31:24>(v7834)
  t672 = extract<23:16>(v7834)
  t673 = extract<15:8>(v7834)
  t674 = (v8146 - v8153)
  t675 = (((v8084 == 1) ? 0x1 : 0x0) & 0x1)
  t676 = zext<?>(v8212)
  t677 = (extract<31:0>(v8170) & v8213)
  t678 = extract<63:56>(v8217)
  t679 = extract<55:48>(v8217)
  t680 = extract<47:40>(v8217)
  t681 = extract<39:32>(v8217)
  t682 = extract<31:24>(v8216)
  t683 = extract<23:16>(v8216)
  t684 = extract<15:8>(v8216)
  t685 = extract<63:56>(v8246)
  t686 = extract<55:48>(v8246)
  t687 = extract<47:40>(v8246)
  t688 = extract<39:32>(v8246)
  t689 = extract<31:24>(v8246)
  t690 = extract<23:16>(v8246)
  t691 = extract<15:8>(v8246)
  t692 = extract<63:56>(v8830)
  t693 = extract<55:48>(v8830)
  t694 = extract<47:40>(v8830)
  t695 = extract<39:32>(v8830)
  t696 = extract<31:24>(v8830)
  t697 = extract<23:16>(v8830)
  t698 = extract<15:8>(v8830)
  t699 = extract<63:56>(v9266)
  t700 = extract<55:48>(v9266)
  t701 = extract<47:40>(v9266)
  t702 = extract<39:32>(v9266)
  t703 = extract<31:24>(v9266)
  t704 = extract<23:16>(v9266)
  t705 = extract<15:8>(v9266)
  t706 = extract<63:56>(v9503)
  t707 = extract<55:48>(v9503)
  t708 = extract<47:40>(v9503)
  t709 = extract<39:32>(v9503)
  t710 = extract<31:24>(v9503)
  t711 = extract<23:16>(v9503)
  t712 = extract<15:8>(v9503)
  t713 = extract<63:56>(v9742)
  t714 = extract<55:48>(v9742)
  t715 = extract<47:40>(v9742)
  t716 = extract<39:32>(v9742)
  t717 = extract<31:24>(v9742)
  t718 = extract<23:16>(v9742)
  t719 = extract<15:8>(v9742)
  t720 = extract<63:56>(v9804)
  t721 = extract<55:48>(v9804)
  t722 = extract<47:40>(v9804)
  t723 = extract<39:32>(v9804)
  t724 = extract<31:24>(v9804)
  t725 = extract<23:16>(v9804)
  t726 = extract<15:8>(v9804)
  t727 = extract<63:56>(v9846)
  t728 = extract<55:48>(v9846)
  t729 = extract<47:40>(v9846)
  t730 = extract<39:32>(v9846)
  t731 = extract<31:24>(v9846)
  t732 = extract<23:16>(v9846)
  t733 = extract<15:8>(v9846)
  t734 = extract<63:56>(v9863)
  t735 = extract<55:48>(v9863)
  t736 = extract<47:40>(v9863)
  t737 = extract<39:32>(v9863)
  t738 = extract<31:24>(v9863)
  t739 = extract<23:16>(v9863)
  t740 = extract<15:8>(v9863)
  t741 = (0xa216eba6 | extract<31:0>(v9958))
  t742 = extract<31:0>((v9587 + v9958))
  t743 = (v9968 - v9960)
  t744 = extract<63:56>(v9982)
  t745 = extract<55:48>(v9982)
  t746 = extract<47:40>(v9982)
  t747 = extract<39:32>(v9982)
  t748 = extract<31:24>(v9982)
  t749 = extract<23:16>(v9982)
  t750 = extract<15:8>(v9982)
  t751 = (v9968 & 0x7fffffff)
  t752 = (v9973 & 0x7fffffff)
  t753 = extract<31:0>((v10037 + v10028))
  t754 = (0x91d1ee3d | extract<31:0>(v10028))
  t755 = (0x2216eba6 - v10008)
  t756 = (v10016 - v10008)
  t757 = (v10053 + extract<31:0>(v10079))
  t758 = (v10098 & 0x7fffffff)
  t759 = (v10098 - v10056)
  t760 = (v10117 - extract<31:0>(v10096))
  t761 = (0x7fffffff & v10126)
  t762 = (0x11d1ee3d - v10109)
  t763 = (extract<31:0>(v10028) + extract<31:0>(v10079))
  t764 = (v10190 & 0x7fffffff)
  t765 = (v10135 - v10109)
  t766 = (v10056 + extract<31:0>(v10096))
  t767 = -(v10232)
  t768 = (v10241 & 0x7fffffff)
  t769 = (((0x1 + extract<7:0>(v10157)) + (((((~(v10073) & ~(v10077)) == 1) ? 0x1 : 0x0) & ((v10204 == 1) ? 0x1 : 0x0)) | (((~(v10182) & ~(v10186)) == 1) ? 0x1 : 0x0))) - ((((((~(v10090) & ~(v10094)) == 1) ? 0x1 : 0x0) & ((v10255 == 1) ? 0x1 : 0x0)) | (((~(v10224) & ~(v10228)) == 1) ? 0x1 : 0x0)) + (0x1 | extract<7:0>(v10157))))
  t770 = zext<?>(v10314)
  t771 = extract<63:56>(v10653)
  t772 = extract<55:48>(v10653)
  t773 = extract<47:40>(v10653)
  t774 = extract<39:32>(v10653)
  t775 = extract<31:24>(v10653)
  t776 = extract<23:16>(v10653)
  t777 = extract<15:8>(v10653)
  t778 = (v3493 >> 0x1e)
  t779 = extract<31:0>((v10714 + v10714))
  t780 = (extract<7:0>(v10706) | extract<7:0>((v10714 + v10714)))
  t781 = zext<?>(v10726)
  t782 = (v10727 << 0x1e)
  t783 = (v10730 >>a 0x1e)
  t784 = extract<31:0>((v10739 * 0x8))
  t785 = (v10746 & 0x3fff8)
  t786 = (v10738 & 0x3fff8)
  t787 = (v3483 >> 0x1b)
  t788 = (v10773 & 0x7)
  t789 = (v10759 << 0xf)
  t790 = (v10791 | v10751)
  t791 = (v10799 | v10781)
  t792 = (v3483 & 0x7fff)
  t793 = (v10841 << 0x3)
  t794 = (v3483 & 0x7ff8000)
  t795 = extract<31:0>((v10850 + (v10858 * 0x8)))
  t796 = (v10799 & 0x3ffffff8)
  t797 = (v10865 - v10849)
  t798 = (v10809 + zext<?>(v10878))
  t799 = (v10884 << 0x1e)
  t800 = extract<31:0>((v10896 + v10866))
  t801 = (v10903 + 0xc)
  t802 = (v10884 & 0x3fffffff)
  t803 = (v10906 & 0x7ffffffc)
  t804 = (v10923 - 0xc)
  t805 = (v10915 >> 0x1)
  t806 = -((extract<7:0>(v3527) & 0x1))
  t807 = zext<?>(v10975)
  t808 = (v10976 & 0xf)
  t809 = (v10759 >> 0xf)
  t810 = (v10751 - v10868)
  t811 = (v10915 - v10868)
  t812 = extract<63:56>(v11022)
  t813 = extract<55:48>(v11022)
  t814 = extract<47:40>(v11022)
  t815 = extract<39:32>(v11022)
  t816 = extract<31:24>(v11022)
  t817 = extract<23:16>(v11022)
  t818 = extract<15:8>(v11022)
  t819 = extract<63:56>(v11035)
  t820 = extract<55:48>(v11035)
  t821 = extract<47:40>(v11035)
  t822 = extract<39:32>(v11035)
  t823 = extract<31:24>(v11035)
  t824 = extract<23:16>(v11035)
  t825 = extract<15:8>(v11035)
  t826 = extract<63:56>(v11048)
  t827 = extract<55:48>(v11048)
  t828 = extract<47:40>(v11048)
  t829 = extract<39:32>(v11048)
  t830 = extract<31:24>(v11048)
  t831 = extract<23:16>(v11048)
  t832 = extract<15:8>(v11048)
  t833 = extract<63:56>(v11061)
  t834 = extract<55:48>(v11061)
  t835 = extract<47:40>(v11061)
  t836 = extract<39:32>(v11061)
  t837 = extract<31:24>(v11061)
  t838 = extract<23:16>(v11061)
  t839 = extract<15:8>(v11061)
  t840 = extract<63:56>(v10429)
  t841 = extract<55:48>(v10429)
  t842 = extract<47:40>(v10429)
  t843 = extract<39:32>(v10429)
  t844 = extract<31:24>(v10429)
  t845 = extract<23:16>(v10429)
  t846 = extract<15:8>(v10429)
  t847 = extract<63:56>(v11085)
  t848 = extract<55:48>(v11085)
  t849 = extract<47:40>(v11085)
  t850 = extract<39:32>(v11085)
  t851 = extract<31:24>(v11085)
  t852 = extract<23:16>(v11085)
  t853 = extract<15:8>(v11085)
  t854 = extract<31:0>((v10988 + (v10980 * 0x8)))
  t855 = ((extract<31:0>(v11010) + v11100) + zext<?>(v11014))
  t856 = (v11103 << 0x1d)
  t857 = (v11114 + v10950)
  t858 = (v11122 + extract<31:0>(v10946))
  t859 = (v11131 & 0x7fffffff)
  t860 = ((((v10940 == 1) ? 0x1 : 0x0) & ((v11168 == 1) ? 0x1 : 0x0)) + (extract<7:0>(v11103) >> 0x2))
  t861 = zext<?>(v11196)
  t862 = extract<63:56>(v11283)
  t863 = extract<55:48>(v11283)
  t864 = extract<47:40>(v11283)
  t865 = extract<39:32>(v11283)
  t866 = extract<31:24>(v11283)
  t867 = extract<23:16>(v11283)
  t868 = extract<15:8>(v11283)
  t869 = extract<63:56>(v11402)
  t870 = extract<55:48>(v11402)
  t871 = extract<47:40>(v11402)
  t872 = extract<39:32>(v11402)
  t873 = extract<31:24>(v11402)
  t874 = extract<23:16>(v11402)
  t875 = extract<15:8>(v11402)
  t876 = extract<63:56>(v11511)
  t877 = extract<55:48>(v11511)
  t878 = extract<47:40>(v11511)
  t879 = extract<39:32>(v11511)
  t880 = extract<31:24>(v11511)
  t881 = extract<23:16>(v11511)
  t882 = extract<15:8>(v11511)
  t883 = extract<63:56>(v11853)
  t884 = extract<55:48>(v11853)
  t885 = extract<47:40>(v11853)
  t886 = extract<39:32>(v11853)
  t887 = extract<31:24>(v11853)
  t888 = extract<23:16>(v11853)
  t889 = extract<15:8>(v11853)
  t890 = extract<63:56>(v12004)
  t891 = extract<55:48>(v12004)
  t892 = extract<47:40>(v12004)
  t893 = extract<39:32>(v12004)
  t894 = extract<31:24>(v12004)
  t895 = extract<23:16>(v12004)
  t896 = extract<15:8>(v12004)
  t897 = extract<63:56>(v12033)
  t898 = extract<55:48>(v12033)
  t899 = extract<47:40>(v12033)
  t900 = extract<39:32>(v12033)
  t901 = extract<31:24>(v12033)
  t902 = extract<23:16>(v12033)
  t903 = extract<15:8>(v12033)
  t904 = extract<7:0>(v12332)
  t905 = (0x2 * extract<7:0>(v12332))
  t906 = (0x3 * extract<7:0>(v12332))
  t907 = (0x4 * extract<7:0>(v12332))
  t908 = (0x5 * extract<7:0>(v12332))
  t909 = (0x6 * extract<7:0>(v12332))
  t910 = (0x7 * extract<7:0>(v12332))
  t911 = (0x8 * extract<7:0>(v12332))
  t912 = (0x9 * extract<7:0>(v12332))
  t913 = (0xa * extract<7:0>(v12332))
  t914 = (0xb * extract<7:0>(v12332))
  t915 = (0xc * extract<7:0>(v12332))
  t916 = (0xd * extract<7:0>(v12332))
  t917 = (0xe * extract<7:0>(v12332))
  t918 = (0xf * extract<7:0>(v12332))
  t919 = (0x10 * extract<7:0>(v12332))
  t920 = (0x11 * extract<7:0>(v12332))
  t921 = (0x12 * extract<7:0>(v12332))
  t922 = (0x13 * extract<7:0>(v12332))
  t923 = (0x14 * extract<7:0>(v12332))
  t924 = (0x15 * extract<7:0>(v12332))
  t925 = (0x16 * extract<7:0>(v12332))
  t926 = (0x17 * extract<7:0>(v12332))
  t927 = (0x18 * extract<7:0>(v12332))
  t928 = (0x19 * extract<7:0>(v12332))
  t929 = (0x1a * extract<7:0>(v12332))
  t930 = (0x1b * extract<7:0>(v12332))
  t931 = (0x1c * extract<7:0>(v12332))
  t932 = (0x1d * extract<7:0>(v12332))
  t933 = (0x1e * extract<7:0>(v12332))
  t934 = (0x1f * extract<7:0>(v12332))
  t935 = (0x20 * extract<7:0>(v12332))
  t936 = (0x21 * extract<7:0>(v12332))
  t937 = (0x22 * extract<7:0>(v12332))
  t938 = (0x23 * extract<7:0>(v12332))
  t939 = (0x24 * extract<7:0>(v12332))
  t940 = (0x25 * extract<7:0>(v12332))
  t941 = (0x26 * extract<7:0>(v12332))
  t942 = (0x27 * extract<7:0>(v12332))
  t943 = (0x28 * extract<7:0>(v12332))
  t944 = (0x29 * extract<7:0>(v12332))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14133672f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140da6971: mov rbp, rsp
    rbp = v2770;

    // 0x140da697b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140da6986: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140da6992: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140da699e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140da69a6: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140da69de: mov r8, rdi
    r8 = v2873;

    // 0x140da69eb: mov rdx, rdi
    rdx = v2879;

    // 0x140da6a0a: imul rsi, r8
    rsi = v2899;

    // 0x140da6a18: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140da6a24: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140da6a30: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140da6a3c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140da6a4b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140da6a57: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140da6a63: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140da6a72: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140da6a81: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x140da6a90: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140da6aba: mov rdx, rdi
    rdx = v2879;

    // 0x140da6acd: imul rsi, r8
    rsi = v3108;

    // 0x140da6b0d: mov rax, qword ptr [rdx + rax]
    rax = v3158;

    // 0x140da6b22: mov rax, rdi
    rax = v2879;

    // 0x140da6b65: imul rsi, r8
    rsi = v3224;

    // 0x140da6b7c: mov r9, rdi
    r9 = v2879;

    // 0x140da6b8f: imul rsi, r8
    rsi = v3324;

    // 0x140da6bec: add rcx, r8
    rcx = v3424;

    // 0x140da6c02: imul r8, r15
    r8 = t1;

    // 0x140da6c13: mov esi, r8d
    rsi = t2;

    // 0x140da6c16: and esi, r9d
    rsi = t3;

    // 0x140da6c19: lea ebx, [r8 + 1]
    rbx = t4;

    // 0x140da6c23: and ebx, r9d
    rbx = t5;

    // 0x140da6c26: shr r8, 0x1f
    r8 = t6;

    // 0x140da6c37: seta sil
    rsi = t7;

    // 0x140da6c3b: add esi, r8d
    rsi = t8;

    // 0x140da6c45: shl esi, 0x1f
    rsi = t9;

    // 0x140da6c48: or esi, ebx
    rsi = t10;

    // 0x140da6c50: sub esi, edx
    rsi = t11;

    // 0x140da6c52: add esi, 0xc0acd62d
    rsi = t12;

    // 0x140da6c7d: mov rcx, rdi
    rcx = v2879;

    // 0x140da6c93: mov rsi, rax
    rsi = v3370;

    // 0x140da6ca9: add r8, rdx
    r8 = v3683;

    // 0x140da6cde: imul rdx, qword ptr [rbp - 8]
    rdx = v3749;

    // 0x140da6d03: imul rcx, r13
    rcx = v3788;

    // 0x140da6d24: add rdx, rax
    rdx = v3834;

    // 0x140da6d30: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3029;

    // 0x140da6d37: mov rcx, r14
    rcx = v3867;

    // 0x140da6d3a: and rcx, rax
    rcx = t13;

    // 0x140da6d3d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3003;

    // 0x140da6d41: mov rdx, r13
    rdx = v3878;

    // 0x140da6d4e: shr r14, 0x1c
    r14 = t14;

    // 0x140da6d52: and r14, rax
    r14 = t15;

    // 0x140da6d59: mov rax, rcx
    rax = v3871;

    // 0x140da6d5c: mov rsi, rdx
    rsi = v3882;

    // 0x140da6d67: mov rdx, rax
    rdx = v3943;

    // 0x140da6d6e: mov rax, rcx
    rax = v3871;

    // 0x140da6d7d: mov r11, r14
    r11 = v3910;

    // 0x140da6d84: mov rdi, r11
    rdi = v3986;

    // 0x140da6d8b: add rdi, rdx
    rdi = v3947;

    // 0x140da6d8e: mov rsi, rdi
    rsi = v3999;

    // 0x140da6d91: add rdi, rax
    rdi = v3977;

    // 0x140da6d96: mov r10, qword ptr [rbp - 0x78]
    r10 = v3016;

    // 0x140da6d9f: lea r9d, [rdi + r10]
    r9 = t16;

    // 0x140da6daa: mov r12d, r9d
    r12 = t16;

    // 0x140da6dad: sub r9d, eax
    r9 = t16;

    // 0x140da6dc7: mov rax, r10
    rax = v4019;

    // 0x140da6dca: shr rax, 0x15
    rax = t17;

    // 0x140da6dce: mov rsi, rdi
    rsi = v4009;

    // 0x140da6ddc: mov r15d, r10d
    r15 = t18;

    // 0x140da6ddf: and r15d, ebx
    r15 = t19;

    // 0x140da6de2: and r12d, ebx
    r12 = t20;

    // 0x140da6de5: and r9d, ebx
    r9 = t21;

    // 0x140da6de8: mov rdx, r10
    rdx = v4019;

    // 0x140da6deb: shr rdx, 0x16
    rdx = t22;

    // 0x140da6df3: lea eax, [rsi + rdx]
    rax = t23;

    // 0x140da6df6: and edx, ebx
    rdx = t24;

    // 0x140da6e0a: add eax, ecx
    rax = t23;

    // 0x140da6e0c: mov r12d, eax
    r12 = t23;

    // 0x140da6e0f: and r12d, ebx
    r12 = t25;

    // 0x140da6e12: sub eax, edi
    rax = t23;

    // 0x140da6e14: sub eax, r15d
    rax = t23;

    // 0x140da6e17: and ebx, eax
    rbx = t26;

    // 0x140da6e19: shl rax, 0x16
    rax = t27;

    // 0x140da6e1d: or r9, rax
    r9 = t28;

    // 0x140da6e27: shr r10, 0x2c
    r10 = t29;

    // 0x140da6e37: seta al
    rax = t30;

    // 0x140da6e4c: or r9d, eax
    r9 = t31;

    // 0x140da6e53: mov rax, qword ptr [rbp - 0xf8]
    rax = v3029;

    // 0x140da6e5a: shr rax, 0x38
    rax = t32;

    // 0x140da6e62: mov r13, qword ptr [rbp - 0x48]
    r13 = v3003;

    // 0x140da6e6f: mov rsi, r8
    rsi = v4080;

    // 0x140da6e7a: mov r10, qword ptr [rbp - 0x10]
    r10 = v3962;

    // 0x140da6e84: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4062;

    // 0x140da6eb0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3016;

    // 0x140da6eb4: shr rcx, 0x2b
    rcx = t33;

    // 0x140da6ede: add esi, dword ptr [rbp - 0xb8]
    rsi = t34;

    // 0x140da6ee4: add esi, eax
    rsi = t34;

    // 0x140da6ee6: add esi, r9d
    rsi = t35;

    // 0x140da6ee9: sub esi, ebx
    rsi = t35;

    // 0x140da6ef5: and rax, qword ptr [rbp - 0xe8]
    rax = t36;

    // 0x140da6efc: shl rsi, 0x2c
    rsi = t37;

    // 0x140da6f00: or rax, rsi
    rax = t38;

    // 0x140da6f0a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3190;

    // 0x140da6f0e: sub rax, rcx
    rax = t39;

    // 0x140da6f11: mov r15, qword ptr [rbp - 8]
    r15 = v2875;

    // 0x140da6f15: imul rax, r15
    rax = v4652;

    // 0x140da6f19: add rax, rcx
    rax = t40;

    // 0x140da6f1c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3003;

    // 0x140da6f2b: mov r12, qword ptr [rbp - 0x40]
    r12 = v2833;

    // 0x140da6f42: add rsi, rdx
    rsi = v4710;

    // 0x140da6f45: mov rdx, rdi
    rdx = v4674;

    // 0x140da6f55: add rdx, rsi
    rdx = v4714;

    // 0x140da6f7d: mov r9, rdx
    r9 = v4742;

    // 0x140da6f84: mov r8, rdx
    r8 = v4742;

    // 0x140da6fc6: mov r11, rdx
    r11 = v4742;

    // 0x140da7011: mov r9, qword ptr [rbp - 0x28]
    r9 = v3691;

    // 0x140da7050: mov rcx, rdx
    rcx = v5098;

    // 0x140da7053: sub rcx, rax
    rcx = t41;

    // 0x140da7056: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5118;

    // 0x140da705b: add rcx, rax
    rcx = t42;

    // 0x140da7068: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3846;

    // 0x140da7084: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2977;

    // 0x140da709b: imul rdx, r15
    rdx = v5184;

    // 0x140da70f2: mov rdx, rax
    rdx = v5265;

    // 0x140da70fc: mov rcx, rdx
    rcx = v5283;

    // 0x140da7103: mov rdi, rdx
    rdi = v5283;

    // 0x140da711a: mov r10, rax
    r10 = v5265;

    // 0x140da7124: mov rcx, r10
    rcx = v5330;

    // 0x140da712b: mov rdx, r10
    rdx = v5330;

    // 0x140da7146: mov rcx, r11
    rcx = v5261;

    // 0x140da7174: mov r15, rbx
    r15 = v5441;

    // 0x140da719c: mov rbx, rax
    rbx = v5265;

    // 0x140da71a6: mov rcx, rbx
    rcx = v5496;

    // 0x140da71ad: mov r14, rbx
    r14 = v5496;

    // 0x140da71e7: mov rcx, rax
    rcx = v5568;

    // 0x140da71ee: mov rbx, rax
    rbx = v5568;

    // 0x140da723e: mov rcx, r15
    rcx = v5448;

    // 0x140da7252: mov rdx, r12
    rdx = v5241;

    // 0x140da726b: mov rsi, r11
    rsi = v5261;

    // 0x140da7428: mov rax, r11
    rax = v6495;

    // 0x140da742e: mov r12, qword ptr [rbp - 8]
    r12 = v2875;

    // 0x140da7432: imul rax, r12
    rax = v6499;

    // 0x140da7444: mov rsi, rbx
    rsi = v6513;

    // 0x140da744e: mov rcx, rsi
    rcx = v6526;

    // 0x140da7455: mov rax, rsi
    rax = v6526;

    // 0x140da7470: mov rsi, rbx
    rsi = v6513;

    // 0x140da747a: mov rcx, rsi
    rcx = v6577;

    // 0x140da7481: mov r8, rsi
    r8 = v6577;

    // 0x140da74ac: mov rsi, rbx
    rsi = v6513;

    // 0x140da74b6: mov rcx, rsi
    rcx = v6644;

    // 0x140da74bd: mov r8, rsi
    r8 = v6644;

    // 0x140da74e5: mov r15, qword ptr [rbp - 0x68]
    r15 = v2964;

    // 0x140da74e9: sub rdx, r15
    rdx = t43;

    // 0x140da74f1: mov r10, rsi
    r10 = v6714;

    // 0x140da750e: mov r8, rbx
    r8 = v6513;

    // 0x140da7518: mov rcx, r8
    rcx = v6761;

    // 0x140da751f: mov r9, r8
    r9 = v6761;

    // 0x140da7551: or rax, r10
    rax = v6721;

    // 0x140da7554: imul rdx, rax
    rdx = v6704;

    // 0x140da7558: mov r10, rax
    r10 = v6840;

    // 0x140da755b: add rdx, r15
    rdx = t44;

    // 0x140da7568: mov r8, qword ptr [rbp - 0x40]
    r8 = v2833;

    // 0x140da756f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2977;

    // 0x140da7573: mov rcx, rsi
    rcx = v6872;

    // 0x140da7576: sub rcx, rdx
    rcx = t45;

    // 0x140da7579: add rcx, rax
    rcx = t46;

    // 0x140da757c: mov rdi, r11
    rdi = v6495;

    // 0x140da757f: sub r11, rdx
    r11 = t47;

    // 0x140da7582: imul r11, r12
    r11 = v6894;

    // 0x140da7586: sub rcx, r11
    rcx = t48;

    // 0x140da7593: add r12, rcx
    r12 = t49;

    // 0x140da7596: add r11, rdx
    r11 = t50;

    // 0x140da75a6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2831;

    // 0x140da75e4: mov rdx, rbx
    rdx = v6513;

    // 0x140da75ee: mov rcx, rdx
    rcx = v7007;

    // 0x140da75f5: mov rax, rdx
    rax = v7007;

    // 0x140da760c: mov r8, rbx
    r8 = v6513;

    // 0x140da7616: mov rcx, r8
    rcx = v7054;

    // 0x140da761d: mov rdx, r8
    rdx = v7054;

    // 0x140da763f: mov rdi, rbx
    rdi = v6513;

    // 0x140da764d: mov rcx, rdi
    rcx = v7127;

    // 0x140da7654: mov r8, rdi
    r8 = v7127;

    // 0x140da7682: mov rax, qword ptr [rbp - 0x18]
    rax = v3370;

    // 0x140da76a0: mov rdi, rbx
    rdi = v6513;

    // 0x140da76aa: mov rcx, rdi
    rcx = v7229;

    // 0x140da76b1: mov r8, rdi
    r8 = v7229;

    // 0x140da76b8: shr r8, cl
    r8 = v7244;

    // 0x140da76e1: mov rdi, r15
    rdi = v6702;

    // 0x140da76e4: xor rdi, rsi
    rdi = t51;

    // 0x140da76e7: imul rdi, rsi
    rdi = t52;

    // 0x140da76eb: mov rcx, rdi
    rcx = v7306;

    // 0x140da76ee: shr rcx, 0x3c
    rcx = t53;

    // 0x140da76f2: mov rdx, rdi
    rdx = v7306;

    // 0x140da76f5: shr rdx, 0x20
    rdx = t54;

    // 0x140da76f9: shr rdx, cl
    rdx = t55;

    // 0x140da7705: xor rdx, rdi
    rdx = t56;

    // 0x140da7708: imul rdx, rsi
    rdx = t57;

    // 0x140da7716: mov rsi, r15
    rsi = v6702;

    // 0x140da7719: xor rsi, rax
    rsi = t58;

    // 0x140da771c: imul rsi, rax
    rsi = t59;

    // 0x140da7720: mov rcx, rsi
    rcx = v7375;

    // 0x140da7723: shr rcx, 0x3c
    rcx = t60;

    // 0x140da7727: mov r8, rsi
    r8 = v7375;

    // 0x140da772a: shr r8, 0x20
    r8 = t61;

    // 0x140da772e: shr r8, cl
    r8 = t62;

    // 0x140da7731: xor r8, rsi
    r8 = t63;

    // 0x140da7734: imul r8, rax
    r8 = t64;

    // 0x140da7738: xor rdx, r8
    rdx = t65;

    // 0x140da7745: xor rax, rdx
    rax = t66;

    // 0x140da7752: mov rdi, r15
    rdi = v6702;

    // 0x140da7755: xor rdi, rsi
    rdi = t67;

    // 0x140da7758: imul rdi, rsi
    rdi = t68;

    // 0x140da775c: mov rcx, rdi
    rcx = v7442;

    // 0x140da775f: shr rcx, 0x3c
    rcx = t69;

    // 0x140da7763: mov rdx, rdi
    rdx = v7442;

    // 0x140da7766: shr rdx, 0x20
    rdx = t70;

    // 0x140da776a: shr rdx, cl
    rdx = t71;

    // 0x140da776d: xor rdx, rdi
    rdx = t72;

    // 0x140da7770: imul rdx, rsi
    rdx = t73;

    // 0x140da7774: xor rdx, r8
    rdx = t74;

    // 0x140da7781: mov rdi, r15
    rdi = v6702;

    // 0x140da7784: xor rdi, rsi
    rdi = t75;

    // 0x140da7787: imul rdi, rsi
    rdi = t76;

    // 0x140da778b: mov rcx, rdi
    rcx = v7500;

    // 0x140da778e: shr rcx, 0x3c
    rcx = t77;

    // 0x140da7792: mov r9, rdi
    r9 = v7500;

    // 0x140da7795: shr r9, 0x20
    r9 = t78;

    // 0x140da7799: shr r9, cl
    r9 = t79;

    // 0x140da77a6: xor rcx, rdx
    rcx = t80;

    // 0x140da77a9: or rcx, rax
    rcx = t81;

    // 0x140da77ac: xor r9, rdi
    r9 = t82;

    // 0x140da77af: imul r9, rsi
    r9 = t83;

    // 0x140da77b3: xor r9, r8
    r9 = t84;

    // 0x140da77c0: xor rax, r9
    rax = t85;

    // 0x140da77c3: or r10, rbx
    r10 = v6851;

    // 0x140da77d0: mov rsi, r10
    rsi = v7572;

    // 0x140da77d3: mov rdi, r10
    rdi = v7572;

    // 0x140da77da: imul rsi, rdx
    rsi = v7579;

    // 0x140da77e2: mov r10, qword ptr [rbp - 8]
    r10 = v2875;

    // 0x140da77ff: imul rsi, rdi
    rsi = v7626;

    // 0x140da7818: imul rdi, rdx
    rdi = v7640;

    // 0x140da7825: or rax, rcx
    rax = t86;

    // 0x140da7830: sete dl
    rdx = t87;

    // 0x140da7833: mov r9, rdx
    r9 = v7703;

    // 0x140da7840: mov rdx, r15
    rdx = v6702;

    // 0x140da7843: xor rdx, rax
    rdx = t88;

    // 0x140da7846: imul rdx, rax
    rdx = t89;

    // 0x140da784a: mov rcx, rdx
    rcx = v7718;

    // 0x140da784d: shr rcx, 0x3c
    rcx = t90;

    // 0x140da7851: mov r11, rdx
    r11 = v7718;

    // 0x140da7854: shr r11, 0x20
    r11 = t91;

    // 0x140da7858: shr r11, cl
    r11 = t92;

    // 0x140da7866: and r9d, r10d
    r9 = t93;

    // 0x140da7869: mov r14, r9
    r14 = v7761;

    // 0x140da7870: xor r11, rdx
    r11 = t94;

    // 0x140da7873: imul r11, rax
    r11 = t95;

    // 0x140da7881: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3016;

    // 0x140da7885: mov r10, rdx
    r10 = v7794;

    // 0x140da7888: xor r10, r9
    r10 = t96;

    // 0x140da788b: imul r10, r9
    r10 = t97;

    // 0x140da788f: mov rcx, r10
    rcx = v7805;

    // 0x140da7892: shr rcx, 0x3c
    rcx = t98;

    // 0x140da7896: mov rax, r10
    rax = v7805;

    // 0x140da7899: shr rax, 0x20
    rax = t99;

    // 0x140da789d: shr rax, cl
    rax = t100;

    // 0x140da78a0: xor r11, r8
    r11 = t101;

    // 0x140da78a3: mov r15, r11
    r15 = v7834;

    // 0x140da78ad: xor rax, r10
    rax = t102;

    // 0x140da78b0: imul rax, r9
    rax = t103;

    // 0x140da78be: mov r9, rdx
    r9 = v7794;

    // 0x140da78c1: xor r9, r8
    r9 = t104;

    // 0x140da78c4: imul r9, r8
    r9 = t105;

    // 0x140da78c8: mov rcx, r9
    rcx = v7876;

    // 0x140da78cb: shr rcx, 0x3c
    rcx = t106;

    // 0x140da78cf: mov r10, r9
    r10 = v7876;

    // 0x140da78d2: shr r10, 0x20
    r10 = t107;

    // 0x140da78d6: shr r10, cl
    r10 = t108;

    // 0x140da78d9: xor r10, r9
    r10 = t109;

    // 0x140da78dc: imul r10, r8
    r10 = t110;

    // 0x140da78e0: xor r10, rax
    r10 = t111;

    // 0x140da78ed: xor r8, r10
    r8 = t112;

    // 0x140da78fa: mov r10, rdx
    r10 = v7794;

    // 0x140da78fd: mov r12, rdx
    r12 = v7794;

    // 0x140da7900: xor r10, r9
    r10 = t113;

    // 0x140da7903: imul r10, r9
    r10 = t114;

    // 0x140da7907: mov rcx, r10
    rcx = v7945;

    // 0x140da790a: shr rcx, 0x3c
    rcx = t115;

    // 0x140da790e: mov r11, r10
    r11 = v7945;

    // 0x140da7911: shr r11, 0x20
    r11 = t116;

    // 0x140da7915: shr r11, cl
    r11 = t117;

    // 0x140da7918: xor r11, r10
    r11 = t118;

    // 0x140da791b: imul r11, r9
    r11 = t119;

    // 0x140da791f: xor r11, rax
    r11 = t120;

    // 0x140da792c: xor rcx, r11
    rcx = t121;

    // 0x140da793c: add rbx, r15
    rbx = t122;

    // 0x140da793f: add rbx, rsi
    rbx = t123;

    // 0x140da7942: imul rbx, r14
    rbx = t124;

    // 0x140da7946: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3261;

    // 0x140da794d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x140da7954: sub rsi, rbx
    rsi = t125;

    // 0x140da7961: add r11, rsi
    r11 = t126;

    // 0x140da796c: imul r11, r9
    r11 = v8054;

    // 0x140da7970: or rcx, r8
    rcx = t127;

    // 0x140da7973: sete r8b
    r8 = t128;

    // 0x140da7977: and r8b, dl
    r8 = t129;

    // 0x140da7984: mov r10, r12
    r10 = v7936;

    // 0x140da7987: xor r10, r9
    r10 = t130;

    // 0x140da798a: imul r10, r9
    r10 = t131;

    // 0x140da798e: mov rcx, r10
    rcx = v8106;

    // 0x140da7991: shr rcx, 0x3c
    rcx = t132;

    // 0x140da7995: mov r14, r10
    r14 = v8106;

    // 0x140da7998: shr r14, 0x20
    r14 = t133;

    // 0x140da799c: shr r14, cl
    r14 = t134;

    // 0x140da799f: xor r14, r10
    r14 = t135;

    // 0x140da79a2: imul r14, r9
    r14 = t136;

    // 0x140da79a6: xor r14, rax
    r14 = t137;

    // 0x140da79b8: sete dl
    rdx = t138;

    // 0x140da79c5: mov r10, r12
    r10 = v7936;

    // 0x140da79c8: xor r10, r9
    r10 = t139;

    // 0x140da79cb: imul r10, r9
    r10 = t140;

    // 0x140da79cf: mov rcx, r10
    rcx = v8183;

    // 0x140da79d2: shr rcx, 0x3c
    rcx = t141;

    // 0x140da79d6: mov r14, r10
    r14 = v8183;

    // 0x140da79d9: shr r14, 0x20
    r14 = t142;

    // 0x140da79dd: shr r14, cl
    r14 = t143;

    // 0x140da79e0: movzx ecx, r8b
    rcx = t144;

    // 0x140da79e4: and edx, ecx
    rdx = t145;

    // 0x140da79ea: xor r14, r10
    r14 = t146;

    // 0x140da79ed: imul r14, r9
    r14 = t147;

    // 0x140da79f1: xor r14, rax
    r14 = t148;

    // 0x140da79fb: lea rax, [rsi + r14]
    rax = t149;

    // 0x140da79ff: sub rax, r11
    rax = t150;

    // 0x140da7a0c: add r10, rax
    r10 = t151;

    // 0x140da7a0f: imul r10, rdx
    r10 = t152;

    // 0x140da7a13: lea r8, [r11 + r10]
    r8 = t153;

    // 0x140da7a17: mov r9, rsi
    r9 = v8044;

    // 0x140da7a1a: sub r9, r8
    r9 = t154;

    // 0x140da7a27: mov rax, qword ptr [rbp - 0x48]
    rax = v3003;

    // 0x140da7a2b: mov r15, rax
    r15 = v8302;

    // 0x140da7a2e: xor r15, r14
    r15 = v8300;

    // 0x140da7a35: mov rcx, r15
    rcx = v8313;

    // 0x140da7a3c: mov r12, r15
    r12 = v8313;

    // 0x140da7a50: add rdx, r9
    rdx = t155;

    // 0x140da7a64: mov r14, rax
    r14 = v8302;

    // 0x140da7a67: mov r13, rax
    r13 = v8302;

    // 0x140da7a6a: xor r14, r9
    r14 = v8363;

    // 0x140da7a71: mov rcx, r14
    rcx = v8376;

    // 0x140da7a78: mov r15, r14
    r15 = v8376;

    // 0x140da7a89: mov r14, qword ptr [rbp - 0x18]
    r14 = v3370;

    // 0x140da7ac2: mov r15, r13
    r15 = v8367;

    // 0x140da7ac5: mov rdi, r13
    rdi = v8367;

    // 0x140da7ac8: xor r15, r14
    r15 = v8477;

    // 0x140da7acf: mov rcx, r15
    rcx = v8490;

    // 0x140da7ad6: mov r13, r15
    r13 = v8490;

    // 0x140da7b08: mov rax, rdi
    rax = v8481;

    // 0x140da7b0b: xor rax, r15
    rax = v8556;

    // 0x140da7b12: mov rcx, rax
    rcx = v8567;

    // 0x140da7b19: mov r13, rax
    r13 = v8567;

    // 0x140da7b48: mov r15, rax
    r15 = v8635;

    // 0x140da7b59: mov r9, rdi
    r9 = v8481;

    // 0x140da7b5c: xor r9, rax
    r9 = v8655;

    // 0x140da7b63: mov rcx, r9
    rcx = v8666;

    // 0x140da7b6a: mov r14, r9
    r14 = v8666;

    // 0x140da7b85: add rsi, r14
    rsi = t156;

    // 0x140da7b88: sub rsi, r11
    rsi = t157;

    // 0x140da7b8b: sub rsi, r10
    rsi = t158;

    // 0x140da7b8e: sub rsi, rdx
    rsi = v8740;

    // 0x140da7b9b: add rax, rsi
    rax = t159;

    // 0x140da7b9e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2792;

    // 0x140da7bc4: add rcx, rbx
    rcx = t160;

    // 0x140da7bc7: add rcx, r8
    rcx = t161;

    // 0x140da7bca: add rcx, rdx
    rcx = v8810;

    // 0x140da7bd1: add rcx, rax
    rcx = v8818;

    // 0x140da7bd8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6513;

    // 0x140da7c2a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2805;

    // 0x140da7c31: imul rcx, r14
    rcx = t162;

    // 0x140da7c35: add rcx, r8
    rcx = t163;

    // 0x140da7c38: mov r13, qword ptr [rbp - 0x60]
    r13 = v7572;

    // 0x140da7c3c: imul rcx, r13
    rcx = v8948;

    // 0x140da7c40: add rdx, rcx
    rdx = t164;

    // 0x140da7c43: sub r8, rcx
    r8 = t165;

    // 0x140da7c50: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2833;

    // 0x140da7c64: add rdi, r8
    rdi = t166;

    // 0x140da7c67: mov r15, qword ptr [rbp - 0x28]
    r15 = v7648;

    // 0x140da7c6b: imul rdi, r15
    rdi = v8999;

    // 0x140da7c6f: lea rsi, [r8 + r14]
    rsi = t167;

    // 0x140da7c73: sub rsi, rdi
    rsi = t168;

    // 0x140da7c76: mov r11, rsi
    r11 = v9015;

    // 0x140da7c79: imul r11, qword ptr [rbp - 8]
    r11 = t169;

    // 0x140da7c8f: add rcx, r8
    rcx = t170;

    // 0x140da7c92: sub rcx, rdi
    rcx = t171;

    // 0x140da7c95: sub rcx, r11
    rcx = t172;

    // 0x140da7ca2: add r9, rcx
    r9 = t173;

    // 0x140da7ca5: add rdx, rdi
    rdx = t174;

    // 0x140da7ca8: mov r12, qword ptr [rbp - 0x30]
    r12 = v8062;

    // 0x140da7cac: imul r9, r12
    r9 = v9072;

    // 0x140da7cb0: lea rcx, [r11 + r9]
    rcx = t175;

    // 0x140da7cb4: add rdx, rcx
    rdx = t176;

    // 0x140da7cb7: sub rsi, rcx
    rsi = t177;

    // 0x140da7cc2: mov r10, qword ptr [rbp - 0x70]
    r10 = v5261;

    // 0x140da7cd3: imul rcx, r14
    rcx = t178;

    // 0x140da7cd7: add r10, r8
    r10 = t179;

    // 0x140da7cda: add rcx, r8
    rcx = t180;

    // 0x140da7cdd: sub r10, rdi
    r10 = t181;

    // 0x140da7ce0: sub rcx, rdi
    rcx = t182;

    // 0x140da7ce3: sub r10, r11
    r10 = t183;

    // 0x140da7ce6: sub rcx, r11
    rcx = t184;

    // 0x140da7ce9: sub r10, r9
    r10 = t185;

    // 0x140da7cec: sub rcx, r9
    rcx = t186;

    // 0x140da7cef: mov r9, qword ptr [rbp - 0x68]
    r9 = v8217;

    // 0x140da7cf3: imul rsi, r9
    rsi = t187;

    // 0x140da7cf7: add rdx, rsi
    rdx = t188;

    // 0x140da7cfa: sub r10, rsi
    r10 = t189;

    // 0x140da7cfd: sub rcx, rsi
    rcx = t190;

    // 0x140da7d00: mov r14, qword ptr [rbp - 0x38]
    r14 = v8427;

    // 0x140da7d08: add rdx, r10
    rdx = v9214;

    // 0x140da7d0b: sub rcx, r10
    rcx = v9230;

    // 0x140da7d0e: mov r10, qword ptr [rbp - 0x18]
    r10 = v8635;

    // 0x140da7d16: add rcx, rdx
    rcx = v9244;

    // 0x140da7d2a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2818;

    // 0x140da7d31: imul rcx, r8
    rcx = t191;

    // 0x140da7d35: mov rdx, r13
    rdx = v8956;

    // 0x140da7d38: imul rdx, r8
    rdx = v9287;

    // 0x140da7d46: imul rax, rdx
    rax = t192;

    // 0x140da7d4a: add rax, rcx
    rax = t193;

    // 0x140da7d57: imul rsi, rdx
    rsi = t194;

    // 0x140da7d65: mov rcx, r8
    rcx = v9287;

    // 0x140da7d68: imul rcx, rdx
    rcx = t195;

    // 0x140da7d79: add rdi, rcx
    rdi = t196;

    // 0x140da7d86: add r13, rdi
    r13 = t197;

    // 0x140da7d89: add rcx, qword ptr [rbp - 0xd8]
    rcx = t198;

    // 0x140da7d93: imul rdx, r8
    rdx = t199;

    // 0x140da7da1: imul rdi, r8
    rdi = t200;

    // 0x140da7da5: add r13, rsi
    r13 = t201;

    // 0x140da7da8: imul r13, r15
    r13 = v9379;

    // 0x140da7dac: mov r8, r15
    r8 = v9007;

    // 0x140da7daf: sub rsi, r13
    rsi = t202;

    // 0x140da7db2: add rdx, rsi
    rdx = t203;

    // 0x140da7db5: add rcx, rsi
    rcx = t204;

    // 0x140da7db8: add rdi, rsi
    rdi = t205;

    // 0x140da7dbb: add r13, rax
    r13 = t206;

    // 0x140da7dbe: mov r15, qword ptr [rbp - 8]
    r15 = v7761;

    // 0x140da7dc2: or r15, r12
    r15 = t207;

    // 0x140da7dc5: or r15, r9
    r15 = t208;

    // 0x140da7dc8: imul rdx, r15
    rdx = t209;

    // 0x140da7dcc: sub rcx, rdx
    rcx = t210;

    // 0x140da7dcf: sub rdi, rdx
    rdi = t211;

    // 0x140da7dd2: add r13, rdx
    r13 = t212;

    // 0x140da7dd9: sub rdi, rcx
    rdi = v9461;

    // 0x140da7ddc: add r13, rcx
    r13 = v9469;

    // 0x140da7ddf: mov r9, r10
    r9 = v9260;

    // 0x140da7de6: add r13, rdi
    r13 = v9489;

    // 0x140da7df0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5973;

    // 0x140da7dfb: mov rax, qword ptr [rbp - 0xa0]
    rax = v5448;

    // 0x140da7e12: mov rax, qword ptr [rbp - 0x138]
    rax = v6379;

    // 0x140da7e20: mov rsi, rcx
    rsi = v9558;

    // 0x140da7e2a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5868;

    // 0x140da7e35: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5261;

    // 0x140da7e50: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6300;

    // 0x140da7e5b: or rax, rcx
    rax = v9607;

    // 0x140da7e70: mov rdx, rsi
    rdx = v9565;

    // 0x140da7e77: add rsi, rax
    rsi = v9565;

    // 0x140da7e7e: add rax, rdx
    rax = v9646;

    // 0x140da7e8b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2951;

    // 0x140da7e92: imul rcx, rdx
    rcx = t213;

    // 0x140da7e96: add rdx, rax
    rdx = t214;

    // 0x140da7e99: add rcx, rax
    rcx = t215;

    // 0x140da7eb8: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7572;

    // 0x140da7ebc: imul rax, rdi
    rax = v9696;

    // 0x140da7ec0: sub rdx, rax
    rdx = t216;

    // 0x140da7ec3: sub rcx, rax
    rcx = t217;

    // 0x140da7ec9: mov rax, r15
    rax = v9442;

    // 0x140da7ecc: mov r10, r15
    r10 = v9442;

    // 0x140da7ecf: mov rsi, r8
    rsi = v9391;

    // 0x140da7ed2: or rax, r8
    rax = t218;

    // 0x140da7ed9: imul rdx, rax
    rdx = t219;

    // 0x140da7edd: sub rcx, rdx
    rcx = t220;

    // 0x140da7ee0: add r11, rdx
    r11 = t221;

    // 0x140da7ee3: mov rax, r9
    rax = v9497;

    // 0x140da7ee6: or rax, r14
    rax = v9238;

    // 0x140da7ef4: add r11, rcx
    r11 = v9772;

    // 0x140da7efe: mov r8, rdi
    r8 = v9706;

    // 0x140da7f01: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2990;

    // 0x140da7f08: imul r8, rcx
    r8 = v9825;

    // 0x140da7f16: mov rdx, r8
    rdx = v9827;

    // 0x140da7f19: imul r8, rax
    r8 = t222;

    // 0x140da7f20: imul rax, rcx
    rax = t223;

    // 0x140da7f35: imul rdx, rax
    rdx = t224;

    // 0x140da7f44: imul r9, rcx
    r9 = t225;

    // 0x140da7f48: imul rcx, rax
    rcx = t226;

    // 0x140da7f61: add r9, r8
    r9 = t227;

    // 0x140da7f71: add r12, r9
    r12 = t228;

    // 0x140da7f74: imul r12, rsi
    r12 = v9926;

    // 0x140da7f78: sub r8, r12
    r8 = t229;

    // 0x140da7f7b: add r8, rcx
    r8 = t230;

    // 0x140da7f7e: mov rdi, rbx
    rdi = v9587;

    // 0x140da7f83: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3029;

    // 0x140da7f8a: or eax, r13d
    rax = t231;

    // 0x140da7f8d: lea r11d, [rbx + r13]
    r11 = t232;

    // 0x140da7f91: mov ebx, r11d
    rbx = t232;

    // 0x140da7f94: sub r11d, eax
    r11 = t233;

    // 0x140da7f97: imul r10, r8
    r10 = t234;

    // 0x140da7fab: and ebx, eax
    rbx = t235;

    // 0x140da7fad: and r11d, eax
    r11 = t236;

    // 0x140da7fb6: mov rsi, r13
    rsi = v9958;

    // 0x140da7fb9: shr rsi, 0x1f
    rsi = t237;

    // 0x140da7fbd: mov rax, rdi
    rax = v9954;

    // 0x140da7fca: lea r10d, [rax + rsi]
    r10 = t238;

    // 0x140da7fce: or eax, esi
    rax = t239;

    // 0x140da7fd4: seta dl
    rdx = t240;

    // 0x140da7fdc: seta cl
    rcx = t241;

    // 0x140da7fdf: add r10d, edx
    r10 = t242;

    // 0x140da7fe2: mov ebx, r10d
    rbx = t242;

    // 0x140da7fe5: and ebx, r14d
    rbx = t243;

    // 0x140da7fe8: sub r10d, eax
    r10 = t244;

    // 0x140da7feb: sub r10d, ecx
    r10 = t245;

    // 0x140da7fee: and r14d, r10d
    r14 = t246;

    // 0x140da7ff1: shl r10, 0x1f
    r10 = t247;

    // 0x140da7ff5: or r11, r10
    r11 = t248;

    // 0x140da7ff8: shr r13, 0x3e
    r13 = t249;

    // 0x140da8003: or r10b, r13b
    r10 = t250;

    // 0x140da8009: seta r15b
    r15 = t251;

    // 0x140da800d: add esi, edx
    rsi = t252;

    // 0x140da8015: sete sil
    rsi = t253;

    // 0x140da8019: and dl, sil
    rdx = t254;

    // 0x140da801c: or dl, r15b
    rdx = t255;

    // 0x140da8022: seta bl
    rbx = t256;

    // 0x140da8025: add eax, ecx
    rax = t257;

    // 0x140da8027: neg eax
    rax = t258;

    // 0x140da802e: sete al
    rax = t259;

    // 0x140da8031: add dil, r13b
    rdi = t260;

    // 0x140da8034: add dil, dl
    rdi = t261;

    // 0x140da8037: and cl, al
    rcx = t262;

    // 0x140da8039: or cl, bl
    rcx = t263;

    // 0x140da803b: add cl, r10b
    rcx = t264;

    // 0x140da803e: sub dil, cl
    rdi = t265;

    // 0x140da804b: and rax, r11
    rax = t266;

    // 0x140da804e: movzx ecx, dil
    rcx = t267;

    // 0x140da8052: shl rcx, 0x3e
    rcx = t268;

    // 0x140da8056: add rax, rcx
    rax = t269;

    // 0x140da8059: sub r9, r12
    r9 = t270;

    // 0x140da805c: add r9, rax
    r9 = t271;

    // 0x140da805f: mov rax, qword ptr [rbp - 0x90]
    rax = v9863;

    // 0x140da8066: add rax, qword ptr [rbp - 0x98]
    rax = t272;

    // 0x140da806d: add rax, r12
    rax = t273;

    // 0x140da8070: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9982;

    // 0x140da8077: sub r9, rcx
    r9 = t274;

    // 0x140da807a: sub r8, rcx
    r8 = t275;

    // 0x140da807d: add rax, rcx
    rax = t276;

    // 0x140da8080: mov r10, qword ptr [rbp - 0x38]
    r10 = v8427;

    // 0x140da8088: sub r8, r9
    r8 = v10377;

    // 0x140da808b: add rax, r9
    rax = v10385;

    // 0x140da808e: mov r11, qword ptr [rbp - 0x18]
    r11 = v8635;

    // 0x140da8096: add rax, r8
    rax = v10407;

    // 0x140da8099: mov r12, rax
    r12 = v10421;

    // 0x140da80a6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7690;

    // 0x140da80bc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3003;

    // 0x140da80c0: add rdi, rcx
    rdi = v10441;

    // 0x140da80c3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7572;

    // 0x140da80c7: imul rdx, rdi
    rdx = v10447;

    // 0x140da80ce: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4632;

    // 0x140da80d5: add rsi, rcx
    rsi = v10469;

    // 0x140da80d8: imul rsi, qword ptr [rbp - 0x28]
    rsi = v10471;

    // 0x140da80dd: add rdx, rsi
    rdx = t277;

    // 0x140da80e0: mov r8, rsi
    r8 = v10479;

    // 0x140da80e3: add rax, rdx
    rax = t278;

    // 0x140da80e6: sub rdi, rdx
    rdi = t279;

    // 0x140da80e9: mov rdx, rdi
    rdx = v10501;

    // 0x140da80ec: imul rdx, qword ptr [rbp - 8]
    rdx = t280;

    // 0x140da80f1: add rsi, rdx
    rsi = t281;

    // 0x140da80f4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5098;

    // 0x140da80fb: sub r9, rsi
    r9 = t282;

    // 0x140da80fe: add r9, rcx
    r9 = v10525;

    // 0x140da8101: imul r9, qword ptr [rbp - 0x30]
    r9 = v10533;

    // 0x140da8106: lea rsi, [rdx + r9]
    rsi = t283;

    // 0x140da810a: add rax, rsi
    rax = t284;

    // 0x140da810d: sub rdi, rsi
    rdi = t285;

    // 0x140da8110: movsxd rsi, dword ptr [rbp - 0x104]
    rsi = t286;

    // 0x140da8117: add rsi, rcx
    rsi = v10563;

    // 0x140da811a: sub rsi, r8
    rsi = t287;

    // 0x140da811d: sub rsi, rdx
    rsi = t288;

    // 0x140da8120: sub rsi, r9
    rsi = t289;

    // 0x140da8123: mov rcx, rdi
    rcx = v10555;

    // 0x140da8126: imul rcx, qword ptr [rbp - 0x68]
    rcx = t290;

    // 0x140da812b: add rax, rcx
    rax = t291;

    // 0x140da812e: sub rsi, rcx
    rsi = t292;

    // 0x140da8131: sub rdi, rcx
    rdi = t293;

    // 0x140da8138: add rax, rsi
    rax = v10603;

    // 0x140da813b: mov rcx, rdi
    rcx = v10619;

    // 0x140da813e: sub rcx, rsi
    rcx = v10639;

    // 0x140da8145: add rcx, rax
    rcx = v10631;

    // 0x140da815a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6714;

    // 0x140da8161: or r13, qword ptr [rbp - 0x20]
    r13 = t294;

    // 0x140da8165: or r13, qword ptr [rbp - 0x128]
    r13 = v10683;

    // 0x140da816c: or r13, qword ptr [rbp - 0xb0]
    r13 = v10690;

    // 0x140da8173: mov edx, dword ptr [rbp - 0x108]
    rdx = t5;

    // 0x140da8179: shr edx, 0x1e
    rdx = t295;

    // 0x140da817c: mov r14, qword ptr [rbp - 0x158]
    r14 = v3528;

    // 0x140da8183: lea ecx, [r14 + r14]
    rcx = t296;

    // 0x140da8187: or dl, cl
    rdx = t297;

    // 0x140da8189: movzx edx, dl
    rdx = t298;

    // 0x140da818c: shl edx, 0x1e
    rdx = t299;

    // 0x140da818f: sar edx, 0x1e
    rdx = t300;

    // 0x140da8192: lea ebx, [rdx*8]
    rbx = t301;

    // 0x140da819e: and ebx, ecx
    rbx = t302;

    // 0x140da81a0: and edx, ecx
    rdx = t303;

    // 0x140da81a2: mov ecx, dword ptr [rbp - 0x10c]
    rcx = t4;

    // 0x140da81a8: mov esi, ecx
    rsi = t4;

    // 0x140da81aa: mov edi, ecx
    rdi = t4;

    // 0x140da81ac: shr ecx, 0x1b
    rcx = t304;

    // 0x140da81af: and ecx, 7
    rcx = t305;

    // 0x140da81b2: mov r9d, edx
    r9 = t303;

    // 0x140da81b5: shl r9d, 0xf
    r9 = t306;

    // 0x140da81b9: or r9d, ebx
    r9 = t307;

    // 0x140da81bc: mov r8d, r9d
    r8 = t307;

    // 0x140da81bf: or r9d, ecx
    r9 = t308;

    // 0x140da81c2: mov r15, qword ptr [rbp - 0x78]
    r15 = v3016;

    // 0x140da81c6: sub r15, rax
    r15 = t309;

    // 0x140da81d3: add r15, rcx
    r15 = t310;

    // 0x140da81d6: imul r13, r15
    r13 = t311;

    // 0x140da81da: and esi, 0x7fff
    rsi = t312;

    // 0x140da81e0: shl esi, 3
    rsi = t313;

    // 0x140da81e3: and edi, 0x7ff8000
    rdi = t314;

    // 0x140da81e9: lea edi, [rsi + rdi*8]
    rdi = t315;

    // 0x140da81ec: and r8d, 0x3ffffff8
    r8 = t316;

    // 0x140da81f5: adc r9d, 0
    r9 = t317;

    // 0x140da81f9: mov r10d, r9d
    r10 = t317;

    // 0x140da81fc: shl r9d, 0x1e
    r9 = t318;

    // 0x140da8200: lea esi, [r9 + rdi]
    rsi = t319;

    // 0x140da8204: add esi, 0xc
    rsi = t320;

    // 0x140da8207: and r10d, 0x3fffffff
    r10 = t321;

    // 0x140da820e: and esi, 0x7ffffffc
    rsi = t322;

    // 0x140da8219: setb dil
    rdi = t323;

    // 0x140da821d: mov r11d, r10d
    r11 = t321;

    // 0x140da8220: shr r11d, 1
    r11 = t324;

    // 0x140da8223: mov r9, r14
    r9 = v10714;

    // 0x140da8226: and r9b, 1
    r9 = t325;

    // 0x140da822a: neg r9b
    r9 = t326;

    // 0x140da822d: movzx r14d, r9b
    r14 = t327;

    // 0x140da8231: and r14d, 0xf
    r14 = t328;

    // 0x140da8235: shr edx, 0xf
    rdx = t329;

    // 0x140da823e: seta r9b
    r9 = t330;

    // 0x140da8245: mov r8, qword ptr [rbp - 0x150]
    r8 = v2673;

    // 0x140da824c: mov r10, qword ptr [rbp - 0x10]
    r10 = v8830;

    // 0x140da8253: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9266;

    // 0x140da825e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9503;

    // 0x140da8269: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9804;

    // 0x140da827b: mov r10, qword ptr [rbp - 0x48]
    r10 = v10653;

    // 0x140da8286: mov r12, r8
    r12 = v11020;

    // 0x140da8289: lea edx, [rdx + r14*8]
    rdx = t331;

    // 0x140da828d: adc r9d, edx
    r9 = t332;

    // 0x140da8290: mov edx, r9d
    rdx = t332;

    // 0x140da8293: shl edx, 0x1d
    rdx = t333;

    // 0x140da8296: add edx, r11d
    rdx = t334;

    // 0x140da8299: add edx, edi
    rdx = t335;

    // 0x140da829b: mov r8, rdx
    r8 = v11132;

    // 0x140da829e: shl r8, 0x1f
    r8 = t336;

    // 0x140da82a2: or rsi, r8
    rsi = t337;

    // 0x140da82a5: shr r9b, 2
    r9 = t338;

    // 0x140da82af: sete dl
    rdx = t339;

    // 0x140da82b2: and dil, dl
    rdi = t340;

    // 0x140da82b5: add dil, r9b
    rdi = t341;

    // 0x140da82c2: and rdx, rsi
    rdx = t342;

    // 0x140da82c5: movzx esi, dil
    rsi = t343;

    // 0x140da82c9: shl rsi, 0x3e
    rsi = t344;

    // 0x140da82cd: add rsi, rcx
    rsi = t345;

    // 0x140da82d0: add rax, r13
    rax = t346;

    // 0x140da82d3: sub rdx, rax
    rdx = t347;

    // 0x140da82d6: add rsi, rdx
    rsi = t348;

    // 0x140da82d9: sub r15, r13
    r15 = t349;

    // 0x140da82dc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8427;

    // 0x140da82e4: sub r15, rsi
    r15 = v11239;

    // 0x140da82e7: add rsi, rax
    rsi = v11215;

    // 0x140da82f4: add rax, rsi
    rax = t350;

    // 0x140da82fc: add rax, r15
    rax = v11271;

    // 0x140da8311: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9558;

    // 0x140da832a: mov r13, qword ptr [rbp - 0x60]
    r13 = v7572;

    // 0x140da832e: imul rdx, r13
    rdx = v11304;

    // 0x140da835e: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3042;

    // 0x140da8365: imul rcx, rdx
    rcx = t351;

    // 0x140da8369: add rdx, rax
    rdx = t352;

    // 0x140da836c: add rcx, rax
    rcx = t353;

    // 0x140da836f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9742;

    // 0x140da8373: imul rdx, rdi
    rdx = t354;

    // 0x140da8377: add rsi, rdx
    rsi = t355;

    // 0x140da837a: sub rcx, rdx
    rcx = t356;

    // 0x140da837d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9782;

    // 0x140da8388: add rcx, rsi
    rcx = v11380;

    // 0x140da839d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6513;

    // 0x140da83a5: mov rcx, r13
    rcx = v11316;

    // 0x140da83a8: imul rcx, rsi
    rcx = v11423;

    // 0x140da83dc: mov rax, qword ptr [rbp - 0x168]
    rax = v3055;

    // 0x140da83e3: add rax, rsi
    rax = t357;

    // 0x140da83e6: imul rax, rdi
    rax = t358;

    // 0x140da83ea: add rsi, qword ptr [rbp - 0x160]
    rsi = t359;

    // 0x140da83f1: sub rsi, rax
    rsi = t360;

    // 0x140da83f8: add rax, rdx
    rax = t361;

    // 0x140da83fb: add rax, rsi
    rax = v11503;

    // 0x140da8410: mov r8, qword ptr [rbp - 0x180]
    r8 = v3068;

    // 0x140da8417: imul rax, r8
    rax = t362;

    // 0x140da841b: mov r9, qword ptr [rbp - 0x178]
    r9 = v3138;

    // 0x140da8422: sub rax, r9
    rax = t363;

    // 0x140da842f: add rax, rsi
    rax = t364;

    // 0x140da8432: imul rax, r13
    rax = v11550;

    // 0x140da8436: add r9, rax
    r9 = t365;

    // 0x140da8439: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9890;

    // 0x140da8440: sub rcx, r9
    rcx = t366;

    // 0x140da844d: add rdx, rcx
    rdx = t367;

    // 0x140da8450: mov rcx, r8
    rcx = v11532;

    // 0x140da8453: and rcx, 0xffffffffffffff00
    rcx = t368;

    // 0x140da845a: add rcx, qword ptr [rbp - 0xe8]
    rcx = v11592;

    // 0x140da8461: mov r15, qword ptr [rbp - 0x28]
    r15 = v7648;

    // 0x140da8465: imul rdx, r15
    rdx = v11582;

    // 0x140da8473: imul rdi, r8
    rdi = t369;

    // 0x140da8477: sub r8, r9
    r8 = t370;

    // 0x140da847a: sub r8, rdx
    r8 = t371;

    // 0x140da847d: add r8, rsi
    r8 = t372;

    // 0x140da8480: sub rsi, r9
    rsi = t373;

    // 0x140da8483: add rcx, rsi
    rcx = t374;

    // 0x140da8486: sub rsi, rdx
    rsi = t375;

    // 0x140da8489: mov r9, qword ptr [rbp - 0x58]
    r9 = v7690;

    // 0x140da848d: add r9, rsi
    r9 = t376;

    // 0x140da8490: add rdi, rsi
    rdi = t377;

    // 0x140da8493: add rax, qword ptr [rbp - 0x188]
    rax = t378;

    // 0x140da849a: sub rcx, rdx
    rcx = t379;

    // 0x140da849d: add rax, rdx
    rax = t380;

    // 0x140da84a0: mov rdx, r8
    rdx = v11635;

    // 0x140da84a3: mov r10, qword ptr [rbp - 8]
    r10 = v7761;

    // 0x140da84a7: imul rdx, r10
    rdx = t381;

    // 0x140da84ab: sub rcx, rdx
    rcx = t382;

    // 0x140da84ae: sub r8, rdx
    r8 = t383;

    // 0x140da84b1: mov rsi, r9
    rsi = v11669;

    // 0x140da84b4: sub rsi, rdx
    rsi = t384;

    // 0x140da84b7: sub rdi, rdx
    rdi = t385;

    // 0x140da84ba: add rax, rdx
    rax = t386;

    // 0x140da84bd: mov r14, qword ptr [rbp - 0x30]
    r14 = v8062;

    // 0x140da84c1: imul rcx, r14
    rcx = v11717;

    // 0x140da84c5: sub r8, rcx
    r8 = t387;

    // 0x140da84c8: sub rsi, rcx
    rsi = t388;

    // 0x140da84cb: sub rdi, rcx
    rdi = t389;

    // 0x140da84ce: add rax, rcx
    rax = t390;

    // 0x140da84d1: mov r11, qword ptr [rbp - 0x68]
    r11 = v8217;

    // 0x140da84d5: imul r8, r11
    r8 = t391;

    // 0x140da84d9: sub rsi, r8
    rsi = t392;

    // 0x140da84dc: sub rdi, r8
    rdi = t393;

    // 0x140da84df: add rax, r8
    rax = t394;

    // 0x140da84e6: sub rdi, rsi
    rdi = v11811;

    // 0x140da84e9: add rax, rsi
    rax = v11819;

    // 0x140da84ec: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8635;

    // 0x140da84f4: add rax, rdi
    rax = v11839;

    // 0x140da8509: add rax, qword ptr [rbp - 0x148]
    rax = t395;

    // 0x140da851a: imul rcx, r13
    rcx = v11882;

    // 0x140da851e: add rax, rcx
    rax = t396;

    // 0x140da8521: imul rax, r10
    rax = t397;

    // 0x140da8525: sub rcx, rax
    rcx = t398;

    // 0x140da8528: mov rdx, rcx
    rdx = v11900;

    // 0x140da852b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2792;

    // 0x140da8532: sub rdx, rdi
    rdx = t399;

    // 0x140da853f: add rsi, rdx
    rsi = t400;

    // 0x140da8542: add rcx, qword ptr [rbp - 0x130]
    rcx = t401;

    // 0x140da8549: imul rsi, r11
    rsi = t402;

    // 0x140da854d: sub rcx, rsi
    rcx = t403;

    // 0x140da855a: add rdx, rcx
    rdx = t404;

    // 0x140da8567: imul rcx, r13
    rcx = v11960;

    // 0x140da856e: add rcx, rax
    rcx = t405;

    // 0x140da8571: add rcx, rsi
    rcx = t406;

    // 0x140da857e: add rax, rcx
    rax = t407;

    // 0x140da8585: add rax, rdx
    rax = v11992;

    // 0x140da859d: add rax, qword ptr [rbp - 0x140]
    rax = t408;

    // 0x140da85b6: imul r8, r13
    r8 = v12045;

    // 0x140da85cf: imul rcx, r15
    rcx = v12070;

    // 0x140da85d3: mov rax, r13
    rax = v11316;

    // 0x140da85e0: imul rax, r9
    rax = v12084;

    // 0x140da85ea: imul r9, r10
    r9 = t409;

    // 0x140da85ee: sub r8, r9
    r8 = t410;

    // 0x140da85fb: add rdx, r8
    rdx = t411;

    // 0x140da85fe: imul rdx, r14
    rdx = v12120;

    // 0x140da8602: sub r8, rdx
    r8 = t412;

    // 0x140da860f: add rsi, r8
    rsi = t413;

    // 0x140da8612: imul rsi, r11
    rsi = t414;

    // 0x140da8616: sub r8, rsi
    r8 = t415;

    // 0x140da8623: add rdi, r8
    rdi = t416;

    // 0x140da862b: sub r8, rdi
    r8 = v12154;

    // 0x140da862e: mov r10, r8
    r10 = v12176;

    // 0x140da863b: add r8, r10
    r8 = t417;

    // 0x140da8649: add rax, r9
    rax = t418;

    // 0x140da864c: add rax, rdx
    rax = t419;

    // 0x140da864f: add rax, rsi
    rax = t420;

    // 0x140da8652: add rax, rdi
    rax = v12232;

    // 0x140da8655: add rax, r8
    rax = v12240;

    // 0x140da8662: add rcx, rax
    rcx = t421;

    // 0x140da8665: add rcx, qword ptr [rbp - 0x10]
    rcx = t422;

    // 0x140da8670: pop rbp
    rbp = v2057;

    // 0x14040d374: mov rsp, r12
    rsp = v11098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11035;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11061;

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
    r9 = v10429;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11085;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11283;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11402;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11511;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11853;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040d384: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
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
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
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
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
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
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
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
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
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
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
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
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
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
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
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
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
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

    // 0x1403ee0b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141336740: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141336751: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140da6970: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140da697f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x59;
    *(uint8_t*)0x7fff001fed1e = 0x59;
    *(uint8_t*)0x7fff001fed1d = 0xa0;
    *(uint8_t*)0x7fff001fed1c = 0xc6;
    *(uint8_t*)0x7fff001fed1b = 0xe7;
    *(uint8_t*)0x7fff001fed1a = 0xb9;
    *(uint8_t*)0x7fff001fed19 = 0xc0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x140da698b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t507;
    *(uint8_t*)0x7fff001fed6e = t508;
    *(uint8_t*)0x7fff001fed6d = t509;
    *(uint8_t*)0x7fff001fed6c = t510;
    *(uint8_t*)0x7fff001fed6b = t511;
    *(uint8_t*)0x7fff001fed6a = t512;
    *(uint8_t*)0x7fff001fed69 = t513;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140da6997: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t514;
    *(uint8_t*)0x7fff001fed66 = t515;
    *(uint8_t*)0x7fff001fed65 = t516;
    *(uint8_t*)0x7fff001fed64 = t517;
    *(uint8_t*)0x7fff001fed63 = t518;
    *(uint8_t*)0x7fff001fed62 = t519;
    *(uint8_t*)0x7fff001fed61 = t520;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140da69c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46f015765c063bcd;

    // 0x140da69d7: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x46f015765c063bce;

    // 0x140da6a03: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v2907;

    // 0x140da6a0e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2875;

    // 0x140da6a1d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t521;
    *(uint8_t*)0x7fff001fed56 = t522;
    *(uint8_t*)0x7fff001fed55 = t523;
    *(uint8_t*)0x7fff001fed54 = t524;
    *(uint8_t*)0x7fff001fed53 = t525;
    *(uint8_t*)0x7fff001fed52 = t526;
    *(uint8_t*)0x7fff001fed51 = t527;
    *(uint64_t*)0x7fff001fed50 = v2951;

    // 0x140da6a2c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t528;
    *(uint8_t*)0x7fff001fedce = t529;
    *(uint8_t*)0x7fff001fedcd = t530;
    *(uint8_t*)0x7fff001fedcc = t531;
    *(uint8_t*)0x7fff001fedcb = t532;
    *(uint8_t*)0x7fff001fedca = t533;
    *(uint8_t*)0x7fff001fedc9 = t534;
    *(uint64_t*)0x7fff001fedc8 = v2964;

    // 0x140da6a38: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2977;

    // 0x140da6a44: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t535;
    *(uint8_t*)0x7fff001fed46 = t536;
    *(uint8_t*)0x7fff001fed45 = t537;
    *(uint8_t*)0x7fff001fed44 = t538;
    *(uint8_t*)0x7fff001fed43 = t539;
    *(uint8_t*)0x7fff001fed42 = t540;
    *(uint8_t*)0x7fff001fed41 = t541;
    *(uint64_t*)0x7fff001fed40 = v2990;

    // 0x140da6a53: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3003;

    // 0x140da6a5f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x140da6a6b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t549;
    *(uint8_t*)0x7fff001fed3e = t550;
    *(uint8_t*)0x7fff001fed3d = t551;
    *(uint8_t*)0x7fff001fed3c = t552;
    *(uint8_t*)0x7fff001fed3b = t553;
    *(uint8_t*)0x7fff001fed3a = t554;
    *(uint8_t*)0x7fff001fed39 = t555;
    *(uint64_t*)0x7fff001fed38 = v3029;

    // 0x140da6a7a: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t556;
    *(uint8_t*)0x7fff001fecc6 = t557;
    *(uint8_t*)0x7fff001fecc5 = t558;
    *(uint8_t*)0x7fff001fecc4 = t559;
    *(uint8_t*)0x7fff001fecc3 = t560;
    *(uint8_t*)0x7fff001fecc2 = t561;
    *(uint8_t*)0x7fff001fecc1 = t562;
    *(uint64_t*)0x7fff001fecc0 = v3042;

    // 0x140da6a89: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t563;
    *(uint8_t*)0x7fff001fecce = t564;
    *(uint8_t*)0x7fff001feccd = t565;
    *(uint8_t*)0x7fff001feccc = t566;
    *(uint8_t*)0x7fff001feccb = t567;
    *(uint8_t*)0x7fff001fecca = t568;
    *(uint8_t*)0x7fff001fecc9 = t569;
    *(uint64_t*)0x7fff001fecc8 = v3055;

    // 0x140da6a98: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t570;
    *(uint8_t*)0x7fff001fecb6 = t571;
    *(uint8_t*)0x7fff001fecb5 = t572;
    *(uint8_t*)0x7fff001fecb4 = t573;
    *(uint8_t*)0x7fff001fecb3 = t574;
    *(uint8_t*)0x7fff001fecb2 = t575;
    *(uint8_t*)0x7fff001fecb1 = t576;
    *(uint64_t*)0x7fff001fecb0 = v3068;

    // 0x140da6ae4: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x53;
    *(uint8_t*)0x7fff001fecbe = 0x92;
    *(uint8_t*)0x7fff001fecbd = 0xf6;
    *(uint8_t*)0x7fff001fecbc = 0xe5;
    *(uint8_t*)0x7fff001fecbb = 0x81;
    *(uint8_t*)0x7fff001fecba = 0xe7;
    *(uint8_t*)0x7fff001fecb9 = 0x6e;
    *(uint64_t*)0x7fff001fecb8 = v3138;

    // 0x140da6af8: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x48;
    *(uint8_t*)0x7fff001fecae = 0xe8;
    *(uint8_t*)0x7fff001fecad = 0xf7;
    *(uint8_t*)0x7fff001fecac = 0x1e;
    *(uint8_t*)0x7fff001fecab = 0x4c;
    *(uint8_t*)0x7fff001fecaa = 0xbc;
    *(uint8_t*)0x7fff001feca9 = 0xda;
    *(uint64_t*)0x7fff001feca8 = v3158;

    // 0x140da6b09: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fed30 = v3158;

    // 0x140da6b11: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3190;

    // 0x140da6b3f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2f5c3854f759411;

    // 0x140da6b53: cmp r11, r8
    *(bytes<0>*)<sym> = 0x2f5c3854f759412;

    // 0x140da6b5d: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3261;

    // 0x140da6bae: cmp r11, r8
    *(bytes<0>*)<sym> = 0xc443d5b1d052d8bc;

    // 0x140da6c06: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t577;
    *(uint8_t*)0x7fff001fecd6 = t578;
    *(uint8_t*)0x7fff001fecd5 = t579;
    *(uint8_t*)0x7fff001fecd4 = t580;
    *(uint8_t*)0x7fff001fecd3 = t581;
    *(uint8_t*)0x7fff001fecd2 = t582;
    *(uint8_t*)0x7fff001fecd1 = t583;
    *(uint64_t*)0x7fff001fecd0 = v3455;

    // 0x140da6c13: mov esi, r8d
    *(bytes<0>*)<sym> = t584;

    // 0x140da6c16: and esi, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x140da6c19: lea ebx, [r8 + 1]
    *(bytes<0>*)<sym> = t586;

    // 0x140da6c1d: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = t587;
    *(uint8_t*)0x7fff001fed26 = t588;
    *(uint8_t*)0x7fff001fed25 = t589;
    *(uint8_t*)0x7fff001fed24 = t590;
    *(uint32_t*)0x7fff001fed24 = v3483;

    // 0x140da6c23: and ebx, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x140da6c2a: cmp esi, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x140da6c2c: mov dword ptr [rbp - 0x108], ebx
    *(uint8_t*)0x7fff001fed2b = t593;
    *(uint8_t*)0x7fff001fed2a = t594;
    *(uint8_t*)0x7fff001fed29 = t595;
    *(uint8_t*)0x7fff001fed28 = t596;
    *(uint32_t*)0x7fff001fed28 = v3493;

    // 0x140da6c3b: add esi, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x140da6c3e: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t598;
    *(uint8_t*)0x7fff001fecde = t599;
    *(uint8_t*)0x7fff001fecdd = t600;
    *(uint8_t*)0x7fff001fecdc = t601;
    *(uint8_t*)0x7fff001fecdb = t602;
    *(uint8_t*)0x7fff001fecda = t603;
    *(uint8_t*)0x7fff001fecd9 = t604;
    *(uint64_t*)0x7fff001fecd8 = v3528;

    // 0x140da6c45: shl esi, 0x1f
    *(bytes<0>*)<sym> = t605;

    // 0x140da6c48: or esi, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x140da6c4a: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = t607;
    *(uint8_t*)0x7fff001fed2e = t608;
    *(uint8_t*)0x7fff001fed2d = t609;
    *(uint8_t*)0x7fff001fed2c = t610;
    *(uint32_t*)0x7fff001fed2c = v3555;

    // 0x140da6c50: sub esi, edx
    *(bytes<0>*)<sym> = t611;

    // 0x140da6c52: add esi, 0xc0acd62d
    *(bytes<0>*)<sym> = t612;

    // 0x140da6c6d: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fed30 = 0xa216eba6;

    // 0x140da6c96: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3370;

    // 0x140da6ca2: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140da6cac: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3691;

    // 0x140da6cca: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x7a;
    *(uint8_t*)0x7fff001fedf6 = 0x6a;
    *(uint8_t*)0x7fff001fedf5 = 0x4;
    *(uint8_t*)0x7fff001fedf4 = 0x8c;
    *(uint8_t*)0x7fff001fedf3 = 0x8d;
    *(uint8_t*)0x7fff001fedf2 = 0x53;
    *(uint8_t*)0x7fff001fedf1 = 0x12;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x140da6d27: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3846;

    // 0x140da6d55: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t613;
    *(uint8_t*)0x7fff001fedc6 = t614;
    *(uint8_t*)0x7fff001fedc5 = t615;
    *(uint8_t*)0x7fff001fedc4 = t616;
    *(uint8_t*)0x7fff001fedc3 = t617;
    *(uint8_t*)0x7fff001fedc2 = t618;
    *(uint8_t*)0x7fff001fedc1 = t619;
    *(uint64_t*)0x7fff001fedc0 = v3871;

    // 0x140da6d5f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3882;

    // 0x140da6d6a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3943;

    // 0x140da6d75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3962;

    // 0x140da6d9f: lea r9d, [rdi + r10]
    *(bytes<0>*)<sym> = t620;

    // 0x140da6da3: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x140da6dbd: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4062;

    // 0x140da6ddc: mov r15d, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x140da6ddf: and r15d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x140da6de2: and r12d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x140da6de5: and r9d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x140da6df3: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t623;

    // 0x140da6df6: and edx, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x140da6dfa: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6e03: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6e0f: and r12d, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x140da6e17: and ebx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x140da6e20: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t627;
    *(uint8_t*)0x7fff001fed4e = t628;
    *(uint8_t*)0x7fff001fed4d = t629;
    *(uint8_t*)0x7fff001fed4c = t630;
    *(uint8_t*)0x7fff001fed4b = t631;
    *(uint8_t*)0x7fff001fed4a = t632;
    *(uint8_t*)0x7fff001fed49 = t633;
    *(uint64_t*)0x7fff001fed48 = v4251;

    // 0x140da6e2b: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t634;
    *(uint8_t*)0x7fff001fed7e = t635;
    *(uint8_t*)0x7fff001fed7d = t636;
    *(uint8_t*)0x7fff001fed7c = t637;
    *(uint8_t*)0x7fff001fed7b = t638;
    *(uint8_t*)0x7fff001fed7a = t639;
    *(uint8_t*)0x7fff001fed79 = t640;
    *(uint64_t*)0x7fff001fed78 = v4269;

    // 0x140da6e34: cmp edx, r12d
    *(bytes<0>*)<sym> = t641;

    // 0x140da6e3f: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6e4c: or r9d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x140da6e8b: cmp qword ptr [rbp - 0x58], rdx
    *(bytes<0>*)<sym> = v3943;

    // 0x140da6e9e: cmp r8, rdx
    *(bytes<0>*)<sym> = v4080;

    // 0x140da6ec0: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6ecd: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6ede: add esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t643;

    // 0x140da6ee6: add esi, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x140da6f03: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t645;
    *(uint8_t*)0x7fff001fed76 = t646;
    *(uint8_t*)0x7fff001fed75 = t647;
    *(uint8_t*)0x7fff001fed74 = t648;
    *(uint8_t*)0x7fff001fed73 = t649;
    *(uint8_t*)0x7fff001fed72 = t650;
    *(uint8_t*)0x7fff001fed71 = t651;
    *(uint64_t*)0x7fff001fed70 = v4632;

    // 0x140da6f94: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6f9d: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6fd4: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6fdb: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da6ff2: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da7000: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da701a: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5029;

    // 0x140da7049: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x95;
    *(uint8_t*)0x7fff001fed7e = 0x37;
    *(uint8_t*)0x7fff001fed7d = 0x66;
    *(uint8_t*)0x7fff001fed7c = 0x91;
    *(uint8_t*)0x7fff001fed7b = 0xa7;
    *(uint8_t*)0x7fff001fed7a = 0x60;
    *(uint8_t*)0x7fff001fed79 = 0xd9;
    *(uint64_t*)0x7fff001fed78 = v5098;

    // 0x140da706c: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = t652;
    *(uint8_t*)0x7fff001ff00e = t653;
    *(uint8_t*)0x7fff001ff00d = t654;
    *(uint8_t*)0x7fff001ff00c = t655;
    *(uint8_t*)0x7fff001ff00b = t656;
    *(uint8_t*)0x7fff001ff00a = t657;
    *(uint8_t*)0x7fff001ff009 = t658;
    *(uint64_t*)0x7fff001ff008 = v5130;

    // 0x140da7186: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x423b31102508c3a7;

    // 0x140da718f: mov dword ptr [rbp - 0x30], ebx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140da71cb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x35f037c71697a66a;

    // 0x140da720c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe4bbc00d01dbe6e5;

    // 0x140da7217: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140da7225: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5647;

    // 0x140da7233: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x2ba6000;

    // 0x140da7241: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v5448;

    // 0x140da7261: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfe000000;

    // 0x140da7267: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x48;
    *(uint8_t*)0x7fff001fedc6 = 0xe8;
    *(uint8_t*)0x7fff001fedc5 = 0xf7;
    *(uint8_t*)0x7fff001fedc4 = 0x1e;
    *(uint8_t*)0x7fff001fedc3 = 0xa2;
    *(uint8_t*)0x7fff001fedc2 = 0x16;
    *(uint8_t*)0x7fff001fedc1 = 0xeb;
    *(uint64_t*)0x7fff001fedc0 = v5261;

    // 0x140da728b: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfe16eba6;

    // 0x140da7292: mov dword ptr [rbp - 0x58], edi
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x140da729d: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140da72a8: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140da72f4: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5868;

    // 0x140da7315: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5973;

    // 0x140da7332: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x27a885b;

    // 0x140da7338: cmp r14d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x4;

    // 0x140da735b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da7361: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x85b;

    // 0x140da737a: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x23dc7a9;

    // 0x140da7382: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x23dc7a9;

    // 0x140da7394: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfdc23800;

    // 0x140da73a8: test r10d, 0x3fffc01
    *(bytes<0>*)<sym> = 0x1c23800;

    // 0x140da73b8: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6300;

    // 0x140da73c1: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da73cd: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x2400000;

    // 0x140da73df: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3;
    *(uint64_t*)0x7fff001fecf8 = v6379;

    // 0x140da73e6: cmp r15d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140da74f4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6714;

    // 0x140da753d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd0b4520711d8b4fe;

    // 0x140da754a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6822;

    // 0x140da7642: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xa2;
    *(uint8_t*)0x7fff001fede2 = 0x16;
    *(uint8_t*)0x7fff001fede1 = 0xeb;
    *(uint64_t*)0x7fff001fede0 = v6513;

    // 0x140da76d1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4aeeac66c20cb76d;

    // 0x140da76fe: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7335;

    // 0x140da77d6: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7572;

    // 0x140da77de: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7596;

    // 0x140da7814: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7648;

    // 0x140da781c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xfc;
    *(uint8_t*)0x7fff001fed16 = 0x1b;
    *(uint8_t*)0x7fff001fed15 = 0x82;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0x79;
    *(uint8_t*)0x7fff001fed12 = 0xd7;
    *(uint8_t*)0x7fff001fed11 = 0xe0;
    *(uint64_t*)0x7fff001fed10 = v7661;

    // 0x140da782c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x48;
    *(uint8_t*)0x7fff001fedde = 0xe8;
    *(uint8_t*)0x7fff001feddd = 0xf7;
    *(uint8_t*)0x7fff001feddc = 0x1e;
    *(uint8_t*)0x7fff001feddb = 0xa2;
    *(uint8_t*)0x7fff001fedda = 0x16;
    *(uint8_t*)0x7fff001fedd9 = 0xeb;
    *(uint64_t*)0x7fff001fedd8 = v7690;

    // 0x140da7862: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001fed37 = 0xc3;
    *(uint8_t*)0x7fff001fed36 = 0xa1;
    *(uint8_t*)0x7fff001fed35 = 0x39;
    *(uint8_t*)0x7fff001fed34 = 0x67;
    *(uint8_t*)0x7fff001fed33 = 0x60;
    *(uint8_t*)0x7fff001fed32 = 0xe2;
    *(uint8_t*)0x7fff001fed31 = 0x22;
    *(uint64_t*)0x7fff001fed30 = v6988;

    // 0x140da7866: and r9d, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x140da786c: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t660;
    *(uint8_t*)0x7fff001fee2e = t661;
    *(uint8_t*)0x7fff001fee2d = t662;
    *(uint8_t*)0x7fff001fee2c = t663;
    *(uint8_t*)0x7fff001fee2b = t664;
    *(uint8_t*)0x7fff001fee2a = t665;
    *(uint8_t*)0x7fff001fee29 = t666;
    *(uint64_t*)0x7fff001fee28 = v7761;

    // 0x140da78a6: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t667;
    *(uint8_t*)0x7fff001fecee = t668;
    *(uint8_t*)0x7fff001feced = t669;
    *(uint8_t*)0x7fff001fecec = t670;
    *(uint8_t*)0x7fff001feceb = t671;
    *(uint8_t*)0x7fff001fecea = t672;
    *(uint8_t*)0x7fff001fece9 = t673;
    *(uint64_t*)0x7fff001fece8 = v7834;

    // 0x140da7968: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8062;

    // 0x140da79b5: cmp r14, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x140da79e0: movzx ecx, r8b
    *(bytes<0>*)<sym> = t675;
    *(bytes<0>*)<sym> = t676;

    // 0x140da79e4: and edx, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x140da79e6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t678;
    *(uint8_t*)0x7fff001fedce = t679;
    *(uint8_t*)0x7fff001fedcd = t680;
    *(uint8_t*)0x7fff001fedcc = t681;
    *(uint8_t*)0x7fff001fedcb = t682;
    *(uint8_t*)0x7fff001fedca = t683;
    *(uint8_t*)0x7fff001fedc9 = t684;
    *(uint64_t*)0x7fff001fedc8 = v8217;

    // 0x140da79f4: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t685;
    *(uint8_t*)0x7fff001fecf6 = t686;
    *(uint8_t*)0x7fff001fecf5 = t687;
    *(uint8_t*)0x7fff001fecf4 = t688;
    *(uint8_t*)0x7fff001fecf3 = t689;
    *(uint8_t*)0x7fff001fecf2 = t690;
    *(uint8_t*)0x7fff001fecf1 = t691;
    *(uint64_t*)0x7fff001fecf0 = v8246;

    // 0x140da7a96: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8427;

    // 0x140da7aae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x195459037ec58b2c;

    // 0x140da7af7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x75ed724e6dbd1b2a;

    // 0x140da7b37: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe90032597e71e565;

    // 0x140da7b4b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8635;

    // 0x140da7b7e: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x59;
    *(uint8_t*)0x7fff001fed06 = 0xe9;
    *(uint8_t*)0x7fff001fed05 = 0x47;
    *(uint8_t*)0x7fff001fed04 = 0x62;
    *(uint8_t*)0x7fff001fed03 = 0x8f;
    *(uint8_t*)0x7fff001fed02 = 0x54;
    *(uint8_t*)0x7fff001fed01 = 0x64;
    *(uint64_t*)0x7fff001fed00 = v8706;

    // 0x140da7bd4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t692;
    *(uint8_t*)0x7fff001fee26 = t693;
    *(uint8_t*)0x7fff001fee25 = t694;
    *(uint8_t*)0x7fff001fee24 = t695;
    *(uint8_t*)0x7fff001fee23 = t696;
    *(uint8_t*)0x7fff001fee22 = t697;
    *(uint8_t*)0x7fff001fee21 = t698;
    *(uint64_t*)0x7fff001fee20 = v8830;

    // 0x140da7bf1: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140da7d19: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t699;
    *(uint8_t*)0x7fff001fed6e = t700;
    *(uint8_t*)0x7fff001fed6d = t701;
    *(uint8_t*)0x7fff001fed6c = t702;
    *(uint8_t*)0x7fff001fed6b = t703;
    *(uint8_t*)0x7fff001fed6a = t704;
    *(uint8_t*)0x7fff001fed69 = t705;
    *(uint64_t*)0x7fff001fed68 = v9266;

    // 0x140da7de9: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t706;
    *(uint8_t*)0x7fff001fed66 = t707;
    *(uint8_t*)0x7fff001fed65 = t708;
    *(uint8_t*)0x7fff001fed64 = t709;
    *(uint8_t*)0x7fff001fed63 = t710;
    *(uint8_t*)0x7fff001fed62 = t711;
    *(uint8_t*)0x7fff001fed61 = t712;
    *(uint64_t*)0x7fff001fed60 = v9503;

    // 0x140da7e23: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x38;
    *(uint8_t*)0x7fff001fed5e = 0xc9;
    *(uint8_t*)0x7fff001fed5d = 0xea;
    *(uint8_t*)0x7fff001fed5c = 0x21;
    *(uint8_t*)0x7fff001fed5b = 0x6e;
    *(uint8_t*)0x7fff001fed5a = 0xba;
    *(uint8_t*)0x7fff001fed59 = 0x60;
    *(uint64_t*)0x7fff001fed58 = v9558;

    // 0x140da7ed5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t713;
    *(uint8_t*)0x7fff001fee16 = t714;
    *(uint8_t*)0x7fff001fee15 = t715;
    *(uint8_t*)0x7fff001fee14 = t716;
    *(uint8_t*)0x7fff001fee13 = t717;
    *(uint8_t*)0x7fff001fee12 = t718;
    *(uint8_t*)0x7fff001fee11 = t719;
    *(uint64_t*)0x7fff001fee10 = v9742;

    // 0x140da7ee9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9782;

    // 0x140da7ef7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t720;
    *(uint8_t*)0x7fff001fed96 = t721;
    *(uint8_t*)0x7fff001fed95 = t722;
    *(uint8_t*)0x7fff001fed94 = t723;
    *(uint8_t*)0x7fff001fed93 = t724;
    *(uint8_t*)0x7fff001fed92 = t725;
    *(uint8_t*)0x7fff001fed91 = t726;
    *(uint64_t*)0x7fff001fed90 = v9804;

    // 0x140da7f24: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t727;
    *(uint8_t*)0x7fff001fed9e = t728;
    *(uint8_t*)0x7fff001fed9d = t729;
    *(uint8_t*)0x7fff001fed9c = t730;
    *(uint8_t*)0x7fff001fed9b = t731;
    *(uint8_t*)0x7fff001fed9a = t732;
    *(uint8_t*)0x7fff001fed99 = t733;
    *(uint64_t*)0x7fff001fed98 = v9846;

    // 0x140da7f39: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t734;
    *(uint8_t*)0x7fff001feda6 = t735;
    *(uint8_t*)0x7fff001feda5 = t736;
    *(uint8_t*)0x7fff001feda4 = t737;
    *(uint8_t*)0x7fff001feda3 = t738;
    *(uint8_t*)0x7fff001feda2 = t739;
    *(uint8_t*)0x7fff001feda1 = t740;
    *(uint64_t*)0x7fff001feda0 = v9863;

    // 0x140da7f5a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xce;
    *(uint8_t*)0x7fff001fed46 = 0x6a;
    *(uint8_t*)0x7fff001fed45 = 0xd4;
    *(uint8_t*)0x7fff001fed44 = 0x7d;
    *(uint8_t*)0x7fff001fed43 = 0x8c;
    *(uint8_t*)0x7fff001fed42 = 0x4c;
    *(uint8_t*)0x7fff001fed41 = 0xce;
    *(uint64_t*)0x7fff001fed40 = v9890;

    // 0x140da7f8a: or eax, r13d
    *(bytes<0>*)<sym> = t741;

    // 0x140da7f8d: lea r11d, [rbx + r13]
    *(bytes<0>*)<sym> = t742;

    // 0x140da7f94: sub r11d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x140da7f9b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t744;
    *(uint8_t*)0x7fff001fedae = t745;
    *(uint8_t*)0x7fff001fedad = t746;
    *(uint8_t*)0x7fff001fedac = t747;
    *(uint8_t*)0x7fff001fedab = t748;
    *(uint8_t*)0x7fff001fedaa = t749;
    *(uint8_t*)0x7fff001feda9 = t750;
    *(uint64_t*)0x7fff001feda8 = v9982;

    // 0x140da7fab: and ebx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x140da7fad: and r11d, eax
    *(bytes<0>*)<sym> = t752;

    // 0x140da7fca: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t753;

    // 0x140da7fce: or eax, esi
    *(bytes<0>*)<sym> = t754;

    // 0x140da7fd2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x140da7fd9: cmp r11d, ebx
    *(bytes<0>*)<sym> = t756;

    // 0x140da7fdf: add r10d, edx
    *(bytes<0>*)<sym> = t757;

    // 0x140da7fe5: and ebx, r14d
    *(bytes<0>*)<sym> = t758;

    // 0x140da7fe8: sub r10d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x140da7feb: sub r10d, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x140da7fee: and r14d, r10d
    *(bytes<0>*)<sym> = t761;

    // 0x140da8006: cmp r15d, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x140da800d: add esi, edx
    *(bytes<0>*)<sym> = t763;

    // 0x140da800f: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t764;

    // 0x140da801f: cmp r14d, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x140da8025: add eax, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x140da8027: neg eax
    *(bytes<0>*)<sym> = t767;

    // 0x140da8029: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t768;

    // 0x140da804e: movzx ecx, dil
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x140da8148: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t771;
    *(uint8_t*)0x7fff001fedee = t772;
    *(uint8_t*)0x7fff001feded = t773;
    *(uint8_t*)0x7fff001fedec = t774;
    *(uint8_t*)0x7fff001fedeb = t775;
    *(uint8_t*)0x7fff001fedea = t776;
    *(uint8_t*)0x7fff001fede9 = t777;
    *(uint64_t*)0x7fff001fede8 = v10653;

    // 0x140da8179: shr edx, 0x1e
    *(bytes<0>*)<sym> = t778;

    // 0x140da8183: lea ecx, [r14 + r14]
    *(bytes<0>*)<sym> = t779;

    // 0x140da8189: movzx edx, dl
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x140da818c: shl edx, 0x1e
    *(bytes<0>*)<sym> = t782;

    // 0x140da818f: sar edx, 0x1e
    *(bytes<0>*)<sym> = t783;

    // 0x140da8192: lea ebx, [rdx*8]
    *(bytes<0>*)<sym> = t784;

    // 0x140da819e: and ebx, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x140da81a0: and edx, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x140da81ac: shr ecx, 0x1b
    *(bytes<0>*)<sym> = t787;

    // 0x140da81af: and ecx, 7
    *(bytes<0>*)<sym> = t788;

    // 0x140da81b5: shl r9d, 0xf
    *(bytes<0>*)<sym> = t789;

    // 0x140da81b9: or r9d, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x140da81bf: or r9d, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x140da81da: and esi, 0x7fff
    *(bytes<0>*)<sym> = t792;

    // 0x140da81e0: shl esi, 3
    *(bytes<0>*)<sym> = t793;

    // 0x140da81e3: and edi, 0x7ff8000
    *(bytes<0>*)<sym> = t794;

    // 0x140da81e9: lea edi, [rsi + rdi*8]
    *(bytes<0>*)<sym> = t795;

    // 0x140da81ec: and r8d, 0x3ffffff8
    *(bytes<0>*)<sym> = t796;

    // 0x140da81f3: cmp edi, esi
    *(bytes<0>*)<sym> = t797;

    // 0x140da81f5: adc r9d, 0
    *(bytes<0>*)<sym> = t798;

    // 0x140da81fc: shl r9d, 0x1e
    *(bytes<0>*)<sym> = t799;

    // 0x140da8200: lea esi, [r9 + rdi]
    *(bytes<0>*)<sym> = t800;

    // 0x140da8204: add esi, 0xc
    *(bytes<0>*)<sym> = t801;

    // 0x140da8207: and r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t802;

    // 0x140da820e: and esi, 0x7ffffffc
    *(bytes<0>*)<sym> = t803;

    // 0x140da8216: cmp esi, 0xc
    *(bytes<0>*)<sym> = t804;

    // 0x140da8220: shr r11d, 1
    *(bytes<0>*)<sym> = t805;

    // 0x140da822d: movzx r14d, r9b
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x140da8231: and r14d, 0xf
    *(bytes<0>*)<sym> = t808;

    // 0x140da8235: shr edx, 0xf
    *(bytes<0>*)<sym> = t809;

    // 0x140da823b: cmp ebx, r8d
    *(bytes<0>*)<sym> = t810;

    // 0x140da8242: cmp r10d, r8d
    *(bytes<0>*)<sym> = t811;

    // 0x140da8250: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t812;
    *(uint8_t*)0x7fff001fee46 = t813;
    *(uint8_t*)0x7fff001fee45 = t814;
    *(uint8_t*)0x7fff001fee44 = t815;
    *(uint8_t*)0x7fff001fee43 = t816;
    *(uint8_t*)0x7fff001fee42 = t817;
    *(uint8_t*)0x7fff001fee41 = t818;
    *(uint64_t*)0x7fff001fee40 = v11022;

    // 0x140da825a: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t819;
    *(uint8_t*)0x7fff001fee4e = t820;
    *(uint8_t*)0x7fff001fee4d = t821;
    *(uint8_t*)0x7fff001fee4c = t822;
    *(uint8_t*)0x7fff001fee4b = t823;
    *(uint8_t*)0x7fff001fee4a = t824;
    *(uint8_t*)0x7fff001fee49 = t825;
    *(uint64_t*)0x7fff001fee48 = v11035;

    // 0x140da8265: mov qword ptr [r8 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t826;
    *(uint8_t*)0x7fff001fee76 = t827;
    *(uint8_t*)0x7fff001fee75 = t828;
    *(uint8_t*)0x7fff001fee74 = t829;
    *(uint8_t*)0x7fff001fee73 = t830;
    *(uint8_t*)0x7fff001fee72 = t831;
    *(uint8_t*)0x7fff001fee71 = t832;
    *(uint64_t*)0x7fff001fee70 = v11048;

    // 0x140da8270: mov qword ptr [r8 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t833;
    *(uint8_t*)0x7fff001fee96 = t834;
    *(uint8_t*)0x7fff001fee95 = t835;
    *(uint8_t*)0x7fff001fee94 = t836;
    *(uint8_t*)0x7fff001fee93 = t837;
    *(uint8_t*)0x7fff001fee92 = t838;
    *(uint8_t*)0x7fff001fee91 = t839;
    *(uint64_t*)0x7fff001fee90 = v11061;

    // 0x140da8274: mov qword ptr [r8 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t840;
    *(uint8_t*)0x7fff001fef2e = t841;
    *(uint8_t*)0x7fff001fef2d = t842;
    *(uint8_t*)0x7fff001fef2c = t843;
    *(uint8_t*)0x7fff001fef2b = t844;
    *(uint8_t*)0x7fff001fef2a = t845;
    *(uint8_t*)0x7fff001fef29 = t846;
    *(uint64_t*)0x7fff001fef28 = v10429;

    // 0x140da827f: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t847;
    *(uint8_t*)0x7fff001fef36 = t848;
    *(uint8_t*)0x7fff001fef35 = t849;
    *(uint8_t*)0x7fff001fef34 = t850;
    *(uint8_t*)0x7fff001fef33 = t851;
    *(uint8_t*)0x7fff001fef32 = t852;
    *(uint8_t*)0x7fff001fef31 = t853;
    *(uint64_t*)0x7fff001fef30 = v11085;

    // 0x140da8289: lea edx, [rdx + r14*8]
    *(bytes<0>*)<sym> = t854;

    // 0x140da828d: adc r9d, edx
    *(bytes<0>*)<sym> = t855;

    // 0x140da8293: shl edx, 0x1d
    *(bytes<0>*)<sym> = t856;

    // 0x140da8296: add edx, r11d
    *(bytes<0>*)<sym> = t857;

    // 0x140da8299: add edx, edi
    *(bytes<0>*)<sym> = t858;

    // 0x140da82a9: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t859;

    // 0x140da82c5: movzx esi, dil
    *(bytes<0>*)<sym> = t860;
    *(bytes<0>*)<sym> = t861;

    // 0x140da82ff: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t862;
    *(uint8_t*)0x7fff001fef3e = t863;
    *(uint8_t*)0x7fff001fef3d = t864;
    *(uint8_t*)0x7fff001fef3c = t865;
    *(uint8_t*)0x7fff001fef3b = t866;
    *(uint8_t*)0x7fff001fef3a = t867;
    *(uint8_t*)0x7fff001fef39 = t868;
    *(uint64_t*)0x7fff001fef38 = v11283;

    // 0x140da838b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t869;
    *(uint8_t*)0x7fff001fef66 = t870;
    *(uint8_t*)0x7fff001fef65 = t871;
    *(uint8_t*)0x7fff001fef64 = t872;
    *(uint8_t*)0x7fff001fef63 = t873;
    *(uint8_t*)0x7fff001fef62 = t874;
    *(uint8_t*)0x7fff001fef61 = t875;
    *(uint64_t*)0x7fff001fef60 = v11402;

    // 0x140da83fe: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t876;
    *(uint8_t*)0x7fff001fef9e = t877;
    *(uint8_t*)0x7fff001fef9d = t878;
    *(uint8_t*)0x7fff001fef9c = t879;
    *(uint8_t*)0x7fff001fef9b = t880;
    *(uint8_t*)0x7fff001fef9a = t881;
    *(uint8_t*)0x7fff001fef99 = t882;
    *(uint64_t*)0x7fff001fef98 = v11511;

    // 0x140da84f7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t883;
    *(uint8_t*)0x7fff001fefb6 = t884;
    *(uint8_t*)0x7fff001fefb5 = t885;
    *(uint8_t*)0x7fff001fefb4 = t886;
    *(uint8_t*)0x7fff001fefb3 = t887;
    *(uint8_t*)0x7fff001fefb2 = t888;
    *(uint8_t*)0x7fff001fefb1 = t889;
    *(uint64_t*)0x7fff001fefb0 = v11853;

    // 0x140da8588: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t890;
    *(uint8_t*)0x7fff001fefde = t891;
    *(uint8_t*)0x7fff001fefdd = t892;
    *(uint8_t*)0x7fff001fefdc = t893;
    *(uint8_t*)0x7fff001fefdb = t894;
    *(uint8_t*)0x7fff001fefda = t895;
    *(uint8_t*)0x7fff001fefd9 = t896;
    *(uint64_t*)0x7fff001fefd8 = v12004;

    // 0x140da85ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t897;
    *(uint8_t*)0x7fff001fefe6 = t898;
    *(uint8_t*)0x7fff001fefe5 = t899;
    *(uint8_t*)0x7fff001fefe4 = t900;
    *(uint8_t*)0x7fff001fefe3 = t901;
    *(uint8_t*)0x7fff001fefe2 = t902;
    *(uint8_t*)0x7fff001fefe1 = t903;
    *(uint64_t*)0x7fff001fefe0 = v12033;

    // 0x14040d377: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14040d37c;

    // 0x14040d384: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xd3;
    *(uint64_t*)0x7fff001feff8 = 0x14040d388;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t904;
    *(uint8_t*)0x95376691a760d9e0 = t904;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t905;
    *(uint8_t*)0x95376691a760d9e0 = t905;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t906;
    *(uint8_t*)0x95376691a760d9e0 = t906;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t907;
    *(uint8_t*)0x95376691a760d9e0 = t907;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t908;
    *(uint8_t*)0x95376691a760d9e0 = t908;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t909;
    *(uint8_t*)0x95376691a760d9e0 = t909;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t910;
    *(uint8_t*)0x95376691a760d9e0 = t910;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t911;
    *(uint8_t*)0x95376691a760d9e0 = t911;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t912;
    *(uint8_t*)0x95376691a760d9e0 = t912;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t913;
    *(uint8_t*)0x95376691a760d9e0 = t913;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t914;
    *(uint8_t*)0x95376691a760d9e0 = t914;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t915;
    *(uint8_t*)0x95376691a760d9e0 = t915;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t916;
    *(uint8_t*)0x95376691a760d9e0 = t916;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t917;
    *(uint8_t*)0x95376691a760d9e0 = t917;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t918;
    *(uint8_t*)0x95376691a760d9e0 = t918;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t919;
    *(uint8_t*)0x95376691a760d9e0 = t919;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t920;
    *(uint8_t*)0x95376691a760d9e0 = t920;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t921;
    *(uint8_t*)0x95376691a760d9e0 = t921;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t922;
    *(uint8_t*)0x95376691a760d9e0 = t922;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t923;
    *(uint8_t*)0x95376691a760d9e0 = t923;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t924;
    *(uint8_t*)0x95376691a760d9e0 = t924;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t925;
    *(uint8_t*)0x95376691a760d9e0 = t925;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t926;
    *(uint8_t*)0x95376691a760d9e0 = t926;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t927;
    *(uint8_t*)0x95376691a760d9e0 = t927;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t928;
    *(uint8_t*)0x95376691a760d9e0 = t928;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t929;
    *(uint8_t*)0x95376691a760d9e0 = t929;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t930;
    *(uint8_t*)0x95376691a760d9e0 = t930;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t931;
    *(uint8_t*)0x95376691a760d9e0 = t931;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t932;
    *(uint8_t*)0x95376691a760d9e0 = t932;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t933;
    *(uint8_t*)0x95376691a760d9e0 = t933;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t934;
    *(uint8_t*)0x95376691a760d9e0 = t934;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t935;
    *(uint8_t*)0x95376691a760d9e0 = t935;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t936;
    *(uint8_t*)0x95376691a760d9e0 = t936;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t937;
    *(uint8_t*)0x95376691a760d9e0 = t937;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t938;
    *(uint8_t*)0x95376691a760d9e0 = t938;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t939;
    *(uint8_t*)0x95376691a760d9e0 = t939;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t940;
    *(uint8_t*)0x95376691a760d9e0 = t940;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t941;
    *(uint8_t*)0x95376691a760d9e0 = t941;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t942;
    *(uint8_t*)0x95376691a760d9e0 = t942;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t943;
    *(uint8_t*)0x95376691a760d9e0 = t943;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t944;
    *(uint8_t*)0x95376691a760d9e0 = t944;
```
