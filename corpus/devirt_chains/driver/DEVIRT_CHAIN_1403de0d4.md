# Devirtualized pseudocode — chain driver_1403de0d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de0d4` |
| seed | `0x6eff01f23cf3077a` |
| insns_emulated | `1541` |
| expected_insns | `1480` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14047d2ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1336 |
| raw mem_writes | 1866 |
| stmts after lifting | 3200 |
| constant-only writes before fold | 1519 |
| constant-only writes after fold  | 1519 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1097 |
| CSE duplicate RHS avoided | 31 |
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
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3191 - v2844)
    t2 = (v2846 - v2844)
    t3 = (v3285 + v3250)
    t4 = (v3337 + v3329)
    t5 = (v3457 ^ v3453)
    t6 = (v3459 * v3453)
    t7 = (v3470 >> 0x3c)
    t8 = (v3479 >> 0x20)
    t9 = (v3481 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t10 = (v3488 ^ v3466)
   t11 = (v3518 * v3453)
   t12 = (v3531 ^ v3529)
   t13 = (v3535 * v3529)
   t14 = (v3546 >> 0x3c)
   t15 = (v3555 >> 0x20)
   t16 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t17 = (v3564 ^ v3542)
   t18 = (v3571 * v3529)
   t19 = (v3578 ^ v3525)
   t20 = (v3455 ^ v3589)
   t21 = (v3591 * v3589)
   t22 = (v3602 >> 0x3c)
   t23 = (v3611 >> 0x20)
   t24 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t25 = (v3627 + v3582)
   t26 = (v3620 ^ v3598)
   t27 = (v3637 * v3589)
   t28 = (v3644 ^ v3525)
   t29 = (v3657 ^ v3655)
   t30 = (v3659 * v3655)
   t31 = (v3670 >> 0x3c)
   t32 = (v3679 >> 0x20)
   t33 = (v3681 >> (zext<64>(extract<7:0>(v3672)) & 0x3f))
   t34 = (v3695 ^ v3648)
   t35 = (v3688 ^ v3666)
   t36 = (v3704 * v3655)
   t37 = (v3711 ^ v3525)
   t38 = (v3722 ^ v3715)
   t39 = (v3724 | v3697)
   t40 = concat(0x0, ((v3777 == 1) ? 0x1 : 0x0))
   t41 = (v3783 ^ v3781)
   t42 = (v3785 * v3781)
   t43 = (v3796 >> 0x3c)
   t44 = (v3805 >> 0x20)
   t45 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t46 = (v3814 ^ v3792)
   t47 = (v3821 * v3781)
   t48 = (v3828 ^ v3525)
   t49 = concat(0x0, ((v3847 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3853)
   t51 = (v3854 * v3629)
   t52 = (v4078 - v3865)
   t53 = (v4093 + 0x126)
   t54 = concat(extract<63:8>(v3865), 0x0)
   t55 = (v4109 + v4080)
   t56 = (v4316 - v4308)
   t57 = (v4326 + v4318)
   t58 = (v4548 - v4340)
   t59 = (v4736 - v4340)
   t60 = (v4774 ^ v4770)
   t61 = (v4776 * v4770)
   t62 = (v4787 >> 0x3c)
   t63 = (v4796 >> 0x20)
   t64 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
   t65 = (v4812 + v4751)
   t66 = (v4805 ^ v4783)
   t67 = (v4822 * v4770)
   t68 = (v4835 ^ v4833)
   t69 = (v4837 * v4833)
   t70 = (v4848 >> 0x3c)
   t71 = (v4857 >> 0x20)
   t72 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t73 = (v4866 ^ v4844)
   t74 = (v4873 * v4833)
   t75 = (v4880 ^ v4829)
   t76 = (v4893 ^ v4891)
   t77 = (v4895 * v4891)
   t78 = (v4906 >> 0x3c)
   t79 = (v4915 >> 0x20)
   t80 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
   t81 = (v4931 ^ v4884)
   t82 = (v4924 ^ v4902)
   t83 = (v4940 * v4891)
   t84 = (v4947 ^ v4829)
   t85 = (v4958 ^ v4951)
   t86 = (v4960 | v4933)
   t87 = (v4976 ^ v4974)
   t88 = (v4980 * v4974)
   t89 = (v4991 >> 0x3c)
   t90 = (v5000 >> 0x20)
   t91 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t92 = (v5009 ^ v4987)
   t93 = (v5016 * v4974)
   t94 = (v5023 ^ v4829)
   t95 = (v5034 ^ v5027)
   t96 = (v5068 - v5060)
   t97 = (v5036 | v4967)
   t98 = concat(0x0, ((v5107 == 1) ? 0x1 : 0x0))
   t99 = (v5113 ^ v5111)
  t100 = (v5115 * v5111)
  t101 = (v5126 >> 0x3c)
  t102 = (v5135 >> 0x20)
  t103 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
  t104 = (v5144 ^ v5122)
  t105 = (v5175 * v5111)
  t106 = (v5182 ^ v4829)
  t107 = (v5186 - v4340)
  t108 = (v5225 + v5217)
  t109 = (v5060 + v2805)
  t110 = (v5251 + v5243)
  t111 = (v5282 - v5284)
  t112 = (v5286 + v5275)
  t113 = (v5302 + v5294)
  t114 = (v5341 - v5339)
  t115 = (v5355 - v5339)
  t116 = zext<?>(v5407)
  t117 = zext<?>(v5410)
  t118 = (v5418 >> 0x20)
  t119 = zext<?>(v5427)
  t120 = zext<?>(v5435)
  t121 = zext<?>(v5443)
  t122 = zext<?>(v5451)
  t123 = (v5459 << 0x20)
  t124 = (v5452 | v5461)
  t125 = (v5468 + v5284)
  t126 = (v5468 & v5284)
  t127 = (v5477 - v5479)
  t128 = zext<?>(v5496)
  t129 = zext<?>(v5499)
  t130 = (v5500 + v5500)
  t131 = (v5488 + v5517)
  t132 = (v5519 - v5507)
  t133 = (v5475 >> 0x21)
  t134 = zext<?>(v5558)
  t135 = zext<?>(v5566)
  t136 = zext<?>(v5569)
  t137 = zext<?>(v5577)
  t138 = (v5588 - v5590)
  t139 = (v5549 & v5612)
  t140 = (v5486 & v5612)
  t141 = (v5515 & v5612)
  t142 = (v5527 & v5612)
  t143 = zext<?>(v5650)
  t144 = (v5659 >> 0x20)
  t145 = zext<?>(v5717)
  t146 = zext<?>(v5739)
  t147 = zext<?>(v5742)
  t148 = zext<?>(v5760)
  t149 = (v5529 & v5612)
  t150 = zext<?>(v5784)
  t151 = zext<?>(v5793)
  t152 = (v5794 << 0x21)
  t153 = (v5769 - v5586)
  t154 = (v5809 + v5802)
  t155 = (v5881 - v5883)
  t156 = (v6010 - v6018)
  t157 = (v6028 + v6020)
  t158 = (v6018 + v5993)
  t159 = (v6042 + v6038)
  t160 = (v6058 + v6050)
  t161 = (v6060 + 0xb5bbf)
  t162 = (v6200 + v5265)
  t163 = (v5682 + v6228)
  t164 = zext<?>(v6314)
  t165 = zext<?>(v6375)
  t166 = zext<?>(v6466)
  t167 = zext<?>(v6527)
  t168 = zext<?>(v6558)
  t169 = zext<?>(v6589)
  t170 = zext<?>(v6770)
  t171 = zext<?>(v6861)
  t172 = zext<?>(v6922)
  t173 = zext<?>(v7013)
  t174 = (v6234 + v6228)
  t175 = (v7036 & 0xfffffffffffffff0)
  t176 = (v7047 - 0x8)
  t177 = (v7066 + v7064)
  t178 = (v7087 + v7064)
  t179 = (v7068 + 0x140003dc3)
  t180 = (v7116 + v7108)
  t181 = (v7054 - 0x8)
  t182 = (v7128 - 0xd0)
  t183 = concat(0x0, (((~(v7206) & ~(v7210)) == 1) ? 0x1 : 0x0))
  t184 = (0xffffffffffffff30 + v7140)
  t185 = (v7218 - v7216)
  t186 = (v7228 ^ v7193)
  t187 = (v7230 + v7220)
  t188 = (v7245 + v7237)
  t189 = (v7247 * v7212)
  t190 = (v7322 ^ v7193)
  t191 = (v7331 + v7324)
  t192 = (v7341 ^ v7193)
  t193 = (v7220 + v7343)
  t194 = (v7350 + v7352)
  t195 = (v7354 * v7212)
  t196 = (v7377 ^ v7193)
  t197 = (v7386 - v7216)
  t198 = (v7388 + v7379)
  t199 = (v7404 + v7396)
  t200 = (v7414 + v7343)
  t201 = (v7406 * v7212)
  t202 = (v7456 ^ v7193)
  t203 = (v7458 + v7220)
  t204 = (v7473 + v7465)
  t205 = (v7483 ^ v7193)
  t206 = (v7494 + v7485)
  t207 = (v7475 * v7212)
  t208 = (v7536 - v7189)
  t209 = concat(0xa55f3f63eb4c74, (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v7573) & ~(v7577)) == 1) ? 0x1 : 0x0))
  t211 = concat(extract<63:8>(v7422), ((v7585 == 1) ? 0x1 : 0x0))
  t212 = (v7593 ^ v7193)
  t213 = (v7602 ^ v7193)
  t214 = (v7615 + v7191)
  t215 = (v7191 - v7189)
  t216 = (v7630 + v7595)
  t217 = concat(extract<63:8>(v7422), (((v7585 == 1) ? 0x1 : 0x0) | (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0)))
  t218 = zext<?>(v7667)
  t219 = (v7670 * v7668)
  t220 = (v7651 - v7672)
  t221 = (v7684 + v7676)
  t222 = (v7694 ^ v7193)
  t223 = (v7703 ^ v7193)
  t224 = (v7705 + v7214)
  t225 = (v7712 - v7696)
  t226 = (v7728 + v7720)
  t227 = (v7738 + v7696)
  t228 = (v7730 * v7212)
  t229 = (v7740 + v7759)
  t230 = (v7216 - v7622)
  t231 = (v7790 + v7782)
  t232 = (v7804 ^ v7800)
  t233 = (v7806 * v7800)
  t234 = (v7817 >> 0x3c)
  t235 = (v7826 >> 0x20)
  t236 = (v7828 >> (zext<64>(extract<7:0>(v7819)) & 0x3f))
  t237 = (v7792 * v7668)
  t238 = (v7842 + v7622)
  t239 = (v7835 ^ v7813)
  t240 = (v7865 * v7800)
  t241 = (v7878 ^ v7876)
  t242 = (v7882 * v7876)
  t243 = (v7893 >> 0x3c)
  t244 = (v7902 >> 0x20)
  t245 = (v7904 >> (zext<64>(extract<7:0>(v7895)) & 0x3f))
  t246 = (v7911 ^ v7889)
  t247 = (v7918 * v7876)
  t248 = (v7925 ^ v7872)
  t249 = (v7802 ^ v7936)
  t250 = (v7938 * v7936)
  t251 = (v7949 >> 0x3c)
  t252 = (v7958 >> 0x20)
  t253 = (v7960 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t254 = (v7974 + v7929)
  t255 = (v7967 ^ v7945)
  t256 = (v7984 * v7936)
  t257 = (v7991 ^ v7872)
  t258 = (v8004 ^ v8002)
  t259 = (v8006 * v8002)
  t260 = (v8017 >> 0x3c)
  t261 = (v8026 >> 0x20)
  t262 = (v8028 >> (zext<64>(extract<7:0>(v8019)) & 0x3f))
  t263 = (v8042 ^ v7995)
  t264 = (v8035 ^ v8013)
  t265 = (v8051 * v8002)
  t266 = (v8058 ^ v7872)
  t267 = (v8069 ^ v8062)
  t268 = (v7672 + v7638)
  t269 = (v7686 * v7212)
  t270 = (v8071 | v8044)
  t271 = concat(0x0, ((v8124 == 1) ? 0x1 : 0x0))
  t272 = (v8130 ^ v8128)
  t273 = (v8132 * v8128)
  t274 = (v8143 >> 0x3c)
  t275 = (v8152 >> 0x20)
  t276 = (v8154 >> (zext<64>(extract<7:0>(v8145)) & 0x3f))
  t277 = (v8161 ^ v8139)
  t278 = (v8168 * v8128)
  t279 = (v8175 ^ v7872)
  t280 = concat(0x0, ((v8194 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v8200)
  t282 = (v8201 * v7976)
  t283 = zext<?>(v8405)
  t284 = zext<?>(v8408)
  t285 = (v8427 - v8212)
  t286 = (v8442 + 0x126)
  t287 = (v8450 * v8409)
  t288 = concat(extract<63:8>(v8212), 0x0)
  t289 = (v8458 + v8429)
  t290 = (v8665 - v8657)
  t291 = (v8675 + v8667)
  t292 = concat(0x0, (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v8888)
  t294 = concat(extract<63:8>(v8889), ((((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8403)))
  t295 = (v8898 - v8689)
  t296 = zext<?>(v8909)
  t297 = (v8900 * v8910)
  t298 = (v9088 - v8689)
  t299 = (v9095 - v8923)
  t300 = (v9126 ^ v9122)
  t301 = (v9128 * v9122)
  t302 = (v9139 >> 0x3c)
  t303 = (v9148 >> 0x20)
  t304 = (v9150 >> (zext<64>(extract<7:0>(v9141)) & 0x3f))
  t305 = (v9164 + v9103)
  t306 = (v9157 ^ v9135)
  t307 = (v9174 * v9122)
  t308 = (v9187 ^ v9185)
  t309 = (v9189 * v9185)
  t310 = (v9200 >> 0x3c)
  t311 = (v9209 >> 0x20)
  t312 = (v9211 >> (zext<64>(extract<7:0>(v9202)) & 0x3f))
  t313 = (v9218 ^ v9196)
  t314 = (v9225 * v9185)
  t315 = (v9232 ^ v9181)
  t316 = (v9245 ^ v9243)
  t317 = (v9247 * v9243)
  t318 = (v9258 >> 0x3c)
  t319 = (v9267 >> 0x20)
  t320 = (v9269 >> (zext<64>(extract<7:0>(v9260)) & 0x3f))
  t321 = (v9283 ^ v9236)
  t322 = (v9276 ^ v9254)
  t323 = (v9292 * v9243)
  t324 = (v9299 ^ v9181)
  t325 = (v9310 ^ v9303)
  t326 = (v9312 | v9285)
  t327 = (v9328 ^ v9326)
  t328 = (v9332 * v9326)
  t329 = (v9343 >> 0x3c)
  t330 = (v9352 >> 0x20)
  t331 = (v9354 >> (zext<64>(extract<7:0>(v9345)) & 0x3f))
  t332 = (v9361 ^ v9339)
  t333 = (v9368 * v9326)
  t334 = (v9375 ^ v9181)
  t335 = (v9386 ^ v9379)
  t336 = zext<?>(v9401)
  t337 = concat(extract<63:8>(v9402), ((((~(v7206) & ~(v7210)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8403)))
  t338 = (v9411 + v8689)
  t339 = (v9421 - v9413)
  t340 = zext<?>(v9432)
  t341 = (v9423 * v9433)
  t342 = (v9388 | v9319)
  t343 = concat(0x0, ((v9462 == 1) ? 0x1 : 0x0))
  t344 = (v9468 ^ v9466)
  t345 = (v9470 * v9466)
  t346 = (v9481 >> 0x3c)
  t347 = (v9490 >> 0x20)
  t348 = (v9492 >> (zext<64>(extract<7:0>(v9483)) & 0x3f))
  t349 = zext<?>(v9523)
  t350 = (v9499 ^ v9477)
  t351 = (v9531 * v9466)
  t352 = (v9538 ^ v9181)
  t353 = (v9542 - v8689)
  t354 = (v9549 - v8923)
  t355 = (v9565 - v9446)
  t356 = (v9581 + v9573)
  t357 = (v9413 + v7150)
  t358 = (v9591 + v9446)
  t359 = (v9607 + v9599)
  t360 = (v9583 * v9524)
  t361 = (v9609 + v9617)
  t362 = (v9629 ^ v8403)
  t363 = (v9638 - v9640)
  t364 = (v9642 + v9631)
  t365 = (v9658 + v9650)
  t366 = (v9524 | v9433)
  t367 = -(v9695)
  t368 = (v9699 * v9677)
  t369 = (v9711 - v9695)
  t370 = (v9695 + v9707)
  t371 = (v9713 - v9707)
  t372 = (v9729 * v9668)
  t373 = (v9737 + v9721)
  t374 = zext<?>(v9763)
  t375 = zext<?>(v9766)
  t376 = (v9774 >> 0x20)
  t377 = zext<?>(v9783)
  t378 = zext<?>(v9791)
  t379 = zext<?>(v9799)
  t380 = zext<?>(v9807)
  t381 = (v9815 << 0x20)
  t382 = (v9808 | v9817)
  t383 = (v9824 + v9640)
  t384 = (v9824 & v9640)
  t385 = (v9833 - v9835)
  t386 = zext<?>(v9852)
  t387 = zext<?>(v9855)
  t388 = (v9856 + v9856)
  t389 = (v9844 + v9873)
  t390 = (v9875 - v9863)
  t391 = (v9660 * v9668)
  t392 = (v9893 + v9831)
  t393 = (v9831 >> 0x21)
  t394 = zext<?>(v9914)
  t395 = zext<?>(v9922)
  t396 = zext<?>(v9925)
  t397 = zext<?>(v9933)
  t398 = (v9944 - v9946)
  t399 = (v9948 * v9668)
  t400 = (v9956 + v9946)
  t401 = (v9905 & v9968)
  t402 = (v9842 & v9968)
  t403 = (v9871 & v9968)
  t404 = (v9883 & v9968)
  t405 = zext<?>(v10006)
  t406 = (v10015 >> 0x20)
  t407 = zext<?>(v10073)
  t408 = zext<?>(v10095)
  t409 = zext<?>(v10098)
  t410 = zext<?>(v10116)
  t411 = (v9885 & v9968)
  t412 = zext<?>(v10140)
  t413 = zext<?>(v10149)
  t414 = (v10150 << 0x21)
  t415 = (v10125 - v9942)
  t416 = (v10165 + v10158)
  t417 = (v10173 * v9668)
  t418 = (v10181 + v9942)
  t419 = (v10206 * v9668)
  t420 = (v10237 - v10239)
  t421 = (v10241 * v9668)
  t422 = (v10249 + v10239)
  t423 = (v10272 ^ v10274)
  t424 = (v10036 - v10276)
  t425 = (v10291 + v10283)
  t426 = (v10301 + v10276)
  t427 = (v10293 * v10315)
  t428 = (v10303 + v10322)
  t429 = (v10345 + v10347)
  t430 = (v10357 ^ v10274)
  t431 = (v10359 - v10349)
  t432 = (v10366 - v10374)
  t433 = (v10384 + v10376)
  t434 = (v10386 * v10315)
  t435 = (v10374 + v10349)
  t436 = (v10398 + v10394)
  t437 = (v10414 + v10406)
  t438 = (v10416 + 0xb5bbf)
  t439 = (v10349 + v10414)
  t440 = (v10478 * v10315)
  t441 = (v10480 * v10486)
  t442 = (v10492 + v10488)
  t443 = (v10494 * v9677)
  t444 = (v10488 - v10502)
  t445 = (v10516 + v10514)
  t446 = (v10518 * v9668)
  t447 = (v10482 + v10347)
  t448 = (v10530 + v10502)
  t449 = (v10538 + v10526)
  t450 = (v10554 + v10546)
  t451 = (v10556 + v9621)
  t452 = (v7142 + 0xd0)
  t453 = (v10572 + 0x8)
  t454 = (v10584 - 0x8)
  t455 = (v10586 + 0x8)
  t456 = (0x1c0 + v10661)
  t457 = (v10662 + 0x8)
  t458 = extract<63:56>(v2048)
  t459 = extract<55:48>(v2048)
  t460 = extract<47:40>(v2048)
  t461 = extract<39:32>(v2048)
  t462 = extract<31:24>(v2048)
  t463 = extract<23:16>(v2048)
  t464 = extract<15:8>(v2048)
  t465 = extract<63:56>(v2050)
  t466 = extract<55:48>(v2050)
  t467 = extract<47:40>(v2050)
  t468 = extract<39:32>(v2050)
  t469 = extract<31:24>(v2050)
  t470 = extract<23:16>(v2050)
  t471 = extract<15:8>(v2050)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2058)
  t480 = extract<55:48>(v2058)
  t481 = extract<47:40>(v2058)
  t482 = extract<39:32>(v2058)
  t483 = extract<31:24>(v2058)
  t484 = extract<23:16>(v2058)
  t485 = extract<15:8>(v2058)
  t486 = extract<63:56>(v2056)
  t487 = extract<55:48>(v2056)
  t488 = extract<47:40>(v2056)
  t489 = extract<39:32>(v2056)
  t490 = extract<31:24>(v2056)
  t491 = extract<23:16>(v2056)
  t492 = extract<15:8>(v2056)
  t493 = extract<63:56>(v2051)
  t494 = extract<55:48>(v2051)
  t495 = extract<47:40>(v2051)
  t496 = extract<39:32>(v2051)
  t497 = extract<31:24>(v2051)
  t498 = extract<23:16>(v2051)
  t499 = extract<15:8>(v2051)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2057)
  t515 = extract<55:48>(v2057)
  t516 = extract<47:40>(v2057)
  t517 = extract<39:32>(v2057)
  t518 = extract<31:24>(v2057)
  t519 = extract<23:16>(v2057)
  t520 = extract<15:8>(v2057)
  t521 = extract<63:56>(v2403)
  t522 = extract<55:48>(v2403)
  t523 = extract<47:40>(v2403)
  t524 = extract<39:32>(v2403)
  t525 = extract<31:24>(v2403)
  t526 = extract<23:16>(v2403)
  t527 = extract<15:8>(v2403)
  t528 = extract<63:56>(v2059)
  t529 = extract<55:48>(v2059)
  t530 = extract<47:40>(v2059)
  t531 = extract<39:32>(v2059)
  t532 = extract<31:24>(v2059)
  t533 = extract<23:16>(v2059)
  t534 = extract<15:8>(v2059)
  t535 = extract<63:56>(v2049)
  t536 = extract<55:48>(v2049)
  t537 = extract<47:40>(v2049)
  t538 = extract<39:32>(v2049)
  t539 = extract<31:24>(v2049)
  t540 = extract<23:16>(v2049)
  t541 = extract<15:8>(v2049)
  t542 = extract<63:56>(v2818)
  t543 = extract<55:48>(v2818)
  t544 = extract<47:40>(v2818)
  t545 = extract<39:32>(v2818)
  t546 = extract<31:24>(v2818)
  t547 = extract<23:16>(v2818)
  t548 = extract<15:8>(v2818)
  t549 = extract<63:56>(v2831)
  t550 = extract<55:48>(v2831)
  t551 = extract<47:40>(v2831)
  t552 = extract<39:32>(v2831)
  t553 = extract<31:24>(v2831)
  t554 = extract<23:16>(v2831)
  t555 = extract<15:8>(v2831)
  t556 = extract<63:56>(v2910)
  t557 = extract<55:48>(v2910)
  t558 = extract<47:40>(v2910)
  t559 = extract<39:32>(v2910)
  t560 = extract<31:24>(v2910)
  t561 = extract<23:16>(v2910)
  t562 = extract<15:8>(v2910)
  t563 = extract<63:56>(v2940)
  t564 = extract<55:48>(v2940)
  t565 = extract<47:40>(v2940)
  t566 = extract<39:32>(v2940)
  t567 = extract<31:24>(v2940)
  t568 = extract<23:16>(v2940)
  t569 = extract<15:8>(v2940)
  t570 = extract<63:56>(v2844)
  t571 = extract<55:48>(v2844)
  t572 = extract<47:40>(v2844)
  t573 = extract<39:32>(v2844)
  t574 = extract<31:24>(v2844)
  t575 = extract<23:16>(v2844)
  t576 = extract<15:8>(v2844)
  t577 = extract<63:56>(v3731)
  t578 = extract<55:48>(v3731)
  t579 = extract<47:40>(v3731)
  t580 = extract<39:32>(v3731)
  t581 = extract<31:24>(v3731)
  t582 = extract<23:16>(v3731)
  t583 = extract<15:8>(v3731)
  t584 = (v3832 - v3839)
  t585 = (extract<31:0>(v3851) & extract<31:0>(v3779))
  t586 = extract<63:56>(v3865)
  t587 = extract<55:48>(v3865)
  t588 = extract<47:40>(v3865)
  t589 = extract<39:32>(v3865)
  t590 = extract<31:24>(v3865)
  t591 = extract<23:16>(v3865)
  t592 = extract<15:8>(v3865)
  t593 = extract<63:56>(v5385)
  t594 = extract<55:48>(v5385)
  t595 = extract<47:40>(v5385)
  t596 = extract<39:32>(v5385)
  t597 = extract<31:24>(v5385)
  t598 = extract<23:16>(v5385)
  t599 = extract<15:8>(v5385)
  t600 = extract<15:0>(v5404)
  t601 = zext<?>(v5406)
  t602 = (v5407 >> 0x1)
  t603 = (v5427 & 0xffff8000)
  t604 = (v5435 | v5410)
  t605 = (extract<31:0>(v5404) << 0x1f)
  t606 = extract<31:0>(v5488)
  t607 = (v5496 & 0xa0372f75)
  t608 = (v5443 >> 0x1)
  t609 = extract<31:0>((v5559 + v5551))
  t610 = (v5558 & extract<31:0>(v5551))
  t611 = (v5566 - v5569)
  t612 = (v5621 - v5614)
  t613 = (v5577 + zext<?>(v5644))
  t614 = (v5621 - v5628)
  t615 = extract<63:56>(v5265)
  t616 = extract<55:48>(v5265)
  t617 = extract<47:40>(v5265)
  t618 = extract<39:32>(v5265)
  t619 = extract<31:24>(v5265)
  t620 = extract<23:16>(v5265)
  t621 = extract<15:8>(v5265)
  t622 = extract<63:56>(v5541)
  t623 = extract<55:48>(v5541)
  t624 = extract<47:40>(v5541)
  t625 = extract<39:32>(v5541)
  t626 = extract<31:24>(v5541)
  t627 = extract<23:16>(v5541)
  t628 = extract<15:8>(v5541)
  t629 = extract<63:56>(v5604)
  t630 = extract<55:48>(v5604)
  t631 = extract<47:40>(v5604)
  t632 = extract<39:32>(v5604)
  t633 = extract<31:24>(v5604)
  t634 = extract<23:16>(v5604)
  t635 = extract<15:8>(v5604)
  t636 = (v5650 - zext<?>(v5670))
  t637 = extract<63:56>(v5726)
  t638 = extract<55:48>(v5726)
  t639 = extract<47:40>(v5726)
  t640 = extract<39:32>(v5726)
  t641 = extract<31:24>(v5726)
  t642 = extract<23:16>(v5726)
  t643 = extract<15:8>(v5726)
  t644 = extract<31:0>((v5661 + (v5718 * 0x2)))
  t645 = (v5739 & 0x68dee1f7)
  t646 = (v5635 - v5750)
  t647 = (v5717 + zext<?>(v5754))
  t648 = (v5635 - v5769)
  t649 = (v5760 - (v5742 + zext<?>(v5778)))
  t650 = (v5784 + 0x346f70fb)
  t651 = extract<63:56>(v5829)
  t652 = extract<55:48>(v5829)
  t653 = extract<47:40>(v5829)
  t654 = extract<39:32>(v5829)
  t655 = extract<31:24>(v5829)
  t656 = extract<23:16>(v5829)
  t657 = extract<15:8>(v5829)
  t658 = extract<63:56>(v5897)
  t659 = extract<55:48>(v5897)
  t660 = extract<47:40>(v5897)
  t661 = extract<39:32>(v5897)
  t662 = extract<31:24>(v5897)
  t663 = extract<23:16>(v5897)
  t664 = extract<15:8>(v5897)
  t665 = extract<63:56>(v6062)
  t666 = extract<55:48>(v6062)
  t667 = extract<47:40>(v6062)
  t668 = extract<39:32>(v6062)
  t669 = extract<31:24>(v6062)
  t670 = extract<23:16>(v6062)
  t671 = extract<15:8>(v6062)
  t672 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5906, v5907, v5908, v5909, v5910, v5911, v5912, v5913)
  t673 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t674 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t675 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t676 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5871, v5872, v5873, v5874, v5875, v5876, v5877, v5878)
  t677 = concat(v5838, v5839, v5840, v5841, v5842, v5843, v5844, v5845, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t678 = concat(v5729, v5730, v5731, v5732, v5733, v5734, v5735, v5736, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t679 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t680 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5707, v5708, v5709, v5710, v5711, v5712, v5713, v5714)
  t681 = concat(v5696, v5697, v5698, v5699, v5700, v5701, v5702, v5703, v5685, v5686, v5687, v5688, v5689, v5690, v5691, v5692)
  t682 = extract<63:56>(v7068)
  t683 = extract<55:48>(v7068)
  t684 = extract<47:40>(v7068)
  t685 = extract<39:32>(v7068)
  t686 = extract<31:24>(v7068)
  t687 = extract<23:16>(v7068)
  t688 = extract<15:8>(v7068)
  t689 = extract<63:56>(v7089)
  t690 = extract<55:48>(v7089)
  t691 = extract<47:40>(v7089)
  t692 = extract<39:32>(v7089)
  t693 = extract<31:24>(v7089)
  t694 = extract<23:16>(v7089)
  t695 = extract<15:8>(v7089)
  t696 = extract<63:56>(v6224)
  t697 = extract<55:48>(v6224)
  t698 = extract<47:40>(v6224)
  t699 = extract<39:32>(v6224)
  t700 = extract<31:24>(v6224)
  t701 = extract<23:16>(v6224)
  t702 = extract<15:8>(v6224)
  t703 = extract<63:56>(v7150)
  t704 = extract<55:48>(v7150)
  t705 = extract<47:40>(v7150)
  t706 = extract<39:32>(v7150)
  t707 = extract<31:24>(v7150)
  t708 = extract<23:16>(v7150)
  t709 = extract<15:8>(v7150)
  t710 = extract<63:56>(v7163)
  t711 = extract<55:48>(v7163)
  t712 = extract<47:40>(v7163)
  t713 = extract<39:32>(v7163)
  t714 = extract<31:24>(v7163)
  t715 = extract<23:16>(v7163)
  t716 = extract<15:8>(v7163)
  t717 = extract<63:56>(v7176)
  t718 = extract<55:48>(v7176)
  t719 = extract<47:40>(v7176)
  t720 = extract<39:32>(v7176)
  t721 = extract<31:24>(v7176)
  t722 = extract<23:16>(v7176)
  t723 = extract<15:8>(v7176)
  t724 = (v7193 - v7195)
  t725 = extract<63:56>(v7255)
  t726 = extract<55:48>(v7255)
  t727 = extract<47:40>(v7255)
  t728 = extract<39:32>(v7255)
  t729 = extract<31:24>(v7255)
  t730 = extract<23:16>(v7255)
  t731 = extract<15:8>(v7255)
  t732 = extract<63:56>(v7285)
  t733 = extract<55:48>(v7285)
  t734 = extract<47:40>(v7285)
  t735 = extract<39:32>(v7285)
  t736 = extract<31:24>(v7285)
  t737 = extract<23:16>(v7285)
  t738 = extract<15:8>(v7285)
  t739 = extract<63:56>(v7189)
  t740 = extract<55:48>(v7189)
  t741 = extract<47:40>(v7189)
  t742 = extract<39:32>(v7189)
  t743 = extract<31:24>(v7189)
  t744 = extract<23:16>(v7189)
  t745 = extract<15:8>(v7189)
  t746 = extract<63:56>(v7333)
  t747 = extract<55:48>(v7333)
  t748 = extract<47:40>(v7333)
  t749 = extract<39:32>(v7333)
  t750 = extract<31:24>(v7333)
  t751 = extract<23:16>(v7333)
  t752 = extract<15:8>(v7333)
  t753 = extract<63:56>(v7422)
  t754 = extract<55:48>(v7422)
  t755 = extract<47:40>(v7422)
  t756 = extract<39:32>(v7422)
  t757 = extract<31:24>(v7422)
  t758 = extract<23:16>(v7422)
  t759 = extract<15:8>(v7422)
  t760 = extract<63:56>(v7513)
  t761 = extract<55:48>(v7513)
  t762 = extract<47:40>(v7513)
  t763 = extract<39:32>(v7513)
  t764 = extract<31:24>(v7513)
  t765 = extract<23:16>(v7513)
  t766 = extract<15:8>(v7513)
  t767 = (v7193 - v7546)
  t768 = (v7193 - v7562)
  t769 = (v7193 - v7581)
  t770 = extract<63:56>(v7193)
  t771 = extract<55:48>(v7193)
  t772 = extract<47:40>(v7193)
  t773 = extract<39:32>(v7193)
  t774 = extract<31:24>(v7193)
  t775 = extract<23:16>(v7193)
  t776 = extract<15:8>(v7193)
  t777 = (((v7585 == 1) ? 0x1 : 0x0) | (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0))
  t778 = zext<?>(v7666)
  t779 = extract<63:56>(v7763)
  t780 = extract<55:48>(v7763)
  t781 = extract<47:40>(v7763)
  t782 = extract<39:32>(v7763)
  t783 = extract<31:24>(v7763)
  t784 = extract<23:16>(v7763)
  t785 = extract<15:8>(v7763)
  t786 = extract<63:56>(v7846)
  t787 = extract<55:48>(v7846)
  t788 = extract<47:40>(v7846)
  t789 = extract<39:32>(v7846)
  t790 = extract<31:24>(v7846)
  t791 = extract<23:16>(v7846)
  t792 = extract<15:8>(v7846)
  t793 = extract<63:56>(v8078)
  t794 = extract<55:48>(v8078)
  t795 = extract<47:40>(v8078)
  t796 = extract<39:32>(v8078)
  t797 = extract<31:24>(v8078)
  t798 = extract<23:16>(v8078)
  t799 = extract<15:8>(v8078)
  t800 = extract<63:56>(v8097)
  t801 = extract<55:48>(v8097)
  t802 = extract<47:40>(v8097)
  t803 = extract<39:32>(v8097)
  t804 = extract<31:24>(v8097)
  t805 = extract<23:16>(v8097)
  t806 = extract<15:8>(v8097)
  t807 = (v8179 - v8186)
  t808 = (extract<31:0>(v8198) & extract<31:0>(v8126))
  t809 = extract<31:0>(v8403)
  t810 = (v8405 & extract<31:0>(v7579))
  t811 = extract<63:56>(v8409)
  t812 = extract<55:48>(v8409)
  t813 = extract<47:40>(v8409)
  t814 = extract<39:32>(v8409)
  t815 = extract<31:24>(v8408)
  t816 = extract<23:16>(v8408)
  t817 = extract<15:8>(v8408)
  t818 = extract<63:56>(v8212)
  t819 = extract<55:48>(v8212)
  t820 = extract<47:40>(v8212)
  t821 = extract<39:32>(v8212)
  t822 = extract<31:24>(v8212)
  t823 = extract<23:16>(v8212)
  t824 = extract<15:8>(v8212)
  t825 = extract<63:56>(v7045)
  t826 = extract<55:48>(v7045)
  t827 = extract<47:40>(v7045)
  t828 = extract<39:32>(v7045)
  t829 = extract<31:24>(v7045)
  t830 = extract<23:16>(v7045)
  t831 = extract<15:8>(v7045)
  t832 = extract<31:0>(v8886)
  t833 = ((((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8403))
  t834 = zext<?>(v8908)
  t835 = extract<63:56>(v8910)
  t836 = extract<55:48>(v8910)
  t837 = extract<47:40>(v8910)
  t838 = extract<39:32>(v8910)
  t839 = extract<31:24>(v8909)
  t840 = extract<23:16>(v8909)
  t841 = extract<15:8>(v8909)
  t842 = extract<63:56>(v8923)
  t843 = extract<55:48>(v8923)
  t844 = extract<47:40>(v8923)
  t845 = extract<39:32>(v8923)
  t846 = extract<31:24>(v8923)
  t847 = extract<23:16>(v8923)
  t848 = extract<15:8>(v8923)
  t849 = extract<31:0>(v9399)
  t850 = ((((~(v7206) & ~(v7210)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8403))
  t851 = zext<?>(v9431)
  t852 = extract<63:56>(v9433)
  t853 = extract<55:48>(v9433)
  t854 = extract<47:40>(v9433)
  t855 = extract<39:32>(v9433)
  t856 = extract<31:24>(v9432)
  t857 = extract<23:16>(v9432)
  t858 = extract<15:8>(v9432)
  t859 = extract<63:56>(v9506)
  t860 = extract<55:48>(v9506)
  t861 = extract<47:40>(v9506)
  t862 = extract<39:32>(v9506)
  t863 = extract<31:24>(v9506)
  t864 = extract<23:16>(v9506)
  t865 = extract<15:8>(v9506)
  t866 = (extract<31:0>(v9464) & extract<31:0>(v9399))
  t867 = extract<63:56>(v9677)
  t868 = extract<55:48>(v9677)
  t869 = extract<47:40>(v9677)
  t870 = extract<39:32>(v9677)
  t871 = extract<63:56>(v9741)
  t872 = extract<55:48>(v9741)
  t873 = extract<47:40>(v9741)
  t874 = extract<39:32>(v9741)
  t875 = extract<31:24>(v9741)
  t876 = extract<23:16>(v9741)
  t877 = extract<15:8>(v9741)
  t878 = extract<15:0>(v9760)
  t879 = zext<?>(v9762)
  t880 = (v9763 >> 0x1)
  t881 = (v9783 & 0xffff8000)
  t882 = (v9791 | v9766)
  t883 = (extract<31:0>(v9760) << 0x1f)
  t884 = extract<31:0>(v9844)
  t885 = (v9852 & 0xa0372f75)
  t886 = (v9799 >> 0x1)
  t887 = extract<31:0>((v9915 + v9907))
  t888 = (v9914 & extract<31:0>(v9907))
  t889 = (v9922 - v9925)
  t890 = (v9977 - v9970)
  t891 = (v9933 + zext<?>(v10000))
  t892 = (v9977 - v9984)
  t893 = extract<63:56>(v9621)
  t894 = extract<55:48>(v9621)
  t895 = extract<47:40>(v9621)
  t896 = extract<39:32>(v9621)
  t897 = extract<31:24>(v9621)
  t898 = extract<23:16>(v9621)
  t899 = extract<15:8>(v9621)
  t900 = extract<63:56>(v9897)
  t901 = extract<55:48>(v9897)
  t902 = extract<47:40>(v9897)
  t903 = extract<39:32>(v9897)
  t904 = extract<31:24>(v9897)
  t905 = extract<23:16>(v9897)
  t906 = extract<15:8>(v9897)
  t907 = extract<63:56>(v9960)
  t908 = extract<55:48>(v9960)
  t909 = extract<47:40>(v9960)
  t910 = extract<39:32>(v9960)
  t911 = extract<31:24>(v9960)
  t912 = extract<23:16>(v9960)
  t913 = extract<15:8>(v9960)
  t914 = (v10006 - zext<?>(v10026))
  t915 = extract<63:56>(v10082)
  t916 = extract<55:48>(v10082)
  t917 = extract<47:40>(v10082)
  t918 = extract<39:32>(v10082)
  t919 = extract<31:24>(v10082)
  t920 = extract<23:16>(v10082)
  t921 = extract<15:8>(v10082)
  t922 = extract<31:0>((v10017 + (v10074 * 0x2)))
  t923 = (v10095 & 0x68dee1f7)
  t924 = (v9991 - v10106)
  t925 = (v10073 + zext<?>(v10110))
  t926 = (v9991 - v10125)
  t927 = (v10116 - (v10098 + zext<?>(v10134)))
  t928 = (v10140 + 0x346f70fb)
  t929 = extract<63:56>(v10185)
  t930 = extract<55:48>(v10185)
  t931 = extract<47:40>(v10185)
  t932 = extract<39:32>(v10185)
  t933 = extract<31:24>(v10185)
  t934 = extract<23:16>(v10185)
  t935 = extract<15:8>(v10185)
  t936 = extract<63:56>(v10218)
  t937 = extract<55:48>(v10218)
  t938 = extract<47:40>(v10218)
  t939 = extract<39:32>(v10218)
  t940 = extract<31:24>(v10218)
  t941 = extract<23:16>(v10218)
  t942 = extract<15:8>(v10218)
  t943 = extract<63:56>(v10253)
  t944 = extract<55:48>(v10253)
  t945 = extract<47:40>(v10253)
  t946 = extract<39:32>(v10253)
  t947 = extract<31:24>(v10253)
  t948 = extract<23:16>(v10253)
  t949 = extract<15:8>(v10253)
  t950 = extract<63:56>(v10326)
  t951 = extract<55:48>(v10326)
  t952 = extract<47:40>(v10326)
  t953 = extract<39:32>(v10326)
  t954 = extract<31:24>(v10326)
  t955 = extract<23:16>(v10326)
  t956 = extract<15:8>(v10326)
  t957 = extract<63:56>(v10418)
  t958 = extract<55:48>(v10418)
  t959 = extract<47:40>(v10418)
  t960 = extract<39:32>(v10418)
  t961 = extract<31:24>(v10418)
  t962 = extract<23:16>(v10418)
  t963 = extract<15:8>(v10418)
  t964 = extract<63:56>(v10459)
  t965 = extract<55:48>(v10459)
  t966 = extract<47:40>(v10459)
  t967 = extract<39:32>(v10459)
  t968 = extract<31:24>(v10459)
  t969 = extract<23:16>(v10459)
  t970 = extract<15:8>(v10459)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14222ec2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d48985: mov rbp, rsp
    rbp = v2783;

    // 0x141d4898f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d48997: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d489a3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d489ac: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141d489b4: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d489bc: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141d489d8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141d489e7: mov rax, rdx
    rax = v2846;

    // 0x141d48a0a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141d48a1d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141d48a29: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141d48a35: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x141d48a92: mov r8, r9
    r8 = v2869;

    // 0x141d48b00: mov r8, rcx
    r8 = v2871;

    // 0x141d48b03: sub r8, r11
    r8 = t1;

    // 0x141d48b5e: sub rdx, r11
    rdx = t2;

    // 0x141d48b61: mov r13, r11
    r13 = v2844;

    // 0x141d48b6b: add rdx, rdi
    rdx = t3;

    // 0x141d48b73: mov r11, r8
    r11 = v3193;

    // 0x141d48b7a: sub rdx, r11
    rdx = v3306;

    // 0x141d48b87: add rax, rdx
    rax = t4;

    // 0x141d48bcc: add r8, r9
    r8 = v3412;

    // 0x141d48bf0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2940;

    // 0x141d48bf4: mov r9, r10
    r9 = v3455;

    // 0x141d48bf7: xor r9, r8
    r9 = t5;

    // 0x141d48bfa: imul r9, r8
    r9 = t6;

    // 0x141d48bfe: mov rcx, r9
    rcx = v3466;

    // 0x141d48c01: shr rcx, 0x3c
    rcx = t7;

    // 0x141d48c05: mov rdx, r9
    rdx = v3466;

    // 0x141d48c08: shr rdx, 0x20
    rdx = t8;

    // 0x141d48c0c: shr rdx, cl
    rdx = t9;

    // 0x141d48c13: add rbx, rsi
    rbx = v3277;

    // 0x141d48c1d: xor rdx, r9
    rdx = t10;

    // 0x141d48c20: imul rdx, r8
    rdx = t11;

    // 0x141d48c2e: mov rdi, r10
    rdi = v3455;

    // 0x141d48c31: mov rbx, r10
    rbx = v3455;

    // 0x141d48c34: xor rdi, rsi
    rdi = t12;

    // 0x141d48c37: imul rdi, rsi
    rdi = t13;

    // 0x141d48c3b: mov rcx, rdi
    rcx = v3542;

    // 0x141d48c3e: shr rcx, 0x3c
    rcx = t14;

    // 0x141d48c42: mov r8, rdi
    r8 = v3542;

    // 0x141d48c45: shr r8, 0x20
    r8 = t15;

    // 0x141d48c49: shr r8, cl
    r8 = t16;

    // 0x141d48c4c: xor r8, rdi
    r8 = t17;

    // 0x141d48c4f: imul r8, rsi
    r8 = t18;

    // 0x141d48c53: xor r8, rdx
    r8 = t19;

    // 0x141d48c60: xor r10, r9
    r10 = t20;

    // 0x141d48c63: imul r10, r9
    r10 = t21;

    // 0x141d48c67: mov rcx, r10
    rcx = v3598;

    // 0x141d48c6a: shr rcx, 0x3c
    rcx = t22;

    // 0x141d48c6e: mov rdi, r10
    rdi = v3598;

    // 0x141d48c71: shr rdi, 0x20
    rdi = t23;

    // 0x141d48c75: shr rdi, cl
    rdi = t24;

    // 0x141d48c82: add rsi, r8
    rsi = t25;

    // 0x141d48c85: xor rdi, r10
    rdi = t26;

    // 0x141d48c88: imul rdi, r9
    rdi = t27;

    // 0x141d48c8c: xor rdi, rdx
    rdi = t28;

    // 0x141d48c99: mov r9, rbx
    r9 = v3533;

    // 0x141d48c9c: xor r9, r8
    r9 = t29;

    // 0x141d48c9f: imul r9, r8
    r9 = t30;

    // 0x141d48ca3: mov rcx, r9
    rcx = v3666;

    // 0x141d48ca6: shr rcx, 0x3c
    rcx = t31;

    // 0x141d48caa: mov r10, r9
    r10 = v3666;

    // 0x141d48cad: shr r10, 0x20
    r10 = t32;

    // 0x141d48cb1: shr r10, cl
    r10 = t33;

    // 0x141d48cbe: xor rcx, rdi
    rcx = t34;

    // 0x141d48cc1: xor r10, r9
    r10 = t35;

    // 0x141d48cc4: imul r10, r8
    r10 = t36;

    // 0x141d48cc8: xor r10, rdx
    r10 = t37;

    // 0x141d48cd5: xor r8, r10
    r8 = t38;

    // 0x141d48cd8: add r11, r13
    r11 = v3293;

    // 0x141d48ce9: or r8, rcx
    r8 = t39;

    // 0x141d48cec: sete dil
    rdi = t40;

    // 0x141d48cfa: mov r9, rbx
    r9 = v3533;

    // 0x141d48cfd: xor r9, r8
    r9 = t41;

    // 0x141d48d00: imul r9, r8
    r9 = t42;

    // 0x141d48d04: mov rcx, r9
    rcx = v3792;

    // 0x141d48d07: shr rcx, 0x3c
    rcx = t43;

    // 0x141d48d0b: mov r10, r9
    r10 = v3792;

    // 0x141d48d0e: shr r10, 0x20
    r10 = t44;

    // 0x141d48d12: shr r10, cl
    r10 = t45;

    // 0x141d48d15: xor r10, r9
    r10 = t46;

    // 0x141d48d18: imul r10, r8
    r10 = t47;

    // 0x141d48d1c: xor r10, rdx
    r10 = t48;

    // 0x141d48d31: sete cl
    rcx = t49;

    // 0x141d48d34: and ecx, edi
    rcx = t50;

    // 0x141d48d36: imul rcx, rsi
    rcx = t51;

    // 0x141d48d3a: mov rbx, rcx
    rbx = v3861;

    // 0x141d48d47: mov r10, qword ptr [rbp - 0x30]
    r10 = v2927;

    // 0x141d48d4b: mov rdx, r10
    rdx = v3869;

    // 0x141d48d4e: xor rdx, rdi
    rdx = v3867;

    // 0x141d48d55: mov rcx, rdx
    rcx = v3880;

    // 0x141d48d5c: mov rsi, rdx
    rsi = v3880;

    // 0x141d48d73: mov r9, r10
    r9 = v3869;

    // 0x141d48d76: xor r9, r8
    r9 = v3916;

    // 0x141d48d7d: mov rcx, r9
    rcx = v3927;

    // 0x141d48d84: mov rdx, r9
    rdx = v3927;

    // 0x141d48da6: mov r8, r10
    r8 = v3869;

    // 0x141d48da9: mov r11, r10
    r11 = v3869;

    // 0x141d48dac: xor r8, rdi
    r8 = v3978;

    // 0x141d48db3: mov rcx, r8
    rcx = v3991;

    // 0x141d48dba: mov r9, r8
    r9 = v3991;

    // 0x141d48de8: mov r14, qword ptr [rbp - 0x20]
    r14 = v2848;

    // 0x141d48e03: mov r10, rbx
    r10 = v3865;

    // 0x141d48e0d: sub rsi, rbx
    rsi = t52;

    // 0x141d48e10: add rsi, 0x126
    rsi = t53;

    // 0x141d48e17: imul rsi, rax
    rsi = v4101;

    // 0x141d48e1e: sete bl
    rbx = t54;

    // 0x141d48e2b: mov r8, r11
    r8 = v3982;

    // 0x141d48e2e: xor r8, rdi
    r8 = v4122;

    // 0x141d48e35: mov rcx, r8
    rcx = v4133;

    // 0x141d48e3c: mov r9, r8
    r9 = v4133;

    // 0x141d48e65: mov r9, rax
    r9 = v4204;

    // 0x141d48e72: mov r8, r11
    r8 = v3982;

    // 0x141d48e75: xor r8, rdi
    r8 = v4208;

    // 0x141d48e7c: mov rcx, r8
    rcx = v4219;

    // 0x141d48e87: mov r11, r8
    r11 = v4219;

    // 0x141d48eb0: add rsi, r10
    rsi = t55;

    // 0x141d48eb3: mov rax, r11
    rax = v4290;

    // 0x141d48eb6: sub rax, rsi
    rax = t56;

    // 0x141d48ec3: add r12, rax
    r12 = t57;

    // 0x141d48eca: add r12, rsi
    r12 = v4308;

    // 0x141d48ed7: mov r9, qword ptr [rbp - 0x28]
    r9 = v2953;

    // 0x141d48edb: mov rsi, r9
    rsi = v4350;

    // 0x141d48ee5: mov rcx, rsi
    rcx = v4361;

    // 0x141d48eec: mov rax, rsi
    rax = v4361;

    // 0x141d48f00: mov r8, r9
    r8 = v4350;

    // 0x141d48f03: mov r15, r9
    r15 = v4350;

    // 0x141d48f0d: mov rcx, r8
    rcx = v4403;

    // 0x141d48f14: mov r10, r8
    r10 = v4403;

    // 0x141d48f46: mov rdi, r9
    rdi = v4350;

    // 0x141d48f50: mov rcx, rdi
    rcx = v4481;

    // 0x141d48f57: mov r8, rdi
    r8 = v4481;

    // 0x141d48f8c: sub r11, r12
    r11 = t58;

    // 0x141d48faa: mov rdi, r15
    rdi = v4394;

    // 0x141d48fb4: mov rcx, rdi
    rcx = v4595;

    // 0x141d48fbb: mov r8, rdi
    r8 = v4595;

    // 0x141d48fed: mov rbx, rsi
    rbx = v4665;

    // 0x141d48ffe: mov rdi, r15
    rdi = v4394;

    // 0x141d49008: mov rcx, rdi
    rcx = v4696;

    // 0x141d4900f: mov rdx, rdi
    rdx = v4696;

    // 0x141d49023: sub rdx, r12
    rdx = t59;

    // 0x141d49026: sub rdx, r11
    rdx = v4743;

    // 0x141d49037: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2831;

    // 0x141d4903b: mov rsi, rdi
    rsi = v4772;

    // 0x141d4903e: xor rsi, rax
    rsi = t60;

    // 0x141d49041: imul rsi, rax
    rsi = t61;

    // 0x141d49045: mov rcx, rsi
    rcx = v4783;

    // 0x141d49048: shr rcx, 0x3c
    rcx = t62;

    // 0x141d4904c: mov r8, rsi
    r8 = v4783;

    // 0x141d4904f: shr r8, 0x20
    r8 = t63;

    // 0x141d49053: shr r8, cl
    r8 = t64;

    // 0x141d49060: add r9, rdx
    r9 = t65;

    // 0x141d49063: xor r8, rsi
    r8 = t66;

    // 0x141d49066: imul r8, rax
    r8 = t67;

    // 0x141d49074: mov rsi, rdi
    rsi = v4772;

    // 0x141d49077: xor rsi, rdx
    rsi = t68;

    // 0x141d4907a: imul rsi, rdx
    rsi = t69;

    // 0x141d4907e: mov rcx, rsi
    rcx = v4844;

    // 0x141d49081: shr rcx, 0x3c
    rcx = t70;

    // 0x141d49085: mov rax, rsi
    rax = v4844;

    // 0x141d49088: shr rax, 0x20
    rax = t71;

    // 0x141d4908c: shr rax, cl
    rax = t72;

    // 0x141d4908f: xor rax, rsi
    rax = t73;

    // 0x141d49092: imul rax, rdx
    rax = t74;

    // 0x141d49096: xor rax, r8
    rax = t75;

    // 0x141d490a3: mov rsi, rdi
    rsi = v4772;

    // 0x141d490a6: xor rsi, rdx
    rsi = t76;

    // 0x141d490a9: imul rsi, rdx
    rsi = t77;

    // 0x141d490ad: mov rcx, rsi
    rcx = v4902;

    // 0x141d490b0: shr rcx, 0x3c
    rcx = t78;

    // 0x141d490b4: mov r10, rsi
    r10 = v4902;

    // 0x141d490b7: shr r10, 0x20
    r10 = t79;

    // 0x141d490bb: shr r10, cl
    r10 = t80;

    // 0x141d490c8: xor rcx, rax
    rcx = t81;

    // 0x141d490cb: xor r10, rsi
    r10 = t82;

    // 0x141d490ce: imul r10, rdx
    r10 = t83;

    // 0x141d490d2: xor r10, r8
    r10 = t84;

    // 0x141d490df: xor rax, r10
    rax = t85;

    // 0x141d490e2: or rax, rcx
    rax = t86;

    // 0x141d490ef: mov rsi, rdi
    rsi = v4772;

    // 0x141d490f2: mov r13, rdi
    r13 = v4772;

    // 0x141d490f5: xor rsi, rdx
    rsi = t87;

    // 0x141d490f8: imul rsi, rdx
    rsi = t88;

    // 0x141d490fc: mov rcx, rsi
    rcx = v4987;

    // 0x141d490ff: shr rcx, 0x3c
    rcx = t89;

    // 0x141d49103: mov r10, rsi
    r10 = v4987;

    // 0x141d49106: shr r10, 0x20
    r10 = t90;

    // 0x141d4910a: shr r10, cl
    r10 = t91;

    // 0x141d4910d: xor r10, rsi
    r10 = t92;

    // 0x141d49110: imul r10, rdx
    r10 = t93;

    // 0x141d49114: xor r10, r8
    r10 = t94;

    // 0x141d49121: xor rcx, r10
    rcx = t95;

    // 0x141d49128: mov r15, qword ptr [rbp - 0x60]
    r15 = v2867;

    // 0x141d49136: add rsi, r12
    rsi = v4340;

    // 0x141d49143: sub rdi, rsi
    rdi = t96;

    // 0x141d49154: or rcx, rax
    rcx = t97;

    // 0x141d49157: sete r10b
    r10 = t98;

    // 0x141d49165: mov rdx, r13
    rdx = v4978;

    // 0x141d49168: xor rdx, r11
    rdx = t99;

    // 0x141d4916b: imul rdx, r11
    rdx = t100;

    // 0x141d4916f: mov rcx, rdx
    rcx = v5122;

    // 0x141d49172: shr rcx, 0x3c
    rcx = t101;

    // 0x141d49176: mov rax, rdx
    rax = v5122;

    // 0x141d49179: shr rax, 0x20
    rax = t102;

    // 0x141d4917d: shr rax, cl
    rax = t103;

    // 0x141d49180: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3416;

    // 0x141d49187: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3731;

    // 0x141d4918b: mov r13, qword ptr [rbp - 0x78]
    r13 = v3750;

    // 0x141d49197: xor rax, rdx
    rax = t104;

    // 0x141d4919a: imul rax, r11
    rax = t105;

    // 0x141d4919e: xor rax, r8
    rax = t106;

    // 0x141d491a1: sub rax, r12
    rax = t107;

    // 0x141d491a4: sub rax, qword ptr [rbp - 0x50]
    rax = v5193;

    // 0x141d491a8: sub rax, r9
    rax = v5201;

    // 0x141d491ab: sub rax, rdi
    rax = v5209;

    // 0x141d491b8: add rdx, rax
    rdx = t108;

    // 0x141d491bb: add rsi, qword ptr [rbp - 0x48]
    rsi = t109;

    // 0x141d491bf: add rsi, rdi
    rsi = v5235;

    // 0x141d491cc: add r13, rsi
    r13 = t110;

    // 0x141d491d3: add r13, rdx
    r13 = v5253;

    // 0x141d491e3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2869;

    // 0x141d491e7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2818;

    // 0x141d491ee: sub rdx, rsi
    rdx = t111;

    // 0x141d491f1: add rdx, rax
    rdx = t112;

    // 0x141d491fe: add rax, rdx
    rax = t113;

    // 0x141d49201: or r10, qword ptr [rbp - 0x58]
    r10 = v5078;

    // 0x141d49205: mov rcx, qword ptr [rbp - 8]
    rcx = v4665;

    // 0x141d49209: or rcx, qword ptr [rbp - 0x68]
    rcx = v4558;

    // 0x141d49211: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2844;

    // 0x141d49218: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2953;

    // 0x141d4921c: sub rdi, rdx
    rdi = t114;

    // 0x141d49223: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3077;

    // 0x141d49227: sub rcx, rdx
    rcx = t115;

    // 0x141d4922a: add rdx, rdi
    rdx = v5339;

    // 0x141d4922d: sub rcx, rdi
    rcx = v5357;

    // 0x141d49234: add rcx, rdx
    rcx = v5365;

    // 0x141d4923b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2940;

    // 0x141d4923f: movzx edx, r8w
    rdx = t116;

    // 0x141d49243: shr edx, 1
    rdx = t117;

    // 0x141d49245: mov rdi, r8
    rdi = v5404;

    // 0x141d49248: shr rdi, 0x20
    rdi = t118;

    // 0x141d4924c: shld edi, r8d, 0x1f
    rdi = t119;

    // 0x141d49251: and edi, 0xffff8000
    rdi = t120;

    // 0x141d49257: or edi, edx
    rdi = t121;

    // 0x141d49259: shl r8d, 0x1f
    r8 = t122;

    // 0x141d4925d: mov rdx, rdi
    rdx = v5444;

    // 0x141d49260: shl rdx, 0x20
    rdx = t123;

    // 0x141d49264: or r8, rdx
    r8 = t124;

    // 0x141d49267: mov rcx, rsi
    rcx = v5284;

    // 0x141d4926a: lea rdx, [r8 + rsi]
    rdx = t125;

    // 0x141d4926e: and r8, rsi
    r8 = t126;

    // 0x141d49271: mov rsi, rdx
    rsi = v5477;

    // 0x141d49274: sub rdx, r8
    rdx = t127;

    // 0x141d49277: mov r11d, edx
    r11 = t128;

    // 0x141d4927a: and r11d, 0xa0372f75
    r11 = t129;

    // 0x141d49281: add r11, r11
    r11 = t130;

    // 0x141d49284: mov rbx, rdx
    rbx = v5488;

    // 0x141d49291: add rdx, r8
    rdx = t131;

    // 0x141d49294: mov r9, rdx
    r9 = v5519;

    // 0x141d49297: sub rdx, r11
    rdx = t132;

    // 0x141d4929e: add rax, rcx
    rax = v5475;

    // 0x141d492a1: mov r14, rcx
    r14 = v5475;

    // 0x141d492a4: shr rcx, 0x21
    rcx = t133;

    // 0x141d492a8: shr edi, 1
    rdi = t134;

    // 0x141d492aa: lea r11d, [rdi + rcx]
    r11 = t135;

    // 0x141d492ae: and edi, ecx
    rdi = t136;

    // 0x141d492b0: sub r11d, edi
    r11 = t137;

    // 0x141d492b3: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2910;

    // 0x141d492ba: mov rdi, r8
    rdi = v5586;

    // 0x141d492bd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2831;

    // 0x141d492c1: sub rdi, rcx
    rdi = t138;

    // 0x141d492c8: add rdi, rcx
    rdi = v5590;

    // 0x141d492d5: and r14, r15
    r14 = t139;

    // 0x141d492d8: and rsi, r15
    rsi = t140;

    // 0x141d492db: and rbx, r15
    rbx = t141;

    // 0x141d492de: and r9, r15
    r9 = t142;

    // 0x141d492e4: adc r11d, 0
    r11 = t143;

    // 0x141d492e8: mov r14, rbx
    r14 = v5628;

    // 0x141d492eb: shr r14, 0x20
    r14 = t144;

    // 0x141d492fc: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3499;

    // 0x141d49307: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141d49319: sbb r11d, 0
    r11 = t145;

    // 0x141d4931d: mov rax, qword ptr [rbp - 0x18]
    rax = v5385;

    // 0x141d49329: lea eax, [r14 + r11*2]
    rax = t146;

    // 0x141d4932d: and eax, 0x68dee1f7
    rax = t147;

    // 0x141d4933f: adc r11d, 0
    r11 = t148;

    // 0x141d49343: and rdx, r15
    rdx = t149;

    // 0x141d49349: sbb r11d, eax
    r11 = t150;

    // 0x141d4934c: add r11d, 0x346f70fb
    r11 = t151;

    // 0x141d49353: shl r11, 0x21
    r11 = t152;

    // 0x141d49357: sub rdx, r8
    rdx = t153;

    // 0x141d4935a: add rdx, r11
    rdx = t154;

    // 0x141d49361: add rdx, r8
    rdx = v5586;

    // 0x141d4936c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2927;

    // 0x141d49370: sub r8, rdx
    r8 = v5586;

    // 0x141d49377: add r8, rdx
    r8 = v5848;

    // 0x141d49382: mov rax, rcx
    rax = v5590;

    // 0x141d49385: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2940;

    // 0x141d49389: sub rax, rcx
    rax = t155;

    // 0x141d49390: add rax, rcx
    rax = v5883;

    // 0x141d493a5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2848;

    // 0x141d493c9: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4060;

    // 0x141d493d0: mov r9, qword ptr [rbp - 0x88]
    r9 = v4261;

    // 0x141d493d7: or r8, r9
    r8 = v5955;

    // 0x141d493da: imul rdx, r8
    rdx = v5937;

    // 0x141d493e9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x141d493ed: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2869;

    // 0x141d49404: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3865;

    // 0x141d4940b: sub rax, rdi
    rax = t156;

    // 0x141d49418: add rdx, rax
    rdx = t157;

    // 0x141d4941b: imul rdx, r8
    rdx = v6030;

    // 0x141d4941f: add rdi, rsi
    rdi = t158;

    // 0x141d49422: add rdi, rdx
    rdi = t159;

    // 0x141d4942f: lea rdx, [rax + rdi]
    rdx = t160;

    // 0x141d49433: add rdx, 0xb5bbf
    rdx = t161;

    // 0x141d4945a: add rsi, rdx
    rsi = v6095;

    // 0x141d4946f: mov rsi, r8
    rsi = v5959;

    // 0x141d49472: imul rax, r8
    rax = v6122;

    // 0x141d49480: imul rsi, rdx
    rsi = v6130;

    // 0x141d49496: sub rsi, rdx
    rsi = v6132;

    // 0x141d49499: mov rdi, rsi
    rdi = v6150;

    // 0x141d494b0: add rax, rdx
    rax = v6174;

    // 0x141d494b3: add rax, rsi
    rax = v6182;

    // 0x141d494c3: add rdx, r13
    rdx = t162;

    // 0x141d494cd: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6062;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6103;

    // 0x14038d65a: mov rsp, r12
    rsp = v5682;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t163;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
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

    // 0x14038d675: add rsp, rax
    rsp = t174;

    // 0x14038d691: mov r12, rsp
    r12 = v7036;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t175;

    // 0x14038d698: sub rsp, 8
    rsp = t176;

    // 0x140061e33: mov rax, qword ptr [r12]
    rax = v5265;

    // 0x140061e41: add rcx, rax
    rcx = t177;

    // 0x140061e52: add rdx, rax
    rdx = t178;

    // 0x140061e5d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t179;

    // 0x140061e6f: add rax, rcx
    rax = t180;

    // 0x141d48984: push rbp
    rsp = t181;

    // 0x141d48985: mov rbp, rsp
    rbp = v7128;

    // 0x141d48988: sub rsp, 0xd0
    rsp = t182;

    // 0x141d4898f: mov rax, qword ptr [r12]
    rax = v7068;

    // 0x141d48997: mov rax, qword ptr [r12 + 8]
    rax = v5541;

    // 0x141d489a3: mov rax, qword ptr [r12 + 0x30]
    rax = v5604;

    // 0x141d489ac: mov r11, qword ptr [r12 + 0x88]
    r11 = v5726;

    // 0x141d489bc: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v7089;

    // 0x141d489d4: seta r14b
    r14 = t183;

    // 0x141d489e0: lea rcx, [rbp - 0xd0]
    rcx = t184;

    // 0x141d489e7: mov rax, rdx
    rax = v7191;

    // 0x141d489ea: sub rax, rcx
    rax = t185;

    // 0x141d489f7: xor rsi, r10
    rsi = t186;

    // 0x141d489fa: add rsi, rax
    rsi = t187;

    // 0x141d48a07: add rdi, rsi
    rdi = t188;

    // 0x141d48a0a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v5829;

    // 0x141d48a19: imul rdi, r14
    rdi = t189;

    // 0x141d48a29: mov rsi, qword ptr [r12 + 0x170]
    rsi = v5897;

    // 0x141d48a4f: xor rsi, r10
    rsi = t190;

    // 0x141d48a5c: add rdi, rsi
    rdi = t191;

    // 0x141d48a69: xor rsi, r10
    rsi = t192;

    // 0x141d48a6c: lea r8, [rax + rsi]
    r8 = t193;

    // 0x141d48a7a: add r8, rbx
    r8 = t194;

    // 0x141d48a7d: imul r8, r14
    r8 = t195;

    // 0x141d48a8f: xor rdi, r10
    rdi = t196;

    // 0x141d48a92: mov r8, r9
    r8 = v7214;

    // 0x141d48a95: sub r8, rcx
    r8 = t197;

    // 0x141d48a98: add r8, rdi
    r8 = t198;

    // 0x141d48aa5: add rdi, r8
    rdi = t199;

    // 0x141d48aab: add rbx, rsi
    rbx = t200;

    // 0x141d48ab2: imul rdi, r14
    rdi = t201;

    // 0x141d48ac4: xor rsi, r10
    rsi = t202;

    // 0x141d48ac7: add rsi, rax
    rsi = t203;

    // 0x141d48ad4: add rax, rsi
    rax = t204;

    // 0x141d48ae1: xor rsi, r10
    rsi = t205;

    // 0x141d48af5: add rdi, rsi
    rdi = t206;

    // 0x141d48af8: imul rax, r14
    rax = t207;

    // 0x141d48b00: mov r8, rcx
    r8 = v7216;

    // 0x141d48b03: sub r8, r11
    r8 = t208;

    // 0x141d48b13: seta al
    rax = t209;

    // 0x141d48b29: seta r15b
    r15 = t210;

    // 0x141d48b3a: setb bl
    rbx = t211;

    // 0x141d48b47: xor rdi, r10
    rdi = t212;

    // 0x141d48b58: xor rsi, r10
    rsi = t213;

    // 0x141d48b5b: add rsi, rdx
    rsi = t214;

    // 0x141d48b5e: sub rdx, r11
    rdx = t215;

    // 0x141d48b61: mov r13, r11
    r13 = v7189;

    // 0x141d48b6b: add rdx, rdi
    rdx = t216;

    // 0x141d48b6e: or bl, al
    rbx = t217;

    // 0x141d48b70: movzx edi, bl
    rdi = t218;

    // 0x141d48b73: mov r11, r8
    r11 = v7538;

    // 0x141d48b76: imul r11, rdi
    r11 = t219;

    // 0x141d48b7a: sub rdx, r11
    rdx = t220;

    // 0x141d48b87: add rax, rdx
    rax = t221;

    // 0x141d48b94: xor rdx, r10
    rdx = t222;

    // 0x141d48ba1: xor r8, r10
    r8 = t223;

    // 0x141d48ba4: add r8, r9
    r8 = t224;

    // 0x141d48ba7: sub r8, rdx
    r8 = t225;

    // 0x141d48bb4: add r9, r8
    r9 = t226;

    // 0x141d48bc1: add r8, rdx
    r8 = t227;

    // 0x141d48bc8: imul r9, r14
    r9 = t228;

    // 0x141d48bcc: add r8, r9
    r8 = t229;

    // 0x141d48bd6: sub rcx, rsi
    rcx = t230;

    // 0x141d48be3: add rbx, rcx
    rbx = t231;

    // 0x141d48bf0: mov r10, qword ptr [rbp - 0x10]
    r10 = v7285;

    // 0x141d48bf4: mov r9, r10
    r9 = v7802;

    // 0x141d48bf7: xor r9, r8
    r9 = t232;

    // 0x141d48bfa: imul r9, r8
    r9 = t233;

    // 0x141d48bfe: mov rcx, r9
    rcx = v7813;

    // 0x141d48c01: shr rcx, 0x3c
    rcx = t234;

    // 0x141d48c05: mov rdx, r9
    rdx = v7813;

    // 0x141d48c08: shr rdx, 0x20
    rdx = t235;

    // 0x141d48c0c: shr rdx, cl
    rdx = t236;

    // 0x141d48c0f: imul rbx, rdi
    rbx = t237;

    // 0x141d48c13: add rbx, rsi
    rbx = t238;

    // 0x141d48c1d: xor rdx, r9
    rdx = t239;

    // 0x141d48c20: imul rdx, r8
    rdx = t240;

    // 0x141d48c2e: mov rdi, r10
    rdi = v7802;

    // 0x141d48c31: mov rbx, r10
    rbx = v7802;

    // 0x141d48c34: xor rdi, rsi
    rdi = t241;

    // 0x141d48c37: imul rdi, rsi
    rdi = t242;

    // 0x141d48c3b: mov rcx, rdi
    rcx = v7889;

    // 0x141d48c3e: shr rcx, 0x3c
    rcx = t243;

    // 0x141d48c42: mov r8, rdi
    r8 = v7889;

    // 0x141d48c45: shr r8, 0x20
    r8 = t244;

    // 0x141d48c49: shr r8, cl
    r8 = t245;

    // 0x141d48c4c: xor r8, rdi
    r8 = t246;

    // 0x141d48c4f: imul r8, rsi
    r8 = t247;

    // 0x141d48c53: xor r8, rdx
    r8 = t248;

    // 0x141d48c60: xor r10, r9
    r10 = t249;

    // 0x141d48c63: imul r10, r9
    r10 = t250;

    // 0x141d48c67: mov rcx, r10
    rcx = v7945;

    // 0x141d48c6a: shr rcx, 0x3c
    rcx = t251;

    // 0x141d48c6e: mov rdi, r10
    rdi = v7945;

    // 0x141d48c71: shr rdi, 0x20
    rdi = t252;

    // 0x141d48c75: shr rdi, cl
    rdi = t253;

    // 0x141d48c82: add rsi, r8
    rsi = t254;

    // 0x141d48c85: xor rdi, r10
    rdi = t255;

    // 0x141d48c88: imul rdi, r9
    rdi = t256;

    // 0x141d48c8c: xor rdi, rdx
    rdi = t257;

    // 0x141d48c99: mov r9, rbx
    r9 = v7880;

    // 0x141d48c9c: xor r9, r8
    r9 = t258;

    // 0x141d48c9f: imul r9, r8
    r9 = t259;

    // 0x141d48ca3: mov rcx, r9
    rcx = v8013;

    // 0x141d48ca6: shr rcx, 0x3c
    rcx = t260;

    // 0x141d48caa: mov r10, r9
    r10 = v8013;

    // 0x141d48cad: shr r10, 0x20
    r10 = t261;

    // 0x141d48cb1: shr r10, cl
    r10 = t262;

    // 0x141d48cbe: xor rcx, rdi
    rcx = t263;

    // 0x141d48cc1: xor r10, r9
    r10 = t264;

    // 0x141d48cc4: imul r10, r8
    r10 = t265;

    // 0x141d48cc8: xor r10, rdx
    r10 = t266;

    // 0x141d48cd5: xor r8, r10
    r8 = t267;

    // 0x141d48cd8: add r11, r13
    r11 = t268;

    // 0x141d48cdf: imul rax, r14
    rax = t269;

    // 0x141d48ce9: or r8, rcx
    r8 = t270;

    // 0x141d48cec: sete dil
    rdi = t271;

    // 0x141d48cfa: mov r9, rbx
    r9 = v7880;

    // 0x141d48cfd: xor r9, r8
    r9 = t272;

    // 0x141d48d00: imul r9, r8
    r9 = t273;

    // 0x141d48d04: mov rcx, r9
    rcx = v8139;

    // 0x141d48d07: shr rcx, 0x3c
    rcx = t274;

    // 0x141d48d0b: mov r10, r9
    r10 = v8139;

    // 0x141d48d0e: shr r10, 0x20
    r10 = t275;

    // 0x141d48d12: shr r10, cl
    r10 = t276;

    // 0x141d48d15: xor r10, r9
    r10 = t277;

    // 0x141d48d18: imul r10, r8
    r10 = t278;

    // 0x141d48d1c: xor r10, rdx
    r10 = t279;

    // 0x141d48d31: sete cl
    rcx = t280;

    // 0x141d48d34: and ecx, edi
    rcx = t281;

    // 0x141d48d36: imul rcx, rsi
    rcx = t282;

    // 0x141d48d3a: mov rbx, rcx
    rbx = v8208;

    // 0x141d48d47: mov r10, qword ptr [rbp - 0x30]
    r10 = v7272;

    // 0x141d48d4b: mov rdx, r10
    rdx = v8216;

    // 0x141d48d4e: xor rdx, rdi
    rdx = v8214;

    // 0x141d48d55: mov rcx, rdx
    rcx = v8227;

    // 0x141d48d5c: mov rsi, rdx
    rsi = v8227;

    // 0x141d48d73: mov r9, r10
    r9 = v8216;

    // 0x141d48d76: xor r9, r8
    r9 = v8263;

    // 0x141d48d7d: mov rcx, r9
    rcx = v8274;

    // 0x141d48d84: mov rdx, r9
    rdx = v8274;

    // 0x141d48da6: mov r8, r10
    r8 = v8216;

    // 0x141d48da9: mov r11, r10
    r11 = v8216;

    // 0x141d48dac: xor r8, rdi
    r8 = v8325;

    // 0x141d48db3: mov rcx, r8
    rcx = v8338;

    // 0x141d48dba: mov r9, r8
    r9 = v8338;

    // 0x141d48de8: mov r14, qword ptr [rbp - 0x20]
    r14 = v7193;

    // 0x141d48dec: mov eax, r14d
    rax = t283;

    // 0x141d48def: and eax, r15d
    rax = t284;

    // 0x141d48e03: mov r10, rbx
    r10 = v8212;

    // 0x141d48e0d: sub rsi, rbx
    rsi = t285;

    // 0x141d48e10: add rsi, 0x126
    rsi = t286;

    // 0x141d48e17: imul rsi, rax
    rsi = t287;

    // 0x141d48e1e: sete bl
    rbx = t288;

    // 0x141d48e2b: mov r8, r11
    r8 = v8329;

    // 0x141d48e2e: xor r8, rdi
    r8 = v8471;

    // 0x141d48e35: mov rcx, r8
    rcx = v8482;

    // 0x141d48e3c: mov r9, r8
    r9 = v8482;

    // 0x141d48e65: mov r9, rax
    r9 = v8553;

    // 0x141d48e72: mov r8, r11
    r8 = v8329;

    // 0x141d48e75: xor r8, rdi
    r8 = v8557;

    // 0x141d48e7c: mov rcx, r8
    rcx = v8568;

    // 0x141d48e87: mov r11, r8
    r11 = v8568;

    // 0x141d48eb0: add rsi, r10
    rsi = t289;

    // 0x141d48eb3: mov rax, r11
    rax = v8639;

    // 0x141d48eb6: sub rax, rsi
    rax = t290;

    // 0x141d48ec3: add r12, rax
    r12 = t291;

    // 0x141d48eca: add r12, rsi
    r12 = v8657;

    // 0x141d48ed7: mov r9, qword ptr [rbp - 0x28]
    r9 = v7298;

    // 0x141d48edb: mov rsi, r9
    rsi = v8699;

    // 0x141d48ede: xor rsi, rdx
    rsi = v8697;

    // 0x141d48ee5: mov rcx, rsi
    rcx = v8710;

    // 0x141d48eec: mov rax, rsi
    rax = v8710;

    // 0x141d48f00: mov r8, r9
    r8 = v8699;

    // 0x141d48f03: mov r15, r9
    r15 = v8699;

    // 0x141d48f06: xor r8, rdi
    r8 = v8739;

    // 0x141d48f0d: mov rcx, r8
    rcx = v8752;

    // 0x141d48f14: mov r10, r8
    r10 = v8752;

    // 0x141d48f46: mov rdi, r9
    rdi = v8699;

    // 0x141d48f49: xor rdi, rsi
    rdi = v8819;

    // 0x141d48f50: mov rcx, rdi
    rcx = v8830;

    // 0x141d48f57: mov r8, rdi
    r8 = v8830;

    // 0x141d48f78: mov r9b, byte ptr [rbp - 8]
    r9 = t292;

    // 0x141d48f7c: mov ebx, r9d
    rbx = t293;

    // 0x141d48f7f: and bl, r14b
    rbx = t294;

    // 0x141d48f8c: sub r11, r12
    r11 = t295;

    // 0x141d48f8f: movzx esi, bl
    rsi = t296;

    // 0x141d48f96: imul r11, rsi
    r11 = t297;

    // 0x141d48faa: mov rdi, r15
    rdi = v8743;

    // 0x141d48fad: xor rdi, rsi
    rdi = v8936;

    // 0x141d48fb4: mov rcx, rdi
    rcx = v8947;

    // 0x141d48fbb: mov r8, rdi
    r8 = v8947;

    // 0x141d48fed: mov rbx, rsi
    rbx = v9017;

    // 0x141d48ffe: mov rdi, r15
    rdi = v8743;

    // 0x141d49001: xor rdi, rsi
    rdi = v9037;

    // 0x141d49008: mov rcx, rdi
    rcx = v9048;

    // 0x141d4900f: mov rdx, rdi
    rdx = v9048;

    // 0x141d49023: sub rdx, r12
    rdx = t298;

    // 0x141d49026: sub rdx, r11
    rdx = t299;

    // 0x141d49037: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7176;

    // 0x141d4903b: mov rsi, rdi
    rsi = v9124;

    // 0x141d4903e: xor rsi, rax
    rsi = t300;

    // 0x141d49041: imul rsi, rax
    rsi = t301;

    // 0x141d49045: mov rcx, rsi
    rcx = v9135;

    // 0x141d49048: shr rcx, 0x3c
    rcx = t302;

    // 0x141d4904c: mov r8, rsi
    r8 = v9135;

    // 0x141d4904f: shr r8, 0x20
    r8 = t303;

    // 0x141d49053: shr r8, cl
    r8 = t304;

    // 0x141d49060: add r9, rdx
    r9 = t305;

    // 0x141d49063: xor r8, rsi
    r8 = t306;

    // 0x141d49066: imul r8, rax
    r8 = t307;

    // 0x141d49074: mov rsi, rdi
    rsi = v9124;

    // 0x141d49077: xor rsi, rdx
    rsi = t308;

    // 0x141d4907a: imul rsi, rdx
    rsi = t309;

    // 0x141d4907e: mov rcx, rsi
    rcx = v9196;

    // 0x141d49081: shr rcx, 0x3c
    rcx = t310;

    // 0x141d49085: mov rax, rsi
    rax = v9196;

    // 0x141d49088: shr rax, 0x20
    rax = t311;

    // 0x141d4908c: shr rax, cl
    rax = t312;

    // 0x141d4908f: xor rax, rsi
    rax = t313;

    // 0x141d49092: imul rax, rdx
    rax = t314;

    // 0x141d49096: xor rax, r8
    rax = t315;

    // 0x141d490a3: mov rsi, rdi
    rsi = v9124;

    // 0x141d490a6: xor rsi, rdx
    rsi = t316;

    // 0x141d490a9: imul rsi, rdx
    rsi = t317;

    // 0x141d490ad: mov rcx, rsi
    rcx = v9254;

    // 0x141d490b0: shr rcx, 0x3c
    rcx = t318;

    // 0x141d490b4: mov r10, rsi
    r10 = v9254;

    // 0x141d490b7: shr r10, 0x20
    r10 = t319;

    // 0x141d490bb: shr r10, cl
    r10 = t320;

    // 0x141d490c8: xor rcx, rax
    rcx = t321;

    // 0x141d490cb: xor r10, rsi
    r10 = t322;

    // 0x141d490ce: imul r10, rdx
    r10 = t323;

    // 0x141d490d2: xor r10, r8
    r10 = t324;

    // 0x141d490df: xor rax, r10
    rax = t325;

    // 0x141d490e2: or rax, rcx
    rax = t326;

    // 0x141d490ef: mov rsi, rdi
    rsi = v9124;

    // 0x141d490f2: mov r13, rdi
    r13 = v9124;

    // 0x141d490f5: xor rsi, rdx
    rsi = t327;

    // 0x141d490f8: imul rsi, rdx
    rsi = t328;

    // 0x141d490fc: mov rcx, rsi
    rcx = v9339;

    // 0x141d490ff: shr rcx, 0x3c
    rcx = t329;

    // 0x141d49103: mov r10, rsi
    r10 = v9339;

    // 0x141d49106: shr r10, 0x20
    r10 = t330;

    // 0x141d4910a: shr r10, cl
    r10 = t331;

    // 0x141d4910d: xor r10, rsi
    r10 = t332;

    // 0x141d49110: imul r10, rdx
    r10 = t333;

    // 0x141d49114: xor r10, r8
    r10 = t334;

    // 0x141d49121: xor rcx, r10
    rcx = t335;

    // 0x141d49128: mov r15, qword ptr [rbp - 0x60]
    r15 = v7212;

    // 0x141d4912c: mov ebx, r15d
    rbx = t336;

    // 0x141d4912f: and bl, r14b
    rbx = t337;

    // 0x141d49132: lea rsi, [r11 + r9]
    rsi = v8923;

    // 0x141d49136: add rsi, r12
    rsi = t338;

    // 0x141d49143: sub rdi, rsi
    rdi = t339;

    // 0x141d49146: movzx edx, bl
    rdx = t340;

    // 0x141d4914d: imul rdi, rdx
    rdi = t341;

    // 0x141d49154: or rcx, rax
    rcx = t342;

    // 0x141d49157: sete r10b
    r10 = t343;

    // 0x141d49165: mov rdx, r13
    rdx = v9330;

    // 0x141d49168: xor rdx, r11
    rdx = t344;

    // 0x141d4916b: imul rdx, r11
    rdx = t345;

    // 0x141d4916f: mov rcx, rdx
    rcx = v9477;

    // 0x141d49172: shr rcx, 0x3c
    rcx = t346;

    // 0x141d49176: mov rax, rdx
    rax = v9477;

    // 0x141d49179: shr rax, 0x20
    rax = t347;

    // 0x141d4917d: shr rax, cl
    rax = t348;

    // 0x141d49180: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7763;

    // 0x141d49187: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8078;

    // 0x141d4918b: mov r13, qword ptr [rbp - 0x78]
    r13 = v8097;

    // 0x141d49194: and r10d, r15d
    r10 = t349;

    // 0x141d49197: xor rax, rdx
    rax = t350;

    // 0x141d4919a: imul rax, r11
    rax = t351;

    // 0x141d4919e: xor rax, r8
    rax = t352;

    // 0x141d491a1: sub rax, r12
    rax = t353;

    // 0x141d491a4: sub rax, qword ptr [rbp - 0x50]
    rax = t354;

    // 0x141d491a8: sub rax, r9
    rax = v9557;

    // 0x141d491ab: sub rax, rdi
    rax = t355;

    // 0x141d491b8: add rdx, rax
    rdx = t356;

    // 0x141d491bb: add rsi, qword ptr [rbp - 0x48]
    rsi = t357;

    // 0x141d491bf: add rsi, rdi
    rsi = t358;

    // 0x141d491cc: add r13, rsi
    r13 = t359;

    // 0x141d491cf: imul rdx, r10
    rdx = t360;

    // 0x141d491d3: add r13, rdx
    r13 = t361;

    // 0x141d491e0: xor rax, r14
    rax = t362;

    // 0x141d491e3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7214;

    // 0x141d491e7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7163;

    // 0x141d491ee: sub rdx, rsi
    rdx = t363;

    // 0x141d491f1: add rdx, rax
    rdx = t364;

    // 0x141d491fe: add rax, rdx
    rax = t365;

    // 0x141d49201: or r10, qword ptr [rbp - 0x58]
    r10 = t366;

    // 0x141d49205: mov rcx, qword ptr [rbp - 8]
    rcx = v9017;

    // 0x141d49209: or rcx, qword ptr [rbp - 0x68]
    rcx = v8910;

    // 0x141d49211: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7189;

    // 0x141d49218: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7298;

    // 0x141d4921c: sub rdi, rdx
    rdi = t367;

    // 0x141d4921f: imul rdi, rcx
    rdi = t368;

    // 0x141d49223: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7422;

    // 0x141d49227: sub rcx, rdx
    rcx = t369;

    // 0x141d4922a: add rdx, rdi
    rdx = t370;

    // 0x141d4922d: sub rcx, rdi
    rcx = t371;

    // 0x141d49230: imul rcx, r10
    rcx = t372;

    // 0x141d49234: add rcx, rdx
    rcx = t373;

    // 0x141d4923b: mov r8, qword ptr [rbp - 0x10]
    r8 = v7285;

    // 0x141d4923f: movzx edx, r8w
    rdx = t374;

    // 0x141d49243: shr edx, 1
    rdx = t375;

    // 0x141d49245: mov rdi, r8
    rdi = v9760;

    // 0x141d49248: shr rdi, 0x20
    rdi = t376;

    // 0x141d4924c: shld edi, r8d, 0x1f
    rdi = t377;

    // 0x141d49251: and edi, 0xffff8000
    rdi = t378;

    // 0x141d49257: or edi, edx
    rdi = t379;

    // 0x141d49259: shl r8d, 0x1f
    r8 = t380;

    // 0x141d4925d: mov rdx, rdi
    rdx = v9800;

    // 0x141d49260: shl rdx, 0x20
    rdx = t381;

    // 0x141d49264: or r8, rdx
    r8 = t382;

    // 0x141d49267: mov rcx, rsi
    rcx = v9640;

    // 0x141d4926a: lea rdx, [r8 + rsi]
    rdx = t383;

    // 0x141d4926e: and r8, rsi
    r8 = t384;

    // 0x141d49271: mov rsi, rdx
    rsi = v9833;

    // 0x141d49274: sub rdx, r8
    rdx = t385;

    // 0x141d49277: mov r11d, edx
    r11 = t386;

    // 0x141d4927a: and r11d, 0xa0372f75
    r11 = t387;

    // 0x141d49281: add r11, r11
    r11 = t388;

    // 0x141d49284: mov rbx, rdx
    rbx = v9844;

    // 0x141d49291: add rdx, r8
    rdx = t389;

    // 0x141d49294: mov r9, rdx
    r9 = v9875;

    // 0x141d49297: sub rdx, r11
    rdx = t390;

    // 0x141d4929a: imul rax, r10
    rax = t391;

    // 0x141d4929e: add rax, rcx
    rax = t392;

    // 0x141d492a1: mov r14, rcx
    r14 = v9831;

    // 0x141d492a4: shr rcx, 0x21
    rcx = t393;

    // 0x141d492a8: shr edi, 1
    rdi = t394;

    // 0x141d492aa: lea r11d, [rdi + rcx]
    r11 = t395;

    // 0x141d492ae: and edi, ecx
    rdi = t396;

    // 0x141d492b0: sub r11d, edi
    r11 = t397;

    // 0x141d492b3: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7255;

    // 0x141d492ba: mov rdi, r8
    rdi = v9942;

    // 0x141d492bd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7176;

    // 0x141d492c1: sub rdi, rcx
    rdi = t398;

    // 0x141d492c4: imul rdi, r10
    rdi = t399;

    // 0x141d492c8: add rdi, rcx
    rdi = t400;

    // 0x141d492d5: and r14, r15
    r14 = t401;

    // 0x141d492d8: and rsi, r15
    rsi = t402;

    // 0x141d492db: and rbx, r15
    rbx = t403;

    // 0x141d492de: and r9, r15
    r9 = t404;

    // 0x141d492e4: adc r11d, 0
    r11 = t405;

    // 0x141d492e8: mov r14, rbx
    r14 = v9984;

    // 0x141d492eb: shr r14, 0x20
    r14 = t406;

    // 0x141d492fc: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7846;

    // 0x141d49303: mov rsi, qword ptr [rsi + rbx]
    rsi = v9506;

    // 0x141d49307: mov r12, qword ptr [rbp - 0x70]
    r12 = v7045;

    // 0x141d49319: sbb r11d, 0
    r11 = t407;

    // 0x141d4931d: mov rax, qword ptr [rbp - 0x18]
    rax = v9741;

    // 0x141d49329: lea eax, [r14 + r11*2]
    rax = t408;

    // 0x141d4932d: and eax, 0x68dee1f7
    rax = t409;

    // 0x141d4933f: adc r11d, 0
    r11 = t410;

    // 0x141d49343: and rdx, r15
    rdx = t411;

    // 0x141d49349: sbb r11d, eax
    r11 = t412;

    // 0x141d4934c: add r11d, 0x346f70fb
    r11 = t413;

    // 0x141d49353: shl r11, 0x21
    r11 = t414;

    // 0x141d49357: sub rdx, r8
    rdx = t415;

    // 0x141d4935a: add rdx, r11
    rdx = t416;

    // 0x141d4935d: imul rdx, r10
    rdx = t417;

    // 0x141d49361: add rdx, r8
    rdx = t418;

    // 0x141d4936c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7272;

    // 0x141d49370: sub r8, rdx
    r8 = v9942;

    // 0x141d49373: imul r8, r10
    r8 = t419;

    // 0x141d49377: add r8, rdx
    r8 = v10214;

    // 0x141d49382: mov rax, rcx
    rax = v9946;

    // 0x141d49385: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7285;

    // 0x141d49389: sub rax, rcx
    rax = t420;

    // 0x141d4938c: imul rax, r10
    rax = t421;

    // 0x141d49390: add rax, rcx
    rax = t422;

    // 0x141d493a5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7193;

    // 0x141d493a9: xor rax, rdi
    rax = t423;

    // 0x141d493ac: sub rsi, rax
    rsi = t424;

    // 0x141d493b9: add rdx, rsi
    rdx = t425;

    // 0x141d493c6: add rsi, rax
    rsi = t426;

    // 0x141d493c9: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8409;

    // 0x141d493d0: mov r9, qword ptr [rbp - 0x88]
    r9 = v8610;

    // 0x141d493d7: or r8, r9
    r8 = v10311;

    // 0x141d493da: imul rdx, r8
    rdx = t427;

    // 0x141d493de: add rsi, rdx
    rsi = t428;

    // 0x141d493e9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7150;

    // 0x141d493ed: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7214;

    // 0x141d493f1: add rsi, rcx
    rsi = t429;

    // 0x141d493fe: xor rax, rdi
    rax = t430;

    // 0x141d49401: sub rax, rsi
    rax = t431;

    // 0x141d49404: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8212;

    // 0x141d4940b: sub rax, rdi
    rax = t432;

    // 0x141d49418: add rdx, rax
    rdx = t433;

    // 0x141d4941b: imul rdx, r8
    rdx = t434;

    // 0x141d4941f: add rdi, rsi
    rdi = t435;

    // 0x141d49422: add rdi, rdx
    rdi = t436;

    // 0x141d4942f: lea rdx, [rax + rdi]
    rdx = t437;

    // 0x141d49433: add rdx, 0xb5bbf
    rdx = t438;

    // 0x141d49457: add rsi, rax
    rsi = t439;

    // 0x141d4945a: add rsi, rdx
    rsi = v10451;

    // 0x141d4946f: mov rsi, r8
    rsi = v10315;

    // 0x141d49472: imul rax, r8
    rax = t440;

    // 0x141d49480: imul rsi, rdx
    rsi = t441;

    // 0x141d4948e: add rdx, rsi
    rdx = t442;

    // 0x141d49491: imul rdx, qword ptr [rbp - 8]
    rdx = t443;

    // 0x141d49496: sub rsi, rdx
    rsi = t444;

    // 0x141d49499: mov rdi, rsi
    rdi = v10506;

    // 0x141d494a6: add rsi, rdi
    rsi = t445;

    // 0x141d494a9: imul rsi, r10
    rsi = t446;

    // 0x141d494ad: add rax, rcx
    rax = t447;

    // 0x141d494b0: add rax, rdx
    rax = t448;

    // 0x141d494b3: add rax, rsi
    rax = t449;

    // 0x141d494c0: add rdx, rax
    rdx = t450;

    // 0x141d494c3: add rdx, r13
    rdx = t451;

    // 0x141d494c6: add rsp, 0xd0
    rsp = t452;

    // 0x141d494cd: pop rbp
    rbp = v6224;
    rsp = t453;

    // 0x14047d29e: mov rsp, r12
    rsp = v10038;

    // 0x14047d2a1: call 0x14038d18e
    rsp = t454;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9897;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9960;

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
    rsi = v10082;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10185;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10218;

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
    rdx = v10253;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t455;

    // 0x14047d2a6: lea rsp, [rsp + 0x1c0]
    rsp = t456;

    // 0x14047d2ae: ret
    rsp = t457;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t465;
    *(uint8_t*)0x7fff001fee76 = t466;
    *(uint8_t*)0x7fff001fee75 = t467;
    *(uint8_t*)0x7fff001fee74 = t468;
    *(uint8_t*)0x7fff001fee73 = t469;
    *(uint8_t*)0x7fff001fee72 = t470;
    *(uint8_t*)0x7fff001fee71 = t471;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t472;
    *(uint8_t*)0x7fff001fee96 = t473;
    *(uint8_t*)0x7fff001fee95 = t474;
    *(uint8_t*)0x7fff001fee94 = t475;
    *(uint8_t*)0x7fff001fee93 = t476;
    *(uint8_t*)0x7fff001fee92 = t477;
    *(uint8_t*)0x7fff001fee91 = t478;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t479;
    *(uint8_t*)0x7fff001feece = t480;
    *(uint8_t*)0x7fff001feecd = t481;
    *(uint8_t*)0x7fff001feecc = t482;
    *(uint8_t*)0x7fff001feecb = t483;
    *(uint8_t*)0x7fff001feeca = t484;
    *(uint8_t*)0x7fff001feec9 = t485;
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
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t507;
    *(uint8_t*)0x7fff001fef46 = t508;
    *(uint8_t*)0x7fff001fef45 = t509;
    *(uint8_t*)0x7fff001fef44 = t510;
    *(uint8_t*)0x7fff001fef43 = t511;
    *(uint8_t*)0x7fff001fef42 = t512;
    *(uint8_t*)0x7fff001fef41 = t513;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t521;
    *(uint8_t*)0x7fff001fef96 = t522;
    *(uint8_t*)0x7fff001fef95 = t523;
    *(uint8_t*)0x7fff001fef94 = t524;
    *(uint8_t*)0x7fff001fef93 = t525;
    *(uint8_t*)0x7fff001fef92 = t526;
    *(uint8_t*)0x7fff001fef91 = t527;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t535;
    *(uint8_t*)0x7fff001fefb6 = t536;
    *(uint8_t*)0x7fff001fefb5 = t537;
    *(uint8_t*)0x7fff001fefb4 = t538;
    *(uint8_t*)0x7fff001fefb3 = t539;
    *(uint8_t*)0x7fff001fefb2 = t540;
    *(uint8_t*)0x7fff001fefb1 = t541;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403de0eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14222ec40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14222ec4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14222ec63: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141d48984: push rbp
    *(uint8_t*)0x7fff001fee37 = t514;
    *(uint8_t*)0x7fff001fee36 = t515;
    *(uint8_t*)0x7fff001fee35 = t516;
    *(uint8_t*)0x7fff001fee34 = t517;
    *(uint8_t*)0x7fff001fee33 = t518;
    *(uint8_t*)0x7fff001fee32 = t519;
    *(uint8_t*)0x7fff001fee31 = t520;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d48993: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141d4899c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t542;
    *(uint8_t*)0x7fff001fed76 = t543;
    *(uint8_t*)0x7fff001fed75 = t544;
    *(uint8_t*)0x7fff001fed74 = t545;
    *(uint8_t*)0x7fff001fed73 = t546;
    *(uint8_t*)0x7fff001fed72 = t547;
    *(uint8_t*)0x7fff001fed71 = t548;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x141d489a8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x141d489d1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xad840600437d7ca2;

    // 0x141d48a12: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
    *(uint64_t*)0x7fff001fed68 = v2910;

    // 0x141d48a25: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x141d48a31: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x141d48a3d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x141d48a41: mov qword ptr [rdi + rcx], r11
    *(uint8_t*)0x7fff001fed67 = t570;
    *(uint8_t*)0x7fff001fed66 = t571;
    *(uint8_t*)0x7fff001fed65 = t572;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint8_t*)0x7fff001fed63 = t574;
    *(uint8_t*)0x7fff001fed62 = t575;
    *(uint8_t*)0x7fff001fed61 = t576;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x141d48a81: mov qword ptr [r8 + rcx], rdi
    *(uint64_t*)0x7fff001fed60 = v2988;

    // 0x141d48aae: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3077;

    // 0x141d48ab6: mov qword ptr [rdi + rcx], rbx
    *(uint64_t*)0x7fff001fed60 = v3077;

    // 0x141d48af1: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2869;

    // 0x141d48afc: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fed67 = 0x76;
    *(uint8_t*)0x7fff001fed66 = 0xe6;
    *(uint8_t*)0x7fff001fed65 = 0xcf;
    *(uint8_t*)0x7fff001fed64 = 0x55;
    *(uint8_t*)0x7fff001fed63 = 0x94;
    *(uint8_t*)0x7fff001fed62 = 0x58;
    *(uint8_t*)0x7fff001fed61 = 0x23;
    *(uint64_t*)0x7fff001fed60 = v3168;

    // 0x141d48b10: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd851004457a24228;

    // 0x141d48b26: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x19312fbbfadd1e7e;

    // 0x141d48b37: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x19312fbbfadd1e7d;

    // 0x141d48b54: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2848;

    // 0x141d48b64: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t570;
    *(uint8_t*)0x7fff001fed9e = t571;
    *(uint8_t*)0x7fff001fed9d = t572;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint8_t*)0x7fff001fed9b = t574;
    *(uint8_t*)0x7fff001fed9a = t575;
    *(uint8_t*)0x7fff001fed99 = t576;
    *(uint64_t*)0x7fff001fed98 = v2844;

    // 0x141d48bc4: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2867;

    // 0x141d48bcf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3416;

    // 0x141d48c16: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xd3;
    *(uint8_t*)0x7fff001fed7e = 0x45;
    *(uint8_t*)0x7fff001fed7d = 0xf2;
    *(uint8_t*)0x7fff001fed7c = 0x34;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x9;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v3499;

    // 0x141d48cdb: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t577;
    *(uint8_t*)0x7fff001fedb6 = t578;
    *(uint8_t*)0x7fff001fedb5 = t579;
    *(uint8_t*)0x7fff001fedb4 = t580;
    *(uint8_t*)0x7fff001fedb3 = t581;
    *(uint8_t*)0x7fff001fedb2 = t582;
    *(uint8_t*)0x7fff001fedb1 = t583;
    *(uint64_t*)0x7fff001fedb0 = v3731;

    // 0x141d48ce3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3750;

    // 0x141d48d29: cmp r10, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x141d48d34: and ecx, edi
    *(bytes<0>*)<sym> = t585;

    // 0x141d48df2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4060;

    // 0x141d48e06: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t586;
    *(uint8_t*)0x7fff001feda6 = t587;
    *(uint8_t*)0x7fff001feda5 = t588;
    *(uint8_t*)0x7fff001feda4 = t589;
    *(uint8_t*)0x7fff001feda3 = t590;
    *(uint8_t*)0x7fff001feda2 = t591;
    *(uint8_t*)0x7fff001feda1 = t592;
    *(uint64_t*)0x7fff001feda0 = v3865;

    // 0x141d48e5f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x42899255611087d4;

    // 0x141d48e83: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141d48e98: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4261;

    // 0x141d48ea9: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x52;
    *(uint8_t*)0x7fff001fed96 = 0x58;
    *(uint8_t*)0x7fff001fed95 = 0x2c;
    *(uint8_t*)0x7fff001fed94 = 0xa;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0x60;
    *(uint64_t*)0x7fff001fed90 = v4290;

    // 0x141d48f92: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4558;

    // 0x141d48fdc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xab9a07551a29940d;

    // 0x141d48ff0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4665;

    // 0x141d49029: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4571;

    // 0x141d49149: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5078;

    // 0x141d4918f: mov qword ptr [r13 + rbx], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v5151;

    // 0x141d4920d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5321;

    // 0x141d49237: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t593;
    *(uint8_t*)0x7fff001fee1e = t594;
    *(uint8_t*)0x7fff001fee1d = t595;
    *(uint8_t*)0x7fff001fee1c = t596;
    *(uint8_t*)0x7fff001fee1b = t597;
    *(uint8_t*)0x7fff001fee1a = t598;
    *(uint8_t*)0x7fff001fee19 = t599;
    *(uint64_t*)0x7fff001fee18 = v5385;

    // 0x141d4923f: movzx edx, r8w
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x141d49243: shr edx, 1
    *(bytes<0>*)<sym> = t602;

    // 0x141d49251: and edi, 0xffff8000
    *(bytes<0>*)<sym> = t603;

    // 0x141d49257: or edi, edx
    *(bytes<0>*)<sym> = t604;

    // 0x141d49259: shl r8d, 0x1f
    *(bytes<0>*)<sym> = t605;

    // 0x141d49277: mov r11d, edx
    *(bytes<0>*)<sym> = t606;

    // 0x141d4927a: and r11d, 0xa0372f75
    *(bytes<0>*)<sym> = t607;

    // 0x141d492a8: shr edi, 1
    *(bytes<0>*)<sym> = t608;

    // 0x141d492aa: lea r11d, [rdi + rcx]
    *(bytes<0>*)<sym> = t609;

    // 0x141d492ae: and edi, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x141d492b0: sub r11d, edi
    *(bytes<0>*)<sym> = t611;

    // 0x141d492e1: cmp rsi, r14
    *(bytes<0>*)<sym> = t612;

    // 0x141d492e4: adc r11d, 0
    *(bytes<0>*)<sym> = t613;

    // 0x141d492ef: cmp rsi, rbx
    *(bytes<0>*)<sym> = t614;

    // 0x141d4930b: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t615;
    *(uint8_t*)0x7fff001fee46 = t616;
    *(uint8_t*)0x7fff001fee45 = t617;
    *(uint8_t*)0x7fff001fee44 = t618;
    *(uint8_t*)0x7fff001fee43 = t619;
    *(uint8_t*)0x7fff001fee42 = t620;
    *(uint8_t*)0x7fff001fee41 = t621;
    *(uint64_t*)0x7fff001fee40 = v5265;

    // 0x141d4930f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t622;
    *(uint8_t*)0x7fff001fee4e = t623;
    *(uint8_t*)0x7fff001fee4d = t624;
    *(uint8_t*)0x7fff001fee4c = t625;
    *(uint8_t*)0x7fff001fee4b = t626;
    *(uint8_t*)0x7fff001fee4a = t627;
    *(uint8_t*)0x7fff001fee49 = t628;
    *(uint64_t*)0x7fff001fee48 = v5541;

    // 0x141d49314: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t629;
    *(uint8_t*)0x7fff001fee76 = t630;
    *(uint8_t*)0x7fff001fee75 = t631;
    *(uint8_t*)0x7fff001fee74 = t632;
    *(uint8_t*)0x7fff001fee73 = t633;
    *(uint8_t*)0x7fff001fee72 = t634;
    *(uint8_t*)0x7fff001fee71 = t635;
    *(uint64_t*)0x7fff001fee70 = v5604;

    // 0x141d49319: sbb r11d, 0
    *(bytes<0>*)<sym> = t636;

    // 0x141d49321: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t637;
    *(uint8_t*)0x7fff001feece = t638;
    *(uint8_t*)0x7fff001feecd = t639;
    *(uint8_t*)0x7fff001feecc = t640;
    *(uint8_t*)0x7fff001feecb = t641;
    *(uint8_t*)0x7fff001feeca = t642;
    *(uint8_t*)0x7fff001feec9 = t643;
    *(uint64_t*)0x7fff001feec8 = v5726;

    // 0x141d49329: lea eax, [r14 + r11*2]
    *(bytes<0>*)<sym> = t644;

    // 0x141d4932d: and eax, 0x68dee1f7
    *(bytes<0>*)<sym> = t645;

    // 0x141d4933c: cmp r9, rdi
    *(bytes<0>*)<sym> = t646;

    // 0x141d4933f: adc r11d, 0
    *(bytes<0>*)<sym> = t647;

    // 0x141d49346: cmp r9, rdx
    *(bytes<0>*)<sym> = t648;

    // 0x141d49349: sbb r11d, eax
    *(bytes<0>*)<sym> = t649;

    // 0x141d4934c: add r11d, 0x346f70fb
    *(bytes<0>*)<sym> = t650;

    // 0x141d49364: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t651;
    *(uint8_t*)0x7fff001fef2e = t652;
    *(uint8_t*)0x7fff001fef2d = t653;
    *(uint8_t*)0x7fff001fef2c = t654;
    *(uint8_t*)0x7fff001fef2b = t655;
    *(uint8_t*)0x7fff001fef2a = t656;
    *(uint8_t*)0x7fff001fef29 = t657;
    *(uint64_t*)0x7fff001fef28 = v5829;

    // 0x141d4937a: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v5862;

    // 0x141d49393: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t658;
    *(uint8_t*)0x7fff001fefb6 = t659;
    *(uint8_t*)0x7fff001fefb5 = t660;
    *(uint8_t*)0x7fff001fefb4 = t661;
    *(uint8_t*)0x7fff001fefb3 = t662;
    *(uint8_t*)0x7fff001fefb2 = t663;
    *(uint8_t*)0x7fff001fefb1 = t664;
    *(uint64_t*)0x7fff001fefb0 = v5897;

    // 0x141d493e1: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5970;

    // 0x141d4943a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v6062;

    // 0x141d4945d: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6103;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v6228;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v5906;
    *(uint8_t*)0x7fff001ff00e = v5907;
    *(uint8_t*)0x7fff001ff00d = v5908;
    *(uint8_t*)0x7fff001ff00c = v5909;
    *(uint8_t*)0x7fff001ff00b = v5910;
    *(uint8_t*)0x7fff001ff00a = v5911;
    *(uint8_t*)0x7fff001ff009 = v5912;
    *(uint128_t*)0x7fff001ff008 = v6314;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6375;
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
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t674;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6466;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t675;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6527;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t676;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5871;
    *(uint8_t*)0x7fff001fef8e = v5872;
    *(uint8_t*)0x7fff001fef8d = v5873;
    *(uint8_t*)0x7fff001fef8c = v5874;
    *(uint8_t*)0x7fff001fef8b = v5875;
    *(uint8_t*)0x7fff001fef8a = v5876;
    *(uint8_t*)0x7fff001fef89 = v5877;
    *(uint128_t*)0x7fff001fef88 = v6558;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t677;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v5838;
    *(uint8_t*)0x7fff001fef86 = v5839;
    *(uint8_t*)0x7fff001fef85 = v5840;
    *(uint8_t*)0x7fff001fef84 = v5841;
    *(uint8_t*)0x7fff001fef83 = v5842;
    *(uint8_t*)0x7fff001fef82 = v5843;
    *(uint8_t*)0x7fff001fef81 = v5844;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6589;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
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
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t678;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5729;
    *(uint8_t*)0x7fff001fef26 = v5730;
    *(uint8_t*)0x7fff001fef25 = v5731;
    *(uint8_t*)0x7fff001fef24 = v5732;
    *(uint8_t*)0x7fff001fef23 = v5733;
    *(uint8_t*)0x7fff001fef22 = v5734;
    *(uint8_t*)0x7fff001fef21 = v5735;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6770;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t679;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6861;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t680;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v5707;
    *(uint8_t*)0x7fff001feece = v5708;
    *(uint8_t*)0x7fff001feecd = v5709;
    *(uint8_t*)0x7fff001feecc = v5710;
    *(uint8_t*)0x7fff001feecb = v5711;
    *(uint8_t*)0x7fff001feeca = v5712;
    *(uint8_t*)0x7fff001feec9 = v5713;
    *(uint128_t*)0x7fff001feec8 = v6922;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5696;
    *(uint8_t*)0x7fff001feea6 = v5697;
    *(uint8_t*)0x7fff001feea5 = v5698;
    *(uint8_t*)0x7fff001feea4 = v5699;
    *(uint8_t*)0x7fff001feea3 = v5700;
    *(uint8_t*)0x7fff001feea2 = v5701;
    *(uint8_t*)0x7fff001feea1 = v5702;
    *(uint8_t*)0x7fff001fee9f = v5685;
    *(uint8_t*)0x7fff001fee9e = v5686;
    *(uint8_t*)0x7fff001fee9d = v5687;
    *(uint8_t*)0x7fff001fee9c = v5688;
    *(uint8_t*)0x7fff001fee9b = v5689;
    *(uint8_t*)0x7fff001fee9a = v5690;
    *(uint8_t*)0x7fff001fee99 = v5691;
    *(uint128_t*)0x7fff001fee98 = v7013;

    // 0x140061e44: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t682;
    *(uint8_t*)0x7fff001fee9e = t683;
    *(uint8_t*)0x7fff001fee9d = t684;
    *(uint8_t*)0x7fff001fee9c = t685;
    *(uint8_t*)0x7fff001fee9b = t686;
    *(uint8_t*)0x7fff001fee9a = t687;
    *(uint8_t*)0x7fff001fee99 = t688;
    *(uint64_t*)0x7fff001fee98 = v7068;

    // 0x140061e55: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t689;
    *(uint8_t*)0x7fff001ff03e = t690;
    *(uint8_t*)0x7fff001ff03d = t691;
    *(uint8_t*)0x7fff001ff03c = t692;
    *(uint8_t*)0x7fff001ff03b = t693;
    *(uint8_t*)0x7fff001ff03a = t694;
    *(uint8_t*)0x7fff001ff039 = t695;
    *(uint64_t*)0x7fff001ff038 = v7089;

    // 0x141d48984: push rbp
    *(uint8_t*)0x7fff001fee87 = t696;
    *(uint8_t*)0x7fff001fee86 = t697;
    *(uint8_t*)0x7fff001fee85 = t698;
    *(uint8_t*)0x7fff001fee84 = t699;
    *(uint8_t*)0x7fff001fee83 = t700;
    *(uint8_t*)0x7fff001fee82 = t701;
    *(uint8_t*)0x7fff001fee81 = t702;
    *(uint64_t*)0x7fff001fee80 = v6224;

    // 0x141d48993: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = t703;
    *(uint8_t*)0x7fff001fee3e = t704;
    *(uint8_t*)0x7fff001fee3d = t705;
    *(uint8_t*)0x7fff001fee3c = t706;
    *(uint8_t*)0x7fff001fee3b = t707;
    *(uint8_t*)0x7fff001fee3a = t708;
    *(uint8_t*)0x7fff001fee39 = t709;
    *(uint64_t*)0x7fff001fee38 = v7150;

    // 0x141d4899c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fedc7 = t710;
    *(uint8_t*)0x7fff001fedc6 = t711;
    *(uint8_t*)0x7fff001fedc5 = t712;
    *(uint8_t*)0x7fff001fedc4 = t713;
    *(uint8_t*)0x7fff001fedc3 = t714;
    *(uint8_t*)0x7fff001fedc2 = t715;
    *(uint8_t*)0x7fff001fedc1 = t716;
    *(uint64_t*)0x7fff001fedc0 = v7163;

    // 0x141d489a8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee4f = t717;
    *(uint8_t*)0x7fff001fee4e = t718;
    *(uint8_t*)0x7fff001fee4d = t719;
    *(uint8_t*)0x7fff001fee4c = t720;
    *(uint8_t*)0x7fff001fee4b = t721;
    *(uint8_t*)0x7fff001fee4a = t722;
    *(uint8_t*)0x7fff001fee49 = t723;
    *(uint64_t*)0x7fff001fee48 = v7176;

    // 0x141d489d1: cmp r10, rax
    *(bytes<0>*)<sym> = t724;

    // 0x141d48a12: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fedbf = t725;
    *(uint8_t*)0x7fff001fedbe = t726;
    *(uint8_t*)0x7fff001fedbd = t727;
    *(uint8_t*)0x7fff001fedbc = t728;
    *(uint8_t*)0x7fff001fedbb = t729;
    *(uint8_t*)0x7fff001fedba = t730;
    *(uint8_t*)0x7fff001fedb9 = t731;
    *(uint64_t*)0x7fff001fedb8 = v7255;

    // 0x141d48a25: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7272;

    // 0x141d48a31: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v7285;

    // 0x141d48a3d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7298;

    // 0x141d48a41: mov qword ptr [rdi + rcx], r11
    *(uint8_t*)0x7fff001fedb7 = t739;
    *(uint8_t*)0x7fff001fedb6 = t740;
    *(uint8_t*)0x7fff001fedb5 = t741;
    *(uint8_t*)0x7fff001fedb4 = t742;
    *(uint8_t*)0x7fff001fedb3 = t743;
    *(uint8_t*)0x7fff001fedb2 = t744;
    *(uint8_t*)0x7fff001fedb1 = t745;
    *(uint64_t*)0x7fff001fedb0 = v7189;

    // 0x141d48a81: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001fedb7 = t746;
    *(uint8_t*)0x7fff001fedb6 = t747;
    *(uint8_t*)0x7fff001fedb5 = t748;
    *(uint8_t*)0x7fff001fedb4 = t749;
    *(uint8_t*)0x7fff001fedb3 = t750;
    *(uint8_t*)0x7fff001fedb2 = t751;
    *(uint8_t*)0x7fff001fedb1 = t752;
    *(uint64_t*)0x7fff001fedb0 = v7333;

    // 0x141d48aae: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee6f = t753;
    *(uint8_t*)0x7fff001fee6e = t754;
    *(uint8_t*)0x7fff001fee6d = t755;
    *(uint8_t*)0x7fff001fee6c = t756;
    *(uint8_t*)0x7fff001fee6b = t757;
    *(uint8_t*)0x7fff001fee6a = t758;
    *(uint8_t*)0x7fff001fee69 = t759;
    *(uint64_t*)0x7fff001fee68 = v7422;

    // 0x141d48ab6: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001fedb7 = t753;
    *(uint8_t*)0x7fff001fedb6 = t754;
    *(uint8_t*)0x7fff001fedb5 = t755;
    *(uint8_t*)0x7fff001fedb4 = t756;
    *(uint8_t*)0x7fff001fedb3 = t757;
    *(uint8_t*)0x7fff001fedb2 = t758;
    *(uint8_t*)0x7fff001fedb1 = t759;
    *(uint64_t*)0x7fff001fedb0 = v7422;

    // 0x141d48af1: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x1;
    *(uint8_t*)0x7fff001fee43 = 0x40;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x3d;
    *(uint64_t*)0x7fff001fee40 = v7214;

    // 0x141d48afc: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fedb7 = t760;
    *(uint8_t*)0x7fff001fedb6 = t761;
    *(uint8_t*)0x7fff001fedb5 = t762;
    *(uint8_t*)0x7fff001fedb4 = t763;
    *(uint8_t*)0x7fff001fedb3 = t764;
    *(uint8_t*)0x7fff001fedb2 = t765;
    *(uint8_t*)0x7fff001fedb1 = t766;
    *(uint64_t*)0x7fff001fedb0 = v7513;

    // 0x141d48b10: cmp r10, rax
    *(bytes<0>*)<sym> = t767;

    // 0x141d48b26: cmp r10, rsi
    *(bytes<0>*)<sym> = t768;

    // 0x141d48b37: cmp r10, rsi
    *(bytes<0>*)<sym> = t769;

    // 0x141d48b54: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee67 = t770;
    *(uint8_t*)0x7fff001fee66 = t771;
    *(uint8_t*)0x7fff001fee65 = t772;
    *(uint8_t*)0x7fff001fee64 = t773;
    *(uint8_t*)0x7fff001fee63 = t774;
    *(uint8_t*)0x7fff001fee62 = t775;
    *(uint8_t*)0x7fff001fee61 = t776;
    *(uint64_t*)0x7fff001fee60 = v7193;

    // 0x141d48b64: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedef = t739;
    *(uint8_t*)0x7fff001fedee = t740;
    *(uint8_t*)0x7fff001feded = t741;
    *(uint8_t*)0x7fff001fedec = t742;
    *(uint8_t*)0x7fff001fedeb = t743;
    *(uint8_t*)0x7fff001fedea = t744;
    *(uint8_t*)0x7fff001fede9 = t745;
    *(uint64_t*)0x7fff001fede8 = v7189;

    // 0x141d48b70: movzx edi, bl
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x141d48bc4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7212;

    // 0x141d48bcf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fedd7 = t779;
    *(uint8_t*)0x7fff001fedd6 = t780;
    *(uint8_t*)0x7fff001fedd5 = t781;
    *(uint8_t*)0x7fff001fedd4 = t782;
    *(uint8_t*)0x7fff001fedd3 = t783;
    *(uint8_t*)0x7fff001fedd2 = t784;
    *(uint8_t*)0x7fff001fedd1 = t785;
    *(uint64_t*)0x7fff001fedd0 = v7763;

    // 0x141d48c16: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fedcf = t786;
    *(uint8_t*)0x7fff001fedce = t787;
    *(uint8_t*)0x7fff001fedcd = t788;
    *(uint8_t*)0x7fff001fedcc = t789;
    *(uint8_t*)0x7fff001fedcb = t790;
    *(uint8_t*)0x7fff001fedca = t791;
    *(uint8_t*)0x7fff001fedc9 = t792;
    *(uint64_t*)0x7fff001fedc8 = v7846;

    // 0x141d48cdb: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fee07 = t793;
    *(uint8_t*)0x7fff001fee06 = t794;
    *(uint8_t*)0x7fff001fee05 = t795;
    *(uint8_t*)0x7fff001fee04 = t796;
    *(uint8_t*)0x7fff001fee03 = t797;
    *(uint8_t*)0x7fff001fee02 = t798;
    *(uint8_t*)0x7fff001fee01 = t799;
    *(uint64_t*)0x7fff001fee00 = v8078;

    // 0x141d48ce3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = t800;
    *(uint8_t*)0x7fff001fee0e = t801;
    *(uint8_t*)0x7fff001fee0d = t802;
    *(uint8_t*)0x7fff001fee0c = t803;
    *(uint8_t*)0x7fff001fee0b = t804;
    *(uint8_t*)0x7fff001fee0a = t805;
    *(uint8_t*)0x7fff001fee09 = t806;
    *(uint64_t*)0x7fff001fee08 = v8097;

    // 0x141d48d29: cmp r10, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x141d48d34: and ecx, edi
    *(bytes<0>*)<sym> = t808;

    // 0x141d48dec: mov eax, r14d
    *(bytes<0>*)<sym> = t809;

    // 0x141d48def: and eax, r15d
    *(bytes<0>*)<sym> = t810;

    // 0x141d48df2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feddf = t811;
    *(uint8_t*)0x7fff001fedde = t812;
    *(uint8_t*)0x7fff001feddd = t813;
    *(uint8_t*)0x7fff001feddc = t814;
    *(uint8_t*)0x7fff001feddb = t815;
    *(uint8_t*)0x7fff001fedda = t816;
    *(uint8_t*)0x7fff001fedd9 = t817;
    *(uint64_t*)0x7fff001fedd8 = v8409;

    // 0x141d48e06: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001fedf7 = t818;
    *(uint8_t*)0x7fff001fedf6 = t819;
    *(uint8_t*)0x7fff001fedf5 = t820;
    *(uint8_t*)0x7fff001fedf4 = t821;
    *(uint8_t*)0x7fff001fedf3 = t822;
    *(uint8_t*)0x7fff001fedf2 = t823;
    *(uint8_t*)0x7fff001fedf1 = t824;
    *(uint64_t*)0x7fff001fedf0 = v8212;

    // 0x141d48e5f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x42899255611087d4;

    // 0x141d48e83: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee17 = t825;
    *(uint8_t*)0x7fff001fee16 = t826;
    *(uint8_t*)0x7fff001fee15 = t827;
    *(uint8_t*)0x7fff001fee14 = t828;
    *(uint8_t*)0x7fff001fee13 = t829;
    *(uint8_t*)0x7fff001fee12 = t830;
    *(uint8_t*)0x7fff001fee11 = t831;
    *(uint64_t*)0x7fff001fee10 = v7045;

    // 0x141d48e98: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8610;

    // 0x141d48ea9: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fede7 = 0x52;
    *(uint8_t*)0x7fff001fede6 = 0x58;
    *(uint8_t*)0x7fff001fede5 = 0x2c;
    *(uint8_t*)0x7fff001fede4 = 0xa;
    *(uint8_t*)0x7fff001fede3 = 0xa8;
    *(uint8_t*)0x7fff001fede2 = 0x58;
    *(uint8_t*)0x7fff001fede1 = 0x60;
    *(uint64_t*)0x7fff001fede0 = v8639;

    // 0x141d48f7c: mov ebx, r9d
    *(bytes<0>*)<sym> = t832;

    // 0x141d48f8f: movzx esi, bl
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x141d48f92: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fee1f = t835;
    *(uint8_t*)0x7fff001fee1e = t836;
    *(uint8_t*)0x7fff001fee1d = t837;
    *(uint8_t*)0x7fff001fee1c = t838;
    *(uint8_t*)0x7fff001fee1b = t839;
    *(uint8_t*)0x7fff001fee1a = t840;
    *(uint8_t*)0x7fff001fee19 = t841;
    *(uint64_t*)0x7fff001fee18 = v8910;

    // 0x141d48fdc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x57d6f7029da5ec25;

    // 0x141d48ff0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee78 = v9017;

    // 0x141d49029: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee37 = t842;
    *(uint8_t*)0x7fff001fee36 = t843;
    *(uint8_t*)0x7fff001fee35 = t844;
    *(uint8_t*)0x7fff001fee34 = t845;
    *(uint8_t*)0x7fff001fee33 = t846;
    *(uint8_t*)0x7fff001fee32 = t847;
    *(uint8_t*)0x7fff001fee31 = t848;
    *(uint64_t*)0x7fff001fee30 = v8923;

    // 0x141d4912c: mov ebx, r15d
    *(bytes<0>*)<sym> = t849;

    // 0x141d49146: movzx edx, bl
    *(bytes<0>*)<sym> = t850;
    *(bytes<0>*)<sym> = t851;

    // 0x141d49149: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee2f = t852;
    *(uint8_t*)0x7fff001fee2e = t853;
    *(uint8_t*)0x7fff001fee2d = t854;
    *(uint8_t*)0x7fff001fee2c = t855;
    *(uint8_t*)0x7fff001fee2b = t856;
    *(uint8_t*)0x7fff001fee2a = t857;
    *(uint8_t*)0x7fff001fee29 = t858;
    *(uint64_t*)0x7fff001fee28 = v9433;

    // 0x141d4918f: mov qword ptr [r13 + rbx], rcx
    *(uint8_t*)0x7fff001fedb7 = t859;
    *(uint8_t*)0x7fff001fedb6 = t860;
    *(uint8_t*)0x7fff001fedb5 = t861;
    *(uint8_t*)0x7fff001fedb4 = t862;
    *(uint8_t*)0x7fff001fedb3 = t863;
    *(uint8_t*)0x7fff001fedb2 = t864;
    *(uint8_t*)0x7fff001fedb1 = t865;
    *(uint64_t*)0x7fff001fedb0 = v9506;

    // 0x141d49194: and r10d, r15d
    *(bytes<0>*)<sym> = t866;

    // 0x141d4920d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee7f = t867;
    *(uint8_t*)0x7fff001fee7e = t868;
    *(uint8_t*)0x7fff001fee7d = t869;
    *(uint8_t*)0x7fff001fee7c = t870;
    *(uint8_t*)0x7fff001fee7b = t839;
    *(uint8_t*)0x7fff001fee7a = t840;
    *(uint8_t*)0x7fff001fee79 = t841;
    *(uint64_t*)0x7fff001fee78 = v9677;

    // 0x141d49237: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t871;
    *(uint8_t*)0x7fff001fee6e = t872;
    *(uint8_t*)0x7fff001fee6d = t873;
    *(uint8_t*)0x7fff001fee6c = t874;
    *(uint8_t*)0x7fff001fee6b = t875;
    *(uint8_t*)0x7fff001fee6a = t876;
    *(uint8_t*)0x7fff001fee69 = t877;
    *(uint64_t*)0x7fff001fee68 = v9741;

    // 0x141d4923f: movzx edx, r8w
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x141d49243: shr edx, 1
    *(bytes<0>*)<sym> = t880;

    // 0x141d49251: and edi, 0xffff8000
    *(bytes<0>*)<sym> = t881;

    // 0x141d49257: or edi, edx
    *(bytes<0>*)<sym> = t882;

    // 0x141d49259: shl r8d, 0x1f
    *(bytes<0>*)<sym> = t883;

    // 0x141d49277: mov r11d, edx
    *(bytes<0>*)<sym> = t884;

    // 0x141d4927a: and r11d, 0xa0372f75
    *(bytes<0>*)<sym> = t885;

    // 0x141d492a8: shr edi, 1
    *(bytes<0>*)<sym> = t886;

    // 0x141d492aa: lea r11d, [rdi + rcx]
    *(bytes<0>*)<sym> = t887;

    // 0x141d492ae: and edi, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x141d492b0: sub r11d, edi
    *(bytes<0>*)<sym> = t889;

    // 0x141d492e1: cmp rsi, r14
    *(bytes<0>*)<sym> = t890;

    // 0x141d492e4: adc r11d, 0
    *(bytes<0>*)<sym> = t891;

    // 0x141d492ef: cmp rsi, rbx
    *(bytes<0>*)<sym> = t892;

    // 0x141d4930b: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee9f = t893;
    *(uint8_t*)0x7fff001fee9e = t894;
    *(uint8_t*)0x7fff001fee9d = t895;
    *(uint8_t*)0x7fff001fee9c = t896;
    *(uint8_t*)0x7fff001fee9b = t897;
    *(uint8_t*)0x7fff001fee9a = t898;
    *(uint8_t*)0x7fff001fee99 = t899;
    *(uint64_t*)0x7fff001fee98 = v9621;

    // 0x141d4930f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001feea7 = t900;
    *(uint8_t*)0x7fff001feea6 = t901;
    *(uint8_t*)0x7fff001feea5 = t902;
    *(uint8_t*)0x7fff001feea4 = t903;
    *(uint8_t*)0x7fff001feea3 = t904;
    *(uint8_t*)0x7fff001feea2 = t905;
    *(uint8_t*)0x7fff001feea1 = t906;
    *(uint64_t*)0x7fff001feea0 = v9897;

    // 0x141d49314: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001feecf = t907;
    *(uint8_t*)0x7fff001feece = t908;
    *(uint8_t*)0x7fff001feecd = t909;
    *(uint8_t*)0x7fff001feecc = t910;
    *(uint8_t*)0x7fff001feecb = t911;
    *(uint8_t*)0x7fff001feeca = t912;
    *(uint8_t*)0x7fff001feec9 = t913;
    *(uint64_t*)0x7fff001feec8 = v9960;

    // 0x141d49319: sbb r11d, 0
    *(bytes<0>*)<sym> = t914;

    // 0x141d49321: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001fef27 = t915;
    *(uint8_t*)0x7fff001fef26 = t916;
    *(uint8_t*)0x7fff001fef25 = t917;
    *(uint8_t*)0x7fff001fef24 = t918;
    *(uint8_t*)0x7fff001fef23 = t919;
    *(uint8_t*)0x7fff001fef22 = t920;
    *(uint8_t*)0x7fff001fef21 = t921;
    *(uint64_t*)0x7fff001fef20 = v10082;

    // 0x141d49329: lea eax, [r14 + r11*2]
    *(bytes<0>*)<sym> = t922;

    // 0x141d4932d: and eax, 0x68dee1f7
    *(bytes<0>*)<sym> = t923;

    // 0x141d4933c: cmp r9, rdi
    *(bytes<0>*)<sym> = t924;

    // 0x141d4933f: adc r11d, 0
    *(bytes<0>*)<sym> = t925;

    // 0x141d49346: cmp r9, rdx
    *(bytes<0>*)<sym> = t926;

    // 0x141d49349: sbb r11d, eax
    *(bytes<0>*)<sym> = t927;

    // 0x141d4934c: add r11d, 0x346f70fb
    *(bytes<0>*)<sym> = t928;

    // 0x141d49364: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef87 = t929;
    *(uint8_t*)0x7fff001fef86 = t930;
    *(uint8_t*)0x7fff001fef85 = t931;
    *(uint8_t*)0x7fff001fef84 = t932;
    *(uint8_t*)0x7fff001fef83 = t933;
    *(uint8_t*)0x7fff001fef82 = t934;
    *(uint8_t*)0x7fff001fef81 = t935;
    *(uint64_t*)0x7fff001fef80 = v10185;

    // 0x141d4937a: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef8f = t936;
    *(uint8_t*)0x7fff001fef8e = t937;
    *(uint8_t*)0x7fff001fef8d = t938;
    *(uint8_t*)0x7fff001fef8c = t939;
    *(uint8_t*)0x7fff001fef8b = t940;
    *(uint8_t*)0x7fff001fef8a = t941;
    *(uint8_t*)0x7fff001fef89 = t942;
    *(uint64_t*)0x7fff001fef88 = v10218;

    // 0x141d49393: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff00f = t943;
    *(uint8_t*)0x7fff001ff00e = t944;
    *(uint8_t*)0x7fff001ff00d = t945;
    *(uint8_t*)0x7fff001ff00c = t946;
    *(uint8_t*)0x7fff001ff00b = t947;
    *(uint8_t*)0x7fff001ff00a = t948;
    *(uint8_t*)0x7fff001ff009 = t949;
    *(uint64_t*)0x7fff001ff008 = v10253;

    // 0x141d493e1: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff037 = t950;
    *(uint8_t*)0x7fff001ff036 = t951;
    *(uint8_t*)0x7fff001ff035 = t952;
    *(uint8_t*)0x7fff001ff034 = t953;
    *(uint8_t*)0x7fff001ff033 = t954;
    *(uint8_t*)0x7fff001ff032 = t955;
    *(uint8_t*)0x7fff001ff031 = t956;
    *(uint64_t*)0x7fff001ff030 = v10326;

    // 0x141d4943a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t957;
    *(uint8_t*)0x7fff001ff03e = t958;
    *(uint8_t*)0x7fff001ff03d = t959;
    *(uint8_t*)0x7fff001ff03c = t960;
    *(uint8_t*)0x7fff001ff03b = t961;
    *(uint8_t*)0x7fff001ff03a = t962;
    *(uint8_t*)0x7fff001ff039 = t963;
    *(uint64_t*)0x7fff001ff038 = v10418;

    // 0x141d4945d: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff047 = t964;
    *(uint8_t*)0x7fff001ff046 = t965;
    *(uint8_t*)0x7fff001ff045 = t966;
    *(uint8_t*)0x7fff001ff044 = t967;
    *(uint8_t*)0x7fff001ff043 = t968;
    *(uint8_t*)0x7fff001ff042 = t969;
    *(uint8_t*)0x7fff001ff041 = t970;
    *(uint64_t*)0x7fff001ff040 = v10459;

    // 0x14047d2a1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x47;
    *(uint8_t*)0x7fff001fee91 = 0xd2;
    *(uint64_t*)0x7fff001fee90 = 0x14047d2a6;
```
