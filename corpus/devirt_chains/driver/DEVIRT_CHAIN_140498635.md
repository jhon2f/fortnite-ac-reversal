# Devirtualized pseudocode — chain driver_140498635

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498635` |
| seed | `0xef0c28e04df1c3f` |
| insns_emulated | `1918` |
| expected_insns | `1787` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1753 |
| raw mem_writes | 1662 |
| stmts after lifting | 3415 |
| constant-only writes before fold | 1568 |
| constant-only writes after fold  | 1568 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1066 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3788 ^ v3786)
    t2 = (v3790 * v3786)
    t3 = (v3801 >> 0x3c)
    t4 = (v3827 >> 0x20)
    t5 = zext<?>(v3838)
    t6 = (v3831 >> (zext<64>(extract<7:0>(v3803)) & 0x3f))
    t7 = (v3841 ^ v3797)
    t8 = (v3857 ^ v3855)
    t9 = (v3859 * v3855)
   t10 = (v3870 >> 0x3c)
   t11 = (v3879 >> 0x20)
   t12 = zext<?>(v3890)
   t13 = (v3883 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
   t14 = (v3848 * v3786)
   t15 = (v3893 ^ v3866)
   t16 = (v3904 * v3855)
   t17 = (v3911 ^ v3900)
   t18 = (v3924 ^ v3922)
   t19 = (v3926 * v3922)
   t20 = (v3937 >> 0x3c)
   t21 = (v3946 >> 0x20)
   t22 = zext<?>(v3957)
   t23 = (v3950 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t24 = (v3967 ^ v3915)
   t25 = (v3960 ^ v3933)
   t26 = (v3976 * v3922)
   t27 = (v3983 ^ v3900)
   t28 = (v3994 ^ v3987)
   t29 = (v3996 | v3969)
   t30 = concat(0xd9cb9a2b2376d1, ((v4042 == 1) ? 0x1 : 0x0))
   t31 = (v4048 ^ v4046)
   t32 = (v4050 * v4046)
   t33 = (v4061 >> 0x3c)
   t34 = (v4070 >> 0x20)
   t35 = zext<?>(v4081)
   t36 = (v4074 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t37 = (v4084 ^ v4057)
   t38 = (v4091 * v4046)
   t39 = concat(0x0, (0x1 & ((v4042 == 1) ? 0x1 : 0x0)))
   t40 = (v4098 ^ v3900)
   t41 = concat(0x0, ((v4124 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4131)
   t43 = zext<?>(v4134)
   t44 = (v3784 ^ v4155)
   t45 = (v4157 * v4155)
   t46 = (v4168 >> 0x3c)
   t47 = (v4177 >> 0x20)
   t48 = zext<?>(v4188)
   t49 = (v4181 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t50 = (v4191 ^ v4164)
   t51 = (v4198 * v4155)
   t52 = (v4205 ^ v3900)
   t53 = (v4229 - v4033)
   t54 = (v4247 + v4239)
   t55 = (v4249 * v4142)
   t56 = (v4261 + v4033)
   t57 = (v4464 - v4456)
   t58 = (v4850 - v4858)
   t59 = (v4876 + v4868)
   t60 = (v5271 - v4858)
   t61 = (v5303 + v5295)
   t62 = (v5328 + v4432)
   t63 = (v5360 + v5352)
   t64 = (v5399 - v5403)
   t65 = (v5460 + v5403)
   t66 = (v5524 * v5506)
   t67 = (v5530 + v5526)
   t68 = (v5532 * v5540)
   t69 = (v5690 | v5490)
   t70 = (v5699 * v5566)
   t71 = (v5552 + v5706)
   t72 = (v5653 - v5706)
   t73 = (v5566 - v5706)
   t74 = (v5781 * v5506)
   t75 = (v5787 + v5783)
   t76 = (v5789 * v2057)
   t77 = (v5952 * v5697)
   t78 = (v5942 - v5960)
   t79 = (v5974 + v5966)
   t80 = (v5960 + v5915)
   t81 = (v5984 - v5960)
   t82 = -(v6022)
   t83 = (v6036 + v5878)
   t84 = (v6060 + v6052)
   t85 = (v6202 * v5964)
   t86 = (v6224 - v6212)
   t87 = (v6240 + v6232)
   t88 = (v6192 + v6212)
   t89 = (v6276 - v6212)
   t90 = (v6120 - v6304)
   t91 = (v6342 + v6334)
   t92 = (v6360 + v6352)
   t93 = (v6451 - v6421)
   t94 = (v6453 - v6447)
   t95 = (v6469 + v6461)
   t96 = (v6471 * v6210)
   t97 = (v6515 - v6479)
   t98 = (v6531 + v6523)
   t99 = (v6557 - v6479)
  t100 = (v6583 + v6581)
  t101 = (v6607 - v6479)
  t102 = (v6639 + v6631)
  t103 = (v6659 + v6479)
  t104 = (v6691 + v6683)
  t105 = (v6815 * v4135)
  t106 = (v6805 - v6823)
  t107 = (v6835 + v6827)
  t108 = (v6491 + v6849)
  t109 = (v6877 + v6869)
  t110 = (v6899 + v6823)
  t111 = (v6939 + v6931)
  t112 = (v6941 + v5376)
  t113 = (v7011 & v7009)
  t114 = (0x30 + v6992)
  t115 = (v7020 & v7009)
  t116 = (v7029 >> 0x25)
  t117 = zext<?>(v7046)
  t118 = zext<?>(v7049)
  t119 = (v7050 << 0x25)
  t120 = (v7058 | v7022)
  t121 = concat(extract<63:8>(v7022), 0x0)
  t122 = (v7129 - v7065)
  t123 = (v7171 * v6994)
  t124 = (v7188 >> 0x25)
  t125 = (v7173 + 0x14)
  t126 = (v7197 & v7009)
  t127 = zext<?>(v7220)
  t128 = (v7221 << 0x25)
  t129 = (v7229 | v7205)
  t130 = (v7243 - v7236)
  t131 = (v6992 + 0x38)
  t132 = (v7268 & v7009)
  t133 = zext<?>(v7291)
  t134 = (v7292 << 0x25)
  t135 = (v7300 | v7276)
  t136 = (v7455 - v7307)
  t137 = (v7493 * v7480)
  t138 = (v7510 >> 0x25)
  t139 = (0x8 + v7495)
  t140 = (v7519 & v7009)
  t141 = zext<?>(v7536)
  t142 = (v7537 << 0x25)
  t143 = (v7545 | v7521)
  t144 = (v7127 - v7552)
  t145 = (v7640 ^ v7627)
  t146 = (v7642 * v7627)
  t147 = (v7653 >> 0x3c)
  t148 = (v7679 >> 0x6)
  t149 = zext<?>(v7690)
  t150 = (v7683 >> (zext<64>(extract<7:0>(v7655)) & 0x3f))
  t151 = (v7721 ^ v7719)
  t152 = (v7723 * v7719)
  t153 = (v7734 >> 0x3c)
  t154 = (v7743 >> 0x6)
  t155 = zext<?>(v7754)
  t156 = (v7747 >> (zext<64>(extract<7:0>(v7736)) & 0x3f))
  t157 = (v7693 ^ v7649)
  t158 = (v7764 * v7627)
  t159 = (v7757 ^ v7730)
  t160 = (v7775 * v7719)
  t161 = (v7788 ^ v7786)
  t162 = (v7790 * v7786)
  t163 = (v7801 >> 0x3c)
  t164 = (v7810 >> 0x6)
  t165 = zext<?>(v7821)
  t166 = (v7814 >> (zext<64>(extract<7:0>(v7803)) & 0x3f))
  t167 = (v7824 ^ v7797)
  t168 = (v7831 * v7786)
  t169 = (v7782 ^ v7771)
  t170 = (v7860 + v7842)
  t171 = (v7838 ^ v7771)
  t172 = (v7888 ^ v7881)
  t173 = concat(0x0, ((v7902 == 0) ? 0x1 : 0x0))
  t174 = (v7919 ^ v7917)
  t175 = (v7921 * v7917)
  t176 = (v7932 >> 0x3c)
  t177 = (v7941 >> 0x6)
  t178 = zext<?>(v7952)
  t179 = (v7945 >> (zext<64>(extract<7:0>(v7934)) & 0x3f))
  t180 = (v7955 ^ v7928)
  t181 = (v8066 * v7917)
  t182 = (v8073 ^ v7771)
  t183 = (v8084 ^ v8077)
  t184 = concat(0x0, ((v8098 == 0) ? 0x1 : 0x0))
  t185 = (v8093 | v7897)
  t186 = (v7625 ^ v8120)
  t187 = (v8122 * v8120)
  t188 = (v8133 >> 0x3c)
  t189 = (v8142 >> 0x6)
  t190 = zext<?>(v8153)
  t191 = (v8146 >> (zext<64>(extract<7:0>(v8135)) & 0x3f))
  t192 = (v8156 ^ v8129)
  t193 = (v8163 * v8120)
  t194 = (v8170 ^ v7771)
  t195 = (v8181 ^ v8174)
  t196 = concat(0x0, ((v8195 == 0) ? 0x1 : 0x0))
  t197 = (v8190 | v8113)
  t198 = concat(0x0, ((v8222 == 1) ? 0x1 : 0x0))
  t199 = (v8230 ^ v8226)
  t200 = (v8232 * v8226)
  t201 = (v8243 >> 0x3c)
  t202 = (v8252 >> 0x6)
  t203 = zext<?>(v8263)
  t204 = (v8256 >> (zext<64>(extract<7:0>(v8245)) & 0x3f))
  t205 = (v8290 ^ v8288)
  t206 = (v8294 * v8288)
  t207 = (v8305 >> 0x3c)
  t208 = (v8314 >> 0x6)
  t209 = zext<?>(v8325)
  t210 = (v8318 >> (zext<64>(extract<7:0>(v8307)) & 0x3f))
  t211 = (v8266 ^ v8239)
  t212 = (v8335 * v8226)
  t213 = (v8328 ^ v8301)
  t214 = (v8346 * v8288)
  t215 = (v8342 ^ v8353)
  t216 = (v8366 ^ v8364)
  t217 = (v8368 * v8364)
  t218 = (v8379 >> 0x3c)
  t219 = (v8388 >> 0x6)
  t220 = zext<?>(v8399)
  t221 = (v8392 >> (zext<64>(extract<7:0>(v8381)) & 0x3f))
  t222 = (v8409 ^ v8357)
  t223 = (v8402 ^ v8375)
  t224 = (v8431 * v8364)
  t225 = (v8438 ^ v8353)
  t226 = (v8449 ^ v8442)
  t227 = concat(0x0, ((v8463 == 1) ? 0x1 : 0x0))
  t228 = (v8480 ^ v8478)
  t229 = (v8482 * v8478)
  t230 = (v8493 >> 0x3c)
  t231 = (v8502 >> 0x6)
  t232 = zext<?>(v8513)
  t233 = (v8506 >> (zext<64>(extract<7:0>(v8495)) & 0x3f))
  t234 = (v8516 ^ v8489)
  t235 = (v8523 * v8478)
  t236 = (v8530 ^ v8353)
  t237 = (v8541 ^ v8534)
  t238 = (v8458 | v8418)
  t239 = (v8561 | v8543)
  t240 = concat(0x0, ((v8580 == 0) ? 0x1 : 0x0))
  t241 = zext<?>(v8584)
  t242 = (v8603 * v8585)
  t243 = (v8647 ^ v8643)
  t244 = (v8649 * v8643)
  t245 = (v8660 >> 0x3c)
  t246 = (v8686 >> 0x22)
  t247 = zext<?>(v8697)
  t248 = (v8690 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
  t249 = (v8700 ^ v8656)
  t250 = (v8707 * v8643)
  t251 = (v8720 ^ v8718)
  t252 = (v8722 * v8718)
  t253 = (v8733 >> 0x3c)
  t254 = (v8742 >> 0x22)
  t255 = zext<?>(v8753)
  t256 = (v8746 >> (zext<64>(extract<7:0>(v8735)) & 0x3f))
  t257 = (v8756 ^ v8729)
  t258 = (v8763 * v8718)
  t259 = (v8714 ^ v8770)
  t260 = (v8781 ^ v8774)
  t261 = (v8792 ^ v8790)
  t262 = (v8796 * v8790)
  t263 = (v8807 >> 0x3c)
  t264 = (v8816 >> 0x22)
  t265 = zext<?>(v8827)
  t266 = (v8820 >> (zext<64>(extract<7:0>(v8809)) & 0x3f))
  t267 = (v8830 ^ v8803)
  t268 = (v8837 * v8790)
  t269 = (v8844 ^ v8770)
  t270 = (v8855 ^ v8848)
  t271 = (v8886 - v8605)
  t272 = (v8857 | v8783)
  t273 = concat(extract<63:8>(v8803), ((v8907 == 1) ? 0x1 : 0x0))
  t274 = (v8913 ^ v8911)
  t275 = (v8917 * v8911)
  t276 = (v8928 >> 0x3c)
  t277 = (v8937 >> 0x22)
  t278 = zext<?>(v8948)
  t279 = (v8941 >> (zext<64>(extract<7:0>(v8930)) & 0x3f))
  t280 = (v8951 ^ v8924)
  t281 = (v8958 * v8911)
  t282 = concat(0x0, (0x1 & ((v8907 == 1) ? 0x1 : 0x0)))
  t283 = (v8965 ^ v8770)
  t284 = concat(0x0, ((v8998 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v9005)
  t286 = (v9010 ^ v9008)
  t287 = (v9012 * v9008)
  t288 = (v9023 >> 0x3c)
  t289 = (v9032 >> 0x22)
  t290 = zext<?>(v9043)
  t291 = (v9036 >> (zext<64>(extract<7:0>(v9025)) & 0x3f))
  t292 = zext<?>(v9053)
  t293 = (v9046 ^ v9019)
  t294 = (v9072 * v9008)
  t295 = (v9079 ^ v8770)
  t296 = (v8898 + v8888)
  t297 = (v9109 - v9101)
  t298 = (v9119 + v9111)
  t299 = (v9121 * v9054)
  t300 = (v9139 ^ v9135)
  t301 = (v9141 * v9135)
  t302 = (v9152 >> 0x3c)
  t303 = (v9178 >> 0x20)
  t304 = zext<?>(v9189)
  t305 = (v9182 >> (zext<64>(extract<7:0>(v9154)) & 0x3f))
  t306 = (v9133 + v9101)
  t307 = (v9211 ^ v9209)
  t308 = (v9213 * v9209)
  t309 = (v9224 >> 0x3c)
  t310 = (v9233 >> 0x20)
  t311 = zext<?>(v9244)
  t312 = (v9237 >> (zext<64>(extract<7:0>(v9226)) & 0x3f))
  t313 = (v9192 ^ v9148)
  t314 = (v9254 * v9135)
  t315 = (v9247 ^ v9220)
  t316 = (v9265 * v9209)
  t317 = (v9261 ^ v9272)
  t318 = (v9285 ^ v9283)
  t319 = (v9287 * v9283)
  t320 = (v9298 >> 0x3c)
  t321 = (v9307 >> 0x20)
  t322 = zext<?>(v9318)
  t323 = (v9311 >> (zext<64>(extract<7:0>(v9300)) & 0x3f))
  t324 = (v9328 ^ v9276)
  t325 = (v9321 ^ v9294)
  t326 = (v9337 * v9283)
  t327 = (v9344 ^ v9272)
  t328 = (v9355 ^ v9348)
  t329 = concat(extract<63:8>(v9348), 0x1)
  t330 = (v9392 - v9207)
  t331 = (v9364 | v9330)
  t332 = concat(extract<63:8>(v9220), ((v9439 == 1) ? 0x1 : 0x0))
  t333 = (v9456 ^ v9454)
  t334 = (v9458 * v9454)
  t335 = (v9469 >> 0x3c)
  t336 = (v9478 >> 0x20)
  t337 = zext<?>(v9489)
  t338 = (v9482 >> (zext<64>(extract<7:0>(v9471)) & 0x3f))
  t339 = (v9492 ^ v9465)
  t340 = (v9499 * v9454)
  t341 = concat(extract<63:8>(v9220), (((v9439 == 1) ? 0x1 : 0x0) & 0x1))
  t342 = (v9506 ^ v9272)
  t343 = (v9524 ^ v9517)
  t344 = concat(0x0, ((v9538 == 1) ? 0x1 : 0x0))
  t345 = (v9557 ^ v9555)
  t346 = (v9559 * v9555)
  t347 = (v9570 >> 0x3c)
  t348 = (v9579 >> 0x20)
  t349 = zext<?>(v9590)
  t350 = (v9583 >> (zext<64>(extract<7:0>(v9572)) & 0x3f))
  t351 = zext<?>(v9601)
  t352 = zext<?>(v9604)
  t353 = (v9593 ^ v9566)
  t354 = (v9625 * v9555)
  t355 = (v9632 ^ v9272)
  t356 = (v9654 - v9402)
  t357 = (v9656 - v9421)
  t358 = (v9685 + v9677)
  t359 = (v9699 ^ v9695)
  t360 = (v9701 * v9695)
  t361 = (v9712 >> 0x3c)
  t362 = (v9740 >> 0x6)
  t363 = zext<?>(v9751)
  t364 = (v9744 >> (zext<64>(extract<7:0>(v9714)) & 0x3f))
  t365 = (v9754 ^ v9708)
  t366 = (v9761 * v9695)
  t367 = (v9774 ^ v9772)
  t368 = (v9776 * v9772)
  t369 = (v9787 >> 0x3c)
  t370 = (v9796 >> 0x6)
  t371 = zext<?>(v9807)
  t372 = (v9800 >> (zext<64>(extract<7:0>(v9789)) & 0x3f))
  t373 = (v9810 ^ v9783)
  t374 = (v9817 * v9772)
  t375 = (v9768 ^ v9824)
  t376 = (v9835 ^ v9828)
  t377 = (v9846 ^ v9844)
  t378 = (v9848 * v9844)
  t379 = (v9859 >> 0x3c)
  t380 = (v9868 >> 0x6)
  t381 = zext<?>(v9879)
  t382 = (v9872 >> (zext<64>(extract<7:0>(v9861)) & 0x3f))
  t383 = (v9882 ^ v9855)
  t384 = (v9889 * v9844)
  t385 = (v9896 ^ v9824)
  t386 = (v9907 ^ v9900)
  t387 = (v9687 * v9612)
  t388 = concat(extract<63:8>(v9612), 0x0)
  t389 = zext<?>(v9922)
  t390 = concat(extract<63:8>(v9923), 0x0)
  t391 = (v9932 + v9916)
  t392 = (v9934 + v9664)
  t393 = (v9950 - v9942)
  t394 = (v9909 | v9837)
  t395 = concat(extract<63:8>(v9900), ((v9982 == 1) ? 0x1 : 0x0))
  t396 = (v8292 ^ v9986)
  t397 = (v9999 * v9986)
  t398 = (v10010 >> 0x3c)
  t399 = (v10019 >> 0x6)
  t400 = zext<?>(v10030)
  t401 = (v10023 >> (zext<64>(extract<7:0>(v10012)) & 0x3f))
  t402 = (v10033 ^ v10006)
  t403 = (v10040 * v9986)
  t404 = concat(extract<63:8>(v9900), 0x0)
  t405 = (v10047 ^ v9824)
  t406 = concat(0x0, ((v10080 == 1) ? 0x1 : 0x0))
  t407 = (v9697 ^ v10090)
  t408 = (v10092 * v10090)
  t409 = (v10103 >> 0x3c)
  t410 = (v10112 >> 0x6)
  t411 = zext<?>(v10123)
  t412 = (v10116 >> (zext<64>(extract<7:0>(v10105)) & 0x3f))
  t413 = (v10126 ^ v10099)
  t414 = (v10142 * v10090)
  t415 = (v10149 ^ v9824)
  t416 = (v10160 - v9402)
  t417 = (v10162 - v9417)
  t418 = (v10170 - v9916)
  t419 = (v10194 + v10186)
  t420 = (v9942 + v7964)
  t421 = (v10220 + v10212)
  t422 = concat(extract<63:8>(v9900), 0x5a)
  t423 = zext<?>(v10322)
  t424 = (v10292 * v10352)
  t425 = (v10382 - v10257)
  t426 = (v10392 + v10384)
  t427 = (v10394 * v10352)
  t428 = (v10404 + v10412)
  t429 = (v10431 | v9434)
  t430 = concat(extract<63:8>(v9900), ((v10438 == 0) ? 0x1 : 0x0))
  t431 = concat(extract<63:8>(v9900), (((v10438 == 0) ? 0x1 : 0x0) & 0x5a))
  t432 = zext<?>(v10457)
  t433 = (v10467 * v7480)
  t434 = (v10469 * v10460)
  t435 = (v10473 + v7495)
  t436 = (v10546 * v10352)
  t437 = (v10577 * v10579)
  t438 = (v10579 * v10585)
  t439 = (v10591 + v10581)
  t440 = (v10608 | v8411)
  t441 = concat(0x0, ((v10615 == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v10627)
  t443 = (v10635 | v8197)
  t444 = (v10637 | v7904)
  t445 = (v10644 | v10628)
  t446 = (v10658 | v9054)
  t447 = (v10651 | v10660)
  t448 = (v10678 * v10593)
  t449 = (v10581 - v10687)
  t450 = (v10685 - v10687)
  t451 = (v10713 - v10709)
  t452 = (v10721 * v10731)
  t453 = (v10585 * v10742)
  t454 = (v10744 + v10691)
  t455 = (v10687 + v10587)
  t456 = (v10748 - v10709)
  t457 = (v10756 + v10709)
  t458 = (v10764 - v10738)
  t459 = (v10772 + v10738)
  t460 = (v10808 * v6994)
  t461 = (v10810 * v10460)
  t462 = (v10814 + v7173)
  t463 = (v10828 * v10352)
  t464 = zext<?>(v10850)
  t465 = zext<?>(v10853)
  t466 = zext<?>(v10861)
  t467 = zext<?>(v10864)
  t468 = (v10872 >> 0x1a)
  t469 = zext<?>(v10883)
  t470 = zext<?>(v10886)
  t471 = zext<?>(v10902)
  t472 = zext<?>(v10928)
  t473 = (v10903 << 0x1a)
  t474 = (v10865 | v10936)
  t475 = (v10874 >> 0x34)
  t476 = concat(extract<63:16>(v10950), (extract<15:0>(v10950) + zext<?>(v10959)))
  t477 = (v11069 & v10943)
  t478 = zext<?>(v11079)
  t479 = (v11080 << 0x34)
  t480 = (v11071 | v11082)
  t481 = (v11098 - v11089)
  t482 = (v11100 * v11108)
  t483 = (v11110 + v11089)
  t484 = (v11124 - v11114)
  t485 = (v11126 + v9636)
  t486 = (v11142 - v11114)
  t487 = (v11144 * v11152)
  t488 = (v11114 + v11154)
  t489 = (v11134 - v11154)
  t490 = (v11174 + v11166)
  t491 = (v11176 * v11184)
  t492 = (v11186 + v11158)
  t493 = (v11096 - v11190)
  t494 = (v11122 + v11231)
  t495 = (v11239 - v11233)
  t496 = (v11241 * v11108)
  t497 = (v11249 + v11233)
  t498 = (v11261 - v11253)
  t499 = (v11263 * v11152)
  t500 = (v11271 + v11253)
  t501 = (v11237 - v11275)
  t502 = (v11291 + v11275)
  t503 = (v11324 + v11235)
  t504 = (v11235 + v11334)
  t505 = (v10153 - v11334)
  t506 = (v11346 - v11336)
  t507 = (v11348 * v11152)
  t508 = (v11338 - v11356)
  t509 = (v11368 + v11360)
  t510 = (v11356 + v11336)
  t511 = (v11386 + v11378)
  t512 = (v11419 + v9083)
  t513 = (v11421 * v9054)
  t514 = (v11326 + v11429)
  t515 = (v11452 * v11108)
  t516 = (v11458 + v11454)
  t517 = (v11460 * v11152)
  t518 = (v11454 - v11468)
  t519 = (v11480 + v11472)
  t520 = (v11472 - v11490)
  t521 = (v11502 + v11494)
  t522 = (v11504 * v11184)
  t523 = (v11494 - v11512)
  t524 = (v11524 + v11516)
  t525 = (v11108 * v11538)
  t526 = (v11544 + v11538)
  t527 = (v11540 + v11231)
  t528 = (v11564 + v11468)
  t529 = (v11572 + v11490)
  t530 = (v11580 + v11512)
  t531 = (v11612 + v11604)
  t532 = (v11614 + v10967)
  t533 = (v11798 * v11796)
  t534 = (v11804 >> 0x20)
  t535 = (v11813 >> 0x3c)
  t536 = (v11806 >> (zext<64>(extract<7:0>(v11815)) & 0x3f))
  t537 = (v11822 ^ v11800)
  t538 = (v11831 * v11796)
  t539 = (v11838 ^ v11792)
  t540 = (v11794 << 0x30)
  t541 = (v11849 | v11688)
  t542 = (v11863 * v11842)
  t543 = -(v11865)
  t544 = (v11881 * v11842)
  t545 = (v11887 ^ v11792)
  t546 = (v11889 ^ v11883)
  t547 = (v11903 * v11842)
  t548 = (v11909 - v11905)
  t549 = (v11975 * v11973)
  t550 = (v11981 >> 0x20)
  t551 = (v11990 >> 0x3c)
  t552 = (v11983 >> (zext<64>(extract<7:0>(v11992)) & 0x3f))
  t553 = (v11999 ^ v11977)
  t554 = (v12006 * v11973)
  t555 = (v12013 ^ v11971)
  t556 = (v12024 * v12017)
  t557 = (v12030 ^ v12026)
  t558 = (v12039 * v12017)
  t559 = (v12045 ^ v12041)
  t560 = (v12054 * v12017)
  t561 = (v12060 ^ v12056)
  t562 = (v12079 * v11969)
  t563 = extract<127:64>((zext<?>(v12079) * zext<?>(v11969)))
  t564 = extract<63:0>(bvudiv(concat(v12082, v12081), 0x0))
  t565 = extract<63:0>(bvurem(concat(v12082, v12081), 0x0))
  t566 = extract<63:56>(v2048)
  t567 = extract<55:48>(v2048)
  t568 = extract<47:40>(v2048)
  t569 = extract<39:32>(v2048)
  t570 = extract<31:24>(v2048)
  t571 = extract<23:16>(v2048)
  t572 = extract<15:8>(v2048)
  t573 = extract<63:56>(v2050)
  t574 = extract<55:48>(v2050)
  t575 = extract<47:40>(v2050)
  t576 = extract<39:32>(v2050)
  t577 = extract<31:24>(v2050)
  t578 = extract<23:16>(v2050)
  t579 = extract<15:8>(v2050)
  t580 = extract<63:56>(v2054)
  t581 = extract<55:48>(v2054)
  t582 = extract<47:40>(v2054)
  t583 = extract<39:32>(v2054)
  t584 = extract<31:24>(v2054)
  t585 = extract<23:16>(v2054)
  t586 = extract<15:8>(v2054)
  t587 = extract<63:56>(v2058)
  t588 = extract<55:48>(v2058)
  t589 = extract<47:40>(v2058)
  t590 = extract<39:32>(v2058)
  t591 = extract<31:24>(v2058)
  t592 = extract<23:16>(v2058)
  t593 = extract<15:8>(v2058)
  t594 = extract<63:56>(v2056)
  t595 = extract<55:48>(v2056)
  t596 = extract<47:40>(v2056)
  t597 = extract<39:32>(v2056)
  t598 = extract<31:24>(v2056)
  t599 = extract<23:16>(v2056)
  t600 = extract<15:8>(v2056)
  t601 = extract<63:56>(v2051)
  t602 = extract<55:48>(v2051)
  t603 = extract<47:40>(v2051)
  t604 = extract<39:32>(v2051)
  t605 = extract<31:24>(v2051)
  t606 = extract<23:16>(v2051)
  t607 = extract<15:8>(v2051)
  t608 = extract<63:56>(v2053)
  t609 = extract<55:48>(v2053)
  t610 = extract<47:40>(v2053)
  t611 = extract<39:32>(v2053)
  t612 = extract<31:24>(v2053)
  t613 = extract<23:16>(v2053)
  t614 = extract<15:8>(v2053)
  t615 = extract<63:56>(v2055)
  t616 = extract<55:48>(v2055)
  t617 = extract<47:40>(v2055)
  t618 = extract<39:32>(v2055)
  t619 = extract<31:24>(v2055)
  t620 = extract<23:16>(v2055)
  t621 = extract<15:8>(v2055)
  t622 = extract<63:56>(v2057)
  t623 = extract<55:48>(v2057)
  t624 = extract<47:40>(v2057)
  t625 = extract<39:32>(v2057)
  t626 = extract<31:24>(v2057)
  t627 = extract<23:16>(v2057)
  t628 = extract<15:8>(v2057)
  t629 = extract<63:56>(v2403)
  t630 = extract<55:48>(v2403)
  t631 = extract<47:40>(v2403)
  t632 = extract<39:32>(v2403)
  t633 = extract<31:24>(v2403)
  t634 = extract<23:16>(v2403)
  t635 = extract<15:8>(v2403)
  t636 = extract<63:56>(v2059)
  t637 = extract<55:48>(v2059)
  t638 = extract<47:40>(v2059)
  t639 = extract<39:32>(v2059)
  t640 = extract<31:24>(v2059)
  t641 = extract<23:16>(v2059)
  t642 = extract<15:8>(v2059)
  t643 = extract<63:56>(v2049)
  t644 = extract<55:48>(v2049)
  t645 = extract<47:40>(v2049)
  t646 = extract<39:32>(v2049)
  t647 = extract<31:24>(v2049)
  t648 = extract<23:16>(v2049)
  t649 = extract<15:8>(v2049)
  t650 = extract<31:0>(v3803)
  t651 = extract<31:0>(v3872)
  t652 = extract<31:0>(v3939)
  t653 = extract<31:0>(v4063)
  t654 = (v4109 - v4116)
  t655 = (0x1 & ((v4042 == 1) ? 0x1 : 0x0))
  t656 = zext<?>(v4130)
  t657 = (extract<31:0>(v4128) & v4131)
  t658 = extract<63:56>(v4135)
  t659 = extract<55:48>(v4135)
  t660 = extract<47:40>(v4135)
  t661 = extract<39:32>(v4135)
  t662 = extract<31:24>(v4134)
  t663 = extract<23:16>(v4134)
  t664 = extract<15:8>(v4134)
  t665 = extract<31:0>(v4170)
  t666 = extract<63:56>(v4209)
  t667 = extract<55:48>(v4209)
  t668 = extract<47:40>(v4209)
  t669 = extract<39:32>(v4209)
  t670 = extract<31:24>(v4209)
  t671 = extract<23:16>(v4209)
  t672 = extract<15:8>(v4209)
  t673 = extract<63:56>(v4257)
  t674 = extract<55:48>(v4257)
  t675 = extract<47:40>(v4257)
  t676 = extract<39:32>(v4257)
  t677 = extract<31:24>(v4257)
  t678 = extract<23:16>(v4257)
  t679 = extract<15:8>(v4257)
  t680 = extract<63:56>(v4432)
  t681 = extract<55:48>(v4432)
  t682 = extract<47:40>(v4432)
  t683 = extract<39:32>(v4432)
  t684 = extract<31:24>(v4432)
  t685 = extract<23:16>(v4432)
  t686 = extract<15:8>(v4432)
  t687 = extract<63:56>(v5376)
  t688 = extract<55:48>(v5376)
  t689 = extract<47:40>(v5376)
  t690 = extract<39:32>(v5376)
  t691 = extract<31:24>(v5376)
  t692 = extract<23:16>(v5376)
  t693 = extract<15:8>(v5376)
  t694 = extract<63:56>(v5506)
  t695 = extract<55:48>(v5506)
  t696 = extract<47:40>(v5506)
  t697 = extract<39:32>(v5506)
  t698 = extract<63:56>(v5464)
  t699 = extract<55:48>(v5464)
  t700 = extract<47:40>(v5464)
  t701 = extract<39:32>(v5464)
  t702 = extract<31:24>(v5464)
  t703 = extract<23:16>(v5464)
  t704 = extract<15:8>(v5464)
  t705 = extract<63:56>(v5542)
  t706 = extract<55:48>(v5542)
  t707 = extract<47:40>(v5542)
  t708 = extract<39:32>(v5542)
  t709 = extract<31:24>(v5542)
  t710 = extract<23:16>(v5542)
  t711 = extract<15:8>(v5542)
  t712 = extract<63:56>(v5762)
  t713 = extract<55:48>(v5762)
  t714 = extract<47:40>(v5762)
  t715 = extract<39:32>(v5762)
  t716 = extract<31:24>(v5762)
  t717 = extract<23:16>(v5762)
  t718 = extract<15:8>(v5762)
  t719 = extract<63:56>(v5797)
  t720 = extract<55:48>(v5797)
  t721 = extract<47:40>(v5797)
  t722 = extract<39:32>(v5797)
  t723 = extract<31:24>(v5797)
  t724 = extract<23:16>(v5797)
  t725 = extract<15:8>(v5797)
  t726 = extract<63:56>(v6074)
  t727 = extract<55:48>(v6074)
  t728 = extract<47:40>(v6074)
  t729 = extract<39:32>(v6074)
  t730 = extract<31:24>(v6074)
  t731 = extract<23:16>(v6074)
  t732 = extract<15:8>(v6074)
  t733 = extract<63:56>(v6376)
  t734 = extract<55:48>(v6376)
  t735 = extract<47:40>(v6376)
  t736 = extract<39:32>(v6376)
  t737 = extract<31:24>(v6376)
  t738 = extract<23:16>(v6376)
  t739 = extract<15:8>(v6376)
  t740 = extract<63:56>(v6705)
  t741 = extract<55:48>(v6705)
  t742 = extract<47:40>(v6705)
  t743 = extract<39:32>(v6705)
  t744 = extract<31:24>(v6705)
  t745 = extract<23:16>(v6705)
  t746 = extract<15:8>(v6705)
  t747 = extract<63:56>(v6965)
  t748 = extract<55:48>(v6965)
  t749 = extract<47:40>(v6965)
  t750 = extract<39:32>(v6965)
  t751 = extract<31:24>(v6965)
  t752 = extract<23:16>(v6965)
  t753 = extract<15:8>(v6965)
  t754 = extract<63:56>(v6994)
  t755 = extract<55:48>(v6994)
  t756 = extract<47:40>(v6994)
  t757 = extract<39:32>(v6994)
  t758 = extract<31:24>(v6994)
  t759 = extract<23:16>(v6994)
  t760 = extract<15:8>(v6994)
  t761 = (v7022 - v7013)
  t762 = extract<31:0>(v7031)
  t763 = (v7046 + zext<?>(v7040))
  t764 = extract<63:56>(v7173)
  t765 = extract<55:48>(v7173)
  t766 = extract<47:40>(v7173)
  t767 = extract<39:32>(v7173)
  t768 = extract<31:24>(v7173)
  t769 = extract<23:16>(v7173)
  t770 = extract<15:8>(v7173)
  t771 = (v7205 - 0x14)
  t772 = (extract<31:0>(v7190) + zext<?>(v7214))
  t773 = (v7276 - 0x38)
  t774 = (extract<31:0>(v7031) + zext<?>(v7285))
  t775 = extract<63:56>(v7480)
  t776 = extract<55:48>(v7480)
  t777 = extract<47:40>(v7480)
  t778 = extract<39:32>(v7480)
  t779 = extract<31:24>(v7480)
  t780 = extract<23:16>(v7480)
  t781 = extract<15:8>(v7480)
  t782 = extract<63:56>(v7495)
  t783 = extract<55:48>(v7495)
  t784 = extract<47:40>(v7495)
  t785 = extract<39:32>(v7495)
  t786 = extract<31:24>(v7495)
  t787 = extract<23:16>(v7495)
  t788 = extract<15:8>(v7495)
  t789 = (v7521 - 0x8)
  t790 = (extract<31:0>(v7512) + zext<?>(v7530))
  t791 = extract<63:56>(v7552)
  t792 = extract<55:48>(v7552)
  t793 = extract<47:40>(v7552)
  t794 = extract<39:32>(v7552)
  t795 = extract<31:24>(v7552)
  t796 = extract<23:16>(v7552)
  t797 = extract<15:8>(v7552)
  t798 = extract<31:0>(v7655)
  t799 = extract<31:0>(v7736)
  t800 = extract<31:0>(v7803)
  t801 = extract<63:56>(v7842)
  t802 = extract<55:48>(v7842)
  t803 = extract<47:40>(v7842)
  t804 = extract<39:32>(v7842)
  t805 = extract<31:24>(v7842)
  t806 = extract<23:16>(v7842)
  t807 = extract<15:8>(v7842)
  t808 = extract<63:56>(v7862)
  t809 = extract<55:48>(v7862)
  t810 = extract<47:40>(v7862)
  t811 = extract<39:32>(v7862)
  t812 = extract<31:24>(v7862)
  t813 = extract<23:16>(v7862)
  t814 = extract<15:8>(v7862)
  t815 = extract<31:0>(v7934)
  t816 = extract<63:56>(v7964)
  t817 = extract<55:48>(v7964)
  t818 = extract<47:40>(v7964)
  t819 = extract<39:32>(v7964)
  t820 = extract<31:24>(v7964)
  t821 = extract<23:16>(v7964)
  t822 = extract<15:8>(v7964)
  t823 = extract<63:56>(v7977)
  t824 = extract<55:48>(v7977)
  t825 = extract<47:40>(v7977)
  t826 = extract<39:32>(v7977)
  t827 = extract<31:24>(v7977)
  t828 = extract<23:16>(v7977)
  t829 = extract<15:8>(v7977)
  t830 = extract<63:56>(v7990)
  t831 = extract<55:48>(v7990)
  t832 = extract<47:40>(v7990)
  t833 = extract<39:32>(v7990)
  t834 = extract<31:24>(v7990)
  t835 = extract<23:16>(v7990)
  t836 = extract<15:8>(v7990)
  t837 = extract<63:56>(v8003)
  t838 = extract<55:48>(v8003)
  t839 = extract<47:40>(v8003)
  t840 = extract<39:32>(v8003)
  t841 = extract<31:24>(v8003)
  t842 = extract<23:16>(v8003)
  t843 = extract<15:8>(v8003)
  t844 = extract<63:56>(v8016)
  t845 = extract<55:48>(v8016)
  t846 = extract<47:40>(v8016)
  t847 = extract<39:32>(v8016)
  t848 = extract<31:24>(v8016)
  t849 = extract<23:16>(v8016)
  t850 = extract<15:8>(v8016)
  t851 = extract<63:56>(v8029)
  t852 = extract<55:48>(v8029)
  t853 = extract<47:40>(v8029)
  t854 = extract<39:32>(v8029)
  t855 = extract<31:24>(v8029)
  t856 = extract<23:16>(v8029)
  t857 = extract<15:8>(v8029)
  t858 = extract<63:56>(v8042)
  t859 = extract<55:48>(v8042)
  t860 = extract<47:40>(v8042)
  t861 = extract<39:32>(v8042)
  t862 = extract<31:24>(v8042)
  t863 = extract<23:16>(v8042)
  t864 = extract<15:8>(v8042)
  t865 = extract<31:0>(v8135)
  t866 = extract<31:0>(v8245)
  t867 = extract<31:0>(v8307)
  t868 = extract<31:0>(v8381)
  t869 = extract<63:56>(v8411)
  t870 = extract<55:48>(v8411)
  t871 = extract<47:40>(v8411)
  t872 = extract<39:32>(v8411)
  t873 = extract<31:24>(v8411)
  t874 = extract<23:16>(v8411)
  t875 = extract<15:8>(v8411)
  t876 = extract<31:0>(v8495)
  t877 = extract<63:56>(v8543)
  t878 = extract<55:48>(v8543)
  t879 = extract<47:40>(v8543)
  t880 = extract<39:32>(v8543)
  t881 = extract<31:24>(v8543)
  t882 = extract<23:16>(v8543)
  t883 = extract<15:8>(v8543)
  t884 = (extract<31:0>(v8224) & extract<31:0>(v8582))
  t885 = extract<63:56>(v8585)
  t886 = extract<55:48>(v8585)
  t887 = extract<47:40>(v8585)
  t888 = extract<39:32>(v8585)
  t889 = extract<31:24>(v8584)
  t890 = extract<23:16>(v8584)
  t891 = extract<15:8>(v8584)
  t892 = extract<31:0>(v8662)
  t893 = extract<31:0>(v8735)
  t894 = extract<31:0>(v8809)
  t895 = extract<31:0>(v8930)
  t896 = (v8976 - v8983)
  t897 = (0x1 & ((v8907 == 1) ? 0x1 : 0x0))
  t898 = zext<?>(v9004)
  t899 = extract<31:0>(v9025)
  t900 = (extract<31:0>(v9002) & v9005)
  t901 = extract<63:56>(v9054)
  t902 = extract<55:48>(v9054)
  t903 = extract<47:40>(v9054)
  t904 = extract<39:32>(v9054)
  t905 = extract<31:24>(v9053)
  t906 = extract<23:16>(v9053)
  t907 = extract<15:8>(v9053)
  t908 = extract<63:56>(v9083)
  t909 = extract<55:48>(v9083)
  t910 = extract<47:40>(v9083)
  t911 = extract<39:32>(v9083)
  t912 = extract<31:24>(v9083)
  t913 = extract<23:16>(v9083)
  t914 = extract<15:8>(v9083)
  t915 = extract<31:0>(v9154)
  t916 = extract<31:0>(v9226)
  t917 = extract<31:0>(v9300)
  t918 = extract<63:56>(v9417)
  t919 = extract<55:48>(v9417)
  t920 = extract<47:40>(v9417)
  t921 = extract<39:32>(v9417)
  t922 = extract<31:24>(v9417)
  t923 = extract<23:16>(v9417)
  t924 = extract<15:8>(v9417)
  t925 = extract<63:56>(v9434)
  t926 = extract<55:48>(v9434)
  t927 = extract<47:40>(v9434)
  t928 = extract<39:32>(v9434)
  t929 = extract<31:24>(v9434)
  t930 = extract<23:16>(v9434)
  t931 = extract<15:8>(v9434)
  t932 = extract<31:0>(v9471)
  t933 = extract<63:56>(v9533)
  t934 = extract<55:48>(v9533)
  t935 = extract<47:40>(v9533)
  t936 = extract<39:32>(v9533)
  t937 = extract<31:24>(v9533)
  t938 = extract<23:16>(v9533)
  t939 = extract<15:8>(v9533)
  t940 = extract<31:0>(v9572)
  t941 = (((v9439 == 1) ? 0x1 : 0x0) & 0x1)
  t942 = zext<?>(v9600)
  t943 = (extract<31:0>(v9553) & v9601)
  t944 = extract<63:56>(v9605)
  t945 = extract<55:48>(v9605)
  t946 = extract<47:40>(v9605)
  t947 = extract<39:32>(v9605)
  t948 = extract<31:24>(v9604)
  t949 = extract<23:16>(v9604)
  t950 = extract<15:8>(v9604)
  t951 = extract<63:56>(v9636)
  t952 = extract<55:48>(v9636)
  t953 = extract<47:40>(v9636)
  t954 = extract<39:32>(v9636)
  t955 = extract<31:24>(v9636)
  t956 = extract<23:16>(v9636)
  t957 = extract<15:8>(v9636)
  t958 = extract<63:56>(v9402)
  t959 = extract<55:48>(v9402)
  t960 = extract<47:40>(v9402)
  t961 = extract<39:32>(v9402)
  t962 = extract<31:24>(v9402)
  t963 = extract<23:16>(v9402)
  t964 = extract<15:8>(v9402)
  t965 = extract<31:0>(v9714)
  t966 = extract<31:0>(v9789)
  t967 = extract<31:0>(v9861)
  t968 = extract<31:0>(v9920)
  t969 = extract<63:56>(v8292)
  t970 = extract<55:48>(v8292)
  t971 = extract<47:40>(v8292)
  t972 = extract<39:32>(v8292)
  t973 = extract<31:24>(v8292)
  t974 = extract<23:16>(v8292)
  t975 = extract<15:8>(v8292)
  t976 = extract<31:0>(v10012)
  t977 = (v10058 - v10065)
  t978 = extract<31:0>(v10105)
  t979 = extract<63:56>(v10234)
  t980 = extract<55:48>(v10234)
  t981 = extract<47:40>(v10234)
  t982 = extract<39:32>(v10234)
  t983 = extract<31:24>(v10234)
  t984 = extract<23:16>(v10234)
  t985 = extract<15:8>(v10234)
  t986 = extract<31:0>(v10304)
  t987 = extract<63:56>(v10363)
  t988 = extract<55:48>(v10363)
  t989 = extract<47:40>(v10363)
  t990 = extract<39:32>(v10363)
  t991 = extract<31:24>(v10363)
  t992 = extract<23:16>(v10363)
  t993 = extract<15:8>(v10363)
  t994 = (((v10438 == 0) ? 0x1 : 0x0) & 0x5a)
  t995 = zext<?>(v10456)
  t996 = extract<63:56>(v10558)
  t997 = extract<55:48>(v10558)
  t998 = extract<47:40>(v10558)
  t999 = extract<39:32>(v10558)
  t1000 = extract<31:24>(v10558)
  t1001 = extract<23:16>(v10558)
  t1002 = extract<15:8>(v10558)
  t1003 = (extract<31:0>(v10625) & extract<31:0>(v10623))
  t1004 = extract<63:56>(v10660)
  t1005 = extract<55:48>(v10660)
  t1006 = extract<47:40>(v10660)
  t1007 = extract<39:32>(v10660)
  t1008 = extract<31:24>(v10660)
  t1009 = extract<23:16>(v10660)
  t1010 = extract<15:8>(v10660)
  t1011 = extract<31:0>(v10742)
  t1012 = (v10850 & 0x3ffffff)
  t1013 = extract<31:0>((0x10 + v10742))
  t1014 = (v10861 & 0x3ffffff)
  t1015 = extract<31:0>(v10876)
  t1016 = (v10883 & 0x3ffffff)
  t1017 = (v10864 - v10853)
  t1018 = (extract<31:0>(v10876) + zext<?>(v10896))
  t1019 = (0x3ffffff & v10902)
  t1020 = (v10928 - v10886)
  t1021 = extract<63:56>(v10967)
  t1022 = extract<55:48>(v10967)
  t1023 = extract<47:40>(v10967)
  t1024 = extract<39:32>(v10967)
  t1025 = extract<31:24>(v10967)
  t1026 = extract<23:16>(v10967)
  t1027 = extract<15:8>(v10967)
  t1028 = extract<63:56>(v10980)
  t1029 = extract<55:48>(v10980)
  t1030 = extract<47:40>(v10980)
  t1031 = extract<39:32>(v10980)
  t1032 = extract<31:24>(v10980)
  t1033 = extract<23:16>(v10980)
  t1034 = extract<15:8>(v10980)
  t1035 = extract<63:56>(v10416)
  t1036 = extract<55:48>(v10416)
  t1037 = extract<47:40>(v10416)
  t1038 = extract<39:32>(v10416)
  t1039 = extract<31:24>(v10416)
  t1040 = extract<23:16>(v10416)
  t1041 = extract<15:8>(v10416)
  t1042 = extract<63:56>(v10477)
  t1043 = extract<55:48>(v10477)
  t1044 = extract<47:40>(v10477)
  t1045 = extract<39:32>(v10477)
  t1046 = extract<31:24>(v10477)
  t1047 = extract<23:16>(v10477)
  t1048 = extract<15:8>(v10477)
  t1049 = extract<63:56>(v11015)
  t1050 = extract<55:48>(v11015)
  t1051 = extract<47:40>(v11015)
  t1052 = extract<39:32>(v11015)
  t1053 = extract<31:24>(v11015)
  t1054 = extract<23:16>(v11015)
  t1055 = extract<15:8>(v11015)
  t1056 = extract<63:56>(v10800)
  t1057 = extract<55:48>(v10800)
  t1058 = extract<47:40>(v10800)
  t1059 = extract<39:32>(v10800)
  t1060 = extract<31:24>(v10800)
  t1061 = extract<23:16>(v10800)
  t1062 = extract<15:8>(v10800)
  t1063 = extract<63:56>(v10818)
  t1064 = extract<55:48>(v10818)
  t1065 = extract<47:40>(v10818)
  t1066 = extract<39:32>(v10818)
  t1067 = extract<31:24>(v10818)
  t1068 = extract<23:16>(v10818)
  t1069 = extract<15:8>(v10818)
  t1070 = extract<63:56>(v10840)
  t1071 = extract<55:48>(v10840)
  t1072 = extract<47:40>(v10840)
  t1073 = extract<39:32>(v10840)
  t1074 = extract<31:24>(v10840)
  t1075 = extract<23:16>(v10840)
  t1076 = extract<15:8>(v10840)
  t1077 = (extract<15:0>(v10950) + zext<?>(v10959))
  t1078 = zext<?>(v11078)
  t1079 = extract<63:56>(v11212)
  t1080 = extract<55:48>(v11212)
  t1081 = extract<47:40>(v11212)
  t1082 = extract<39:32>(v11212)
  t1083 = extract<31:24>(v11212)
  t1084 = extract<23:16>(v11212)
  t1085 = extract<15:8>(v11212)
  t1086 = extract<63:56>(v11305)
  t1087 = extract<55:48>(v11305)
  t1088 = extract<47:40>(v11305)
  t1089 = extract<39:32>(v11305)
  t1090 = extract<31:24>(v11305)
  t1091 = extract<23:16>(v11305)
  t1092 = extract<15:8>(v11305)
  t1093 = extract<63:56>(v11400)
  t1094 = extract<55:48>(v11400)
  t1095 = extract<47:40>(v11400)
  t1096 = extract<39:32>(v11400)
  t1097 = extract<31:24>(v11400)
  t1098 = extract<23:16>(v11400)
  t1099 = extract<15:8>(v11400)
  t1100 = extract<63:56>(v11433)
  t1101 = extract<55:48>(v11433)
  t1102 = extract<47:40>(v11433)
  t1103 = extract<39:32>(v11433)
  t1104 = extract<31:24>(v11433)
  t1105 = extract<23:16>(v11433)
  t1106 = extract<15:8>(v11433)
  t1107 = extract<63:56>(v11670)
  t1108 = extract<55:48>(v11670)
  t1109 = extract<47:40>(v11670)
  t1110 = extract<39:32>(v11670)
  t1111 = extract<31:24>(v11670)
  t1112 = extract<23:16>(v11670)
  t1113 = extract<15:8>(v11670)
  t1114 = extract<63:56>(v11678)
  t1115 = extract<55:48>(v11678)
  t1116 = extract<47:40>(v11678)
  t1117 = extract<39:32>(v11678)
  t1118 = extract<31:24>(v11678)
  t1119 = extract<23:16>(v11678)
  t1120 = extract<15:8>(v11678)
  t1121 = extract<63:56>(v11710)
  t1122 = extract<55:48>(v11710)
  t1123 = extract<47:40>(v11710)
  t1124 = extract<39:32>(v11710)
  t1125 = extract<31:24>(v11710)
  t1126 = extract<23:16>(v11710)
  t1127 = extract<15:8>(v11710)
  t1128 = extract<63:56>(v11708)
  t1129 = extract<55:48>(v11708)
  t1130 = extract<47:40>(v11708)
  t1131 = extract<39:32>(v11708)
  t1132 = extract<31:24>(v11708)
  t1133 = extract<23:16>(v11708)
  t1134 = extract<15:8>(v11708)
  t1135 = extract<63:56>(v11792)
  t1136 = extract<55:48>(v11792)
  t1137 = extract<47:40>(v11792)
  t1138 = extract<39:32>(v11792)
  t1139 = extract<31:24>(v11792)
  t1140 = extract<23:16>(v11792)
  t1141 = extract<15:8>(v11792)
  t1142 = extract<63:56>(v11829)
  t1143 = extract<55:48>(v11829)
  t1144 = extract<47:40>(v11829)
  t1145 = extract<39:32>(v11829)
  t1146 = extract<31:24>(v11829)
  t1147 = extract<23:16>(v11829)
  t1148 = extract<15:8>(v11829)
  t1149 = extract<63:56>(v11842)
  t1150 = extract<55:48>(v11842)
  t1151 = extract<47:40>(v11842)
  t1152 = extract<39:32>(v11842)
  t1153 = extract<31:24>(v11842)
  t1154 = extract<23:16>(v11842)
  t1155 = extract<15:8>(v11842)
  t1156 = (v12047 & v12032)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f8ba18: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420f10ea: mov rax, r12
    rax = v2673;

    // 0x1420f10ed: mov r12, qword ptr [r12 + 0x1a8]
    r12 = v2755;

    // 0x1420f10f5: mov rbp, qword ptr [rax + 0x1b0]
    rbp = v2770;

    // 0x1420f10fc: mov r9, rax
    r9 = v2829;

    // 0x1420f1109: mov r8, r12
    r8 = v2831;

    // 0x1420f1113: mov rdx, r8
    rdx = v2848;

    // 0x1420f1120: mov rsi, r8
    rsi = v2848;

    // 0x1420f112d: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2406;

    // 0x1420f1134: mov r13, r9
    r13 = v2835;

    // 0x1420f114d: mov r8, r12
    r8 = v2831;

    // 0x1420f1157: mov rdx, r8
    rdx = v2935;

    // 0x1420f115e: mov r9, r8
    r9 = v2935;

    // 0x1420f1194: mov r9, r12
    r9 = v2831;

    // 0x1420f119e: mov rdx, r9
    rdx = v3018;

    // 0x1420f11a5: mov r10, r9
    r10 = v3018;

    // 0x1420f11c9: mov r14, rcx
    r14 = v3071;

    // 0x1420f11db: mov r9, r12
    r9 = v2831;

    // 0x1420f11e5: mov rdx, r9
    rdx = v3102;

    // 0x1420f11ec: mov r10, r9
    r10 = v3102;

    // 0x1420f122f: mov r9, r12
    r9 = v2831;

    // 0x1420f1239: mov rdx, r9
    rdx = v3209;

    // 0x1420f1240: mov r10, r9
    r10 = v3209;

    // 0x1420f124d: xor r10, r9
    r10 = v3209;

    // 0x1420f1276: mov rbx, rcx
    rbx = v3284;

    // 0x1420f1288: mov r9, r11
    r9 = v2898;

    // 0x1420f128b: xor r9, r8
    r9 = v3304;

    // 0x1420f1292: mov rdx, r9
    rdx = v3315;

    // 0x1420f1299: mov rsi, r9
    rsi = v3315;

    // 0x1420f12b7: mov r9, r11
    r9 = v2898;

    // 0x1420f12ba: mov r14, r11
    r14 = v2898;

    // 0x1420f12bd: xor r9, r8
    r9 = v3359;

    // 0x1420f12c4: mov rdx, r9
    rdx = v3372;

    // 0x1420f12cb: mov r10, r9
    r10 = v3372;

    // 0x1420f12f9: mov r10, r11
    r10 = v2898;

    // 0x1420f12fc: xor r10, r9
    r10 = v3432;

    // 0x1420f1303: mov rdx, r10
    rdx = v3443;

    // 0x1420f130a: mov r11, r10
    r11 = v3443;

    // 0x1420f134c: mov r9, r14
    r9 = v3363;

    // 0x1420f134f: xor r9, r8
    r9 = v3523;

    // 0x1420f1356: mov rdx, r9
    rdx = v3545;

    // 0x1420f135d: mov r10, r9
    r10 = v3545;

    // 0x1420f136a: xor r10, r9
    r10 = v3545;

    // 0x1420f138b: mov r10, rcx
    r10 = v3610;

    // 0x1420f139d: mov r9, r14
    r9 = v3363;

    // 0x1420f13a0: xor r9, r8
    r9 = v3630;

    // 0x1420f13a7: mov rdx, r9
    rdx = v3641;

    // 0x1420f13ae: mov r11, r9
    r11 = v3641;

    // 0x1420f13cd: mov rax, r11
    rax = v3685;

    // 0x1420f13d0: sub rax, rdi
    rax = v3703;

    // 0x1420f140d: add r15, rdi
    r15 = v3483;

    // 0x1420f1410: mov rdi, qword ptr [r13 + 0x88]
    rdi = v2058;

    // 0x1420f1421: mov r10, rdi
    r10 = v3784;

    // 0x1420f1424: xor r10, r9
    r10 = t1;

    // 0x1420f1427: imul r10, r9
    r10 = t2;

    // 0x1420f142b: mov rdx, r10
    rdx = v3797;

    // 0x1420f142e: shr rdx, 0x3c
    rdx = t3;

    // 0x1420f1438: mov r8, r10
    r8 = v3797;

    // 0x1420f143d: shr r8, cl
    r8 = t4;

    // 0x1420f1440: mov ecx, edx
    rcx = t5;

    // 0x1420f1442: shr r8, cl
    r8 = t6;

    // 0x1420f1445: xor r8, r10
    r8 = t7;

    // 0x1420f1452: mov r14, rdi
    r14 = v3784;

    // 0x1420f1455: xor r14, r11
    r14 = t8;

    // 0x1420f1458: imul r14, r11
    r14 = t9;

    // 0x1420f145c: mov rdx, r14
    rdx = v3866;

    // 0x1420f145f: shr rdx, 0x3c
    rdx = t10;

    // 0x1420f1463: mov r10, r14
    r10 = v3866;

    // 0x1420f1468: shr r10, cl
    r10 = t11;

    // 0x1420f146b: mov ecx, edx
    rcx = t12;

    // 0x1420f146d: shr r10, cl
    r10 = t13;

    // 0x1420f1470: imul r8, r9
    r8 = t14;

    // 0x1420f1474: xor r10, r14
    r10 = t15;

    // 0x1420f1477: imul r10, r11
    r10 = t16;

    // 0x1420f147b: xor r10, r8
    r10 = t17;

    // 0x1420f1488: mov r11, rdi
    r11 = v3784;

    // 0x1420f148b: xor r11, r9
    r11 = t18;

    // 0x1420f148e: imul r11, r9
    r11 = t19;

    // 0x1420f1492: mov rdx, r11
    rdx = v3933;

    // 0x1420f1495: shr rdx, 0x3c
    rdx = t20;

    // 0x1420f1499: mov r14, r11
    r14 = v3933;

    // 0x1420f149e: shr r14, cl
    r14 = t21;

    // 0x1420f14a1: mov ecx, edx
    rcx = t22;

    // 0x1420f14a3: shr r14, cl
    r14 = t23;

    // 0x1420f14b0: xor rcx, r10
    rcx = t24;

    // 0x1420f14b3: xor r14, r11
    r14 = t25;

    // 0x1420f14b6: imul r14, r9
    r14 = t26;

    // 0x1420f14ba: xor r14, r8
    r14 = t27;

    // 0x1420f14c7: xor rdx, r14
    rdx = t28;

    // 0x1420f14dd: sub r13, r15
    r13 = v4023;

    // 0x1420f14e0: imul r13, rsi
    r13 = v4025;

    // 0x1420f14e4: or rdx, rcx
    rdx = t29;

    // 0x1420f14e7: sete r9b
    r9 = t30;

    // 0x1420f14f5: mov r11, rdi
    r11 = v3784;

    // 0x1420f14f8: xor r11, r10
    r11 = t31;

    // 0x1420f14fb: imul r11, r10
    r11 = t32;

    // 0x1420f14ff: mov rdx, r11
    rdx = v4057;

    // 0x1420f1502: shr rdx, 0x3c
    rdx = t33;

    // 0x1420f1506: mov r14, r11
    r14 = v4057;

    // 0x1420f150b: shr r14, cl
    r14 = t34;

    // 0x1420f150e: mov ecx, edx
    rcx = t35;

    // 0x1420f1510: shr r14, cl
    r14 = t36;

    // 0x1420f1513: xor r14, r11
    r14 = t37;

    // 0x1420f1516: imul r14, r10
    r14 = t38;

    // 0x1420f151a: and bl, r9b
    rbx = t39;

    // 0x1420f151d: xor r14, r8
    r14 = t40;

    // 0x1420f1532: sete dl
    rdx = t41;

    // 0x1420f1535: movzx ecx, bl
    rcx = t42;

    // 0x1420f1538: and edx, ecx
    rdx = t43;

    // 0x1420f153a: mov rsi, rdx
    rsi = v4135;

    // 0x1420f154c: xor rdi, r10
    rdi = t44;

    // 0x1420f154f: imul rdi, r10
    rdi = t45;

    // 0x1420f1553: mov rdx, rdi
    rdx = v4164;

    // 0x1420f1556: shr rdx, 0x3c
    rdx = t46;

    // 0x1420f155a: mov r9, rdi
    r9 = v4164;

    // 0x1420f155f: shr r9, cl
    r9 = t47;

    // 0x1420f1562: mov ecx, edx
    rcx = t48;

    // 0x1420f1564: shr r9, cl
    r9 = t49;

    // 0x1420f1567: xor r9, rdi
    r9 = t50;

    // 0x1420f156a: imul r9, r10
    r9 = t51;

    // 0x1420f156e: xor r9, r8
    r9 = t52;

    // 0x1420f1579: mov rax, r9
    rax = v4209;

    // 0x1420f157c: sub rax, r15
    rax = v4227;

    // 0x1420f157f: mov r9, r13
    r9 = v4033;

    // 0x1420f1582: sub rax, r13
    rax = t53;

    // 0x1420f158f: add r8, rax
    r8 = t54;

    // 0x1420f1592: imul r8, rsi
    r8 = t55;

    // 0x1420f1596: mov rsi, r8
    rsi = v4257;

    // 0x1420f15cc: mov rax, qword ptr [rsp + 0x18]
    rax = v2835;

    // 0x1420f15d1: mov rcx, qword ptr [rax + 0x1a0]
    rcx = v2742;

    // 0x1420f15f7: mov r14, r12
    r14 = v4351;

    // 0x1420f1601: mov rdx, r14
    rdx = v4369;

    // 0x1420f160a: mov rdi, rbp
    rdi = v2833;

    // 0x1420f1616: mov r11, r14
    r11 = v4369;

    // 0x1420f1623: lea rcx, [rsi + r13]
    rcx = t56;

    // 0x1420f1630: add rcx, r15
    rcx = v4432;

    // 0x1420f163d: sub rbx, rcx
    rbx = t57;

    // 0x1420f164a: mov rdx, r12
    rdx = v4351;

    // 0x1420f1654: mov r13, rdx
    r13 = v4485;

    // 0x1420f165b: mov rbp, rdx
    rbp = v4485;

    // 0x1420f1684: mov r10, r12
    r10 = v4351;

    // 0x1420f168e: mov rdx, r10
    rdx = v4558;

    // 0x1420f1695: mov r14, r10
    r14 = v4558;

    // 0x1420f16e9: mov r14, r12
    r14 = v4351;

    // 0x1420f16f3: mov rdx, r14
    rdx = v4673;

    // 0x1420f16fa: mov r13, r14
    r13 = v4673;

    // 0x1420f1744: mov r14, r12
    r14 = v4351;

    // 0x1420f174e: mov rdx, r14
    rdx = v4778;

    // 0x1420f1755: mov rdi, r14
    rdi = v4778;

    // 0x1420f1774: mov rcx, rdi
    rcx = v4822;

    // 0x1420f1777: sub rcx, r15
    rcx = v4840;

    // 0x1420f177d: mov r9, qword ptr [rsp + 0x70]
    r9 = v4257;

    // 0x1420f1782: sub rcx, r9
    rcx = t58;

    // 0x1420f1785: sub rcx, rbx
    rcx = v4860;

    // 0x1420f1792: add rbp, rcx
    rbp = t59;

    // 0x1420f179f: mov rsi, r12
    rsi = v4351;

    // 0x1420f17a9: mov rdx, rsi
    rdx = v4897;

    // 0x1420f17b0: mov r14, rsi
    r14 = v4897;

    // 0x1420f17ca: mov rdx, r12
    rdx = v4351;

    // 0x1420f17d4: mov r11, rdx
    r11 = v4948;

    // 0x1420f17db: mov r13, rdx
    r13 = v4948;

    // 0x1420f1801: mov rdi, r12
    rdi = v4351;

    // 0x1420f180b: mov rdx, rdi
    rdx = v5014;

    // 0x1420f1812: mov r11, rdi
    r11 = v5014;

    // 0x1420f1858: mov r13, r12
    r13 = v4351;

    // 0x1420f1862: mov rdx, r13
    rdx = v5107;

    // 0x1420f1869: mov r11, r13
    r11 = v5107;

    // 0x1420f189e: mov rdi, rdx
    rdi = v5181;

    // 0x1420f18b2: mov rdx, r12
    rdx = v5199;

    // 0x1420f18b9: mov r10, r12
    r10 = v5199;

    // 0x1420f18d5: mov rax, r10
    rax = v5243;

    // 0x1420f18d8: sub rax, r15
    rax = v5261;

    // 0x1420f18df: sub rax, r9
    rax = t60;

    // 0x1420f18e2: sub rax, rbx
    rax = v5279;

    // 0x1420f18e5: sub rax, rbp
    rax = v5287;

    // 0x1420f18f2: add rsi, rax
    rsi = t61;

    // 0x1420f18f5: mov rdx, qword ptr [rsp + 0x18]
    rdx = v2835;

    // 0x1420f18fa: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1420f1901: add r15, rax
    r15 = v5315;

    // 0x1420f1904: add r15, qword ptr [rsp + 0x20]
    r15 = t62;

    // 0x1420f1909: add r15, rbx
    r15 = v5336;

    // 0x1420f190c: add r15, rbp
    r15 = v5344;

    // 0x1420f1919: add r9, r15
    r9 = t63;

    // 0x1420f191c: mov rcx, rdi
    rcx = v5188;

    // 0x1420f1923: add r9, rsi
    r9 = v5362;

    // 0x1420f192b: mov rax, qword ptr [rsp + 0x40]
    rax = v2833;

    // 0x1420f1932: mov rdi, qword ptr [rdx + 0x30]
    rdi = v2050;

    // 0x1420f1936: mov rsi, qword ptr [rdx + 0x198]
    rsi = v2729;

    // 0x1420f193f: sub rdi, rbx
    rdi = t64;

    // 0x1420f1948: mov r11, qword ptr [rsp + 0x80]
    r11 = v4291;

    // 0x1420f1950: or r11, rax
    r11 = v5422;

    // 0x1420f1953: or r11, rcx
    r11 = v5424;

    // 0x1420f1956: mov r15, rcx
    r15 = v5370;

    // 0x1420f195e: mov r14, qword ptr [rsp + 0x28]
    r14 = v4749;

    // 0x1420f1963: or r11, r14
    r11 = v5431;

    // 0x1420f1966: imul r11, rdi
    r11 = v5405;

    // 0x1420f196a: add r11, rbx
    r11 = t65;

    // 0x1420f196d: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4636;

    // 0x1420f1972: mov rdi, qword ptr [rsp + 0x30]
    rdi = v3744;

    // 0x1420f1977: or rdi, rcx
    rdi = v5472;

    // 0x1420f197a: or rdi, rax
    rdi = v5415;

    // 0x1420f197d: mov r10, qword ptr [rsp + 0x50]
    r10 = v4135;

    // 0x1420f1982: or rdi, r10
    rdi = v5490;

    // 0x1420f1985: or rdi, r15
    rdi = v5492;

    // 0x1420f1988: or rdi, r14
    rdi = v5499;

    // 0x1420f199a: imul rax, rdi
    rax = t66;

    // 0x1420f19a8: add rdi, rax
    rdi = t67;

    // 0x1420f19ab: mov r14, qword ptr [rdx + 0xa8]
    r14 = v2315;

    // 0x1420f19b2: imul rdi, r14
    rdi = t68;

    // 0x1420f19c0: mov rax, qword ptr [rsp + 0x48]
    rax = v4325;

    // 0x1420f19c5: mov r15, rax
    r15 = v5548;

    // 0x1420f19da: mov r13, rax
    r13 = v5548;

    // 0x1420f19dd: mov r8, qword ptr [rsp + 0x90]
    r8 = v3363;

    // 0x1420f19e5: add r8, rbp
    r8 = v5558;

    // 0x1420f19ea: mov rax, qword ptr [rsp + 0xa0]
    rax = v3262;

    // 0x1420f19f7: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x1420f1a11: mov r9, rdx
    r9 = v5313;

    // 0x1420f1a17: mov rax, r13
    rax = v5562;

    // 0x1420f1a26: mov rdi, rcx
    rdi = v5472;

    // 0x1420f1a29: mov r13, qword ptr [rsp + 0x58]
    r13 = v4005;

    // 0x1420f1a2e: or rdi, r13
    rdi = v5663;

    // 0x1420f1a31: mov rdx, qword ptr [rsp + 0xa8]
    rdx = v3169;

    // 0x1420f1a3c: or rdi, rbx
    rdi = v5674;

    // 0x1420f1a3f: mov rcx, qword ptr [rsp + 0x60]
    rcx = v3610;

    // 0x1420f1a44: or rdi, rcx
    rdi = v5681;

    // 0x1420f1a47: mov rbp, r10
    rbp = v5490;

    // 0x1420f1a4a: or rdi, r10
    rdi = t69;

    // 0x1420f1a4d: imul rdi, r8
    rdi = t70;

    // 0x1420f1a51: add r15, rdi
    r15 = t71;

    // 0x1420f1a54: sub rax, rdi
    rax = t72;

    // 0x1420f1a57: sub r8, rdi
    r8 = t73;

    // 0x1420f1a5a: mov r10, qword ptr [rsp + 0x28]
    r10 = v4749;

    // 0x1420f1a63: add r15, rax
    r15 = v5710;

    // 0x1420f1a66: sub r8, rax
    r8 = v5726;

    // 0x1420f1a69: mov r11, qword ptr [rsp + 0x38]
    r11 = v5370;

    // 0x1420f1a72: add r8, r15
    r8 = v5740;

    // 0x1420f1a86: imul rax, qword ptr [rsp + 0x30]
    rax = t74;

    // 0x1420f1a96: add rdi, rax
    rdi = t75;

    // 0x1420f1a99: imul rdi, qword ptr [r9 + 0x120]
    rdi = t76;

    // 0x1420f1ab2: mov rdi, rsi
    rdi = v5401;

    // 0x1420f1abf: mov rax, rsi
    rax = v5401;

    // 0x1420f1ae3: or rbx, rcx
    rbx = v5871;

    // 0x1420f1ae6: mov r9, rcx
    r9 = v5688;

    // 0x1420f1ae9: imul rbx, rax
    rbx = v5880;

    // 0x1420f1afa: imul r15, r13
    r15 = v5903;

    // 0x1420f1b0b: mov rcx, qword ptr [rsp + 0x40]
    rcx = v2833;

    // 0x1420f1b26: imul rax, rbp
    rax = t77;

    // 0x1420f1b2a: mov rdx, rbp
    rdx = v5697;

    // 0x1420f1b2d: sub r14, rax
    r14 = t78;

    // 0x1420f1b3a: add r8, r14
    r8 = t79;

    // 0x1420f1b40: lea rbx, [rax + r15]
    rbx = t80;

    // 0x1420f1b44: sub rsi, rax
    rsi = t81;

    // 0x1420f1b4d: add rbx, r8
    rbx = v5992;

    // 0x1420f1b50: sub rsi, r8
    rsi = v5994;

    // 0x1420f1b53: mov rax, rbx
    rax = v6006;

    // 0x1420f1b56: neg rax
    rax = t82;

    // 0x1420f1b5d: sub rsi, rax
    rsi = v6014;

    // 0x1420f1b60: add rsi, rdi
    rsi = t83;

    // 0x1420f1b63: add rax, rbx
    rax = v6006;

    // 0x1420f1b70: add rdi, rax
    rdi = t84;

    // 0x1420f1b77: add rdi, rsi
    rdi = v6062;

    // 0x1420f1b7a: mov r11, qword ptr [rsp + 0x18]
    r11 = v2835;

    // 0x1420f1b93: mov rcx, qword ptr [rsp]
    rcx = v5315;

    // 0x1420f1b97: mov rsi, rcx
    rsi = v6104;

    // 0x1420f1b9d: mov rdi, qword ptr [rsp + 8]
    rdi = v5590;

    // 0x1420f1bb0: mov r15, rdi
    r15 = v6120;

    // 0x1420f1bbc: mov r8, rsi
    r8 = v6108;

    // 0x1420f1bbf: sub r8, r15
    r8 = v6136;

    // 0x1420f1bc5: lea rbx, [r14 + r15]
    rbx = v6118;

    // 0x1420f1bda: add rbx, r12
    rbx = v6154;

    // 0x1420f1bea: imul rbp, r13
    rbp = v6180;

    // 0x1420f1bfe: mov r10, rdx
    r10 = v5964;

    // 0x1420f1c01: imul rax, rdx
    rax = t85;

    // 0x1420f1c05: sub r8, r12
    r8 = v6146;

    // 0x1420f1c0b: sub r8, rax
    r8 = t86;

    // 0x1420f1c18: add rcx, r8
    rcx = t87;

    // 0x1420f1c1b: mov rdx, qword ptr [rsp + 0x48]
    rdx = v4325;

    // 0x1420f1c23: sub rdx, r15
    rdx = v6252;

    // 0x1420f1c26: sub rdx, r12
    rdx = v6260;

    // 0x1420f1c2c: add rbx, rax
    rbx = t88;

    // 0x1420f1c2f: sub rdx, rax
    rdx = t89;

    // 0x1420f1c38: add rbx, rcx
    rbx = v6284;

    // 0x1420f1c3b: sub rdx, rcx
    rdx = v6292;

    // 0x1420f1c3e: sub rdi, rbx
    rdi = t90;

    // 0x1420f1c41: mov r12, qword ptr [rsp + 0x28]
    r12 = v4749;

    // 0x1420f1c4a: sub rdx, rdi
    rdx = v6312;

    // 0x1420f1c57: add rax, rdx
    rax = t91;

    // 0x1420f1c5a: add rdi, rbx
    rdi = v6304;

    // 0x1420f1c67: add rcx, rdi
    rcx = t92;

    // 0x1420f1c6a: mov rbp, qword ptr [rsp + 0x38]
    rbp = v5370;

    // 0x1420f1c73: add rcx, rax
    rcx = v6362;

    // 0x1420f1c7d: mov rax, qword ptr [rsp + 0xc0]
    rax = v2979;

    // 0x1420f1c85: mov rcx, qword ptr [rsp + 0xb8]
    rcx = v3685;

    // 0x1420f1ca1: add rdi, rax
    rdi = v6395;

    // 0x1420f1cb4: imul r8, r13
    r8 = v6439;

    // 0x1420f1cb8: mov rax, qword ptr [rsp + 0x98]
    rax = v4209;

    // 0x1420f1cc0: sub rax, rdi
    rax = t93;

    // 0x1420f1cc3: sub rax, r8
    rax = t94;

    // 0x1420f1cd0: add r14, rax
    r14 = t95;

    // 0x1420f1cd3: imul r14, r10
    r14 = t96;

    // 0x1420f1ce1: mov r9, qword ptr [rsp + 0x68]
    r9 = v3284;

    // 0x1420f1cf8: mov rax, qword ptr [rsp + 8]
    rax = v5590;

    // 0x1420f1cfd: add r9, rax
    r9 = v6497;

    // 0x1420f1d06: sub rax, r14
    rax = t97;

    // 0x1420f1d13: add rcx, rax
    rcx = t98;

    // 0x1420f1d16: mov r13, qword ptr [rsp + 0x10]
    r13 = v4636;

    // 0x1420f1d1f: mov rax, qword ptr [rsp + 0x88]
    rax = v4822;

    // 0x1420f1d2d: sub rax, r14
    rax = t99;

    // 0x1420f1d30: sub rax, rcx
    rax = v6565;

    // 0x1420f1d33: mov rdx, rax
    rdx = v6573;

    // 0x1420f1d40: add rax, rdx
    rax = t100;

    // 0x1420f1d4b: mov r11, r12
    r11 = v6328;

    // 0x1420f1d55: sub rsi, r14
    rsi = t101;

    // 0x1420f1d58: sub rsi, rcx
    rsi = v6615;

    // 0x1420f1d5b: sub rsi, rax
    rsi = v6623;

    // 0x1420f1d68: add r10, rsi
    r10 = t102;

    // 0x1420f1d6b: mov rdx, qword ptr [rsp]
    rdx = v5315;

    // 0x1420f1d75: add rdi, r14
    rdi = t103;

    // 0x1420f1d78: add rdi, rcx
    rdi = v6667;

    // 0x1420f1d7b: add rdi, rax
    rdi = v6675;

    // 0x1420f1d88: add rax, rdi
    rax = t104;

    // 0x1420f1d8f: add rax, r10
    rax = v6693;

    // 0x1420f1d92: mov r12, qword ptr [rsp + 0x18]
    r12 = v2835;

    // 0x1420f1dbf: add rcx, rax
    rcx = v6738;

    // 0x1420f1dd4: add rax, r15
    rax = v6769;

    // 0x1420f1ddd: sub r15, rax
    r15 = v6487;

    // 0x1420f1dea: add rcx, r15
    rcx = v6791;

    // 0x1420f1ded: imul rcx, qword ptr [rsp + 0x58]
    rcx = v6793;

    // 0x1420f1e03: imul rsi, qword ptr [rsp + 0x50]
    rsi = t105;

    // 0x1420f1e09: sub r15, rsi
    r15 = t106;

    // 0x1420f1e16: add rdi, r15
    rdi = t107;

    // 0x1420f1e1d: sub r15, rdi
    r15 = v6827;

    // 0x1420f1e20: add rbx, r15
    rbx = t108;

    // 0x1420f1e27: sub r15, rbx
    r15 = v6849;

    // 0x1420f1e34: add r8, r15
    r8 = t109;

    // 0x1420f1e3b: add r9, rax
    r9 = v6499;

    // 0x1420f1e41: add r9, rsi
    r9 = t110;

    // 0x1420f1e44: add r9, rdi
    r9 = v6907;

    // 0x1420f1e47: add r9, rbx
    r9 = v6915;

    // 0x1420f1e4a: add r9, r8
    r9 = v6923;

    // 0x1420f1e57: add rax, r9
    rax = t111;

    // 0x1420f1e5a: add rax, qword ptr [rsp + 0x20]
    rax = t112;

    // 0x1420f1e66: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6970;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5797;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6750;

    // 0x1418a23a5: mov rax, rcx
    rax = v6992;

    // 0x1418a23a8: and rax, r10
    rax = t113;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t114;

    // 0x1418a23af: and rdx, r10
    rdx = t115;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6992;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t116;

    // 0x1418a23bc: mov esi, r13d
    rsi = t117;

    // 0x1418a23bf: adc esi, 0
    rsi = t118;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t119;

    // 0x1418a23c6: or rsi, rdx
    rsi = t120;

    // 0x1418a23d6: seta dl
    rdx = t121;

    // 0x1418a240c: mov rdx, r9
    rdx = v7127;

    // 0x1418a240f: sub rdx, rsi
    rdx = t122;

    // 0x1418a2433: imul rdx, rdi
    rdx = t123;

    // 0x1418a243e: mov r11, rdx
    r11 = v7173;

    // 0x1418a2441: shr r11, 0x25
    r11 = t124;

    // 0x1418a2445: add rdx, 0x14
    rdx = t125;

    // 0x1418a2449: and rdx, r10
    rdx = t126;

    // 0x1418a2450: adc r11d, 0
    r11 = t127;

    // 0x1418a2454: shl r11, 0x25
    r11 = t128;

    // 0x1418a2458: or r11, rdx
    r11 = t129;

    // 0x1418a245b: mov rdx, r9
    rdx = v7127;

    // 0x1418a245e: sub rdx, r11
    rdx = t130;

    // 0x1418a2469: add rcx, 0x38
    rcx = t131;

    // 0x1418a246d: and rcx, r10
    rcx = t132;

    // 0x1418a2474: adc r13d, 0
    r13 = t133;

    // 0x1418a2478: shl r13, 0x25
    r13 = t134;

    // 0x1418a247c: or r13, rcx
    r13 = t135;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v7127;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7327;

    // 0x1418a24b4: add r14, r8
    r14 = v7359;

    // 0x1418a24e9: add r8, rdx
    r8 = v7417;

    // 0x1418a24f3: mov rcx, r9
    rcx = v7127;

    // 0x1418a24f6: sub rcx, r13
    rcx = t136;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5542;

    // 0x1418a251a: imul r8, rcx
    r8 = t137;

    // 0x1418a2525: mov rdx, r8
    rdx = v7495;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t138;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t139;

    // 0x1418a2530: and rcx, r10
    rcx = t140;

    // 0x1418a2537: adc edx, 0
    rdx = t141;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t142;

    // 0x1418a253e: or rdx, rcx
    rdx = t143;

    // 0x1418a2548: sub r9, rdx
    r9 = t144;

    // 0x1418a2574: mov rdi, rax
    rdi = v7615;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6705;

    // 0x1418a258d: mov r12, r14
    r12 = v7625;

    // 0x1418a2590: xor r12, r10
    r12 = t145;

    // 0x1418a2593: imul r12, r10
    r12 = t146;

    // 0x1418a2597: mov rdx, r12
    rdx = v7649;

    // 0x1418a259a: shr rdx, 0x3c
    rdx = t147;

    // 0x1418a25a5: mov r15, r12
    r15 = v7649;

    // 0x1418a25aa: shr r15, cl
    r15 = t148;

    // 0x1418a25ad: mov ecx, edx
    rcx = t149;

    // 0x1418a25af: shr r15, cl
    r15 = t150;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7625;

    // 0x1418a25c9: xor rdx, r9
    rdx = t151;

    // 0x1418a25cc: imul rdx, r9
    rdx = t152;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7730;

    // 0x1418a25d3: shr r8, 0x3c
    r8 = t153;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7730;

    // 0x1418a25dc: shr rdi, cl
    rdi = t154;

    // 0x1418a25df: mov ecx, r8d
    rcx = t155;

    // 0x1418a25e2: shr rdi, cl
    rdi = t156;

    // 0x1418a25e5: xor r15, r12
    r15 = t157;

    // 0x1418a25e8: imul r15, r10
    r15 = t158;

    // 0x1418a25ec: xor rdi, rdx
    rdi = t159;

    // 0x1418a25ef: imul rdi, r9
    rdi = t160;

    // 0x1418a25fd: mov r8, r14
    r8 = v7625;

    // 0x1418a2600: xor r8, r10
    r8 = t161;

    // 0x1418a2603: imul r8, r10
    r8 = t162;

    // 0x1418a2607: mov rdx, r8
    rdx = v7797;

    // 0x1418a260a: shr rdx, 0x3c
    rdx = t163;

    // 0x1418a260e: mov r9, r8
    r9 = v7797;

    // 0x1418a2613: shr r9, cl
    r9 = t164;

    // 0x1418a2616: mov ecx, edx
    rcx = t165;

    // 0x1418a2618: shr r9, cl
    r9 = t166;

    // 0x1418a261b: xor r9, r8
    r9 = t167;

    // 0x1418a261e: imul r9, r10
    r9 = t168;

    // 0x1418a2622: xor rdi, r15
    rdi = t169;

    // 0x1418a2636: add rcx, rdi
    rcx = t170;

    // 0x1418a263d: xor r9, r15
    r9 = t171;

    // 0x1418a264c: xor r12, r9
    r12 = t172;

    // 0x1418a264f: setne cl
    rcx = t173;

    // 0x1418a2663: mov rdx, r14
    rdx = v7625;

    // 0x1418a2666: xor rdx, rdi
    rdx = t174;

    // 0x1418a2669: imul rdx, rdi
    rdx = t175;

    // 0x1418a266d: mov r8, rdx
    r8 = v7928;

    // 0x1418a2670: shr r8, 0x3c
    r8 = t176;

    // 0x1418a2674: mov r9, rdx
    r9 = v7928;

    // 0x1418a2679: shr r9, cl
    r9 = t177;

    // 0x1418a267c: mov ecx, r8d
    rcx = t178;

    // 0x1418a267f: shr r9, cl
    r9 = t179;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6713;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5376;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v5464;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5762;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6074;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6376;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7139;

    // 0x1418a26dd: xor r9, rdx
    r9 = t180;

    // 0x1418a26e0: imul r9, rdi
    r9 = t181;

    // 0x1418a26e4: xor r9, r15
    r9 = t182;

    // 0x1418a26f3: xor rsi, r9
    rsi = t183;

    // 0x1418a26f6: setne cl
    rcx = t184;

    // 0x1418a2700: or rsi, r12
    rsi = t185;

    // 0x1418a270d: xor r14, rdi
    r14 = t186;

    // 0x1418a2710: imul r14, rdi
    r14 = t187;

    // 0x1418a2714: mov rdx, r14
    rdx = v8129;

    // 0x1418a2717: shr rdx, 0x3c
    rdx = t188;

    // 0x1418a271b: mov r8, r14
    r8 = v8129;

    // 0x1418a2720: shr r8, cl
    r8 = t189;

    // 0x1418a2723: mov ecx, edx
    rcx = t190;

    // 0x1418a2725: shr r8, cl
    r8 = t191;

    // 0x1418a2728: xor r8, r14
    r8 = t192;

    // 0x1418a272b: imul r8, rdi
    r8 = t193;

    // 0x1418a272f: xor r8, r15
    r8 = t194;

    // 0x1418a273e: xor rcx, r8
    rcx = t195;

    // 0x1418a2741: setne dl
    rdx = t196;

    // 0x1418a274d: or rcx, rsi
    rcx = t197;

    // 0x1418a2750: sete bl
    rbx = t198;

    // 0x1418a275d: mov rsi, r10
    rsi = v8055;

    // 0x1418a2760: mov r15, r10
    r15 = v8055;

    // 0x1418a2763: xor r15, r14
    r15 = t199;

    // 0x1418a2766: imul r15, r14
    r15 = t200;

    // 0x1418a276a: mov rdx, r15
    rdx = v8239;

    // 0x1418a276d: shr rdx, 0x3c
    rdx = t201;

    // 0x1418a2771: mov r10, r15
    r10 = v8239;

    // 0x1418a2776: shr r10, cl
    r10 = t202;

    // 0x1418a2779: mov ecx, edx
    rcx = t203;

    // 0x1418a277b: shr r10, cl
    r10 = t204;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7253;

    // 0x1418a2797: mov r8, rsi
    r8 = v8228;

    // 0x1418a279a: mov r12, rsi
    r12 = v8228;

    // 0x1418a279d: xor r8, rdi
    r8 = t205;

    // 0x1418a27a0: imul r8, rdi
    r8 = t206;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8301;

    // 0x1418a27a7: shr rdx, 0x3c
    rdx = t207;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8301;

    // 0x1418a27b0: shr rsi, cl
    rsi = t208;

    // 0x1418a27b3: mov ecx, edx
    rcx = t209;

    // 0x1418a27b5: shr rsi, cl
    rsi = t210;

    // 0x1418a27b8: xor r10, r15
    r10 = t211;

    // 0x1418a27bb: imul r10, r14
    r10 = t212;

    // 0x1418a27bf: xor rsi, r8
    rsi = t213;

    // 0x1418a27c2: imul rsi, rdi
    rsi = t214;

    // 0x1418a27c6: xor r10, rsi
    r10 = t215;

    // 0x1418a27d3: mov r8, r12
    r8 = v8292;

    // 0x1418a27d6: xor r8, rdi
    r8 = t216;

    // 0x1418a27d9: imul r8, rdi
    r8 = t217;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8375;

    // 0x1418a27e0: shr rdx, 0x3c
    rdx = t218;

    // 0x1418a27e4: mov r9, r8
    r9 = v8375;

    // 0x1418a27e9: shr r9, cl
    r9 = t219;

    // 0x1418a27ec: mov ecx, edx
    rcx = t220;

    // 0x1418a27ee: shr r9, cl
    r9 = t221;

    // 0x1418a27fb: xor rcx, r10
    rcx = t222;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8411;

    // 0x1418a2808: xor r9, r8
    r9 = t223;

    // 0x1418a280b: imul r9, rdi
    r9 = t224;

    // 0x1418a280f: xor r9, rsi
    r9 = t225;

    // 0x1418a281e: xor r10, r9
    r10 = t226;

    // 0x1418a2821: sete cl
    rcx = t227;

    // 0x1418a2835: mov r8, r12
    r8 = v8292;

    // 0x1418a2838: xor r8, rdi
    r8 = t228;

    // 0x1418a283b: imul r8, rdi
    r8 = t229;

    // 0x1418a283f: mov rdx, r8
    rdx = v8489;

    // 0x1418a2842: shr rdx, 0x3c
    rdx = t230;

    // 0x1418a2846: mov r9, r8
    r9 = v8489;

    // 0x1418a284b: shr r9, cl
    r9 = t231;

    // 0x1418a284e: mov ecx, edx
    rcx = t232;

    // 0x1418a2850: shr r9, cl
    r9 = t233;

    // 0x1418a2853: xor r9, r8
    r9 = t234;

    // 0x1418a2856: imul r9, rdi
    r9 = t235;

    // 0x1418a285a: xor r9, rsi
    r9 = t236;

    // 0x1418a2867: xor rcx, r9
    rcx = t237;

    // 0x1418a2871: or r10, r14
    r10 = t238;

    // 0x1418a2876: or r10, rcx
    r10 = t239;

    // 0x1418a2879: setne al
    rax = t240;

    // 0x1418a287c: and ebx, eax
    rbx = t241;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7862;

    // 0x1418a2889: imul r14, rbx
    r14 = t242;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v7007;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7465;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v8016;

    // 0x1418a28b9: mov r8, r10
    r8 = v8645;

    // 0x1418a28bc: xor r8, rsi
    r8 = t243;

    // 0x1418a28bf: imul r8, rsi
    r8 = t244;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8656;

    // 0x1418a28c6: shr rdx, 0x3c
    rdx = t245;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8656;

    // 0x1418a28d6: shr rdi, cl
    rdi = t246;

    // 0x1418a28d9: mov ecx, edx
    rcx = t247;

    // 0x1418a28db: shr rdi, cl
    rdi = t248;

    // 0x1418a28de: xor rdi, r8
    rdi = t249;

    // 0x1418a28e1: imul rdi, rsi
    rdi = t250;

    // 0x1418a28ef: mov r9, r10
    r9 = v8645;

    // 0x1418a28f2: xor r9, r8
    r9 = t251;

    // 0x1418a28f5: imul r9, r8
    r9 = t252;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8729;

    // 0x1418a28fc: shr rdx, 0x3c
    rdx = t253;

    // 0x1418a2900: mov rsi, r9
    rsi = v8729;

    // 0x1418a2905: shr rsi, cl
    rsi = t254;

    // 0x1418a2908: mov ecx, edx
    rcx = t255;

    // 0x1418a290a: shr rsi, cl
    rsi = t256;

    // 0x1418a290d: xor rsi, r9
    rsi = t257;

    // 0x1418a2910: imul rsi, r8
    rsi = t258;

    // 0x1418a2914: xor rdi, rsi
    rdi = t259;

    // 0x1418a2921: xor r9, rdi
    r9 = t260;

    // 0x1418a292e: mov r8, r10
    r8 = v8645;

    // 0x1418a2931: mov r11, r10
    r11 = v8645;

    // 0x1418a2934: xor r8, rdi
    r8 = t261;

    // 0x1418a2937: imul r8, rdi
    r8 = t262;

    // 0x1418a293b: mov rdx, r8
    rdx = v8803;

    // 0x1418a293e: shr rdx, 0x3c
    rdx = t263;

    // 0x1418a2942: mov r10, r8
    r10 = v8803;

    // 0x1418a2947: shr r10, cl
    r10 = t264;

    // 0x1418a294a: mov ecx, edx
    rcx = t265;

    // 0x1418a294c: shr r10, cl
    r10 = t266;

    // 0x1418a294f: xor r10, r8
    r10 = t267;

    // 0x1418a2952: imul r10, rdi
    r10 = t268;

    // 0x1418a2956: xor r10, rsi
    r10 = t269;

    // 0x1418a2963: xor rcx, r10
    rcx = t270;

    // 0x1418a297c: mov r13, r14
    r13 = v8605;

    // 0x1418a297f: sub rdi, r14
    rdi = t271;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8890;

    // 0x1418a2986: or rcx, r9
    rcx = t272;

    // 0x1418a2989: sete r8b
    r8 = t273;

    // 0x1418a2997: mov r10, r11
    r10 = v8794;

    // 0x1418a299a: mov r14, r11
    r14 = v8794;

    // 0x1418a299d: xor r10, r9
    r10 = t274;

    // 0x1418a29a0: imul r10, r9
    r10 = t275;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8924;

    // 0x1418a29a7: shr rdx, 0x3c
    rdx = t276;

    // 0x1418a29ab: mov r11, r10
    r11 = v8924;

    // 0x1418a29b0: shr r11, cl
    r11 = t277;

    // 0x1418a29b3: mov ecx, edx
    rcx = t278;

    // 0x1418a29b5: shr r11, cl
    r11 = t279;

    // 0x1418a29b8: xor r11, r10
    r11 = t280;

    // 0x1418a29bb: imul r11, r9
    r11 = t281;

    // 0x1418a29bf: and bl, r8b
    rbx = t282;

    // 0x1418a29c2: xor r11, rsi
    r11 = t283;

    // 0x1418a29d4: sete dl
    rdx = t284;

    // 0x1418a29d7: mov r10, rdx
    r10 = v9000;

    // 0x1418a29da: movzx ebx, bl
    rbx = t285;

    // 0x1418a29e7: mov r9, r14
    r9 = v8915;

    // 0x1418a29ea: xor r9, r8
    r9 = t286;

    // 0x1418a29ed: imul r9, r8
    r9 = t287;

    // 0x1418a29f1: mov rdx, r9
    rdx = v9019;

    // 0x1418a29f4: shr rdx, 0x3c
    rdx = t288;

    // 0x1418a29f8: mov r11, r9
    r11 = v9019;

    // 0x1418a29fd: shr r11, cl
    r11 = t289;

    // 0x1418a2a00: mov ecx, edx
    rcx = t290;

    // 0x1418a2a02: shr r11, cl
    r11 = t291;

    // 0x1418a2a05: and r10d, ebx
    r10 = t292;

    // 0x1418a2a0c: xor r11, r9
    r11 = t293;

    // 0x1418a2a0f: imul r11, r8
    r11 = t294;

    // 0x1418a2a13: xor r11, rsi
    r11 = t295;

    // 0x1418a2a1d: add rdi, r13
    rdi = t296;

    // 0x1418a2a20: mov rax, r11
    rax = v9083;

    // 0x1418a2a23: sub rax, rdi
    rax = t297;

    // 0x1418a2a30: add rcx, rax
    rcx = t298;

    // 0x1418a2a33: imul rcx, r10
    rcx = t299;

    // 0x1418a2a37: mov r10, rcx
    r10 = v9129;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7990;

    // 0x1418a2a48: mov r9, r14
    r9 = v9137;

    // 0x1418a2a4b: xor r9, r8
    r9 = t300;

    // 0x1418a2a4e: imul r9, r8
    r9 = t301;

    // 0x1418a2a52: mov rdx, r9
    rdx = v9148;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t302;

    // 0x1418a2a60: mov rsi, r9
    rsi = v9148;

    // 0x1418a2a65: shr rsi, cl
    rsi = t303;

    // 0x1418a2a68: mov ecx, edx
    rcx = t304;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t305;

    // 0x1418a2a6d: add r10, rdi
    r10 = t306;

    // 0x1418a2a70: mov r11, r10
    r11 = v9199;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v9137;

    // 0x1418a2a80: xor rbx, r10
    rbx = t307;

    // 0x1418a2a83: imul rbx, r10
    rbx = t308;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v9220;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t309;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v9220;

    // 0x1418a2a93: shr rdi, cl
    rdi = t310;

    // 0x1418a2a96: mov ecx, edx
    rcx = t311;

    // 0x1418a2a98: shr rdi, cl
    rdi = t312;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t313;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t314;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t315;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t316;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t317;

    // 0x1418a2ab6: mov r9, r14
    r9 = v9137;

    // 0x1418a2ab9: xor r9, r8
    r9 = t318;

    // 0x1418a2abc: imul r9, r8
    r9 = t319;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9294;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t320;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9294;

    // 0x1418a2acc: shr r10, cl
    r10 = t321;

    // 0x1418a2acf: mov ecx, edx
    rcx = t322;

    // 0x1418a2ad1: shr r10, cl
    r10 = t323;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t324;

    // 0x1418a2ae1: xor r10, r9
    r10 = t325;

    // 0x1418a2ae4: imul r10, r8
    r10 = t326;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t327;

    // 0x1418a2af5: xor rdx, r10
    rdx = t328;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9357;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8618;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t329;

    // 0x1418a2b19: sub rsi, r11
    rsi = t330;

    // 0x1418a2b1c: mov r15, r11
    r15 = v9207;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9394;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9417;

    // 0x1418a2b31: or r8, rcx
    r8 = t331;

    // 0x1418a2b3b: sete bl
    rbx = t332;

    // 0x1418a2b48: mov r8, r14
    r8 = v9137;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t333;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t334;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9465;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t335;

    // 0x1418a2b59: mov r9, r8
    r9 = v9465;

    // 0x1418a2b5e: shr r9, cl
    r9 = t336;

    // 0x1418a2b61: mov ecx, edx
    rcx = t337;

    // 0x1418a2b63: shr r9, cl
    r9 = t338;

    // 0x1418a2b66: xor r9, r8
    r9 = t339;

    // 0x1418a2b69: imul r9, rsi
    r9 = t340;

    // 0x1418a2b6d: and bl, r10b
    rbx = t341;

    // 0x1418a2b70: xor r9, rdi
    r9 = t342;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t343;

    // 0x1418a2b89: sete cl
    rcx = t344;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9551;

    // 0x1418a2b99: mov r8, r14
    r8 = v9137;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t345;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t346;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9566;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t347;

    // 0x1418a2baa: mov r11, r8
    r11 = v9566;

    // 0x1418a2baf: shr r11, cl
    r11 = t348;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t349;

    // 0x1418a2bb4: shr r11, cl
    r11 = t350;

    // 0x1418a2bb7: movzx eax, bl
    rax = t351;

    // 0x1418a2bba: and r9d, eax
    r9 = t352;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9605;

    // 0x1418a2bc4: xor r11, r8
    r11 = t353;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t354;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t355;

    // 0x1418a2bd5: mov rax, r11
    rax = v9636;

    // 0x1418a2bd8: sub rax, r15
    rax = t356;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9402;

    // 0x1418a2be2: sub rax, r13
    rax = t357;

    // 0x1418a2bef: add r13, rax
    r13 = t358;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8292;

    // 0x1418a2bff: mov r8, r12
    r8 = v8292;

    // 0x1418a2c02: xor r8, rdi
    r8 = t359;

    // 0x1418a2c05: imul r8, rdi
    r8 = t360;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9708;

    // 0x1418a2c0c: shr rdx, 0x3c
    rdx = t361;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v7007;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9708;

    // 0x1418a2c20: shr rsi, cl
    rsi = t362;

    // 0x1418a2c23: mov ecx, edx
    rcx = t363;

    // 0x1418a2c25: shr rsi, cl
    rsi = t364;

    // 0x1418a2c28: xor rsi, r8
    rsi = t365;

    // 0x1418a2c2b: imul rsi, rdi
    rsi = t366;

    // 0x1418a2c39: mov r8, r12
    r8 = v8292;

    // 0x1418a2c3c: xor r8, rdi
    r8 = t367;

    // 0x1418a2c3f: imul r8, rdi
    r8 = t368;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9783;

    // 0x1418a2c46: shr rdx, 0x3c
    rdx = t369;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9783;

    // 0x1418a2c4f: shr r9, cl
    r9 = t370;

    // 0x1418a2c52: mov ecx, edx
    rcx = t371;

    // 0x1418a2c54: shr r9, cl
    r9 = t372;

    // 0x1418a2c57: xor r9, r8
    r9 = t373;

    // 0x1418a2c5a: imul r9, rdi
    r9 = t374;

    // 0x1418a2c5e: xor rsi, r9
    rsi = t375;

    // 0x1418a2c6b: xor r8, rsi
    r8 = t376;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8292;

    // 0x1418a2c7b: xor rdi, rsi
    rdi = t377;

    // 0x1418a2c7e: imul rdi, rsi
    rdi = t378;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9855;

    // 0x1418a2c85: shr rdx, 0x3c
    rdx = t379;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9855;

    // 0x1418a2c8e: shr rbx, cl
    rbx = t380;

    // 0x1418a2c91: mov ecx, edx
    rcx = t381;

    // 0x1418a2c93: shr rbx, cl
    rbx = t382;

    // 0x1418a2c96: xor rbx, rdi
    rbx = t383;

    // 0x1418a2c99: imul rbx, rsi
    rbx = t384;

    // 0x1418a2c9d: xor rbx, r9
    rbx = t385;

    // 0x1418a2caa: xor rcx, rbx
    rcx = t386;

    // 0x1418a2cad: imul r13, r10
    r13 = t387;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t388;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t389;

    // 0x1418a2cb8: and dl, r15b
    rdx = t390;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9417;

    // 0x1418a2cbf: add rsi, r13
    rsi = t391;

    // 0x1418a2cc2: add rsi, r14
    rsi = t392;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t393;

    // 0x1418a2cdd: or rcx, r8
    rcx = t394;

    // 0x1418a2ce0: sete bl
    rbx = t395;

    // 0x1418a2cf4: xor r12, r8
    r12 = t396;

    // 0x1418a2cf7: imul r12, r8
    r12 = t397;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v10006;

    // 0x1418a2cfe: shr rdx, 0x3c
    rdx = t398;

    // 0x1418a2d02: mov r15, r12
    r15 = v10006;

    // 0x1418a2d07: shr r15, cl
    r15 = t399;

    // 0x1418a2d0a: mov ecx, edx
    rcx = t400;

    // 0x1418a2d0c: shr r15, cl
    r15 = t401;

    // 0x1418a2d0f: xor r15, r12
    r15 = t402;

    // 0x1418a2d12: imul r15, r8
    r15 = t403;

    // 0x1418a2d16: and bl, r10b
    rbx = t404;

    // 0x1418a2d19: xor r15, r9
    r15 = t405;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7367;

    // 0x1418a2d41: sete r14b
    r14 = t406;

    // 0x1418a2d4f: xor r11, r10
    r11 = t407;

    // 0x1418a2d52: imul r11, r10
    r11 = t408;

    // 0x1418a2d56: mov r8, r11
    r8 = v10099;

    // 0x1418a2d59: shr r8, 0x3c
    r8 = t409;

    // 0x1418a2d5d: mov r12, r11
    r12 = v10099;

    // 0x1418a2d62: shr r12, cl
    r12 = t410;

    // 0x1418a2d65: mov ecx, r8d
    rcx = t411;

    // 0x1418a2d68: shr r12, cl
    r12 = t412;

    // 0x1418a2d71: xor r12, r11
    r12 = t413;

    // 0x1418a2d74: imul r12, r10
    r12 = t414;

    // 0x1418a2d78: xor r12, r9
    r12 = t415;

    // 0x1418a2d7b: mov rax, r12
    rax = v10153;

    // 0x1418a2d7e: sub rax, qword ptr [rbp - 0x80]
    rax = t416;

    // 0x1418a2d82: sub rax, qword ptr [rbp - 0x28]
    rax = t417;

    // 0x1418a2d86: sub rax, r13
    rax = t418;

    // 0x1418a2d89: sub rax, rdi
    rax = v10178;

    // 0x1418a2d96: add rcx, rax
    rcx = t419;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t420;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v10204;

    // 0x1418a2daa: add rax, rsi
    rax = t421;

    // 0x1418a2db1: add rax, rcx
    rax = v10222;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v7007;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v10086;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7977;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10290;

    // 0x1418a2de2: mov bl, byte ptr [rbp - 1]
    rbx = t422;

    // 0x1418a2de5: or bl, dil
    rbx = t422;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9960;

    // 0x1418a2df1: mov r10d, ebx
    r10 = t423;

    // 0x1418a2e00: or r9, r14
    r9 = v10135;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9605;

    // 0x1418a2e07: imul rax, r9
    rax = t424;

    // 0x1418a2e0b: add rax, rsi
    rax = v10359;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7990;

    // 0x1418a2e16: sub rax, rdx
    rax = t425;

    // 0x1418a2e23: add rsi, rax
    rsi = t426;

    // 0x1418a2e33: imul rsi, r9
    rsi = t427;

    // 0x1418a2e37: add r13, rsi
    r13 = t428;

    // 0x1418a2e3a: or r14, r8
    r14 = v10311;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9533;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t429;

    // 0x1418a2e4b: setne bl
    rbx = t430;

    // 0x1418a2e4e: or bl, dil
    rbx = t430;

    // 0x1418a2e51: and bl, r10b
    rbx = t431;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t432;

    // 0x1418a2e58: or r8, r14
    r8 = v10458;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t433;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t434;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t435;

    // 0x1418a2e78: mov rsi, r15
    rsi = v10086;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10530;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v8003;

    // 0x1418a2ea4: sub rax, r15
    rax = v10544;

    // 0x1418a2ea7: imul rax, r9
    rax = t436;

    // 0x1418a2eab: add rax, r15
    rax = v10554;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8292;

    // 0x1418a2ec3: imul r14, r11
    r14 = t437;

    // 0x1418a2ed1: imul r11, rsi
    r11 = t438;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v8016;

    // 0x1418a2ed9: add r15, r14
    r15 = t439;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8543;

    // 0x1418a2ee5: or rax, qword ptr [rbp - 0xb0]
    rax = t440;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7436;

    // 0x1418a2f01: sete bl
    rbx = t441;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8465;

    // 0x1418a2f0b: and eax, ebx
    rax = t442;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8100;

    // 0x1418a2f14: or rcx, qword ptr [rbp - 0xe0]
    rcx = t443;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = t444;

    // 0x1418a2f22: or rcx, rax
    rcx = t445;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8873;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = t446;

    // 0x1418a2f31: or rcx, rax
    rcx = t447;

    // 0x1418a2f34: mov rax, r15
    rax = v10593;

    // 0x1418a2f37: imul rcx, r15
    rcx = t448;

    // 0x1418a2f3b: sub r14, rcx
    r14 = t449;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8275;

    // 0x1418a2f45: add rbx, r14
    rbx = v10691;

    // 0x1418a2f48: imul rbx, qword ptr [rbp - 0x38]
    rbx = v10701;

    // 0x1418a2f4d: sub rax, rcx
    rax = t450;

    // 0x1418a2f50: sub rax, rbx
    rax = t451;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9605;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10729;

    // 0x1418a2f5b: imul rax, r10
    rax = t452;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8042;

    // 0x1418a2f66: imul rsi, r10
    rsi = t453;

    // 0x1418a2f6a: add rsi, r14
    rsi = t454;

    // 0x1418a2f6d: add rcx, r11
    rcx = t455;

    // 0x1418a2f70: sub rsi, rbx
    rsi = t456;

    // 0x1418a2f73: add rcx, rbx
    rcx = t457;

    // 0x1418a2f76: sub rsi, rax
    rsi = t458;

    // 0x1418a2f79: add rcx, rax
    rcx = t459;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10788;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t460;

    // 0x1418a2f96: imul rsi, r8
    rsi = t461;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t462;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v8029;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10826;

    // 0x1418a2fab: imul rax, r9
    rax = t463;

    // 0x1418a2faf: add rax, rdi
    rax = v10836;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t464;

    // 0x1418a2fba: and r8d, ebx
    r8 = t465;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t466;

    // 0x1418a2fc1: and edi, ebx
    rdi = t467;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10742;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10742;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t468;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t469;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t470;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t471;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7552;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7578;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7700;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t472;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t473;

    // 0x1418a2ffa: or rdi, r9
    rdi = t474;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t475;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v6713;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v10234;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10363;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10558;

    // 0x1418a3042: adc r15w, 0
    r15 = t476;

    // 0x1418a3051: and rsi, rdi
    rsi = t477;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t478;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t479;

    // 0x1418a305c: or rsi, rcx
    rsi = t480;

    // 0x1418a3069: mov rdx, rcx
    rdx = v11096;

    // 0x1418a306c: sub rdx, rsi
    rdx = t481;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8585;

    // 0x1418a3076: imul rdx, r10
    rdx = t482;

    // 0x1418a307a: add rdx, rsi
    rdx = t483;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7964;

    // 0x1418a3081: mov rsi, r8
    rsi = v11122;

    // 0x1418a3084: sub rsi, rdx
    rsi = t484;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t485;

    // 0x1418a3098: sub rdi, rdx
    rdi = t486;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10660;

    // 0x1418a309f: imul rdi, r9
    rdi = t487;

    // 0x1418a30a3: add rdx, rdi
    rdx = t488;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t489;

    // 0x1418a30b3: add rdi, rsi
    rdi = t490;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9605;

    // 0x1418a30ba: imul rdi, rax
    rdi = t491;

    // 0x1418a30be: add rdi, rdx
    rdi = t492;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t493;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v10135;

    // 0x1418a30cc: add rcx, rdi
    rcx = v11190;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7323;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t494;

    // 0x1418a30e1: mov rdi, r8
    rdi = v11122;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v11237;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t495;

    // 0x1418a30f4: imul rsi, r10
    rsi = t496;

    // 0x1418a30f8: add rsi, rcx
    rsi = t497;

    // 0x1418a3105: sub rcx, rsi
    rcx = t498;

    // 0x1418a3108: imul rcx, r9
    rcx = t499;

    // 0x1418a310c: add rcx, rsi
    rcx = t500;

    // 0x1418a310f: sub rdx, rcx
    rdx = t501;

    // 0x1418a311c: add rsi, rcx
    rsi = t502;

    // 0x1418a3123: add rsi, rdx
    rsi = v11293;

    // 0x1418a3137: add rcx, rdi
    rcx = t503;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7842;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t504;

    // 0x1418a3145: sub r12, rsi
    r12 = t505;

    // 0x1418a3152: sub rsi, rdx
    rsi = t506;

    // 0x1418a3155: imul rsi, r9
    rsi = t507;

    // 0x1418a3159: sub r12, rsi
    r12 = t508;

    // 0x1418a3166: add rdi, r12
    rdi = t509;

    // 0x1418a3169: add rsi, rdx
    rsi = t510;

    // 0x1418a3176: add rdx, rsi
    rdx = t511;

    // 0x1418a317d: add rdx, rdi
    rdx = v11388;

    // 0x1418a3191: add rdx, qword ptr [rbp - 0xc8]
    rdx = t512;

    // 0x1418a3198: imul rdx, qword ptr [rbp - 0x40]
    rdx = t513;

    // 0x1418a319d: add rcx, rdx
    rcx = t514;

    // 0x1418a31b1: imul rcx, r10
    rcx = t515;

    // 0x1418a31bf: add rdx, rcx
    rdx = t516;

    // 0x1418a31c2: imul rdx, r9
    rdx = t517;

    // 0x1418a31c6: sub rcx, rdx
    rcx = t518;

    // 0x1418a31d3: add rsi, rcx
    rsi = t519;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11482;

    // 0x1418a31db: sub rcx, rsi
    rcx = t520;

    // 0x1418a31e8: add rdi, rcx
    rdi = t521;

    // 0x1418a31eb: imul rdi, rax
    rdi = t522;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t523;

    // 0x1418a31fc: add r8, rcx
    r8 = t524;

    // 0x1418a320e: imul r10, r9
    r10 = t525;

    // 0x1418a3212: sub rcx, r8
    rcx = v11516;

    // 0x1418a3215: add rcx, r9
    rcx = t526;

    // 0x1418a321c: add r10, rbx
    r10 = t527;

    // 0x1418a321f: add r10, rdx
    r10 = t528;

    // 0x1418a3222: add r10, rsi
    r10 = t529;

    // 0x1418a3225: add r10, rdi
    r10 = t530;

    // 0x1418a3228: add r10, r8
    r10 = v11588;

    // 0x1418a322b: add r10, rcx
    r10 = v11596;

    // 0x1418a3238: add rcx, r10
    rcx = t531;

    // 0x1418a323b: add rcx, r14
    rcx = t532;

    // 0x1418a323e: mov r12, r11
    r12 = v10965;

    // 0x1418a3248: pop rbp
    rbp = v6965;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11630;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10980;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10416;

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
    r9 = v11015;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10800;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10818;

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
    rdx = v10840;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11664;

    // 0x14014ff7b: mov rax, rcx
    rax = v11658;

    // 0x14014ff88: mov r10, rsi
    r10 = v11792;

    // 0x14014ff8b: imul r10, r8
    r10 = t533;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11800;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t534;

    // 0x14014ff96: mov rcx, r10
    rcx = v11800;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t535;

    // 0x14014ff9d: shr rbx, cl
    rbx = t536;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11714;

    // 0x14014ffa3: xor rbx, r10
    rbx = t537;

    // 0x14014ffa6: imul rbx, r8
    rbx = t538;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t539;

    // 0x14014ffad: shl rax, 0x30
    rax = t540;

    // 0x14014ffb1: or rax, r9
    rax = t541;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t542;

    // 0x14014ffc9: neg rcx
    rcx = t543;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t544;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t545;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t546;

    // 0x14014fff8: imul rdx, rbx
    rdx = t547;

    // 0x140150003: sub r9, rdx
    r9 = t548;

    // 0x140150006: mov rdx, rax
    rdx = v11856;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11919;

    // 0x140097d94: mov rax, rcx
    rax = v11896;

    // 0x140097da1: mov r10, rcx
    r10 = v11896;

    // 0x140097da4: imul r10, rdx
    r10 = t549;

    // 0x140097da8: mov rsi, r10
    rsi = v11977;

    // 0x140097dab: shr rsi, 0x20
    rsi = t550;

    // 0x140097daf: mov rcx, r10
    rcx = v11977;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t551;

    // 0x140097db6: shr rsi, cl
    rsi = t552;

    // 0x140097db9: xor rsi, r10
    rsi = t553;

    // 0x140097dbc: imul rsi, rdx
    rsi = t554;

    // 0x140097dc0: xor rsi, rax
    rsi = t555;

    // 0x140097dcd: imul rax, rsi
    rax = t556;

    // 0x140097ddb: xor rcx, rax
    rcx = t557;

    // 0x140097de8: imul rax, rsi
    rax = t558;

    // 0x140097df6: xor r11, rax
    r11 = t559;

    // 0x140097e03: imul rax, rsi
    rax = t560;

    // 0x140097e11: xor rsi, rax
    rsi = t561;

    // 0x140097e14: mov r10, rcx
    r10 = v12032;

    // 0x140097e1c: mov rax, r10
    rax = v12069;

    // 0x140097e1f: mul r9
    rax = t562;
    rdx = t563;

    // 0x140097e22: div r8
    rax = t564;
    rdx = t565;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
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
    *(uint8_t*)0x7fff001fee77 = t573;
    *(uint8_t*)0x7fff001fee76 = t574;
    *(uint8_t*)0x7fff001fee75 = t575;
    *(uint8_t*)0x7fff001fee74 = t576;
    *(uint8_t*)0x7fff001fee73 = t577;
    *(uint8_t*)0x7fff001fee72 = t578;
    *(uint8_t*)0x7fff001fee71 = t579;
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
    *(uint8_t*)0x7fff001fee97 = t580;
    *(uint8_t*)0x7fff001fee96 = t581;
    *(uint8_t*)0x7fff001fee95 = t582;
    *(uint8_t*)0x7fff001fee94 = t583;
    *(uint8_t*)0x7fff001fee93 = t584;
    *(uint8_t*)0x7fff001fee92 = t585;
    *(uint8_t*)0x7fff001fee91 = t586;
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
    *(uint8_t*)0x7fff001feecf = t587;
    *(uint8_t*)0x7fff001feece = t588;
    *(uint8_t*)0x7fff001feecd = t589;
    *(uint8_t*)0x7fff001feecc = t590;
    *(uint8_t*)0x7fff001feecb = t591;
    *(uint8_t*)0x7fff001feeca = t592;
    *(uint8_t*)0x7fff001feec9 = t593;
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
    *(uint8_t*)0x7fff001fee27 = t594;
    *(uint8_t*)0x7fff001fee26 = t595;
    *(uint8_t*)0x7fff001fee25 = t596;
    *(uint8_t*)0x7fff001fee24 = t597;
    *(uint8_t*)0x7fff001fee23 = t598;
    *(uint8_t*)0x7fff001fee22 = t599;
    *(uint8_t*)0x7fff001fee21 = t600;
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
    *(uint8_t*)0x7fff001fef2f = t601;
    *(uint8_t*)0x7fff001fef2e = t602;
    *(uint8_t*)0x7fff001fef2d = t603;
    *(uint8_t*)0x7fff001fef2c = t604;
    *(uint8_t*)0x7fff001fef2b = t605;
    *(uint8_t*)0x7fff001fef2a = t606;
    *(uint8_t*)0x7fff001fef29 = t607;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t608;
    *(uint8_t*)0x7fff001fef3e = t609;
    *(uint8_t*)0x7fff001fef3d = t610;
    *(uint8_t*)0x7fff001fef3c = t611;
    *(uint8_t*)0x7fff001fef3b = t612;
    *(uint8_t*)0x7fff001fef3a = t613;
    *(uint8_t*)0x7fff001fef39 = t614;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t615;
    *(uint8_t*)0x7fff001fef46 = t616;
    *(uint8_t*)0x7fff001fef45 = t617;
    *(uint8_t*)0x7fff001fef44 = t618;
    *(uint8_t*)0x7fff001fef43 = t619;
    *(uint8_t*)0x7fff001fef42 = t620;
    *(uint8_t*)0x7fff001fef41 = t621;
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
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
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
    *(uint8_t*)0x7fff001fef97 = t629;
    *(uint8_t*)0x7fff001fef96 = t630;
    *(uint8_t*)0x7fff001fef95 = t631;
    *(uint8_t*)0x7fff001fef94 = t632;
    *(uint8_t*)0x7fff001fef93 = t633;
    *(uint8_t*)0x7fff001fef92 = t634;
    *(uint8_t*)0x7fff001fef91 = t635;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t636;
    *(uint8_t*)0x7fff001fef9e = t637;
    *(uint8_t*)0x7fff001fef9d = t638;
    *(uint8_t*)0x7fff001fef9c = t639;
    *(uint8_t*)0x7fff001fef9b = t640;
    *(uint8_t*)0x7fff001fef9a = t641;
    *(uint8_t*)0x7fff001fef99 = t642;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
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

    // 0x14049864c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f8ba29: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f8ba37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140f8ba49: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140f8ba5b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140f8ba70: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1420f10e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t622;
    *(uint8_t*)0x7fff001fee36 = t623;
    *(uint8_t*)0x7fff001fee35 = t624;
    *(uint8_t*)0x7fff001fee34 = t625;
    *(uint8_t*)0x7fff001fee33 = t626;
    *(uint8_t*)0x7fff001fee32 = t627;
    *(uint8_t*)0x7fff001fee31 = t628;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420f1137: mov qword ptr [rsp + 0x18], r9
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x1420f1175: mov qword ptr [rsp + 0xc0], r9
    *(uint8_t*)0x7fff001fee2d = 0x56;
    *(uint8_t*)0x7fff001fee2c = 0x42;
    *(uint8_t*)0x7fff001fee2b = 0xd7;
    *(uint8_t*)0x7fff001fee2a = 0xe7;
    *(uint8_t*)0x7fff001fee29 = 0x1b;
    *(uint64_t*)0x7fff001fee28 = v2979;

    // 0x1420f11cc: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed70 = v3071;

    // 0x1420f1215: mov qword ptr [rsp + 0xa8], rdx
    *(uint64_t*)0x7fff001fee10 = v3169;

    // 0x1420f1264: mov qword ptr [rsp + 0xa0], rcx
    *(uint64_t*)0x7fff001fee08 = v3262;

    // 0x1420f1279: mov qword ptr [rsp + 0x68], rcx
    *(uint64_t*)0x7fff001fedd0 = v3284;

    // 0x1420f1344: mov qword ptr [rsp + 0x90], r14
    *(uint64_t*)0x7fff001fedf8 = v3363;

    // 0x1420f137e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb495dddc219662a8;

    // 0x1420f138e: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fedc8 = v3610;

    // 0x1420f13c5: mov qword ptr [rsp + 0xb8], r11
    *(uint64_t*)0x7fff001fee20 = v3685;

    // 0x1420f13f0: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x22240bdcfd6d9c3b;

    // 0x1420f13f6: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fed98 = v3744;

    // 0x1420f1407: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x22240bdcfd6d9c3c;

    // 0x1420f1440: mov ecx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1420f146b: mov ecx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1420f14a1: mov ecx, edx
    *(bytes<0>*)<sym> = t652;

    // 0x1420f14ce: mov qword ptr [rsp + 0x58], rsi
    *(uint64_t*)0x7fff001fedc0 = v4005;

    // 0x1420f150e: mov ecx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x1420f152a: cmp r14, rcx
    *(bytes<0>*)<sym> = t654;

    // 0x1420f1535: movzx ecx, bl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1420f1538: and edx, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x1420f153d: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fedbf = t658;
    *(uint8_t*)0x7fff001fedbe = t659;
    *(uint8_t*)0x7fff001fedbd = t660;
    *(uint8_t*)0x7fff001fedbc = t661;
    *(uint8_t*)0x7fff001fedbb = t662;
    *(uint8_t*)0x7fff001fedba = t663;
    *(uint8_t*)0x7fff001fedb9 = t664;
    *(uint64_t*)0x7fff001fedb8 = v4135;

    // 0x1420f1562: mov ecx, edx
    *(bytes<0>*)<sym> = t665;

    // 0x1420f1571: mov qword ptr [rsp + 0x98], r9
    *(uint8_t*)0x7fff001fee07 = t666;
    *(uint8_t*)0x7fff001fee06 = t667;
    *(uint8_t*)0x7fff001fee05 = t668;
    *(uint8_t*)0x7fff001fee04 = t669;
    *(uint8_t*)0x7fff001fee03 = t670;
    *(uint8_t*)0x7fff001fee02 = t671;
    *(uint8_t*)0x7fff001fee01 = t672;
    *(uint64_t*)0x7fff001fee00 = v4209;

    // 0x1420f1599: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feddf = t673;
    *(uint8_t*)0x7fff001fedde = t674;
    *(uint8_t*)0x7fff001feddd = t675;
    *(uint8_t*)0x7fff001feddc = t676;
    *(uint8_t*)0x7fff001feddb = t677;
    *(uint8_t*)0x7fff001fedda = t678;
    *(uint8_t*)0x7fff001fedd9 = t679;
    *(uint64_t*)0x7fff001fedd8 = v4257;

    // 0x1420f15aa: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xef7d962308f32ed9;

    // 0x1420f15b0: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001fede8 = v4291;

    // 0x1420f15c5: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xef7d962308f32eda;

    // 0x1420f15d8: mov qword ptr [rsp + 0x48], rcx
    *(uint64_t*)0x7fff001fedb0 = v4325;

    // 0x1420f15e0: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee18 = v4338;

    // 0x1420f160d: mov qword ptr [rsp + 0x40], rbp
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x1420f1627: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fed8f = t680;
    *(uint8_t*)0x7fff001fed8e = t681;
    *(uint8_t*)0x7fff001fed8d = t682;
    *(uint8_t*)0x7fff001fed8c = t683;
    *(uint8_t*)0x7fff001fed8b = t684;
    *(uint8_t*)0x7fff001fed8a = t685;
    *(uint8_t*)0x7fff001fed89 = t686;
    *(uint64_t*)0x7fff001fed88 = v4432;

    // 0x1420f162c: mov qword ptr [rsp], r13
    *(uint64_t*)0x7fff001fed68 = v4033;

    // 0x1420f16cf: mov qword ptr [rsp + 0x10], rsi
    *(uint64_t*)0x7fff001fed78 = v4636;

    // 0x1420f1721: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4462637784270773;

    // 0x1420f1735: mov qword ptr [rsp + 0x28], r8
    *(uint64_t*)0x7fff001fed90 = v4749;

    // 0x1420f176c: mov qword ptr [rsp + 0x88], rdi
    *(uint64_t*)0x7fff001fedf0 = v4822;

    // 0x1420f188d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1bd37e59aea7b402;

    // 0x1420f18d0: mov qword ptr [rsp + 0x78], r10
    *(uint64_t*)0x7fff001fede0 = v5243;

    // 0x1420f18fd: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001fed68 = v5315;

    // 0x1420f1926: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fed8f = t687;
    *(uint8_t*)0x7fff001fed8e = t688;
    *(uint8_t*)0x7fff001fed8d = t689;
    *(uint8_t*)0x7fff001fed8c = t690;
    *(uint8_t*)0x7fff001fed8b = t691;
    *(uint8_t*)0x7fff001fed8a = t692;
    *(uint8_t*)0x7fff001fed89 = t693;
    *(uint64_t*)0x7fff001fed88 = v5376;

    // 0x1420f1959: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001feda0 = v5370;

    // 0x1420f198b: mov qword ptr [rsp + 0x30], rdi
    *(uint8_t*)0x7fff001fed9f = t694;
    *(uint8_t*)0x7fff001fed9e = t695;
    *(uint8_t*)0x7fff001fed9d = t696;
    *(uint8_t*)0x7fff001fed9c = t697;
    *(uint8_t*)0x7fff001fed9b = t662;
    *(uint8_t*)0x7fff001fed9a = t663;
    *(uint8_t*)0x7fff001fed99 = t664;
    *(uint64_t*)0x7fff001fed98 = v5506;

    // 0x1420f19fe: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed70 = v5590;

    // 0x1420f1a03: mov qword ptr [rdx], r9
    *(uint8_t*)0x7fff001fee47 = t687;
    *(uint8_t*)0x7fff001fee46 = t688;
    *(uint8_t*)0x7fff001fee45 = t689;
    *(uint8_t*)0x7fff001fee44 = t690;
    *(uint8_t*)0x7fff001fee43 = t691;
    *(uint8_t*)0x7fff001fee42 = t692;
    *(uint8_t*)0x7fff001fee41 = t693;
    *(uint64_t*)0x7fff001fee40 = v5376;

    // 0x1420f1a06: mov qword ptr [rdx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v5464;

    // 0x1420f1a0a: mov qword ptr [rdx + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t705;
    *(uint8_t*)0x7fff001feeee = t706;
    *(uint8_t*)0x7fff001feeed = t707;
    *(uint8_t*)0x7fff001feeec = t708;
    *(uint8_t*)0x7fff001feeeb = t709;
    *(uint8_t*)0x7fff001feeea = t710;
    *(uint8_t*)0x7fff001feee9 = t711;
    *(uint64_t*)0x7fff001feee8 = v5542;

    // 0x1420f1a75: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t712;
    *(uint8_t*)0x7fff001fef36 = t713;
    *(uint8_t*)0x7fff001fef35 = t714;
    *(uint8_t*)0x7fff001fef34 = t715;
    *(uint8_t*)0x7fff001fef33 = t716;
    *(uint8_t*)0x7fff001fef32 = t717;
    *(uint8_t*)0x7fff001fef31 = t718;
    *(uint64_t*)0x7fff001fef30 = v5762;

    // 0x1420f1aa1: mov qword ptr [r9 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t719;
    *(uint8_t*)0x7fff001fef66 = t720;
    *(uint8_t*)0x7fff001fef65 = t721;
    *(uint8_t*)0x7fff001fef64 = t722;
    *(uint8_t*)0x7fff001fef63 = t723;
    *(uint8_t*)0x7fff001fef62 = t724;
    *(uint8_t*)0x7fff001fef61 = t725;
    *(uint64_t*)0x7fff001fef60 = v5797;

    // 0x1420f1ac6: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x10;

    // 0x1420f1b7f: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t726;
    *(uint8_t*)0x7fff001fefde = t727;
    *(uint8_t*)0x7fff001fefdd = t728;
    *(uint8_t*)0x7fff001fefdc = t729;
    *(uint8_t*)0x7fff001fefdb = t730;
    *(uint8_t*)0x7fff001fefda = t731;
    *(uint8_t*)0x7fff001fefd9 = t732;
    *(uint64_t*)0x7fff001fefd8 = v6074;

    // 0x1420f1c76: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t733;
    *(uint8_t*)0x7fff001fefe6 = t734;
    *(uint8_t*)0x7fff001fefe5 = t735;
    *(uint8_t*)0x7fff001fefe4 = t736;
    *(uint8_t*)0x7fff001fefe3 = t737;
    *(uint8_t*)0x7fff001fefe2 = t738;
    *(uint8_t*)0x7fff001fefe1 = t739;
    *(uint64_t*)0x7fff001fefe0 = v6376;

    // 0x1420f1d97: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t740;
    *(uint8_t*)0x7fff001fefee = t741;
    *(uint8_t*)0x7fff001fefed = t742;
    *(uint8_t*)0x7fff001fefec = t743;
    *(uint8_t*)0x7fff001fefeb = t744;
    *(uint8_t*)0x7fff001fefea = t745;
    *(uint8_t*)0x7fff001fefe9 = t746;
    *(uint64_t*)0x7fff001fefe8 = v6705;

    // 0x1420f1dc2: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v6750;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t747;
    *(uint8_t*)0x7fff001fee36 = t748;
    *(uint8_t*)0x7fff001fee35 = t749;
    *(uint8_t*)0x7fff001fee34 = t750;
    *(uint8_t*)0x7fff001fee33 = t751;
    *(uint8_t*)0x7fff001fee32 = t752;
    *(uint8_t*)0x7fff001fee31 = t753;
    *(uint64_t*)0x7fff001fee30 = v6965;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t754;
    *(uint8_t*)0x7fff001fece6 = t755;
    *(uint8_t*)0x7fff001fece5 = t756;
    *(uint8_t*)0x7fff001fece4 = t757;
    *(uint8_t*)0x7fff001fece3 = t758;
    *(uint8_t*)0x7fff001fece2 = t759;
    *(uint8_t*)0x7fff001fece1 = t760;
    *(uint64_t*)0x7fff001fece0 = v6994;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t761;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t762;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t763;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7139;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t764;
    *(uint8_t*)0x7fff001fecee = t765;
    *(uint8_t*)0x7fff001feced = t766;
    *(uint8_t*)0x7fff001fecec = t767;
    *(uint8_t*)0x7fff001feceb = t768;
    *(uint8_t*)0x7fff001fecea = t769;
    *(uint8_t*)0x7fff001fece9 = t770;
    *(uint64_t*)0x7fff001fece8 = v7173;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t771;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t772;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7253;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t773;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t774;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7367;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7323;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7436;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7465;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t775;
    *(uint8_t*)0x7fff001fed2e = t776;
    *(uint8_t*)0x7fff001fed2d = t777;
    *(uint8_t*)0x7fff001fed2c = t778;
    *(uint8_t*)0x7fff001fed2b = t779;
    *(uint8_t*)0x7fff001fed2a = t780;
    *(uint8_t*)0x7fff001fed29 = t781;
    *(uint64_t*)0x7fff001fed28 = v7480;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t782;
    *(uint8_t*)0x7fff001fed26 = t783;
    *(uint8_t*)0x7fff001fed25 = t784;
    *(uint8_t*)0x7fff001fed24 = t785;
    *(uint8_t*)0x7fff001fed23 = t786;
    *(uint8_t*)0x7fff001fed22 = t787;
    *(uint8_t*)0x7fff001fed21 = t788;
    *(uint64_t*)0x7fff001fed20 = v7495;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t789;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t790;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t791;
    *(uint8_t*)0x7fff001fed06 = t792;
    *(uint8_t*)0x7fff001fed05 = t793;
    *(uint8_t*)0x7fff001fed04 = t794;
    *(uint8_t*)0x7fff001fed03 = t795;
    *(uint8_t*)0x7fff001fed02 = t796;
    *(uint8_t*)0x7fff001fed01 = t797;
    *(uint64_t*)0x7fff001fed00 = v7552;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7578;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7007;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6713;

    // 0x1418a25ad: mov ecx, edx
    *(bytes<0>*)<sym> = t798;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7700;

    // 0x1418a25df: mov ecx, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x1418a2616: mov ecx, edx
    *(bytes<0>*)<sym> = t800;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t801;
    *(uint8_t*)0x7fff001fecfe = t802;
    *(uint8_t*)0x7fff001fecfd = t803;
    *(uint8_t*)0x7fff001fecfc = t804;
    *(uint8_t*)0x7fff001fecfb = t805;
    *(uint8_t*)0x7fff001fecfa = t806;
    *(uint8_t*)0x7fff001fecf9 = t807;
    *(uint64_t*)0x7fff001fecf8 = v7842;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t808;
    *(uint8_t*)0x7fff001fedfe = t809;
    *(uint8_t*)0x7fff001fedfd = t810;
    *(uint8_t*)0x7fff001fedfc = t811;
    *(uint8_t*)0x7fff001fedfb = t812;
    *(uint8_t*)0x7fff001fedfa = t813;
    *(uint8_t*)0x7fff001fedf9 = t814;
    *(uint64_t*)0x7fff001fedf8 = v7862;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7904;

    // 0x1418a267c: mov ecx, r8d
    *(bytes<0>*)<sym> = t815;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t816;
    *(uint8_t*)0x7fff001fedbe = t817;
    *(uint8_t*)0x7fff001fedbd = t818;
    *(uint8_t*)0x7fff001fedbc = t819;
    *(uint8_t*)0x7fff001fedbb = t820;
    *(uint8_t*)0x7fff001fedba = t821;
    *(uint8_t*)0x7fff001fedb9 = t822;
    *(uint64_t*)0x7fff001fedb8 = v7964;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t823;
    *(uint8_t*)0x7fff001fede6 = t824;
    *(uint8_t*)0x7fff001fede5 = t825;
    *(uint8_t*)0x7fff001fede4 = t826;
    *(uint8_t*)0x7fff001fede3 = t827;
    *(uint8_t*)0x7fff001fede2 = t828;
    *(uint8_t*)0x7fff001fede1 = t829;
    *(uint64_t*)0x7fff001fede0 = v7977;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t830;
    *(uint8_t*)0x7fff001fedd6 = t831;
    *(uint8_t*)0x7fff001fedd5 = t832;
    *(uint8_t*)0x7fff001fedd4 = t833;
    *(uint8_t*)0x7fff001fedd3 = t834;
    *(uint8_t*)0x7fff001fedd2 = t835;
    *(uint8_t*)0x7fff001fedd1 = t836;
    *(uint64_t*)0x7fff001fedd0 = v7990;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t837;
    *(uint8_t*)0x7fff001fedde = t838;
    *(uint8_t*)0x7fff001feddd = t839;
    *(uint8_t*)0x7fff001feddc = t840;
    *(uint8_t*)0x7fff001feddb = t841;
    *(uint8_t*)0x7fff001fedda = t842;
    *(uint8_t*)0x7fff001fedd9 = t843;
    *(uint64_t*)0x7fff001fedd8 = v8003;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t844;
    *(uint8_t*)0x7fff001fedce = t845;
    *(uint8_t*)0x7fff001fedcd = t846;
    *(uint8_t*)0x7fff001fedcc = t847;
    *(uint8_t*)0x7fff001fedcb = t848;
    *(uint8_t*)0x7fff001fedca = t849;
    *(uint8_t*)0x7fff001fedc9 = t850;
    *(uint64_t*)0x7fff001fedc8 = v8016;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t851;
    *(uint8_t*)0x7fff001fed36 = t852;
    *(uint8_t*)0x7fff001fed35 = t853;
    *(uint8_t*)0x7fff001fed34 = t854;
    *(uint8_t*)0x7fff001fed33 = t855;
    *(uint8_t*)0x7fff001fed32 = t856;
    *(uint8_t*)0x7fff001fed31 = t857;
    *(uint64_t*)0x7fff001fed30 = v8029;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t858;
    *(uint8_t*)0x7fff001fed3e = t859;
    *(uint8_t*)0x7fff001fed3d = t860;
    *(uint8_t*)0x7fff001fed3c = t861;
    *(uint8_t*)0x7fff001fed3b = t862;
    *(uint8_t*)0x7fff001fed3a = t863;
    *(uint8_t*)0x7fff001fed39 = t864;
    *(uint64_t*)0x7fff001fed38 = v8042;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8100;

    // 0x1418a2723: mov ecx, edx
    *(bytes<0>*)<sym> = t865;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8197;

    // 0x1418a2779: mov ecx, edx
    *(bytes<0>*)<sym> = t866;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8275;

    // 0x1418a27b3: mov ecx, edx
    *(bytes<0>*)<sym> = t867;

    // 0x1418a27ec: mov ecx, edx
    *(bytes<0>*)<sym> = t868;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t869;
    *(uint8_t*)0x7fff001fed86 = t870;
    *(uint8_t*)0x7fff001fed85 = t871;
    *(uint8_t*)0x7fff001fed84 = t872;
    *(uint8_t*)0x7fff001fed83 = t873;
    *(uint8_t*)0x7fff001fed82 = t874;
    *(uint8_t*)0x7fff001fed81 = t875;
    *(uint64_t*)0x7fff001fed80 = v8411;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8465;

    // 0x1418a284e: mov ecx, edx
    *(bytes<0>*)<sym> = t876;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t877;
    *(uint8_t*)0x7fff001fed8e = t878;
    *(uint8_t*)0x7fff001fed8d = t879;
    *(uint8_t*)0x7fff001fed8c = t880;
    *(uint8_t*)0x7fff001fed8b = t881;
    *(uint8_t*)0x7fff001fed8a = t882;
    *(uint8_t*)0x7fff001fed89 = t883;
    *(uint64_t*)0x7fff001fed88 = v8543;

    // 0x1418a287c: and ebx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t885;
    *(uint8_t*)0x7fff001fed66 = t886;
    *(uint8_t*)0x7fff001fed65 = t887;
    *(uint8_t*)0x7fff001fed64 = t888;
    *(uint8_t*)0x7fff001fed63 = t889;
    *(uint8_t*)0x7fff001fed62 = t890;
    *(uint8_t*)0x7fff001fed61 = t891;
    *(uint64_t*)0x7fff001fed60 = v8585;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8275;

    // 0x1418a28d9: mov ecx, edx
    *(bytes<0>*)<sym> = t892;

    // 0x1418a2908: mov ecx, edx
    *(bytes<0>*)<sym> = t893;

    // 0x1418a294a: mov ecx, edx
    *(bytes<0>*)<sym> = t894;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8873;

    // 0x1418a29b3: mov ecx, edx
    *(bytes<0>*)<sym> = t895;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = t896;

    // 0x1418a29da: movzx ebx, bl
    *(bytes<0>*)<sym> = t897;
    *(bytes<0>*)<sym> = t898;

    // 0x1418a2a00: mov ecx, edx
    *(bytes<0>*)<sym> = t899;

    // 0x1418a2a05: and r10d, ebx
    *(bytes<0>*)<sym> = t900;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t901;
    *(uint8_t*)0x7fff001fedf6 = t902;
    *(uint8_t*)0x7fff001fedf5 = t903;
    *(uint8_t*)0x7fff001fedf4 = t904;
    *(uint8_t*)0x7fff001fedf3 = t905;
    *(uint8_t*)0x7fff001fedf2 = t906;
    *(uint8_t*)0x7fff001fedf1 = t907;
    *(uint64_t*)0x7fff001fedf0 = v9054;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t908;
    *(uint8_t*)0x7fff001fed6e = t909;
    *(uint8_t*)0x7fff001fed6d = t910;
    *(uint8_t*)0x7fff001fed6c = t911;
    *(uint8_t*)0x7fff001fed6b = t912;
    *(uint8_t*)0x7fff001fed6a = t913;
    *(uint8_t*)0x7fff001fed69 = t914;
    *(uint64_t*)0x7fff001fed68 = v9083;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t915;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t916;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t917;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9404;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t918;
    *(uint8_t*)0x7fff001fee0e = t919;
    *(uint8_t*)0x7fff001fee0d = t920;
    *(uint8_t*)0x7fff001fee0c = t921;
    *(uint8_t*)0x7fff001fee0b = t922;
    *(uint8_t*)0x7fff001fee0a = t923;
    *(uint8_t*)0x7fff001fee09 = t924;
    *(uint64_t*)0x7fff001fee08 = v9417;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t925;
    *(uint8_t*)0x7fff001fed9e = t926;
    *(uint8_t*)0x7fff001fed9d = t927;
    *(uint8_t*)0x7fff001fed9c = t928;
    *(uint8_t*)0x7fff001fed9b = t929;
    *(uint8_t*)0x7fff001fed9a = t930;
    *(uint8_t*)0x7fff001fed99 = t931;
    *(uint64_t*)0x7fff001fed98 = v9434;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t932;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t933;
    *(uint8_t*)0x7fff001feda6 = t934;
    *(uint8_t*)0x7fff001feda5 = t935;
    *(uint8_t*)0x7fff001feda4 = t936;
    *(uint8_t*)0x7fff001feda3 = t937;
    *(uint8_t*)0x7fff001feda2 = t938;
    *(uint8_t*)0x7fff001feda1 = t939;
    *(uint64_t*)0x7fff001feda0 = v9533;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t940;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t941;
    *(bytes<0>*)<sym> = t942;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t944;
    *(uint8_t*)0x7fff001fee1e = t945;
    *(uint8_t*)0x7fff001fee1d = t946;
    *(uint8_t*)0x7fff001fee1c = t947;
    *(uint8_t*)0x7fff001fee1b = t948;
    *(uint8_t*)0x7fff001fee1a = t949;
    *(uint8_t*)0x7fff001fee19 = t950;
    *(uint64_t*)0x7fff001fee18 = v9605;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t951;
    *(uint8_t*)0x7fff001fed96 = t952;
    *(uint8_t*)0x7fff001fed95 = t953;
    *(uint8_t*)0x7fff001fed94 = t954;
    *(uint8_t*)0x7fff001fed93 = t955;
    *(uint8_t*)0x7fff001fed92 = t956;
    *(uint8_t*)0x7fff001fed91 = t957;
    *(uint64_t*)0x7fff001fed90 = v9636;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t958;
    *(uint8_t*)0x7fff001fedb6 = t959;
    *(uint8_t*)0x7fff001fedb5 = t960;
    *(uint8_t*)0x7fff001fedb4 = t961;
    *(uint8_t*)0x7fff001fedb3 = t962;
    *(uint8_t*)0x7fff001fedb2 = t963;
    *(uint8_t*)0x7fff001fedb1 = t964;
    *(uint64_t*)0x7fff001fedb0 = v9402;

    // 0x1418a2c23: mov ecx, edx
    *(bytes<0>*)<sym> = t965;

    // 0x1418a2c52: mov ecx, edx
    *(bytes<0>*)<sym> = t966;

    // 0x1418a2c91: mov ecx, edx
    *(bytes<0>*)<sym> = t967;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t968;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9960;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t969;
    *(uint8_t*)0x7fff001fedae = t970;
    *(uint8_t*)0x7fff001fedad = t971;
    *(uint8_t*)0x7fff001fedac = t972;
    *(uint8_t*)0x7fff001fedab = t973;
    *(uint8_t*)0x7fff001fedaa = t974;
    *(uint8_t*)0x7fff001feda9 = t975;
    *(uint64_t*)0x7fff001feda8 = v8292;

    // 0x1418a2d0a: mov ecx, edx
    *(bytes<0>*)<sym> = t976;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = t977;

    // 0x1418a2d65: mov ecx, r8d
    *(bytes<0>*)<sym> = t978;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t979;
    *(uint8_t*)0x7fff001fee0e = t980;
    *(uint8_t*)0x7fff001fee0d = t981;
    *(uint8_t*)0x7fff001fee0c = t982;
    *(uint8_t*)0x7fff001fee0b = t983;
    *(uint8_t*)0x7fff001fee0a = t984;
    *(uint8_t*)0x7fff001fee09 = t985;
    *(uint64_t*)0x7fff001fee08 = v10234;

    // 0x1418a2df1: mov r10d, ebx
    *(bytes<0>*)<sym> = t986;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10135;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t987;
    *(uint8_t*)0x7fff001fede6 = t988;
    *(uint8_t*)0x7fff001fede5 = t989;
    *(uint8_t*)0x7fff001fede4 = t990;
    *(uint8_t*)0x7fff001fede3 = t991;
    *(uint8_t*)0x7fff001fede2 = t992;
    *(uint8_t*)0x7fff001fede1 = t993;
    *(uint64_t*)0x7fff001fede0 = v10363;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t996;
    *(uint8_t*)0x7fff001fedde = t997;
    *(uint8_t*)0x7fff001feddd = t998;
    *(uint8_t*)0x7fff001feddc = t999;
    *(uint8_t*)0x7fff001feddb = t1000;
    *(uint8_t*)0x7fff001fedda = t1001;
    *(uint8_t*)0x7fff001fedd9 = t1002;
    *(uint64_t*)0x7fff001fedd8 = v10558;

    // 0x1418a2f0b: and eax, ebx
    *(bytes<0>*)<sym> = t1003;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1004;
    *(uint8_t*)0x7fff001fee16 = t1005;
    *(uint8_t*)0x7fff001fee15 = t1006;
    *(uint8_t*)0x7fff001fee14 = t1007;
    *(uint8_t*)0x7fff001fee13 = t1008;
    *(uint8_t*)0x7fff001fee12 = t1009;
    *(uint8_t*)0x7fff001fee11 = t1010;
    *(uint64_t*)0x7fff001fee10 = v10660;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t1011;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t1012;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t1013;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t1014;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t1015;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t1016;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t1017;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t1018;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10915;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t1019;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t1020;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t1021;
    *(uint8_t*)0x7fff001fee46 = t1022;
    *(uint8_t*)0x7fff001fee45 = t1023;
    *(uint8_t*)0x7fff001fee44 = t1024;
    *(uint8_t*)0x7fff001fee43 = t1025;
    *(uint8_t*)0x7fff001fee42 = t1026;
    *(uint8_t*)0x7fff001fee41 = t1027;
    *(uint64_t*)0x7fff001fee40 = v10967;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1028;
    *(uint8_t*)0x7fff001fee4e = t1029;
    *(uint8_t*)0x7fff001fee4d = t1030;
    *(uint8_t*)0x7fff001fee4c = t1031;
    *(uint8_t*)0x7fff001fee4b = t1032;
    *(uint8_t*)0x7fff001fee4a = t1033;
    *(uint8_t*)0x7fff001fee49 = t1034;
    *(uint64_t*)0x7fff001fee48 = v10980;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t1035;
    *(uint8_t*)0x7fff001fee76 = t1036;
    *(uint8_t*)0x7fff001fee75 = t1037;
    *(uint8_t*)0x7fff001fee74 = t1038;
    *(uint8_t*)0x7fff001fee73 = t1039;
    *(uint8_t*)0x7fff001fee72 = t1040;
    *(uint8_t*)0x7fff001fee71 = t1041;
    *(uint64_t*)0x7fff001fee70 = v10416;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t1042;
    *(uint8_t*)0x7fff001feeee = t1043;
    *(uint8_t*)0x7fff001feeed = t1044;
    *(uint8_t*)0x7fff001feeec = t1045;
    *(uint8_t*)0x7fff001feeeb = t1046;
    *(uint8_t*)0x7fff001feeea = t1047;
    *(uint8_t*)0x7fff001feee9 = t1048;
    *(uint64_t*)0x7fff001feee8 = v10477;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1049;
    *(uint8_t*)0x7fff001fef2e = t1050;
    *(uint8_t*)0x7fff001fef2d = t1051;
    *(uint8_t*)0x7fff001fef2c = t1052;
    *(uint8_t*)0x7fff001fef2b = t1053;
    *(uint8_t*)0x7fff001fef2a = t1054;
    *(uint8_t*)0x7fff001fef29 = t1055;
    *(uint64_t*)0x7fff001fef28 = v11015;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1056;
    *(uint8_t*)0x7fff001fef36 = t1057;
    *(uint8_t*)0x7fff001fef35 = t1058;
    *(uint8_t*)0x7fff001fef34 = t1059;
    *(uint8_t*)0x7fff001fef33 = t1060;
    *(uint8_t*)0x7fff001fef32 = t1061;
    *(uint8_t*)0x7fff001fef31 = t1062;
    *(uint64_t*)0x7fff001fef30 = v10800;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1063;
    *(uint8_t*)0x7fff001fef66 = t1064;
    *(uint8_t*)0x7fff001fef65 = t1065;
    *(uint8_t*)0x7fff001fef64 = t1066;
    *(uint8_t*)0x7fff001fef63 = t1067;
    *(uint8_t*)0x7fff001fef62 = t1068;
    *(uint8_t*)0x7fff001fef61 = t1069;
    *(uint64_t*)0x7fff001fef60 = v10818;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1070;
    *(uint8_t*)0x7fff001fefb6 = t1071;
    *(uint8_t*)0x7fff001fefb5 = t1072;
    *(uint8_t*)0x7fff001fefb4 = t1073;
    *(uint8_t*)0x7fff001fefb3 = t1074;
    *(uint8_t*)0x7fff001fefb2 = t1075;
    *(uint8_t*)0x7fff001fefb1 = t1076;
    *(uint64_t*)0x7fff001fefb0 = v10840;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t1077;
    *(bytes<0>*)<sym> = t1078;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1079;
    *(uint8_t*)0x7fff001fefde = t1080;
    *(uint8_t*)0x7fff001fefdd = t1081;
    *(uint8_t*)0x7fff001fefdc = t1082;
    *(uint8_t*)0x7fff001fefdb = t1083;
    *(uint8_t*)0x7fff001fefda = t1084;
    *(uint8_t*)0x7fff001fefd9 = t1085;
    *(uint64_t*)0x7fff001fefd8 = v11212;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1086;
    *(uint8_t*)0x7fff001fefe6 = t1087;
    *(uint8_t*)0x7fff001fefe5 = t1088;
    *(uint8_t*)0x7fff001fefe4 = t1089;
    *(uint8_t*)0x7fff001fefe3 = t1090;
    *(uint8_t*)0x7fff001fefe2 = t1091;
    *(uint8_t*)0x7fff001fefe1 = t1092;
    *(uint64_t*)0x7fff001fefe0 = v11305;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1093;
    *(uint8_t*)0x7fff001fefee = t1094;
    *(uint8_t*)0x7fff001fefed = t1095;
    *(uint8_t*)0x7fff001fefec = t1096;
    *(uint8_t*)0x7fff001fefeb = t1097;
    *(uint8_t*)0x7fff001fefea = t1098;
    *(uint8_t*)0x7fff001fefe9 = t1099;
    *(uint64_t*)0x7fff001fefe8 = v11400;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1100;
    *(uint8_t*)0x7fff001feff6 = t1101;
    *(uint8_t*)0x7fff001feff5 = t1102;
    *(uint8_t*)0x7fff001feff4 = t1103;
    *(uint8_t*)0x7fff001feff3 = t1104;
    *(uint8_t*)0x7fff001feff2 = t1105;
    *(uint8_t*)0x7fff001feff1 = t1106;
    *(uint64_t*)0x7fff001feff0 = v11433;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1107;
    *(uint8_t*)0x7fff001feff6 = t1108;
    *(uint8_t*)0x7fff001feff5 = t1109;
    *(uint8_t*)0x7fff001feff4 = t1110;
    *(uint8_t*)0x7fff001feff3 = t1111;
    *(uint8_t*)0x7fff001feff2 = t1112;
    *(uint8_t*)0x7fff001feff1 = t1113;
    *(uint64_t*)0x7fff001feff0 = v11670;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1114;
    *(uint8_t*)0x7fff001fefee = t1115;
    *(uint8_t*)0x7fff001fefed = t1116;
    *(uint8_t*)0x7fff001fefec = t1117;
    *(uint8_t*)0x7fff001fefeb = t1118;
    *(uint8_t*)0x7fff001fefea = t1119;
    *(uint8_t*)0x7fff001fefe9 = t1120;
    *(uint64_t*)0x7fff001fefe8 = v11678;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1121;
    *(uint8_t*)0x7fff001fefe6 = t1122;
    *(uint8_t*)0x7fff001fefe5 = t1123;
    *(uint8_t*)0x7fff001fefe4 = t1124;
    *(uint8_t*)0x7fff001fefe3 = t1125;
    *(uint8_t*)0x7fff001fefe2 = t1126;
    *(uint8_t*)0x7fff001fefe1 = t1127;
    *(uint64_t*)0x7fff001fefe0 = v11710;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1128;
    *(uint8_t*)0x7fff001fefde = t1129;
    *(uint8_t*)0x7fff001fefdd = t1130;
    *(uint8_t*)0x7fff001fefdc = t1131;
    *(uint8_t*)0x7fff001fefdb = t1132;
    *(uint8_t*)0x7fff001fefda = t1133;
    *(uint8_t*)0x7fff001fefd9 = t1134;
    *(uint64_t*)0x7fff001fefd8 = v11708;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1135;
    *(uint8_t*)0x7fff001fefa6 = t1136;
    *(uint8_t*)0x7fff001fefa5 = t1137;
    *(uint8_t*)0x7fff001fefa4 = t1138;
    *(uint8_t*)0x7fff001fefa3 = t1139;
    *(uint8_t*)0x7fff001fefa2 = t1140;
    *(uint8_t*)0x7fff001fefa1 = t1141;
    *(uint64_t*)0x7fff001fefa0 = v11792;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1142;
    *(uint8_t*)0x7fff001fef9e = t1143;
    *(uint8_t*)0x7fff001fef9d = t1144;
    *(uint8_t*)0x7fff001fef9c = t1145;
    *(uint8_t*)0x7fff001fef9b = t1146;
    *(uint8_t*)0x7fff001fef9a = t1147;
    *(uint8_t*)0x7fff001fef99 = t1148;
    *(uint64_t*)0x7fff001fef98 = v11829;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1149;
    *(uint8_t*)0x7fff001fef96 = t1150;
    *(uint8_t*)0x7fff001fef95 = t1151;
    *(uint8_t*)0x7fff001fef94 = t1152;
    *(uint8_t*)0x7fff001fef93 = t1153;
    *(uint8_t*)0x7fff001fef92 = t1154;
    *(uint8_t*)0x7fff001fef91 = t1155;
    *(uint64_t*)0x7fff001fef90 = v11842;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1156;
```
