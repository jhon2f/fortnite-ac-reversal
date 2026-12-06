# Devirtualized pseudocode — chain bdll_1803bed8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bed8a` |
| seed | `0xa198ab9b336786ca` |
| insns_emulated | `4000` |
| expected_insns | `1926` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234277f33` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1827 |
| raw mem_writes | 5855 |
| stmts after lifting | 3818 |
| constant-only writes before fold | 1620 |
| constant-only writes after fold  | 1620 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1090 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234277f35
```

## CSE common sub-expressions

```
    t1 = (v3373 - v3319)
    t2 = (v3366 + v3375)
    t3 = (v3383 - v3360)
    t4 = (v3399 + v3391)
    t5 = (v3411 + v3360)
    t6 = (v3415 + v2782)
    t7 = (v3442 + 0xffffffffffffffd0)
    t8 = -(v3415)
    t9 = (v3464 - v3466)
   t10 = (v3476 + v3466)
   t11 = (v3530 - v3526)
   t12 = (v3579 + v3587)
   t13 = (v3571 - v3587)
   t14 = (v3607 + v3599)
   t15 = (v3617 - v3630)
   t16 = (v3644 - v3630)
   t17 = (v3646 - v3640)
   t18 = (v3640 + v3630)
   t19 = (v3670 + v3662)
   t20 = (v3699 + v3375)
   t21 = (v3706 - v3753)
   t22 = (v3765 + v3757)
   t23 = (v3783 + v3785)
   t24 = (v3775 - v3785)
   t25 = (v3816 + v3014)
   t26 = (v3832 - v3826)
   t27 = (v3826 + v3807)
   t28 = (v3856 + v3848)
   t29 = (v3858 + v3866)
   t30 = (v3966 - v2805)
   t31 = (v3987 - v3897)
   t32 = (v4002 - v3962)
   t33 = (v4029 + v4010)
   t34 = (v4097 - v4093)
   t35 = (v4113 + v4105)
   t36 = (v4123 + v4093)
   t37 = (v4131 + v4139)
   t38 = (v4600 + v3989)
   t39 = (v4607 - v4565)
   t40 = (v4615 - v4594)
   t41 = (v4631 + v4623)
   t42 = -(v4665)
   t43 = (v4657 + v4665)
   t44 = (v4690 + v4698)
   t45 = (v4716 >> 0x21)
   t46 = (0xc + v4714)
   t47 = (v4725 & v4727)
   t48 = zext<?>(v4744)
   t49 = (v4745 << 0x21)
   t50 = (v4753 | v4729)
   t51 = (0x8 + v4712)
   t52 = (v4815 & v4813)
   t53 = (v4824 - v4760)
   t54 = (v4844 >> 0x29)
   t55 = zext<?>(v4861)
   t56 = zext<?>(v4870)
   t57 = (v4904 + v4817)
   t58 = (v4862 << 0x29)
   t59 = (v4912 + v4920)
   t60 = (v4945 - v4969)
   t61 = (v4961 + v4969)
   t62 = (v4981 + v4989)
   t63 = (v5049 + v3968)
   t64 = (v5056 - v5018)
   t65 = (v5068 - v5064)
   t66 = (v5084 + v5076)
   t67 = (v5003 >> 0x16)
   t68 = (v5102 + v5156)
   t69 = (v5168 - v5127)
   t70 = (v5178 + v5127)
   t71 = (v5256 ^ v5254)
   t72 = (v5258 * v5254)
   t73 = (v5269 >> 0x3c)
   t74 = (v5278 >> 0x20)
   t75 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t76 = (v5296 ^ v5294)
   t77 = (v5298 * v5294)
   t78 = (v5309 >> 0x3c)
   t79 = (v5318 >> 0x20)
   t80 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t81 = (v5287 ^ v5265)
   t82 = (v5334 * v5254)
   t83 = (v5327 ^ v5305)
   t84 = (v5345 * v5294)
   t85 = (v5341 ^ v5352)
   t86 = (v5363 + v5356)
   t87 = (v5375 ^ v5373)
   t88 = (v5377 * v5373)
   t89 = (v5388 >> 0x3c)
   t90 = (v5397 >> 0x20)
   t91 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t92 = (v5406 ^ v5384)
   t93 = (v5413 * v5373)
   t94 = (v5420 ^ v5352)
   t95 = (v5431 ^ v5424)
   t96 = (v5442 ^ v5440)
   t97 = (v5455 * v5440)
   t98 = (v5466 >> 0x3c)
   t99 = (v5475 >> 0x20)
  t100 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
  t101 = (v5484 ^ v5462)
  t102 = (v5491 * v5440)
  t103 = (v5498 ^ v5352)
  t104 = (v5509 ^ v5502)
  t105 = (v5511 | v5433)
  t106 = concat(0x0, ((v5549 == 1) ? 0x1 : 0x0))
  t107 = (v5555 ^ v5553)
  t108 = (v5557 * v5553)
  t109 = (v5568 >> 0x3c)
  t110 = (v5577 >> 0x20)
  t111 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
  t112 = (v5586 ^ v5564)
  t113 = (v5599 * v5553)
  t114 = (v5606 ^ v5352)
  t115 = concat(0x0, ((v5632 == 1) ? 0x1 : 0x0))
  t116 = (v5640 ^ v5636)
  t117 = (v5642 * v5636)
  t118 = (v5653 >> 0x3c)
  t119 = (v5662 >> 0x20)
  t120 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
  t121 = zext<?>(v5678)
  t122 = (v5679 * v5365)
  t123 = (v5671 ^ v5649)
  t124 = (v5690 * v5636)
  t125 = (v5703 ^ v5701)
  t126 = (v5705 * v5701)
  t127 = (v5716 >> 0x3c)
  t128 = (v5725 >> 0x20)
  t129 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t130 = (v5734 ^ v5712)
  t131 = (v5741 * v5701)
  t132 = (v5697 ^ v5748)
  t133 = (v5761 ^ v5759)
  t134 = (v5765 * v5759)
  t135 = (v5776 >> 0x3c)
  t136 = (v5785 >> 0x20)
  t137 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
  t138 = (v5801 ^ v5752)
  t139 = (v5794 ^ v5772)
  t140 = (v5810 * v5759)
  t141 = (v5817 ^ v5748)
  t142 = (v5828 ^ v5821)
  t143 = (v5848 - v5686)
  t144 = (v5850 + 0x37a59)
  t145 = (v5830 | v5803)
  t146 = concat(extract<63:8>(v5870), ((v5875 == 1) ? 0x1 : 0x0))
  t147 = (v5881 ^ v5879)
  t148 = (v5885 * v5879)
  t149 = (v5896 >> 0x3c)
  t150 = (v5905 >> 0x20)
  t151 = (v5907 >> (zext<64>(extract<7:0>(v5898)) & 0x3f))
  t152 = (v5914 ^ v5892)
  t153 = (v5921 * v5879)
  t154 = concat(0x0, (0x1 & ((v5875 == 1) ? 0x1 : 0x0)))
  t155 = (v5928 ^ v5748)
  t156 = concat(0x0, ((v5961 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5968)
  t158 = (v5973 ^ v5971)
  t159 = (v5975 * v5971)
  t160 = (v5986 >> 0x3c)
  t161 = (v5995 >> 0x20)
  t162 = (v5997 >> (zext<64>(extract<7:0>(v5988)) & 0x3f))
  t163 = zext<?>(v6011)
  t164 = (v6004 ^ v5982)
  t165 = (v6030 * v5971)
  t166 = (v6037 ^ v5748)
  t167 = (v5686 + v6048)
  t168 = (v5686 + v5866)
  t169 = (v6041 - v6063)
  t170 = (v6121 + v6071)
  t171 = (v6131 * v6012)
  t172 = (v6063 + v6280)
  t173 = (v6327 - v6319)
  t174 = (v6522 - v6319)
  t175 = (v6529 - v6350)
  t176 = (v6545 + v6537)
  t177 = (v6601 + v6319)
  t178 = (v6622 - v6614)
  t179 = (v6963 - v6319)
  t180 = (v6965 - v6350)
  t181 = (v6981 - v6801)
  t182 = (v6997 + v6989)
  t183 = (v5866 + v6050)
  t184 = (v7007 + v6280)
  t185 = (v7015 + v6601)
  t186 = (v7023 + v6801)
  t187 = (v7031 + v7045)
  t188 = (v7078 - v7085)
  t189 = (v7095 + v7087)
  t190 = (v7109 - v7085)
  t191 = (v7105 + v7085)
  t192 = (v7111 - v7105)
  t193 = (v7140 | v7142)
  t194 = (v7144 | v7131)
  t195 = (v7121 * v7160)
  t196 = (v7191 + v7119)
  t197 = (v7236 - v7229)
  t198 = (v7246 + v7238)
  t199 = (v7299 | v7142)
  t200 = (v7306 | v7158)
  t201 = (v7248 * v7324)
  t202 = (v7331 + v7278)
  t203 = (v7356 >> 0x21)
  t204 = zext<?>(v7367)
  t205 = zext<?>(v7370)
  t206 = (0xffffffffffffffff + v7354)
  t207 = (v7378 & v7380)
  t208 = concat(0x0, ((v7402 == 0) ? 0x1 : 0x0))
  t209 = zext<?>(v7406)
  t210 = (v7380 & v7354)
  t211 = zext<?>(v7430)
  t212 = zext<?>(v7439)
  t213 = (v7440 << 0x21)
  t214 = (v7448 | v7415)
  t215 = (v7464 - v7455)
  t216 = (v7481 * v7474)
  t217 = (v7487 - v7455)
  t218 = (v7483 + v7455)
  t219 = (v7489 - v7483)
  t220 = (v7466 - v7483)
  t221 = (v7497 + v7515)
  t222 = (v7507 - v7515)
  t223 = (v7559 - v7557)
  t224 = (v7569 + v7561)
  t225 = (v7583 * v7557)
  t226 = (v7585 - v7579)
  t227 = (v7599 + v7579)
  t228 = (v7611 - v7613)
  t229 = (v7615 * v7324)
  t230 = (v7629 - v7354)
  t231 = (v7639 - v7354)
  t232 = (v7655 + v7354)
  t233 = (v7647 - v7655)
  t234 = (v7680 + v7672)
  t235 = (v7692 - v4811)
  t236 = (v7627 + v7613)
  t237 = (v7717 - v4358)
  t238 = (v7763 | v5841)
  t239 = (v7772 - v4486)
  t240 = zext<?>(v7799)
  t241 = (v7813 - v7800)
  t242 = (v7852 * v7761)
  t243 = (v7846 - v7860)
  t244 = (v7872 + v7864)
  t245 = (v7864 - v7884)
  t246 = (v7896 + v7888)
  t247 = (v7888 - v7908)
  t248 = (v7920 + v7912)
  t249 = (v7922 + 0x78203)
  t250 = (v7797 + v7603)
  t251 = -(v7603)
  t252 = (v8008 + v7530)
  t253 = (v8044 - v8037)
  t254 = (v8054 + v8046)
  t255 = (v7474 * v8056)
  t256 = (v8077 - v8064)
  t257 = (v8093 + v8085)
  t258 = (v8056 - v8064)
  t259 = (v8064 + v8037)
  t260 = (v8103 - v8119)
  t261 = (v8111 + v8119)
  t262 = (v8139 + v8131)
  t263 = (v8141 + v8149)
  t264 = (v8193 - v8195)
  t265 = (v8197 - v8205)
  t266 = (v8205 + v8195)
  t267 = (v8207 * v8223)
  t268 = (v8225 + v8215)
  t269 = (v8261 - v8263)
  t270 = (v8263 + v8273)
  t271 = (v8265 - v8273)
  t272 = (v8283 * v8223)
  t273 = (v8291 + v8275)
  t274 = (v8316 - v8318)
  t275 = (v7765 * v8320)
  t276 = (v8332 - v8318)
  t277 = (v8334 - v8328)
  t278 = (v8318 + v8328)
  t279 = (v8320 - v8328)
  t280 = (v8354 + v8350)
  t281 = (v8362 - v8350)
  t282 = (v8386 + v8370)
  t283 = (v8409 - v8411)
  t284 = (v8411 + v8421)
  t285 = (v8413 - v8421)
  t286 = (v8431 * v8223)
  t287 = (v8439 + v8423)
  t288 = -(v8464)
  t289 = (v8464 + v8474)
  t290 = (v8466 - v8474)
  t291 = (v8484 * v8223)
  t292 = (v8492 + v8476)
  t293 = (v8602 + v6050)
  t294 = (v8629 + v7860)
  t295 = (v8637 + v7884)
  t296 = (v8645 + v7908)
  t297 = (v8669 + v8661)
  t298 = (v8671 + v7055)
  t299 = (v8782 + v8724)
  t300 = -(v8789)
  t301 = (v8802 + v8714)
  t302 = (v8810 + 0xfffffffffffffee8)
  t303 = zext<?>(v8821)
  t304 = (v8826 ^ v8824)
  t305 = (v8828 * v8824)
  t306 = (v8839 >> 0x3c)
  t307 = (v8848 >> 0x20)
  t308 = (v8850 >> (zext<64>(extract<7:0>(v8841)) & 0x3f))
  t309 = (v8857 + v8812)
  t310 = (v8859 ^ v8835)
  t311 = (v8874 * v8824)
  t312 = (v8887 ^ v8885)
  t313 = (v8889 * v8885)
  t314 = (v8900 >> 0x3c)
  t315 = (v8909 >> 0x20)
  t316 = (v8911 >> (zext<64>(extract<7:0>(v8902)) & 0x3f))
  t317 = (v8918 ^ v8896)
  t318 = (v8925 * v8885)
  t319 = (v8881 ^ v8932)
  t320 = (v8943 ^ v8936)
  t321 = (v8954 ^ v8952)
  t322 = (v8956 * v8952)
  t323 = (v8967 >> 0x3c)
  t324 = (v8976 >> 0x20)
  t325 = (v8978 >> (zext<64>(extract<7:0>(v8969)) & 0x3f))
  t326 = (v8985 ^ v8963)
  t327 = (v8992 * v8952)
  t328 = (v8999 ^ v8932)
  t329 = (v9010 ^ v9003)
  t330 = (v9012 | v8945)
  t331 = concat(0x0, ((v9031 == 1) ? 0x1 : 0x0))
  t332 = (v9037 ^ v9035)
  t333 = (v9039 * v9035)
  t334 = (v9050 >> 0x3c)
  t335 = (v9059 >> 0x20)
  t336 = (v9061 >> (zext<64>(extract<7:0>(v9052)) & 0x3f))
  t337 = (v9068 ^ v9046)
  t338 = (v9075 * v9035)
  t339 = (v9082 ^ v8932)
  t340 = concat(0x0, ((v9101 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v9120)
  t342 = (v8866 * v9121)
  t343 = (v9151 - v9143)
  t344 = (v9153 + v8782)
  t345 = (v9169 + v9161)
  t346 = (v9171 + v9139)
  t347 = (v9580 ^ v9576)
  t348 = (v9582 * v9576)
  t349 = (v9593 >> 0x3c)
  t350 = (v9602 >> 0x20)
  t351 = (v9604 >> (zext<64>(extract<7:0>(v9595)) & 0x3f))
  t352 = (v9611 ^ v9589)
  t353 = (v9627 ^ v9625)
  t354 = (v9629 * v9625)
  t355 = (v9640 >> 0x3c)
  t356 = (v9649 >> 0x20)
  t357 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
  t358 = (v9618 * v9576)
  t359 = (v9658 ^ v9636)
  t360 = (v9669 * v9625)
  t361 = (v9665 ^ v9676)
  t362 = (v9689 ^ v9687)
  t363 = (v9691 * v9687)
  t364 = (v9702 >> 0x3c)
  t365 = (v9711 >> 0x20)
  t366 = (v9713 >> (zext<64>(extract<7:0>(v9704)) & 0x3f))
  t367 = (v9727 + v9680)
  t368 = (v9720 ^ v9698)
  t369 = (v9737 * v9687)
  t370 = (v9744 ^ v9676)
  t371 = (v9755 ^ v9748)
  t372 = (v9766 ^ v9764)
  t373 = (v9768 * v9764)
  t374 = (v9779 >> 0x3c)
  t375 = (v9788 >> 0x20)
  t376 = (v9790 >> (zext<64>(extract<7:0>(v9781)) & 0x3f))
  t377 = (v9797 ^ v9775)
  t378 = (v9804 * v9764)
  t379 = (v9811 ^ v9676)
  t380 = (v9822 ^ v9815)
  t381 = (v9943 * v9924)
  t382 = (v9824 | v9757)
  t383 = concat(0x0, ((v10038 == 1) ? 0x1 : 0x0))
  t384 = (v9578 ^ v10042)
  t385 = (v10044 * v10042)
  t386 = (v10055 >> 0x3c)
  t387 = (v10064 >> 0x20)
  t388 = (v10066 >> (zext<64>(extract<7:0>(v10057)) & 0x3f))
  t389 = (v10073 ^ v10051)
  t390 = (v10095 * v10042)
  t391 = (v10102 ^ v9676)
  t392 = concat(0x0, ((v10128 == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v10174)
  t394 = (v10175 * v9729)
  t395 = (v10250 - v10182)
  t396 = (v10252 + 0x1a0d7)
  t397 = (v10571 - v10563)
  t398 = (v10581 + v10573)
  t399 = (v8822 ^ v10591)
  t400 = (v10593 * v10591)
  t401 = (v10604 >> 0x3c)
  t402 = (v10613 >> 0x20)
  t403 = (v10615 >> (zext<64>(extract<7:0>(v10606)) & 0x3f))
  t404 = (v10622 ^ v10600)
  t405 = (v10629 * v10591)
  t406 = (v10636 ^ v8932)
  t407 = (v10640 - v10662)
  t408 = (v10731 + v10670)
  t409 = (v11113 - v11111)
  t410 = (v11127 ^ v11123)
  t411 = (v11129 * v11123)
  t412 = (v11140 >> 0x3c)
  t413 = (v11149 >> 0x20)
  t414 = (v11151 >> (zext<64>(extract<7:0>(v11142)) & 0x3f))
  t415 = (v11165 + v11115)
  t416 = (v11158 ^ v11136)
  t417 = (v11175 * v11123)
  t418 = (v11186 ^ v11190)
  t419 = (v11192 * v11190)
  t420 = (v11203 >> 0x3c)
  t421 = (v11212 >> 0x20)
  t422 = (v11214 >> (zext<64>(extract<7:0>(v11205)) & 0x3f))
  t423 = (v11221 ^ v11199)
  t424 = (v11228 * v11190)
  t425 = (v11182 ^ v11235)
  t426 = (v11246 ^ v11239)
  t427 = (v11255 ^ v11259)
  t428 = (v11261 * v11259)
  t429 = (v11272 >> 0x3c)
  t430 = (v11281 >> 0x20)
  t431 = (v11283 >> (zext<64>(extract<7:0>(v11274)) & 0x3f))
  t432 = (v11290 ^ v11268)
  t433 = (v11297 * v11259)
  t434 = (v11304 ^ v11235)
  t435 = (v11315 ^ v11308)
  t436 = (v11349 - v11341)
  t437 = (v11317 | v11248)
  t438 = concat(0x29802d, ((v11381 == 1) ? 0x1 : 0x0))
  t439 = (v11385 ^ v11389)
  t440 = (v11391 * v11389)
  t441 = (v11402 >> 0x3c)
  t442 = (v11411 >> 0x20)
  t443 = (v11413 >> (zext<64>(extract<7:0>(v11404)) & 0x3f))
  t444 = (v11420 ^ v11398)
  t445 = (v11444 * v11389)
  t446 = (v11451 ^ v11235)
  t447 = concat(0x0, ((v11477 == 1) ? 0x1 : 0x0))
  t448 = (v11387 ^ v11490)
  t449 = (v11492 * v11490)
  t450 = (v11503 >> 0x3c)
  t451 = (v11512 >> 0x20)
  t452 = (v11514 >> (zext<64>(extract<7:0>(v11505)) & 0x3f))
  t453 = (v11521 ^ v11499)
  t454 = (v11528 * v11490)
  t455 = (v11535 ^ v11235)
  t456 = (v11539 - v10662)
  t457 = (v11578 + v11570)
  t458 = (v11341 + v11588)
  t459 = (v11649 & v11647)
  t460 = (v11637 & v11647)
  t461 = (v11672 >> 0x26)
  t462 = zext<?>(v11683)
  t463 = zext<?>(v11699)
  t464 = zext<?>(v11723)
  t465 = (v11724 << 0x26)
  t466 = (v11746 + v11588)
  t467 = (v11748 + v10640)
  t468 = (v11104 + v11588)
  t469 = (v11786 + v11778)
  t470 = (v11820 + v11618)
  t471 = (v11822 + 0x35898)
  t472 = (v11862 & v11624)
  t473 = (v11873 - v11739)
  t474 = (v11946 - v11953)
  t475 = (v11963 + v11955)
  t476 = (v11977 - v11953)
  t477 = (v11866 + v9873)
  t478 = (v11864 >> 0x36)
  t479 = (v12190 & 0xffffffffffffff00)
  t480 = (v12199 | v12192)
  t481 = (v12208 * v12201)
  t482 = (v12210 + v9971)
  t483 = (v12224 * v12188)
  t484 = (v12231 * v12252)
  t485 = (v12057 - v11739)
  t486 = (v9394 + v9971)
  t487 = (v12455 - v11739)
  t488 = (v9381 + v9873)
  t489 = zext<?>(v12610)
  t490 = (v12613 - v12611)
  t491 = (v12710 + v9275)
  t492 = (v12712 + v10545)
  t493 = (v12773 + v11830)
  t494 = concat(extract<63:8>(v12849), 0x1)
  t495 = (v12821 * v13007)
  t496 = (v13013 >> 0x20)
  t497 = (v13022 >> 0x3c)
  t498 = (v13015 >> (zext<64>(extract<7:0>(v13024)) & 0x3f))
  t499 = (v13031 ^ v13009)
  t500 = (v13038 * v13007)
  t501 = (v13045 ^ v12997)
  t502 = (0x23e0 + v13063)
  t503 = (v13086 * v13049)
  t504 = (v13092 ^ v12997)
  t505 = (v13094 ^ v13088)
  t506 = (v13108 * v13049)
  t507 = (v13114 - v13110)
  t508 = extract<63:56>(v2059)
  t509 = extract<55:48>(v2059)
  t510 = extract<47:40>(v2059)
  t511 = extract<39:32>(v2059)
  t512 = extract<31:24>(v2059)
  t513 = extract<23:16>(v2059)
  t514 = extract<15:8>(v2059)
  t515 = extract<63:56>(v2050)
  t516 = extract<55:48>(v2050)
  t517 = extract<47:40>(v2050)
  t518 = extract<39:32>(v2050)
  t519 = extract<31:24>(v2050)
  t520 = extract<23:16>(v2050)
  t521 = extract<15:8>(v2050)
  t522 = extract<63:56>(v2056)
  t523 = extract<55:48>(v2056)
  t524 = extract<47:40>(v2056)
  t525 = extract<39:32>(v2056)
  t526 = extract<31:24>(v2056)
  t527 = extract<23:16>(v2056)
  t528 = extract<15:8>(v2056)
  t529 = extract<63:56>(v2048)
  t530 = extract<55:48>(v2048)
  t531 = extract<47:40>(v2048)
  t532 = extract<39:32>(v2048)
  t533 = extract<31:24>(v2048)
  t534 = extract<23:16>(v2048)
  t535 = extract<15:8>(v2048)
  t536 = extract<63:56>(v2049)
  t537 = extract<55:48>(v2049)
  t538 = extract<47:40>(v2049)
  t539 = extract<39:32>(v2049)
  t540 = extract<31:24>(v2049)
  t541 = extract<23:16>(v2049)
  t542 = extract<15:8>(v2049)
  t543 = extract<63:56>(v2055)
  t544 = extract<55:48>(v2055)
  t545 = extract<47:40>(v2055)
  t546 = extract<39:32>(v2055)
  t547 = extract<31:24>(v2055)
  t548 = extract<23:16>(v2055)
  t549 = extract<15:8>(v2055)
  t550 = extract<63:56>(v2054)
  t551 = extract<55:48>(v2054)
  t552 = extract<47:40>(v2054)
  t553 = extract<39:32>(v2054)
  t554 = extract<31:24>(v2054)
  t555 = extract<23:16>(v2054)
  t556 = extract<15:8>(v2054)
  t557 = extract<63:56>(v2051)
  t558 = extract<55:48>(v2051)
  t559 = extract<47:40>(v2051)
  t560 = extract<39:32>(v2051)
  t561 = extract<31:24>(v2051)
  t562 = extract<23:16>(v2051)
  t563 = extract<15:8>(v2051)
  t564 = extract<63:56>(v2247)
  t565 = extract<55:48>(v2247)
  t566 = extract<47:40>(v2247)
  t567 = extract<39:32>(v2247)
  t568 = extract<31:24>(v2247)
  t569 = extract<23:16>(v2247)
  t570 = extract<15:8>(v2247)
  t571 = extract<63:56>(v2058)
  t572 = extract<55:48>(v2058)
  t573 = extract<47:40>(v2058)
  t574 = extract<39:32>(v2058)
  t575 = extract<31:24>(v2058)
  t576 = extract<23:16>(v2058)
  t577 = extract<15:8>(v2058)
  t578 = extract<63:56>(v2053)
  t579 = extract<55:48>(v2053)
  t580 = extract<47:40>(v2053)
  t581 = extract<39:32>(v2053)
  t582 = extract<31:24>(v2053)
  t583 = extract<23:16>(v2053)
  t584 = extract<15:8>(v2053)
  t585 = extract<63:56>(v2057)
  t586 = extract<55:48>(v2057)
  t587 = extract<47:40>(v2057)
  t588 = extract<39:32>(v2057)
  t589 = extract<31:24>(v2057)
  t590 = extract<23:16>(v2057)
  t591 = extract<15:8>(v2057)
  t592 = extract<63:56>(v2890)
  t593 = extract<55:48>(v2890)
  t594 = extract<47:40>(v2890)
  t595 = extract<39:32>(v2890)
  t596 = extract<31:24>(v2890)
  t597 = extract<23:16>(v2890)
  t598 = extract<15:8>(v2890)
  t599 = extract<63:56>(v2962)
  t600 = extract<55:48>(v2962)
  t601 = extract<47:40>(v2962)
  t602 = extract<39:32>(v2962)
  t603 = extract<31:24>(v2962)
  t604 = extract<23:16>(v2962)
  t605 = extract<15:8>(v2962)
  t606 = extract<63:56>(v2988)
  t607 = extract<55:48>(v2988)
  t608 = extract<47:40>(v2988)
  t609 = extract<39:32>(v2988)
  t610 = extract<31:24>(v2988)
  t611 = extract<23:16>(v2988)
  t612 = extract<15:8>(v2988)
  t613 = extract<63:56>(v3001)
  t614 = extract<55:48>(v3001)
  t615 = extract<47:40>(v3001)
  t616 = extract<39:32>(v3001)
  t617 = extract<31:24>(v3001)
  t618 = extract<23:16>(v3001)
  t619 = extract<15:8>(v3001)
  t620 = extract<63:56>(v3016)
  t621 = extract<55:48>(v3016)
  t622 = extract<47:40>(v3016)
  t623 = extract<39:32>(v3016)
  t624 = extract<31:24>(v3016)
  t625 = extract<23:16>(v3016)
  t626 = extract<15:8>(v3016)
  t627 = extract<63:56>(v3029)
  t628 = extract<55:48>(v3029)
  t629 = extract<47:40>(v3029)
  t630 = extract<39:32>(v3029)
  t631 = extract<31:24>(v3029)
  t632 = extract<23:16>(v3029)
  t633 = extract<15:8>(v3029)
  t634 = extract<63:56>(v3042)
  t635 = extract<55:48>(v3042)
  t636 = extract<47:40>(v3042)
  t637 = extract<39:32>(v3042)
  t638 = extract<31:24>(v3042)
  t639 = extract<23:16>(v3042)
  t640 = extract<15:8>(v3042)
  t641 = extract<63:56>(v3057)
  t642 = extract<55:48>(v3057)
  t643 = extract<47:40>(v3057)
  t644 = extract<39:32>(v3057)
  t645 = extract<31:24>(v3057)
  t646 = extract<23:16>(v3057)
  t647 = extract<15:8>(v3057)
  t648 = extract<63:56>(v3014)
  t649 = extract<55:48>(v3014)
  t650 = extract<47:40>(v3014)
  t651 = extract<39:32>(v3014)
  t652 = extract<31:24>(v3014)
  t653 = extract<23:16>(v3014)
  t654 = extract<15:8>(v3014)
  t655 = extract<63:56>(v3480)
  t656 = extract<55:48>(v3480)
  t657 = extract<47:40>(v3480)
  t658 = extract<39:32>(v3480)
  t659 = extract<31:24>(v3480)
  t660 = extract<23:16>(v3480)
  t661 = extract<15:8>(v3480)
  t662 = extract<63:56>(v3674)
  t663 = extract<55:48>(v3674)
  t664 = extract<47:40>(v3674)
  t665 = extract<39:32>(v3674)
  t666 = extract<31:24>(v3674)
  t667 = extract<23:16>(v3674)
  t668 = extract<15:8>(v3674)
  t669 = extract<63:56>(v3870)
  t670 = extract<55:48>(v3870)
  t671 = extract<47:40>(v3870)
  t672 = extract<39:32>(v3870)
  t673 = extract<31:24>(v3870)
  t674 = extract<23:16>(v3870)
  t675 = extract<15:8>(v3870)
  t676 = extract<63:56>(v3968)
  t677 = extract<55:48>(v3968)
  t678 = extract<47:40>(v3968)
  t679 = extract<39:32>(v3968)
  t680 = extract<31:24>(v3968)
  t681 = extract<23:16>(v3968)
  t682 = extract<15:8>(v3968)
  t683 = extract<63:56>(v4358)
  t684 = extract<55:48>(v4358)
  t685 = extract<47:40>(v4358)
  t686 = extract<39:32>(v4358)
  t687 = extract<31:24>(v4358)
  t688 = extract<23:16>(v4358)
  t689 = extract<15:8>(v4358)
  t690 = extract<63:56>(v4422)
  t691 = extract<55:48>(v4422)
  t692 = extract<47:40>(v4422)
  t693 = extract<39:32>(v4422)
  t694 = extract<31:24>(v4422)
  t695 = extract<23:16>(v4422)
  t696 = extract<15:8>(v4422)
  t697 = extract<63:56>(v4486)
  t698 = extract<55:48>(v4486)
  t699 = extract<47:40>(v4486)
  t700 = extract<39:32>(v4486)
  t701 = extract<31:24>(v4486)
  t702 = extract<23:16>(v4486)
  t703 = extract<15:8>(v4486)
  t704 = extract<63:56>(v4550)
  t705 = extract<55:48>(v4550)
  t706 = extract<47:40>(v4550)
  t707 = extract<39:32>(v4550)
  t708 = extract<31:24>(v4550)
  t709 = extract<23:16>(v4550)
  t710 = extract<15:8>(v4550)
  t711 = (v4729 - 0xc)
  t712 = (extract<31:0>(v4718) + zext<?>(v4738))
  t713 = (v4817 - 0x8)
  t714 = (extract<31:0>(v4846) + zext<?>(v4855))
  t715 = extract<31:0>(v3480)
  t716 = extract<63:56>(v4871)
  t717 = extract<55:48>(v4871)
  t718 = extract<47:40>(v4871)
  t719 = extract<39:32>(v4871)
  t720 = extract<63:56>(v5003)
  t721 = extract<55:48>(v5003)
  t722 = extract<47:40>(v5003)
  t723 = extract<39:32>(v5003)
  t724 = extract<31:24>(v5003)
  t725 = extract<23:16>(v5003)
  t726 = extract<15:8>(v5003)
  t727 = extract<63:56>(v5127)
  t728 = extract<55:48>(v5127)
  t729 = extract<47:40>(v5127)
  t730 = extract<39:32>(v5127)
  t731 = extract<31:24>(v5127)
  t732 = extract<23:16>(v5127)
  t733 = extract<15:8>(v5127)
  t734 = extract<63:56>(v5182)
  t735 = extract<55:48>(v5182)
  t736 = extract<47:40>(v5182)
  t737 = extract<39:32>(v5182)
  t738 = extract<31:24>(v5182)
  t739 = extract<23:16>(v5182)
  t740 = extract<15:8>(v5182)
  t741 = extract<63:56>(v4811)
  t742 = extract<55:48>(v4811)
  t743 = extract<47:40>(v4811)
  t744 = extract<39:32>(v4811)
  t745 = extract<31:24>(v4811)
  t746 = extract<23:16>(v4811)
  t747 = extract<15:8>(v4811)
  t748 = (v5610 - v5617)
  t749 = (extract<31:0>(v5634) & extract<31:0>(v5551))
  t750 = (v5939 - v5946)
  t751 = (0x1 & ((v5875 == 1) ? 0x1 : 0x0))
  t752 = zext<?>(v5967)
  t753 = (extract<31:0>(v5965) & v5968)
  t754 = extract<63:56>(v6012)
  t755 = extract<55:48>(v6012)
  t756 = extract<47:40>(v6012)
  t757 = extract<39:32>(v6012)
  t758 = extract<31:24>(v6011)
  t759 = extract<23:16>(v6011)
  t760 = extract<15:8>(v6011)
  t761 = extract<63:56>(v6050)
  t762 = extract<55:48>(v6050)
  t763 = extract<47:40>(v6050)
  t764 = extract<39:32>(v6050)
  t765 = extract<31:24>(v6050)
  t766 = extract<23:16>(v6050)
  t767 = extract<15:8>(v6050)
  t768 = extract<63:56>(v6280)
  t769 = extract<55:48>(v6280)
  t770 = extract<47:40>(v6280)
  t771 = extract<39:32>(v6280)
  t772 = extract<31:24>(v6280)
  t773 = extract<23:16>(v6280)
  t774 = extract<15:8>(v6280)
  t775 = extract<63:56>(v6601)
  t776 = extract<55:48>(v6601)
  t777 = extract<47:40>(v6601)
  t778 = extract<39:32>(v6601)
  t779 = extract<31:24>(v6601)
  t780 = extract<23:16>(v6601)
  t781 = extract<15:8>(v6601)
  t782 = extract<63:56>(v7055)
  t783 = extract<55:48>(v7055)
  t784 = extract<47:40>(v7055)
  t785 = extract<39:32>(v7055)
  t786 = extract<31:24>(v7055)
  t787 = extract<23:16>(v7055)
  t788 = extract<15:8>(v7055)
  t789 = extract<63:56>(v7160)
  t790 = extract<55:48>(v7160)
  t791 = extract<47:40>(v7160)
  t792 = extract<39:32>(v7160)
  t793 = extract<31:24>(v7160)
  t794 = extract<23:16>(v7160)
  t795 = extract<15:8>(v7160)
  t796 = extract<63:56>(v7195)
  t797 = extract<55:48>(v7195)
  t798 = extract<47:40>(v7195)
  t799 = extract<39:32>(v7195)
  t800 = extract<31:24>(v7195)
  t801 = extract<23:16>(v7195)
  t802 = extract<15:8>(v7195)
  t803 = extract<63:56>(v7335)
  t804 = extract<55:48>(v7335)
  t805 = extract<47:40>(v7335)
  t806 = extract<39:32>(v7335)
  t807 = extract<31:24>(v7335)
  t808 = extract<23:16>(v7335)
  t809 = extract<15:8>(v7335)
  t810 = extract<31:0>(v7358)
  t811 = (v7367 | 0x1ffffff)
  t812 = (v7382 - v7380)
  t813 = (extract<31:0>(v7404) + extract<31:0>(v7358))
  t814 = (v7382 - v7415)
  t815 = (v7406 - (v7370 + zext<?>(v7424)))
  t816 = (v7430 + 0x1ffffff)
  t817 = extract<63:56>(v7530)
  t818 = extract<55:48>(v7530)
  t819 = extract<47:40>(v7530)
  t820 = extract<39:32>(v7530)
  t821 = extract<31:24>(v7530)
  t822 = extract<23:16>(v7530)
  t823 = extract<15:8>(v7530)
  t824 = extract<63:56>(v7659)
  t825 = extract<55:48>(v7659)
  t826 = extract<47:40>(v7659)
  t827 = extract<39:32>(v7659)
  t828 = extract<31:24>(v7659)
  t829 = extract<23:16>(v7659)
  t830 = extract<15:8>(v7659)
  t831 = extract<63:56>(v7702)
  t832 = extract<55:48>(v7702)
  t833 = extract<47:40>(v7702)
  t834 = extract<39:32>(v7702)
  t835 = extract<31:24>(v7702)
  t836 = extract<23:16>(v7702)
  t837 = extract<15:8>(v7702)
  t838 = extract<63:56>(v7719)
  t839 = extract<55:48>(v7719)
  t840 = extract<47:40>(v7719)
  t841 = extract<39:32>(v7719)
  t842 = extract<31:24>(v7719)
  t843 = extract<23:16>(v7719)
  t844 = extract<15:8>(v7719)
  t845 = extract<63:56>(v7746)
  t846 = extract<55:48>(v7746)
  t847 = extract<47:40>(v7746)
  t848 = extract<39:32>(v7746)
  t849 = extract<31:24>(v7746)
  t850 = extract<23:16>(v7746)
  t851 = extract<15:8>(v7746)
  t852 = extract<63:56>(v7782)
  t853 = extract<55:48>(v7782)
  t854 = extract<47:40>(v7782)
  t855 = extract<39:32>(v7782)
  t856 = extract<31:24>(v7782)
  t857 = extract<23:16>(v7782)
  t858 = extract<15:8>(v7782)
  t859 = extract<31:0>(v7797)
  t860 = extract<63:56>(v7800)
  t861 = extract<55:48>(v7800)
  t862 = extract<47:40>(v7800)
  t863 = extract<39:32>(v7800)
  t864 = extract<31:24>(v7797)
  t865 = extract<23:16>(v7797)
  t866 = extract<15:8>(v7797)
  t867 = extract<63:56>(v7823)
  t868 = extract<55:48>(v7823)
  t869 = extract<47:40>(v7823)
  t870 = extract<39:32>(v7823)
  t871 = extract<31:24>(v7823)
  t872 = extract<23:16>(v7823)
  t873 = extract<15:8>(v7823)
  t874 = extract<63:56>(v7938)
  t875 = extract<55:48>(v7938)
  t876 = extract<47:40>(v7938)
  t877 = extract<39:32>(v7938)
  t878 = extract<31:24>(v7938)
  t879 = extract<23:16>(v7938)
  t880 = extract<15:8>(v7938)
  t881 = extract<63:56>(v8012)
  t882 = extract<55:48>(v8012)
  t883 = extract<47:40>(v8012)
  t884 = extract<39:32>(v8012)
  t885 = extract<31:24>(v8012)
  t886 = extract<23:16>(v8012)
  t887 = extract<15:8>(v8012)
  t888 = extract<63:56>(v8153)
  t889 = extract<55:48>(v8153)
  t890 = extract<47:40>(v8153)
  t891 = extract<39:32>(v8153)
  t892 = extract<31:24>(v8153)
  t893 = extract<23:16>(v8153)
  t894 = extract<15:8>(v8153)
  t895 = extract<63:56>(v8174)
  t896 = extract<55:48>(v8174)
  t897 = extract<47:40>(v8174)
  t898 = extract<39:32>(v8174)
  t899 = extract<31:24>(v8174)
  t900 = extract<23:16>(v8174)
  t901 = extract<15:8>(v8174)
  t902 = extract<63:56>(v8229)
  t903 = extract<55:48>(v8229)
  t904 = extract<47:40>(v8229)
  t905 = extract<39:32>(v8229)
  t906 = extract<31:24>(v8229)
  t907 = extract<23:16>(v8229)
  t908 = extract<15:8>(v8229)
  t909 = extract<63:56>(v8248)
  t910 = extract<55:48>(v8248)
  t911 = extract<47:40>(v8248)
  t912 = extract<39:32>(v8248)
  t913 = extract<31:24>(v8248)
  t914 = extract<23:16>(v8248)
  t915 = extract<15:8>(v8248)
  t916 = extract<63:56>(v8295)
  t917 = extract<55:48>(v8295)
  t918 = extract<47:40>(v8295)
  t919 = extract<39:32>(v8295)
  t920 = extract<31:24>(v8295)
  t921 = extract<23:16>(v8295)
  t922 = extract<15:8>(v8295)
  t923 = extract<63:56>(v8390)
  t924 = extract<55:48>(v8390)
  t925 = extract<47:40>(v8390)
  t926 = extract<39:32>(v8390)
  t927 = extract<31:24>(v8390)
  t928 = extract<23:16>(v8390)
  t929 = extract<15:8>(v8390)
  t930 = extract<63:56>(v8443)
  t931 = extract<55:48>(v8443)
  t932 = extract<47:40>(v8443)
  t933 = extract<39:32>(v8443)
  t934 = extract<31:24>(v8443)
  t935 = extract<23:16>(v8443)
  t936 = extract<15:8>(v8443)
  t937 = extract<63:56>(v8496)
  t938 = extract<55:48>(v8496)
  t939 = extract<47:40>(v8496)
  t940 = extract<39:32>(v8496)
  t941 = extract<31:24>(v8496)
  t942 = extract<23:16>(v8496)
  t943 = extract<15:8>(v8496)
  t944 = extract<63:56>(v8517)
  t945 = extract<55:48>(v8517)
  t946 = extract<47:40>(v8517)
  t947 = extract<39:32>(v8517)
  t948 = extract<31:24>(v8517)
  t949 = extract<23:16>(v8517)
  t950 = extract<15:8>(v8517)
  t951 = extract<63:56>(v8610)
  t952 = extract<55:48>(v8610)
  t953 = extract<47:40>(v8610)
  t954 = extract<39:32>(v8610)
  t955 = extract<31:24>(v8610)
  t956 = extract<23:16>(v8610)
  t957 = extract<15:8>(v8610)
  t958 = extract<63:56>(v8697)
  t959 = extract<55:48>(v8697)
  t960 = extract<47:40>(v8697)
  t961 = extract<39:32>(v8697)
  t962 = extract<31:24>(v8697)
  t963 = extract<23:16>(v8697)
  t964 = extract<15:8>(v8697)
  t965 = extract<63:56>(v8767)
  t966 = extract<55:48>(v8767)
  t967 = extract<47:40>(v8767)
  t968 = extract<39:32>(v8767)
  t969 = extract<31:24>(v8767)
  t970 = extract<23:16>(v8767)
  t971 = extract<15:8>(v8767)
  t972 = extract<63:56>(v8724)
  t973 = extract<55:48>(v8724)
  t974 = extract<47:40>(v8724)
  t975 = extract<39:32>(v8724)
  t976 = extract<31:24>(v8724)
  t977 = extract<23:16>(v8724)
  t978 = extract<15:8>(v8724)
  t979 = extract<7:0>(v8767)
  t980 = zext<?>(v8820)
  t981 = (v9086 - v9093)
  t982 = (extract<31:0>(v9118) & extract<31:0>(v9033))
  t983 = extract<63:56>(v9121)
  t984 = extract<55:48>(v9121)
  t985 = extract<47:40>(v9121)
  t986 = extract<39:32>(v9121)
  t987 = extract<31:24>(v9120)
  t988 = extract<23:16>(v9120)
  t989 = extract<15:8>(v9120)
  t990 = extract<63:56>(v9275)
  t991 = extract<55:48>(v9275)
  t992 = extract<47:40>(v9275)
  t993 = extract<39:32>(v9275)
  t994 = extract<31:24>(v9275)
  t995 = extract<23:16>(v9275)
  t996 = extract<15:8>(v9275)
  t997 = extract<63:56>(v9288)
  t998 = extract<55:48>(v9288)
  t999 = extract<47:40>(v9288)
  t1000 = extract<39:32>(v9288)
  t1001 = extract<31:24>(v9288)
  t1002 = extract<23:16>(v9288)
  t1003 = extract<15:8>(v9288)
  t1004 = extract<63:56>(v9301)
  t1005 = extract<55:48>(v9301)
  t1006 = extract<47:40>(v9301)
  t1007 = extract<39:32>(v9301)
  t1008 = extract<31:24>(v9301)
  t1009 = extract<23:16>(v9301)
  t1010 = extract<15:8>(v9301)
  t1011 = extract<63:56>(v9314)
  t1012 = extract<55:48>(v9314)
  t1013 = extract<47:40>(v9314)
  t1014 = extract<39:32>(v9314)
  t1015 = extract<31:24>(v9314)
  t1016 = extract<23:16>(v9314)
  t1017 = extract<15:8>(v9314)
  t1018 = extract<63:56>(v9327)
  t1019 = extract<55:48>(v9327)
  t1020 = extract<47:40>(v9327)
  t1021 = extract<39:32>(v9327)
  t1022 = extract<31:24>(v9327)
  t1023 = extract<23:16>(v9327)
  t1024 = extract<15:8>(v9327)
  t1025 = extract<63:56>(v9342)
  t1026 = extract<55:48>(v9342)
  t1027 = extract<47:40>(v9342)
  t1028 = extract<39:32>(v9342)
  t1029 = extract<31:24>(v9342)
  t1030 = extract<23:16>(v9342)
  t1031 = extract<15:8>(v9342)
  t1032 = extract<63:56>(v9355)
  t1033 = extract<55:48>(v9355)
  t1034 = extract<47:40>(v9355)
  t1035 = extract<39:32>(v9355)
  t1036 = extract<31:24>(v9355)
  t1037 = extract<23:16>(v9355)
  t1038 = extract<15:8>(v9355)
  t1039 = extract<63:56>(v9368)
  t1040 = extract<55:48>(v9368)
  t1041 = extract<47:40>(v9368)
  t1042 = extract<39:32>(v9368)
  t1043 = extract<31:24>(v9368)
  t1044 = extract<23:16>(v9368)
  t1045 = extract<15:8>(v9368)
  t1046 = extract<63:56>(v9381)
  t1047 = extract<55:48>(v9381)
  t1048 = extract<47:40>(v9381)
  t1049 = extract<39:32>(v9381)
  t1050 = extract<31:24>(v9381)
  t1051 = extract<23:16>(v9381)
  t1052 = extract<15:8>(v9381)
  t1053 = extract<63:56>(v9394)
  t1054 = extract<55:48>(v9394)
  t1055 = extract<47:40>(v9394)
  t1056 = extract<39:32>(v9394)
  t1057 = extract<31:24>(v9394)
  t1058 = extract<23:16>(v9394)
  t1059 = extract<15:8>(v9394)
  t1060 = extract<63:56>((v9381 + v9873))
  t1061 = extract<55:48>((v9381 + v9873))
  t1062 = extract<47:40>((v9381 + v9873))
  t1063 = extract<39:32>((v9381 + v9873))
  t1064 = extract<31:24>((v9381 + v9873))
  t1065 = extract<23:16>((v9381 + v9873))
  t1066 = extract<15:8>((v9381 + v9873))
  t1067 = extract<63:56>(v9971)
  t1068 = extract<55:48>(v9971)
  t1069 = extract<47:40>(v9971)
  t1070 = extract<39:32>(v9971)
  t1071 = extract<31:24>(v9971)
  t1072 = extract<23:16>(v9971)
  t1073 = extract<15:8>(v9971)
  t1074 = extract<63:56>((v9394 + v9971))
  t1075 = extract<55:48>((v9394 + v9971))
  t1076 = extract<47:40>((v9394 + v9971))
  t1077 = extract<39:32>((v9394 + v9971))
  t1078 = extract<31:24>((v9394 + v9971))
  t1079 = extract<23:16>((v9394 + v9971))
  t1080 = extract<15:8>((v9394 + v9971))
  t1081 = (v10106 - v10113)
  t1082 = (extract<31:0>(v10130) & extract<31:0>(v10040))
  t1083 = extract<63:56>(v10640)
  t1084 = extract<55:48>(v10640)
  t1085 = extract<47:40>(v10640)
  t1086 = extract<39:32>(v10640)
  t1087 = extract<31:24>(v10640)
  t1088 = extract<23:16>(v10640)
  t1089 = extract<15:8>(v10640)
  t1090 = extract<63:56>(v10662)
  t1091 = extract<55:48>(v10662)
  t1092 = extract<47:40>(v10662)
  t1093 = extract<39:32>(v10662)
  t1094 = extract<31:24>(v10662)
  t1095 = extract<23:16>(v10662)
  t1096 = extract<15:8>(v10662)
  t1097 = (v11455 - v11462)
  t1098 = extract<31:0>(v11674)
  t1099 = (v11658 - v11651)
  t1100 = (extract<31:0>(v11674) + zext<?>(v11693))
  t1101 = (v11699 - (v11683 + zext<?>(v11717)))
  t1102 = extract<63:56>(v11830)
  t1103 = extract<55:48>(v11830)
  t1104 = extract<47:40>(v11830)
  t1105 = extract<39:32>(v11830)
  t1106 = extract<31:24>(v11830)
  t1107 = extract<23:16>(v11830)
  t1108 = extract<15:8>(v11830)
  t1109 = extract<63:56>(v11923)
  t1110 = extract<55:48>(v11923)
  t1111 = extract<47:40>(v11923)
  t1112 = extract<39:32>(v11923)
  t1113 = extract<31:24>(v11923)
  t1114 = extract<23:16>(v11923)
  t1115 = extract<15:8>(v11923)
  t1116 = extract<63:56>(v11987)
  t1117 = extract<55:48>(v11987)
  t1118 = extract<47:40>(v11987)
  t1119 = extract<39:32>(v11987)
  t1120 = extract<31:24>(v11987)
  t1121 = extract<23:16>(v11987)
  t1122 = extract<15:8>(v11987)
  t1123 = extract<63:56>(v12006)
  t1124 = extract<55:48>(v12006)
  t1125 = extract<47:40>(v12006)
  t1126 = extract<39:32>(v12006)
  t1127 = extract<31:24>(v12006)
  t1128 = extract<23:16>(v12006)
  t1129 = extract<15:8>(v12006)
  t1130 = extract<63:56>(v12233)
  t1131 = extract<55:48>(v12233)
  t1132 = extract<47:40>(v12233)
  t1133 = extract<39:32>(v12233)
  t1134 = extract<31:24>(v12233)
  t1135 = extract<23:16>(v12233)
  t1136 = extract<15:8>(v12233)
  t1137 = extract<63:56>(v12434)
  t1138 = extract<55:48>(v12434)
  t1139 = extract<47:40>(v12434)
  t1140 = extract<39:32>(v12434)
  t1141 = extract<31:24>(v12434)
  t1142 = extract<23:16>(v12434)
  t1143 = extract<15:8>(v12434)
  t1144 = extract<63:56>(v12485)
  t1145 = extract<55:48>(v12485)
  t1146 = extract<47:40>(v12485)
  t1147 = extract<39:32>(v12485)
  t1148 = extract<31:24>(v12485)
  t1149 = extract<23:16>(v12485)
  t1150 = extract<15:8>(v12485)
  t1151 = extract<63:56>(v12591)
  t1152 = extract<55:48>(v12591)
  t1153 = extract<47:40>(v12591)
  t1154 = extract<39:32>(v12591)
  t1155 = extract<31:24>(v12591)
  t1156 = extract<23:16>(v12591)
  t1157 = extract<15:8>(v12591)
  t1158 = extract<31:0>(v9355)
  t1159 = extract<63:56>(v12627)
  t1160 = extract<55:48>(v12627)
  t1161 = extract<47:40>(v12627)
  t1162 = extract<39:32>(v12627)
  t1163 = extract<63:56>(v12720)
  t1164 = extract<55:48>(v12720)
  t1165 = extract<47:40>(v12720)
  t1166 = extract<39:32>(v12720)
  t1167 = extract<31:24>(v12720)
  t1168 = extract<23:16>(v12720)
  t1169 = extract<15:8>(v12720)
  t1170 = extract<63:56>(v12837)
  t1171 = extract<55:48>(v12837)
  t1172 = extract<47:40>(v12837)
  t1173 = extract<39:32>(v12837)
  t1174 = extract<31:24>(v12837)
  t1175 = extract<23:16>(v12837)
  t1176 = extract<15:8>(v12837)
  t1177 = extract<63:56>(v12841)
  t1178 = extract<55:48>(v12841)
  t1179 = extract<47:40>(v12841)
  t1180 = extract<39:32>(v12841)
  t1181 = extract<31:24>(v12841)
  t1182 = extract<23:16>(v12841)
  t1183 = extract<15:8>(v12841)
  t1184 = extract<63:56>(v12861)
  t1185 = extract<55:48>(v12861)
  t1186 = extract<47:40>(v12861)
  t1187 = extract<39:32>(v12861)
  t1188 = extract<31:24>(v12861)
  t1189 = extract<23:16>(v12861)
  t1190 = extract<15:8>(v12861)
  t1191 = extract<63:56>(v12851)
  t1192 = extract<55:48>(v12851)
  t1193 = extract<47:40>(v12851)
  t1194 = extract<39:32>(v12851)
  t1195 = extract<31:24>(v12851)
  t1196 = extract<23:16>(v12851)
  t1197 = extract<15:8>(v12851)
  t1198 = extract<63:56>(v12857)
  t1199 = extract<55:48>(v12857)
  t1200 = extract<47:40>(v12857)
  t1201 = extract<39:32>(v12857)
  t1202 = extract<31:24>(v12857)
  t1203 = extract<23:16>(v12857)
  t1204 = extract<15:8>(v12857)
  t1205 = extract<63:56>(v12815)
  t1206 = extract<55:48>(v12815)
  t1207 = extract<47:40>(v12815)
  t1208 = extract<39:32>(v12815)
  t1209 = extract<31:24>(v12815)
  t1210 = extract<23:16>(v12815)
  t1211 = extract<15:8>(v12815)
  t1212 = extract<63:56>(v12871)
  t1213 = extract<55:48>(v12871)
  t1214 = extract<47:40>(v12871)
  t1215 = extract<39:32>(v12871)
  t1216 = extract<31:24>(v12871)
  t1217 = extract<23:16>(v12871)
  t1218 = extract<15:8>(v12871)
  t1219 = extract<63:56>(v12849)
  t1220 = extract<55:48>(v12849)
  t1221 = extract<47:40>(v12849)
  t1222 = extract<39:32>(v12849)
  t1223 = extract<31:24>(v12849)
  t1224 = extract<23:16>(v12849)
  t1225 = extract<15:8>(v12849)
  t1226 = extract<7:0>(v9355)
  t1227 = extract<7:0>(v13110)
  t1228 = (0x2 * extract<7:0>(v13110))
  t1229 = (0x3 * extract<7:0>(v13110))
  t1230 = (0x4 * extract<7:0>(v13110))
  t1231 = (0x5 * extract<7:0>(v13110))
  t1232 = (0x6 * extract<7:0>(v13110))
  t1233 = (0x7 * extract<7:0>(v13110))
  t1234 = (0x8 * extract<7:0>(v13110))
  t1235 = (0x9 * extract<7:0>(v13110))
  t1236 = (0xa * extract<7:0>(v13110))
  t1237 = (0xb * extract<7:0>(v13110))
  t1238 = (0xc * extract<7:0>(v13110))
  t1239 = (0xd * extract<7:0>(v13110))
  t1240 = (0xe * extract<7:0>(v13110))
  t1241 = (0xf * extract<7:0>(v13110))
  t1242 = (0x10 * extract<7:0>(v13110))
  t1243 = (0x11 * extract<7:0>(v13110))
  t1244 = (0x12 * extract<7:0>(v13110))
  t1245 = (0x13 * extract<7:0>(v13110))
  t1246 = (0x14 * extract<7:0>(v13110))
  t1247 = (0x15 * extract<7:0>(v13110))
  t1248 = (0x16 * extract<7:0>(v13110))
  t1249 = (0x17 * extract<7:0>(v13110))
  t1250 = (0x18 * extract<7:0>(v13110))
  t1251 = (0x19 * extract<7:0>(v13110))
  t1252 = (0x1a * extract<7:0>(v13110))
  t1253 = (0x1b * extract<7:0>(v13110))
  t1254 = (0x1c * extract<7:0>(v13110))
  t1255 = (0x1d * extract<7:0>(v13110))
  t1256 = (0x1e * extract<7:0>(v13110))
  t1257 = (0x1f * extract<7:0>(v13110))
  t1258 = (0x20 * extract<7:0>(v13110))
  t1259 = (0x21 * extract<7:0>(v13110))
  t1260 = (0x22 * extract<7:0>(v13110))
  t1261 = (0x23 * extract<7:0>(v13110))
  t1262 = (0x24 * extract<7:0>(v13110))
  t1263 = (0x25 * extract<7:0>(v13110))
  t1264 = (0x26 * extract<7:0>(v13110))
  t1265 = (0x27 * extract<7:0>(v13110))
  t1266 = (0x28 * extract<7:0>(v13110))
  t1267 = (0x29 * extract<7:0>(v13110))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180920fdd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816e5621: mov rbp, rsp
    rbp = v2770;

    // 0x1816e562b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816e5636: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1816e563e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1816e565a: mov rax, rcx
    rax = v2820;

    // 0x1816e565d: mov r10, rcx
    r10 = v2820;

    // 0x1816e5696: mov r11, rax
    r11 = v2886;

    // 0x1816e5699: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816e56bb: or rax, r15
    rax = v2867;

    // 0x1816e56be: imul r8, rax
    r8 = v2842;

    // 0x1816e56c2: mov r9, rax
    r9 = v2933;

    // 0x1816e56cb: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816e56d4: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1816e56e0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1816e56e9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1816e56f8: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816e5700: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1816e570f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816e571b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816e5732: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1816e5741: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1816e576b: mov rsi, r10
    rsi = v2830;

    // 0x1816e576e: mov r8, r10
    r8 = v2830;

    // 0x1816e5781: imul r10, r9
    r10 = v3119;

    // 0x1816e57a6: mov r8, rsi
    r8 = v3105;

    // 0x1816e57bd: imul r10, r9
    r10 = v3192;

    // 0x1816e57d9: mov rax, r14
    rax = v3055;

    // 0x1816e57e9: mov r8, rsi
    r8 = v3105;

    // 0x1816e57fc: imul r10, r9
    r10 = v3267;

    // 0x1816e5821: mov r8, rbx
    r8 = v2805;

    // 0x1816e583b: mov rcx, r11
    rcx = v2888;

    // 0x1816e5842: imul r10, r11
    r10 = v3339;

    // 0x1816e5853: mov rdi, rdx
    rdi = v3014;

    // 0x1816e5856: sub rdi, rsi
    rdi = t1;

    // 0x1816e5859: add r11, rdi
    r11 = t2;

    // 0x1816e585c: sub r11, r10
    r11 = t3;

    // 0x1816e5869: add r14, r11
    r14 = t4;

    // 0x1816e586c: mov r9, r15
    r9 = v2867;

    // 0x1816e586f: imul r14, r15
    r14 = v3401;

    // 0x1816e5873: add r14, r10
    r14 = t5;

    // 0x1816e5889: lea r10, [r14 + rbp]
    r10 = t6;

    // 0x1816e588d: add r10, -0x30
    r10 = t7;

    // 0x1816e5891: neg r14
    r14 = t8;

    // 0x1816e5894: imul r14, rsi
    r14 = v3452;

    // 0x1816e5898: mov r11, rdx
    r11 = v3014;

    // 0x1816e589b: mov r15, qword ptr [rbp - 0x18]
    r15 = v2890;

    // 0x1816e589f: sub r11, r15
    r11 = t9;

    // 0x1816e58a2: imul r11, r9
    r11 = v3468;

    // 0x1816e58a6: add r11, r15
    r11 = t10;

    // 0x1816e58ca: imul r11, rcx
    r11 = v3518;

    // 0x1816e58ce: mov r10, rdi
    r10 = v3375;

    // 0x1816e58d1: sub r10, r11
    r10 = t11;

    // 0x1816e58e1: mov rcx, rax
    rcx = v3244;

    // 0x1816e58e4: mov r8, rax
    r8 = v3244;

    // 0x1816e58f7: imul r10, r9
    r10 = v3532;

    // 0x1816e58fb: add r11, r10
    r11 = t12;

    // 0x1816e58fe: sub r14, r10
    r14 = t13;

    // 0x1816e590b: add r10, r14
    r10 = t14;

    // 0x1816e590e: mov r14, rdx
    r14 = v3014;

    // 0x1816e5915: mov rax, qword ptr [rbp - 0xd0]
    rax = v3042;

    // 0x1816e591c: sub r14, rax
    r14 = t15;

    // 0x1816e591f: imul r14, r9
    r14 = v3632;

    // 0x1816e5923: mov r15, rcx
    r15 = v3549;

    // 0x1816e5926: sub r15, rax
    r15 = t16;

    // 0x1816e5929: sub r15, r14
    r15 = t17;

    // 0x1816e592c: add r14, rax
    r14 = t18;

    // 0x1816e592f: imul r15, rsi
    r15 = v3654;

    // 0x1816e5933: add r15, r14
    r15 = t19;

    // 0x1816e5936: imul r10, rsi
    r10 = v3609;

    // 0x1816e594b: add r10, rdi
    r10 = t20;

    // 0x1816e595e: mov rdi, r11
    rdi = v3723;

    // 0x1816e5975: imul r14, qword ptr [rbp - 8]
    r14 = v3745;

    // 0x1816e597a: sub r10, r14
    r10 = t21;

    // 0x1816e5987: add r15, r10
    r15 = t22;

    // 0x1816e5991: imul r15, r9
    r15 = v3767;

    // 0x1816e5995: add rdi, r15
    rdi = t23;

    // 0x1816e5998: sub r8, r15
    r8 = t24;

    // 0x1816e59b5: lea r15, [r14 + rdx]
    r15 = t25;

    // 0x1816e59b9: imul r15, r9
    r15 = v3824;

    // 0x1816e59bd: mov rax, r9
    rax = v3409;

    // 0x1816e59c3: sub r14, r15
    r14 = t26;

    // 0x1816e59c6: add r15, r10
    r15 = t27;

    // 0x1816e59d3: add r10, r15
    r10 = t28;

    // 0x1816e59d6: imul r14, rsi
    r14 = v3840;

    // 0x1816e59da: add r10, r14
    r10 = t29;

    // 0x1816e59dd: imul r8, rsi
    r8 = v3797;

    // 0x1816e59ef: mov rdx, r13
    rdx = v2807;

    // 0x1816e5a02: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2975;

    // 0x1816e5a23: mov r9, qword ptr [rbp - 8]
    r9 = v2888;

    // 0x1816e5a27: imul r14, r9
    r14 = v3952;

    // 0x1816e5a2b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3016;

    // 0x1816e5a32: sub rdi, rbx
    rdi = t30;

    // 0x1816e5a3c: mov r12, rdi
    r12 = v3968;

    // 0x1816e5a3f: mov r8, rdi
    r8 = v3968;

    // 0x1816e5a46: sub r12, r10
    r12 = t31;

    // 0x1816e5a49: sub r12, r14
    r12 = t32;

    // 0x1816e5a66: add r15, r12
    r15 = t33;

    // 0x1816e5a79: mov r13, rcx
    r13 = v3549;

    // 0x1816e5a89: mov rdi, rax
    rdi = v3830;

    // 0x1816e5a8c: imul r15, rax
    r15 = v4037;

    // 0x1816e5a93: sub r13, r15
    r13 = t34;

    // 0x1816e5aa0: add r12, r13
    r12 = t35;

    // 0x1816e5aa6: add r10, r15
    r10 = t36;

    // 0x1816e5aa9: imul r12, rsi
    r12 = v4115;

    // 0x1816e5aad: add r10, r12
    r10 = t37;

    // 0x1816e5acd: mov r13, r9
    r13 = v3960;

    // 0x1816e5ad0: imul r14, r9
    r14 = v4170;

    // 0x1816e5af8: imul r15, rax
    r15 = v4222;

    // 0x1816e5b1f: imul r12, rsi
    r12 = v4252;

    // 0x1816e5b23: mov r9, rsi
    r9 = v3440;

    // 0x1816e5b44: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3105;

    // 0x1816e5b48: mov r11, rsi
    r11 = v4314;

    // 0x1816e5b5b: imul r14, r13
    r14 = v4328;

    // 0x1816e5b6f: mov rax, qword ptr [r11 + r10]
    rax = v3480;

    // 0x1816e5b87: mov r11, rsi
    r11 = v4314;

    // 0x1816e5b9a: imul r14, r13
    r14 = v4392;

    // 0x1816e5bae: mov rax, qword ptr [r11 + r10]
    rax = v3480;

    // 0x1816e5bc3: mov r11, rsi
    r11 = v4314;

    // 0x1816e5bd6: imul r14, r13
    r14 = v4456;

    // 0x1816e5bea: mov rax, qword ptr [r11 + r10]
    rax = v3480;

    // 0x1816e5c02: mov r11, rsi
    r11 = v4314;

    // 0x1816e5c15: imul r14, r13
    r14 = v4520;

    // 0x1816e5c29: mov rax, qword ptr [r11 + r10]
    rax = v3480;

    // 0x1816e5c41: mov r14, rsi
    r14 = v4314;

    // 0x1816e5c54: mov r14, r11
    r14 = v4584;

    // 0x1816e5c57: imul r14, r13
    r14 = v4592;

    // 0x1816e5c68: add r15, r8
    r15 = t38;

    // 0x1816e5c6b: sub r15, r10
    r15 = t39;

    // 0x1816e5c6e: sub r15, r14
    r15 = t40;

    // 0x1816e5c7b: add r12, r15
    r12 = t41;

    // 0x1816e5c87: imul r12, rdi
    r12 = v4633;

    // 0x1816e5c8b: mov r8, rdi
    r8 = v4091;

    // 0x1816e5c92: sub r11, r12
    r11 = t42;

    // 0x1816e5c95: add r10, r12
    r10 = t43;

    // 0x1816e5c98: imul r11, r9
    r11 = v4682;

    // 0x1816e5c9c: add r10, r11
    r10 = t44;

    // 0x1816e5ca9: mov rcx, qword ptr [r11 + r10]
    rcx = v3480;

    // 0x1816e5cad: mov rax, qword ptr [rbp - 0x50]
    rax = v2988;

    // 0x1816e5cb1: mov r10, rax
    r10 = v4714;

    // 0x1816e5cb4: shr r10, 0x21
    r10 = t45;

    // 0x1816e5cb8: lea r11, [rax + 0xc]
    r11 = t46;

    // 0x1816e5cc6: and r11, rax
    r11 = t47;

    // 0x1816e5ccd: adc r10d, 0
    r10 = t48;

    // 0x1816e5cd1: shl r10, 0x21
    r10 = t49;

    // 0x1816e5cd5: or r10, r11
    r10 = t50;

    // 0x1816e5d06: mov rax, rcx
    rax = v4712;

    // 0x1816e5d09: lea r14, [rcx + 8]
    r14 = t51;

    // 0x1816e5d17: and r15, r14
    r15 = t52;

    // 0x1816e5d1e: sub rcx, r10
    rcx = t53;

    // 0x1816e5d21: mov r12, qword ptr [rbp - 0x20]
    r12 = v2944;

    // 0x1816e5d25: imul rcx, r12
    rcx = v4826;

    // 0x1816e5d29: imul r11, r13
    r11 = v4803;

    // 0x1816e5d2d: mov r14, rax
    r14 = v4811;

    // 0x1816e5d30: shr r14, 0x29
    r14 = t54;

    // 0x1816e5d38: adc r14d, 0
    r14 = t55;

    // 0x1816e5d3c: mov ecx, dword ptr [rcx + r10]
    rcx = t56;

    // 0x1816e5d54: mov r10, rcx
    r10 = v4886;

    // 0x1816e5d5d: add r10, r15
    r10 = t57;

    // 0x1816e5d60: shl r14, 0x29
    r14 = t58;

    // 0x1816e5d64: add r10, r14
    r10 = t59;

    // 0x1816e5d67: mov r14, rsi
    r14 = v4314;

    // 0x1816e5d76: imul r10, r8
    r10 = v4927;

    // 0x1816e5d7a: sub rcx, r10
    rcx = t60;

    // 0x1816e5d7d: add rdi, r10
    rdi = t61;

    // 0x1816e5d80: imul rcx, r9
    rcx = v4973;

    // 0x1816e5d84: add rdi, rcx
    rdi = t62;

    // 0x1816e5d91: mov rsi, qword ptr [rcx + rdi]
    rsi = v3480;

    // 0x1816e5da6: mov rcx, r14
    rcx = v4935;

    // 0x1816e5da9: mov r11, r14
    r11 = v4935;

    // 0x1816e5dc9: add rcx, qword ptr [rbp - 0x10]
    rcx = t63;

    // 0x1816e5dcd: imul r10, r12
    r10 = v5039;

    // 0x1816e5dd1: sub rcx, rdi
    rcx = t64;

    // 0x1816e5dd4: sub rcx, r10
    rcx = t65;

    // 0x1816e5de1: add r8, rcx
    r8 = t66;

    // 0x1816e5df2: shr rsi, cl
    rsi = t67;

    // 0x1816e5dfd: imul r8, r9
    r8 = v5086;

    // 0x1816e5e01: add rdi, r8
    rdi = t68;

    // 0x1816e5e04: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3014;

    // 0x1816e5e08: sub rcx, rsi
    rcx = t69;

    // 0x1816e5e0b: imul rcx, r9
    rcx = v5170;

    // 0x1816e5e0f: add rcx, rsi
    rcx = t70;

    // 0x1816e5e2d: mov r14, rdx
    r14 = v3895;

    // 0x1816e5e30: mov rdx, r11
    rdx = v5027;

    // 0x1816e5e43: imul rcx, r12
    rcx = v5226;

    // 0x1816e5e57: mov r9, rax
    r9 = v4811;

    // 0x1816e5e5a: xor r9, rdx
    r9 = t71;

    // 0x1816e5e5d: imul r9, rdx
    r9 = t72;

    // 0x1816e5e61: mov rcx, r9
    rcx = v5265;

    // 0x1816e5e64: shr rcx, 0x3c
    rcx = t73;

    // 0x1816e5e68: mov r8, r9
    r8 = v5265;

    // 0x1816e5e6b: shr r8, 0x20
    r8 = t74;

    // 0x1816e5e6f: shr r8, cl
    r8 = t75;

    // 0x1816e5e7c: mov r11, rax
    r11 = v4811;

    // 0x1816e5e7f: xor r11, r10
    r11 = t76;

    // 0x1816e5e82: imul r11, r10
    r11 = t77;

    // 0x1816e5e86: mov rcx, r11
    rcx = v5305;

    // 0x1816e5e89: shr rcx, 0x3c
    rcx = t78;

    // 0x1816e5e8d: mov rsi, r11
    rsi = v5305;

    // 0x1816e5e90: shr rsi, 0x20
    rsi = t79;

    // 0x1816e5e94: shr rsi, cl
    rsi = t80;

    // 0x1816e5e97: xor r8, r9
    r8 = t81;

    // 0x1816e5e9a: imul r8, rdx
    r8 = t82;

    // 0x1816e5e9e: xor rsi, r11
    rsi = t83;

    // 0x1816e5ea1: imul rsi, r10
    rsi = t84;

    // 0x1816e5ea5: xor r8, rsi
    r8 = t85;

    // 0x1816e5eb2: add rdx, r8
    rdx = t86;

    // 0x1816e5ebf: mov r9, rax
    r9 = v4811;

    // 0x1816e5ec2: xor r9, r8
    r9 = t87;

    // 0x1816e5ec5: imul r9, r8
    r9 = t88;

    // 0x1816e5ec9: mov rcx, r9
    rcx = v5384;

    // 0x1816e5ecc: shr rcx, 0x3c
    rcx = t89;

    // 0x1816e5ed0: mov r10, r9
    r10 = v5384;

    // 0x1816e5ed3: shr r10, 0x20
    r10 = t90;

    // 0x1816e5ed7: shr r10, cl
    r10 = t91;

    // 0x1816e5eda: xor r10, r9
    r10 = t92;

    // 0x1816e5edd: imul r10, r8
    r10 = t93;

    // 0x1816e5ee1: xor r10, rsi
    r10 = t94;

    // 0x1816e5eee: xor r8, r10
    r8 = t95;

    // 0x1816e5efb: mov r10, rax
    r10 = v4811;

    // 0x1816e5f05: xor r10, r9
    r10 = t96;

    // 0x1816e5f08: imul r10, r9
    r10 = t97;

    // 0x1816e5f0c: mov rcx, r10
    rcx = v5462;

    // 0x1816e5f0f: shr rcx, 0x3c
    rcx = t98;

    // 0x1816e5f13: mov r11, r10
    r11 = v5462;

    // 0x1816e5f16: shr r11, 0x20
    r11 = t99;

    // 0x1816e5f1a: shr r11, cl
    r11 = t100;

    // 0x1816e5f1d: xor r11, r10
    r11 = t101;

    // 0x1816e5f20: imul r11, r9
    r11 = t102;

    // 0x1816e5f24: xor r11, rsi
    r11 = t103;

    // 0x1816e5f31: xor rcx, r11
    rcx = t104;

    // 0x1816e5f34: mov rbx, r14
    rbx = v5212;

    // 0x1816e5f45: or rcx, r8
    rcx = t105;

    // 0x1816e5f48: sete r9b
    r9 = t106;

    // 0x1816e5f56: mov r11, rax
    r11 = v4811;

    // 0x1816e5f59: xor r11, r8
    r11 = t107;

    // 0x1816e5f5c: imul r11, r8
    r11 = t108;

    // 0x1816e5f60: mov rcx, r11
    rcx = v5564;

    // 0x1816e5f63: shr rcx, 0x3c
    rcx = t109;

    // 0x1816e5f67: mov r14, r11
    r14 = v5564;

    // 0x1816e5f6a: shr r14, 0x20
    r14 = t110;

    // 0x1816e5f6e: shr r14, cl
    r14 = t111;

    // 0x1816e5f7f: xor r14, r11
    r14 = t112;

    // 0x1816e5f82: imul r14, r8
    r14 = t113;

    // 0x1816e5f86: xor r14, rsi
    r14 = t114;

    // 0x1816e5f99: sete r15b
    r15 = t115;

    // 0x1816e5fa7: mov r14, qword ptr [rbp - 0x48]
    r14 = v3029;

    // 0x1816e5fab: mov r10, r14
    r10 = v5638;

    // 0x1816e5fae: xor r10, rdi
    r10 = t116;

    // 0x1816e5fb1: imul r10, rdi
    r10 = t117;

    // 0x1816e5fb5: mov rcx, r10
    rcx = v5649;

    // 0x1816e5fb8: shr rcx, 0x3c
    rcx = t118;

    // 0x1816e5fbc: mov rsi, r10
    rsi = v5649;

    // 0x1816e5fbf: shr rsi, 0x20
    rsi = t119;

    // 0x1816e5fc3: shr rsi, cl
    rsi = t120;

    // 0x1816e5fc6: and r15d, r9d
    r15 = t121;

    // 0x1816e5fc9: imul r15, rdx
    r15 = t122;

    // 0x1816e5fcd: xor rsi, r10
    rsi = t123;

    // 0x1816e5fd0: imul rsi, rdi
    rsi = t124;

    // 0x1816e5fde: mov r9, r14
    r9 = v5638;

    // 0x1816e5fe1: xor r9, rdi
    r9 = t125;

    // 0x1816e5fe4: imul r9, rdi
    r9 = t126;

    // 0x1816e5fe8: mov rcx, r9
    rcx = v5712;

    // 0x1816e5feb: shr rcx, 0x3c
    rcx = t127;

    // 0x1816e5fef: mov rdx, r9
    rdx = v5712;

    // 0x1816e5ff2: shr rdx, 0x20
    rdx = t128;

    // 0x1816e5ff6: shr rdx, cl
    rdx = t129;

    // 0x1816e5ff9: xor rdx, r9
    rdx = t130;

    // 0x1816e5ffc: imul rdx, rdi
    rdx = t131;

    // 0x1816e6000: xor rsi, rdx
    rsi = t132;

    // 0x1816e600d: mov r9, r14
    r9 = v5638;

    // 0x1816e6010: mov rax, r14
    rax = v5638;

    // 0x1816e6013: xor r9, rdi
    r9 = t133;

    // 0x1816e6016: imul r9, rdi
    r9 = t134;

    // 0x1816e601a: mov rcx, r9
    rcx = v5772;

    // 0x1816e601d: shr rcx, 0x3c
    rcx = t135;

    // 0x1816e6021: mov r10, r9
    r10 = v5772;

    // 0x1816e6024: shr r10, 0x20
    r10 = t136;

    // 0x1816e6028: shr r10, cl
    r10 = t137;

    // 0x1816e6035: xor rcx, rsi
    rcx = t138;

    // 0x1816e6038: xor r10, r9
    r10 = t139;

    // 0x1816e603b: imul r10, rdi
    r10 = t140;

    // 0x1816e603f: xor r10, rdx
    r10 = t141;

    // 0x1816e604c: xor rsi, r10
    rsi = t142;

    // 0x1816e6052: mov r8, rbx
    r8 = v5518;

    // 0x1816e6062: sub r14, r15
    r14 = t143;

    // 0x1816e6065: add r14, 0x37a59
    r14 = t144;

    // 0x1816e606c: imul r14, r12
    r14 = v5858;

    // 0x1816e6070: or rsi, rcx
    rsi = t145;

    // 0x1816e6073: sete sil
    rsi = t146;

    // 0x1816e6081: mov r9, rax
    r9 = v5763;

    // 0x1816e6084: mov r11, rax
    r11 = v5763;

    // 0x1816e6087: xor r9, rdi
    r9 = t147;

    // 0x1816e608a: imul r9, rdi
    r9 = t148;

    // 0x1816e608e: mov rcx, r9
    rcx = v5892;

    // 0x1816e6091: shr rcx, 0x3c
    rcx = t149;

    // 0x1816e6095: mov r10, r9
    r10 = v5892;

    // 0x1816e6098: shr r10, 0x20
    r10 = t150;

    // 0x1816e609c: shr r10, cl
    r10 = t151;

    // 0x1816e609f: xor r10, r9
    r10 = t152;

    // 0x1816e60a2: imul r10, rdi
    r10 = t153;

    // 0x1816e60a6: and r13b, sil
    r13 = t154;

    // 0x1816e60a9: xor r10, rdx
    r10 = t155;

    // 0x1816e60bb: sete al
    rax = t156;

    // 0x1816e60be: mov r10, rax
    r10 = v5963;

    // 0x1816e60c1: movzx esi, r13b
    rsi = t157;

    // 0x1816e60cf: mov r9, r11
    r9 = v5883;

    // 0x1816e60d2: xor r9, rdi
    r9 = t158;

    // 0x1816e60d5: imul r9, rdi
    r9 = t159;

    // 0x1816e60d9: mov rcx, r9
    rcx = v5982;

    // 0x1816e60dc: shr rcx, 0x3c
    rcx = t160;

    // 0x1816e60e0: mov rax, r9
    rax = v5982;

    // 0x1816e60e3: shr rax, 0x20
    rax = t161;

    // 0x1816e60e7: shr rax, cl
    rax = t162;

    // 0x1816e60ea: and r10d, esi
    r10 = t163;

    // 0x1816e60f1: xor rax, r9
    rax = t164;

    // 0x1816e60f4: imul rax, rdi
    rax = t165;

    // 0x1816e60f8: xor rax, rdx
    rax = t166;

    // 0x1816e60fb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2792;

    // 0x1816e6102: lea rdx, [r15 + rcx]
    rdx = t167;

    // 0x1816e610a: add r15, r14
    r15 = t168;

    // 0x1816e610d: sub rax, r15
    rax = t169;

    // 0x1816e611a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3070;

    // 0x1816e6121: mov rdi, r9
    rdi = v6081;

    // 0x1816e6124: xor rdi, rdx
    rdi = v6079;

    // 0x1816e612b: mov rcx, rdi
    rcx = v6092;

    // 0x1816e6132: mov rsi, rdi
    rsi = v6092;

    // 0x1816e6146: add rcx, rax
    rcx = t170;

    // 0x1816e6149: mov r11, rcx
    r11 = v6123;

    // 0x1816e615d: mov rdi, r9
    rdi = v6081;

    // 0x1816e6160: mov rbx, r9
    rbx = v6081;

    // 0x1816e6163: xor rdi, rdx
    rdi = v6144;

    // 0x1816e616a: mov rcx, rdi
    rcx = v6157;

    // 0x1816e6171: mov rax, rdi
    rax = v6157;

    // 0x1816e6178: shr rax, cl
    rax = v6172;

    // 0x1816e619c: mov rdi, r9
    rdi = v6081;

    // 0x1816e619f: xor rdi, rsi
    rdi = v6213;

    // 0x1816e61a6: mov rcx, rdi
    rcx = v6224;

    // 0x1816e61ad: mov r9, rdi
    r9 = v6224;

    // 0x1816e61ce: imul r11, r10
    r11 = t171;

    // 0x1816e61d9: mov rdi, r8
    rdi = v5839;

    // 0x1816e61e5: mov r9, qword ptr [rbp - 0x58]
    r9 = v4091;

    // 0x1816e61ec: add r15, r11
    r15 = t172;

    // 0x1816e61f9: sub r11, r15
    r11 = t173;

    // 0x1816e6207: imul r11, rsi
    r11 = v6329;

    // 0x1816e621e: mov r9, rbx
    r9 = v6148;

    // 0x1816e6221: xor r9, rsi
    r9 = v6370;

    // 0x1816e6228: mov rcx, r9
    rcx = v6381;

    // 0x1816e622f: mov r10, r9
    r10 = v6381;

    // 0x1816e6256: mov r8, rsi
    r8 = v6445;

    // 0x1816e6263: mov r9, rbx
    r9 = v6148;

    // 0x1816e6266: xor r9, rsi
    r9 = v6449;

    // 0x1816e626d: mov rcx, r9
    rcx = v6460;

    // 0x1816e6274: mov r10, r9
    r10 = v6460;

    // 0x1816e6284: mov r13, r8
    r13 = v6491;

    // 0x1816e6295: sub r10, r15
    r10 = t174;

    // 0x1816e6298: sub r10, r11
    r10 = t175;

    // 0x1816e62a5: add r8, r10
    r8 = t176;

    // 0x1816e62b2: mov rsi, rbx
    rsi = v6148;

    // 0x1816e62b5: mov r9, rbx
    r9 = v6148;

    // 0x1816e62b8: xor r9, rdx
    r9 = v6555;

    // 0x1816e62bf: mov rcx, r9
    rcx = v6568;

    // 0x1816e62c6: mov rax, r9
    rax = v6568;

    // 0x1816e62d4: lea rcx, [r11 + r8]
    rcx = v6350;

    // 0x1816e62df: add rcx, r15
    rcx = t177;

    // 0x1816e62ec: sub r13, rcx
    r13 = t178;

    // 0x1816e6300: mov r9, rbx
    r9 = v6148;

    // 0x1816e6303: xor r9, rdx
    r9 = v6643;

    // 0x1816e630a: mov rcx, r9
    rcx = v6654;

    // 0x1816e6311: mov r10, r9
    r10 = v6654;

    // 0x1816e633c: mov r10, rbx
    r10 = v6148;

    // 0x1816e633f: xor r10, r9
    r10 = v6710;

    // 0x1816e6346: mov rcx, r10
    rcx = v6721;

    // 0x1816e634d: mov rbx, r10
    rbx = v6721;

    // 0x1816e6370: mov r9, qword ptr [rbp - 0x60]
    r9 = v4282;

    // 0x1816e637e: imul r13, rdi
    r13 = v6624;

    // 0x1816e6395: mov r9, rsi
    r9 = v6557;

    // 0x1816e6398: xor r9, rdx
    r9 = v6821;

    // 0x1816e639f: mov rcx, r9
    rcx = v6832;

    // 0x1816e63a6: mov r10, r9
    r10 = v6832;

    // 0x1816e63d7: xor rsi, r9
    rsi = v6898;

    // 0x1816e63de: mov rcx, rsi
    rcx = v6907;

    // 0x1816e63e5: mov rdx, rsi
    rdx = v6907;

    // 0x1816e63fe: mov rax, rdx
    rax = v6956;

    // 0x1816e6401: sub rax, r15
    rax = t179;

    // 0x1816e6404: sub rax, r11
    rax = t180;

    // 0x1816e6407: sub rax, r8
    rax = v6973;

    // 0x1816e640a: sub rax, r13
    rax = t181;

    // 0x1816e6417: add rcx, rax
    rcx = t182;

    // 0x1816e641a: add r14, qword ptr [rbp - 0x38]
    r14 = t183;

    // 0x1816e641e: add r14, qword ptr [rbp - 0xf0]
    r14 = t184;

    // 0x1816e6425: add r14, qword ptr [rbp - 0xe8]
    r14 = t185;

    // 0x1816e642c: add r14, r13
    r14 = t186;

    // 0x1816e6433: mov rbx, rdi
    rbx = v6938;

    // 0x1816e6440: add r14, rax
    r14 = t187;

    // 0x1816e6443: add r14, rcx
    r14 = v7047;

    // 0x1816e6454: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5839;

    // 0x1816e645e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4422;

    // 0x1816e6462: sub rax, r8
    rax = t188;

    // 0x1816e646f: add rcx, rax
    rcx = t189;

    // 0x1816e6472: imul rcx, r12
    rcx = v7097;

    // 0x1816e6476: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2890;

    // 0x1816e647a: sub rsi, r8
    rsi = t190;

    // 0x1816e647d: lea rax, [rcx + r8]
    rax = t191;

    // 0x1816e6481: sub rsi, rcx
    rsi = t192;

    // 0x1816e6484: mov r11, qword ptr [rbp - 0x20]
    r11 = v6491;

    // 0x1816e6488: or r11, qword ptr [rbp - 0xf8]
    r11 = v6337;

    // 0x1816e648f: mov r9, qword ptr [rbp - 8]
    r9 = v6788;

    // 0x1816e6493: mov rcx, r9
    rcx = v7138;

    // 0x1816e6496: mov r8, qword ptr [rbp - 0x10]
    r8 = v6012;

    // 0x1816e649a: or rcx, r8
    rcx = t193;

    // 0x1816e649d: or rcx, r11
    rcx = t194;

    // 0x1816e64a0: mov r10, r11
    r10 = v7131;

    // 0x1816e64a3: or rcx, rbx
    rcx = v7151;

    // 0x1816e64a6: mov r13, rbx
    r13 = v7043;

    // 0x1816e64b1: imul rsi, rcx
    rsi = t195;

    // 0x1816e64b5: add rsi, rax
    rsi = t196;

    // 0x1816e64b8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x1816e64d3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2962;

    // 0x1816e64d7: sub rsi, rcx
    rsi = t197;

    // 0x1816e64e4: add rax, rsi
    rax = t198;

    // 0x1816e64f3: or rbx, qword ptr [rbp - 0x88]
    rbx = v2920;

    // 0x1816e650b: mov r11, rbx
    r11 = v7269;

    // 0x1816e650e: or r11, r9
    r11 = v7138;

    // 0x1816e6511: or r11, r8
    r11 = t199;

    // 0x1816e6514: mov rcx, r8
    rcx = v7142;

    // 0x1816e6517: mov r14, r10
    r14 = v7158;

    // 0x1816e651a: or r11, r10
    r11 = t200;

    // 0x1816e651d: or r11, r13
    r11 = v7317;

    // 0x1816e6520: imul rax, r11
    rax = t201;

    // 0x1816e6524: add rax, rsi
    rax = t202;

    // 0x1816e652b: mov r9, qword ptr [rbp - 0x68]
    r9 = v5003;

    // 0x1816e652f: mov rax, r9
    rax = v7354;

    // 0x1816e6532: shr rax, 0x21
    rax = t203;

    // 0x1816e653c: mov esi, eax
    rsi = t204;

    // 0x1816e653e: or esi, r15d
    rsi = t205;

    // 0x1816e6541: lea rdi, [r9 - 1]
    rdi = t206;

    // 0x1816e654f: and rdi, r10
    rdi = t207;

    // 0x1816e6558: setne r8b
    r8 = t208;

    // 0x1816e655c: add r8d, eax
    r8 = t209;

    // 0x1816e655f: and r10, r9
    r10 = t210;

    // 0x1816e6565: sbb r8d, esi
    r8 = t211;

    // 0x1816e6568: add r8d, r15d
    r8 = t212;

    // 0x1816e656b: shl r8, 0x21
    r8 = t213;

    // 0x1816e656f: or r8, r10
    r8 = t214;

    // 0x1816e6572: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2988;

    // 0x1816e6576: mov r15, rsi
    r15 = v7462;

    // 0x1816e6579: sub r15, r8
    r15 = t215;

    // 0x1816e657c: or rbx, rcx
    rbx = v7313;

    // 0x1816e657f: mov rax, r15
    rax = v7466;

    // 0x1816e6582: imul rax, rbx
    rax = t216;

    // 0x1816e6586: mov rcx, r9
    rcx = v7354;

    // 0x1816e6589: sub rcx, r8
    rcx = t217;

    // 0x1816e658c: lea rdi, [rax + r8]
    rdi = t218;

    // 0x1816e6590: sub rcx, rax
    rcx = t219;

    // 0x1816e6593: sub r15, rax
    r15 = t220;

    // 0x1816e6596: imul rcx, r14
    rcx = v7499;

    // 0x1816e659e: add rdi, rcx
    rdi = t221;

    // 0x1816e65a8: sub r15, rcx
    r15 = t222;

    // 0x1816e65ab: mov r13, qword ptr [rbp - 0x40]
    r13 = v3014;

    // 0x1816e65af: mov rax, qword ptr [rbp - 0x78]
    rax = v4194;

    // 0x1816e65b3: sub rax, r13
    rax = t223;

    // 0x1816e65c0: add rcx, rax
    rcx = t224;

    // 0x1816e65c3: imul rcx, r14
    rcx = v7571;

    // 0x1816e65d1: imul rdi, r13
    rdi = t225;

    // 0x1816e65d5: sub rdi, rcx
    rdi = t226;

    // 0x1816e65d8: mov r10, qword ptr [rbp - 8]
    r10 = v6788;

    // 0x1816e65dc: imul rdi, r10
    rdi = v7589;

    // 0x1816e65e0: add rdi, rcx
    rdi = t227;

    // 0x1816e65e3: mov rax, qword ptr [rbp - 0x48]
    rax = v3029;

    // 0x1816e65e7: mov r8, qword ptr [rbp - 0x98]
    r8 = v4871;

    // 0x1816e65ee: sub rax, r8
    rax = t228;

    // 0x1816e65f1: imul rax, r11
    rax = t229;

    // 0x1816e65f5: mov r11, rax
    r11 = v7623;

    // 0x1816e6602: sub rcx, r9
    rcx = t230;

    // 0x1816e660c: sub rdx, r9
    rdx = t231;

    // 0x1816e660f: imul rcx, r10
    rcx = v7631;

    // 0x1816e6613: lea rax, [rcx + r9]
    rax = t232;

    // 0x1816e661b: sub rdx, rcx
    rdx = t233;

    // 0x1816e6628: add rax, rdx
    rax = t234;

    // 0x1816e662b: mov r9, rax
    r9 = v7682;

    // 0x1816e662e: mov rax, rsi
    rax = v7462;

    // 0x1816e6631: sub rax, qword ptr [rbp - 0xb0]
    rax = t235;

    // 0x1816e6638: imul rax, r12
    rax = v7694;

    // 0x1816e6640: mov rax, r8
    rax = v7613;

    // 0x1816e6643: add r11, r8
    r11 = t236;

    // 0x1816e664a: sub rax, qword ptr [rbp - 0xc8]
    rax = t237;

    // 0x1816e6651: imul rax, r12
    rax = v7738;

    // 0x1816e665c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6012;

    // 0x1816e6660: mov r10, rcx
    r10 = v7761;

    // 0x1816e6663: or r10, r12
    r10 = t238;

    // 0x1816e6666: mov rax, qword ptr [rbp - 0x18]
    rax = v7278;

    // 0x1816e666a: sub rax, qword ptr [rbp - 0xc0]
    rax = t239;

    // 0x1816e6671: imul rax, r12
    rax = v7774;

    // 0x1816e6679: mov rdx, r13
    rdx = v7557;

    // 0x1816e667c: mov esi, edx
    rsi = t240;

    // 0x1816e6682: mov rax, qword ptr [rbp - 0x28]
    rax = v5127;

    // 0x1816e6686: sub rax, rsi
    rax = t241;

    // 0x1816e6689: imul rax, r12
    rax = v7815;

    // 0x1816e669b: imul rsi, r12
    rsi = v7838;

    // 0x1816e66a9: imul r12, rax
    r12 = v7844;

    // 0x1816e66ba: imul r13, rcx
    r13 = t242;

    // 0x1816e66be: sub r12, r13
    r12 = t243;

    // 0x1816e66cb: add r14, r12
    r14 = t244;

    // 0x1816e66ce: mov r8, qword ptr [rbp - 0x20]
    r8 = v7315;

    // 0x1816e66d2: imul r14, r8
    r14 = v7874;

    // 0x1816e66d6: sub r12, r14
    r12 = t245;

    // 0x1816e66e3: add r11, r12
    r11 = t246;

    // 0x1816e66e6: mov rax, qword ptr [rbp - 8]
    rax = v6788;

    // 0x1816e66ea: imul r11, rax
    r11 = v7898;

    // 0x1816e66ee: sub r12, r11
    r12 = t247;

    // 0x1816e66fb: add rcx, r12
    rcx = t248;

    // 0x1816e66fe: add rcx, 0x78203
    rcx = t249;

    // 0x1816e6705: add rdx, rdi
    rdx = t250;

    // 0x1816e670c: neg rdi
    rdi = t251;

    // 0x1816e670f: mov r12, qword ptr [rbp - 0x58]
    r12 = v7043;

    // 0x1816e6727: or r12, rax
    r12 = v7906;

    // 0x1816e672a: imul r15, r12
    r15 = v7549;

    // 0x1816e672e: add r15, qword ptr [rbp - 0x88]
    r15 = t252;

    // 0x1816e6735: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2673;

    // 0x1816e674a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5839;

    // 0x1816e6754: mov rax, qword ptr [rbp - 0x118]
    rax = v3001;

    // 0x1816e675b: sub rax, r15
    rax = t253;

    // 0x1816e6768: add rcx, rax
    rcx = t254;

    // 0x1816e676b: imul rbx, rcx
    rbx = t255;

    // 0x1816e677f: sub rax, rbx
    rax = t256;

    // 0x1816e678c: add rdx, rax
    rdx = t257;

    // 0x1816e678f: sub rcx, rbx
    rcx = t258;

    // 0x1816e6792: add rbx, r15
    rbx = t259;

    // 0x1816e6795: imul rdx, r8
    rdx = v8095;

    // 0x1816e6799: sub rcx, rdx
    rcx = t260;

    // 0x1816e679c: add rbx, rdx
    rbx = t261;

    // 0x1816e67a9: add rax, rbx
    rax = t262;

    // 0x1816e67ac: imul rcx, r12
    rcx = v8123;

    // 0x1816e67b0: add rax, rcx
    rax = t263;

    // 0x1816e67b3: mov rdx, r9
    rdx = v8020;

    // 0x1816e67bd: add rdi, qword ptr [rbp - 0x68]
    rdi = v7938;

    // 0x1816e67c8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3016;

    // 0x1816e67cf: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4811;

    // 0x1816e67d6: sub rcx, rbx
    rcx = t264;

    // 0x1816e67d9: mov rax, qword ptr [rbp - 0x50]
    rax = v7702;

    // 0x1816e67dd: sub rcx, rax
    rcx = t265;

    // 0x1816e67e0: add rax, rbx
    rax = t266;

    // 0x1816e67e3: mov r15, qword ptr [rbp - 0x70]
    r15 = v7160;

    // 0x1816e67e7: imul rcx, r15
    rcx = t267;

    // 0x1816e67eb: add rcx, rax
    rcx = t268;

    // 0x1816e67f5: mov rax, qword ptr [rbp - 0x48]
    rax = v7719;

    // 0x1816e6800: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3042;

    // 0x1816e6807: mov rax, qword ptr [rbp - 0xc8]
    rax = v4358;

    // 0x1816e680e: sub rcx, rax
    rcx = t269;

    // 0x1816e6811: mov r9, qword ptr [rbp - 0x98]
    r9 = v7746;

    // 0x1816e6818: add rax, r9
    rax = t270;

    // 0x1816e681b: sub rcx, r9
    rcx = t271;

    // 0x1816e681e: imul rcx, r15
    rcx = t272;

    // 0x1816e6822: add rcx, rax
    rcx = t273;

    // 0x1816e682c: mov rdi, rdx
    rdi = v8161;

    // 0x1816e682f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3549;

    // 0x1816e6836: mov rax, qword ptr [rbp - 0x100]
    rax = v4550;

    // 0x1816e683d: sub rcx, rax
    rcx = t274;

    // 0x1816e6840: imul r10, rcx
    r10 = t275;

    // 0x1816e6844: mov rdx, rbx
    rdx = v8195;

    // 0x1816e6847: sub rdx, rax
    rdx = t276;

    // 0x1816e684a: sub rdx, r10
    rdx = t277;

    // 0x1816e684d: imul rdx, r8
    rdx = v8342;

    // 0x1816e6851: add rax, r10
    rax = t278;

    // 0x1816e6854: sub rcx, r10
    rcx = t279;

    // 0x1816e6857: add rax, rdx
    rax = t280;

    // 0x1816e685a: sub rcx, rdx
    rcx = t281;

    // 0x1816e685d: imul rcx, r12
    rcx = v8378;

    // 0x1816e6861: add rcx, rax
    rcx = t282;

    // 0x1816e686b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3057;

    // 0x1816e6872: mov rax, qword ptr [rbp - 0xc0]
    rax = v4486;

    // 0x1816e6879: sub rcx, rax
    rcx = t283;

    // 0x1816e687c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7782;

    // 0x1816e6880: add rax, rdx
    rax = t284;

    // 0x1816e6883: sub rcx, rdx
    rcx = t285;

    // 0x1816e6886: imul rcx, r15
    rcx = t286;

    // 0x1816e688a: add rcx, rax
    rcx = t287;

    // 0x1816e6894: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3070;

    // 0x1816e689b: mov rax, qword ptr [rbp - 0x78]
    rax = v7800;

    // 0x1816e689f: sub rcx, rax
    rcx = t288;

    // 0x1816e68a2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7823;

    // 0x1816e68a6: add rax, rdx
    rax = t289;

    // 0x1816e68a9: sub rcx, rdx
    rcx = t290;

    // 0x1816e68ac: imul rcx, r15
    rcx = t291;

    // 0x1816e68b0: add rcx, rax
    rcx = t292;

    // 0x1816e68ba: mov rax, qword ptr [rbp - 0x10]
    rax = v7971;

    // 0x1816e68be: add rax, qword ptr [rbp - 0x80]
    rax = v7659;

    // 0x1816e68da: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x1816e68f1: imul rcx, qword ptr [rbp - 8]
    rcx = v8557;

    // 0x1816e6917: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2975;

    // 0x1816e6921: add rax, qword ptr [rbp - 0x38]
    rax = t293;

    // 0x1816e692f: add rsi, r13
    rsi = t294;

    // 0x1816e6932: add rsi, r14
    rsi = t295;

    // 0x1816e6935: add rsi, r11
    rsi = t296;

    // 0x1816e6938: add rsi, qword ptr [rbp - 0x40]
    rsi = v8653;

    // 0x1816e6946: add rax, rsi
    rax = t297;

    // 0x1816e6949: add rax, qword ptr [rbp - 0x60]
    rax = t298;

    // 0x1816e694d: mov r12, rdi
    r12 = v8314;

    // 0x1816e6957: pop rbp
    rbp = v2057;

    // 0x180a363e6: mov rbp, rsp
    rbp = v8702;

    // 0x180a363f0: mov r15, qword ptr [r12 + 0xb8]
    r15 = v8229;

    // 0x180a363f8: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8579;

    // 0x180a36423: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8496;

    // 0x180a3643c: lea rcx, [rdx + r15]
    rcx = t299;

    // 0x180a36444: neg rcx
    rcx = t300;

    // 0x180a36447: lea rsi, [rcx + rbp]
    rsi = t301;

    // 0x180a3644b: add rsi, -0x118
    rsi = t302;

    // 0x180a36452: movzx r13d, dil
    r13 = t303;

    // 0x180a36460: mov r10, r13
    r10 = v8822;

    // 0x180a36463: xor r10, r9
    r10 = t304;

    // 0x180a36466: imul r10, r9
    r10 = t305;

    // 0x180a3646a: mov rcx, r10
    rcx = v8835;

    // 0x180a3646d: shr rcx, 0x3c
    rcx = t306;

    // 0x180a36471: mov r8, r10
    r8 = v8835;

    // 0x180a36474: shr r8, 0x20
    r8 = t307;

    // 0x180a36482: shr r8, cl
    r8 = t308;

    // 0x180a36485: add rdi, rsi
    rdi = t309;

    // 0x180a36488: xor r8, r10
    r8 = t310;

    // 0x180a3648b: imul r8, r9
    r8 = t311;

    // 0x180a36499: mov r10, r13
    r10 = v8822;

    // 0x180a3649c: xor r10, r9
    r10 = t312;

    // 0x180a3649f: imul r10, r9
    r10 = t313;

    // 0x180a364a3: mov rcx, r10
    rcx = v8896;

    // 0x180a364a6: shr rcx, 0x3c
    rcx = t314;

    // 0x180a364aa: mov r14, r10
    r14 = v8896;

    // 0x180a364ad: shr r14, 0x20
    r14 = t315;

    // 0x180a364b1: shr r14, cl
    r14 = t316;

    // 0x180a364b4: xor r14, r10
    r14 = t317;

    // 0x180a364b7: imul r14, r9
    r14 = t318;

    // 0x180a364bb: xor r8, r14
    r8 = t319;

    // 0x180a364c8: xor r9, r8
    r9 = t320;

    // 0x180a364d5: mov r10, r13
    r10 = v8822;

    // 0x180a364d8: xor r10, r8
    r10 = t321;

    // 0x180a364db: imul r10, r8
    r10 = t322;

    // 0x180a364df: mov rcx, r10
    rcx = v8963;

    // 0x180a364e2: shr rcx, 0x3c
    rcx = t323;

    // 0x180a364e6: mov r11, r10
    r11 = v8963;

    // 0x180a364e9: shr r11, 0x20
    r11 = t324;

    // 0x180a364ed: shr r11, cl
    r11 = t325;

    // 0x180a364f0: xor r11, r10
    r11 = t326;

    // 0x180a364f3: imul r11, r8
    r11 = t327;

    // 0x180a364f7: xor r11, r14
    r11 = t328;

    // 0x180a36504: xor rcx, r11
    rcx = t329;

    // 0x180a3650a: or rcx, r9
    rcx = t330;

    // 0x180a3650d: sete r8b
    r8 = t331;

    // 0x180a3651b: mov r10, r13
    r10 = v8822;

    // 0x180a3651e: xor r10, r9
    r10 = t332;

    // 0x180a36521: imul r10, r9
    r10 = t333;

    // 0x180a36525: mov rcx, r10
    rcx = v9046;

    // 0x180a36528: shr rcx, 0x3c
    rcx = t334;

    // 0x180a3652c: mov r11, r10
    r11 = v9046;

    // 0x180a3652f: shr r11, 0x20
    r11 = t335;

    // 0x180a36533: shr r11, cl
    r11 = t336;

    // 0x180a36536: xor r11, r10
    r11 = t337;

    // 0x180a36539: imul r11, r9
    r11 = t338;

    // 0x180a3653d: xor r11, r14
    r11 = t339;

    // 0x180a3654d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a3655e: sete sil
    rsi = t340;

    // 0x180a36562: and esi, r8d
    rsi = t341;

    // 0x180a36569: imul rdi, rsi
    rdi = t342;

    // 0x180a36570: mov rcx, r15
    rcx = v8724;

    // 0x180a36573: sub rcx, rax
    rcx = t343;

    // 0x180a36576: add rcx, rdx
    rcx = t344;

    // 0x180a36583: add r8, rcx
    r8 = t345;

    // 0x180a36586: add r8, rdi
    r8 = t346;

    // 0x180a36589: mov r10, qword ptr [rbp - 0x20]
    r10 = v8754;

    // 0x180a365a3: mov rsi, rdx
    rsi = v9210;

    // 0x180a365b1: mov rdx, rcx
    rdx = v9225;

    // 0x180a365b7: sub rdx, r8
    rdx = v9229;

    // 0x180a365c7: add r8, rax
    r8 = v9143;

    // 0x180a365ce: add r8, rdi
    r8 = v9255;

    // 0x180a365d1: mov rax, qword ptr [r12]
    rax = v7055;

    // 0x180a365d9: mov rax, qword ptr [r12 + 8]
    rax = v7195;

    // 0x180a365e5: mov rax, qword ptr [r12 + 0x38]
    rax = v7335;

    // 0x180a365ee: mov rax, qword ptr [r12 + 0x78]
    rax = v8012;

    // 0x180a365fa: mov rax, qword ptr [r12 + 0xa0]
    rax = v8174;

    // 0x180a36606: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180a3660e: mov rax, qword ptr [r12 + 0xc8]
    rax = v8248;

    // 0x180a3661d: mov rax, qword ptr [r12 + 0xf0]
    rax = v8295;

    // 0x180a36629: mov rax, qword ptr [r12 + 0x120]
    rax = v8443;

    // 0x180a36638: mov rax, qword ptr [r12 + 0x80]
    rax = v8153;

    // 0x180a36644: mov rax, qword ptr [r12 + 0x198]
    rax = v8517;

    // 0x180a36672: mov rdi, rcx
    rdi = v9431;

    // 0x180a3668c: add rsi, r8
    rsi = v9463;

    // 0x180a366b3: mov r15, r10
    r15 = v9187;

    // 0x180a366b6: add r8, rdi
    r8 = v9506;

    // 0x180a366c8: mov rdx, r9
    rdx = v9409;

    // 0x180a366dc: mov rax, qword ptr [rbp - 0x70]
    rax = v8767;

    // 0x180a366e0: mov rdx, rax
    rdx = v9578;

    // 0x180a366e3: xor rdx, rdi
    rdx = t347;

    // 0x180a366e6: imul rdx, rdi
    rdx = t348;

    // 0x180a366ea: mov rcx, rdx
    rcx = v9589;

    // 0x180a366ed: shr rcx, 0x3c
    rcx = t349;

    // 0x180a366f1: mov r8, rdx
    r8 = v9589;

    // 0x180a366f4: shr r8, 0x20
    r8 = t350;

    // 0x180a366f8: shr r8, cl
    r8 = t351;

    // 0x180a366fb: xor r8, rdx
    r8 = t352;

    // 0x180a36708: mov r10, rax
    r10 = v9578;

    // 0x180a3670b: xor r10, r9
    r10 = t353;

    // 0x180a3670e: imul r10, r9
    r10 = t354;

    // 0x180a36712: mov rcx, r10
    rcx = v9636;

    // 0x180a36715: shr rcx, 0x3c
    rcx = t355;

    // 0x180a36719: mov rdx, r10
    rdx = v9636;

    // 0x180a3671c: shr rdx, 0x20
    rdx = t356;

    // 0x180a36720: shr rdx, cl
    rdx = t357;

    // 0x180a36723: imul r8, rdi
    r8 = t358;

    // 0x180a36727: xor rdx, r10
    rdx = t359;

    // 0x180a3672a: imul rdx, r9
    rdx = t360;

    // 0x180a3672e: xor r8, rdx
    r8 = t361;

    // 0x180a3673b: mov r10, rax
    r10 = v9578;

    // 0x180a3673e: xor r10, r9
    r10 = t362;

    // 0x180a36741: imul r10, r9
    r10 = t363;

    // 0x180a36745: mov rcx, r10
    rcx = v9698;

    // 0x180a36748: shr rcx, 0x3c
    rcx = t364;

    // 0x180a3674c: mov r11, r10
    r11 = v9698;

    // 0x180a3674f: shr r11, 0x20
    r11 = t365;

    // 0x180a36753: shr r11, cl
    r11 = t366;

    // 0x180a36760: add rdi, r8
    rdi = t367;

    // 0x180a36763: xor r11, r10
    r11 = t368;

    // 0x180a36766: imul r11, r9
    r11 = t369;

    // 0x180a3676a: xor r11, rdx
    r11 = t370;

    // 0x180a36777: xor r9, r11
    r9 = t371;

    // 0x180a36784: mov r10, rax
    r10 = v9578;

    // 0x180a36787: xor r10, r8
    r10 = t372;

    // 0x180a3678a: imul r10, r8
    r10 = t373;

    // 0x180a3678e: mov rcx, r10
    rcx = v9775;

    // 0x180a36791: shr rcx, 0x3c
    rcx = t374;

    // 0x180a36795: mov r11, r10
    r11 = v9775;

    // 0x180a36798: shr r11, 0x20
    r11 = t375;

    // 0x180a3679c: shr r11, cl
    r11 = t376;

    // 0x180a3679f: xor r11, r10
    r11 = t377;

    // 0x180a367a2: imul r11, r8
    r11 = t378;

    // 0x180a367a6: xor r11, rdx
    r11 = t379;

    // 0x180a367b3: xor rcx, r11
    rcx = t380;

    // 0x180a367ec: mov r10, r11
    r10 = v9833;

    // 0x180a367ef: mov r15, r11
    r15 = v9833;

    // 0x180a367f9: mov r8, qword ptr [rbp - 0x28]
    r8 = v9327;

    // 0x180a36815: imul r11, r8
    r11 = t381;

    // 0x180a3682e: add r11, r10
    r11 = v9950;

    // 0x180a36848: or rcx, r9
    rcx = t382;

    // 0x180a3684b: sete r8b
    r8 = t383;

    // 0x180a36859: xor rax, r9
    rax = t384;

    // 0x180a3685c: imul rax, r9
    rax = t385;

    // 0x180a36860: mov rcx, rax
    rcx = v10051;

    // 0x180a36863: shr rcx, 0x3c
    rcx = t386;

    // 0x180a36867: mov r11, rax
    r11 = v10051;

    // 0x180a3686a: shr r11, 0x20
    r11 = t387;

    // 0x180a3686e: shr r11, cl
    r11 = t388;

    // 0x180a3687b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9558;

    // 0x180a36883: xor r11, rax
    r11 = t389;

    // 0x180a36886: imul r11, r9
    r11 = t390;

    // 0x180a3688a: xor r11, rdx
    r11 = t391;

    // 0x180a3689c: sete al
    rax = t392;

    // 0x180a368a9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9409;

    // 0x180a368ad: mov r10, rsi
    r10 = v10134;

    // 0x180a368b0: xor r10, r9
    r10 = v10132;

    // 0x180a368b7: mov rcx, r10
    rcx = v10145;

    // 0x180a368be: mov rdx, r10
    rdx = v10145;

    // 0x180a368c8: and eax, r8d
    rax = t393;

    // 0x180a368cb: imul rax, rdi
    rax = t394;

    // 0x180a368e0: mov r8, rsi
    r8 = v10134;

    // 0x180a368e3: mov rbx, rsi
    rbx = v10134;

    // 0x180a368e6: xor r8, rdi
    r8 = v10197;

    // 0x180a368ed: mov rcx, r8
    rcx = v10210;

    // 0x180a368f4: mov r10, r8
    r10 = v10210;

    // 0x180a3690f: sub r9, rax
    r9 = t395;

    // 0x180a36912: add r9, 0x1a0d7
    r9 = t396;

    // 0x180a3693d: mov r10, rsi
    r10 = v10134;

    // 0x180a36940: xor r10, r8
    r10 = v10298;

    // 0x180a36947: mov rcx, r10
    rcx = v10309;

    // 0x180a3694e: mov r11, r10
    r11 = v10309;

    // 0x180a3695f: mov r15, qword ptr [rbp - 0x20]
    r15 = v8754;

    // 0x180a36987: mov r11, rsi
    r11 = v10134;

    // 0x180a3698a: xor r11, r10
    r11 = v10384;

    // 0x180a36991: mov rcx, r11
    rcx = v10395;

    // 0x180a3699c: mov r12, r11
    r12 = v10395;

    // 0x180a369c8: mov r11, rcx
    r11 = v10467;

    // 0x180a369d5: mov r10, rsi
    r10 = v10134;

    // 0x180a369d8: xor r10, r8
    r10 = v10476;

    // 0x180a369df: mov rcx, r10
    rcx = v10487;

    // 0x180a369e6: mov rsi, r10
    rsi = v10487;

    // 0x180a36a0b: add r9, rax
    r9 = v10182;

    // 0x180a36a0e: mov rax, rsi
    rax = v10545;

    // 0x180a36a11: sub rax, r9
    rax = t397;

    // 0x180a36a1e: add rsi, rax
    rsi = t398;

    // 0x180a36a2b: xor r13, rax
    r13 = t399;

    // 0x180a36a2e: imul r13, rax
    r13 = t400;

    // 0x180a36a32: mov rcx, r13
    rcx = v10600;

    // 0x180a36a35: shr rcx, 0x3c
    rcx = t401;

    // 0x180a36a39: mov rdx, r13
    rdx = v10600;

    // 0x180a36a3c: shr rdx, 0x20
    rdx = t402;

    // 0x180a36a40: shr rdx, cl
    rdx = t403;

    // 0x180a36a43: xor rdx, r13
    rdx = t404;

    // 0x180a36a46: imul rdx, rax
    rdx = t405;

    // 0x180a36a4a: xor rdx, r14
    rdx = t406;

    // 0x180a36a58: add rsi, r9
    rsi = v10563;

    // 0x180a36a5b: sub rdx, rsi
    rdx = t407;

    // 0x180a36a5e: mov r14, rsi
    r14 = v10662;

    // 0x180a36a72: mov rdi, rbx
    rdi = v10201;

    // 0x180a36a75: xor rdi, rsi
    rdi = v10691;

    // 0x180a36a7c: mov rcx, rdi
    rcx = v10702;

    // 0x180a36a83: mov rax, rdi
    rax = v10702;

    // 0x180a36a97: add rcx, rdx
    rcx = t408;

    // 0x180a36a9a: mov r8, rcx
    r8 = v10733;

    // 0x180a36aae: mov rsi, rbx
    rsi = v10201;

    // 0x180a36ab1: xor rsi, rdx
    rsi = v10754;

    // 0x180a36ab8: mov rcx, rsi
    rcx = v10765;

    // 0x180a36abf: mov rdi, rsi
    rdi = v10765;

    // 0x180a36ad0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9121;

    // 0x180a36ad4: mov r9, r15
    r9 = v10349;

    // 0x180a36ae2: mov r15, r8
    r15 = v10827;

    // 0x180a36b0b: mov rdi, rbx
    rdi = v10201;

    // 0x180a36b0e: xor rdi, rsi
    rdi = v10870;

    // 0x180a36b15: mov rcx, rdi
    rcx = v10881;

    // 0x180a36b1c: mov r8, rdi
    r8 = v10881;

    // 0x180a36b50: mov r8, rbx
    r8 = v10201;

    // 0x180a36b53: xor r8, rdi
    r8 = v10954;

    // 0x180a36b5a: mov rcx, r8
    rcx = v10965;

    // 0x180a36b61: mov r11, r8
    r11 = v10965;

    // 0x180a36b8c: mov r8, rcx
    r8 = v11026;

    // 0x180a36b99: mov rdi, rbx
    rdi = v10201;

    // 0x180a36b9c: xor rdi, rsi
    rdi = v11035;

    // 0x180a36ba3: mov rcx, rdi
    rcx = v11046;

    // 0x180a36baa: mov r10, rdi
    r10 = v11046;

    // 0x180a36bc8: lea r12, [r14 + r15]
    r12 = v10678;

    // 0x180a36bcc: mov rax, r10
    rax = v11104;

    // 0x180a36bcf: sub rax, r12
    rax = t409;

    // 0x180a36bdc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9355;

    // 0x180a36be0: mov rbx, rdi
    rbx = v11125;

    // 0x180a36be3: xor rbx, rsi
    rbx = t410;

    // 0x180a36be6: imul rbx, rsi
    rbx = t411;

    // 0x180a36bea: mov rcx, rbx
    rcx = v11136;

    // 0x180a36bed: shr rcx, 0x3c
    rcx = t412;

    // 0x180a36bf1: mov rdx, rbx
    rdx = v11136;

    // 0x180a36bf4: shr rdx, 0x20
    rdx = t413;

    // 0x180a36bf8: shr rdx, cl
    rdx = t414;

    // 0x180a36c05: add r9, rax
    r9 = t415;

    // 0x180a36c08: xor rdx, rbx
    rdx = t416;

    // 0x180a36c0b: imul rdx, rsi
    rdx = t417;

    // 0x180a36c0f: mov rsi, rdi
    rsi = v11125;

    // 0x180a36c12: mov rax, rdi
    rax = v11125;

    // 0x180a36c1f: xor rsi, rbx
    rsi = t418;

    // 0x180a36c22: imul rsi, rbx
    rsi = t419;

    // 0x180a36c26: mov rcx, rsi
    rcx = v11199;

    // 0x180a36c29: shr rcx, 0x3c
    rcx = t420;

    // 0x180a36c2d: mov rdi, rsi
    rdi = v11199;

    // 0x180a36c30: shr rdi, 0x20
    rdi = t421;

    // 0x180a36c34: shr rdi, cl
    rdi = t422;

    // 0x180a36c37: xor rdi, rsi
    rdi = t423;

    // 0x180a36c3a: imul rdi, rbx
    rdi = t424;

    // 0x180a36c3e: xor rdx, rdi
    rdx = t425;

    // 0x180a36c4b: xor rsi, rdx
    rsi = t426;

    // 0x180a36c4e: mov rdx, rax
    rdx = v11188;

    // 0x180a36c51: mov r13, rax
    r13 = v11188;

    // 0x180a36c5e: xor rdx, rbx
    rdx = t427;

    // 0x180a36c61: imul rdx, rbx
    rdx = t428;

    // 0x180a36c65: mov rcx, rdx
    rcx = v11268;

    // 0x180a36c68: shr rcx, 0x3c
    rcx = t429;

    // 0x180a36c6c: mov r14, rdx
    r14 = v11268;

    // 0x180a36c6f: shr r14, 0x20
    r14 = t430;

    // 0x180a36c73: shr r14, cl
    r14 = t431;

    // 0x180a36c76: xor r14, rdx
    r14 = t432;

    // 0x180a36c79: imul r14, rbx
    r14 = t433;

    // 0x180a36c7d: xor r14, rdi
    r14 = t434;

    // 0x180a36c8a: xor rcx, r14
    rcx = t435;

    // 0x180a36c91: mov rax, qword ptr [rbp - 0x68]
    rax = v8726;

    // 0x180a36c97: mov r15, qword ptr [rbp - 0x38]
    r15 = v9210;

    // 0x180a36c9e: add r12, r9
    r12 = v11111;

    // 0x180a36cab: sub rdx, r12
    rdx = t436;

    // 0x180a36cb9: or rcx, rsi
    rcx = t437;

    // 0x180a36cbc: sete bl
    rbx = t438;

    // 0x180a36cbf: mov rax, r13
    rax = v11257;

    // 0x180a36cc2: mov r8, r13
    r8 = v11257;

    // 0x180a36ccf: xor rax, r14
    rax = t439;

    // 0x180a36cd2: imul rax, r14
    rax = t440;

    // 0x180a36cd6: mov rcx, rax
    rcx = v11398;

    // 0x180a36cd9: shr rcx, 0x3c
    rcx = t441;

    // 0x180a36cdd: mov rsi, rax
    rsi = v11398;

    // 0x180a36ce0: shr rsi, 0x20
    rsi = t442;

    // 0x180a36ce4: shr rsi, cl
    rsi = t443;

    // 0x180a36cf1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9520;

    // 0x180a36d03: xor rsi, rax
    rsi = t444;

    // 0x180a36d06: imul rsi, r14
    rsi = t445;

    // 0x180a36d0a: xor rsi, rdi
    rsi = t446;

    // 0x180a36d1d: sete r14b
    r14 = t447;

    // 0x180a36d31: xor r8, rsi
    r8 = t448;

    // 0x180a36d34: imul r8, rsi
    r8 = t449;

    // 0x180a36d38: mov rcx, r8
    rcx = v11499;

    // 0x180a36d3b: shr rcx, 0x3c
    rcx = t450;

    // 0x180a36d3f: mov rbx, r8
    rbx = v11499;

    // 0x180a36d42: shr rbx, 0x20
    rbx = t451;

    // 0x180a36d46: shr rbx, cl
    rbx = t452;

    // 0x180a36d49: xor rbx, r8
    rbx = t453;

    // 0x180a36d4c: imul rbx, rsi
    rbx = t454;

    // 0x180a36d50: xor rbx, rdi
    rbx = t455;

    // 0x180a36d53: sub rbx, qword ptr [rbp - 0x88]
    rbx = t456;

    // 0x180a36d5a: sub rbx, qword ptr [rbp - 0x90]
    rbx = v11546;

    // 0x180a36d61: sub rbx, r9
    rbx = v11554;

    // 0x180a36d64: sub rbx, rdx
    rbx = v11562;

    // 0x180a36d71: add rax, rbx
    rax = t457;

    // 0x180a36d74: mov r9, qword ptr [rbp - 0x60]
    r9 = v9275;

    // 0x180a36d78: add r12, r9
    r12 = t458;

    // 0x180a36d7b: add r12, rdx
    r12 = v11590;

    // 0x180a36d82: add r12, rax
    r12 = v11598;

    // 0x180a36d85: mov r11, r12
    r11 = v11610;

    // 0x180a36d88: mov r15, qword ptr [rbp - 0x10]
    r15 = v9409;

    // 0x180a36d8c: mov rax, r15
    rax = v11620;

    // 0x180a36d8f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9288;

    // 0x180a36d96: or rax, r12
    rax = v11624;

    // 0x180a36d99: lea rcx, [r15 + r12]
    rcx = v11624;

    // 0x180a36d9d: mov r13, r15
    r13 = v11620;

    // 0x180a36da0: mov rdx, rcx
    rdx = v11633;

    // 0x180a36db0: mov rsi, r12
    rsi = v11624;

    // 0x180a36db3: and rsi, rax
    rsi = t459;

    // 0x180a36db6: and rdx, rax
    rdx = t460;

    // 0x180a36dbd: mov rdi, r12
    rdi = v11624;

    // 0x180a36dc0: shr rdi, 0x26
    rdi = t461;

    // 0x180a36dc7: or ebx, edi
    rbx = t462;

    // 0x180a36dcc: adc r13d, edi
    r13 = t463;

    // 0x180a36dd5: sbb r13d, ebx
    r13 = t464;

    // 0x180a36dd8: shl r13, 0x26
    r13 = t465;

    // 0x180a36ddc: or r13, rcx
    r13 = v11732;

    // 0x180a36de9: add r8, r9
    r8 = t466;

    // 0x180a36dec: add r8, qword ptr [rbp - 0xa0]
    r8 = t467;

    // 0x180a36df3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10809;

    // 0x180a36dfb: add r10, r9
    r10 = t468;

    // 0x180a36dfe: sub r10, r8
    r10 = v11770;

    // 0x180a36e0b: add rax, r10
    rax = t469;

    // 0x180a36e0e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11075;

    // 0x180a36e1d: or rdx, rcx
    rdx = v11764;

    // 0x180a36e2a: add rax, r11
    rax = t470;

    // 0x180a36e2d: add rax, 0x35898
    rax = t471;

    // 0x180a36e37: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8687;

    // 0x180a36e3e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8724;

    // 0x180a36e42: mov r10, rsi
    r10 = v11862;

    // 0x180a36e45: and rsi, r12
    rsi = t472;

    // 0x180a36e48: mov rax, r12
    rax = v11624;

    // 0x180a36e4b: sub rax, r13
    rax = t473;

    // 0x180a36e4e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9833;

    // 0x180a36e55: mov r9, r15
    r9 = v11883;

    // 0x180a36e58: mov r12, qword ptr [rbp - 0x20]
    r12 = v11359;

    // 0x180a36e5c: or r9, r12
    r9 = v11887;

    // 0x180a36e5f: or r9, r14
    r9 = v11483;

    // 0x180a36e62: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v10516;

    // 0x180a36e69: or r9, rbx
    r9 = v11903;

    // 0x180a36e6c: or r9, rdx
    r9 = v11813;

    // 0x180a36e73: add rax, r13
    rax = v11739;

    // 0x180a36e84: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8726;

    // 0x180a36e8b: mov r11, qword ptr [rbp - 0xf8]
    r11 = v9368;

    // 0x180a36e92: sub rax, r11
    rax = t474;

    // 0x180a36e9f: add rcx, rax
    rcx = t475;

    // 0x180a36ea6: mov rax, qword ptr [rbp - 0x48]
    rax = v9301;

    // 0x180a36eaa: sub rax, r11
    rax = t476;

    // 0x180a36ead: add r11, rcx
    r11 = v11953;

    // 0x180a36eb4: sub rax, rcx
    rax = v11979;

    // 0x180a36ebb: or r14, r12
    r14 = v11887;

    // 0x180a36ebe: add rsi, qword ptr [rbp - 0xd0]
    rsi = t477;

    // 0x180a36ec5: mov rcx, rdi
    rcx = v11944;

    // 0x180a36ece: shr r10, cl
    r10 = t478;

    // 0x180a36edb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9409;

    // 0x180a36edf: mov r11, rdi
    r11 = v12066;

    // 0x180a36ee2: xor r11, rax
    r11 = v12064;

    // 0x180a36ee9: mov rcx, r11
    rcx = v12077;

    // 0x180a36ef0: mov r12, r11
    r12 = v12077;

    // 0x180a36f0b: xor rdi, r11
    rdi = v12117;

    // 0x180a36f12: mov rcx, rdi
    rcx = v12126;

    // 0x180a36f19: mov r12, rdi
    r12 = v12126;

    // 0x180a36f35: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9327;

    // 0x180a36f39: mov rax, rdi
    rax = v12188;

    // 0x180a36f3c: and rax, 0xffffffffffffff00
    rax = t479;

    // 0x180a36f46: or rcx, rax
    rcx = t480;

    // 0x180a36f53: imul r11, rcx
    r11 = t481;

    // 0x180a36f57: add r11, qword ptr [rbp - 0xd8]
    r11 = t482;

    // 0x180a36f6b: mov rax, rdi
    rax = v12188;

    // 0x180a36f6e: imul rcx, rdi
    rcx = t483;

    // 0x180a36f84: imul rax, rcx
    rax = t484;

    // 0x180a36f88: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9956;

    // 0x180a36f8f: sub rdi, r11
    rdi = v12258;

    // 0x180a36f92: add rdi, rax
    rdi = v12254;

    // 0x180a36f95: sub r10, r13
    r10 = t485;

    // 0x180a36f98: mov rax, r15
    rax = v11883;

    // 0x180a36fc9: add r15, rax
    r15 = v12306;

    // 0x180a36fd4: sub rax, r15
    rax = v12302;

    // 0x180a36fe1: add r15, rax
    r15 = v12339;

    // 0x180a36fe8: sub rax, r15
    rax = v12331;

    // 0x180a36feb: mov r12, rax
    r12 = v12353;

    // 0x180a36ff8: add rax, r12
    rax = v12363;

    // 0x180a36fff: mov r12, qword ptr [rbp - 0x30]
    r12 = t486;

    // 0x180a37003: sub r12, rdi
    r12 = v12377;

    // 0x180a37006: sub r12, r11
    r12 = v12379;

    // 0x180a37015: or r14, rbx
    r14 = v11903;

    // 0x180a37018: or r14, rdx
    r14 = v11813;

    // 0x180a3701b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12006;

    // 0x180a37023: add rdx, qword ptr [rbp - 0x40]
    rdx = v11987;

    // 0x180a37027: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8687;

    // 0x180a3702f: mov r12, qword ptr [rbp - 0x100]
    r12 = v9314;

    // 0x180a37036: sub r12, r13
    r12 = t487;

    // 0x180a37039: sub r12, r10
    r12 = v12457;

    // 0x180a37040: add r12, r10
    r12 = v12286;

    // 0x180a37043: add r12, r13
    r12 = v11739;

    // 0x180a3704a: mov r12, rbx
    r12 = v12442;

    // 0x180a3704d: mov rdx, qword ptr [rbp - 0x78]
    rdx = t488;

    // 0x180a37051: sub rdx, rsi
    rdx = v12506;

    // 0x180a37058: mov r10, rdx
    r10 = v12516;

    // 0x180a3705b: add rsi, qword ptr [rbp - 0xf0]
    rsi = v9842;

    // 0x180a3706f: add rdx, r10
    rdx = v12532;

    // 0x180a37079: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9926;

    // 0x180a3708e: add rdx, qword ptr [rbp - 0x10]
    rdx = v12233;

    // 0x180a37092: add r11, rdx
    r11 = v12567;

    // 0x180a37095: add r11, rdi
    r11 = v12575;

    // 0x180a37098: add r11, qword ptr [rbp - 0x30]
    r11 = v12583;

    // 0x180a370a3: mov edx, dword ptr [rbp - 0x50]
    rdx = t489;

    // 0x180a370a6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9342;

    // 0x180a370ad: sub rsi, rdx
    rsi = t490;

    // 0x180a370b4: add rsi, rdx
    rsi = v12611;

    // 0x180a370be: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8767;

    // 0x180a370c2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9558;

    // 0x180a370c6: sub rdx, rsi
    rdx = v12646;

    // 0x180a370cd: add rdx, rsi
    rdx = v12648;

    // 0x180a370e1: add rdx, r8
    rdx = v12681;

    // 0x180a370e4: add rdx, qword ptr [rbp - 0x38]
    rdx = v12683;

    // 0x180a370f9: add rdx, qword ptr [rbp - 0x60]
    rdx = t491;

    // 0x180a370fd: add rdx, qword ptr [rbp - 0xc8]
    rdx = t492;

    // 0x180a3710b: add rcx, qword ptr [rbp - 0x110]
    rcx = v9103;

    // 0x180a37112: add rcx, qword ptr [rbp - 0x28]
    rcx = v12739;

    // 0x180a37116: add rcx, r15
    rcx = v12747;

    // 0x180a37119: add rcx, rax
    rcx = v12755;

    // 0x180a37129: add rax, qword ptr [rbp - 0x18]
    rax = t493;

    // 0x180a37134: pop rbp
    rbp = v8697;

    // 0x1803ee099: mov rsp, r12
    rsp = v12504;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11923;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12434;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12485;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12540;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12591;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8229;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12627;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8295;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8390;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8443;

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
    rax = v12662;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v12821;

    // 0x1801ddae2: mov r14, rdx
    r14 = v12831;

    // 0x1801ddae5: mov rax, rcx
    rax = v12829;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t494;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v10082;

    // 0x1801ddb01: imul r8, rdx
    r8 = t495;

    // 0x1801ddb05: mov rdi, r8
    rdi = v13009;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t496;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v13009;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t497;

    // 0x1801ddb13: shr rdi, cl
    rdi = t498;

    // 0x1801ddb16: xor rdi, r8
    rdi = t499;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t500;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t501;

    // 0x1801ddb24: or rsi, rax
    rsi = v13001;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t502;

    // 0x1801ddb42: imul rax, rdi
    rax = t503;

    // 0x1801ddb50: xor rcx, r15
    rcx = t504;

    // 0x1801ddb53: xor rcx, rax
    rcx = t505;

    // 0x1801ddb60: imul rax, rdi
    rax = t506;

    // 0x1801ddb6b: sub r8, rax
    r8 = t507;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v13084;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t515;
    *(uint8_t*)0x7fff001fee7e = t516;
    *(uint8_t*)0x7fff001fee7d = t517;
    *(uint8_t*)0x7fff001fee7c = t518;
    *(uint8_t*)0x7fff001fee7b = t519;
    *(uint8_t*)0x7fff001fee7a = t520;
    *(uint8_t*)0x7fff001fee79 = t521;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t536;
    *(uint8_t*)0x7fff001feec6 = t537;
    *(uint8_t*)0x7fff001feec5 = t538;
    *(uint8_t*)0x7fff001feec4 = t539;
    *(uint8_t*)0x7fff001feec3 = t540;
    *(uint8_t*)0x7fff001feec2 = t541;
    *(uint8_t*)0x7fff001feec1 = t542;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t543;
    *(uint8_t*)0x7fff001feee6 = t544;
    *(uint8_t*)0x7fff001feee5 = t545;
    *(uint8_t*)0x7fff001feee4 = t546;
    *(uint8_t*)0x7fff001feee3 = t547;
    *(uint8_t*)0x7fff001feee2 = t548;
    *(uint8_t*)0x7fff001feee1 = t549;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t550;
    *(uint8_t*)0x7fff001feefe = t551;
    *(uint8_t*)0x7fff001feefd = t552;
    *(uint8_t*)0x7fff001feefc = t553;
    *(uint8_t*)0x7fff001feefb = t554;
    *(uint8_t*)0x7fff001feefa = t555;
    *(uint8_t*)0x7fff001feef9 = t556;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t557;
    *(uint8_t*)0x7fff001fef0e = t558;
    *(uint8_t*)0x7fff001fef0d = t559;
    *(uint8_t*)0x7fff001fef0c = t560;
    *(uint8_t*)0x7fff001fef0b = t561;
    *(uint8_t*)0x7fff001fef0a = t562;
    *(uint8_t*)0x7fff001fef09 = t563;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t578;
    *(uint8_t*)0x7fff001fef7e = t579;
    *(uint8_t*)0x7fff001fef7d = t580;
    *(uint8_t*)0x7fff001fef7c = t581;
    *(uint8_t*)0x7fff001fef7b = t582;
    *(uint8_t*)0x7fff001fef7a = t583;
    *(uint8_t*)0x7fff001fef79 = t584;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t585;
    *(uint8_t*)0x7fff001fefbe = t586;
    *(uint8_t*)0x7fff001fefbd = t587;
    *(uint8_t*)0x7fff001fefbc = t588;
    *(uint8_t*)0x7fff001fefbb = t589;
    *(uint8_t*)0x7fff001fefba = t590;
    *(uint8_t*)0x7fff001fefb9 = t591;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803beda1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180920fee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180920fff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816e5620: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816e562f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1816e567d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x52b1292b60bd1230;

    // 0x1816e5690: cmp r13, r9
    *(bytes<0>*)<sym> = 0x71194665bd923712;

    // 0x1816e569e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t592;
    *(uint8_t*)0x7fff001fee1e = t593;
    *(uint8_t*)0x7fff001fee1d = t594;
    *(uint8_t*)0x7fff001fee1c = t595;
    *(uint8_t*)0x7fff001fee1b = t596;
    *(uint8_t*)0x7fff001fee1a = t597;
    *(uint8_t*)0x7fff001fee19 = t598;
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x1816e56ae: cmp r13, r9
    *(bytes<0>*)<sym> = 0x71194665bd923711;

    // 0x1816e56b4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2920;

    // 0x1816e56d0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t599;
    *(uint8_t*)0x7fff001fedb6 = t600;
    *(uint8_t*)0x7fff001fedb5 = t601;
    *(uint8_t*)0x7fff001fedb4 = t602;
    *(uint8_t*)0x7fff001fedb3 = t603;
    *(uint8_t*)0x7fff001fedb2 = t604;
    *(uint8_t*)0x7fff001fedb1 = t605;
    *(uint64_t*)0x7fff001fedb0 = v2962;

    // 0x1816e56d9: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x1816e56e5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t606;
    *(uint8_t*)0x7fff001fede6 = t607;
    *(uint8_t*)0x7fff001fede5 = t608;
    *(uint8_t*)0x7fff001fede4 = t609;
    *(uint8_t*)0x7fff001fede3 = t610;
    *(uint8_t*)0x7fff001fede2 = t611;
    *(uint8_t*)0x7fff001fede1 = t612;
    *(uint64_t*)0x7fff001fede0 = v2988;

    // 0x1816e56f1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t613;
    *(uint8_t*)0x7fff001fed1e = t614;
    *(uint8_t*)0x7fff001fed1d = t615;
    *(uint8_t*)0x7fff001fed1c = t616;
    *(uint8_t*)0x7fff001fed1b = t617;
    *(uint8_t*)0x7fff001fed1a = t618;
    *(uint8_t*)0x7fff001fed19 = t619;
    *(uint64_t*)0x7fff001fed18 = v3001;

    // 0x1816e5708: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t620;
    *(uint8_t*)0x7fff001fed5e = t621;
    *(uint8_t*)0x7fff001fed5d = t622;
    *(uint8_t*)0x7fff001fed5c = t623;
    *(uint8_t*)0x7fff001fed5b = t624;
    *(uint8_t*)0x7fff001fed5a = t625;
    *(uint8_t*)0x7fff001fed59 = t626;
    *(uint64_t*)0x7fff001fed58 = v3016;

    // 0x1816e5717: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t627;
    *(uint8_t*)0x7fff001fedee = t628;
    *(uint8_t*)0x7fff001feded = t629;
    *(uint8_t*)0x7fff001fedec = t630;
    *(uint8_t*)0x7fff001fedeb = t631;
    *(uint8_t*)0x7fff001fedea = t632;
    *(uint8_t*)0x7fff001fede9 = t633;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x1816e5723: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t634;
    *(uint8_t*)0x7fff001fed66 = t635;
    *(uint8_t*)0x7fff001fed65 = t636;
    *(uint8_t*)0x7fff001fed64 = t637;
    *(uint8_t*)0x7fff001fed63 = t638;
    *(uint8_t*)0x7fff001fed62 = t639;
    *(uint8_t*)0x7fff001fed61 = t640;
    *(uint64_t*)0x7fff001fed60 = v3042;

    // 0x1816e573a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t641;
    *(uint8_t*)0x7fff001fed26 = t642;
    *(uint8_t*)0x7fff001fed25 = t643;
    *(uint8_t*)0x7fff001fed24 = t644;
    *(uint8_t*)0x7fff001fed23 = t645;
    *(uint8_t*)0x7fff001fed22 = t646;
    *(uint8_t*)0x7fff001fed21 = t647;
    *(uint64_t*)0x7fff001fed20 = v3057;

    // 0x1816e5749: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3070;

    // 0x1816e575a: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fee07 = t648;
    *(uint8_t*)0x7fff001fee06 = t649;
    *(uint8_t*)0x7fff001fee05 = t650;
    *(uint8_t*)0x7fff001fee04 = t651;
    *(uint8_t*)0x7fff001fee03 = t652;
    *(uint8_t*)0x7fff001fee02 = t653;
    *(uint8_t*)0x7fff001fee01 = t654;
    *(uint64_t*)0x7fff001fee00 = v3014;

    // 0x1816e5795: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fee07 = t620;
    *(uint8_t*)0x7fff001fee06 = t621;
    *(uint8_t*)0x7fff001fee05 = t622;
    *(uint8_t*)0x7fff001fee04 = t623;
    *(uint8_t*)0x7fff001fee03 = t624;
    *(uint8_t*)0x7fff001fee02 = t625;
    *(uint8_t*)0x7fff001fee01 = t626;
    *(uint64_t*)0x7fff001fee00 = v3016;

    // 0x1816e57a9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3105;

    // 0x1816e57c1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2944;

    // 0x1816e57d5: mov qword ptr [r8 + rdi], r14
    *(uint64_t*)0x7fff001fee00 = v3055;

    // 0x1816e5810: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fee07 = t641;
    *(uint8_t*)0x7fff001fee06 = t642;
    *(uint8_t*)0x7fff001fee05 = t643;
    *(uint8_t*)0x7fff001fee04 = t644;
    *(uint8_t*)0x7fff001fee03 = t645;
    *(uint8_t*)0x7fff001fee02 = t646;
    *(uint8_t*)0x7fff001fee01 = t647;
    *(uint64_t*)0x7fff001fee00 = v3057;

    // 0x1816e583e: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2888;

    // 0x1816e5882: cmp r13, r10
    *(bytes<0>*)<sym> = 0x2be12076b04ccb06;

    // 0x1816e58a9: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x7fff001fee07 = t655;
    *(uint8_t*)0x7fff001fee06 = t656;
    *(uint8_t*)0x7fff001fee05 = t657;
    *(uint8_t*)0x7fff001fee04 = t658;
    *(uint8_t*)0x7fff001fee03 = t659;
    *(uint8_t*)0x7fff001fee02 = t660;
    *(uint8_t*)0x7fff001fee01 = t661;
    *(uint64_t*)0x7fff001fee00 = v3480;

    // 0x1816e5911: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t648;
    *(uint8_t*)0x7fff001fedf6 = t649;
    *(uint8_t*)0x7fff001fedf5 = t650;
    *(uint8_t*)0x7fff001fedf4 = t651;
    *(uint8_t*)0x7fff001fedf3 = t652;
    *(uint8_t*)0x7fff001fedf2 = t653;
    *(uint8_t*)0x7fff001fedf1 = t654;
    *(uint64_t*)0x7fff001fedf0 = v3014;

    // 0x1816e593a: mov qword ptr [r10 + r11], r15
    *(uint8_t*)0x60000000040f = t662;
    *(uint8_t*)0x60000000040e = t663;
    *(uint8_t*)0x60000000040d = t664;
    *(uint8_t*)0x60000000040c = t665;
    *(uint8_t*)0x60000000040b = t666;
    *(uint8_t*)0x60000000040a = t667;
    *(uint8_t*)0x600000000409 = t668;
    *(uint64_t*)0x600000000408 = v3674;

    // 0x1816e59e1: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x600000000407 = t669;
    *(uint8_t*)0x600000000406 = t670;
    *(uint8_t*)0x600000000405 = t671;
    *(uint8_t*)0x600000000404 = t672;
    *(uint8_t*)0x600000000403 = t673;
    *(uint8_t*)0x600000000402 = t674;
    *(uint8_t*)0x600000000401 = t675;
    *(uint64_t*)0x600000000400 = v3870;

    // 0x1816e5a0c: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3915;

    // 0x1816e5a35: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1816e5a42: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t676;
    *(uint8_t*)0x7fff001fee26 = t677;
    *(uint8_t*)0x7fff001fee25 = t678;
    *(uint8_t*)0x7fff001fee24 = t679;
    *(uint8_t*)0x7fff001fee23 = t680;
    *(uint8_t*)0x7fff001fee22 = t681;
    *(uint8_t*)0x7fff001fee21 = t682;
    *(uint64_t*)0x7fff001fee20 = v3968;

    // 0x1816e5a7c: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3549;

    // 0x1816e5ae4: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4194;

    // 0x1816e5b33: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x600000000417 = 0x0;
    *(uint8_t*)0x600000000416 = 0x0;
    *(uint8_t*)0x600000000415 = 0x60;
    *(uint8_t*)0x600000000414 = 0x0;
    *(uint8_t*)0x600000000413 = 0x0;
    *(uint8_t*)0x600000000412 = 0x0;
    *(uint8_t*)0x600000000411 = 0x4;
    *(uint64_t*)0x600000000410 = v4284;

    // 0x1816e5b73: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t683;
    *(uint8_t*)0x7fff001fed6e = t684;
    *(uint8_t*)0x7fff001fed6d = t685;
    *(uint8_t*)0x7fff001fed6c = t686;
    *(uint8_t*)0x7fff001fed6b = t687;
    *(uint8_t*)0x7fff001fed6a = t688;
    *(uint8_t*)0x7fff001fed69 = t689;
    *(uint64_t*)0x7fff001fed68 = v4358;

    // 0x1816e5bb2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t690;
    *(uint8_t*)0x7fff001fedc6 = t691;
    *(uint8_t*)0x7fff001fedc5 = t692;
    *(uint8_t*)0x7fff001fedc4 = t693;
    *(uint8_t*)0x7fff001fedc3 = t694;
    *(uint8_t*)0x7fff001fedc2 = t695;
    *(uint8_t*)0x7fff001fedc1 = t696;
    *(uint64_t*)0x7fff001fedc0 = v4422;

    // 0x1816e5bee: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t697;
    *(uint8_t*)0x7fff001fed76 = t698;
    *(uint8_t*)0x7fff001fed75 = t699;
    *(uint8_t*)0x7fff001fed74 = t700;
    *(uint8_t*)0x7fff001fed73 = t701;
    *(uint8_t*)0x7fff001fed72 = t702;
    *(uint8_t*)0x7fff001fed71 = t703;
    *(uint64_t*)0x7fff001fed70 = v4486;

    // 0x1816e5c2d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t704;
    *(uint8_t*)0x7fff001fed36 = t705;
    *(uint8_t*)0x7fff001fed35 = t706;
    *(uint8_t*)0x7fff001fed34 = t707;
    *(uint8_t*)0x7fff001fed33 = t708;
    *(uint8_t*)0x7fff001fed32 = t709;
    *(uint8_t*)0x7fff001fed31 = t710;
    *(uint64_t*)0x7fff001fed30 = v4550;

    // 0x1816e5c8e: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4091;

    // 0x1816e5cc9: cmp r11, 0xc
    *(bytes<0>*)<sym> = t711;

    // 0x1816e5ccd: adc r10d, 0
    *(bytes<0>*)<sym> = t712;

    // 0x1816e5d34: cmp r15, 8
    *(bytes<0>*)<sym> = t713;

    // 0x1816e5d38: adc r14d, 0
    *(bytes<0>*)<sym> = t714;

    // 0x1816e5d3c: mov ecx, dword ptr [rcx + r10]
    *(bytes<0>*)<sym> = t715;

    // 0x1816e5d40: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t716;
    *(uint8_t*)0x7fff001fed9e = t717;
    *(uint8_t*)0x7fff001fed9d = t718;
    *(uint8_t*)0x7fff001fed9c = t719;
    *(uint8_t*)0x7fff001fed9b = t659;
    *(uint8_t*)0x7fff001fed9a = t660;
    *(uint8_t*)0x7fff001fed99 = t661;
    *(uint64_t*)0x7fff001fed98 = v4871;

    // 0x1816e5d95: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t720;
    *(uint8_t*)0x7fff001fedce = t721;
    *(uint8_t*)0x7fff001fedcd = t722;
    *(uint8_t*)0x7fff001fedcc = t723;
    *(uint8_t*)0x7fff001fedcb = t724;
    *(uint8_t*)0x7fff001fedca = t725;
    *(uint8_t*)0x7fff001fedc9 = t726;
    *(uint64_t*)0x7fff001fedc8 = v5003;

    // 0x1816e5df5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t727;
    *(uint8_t*)0x7fff001fee0e = t728;
    *(uint8_t*)0x7fff001fee0d = t729;
    *(uint8_t*)0x7fff001fee0c = t730;
    *(uint8_t*)0x7fff001fee0b = t731;
    *(uint8_t*)0x7fff001fee0a = t732;
    *(uint8_t*)0x7fff001fee09 = t733;
    *(uint64_t*)0x7fff001fee08 = v5127;

    // 0x1816e5df9: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4282;

    // 0x1816e5e1c: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x2f = t734;
    *(uint8_t*)0x2e = t735;
    *(uint8_t*)0x2d = t736;
    *(uint8_t*)0x2c = t737;
    *(uint8_t*)0x2b = t738;
    *(uint8_t*)0x2a = t739;
    *(uint8_t*)0x29 = t740;
    *(uint64_t*)0x28 = v5182;

    // 0x1816e5efe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t741;
    *(uint8_t*)0x7fff001fed86 = t742;
    *(uint8_t*)0x7fff001fed85 = t743;
    *(uint8_t*)0x7fff001fed84 = t744;
    *(uint8_t*)0x7fff001fed83 = t745;
    *(uint8_t*)0x7fff001fed82 = t746;
    *(uint8_t*)0x7fff001fed81 = t747;
    *(uint64_t*)0x7fff001fed80 = v4811;

    // 0x1816e5f96: cmp r14, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x1816e5fc6: and r15d, r9d
    *(bytes<0>*)<sym> = t749;

    // 0x1816e60b8: cmp r10, rcx
    *(bytes<0>*)<sym> = t750;

    // 0x1816e60c1: movzx esi, r13b
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x1816e60ea: and r10d, esi
    *(bytes<0>*)<sym> = t753;

    // 0x1816e60ed: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t754;
    *(uint8_t*)0x7fff001fee26 = t755;
    *(uint8_t*)0x7fff001fee25 = t756;
    *(uint8_t*)0x7fff001fee24 = t757;
    *(uint8_t*)0x7fff001fee23 = t758;
    *(uint8_t*)0x7fff001fee22 = t759;
    *(uint8_t*)0x7fff001fee21 = t760;
    *(uint64_t*)0x7fff001fee20 = v6012;

    // 0x1816e6106: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t761;
    *(uint8_t*)0x7fff001fedfe = t762;
    *(uint8_t*)0x7fff001fedfd = t763;
    *(uint8_t*)0x7fff001fedfc = t764;
    *(uint8_t*)0x7fff001fedfb = t765;
    *(uint8_t*)0x7fff001fedfa = t766;
    *(uint8_t*)0x7fff001fedf9 = t767;
    *(uint64_t*)0x7fff001fedf8 = v6050;

    // 0x1816e61d2: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t768;
    *(uint8_t*)0x7fff001fed46 = t769;
    *(uint8_t*)0x7fff001fed45 = t770;
    *(uint8_t*)0x7fff001fed44 = t771;
    *(uint8_t*)0x7fff001fed43 = t772;
    *(uint8_t*)0x7fff001fed42 = t773;
    *(uint8_t*)0x7fff001fed41 = t774;
    *(uint64_t*)0x7fff001fed40 = v6280;

    // 0x1816e61dc: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5839;

    // 0x1816e6200: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6337;

    // 0x1816e624f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93cf626a28ed9a19;

    // 0x1816e6287: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6491;

    // 0x1816e62d8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t775;
    *(uint8_t*)0x7fff001fed4e = t776;
    *(uint8_t*)0x7fff001fed4d = t777;
    *(uint8_t*)0x7fff001fed4c = t778;
    *(uint8_t*)0x7fff001fed4b = t779;
    *(uint8_t*)0x7fff001fed4a = t780;
    *(uint8_t*)0x7fff001fed49 = t781;
    *(uint64_t*)0x7fff001fed48 = v6601;

    // 0x1816e637a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6788;

    // 0x1816e63c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc2b401e3d4fc1642;

    // 0x1816e6446: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t782;
    *(uint8_t*)0x7fff001fedd6 = t783;
    *(uint8_t*)0x7fff001fedd5 = t784;
    *(uint8_t*)0x7fff001fedd4 = t785;
    *(uint8_t*)0x7fff001fedd3 = t786;
    *(uint8_t*)0x7fff001fedd2 = t787;
    *(uint8_t*)0x7fff001fedd1 = t788;
    *(uint64_t*)0x7fff001fedd0 = v7055;

    // 0x1816e64a9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7043;

    // 0x1816e64ad: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t789;
    *(uint8_t*)0x7fff001fedc6 = t790;
    *(uint8_t*)0x7fff001fedc5 = t791;
    *(uint8_t*)0x7fff001fedc4 = t792;
    *(uint8_t*)0x7fff001fedc3 = t793;
    *(uint8_t*)0x7fff001fedc2 = t794;
    *(uint8_t*)0x7fff001fedc1 = t795;
    *(uint64_t*)0x7fff001fedc0 = v7160;

    // 0x1816e64bf: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v7055;

    // 0x1816e64c2: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t796;
    *(uint8_t*)0x7fff001fee4e = t797;
    *(uint8_t*)0x7fff001fee4d = t798;
    *(uint8_t*)0x7fff001fee4c = t799;
    *(uint8_t*)0x7fff001fee4b = t800;
    *(uint8_t*)0x7fff001fee4a = t801;
    *(uint8_t*)0x7fff001fee49 = t802;
    *(uint64_t*)0x7fff001fee48 = v7195;

    // 0x1816e6507: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7278;

    // 0x1816e6527: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t803;
    *(uint8_t*)0x7fff001fee7e = t804;
    *(uint8_t*)0x7fff001fee7d = t805;
    *(uint8_t*)0x7fff001fee7c = t806;
    *(uint8_t*)0x7fff001fee7b = t807;
    *(uint8_t*)0x7fff001fee7a = t808;
    *(uint8_t*)0x7fff001fee79 = t809;
    *(uint64_t*)0x7fff001fee78 = v7335;

    // 0x1816e653c: mov esi, eax
    *(bytes<0>*)<sym> = t810;

    // 0x1816e653e: or esi, r15d
    *(bytes<0>*)<sym> = t811;

    // 0x1816e6555: cmp rdi, r10
    *(bytes<0>*)<sym> = t812;

    // 0x1816e655c: add r8d, eax
    *(bytes<0>*)<sym> = t813;

    // 0x1816e6562: cmp rdi, r10
    *(bytes<0>*)<sym> = t814;

    // 0x1816e6565: sbb r8d, esi
    *(bytes<0>*)<sym> = t815;

    // 0x1816e6568: add r8d, r15d
    *(bytes<0>*)<sym> = t816;

    // 0x1816e659a: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7315;

    // 0x1816e65a1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t817;
    *(uint8_t*)0x7fff001fedae = t818;
    *(uint8_t*)0x7fff001fedad = t819;
    *(uint8_t*)0x7fff001fedac = t820;
    *(uint8_t*)0x7fff001fedab = t821;
    *(uint8_t*)0x7fff001fedaa = t822;
    *(uint8_t*)0x7fff001feda9 = t823;
    *(uint64_t*)0x7fff001feda8 = v7530;

    // 0x1816e6617: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t824;
    *(uint8_t*)0x7fff001fedb6 = t825;
    *(uint8_t*)0x7fff001fedb5 = t826;
    *(uint8_t*)0x7fff001fedb4 = t827;
    *(uint8_t*)0x7fff001fedb3 = t828;
    *(uint8_t*)0x7fff001fedb2 = t829;
    *(uint8_t*)0x7fff001fedb1 = t830;
    *(uint64_t*)0x7fff001fedb0 = v7659;

    // 0x1816e663c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t831;
    *(uint8_t*)0x7fff001fede6 = t832;
    *(uint8_t*)0x7fff001fede5 = t833;
    *(uint8_t*)0x7fff001fede4 = t834;
    *(uint8_t*)0x7fff001fede3 = t835;
    *(uint8_t*)0x7fff001fede2 = t836;
    *(uint8_t*)0x7fff001fede1 = t837;
    *(uint64_t*)0x7fff001fede0 = v7702;

    // 0x1816e6646: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t838;
    *(uint8_t*)0x7fff001fedee = t839;
    *(uint8_t*)0x7fff001feded = t840;
    *(uint8_t*)0x7fff001fedec = t841;
    *(uint8_t*)0x7fff001fedeb = t842;
    *(uint8_t*)0x7fff001fedea = t843;
    *(uint8_t*)0x7fff001fede9 = t844;
    *(uint64_t*)0x7fff001fede8 = v7719;

    // 0x1816e6655: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t845;
    *(uint8_t*)0x7fff001fed9e = t846;
    *(uint8_t*)0x7fff001fed9d = t847;
    *(uint8_t*)0x7fff001fed9c = t848;
    *(uint8_t*)0x7fff001fed9b = t849;
    *(uint8_t*)0x7fff001fed9a = t850;
    *(uint8_t*)0x7fff001fed99 = t851;
    *(uint64_t*)0x7fff001fed98 = v7746;

    // 0x1816e6675: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t852;
    *(uint8_t*)0x7fff001fee1e = t853;
    *(uint8_t*)0x7fff001fee1d = t854;
    *(uint8_t*)0x7fff001fee1c = t855;
    *(uint8_t*)0x7fff001fee1b = t856;
    *(uint8_t*)0x7fff001fee1a = t857;
    *(uint8_t*)0x7fff001fee19 = t858;
    *(uint64_t*)0x7fff001fee18 = v7782;

    // 0x1816e667c: mov esi, edx
    *(bytes<0>*)<sym> = t859;

    // 0x1816e667e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t860;
    *(uint8_t*)0x7fff001fedbe = t861;
    *(uint8_t*)0x7fff001fedbd = t862;
    *(uint8_t*)0x7fff001fedbc = t863;
    *(uint8_t*)0x7fff001fedbb = t864;
    *(uint8_t*)0x7fff001fedba = t865;
    *(uint8_t*)0x7fff001fedb9 = t866;
    *(uint64_t*)0x7fff001fedb8 = v7800;

    // 0x1816e668d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t867;
    *(uint8_t*)0x7fff001fee0e = t868;
    *(uint8_t*)0x7fff001fee0d = t869;
    *(uint8_t*)0x7fff001fee0c = t870;
    *(uint8_t*)0x7fff001fee0b = t871;
    *(uint8_t*)0x7fff001fee0a = t872;
    *(uint8_t*)0x7fff001fee09 = t873;
    *(uint64_t*)0x7fff001fee08 = v7823;

    // 0x1816e6708: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t874;
    *(uint8_t*)0x7fff001fedce = t875;
    *(uint8_t*)0x7fff001fedcd = t876;
    *(uint8_t*)0x7fff001fedcc = t877;
    *(uint8_t*)0x7fff001fedcb = t878;
    *(uint8_t*)0x7fff001fedca = t879;
    *(uint8_t*)0x7fff001fedc9 = t880;
    *(uint64_t*)0x7fff001fedc8 = v7938;

    // 0x1816e671b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7971;

    // 0x1816e6723: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7986;

    // 0x1816e673c: mov qword ptr [r9 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t881;
    *(uint8_t*)0x7fff001feebe = t882;
    *(uint8_t*)0x7fff001feebd = t883;
    *(uint8_t*)0x7fff001feebc = t884;
    *(uint8_t*)0x7fff001feebb = t885;
    *(uint8_t*)0x7fff001feeba = t886;
    *(uint8_t*)0x7fff001feeb9 = t887;
    *(uint64_t*)0x7fff001feeb8 = v8012;

    // 0x1816e67b6: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t888;
    *(uint8_t*)0x7fff001feec6 = t889;
    *(uint8_t*)0x7fff001feec5 = t890;
    *(uint8_t*)0x7fff001feec4 = t891;
    *(uint8_t*)0x7fff001feec3 = t892;
    *(uint8_t*)0x7fff001feec2 = t893;
    *(uint8_t*)0x7fff001feec1 = t894;
    *(uint64_t*)0x7fff001feec0 = v8153;

    // 0x1816e67c1: mov qword ptr [r9 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t895;
    *(uint8_t*)0x7fff001feee6 = t896;
    *(uint8_t*)0x7fff001feee5 = t897;
    *(uint8_t*)0x7fff001feee4 = t898;
    *(uint8_t*)0x7fff001feee3 = t899;
    *(uint8_t*)0x7fff001feee2 = t900;
    *(uint8_t*)0x7fff001feee1 = t901;
    *(uint64_t*)0x7fff001feee0 = v8174;

    // 0x1816e67ee: mov qword ptr [r9 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t902;
    *(uint8_t*)0x7fff001feefe = t903;
    *(uint8_t*)0x7fff001feefd = t904;
    *(uint8_t*)0x7fff001feefc = t905;
    *(uint8_t*)0x7fff001feefb = t906;
    *(uint8_t*)0x7fff001feefa = t907;
    *(uint8_t*)0x7fff001feef9 = t908;
    *(uint64_t*)0x7fff001feef8 = v8229;

    // 0x1816e67f9: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t909;
    *(uint8_t*)0x7fff001fef0e = t910;
    *(uint8_t*)0x7fff001fef0d = t911;
    *(uint8_t*)0x7fff001fef0c = t912;
    *(uint8_t*)0x7fff001fef0b = t913;
    *(uint8_t*)0x7fff001fef0a = t914;
    *(uint8_t*)0x7fff001fef09 = t915;
    *(uint64_t*)0x7fff001fef08 = v8248;

    // 0x1816e6825: mov qword ptr [rdx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t916;
    *(uint8_t*)0x7fff001fef36 = t917;
    *(uint8_t*)0x7fff001fef35 = t918;
    *(uint8_t*)0x7fff001fef34 = t919;
    *(uint8_t*)0x7fff001fef33 = t920;
    *(uint8_t*)0x7fff001fef32 = t921;
    *(uint8_t*)0x7fff001fef31 = t922;
    *(uint64_t*)0x7fff001fef30 = v8295;

    // 0x1816e6864: mov qword ptr [rdi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t923;
    *(uint8_t*)0x7fff001fef3e = t924;
    *(uint8_t*)0x7fff001fef3d = t925;
    *(uint8_t*)0x7fff001fef3c = t926;
    *(uint8_t*)0x7fff001fef3b = t927;
    *(uint8_t*)0x7fff001fef3a = t928;
    *(uint8_t*)0x7fff001fef39 = t929;
    *(uint64_t*)0x7fff001fef38 = v8390;

    // 0x1816e688d: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t930;
    *(uint8_t*)0x7fff001fef66 = t931;
    *(uint8_t*)0x7fff001fef65 = t932;
    *(uint8_t*)0x7fff001fef64 = t933;
    *(uint8_t*)0x7fff001fef63 = t934;
    *(uint8_t*)0x7fff001fef62 = t935;
    *(uint8_t*)0x7fff001fef61 = t936;
    *(uint64_t*)0x7fff001fef60 = v8443;

    // 0x1816e68b3: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t937;
    *(uint8_t*)0x7fff001fefb6 = t938;
    *(uint8_t*)0x7fff001fefb5 = t939;
    *(uint8_t*)0x7fff001fefb4 = t940;
    *(uint8_t*)0x7fff001fefb3 = t941;
    *(uint8_t*)0x7fff001fefb2 = t942;
    *(uint8_t*)0x7fff001fefb1 = t943;
    *(uint64_t*)0x7fff001fefb0 = v8496;

    // 0x1816e68c2: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t944;
    *(uint8_t*)0x7fff001fefde = t945;
    *(uint8_t*)0x7fff001fefdd = t946;
    *(uint8_t*)0x7fff001fefdc = t947;
    *(uint8_t*)0x7fff001fefdb = t948;
    *(uint8_t*)0x7fff001fefda = t949;
    *(uint8_t*)0x7fff001fefd9 = t950;
    *(uint64_t*)0x7fff001fefd8 = v8517;

    // 0x1816e6906: mov qword ptr [rdi + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8579;

    // 0x1816e6925: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t951;
    *(uint8_t*)0x7fff001fefee = t952;
    *(uint8_t*)0x7fff001fefed = t953;
    *(uint8_t*)0x7fff001fefec = t954;
    *(uint8_t*)0x7fff001fefeb = t955;
    *(uint8_t*)0x7fff001fefea = t956;
    *(uint8_t*)0x7fff001fefe9 = t957;
    *(uint64_t*)0x7fff001fefe8 = v8610;

    // 0x180a363e5: push rbp
    *(uint8_t*)0x7fff001fee37 = t958;
    *(uint8_t*)0x7fff001fee36 = t959;
    *(uint8_t*)0x7fff001fee35 = t960;
    *(uint8_t*)0x7fff001fee34 = t961;
    *(uint8_t*)0x7fff001fee33 = t962;
    *(uint8_t*)0x7fff001fee32 = t963;
    *(uint8_t*)0x7fff001fee31 = t964;
    *(uint64_t*)0x7fff001fee30 = v8697;

    // 0x180a36419: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe6cdee5ca11df1f8;

    // 0x180a3641f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8754;

    // 0x180a3642b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t965;
    *(uint8_t*)0x7fff001fedc6 = t966;
    *(uint8_t*)0x7fff001fedc5 = t967;
    *(uint8_t*)0x7fff001fedc4 = t968;
    *(uint8_t*)0x7fff001fedc3 = t969;
    *(uint8_t*)0x7fff001fedc2 = t970;
    *(uint8_t*)0x7fff001fedc1 = t971;
    *(uint64_t*)0x7fff001fedc0 = v8767;

    // 0x180a36440: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t972;
    *(uint8_t*)0x7fff001fedf6 = t973;
    *(uint8_t*)0x7fff001fedf5 = t974;
    *(uint8_t*)0x7fff001fedf4 = t975;
    *(uint8_t*)0x7fff001fedf3 = t976;
    *(uint8_t*)0x7fff001fedf2 = t977;
    *(uint8_t*)0x7fff001fedf1 = t978;
    *(uint64_t*)0x7fff001fedf0 = v8724;

    // 0x180a36452: movzx r13d, dil
    *(bytes<0>*)<sym> = t979;
    *(bytes<0>*)<sym> = t980;

    // 0x180a3654a: cmp r11, rcx
    *(bytes<0>*)<sym> = t981;

    // 0x180a36552: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v9103;

    // 0x180a36562: and esi, r8d
    *(bytes<0>*)<sym> = t982;

    // 0x180a36565: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t983;
    *(uint8_t*)0x7fff001fee1e = t984;
    *(uint8_t*)0x7fff001fee1d = t985;
    *(uint8_t*)0x7fff001fee1c = t986;
    *(uint8_t*)0x7fff001fee1b = t987;
    *(uint8_t*)0x7fff001fee1a = t988;
    *(uint8_t*)0x7fff001fee19 = t989;
    *(uint64_t*)0x7fff001fee18 = v9121;

    // 0x180a3659d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9a3c8ff51eeba020;

    // 0x180a365a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v9210;

    // 0x180a365d5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t990;
    *(uint8_t*)0x7fff001fedd6 = t991;
    *(uint8_t*)0x7fff001fedd5 = t992;
    *(uint8_t*)0x7fff001fedd4 = t993;
    *(uint8_t*)0x7fff001fedd3 = t994;
    *(uint8_t*)0x7fff001fedd2 = t995;
    *(uint8_t*)0x7fff001fedd1 = t996;
    *(uint64_t*)0x7fff001fedd0 = v9275;

    // 0x180a365de: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t997;
    *(uint8_t*)0x7fff001fed76 = t998;
    *(uint8_t*)0x7fff001fed75 = t999;
    *(uint8_t*)0x7fff001fed74 = t1000;
    *(uint8_t*)0x7fff001fed73 = t1001;
    *(uint8_t*)0x7fff001fed72 = t1002;
    *(uint8_t*)0x7fff001fed71 = t1003;
    *(uint64_t*)0x7fff001fed70 = v9288;

    // 0x180a365ea: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1004;
    *(uint8_t*)0x7fff001fedee = t1005;
    *(uint8_t*)0x7fff001feded = t1006;
    *(uint8_t*)0x7fff001fedec = t1007;
    *(uint8_t*)0x7fff001fedeb = t1008;
    *(uint8_t*)0x7fff001fedea = t1009;
    *(uint8_t*)0x7fff001fede9 = t1010;
    *(uint64_t*)0x7fff001fede8 = v9301;

    // 0x180a365f3: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1011;
    *(uint8_t*)0x7fff001fed36 = t1012;
    *(uint8_t*)0x7fff001fed35 = t1013;
    *(uint8_t*)0x7fff001fed34 = t1014;
    *(uint8_t*)0x7fff001fed33 = t1015;
    *(uint8_t*)0x7fff001fed32 = t1016;
    *(uint8_t*)0x7fff001fed31 = t1017;
    *(uint64_t*)0x7fff001fed30 = v9314;

    // 0x180a36602: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1018;
    *(uint8_t*)0x7fff001fee0e = t1019;
    *(uint8_t*)0x7fff001fee0d = t1020;
    *(uint8_t*)0x7fff001fee0c = t1021;
    *(uint8_t*)0x7fff001fee0b = t1022;
    *(uint8_t*)0x7fff001fee0a = t1023;
    *(uint8_t*)0x7fff001fee09 = t1024;
    *(uint64_t*)0x7fff001fee08 = v9327;

    // 0x180a36616: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1025;
    *(uint8_t*)0x7fff001fed2e = t1026;
    *(uint8_t*)0x7fff001fed2d = t1027;
    *(uint8_t*)0x7fff001fed2c = t1028;
    *(uint8_t*)0x7fff001fed2b = t1029;
    *(uint8_t*)0x7fff001fed2a = t1030;
    *(uint8_t*)0x7fff001fed29 = t1031;
    *(uint64_t*)0x7fff001fed28 = v9342;

    // 0x180a36625: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1032;
    *(uint8_t*)0x7fff001fede6 = t1033;
    *(uint8_t*)0x7fff001fede5 = t1034;
    *(uint8_t*)0x7fff001fede4 = t1035;
    *(uint8_t*)0x7fff001fede3 = t1036;
    *(uint8_t*)0x7fff001fede2 = t1037;
    *(uint8_t*)0x7fff001fede1 = t1038;
    *(uint64_t*)0x7fff001fede0 = v9355;

    // 0x180a36631: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t1039;
    *(uint8_t*)0x7fff001fed3e = t1040;
    *(uint8_t*)0x7fff001fed3d = t1041;
    *(uint8_t*)0x7fff001fed3c = t1042;
    *(uint8_t*)0x7fff001fed3b = t1043;
    *(uint8_t*)0x7fff001fed3a = t1044;
    *(uint8_t*)0x7fff001fed39 = t1045;
    *(uint64_t*)0x7fff001fed38 = v9368;

    // 0x180a36640: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1046;
    *(uint8_t*)0x7fff001fedbe = t1047;
    *(uint8_t*)0x7fff001fedbd = t1048;
    *(uint8_t*)0x7fff001fedbc = t1049;
    *(uint8_t*)0x7fff001fedbb = t1050;
    *(uint8_t*)0x7fff001fedba = t1051;
    *(uint8_t*)0x7fff001fedb9 = t1052;
    *(uint64_t*)0x7fff001fedb8 = v9381;

    // 0x180a3664c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1053;
    *(uint8_t*)0x7fff001fee06 = t1054;
    *(uint8_t*)0x7fff001fee05 = t1055;
    *(uint8_t*)0x7fff001fee04 = t1056;
    *(uint8_t*)0x7fff001fee03 = t1057;
    *(uint8_t*)0x7fff001fee02 = t1058;
    *(uint8_t*)0x7fff001fee01 = t1059;
    *(uint64_t*)0x7fff001fee00 = v9394;

    // 0x180a3665e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9409;

    // 0x180a366b9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xc6;
    *(uint8_t*)0x7fff001fed86 = 0xe7;
    *(uint8_t*)0x7fff001fed85 = 0x56;
    *(uint8_t*)0x7fff001fed84 = 0x92;
    *(uint8_t*)0x7fff001fed83 = 0x78;
    *(uint8_t*)0x7fff001fed82 = 0xd3;
    *(uint8_t*)0x7fff001fed81 = 0x40;
    *(uint64_t*)0x7fff001fed80 = v9520;

    // 0x180a366ce: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9558;

    // 0x180a367c9: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x33;
    *(uint8_t*)0x7fff001fed46 = 0xf4;
    *(uint8_t*)0x7fff001fed45 = 0x89;
    *(uint8_t*)0x7fff001fed44 = 0xd1;
    *(uint8_t*)0x7fff001fed43 = 0xe2;
    *(uint8_t*)0x7fff001fed42 = 0xc7;
    *(uint8_t*)0x7fff001fed41 = 0x28;
    *(uint64_t*)0x7fff001fed40 = v9842;

    // 0x180a367d0: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x34;
    *(uint8_t*)0x7fff001fedce = 0x85;
    *(uint8_t*)0x7fff001fedcd = 0xf3;
    *(uint8_t*)0x7fff001fedcc = 0x30;
    *(uint8_t*)0x7fff001fedcb = 0x29;
    *(uint8_t*)0x7fff001fedca = 0x80;
    *(uint8_t*)0x7fff001fedc9 = 0x2d;
    *(uint64_t*)0x7fff001fedc8 = v8726;

    // 0x180a367e1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v9873;

    // 0x180a367e8: add qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t1060;
    *(uint8_t*)0x7fff001fedbe = t1061;
    *(uint8_t*)0x7fff001fedbd = t1062;
    *(uint8_t*)0x7fff001fedbc = t1063;
    *(uint8_t*)0x7fff001fedbb = t1064;
    *(uint8_t*)0x7fff001fedba = t1065;
    *(uint8_t*)0x7fff001fedb9 = t1066;
    *(uint64_t*)0x7fff001fedb8 = t488;

    // 0x180a367f2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9833;

    // 0x180a36801: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9926;

    // 0x180a36827: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9956;

    // 0x180a36831: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t1067;
    *(uint8_t*)0x7fff001fed5e = t1068;
    *(uint8_t*)0x7fff001fed5d = t1069;
    *(uint8_t*)0x7fff001fed5c = t1070;
    *(uint8_t*)0x7fff001fed5b = t1071;
    *(uint8_t*)0x7fff001fed5a = t1072;
    *(uint8_t*)0x7fff001fed59 = t1073;
    *(uint64_t*)0x7fff001fed58 = v9971;

    // 0x180a36838: add qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t1074;
    *(uint8_t*)0x7fff001fee06 = t1075;
    *(uint8_t*)0x7fff001fee05 = t1076;
    *(uint8_t*)0x7fff001fee04 = t1077;
    *(uint8_t*)0x7fff001fee03 = t1078;
    *(uint8_t*)0x7fff001fee02 = t1079;
    *(uint8_t*)0x7fff001fee01 = t1080;
    *(uint64_t*)0x7fff001fee00 = t486;

    // 0x180a36842: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180a3687f: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v10082;

    // 0x180a36899: cmp r11, rcx
    *(bytes<0>*)<sym> = t1081;

    // 0x180a368c8: and eax, r8d
    *(bytes<0>*)<sym> = t1082;

    // 0x180a3692c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a36976: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a36998: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8687;

    // 0x180a369ba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a369f3: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10516;

    // 0x180a36a04: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x80;
    *(uint8_t*)0x7fff001fed6e = 0x6a;
    *(uint8_t*)0x7fff001fed6d = 0x5d;
    *(uint8_t*)0x7fff001fed6c = 0x7b;
    *(uint8_t*)0x7fff001fed6b = 0x3d;
    *(uint8_t*)0x7fff001fed6a = 0xc;
    *(uint8_t*)0x7fff001fed69 = 0xb1;
    *(uint64_t*)0x7fff001fed68 = v10545;

    // 0x180a36a4d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t1083;
    *(uint8_t*)0x7fff001fed96 = t1084;
    *(uint8_t*)0x7fff001fed95 = t1085;
    *(uint8_t*)0x7fff001fed94 = t1086;
    *(uint8_t*)0x7fff001fed93 = t1087;
    *(uint8_t*)0x7fff001fed92 = t1088;
    *(uint8_t*)0x7fff001fed91 = t1089;
    *(uint64_t*)0x7fff001fed90 = v10640;

    // 0x180a36a61: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t1090;
    *(uint8_t*)0x7fff001fedae = t1091;
    *(uint8_t*)0x7fff001fedad = t1092;
    *(uint8_t*)0x7fff001fedac = t1093;
    *(uint8_t*)0x7fff001fedab = t1094;
    *(uint8_t*)0x7fff001fedaa = t1095;
    *(uint8_t*)0x7fff001feda9 = t1096;
    *(uint64_t*)0x7fff001feda8 = v10662;

    // 0x180a36ada: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10809;

    // 0x180a36ae5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10827;

    // 0x180a36afb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf88574c13a8a3c08;

    // 0x180a36b3f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf3888ebf8fffac4;

    // 0x180a36b7f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x49b7c7a566d14f12;

    // 0x180a36bb7: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11075;

    // 0x180a36cb1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11359;

    // 0x180a36cfc: mov byte ptr [rcx + r13], r11b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180a36d1a: cmp rsi, rax
    *(bytes<0>*)<sym> = t1097;

    // 0x180a36dc7: or ebx, edi
    *(bytes<0>*)<sym> = t1098;

    // 0x180a36dc9: cmp rdx, rsi
    *(bytes<0>*)<sym> = t1099;

    // 0x180a36dcc: adc r13d, edi
    *(bytes<0>*)<sym> = t1100;

    // 0x180a36dd2: cmp rdx, rcx
    *(bytes<0>*)<sym> = v11658;

    // 0x180a36dd5: sbb r13d, ebx
    *(bytes<0>*)<sym> = t1101;

    // 0x180a36e19: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11798;

    // 0x180a36e33: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1102;
    *(uint8_t*)0x7fff001fee1e = t1103;
    *(uint8_t*)0x7fff001fee1d = t1104;
    *(uint8_t*)0x7fff001fee1c = t1105;
    *(uint8_t*)0x7fff001fee1b = t1106;
    *(uint8_t*)0x7fff001fee1a = t1107;
    *(uint8_t*)0x7fff001fee19 = t1108;
    *(uint64_t*)0x7fff001fee18 = v11830;

    // 0x180a36e3b: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t1102;
    *(uint8_t*)0x7fff001fee46 = t1103;
    *(uint8_t*)0x7fff001fee45 = t1104;
    *(uint8_t*)0x7fff001fee44 = t1105;
    *(uint8_t*)0x7fff001fee43 = t1106;
    *(uint8_t*)0x7fff001fee42 = t1107;
    *(uint8_t*)0x7fff001fee41 = t1108;
    *(uint64_t*)0x7fff001fee40 = v11830;

    // 0x180a36e76: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1109;
    *(uint8_t*)0x7fff001fee4e = t1110;
    *(uint8_t*)0x7fff001fee4d = t1111;
    *(uint8_t*)0x7fff001fee4c = t1112;
    *(uint8_t*)0x7fff001fee4b = t1113;
    *(uint8_t*)0x7fff001fee4a = t1114;
    *(uint8_t*)0x7fff001fee49 = t1115;
    *(uint64_t*)0x7fff001fee48 = v11923;

    // 0x180a36eb0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t1116;
    *(uint8_t*)0x7fff001fedf6 = t1117;
    *(uint8_t*)0x7fff001fedf5 = t1118;
    *(uint8_t*)0x7fff001fedf4 = t1119;
    *(uint8_t*)0x7fff001fedf3 = t1120;
    *(uint8_t*)0x7fff001fedf2 = t1121;
    *(uint8_t*)0x7fff001fedf1 = t1122;
    *(uint64_t*)0x7fff001fedf0 = v11987;

    // 0x180a36eb7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1123;
    *(uint8_t*)0x7fff001fedee = t1124;
    *(uint8_t*)0x7fff001feded = t1125;
    *(uint8_t*)0x7fff001fedec = t1126;
    *(uint8_t*)0x7fff001fedeb = t1127;
    *(uint8_t*)0x7fff001fedea = t1128;
    *(uint8_t*)0x7fff001fede9 = t1129;
    *(uint64_t*)0x7fff001fede8 = v12006;

    // 0x180a36f72: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1130;
    *(uint8_t*)0x7fff001fee26 = t1131;
    *(uint8_t*)0x7fff001fee25 = t1132;
    *(uint8_t*)0x7fff001fee24 = t1133;
    *(uint8_t*)0x7fff001fee23 = t1134;
    *(uint8_t*)0x7fff001fee22 = t1135;
    *(uint8_t*)0x7fff001fee21 = t1136;
    *(uint64_t*)0x7fff001fee20 = v12233;

    // 0x180a36fd0: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12316;

    // 0x180a3700d: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12395;

    // 0x180a3702b: mov qword ptr [rbx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t1137;
    *(uint8_t*)0x7fff001fee7e = t1138;
    *(uint8_t*)0x7fff001fee7d = t1139;
    *(uint8_t*)0x7fff001fee7c = t1140;
    *(uint8_t*)0x7fff001fee7b = t1141;
    *(uint8_t*)0x7fff001fee7a = t1142;
    *(uint8_t*)0x7fff001fee79 = t1143;
    *(uint64_t*)0x7fff001fee78 = v12434;

    // 0x180a37046: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t1144;
    *(uint8_t*)0x7fff001feebe = t1145;
    *(uint8_t*)0x7fff001feebd = t1146;
    *(uint8_t*)0x7fff001feebc = t1147;
    *(uint8_t*)0x7fff001feebb = t1148;
    *(uint8_t*)0x7fff001feeba = t1149;
    *(uint8_t*)0x7fff001feeb9 = t1150;
    *(uint64_t*)0x7fff001feeb8 = v12485;

    // 0x180a37072: mov qword ptr [rbx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12540;

    // 0x180a3709c: mov qword ptr [rbx + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t1151;
    *(uint8_t*)0x7fff001feee6 = t1152;
    *(uint8_t*)0x7fff001feee5 = t1153;
    *(uint8_t*)0x7fff001feee4 = t1154;
    *(uint8_t*)0x7fff001feee3 = t1155;
    *(uint8_t*)0x7fff001feee2 = t1156;
    *(uint8_t*)0x7fff001feee1 = t1157;
    *(uint64_t*)0x7fff001feee0 = v12591;

    // 0x180a370a3: mov edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1158;

    // 0x180a370b7: mov qword ptr [rbx + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1159;
    *(uint8_t*)0x7fff001fef0e = t1160;
    *(uint8_t*)0x7fff001fef0d = t1161;
    *(uint8_t*)0x7fff001fef0c = t1162;
    *(uint8_t*)0x7fff001fef0b = t1036;
    *(uint8_t*)0x7fff001fef0a = t1037;
    *(uint8_t*)0x7fff001fef09 = t1038;
    *(uint64_t*)0x7fff001fef08 = v12627;

    // 0x180a370d0: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12662;

    // 0x180a370e8: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12691;

    // 0x180a37104: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1163;
    *(uint8_t*)0x7fff001fefe6 = t1164;
    *(uint8_t*)0x7fff001fefe5 = t1165;
    *(uint8_t*)0x7fff001fefe4 = t1166;
    *(uint8_t*)0x7fff001fefe3 = t1167;
    *(uint8_t*)0x7fff001fefe2 = t1168;
    *(uint8_t*)0x7fff001fefe1 = t1169;
    *(uint64_t*)0x7fff001fefe0 = v12720;

    // 0x1803ee09c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ee0a1;

    // 0x1803ee0a9: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ee0ae;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t1170;
    *(uint8_t*)0x7fff001feff6 = t1171;
    *(uint8_t*)0x7fff001feff5 = t1172;
    *(uint8_t*)0x7fff001feff4 = t1173;
    *(uint8_t*)0x7fff001feff3 = t1174;
    *(uint8_t*)0x7fff001feff2 = t1175;
    *(uint8_t*)0x7fff001feff1 = t1176;
    *(uint64_t*)0x7fff001feff0 = v12837;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t1177;
    *(uint8_t*)0x7fff001fefee = t1178;
    *(uint8_t*)0x7fff001fefed = t1179;
    *(uint8_t*)0x7fff001fefec = t1180;
    *(uint8_t*)0x7fff001fefeb = t1181;
    *(uint8_t*)0x7fff001fefea = t1182;
    *(uint8_t*)0x7fff001fefe9 = t1183;
    *(uint64_t*)0x7fff001fefe8 = v12841;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t1184;
    *(uint8_t*)0x7fff001fefe6 = t1185;
    *(uint8_t*)0x7fff001fefe5 = t1186;
    *(uint8_t*)0x7fff001fefe4 = t1187;
    *(uint8_t*)0x7fff001fefe3 = t1188;
    *(uint8_t*)0x7fff001fefe2 = t1189;
    *(uint8_t*)0x7fff001fefe1 = t1190;
    *(uint64_t*)0x7fff001fefe0 = v12861;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = t1191;
    *(uint8_t*)0x7fff001fefde = t1192;
    *(uint8_t*)0x7fff001fefdd = t1193;
    *(uint8_t*)0x7fff001fefdc = t1194;
    *(uint8_t*)0x7fff001fefdb = t1195;
    *(uint8_t*)0x7fff001fefda = t1196;
    *(uint8_t*)0x7fff001fefd9 = t1197;
    *(uint64_t*)0x7fff001fefd8 = v12851;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1198;
    *(uint8_t*)0x7fff001fefd6 = t1199;
    *(uint8_t*)0x7fff001fefd5 = t1200;
    *(uint8_t*)0x7fff001fefd4 = t1201;
    *(uint8_t*)0x7fff001fefd3 = t1202;
    *(uint8_t*)0x7fff001fefd2 = t1203;
    *(uint8_t*)0x7fff001fefd1 = t1204;
    *(uint64_t*)0x7fff001fefd0 = v12857;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1205;
    *(uint8_t*)0x7fff001fefce = t1206;
    *(uint8_t*)0x7fff001fefcd = t1207;
    *(uint8_t*)0x7fff001fefcc = t1208;
    *(uint8_t*)0x7fff001fefcb = t1209;
    *(uint8_t*)0x7fff001fefca = t1210;
    *(uint8_t*)0x7fff001fefc9 = t1211;
    *(uint64_t*)0x7fff001fefc8 = v12815;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1212;
    *(uint8_t*)0x7fff001fefc6 = t1213;
    *(uint8_t*)0x7fff001fefc5 = t1214;
    *(uint8_t*)0x7fff001fefc4 = t1215;
    *(uint8_t*)0x7fff001fefc3 = t1216;
    *(uint8_t*)0x7fff001fefc2 = t1217;
    *(uint8_t*)0x7fff001fefc1 = t1218;
    *(uint64_t*)0x7fff001fefc0 = v12871;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t1219;
    *(uint8_t*)0x7fff001fefbe = t1220;
    *(uint8_t*)0x7fff001fefbd = t1221;
    *(uint8_t*)0x7fff001fefbc = t1222;
    *(uint8_t*)0x7fff001fefbb = t1223;
    *(uint8_t*)0x7fff001fefba = t1224;
    *(uint8_t*)0x7fff001fefb9 = t1225;
    *(uint64_t*)0x7fff001fefb8 = v12849;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t1036;
    *(uint8_t*)0x7fff001fef42 = t1037;
    *(uint8_t*)0x7fff001fef41 = t1038;
    *(uint32_t*)0x7fff001fef40 = v12610;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t1036;
    *(uint8_t*)0x7fff001fef7e = t1037;
    *(uint8_t*)0x7fff001fef7d = t1038;
    *(uint8_t*)0x7fff001fef7c = t1226;
    *(uint32_t*)0x7fff001fef7c = v12610;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1227;
    *(uint8_t*)0x0 = t1227;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1228;
    *(uint8_t*)0x0 = t1228;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1229;
    *(uint8_t*)0x0 = t1229;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1230;
    *(uint8_t*)0x0 = t1230;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1231;
    *(uint8_t*)0x0 = t1231;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1232;
    *(uint8_t*)0x0 = t1232;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1233;
    *(uint8_t*)0x0 = t1233;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1234;
    *(uint8_t*)0x0 = t1234;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1235;
    *(uint8_t*)0x0 = t1235;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1236;
    *(uint8_t*)0x0 = t1236;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1237;
    *(uint8_t*)0x0 = t1237;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1238;
    *(uint8_t*)0x0 = t1238;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1239;
    *(uint8_t*)0x0 = t1239;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1240;
    *(uint8_t*)0x0 = t1240;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1241;
    *(uint8_t*)0x0 = t1241;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1242;
    *(uint8_t*)0x0 = t1242;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1243;
    *(uint8_t*)0x0 = t1243;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1244;
    *(uint8_t*)0x0 = t1244;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1245;
    *(uint8_t*)0x0 = t1245;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1246;
    *(uint8_t*)0x0 = t1246;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1247;
    *(uint8_t*)0x0 = t1247;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1248;
    *(uint8_t*)0x0 = t1248;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1249;
    *(uint8_t*)0x0 = t1249;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1250;
    *(uint8_t*)0x0 = t1250;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1251;
    *(uint8_t*)0x0 = t1251;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1252;
    *(uint8_t*)0x0 = t1252;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1253;
    *(uint8_t*)0x0 = t1253;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1254;
    *(uint8_t*)0x0 = t1254;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1255;
    *(uint8_t*)0x0 = t1255;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1256;
    *(uint8_t*)0x0 = t1256;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1257;
    *(uint8_t*)0x0 = t1257;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1258;
    *(uint8_t*)0x0 = t1258;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1259;
    *(uint8_t*)0x0 = t1259;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1260;
    *(uint8_t*)0x0 = t1260;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1261;
    *(uint8_t*)0x0 = t1261;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1262;
    *(uint8_t*)0x0 = t1262;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1263;
    *(uint8_t*)0x0 = t1263;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1264;
    *(uint8_t*)0x0 = t1264;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1265;
    *(uint8_t*)0x0 = t1265;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1266;
    *(uint8_t*)0x0 = t1266;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1267;
    *(uint8_t*)0x0 = t1267;
```
