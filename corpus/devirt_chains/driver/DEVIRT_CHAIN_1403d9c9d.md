# Devirtualized pseudocode — chain driver_1403d9c9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9c9d` |
| seed | `0x42db1fdb263c00d0` |
| insns_emulated | `1395` |
| expected_insns | `1334` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404794d7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1220 |
| raw mem_writes | 1599 |
| stmts after lifting | 2819 |
| constant-only writes before fold | 1407 |
| constant-only writes after fold  | 1407 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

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
    t1 = (v3116 - v2967)
    t2 = concat(extract<63:8>(v2055), 0x0)
    t3 = concat(extract<63:8>(v2403), 0x0)
    t4 = (v3191 - v3126)
    t5 = (v3193 + v3184)
    t6 = (v3243 + v3235)
    t7 = (v3412 ^ v3408)
    t8 = (v3414 * v3408)
    t9 = (v3425 >> 0x3c)
   t10 = (v3434 >> 0x20)
   t11 = (v3436 >> (zext<64>(extract<7:0>(v3427)) & 0x3f))
   t12 = (v3452 ^ v3450)
   t13 = (v3456 * v3450)
   t14 = (v3467 >> 0x3c)
   t15 = (v3476 >> 0x20)
   t16 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t17 = (v3443 ^ v3421)
   t18 = (v3492 * v3408)
   t19 = (v3485 ^ v3463)
   t20 = (v3503 * v3450)
   t21 = (v3499 ^ v3510)
   t22 = (v3521 + v3514)
   t23 = (v3533 ^ v3531)
   t24 = (v3535 * v3531)
   t25 = (v3546 >> 0x3c)
   t26 = (v3555 >> 0x20)
   t27 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t28 = (v3564 ^ v3542)
   t29 = (v3571 * v3531)
   t30 = (v3578 ^ v3510)
   t31 = (v3589 ^ v3582)
   t32 = (v3600 ^ v3598)
   t33 = (v3602 * v3598)
   t34 = (v3613 >> 0x3c)
   t35 = (v3622 >> 0x20)
   t36 = (v3624 >> (zext<64>(extract<7:0>(v3615)) & 0x3f))
   t37 = (v3631 ^ v3609)
   t38 = (v3638 * v3598)
   t39 = (v3645 ^ v3510)
   t40 = (v3656 ^ v3649)
   t41 = (v3658 | v3591)
   t42 = concat(0x0, ((v3677 == 1) ? 0x1 : 0x0))
   t43 = (v3683 ^ v3681)
   t44 = (v3685 * v3681)
   t45 = (v3696 >> 0x3c)
   t46 = (v3705 >> 0x20)
   t47 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t48 = (v3714 ^ v3692)
   t49 = (v3721 * v3681)
   t50 = (v3728 ^ v3510)
   t51 = concat(0x0, ((v3747 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3757)
   t53 = (v3758 * v3523)
   t54 = (v3976 - v3769)
   t55 = (v3978 + 0x126)
   t56 = (v4005 + v3769)
   t57 = (v4212 - v4204)
   t58 = (v4222 + v4214)
   t59 = zext<?>(v4435)
   t60 = (v4445 - v4236)
   t61 = (v4638 - v4236)
   t62 = (v4665 ^ v4661)
   t63 = (v4667 * v4661)
   t64 = (v4678 >> 0x3c)
   t65 = (v4687 >> 0x20)
   t66 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
   t67 = (v4703 + v4653)
   t68 = (v4696 ^ v4674)
   t69 = (v4713 * v4661)
   t70 = (v4726 ^ v4724)
   t71 = (v4728 * v4724)
   t72 = (v4739 >> 0x3c)
   t73 = (v4748 >> 0x20)
   t74 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t75 = (v4757 ^ v4735)
   t76 = (v4764 * v4724)
   t77 = (v4771 ^ v4720)
   t78 = (v4782 ^ v4775)
   t79 = (v4793 ^ v4791)
   t80 = (v4795 * v4791)
   t81 = (v4806 >> 0x3c)
   t82 = (v4815 >> 0x20)
   t83 = (v4817 >> (zext<64>(extract<7:0>(v4808)) & 0x3f))
   t84 = (v4824 ^ v4802)
   t85 = (v4831 * v4791)
   t86 = (v4838 ^ v4720)
   t87 = (v4849 ^ v4842)
   t88 = (v4881 - v4873)
   t89 = (v4851 | v4784)
   t90 = concat(extract<63:8>(v4784), ((v4913 == 1) ? 0x1 : 0x0))
   t91 = (v4919 ^ v4917)
   t92 = (v4921 * v4917)
   t93 = (v4932 >> 0x3c)
   t94 = (v4941 >> 0x20)
   t95 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t96 = concat(extract<63:8>(v4784), 0x0)
   t97 = (v4950 ^ v4928)
   t98 = (v4964 * v4917)
   t99 = (v4971 ^ v4720)
  t100 = concat(0x0, ((v4997 == 1) ? 0x1 : 0x0))
  t101 = (v4663 ^ v5001)
  t102 = (v5003 * v5001)
  t103 = (v5014 >> 0x3c)
  t104 = (v5023 >> 0x20)
  t105 = (v5025 >> (zext<64>(extract<7:0>(v5016)) & 0x3f))
  t106 = (v5032 ^ v5010)
  t107 = (v5048 * v5001)
  t108 = (v5055 ^ v4720)
  t109 = (v5059 - v4236)
  t110 = (v5098 + v5090)
  t111 = (v4873 + v5108)
  t112 = (v5126 + v5118)
  t113 = (v5157 - v5150)
  t114 = (v5167 + v5159)
  t115 = (v5179 + v5241)
  t116 = (v5288 - v5286)
  t117 = (v5302 - v5286)
  t118 = (v5522 - v5532)
  t119 = (v5542 + v5534)
  t120 = (v5566 + v5554)
  t121 = (v5568 + v5562)
  t122 = (v5721 + v5140)
  t123 = (v5253 + v5749)
  t124 = zext<?>(v5835)
  t125 = zext<?>(v5896)
  t126 = zext<?>(v5987)
  t127 = zext<?>(v6048)
  t128 = zext<?>(v6079)
  t129 = zext<?>(v6110)
  t130 = zext<?>(v6291)
  t131 = zext<?>(v6382)
  t132 = zext<?>(v6443)
  t133 = zext<?>(v6534)
  t134 = (v5755 + v5749)
  t135 = (v6557 & 0xfffffffffffffff0)
  t136 = (v6568 - 0x8)
  t137 = (v6587 + v6585)
  t138 = (v6608 + v6585)
  t139 = (v6589 + 0x140003dc3)
  t140 = (v6637 + v6629)
  t141 = (v6575 - 0x8)
  t142 = (v6649 - 0xa0)
  t143 = concat(0x0, (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0))
  t144 = (0xffffffffffffff60 + v6661)
  t145 = (v6753 - v6751)
  t146 = (v6763 ^ v6714)
  t147 = (v6765 + v6755)
  t148 = (v6780 + v6772)
  t149 = (v6782 * v6747)
  t150 = (v6846 ^ v6714)
  t151 = (v6855 + v6848)
  t152 = (v6867 ^ v6714)
  t153 = (v6876 + v6869)
  t154 = (v6755 + v6865)
  t155 = (v6886 * v6747)
  t156 = (v6909 ^ v6714)
  t157 = (v6918 - v6751)
  t158 = (v6933 + v6911)
  t159 = (v6949 + v6941)
  t160 = (v6951 * v6747)
  t161 = (v6865 + v6749)
  t162 = (v6982 - v6833)
  t163 = concat(0x0, (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((~(v7028) & ~(v7032)) == 1) ? 0x1 : 0x0))
  t165 = concat(0x14044b1, ((v7040 == 1) ? 0x1 : 0x0))
  t166 = (v7048 ^ v6714)
  t167 = (v7057 - v6992)
  t168 = (v7059 + v7050)
  t169 = concat(0x14044b1, (((v7040 == 1) ? 0x1 : 0x0) | (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0)))
  t170 = zext<?>(v7096)
  t171 = (v6984 * v7097)
  t172 = (v7080 - v7099)
  t173 = (v7111 + v7103)
  t174 = (v7121 ^ v6714)
  t175 = (v7130 ^ v6714)
  t176 = (v7132 + v6920)
  t177 = (v7139 - v7123)
  t178 = (v7155 + v7147)
  t179 = (v7165 + v7123)
  t180 = (v7157 * v6747)
  t181 = (v7167 + v7175)
  t182 = (v7099 + v7067)
  t183 = (v7113 * v6747)
  t184 = (v7210 ^ v6714)
  t185 = (v6751 - v6749)
  t186 = (v7230 - v7212)
  t187 = (v7246 + v7238)
  t188 = (v7248 * v7097)
  t189 = (v7212 + v6749)
  t190 = (v7260 + v7256)
  t191 = (v7280 ^ v7276)
  t192 = (v7282 * v7276)
  t193 = (v7293 >> 0x3c)
  t194 = (v7302 >> 0x20)
  t195 = (v7304 >> (zext<64>(extract<7:0>(v7295)) & 0x3f))
  t196 = (v7320 ^ v7318)
  t197 = (v7324 * v7318)
  t198 = (v7335 >> 0x3c)
  t199 = (v7344 >> 0x20)
  t200 = (v7346 >> (zext<64>(extract<7:0>(v7337)) & 0x3f))
  t201 = (v7311 ^ v7289)
  t202 = (v7360 * v7276)
  t203 = (v7353 ^ v7331)
  t204 = (v7371 * v7318)
  t205 = (v7367 ^ v7378)
  t206 = (v7389 + v7382)
  t207 = (v7401 ^ v7399)
  t208 = (v7403 * v7399)
  t209 = (v7414 >> 0x3c)
  t210 = (v7423 >> 0x20)
  t211 = (v7425 >> (zext<64>(extract<7:0>(v7416)) & 0x3f))
  t212 = (v7432 ^ v7410)
  t213 = (v7439 * v7399)
  t214 = (v7446 ^ v7378)
  t215 = (v7457 ^ v7450)
  t216 = (v7468 ^ v7466)
  t217 = (v7470 * v7466)
  t218 = (v7481 >> 0x3c)
  t219 = (v7490 >> 0x20)
  t220 = (v7492 >> (zext<64>(extract<7:0>(v7483)) & 0x3f))
  t221 = (v7499 ^ v7477)
  t222 = (v7506 * v7466)
  t223 = (v7513 ^ v7378)
  t224 = (v7524 ^ v7517)
  t225 = (v7526 | v7459)
  t226 = concat(0x0, ((v7545 == 1) ? 0x1 : 0x0))
  t227 = (v7551 ^ v7549)
  t228 = (v7553 * v7549)
  t229 = (v7564 >> 0x3c)
  t230 = (v7573 >> 0x20)
  t231 = (v7575 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
  t232 = (v7582 ^ v7560)
  t233 = (v7589 * v7549)
  t234 = (v7596 ^ v7378)
  t235 = concat(0x0, ((v7615 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7625)
  t237 = (v7626 * v7391)
  t238 = (v7641 ^ v7639)
  t239 = (v7643 * v7639)
  t240 = (v7654 >> 0x3c)
  t241 = (v7663 >> 0x20)
  t242 = (v7665 >> (zext<64>(extract<7:0>(v7656)) & 0x3f))
  t243 = (v7672 ^ v7650)
  t244 = (v7688 ^ v7686)
  t245 = (v7690 * v7686)
  t246 = (v7701 >> 0x3c)
  t247 = (v7710 >> 0x20)
  t248 = (v7712 >> (zext<64>(extract<7:0>(v7703)) & 0x3f))
  t249 = (v7679 * v7639)
  t250 = (v7719 ^ v7697)
  t251 = (v7730 * v7686)
  t252 = (v7726 ^ v7737)
  t253 = (v7750 ^ v7748)
  t254 = (v7752 * v7748)
  t255 = (v7763 >> 0x3c)
  t256 = (v7772 >> 0x20)
  t257 = (v7774 >> (zext<64>(extract<7:0>(v7765)) & 0x3f))
  t258 = (v7788 ^ v7741)
  t259 = (v7781 ^ v7759)
  t260 = (v7797 * v7748)
  t261 = (v7804 ^ v7737)
  t262 = (v7815 ^ v7808)
  t263 = zext<?>(v7824)
  t264 = zext<?>(v7827)
  t265 = (v7846 - v7637)
  t266 = (v7848 + 0x126)
  t267 = (v7867 * v7828)
  t268 = (v7817 | v7790)
  t269 = concat(0x0, ((v7884 == 1) ? 0x1 : 0x0))
  t270 = (v7890 ^ v7888)
  t271 = (v7903 * v7888)
  t272 = (v7914 >> 0x3c)
  t273 = (v7923 >> 0x20)
  t274 = (v7925 >> (zext<64>(extract<7:0>(v7916)) & 0x3f))
  t275 = (v7932 ^ v7910)
  t276 = (v7939 * v7888)
  t277 = concat(0x0, ((((~(v7028) & ~(v7032)) == 1) ? 0x1 : 0x0) & ((v7884 == 1) ? 0x1 : 0x0)))
  t278 = (v7946 ^ v7737)
  t279 = concat(0x0, ((v7979 == 1) ? 0x1 : 0x0))
  t280 = (v7987 ^ v7985)
  t281 = (v7989 * v7985)
  t282 = (v8000 >> 0x3c)
  t283 = (v8009 >> 0x20)
  t284 = (v8011 >> (zext<64>(extract<7:0>(v8002)) & 0x3f))
  t285 = zext<?>(v8026)
  t286 = zext<?>(v8029)
  t287 = (v8018 ^ v7996)
  t288 = (v8048 * v7985)
  t289 = (v8055 ^ v7737)
  t290 = (v7875 + v7637)
  t291 = (v8085 - v8077)
  t292 = (v8095 + v8087)
  t293 = (v8097 * v8030)
  t294 = (v8105 + v8077)
  t295 = zext<?>(v8306)
  t296 = zext<?>(v8309)
  t297 = concat(extract<63:8>(v8307), (extract<7:0>(v6714) & (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0)))
  t298 = (v8319 - v8109)
  t299 = zext<?>(v8330)
  t300 = (v8321 * v8331)
  t301 = (v8514 - v8109)
  t302 = (v8521 - v8344)
  t303 = (v8541 ^ v8537)
  t304 = (v8543 * v8537)
  t305 = (v8554 >> 0x3c)
  t306 = (v8563 >> 0x20)
  t307 = (v8565 >> (zext<64>(extract<7:0>(v8556)) & 0x3f))
  t308 = (v8579 + v8529)
  t309 = (v8572 ^ v8550)
  t310 = (v8589 * v8537)
  t311 = (v8602 ^ v8600)
  t312 = (v8604 * v8600)
  t313 = (v8615 >> 0x3c)
  t314 = (v8624 >> 0x20)
  t315 = (v8626 >> (zext<64>(extract<7:0>(v8617)) & 0x3f))
  t316 = (v8633 ^ v8611)
  t317 = (v8640 * v8600)
  t318 = (v8647 ^ v8596)
  t319 = (v8658 ^ v8651)
  t320 = (v8669 ^ v8667)
  t321 = (v8671 * v8667)
  t322 = (v8682 >> 0x3c)
  t323 = (v8691 >> 0x20)
  t324 = (v8693 >> (zext<64>(extract<7:0>(v8684)) & 0x3f))
  t325 = (v8700 ^ v8678)
  t326 = (v8707 * v8667)
  t327 = (v8714 ^ v8596)
  t328 = (v8725 ^ v8718)
  t329 = zext<?>(v8738)
  t330 = concat(extract<63:8>(v8739), (extract<7:0>(v6714) & (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0)))
  t331 = (v8748 + v8109)
  t332 = (v8758 - v8750)
  t333 = zext<?>(v8769)
  t334 = (v8760 * v8770)
  t335 = (v8727 | v8660)
  t336 = concat(extract<63:8>(v8660), ((v8792 == 1) ? 0x1 : 0x0))
  t337 = (v8798 ^ v8796)
  t338 = (v8800 * v8796)
  t339 = (v8811 >> 0x3c)
  t340 = (v8820 >> 0x20)
  t341 = (v8822 >> (zext<64>(extract<7:0>(v8813)) & 0x3f))
  t342 = concat(extract<63:8>(v8660), (((v8792 == 1) ? 0x1 : 0x0) & (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0)))
  t343 = (v8829 ^ v8807)
  t344 = (v8843 * v8796)
  t345 = (v8850 ^ v8596)
  t346 = concat(0x0, ((v8876 == 1) ? 0x1 : 0x0))
  t347 = (v8539 ^ v8880)
  t348 = (v8882 * v8880)
  t349 = (v8893 >> 0x3c)
  t350 = (v8902 >> 0x20)
  t351 = (v8904 >> (zext<64>(extract<7:0>(v8895)) & 0x3f))
  t352 = zext<?>(v8919)
  t353 = zext<?>(v8922)
  t354 = (v8911 ^ v8889)
  t355 = (v8930 * v8880)
  t356 = (v8937 ^ v8596)
  t357 = (v8941 - v8109)
  t358 = (v8948 - v8344)
  t359 = (v8964 - v8783)
  t360 = (v8980 + v8972)
  t361 = (v8750 + v8990)
  t362 = (v8992 + v8783)
  t363 = (v9008 + v9000)
  t364 = (v8982 * v8923)
  t365 = (v9010 + v9018)
  t366 = (v9030 ^ v6714)
  t367 = (v9039 - v9032)
  t368 = (v9049 + v9041)
  t369 = (v9059 + v9032)
  t370 = (v9069 ^ v6714)
  t371 = (v9078 ^ v6714)
  t372 = (v9087 ^ v6714)
  t373 = zext<?>(v9096)
  t374 = concat(extract<63:8>(v9097), ~(extract<7:0>(v6714)))
  t375 = concat(extract<63:8>(v9097), (~(extract<7:0>(v6714)) | ((v6720 == 1) ? 0x1 : 0x0)))
  t376 = zext<?>(v9109)
  t377 = zext<?>(v9112)
  t378 = (v9113 | v8923)
  t379 = (v9051 * v9120)
  t380 = (v9061 + v9127)
  t381 = -(v9172)
  t382 = (v9176 * v9165)
  t383 = (v9188 - v9172)
  t384 = (v9190 - v9184)
  t385 = (v9198 * v9206)
  t386 = (v9208 + v9184)
  t387 = (v9172 + v9212)
  t388 = -(v9212)
  t389 = (v9228 * v8923)
  t390 = (v9236 + v9220)
  t391 = (v9263 - v9071)
  t392 = (v9281 + v9279)
  t393 = (v9283 * v9120)
  t394 = (v9071 + v9261)
  t395 = (v9303 + v9295)
  t396 = (v9305 + v9291)
  t397 = (v9332 - v9080)
  t398 = (v9342 + v9334)
  t399 = (v9352 + v9080)
  t400 = (v9362 | v9364)
  t401 = (v9344 * v9366)
  t402 = (v9354 + v9373)
  t403 = (v9396 + v9398)
  t404 = (v9089 - v9400)
  t405 = (v9408 - v9418)
  t406 = (v9428 + v9420)
  t407 = (v9438 + v9416)
  t408 = (v9430 * v9366)
  t409 = (v9452 + v9440)
  t410 = (v9454 + v9448)
  t411 = (v9481 + v8059)
  t412 = (v9483 * v9364)
  t413 = (v9491 + v9440)
  t414 = (v9495 + 0x1e3cc)
  t415 = (v9522 * v9366)
  t416 = (v9524 * v9530)
  t417 = (v9536 + v9532)
  t418 = (v9538 * v9165)
  t419 = (v8923 | v9206)
  t420 = (v9532 - v9546)
  t421 = (v9567 + v9565)
  t422 = (v9569 * v9550)
  t423 = (v9526 + v9398)
  t424 = (v9581 + v9546)
  t425 = (v9589 + v9577)
  t426 = (v9605 + v9597)
  t427 = (v9607 + v9022)
  t428 = (v6663 + 0xa0)
  t429 = (v9623 + 0x8)
  t430 = (v9635 - 0x8)
  t431 = (v9637 + 0x8)
  t432 = (0x1c0 + v9712)
  t433 = (v9713 + 0x8)
  t434 = extract<63:56>(v2048)
  t435 = extract<55:48>(v2048)
  t436 = extract<47:40>(v2048)
  t437 = extract<39:32>(v2048)
  t438 = extract<31:24>(v2048)
  t439 = extract<23:16>(v2048)
  t440 = extract<15:8>(v2048)
  t441 = extract<63:56>(v2050)
  t442 = extract<55:48>(v2050)
  t443 = extract<47:40>(v2050)
  t444 = extract<39:32>(v2050)
  t445 = extract<31:24>(v2050)
  t446 = extract<23:16>(v2050)
  t447 = extract<15:8>(v2050)
  t448 = extract<63:56>(v2054)
  t449 = extract<55:48>(v2054)
  t450 = extract<47:40>(v2054)
  t451 = extract<39:32>(v2054)
  t452 = extract<31:24>(v2054)
  t453 = extract<23:16>(v2054)
  t454 = extract<15:8>(v2054)
  t455 = extract<63:56>(v2058)
  t456 = extract<55:48>(v2058)
  t457 = extract<47:40>(v2058)
  t458 = extract<39:32>(v2058)
  t459 = extract<31:24>(v2058)
  t460 = extract<23:16>(v2058)
  t461 = extract<15:8>(v2058)
  t462 = extract<63:56>(v2056)
  t463 = extract<55:48>(v2056)
  t464 = extract<47:40>(v2056)
  t465 = extract<39:32>(v2056)
  t466 = extract<31:24>(v2056)
  t467 = extract<23:16>(v2056)
  t468 = extract<15:8>(v2056)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2053)
  t477 = extract<55:48>(v2053)
  t478 = extract<47:40>(v2053)
  t479 = extract<39:32>(v2053)
  t480 = extract<31:24>(v2053)
  t481 = extract<23:16>(v2053)
  t482 = extract<15:8>(v2053)
  t483 = extract<63:56>(v2055)
  t484 = extract<55:48>(v2055)
  t485 = extract<47:40>(v2055)
  t486 = extract<39:32>(v2055)
  t487 = extract<31:24>(v2055)
  t488 = extract<23:16>(v2055)
  t489 = extract<15:8>(v2055)
  t490 = extract<63:56>(v2057)
  t491 = extract<55:48>(v2057)
  t492 = extract<47:40>(v2057)
  t493 = extract<39:32>(v2057)
  t494 = extract<31:24>(v2057)
  t495 = extract<23:16>(v2057)
  t496 = extract<15:8>(v2057)
  t497 = extract<63:56>(v2403)
  t498 = extract<55:48>(v2403)
  t499 = extract<47:40>(v2403)
  t500 = extract<39:32>(v2403)
  t501 = extract<31:24>(v2403)
  t502 = extract<23:16>(v2403)
  t503 = extract<15:8>(v2403)
  t504 = extract<63:56>(v2059)
  t505 = extract<55:48>(v2059)
  t506 = extract<47:40>(v2059)
  t507 = extract<39:32>(v2059)
  t508 = extract<31:24>(v2059)
  t509 = extract<23:16>(v2059)
  t510 = extract<15:8>(v2059)
  t511 = extract<63:56>(v2049)
  t512 = extract<55:48>(v2049)
  t513 = extract<47:40>(v2049)
  t514 = extract<39:32>(v2049)
  t515 = extract<31:24>(v2049)
  t516 = extract<23:16>(v2049)
  t517 = extract<15:8>(v2049)
  t518 = extract<63:56>(v2818)
  t519 = extract<55:48>(v2818)
  t520 = extract<47:40>(v2818)
  t521 = extract<39:32>(v2818)
  t522 = extract<31:24>(v2818)
  t523 = extract<23:16>(v2818)
  t524 = extract<15:8>(v2818)
  t525 = extract<63:56>(v2831)
  t526 = extract<55:48>(v2831)
  t527 = extract<47:40>(v2831)
  t528 = extract<39:32>(v2831)
  t529 = extract<31:24>(v2831)
  t530 = extract<23:16>(v2831)
  t531 = extract<15:8>(v2831)
  t532 = extract<63:56>(v2844)
  t533 = extract<55:48>(v2844)
  t534 = extract<47:40>(v2844)
  t535 = extract<39:32>(v2844)
  t536 = extract<31:24>(v2844)
  t537 = extract<23:16>(v2844)
  t538 = extract<15:8>(v2844)
  t539 = extract<63:56>(v3126)
  t540 = extract<55:48>(v3126)
  t541 = extract<47:40>(v3126)
  t542 = extract<39:32>(v3126)
  t543 = extract<31:24>(v3126)
  t544 = extract<23:16>(v3126)
  t545 = extract<15:8>(v3126)
  t546 = (v3732 - v3739)
  t547 = (extract<31:0>(v3755) & extract<31:0>(v3679))
  t548 = extract<63:56>(v3769)
  t549 = extract<55:48>(v3769)
  t550 = extract<47:40>(v3769)
  t551 = extract<39:32>(v3769)
  t552 = extract<31:24>(v3769)
  t553 = extract<23:16>(v3769)
  t554 = extract<15:8>(v3769)
  t555 = extract<31:0>(v3138)
  t556 = (v4975 - v4982)
  t557 = extract<63:56>(v5140)
  t558 = extract<55:48>(v5140)
  t559 = extract<47:40>(v5140)
  t560 = extract<39:32>(v5140)
  t561 = extract<31:24>(v5140)
  t562 = extract<23:16>(v5140)
  t563 = extract<15:8>(v5140)
  t564 = extract<63:56>(v5245)
  t565 = extract<55:48>(v5245)
  t566 = extract<47:40>(v5245)
  t567 = extract<39:32>(v5245)
  t568 = extract<31:24>(v5245)
  t569 = extract<23:16>(v5245)
  t570 = extract<15:8>(v5245)
  t571 = extract<63:56>(v5354)
  t572 = extract<55:48>(v5354)
  t573 = extract<47:40>(v5354)
  t574 = extract<39:32>(v5354)
  t575 = extract<31:24>(v5354)
  t576 = extract<23:16>(v5354)
  t577 = extract<15:8>(v5354)
  t578 = extract<63:56>(v5576)
  t579 = extract<55:48>(v5576)
  t580 = extract<47:40>(v5576)
  t581 = extract<39:32>(v5576)
  t582 = extract<31:24>(v5576)
  t583 = extract<23:16>(v5576)
  t584 = extract<15:8>(v5576)
  t585 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t586 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t587 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t588 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t589 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5436, v5437, v5438, v5439, v5440, v5441, v5442, v5443)
  t590 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t591 = concat(v5363, v5364, v5365, v5366, v5367, v5368, v5369, v5370, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t592 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t593 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t594 = concat(v5267, v5268, v5269, v5270, v5271, v5272, v5273, v5274, v5256, v5257, v5258, v5259, v5260, v5261, v5262, v5263)
  t595 = extract<63:56>(v6589)
  t596 = extract<55:48>(v6589)
  t597 = extract<47:40>(v6589)
  t598 = extract<39:32>(v6589)
  t599 = extract<31:24>(v6589)
  t600 = extract<23:16>(v6589)
  t601 = extract<15:8>(v6589)
  t602 = extract<63:56>(v6610)
  t603 = extract<55:48>(v6610)
  t604 = extract<47:40>(v6610)
  t605 = extract<39:32>(v6610)
  t606 = extract<31:24>(v6610)
  t607 = extract<23:16>(v6610)
  t608 = extract<15:8>(v6610)
  t609 = extract<63:56>(v5745)
  t610 = extract<55:48>(v5745)
  t611 = extract<47:40>(v5745)
  t612 = extract<39:32>(v5745)
  t613 = extract<31:24>(v5745)
  t614 = extract<23:16>(v5745)
  t615 = extract<15:8>(v5745)
  t616 = extract<63:56>(v6671)
  t617 = extract<55:48>(v6671)
  t618 = extract<47:40>(v6671)
  t619 = extract<39:32>(v6671)
  t620 = extract<31:24>(v6671)
  t621 = extract<23:16>(v6671)
  t622 = extract<15:8>(v6671)
  t623 = extract<63:56>(v6684)
  t624 = extract<55:48>(v6684)
  t625 = extract<47:40>(v6684)
  t626 = extract<39:32>(v6684)
  t627 = extract<31:24>(v6684)
  t628 = extract<23:16>(v6684)
  t629 = extract<15:8>(v6684)
  t630 = extract<63:56>(v6697)
  t631 = extract<55:48>(v6697)
  t632 = extract<47:40>(v6697)
  t633 = extract<39:32>(v6697)
  t634 = extract<31:24>(v6697)
  t635 = extract<23:16>(v6697)
  t636 = extract<15:8>(v6697)
  t637 = (v6714 - v6716)
  t638 = ((v6720 == 1) ? 0x1 : 0x0)
  t639 = (v6714 - v6730)
  t640 = extract<63:56>(v6712)
  t641 = extract<55:48>(v6712)
  t642 = extract<47:40>(v6712)
  t643 = extract<39:32>(v6712)
  t644 = extract<31:24>(v6712)
  t645 = extract<23:16>(v6712)
  t646 = extract<15:8>(v6712)
  t647 = extract<63:56>(v6710)
  t648 = extract<55:48>(v6710)
  t649 = extract<47:40>(v6710)
  t650 = extract<39:32>(v6710)
  t651 = extract<31:24>(v6710)
  t652 = extract<23:16>(v6710)
  t653 = extract<15:8>(v6710)
  t654 = extract<63:56>(v6878)
  t655 = extract<55:48>(v6878)
  t656 = extract<47:40>(v6878)
  t657 = extract<39:32>(v6878)
  t658 = extract<31:24>(v6878)
  t659 = extract<23:16>(v6878)
  t660 = extract<15:8>(v6878)
  t661 = extract<63:56>(v6963)
  t662 = extract<55:48>(v6963)
  t663 = extract<47:40>(v6963)
  t664 = extract<39:32>(v6963)
  t665 = extract<31:24>(v6963)
  t666 = extract<23:16>(v6963)
  t667 = extract<15:8>(v6963)
  t668 = (v6714 - v6994)
  t669 = (v6714 - v7017)
  t670 = (v6714 - v7036)
  t671 = extract<63:56>(v6992)
  t672 = extract<55:48>(v6992)
  t673 = extract<47:40>(v6992)
  t674 = extract<39:32>(v6992)
  t675 = extract<31:24>(v6992)
  t676 = extract<23:16>(v6992)
  t677 = extract<15:8>(v6992)
  t678 = (((v7040 == 1) ? 0x1 : 0x0) | (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t679 = zext<?>(v7095)
  t680 = extract<63:56>(v7179)
  t681 = extract<55:48>(v7179)
  t682 = extract<47:40>(v7179)
  t683 = extract<39:32>(v7179)
  t684 = extract<31:24>(v7179)
  t685 = extract<23:16>(v7179)
  t686 = extract<15:8>(v7179)
  t687 = (v7600 - v7607)
  t688 = (extract<31:0>(v7623) & extract<31:0>(v7547))
  t689 = extract<31:0>(v6714)
  t690 = (v7824 & extract<31:0>(v7034))
  t691 = extract<63:56>(v7828)
  t692 = extract<55:48>(v7828)
  t693 = extract<47:40>(v7828)
  t694 = extract<39:32>(v7828)
  t695 = extract<31:24>(v7827)
  t696 = extract<23:16>(v7827)
  t697 = extract<15:8>(v7827)
  t698 = extract<63:56>(v7637)
  t699 = extract<55:48>(v7637)
  t700 = extract<47:40>(v7637)
  t701 = extract<39:32>(v7637)
  t702 = extract<31:24>(v7637)
  t703 = extract<23:16>(v7637)
  t704 = extract<15:8>(v7637)
  t705 = extract<63:56>(v7619)
  t706 = extract<55:48>(v7619)
  t707 = extract<47:40>(v7619)
  t708 = extract<39:32>(v7619)
  t709 = extract<31:24>(v7619)
  t710 = extract<23:16>(v7619)
  t711 = extract<15:8>(v7619)
  t712 = (v7957 - v7964)
  t713 = ((((~(v7028) & ~(v7032)) == 1) ? 0x1 : 0x0) & ((v7884 == 1) ? 0x1 : 0x0))
  t714 = zext<?>(v8025)
  t715 = (extract<31:0>(v7983) & v8026)
  t716 = extract<63:56>(v8030)
  t717 = extract<55:48>(v8030)
  t718 = extract<47:40>(v8030)
  t719 = extract<39:32>(v8030)
  t720 = extract<31:24>(v8029)
  t721 = extract<23:16>(v8029)
  t722 = extract<15:8>(v8029)
  t723 = extract<63:56>(v8059)
  t724 = extract<55:48>(v8059)
  t725 = extract<47:40>(v8059)
  t726 = extract<39:32>(v8059)
  t727 = extract<31:24>(v8059)
  t728 = extract<23:16>(v8059)
  t729 = extract<15:8>(v8059)
  t730 = extract<31:0>(v7004)
  t731 = (extract<7:0>(v6714) & (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t732 = zext<?>(v8329)
  t733 = extract<63:56>(v8331)
  t734 = extract<55:48>(v8331)
  t735 = extract<47:40>(v8331)
  t736 = extract<39:32>(v8331)
  t737 = extract<31:24>(v8330)
  t738 = extract<23:16>(v8330)
  t739 = extract<15:8>(v8330)
  t740 = (extract<7:0>(v6714) & (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0))
  t741 = zext<?>(v8768)
  t742 = extract<63:56>(v8770)
  t743 = extract<55:48>(v8770)
  t744 = extract<47:40>(v8770)
  t745 = extract<39:32>(v8770)
  t746 = extract<31:24>(v8769)
  t747 = extract<23:16>(v8769)
  t748 = extract<15:8>(v8769)
  t749 = (v8854 - v8861)
  t750 = (((v8792 == 1) ? 0x1 : 0x0) & (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0))
  t751 = zext<?>(v8918)
  t752 = (extract<31:0>(v8878) & v8919)
  t753 = (~(extract<7:0>(v6714)) | ((v6720 == 1) ? 0x1 : 0x0))
  t754 = zext<?>(v9108)
  t755 = (v9109 & 0x1)
  t756 = extract<63:56>(v9022)
  t757 = extract<55:48>(v9022)
  t758 = extract<47:40>(v9022)
  t759 = extract<39:32>(v9022)
  t760 = extract<31:24>(v9022)
  t761 = extract<23:16>(v9022)
  t762 = extract<15:8>(v9022)
  t763 = extract<63:56>(v9131)
  t764 = extract<55:48>(v9131)
  t765 = extract<47:40>(v9131)
  t766 = extract<39:32>(v9131)
  t767 = extract<31:24>(v9131)
  t768 = extract<23:16>(v9131)
  t769 = extract<15:8>(v9131)
  t770 = extract<63:56>(v9240)
  t771 = extract<55:48>(v9240)
  t772 = extract<47:40>(v9240)
  t773 = extract<39:32>(v9240)
  t774 = extract<31:24>(v9240)
  t775 = extract<23:16>(v9240)
  t776 = extract<15:8>(v9240)
  t777 = extract<63:56>(v9313)
  t778 = extract<55:48>(v9313)
  t779 = extract<47:40>(v9313)
  t780 = extract<39:32>(v9313)
  t781 = extract<31:24>(v9313)
  t782 = extract<23:16>(v9313)
  t783 = extract<15:8>(v9313)
  t784 = extract<63:56>(v9377)
  t785 = extract<55:48>(v9377)
  t786 = extract<47:40>(v9377)
  t787 = extract<39:32>(v9377)
  t788 = extract<31:24>(v9377)
  t789 = extract<23:16>(v9377)
  t790 = extract<15:8>(v9377)
  t791 = extract<63:56>(v9462)
  t792 = extract<55:48>(v9462)
  t793 = extract<47:40>(v9462)
  t794 = extract<39:32>(v9462)
  t795 = extract<31:24>(v9462)
  t796 = extract<23:16>(v9462)
  t797 = extract<15:8>(v9462)
  t798 = extract<63:56>(v9503)
  t799 = extract<55:48>(v9503)
  t800 = extract<47:40>(v9503)
  t801 = extract<39:32>(v9503)
  t802 = extract<31:24>(v9503)
  t803 = extract<23:16>(v9503)
  t804 = extract<15:8>(v9503)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023ec06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401e21a1: mov rbp, rsp
    rbp = v2783;

    // 0x1401e21ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1401e21b3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1401e21bc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1401e21c5: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1401e21cd: mov rdi, r12
    rdi = v2673;

    // 0x1401e21d0: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x1401e21fd: mov r10, qword ptr [rdi + 0xa8]
    r10 = v2315;

    // 0x1401e220b: mov rax, r10
    rax = v2883;

    // 0x1401e2235: mov r8, qword ptr [rdi + 0xc0]
    r8 = v2390;

    // 0x1401e2240: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v2406;

    // 0x1401e224e: mov rdx, qword ptr [rdi + 0x198]
    rdx = v2729;

    // 0x1401e2259: mov rdi, r9
    rdi = v2844;

    // 0x1401e227a: mov r9, rsi
    r9 = v2991;

    // 0x1401e22af: mov rdx, r8
    rdx = v2935;

    // 0x1401e22b2: mov r11, r8
    r11 = v2935;

    // 0x1401e22da: mov rdx, rcx
    rdx = v2885;

    // 0x1401e22dd: sub rdx, rdi
    rdx = t1;

    // 0x1401e22e0: mov r8, rdi
    r8 = v2967;

    // 0x1401e22f0: seta r15b
    r15 = t2;

    // 0x1401e2317: setb bl
    rbx = t3;

    // 0x1401e2327: mov rdi, r10
    rdi = v2883;

    // 0x1401e232a: sub rdi, r8
    rdi = t4;

    // 0x1401e232d: mov r14, r8
    r14 = v3126;

    // 0x1401e2334: add rdi, rsi
    rdi = t5;

    // 0x1401e2337: or bl, r15b
    rbx = t3;

    // 0x1401e2341: sub rdi, rdx
    rdi = v3214;

    // 0x1401e234e: add r8, rdi
    r8 = t6;

    // 0x1401e238f: add r9, rbx
    r9 = v3307;

    // 0x1401e2392: add rdx, r14
    rdx = v3201;

    // 0x1401e23c8: add rdx, rdi
    rdx = v3392;

    // 0x1401e23d5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2818;

    // 0x1401e23d9: mov r9, rdi
    r9 = v3410;

    // 0x1401e23dc: xor r9, rsi
    r9 = t7;

    // 0x1401e23df: imul r9, rsi
    r9 = t8;

    // 0x1401e23e3: mov rcx, r9
    rcx = v3421;

    // 0x1401e23e6: shr rcx, 0x3c
    rcx = t9;

    // 0x1401e23ea: mov r8, r9
    r8 = v3421;

    // 0x1401e23ed: shr r8, 0x20
    r8 = t10;

    // 0x1401e23f1: shr r8, cl
    r8 = t11;

    // 0x1401e23fe: mov r14, rdi
    r14 = v3410;

    // 0x1401e2401: mov r10, rdi
    r10 = v3410;

    // 0x1401e2404: xor r14, rbx
    r14 = t12;

    // 0x1401e2407: imul r14, rbx
    r14 = t13;

    // 0x1401e240b: mov rcx, r14
    rcx = v3463;

    // 0x1401e240e: shr rcx, 0x3c
    rcx = t14;

    // 0x1401e2412: mov rdi, r14
    rdi = v3463;

    // 0x1401e2415: shr rdi, 0x20
    rdi = t15;

    // 0x1401e2419: shr rdi, cl
    rdi = t16;

    // 0x1401e241c: xor r8, r9
    r8 = t17;

    // 0x1401e241f: imul r8, rsi
    r8 = t18;

    // 0x1401e2423: xor rdi, r14
    rdi = t19;

    // 0x1401e2426: imul rdi, rbx
    rdi = t20;

    // 0x1401e242a: xor r8, rdi
    r8 = t21;

    // 0x1401e2437: add rsi, r8
    rsi = t22;

    // 0x1401e2444: mov r9, r10
    r9 = v3454;

    // 0x1401e2447: xor r9, r8
    r9 = t23;

    // 0x1401e244a: imul r9, r8
    r9 = t24;

    // 0x1401e244e: mov rcx, r9
    rcx = v3542;

    // 0x1401e2451: shr rcx, 0x3c
    rcx = t25;

    // 0x1401e2455: mov rbx, r9
    rbx = v3542;

    // 0x1401e2458: shr rbx, 0x20
    rbx = t26;

    // 0x1401e245c: shr rbx, cl
    rbx = t27;

    // 0x1401e245f: xor rbx, r9
    rbx = t28;

    // 0x1401e2462: imul rbx, r8
    rbx = t29;

    // 0x1401e2466: xor rbx, rdi
    rbx = t30;

    // 0x1401e2473: xor r8, rbx
    r8 = t31;

    // 0x1401e2480: mov rbx, r10
    rbx = v3454;

    // 0x1401e2483: xor rbx, r9
    rbx = t32;

    // 0x1401e2486: imul rbx, r9
    rbx = t33;

    // 0x1401e248a: mov rcx, rbx
    rcx = v3609;

    // 0x1401e248d: shr rcx, 0x3c
    rcx = t34;

    // 0x1401e2491: mov r14, rbx
    r14 = v3609;

    // 0x1401e2494: shr r14, 0x20
    r14 = t35;

    // 0x1401e2498: shr r14, cl
    r14 = t36;

    // 0x1401e249b: xor r14, rbx
    r14 = t37;

    // 0x1401e249e: imul r14, r9
    r14 = t38;

    // 0x1401e24a2: xor r14, rdi
    r14 = t39;

    // 0x1401e24af: xor rcx, r14
    rcx = t40;

    // 0x1401e24b4: or rcx, r8
    rcx = t41;

    // 0x1401e24b7: sete bl
    rbx = t42;

    // 0x1401e24c4: mov r9, r10
    r9 = v3454;

    // 0x1401e24c7: xor r9, r8
    r9 = t43;

    // 0x1401e24ca: imul r9, r8
    r9 = t44;

    // 0x1401e24ce: mov rcx, r9
    rcx = v3692;

    // 0x1401e24d1: shr rcx, 0x3c
    rcx = t45;

    // 0x1401e24d5: mov r14, r9
    r14 = v3692;

    // 0x1401e24d8: shr r14, 0x20
    r14 = t46;

    // 0x1401e24dc: shr r14, cl
    r14 = t47;

    // 0x1401e24df: xor r14, r9
    r14 = t48;

    // 0x1401e24e2: imul r14, r8
    r14 = t49;

    // 0x1401e24e6: xor r14, rdi
    r14 = t50;

    // 0x1401e2509: sete cl
    rcx = t51;

    // 0x1401e250c: and ecx, ebx
    rcx = t52;

    // 0x1401e250e: imul rcx, rsi
    rcx = t53;

    // 0x1401e2512: mov r10, rcx
    r10 = v3765;

    // 0x1401e251f: mov rdx, r11
    rdx = v3751;

    // 0x1401e2522: xor rdx, rdi
    rdx = v3771;

    // 0x1401e2529: mov rcx, rdx
    rcx = v3782;

    // 0x1401e2530: mov rsi, rdx
    rsi = v3782;

    // 0x1401e2547: mov r9, r11
    r9 = v3751;

    // 0x1401e254a: xor r9, r8
    r9 = v3818;

    // 0x1401e2551: mov rcx, r9
    rcx = v3829;

    // 0x1401e2558: mov rdx, r9
    rdx = v3829;

    // 0x1401e257a: mov r8, r11
    r8 = v3751;

    // 0x1401e257d: xor r8, rdi
    r8 = v3880;

    // 0x1401e2584: mov rcx, r8
    rcx = v3891;

    // 0x1401e258b: mov r9, r8
    r9 = v3891;

    // 0x1401e25cd: sub rsi, r10
    rsi = t54;

    // 0x1401e25d4: add rsi, 0x126
    rsi = t55;

    // 0x1401e25db: imul rsi, r8
    rsi = v3997;

    // 0x1401e25ef: mov r8, r11
    r8 = v3751;

    // 0x1401e25f6: xor r8, rdi
    r8 = v4018;

    // 0x1401e25fd: mov rcx, r8
    rcx = v4040;

    // 0x1401e2604: mov r9, r8
    r9 = v4040;

    // 0x1401e262d: mov r9, rdi
    r9 = v4111;

    // 0x1401e263a: mov r8, r11
    r8 = v3751;

    // 0x1401e263d: xor r8, rdi
    r8 = v4115;

    // 0x1401e2644: mov rcx, r8
    rcx = v4126;

    // 0x1401e264b: mov r11, r8
    r11 = v4126;

    // 0x1401e266d: add rsi, r10
    rsi = t56;

    // 0x1401e2670: mov rax, r11
    rax = v4186;

    // 0x1401e2673: sub rax, rsi
    rax = t57;

    // 0x1401e2680: add r14, rax
    r14 = t58;

    // 0x1401e2687: add r14, rsi
    r14 = v4204;

    // 0x1401e2694: mov rax, qword ptr [rbp - 0x10]
    rax = v2954;

    // 0x1401e2698: mov rdi, rax
    rdi = v4246;

    // 0x1401e26a2: mov rcx, rdi
    rcx = v4257;

    // 0x1401e26a9: mov rdx, rdi
    rdx = v4257;

    // 0x1401e26bd: mov rbx, rax
    rbx = v4246;

    // 0x1401e26c0: mov r10, rax
    r10 = v4246;

    // 0x1401e26ca: mov rcx, rbx
    rcx = v4299;

    // 0x1401e26d1: mov rax, rbx
    rax = v4299;

    // 0x1401e2703: mov rdi, r10
    rdi = v4290;

    // 0x1401e270d: mov rcx, rdi
    rcx = v4377;

    // 0x1401e2714: mov r9, rdi
    r9 = v4377;

    // 0x1401e2738: mov r8d, r15d
    r8 = t59;

    // 0x1401e2748: sub r15, r14
    r15 = t60;

    // 0x1401e2767: mov rdi, r10
    rdi = v4290;

    // 0x1401e2771: mov rcx, rdi
    rcx = v4492;

    // 0x1401e2778: mov rbx, rdi
    rbx = v4492;

    // 0x1401e27a1: mov r8, rdx
    r8 = v4563;

    // 0x1401e27ae: mov rbx, r10
    rbx = v4290;

    // 0x1401e27b8: mov rcx, rbx
    rcx = v4578;

    // 0x1401e27bf: mov rdx, rbx
    rdx = v4578;

    // 0x1401e27de: sub rdx, r14
    rdx = t61;

    // 0x1401e27e1: sub rdx, r15
    rdx = v4645;

    // 0x1401e27ee: mov r11, qword ptr [rbp - 0x60]
    r11 = v2831;

    // 0x1401e27f2: mov rbx, r11
    rbx = v4663;

    // 0x1401e27f5: xor rbx, rsi
    rbx = t62;

    // 0x1401e27f8: imul rbx, rsi
    rbx = t63;

    // 0x1401e27fc: mov rcx, rbx
    rcx = v4674;

    // 0x1401e27ff: shr rcx, 0x3c
    rcx = t64;

    // 0x1401e2803: mov rdi, rbx
    rdi = v4674;

    // 0x1401e2806: shr rdi, 0x20
    rdi = t65;

    // 0x1401e280a: shr rdi, cl
    rdi = t66;

    // 0x1401e2817: add r9, rdx
    r9 = t67;

    // 0x1401e281a: xor rdi, rbx
    rdi = t68;

    // 0x1401e281d: imul rdi, rsi
    rdi = t69;

    // 0x1401e282b: mov rbx, r11
    rbx = v4663;

    // 0x1401e282e: xor rbx, rdx
    rbx = t70;

    // 0x1401e2831: imul rbx, rdx
    rbx = t71;

    // 0x1401e2835: mov rcx, rbx
    rcx = v4735;

    // 0x1401e2838: shr rcx, 0x3c
    rcx = t72;

    // 0x1401e283c: mov rsi, rbx
    rsi = v4735;

    // 0x1401e283f: shr rsi, 0x20
    rsi = t73;

    // 0x1401e2843: shr rsi, cl
    rsi = t74;

    // 0x1401e2846: xor rsi, rbx
    rsi = t75;

    // 0x1401e2849: imul rsi, rdx
    rsi = t76;

    // 0x1401e284d: xor rsi, rdi
    rsi = t77;

    // 0x1401e285a: xor rbx, rsi
    rbx = t78;

    // 0x1401e2867: mov rax, r11
    rax = v4663;

    // 0x1401e286a: xor rax, rdx
    rax = t79;

    // 0x1401e286d: imul rax, rdx
    rax = t80;

    // 0x1401e2871: mov rcx, rax
    rcx = v4802;

    // 0x1401e2874: shr rcx, 0x3c
    rcx = t81;

    // 0x1401e2878: mov rsi, rax
    rsi = v4802;

    // 0x1401e287b: shr rsi, 0x20
    rsi = t82;

    // 0x1401e287f: shr rsi, cl
    rsi = t83;

    // 0x1401e2882: xor rsi, rax
    rsi = t84;

    // 0x1401e2885: imul rsi, rdx
    rsi = t85;

    // 0x1401e2889: xor rsi, rdi
    rsi = t86;

    // 0x1401e2896: xor rax, rsi
    rax = t87;

    // 0x1401e28a7: add rsi, r14
    rsi = v4236;

    // 0x1401e28b4: sub r8, rsi
    r8 = t88;

    // 0x1401e28c2: or rax, rbx
    rax = t89;

    // 0x1401e28c5: sete bl
    rbx = t90;

    // 0x1401e28d2: mov rdx, r11
    rdx = v4663;

    // 0x1401e28d5: xor rdx, r10
    rdx = t91;

    // 0x1401e28d8: imul rdx, r10
    rdx = t92;

    // 0x1401e28dc: mov rcx, rdx
    rcx = v4928;

    // 0x1401e28df: shr rcx, 0x3c
    rcx = t93;

    // 0x1401e28e3: mov rax, rdx
    rax = v4928;

    // 0x1401e28e6: shr rax, 0x20
    rax = t94;

    // 0x1401e28ea: shr rax, cl
    rax = t95;

    // 0x1401e28ed: and bl, r13b
    rbx = t96;

    // 0x1401e28f0: xor rax, rdx
    rax = t97;

    // 0x1401e28f3: imul rax, r10
    rax = t98;

    // 0x1401e28f7: xor rax, rdi
    rax = t99;

    // 0x1401e290a: sete r13b
    r13 = t100;

    // 0x1401e2918: xor r11, rax
    r11 = t101;

    // 0x1401e291b: imul r11, rax
    r11 = t102;

    // 0x1401e291f: mov rcx, r11
    rcx = v5010;

    // 0x1401e2922: shr rcx, 0x3c
    rcx = t103;

    // 0x1401e2926: mov rdx, r11
    rdx = v5010;

    // 0x1401e2929: shr rdx, 0x20
    rdx = t104;

    // 0x1401e292d: shr rdx, cl
    rdx = t105;

    // 0x1401e2936: xor rdx, r11
    rdx = t106;

    // 0x1401e2939: imul rdx, rax
    rdx = t107;

    // 0x1401e293d: xor rdx, rdi
    rdx = t108;

    // 0x1401e2940: sub rdx, r14
    rdx = t109;

    // 0x1401e2943: sub rdx, r15
    rdx = v5066;

    // 0x1401e2946: sub rdx, r9
    rdx = v5074;

    // 0x1401e2949: sub rdx, r8
    rdx = v5082;

    // 0x1401e2956: add rcx, rdx
    rcx = t110;

    // 0x1401e2959: mov r10, qword ptr [rbp - 0x80]
    r10 = v2805;

    // 0x1401e295d: add rsi, r10
    rsi = t111;

    // 0x1401e2960: add rsi, r8
    rsi = v5110;

    // 0x1401e296d: add rax, rsi
    rax = t112;

    // 0x1401e2974: add rax, rcx
    rax = v5128;

    // 0x1401e2984: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2818;

    // 0x1401e2988: sub rdx, rsi
    rdx = t113;

    // 0x1401e2995: add rcx, rdx
    rcx = t114;

    // 0x1401e29dc: or r9, r13
    r9 = v5227;

    // 0x1401e29df: imul rcx, r9
    rcx = v5169;

    // 0x1401e29e3: add rdx, rcx
    rdx = t115;

    // 0x1401e29e6: mov r12, qword ptr [rbp - 0x90]
    r12 = v2846;

    // 0x1401e29f6: mov r14, qword ptr [rbp - 0x28]
    r14 = v4609;

    // 0x1401e29fa: or r14, qword ptr [rbp - 0x30]
    r14 = v4455;

    // 0x1401e29fe: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3126;

    // 0x1401e2a02: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2954;

    // 0x1401e2a06: sub rdx, rcx
    rdx = t116;

    // 0x1401e2a0d: mov r11, qword ptr [rbp - 0x68]
    r11 = v3097;

    // 0x1401e2a11: sub r11, rcx
    r11 = t117;

    // 0x1401e2a14: sub r11, rdx
    r11 = v5304;

    // 0x1401e2a17: mov r15, qword ptr [rbp - 0x20]
    r15 = v4891;

    // 0x1401e2a1f: add r11, rdx
    r11 = v5298;

    // 0x1401e2a22: add rcx, r11
    rcx = v5286;

    // 0x1401e2a2c: add r11, rcx
    r11 = v5334;

    // 0x1401e2a37: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2941;

    // 0x1401e2a3e: mov r11, qword ptr [rbp - 0x70]
    r11 = v2883;

    // 0x1401e2a48: mov rdx, rcx
    rdx = v5385;

    // 0x1401e2a58: imul rcx, r9
    rcx = v5397;

    // 0x1401e2a77: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3751;

    // 0x1401e2a98: mov r11, qword ptr [rbp - 0x58]
    r11 = v3958;

    // 0x1401e2a9c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4157;

    // 0x1401e2aa0: or r11, rbx
    r11 = v5476;

    // 0x1401e2aa3: imul rcx, r11
    rcx = v5458;

    // 0x1401e2ab2: mov rcx, r10
    rcx = v5108;

    // 0x1401e2ab5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2935;

    // 0x1401e2ac2: mov rsi, rcx
    rsi = v5514;

    // 0x1401e2ac5: mov r9, qword ptr [rbp - 0x40]
    r9 = v3769;

    // 0x1401e2ac9: sub r8, r9
    r8 = t118;

    // 0x1401e2ad6: add rcx, r8
    rcx = t119;

    // 0x1401e2ae6: imul rcx, r11
    rcx = v5544;

    // 0x1401e2aea: mov rsi, r9
    rsi = v5532;

    // 0x1401e2aed: add rsi, rdx
    rsi = t120;

    // 0x1401e2af0: add rsi, rcx
    rsi = t121;

    // 0x1401e2b0d: add rcx, rdx
    rcx = v5554;

    // 0x1401e2b29: mov rsi, r11
    rsi = v5480;

    // 0x1401e2b2c: imul rcx, r11
    rcx = v5636;

    // 0x1401e2b3a: imul rsi, rdx
    rsi = v5644;

    // 0x1401e2b4f: or r13, r15
    r13 = v5320;

    // 0x1401e2b52: sub rsi, rdx
    rsi = v5646;

    // 0x1401e2b55: mov r8, rsi
    r8 = v5671;

    // 0x1401e2b6c: add rcx, rdx
    rcx = v5695;

    // 0x1401e2b6f: add rcx, rsi
    rcx = v5703;

    // 0x1401e2b7f: add rdx, rax
    rdx = t122;

    // 0x1401e2b89: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5576;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5617;

    // 0x14038d65a: mov rsp, r12
    rsp = v5253;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t123;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;
    zmm0 = t133;

    // 0x14038d675: add rsp, rax
    rsp = t134;

    // 0x14038d691: mov r12, rsp
    r12 = v6557;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t135;

    // 0x14038d698: sub rsp, 8
    rsp = t136;

    // 0x141f8bfa5: mov rax, qword ptr [r12]
    rax = v5140;

    // 0x141f8bfb3: add rcx, rax
    rcx = t137;

    // 0x141f8bfc4: add rdx, rax
    rdx = t138;

    // 0x141f8bfcf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t139;

    // 0x141f8bfe1: add rax, rcx
    rax = t140;

    // 0x1401e21a0: push rbp
    rsp = t141;

    // 0x1401e21a1: mov rbp, rsp
    rbp = v6649;

    // 0x1401e21a4: sub rsp, 0xa0
    rsp = t142;

    // 0x1401e21ab: mov rax, qword ptr [r12]
    rax = v6589;

    // 0x1401e21b3: mov rax, qword ptr [r12 + 8]
    rax = v5245;

    // 0x1401e21bc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1401e21c5: mov r9, qword ptr [r12 + 0x88]
    r9 = v5354;

    // 0x1401e21cd: mov rdi, r12
    rdi = v6566;

    // 0x1401e21d0: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v6610;

    // 0x1401e21f9: seta r13b
    r13 = t143;

    // 0x1401e2204: lea rcx, [rbp - 0xa0]
    rcx = t144;

    // 0x1401e220b: mov rax, r10
    rax = v6749;

    // 0x1401e220e: sub rax, rcx
    rax = t145;

    // 0x1401e221b: xor rdx, r12
    rdx = t146;

    // 0x1401e221e: add rdx, rax
    rdx = t147;

    // 0x1401e222b: add rsi, rdx
    rsi = t148;

    // 0x1401e223c: imul rsi, r13
    rsi = t149;

    // 0x1401e2259: mov rdi, r9
    rdi = v6710;

    // 0x1401e226a: xor rdx, r12
    rdx = t150;

    // 0x1401e2277: add rsi, rdx
    rsi = t151;

    // 0x1401e227a: mov r9, rsi
    r9 = v6857;

    // 0x1401e2287: xor rdx, r12
    rdx = t152;

    // 0x1401e2294: add rsi, rdx
    rsi = t153;

    // 0x1401e2297: add rax, r9
    rax = t154;

    // 0x1401e229a: imul rax, r13
    rax = t155;

    // 0x1401e22ac: xor rax, r12
    rax = t156;

    // 0x1401e22af: mov rdx, r8
    rdx = v6801;

    // 0x1401e22b2: mov r11, r8
    r11 = v6801;

    // 0x1401e22bc: sub rdx, rcx
    rdx = t157;

    // 0x1401e22bf: add rdx, rax
    rdx = t158;

    // 0x1401e22cc: add rax, rdx
    rax = t159;

    // 0x1401e22cf: imul rax, r13
    rax = t160;

    // 0x1401e22d3: add r9, r10
    r9 = t161;

    // 0x1401e22da: mov rdx, rcx
    rdx = v6751;

    // 0x1401e22dd: sub rdx, rdi
    rdx = t162;

    // 0x1401e22e0: mov r8, rdi
    r8 = v6833;

    // 0x1401e22f0: seta r15b
    r15 = t163;

    // 0x1401e2307: seta al
    rax = t164;

    // 0x1401e2317: setb bl
    rbx = t165;

    // 0x1401e2324: xor rsi, r12
    rsi = t166;

    // 0x1401e2327: mov rdi, r10
    rdi = v6749;

    // 0x1401e232a: sub rdi, r8
    rdi = t167;

    // 0x1401e232d: mov r14, r8
    r14 = v6992;

    // 0x1401e2334: add rdi, rsi
    rdi = t168;

    // 0x1401e2337: or bl, r15b
    rbx = t169;

    // 0x1401e233a: movzx esi, bl
    rsi = t170;

    // 0x1401e233d: imul rdx, rsi
    rdx = t171;

    // 0x1401e2341: sub rdi, rdx
    rdi = t172;

    // 0x1401e234e: add r8, rdi
    r8 = t173;

    // 0x1401e235b: xor rdi, r12
    rdi = t174;

    // 0x1401e2368: xor r9, r12
    r9 = t175;

    // 0x1401e236b: add r9, r11
    r9 = t176;

    // 0x1401e236e: sub r9, rdi
    r9 = t177;

    // 0x1401e237b: add rbx, r9
    rbx = t178;

    // 0x1401e2388: add r9, rdi
    r9 = t179;

    // 0x1401e238b: imul rbx, r13
    rbx = t180;

    // 0x1401e238f: add r9, rbx
    r9 = t181;

    // 0x1401e2392: add rdx, r14
    rdx = t182;

    // 0x1401e2395: imul r8, r13
    r8 = t183;

    // 0x1401e23a7: xor rdx, r12
    rdx = t184;

    // 0x1401e23ae: sub rcx, r10
    rcx = t185;

    // 0x1401e23b1: sub rcx, rdx
    rcx = t186;

    // 0x1401e23be: add rdi, rcx
    rdi = t187;

    // 0x1401e23c1: imul rdi, rsi
    rdi = t188;

    // 0x1401e23c5: add rdx, r10
    rdx = t189;

    // 0x1401e23c8: add rdx, rdi
    rdx = t190;

    // 0x1401e23d5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6684;

    // 0x1401e23d9: mov r9, rdi
    r9 = v7278;

    // 0x1401e23dc: xor r9, rsi
    r9 = t191;

    // 0x1401e23df: imul r9, rsi
    r9 = t192;

    // 0x1401e23e3: mov rcx, r9
    rcx = v7289;

    // 0x1401e23e6: shr rcx, 0x3c
    rcx = t193;

    // 0x1401e23ea: mov r8, r9
    r8 = v7289;

    // 0x1401e23ed: shr r8, 0x20
    r8 = t194;

    // 0x1401e23f1: shr r8, cl
    r8 = t195;

    // 0x1401e23fe: mov r14, rdi
    r14 = v7278;

    // 0x1401e2401: mov r10, rdi
    r10 = v7278;

    // 0x1401e2404: xor r14, rbx
    r14 = t196;

    // 0x1401e2407: imul r14, rbx
    r14 = t197;

    // 0x1401e240b: mov rcx, r14
    rcx = v7331;

    // 0x1401e240e: shr rcx, 0x3c
    rcx = t198;

    // 0x1401e2412: mov rdi, r14
    rdi = v7331;

    // 0x1401e2415: shr rdi, 0x20
    rdi = t199;

    // 0x1401e2419: shr rdi, cl
    rdi = t200;

    // 0x1401e241c: xor r8, r9
    r8 = t201;

    // 0x1401e241f: imul r8, rsi
    r8 = t202;

    // 0x1401e2423: xor rdi, r14
    rdi = t203;

    // 0x1401e2426: imul rdi, rbx
    rdi = t204;

    // 0x1401e242a: xor r8, rdi
    r8 = t205;

    // 0x1401e2437: add rsi, r8
    rsi = t206;

    // 0x1401e2444: mov r9, r10
    r9 = v7322;

    // 0x1401e2447: xor r9, r8
    r9 = t207;

    // 0x1401e244a: imul r9, r8
    r9 = t208;

    // 0x1401e244e: mov rcx, r9
    rcx = v7410;

    // 0x1401e2451: shr rcx, 0x3c
    rcx = t209;

    // 0x1401e2455: mov rbx, r9
    rbx = v7410;

    // 0x1401e2458: shr rbx, 0x20
    rbx = t210;

    // 0x1401e245c: shr rbx, cl
    rbx = t211;

    // 0x1401e245f: xor rbx, r9
    rbx = t212;

    // 0x1401e2462: imul rbx, r8
    rbx = t213;

    // 0x1401e2466: xor rbx, rdi
    rbx = t214;

    // 0x1401e2473: xor r8, rbx
    r8 = t215;

    // 0x1401e2480: mov rbx, r10
    rbx = v7322;

    // 0x1401e2483: xor rbx, r9
    rbx = t216;

    // 0x1401e2486: imul rbx, r9
    rbx = t217;

    // 0x1401e248a: mov rcx, rbx
    rcx = v7477;

    // 0x1401e248d: shr rcx, 0x3c
    rcx = t218;

    // 0x1401e2491: mov r14, rbx
    r14 = v7477;

    // 0x1401e2494: shr r14, 0x20
    r14 = t219;

    // 0x1401e2498: shr r14, cl
    r14 = t220;

    // 0x1401e249b: xor r14, rbx
    r14 = t221;

    // 0x1401e249e: imul r14, r9
    r14 = t222;

    // 0x1401e24a2: xor r14, rdi
    r14 = t223;

    // 0x1401e24af: xor rcx, r14
    rcx = t224;

    // 0x1401e24b4: or rcx, r8
    rcx = t225;

    // 0x1401e24b7: sete bl
    rbx = t226;

    // 0x1401e24c4: mov r9, r10
    r9 = v7322;

    // 0x1401e24c7: xor r9, r8
    r9 = t227;

    // 0x1401e24ca: imul r9, r8
    r9 = t228;

    // 0x1401e24ce: mov rcx, r9
    rcx = v7560;

    // 0x1401e24d1: shr rcx, 0x3c
    rcx = t229;

    // 0x1401e24d5: mov r14, r9
    r14 = v7560;

    // 0x1401e24d8: shr r14, 0x20
    r14 = t230;

    // 0x1401e24dc: shr r14, cl
    r14 = t231;

    // 0x1401e24df: xor r14, r9
    r14 = t232;

    // 0x1401e24e2: imul r14, r8
    r14 = t233;

    // 0x1401e24e6: xor r14, rdi
    r14 = t234;

    // 0x1401e2500: mov r11, qword ptr [rcx + rdx]
    r11 = v7179;

    // 0x1401e2509: sete cl
    rcx = t235;

    // 0x1401e250c: and ecx, ebx
    rcx = t236;

    // 0x1401e250e: imul rcx, rsi
    rcx = t237;

    // 0x1401e2512: mov r10, rcx
    r10 = v7633;

    // 0x1401e251f: mov rdx, r11
    rdx = v7619;

    // 0x1401e2522: xor rdx, rdi
    rdx = t238;

    // 0x1401e2525: imul rdx, rdi
    rdx = t239;

    // 0x1401e2529: mov rcx, rdx
    rcx = v7650;

    // 0x1401e252c: shr rcx, 0x3c
    rcx = t240;

    // 0x1401e2530: mov rsi, rdx
    rsi = v7650;

    // 0x1401e2533: shr rsi, 0x20
    rsi = t241;

    // 0x1401e2537: shr rsi, cl
    rsi = t242;

    // 0x1401e253a: xor rsi, rdx
    rsi = t243;

    // 0x1401e2547: mov r9, r11
    r9 = v7619;

    // 0x1401e254a: xor r9, r8
    r9 = t244;

    // 0x1401e254d: imul r9, r8
    r9 = t245;

    // 0x1401e2551: mov rcx, r9
    rcx = v7697;

    // 0x1401e2554: shr rcx, 0x3c
    rcx = t246;

    // 0x1401e2558: mov rdx, r9
    rdx = v7697;

    // 0x1401e255b: shr rdx, 0x20
    rdx = t247;

    // 0x1401e255f: shr rdx, cl
    rdx = t248;

    // 0x1401e2562: imul rsi, rdi
    rsi = t249;

    // 0x1401e2566: xor rdx, r9
    rdx = t250;

    // 0x1401e2569: imul rdx, r8
    rdx = t251;

    // 0x1401e256d: xor rsi, rdx
    rsi = t252;

    // 0x1401e257a: mov r8, r11
    r8 = v7619;

    // 0x1401e257d: xor r8, rdi
    r8 = t253;

    // 0x1401e2580: imul r8, rdi
    r8 = t254;

    // 0x1401e2584: mov rcx, r8
    rcx = v7759;

    // 0x1401e2587: shr rcx, 0x3c
    rcx = t255;

    // 0x1401e258b: mov r9, r8
    r9 = v7759;

    // 0x1401e258e: shr r9, 0x20
    r9 = t256;

    // 0x1401e2592: shr r9, cl
    r9 = t257;

    // 0x1401e259f: xor rcx, rsi
    rcx = t258;

    // 0x1401e25a2: xor r9, r8
    r9 = t259;

    // 0x1401e25a5: imul r9, rdi
    r9 = t260;

    // 0x1401e25a9: xor r9, rdx
    r9 = t261;

    // 0x1401e25b6: xor rdi, r9
    rdi = t262;

    // 0x1401e25b9: mov r8d, r12d
    r8 = t263;

    // 0x1401e25bc: and r8d, eax
    r8 = t264;

    // 0x1401e25cd: sub rsi, r10
    rsi = t265;

    // 0x1401e25d4: add rsi, 0x126
    rsi = t266;

    // 0x1401e25db: imul rsi, r8
    rsi = t267;

    // 0x1401e25df: or rdi, rcx
    rdi = t268;

    // 0x1401e25e2: sete bl
    rbx = t269;

    // 0x1401e25ef: mov r8, r11
    r8 = v7619;

    // 0x1401e25f6: xor r8, rdi
    r8 = t270;

    // 0x1401e25f9: imul r8, rdi
    r8 = t271;

    // 0x1401e25fd: mov rcx, r8
    rcx = v7910;

    // 0x1401e2600: shr rcx, 0x3c
    rcx = t272;

    // 0x1401e2604: mov r9, r8
    r9 = v7910;

    // 0x1401e2607: shr r9, 0x20
    r9 = t273;

    // 0x1401e260b: shr r9, cl
    r9 = t274;

    // 0x1401e260e: xor r9, r8
    r9 = t275;

    // 0x1401e2611: imul r9, rdi
    r9 = t276;

    // 0x1401e2615: and al, bl
    rax = t277;

    // 0x1401e2617: xor r9, rdx
    r9 = t278;

    // 0x1401e2629: sete dil
    rdi = t279;

    // 0x1401e262d: mov r9, rdi
    r9 = v7981;

    // 0x1401e263a: mov r8, r11
    r8 = v7619;

    // 0x1401e263d: xor r8, rdi
    r8 = t280;

    // 0x1401e2640: imul r8, rdi
    r8 = t281;

    // 0x1401e2644: mov rcx, r8
    rcx = v7996;

    // 0x1401e2647: shr rcx, 0x3c
    rcx = t282;

    // 0x1401e264b: mov r11, r8
    r11 = v7996;

    // 0x1401e264e: shr r11, 0x20
    r11 = t283;

    // 0x1401e2652: shr r11, cl
    r11 = t284;

    // 0x1401e2655: movzx eax, al
    rax = t285;

    // 0x1401e2658: and r9d, eax
    r9 = t286;

    // 0x1401e265f: xor r11, r8
    r11 = t287;

    // 0x1401e2662: imul r11, rdi
    r11 = t288;

    // 0x1401e2666: xor r11, rdx
    r11 = t289;

    // 0x1401e266d: add rsi, r10
    rsi = t290;

    // 0x1401e2670: mov rax, r11
    rax = v8059;

    // 0x1401e2673: sub rax, rsi
    rax = t291;

    // 0x1401e2680: add r14, rax
    r14 = t292;

    // 0x1401e2683: imul r14, r9
    r14 = t293;

    // 0x1401e2687: add r14, rsi
    r14 = t294;

    // 0x1401e2694: mov rax, qword ptr [rbp - 0x10]
    rax = v6820;

    // 0x1401e2698: mov rdi, rax
    rdi = v8119;

    // 0x1401e269b: xor rdi, rsi
    rdi = v8117;

    // 0x1401e26a2: mov rcx, rdi
    rcx = v8130;

    // 0x1401e26a9: mov rdx, rdi
    rdx = v8130;

    // 0x1401e26bd: mov rbx, rax
    rbx = v8119;

    // 0x1401e26c0: mov r10, rax
    r10 = v8119;

    // 0x1401e26c3: xor rbx, r9
    rbx = v8159;

    // 0x1401e26ca: mov rcx, rbx
    rcx = v8172;

    // 0x1401e26d1: mov rax, rbx
    rax = v8172;

    // 0x1401e26d8: shr rax, cl
    rax = v8187;

    // 0x1401e2703: mov rdi, r10
    rdi = v8163;

    // 0x1401e2706: xor rdi, rdx
    rdi = v8239;

    // 0x1401e270d: mov rcx, rdi
    rcx = v8250;

    // 0x1401e2714: mov r9, rdi
    r9 = v8250;

    // 0x1401e2735: mov edx, r12d
    rdx = t295;

    // 0x1401e2738: mov r8d, r15d
    r8 = t296;

    // 0x1401e273b: and dl, r15b
    rdx = t297;

    // 0x1401e2748: sub r15, r14
    r15 = t298;

    // 0x1401e274b: movzx edx, dl
    rdx = t299;

    // 0x1401e2752: imul r15, rdx
    r15 = t300;

    // 0x1401e2767: mov rdi, r10
    rdi = v8163;

    // 0x1401e276a: xor rdi, rdx
    rdi = v8357;

    // 0x1401e2771: mov rcx, rdi
    rcx = v8368;

    // 0x1401e2778: mov rbx, rdi
    rbx = v8368;

    // 0x1401e277f: shr rbx, cl
    rbx = v8383;

    // 0x1401e27a1: mov r8, rdx
    r8 = v8439;

    // 0x1401e27ae: mov rbx, r10
    rbx = v8163;

    // 0x1401e27b1: xor rbx, rdi
    rbx = v8443;

    // 0x1401e27b8: mov rcx, rbx
    rcx = v8454;

    // 0x1401e27bf: mov rdx, rbx
    rdx = v8454;

    // 0x1401e27de: sub rdx, r14
    rdx = t301;

    // 0x1401e27e1: sub rdx, r15
    rdx = t302;

    // 0x1401e27ee: mov r11, qword ptr [rbp - 0x60]
    r11 = v6697;

    // 0x1401e27f2: mov rbx, r11
    rbx = v8539;

    // 0x1401e27f5: xor rbx, rsi
    rbx = t303;

    // 0x1401e27f8: imul rbx, rsi
    rbx = t304;

    // 0x1401e27fc: mov rcx, rbx
    rcx = v8550;

    // 0x1401e27ff: shr rcx, 0x3c
    rcx = t305;

    // 0x1401e2803: mov rdi, rbx
    rdi = v8550;

    // 0x1401e2806: shr rdi, 0x20
    rdi = t306;

    // 0x1401e280a: shr rdi, cl
    rdi = t307;

    // 0x1401e2817: add r9, rdx
    r9 = t308;

    // 0x1401e281a: xor rdi, rbx
    rdi = t309;

    // 0x1401e281d: imul rdi, rsi
    rdi = t310;

    // 0x1401e282b: mov rbx, r11
    rbx = v8539;

    // 0x1401e282e: xor rbx, rdx
    rbx = t311;

    // 0x1401e2831: imul rbx, rdx
    rbx = t312;

    // 0x1401e2835: mov rcx, rbx
    rcx = v8611;

    // 0x1401e2838: shr rcx, 0x3c
    rcx = t313;

    // 0x1401e283c: mov rsi, rbx
    rsi = v8611;

    // 0x1401e283f: shr rsi, 0x20
    rsi = t314;

    // 0x1401e2843: shr rsi, cl
    rsi = t315;

    // 0x1401e2846: xor rsi, rbx
    rsi = t316;

    // 0x1401e2849: imul rsi, rdx
    rsi = t317;

    // 0x1401e284d: xor rsi, rdi
    rsi = t318;

    // 0x1401e285a: xor rbx, rsi
    rbx = t319;

    // 0x1401e2867: mov rax, r11
    rax = v8539;

    // 0x1401e286a: xor rax, rdx
    rax = t320;

    // 0x1401e286d: imul rax, rdx
    rax = t321;

    // 0x1401e2871: mov rcx, rax
    rcx = v8678;

    // 0x1401e2874: shr rcx, 0x3c
    rcx = t322;

    // 0x1401e2878: mov rsi, rax
    rsi = v8678;

    // 0x1401e287b: shr rsi, 0x20
    rsi = t323;

    // 0x1401e287f: shr rsi, cl
    rsi = t324;

    // 0x1401e2882: xor rsi, rax
    rsi = t325;

    // 0x1401e2885: imul rsi, rdx
    rsi = t326;

    // 0x1401e2889: xor rsi, rdi
    rsi = t327;

    // 0x1401e2896: xor rax, rsi
    rax = t328;

    // 0x1401e289d: mov ecx, r12d
    rcx = t329;

    // 0x1401e28a0: and cl, r13b
    rcx = t330;

    // 0x1401e28a3: lea rsi, [r15 + r9]
    rsi = v8344;

    // 0x1401e28a7: add rsi, r14
    rsi = t331;

    // 0x1401e28b4: sub r8, rsi
    r8 = t332;

    // 0x1401e28b7: movzx ecx, cl
    rcx = t333;

    // 0x1401e28be: imul r8, rcx
    r8 = t334;

    // 0x1401e28c2: or rax, rbx
    rax = t335;

    // 0x1401e28c5: sete bl
    rbx = t336;

    // 0x1401e28d2: mov rdx, r11
    rdx = v8539;

    // 0x1401e28d5: xor rdx, r10
    rdx = t337;

    // 0x1401e28d8: imul rdx, r10
    rdx = t338;

    // 0x1401e28dc: mov rcx, rdx
    rcx = v8807;

    // 0x1401e28df: shr rcx, 0x3c
    rcx = t339;

    // 0x1401e28e3: mov rax, rdx
    rax = v8807;

    // 0x1401e28e6: shr rax, 0x20
    rax = t340;

    // 0x1401e28ea: shr rax, cl
    rax = t341;

    // 0x1401e28ed: and bl, r13b
    rbx = t342;

    // 0x1401e28f0: xor rax, rdx
    rax = t343;

    // 0x1401e28f3: imul rax, r10
    rax = t344;

    // 0x1401e28f7: xor rax, rdi
    rax = t345;

    // 0x1401e290a: sete r13b
    r13 = t346;

    // 0x1401e2918: xor r11, rax
    r11 = t347;

    // 0x1401e291b: imul r11, rax
    r11 = t348;

    // 0x1401e291f: mov rcx, r11
    rcx = v8889;

    // 0x1401e2922: shr rcx, 0x3c
    rcx = t349;

    // 0x1401e2926: mov rdx, r11
    rdx = v8889;

    // 0x1401e2929: shr rdx, 0x20
    rdx = t350;

    // 0x1401e292d: shr rdx, cl
    rdx = t351;

    // 0x1401e2930: movzx ecx, bl
    rcx = t352;

    // 0x1401e2933: and r13d, ecx
    r13 = t353;

    // 0x1401e2936: xor rdx, r11
    rdx = t354;

    // 0x1401e2939: imul rdx, rax
    rdx = t355;

    // 0x1401e293d: xor rdx, rdi
    rdx = t356;

    // 0x1401e2940: sub rdx, r14
    rdx = t357;

    // 0x1401e2943: sub rdx, r15
    rdx = t358;

    // 0x1401e2946: sub rdx, r9
    rdx = v8956;

    // 0x1401e2949: sub rdx, r8
    rdx = t359;

    // 0x1401e2956: add rcx, rdx
    rcx = t360;

    // 0x1401e2959: mov r10, qword ptr [rbp - 0x80]
    r10 = v6671;

    // 0x1401e295d: add rsi, r10
    rsi = t361;

    // 0x1401e2960: add rsi, r8
    rsi = t362;

    // 0x1401e296d: add rax, rsi
    rax = t363;

    // 0x1401e2970: imul rcx, r13
    rcx = t364;

    // 0x1401e2974: add rax, rcx
    rax = t365;

    // 0x1401e2981: xor rsi, r12
    rsi = t366;

    // 0x1401e2984: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6684;

    // 0x1401e2988: sub rdx, rsi
    rdx = t367;

    // 0x1401e2995: add rcx, rdx
    rcx = t368;

    // 0x1401e29a2: add rdx, rsi
    rdx = t369;

    // 0x1401e29af: xor rsi, r12
    rsi = t370;

    // 0x1401e29bc: xor rdi, r12
    rdi = t371;

    // 0x1401e29c9: xor r8, r12
    r8 = t372;

    // 0x1401e29cc: mov ebx, r12d
    rbx = t373;

    // 0x1401e29cf: not bl
    rbx = t374;

    // 0x1401e29d1: or bl, byte ptr [rbp - 1]
    rbx = t375;

    // 0x1401e29d4: movzx r9d, bl
    r9 = t376;

    // 0x1401e29d8: and r9d, 1
    r9 = t377;

    // 0x1401e29dc: or r9, r13
    r9 = t378;

    // 0x1401e29df: imul rcx, r9
    rcx = t379;

    // 0x1401e29e3: add rdx, rcx
    rdx = t380;

    // 0x1401e29e6: mov r12, qword ptr [rbp - 0x90]
    r12 = v6712;

    // 0x1401e29f6: mov r14, qword ptr [rbp - 0x28]
    r14 = v8485;

    // 0x1401e29fa: or r14, qword ptr [rbp - 0x30]
    r14 = v8331;

    // 0x1401e29fe: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6992;

    // 0x1401e2a02: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6820;

    // 0x1401e2a06: sub rdx, rcx
    rdx = t381;

    // 0x1401e2a09: imul rdx, r14
    rdx = t382;

    // 0x1401e2a0d: mov r11, qword ptr [rbp - 0x68]
    r11 = v6963;

    // 0x1401e2a11: sub r11, rcx
    r11 = t383;

    // 0x1401e2a14: sub r11, rdx
    r11 = t384;

    // 0x1401e2a17: mov r15, qword ptr [rbp - 0x20]
    r15 = v8770;

    // 0x1401e2a1b: imul r11, r15
    r11 = t385;

    // 0x1401e2a1f: add r11, rdx
    r11 = t386;

    // 0x1401e2a22: add rcx, r11
    rcx = t387;

    // 0x1401e2a25: neg r11
    r11 = t388;

    // 0x1401e2a28: imul r11, r13
    r11 = t389;

    // 0x1401e2a2c: add r11, rcx
    r11 = t390;

    // 0x1401e2a37: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6807;

    // 0x1401e2a3e: mov r11, qword ptr [rbp - 0x70]
    r11 = v6749;

    // 0x1401e2a45: sub rcx, rsi
    rcx = t391;

    // 0x1401e2a48: mov rdx, rcx
    rdx = v9271;

    // 0x1401e2a55: add rcx, rdx
    rcx = t392;

    // 0x1401e2a58: imul rcx, r9
    rcx = t393;

    // 0x1401e2a5c: add rsi, r11
    rsi = t394;

    // 0x1401e2a69: add rdx, rsi
    rdx = t395;

    // 0x1401e2a6c: add rdx, rcx
    rdx = t396;

    // 0x1401e2a77: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7619;

    // 0x1401e2a7b: sub rdx, rdi
    rdx = t397;

    // 0x1401e2a88: add rcx, rdx
    rcx = t398;

    // 0x1401e2a95: add rdx, rdi
    rdx = t399;

    // 0x1401e2a98: mov r11, qword ptr [rbp - 0x58]
    r11 = v7828;

    // 0x1401e2a9c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8030;

    // 0x1401e2aa0: or r11, rbx
    r11 = t400;

    // 0x1401e2aa3: imul rcx, r11
    rcx = t401;

    // 0x1401e2aa7: add rdx, rcx
    rdx = t402;

    // 0x1401e2ab2: mov rcx, r10
    rcx = v8990;

    // 0x1401e2ab5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6801;

    // 0x1401e2abc: add rcx, rdi
    rcx = t403;

    // 0x1401e2abf: sub r8, rcx
    r8 = t404;

    // 0x1401e2ac2: mov rsi, rcx
    rsi = v9400;

    // 0x1401e2ac5: mov r9, qword ptr [rbp - 0x40]
    r9 = v7637;

    // 0x1401e2ac9: sub r8, r9
    r8 = t405;

    // 0x1401e2ad6: add rcx, r8
    rcx = t406;

    // 0x1401e2ae3: add rdx, rsi
    rdx = t407;

    // 0x1401e2ae6: imul rcx, r11
    rcx = t408;

    // 0x1401e2aea: mov rsi, r9
    rsi = v9418;

    // 0x1401e2aed: add rsi, rdx
    rsi = t409;

    // 0x1401e2af0: add rsi, rcx
    rsi = t410;

    // 0x1401e2b05: add rcx, qword ptr [rbp - 0x50]
    rcx = t411;

    // 0x1401e2b09: imul rcx, rbx
    rcx = t412;

    // 0x1401e2b0d: add rcx, rdx
    rcx = t413;

    // 0x1401e2b10: add rcx, 0x1e3cc
    rcx = t414;

    // 0x1401e2b29: mov rsi, r11
    rsi = v9366;

    // 0x1401e2b2c: imul rcx, r11
    rcx = t415;

    // 0x1401e2b3a: imul rsi, rdx
    rsi = t416;

    // 0x1401e2b48: add rdx, rsi
    rdx = t417;

    // 0x1401e2b4b: imul rdx, r14
    rdx = t418;

    // 0x1401e2b4f: or r13, r15
    r13 = t419;

    // 0x1401e2b52: sub rsi, rdx
    rsi = t420;

    // 0x1401e2b55: mov r8, rsi
    r8 = v9557;

    // 0x1401e2b62: add rsi, r8
    rsi = t421;

    // 0x1401e2b65: imul rsi, r13
    rsi = t422;

    // 0x1401e2b69: add rcx, rdi
    rcx = t423;

    // 0x1401e2b6c: add rcx, rdx
    rcx = t424;

    // 0x1401e2b6f: add rcx, rsi
    rcx = t425;

    // 0x1401e2b7c: add rdx, rcx
    rdx = t426;

    // 0x1401e2b7f: add rdx, rax
    rdx = t427;

    // 0x1401e2b82: add rsp, 0xa0
    rsp = t428;

    // 0x1401e2b89: pop rbp
    rbp = v5745;
    rsp = t429;

    // 0x1404794c7: mov rsp, r12
    rsp = v9139;

    // 0x1404794ca: call 0x14038d18e
    rsp = t430;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9131;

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
    rsi = v9240;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9313;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t431;

    // 0x1404794cf: lea rsp, [rsp + 0x1c0]
    rsp = t432;

    // 0x1404794d7: ret
    rsp = t433;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t448;
    *(uint8_t*)0x7fff001fee96 = t449;
    *(uint8_t*)0x7fff001fee95 = t450;
    *(uint8_t*)0x7fff001fee94 = t451;
    *(uint8_t*)0x7fff001fee93 = t452;
    *(uint8_t*)0x7fff001fee92 = t453;
    *(uint8_t*)0x7fff001fee91 = t454;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t455;
    *(uint8_t*)0x7fff001feece = t456;
    *(uint8_t*)0x7fff001feecd = t457;
    *(uint8_t*)0x7fff001feecc = t458;
    *(uint8_t*)0x7fff001feecb = t459;
    *(uint8_t*)0x7fff001feeca = t460;
    *(uint8_t*)0x7fff001feec9 = t461;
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
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t469;
    *(uint8_t*)0x7fff001fef2e = t470;
    *(uint8_t*)0x7fff001fef2d = t471;
    *(uint8_t*)0x7fff001fef2c = t472;
    *(uint8_t*)0x7fff001fef2b = t473;
    *(uint8_t*)0x7fff001fef2a = t474;
    *(uint8_t*)0x7fff001fef29 = t475;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t476;
    *(uint8_t*)0x7fff001fef3e = t477;
    *(uint8_t*)0x7fff001fef3d = t478;
    *(uint8_t*)0x7fff001fef3c = t479;
    *(uint8_t*)0x7fff001fef3b = t480;
    *(uint8_t*)0x7fff001fef3a = t481;
    *(uint8_t*)0x7fff001fef39 = t482;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t504;
    *(uint8_t*)0x7fff001fef9e = t505;
    *(uint8_t*)0x7fff001fef9d = t506;
    *(uint8_t*)0x7fff001fef9c = t507;
    *(uint8_t*)0x7fff001fef9b = t508;
    *(uint8_t*)0x7fff001fef9a = t509;
    *(uint8_t*)0x7fff001fef99 = t510;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403d9cb4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023ec17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023ec25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14023ec3a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1401e21a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401e21af: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe;
    *(uint8_t*)0x7fff001fedb6 = 0x9e;
    *(uint8_t*)0x7fff001fedb5 = 0x3e;
    *(uint8_t*)0x7fff001fedb4 = 0xf4;
    *(uint8_t*)0x7fff001fedb3 = 0x89;
    *(uint8_t*)0x7fff001fedb2 = 0xea;
    *(uint8_t*)0x7fff001fedb1 = 0xa;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x1401e21b8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t518;
    *(uint8_t*)0x7fff001fee1e = t519;
    *(uint8_t*)0x7fff001fee1d = t520;
    *(uint8_t*)0x7fff001fee1c = t521;
    *(uint8_t*)0x7fff001fee1b = t522;
    *(uint8_t*)0x7fff001fee1a = t523;
    *(uint8_t*)0x7fff001fee19 = t524;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1401e21c1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t525;
    *(uint8_t*)0x7fff001fedd6 = t526;
    *(uint8_t*)0x7fff001fedd5 = t527;
    *(uint8_t*)0x7fff001fedd4 = t528;
    *(uint8_t*)0x7fff001fedd3 = t529;
    *(uint8_t*)0x7fff001fedd2 = t530;
    *(uint8_t*)0x7fff001fedd1 = t531;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1401e21e2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbe1aab4e94e86ee1;

    // 0x1401e21f6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbe1aab4e94e86ee2;

    // 0x1401e222e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2846;

    // 0x1401e2247: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2941;

    // 0x1401e2255: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2954;

    // 0x1401e225c: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed97 = t532;
    *(uint8_t*)0x7fff001fed96 = t533;
    *(uint8_t*)0x7fff001fed95 = t534;
    *(uint8_t*)0x7fff001fed94 = t535;
    *(uint8_t*)0x7fff001fed93 = t536;
    *(uint8_t*)0x7fff001fed92 = t537;
    *(uint8_t*)0x7fff001fed91 = t538;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x1401e229e: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed90 = v3012;

    // 0x1401e22b5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2935;

    // 0x1401e22d6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x71;
    *(uint8_t*)0x7fff001fedce = 0xe5;
    *(uint8_t*)0x7fff001fedcd = 0x42;
    *(uint8_t*)0x7fff001fedcc = 0xaf;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0xdf;
    *(uint8_t*)0x7fff001fedc9 = 0x80;
    *(uint64_t*)0x7fff001fedc8 = v3097;

    // 0x1401e22ed: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xd2903f2dc47ec1fc;

    // 0x1401e22f4: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fed97 = 0x71;
    *(uint8_t*)0x7fff001fed96 = 0xe5;
    *(uint8_t*)0x7fff001fed95 = 0x42;
    *(uint8_t*)0x7fff001fed94 = 0xaf;
    *(uint8_t*)0x7fff001fed93 = 0xf6;
    *(uint8_t*)0x7fff001fed92 = 0xdf;
    *(uint8_t*)0x7fff001fed91 = 0x80;
    *(uint64_t*)0x7fff001fed90 = v3097;

    // 0x1401e2304: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x8b423ec62da2b4c;

    // 0x1401e2314: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x8b423ec62da2b4b;

    // 0x1401e2330: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x1401e2399: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3311;

    // 0x1401e23aa: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2883;

    // 0x1401e24f3: cmp r14, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x1401e250c: and ecx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1401e25bf: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3958;

    // 0x1401e25d0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t548;
    *(uint8_t*)0x7fff001fedf6 = t549;
    *(uint8_t*)0x7fff001fedf5 = t550;
    *(uint8_t*)0x7fff001fedf4 = t551;
    *(uint8_t*)0x7fff001fedf3 = t552;
    *(uint8_t*)0x7fff001fedf2 = t553;
    *(uint8_t*)0x7fff001fedf1 = t554;
    *(uint64_t*)0x7fff001fedf0 = v3769;

    // 0x1401e25f2: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3751;

    // 0x1401e2626: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b2b08d7682d7ab;

    // 0x1401e265b: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4157;

    // 0x1401e2669: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4186;

    // 0x1401e2738: mov r8d, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x1401e274e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4455;

    // 0x1401e279b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x22b8a5cd4a766d85;

    // 0x1401e27d0: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4609;

    // 0x1401e28ba: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4891;

    // 0x1401e2907: cmp rax, rcx
    *(bytes<0>*)<sym> = t556;

    // 0x1401e29ed: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t557;
    *(uint8_t*)0x7fff001fee46 = t558;
    *(uint8_t*)0x7fff001fee45 = t559;
    *(uint8_t*)0x7fff001fee44 = t560;
    *(uint8_t*)0x7fff001fee43 = t561;
    *(uint8_t*)0x7fff001fee42 = t562;
    *(uint8_t*)0x7fff001fee41 = t563;
    *(uint64_t*)0x7fff001fee40 = v5140;

    // 0x1401e29f1: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v5245;

    // 0x1401e2a2f: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t571;
    *(uint8_t*)0x7fff001feece = t572;
    *(uint8_t*)0x7fff001feecd = t573;
    *(uint8_t*)0x7fff001feecc = t574;
    *(uint8_t*)0x7fff001feecb = t575;
    *(uint8_t*)0x7fff001feeca = t576;
    *(uint8_t*)0x7fff001feec9 = t577;
    *(uint64_t*)0x7fff001feec8 = v5354;

    // 0x1401e2a6f: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5427;

    // 0x1401e2aaa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5491;

    // 0x1401e2af3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t578;
    *(uint8_t*)0x7fff001fefe6 = t579;
    *(uint8_t*)0x7fff001fefe5 = t580;
    *(uint8_t*)0x7fff001fefe4 = t581;
    *(uint8_t*)0x7fff001fefe3 = t582;
    *(uint8_t*)0x7fff001fefe2 = t583;
    *(uint8_t*)0x7fff001fefe1 = t584;
    *(uint64_t*)0x7fff001fefe0 = v5576;

    // 0x1401e2b17: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v5617;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5749;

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
    *(bytes<0>*)<sym> = t585;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v5835;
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
    *(bytes<0>*)<sym> = t586;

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
    *(uint128_t*)0x7fff001fefe8 = v5896;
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
    *(bytes<0>*)<sym> = t587;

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
    *(uint128_t*)0x7fff001fefb8 = v5987;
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
    *(bytes<0>*)<sym> = t588;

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
    *(uint128_t*)0x7fff001fef98 = v6048;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t589;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5436;
    *(uint8_t*)0x7fff001fef8e = v5437;
    *(uint8_t*)0x7fff001fef8d = v5438;
    *(uint8_t*)0x7fff001fef8c = v5439;
    *(uint8_t*)0x7fff001fef8b = v5440;
    *(uint8_t*)0x7fff001fef8a = v5441;
    *(uint8_t*)0x7fff001fef89 = v5442;
    *(uint128_t*)0x7fff001fef88 = v6079;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t590;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6110;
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
    *(bytes<0>*)<sym> = t591;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5363;
    *(uint8_t*)0x7fff001fef26 = v5364;
    *(uint8_t*)0x7fff001fef25 = v5365;
    *(uint8_t*)0x7fff001fef24 = v5366;
    *(uint8_t*)0x7fff001fef23 = v5367;
    *(uint8_t*)0x7fff001fef22 = v5368;
    *(uint8_t*)0x7fff001fef21 = v5369;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6291;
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
    *(bytes<0>*)<sym> = t592;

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
    *(uint128_t*)0x7fff001feee8 = v6382;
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
    *(bytes<0>*)<sym> = t593;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6443;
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
    *(bytes<0>*)<sym> = t594;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5267;
    *(uint8_t*)0x7fff001feea6 = v5268;
    *(uint8_t*)0x7fff001feea5 = v5269;
    *(uint8_t*)0x7fff001feea4 = v5270;
    *(uint8_t*)0x7fff001feea3 = v5271;
    *(uint8_t*)0x7fff001feea2 = v5272;
    *(uint8_t*)0x7fff001feea1 = v5273;
    *(uint8_t*)0x7fff001fee9f = v5256;
    *(uint8_t*)0x7fff001fee9e = v5257;
    *(uint8_t*)0x7fff001fee9d = v5258;
    *(uint8_t*)0x7fff001fee9c = v5259;
    *(uint8_t*)0x7fff001fee9b = v5260;
    *(uint8_t*)0x7fff001fee9a = v5261;
    *(uint8_t*)0x7fff001fee99 = v5262;
    *(uint128_t*)0x7fff001fee98 = v6534;

    // 0x141f8bfb6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t595;
    *(uint8_t*)0x7fff001fee9e = t596;
    *(uint8_t*)0x7fff001fee9d = t597;
    *(uint8_t*)0x7fff001fee9c = t598;
    *(uint8_t*)0x7fff001fee9b = t599;
    *(uint8_t*)0x7fff001fee9a = t600;
    *(uint8_t*)0x7fff001fee99 = t601;
    *(uint64_t*)0x7fff001fee98 = v6589;

    // 0x141f8bfc7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t602;
    *(uint8_t*)0x7fff001ff03e = t603;
    *(uint8_t*)0x7fff001ff03d = t604;
    *(uint8_t*)0x7fff001ff03c = t605;
    *(uint8_t*)0x7fff001ff03b = t606;
    *(uint8_t*)0x7fff001ff03a = t607;
    *(uint8_t*)0x7fff001ff039 = t608;
    *(uint64_t*)0x7fff001ff038 = v6610;

    // 0x1401e21a0: push rbp
    *(uint8_t*)0x7fff001fee87 = t609;
    *(uint8_t*)0x7fff001fee86 = t610;
    *(uint8_t*)0x7fff001fee85 = t611;
    *(uint8_t*)0x7fff001fee84 = t612;
    *(uint8_t*)0x7fff001fee83 = t613;
    *(uint8_t*)0x7fff001fee82 = t614;
    *(uint8_t*)0x7fff001fee81 = t615;
    *(uint64_t*)0x7fff001fee80 = v5745;

    // 0x1401e21af: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v6671;

    // 0x1401e21b8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee6f = t623;
    *(uint8_t*)0x7fff001fee6e = t624;
    *(uint8_t*)0x7fff001fee6d = t625;
    *(uint8_t*)0x7fff001fee6c = t626;
    *(uint8_t*)0x7fff001fee6b = t627;
    *(uint8_t*)0x7fff001fee6a = t628;
    *(uint8_t*)0x7fff001fee69 = t629;
    *(uint64_t*)0x7fff001fee68 = v6684;

    // 0x1401e21c1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee27 = t630;
    *(uint8_t*)0x7fff001fee26 = t631;
    *(uint8_t*)0x7fff001fee25 = t632;
    *(uint8_t*)0x7fff001fee24 = t633;
    *(uint8_t*)0x7fff001fee23 = t634;
    *(uint8_t*)0x7fff001fee22 = t635;
    *(uint8_t*)0x7fff001fee21 = t636;
    *(uint64_t*)0x7fff001fee20 = v6697;

    // 0x1401e21e2: cmp r12, rax
    *(bytes<0>*)<sym> = t637;

    // 0x1401e21e5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee7f = t638;
    *(uint8_t*)0x7fff001fee7f = t638;

    // 0x1401e21f6: cmp r12, rax
    *(bytes<0>*)<sym> = t639;

    // 0x1401e222e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001fedf7 = t640;
    *(uint8_t*)0x7fff001fedf6 = t641;
    *(uint8_t*)0x7fff001fedf5 = t642;
    *(uint8_t*)0x7fff001fedf4 = t643;
    *(uint8_t*)0x7fff001fedf3 = t644;
    *(uint8_t*)0x7fff001fedf2 = t645;
    *(uint8_t*)0x7fff001fedf1 = t646;
    *(uint64_t*)0x7fff001fedf0 = v6712;

    // 0x1401e2247: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6807;

    // 0x1401e2255: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6820;

    // 0x1401e225c: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fede7 = t647;
    *(uint8_t*)0x7fff001fede6 = t648;
    *(uint8_t*)0x7fff001fede5 = t649;
    *(uint8_t*)0x7fff001fede4 = t650;
    *(uint8_t*)0x7fff001fede3 = t651;
    *(uint8_t*)0x7fff001fede2 = t652;
    *(uint8_t*)0x7fff001fede1 = t653;
    *(uint64_t*)0x7fff001fede0 = v6710;

    // 0x1401e229e: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fede7 = t654;
    *(uint8_t*)0x7fff001fede6 = t655;
    *(uint8_t*)0x7fff001fede5 = t656;
    *(uint8_t*)0x7fff001fede4 = t657;
    *(uint8_t*)0x7fff001fede3 = t658;
    *(uint8_t*)0x7fff001fede2 = t659;
    *(uint8_t*)0x7fff001fede1 = t660;
    *(uint64_t*)0x7fff001fede0 = v6878;

    // 0x1401e22b5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v6801;

    // 0x1401e22d6: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fee1f = t661;
    *(uint8_t*)0x7fff001fee1e = t662;
    *(uint8_t*)0x7fff001fee1d = t663;
    *(uint8_t*)0x7fff001fee1c = t664;
    *(uint8_t*)0x7fff001fee1b = t665;
    *(uint8_t*)0x7fff001fee1a = t666;
    *(uint8_t*)0x7fff001fee19 = t667;
    *(uint64_t*)0x7fff001fee18 = v6963;

    // 0x1401e22ed: cmp r12, rsi
    *(bytes<0>*)<sym> = t668;

    // 0x1401e22f4: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fede7 = t661;
    *(uint8_t*)0x7fff001fede6 = t662;
    *(uint8_t*)0x7fff001fede5 = t663;
    *(uint8_t*)0x7fff001fede4 = t664;
    *(uint8_t*)0x7fff001fede3 = t665;
    *(uint8_t*)0x7fff001fede2 = t666;
    *(uint8_t*)0x7fff001fede1 = t667;
    *(uint64_t*)0x7fff001fede0 = v6963;

    // 0x1401e2304: cmp r12, rsi
    *(bytes<0>*)<sym> = t669;

    // 0x1401e2314: cmp r12, rsi
    *(bytes<0>*)<sym> = t670;

    // 0x1401e2330: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fee0f = t671;
    *(uint8_t*)0x7fff001fee0e = t672;
    *(uint8_t*)0x7fff001fee0d = t673;
    *(uint8_t*)0x7fff001fee0c = t674;
    *(uint8_t*)0x7fff001fee0b = t675;
    *(uint8_t*)0x7fff001fee0a = t676;
    *(uint8_t*)0x7fff001fee09 = t677;
    *(uint64_t*)0x7fff001fee08 = v6992;

    // 0x1401e233a: movzx esi, bl
    *(bytes<0>*)<sym> = t678;
    *(bytes<0>*)<sym> = t679;

    // 0x1401e2399: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fede7 = t680;
    *(uint8_t*)0x7fff001fede6 = t681;
    *(uint8_t*)0x7fff001fede5 = t682;
    *(uint8_t*)0x7fff001fede4 = t683;
    *(uint8_t*)0x7fff001fede3 = t684;
    *(uint8_t*)0x7fff001fede2 = t685;
    *(uint8_t*)0x7fff001fede1 = t686;
    *(uint64_t*)0x7fff001fede0 = v7179;

    // 0x1401e23aa: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v6749;

    // 0x1401e24f3: cmp r14, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x1401e250c: and ecx, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x1401e25b9: mov r8d, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x1401e25bc: and r8d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1401e25bf: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001fee2f = t691;
    *(uint8_t*)0x7fff001fee2e = t692;
    *(uint8_t*)0x7fff001fee2d = t693;
    *(uint8_t*)0x7fff001fee2c = t694;
    *(uint8_t*)0x7fff001fee2b = t695;
    *(uint8_t*)0x7fff001fee2a = t696;
    *(uint8_t*)0x7fff001fee29 = t697;
    *(uint64_t*)0x7fff001fee28 = v7828;

    // 0x1401e25d0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fee47 = t698;
    *(uint8_t*)0x7fff001fee46 = t699;
    *(uint8_t*)0x7fff001fee45 = t700;
    *(uint8_t*)0x7fff001fee44 = t701;
    *(uint8_t*)0x7fff001fee43 = t702;
    *(uint8_t*)0x7fff001fee42 = t703;
    *(uint8_t*)0x7fff001fee41 = t704;
    *(uint64_t*)0x7fff001fee40 = v7637;

    // 0x1401e25f2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee3f = t705;
    *(uint8_t*)0x7fff001fee3e = t706;
    *(uint8_t*)0x7fff001fee3d = t707;
    *(uint8_t*)0x7fff001fee3c = t708;
    *(uint8_t*)0x7fff001fee3b = t709;
    *(uint8_t*)0x7fff001fee3a = t710;
    *(uint8_t*)0x7fff001fee39 = t711;
    *(uint64_t*)0x7fff001fee38 = v7619;

    // 0x1401e2626: cmp r9, rcx
    *(bytes<0>*)<sym> = t712;

    // 0x1401e2655: movzx eax, al
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1401e2658: and r9d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x1401e265b: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v8030;

    // 0x1401e2669: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee37 = t723;
    *(uint8_t*)0x7fff001fee36 = t724;
    *(uint8_t*)0x7fff001fee35 = t725;
    *(uint8_t*)0x7fff001fee34 = t726;
    *(uint8_t*)0x7fff001fee33 = t727;
    *(uint8_t*)0x7fff001fee32 = t728;
    *(uint8_t*)0x7fff001fee31 = t729;
    *(uint64_t*)0x7fff001fee30 = v8059;

    // 0x1401e2735: mov edx, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x1401e2738: mov r8d, r15d
    *(bytes<0>*)<sym> = t730;

    // 0x1401e274b: movzx edx, dl
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x1401e274e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee57 = t733;
    *(uint8_t*)0x7fff001fee56 = t734;
    *(uint8_t*)0x7fff001fee55 = t735;
    *(uint8_t*)0x7fff001fee54 = t736;
    *(uint8_t*)0x7fff001fee53 = t737;
    *(uint8_t*)0x7fff001fee52 = t738;
    *(uint8_t*)0x7fff001fee51 = t739;
    *(uint64_t*)0x7fff001fee50 = v8331;

    // 0x1401e279b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x50d3b18fdc57fefc;

    // 0x1401e27d0: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8485;

    // 0x1401e289d: mov ecx, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x1401e28b7: movzx ecx, cl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x1401e28ba: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = t742;
    *(uint8_t*)0x7fff001fee66 = t743;
    *(uint8_t*)0x7fff001fee65 = t744;
    *(uint8_t*)0x7fff001fee64 = t745;
    *(uint8_t*)0x7fff001fee63 = t746;
    *(uint8_t*)0x7fff001fee62 = t747;
    *(uint8_t*)0x7fff001fee61 = t748;
    *(uint64_t*)0x7fff001fee60 = v8770;

    // 0x1401e2907: cmp rax, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x1401e2930: movzx ecx, bl
    *(bytes<0>*)<sym> = t750;
    *(bytes<0>*)<sym> = t751;

    // 0x1401e2933: and r13d, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x1401e29cc: mov ebx, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x1401e29d4: movzx r9d, bl
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x1401e29d8: and r9d, 1
    *(bytes<0>*)<sym> = t755;

    // 0x1401e29ed: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee9f = t756;
    *(uint8_t*)0x7fff001fee9e = t757;
    *(uint8_t*)0x7fff001fee9d = t758;
    *(uint8_t*)0x7fff001fee9c = t759;
    *(uint8_t*)0x7fff001fee9b = t760;
    *(uint8_t*)0x7fff001fee9a = t761;
    *(uint8_t*)0x7fff001fee99 = t762;
    *(uint64_t*)0x7fff001fee98 = v9022;

    // 0x1401e29f1: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001feea7 = t763;
    *(uint8_t*)0x7fff001feea6 = t764;
    *(uint8_t*)0x7fff001feea5 = t765;
    *(uint8_t*)0x7fff001feea4 = t766;
    *(uint8_t*)0x7fff001feea3 = t767;
    *(uint8_t*)0x7fff001feea2 = t768;
    *(uint8_t*)0x7fff001feea1 = t769;
    *(uint64_t*)0x7fff001feea0 = v9131;

    // 0x1401e2a2f: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001fef27 = t770;
    *(uint8_t*)0x7fff001fef26 = t771;
    *(uint8_t*)0x7fff001fef25 = t772;
    *(uint8_t*)0x7fff001fef24 = t773;
    *(uint8_t*)0x7fff001fef23 = t774;
    *(uint8_t*)0x7fff001fef22 = t775;
    *(uint8_t*)0x7fff001fef21 = t776;
    *(uint64_t*)0x7fff001fef20 = v9240;

    // 0x1401e2a6f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef8f = t777;
    *(uint8_t*)0x7fff001fef8e = t778;
    *(uint8_t*)0x7fff001fef8d = t779;
    *(uint8_t*)0x7fff001fef8c = t780;
    *(uint8_t*)0x7fff001fef8b = t781;
    *(uint8_t*)0x7fff001fef8a = t782;
    *(uint8_t*)0x7fff001fef89 = t783;
    *(uint64_t*)0x7fff001fef88 = v9313;

    // 0x1401e2aaa: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = t784;
    *(uint8_t*)0x7fff001ff036 = t785;
    *(uint8_t*)0x7fff001ff035 = t786;
    *(uint8_t*)0x7fff001ff034 = t787;
    *(uint8_t*)0x7fff001ff033 = t788;
    *(uint8_t*)0x7fff001ff032 = t789;
    *(uint8_t*)0x7fff001ff031 = t790;
    *(uint64_t*)0x7fff001ff030 = v9377;

    // 0x1401e2af3: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff03f = t791;
    *(uint8_t*)0x7fff001ff03e = t792;
    *(uint8_t*)0x7fff001ff03d = t793;
    *(uint8_t*)0x7fff001ff03c = t794;
    *(uint8_t*)0x7fff001ff03b = t795;
    *(uint8_t*)0x7fff001ff03a = t796;
    *(uint8_t*)0x7fff001ff039 = t797;
    *(uint64_t*)0x7fff001ff038 = v9462;

    // 0x1401e2b17: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff047 = t798;
    *(uint8_t*)0x7fff001ff046 = t799;
    *(uint8_t*)0x7fff001ff045 = t800;
    *(uint8_t*)0x7fff001ff044 = t801;
    *(uint8_t*)0x7fff001ff043 = t802;
    *(uint8_t*)0x7fff001ff042 = t803;
    *(uint8_t*)0x7fff001ff041 = t804;
    *(uint64_t*)0x7fff001ff040 = v9503;

    // 0x1404794ca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x47;
    *(uint8_t*)0x7fff001fee91 = 0x94;
    *(uint64_t*)0x7fff001fee90 = 0x1404794cf;
```
