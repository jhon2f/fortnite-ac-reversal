# Devirtualized pseudocode — chain bdll_18039cf69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039cf69` |
| seed | `0x15e9418d5c874535` |
| insns_emulated | `3955` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4ff159` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1452 |
| raw mem_writes | 6305 |
| stmts after lifting | 3163 |
| constant-only writes before fold | 1425 |
| constant-only writes after fold  | 1425 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 975 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4ff15b
```

## CSE common sub-expressions

```
    t1 = (v4791 ^ v4787)
    t2 = (v4793 * v4787)
    t3 = (v4804 >> 0x3c)
    t4 = (v4813 >> 0x20)
    t5 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
    t6 = (v4822 ^ v4800)
    t7 = (v4839 * v4787)
    t8 = (v4852 ^ v4850)
    t9 = (v4854 * v4850)
   t10 = (v4865 >> 0x3c)
   t11 = (v4874 >> 0x20)
   t12 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t13 = (v4883 ^ v4861)
   t14 = (v4890 * v4850)
   t15 = (v4897 ^ v4846)
   t16 = (v4908 ^ v4901)
   t17 = (v4919 ^ v4917)
   t18 = (v4921 * v4917)
   t19 = (v4932 >> 0x3c)
   t20 = (v4941 >> 0x20)
   t21 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t22 = (v4950 ^ v4928)
   t23 = (v4957 * v4917)
   t24 = (v4964 ^ v4846)
   t25 = (v4977 ^ v4975)
   t26 = (v4979 * v4975)
   t27 = (v4990 >> 0x3c)
   t28 = (v4999 >> 0x20)
   t29 = (v5001 >> (zext<64>(extract<7:0>(v4992)) & 0x3f))
   t30 = (v5015 ^ v4968)
   t31 = (v5017 | v4910)
   t32 = (v5008 ^ v4986)
   t33 = (v5031 * v4975)
   t34 = (v5038 ^ v4846)
   t35 = (v5049 ^ v5042)
   t36 = (v5051 | v5024)
   t37 = concat(0x0, ((v5096 == 1) ? 0x1 : 0x0))
   t38 = (v4789 ^ v5102)
   t39 = (v5104 * v5102)
   t40 = (v5115 >> 0x3c)
   t41 = (v5124 >> 0x20)
   t42 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t43 = zext<?>(v5140)
   t44 = (v5133 ^ v5111)
   t45 = (v5161 * v5102)
   t46 = (v5168 ^ v4846)
   t47 = (v5172 - v5179)
   t48 = (v5195 + v5187)
   t49 = (v5197 * v5148)
   t50 = (v5179 + v5394)
   t51 = (v5413 - v5411)
   t52 = (v5619 - v5394)
   t53 = (v5643 + v5635)
   t54 = (v5411 + v3267)
   t55 = (v5669 + v5661)
   t56 = (v5737 * v5756)
   t57 = -(v5772)
   t58 = (v5787 + v5756)
   t59 = (v5704 + v5787)
   t60 = (v5841 + v5833)
   t61 = (v5907 | v5979)
   t62 = (v5899 * v6015)
   t63 = (v6085 * v6102)
   t64 = (v6150 * v5979)
   t65 = (v6140 - v6158)
   t66 = (v6181 + v6173)
   t67 = (v6216 + v6208)
   t68 = -(v6116)
   t69 = (v6264 + v6256)
   t70 = (v6314 * v6306)
   t71 = -(v6064)
   t72 = -(v6423)
   t73 = (v6484 + v6486)
   t74 = (v6486 + v3371)
   t75 = (v6516 - v6540)
   t76 = (v6524 - v6540)
   t77 = (v6532 + v6540)
   t78 = (v6542 * v6566)
   t79 = (v6550 - v6568)
   t80 = (v6558 + v6568)
   t81 = (v6615 * v6622)
   t82 = (v6622 * v6628)
   t83 = -(v6340)
   t84 = (v6646 + v6642)
   t85 = (v6328 + v3397)
   t86 = (v6662 - v6340)
   t87 = (v6340 + v6634)
   t88 = (v6654 * v6566)
   t89 = (v6670 - v6686)
   t90 = (v6678 + v6686)
   t91 = (v6731 - v3812)
   t92 = (v6741 + v6733)
   t93 = (v6743 * v6015)
   t94 = (v6781 - v6783)
   t95 = (v6785 - v6354)
   t96 = (v6793 * v6774)
   t97 = (v6354 + v6783)
   t98 = (v6805 + v6801)
   t99 = (v6367 | v6566)
  t100 = (v6841 * v6832)
  t101 = (v6861 + v6849)
  t102 = (v6945 + v6158)
  t103 = (v6977 + v6969)
  t104 = (v6979 + v5683)
  t105 = (v7205 ^ v7203)
  t106 = (v7209 * v7203)
  t107 = (v7220 >> 0x3c)
  t108 = (v7229 >> 0x20)
  t109 = (v7231 >> (zext<64>(extract<7:0>(v7222)) & 0x3f))
  t110 = (v7238 ^ v7216)
  t111 = (v7254 ^ v7252)
  t112 = (v7256 * v7252)
  t113 = (v7267 >> 0x3c)
  t114 = (v7276 >> 0x20)
  t115 = (v7278 >> (zext<64>(extract<7:0>(v7269)) & 0x3f))
  t116 = (v7245 * v7203)
  t117 = (v7285 ^ v7263)
  t118 = (v7296 * v7252)
  t119 = (v7303 ^ v7292)
  t120 = (v7316 ^ v7314)
  t121 = (v7329 * v7314)
  t122 = (v7340 >> 0x3c)
  t123 = (v7349 >> 0x20)
  t124 = (v7351 >> (zext<64>(extract<7:0>(v7342)) & 0x3f))
  t125 = (v7365 ^ v7307)
  t126 = (v7358 ^ v7336)
  t127 = (v7374 * v7314)
  t128 = (v7381 ^ v7292)
  t129 = (v7392 ^ v7385)
  t130 = (v7394 | v7367)
  t131 = concat(0x0, ((v7417 == 1) ? 0x1 : 0x0))
  t132 = (v7423 ^ v7421)
  t133 = (v7425 * v7421)
  t134 = (v7436 >> 0x3c)
  t135 = (v7445 >> 0x20)
  t136 = (v7447 >> (zext<64>(extract<7:0>(v7438)) & 0x3f))
  t137 = (v7454 ^ v7432)
  t138 = (v7461 * v7421)
  t139 = (v7468 ^ v7292)
  t140 = concat(0x0, ((v7487 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7493)
  t142 = (v7562 ^ v7560)
  t143 = (v7566 * v7560)
  t144 = (v7577 >> 0x3c)
  t145 = (v7586 >> 0x20)
  t146 = (v7588 >> (zext<64>(extract<7:0>(v7579)) & 0x3f))
  t147 = (v7604 ^ v7602)
  t148 = (v7606 * v7602)
  t149 = (v7617 >> 0x3c)
  t150 = (v7626 >> 0x20)
  t151 = (v7628 >> (zext<64>(extract<7:0>(v7619)) & 0x3f))
  t152 = (v7595 ^ v7573)
  t153 = (v7642 * v7560)
  t154 = (v7635 ^ v7613)
  t155 = (v7653 * v7602)
  t156 = (v7660 ^ v7649)
  t157 = (v7671 ^ v7664)
  t158 = (v7684 ^ v7680)
  t159 = (v7686 * v7680)
  t160 = (v7697 >> 0x3c)
  t161 = (v7706 >> 0x20)
  t162 = (v7708 >> (zext<64>(extract<7:0>(v7699)) & 0x3f))
  t163 = (v7715 ^ v7693)
  t164 = (v7722 * v7680)
  t165 = (v7729 ^ v7649)
  t166 = (v7740 ^ v7733)
  t167 = (v7742 | v7673)
  t168 = concat(extract<63:8>(v7673), ((v7769 == 1) ? 0x1 : 0x0))
  t169 = (v7775 ^ v7773)
  t170 = (v7788 * v7773)
  t171 = (v7799 >> 0x3c)
  t172 = (v7808 >> 0x20)
  t173 = (v7810 >> (zext<64>(extract<7:0>(v7801)) & 0x3f))
  t174 = (v7817 ^ v7795)
  t175 = (v7824 * v7773)
  t176 = concat(extract<63:8>(v7673), (((v7769 == 1) ? 0x1 : 0x0) & 0x1))
  t177 = (v7831 ^ v7649)
  t178 = concat(0x0, ((v7864 == 1) ? 0x1 : 0x0))
  t179 = (v7874 * v7876)
  t180 = (v7878 + v2234)
  t181 = concat(extract<63:8>(v7992), 0x0)
  t182 = concat(extract<63:8>(v7992), v7163)
  t183 = zext<?>(v8115)
  t184 = zext<?>(v8118)
  t185 = (v8128 ^ v8126)
  t186 = (v8130 * v8126)
  t187 = (v8141 >> 0x3c)
  t188 = (v8150 >> 0x20)
  t189 = (v8152 >> (zext<64>(extract<7:0>(v8143)) & 0x3f))
  t190 = (v8159 ^ v8137)
  t191 = (v7682 ^ v8175)
  t192 = (v8177 * v8175)
  t193 = (v8188 >> 0x3c)
  t194 = (v8197 >> 0x20)
  t195 = (v8199 >> (zext<64>(extract<7:0>(v8190)) & 0x3f))
  t196 = (v8173 * v8126)
  t197 = (v8213 ^ v7292)
  t198 = (v8206 ^ v8184)
  t199 = (v8235 * v8175)
  t200 = (v8242 ^ v7649)
  t201 = (v8264 + v8217)
  t202 = (v8266 * v7876)
  t203 = (v8300 - v8274)
  t204 = (v8310 + v8274)
  t205 = (v8322 - v8314)
  t206 = (v8332 + v8324)
  t207 = (v8334 * v8119)
  t208 = (v8342 + v8314)
  t209 = (v8367 ^ v8365)
  t210 = (v8369 * v8365)
  t211 = (v8380 >> 0x3c)
  t212 = (v8389 >> 0x20)
  t213 = (v8391 >> (zext<64>(extract<7:0>(v8382)) & 0x3f))
  t214 = (v8398 ^ v8376)
  t215 = (v8414 ^ v8412)
  t216 = (v8416 * v8412)
  t217 = (v8427 >> 0x3c)
  t218 = (v8436 >> 0x20)
  t219 = (v8438 >> (zext<64>(extract<7:0>(v8429)) & 0x3f))
  t220 = (v8405 * v8365)
  t221 = (v8445 ^ v8423)
  t222 = (v8456 * v8412)
  t223 = (v8463 ^ v8452)
  t224 = (v8476 ^ v8474)
  t225 = (v8478 * v8474)
  t226 = (v8489 >> 0x3c)
  t227 = (v8498 >> 0x20)
  t228 = (v8500 >> (zext<64>(extract<7:0>(v8491)) & 0x3f))
  t229 = (v8514 ^ v8467)
  t230 = (v8507 ^ v8485)
  t231 = (v8536 * v8474)
  t232 = (v8543 ^ v8452)
  t233 = (v8554 ^ v8547)
  t234 = (v8578 ^ v8576)
  t235 = (v8580 * v8576)
  t236 = (v8591 >> 0x3c)
  t237 = (v8600 >> 0x20)
  t238 = (v8602 >> (zext<64>(extract<7:0>(v8593)) & 0x3f))
  t239 = (v8609 ^ v8587)
  t240 = (v8616 * v8576)
  t241 = (v8623 ^ v8452)
  t242 = (v8634 ^ v8627)
  t243 = concat(extract<63:8>(v8636), 0x0)
  t244 = concat(extract<63:8>(v8636), 0x84)
  t245 = (v8681 * v8683)
  t246 = (v8702 * v8683)
  t247 = (v8685 * v8708)
  t248 = (v8704 + v8710)
  t249 = (v8772 - v8357)
  t250 = (v8810 | v8523)
  t251 = (v8812 | v8643)
  t252 = concat(0x0, ((v8831 == 1) ? 0x1 : 0x0))
  t253 = (v7925 ^ v8837)
  t254 = (v8839 * v8837)
  t255 = (v8850 >> 0x3c)
  t256 = (v8859 >> 0x20)
  t257 = (v8861 >> (zext<64>(extract<7:0>(v8852)) & 0x3f))
  t258 = zext<?>(v8875)
  t259 = (v8868 ^ v8846)
  t260 = (v8896 * v8837)
  t261 = (v8903 ^ v8452)
  t262 = (v8925 - v8357)
  t263 = (v8927 - v8806)
  t264 = (v8947 ^ v8943)
  t265 = (v8949 * v8943)
  t266 = (v8960 >> 0x3c)
  t267 = (v8969 >> 0x20)
  t268 = (v8971 >> (zext<64>(extract<7:0>(v8962)) & 0x3f))
  t269 = (v8985 + v8935)
  t270 = (v8978 ^ v8956)
  t271 = (v8995 * v8943)
  t272 = (v9008 ^ v9006)
  t273 = (v9010 * v9006)
  t274 = (v9021 >> 0x3c)
  t275 = (v9030 >> 0x20)
  t276 = (v9032 >> (zext<64>(extract<7:0>(v9023)) & 0x3f))
  t277 = (v9039 ^ v9017)
  t278 = (v9046 * v9006)
  t279 = (v9002 ^ v9053)
  t280 = (v9064 ^ v9057)
  t281 = (v9075 ^ v9073)
  t282 = (v9079 * v9073)
  t283 = (v9090 >> 0x3c)
  t284 = (v9099 >> 0x20)
  t285 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
  t286 = (v9108 ^ v9086)
  t287 = (v9115 * v9073)
  t288 = (v9122 ^ v9053)
  t289 = (v9133 ^ v9126)
  t290 = (v8987 * v8883)
  t291 = (v8806 + v9142)
  t292 = (v9157 + v8357)
  t293 = (v9167 - v9159)
  t294 = (v9135 | v9066)
  t295 = concat(0x0, ((v9199 == 1) ? 0x1 : 0x0))
  t296 = (v9205 ^ v9203)
  t297 = (v9209 * v9203)
  t298 = (v9220 >> 0x3c)
  t299 = (v9229 >> 0x20)
  t300 = (v9231 >> (zext<64>(extract<7:0>(v9222)) & 0x3f))
  t301 = concat(0x0, (((v9199 == 1) ? 0x1 : 0x0) & 0x1))
  t302 = (v9238 ^ v9216)
  t303 = (v9252 * v9203)
  t304 = (v9259 ^ v9053)
  t305 = concat(0x0, ((v9285 == 1) ? 0x1 : 0x0))
  t306 = (v9291 ^ v9289)
  t307 = (v9293 * v9289)
  t308 = (v9304 >> 0x3c)
  t309 = (v9313 >> 0x20)
  t310 = (v9315 >> (zext<64>(extract<7:0>(v9306)) & 0x3f))
  t311 = zext<?>(v9330)
  t312 = zext<?>(v9333)
  t313 = (v9322 ^ v9300)
  t314 = (v9341 * v9289)
  t315 = (v9348 ^ v9053)
  t316 = (v9359 - v8357)
  t317 = (v9361 - v8806)
  t318 = (v9369 - v9142)
  t319 = (v9377 - v9190)
  t320 = (v9393 + v9385)
  t321 = (v9159 + v7912)
  t322 = (v9403 + v9190)
  t323 = (v9419 + v9411)
  t324 = (v9395 * v9334)
  t325 = (v9421 + v9429)
  t326 = (v9454 * v9461)
  t327 = (v8674 * v9461)
  t328 = (v9473 * v9471)
  t329 = (v9475 + v9463)
  t330 = (v9507 * v9461)
  t331 = (v9548 + v9509)
  t332 = (v9467 * v9563)
  t333 = (v9569 * v9471)
  t334 = (v9555 + v9565)
  t335 = (v9571 + v9565)
  t336 = (v9591 | v8793)
  t337 = (v9575 * v9593)
  t338 = (v9479 + v9600)
  t339 = (v9583 - v9600)
  t340 = (v9622 | v9624)
  t341 = (v9620 * v9626)
  t342 = (v9633 + v9604)
  t343 = (v9647 - v9645)
  t344 = (v9649 * v9593)
  t345 = -(v9645)
  t346 = (v9645 + v9657)
  t347 = (v9663 - v9657)
  t348 = (v9679 * v9626)
  t349 = (v9687 + v9671)
  t350 = (v9712 * v9719)
  t351 = (v9727 * v9729)
  t352 = (v9731 + v9725)
  t353 = (v9755 + v8714)
  t354 = (v9762 * v9593)
  t355 = (v9719 * v9729)
  t356 = (v8710 - v9770)
  t357 = (v9778 + v9774)
  t358 = (v8005 + v8714)
  t359 = (v9794 - v9770)
  t360 = (v9770 + v9743)
  t361 = (v9786 - v9812)
  t362 = (v9804 + v9812)
  t363 = (v9816 * v9334)
  t364 = (v9824 + v9832)
  t365 = (v9844 | v8516)
  t366 = (v9853 - v9855)
  t367 = concat(extract<63:8>(v9812), 0x0)
  t368 = (v9846 | v8556)
  t369 = concat(extract<63:8>(v9637), ((v9881 == 0) ? 0x1 : 0x0))
  t370 = concat(extract<63:8>(v9637), (((v9881 == 0) ? 0x1 : 0x0) & 0x84))
  t371 = zext<?>(v9950)
  t372 = (v9951 | v9626)
  t373 = (v9960 * v9953)
  t374 = (v9962 + v9855)
  t375 = (v9985 - v7032)
  t376 = (v9987 - v9491)
  t377 = (v10003 + v9995)
  t378 = (v10005 * v9953)
  t379 = (v10013 + v9538)
  t380 = (v10036 - v10038)
  t381 = (v10040 * v10048)
  t382 = (v10054 - v10050)
  t383 = (v10066 + v10050)
  t384 = (v10078 - v10070)
  t385 = (v10088 + v10080)
  t386 = (v10090 * v10098)
  t387 = (v10104 - v10070)
  t388 = (v10106 - v10100)
  t389 = (v10124 + v10122)
  t390 = (v10126 * v10134)
  t391 = (v9352 - v10070)
  t392 = (v10140 - v10100)
  t393 = (v10148 - v10136)
  t394 = (v10164 + v10156)
  t395 = (v10070 + v10038)
  t396 = (v10174 + v10100)
  t397 = (v10182 + v10136)
  t398 = (v10198 + v10190)
  t399 = (v10166 * v9334)
  t400 = (v10200 + v10208)
  t401 = (v10257 + v10038)
  t402 = (v10259 + v8217)
  t403 = (v10286 * v10048)
  t404 = (v10292 + v10288)
  t405 = (v10288 - v10302)
  t406 = (v10314 * v10306)
  t407 = (v10306 - v10316)
  t408 = (v10328 + v10320)
  t409 = (v10320 - v10338)
  t410 = (v10350 + v10342)
  t411 = (v10352 * v10134)
  t412 = (v10342 - v10360)
  t413 = (v10372 + v10364)
  t414 = (v10364 - v10382)
  t415 = (v10394 + v10386)
  t416 = (v10396 * v9334)
  t417 = (v10302 + v7893)
  t418 = (v10408 + v10316)
  t419 = (v10416 + v10338)
  t420 = (v10424 + v10360)
  t421 = (v10432 + v10382)
  t422 = (v10440 + v10404)
  t423 = (v10456 + v10448)
  t424 = (v10458 + v9433)
  t425 = (v10652 * v10650)
  t426 = (v10658 >> 0x20)
  t427 = (v10667 >> 0x3c)
  t428 = (v10660 >> (zext<64>(extract<7:0>(v10669)) & 0x3f))
  t429 = (v10676 ^ v10654)
  t430 = (v10685 * v10650)
  t431 = (v10692 ^ v10648)
  t432 = (v10703 * v10696)
  t433 = -(v10705)
  t434 = (v10721 * v10696)
  t435 = -(v10723)
  t436 = (v10739 * v10696)
  t437 = -(v10741)
  t438 = (v10757 * v10696)
  t439 = (v10763 ^ v10648)
  t440 = (v10765 ^ v10759)
  t441 = (v10779 * v10696)
  t442 = (v10785 - v10781)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v3280)
  t528 = extract<55:48>(v3280)
  t529 = extract<47:40>(v3280)
  t530 = extract<39:32>(v3280)
  t531 = extract<31:24>(v3280)
  t532 = extract<23:16>(v3280)
  t533 = extract<15:8>(v3280)
  t534 = extract<63:56>(v3293)
  t535 = extract<55:48>(v3293)
  t536 = extract<47:40>(v3293)
  t537 = extract<39:32>(v3293)
  t538 = extract<31:24>(v3293)
  t539 = extract<23:16>(v3293)
  t540 = extract<15:8>(v3293)
  t541 = extract<63:56>(v3319)
  t542 = extract<55:48>(v3319)
  t543 = extract<47:40>(v3319)
  t544 = extract<39:32>(v3319)
  t545 = extract<31:24>(v3319)
  t546 = extract<23:16>(v3319)
  t547 = extract<15:8>(v3319)
  t548 = extract<63:56>(v3332)
  t549 = extract<55:48>(v3332)
  t550 = extract<47:40>(v3332)
  t551 = extract<39:32>(v3332)
  t552 = extract<31:24>(v3332)
  t553 = extract<23:16>(v3332)
  t554 = extract<15:8>(v3332)
  t555 = extract<63:56>(v3345)
  t556 = extract<55:48>(v3345)
  t557 = extract<47:40>(v3345)
  t558 = extract<39:32>(v3345)
  t559 = extract<31:24>(v3345)
  t560 = extract<23:16>(v3345)
  t561 = extract<15:8>(v3345)
  t562 = extract<63:56>(v3358)
  t563 = extract<55:48>(v3358)
  t564 = extract<47:40>(v3358)
  t565 = extract<39:32>(v3358)
  t566 = extract<31:24>(v3358)
  t567 = extract<23:16>(v3358)
  t568 = extract<15:8>(v3358)
  t569 = extract<63:56>(v3384)
  t570 = extract<55:48>(v3384)
  t571 = extract<47:40>(v3384)
  t572 = extract<39:32>(v3384)
  t573 = extract<31:24>(v3384)
  t574 = extract<23:16>(v3384)
  t575 = extract<15:8>(v3384)
  t576 = extract<63:56>(v3397)
  t577 = extract<55:48>(v3397)
  t578 = extract<47:40>(v3397)
  t579 = extract<39:32>(v3397)
  t580 = extract<31:24>(v3397)
  t581 = extract<23:16>(v3397)
  t582 = extract<15:8>(v3397)
  t583 = (extract<31:0>(v5100) & 0x1)
  t584 = extract<63:56>(v5141)
  t585 = extract<55:48>(v5141)
  t586 = extract<47:40>(v5141)
  t587 = extract<39:32>(v5141)
  t588 = extract<31:24>(v5140)
  t589 = extract<23:16>(v5140)
  t590 = extract<15:8>(v5140)
  t591 = extract<63:56>(v5683)
  t592 = extract<55:48>(v5683)
  t593 = extract<47:40>(v5683)
  t594 = extract<39:32>(v5683)
  t595 = extract<31:24>(v5683)
  t596 = extract<23:16>(v5683)
  t597 = extract<15:8>(v5683)
  t598 = extract<63:56>(v5772)
  t599 = extract<55:48>(v5772)
  t600 = extract<47:40>(v5772)
  t601 = extract<39:32>(v5772)
  t602 = extract<31:24>(v5772)
  t603 = extract<23:16>(v5772)
  t604 = extract<15:8>(v5772)
  t605 = extract<63:56>(v5787)
  t606 = extract<55:48>(v5787)
  t607 = extract<47:40>(v5787)
  t608 = extract<39:32>(v5787)
  t609 = extract<31:24>(v5787)
  t610 = extract<23:16>(v5787)
  t611 = extract<15:8>(v5787)
  t612 = extract<63:56>(v5843)
  t613 = extract<55:48>(v5843)
  t614 = extract<47:40>(v5843)
  t615 = extract<39:32>(v5843)
  t616 = extract<31:24>(v5843)
  t617 = extract<23:16>(v5843)
  t618 = extract<15:8>(v5843)
  t619 = extract<63:56>(v5981)
  t620 = extract<55:48>(v5981)
  t621 = extract<47:40>(v5981)
  t622 = extract<39:32>(v5981)
  t623 = extract<31:24>(v5981)
  t624 = extract<23:16>(v5981)
  t625 = extract<15:8>(v5981)
  t626 = extract<63:56>(v6015)
  t627 = extract<55:48>(v6015)
  t628 = extract<47:40>(v6015)
  t629 = extract<39:32>(v6015)
  t630 = extract<31:24>(v6015)
  t631 = extract<23:16>(v6015)
  t632 = extract<15:8>(v6015)
  t633 = extract<63:56>(v6037)
  t634 = extract<55:48>(v6037)
  t635 = extract<47:40>(v6037)
  t636 = extract<39:32>(v6037)
  t637 = extract<31:24>(v6037)
  t638 = extract<23:16>(v6037)
  t639 = extract<15:8>(v6037)
  t640 = extract<63:56>(v6056)
  t641 = extract<55:48>(v6056)
  t642 = extract<47:40>(v6056)
  t643 = extract<39:32>(v6056)
  t644 = extract<31:24>(v6056)
  t645 = extract<23:16>(v6056)
  t646 = extract<15:8>(v6056)
  t647 = extract<63:56>(v6158)
  t648 = extract<55:48>(v6158)
  t649 = extract<47:40>(v6158)
  t650 = extract<39:32>(v6158)
  t651 = extract<31:24>(v6158)
  t652 = extract<23:16>(v6158)
  t653 = extract<15:8>(v6158)
  t654 = extract<63:56>(v6218)
  t655 = extract<55:48>(v6218)
  t656 = extract<47:40>(v6218)
  t657 = extract<39:32>(v6218)
  t658 = extract<31:24>(v6218)
  t659 = extract<23:16>(v6218)
  t660 = extract<15:8>(v6218)
  t661 = extract<63:56>(v6241)
  t662 = extract<55:48>(v6241)
  t663 = extract<47:40>(v6241)
  t664 = extract<39:32>(v6241)
  t665 = extract<31:24>(v6241)
  t666 = extract<23:16>(v6241)
  t667 = extract<15:8>(v6241)
  t668 = extract<63:56>(v6447)
  t669 = extract<55:48>(v6447)
  t670 = extract<47:40>(v6447)
  t671 = extract<39:32>(v6447)
  t672 = extract<31:24>(v6447)
  t673 = extract<23:16>(v6447)
  t674 = extract<15:8>(v6447)
  t675 = extract<63:56>(v6437)
  t676 = extract<55:48>(v6437)
  t677 = extract<47:40>(v6437)
  t678 = extract<39:32>(v6437)
  t679 = extract<31:24>(v6437)
  t680 = extract<23:16>(v6437)
  t681 = extract<15:8>(v6437)
  t682 = extract<63:56>(v6471)
  t683 = extract<55:48>(v6471)
  t684 = extract<47:40>(v6471)
  t685 = extract<39:32>(v6471)
  t686 = extract<31:24>(v6471)
  t687 = extract<23:16>(v6471)
  t688 = extract<15:8>(v6471)
  t689 = extract<63:56>(v6592)
  t690 = extract<55:48>(v6592)
  t691 = extract<47:40>(v6592)
  t692 = extract<39:32>(v6592)
  t693 = extract<31:24>(v6592)
  t694 = extract<23:16>(v6592)
  t695 = extract<15:8>(v6592)
  t696 = extract<63:56>(v6710)
  t697 = extract<55:48>(v6710)
  t698 = extract<47:40>(v6710)
  t699 = extract<39:32>(v6710)
  t700 = extract<31:24>(v6710)
  t701 = extract<23:16>(v6710)
  t702 = extract<15:8>(v6710)
  t703 = extract<63:56>(v6755)
  t704 = extract<55:48>(v6755)
  t705 = extract<47:40>(v6755)
  t706 = extract<39:32>(v6755)
  t707 = extract<31:24>(v6755)
  t708 = extract<23:16>(v6755)
  t709 = extract<15:8>(v6755)
  t710 = extract<63:56>(v6813)
  t711 = extract<55:48>(v6813)
  t712 = extract<47:40>(v6813)
  t713 = extract<39:32>(v6813)
  t714 = extract<31:24>(v6813)
  t715 = extract<23:16>(v6813)
  t716 = extract<15:8>(v6813)
  t717 = extract<63:56>(v6869)
  t718 = extract<55:48>(v6869)
  t719 = extract<47:40>(v6869)
  t720 = extract<39:32>(v6869)
  t721 = extract<31:24>(v6869)
  t722 = extract<23:16>(v6869)
  t723 = extract<15:8>(v6869)
  t724 = extract<63:56>(v7003)
  t725 = extract<55:48>(v7003)
  t726 = extract<47:40>(v7003)
  t727 = extract<39:32>(v7003)
  t728 = extract<31:24>(v7003)
  t729 = extract<23:16>(v7003)
  t730 = extract<15:8>(v7003)
  t731 = extract<63:56>(v7207)
  t732 = extract<55:48>(v7207)
  t733 = extract<47:40>(v7207)
  t734 = extract<39:32>(v7207)
  t735 = extract<31:24>(v7207)
  t736 = extract<23:16>(v7207)
  t737 = extract<15:8>(v7207)
  t738 = (v7472 - v7479)
  t739 = (extract<31:0>(v7491) & extract<31:0>(v7419))
  t740 = extract<63:56>(v7494)
  t741 = extract<55:48>(v7494)
  t742 = extract<47:40>(v7494)
  t743 = extract<39:32>(v7494)
  t744 = extract<31:24>(v7493)
  t745 = extract<23:16>(v7493)
  t746 = extract<15:8>(v7493)
  t747 = extract<63:56>(v7682)
  t748 = extract<55:48>(v7682)
  t749 = extract<47:40>(v7682)
  t750 = extract<39:32>(v7682)
  t751 = extract<31:24>(v7682)
  t752 = extract<23:16>(v7682)
  t753 = extract<15:8>(v7682)
  t754 = (v7842 - v7849)
  t755 = extract<63:56>(v7893)
  t756 = extract<55:48>(v7893)
  t757 = extract<47:40>(v7893)
  t758 = extract<39:32>(v7893)
  t759 = extract<31:24>(v7893)
  t760 = extract<23:16>(v7893)
  t761 = extract<15:8>(v7893)
  t762 = extract<63:56>(v7912)
  t763 = extract<55:48>(v7912)
  t764 = extract<47:40>(v7912)
  t765 = extract<39:32>(v7912)
  t766 = extract<31:24>(v7912)
  t767 = extract<23:16>(v7912)
  t768 = extract<15:8>(v7912)
  t769 = extract<63:56>(v7927)
  t770 = extract<55:48>(v7927)
  t771 = extract<47:40>(v7927)
  t772 = extract<39:32>(v7927)
  t773 = extract<31:24>(v7927)
  t774 = extract<23:16>(v7927)
  t775 = extract<15:8>(v7927)
  t776 = extract<63:56>(v7940)
  t777 = extract<55:48>(v7940)
  t778 = extract<47:40>(v7940)
  t779 = extract<39:32>(v7940)
  t780 = extract<31:24>(v7940)
  t781 = extract<23:16>(v7940)
  t782 = extract<15:8>(v7940)
  t783 = extract<63:56>(v7953)
  t784 = extract<55:48>(v7953)
  t785 = extract<47:40>(v7953)
  t786 = extract<39:32>(v7953)
  t787 = extract<31:24>(v7953)
  t788 = extract<23:16>(v7953)
  t789 = extract<15:8>(v7953)
  t790 = extract<63:56>(v7966)
  t791 = extract<55:48>(v7966)
  t792 = extract<47:40>(v7966)
  t793 = extract<39:32>(v7966)
  t794 = extract<31:24>(v7966)
  t795 = extract<23:16>(v7966)
  t796 = extract<15:8>(v7966)
  t797 = extract<63:56>(v7979)
  t798 = extract<55:48>(v7979)
  t799 = extract<47:40>(v7979)
  t800 = extract<39:32>(v7979)
  t801 = extract<31:24>(v7979)
  t802 = extract<23:16>(v7979)
  t803 = extract<15:8>(v7979)
  t804 = extract<63:56>(v7992)
  t805 = extract<55:48>(v7992)
  t806 = extract<47:40>(v7992)
  t807 = extract<39:32>(v7992)
  t808 = extract<31:24>(v7992)
  t809 = extract<23:16>(v7992)
  t810 = extract<15:8>(v7992)
  t811 = extract<63:56>(v8005)
  t812 = extract<55:48>(v8005)
  t813 = extract<47:40>(v8005)
  t814 = extract<39:32>(v8005)
  t815 = extract<31:24>(v8005)
  t816 = extract<23:16>(v8005)
  t817 = extract<15:8>(v8005)
  t818 = (((v7769 == 1) ? 0x1 : 0x0) & 0x1)
  t819 = zext<?>(v8114)
  t820 = (extract<31:0>(v7872) & v8115)
  t821 = extract<63:56>(v8217)
  t822 = extract<55:48>(v8217)
  t823 = extract<47:40>(v8217)
  t824 = extract<39:32>(v8217)
  t825 = extract<31:24>(v8217)
  t826 = extract<23:16>(v8217)
  t827 = extract<15:8>(v8217)
  t828 = extract<63:56>(v8246)
  t829 = extract<55:48>(v8246)
  t830 = extract<47:40>(v8246)
  t831 = extract<39:32>(v8246)
  t832 = extract<31:24>(v8246)
  t833 = extract<23:16>(v8246)
  t834 = extract<15:8>(v8246)
  t835 = extract<63:56>(v8119)
  t836 = extract<55:48>(v8119)
  t837 = extract<47:40>(v8119)
  t838 = extract<39:32>(v8119)
  t839 = extract<31:24>(v8118)
  t840 = extract<23:16>(v8118)
  t841 = extract<15:8>(v8118)
  t842 = extract<63:56>(v8516)
  t843 = extract<55:48>(v8516)
  t844 = extract<47:40>(v8516)
  t845 = extract<39:32>(v8516)
  t846 = extract<31:24>(v8516)
  t847 = extract<23:16>(v8516)
  t848 = extract<15:8>(v8516)
  t849 = extract<63:56>(v8556)
  t850 = extract<55:48>(v8556)
  t851 = extract<47:40>(v8556)
  t852 = extract<39:32>(v8556)
  t853 = extract<31:24>(v8556)
  t854 = extract<23:16>(v8556)
  t855 = extract<15:8>(v8556)
  t856 = extract<63:56>(v8636)
  t857 = extract<55:48>(v8636)
  t858 = extract<47:40>(v8636)
  t859 = extract<39:32>(v8636)
  t860 = extract<31:24>(v8636)
  t861 = extract<23:16>(v8636)
  t862 = extract<15:8>(v8636)
  t863 = extract<63:56>(v8685)
  t864 = extract<55:48>(v8685)
  t865 = extract<47:40>(v8685)
  t866 = extract<39:32>(v8685)
  t867 = extract<31:24>(v8685)
  t868 = extract<23:16>(v8685)
  t869 = extract<15:8>(v8685)
  t870 = extract<63:56>(v8714)
  t871 = extract<55:48>(v8714)
  t872 = extract<47:40>(v8714)
  t873 = extract<39:32>(v8714)
  t874 = extract<31:24>(v8714)
  t875 = extract<23:16>(v8714)
  t876 = extract<15:8>(v8714)
  t877 = extract<63:56>((v8005 + v8714))
  t878 = extract<55:48>((v8005 + v8714))
  t879 = extract<47:40>((v8005 + v8714))
  t880 = extract<39:32>((v8005 + v8714))
  t881 = extract<31:24>((v8005 + v8714))
  t882 = extract<23:16>((v8005 + v8714))
  t883 = extract<15:8>((v8005 + v8714))
  t884 = extract<63:56>(v8357)
  t885 = extract<55:48>(v8357)
  t886 = extract<47:40>(v8357)
  t887 = extract<39:32>(v8357)
  t888 = extract<31:24>(v8357)
  t889 = extract<23:16>(v8357)
  t890 = extract<15:8>(v8357)
  t891 = (extract<31:0>(v8835) & 0x1)
  t892 = extract<63:56>(v8876)
  t893 = extract<55:48>(v8876)
  t894 = extract<47:40>(v8876)
  t895 = extract<39:32>(v8876)
  t896 = extract<31:24>(v8875)
  t897 = extract<23:16>(v8875)
  t898 = extract<15:8>(v8875)
  t899 = extract<63:56>(v8907)
  t900 = extract<55:48>(v8907)
  t901 = extract<47:40>(v8907)
  t902 = extract<39:32>(v8907)
  t903 = extract<31:24>(v8907)
  t904 = extract<23:16>(v8907)
  t905 = extract<15:8>(v8907)
  t906 = (v9263 - v9270)
  t907 = (((v9199 == 1) ? 0x1 : 0x0) & 0x1)
  t908 = zext<?>(v9329)
  t909 = (extract<31:0>(v9287) & v9330)
  t910 = extract<63:56>(v9433)
  t911 = extract<55:48>(v9433)
  t912 = extract<47:40>(v9433)
  t913 = extract<39:32>(v9433)
  t914 = extract<31:24>(v9433)
  t915 = extract<23:16>(v9433)
  t916 = extract<15:8>(v9433)
  t917 = extract<63:56>(v9691)
  t918 = extract<55:48>(v9691)
  t919 = extract<47:40>(v9691)
  t920 = extract<39:32>(v9691)
  t921 = extract<31:24>(v9691)
  t922 = extract<23:16>(v9691)
  t923 = extract<15:8>(v9691)
  t924 = extract<63:56>(v9885)
  t925 = extract<55:48>(v9885)
  t926 = extract<47:40>(v9885)
  t927 = extract<39:32>(v9885)
  t928 = extract<31:24>(v9885)
  t929 = extract<23:16>(v9885)
  t930 = extract<15:8>(v9885)
  t931 = extract<63:56>(v9637)
  t932 = extract<55:48>(v9637)
  t933 = extract<47:40>(v9637)
  t934 = extract<39:32>(v9637)
  t935 = extract<31:24>(v9637)
  t936 = extract<23:16>(v9637)
  t937 = extract<15:8>(v9637)
  t938 = extract<63:56>(v9909)
  t939 = extract<55:48>(v9909)
  t940 = extract<47:40>(v9909)
  t941 = extract<39:32>(v9909)
  t942 = extract<31:24>(v9909)
  t943 = extract<23:16>(v9909)
  t944 = extract<15:8>(v9909)
  t945 = extract<63:56>(v9836)
  t946 = extract<55:48>(v9836)
  t947 = extract<47:40>(v9836)
  t948 = extract<39:32>(v9836)
  t949 = extract<31:24>(v9836)
  t950 = extract<23:16>(v9836)
  t951 = extract<15:8>(v9836)
  t952 = (((v9881 == 0) ? 0x1 : 0x0) & 0x84)
  t953 = zext<?>(v9949)
  t954 = extract<63:56>(v9966)
  t955 = extract<55:48>(v9966)
  t956 = extract<47:40>(v9966)
  t957 = extract<39:32>(v9966)
  t958 = extract<31:24>(v9966)
  t959 = extract<23:16>(v9966)
  t960 = extract<15:8>(v9966)
  t961 = extract<63:56>(v10017)
  t962 = extract<55:48>(v10017)
  t963 = extract<47:40>(v10017)
  t964 = extract<39:32>(v10017)
  t965 = extract<31:24>(v10017)
  t966 = extract<23:16>(v10017)
  t967 = extract<15:8>(v10017)
  t968 = extract<63:56>(v10212)
  t969 = extract<55:48>(v10212)
  t970 = extract<47:40>(v10212)
  t971 = extract<39:32>(v10212)
  t972 = extract<31:24>(v10212)
  t973 = extract<23:16>(v10212)
  t974 = extract<15:8>(v10212)
  t975 = extract<63:56>(v10267)
  t976 = extract<55:48>(v10267)
  t977 = extract<47:40>(v10267)
  t978 = extract<39:32>(v10267)
  t979 = extract<31:24>(v10267)
  t980 = extract<23:16>(v10267)
  t981 = extract<15:8>(v10267)
  t982 = extract<63:56>(v10528)
  t983 = extract<55:48>(v10528)
  t984 = extract<47:40>(v10528)
  t985 = extract<39:32>(v10528)
  t986 = extract<31:24>(v10528)
  t987 = extract<23:16>(v10528)
  t988 = extract<15:8>(v10528)
  t989 = extract<63:56>(v10544)
  t990 = extract<55:48>(v10544)
  t991 = extract<47:40>(v10544)
  t992 = extract<39:32>(v10544)
  t993 = extract<31:24>(v10544)
  t994 = extract<23:16>(v10544)
  t995 = extract<15:8>(v10544)
  t996 = extract<63:56>(v10502)
  t997 = extract<55:48>(v10502)
  t998 = extract<47:40>(v10502)
  t999 = extract<39:32>(v10502)
  t1000 = extract<31:24>(v10502)
  t1001 = extract<23:16>(v10502)
  t1002 = extract<15:8>(v10502)
  t1003 = extract<63:56>(v10558)
  t1004 = extract<55:48>(v10558)
  t1005 = extract<47:40>(v10558)
  t1006 = extract<39:32>(v10558)
  t1007 = extract<31:24>(v10558)
  t1008 = extract<23:16>(v10558)
  t1009 = extract<15:8>(v10558)
  t1010 = extract<63:56>(v10536)
  t1011 = extract<55:48>(v10536)
  t1012 = extract<47:40>(v10536)
  t1013 = extract<39:32>(v10536)
  t1014 = extract<31:24>(v10536)
  t1015 = extract<23:16>(v10536)
  t1016 = extract<15:8>(v10536)
  t1017 = extract<7:0>(v10781)
  t1018 = (0x2 * extract<7:0>(v10781))
  t1019 = (0x3 * extract<7:0>(v10781))
  t1020 = (0x4 * extract<7:0>(v10781))
  t1021 = (0x5 * extract<7:0>(v10781))
  t1022 = (0x6 * extract<7:0>(v10781))
  t1023 = (0x7 * extract<7:0>(v10781))
  t1024 = (0x8 * extract<7:0>(v10781))
  t1025 = (0x9 * extract<7:0>(v10781))
  t1026 = (0xa * extract<7:0>(v10781))
  t1027 = (0xb * extract<7:0>(v10781))
  t1028 = (0xc * extract<7:0>(v10781))
  t1029 = (0xd * extract<7:0>(v10781))
  t1030 = (0xe * extract<7:0>(v10781))
  t1031 = (0xf * extract<7:0>(v10781))
  t1032 = (0x10 * extract<7:0>(v10781))
  t1033 = (0x11 * extract<7:0>(v10781))
  t1034 = (0x12 * extract<7:0>(v10781))
  t1035 = (0x13 * extract<7:0>(v10781))
  t1036 = (0x14 * extract<7:0>(v10781))
  t1037 = (0x15 * extract<7:0>(v10781))
  t1038 = (0x16 * extract<7:0>(v10781))
  t1039 = (0x17 * extract<7:0>(v10781))
  t1040 = (0x18 * extract<7:0>(v10781))
  t1041 = (0x19 * extract<7:0>(v10781))
  t1042 = (0x1a * extract<7:0>(v10781))
  t1043 = (0x1b * extract<7:0>(v10781))
  t1044 = (0x1c * extract<7:0>(v10781))
  t1045 = (0x1d * extract<7:0>(v10781))
  t1046 = (0x1e * extract<7:0>(v10781))
  t1047 = (0x1f * extract<7:0>(v10781))
  t1048 = (0x20 * extract<7:0>(v10781))
  t1049 = (0x21 * extract<7:0>(v10781))
  t1050 = (0x22 * extract<7:0>(v10781))
  t1051 = (0x23 * extract<7:0>(v10781))
  t1052 = (0x24 * extract<7:0>(v10781))
  t1053 = (0x25 * extract<7:0>(v10781))
  t1054 = (0x26 * extract<7:0>(v10781))
  t1055 = (0x27 * extract<7:0>(v10781))
  t1056 = (0x28 * extract<7:0>(v10781))
  t1057 = (0x29 * extract<7:0>(v10781))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181140e65: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d55381: mov rbp, rsp
    rbp = v2770;

    // 0x180d5538b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180d55393: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180d553ce: mov rsi, rdx
    rsi = v2794;

    // 0x180d553d5: mov r8, rdi
    r8 = v2854;

    // 0x180d553dc: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180d553ee: mov rcx, rdi
    rcx = v2873;

    // 0x180d553f1: mov r13, rdi
    r13 = v2873;

    // 0x180d55408: imul rdi, r8
    rdi = v2906;

    // 0x180d55416: mov r10, rdx
    r10 = v2869;

    // 0x180d55419: xor r10, r9
    r10 = v2918;

    // 0x180d55420: mov rcx, r10
    rcx = v2929;

    // 0x180d55427: mov r8, r10
    r8 = v2929;

    // 0x180d55448: mov r10, rdx
    r10 = v2869;

    // 0x180d5544b: xor r10, r9
    r10 = v2985;

    // 0x180d55452: mov rcx, r10
    rcx = v2996;

    // 0x180d55459: mov rdi, r10
    rdi = v2996;

    // 0x180d55460: shr rdi, cl
    rdi = v3011;

    // 0x180d55477: mov r10, rdx
    r10 = v2869;

    // 0x180d5547e: xor r10, r9
    r10 = v3043;

    // 0x180d55485: mov rcx, r10
    rcx = v3065;

    // 0x180d5548c: mov rbx, r10
    rbx = v3065;

    // 0x180d55493: shr rbx, cl
    rbx = v3080;

    // 0x180d554e9: or r8, rcx
    r8 = v3096;

    // 0x180d554fa: mov r8, rdx
    r8 = v2869;

    // 0x180d554fd: xor r8, rcx
    r8 = v3197;

    // 0x180d55504: mov rdx, rcx
    rdx = v3197;

    // 0x180d55507: mov rcx, r8
    rcx = v3208;

    // 0x180d5550e: mov r10, r8
    r10 = v3208;

    // 0x180d5552f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180d55537: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180d55540: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180d55549: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180d55555: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180d55561: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180d5556d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d5557c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180d55597: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d555a6: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180d555d6: mov rdi, r9
    rdi = v3152;

    // 0x180d555d9: imul rax, rcx
    rax = v3436;

    // 0x180d555f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2822;

    // 0x180d555f7: or rcx, rdx
    rcx = v3461;

    // 0x180d5560a: add r11, rbx
    r11 = v3511;

    // 0x180d55617: mov rbx, r8
    rbx = v3412;

    // 0x180d5561a: xor rbx, r10
    rbx = v3527;

    // 0x180d55621: mov rcx, rbx
    rcx = v3538;

    // 0x180d55628: mov rax, rbx
    rax = v3538;

    // 0x180d55643: mov r12, r8
    r12 = v3412;

    // 0x180d55646: xor r12, r15
    r12 = v3574;

    // 0x180d5564d: mov rcx, r12
    rcx = v3596;

    // 0x180d55654: mov rbx, r12
    rbx = v3596;

    // 0x180d55676: mov r15, r8
    r15 = v3412;

    // 0x180d55679: xor r15, r10
    r15 = v3647;

    // 0x180d55680: mov rcx, r15
    rcx = v3658;

    // 0x180d55687: mov r12, r15
    r12 = v3658;

    // 0x180d556c2: mov rbx, r8
    rbx = v3412;

    // 0x180d556c5: xor rbx, r10
    rbx = v3730;

    // 0x180d556cc: mov rcx, rbx
    rcx = v3741;

    // 0x180d556d3: mov r12, rbx
    r12 = v3741;

    // 0x180d556fe: mov r9, rsi
    r9 = v2852;

    // 0x180d55744: mov r15, r8
    r15 = v3412;

    // 0x180d5574b: mov r12, r8
    r12 = v3412;

    // 0x180d557c0: mov rax, r8
    rax = v3412;

    // 0x180d557d9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2852;

    // 0x180d55805: imul r11, rax
    r11 = v4132;

    // 0x180d5580f: mov r13, qword ptr [rbp - 8]
    r13 = v3418;

    // 0x180d55813: imul r14, r13
    r14 = v4144;

    // 0x180d5582f: mov r15, qword ptr [rbp - 0x38]
    r15 = v2854;

    // 0x180d55837: sub rbx, rax
    rbx = v4237;

    // 0x180d55840: add r10, rax
    r10 = v4275;

    // 0x180d55852: mov rdx, r8
    rdx = v3412;

    // 0x180d55855: xor rdx, rax
    rdx = v4295;

    // 0x180d5585c: mov rcx, rdx
    rcx = v4306;

    // 0x180d55863: mov rsi, rdx
    rsi = v4306;

    // 0x180d5586d: add r10, rbx
    r10 = v4283;

    // 0x180d55870: mov r9, r8
    r9 = v3412;

    // 0x180d5587d: xor r9, rbx
    r9 = v4345;

    // 0x180d55884: mov rcx, r9
    rcx = v4354;

    // 0x180d5588b: mov r11, r9
    r11 = v4354;

    // 0x180d558bd: mov r9, r8
    r9 = v3412;

    // 0x180d558c0: xor r9, rax
    r9 = v4422;

    // 0x180d558c7: mov rcx, r9
    rcx = v4433;

    // 0x180d558ce: mov r11, r9
    r11 = v4433;

    // 0x180d558f9: mov r11, r8
    r11 = v3412;

    // 0x180d558fc: xor r11, rax
    r11 = v4489;

    // 0x180d55903: mov rcx, r11
    rcx = v4500;

    // 0x180d5590a: mov rbx, r11
    rbx = v4500;

    // 0x180d5593d: xor r8, r9
    r8 = v4572;

    // 0x180d55944: mov rcx, r8
    rcx = v4581;

    // 0x180d5594b: mov r11, r8
    r11 = v4581;

    // 0x180d55976: mov r8, rcx
    r8 = v4642;

    // 0x180d5598a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2869;

    // 0x180d5598e: xor rsi, rax
    rsi = v4662;

    // 0x180d55995: mov rcx, rsi
    rcx = v4673;

    // 0x180d5599c: mov r9, rsi
    r9 = v4673;

    // 0x180d559cd: sub rsi, rdx
    rsi = v4755;

    // 0x180d559d0: imul rsi, rax
    rsi = v4757;

    // 0x180d559d4: add rsi, rdx
    rsi = v4765;

    // 0x180d559d7: mov rax, r9
    rax = v4713;

    // 0x180d559e7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3280;

    // 0x180d559eb: mov r9, rdx
    r9 = v4789;

    // 0x180d559ee: xor r9, r8
    r9 = t1;

    // 0x180d559f1: imul r9, r8
    r9 = t2;

    // 0x180d559f5: mov rcx, r9
    rcx = v4800;

    // 0x180d559f8: shr rcx, 0x3c
    rcx = t3;

    // 0x180d559fc: mov rdi, r9
    rdi = v4800;

    // 0x180d559ff: shr rdi, 0x20
    rdi = t4;

    // 0x180d55a03: shr rdi, cl
    rdi = t5;

    // 0x180d55a13: xor rdi, r9
    rdi = t6;

    // 0x180d55a16: imul rdi, r8
    rdi = t7;

    // 0x180d55a24: mov r8, rdx
    r8 = v4789;

    // 0x180d55a27: xor r8, rax
    r8 = t8;

    // 0x180d55a2a: imul r8, rax
    r8 = t9;

    // 0x180d55a2e: mov rcx, r8
    rcx = v4861;

    // 0x180d55a31: shr rcx, 0x3c
    rcx = t10;

    // 0x180d55a35: mov r9, r8
    r9 = v4861;

    // 0x180d55a38: shr r9, 0x20
    r9 = t11;

    // 0x180d55a3c: shr r9, cl
    r9 = t12;

    // 0x180d55a3f: xor r9, r8
    r9 = t13;

    // 0x180d55a42: imul r9, rax
    r9 = t14;

    // 0x180d55a46: xor r9, rdi
    r9 = t15;

    // 0x180d55a53: xor r8, r9
    r8 = t16;

    // 0x180d55a60: mov r11, rdx
    r11 = v4789;

    // 0x180d55a63: xor r11, r9
    r11 = t17;

    // 0x180d55a66: imul r11, r9
    r11 = t18;

    // 0x180d55a6a: mov rcx, r11
    rcx = v4928;

    // 0x180d55a6d: shr rcx, 0x3c
    rcx = t19;

    // 0x180d55a71: mov rax, r11
    rax = v4928;

    // 0x180d55a74: shr rax, 0x20
    rax = t20;

    // 0x180d55a78: shr rax, cl
    rax = t21;

    // 0x180d55a7b: xor rax, r11
    rax = t22;

    // 0x180d55a7e: imul rax, r9
    rax = t23;

    // 0x180d55a82: xor rax, rdi
    rax = t24;

    // 0x180d55a8f: mov r11, rdx
    r11 = v4789;

    // 0x180d55a92: xor r11, r9
    r11 = t25;

    // 0x180d55a95: imul r11, r9
    r11 = t26;

    // 0x180d55a99: mov rcx, r11
    rcx = v4986;

    // 0x180d55a9c: shr rcx, 0x3c
    rcx = t27;

    // 0x180d55aa0: mov r14, r11
    r14 = v4986;

    // 0x180d55aa3: shr r14, 0x20
    r14 = t28;

    // 0x180d55aa7: shr r14, cl
    r14 = t29;

    // 0x180d55ab4: xor rcx, rax
    rcx = t30;

    // 0x180d55ab7: or rcx, r8
    rcx = t31;

    // 0x180d55aba: xor r14, r11
    r14 = t32;

    // 0x180d55abd: imul r14, r9
    r14 = t33;

    // 0x180d55ac1: xor r14, rdi
    r14 = t34;

    // 0x180d55ace: xor rax, r14
    rax = t35;

    // 0x180d55ad1: mov r8, r13
    r8 = v4213;

    // 0x180d55ad4: mov r11, r15
    r11 = v4253;

    // 0x180d55ade: imul rbx, r8
    rbx = v4831;

    // 0x180d55ae5: or rax, rcx
    rax = t36;

    // 0x180d55ae8: sete r8b
    r8 = t37;

    // 0x180d55aec: mov r14, r8
    r14 = v5098;

    // 0x180d55af9: xor rdx, rax
    rdx = t38;

    // 0x180d55afc: imul rdx, rax
    rdx = t39;

    // 0x180d55b00: mov rcx, rdx
    rcx = v5111;

    // 0x180d55b03: shr rcx, 0x3c
    rcx = t40;

    // 0x180d55b07: mov r9, rdx
    r9 = v5111;

    // 0x180d55b0a: shr r9, 0x20
    r9 = t41;

    // 0x180d55b0e: shr r9, cl
    r9 = t42;

    // 0x180d55b11: and r14d, r11d
    r14 = t43;

    // 0x180d55b14: mov r15, r14
    r15 = v5141;

    // 0x180d55b1b: xor r9, rdx
    r9 = t44;

    // 0x180d55b1e: imul r9, rax
    r9 = t45;

    // 0x180d55b22: xor r9, rdi
    r9 = t46;

    // 0x180d55b28: sub r9, rbx
    r9 = t47;

    // 0x180d55b35: add rsi, r9
    rsi = t48;

    // 0x180d55b42: mov r8, qword ptr [rbp - 0x58]
    r8 = v2869;

    // 0x180d55b46: mov r9, r8
    r9 = v5207;

    // 0x180d55b49: xor r9, rdi
    r9 = v5205;

    // 0x180d55b50: mov rcx, r9
    rcx = v5218;

    // 0x180d55b57: mov rax, r9
    rax = v5218;

    // 0x180d55b6b: mov r14, r8
    r14 = v5207;

    // 0x180d55b6e: mov rdx, r8
    rdx = v5207;

    // 0x180d55b71: xor r14, r11
    r14 = v5247;

    // 0x180d55b78: mov rcx, r14
    rcx = v5260;

    // 0x180d55b7f: mov r8, r14
    r8 = v5260;

    // 0x180d55bb1: mov r9, rdx
    r9 = v5251;

    // 0x180d55bb4: xor r9, rax
    r9 = v5327;

    // 0x180d55bbb: mov rcx, r9
    rcx = v5338;

    // 0x180d55bc2: mov r11, r9
    r11 = v5338;

    // 0x180d55be3: imul rsi, r15
    rsi = t49;

    // 0x180d55bea: mov r13, r12
    r13 = v4123;

    // 0x180d55bed: mov r14, qword ptr [rbp - 0x30]
    r14 = v3461;

    // 0x180d55bf4: lea r9, [rbx + rsi]
    r9 = t50;

    // 0x180d55c02: sub r11, r9
    r11 = t51;

    // 0x180d55c27: mov r14, rdx
    r14 = v5251;

    // 0x180d55c2a: xor r14, rax
    r14 = v5456;

    // 0x180d55c31: mov rcx, r14
    rcx = v5467;

    // 0x180d55c38: mov r15, r14
    r15 = v5467;

    // 0x180d55c65: mov r15, qword ptr [rax + r10]
    r15 = v3832;

    // 0x180d55c6c: mov rax, rcx
    rax = v5535;

    // 0x180d55c79: mov r14, rdx
    r14 = v5251;

    // 0x180d55c7c: xor r14, r10
    r14 = v5539;

    // 0x180d55c83: mov rcx, r14
    rcx = v5550;

    // 0x180d55c8a: mov r12, r14
    r12 = v5550;

    // 0x180d55ca8: mov rcx, r12
    rcx = v5610;

    // 0x180d55cae: sub rcx, rsi
    rcx = t52;

    // 0x180d55cb1: sub rcx, r11
    rcx = v5627;

    // 0x180d55cbe: add rdx, rcx
    rdx = t53;

    // 0x180d55cc1: add r9, qword ptr [rbp - 0x80]
    r9 = t54;

    // 0x180d55cc5: add r9, r11
    r9 = v5653;

    // 0x180d55cd2: add rcx, r9
    rcx = t55;

    // 0x180d55cd9: add rcx, rdx
    rcx = v5671;

    // 0x180d55cfa: or r14, qword ptr [rbp - 0x10]
    r14 = v2822;

    // 0x180d55d16: mov rsi, r15
    rsi = v5533;

    // 0x180d55d21: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3358;

    // 0x180d55d25: imul rdx, rsi
    rdx = t56;

    // 0x180d55d29: add rdx, r8
    rdx = v5758;

    // 0x180d55d2c: mov rax, qword ptr [rbp - 0x40]
    rax = v4180;

    // 0x180d55d30: imul rdx, rax
    rdx = v5762;

    // 0x180d55d3b: sub r8, rdx
    r8 = t57;

    // 0x180d55d45: lea rdx, [r8 + rsi]
    rdx = t58;

    // 0x180d55d49: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4642;

    // 0x180d55d5b: add rcx, r8
    rcx = t59;

    // 0x180d55d5e: sub rcx, rdx
    rcx = v5825;

    // 0x180d55d6b: add rdx, rcx
    rdx = t60;

    // 0x180d55d72: mov rcx, rsi
    rcx = v5756;

    // 0x180d55d75: sub rcx, r15
    rcx = v5862;

    // 0x180d55d78: mov rdx, rax
    rdx = v5770;

    // 0x180d55d7b: or rdx, r9
    rdx = v5872;

    // 0x180d55d7e: imul rdx, rcx
    rdx = v5864;

    // 0x180d55d82: mov r13, rdx
    r13 = v5881;

    // 0x180d55d93: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3293;

    // 0x180d55d97: sub rdx, r15
    rdx = v5897;

    // 0x180d55d9a: mov r8, qword ptr [rbp - 8]
    r8 = v5062;

    // 0x180d55d9e: imul rdi, r8
    rdi = v5889;

    // 0x180d55dc1: add rbx, rcx
    rbx = v5930;

    // 0x180d55dc4: mov r10, qword ptr [rbp - 0x28]
    r10 = v4737;

    // 0x180d55dc8: imul rbx, r10
    rbx = v5932;

    // 0x180d55ddc: imul r11, r8
    r11 = v5956;

    // 0x180d55de4: mov rax, qword ptr [rbp - 0x18]
    rax = v5141;

    // 0x180d55de8: or r8, rax
    r8 = t61;

    // 0x180d55df2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5423;

    // 0x180d55df9: or r14, rsi
    r14 = v5999;

    // 0x180d55dfc: or r14, qword ptr [rbp - 0x38]
    r14 = v5581;

    // 0x180d55e00: or r14, r8
    r14 = v5981;

    // 0x180d55e0a: imul rdx, r14
    rdx = t62;

    // 0x180d55e0e: add rdx, r15
    rdx = v6033;

    // 0x180d55e15: add r13, r15
    r13 = v5885;

    // 0x180d55e18: mov r8, r13
    r8 = v6056;

    // 0x180d55e30: mov rdx, r15
    rdx = v5533;

    // 0x180d55e48: mov r14, qword ptr [rbp - 0x48]
    r14 = v3358;

    // 0x180d55e4c: imul r15, r14
    r15 = t63;

    // 0x180d55e50: add r15, r13
    r15 = v6104;

    // 0x180d55e53: imul r15, qword ptr [rbp - 0x40]
    r15 = v6108;

    // 0x180d55e68: mov r12, rdx
    r12 = v6130;

    // 0x180d55e7b: imul rdx, rax
    rdx = t64;

    // 0x180d55e83: sub rcx, rdx
    rcx = t65;

    // 0x180d55e90: add rax, rcx
    rax = t66;

    // 0x180d55e93: mov rdx, rsi
    rdx = v5999;

    // 0x180d55e9e: sub rcx, rax
    rcx = v6173;

    // 0x180d55eab: add rax, rcx
    rax = t67;

    // 0x180d55eb2: mov r11, r10
    r11 = v5940;

    // 0x180d55eb5: mov rax, qword ptr [rbp - 0x10]
    rax = v5843;

    // 0x180d55eb9: imul rax, r10
    rax = v6239;

    // 0x180d55ec1: sub r13, r15
    r13 = t68;

    // 0x180d55ec4: mov rax, r14
    rax = v6102;

    // 0x180d55ec7: add rax, r13
    rax = t69;

    // 0x180d55ee7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3332;

    // 0x180d55efd: imul rcx, rsi
    rcx = t70;

    // 0x180d55f0b: mov r14, r9
    r14 = v6308;

    // 0x180d55f12: add rcx, r9
    rcx = v6316;

    // 0x180d55f15: mov rax, qword ptr [rbp - 0x58]
    rax = v2869;

    // 0x180d55f19: lea rsi, [rcx + rax]
    rsi = v6328;

    // 0x180d55f1d: imul rsi, r10
    rsi = v6338;

    // 0x180d55f21: mov r10, rax
    r10 = v6336;

    // 0x180d55f24: sub r10, r8
    r10 = t71;

    // 0x180d55f27: imul r10, r11
    r10 = v6346;

    // 0x180d55f2b: or r11, rdx
    r11 = v6237;

    // 0x180d55f2e: mov r8, qword ptr [rbp - 0x38]
    r8 = v5581;

    // 0x180d55f32: or r11, r8
    r11 = v6358;

    // 0x180d55f3d: mov rdi, qword ptr [rbp - 8]
    rdi = v6218;

    // 0x180d55f49: or r8, rdx
    r8 = v6191;

    // 0x180d55f4c: add r13, rax
    r13 = v6256;

    // 0x180d55f51: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3280;

    // 0x180d55f55: sub rax, rdx
    rax = t72;

    // 0x180d55f5c: add rax, rdx
    rax = v6423;

    // 0x180d55f5f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2673;

    // 0x180d55f63: mov r12, qword ptr [rbp - 0x30]
    r12 = v5683;

    // 0x180d55f6e: mov rax, qword ptr [rbp - 0x60]
    rax = v6037;

    // 0x180d55f76: mov rax, qword ptr [rbp - 0xf8]
    rax = v3319;

    // 0x180d55f7d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5787;

    // 0x180d55f84: add rax, rdx
    rax = t73;

    // 0x180d55f87: add rdx, qword ptr [rbp - 0xf0]
    rdx = t74;

    // 0x180d55f8e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5772;

    // 0x180d55f95: add r12, qword ptr [rbp - 0x50]
    r12 = v6504;

    // 0x180d55f99: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5810;

    // 0x180d55fa0: sub rax, rdi
    rax = v6488;

    // 0x180d55fa3: sub rdx, rdi
    rdx = v6496;

    // 0x180d55fa6: add r12, rdi
    r12 = v6506;

    // 0x180d55fa9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6241;

    // 0x180d55fad: sub rax, rdi
    rax = t75;

    // 0x180d55fb0: sub rdx, rdi
    rdx = t76;

    // 0x180d55fb3: add r12, rdi
    r12 = t77;

    // 0x180d55fb6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5981;

    // 0x180d55fbd: imul rax, rdi
    rax = t78;

    // 0x180d55fc1: sub rdx, rax
    rdx = t79;

    // 0x180d55fc4: add r12, rax
    r12 = t80;

    // 0x180d55fcb: add r12, rdx
    r12 = v6580;

    // 0x180d55fce: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x180d55fe3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3332;

    // 0x180d55fe7: imul rax, rdx
    rax = t81;

    // 0x180d55ff9: add r14, rax
    r14 = v6624;

    // 0x180d55ffc: imul rdx, r12
    rdx = t82;

    // 0x180d56000: sub r9, rsi
    r9 = t83;

    // 0x180d56003: add r9, rdx
    r9 = t84;

    // 0x180d56006: add rcx, qword ptr [rbp - 0x100]
    rcx = t85;

    // 0x180d5600d: sub rcx, rsi
    rcx = t86;

    // 0x180d56010: add rsi, r14
    rsi = t87;

    // 0x180d56013: imul r9, rdi
    r9 = t88;

    // 0x180d56017: sub rcx, r9
    rcx = t89;

    // 0x180d5601a: add rsi, r9
    rsi = t90;

    // 0x180d56021: add rsi, rcx
    rsi = v6698;

    // 0x180d56024: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x180d56030: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3345;

    // 0x180d56037: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t91;

    // 0x180d56048: add rax, rcx
    rax = t92;

    // 0x180d5604b: imul rax, qword ptr [rbp - 0xa0]
    rax = t93;

    // 0x180d56053: add rax, qword ptr [rbp - 0xe0]
    rax = v6751;

    // 0x180d56062: or r8, rdi
    r8 = v6566;

    // 0x180d56065: mov rax, qword ptr [rbp - 0x110]
    rax = v3384;

    // 0x180d5606c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6056;

    // 0x180d56073: sub rax, rcx
    rax = t94;

    // 0x180d56076: sub rax, r10
    rax = t95;

    // 0x180d56079: imul rax, r8
    rax = t96;

    // 0x180d5607d: add r10, rcx
    r10 = t97;

    // 0x180d56080: add r10, rax
    r10 = t98;

    // 0x180d5608b: or r11, rdi
    r11 = t99;

    // 0x180d5608e: mov rax, qword ptr [rbp - 0x48]
    rax = v6274;

    // 0x180d56092: sub r13, rax
    r13 = v6413;

    // 0x180d56095: imul r13, r11
    r13 = t100;

    // 0x180d56099: add r15, qword ptr [rbp - 0xb0]
    r15 = v6116;

    // 0x180d560a0: add r15, rax
    r15 = v6853;

    // 0x180d560a3: add r15, r13
    r15 = t101;

    // 0x180d560ae: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5909;

    // 0x180d560c6: add rax, qword ptr [rbp - 0x28]
    rax = v6900;

    // 0x180d560d2: mov rax, qword ptr [rbp - 0x98]
    rax = v6291;

    // 0x180d560d9: add rax, qword ptr [rbp - 0x118]
    rax = v3306;

    // 0x180d560e7: add rbx, qword ptr [rbp - 0x40]
    rbx = t102;

    // 0x180d560eb: add rbx, qword ptr [rbp - 0x18]
    rbx = v6953;

    // 0x180d560ef: add rbx, qword ptr [rbp - 8]
    rbx = v6961;

    // 0x180d560fd: add rax, rbx
    rax = t103;

    // 0x180d56100: add rax, qword ptr [rbp - 0x30]
    rax = t104;

    // 0x180d5610b: pop rbp
    rbp = v2057;

    // 0x18124c30d: mov rbp, rsp
    rbp = v7008;

    // 0x18124c317: mov r13, r12
    r13 = v6718;

    // 0x18124c31a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18124c326: mov r14, qword ptr [r12 + 0x198]
    r14 = v6908;

    // 0x18124c351: mov rsi, rcx
    rsi = v7078;

    // 0x18124c35f: mov rax, rdx
    rax = v7032;

    // 0x18124c382: imul rdx, rsi
    rdx = v7124;

    // 0x18124c39d: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x18124c3cf: mov r8, r10
    r8 = v7166;

    // 0x18124c3d2: mov r15, r10
    r15 = v7166;

    // 0x18124c3d5: xor r8, rax
    r8 = t105;

    // 0x18124c3d8: imul r8, rax
    r8 = t106;

    // 0x18124c3dc: mov rcx, r8
    rcx = v7216;

    // 0x18124c3df: shr rcx, 0x3c
    rcx = t107;

    // 0x18124c3e3: mov r10, r8
    r10 = v7216;

    // 0x18124c3e6: shr r10, 0x20
    r10 = t108;

    // 0x18124c3ea: shr r10, cl
    r10 = t109;

    // 0x18124c3ed: xor r10, r8
    r10 = t110;

    // 0x18124c3fa: mov rbx, r15
    rbx = v7207;

    // 0x18124c3fd: xor rbx, r11
    rbx = t111;

    // 0x18124c400: imul rbx, r11
    rbx = t112;

    // 0x18124c404: mov rcx, rbx
    rcx = v7263;

    // 0x18124c407: shr rcx, 0x3c
    rcx = t113;

    // 0x18124c40b: mov r8, rbx
    r8 = v7263;

    // 0x18124c40e: shr r8, 0x20
    r8 = t114;

    // 0x18124c412: shr r8, cl
    r8 = t115;

    // 0x18124c415: imul r10, rax
    r10 = t116;

    // 0x18124c419: xor r8, rbx
    r8 = t117;

    // 0x18124c41c: imul r8, r11
    r8 = t118;

    // 0x18124c420: xor r8, r10
    r8 = t119;

    // 0x18124c42d: mov r11, r15
    r11 = v7207;

    // 0x18124c434: xor r11, rax
    r11 = t120;

    // 0x18124c437: imul r11, rax
    r11 = t121;

    // 0x18124c43b: mov rcx, r11
    rcx = v7336;

    // 0x18124c43e: shr rcx, 0x3c
    rcx = t122;

    // 0x18124c442: mov rbx, r11
    rbx = v7336;

    // 0x18124c445: shr rbx, 0x20
    rbx = t123;

    // 0x18124c449: shr rbx, cl
    rbx = t124;

    // 0x18124c456: xor rcx, r8
    rcx = t125;

    // 0x18124c459: xor rbx, r11
    rbx = t126;

    // 0x18124c45c: imul rbx, rax
    rbx = t127;

    // 0x18124c460: xor rbx, r10
    rbx = t128;

    // 0x18124c46d: xor r8, rbx
    r8 = t129;

    // 0x18124c470: imul r9, rsi
    r9 = v7195;

    // 0x18124c476: or r8, rcx
    r8 = t130;

    // 0x18124c479: sete al
    rax = t131;

    // 0x18124c486: mov r11, r15
    r11 = v7207;

    // 0x18124c489: xor r11, r8
    r11 = t132;

    // 0x18124c48c: imul r11, r8
    r11 = t133;

    // 0x18124c490: mov rcx, r11
    rcx = v7432;

    // 0x18124c493: shr rcx, 0x3c
    rcx = t134;

    // 0x18124c497: mov rbx, r11
    rbx = v7432;

    // 0x18124c49a: shr rbx, 0x20
    rbx = t135;

    // 0x18124c49e: shr rbx, cl
    rbx = t136;

    // 0x18124c4a1: xor rbx, r11
    rbx = t137;

    // 0x18124c4a4: imul rbx, r8
    rbx = t138;

    // 0x18124c4a8: xor rbx, r10
    rbx = t139;

    // 0x18124c4bd: sete cl
    rcx = t140;

    // 0x18124c4c0: and ecx, eax
    rcx = t141;

    // 0x18124c4d0: mov r8, r14
    r8 = v7045;

    // 0x18124c4f1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6869;

    // 0x18124c503: mov rbx, rcx
    rbx = v7558;

    // 0x18124c506: mov rsi, rcx
    rsi = v7558;

    // 0x18124c509: xor rbx, rax
    rbx = t142;

    // 0x18124c50c: imul rbx, rax
    rbx = t143;

    // 0x18124c510: mov rcx, rbx
    rcx = v7573;

    // 0x18124c513: shr rcx, 0x3c
    rcx = t144;

    // 0x18124c517: mov r11, rbx
    r11 = v7573;

    // 0x18124c51a: shr r11, 0x20
    r11 = t145;

    // 0x18124c51e: shr r11, cl
    r11 = t146;

    // 0x18124c52b: mov r15, rsi
    r15 = v7564;

    // 0x18124c52e: xor r15, r14
    r15 = t147;

    // 0x18124c531: imul r15, r14
    r15 = t148;

    // 0x18124c535: mov rcx, r15
    rcx = v7613;

    // 0x18124c538: shr rcx, 0x3c
    rcx = t149;

    // 0x18124c53c: mov r12, r15
    r12 = v7613;

    // 0x18124c53f: shr r12, 0x20
    r12 = t150;

    // 0x18124c543: shr r12, cl
    r12 = t151;

    // 0x18124c546: xor r11, rbx
    r11 = t152;

    // 0x18124c549: imul r11, rax
    r11 = t153;

    // 0x18124c54d: xor r12, r15
    r12 = t154;

    // 0x18124c550: imul r12, r14
    r12 = t155;

    // 0x18124c554: xor r12, r11
    r12 = t156;

    // 0x18124c561: xor rax, r12
    rax = t157;

    // 0x18124c56e: mov r12, rsi
    r12 = v7564;

    // 0x18124c571: mov r14, rsi
    r14 = v7564;

    // 0x18124c574: xor r14, rbx
    r14 = t158;

    // 0x18124c577: imul r14, rbx
    r14 = t159;

    // 0x18124c57b: mov rcx, r14
    rcx = v7693;

    // 0x18124c57e: shr rcx, 0x3c
    rcx = t160;

    // 0x18124c582: mov r15, r14
    r15 = v7693;

    // 0x18124c585: shr r15, 0x20
    r15 = t161;

    // 0x18124c589: shr r15, cl
    r15 = t162;

    // 0x18124c58c: xor r15, r14
    r15 = t163;

    // 0x18124c58f: imul r15, rbx
    r15 = t164;

    // 0x18124c593: xor r15, r11
    r15 = t165;

    // 0x18124c5a0: xor rcx, r15
    rcx = t166;

    // 0x18124c5a3: mov rsi, r8
    rsi = v7514;

    // 0x18124c5ae: or rcx, rax
    rcx = t167;

    // 0x18124c5b1: sete al
    rax = t168;

    // 0x18124c5be: mov r14, r12
    r14 = v7682;

    // 0x18124c5c5: xor r14, rbx
    r14 = t169;

    // 0x18124c5c8: imul r14, rbx
    r14 = t170;

    // 0x18124c5cc: mov rcx, r14
    rcx = v7795;

    // 0x18124c5cf: shr rcx, 0x3c
    rcx = t171;

    // 0x18124c5d3: mov r15, r14
    r15 = v7795;

    // 0x18124c5d6: shr r15, 0x20
    r15 = t172;

    // 0x18124c5da: shr r15, cl
    r15 = t173;

    // 0x18124c5dd: xor r15, r14
    r15 = t174;

    // 0x18124c5e0: imul r15, rbx
    r15 = t175;

    // 0x18124c5e4: and al, dil
    rax = t176;

    // 0x18124c5e7: xor r15, r11
    r15 = t177;

    // 0x18124c604: sete bl
    rbx = t178;

    // 0x18124c607: mov r15, rbx
    r15 = v7870;

    // 0x18124c614: mov r14, qword ptr [rbp - 0x68]
    r14 = v7494;

    // 0x18124c618: imul rdx, r14
    rdx = t179;

    // 0x18124c623: add rdx, qword ptr [r13 + 0x50]
    rdx = t180;

    // 0x18124c62e: mov rdx, qword ptr [r13]
    rdx = v6447;

    // 0x18124c636: mov rdx, qword ptr [r13 + 8]
    rdx = v6437;

    // 0x18124c63a: mov r8, qword ptr [r13 + 0x38]
    r8 = v6471;

    // 0x18124c645: mov r8, qword ptr [r13 + 0x78]
    r8 = v6592;

    // 0x18124c650: mov r8, qword ptr [r13 + 0x80]
    r8 = v6710;

    // 0x18124c65b: mov r8, qword ptr [r13 + 0xc8]
    r8 = v6755;

    // 0x18124c669: mov r8, qword ptr [r13 + 0x120]
    r8 = v6813;

    // 0x18124c677: mov rbx, qword ptr [r13 + 0x178]
    rbx = v2057;

    // 0x18124c685: mov r8, qword ptr [r13 + 0xf0]
    r8 = v2247;

    // 0x18124c6a5: mov r13, rsi
    r13 = v7749;

    // 0x18124c6a8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7032;

    // 0x18124c6bf: mov bl, byte ptr [rbp - 2]
    rbx = t181;

    // 0x18124c6c2: or bl, byte ptr [rbp - 0x10]
    rbx = t182;

    // 0x18124c6c8: imul r9, rdi
    r9 = v8062;

    // 0x18124c6e0: movzx eax, al
    rax = t183;

    // 0x18124c6e3: and r15d, eax
    r15 = t184;

    // 0x18124c6f0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7207;

    // 0x18124c6f4: xor rsi, rax
    rsi = t185;

    // 0x18124c6f7: imul rsi, rax
    rsi = t186;

    // 0x18124c6fb: mov rcx, rsi
    rcx = v8137;

    // 0x18124c6fe: shr rcx, 0x3c
    rcx = t187;

    // 0x18124c702: mov rdi, rsi
    rdi = v8137;

    // 0x18124c705: shr rdi, 0x20
    rdi = t188;

    // 0x18124c709: shr rdi, cl
    rdi = t189;

    // 0x18124c70c: xor rdi, rsi
    rdi = t190;

    // 0x18124c70f: mov r8, rdi
    r8 = v8166;

    // 0x18124c71c: xor r12, rsi
    r12 = t191;

    // 0x18124c71f: imul r12, rsi
    r12 = t192;

    // 0x18124c723: mov rcx, r12
    rcx = v8184;

    // 0x18124c726: shr rcx, 0x3c
    rcx = t193;

    // 0x18124c72a: mov r9, r12
    r9 = v8184;

    // 0x18124c72d: shr r9, 0x20
    r9 = t194;

    // 0x18124c731: shr r9, cl
    r9 = t195;

    // 0x18124c734: imul r8, rax
    r8 = t196;

    // 0x18124c738: xor r8, r10
    r8 = t197;

    // 0x18124c742: xor r9, r12
    r9 = t198;

    // 0x18124c745: imul r9, rsi
    r9 = t199;

    // 0x18124c749: xor r9, r11
    r9 = t200;

    // 0x18124c75d: add rax, r8
    rax = t201;

    // 0x18124c760: imul rax, r14
    rax = t202;

    // 0x18124c764: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7545;

    // 0x18124c76b: mov r12, r13
    r12 = v8040;

    // 0x18124c77c: sub rcx, rax
    rcx = t203;

    // 0x18124c77f: imul rcx, rsi
    rcx = v8302;

    // 0x18124c783: add rcx, rax
    rcx = t204;

    // 0x18124c786: mov rax, r9
    rax = v8246;

    // 0x18124c789: sub rax, rcx
    rax = t205;

    // 0x18124c796: add rbx, rax
    rbx = t206;

    // 0x18124c799: imul rbx, r15
    rbx = t207;

    // 0x18124c7a4: add rbx, rcx
    rbx = t208;

    // 0x18124c7b1: mov rdi, rdx
    rdi = v7925;

    // 0x18124c7b4: xor rdi, rsi
    rdi = t209;

    // 0x18124c7b7: imul rdi, rsi
    rdi = t210;

    // 0x18124c7bb: mov rcx, rdi
    rcx = v8376;

    // 0x18124c7be: shr rcx, 0x3c
    rcx = t211;

    // 0x18124c7c2: mov rax, rdi
    rax = v8376;

    // 0x18124c7c5: shr rax, 0x20
    rax = t212;

    // 0x18124c7c9: shr rax, cl
    rax = t213;

    // 0x18124c7cc: xor rax, rdi
    rax = t214;

    // 0x18124c7d9: mov r10, rdx
    r10 = v7925;

    // 0x18124c7dc: xor r10, r9
    r10 = t215;

    // 0x18124c7df: imul r10, r9
    r10 = t216;

    // 0x18124c7e3: mov rcx, r10
    rcx = v8423;

    // 0x18124c7e6: shr rcx, 0x3c
    rcx = t217;

    // 0x18124c7ea: mov rdi, r10
    rdi = v8423;

    // 0x18124c7ed: shr rdi, 0x20
    rdi = t218;

    // 0x18124c7f1: shr rdi, cl
    rdi = t219;

    // 0x18124c7f4: imul rax, rsi
    rax = t220;

    // 0x18124c7f8: xor rdi, r10
    rdi = t221;

    // 0x18124c7fb: imul rdi, r9
    rdi = t222;

    // 0x18124c7ff: xor rdi, rax
    rdi = t223;

    // 0x18124c80c: mov r9, rdx
    r9 = v7925;

    // 0x18124c80f: xor r9, rsi
    r9 = t224;

    // 0x18124c812: imul r9, rsi
    r9 = t225;

    // 0x18124c816: mov rcx, r9
    rcx = v8485;

    // 0x18124c819: shr rcx, 0x3c
    rcx = t226;

    // 0x18124c81d: mov r10, r9
    r10 = v8485;

    // 0x18124c820: shr r10, 0x20
    r10 = t227;

    // 0x18124c824: shr r10, cl
    r10 = t228;

    // 0x18124c831: xor rcx, rdi
    rcx = t229;

    // 0x18124c834: mov r8, rcx
    r8 = v8516;

    // 0x18124c83e: xor r10, r9
    r10 = t230;

    // 0x18124c841: imul r10, rsi
    r10 = t231;

    // 0x18124c845: xor r10, rax
    r10 = t232;

    // 0x18124c852: xor rcx, r10
    rcx = t233;

    // 0x18124c855: mov r11, rcx
    r11 = v8556;

    // 0x18124c869: mov rdi, rdx
    rdi = v7925;

    // 0x18124c86c: xor rdi, rsi
    rdi = t234;

    // 0x18124c86f: imul rdi, rsi
    rdi = t235;

    // 0x18124c873: mov rcx, rdi
    rcx = v8587;

    // 0x18124c876: shr rcx, 0x3c
    rcx = t236;

    // 0x18124c87a: mov r9, rdi
    r9 = v8587;

    // 0x18124c87d: shr r9, 0x20
    r9 = t237;

    // 0x18124c881: shr r9, cl
    r9 = t238;

    // 0x18124c884: xor r9, rdi
    r9 = t239;

    // 0x18124c887: imul r9, rsi
    r9 = t240;

    // 0x18124c88b: xor r9, rax
    r9 = t241;

    // 0x18124c898: xor rcx, r9
    rcx = t242;

    // 0x18124c89b: mov r9, rcx
    r9 = v8636;

    // 0x18124c8a5: mov cl, byte ptr [rbp - 0x28]
    rcx = t243;

    // 0x18124c8a8: or cl, byte ptr [rbp - 1]
    rcx = t244;

    // 0x18124c8b3: or r13, r15
    r13 = v8119;

    // 0x18124c8b6: mov r14, r13
    r14 = v8674;

    // 0x18124c8b9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7953;

    // 0x18124c8bd: imul r14, rcx
    r14 = t245;

    // 0x18124c8d3: imul rdi, rcx
    rdi = t246;

    // 0x18124c8e1: imul r14, rcx
    r14 = t247;

    // 0x18124c8e5: add rdi, r14
    rdi = t248;

    // 0x18124c8f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7078;

    // 0x18124c90e: sub r10, rbx
    r10 = t249;

    // 0x18124c918: imul r10, rcx
    r10 = v8785;

    // 0x18124c91c: mov rcx, r11
    rcx = v8563;

    // 0x18124c91f: or rcx, r8
    rcx = t250;

    // 0x18124c924: or rcx, r9
    rcx = t251;

    // 0x18124c927: sete sil
    rsi = t252;

    // 0x18124c92b: mov r8, rsi
    r8 = v8833;

    // 0x18124c938: xor rdx, rsi
    rdx = t253;

    // 0x18124c93b: imul rdx, rsi
    rdx = t254;

    // 0x18124c93f: mov rcx, rdx
    rcx = v8846;

    // 0x18124c942: shr rcx, 0x3c
    rcx = t255;

    // 0x18124c946: mov r9, rdx
    r9 = v8846;

    // 0x18124c949: shr r9, 0x20
    r9 = t256;

    // 0x18124c94d: shr r9, cl
    r9 = t257;

    // 0x18124c950: and r8d, edi
    r8 = t258;

    // 0x18124c953: mov r11, r8
    r11 = v8876;

    // 0x18124c95a: xor r9, rdx
    r9 = t259;

    // 0x18124c95d: imul r9, rsi
    r9 = t260;

    // 0x18124c961: xor r9, rax
    r9 = t261;

    // 0x18124c96b: mov rax, r9
    rax = v8907;

    // 0x18124c96e: sub rax, rbx
    rax = t262;

    // 0x18124c971: sub rax, r10
    rax = t263;

    // 0x18124c97e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7682;

    // 0x18124c982: mov rdi, r9
    rdi = v8945;

    // 0x18124c985: xor rdi, rsi
    rdi = t264;

    // 0x18124c988: imul rdi, rsi
    rdi = t265;

    // 0x18124c98c: mov rcx, rdi
    rcx = v8956;

    // 0x18124c98f: shr rcx, 0x3c
    rcx = t266;

    // 0x18124c993: mov rdx, rdi
    rdx = v8956;

    // 0x18124c996: shr rdx, 0x20
    rdx = t267;

    // 0x18124c99a: shr rdx, cl
    rdx = t268;

    // 0x18124c9a7: add r8, rax
    r8 = t269;

    // 0x18124c9aa: xor rdx, rdi
    rdx = t270;

    // 0x18124c9ad: imul rdx, rsi
    rdx = t271;

    // 0x18124c9bb: mov rdi, r9
    rdi = v8945;

    // 0x18124c9be: xor rdi, rsi
    rdi = t272;

    // 0x18124c9c1: imul rdi, rsi
    rdi = t273;

    // 0x18124c9c5: mov rcx, rdi
    rcx = v9017;

    // 0x18124c9c8: shr rcx, 0x3c
    rcx = t274;

    // 0x18124c9cc: mov rax, rdi
    rax = v9017;

    // 0x18124c9cf: shr rax, 0x20
    rax = t275;

    // 0x18124c9d3: shr rax, cl
    rax = t276;

    // 0x18124c9d6: xor rax, rdi
    rax = t277;

    // 0x18124c9d9: imul rax, rsi
    rax = t278;

    // 0x18124c9dd: xor rdx, rax
    rdx = t279;

    // 0x18124c9ea: xor rdi, rdx
    rdi = t280;

    // 0x18124c9f7: mov rsi, r9
    rsi = v8945;

    // 0x18124c9fa: mov r15, r9
    r15 = v8945;

    // 0x18124c9fd: xor rsi, rdx
    rsi = t281;

    // 0x18124ca00: imul rsi, rdx
    rsi = t282;

    // 0x18124ca04: mov rcx, rsi
    rcx = v9086;

    // 0x18124ca07: shr rcx, 0x3c
    rcx = t283;

    // 0x18124ca0b: mov rbx, rsi
    rbx = v9086;

    // 0x18124ca0e: shr rbx, 0x20
    rbx = t284;

    // 0x18124ca12: shr rbx, cl
    rbx = t285;

    // 0x18124ca15: xor rbx, rsi
    rbx = t286;

    // 0x18124ca18: imul rbx, rdx
    rbx = t287;

    // 0x18124ca1c: xor rbx, rax
    rbx = t288;

    // 0x18124ca29: xor rcx, rbx
    rcx = t289;

    // 0x18124ca2c: imul r8, r11
    r8 = t290;

    // 0x18124ca30: mov r9, qword ptr [rbp - 0x10]
    r9 = v7153;

    // 0x18124ca3a: lea rdx, [r10 + r8]
    rdx = t291;

    // 0x18124ca3e: add rdx, qword ptr [rbp - 0x48]
    rdx = t292;

    // 0x18124ca4c: sub rsi, rdx
    rsi = t293;

    // 0x18124ca57: imul rsi, r11
    rsi = v9169;

    // 0x18124ca5b: or rcx, rdi
    rcx = t294;

    // 0x18124ca5e: sete bl
    rbx = t295;

    // 0x18124ca6b: mov r12, r15
    r12 = v9077;

    // 0x18124ca6e: mov r11, r15
    r11 = v9077;

    // 0x18124ca71: xor r12, rdi
    r12 = t296;

    // 0x18124ca74: imul r12, rdi
    r12 = t297;

    // 0x18124ca78: mov rcx, r12
    rcx = v9216;

    // 0x18124ca7b: shr rcx, 0x3c
    rcx = t298;

    // 0x18124ca7f: mov r15, r12
    r15 = v9216;

    // 0x18124ca82: shr r15, 0x20
    r15 = t299;

    // 0x18124ca86: shr r15, cl
    r15 = t300;

    // 0x18124ca89: and bl, r9b
    rbx = t301;

    // 0x18124ca8c: xor r15, r12
    r15 = t302;

    // 0x18124ca8f: imul r15, rdi
    r15 = t303;

    // 0x18124ca93: xor r15, rax
    r15 = t304;

    // 0x18124caa6: sete r12b
    r12 = t305;

    // 0x18124cab4: mov rdi, r11
    rdi = v9207;

    // 0x18124cab7: xor rdi, r15
    rdi = t306;

    // 0x18124caba: imul rdi, r15
    rdi = t307;

    // 0x18124cabe: mov rcx, rdi
    rcx = v9300;

    // 0x18124cac1: shr rcx, 0x3c
    rcx = t308;

    // 0x18124cac5: mov r9, rdi
    r9 = v9300;

    // 0x18124cac8: shr r9, 0x20
    r9 = t309;

    // 0x18124cacc: shr r9, cl
    r9 = t310;

    // 0x18124cacf: movzx ecx, bl
    rcx = t311;

    // 0x18124cad2: and r12d, ecx
    r12 = t312;

    // 0x18124cad5: xor r9, rdi
    r9 = t313;

    // 0x18124cad8: imul r9, r15
    r9 = t314;

    // 0x18124cadc: xor r9, rax
    r9 = t315;

    // 0x18124cadf: mov rax, r9
    rax = v9352;

    // 0x18124cae2: sub rax, qword ptr [rbp - 0x48]
    rax = t316;

    // 0x18124cae6: sub rax, r10
    rax = t317;

    // 0x18124cae9: sub rax, r8
    rax = t318;

    // 0x18124caec: sub rax, rsi
    rax = t319;

    // 0x18124caf9: add rcx, rax
    rcx = t320;

    // 0x18124cafc: add rdx, qword ptr [rbp - 0x70]
    rdx = t321;

    // 0x18124cb00: add rdx, rsi
    rdx = t322;

    // 0x18124cb0d: add rax, rdx
    rax = t323;

    // 0x18124cb10: imul rcx, r12
    rcx = t324;

    // 0x18124cb14: add rax, rcx
    rax = t325;

    // 0x18124cb28: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7927;

    // 0x18124cb2f: imul rax, rsi
    rax = t326;

    // 0x18124cb33: imul r13, rsi
    r13 = t327;

    // 0x18124cb41: mov r8, r13
    r8 = v9467;

    // 0x18124cb44: imul r8, r10
    r8 = t328;

    // 0x18124cb48: add r8, rax
    r8 = t329;

    // 0x18124cb55: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8287;

    // 0x18124cb6d: imul rdi, rsi
    rdi = t330;

    // 0x18124cb88: mov rbx, rdx
    rbx = v9538;

    // 0x18124cb8e: add rbx, rdi
    rbx = t331;

    // 0x18124cb9b: imul r13, rax
    r13 = t332;

    // 0x18124cb9f: mov rcx, rsi
    rcx = v9461;

    // 0x18124cba2: imul rcx, r10
    rcx = t333;

    // 0x18124cba6: add rbx, r13
    rbx = t334;

    // 0x18124cba9: add rcx, r13
    rcx = t335;

    // 0x18124cbac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8876;

    // 0x18124cbb0: or rdi, qword ptr [rbp - 0x28]
    rdi = t336;

    // 0x18124cbb4: imul rbx, rdi
    rbx = t337;

    // 0x18124cbb8: add r8, rbx
    r8 = t338;

    // 0x18124cbbb: sub rcx, rbx
    rcx = t339;

    // 0x18124cbbe: mov rbx, rcx
    rbx = v9612;

    // 0x18124cbc1: mov rcx, r12
    rcx = v9334;

    // 0x18124cbc4: mov r10, qword ptr [rbp - 0x18]
    r10 = v9177;

    // 0x18124cbc8: or rcx, r10
    rcx = t340;

    // 0x18124cbcb: imul rbx, rcx
    rbx = t341;

    // 0x18124cbcf: add rbx, r8
    rbx = t342;

    // 0x18124cbd2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7940;

    // 0x18124cbd9: mov r13, qword ptr [rbp - 0xc0]
    r13 = v7979;

    // 0x18124cbe0: sub r13, r8
    r13 = t343;

    // 0x18124cbe3: imul r13, rdi
    r13 = t344;

    // 0x18124cbe7: mov rax, qword ptr [rbp - 0x38]
    rax = v8018;

    // 0x18124cbeb: sub rax, r8
    rax = t345;

    // 0x18124cbee: add r8, r13
    r8 = t346;

    // 0x18124cbf1: sub rax, r13
    rax = t347;

    // 0x18124cbf4: imul rax, rcx
    rax = t348;

    // 0x18124cbf8: add rax, r8
    rax = t349;

    // 0x18124cc0c: mov rax, qword ptr [rbp - 0x58]
    rax = v7953;

    // 0x18124cc10: imul rsi, rax
    rsi = t350;

    // 0x18124cc14: mov r13, rsi
    r13 = v9721;

    // 0x18124cc17: mov r8, qword ptr [rbp - 0x80]
    r8 = v8685;

    // 0x18124cc25: imul r8, rsi
    r8 = t351;

    // 0x18124cc29: add r8, r13
    r8 = t352;

    // 0x18124cc2c: mov r13, r8
    r13 = v9735;

    // 0x18124cc3f: add r8, qword ptr [rbp - 0x88]
    r8 = t353;

    // 0x18124cc46: imul r8, rdi
    r8 = t354;

    // 0x18124cc4a: imul rax, rsi
    rax = t355;

    // 0x18124cc4e: sub r14, r8
    r14 = t356;

    // 0x18124cc51: add r14, rax
    r14 = t357;

    // 0x18124cc54: mov rdi, qword ptr [rbp - 0x60]
    rdi = t358;

    // 0x18124cc58: sub rdi, r8
    rdi = t359;

    // 0x18124cc5b: add r8, r13
    r8 = t360;

    // 0x18124cc5e: imul rdi, r10
    rdi = v9796;

    // 0x18124cc62: sub r14, rdi
    r14 = t361;

    // 0x18124cc65: add r8, rdi
    r8 = t362;

    // 0x18124cc68: imul r14, r12
    r14 = t363;

    // 0x18124cc6c: add r8, r14
    r8 = t364;

    // 0x18124cc6f: mov r14, qword ptr [rbp - 0x98]
    r14 = v8636;

    // 0x18124cc76: or r14, qword ptr [rbp - 0xa0]
    r14 = t365;

    // 0x18124cc7d: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7966;

    // 0x18124cc84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7682;

    // 0x18124cc88: sub r13, rsi
    r13 = t366;

    // 0x18124cc8b: mov dil, byte ptr [rbp - 2]
    rdi = t367;

    // 0x18124cc96: or r14, qword ptr [rbp - 0xa8]
    r14 = t368;

    // 0x18124cc9d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7030;

    // 0x18124cca4: mov rax, qword ptr [rbp - 0x10]
    rax = v9433;

    // 0x18124ccaf: mov rax, qword ptr [rbp - 0x38]
    rax = v9691;

    // 0x18124ccbe: setne bl
    rbx = t369;

    // 0x18124ccc1: or bl, dil
    rbx = t369;

    // 0x18124ccc4: and bl, r10b
    rbx = t370;

    // 0x18124ccc7: movzx edi, bl
    rdi = t371;

    // 0x18124ccca: or rdi, rcx
    rdi = t372;

    // 0x18124cccd: mov rcx, r13
    rcx = v9857;

    // 0x18124ccd0: imul rcx, rdi
    rcx = t373;

    // 0x18124ccd4: add rcx, rsi
    rcx = t374;

    // 0x18124ccde: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7992;

    // 0x18124cce5: sub rcx, qword ptr [rbp - 0x30]
    rcx = t375;

    // 0x18124cce9: sub rcx, r15
    rcx = t376;

    // 0x18124ccf6: add rax, rcx
    rax = t377;

    // 0x18124ccf9: imul rax, rdi
    rax = t378;

    // 0x18124ccfd: add rax, rdx
    rax = t379;

    // 0x18124cd11: mov r10, qword ptr [rbp - 0x70]
    r10 = v7912;

    // 0x18124cd15: sub rcx, r10
    rcx = t380;

    // 0x18124cd18: mov r8, qword ptr [rbp - 0x68]
    r8 = v7494;

    // 0x18124cd1c: imul rcx, r8
    rcx = t381;

    // 0x18124cd2a: sub rax, rcx
    rax = t382;

    // 0x18124cd2d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8280;

    // 0x18124cd31: imul rax, rbx
    rax = v10056;

    // 0x18124cd35: add rax, rcx
    rax = t383;

    // 0x18124cd38: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8246;

    // 0x18124cd3f: sub rdx, rax
    rdx = t384;

    // 0x18124cd4c: add rcx, rdx
    rcx = t385;

    // 0x18124cd4f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8119;

    // 0x18124cd56: imul rcx, rsi
    rcx = t386;

    // 0x18124cd5a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8907;

    // 0x18124cd61: sub rdx, rax
    rdx = t387;

    // 0x18124cd64: sub rdx, rcx
    rdx = t388;

    // 0x18124cd67: mov rdi, rdx
    rdi = v10114;

    // 0x18124cd74: add rdx, rdi
    rdx = t389;

    // 0x18124cd77: mov r11, qword ptr [rbp - 0x20]
    r11 = v8876;

    // 0x18124cd7b: imul rdx, r11
    rdx = t390;

    // 0x18124cd7f: sub r9, rax
    r9 = t391;

    // 0x18124cd82: sub r9, rcx
    r9 = t392;

    // 0x18124cd85: sub r9, rdx
    r9 = t393;

    // 0x18124cd92: add rdi, r9
    rdi = t394;

    // 0x18124cd95: add rax, r10
    rax = t395;

    // 0x18124cd98: add rax, rcx
    rax = t396;

    // 0x18124cd9b: add rax, rdx
    rax = t397;

    // 0x18124cda8: add rcx, rax
    rcx = t398;

    // 0x18124cdab: imul rdi, r12
    rdi = t399;

    // 0x18124cdaf: add rcx, rdi
    rcx = t400;

    // 0x18124cde5: add rax, r10
    rax = t401;

    // 0x18124cde8: add rax, qword ptr [rbp - 0xe8]
    rax = t402;

    // 0x18124ce00: imul rcx, r8
    rcx = t403;

    // 0x18124ce0e: add rax, rcx
    rax = t404;

    // 0x18124ce11: imul rax, rbx
    rax = v10294;

    // 0x18124ce15: sub rcx, rax
    rcx = t405;

    // 0x18124ce18: mov r10, rsi
    r10 = v10098;

    // 0x18124ce1b: imul r10, rcx
    r10 = t406;

    // 0x18124ce1f: sub rcx, r10
    rcx = t407;

    // 0x18124ce2c: add rdx, rcx
    rdx = t408;

    // 0x18124ce2f: imul rdx, qword ptr [rbp - 0x28]
    rdx = v10330;

    // 0x18124ce34: sub rcx, rdx
    rcx = t409;

    // 0x18124ce41: add rdi, rcx
    rdi = t410;

    // 0x18124ce44: imul rdi, r11
    rdi = t411;

    // 0x18124ce48: sub rcx, rdi
    rcx = t412;

    // 0x18124ce55: add r8, rcx
    r8 = t413;

    // 0x18124ce58: imul r8, qword ptr [rbp - 0x18]
    r8 = v10374;

    // 0x18124ce5d: sub rcx, r8
    rcx = t414;

    // 0x18124ce6a: add r9, rcx
    r9 = t415;

    // 0x18124ce6d: imul r9, r12
    r9 = t416;

    // 0x18124ce71: add rax, qword ptr [rbp - 0xf8]
    rax = t417;

    // 0x18124ce78: add rax, r10
    rax = t418;

    // 0x18124ce7b: add rax, rdx
    rax = t419;

    // 0x18124ce7e: add rax, rdi
    rax = t420;

    // 0x18124ce81: add rax, r8
    rax = t421;

    // 0x18124ce84: add rax, r9
    rax = t422;

    // 0x18124ce91: add rcx, rax
    rcx = t423;

    // 0x18124ce94: add rcx, qword ptr [rbp - 0x10]
    rcx = t424;

    // 0x18124ce98: mov r12, r14
    r12 = v9883;

    // 0x18124cea2: pop rbp
    rbp = v7003;

    // 0x1803a7bd1: mov rsp, r12
    rsp = v10474;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6437;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9637;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9909;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9836;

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
    r9 = v9966;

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
    rsi = v6813;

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
    rax = v6869;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10017;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v10516;

    // 0x18019f210: mov r8, rcx
    r8 = v10516;

    // 0x18019f213: imul r8, rax
    r8 = t425;

    // 0x18019f217: mov r14, r8
    r14 = v10654;

    // 0x18019f21a: shr r14, 0x20
    r14 = t426;

    // 0x18019f21e: mov rcx, r8
    rcx = v10654;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t427;

    // 0x18019f225: shr r14, cl
    r14 = t428;

    // 0x18019f228: mov rsi, rdx
    rsi = v10518;

    // 0x18019f22b: xor r14, r8
    r14 = t429;

    // 0x18019f22e: imul r14, rax
    r14 = t430;

    // 0x18019f232: xor r14, rdi
    r14 = t431;

    // 0x18019f23f: imul rax, r14
    rax = t432;

    // 0x18019f24a: neg rax
    rax = t433;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t434;

    // 0x18019f266: neg rax
    rax = t435;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t436;

    // 0x18019f282: neg rax
    rax = t437;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t438;

    // 0x18019f2a1: xor r8, rdi
    r8 = t439;

    // 0x18019f2a4: xor r8, rax
    r8 = t440;

    // 0x18019f2b1: imul rax, r14
    rax = t441;

    // 0x18019f2bc: sub r9, rax
    r9 = t442;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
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
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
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
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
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
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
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
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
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
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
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
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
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
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x18039cf80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181140e76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181140e87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d55380: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d553b4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xab529088d9b85093;

    // 0x180d553bb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2822;

    // 0x180d553cb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xab529088d9b85094;

    // 0x180d553d8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2854;

    // 0x180d553f4: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2873;

    // 0x180d5547a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2869;

    // 0x180d554ba: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3032;

    // 0x180d554d5: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180d5552c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d55533: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3267;

    // 0x180d5553c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t527;
    *(uint8_t*)0x7fff001fedc6 = t528;
    *(uint8_t*)0x7fff001fedc5 = t529;
    *(uint8_t*)0x7fff001fedc4 = t530;
    *(uint8_t*)0x7fff001fedc3 = t531;
    *(uint8_t*)0x7fff001fedc2 = t532;
    *(uint8_t*)0x7fff001fedc1 = t533;
    *(uint64_t*)0x7fff001fedc0 = v3280;

    // 0x180d55545: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t534;
    *(uint8_t*)0x7fff001fedd6 = t535;
    *(uint8_t*)0x7fff001fedd5 = t536;
    *(uint8_t*)0x7fff001fedd4 = t537;
    *(uint8_t*)0x7fff001fedd3 = t538;
    *(uint8_t*)0x7fff001fedd2 = t539;
    *(uint8_t*)0x7fff001fedd1 = t540;
    *(uint64_t*)0x7fff001fedd0 = v3293;

    // 0x180d5554e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3306;

    // 0x180d5555a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t541;
    *(uint8_t*)0x7fff001fed3e = t542;
    *(uint8_t*)0x7fff001fed3d = t543;
    *(uint8_t*)0x7fff001fed3c = t544;
    *(uint8_t*)0x7fff001fed3b = t545;
    *(uint8_t*)0x7fff001fed3a = t546;
    *(uint8_t*)0x7fff001fed39 = t547;
    *(uint64_t*)0x7fff001fed38 = v3319;

    // 0x180d55569: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v3332;

    // 0x180d55575: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t555;
    *(uint8_t*)0x7fff001fed2e = t556;
    *(uint8_t*)0x7fff001fed2d = t557;
    *(uint8_t*)0x7fff001fed2c = t558;
    *(uint8_t*)0x7fff001fed2b = t559;
    *(uint8_t*)0x7fff001fed2a = t560;
    *(uint8_t*)0x7fff001fed29 = t561;
    *(uint64_t*)0x7fff001fed28 = v3345;

    // 0x180d55584: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t562;
    *(uint8_t*)0x7fff001fedee = t563;
    *(uint8_t*)0x7fff001feded = t564;
    *(uint8_t*)0x7fff001fedec = t565;
    *(uint8_t*)0x7fff001fedeb = t566;
    *(uint8_t*)0x7fff001fedea = t567;
    *(uint8_t*)0x7fff001fede9 = t568;
    *(uint64_t*)0x7fff001fede8 = v3358;

    // 0x180d55590: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3371;

    // 0x180d5559f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t569;
    *(uint8_t*)0x7fff001fed26 = t570;
    *(uint8_t*)0x7fff001fed25 = t571;
    *(uint8_t*)0x7fff001fed24 = t572;
    *(uint8_t*)0x7fff001fed23 = t573;
    *(uint8_t*)0x7fff001fed22 = t574;
    *(uint8_t*)0x7fff001fed21 = t575;
    *(uint64_t*)0x7fff001fed20 = v3384;

    // 0x180d555ae: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t576;
    *(uint8_t*)0x7fff001fed36 = t577;
    *(uint8_t*)0x7fff001fed35 = t578;
    *(uint8_t*)0x7fff001fed34 = t579;
    *(uint8_t*)0x7fff001fed33 = t580;
    *(uint8_t*)0x7fff001fed32 = t581;
    *(uint8_t*)0x7fff001fed31 = t582;
    *(uint64_t*)0x7fff001fed30 = v3397;

    // 0x180d555ce: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3418;

    // 0x180d555e9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfca3f4618eb98af4;

    // 0x180d555ef: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3461;

    // 0x180d5563f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180d55701: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2852;

    // 0x180d55708: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3812;

    // 0x180d5571c: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3832;

    // 0x180d5577b: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180d5578c: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3832;

    // 0x180d5579b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d557ad: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d55801: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4180;

    // 0x180d55969: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x641b4d33e99733b5;

    // 0x180d55979: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4642;

    // 0x180d559b1: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4713;

    // 0x180d559bf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4737;

    // 0x180d55ada: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5062;

    // 0x180d55b11: and r14d, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x180d55b17: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t584;
    *(uint8_t*)0x7fff001fee1e = t585;
    *(uint8_t*)0x7fff001fee1d = t586;
    *(uint8_t*)0x7fff001fee1c = t587;
    *(uint8_t*)0x7fff001fee1b = t588;
    *(uint8_t*)0x7fff001fee1a = t589;
    *(uint8_t*)0x7fff001fee19 = t590;
    *(uint64_t*)0x7fff001fee18 = v5141;

    // 0x180d55c08: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5423;

    // 0x180d55c58: cmp r15, rax
    *(bytes<0>*)<sym> = 0x69c9c5b20f2407b2;

    // 0x180d55c9a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5581;

    // 0x180d55cdc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t591;
    *(uint8_t*)0x7fff001fee06 = t592;
    *(uint8_t*)0x7fff001fee05 = t593;
    *(uint8_t*)0x7fff001fee04 = t594;
    *(uint8_t*)0x7fff001fee03 = t595;
    *(uint8_t*)0x7fff001fee02 = t596;
    *(uint8_t*)0x7fff001fee01 = t597;
    *(uint64_t*)0x7fff001fee00 = v5683;

    // 0x180d55d1d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5741;

    // 0x180d55d34: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t598;
    *(uint8_t*)0x7fff001fed6e = t599;
    *(uint8_t*)0x7fff001fed6d = t600;
    *(uint8_t*)0x7fff001fed6c = t601;
    *(uint8_t*)0x7fff001fed6b = t602;
    *(uint8_t*)0x7fff001fed6a = t603;
    *(uint8_t*)0x7fff001fed69 = t604;
    *(uint64_t*)0x7fff001fed68 = v5772;

    // 0x180d55d3e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t605;
    *(uint8_t*)0x7fff001fed7e = t606;
    *(uint8_t*)0x7fff001fed7d = t607;
    *(uint8_t*)0x7fff001fed7c = t608;
    *(uint8_t*)0x7fff001fed7b = t609;
    *(uint8_t*)0x7fff001fed7a = t610;
    *(uint8_t*)0x7fff001fed79 = t611;
    *(uint64_t*)0x7fff001fed78 = v5787;

    // 0x180d55d54: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5810;

    // 0x180d55d6e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
    *(uint64_t*)0x7fff001fee20 = v5843;

    // 0x180d55da2: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5909;

    // 0x180d55de0: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5964;

    // 0x180d55deb: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t619;
    *(uint8_t*)0x7fff001feda6 = t620;
    *(uint8_t*)0x7fff001feda5 = t621;
    *(uint8_t*)0x7fff001feda4 = t622;
    *(uint8_t*)0x7fff001feda3 = t623;
    *(uint8_t*)0x7fff001feda2 = t624;
    *(uint8_t*)0x7fff001feda1 = t625;
    *(uint64_t*)0x7fff001feda0 = v5981;

    // 0x180d55e03: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t626;
    *(uint8_t*)0x7fff001fed96 = t627;
    *(uint8_t*)0x7fff001fed95 = t628;
    *(uint8_t*)0x7fff001fed94 = t629;
    *(uint8_t*)0x7fff001fed93 = t630;
    *(uint8_t*)0x7fff001fed92 = t631;
    *(uint8_t*)0x7fff001fed91 = t632;
    *(uint64_t*)0x7fff001fed90 = v6015;

    // 0x180d55e11: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t633;
    *(uint8_t*)0x7fff001fedd6 = t634;
    *(uint8_t*)0x7fff001fedd5 = t635;
    *(uint8_t*)0x7fff001fedd4 = t636;
    *(uint8_t*)0x7fff001fedd3 = t637;
    *(uint8_t*)0x7fff001fedd2 = t638;
    *(uint8_t*)0x7fff001fedd1 = t639;
    *(uint64_t*)0x7fff001fedd0 = v6037;

    // 0x180d55e1b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t640;
    *(uint8_t*)0x7fff001fedae = t641;
    *(uint8_t*)0x7fff001fedad = t642;
    *(uint8_t*)0x7fff001fedac = t643;
    *(uint8_t*)0x7fff001fedab = t644;
    *(uint8_t*)0x7fff001fedaa = t645;
    *(uint8_t*)0x7fff001feda9 = t646;
    *(uint64_t*)0x7fff001feda8 = v6056;

    // 0x180d55e41: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v6087;

    // 0x180d55e7f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t647;
    *(uint8_t*)0x7fff001fedf6 = t648;
    *(uint8_t*)0x7fff001fedf5 = t649;
    *(uint8_t*)0x7fff001fedf4 = t650;
    *(uint8_t*)0x7fff001fedf3 = t651;
    *(uint8_t*)0x7fff001fedf2 = t652;
    *(uint8_t*)0x7fff001fedf1 = t653;
    *(uint64_t*)0x7fff001fedf0 = v6158;

    // 0x180d55e9a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6193;

    // 0x180d55eae: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t654;
    *(uint8_t*)0x7fff001fee2e = t655;
    *(uint8_t*)0x7fff001fee2d = t656;
    *(uint8_t*)0x7fff001fee2c = t657;
    *(uint8_t*)0x7fff001fee2b = t658;
    *(uint8_t*)0x7fff001fee2a = t659;
    *(uint8_t*)0x7fff001fee29 = t660;
    *(uint64_t*)0x7fff001fee28 = v6218;

    // 0x180d55ebd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t661;
    *(uint8_t*)0x7fff001fee26 = t662;
    *(uint8_t*)0x7fff001fee25 = t663;
    *(uint8_t*)0x7fff001fee24 = t664;
    *(uint8_t*)0x7fff001fee23 = t665;
    *(uint8_t*)0x7fff001fee22 = t666;
    *(uint8_t*)0x7fff001fee21 = t667;
    *(uint64_t*)0x7fff001fee20 = v6241;

    // 0x180d55ece: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6274;

    // 0x180d55ee0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6291;

    // 0x180d55f39: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6374;

    // 0x180d55f45: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6391;

    // 0x180d55f67: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t668;
    *(uint8_t*)0x7fff001fee46 = t669;
    *(uint8_t*)0x7fff001fee45 = t670;
    *(uint8_t*)0x7fff001fee44 = t671;
    *(uint8_t*)0x7fff001fee43 = t672;
    *(uint8_t*)0x7fff001fee42 = t673;
    *(uint8_t*)0x7fff001fee41 = t674;
    *(uint64_t*)0x7fff001fee40 = v6447;

    // 0x180d55f6a: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t675;
    *(uint8_t*)0x7fff001fee4e = t676;
    *(uint8_t*)0x7fff001fee4d = t677;
    *(uint8_t*)0x7fff001fee4c = t678;
    *(uint8_t*)0x7fff001fee4b = t679;
    *(uint8_t*)0x7fff001fee4a = t680;
    *(uint8_t*)0x7fff001fee49 = t681;
    *(uint64_t*)0x7fff001fee48 = v6437;

    // 0x180d55f72: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t682;
    *(uint8_t*)0x7fff001fee7e = t683;
    *(uint8_t*)0x7fff001fee7d = t684;
    *(uint8_t*)0x7fff001fee7c = t685;
    *(uint8_t*)0x7fff001fee7b = t686;
    *(uint8_t*)0x7fff001fee7a = t687;
    *(uint8_t*)0x7fff001fee79 = t688;
    *(uint64_t*)0x7fff001fee78 = v6471;

    // 0x180d55fd2: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t689;
    *(uint8_t*)0x7fff001feebe = t690;
    *(uint8_t*)0x7fff001feebd = t691;
    *(uint8_t*)0x7fff001feebc = t692;
    *(uint8_t*)0x7fff001feebb = t693;
    *(uint8_t*)0x7fff001feeba = t694;
    *(uint8_t*)0x7fff001feeb9 = t695;
    *(uint64_t*)0x7fff001feeb8 = v6592;

    // 0x180d56028: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t696;
    *(uint8_t*)0x7fff001feec6 = t697;
    *(uint8_t*)0x7fff001feec5 = t698;
    *(uint8_t*)0x7fff001feec4 = t699;
    *(uint8_t*)0x7fff001feec3 = t700;
    *(uint8_t*)0x7fff001feec2 = t701;
    *(uint8_t*)0x7fff001feec1 = t702;
    *(uint64_t*)0x7fff001feec0 = v6710;

    // 0x180d5605a: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t703;
    *(uint8_t*)0x7fff001fef0e = t704;
    *(uint8_t*)0x7fff001fef0d = t705;
    *(uint8_t*)0x7fff001fef0c = t706;
    *(uint8_t*)0x7fff001fef0b = t707;
    *(uint8_t*)0x7fff001fef0a = t708;
    *(uint8_t*)0x7fff001fef09 = t709;
    *(uint64_t*)0x7fff001fef08 = v6755;

    // 0x180d56083: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v6813;

    // 0x180d560a6: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t717;
    *(uint8_t*)0x7fff001fefb6 = t718;
    *(uint8_t*)0x7fff001fefb5 = t719;
    *(uint8_t*)0x7fff001fefb4 = t720;
    *(uint8_t*)0x7fff001fefb3 = t721;
    *(uint8_t*)0x7fff001fefb2 = t722;
    *(uint8_t*)0x7fff001fefb1 = t723;
    *(uint64_t*)0x7fff001fefb0 = v6869;

    // 0x180d560ca: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6908;

    // 0x18124c30c: push rbp
    *(uint8_t*)0x7fff001fee37 = t724;
    *(uint8_t*)0x7fff001fee36 = t725;
    *(uint8_t*)0x7fff001fee35 = t726;
    *(uint8_t*)0x7fff001fee34 = t727;
    *(uint8_t*)0x7fff001fee33 = t728;
    *(uint8_t*)0x7fff001fee32 = t729;
    *(uint8_t*)0x7fff001fee31 = t730;
    *(uint64_t*)0x7fff001fee30 = v7003;

    // 0x18124c322: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v7032;

    // 0x18124c338: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6da43a9b6df8433f;

    // 0x18124c33b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18124c34b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6da43a9b6df84340;

    // 0x18124c354: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7078;

    // 0x18124c392: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2535c2c4bc80b582;

    // 0x18124c399: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7153;

    // 0x18124c430: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t731;
    *(uint8_t*)0x7fff001fee1e = t732;
    *(uint8_t*)0x7fff001fee1d = t733;
    *(uint8_t*)0x7fff001fee1c = t734;
    *(uint8_t*)0x7fff001fee1b = t735;
    *(uint8_t*)0x7fff001fee1a = t736;
    *(uint8_t*)0x7fff001fee19 = t737;
    *(uint64_t*)0x7fff001fee18 = v7207;

    // 0x18124c4b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t738;

    // 0x18124c4c0: and ecx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x18124c4c2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t740;
    *(uint8_t*)0x7fff001fedce = t741;
    *(uint8_t*)0x7fff001fedcd = t742;
    *(uint8_t*)0x7fff001fedcc = t743;
    *(uint8_t*)0x7fff001fedcb = t744;
    *(uint8_t*)0x7fff001fedca = t745;
    *(uint8_t*)0x7fff001fedc9 = t746;
    *(uint64_t*)0x7fff001fedc8 = v7494;

    // 0x18124c4d3: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb628eef95286a09b;

    // 0x18124c4e6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb628eef95286a09c;

    // 0x18124c4ed: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7545;

    // 0x18124c5ab: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x84;

    // 0x18124c5c1: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t747;
    *(uint8_t*)0x7fff001fede6 = t748;
    *(uint8_t*)0x7fff001fede5 = t749;
    *(uint8_t*)0x7fff001fede4 = t750;
    *(uint8_t*)0x7fff001fede3 = t751;
    *(uint8_t*)0x7fff001fede2 = t752;
    *(uint8_t*)0x7fff001fede1 = t753;
    *(uint64_t*)0x7fff001fede0 = v7682;

    // 0x18124c5f6: cmp r15, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x18124c61c: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v7030;

    // 0x18124c627: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t755;
    *(uint8_t*)0x7fff001fed3e = t756;
    *(uint8_t*)0x7fff001fed3d = t757;
    *(uint8_t*)0x7fff001fed3c = t758;
    *(uint8_t*)0x7fff001fed3b = t759;
    *(uint8_t*)0x7fff001fed3a = t760;
    *(uint8_t*)0x7fff001fed39 = t761;
    *(uint64_t*)0x7fff001fed38 = v7893;

    // 0x18124c632: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t762;
    *(uint8_t*)0x7fff001fedc6 = t763;
    *(uint8_t*)0x7fff001fedc5 = t764;
    *(uint8_t*)0x7fff001fedc4 = t765;
    *(uint8_t*)0x7fff001fedc3 = t766;
    *(uint8_t*)0x7fff001fedc2 = t767;
    *(uint8_t*)0x7fff001fedc1 = t768;
    *(uint64_t*)0x7fff001fedc0 = v7912;

    // 0x18124c63e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t769;
    *(uint8_t*)0x7fff001fed7e = t770;
    *(uint8_t*)0x7fff001fed7d = t771;
    *(uint8_t*)0x7fff001fed7c = t772;
    *(uint8_t*)0x7fff001fed7b = t773;
    *(uint8_t*)0x7fff001fed7a = t774;
    *(uint8_t*)0x7fff001fed79 = t775;
    *(uint64_t*)0x7fff001fed78 = v7927;

    // 0x18124c649: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t776;
    *(uint8_t*)0x7fff001fed66 = t777;
    *(uint8_t*)0x7fff001fed65 = t778;
    *(uint8_t*)0x7fff001fed64 = t779;
    *(uint8_t*)0x7fff001fed63 = t780;
    *(uint8_t*)0x7fff001fed62 = t781;
    *(uint8_t*)0x7fff001fed61 = t782;
    *(uint64_t*)0x7fff001fed60 = v7940;

    // 0x18124c657: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t783;
    *(uint8_t*)0x7fff001fedde = t784;
    *(uint8_t*)0x7fff001feddd = t785;
    *(uint8_t*)0x7fff001feddc = t786;
    *(uint8_t*)0x7fff001feddb = t787;
    *(uint8_t*)0x7fff001fedda = t788;
    *(uint8_t*)0x7fff001fedd9 = t789;
    *(uint64_t*)0x7fff001fedd8 = v7953;

    // 0x18124c662: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t790;
    *(uint8_t*)0x7fff001fed5e = t791;
    *(uint8_t*)0x7fff001fed5d = t792;
    *(uint8_t*)0x7fff001fed5c = t793;
    *(uint8_t*)0x7fff001fed5b = t794;
    *(uint8_t*)0x7fff001fed5a = t795;
    *(uint8_t*)0x7fff001fed59 = t796;
    *(uint64_t*)0x7fff001fed58 = v7966;

    // 0x18124c670: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t797;
    *(uint8_t*)0x7fff001fed76 = t798;
    *(uint8_t*)0x7fff001fed75 = t799;
    *(uint8_t*)0x7fff001fed74 = t800;
    *(uint8_t*)0x7fff001fed73 = t801;
    *(uint8_t*)0x7fff001fed72 = t802;
    *(uint8_t*)0x7fff001fed71 = t803;
    *(uint64_t*)0x7fff001fed70 = v7979;

    // 0x18124c67e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t804;
    *(uint8_t*)0x7fff001fed46 = t805;
    *(uint8_t*)0x7fff001fed45 = t806;
    *(uint8_t*)0x7fff001fed44 = t807;
    *(uint8_t*)0x7fff001fed43 = t808;
    *(uint8_t*)0x7fff001fed42 = t809;
    *(uint8_t*)0x7fff001fed41 = t810;
    *(uint64_t*)0x7fff001fed40 = v7992;

    // 0x18124c68c: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t811;
    *(uint8_t*)0x7fff001fedd6 = t812;
    *(uint8_t*)0x7fff001fedd5 = t813;
    *(uint8_t*)0x7fff001fedd4 = t814;
    *(uint8_t*)0x7fff001fedd3 = t815;
    *(uint8_t*)0x7fff001fedd2 = t816;
    *(uint8_t*)0x7fff001fedd1 = t817;
    *(uint64_t*)0x7fff001fedd0 = v8005;

    // 0x18124c694: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v8018;

    // 0x18124c6dc: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8018;

    // 0x18124c6e0: movzx eax, al
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x18124c6e3: and r15d, eax
    *(bytes<0>*)<sym> = t820;

    // 0x18124c73b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t821;
    *(uint8_t*)0x7fff001fed4e = t822;
    *(uint8_t*)0x7fff001fed4d = t823;
    *(uint8_t*)0x7fff001fed4c = t824;
    *(uint8_t*)0x7fff001fed4b = t825;
    *(uint8_t*)0x7fff001fed4a = t826;
    *(uint8_t*)0x7fff001fed49 = t827;
    *(uint64_t*)0x7fff001fed48 = v8217;

    // 0x18124c74c: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t828;
    *(uint8_t*)0x7fff001fed6e = t829;
    *(uint8_t*)0x7fff001fed6d = t830;
    *(uint8_t*)0x7fff001fed6c = t831;
    *(uint8_t*)0x7fff001fed6b = t832;
    *(uint8_t*)0x7fff001fed6a = t833;
    *(uint8_t*)0x7fff001fed69 = t834;
    *(uint64_t*)0x7fff001fed68 = v8246;

    // 0x18124c76e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8280;

    // 0x18124c79d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t835;
    *(uint8_t*)0x7fff001fed86 = t836;
    *(uint8_t*)0x7fff001fed85 = t837;
    *(uint8_t*)0x7fff001fed84 = t838;
    *(uint8_t*)0x7fff001fed83 = t839;
    *(uint8_t*)0x7fff001fed82 = t840;
    *(uint8_t*)0x7fff001fed81 = t841;
    *(uint64_t*)0x7fff001fed80 = v8119;

    // 0x18124c837: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t842;
    *(uint8_t*)0x7fff001fed96 = t843;
    *(uint8_t*)0x7fff001fed95 = t844;
    *(uint8_t*)0x7fff001fed94 = t845;
    *(uint8_t*)0x7fff001fed93 = t846;
    *(uint8_t*)0x7fff001fed92 = t847;
    *(uint8_t*)0x7fff001fed91 = t848;
    *(uint64_t*)0x7fff001fed90 = v8516;

    // 0x18124c858: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t849;
    *(uint8_t*)0x7fff001fed8e = t850;
    *(uint8_t*)0x7fff001fed8d = t851;
    *(uint8_t*)0x7fff001fed8c = t852;
    *(uint8_t*)0x7fff001fed8b = t853;
    *(uint8_t*)0x7fff001fed8a = t854;
    *(uint8_t*)0x7fff001fed89 = t855;
    *(uint64_t*)0x7fff001fed88 = v8556;

    // 0x18124c89e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t856;
    *(uint8_t*)0x7fff001fed9e = t857;
    *(uint8_t*)0x7fff001fed9d = t858;
    *(uint8_t*)0x7fff001fed9c = t859;
    *(uint8_t*)0x7fff001fed9b = t860;
    *(uint8_t*)0x7fff001fed9a = t861;
    *(uint8_t*)0x7fff001fed99 = t862;
    *(uint64_t*)0x7fff001fed98 = v8636;

    // 0x18124c8c1: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t863;
    *(uint8_t*)0x7fff001fedb6 = t864;
    *(uint8_t*)0x7fff001fedb5 = t865;
    *(uint8_t*)0x7fff001fedb4 = t866;
    *(uint8_t*)0x7fff001fedb3 = t867;
    *(uint8_t*)0x7fff001fedb2 = t868;
    *(uint8_t*)0x7fff001fedb1 = t869;
    *(uint64_t*)0x7fff001fedb0 = v8685;

    // 0x18124c8e8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t870;
    *(uint8_t*)0x7fff001fedae = t871;
    *(uint8_t*)0x7fff001fedad = t872;
    *(uint8_t*)0x7fff001fedac = t873;
    *(uint8_t*)0x7fff001fedab = t874;
    *(uint8_t*)0x7fff001fedaa = t875;
    *(uint8_t*)0x7fff001feda9 = t876;
    *(uint64_t*)0x7fff001feda8 = v8714;

    // 0x18124c8ef: add qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t877;
    *(uint8_t*)0x7fff001fedd6 = t878;
    *(uint8_t*)0x7fff001fedd5 = t879;
    *(uint8_t*)0x7fff001fedd4 = t880;
    *(uint8_t*)0x7fff001fedd3 = t881;
    *(uint8_t*)0x7fff001fedd2 = t882;
    *(uint8_t*)0x7fff001fedd1 = t883;
    *(uint64_t*)0x7fff001fedd0 = t358;

    // 0x18124c8f9: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xfb;
    *(uint8_t*)0x7fff001fedbe = 0x87;
    *(uint8_t*)0x7fff001fedbd = 0xb6;
    *(uint8_t*)0x7fff001fedbc = 0xd;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0x12;
    *(uint8_t*)0x7fff001fedb9 = 0x54;
    *(uint64_t*)0x7fff001fedb8 = v8287;

    // 0x18124c90a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t884;
    *(uint8_t*)0x7fff001fedee = t885;
    *(uint8_t*)0x7fff001feded = t886;
    *(uint8_t*)0x7fff001fedec = t887;
    *(uint8_t*)0x7fff001fedeb = t888;
    *(uint8_t*)0x7fff001fedea = t889;
    *(uint8_t*)0x7fff001fede9 = t890;
    *(uint64_t*)0x7fff001fede8 = v8357;

    // 0x18124c914: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8793;

    // 0x18124c950: and r8d, edi
    *(bytes<0>*)<sym> = t891;

    // 0x18124c956: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t892;
    *(uint8_t*)0x7fff001fee16 = t893;
    *(uint8_t*)0x7fff001fee15 = t894;
    *(uint8_t*)0x7fff001fee14 = t895;
    *(uint8_t*)0x7fff001fee13 = t896;
    *(uint8_t*)0x7fff001fee12 = t897;
    *(uint8_t*)0x7fff001fee11 = t898;
    *(uint64_t*)0x7fff001fee10 = v8876;

    // 0x18124c964: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t899;
    *(uint8_t*)0x7fff001feda6 = t900;
    *(uint8_t*)0x7fff001feda5 = t901;
    *(uint8_t*)0x7fff001feda4 = t902;
    *(uint8_t*)0x7fff001feda3 = t903;
    *(uint8_t*)0x7fff001feda2 = t904;
    *(uint8_t*)0x7fff001feda1 = t905;
    *(uint64_t*)0x7fff001feda0 = v8907;

    // 0x18124ca53: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9177;

    // 0x18124caa3: cmp r15, rcx
    *(bytes<0>*)<sym> = t906;

    // 0x18124cacf: movzx ecx, bl
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x18124cad2: and r12d, ecx
    *(bytes<0>*)<sym> = t909;

    // 0x18124cb17: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t910;
    *(uint8_t*)0x7fff001fee26 = t911;
    *(uint8_t*)0x7fff001fee25 = t912;
    *(uint8_t*)0x7fff001fee24 = t913;
    *(uint8_t*)0x7fff001fee23 = t914;
    *(uint8_t*)0x7fff001fee22 = t915;
    *(uint8_t*)0x7fff001fee21 = t916;
    *(uint64_t*)0x7fff001fee20 = v9433;

    // 0x18124cbfb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t917;
    *(uint8_t*)0x7fff001fedfe = t918;
    *(uint8_t*)0x7fff001fedfd = t919;
    *(uint8_t*)0x7fff001fedfc = t920;
    *(uint8_t*)0x7fff001fedfb = t921;
    *(uint8_t*)0x7fff001fedfa = t922;
    *(uint8_t*)0x7fff001fedf9 = t923;
    *(uint64_t*)0x7fff001fedf8 = v9691;

    // 0x18124cca8: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t924;
    *(uint8_t*)0x7fff001fee46 = t925;
    *(uint8_t*)0x7fff001fee45 = t926;
    *(uint8_t*)0x7fff001fee44 = t927;
    *(uint8_t*)0x7fff001fee43 = t928;
    *(uint8_t*)0x7fff001fee42 = t929;
    *(uint8_t*)0x7fff001fee41 = t930;
    *(uint64_t*)0x7fff001fee40 = v9885;

    // 0x18124ccab: mov qword ptr [r14 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t931;
    *(uint8_t*)0x7fff001fee7e = t932;
    *(uint8_t*)0x7fff001fee7d = t933;
    *(uint8_t*)0x7fff001fee7c = t934;
    *(uint8_t*)0x7fff001fee7b = t935;
    *(uint8_t*)0x7fff001fee7a = t936;
    *(uint8_t*)0x7fff001fee79 = t937;
    *(uint64_t*)0x7fff001fee78 = v9637;

    // 0x18124ccb3: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t938;
    *(uint8_t*)0x7fff001feebe = t939;
    *(uint8_t*)0x7fff001feebd = t940;
    *(uint8_t*)0x7fff001feebc = t941;
    *(uint8_t*)0x7fff001feebb = t942;
    *(uint8_t*)0x7fff001feeba = t943;
    *(uint8_t*)0x7fff001feeb9 = t944;
    *(uint64_t*)0x7fff001feeb8 = v9909;

    // 0x18124ccb7: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t945;
    *(uint8_t*)0x7fff001feec6 = t946;
    *(uint8_t*)0x7fff001feec5 = t947;
    *(uint8_t*)0x7fff001feec4 = t948;
    *(uint8_t*)0x7fff001feec3 = t949;
    *(uint8_t*)0x7fff001feec2 = t950;
    *(uint8_t*)0x7fff001feec1 = t951;
    *(uint64_t*)0x7fff001feec0 = v9836;

    // 0x18124ccc7: movzx edi, bl
    *(bytes<0>*)<sym> = t952;
    *(bytes<0>*)<sym> = t953;

    // 0x18124ccd7: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t954;
    *(uint8_t*)0x7fff001fef0e = t955;
    *(uint8_t*)0x7fff001fef0d = t956;
    *(uint8_t*)0x7fff001fef0c = t957;
    *(uint8_t*)0x7fff001fef0b = t958;
    *(uint8_t*)0x7fff001fef0a = t959;
    *(uint8_t*)0x7fff001fef09 = t960;
    *(uint64_t*)0x7fff001fef08 = v9966;

    // 0x18124cd00: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t961;
    *(uint8_t*)0x7fff001fefbe = t962;
    *(uint8_t*)0x7fff001fefbd = t963;
    *(uint8_t*)0x7fff001fefbc = t964;
    *(uint8_t*)0x7fff001fefbb = t965;
    *(uint8_t*)0x7fff001fefba = t966;
    *(uint8_t*)0x7fff001fefb9 = t967;
    *(uint64_t*)0x7fff001fefb8 = v10017;

    // 0x18124cdb2: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t968;
    *(uint8_t*)0x7fff001fefde = t969;
    *(uint8_t*)0x7fff001fefdd = t970;
    *(uint8_t*)0x7fff001fefdc = t971;
    *(uint8_t*)0x7fff001fefdb = t972;
    *(uint8_t*)0x7fff001fefda = t973;
    *(uint8_t*)0x7fff001fefd9 = t974;
    *(uint64_t*)0x7fff001fefd8 = v10212;

    // 0x18124cdc3: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10231;

    // 0x18124cdd4: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10244;

    // 0x18124cdef: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t975;
    *(uint8_t*)0x7fff001feff6 = t976;
    *(uint8_t*)0x7fff001feff5 = t977;
    *(uint8_t*)0x7fff001feff4 = t978;
    *(uint8_t*)0x7fff001feff3 = t979;
    *(uint8_t*)0x7fff001feff2 = t980;
    *(uint8_t*)0x7fff001feff1 = t981;
    *(uint64_t*)0x7fff001feff0 = v10267;

    // 0x1803a7bd4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7bd9;

    // 0x1803a7be1: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a7be6;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t982;
    *(uint8_t*)0x7fff001feff6 = t983;
    *(uint8_t*)0x7fff001feff5 = t984;
    *(uint8_t*)0x7fff001feff4 = t985;
    *(uint8_t*)0x7fff001feff3 = t986;
    *(uint8_t*)0x7fff001feff2 = t987;
    *(uint8_t*)0x7fff001feff1 = t988;
    *(uint64_t*)0x7fff001feff0 = v10528;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t989;
    *(uint8_t*)0x7fff001fefee = t990;
    *(uint8_t*)0x7fff001fefed = t991;
    *(uint8_t*)0x7fff001fefec = t992;
    *(uint8_t*)0x7fff001fefeb = t993;
    *(uint8_t*)0x7fff001fefea = t994;
    *(uint8_t*)0x7fff001fefe9 = t995;
    *(uint64_t*)0x7fff001fefe8 = v10544;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t996;
    *(uint8_t*)0x7fff001fefe6 = t997;
    *(uint8_t*)0x7fff001fefe5 = t998;
    *(uint8_t*)0x7fff001fefe4 = t999;
    *(uint8_t*)0x7fff001fefe3 = t1000;
    *(uint8_t*)0x7fff001fefe2 = t1001;
    *(uint8_t*)0x7fff001fefe1 = t1002;
    *(uint64_t*)0x7fff001fefe0 = v10502;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t1003;
    *(uint8_t*)0x7fff001fefde = t1004;
    *(uint8_t*)0x7fff001fefdd = t1005;
    *(uint8_t*)0x7fff001fefdc = t1006;
    *(uint8_t*)0x7fff001fefdb = t1007;
    *(uint8_t*)0x7fff001fefda = t1008;
    *(uint8_t*)0x7fff001fefd9 = t1009;
    *(uint64_t*)0x7fff001fefd8 = v10558;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1010;
    *(uint8_t*)0x7fff001fefd6 = t1011;
    *(uint8_t*)0x7fff001fefd5 = t1012;
    *(uint8_t*)0x7fff001fefd4 = t1013;
    *(uint8_t*)0x7fff001fefd3 = t1014;
    *(uint8_t*)0x7fff001fefd2 = t1015;
    *(uint8_t*)0x7fff001fefd1 = t1016;
    *(uint64_t*)0x7fff001fefd0 = v10536;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fdf17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x8292ba29dc4fdf19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x8292ba29dc4fdf1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x8292ba29dc4fdf1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x8292ba29dc4fdf1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x8292ba29dc4fdf21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x8292ba29dc4fdf23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x8292ba29dc4fdf25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x8292ba29dc4fdf27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x8292ba29dc4fdf29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x8292ba29dc4fdf2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x8292ba29dc4fdf2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x8292ba29dc4fdf2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x8292ba29dc4fdf31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x8292ba29dc4fdf33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x8292ba29dc4fdf35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x8292ba29dc4fdf37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x8292ba29dc4fdf39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x8292ba29dc4fdf3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x8292ba29dc4fdf3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x8292ba29dc4fdf3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x8292ba29dc4fdf41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x8292ba29dc4fdf43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x8292ba29dc4fdf45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x8292ba29dc4fdf47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x8292ba29dc4fdf49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x8292ba29dc4fdf4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x8292ba29dc4fdf4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x8292ba29dc4fdf4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x8292ba29dc4fdf51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x8292ba29dc4fdf53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x8292ba29dc4fdf55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x8292ba29dc4fdf57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x8292ba29dc4fdf59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x8292ba29dc4fdf5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x8292ba29dc4fdf5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x8292ba29dc4fdf5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x8292ba29dc4fdf61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x8292ba29dc4fdf63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x8292ba29dc4fdf65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x8292ba29dc4fdf67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;
```
