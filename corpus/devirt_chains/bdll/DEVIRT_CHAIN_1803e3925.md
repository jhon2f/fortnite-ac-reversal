# Devirtualized pseudocode — chain bdll_1803e3925

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e3925` |
| seed | `0x1c04b2c1e1fb606b` |
| insns_emulated | `1530` |
| expected_insns | `832` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803beff9)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803beff9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1339 |
| raw mem_writes | 1996 |
| stmts after lifting | 3335 |
| constant-only writes before fold | 1840 |
| constant-only writes after fold  | 1840 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1279 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0xb504a4be2a60e554
   rdx = 0xf6b257f4477b53be
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803beff9
```

## CSE common sub-expressions

```
    t1 = (v2976 ^ v3503)
    t2 = (v3507 * v3503)
    t3 = (v3518 >> 0x3c)
    t4 = (v3527 >> 0x20)
    t5 = (v3529 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
    t6 = (v3545 ^ v3543)
    t7 = (v3547 * v3543)
    t8 = (v3558 >> 0x3c)
    t9 = (v3567 >> 0x20)
   t10 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t11 = (v3536 ^ v3514)
   t12 = (v3583 * v3503)
   t13 = (v3576 ^ v3554)
   t14 = (v3594 * v3543)
   t15 = (v3590 ^ v3601)
   t16 = (v3612 + v3605)
   t17 = (v3624 ^ v3622)
   t18 = (v3626 * v3622)
   t19 = (v3637 >> 0x3c)
   t20 = (v3646 >> 0x20)
   t21 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t22 = (v3655 ^ v3633)
   t23 = (v3662 * v3622)
   t24 = (v3669 ^ v3601)
   t25 = (v3680 ^ v3673)
   t26 = (v3691 ^ v3689)
   t27 = (v3704 * v3689)
   t28 = (v3715 >> 0x3c)
   t29 = (v3724 >> 0x20)
   t30 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t31 = (v3733 ^ v3711)
   t32 = (v3740 * v3689)
   t33 = (v3747 ^ v3601)
   t34 = (v3758 ^ v3751)
   t35 = (v3760 | v3682)
   t36 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t37 = (v3875 ^ v3873)
   t38 = (v3877 * v3873)
   t39 = (v3888 >> 0x3c)
   t40 = (v3897 >> 0x20)
   t41 = (v3899 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t42 = (v3906 ^ v3884)
   t43 = (v3913 * v3873)
   t44 = (v3920 ^ v3601)
   t45 = concat(0x0, ((v3946 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3950)
   t47 = (v3951 * v3614)
   t48 = (v4243 - v3958)
   t49 = (v4245 + 0x419cd)
   t50 = (v4261 + v3958)
   t51 = (v4481 - v4473)
   t52 = (v4491 + v4483)
   t53 = (v4546 ^ v4542)
   t54 = (v4548 * v4542)
   t55 = (v4559 >> 0x3c)
   t56 = (v4568 >> 0x20)
   t57 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
   t58 = (v4577 ^ v4555)
   t59 = (v4592 * v4542)
   t60 = (v4605 ^ v4603)
   t61 = (v4607 * v4603)
   t62 = (v4618 >> 0x3c)
   t63 = (v4627 >> 0x20)
   t64 = (v4629 >> (zext<64>(extract<7:0>(v4620)) & 0x3f))
   t65 = (v4636 ^ v4614)
   t66 = (v4643 * v4603)
   t67 = (v4599 ^ v4650)
   t68 = (v4661 ^ v4654)
   t69 = (v4672 ^ v4670)
   t70 = (v4674 * v4670)
   t71 = (v4685 >> 0x3c)
   t72 = (v4694 >> 0x20)
   t73 = (v4696 >> (zext<64>(extract<7:0>(v4687)) & 0x3f))
   t74 = (v4703 ^ v4681)
   t75 = (v4710 * v4670)
   t76 = (v4717 ^ v4650)
   t77 = (v4730 ^ v4728)
   t78 = (v4732 * v4728)
   t79 = (v4743 >> 0x3c)
   t80 = (v4752 >> 0x20)
   t81 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t82 = (v4768 ^ v4721)
   t83 = (v4770 | v4663)
   t84 = (v4761 ^ v4739)
   t85 = (v4784 * v4728)
   t86 = (v4791 ^ v4650)
   t87 = (v4802 ^ v4795)
   t88 = (v4831 - v4584)
   t89 = (v4804 | v4777)
   t90 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4874)
   t92 = (v4544 ^ v4895)
   t93 = (v4897 * v4895)
   t94 = (v4908 >> 0x3c)
   t95 = (v4917 >> 0x20)
   t96 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t97 = (v4926 ^ v4904)
   t98 = (v4933 * v4895)
   t99 = (v4940 ^ v4650)
  t100 = (v4944 - v4584)
  t101 = (v4951 - v4854)
  t102 = (v4967 + v4959)
  t103 = (v4981 ^ v4977)
  t104 = (v4983 * v4977)
  t105 = (v4994 >> 0x3c)
  t106 = (v5003 >> 0x20)
  t107 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t108 = (v5012 ^ v4990)
  t109 = (v5028 ^ v5026)
  t110 = (v5030 * v5026)
  t111 = (v5041 >> 0x3c)
  t112 = (v5050 >> 0x20)
  t113 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
  t114 = (v5019 * v4977)
  t115 = (v5059 ^ v5037)
  t116 = (v5070 * v5026)
  t117 = (v4969 * v4882)
  t118 = (v4854 + v5081)
  t119 = (v5105 + v4584)
  t120 = (v5115 - v5107)
  t121 = (v5077 ^ v5066)
  t122 = (v5194 ^ v5192)
  t123 = (v5196 * v5192)
  t124 = (v5207 >> 0x3c)
  t125 = (v5216 >> 0x20)
  t126 = (v5218 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
  t127 = (v5225 ^ v5203)
  t128 = (v5262 * v5192)
  t129 = (v5269 ^ v5066)
  t130 = concat(0x119ae916e28ed9, ((v5288 == 1) ? 0x1 : 0x0))
  t131 = (v5298 ^ v5296)
  t132 = (v5300 * v5296)
  t133 = (v5311 >> 0x3c)
  t134 = (v5320 >> 0x20)
  t135 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
  t136 = (v5329 ^ v5307)
  t137 = (v5351 * v5296)
  t138 = (v5358 ^ v5066)
  t139 = concat(extract<63:8>(v5362), ((v5377 == 1) ? 0x1 : 0x0))
  t140 = (v5387 ^ v5385)
  t141 = (v5389 * v5385)
  t142 = (v5400 >> 0x3c)
  t143 = (v5409 >> 0x20)
  t144 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
  t145 = (v5418 ^ v5396)
  t146 = (v5425 * v5385)
  t147 = (v5432 ^ v5066)
  t148 = (v5454 - v4584)
  t149 = (v5456 - v4854)
  t150 = (v5464 - v5081)
  t151 = (v5488 + v5480)
  t152 = (v5107 + v2805)
  t153 = concat(0x119ae916e28ed9, (((v5288 == 1) ? 0x1 : 0x0) & ((v5157 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x119ae916e28ed9, ((((v5288 == 1) ? 0x1 : 0x0) & ((v5157 == 1) ? 0x1 : 0x0)) & ((v5377 == 1) ? 0x1 : 0x0)))
  t155 = zext<?>(v5529)
  t156 = (v5573 - v5566)
  t157 = (v5583 + v5575)
  t158 = concat(extract<63:8>(v4854), 0x30)
  t159 = zext<?>(v5615)
  t160 = concat(extract<63:8>(v5436), 0x0)
  t161 = concat(extract<63:8>(v5616), 0x30)
  t162 = (v5642 - v4979)
  t163 = (v5657 + v5649)
  t164 = (v4979 + v5676)
  t165 = (v5682 - v5689)
  t166 = (v5716 + v5708)
  t167 = (v5676 + v5728)
  t168 = -(v5732)
  t169 = (v5740 * v5748)
  t170 = concat(extract<63:8>(v5649), 0x0)
  t171 = concat(extract<63:8>(v5649), 0x30)
  t172 = (v5748 | v5726)
  t173 = (v5822 * v5585)
  t174 = (v5835 + v5829)
  t175 = (v5851 + v5554)
  t176 = (v5853 + 0x18c2d)
  t177 = (v5917 ^ v5925)
  t178 = (v5936 - v5927)
  t179 = (v5946 * v5938)
  t180 = (v5953 + v5927)
  t181 = (v5965 - v5957)
  t182 = (v5981 - v5957)
  t183 = (v6012 + v6004)
  t184 = (v6049 - v6058)
  t185 = (v6060 - v5728)
  t186 = (v6068 - v5750)
  t187 = (v6084 + v6076)
  t188 = (v5728 + v6058)
  t189 = (v6094 + v5750)
  t190 = (v5925 - v6215)
  t191 = (v5669 | v5779)
  t192 = (v6225 * v6217)
  t193 = (v5934 - v6215)
  t194 = (v6236 - v6232)
  t195 = (v6256 + v6215)
  t196 = zext<?>(v6323)
  t197 = (v6324 ^ v6296)
  t198 = -(v6328)
  t199 = (v6337 * v5772)
  t200 = (v6345 + v6328)
  t201 = (v6359 - v6349)
  t202 = (v6373 + v6363)
  t203 = (v6385 - v6371)
  t204 = (v6419 + v6411)
  t205 = concat(extract<63:8>(v6411), ((v5288 == 1) ? 0x1 : 0x0))
  t206 = concat(extract<63:8>(v6411), (((v5288 == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)))
  t207 = concat(extract<63:8>(v6411), ((((v5288 == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)) & ((v5157 == 1) ? 0x1 : 0x0)))
  t208 = zext<?>(v6493)
  t209 = zext<?>(v6496)
  t210 = (v6599 + v6593)
  t211 = (v6644 + v5436)
  t212 = (v6794 * v5779)
  t213 = (v6782 - v6802)
  t214 = (v6814 + v6806)
  t215 = (v6838 + v6836)
  t216 = (v6860 + v6802)
  t217 = (v6892 + v6884)
  t218 = (v6894 + v5861)
  t219 = (v7895 ^ v6978)
  t220 = (v8438 ^ v8436)
  t221 = (v8440 * v8436)
  t222 = (v8451 >> 0x3c)
  t223 = (v8460 >> 0x20)
  t224 = (v8462 >> (zext<64>(extract<7:0>(v8453)) & 0x3f))
  t225 = (v8469 ^ v8447)
  t226 = (v8496 * v8436)
  t227 = (v8509 ^ v8507)
  t228 = (v8511 * v8507)
  t229 = (v8522 >> 0x3c)
  t230 = (v8531 >> 0x20)
  t231 = (v8533 >> (zext<64>(extract<7:0>(v8524)) & 0x3f))
  t232 = (v8540 ^ v8518)
  t233 = (v8547 * v8507)
  t234 = (v8554 ^ v8503)
  t235 = (v8567 ^ v8565)
  t236 = (v8569 * v8565)
  t237 = (v8580 >> 0x3c)
  t238 = (v8589 >> 0x20)
  t239 = (v8591 >> (zext<64>(extract<7:0>(v8582)) & 0x3f))
  t240 = (v8605 ^ v8558)
  t241 = (v8598 ^ v8576)
  t242 = (v8614 * v8565)
  t243 = (v8621 ^ v8503)
  t244 = (v8632 ^ v8625)
  t245 = (v8634 | v8607)
  t246 = concat(0x0, ((v8686 == 1) ? 0x1 : 0x0))
  t247 = (v8692 ^ v8690)
  t248 = (v8694 * v8690)
  t249 = (v8705 >> 0x3c)
  t250 = (v8714 >> 0x20)
  t251 = (v8716 >> (zext<64>(extract<7:0>(v8707)) & 0x3f))
  t252 = concat(0x0, (((v8686 == 1) ? 0x1 : 0x0) & 0x1))
  t253 = (v8723 ^ v8701)
  t254 = (v8737 * v8690)
  t255 = (v8744 ^ v8503)
  t256 = concat(0x0, ((v8781 == 1) ? 0x1 : 0x0))
  t257 = (v7921 ^ v8787)
  t258 = (v8789 * v8787)
  t259 = (v8800 >> 0x3c)
  t260 = (v8809 >> 0x20)
  t261 = (v8811 >> (zext<64>(extract<7:0>(v8802)) & 0x3f))
  t262 = zext<?>(v8826)
  t263 = zext<?>(v8829)
  t264 = (v8818 ^ v8796)
  t265 = (v8848 * v8787)
  t266 = (v8855 ^ v8503)
  t267 = (v8859 - v8866)
  t268 = (v8882 + v8874)
  t269 = (v8884 * v8830)
  t270 = (v8892 + v8866)
  t271 = (v8925 ^ v8923)
  t272 = (v8927 * v8923)
  t273 = (v8938 >> 0x3c)
  t274 = (v8947 >> 0x20)
  t275 = (v8949 >> (zext<64>(extract<7:0>(v8940)) & 0x3f))
  t276 = (v8956 ^ v8934)
  t277 = (v8972 ^ v8970)
  t278 = (v8974 * v8970)
  t279 = (v8985 >> 0x3c)
  t280 = (v8994 >> 0x20)
  t281 = (v8996 >> (zext<64>(extract<7:0>(v8987)) & 0x3f))
  t282 = (v8963 * v8923)
  t283 = (v9003 ^ v8981)
  t284 = (v9014 * v8970)
  t285 = (v9010 ^ v9021)
  t286 = (v9034 ^ v9032)
  t287 = (v9036 * v9032)
  t288 = (v9047 >> 0x3c)
  t289 = (v9056 >> 0x20)
  t290 = (v9058 >> (zext<64>(extract<7:0>(v9049)) & 0x3f))
  t291 = (v9072 ^ v9025)
  t292 = (v9065 ^ v9043)
  t293 = (v9081 * v9032)
  t294 = (v9088 ^ v9021)
  t295 = (v9099 ^ v9092)
  t296 = (v9150 - v8915)
  t297 = (v9101 | v9074)
  t298 = concat(0x0, ((v9169 == 1) ? 0x1 : 0x0))
  t299 = (v9175 ^ v9173)
  t300 = (v9177 * v9173)
  t301 = (v9188 >> 0x3c)
  t302 = (v9197 >> 0x20)
  t303 = (v9199 >> (zext<64>(extract<7:0>(v9190)) & 0x3f))
  t304 = (v9206 ^ v9184)
  t305 = (v9213 * v9173)
  t306 = concat(0x0, (0x1 & ((v9169 == 1) ? 0x1 : 0x0)))
  t307 = (v9220 ^ v9021)
  t308 = concat(0x0, ((v9253 == 1) ? 0x1 : 0x0))
  t309 = (v7923 ^ v9259)
  t310 = (v9261 * v9259)
  t311 = (v9272 >> 0x3c)
  t312 = (v9281 >> 0x20)
  t313 = (v9283 >> (zext<64>(extract<7:0>(v9274)) & 0x3f))
  t314 = zext<?>(v9298)
  t315 = zext<?>(v9301)
  t316 = (v9290 ^ v9268)
  t317 = (v9320 * v9259)
  t318 = (v9327 ^ v9021)
  t319 = (v9338 - v8915)
  t320 = (v9340 - v9160)
  t321 = (v9356 + v9348)
  t322 = (v9358 * v9302)
  t323 = (v9393 ^ v9389)
  t324 = (v9395 * v9389)
  t325 = (v9406 >> 0x3c)
  t326 = (v9415 >> 0x20)
  t327 = (v9417 >> (zext<64>(extract<7:0>(v9408)) & 0x3f))
  t328 = (v9433 ^ v9431)
  t329 = (v9437 * v9431)
  t330 = (v9448 >> 0x3c)
  t331 = (v9457 >> 0x20)
  t332 = (v9459 >> (zext<64>(extract<7:0>(v9450)) & 0x3f))
  t333 = (v9424 ^ v9402)
  t334 = (v9473 * v9389)
  t335 = (v9466 ^ v9444)
  t336 = (v9484 * v9431)
  t337 = (v9491 ^ v9480)
  t338 = (v9502 ^ v9495)
  t339 = (v9513 ^ v9511)
  t340 = (v9515 * v9511)
  t341 = (v9526 >> 0x3c)
  t342 = (v9535 >> 0x20)
  t343 = (v9537 >> (zext<64>(extract<7:0>(v9528)) & 0x3f))
  t344 = (v9544 ^ v9522)
  t345 = (v9551 * v9511)
  t346 = (v9558 ^ v9480)
  t347 = (v9569 ^ v9562)
  t348 = (v9160 + v9366)
  t349 = (v9596 + v8915)
  t350 = (v9617 - v9598)
  t351 = (v9571 | v9504)
  t352 = concat(extract<63:8>(v9504), ((v9636 == 1) ? 0x1 : 0x0))
  t353 = (v9435 ^ v9640)
  t354 = (v9644 * v9640)
  t355 = (v9655 >> 0x3c)
  t356 = (v9664 >> 0x20)
  t357 = (v9666 >> (zext<64>(extract<7:0>(v9657)) & 0x3f))
  t358 = (v9673 ^ v9651)
  t359 = (v9680 * v9640)
  t360 = (v9687 ^ v9480)
  t361 = concat(0x0, ((v9720 == 1) ? 0x1 : 0x0))
  t362 = (v9743 ^ v9741)
  t363 = (v9745 * v9741)
  t364 = (v9756 >> 0x3c)
  t365 = (v9765 >> 0x20)
  t366 = (v9767 >> (zext<64>(extract<7:0>(v9758)) & 0x3f))
  t367 = (v9774 ^ v9752)
  t368 = (v9790 * v9741)
  t369 = (v9797 ^ v9480)
  t370 = (v9808 + v9801)
  t371 = (v9801 - v8915)
  t372 = (v9829 - v9160)
  t373 = (v9837 - v9366)
  t374 = (v9861 + v9853)
  t375 = (v9871 + v7737)
  t376 = (v9914 + v9906)
  t377 = (v9916 + 0x65887)
  t378 = (v9939 | v8664)
  t379 = (v9948 - v9950)
  t380 = (v9971 | v9941)
  t381 = (v9978 | v9985)
  t382 = (v9952 * v9987)
  t383 = (v9994 + v9950)
  t384 = (v10017 - v10019)
  t385 = (v10021 * v9987)
  t386 = (v10029 + v10019)
  t387 = (v9331 - v7776)
  t388 = (v10060 + v10052)
  t389 = (v9906 + v9914)
  t390 = (v10062 * v9985)
  t391 = (v10119 * v10076)
  t392 = (v10131 + v10127)
  t393 = (v10127 - v10141)
  t394 = (v9914 + v10145)
  t395 = (v10153 * v9985)
  t396 = (v9985 | v9962)
  t397 = (v10072 * v10176)
  t398 = (v10199 - v10184)
  t399 = (v10215 + v10207)
  t400 = (v10184 + 0x1)
  t401 = (v10176 - v10184)
  t402 = (v10217 * v10165)
  t403 = (v10225 + v10235)
  t404 = (v10227 - v10235)
  t405 = (v10291 - v10293)
  t406 = (v10295 * v9987)
  t407 = (v10303 + v10293)
  t408 = (v10074 * v10326)
  t409 = (v10332 * v10328)
  t410 = (v10334 + v10326)
  t411 = (v10346 * v10326)
  t412 = (v10352 * v10328)
  t413 = (v10348 + v10354)
  t414 = (v10358 * v10165)
  t415 = (v10338 + v10366)
  t416 = (v10354 - v10366)
  t417 = (v10420 + v10113)
  t418 = (v10434 - v10432)
  t419 = (v10452 + v10444)
  t420 = (v10113 + v10464)
  t421 = (v10532 * v10076)
  t422 = (v10145 - v10161)
  t423 = (v10546 + v10538)
  t424 = (v10442 + v10560)
  t425 = (v10562 + 0x65887)
  t426 = (v10141 + v10534)
  t427 = (v10572 + v10161)
  t428 = (v10596 + v10588)
  t429 = (v10598 + v10564)
  t430 = extract<63:56>(v2059)
  t431 = extract<55:48>(v2059)
  t432 = extract<47:40>(v2059)
  t433 = extract<39:32>(v2059)
  t434 = extract<31:24>(v2059)
  t435 = extract<23:16>(v2059)
  t436 = extract<15:8>(v2059)
  t437 = extract<63:56>(v2050)
  t438 = extract<55:48>(v2050)
  t439 = extract<47:40>(v2050)
  t440 = extract<39:32>(v2050)
  t441 = extract<31:24>(v2050)
  t442 = extract<23:16>(v2050)
  t443 = extract<15:8>(v2050)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2048)
  t452 = extract<55:48>(v2048)
  t453 = extract<47:40>(v2048)
  t454 = extract<39:32>(v2048)
  t455 = extract<31:24>(v2048)
  t456 = extract<23:16>(v2048)
  t457 = extract<15:8>(v2048)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2054)
  t473 = extract<55:48>(v2054)
  t474 = extract<47:40>(v2054)
  t475 = extract<39:32>(v2054)
  t476 = extract<31:24>(v2054)
  t477 = extract<23:16>(v2054)
  t478 = extract<15:8>(v2054)
  t479 = extract<63:56>(v2051)
  t480 = extract<55:48>(v2051)
  t481 = extract<47:40>(v2051)
  t482 = extract<39:32>(v2051)
  t483 = extract<31:24>(v2051)
  t484 = extract<23:16>(v2051)
  t485 = extract<15:8>(v2051)
  t486 = extract<63:56>(v2247)
  t487 = extract<55:48>(v2247)
  t488 = extract<47:40>(v2247)
  t489 = extract<39:32>(v2247)
  t490 = extract<31:24>(v2247)
  t491 = extract<23:16>(v2247)
  t492 = extract<15:8>(v2247)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2053)
  t501 = extract<55:48>(v2053)
  t502 = extract<47:40>(v2053)
  t503 = extract<39:32>(v2053)
  t504 = extract<31:24>(v2053)
  t505 = extract<23:16>(v2053)
  t506 = extract<15:8>(v2053)
  t507 = extract<63:56>(v2057)
  t508 = extract<55:48>(v2057)
  t509 = extract<47:40>(v2057)
  t510 = extract<39:32>(v2057)
  t511 = extract<31:24>(v2057)
  t512 = extract<23:16>(v2057)
  t513 = extract<15:8>(v2057)
  t514 = extract<63:56>(v2818)
  t515 = extract<55:48>(v2818)
  t516 = extract<47:40>(v2818)
  t517 = extract<39:32>(v2818)
  t518 = extract<31:24>(v2818)
  t519 = extract<23:16>(v2818)
  t520 = extract<15:8>(v2818)
  t521 = extract<63:56>(v2831)
  t522 = extract<55:48>(v2831)
  t523 = extract<47:40>(v2831)
  t524 = extract<39:32>(v2831)
  t525 = extract<31:24>(v2831)
  t526 = extract<23:16>(v2831)
  t527 = extract<15:8>(v2831)
  t528 = extract<63:56>(v2946)
  t529 = extract<55:48>(v2946)
  t530 = extract<47:40>(v2946)
  t531 = extract<39:32>(v2946)
  t532 = extract<31:24>(v2946)
  t533 = extract<23:16>(v2946)
  t534 = extract<15:8>(v2946)
  t535 = extract<63:56>(v2963)
  t536 = extract<55:48>(v2963)
  t537 = extract<47:40>(v2963)
  t538 = extract<39:32>(v2963)
  t539 = extract<31:24>(v2963)
  t540 = extract<23:16>(v2963)
  t541 = extract<15:8>(v2963)
  t542 = extract<63:56>(v2978)
  t543 = extract<55:48>(v2978)
  t544 = extract<47:40>(v2978)
  t545 = extract<39:32>(v2978)
  t546 = extract<31:24>(v2978)
  t547 = extract<23:16>(v2978)
  t548 = extract<15:8>(v2978)
  t549 = extract<63:56>(v2976)
  t550 = extract<55:48>(v2976)
  t551 = extract<47:40>(v2976)
  t552 = extract<39:32>(v2976)
  t553 = extract<31:24>(v2976)
  t554 = extract<23:16>(v2976)
  t555 = extract<15:8>(v2976)
  t556 = extract<63:56>(v3505)
  t557 = extract<55:48>(v3505)
  t558 = extract<47:40>(v3505)
  t559 = extract<39:32>(v3505)
  t560 = extract<31:24>(v3505)
  t561 = extract<23:16>(v3505)
  t562 = extract<15:8>(v3505)
  t563 = (v3924 - v3931)
  t564 = (extract<31:0>(v3948) & extract<31:0>(v3871))
  t565 = (0x1 & extract<31:0>(v4872))
  t566 = extract<63:56>(v4875)
  t567 = extract<55:48>(v4875)
  t568 = extract<47:40>(v4875)
  t569 = extract<39:32>(v4875)
  t570 = extract<31:24>(v4874)
  t571 = extract<23:16>(v4874)
  t572 = extract<15:8>(v4874)
  t573 = (v5142 - v5149)
  t574 = (v5273 - v5280)
  t575 = (v5362 - v5369)
  t576 = extract<63:56>(v5436)
  t577 = extract<55:48>(v5436)
  t578 = extract<47:40>(v5436)
  t579 = extract<39:32>(v5436)
  t580 = extract<31:24>(v5436)
  t581 = extract<23:16>(v5436)
  t582 = extract<15:8>(v5436)
  t583 = ((((v5288 == 1) ? 0x1 : 0x0) & ((v5157 == 1) ? 0x1 : 0x0)) & ((v5377 == 1) ? 0x1 : 0x0))
  t584 = zext<?>(v5528)
  t585 = extract<63:56>(v5585)
  t586 = extract<55:48>(v5585)
  t587 = extract<47:40>(v5585)
  t588 = extract<39:32>(v5585)
  t589 = extract<31:24>(v5585)
  t590 = extract<23:16>(v5585)
  t591 = extract<15:8>(v5585)
  t592 = extract<31:0>(v5613)
  t593 = extract<63:56>(v5689)
  t594 = extract<55:48>(v5689)
  t595 = extract<47:40>(v5689)
  t596 = extract<39:32>(v5689)
  t597 = extract<31:24>(v5689)
  t598 = extract<23:16>(v5689)
  t599 = extract<15:8>(v5689)
  t600 = extract<63:56>(v5861)
  t601 = extract<55:48>(v5861)
  t602 = extract<47:40>(v5861)
  t603 = extract<39:32>(v5861)
  t604 = extract<31:24>(v5861)
  t605 = extract<23:16>(v5861)
  t606 = extract<15:8>(v5861)
  t607 = extract<63:56>(v5843)
  t608 = extract<55:48>(v5843)
  t609 = extract<47:40>(v5843)
  t610 = extract<39:32>(v5843)
  t611 = extract<31:24>(v5843)
  t612 = extract<23:16>(v5843)
  t613 = extract<15:8>(v5843)
  t614 = extract<63:56>(v6028)
  t615 = extract<55:48>(v6028)
  t616 = extract<47:40>(v6028)
  t617 = extract<39:32>(v6028)
  t618 = extract<31:24>(v6028)
  t619 = extract<23:16>(v6028)
  t620 = extract<15:8>(v6028)
  t621 = extract<63:56>(v6114)
  t622 = extract<55:48>(v6114)
  t623 = extract<47:40>(v6114)
  t624 = extract<39:32>(v6114)
  t625 = extract<31:24>(v6114)
  t626 = extract<23:16>(v6114)
  t627 = extract<15:8>(v6114)
  t628 = extract<63:56>(v6264)
  t629 = extract<55:48>(v6264)
  t630 = extract<47:40>(v6264)
  t631 = extract<39:32>(v6264)
  t632 = extract<31:24>(v6264)
  t633 = extract<23:16>(v6264)
  t634 = extract<15:8>(v6264)
  t635 = (extract<31:0>(v6321) * 0xe5037757)
  t636 = extract<63:56>(v6433)
  t637 = extract<55:48>(v6433)
  t638 = extract<47:40>(v6433)
  t639 = extract<39:32>(v6433)
  t640 = extract<31:24>(v6433)
  t641 = extract<23:16>(v6433)
  t642 = extract<15:8>(v6433)
  t643 = ((((v5288 == 1) ? 0x1 : 0x0) & ((v5377 == 1) ? 0x1 : 0x0)) & ((v5157 == 1) ? 0x1 : 0x0))
  t644 = zext<?>(v6492)
  t645 = (v6493 | 0xcb52c831)
  t646 = extract<63:56>(v6607)
  t647 = extract<55:48>(v6607)
  t648 = extract<47:40>(v6607)
  t649 = extract<39:32>(v6607)
  t650 = extract<31:24>(v6607)
  t651 = extract<23:16>(v6607)
  t652 = extract<15:8>(v6607)
  t653 = extract<63:56>(v6936)
  t654 = extract<55:48>(v6936)
  t655 = extract<47:40>(v6936)
  t656 = extract<39:32>(v6936)
  t657 = extract<31:24>(v6936)
  t658 = extract<23:16>(v6936)
  t659 = extract<15:8>(v6936)
  t660 = extract<63:56>(v6990)
  t661 = extract<55:48>(v6990)
  t662 = extract<47:40>(v6990)
  t663 = extract<39:32>(v6990)
  t664 = extract<31:24>(v6990)
  t665 = extract<23:16>(v6990)
  t666 = extract<15:8>(v6990)
  t667 = extract<63:56>(v6942)
  t668 = extract<55:48>(v6942)
  t669 = extract<47:40>(v6942)
  t670 = extract<39:32>(v6942)
  t671 = extract<31:24>(v6942)
  t672 = extract<23:16>(v6942)
  t673 = extract<15:8>(v6942)
  t674 = extract<63:56>(v7068)
  t675 = extract<55:48>(v7068)
  t676 = extract<47:40>(v7068)
  t677 = extract<39:32>(v7068)
  t678 = extract<31:24>(v7068)
  t679 = extract<23:16>(v7068)
  t680 = extract<15:8>(v7068)
  t681 = extract<63:56>(v6970)
  t682 = extract<55:48>(v6970)
  t683 = extract<47:40>(v6970)
  t684 = extract<39:32>(v6970)
  t685 = extract<31:24>(v6970)
  t686 = extract<23:16>(v6970)
  t687 = extract<15:8>(v6970)
  t688 = extract<63:56>(v6952)
  t689 = extract<55:48>(v6952)
  t690 = extract<47:40>(v6952)
  t691 = extract<39:32>(v6952)
  t692 = extract<31:24>(v6952)
  t693 = extract<23:16>(v6952)
  t694 = extract<15:8>(v6952)
  t695 = extract<63:56>(v6958)
  t696 = extract<55:48>(v6958)
  t697 = extract<47:40>(v6958)
  t698 = extract<39:32>(v6958)
  t699 = extract<31:24>(v6958)
  t700 = extract<23:16>(v6958)
  t701 = extract<15:8>(v6958)
  t702 = extract<63:56>(v6962)
  t703 = extract<55:48>(v6962)
  t704 = extract<47:40>(v6962)
  t705 = extract<39:32>(v6962)
  t706 = extract<31:24>(v6962)
  t707 = extract<23:16>(v6962)
  t708 = extract<15:8>(v6962)
  t709 = extract<63:56>(v7195)
  t710 = extract<55:48>(v7195)
  t711 = extract<47:40>(v7195)
  t712 = extract<39:32>(v7195)
  t713 = extract<31:24>(v7195)
  t714 = extract<23:16>(v7195)
  t715 = extract<15:8>(v7195)
  t716 = extract<63:56>(v6964)
  t717 = extract<55:48>(v6964)
  t718 = extract<47:40>(v6964)
  t719 = extract<39:32>(v6964)
  t720 = extract<31:24>(v6964)
  t721 = extract<23:16>(v6964)
  t722 = extract<15:8>(v6964)
  t723 = extract<63:56>(v7192)
  t724 = extract<55:48>(v7192)
  t725 = extract<47:40>(v7192)
  t726 = extract<39:32>(v7192)
  t727 = extract<31:24>(v7192)
  t728 = extract<23:16>(v7192)
  t729 = extract<15:8>(v7192)
  t730 = extract<63:56>(v6978)
  t731 = extract<55:48>(v6978)
  t732 = extract<47:40>(v6978)
  t733 = extract<39:32>(v6978)
  t734 = extract<31:24>(v6978)
  t735 = extract<23:16>(v6978)
  t736 = extract<15:8>(v6978)
  t737 = extract<63:56>(v6982)
  t738 = extract<55:48>(v6982)
  t739 = extract<47:40>(v6982)
  t740 = extract<39:32>(v6982)
  t741 = extract<31:24>(v6982)
  t742 = extract<23:16>(v6982)
  t743 = extract<15:8>(v6982)
  t744 = extract<63:56>(v7356)
  t745 = extract<55:48>(v7356)
  t746 = extract<47:40>(v7356)
  t747 = extract<39:32>(v7356)
  t748 = extract<31:24>(v7356)
  t749 = extract<23:16>(v7356)
  t750 = extract<15:8>(v7356)
  t751 = extract<63:56>(v6992)
  t752 = extract<55:48>(v6992)
  t753 = extract<47:40>(v6992)
  t754 = extract<39:32>(v6992)
  t755 = extract<31:24>(v6992)
  t756 = extract<23:16>(v6992)
  t757 = extract<15:8>(v6992)
  t758 = extract<63:56>(v6996)
  t759 = extract<55:48>(v6996)
  t760 = extract<47:40>(v6996)
  t761 = extract<39:32>(v6996)
  t762 = extract<31:24>(v6996)
  t763 = extract<23:16>(v6996)
  t764 = extract<15:8>(v6996)
  t765 = extract<63:56>(v7750)
  t766 = extract<55:48>(v7750)
  t767 = extract<47:40>(v7750)
  t768 = extract<39:32>(v7750)
  t769 = extract<31:24>(v7750)
  t770 = extract<23:16>(v7750)
  t771 = extract<15:8>(v7750)
  t772 = extract<63:56>(v7763)
  t773 = extract<55:48>(v7763)
  t774 = extract<47:40>(v7763)
  t775 = extract<39:32>(v7763)
  t776 = extract<31:24>(v7763)
  t777 = extract<23:16>(v7763)
  t778 = extract<15:8>(v7763)
  t779 = extract<63:56>(v7821)
  t780 = extract<55:48>(v7821)
  t781 = extract<47:40>(v7821)
  t782 = extract<39:32>(v7821)
  t783 = extract<31:24>(v7821)
  t784 = extract<23:16>(v7821)
  t785 = extract<15:8>(v7821)
  t786 = extract<63:56>(v7903)
  t787 = extract<55:48>(v7903)
  t788 = extract<47:40>(v7903)
  t789 = extract<39:32>(v7903)
  t790 = extract<31:24>(v7903)
  t791 = extract<23:16>(v7903)
  t792 = extract<15:8>(v7903)
  t793 = extract<63:56>(v7925)
  t794 = extract<55:48>(v7925)
  t795 = extract<47:40>(v7925)
  t796 = extract<39:32>(v7925)
  t797 = extract<31:24>(v7925)
  t798 = extract<23:16>(v7925)
  t799 = extract<15:8>(v7925)
  t800 = (v8748 - v8755)
  t801 = (((v8686 == 1) ? 0x1 : 0x0) & 0x1)
  t802 = zext<?>(v8825)
  t803 = (extract<31:0>(v8785) & v8826)
  t804 = extract<63:56>(v8830)
  t805 = extract<55:48>(v8830)
  t806 = extract<47:40>(v8830)
  t807 = extract<39:32>(v8830)
  t808 = extract<31:24>(v8829)
  t809 = extract<23:16>(v8829)
  t810 = extract<15:8>(v8829)
  t811 = (v9231 - v9238)
  t812 = (0x1 & ((v9169 == 1) ? 0x1 : 0x0))
  t813 = zext<?>(v9297)
  t814 = (extract<31:0>(v9257) & v9298)
  t815 = extract<63:56>(v9302)
  t816 = extract<55:48>(v9302)
  t817 = extract<47:40>(v9302)
  t818 = extract<39:32>(v9302)
  t819 = extract<31:24>(v9301)
  t820 = extract<23:16>(v9301)
  t821 = extract<15:8>(v9301)
  t822 = extract<63:56>(v9598)
  t823 = extract<55:48>(v9598)
  t824 = extract<47:40>(v9598)
  t825 = extract<39:32>(v9598)
  t826 = extract<31:24>(v9598)
  t827 = extract<23:16>(v9598)
  t828 = extract<15:8>(v9598)
  t829 = (v9698 - v9705)
  t830 = extract<63:56>(v9810)
  t831 = extract<55:48>(v9810)
  t832 = extract<47:40>(v9810)
  t833 = extract<39:32>(v9810)
  t834 = extract<31:24>(v9810)
  t835 = extract<23:16>(v9810)
  t836 = extract<15:8>(v9810)
  t837 = extract<63:56>(v9918)
  t838 = extract<55:48>(v9918)
  t839 = extract<47:40>(v9918)
  t840 = extract<39:32>(v9918)
  t841 = extract<31:24>(v9918)
  t842 = extract<23:16>(v9918)
  t843 = extract<15:8>(v9918)
  t844 = extract<63:56>(v9998)
  t845 = extract<55:48>(v9998)
  t846 = extract<47:40>(v9998)
  t847 = extract<39:32>(v9998)
  t848 = extract<31:24>(v9998)
  t849 = extract<23:16>(v9998)
  t850 = extract<15:8>(v9998)
  t851 = extract<63:56>(v10033)
  t852 = extract<55:48>(v10033)
  t853 = extract<47:40>(v10033)
  t854 = extract<39:32>(v10033)
  t855 = extract<31:24>(v10033)
  t856 = extract<23:16>(v10033)
  t857 = extract<15:8>(v10033)
  t858 = extract<63:56>(v10076)
  t859 = extract<55:48>(v10076)
  t860 = extract<47:40>(v10076)
  t861 = extract<39:32>(v10076)
  t862 = extract<31:24>(v10076)
  t863 = extract<23:16>(v10076)
  t864 = extract<15:8>(v10076)
  t865 = extract<63:56>(v10094)
  t866 = extract<55:48>(v10094)
  t867 = extract<47:40>(v10094)
  t868 = extract<39:32>(v10094)
  t869 = extract<31:24>(v10094)
  t870 = extract<23:16>(v10094)
  t871 = extract<15:8>(v10094)
  t872 = extract<63:56>(v10270)
  t873 = extract<55:48>(v10270)
  t874 = extract<47:40>(v10270)
  t875 = extract<39:32>(v10270)
  t876 = extract<31:24>(v10270)
  t877 = extract<23:16>(v10270)
  t878 = extract<15:8>(v10270)
  t879 = extract<63:56>(v10307)
  t880 = extract<55:48>(v10307)
  t881 = extract<47:40>(v10307)
  t882 = extract<39:32>(v10307)
  t883 = extract<31:24>(v10307)
  t884 = extract<23:16>(v10307)
  t885 = extract<15:8>(v10307)
  t886 = extract<63:56>(v10390)
  t887 = extract<55:48>(v10390)
  t888 = extract<47:40>(v10390)
  t889 = extract<39:32>(v10390)
  t890 = extract<31:24>(v10390)
  t891 = extract<23:16>(v10390)
  t892 = extract<15:8>(v10390)
  t893 = extract<63:56>(v10484)
  t894 = extract<55:48>(v10484)
  t895 = extract<47:40>(v10484)
  t896 = extract<39:32>(v10484)
  t897 = extract<31:24>(v10484)
  t898 = extract<23:16>(v10484)
  t899 = extract<15:8>(v10484)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18176302d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805b3661: mov rbp, rsp
    rbp = v2783;

    // 0x1805b366b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805b3676: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x1805b367f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805b3688: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1805b368d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1805b3695: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1805b36d6: mov rcx, rsi
    rcx = v2846;

    // 0x1805b36d9: mov r9, rsi
    r9 = v2846;

    // 0x1805b36fd: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1805b370d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1805b3719: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1805b3721: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1805b3730: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1805b3769: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1805b37fe: mov r14, rax
    r14 = v3162;

    // 0x1805b3816: mov rax, r8
    rax = v2844;

    // 0x1805b3833: mov rdi, rdx
    rdi = v3248;

    // 0x1805b391b: mov rax, r10
    rax = v2976;

    // 0x1805b391e: xor r10, r9
    r10 = t1;

    // 0x1805b3921: imul r10, r9
    r10 = t2;

    // 0x1805b3925: mov rcx, r10
    rcx = v3514;

    // 0x1805b3928: shr rcx, 0x3c
    rcx = t3;

    // 0x1805b392c: mov r8, r10
    r8 = v3514;

    // 0x1805b392f: shr r8, 0x20
    r8 = t4;

    // 0x1805b3933: shr r8, cl
    r8 = t5;

    // 0x1805b3940: mov r14, rax
    r14 = v3505;

    // 0x1805b3943: xor r14, rbx
    r14 = t6;

    // 0x1805b3946: imul r14, rbx
    r14 = t7;

    // 0x1805b394a: mov rcx, r14
    rcx = v3554;

    // 0x1805b394d: shr rcx, 0x3c
    rcx = t8;

    // 0x1805b3951: mov rsi, r14
    rsi = v3554;

    // 0x1805b3954: shr rsi, 0x20
    rsi = t9;

    // 0x1805b3958: shr rsi, cl
    rsi = t10;

    // 0x1805b395b: xor r8, r10
    r8 = t11;

    // 0x1805b395e: imul r8, r9
    r8 = t12;

    // 0x1805b3962: xor rsi, r14
    rsi = t13;

    // 0x1805b3965: imul rsi, rbx
    rsi = t14;

    // 0x1805b3969: xor r8, rsi
    r8 = t15;

    // 0x1805b3976: add r9, r8
    r9 = t16;

    // 0x1805b3983: mov r10, rax
    r10 = v3505;

    // 0x1805b3986: xor r10, r8
    r10 = t17;

    // 0x1805b3989: imul r10, r8
    r10 = t18;

    // 0x1805b398d: mov rcx, r10
    rcx = v3633;

    // 0x1805b3990: shr rcx, 0x3c
    rcx = t19;

    // 0x1805b3994: mov rbx, r10
    rbx = v3633;

    // 0x1805b3997: shr rbx, 0x20
    rbx = t20;

    // 0x1805b399b: shr rbx, cl
    rbx = t21;

    // 0x1805b399e: xor rbx, r10
    rbx = t22;

    // 0x1805b39a1: imul rbx, r8
    rbx = t23;

    // 0x1805b39a5: xor rbx, rsi
    rbx = t24;

    // 0x1805b39b2: xor r8, rbx
    r8 = t25;

    // 0x1805b39bf: mov rbx, rax
    rbx = v3505;

    // 0x1805b39c9: xor rbx, r10
    rbx = t26;

    // 0x1805b39cc: imul rbx, r10
    rbx = t27;

    // 0x1805b39d0: mov rcx, rbx
    rcx = v3711;

    // 0x1805b39d3: shr rcx, 0x3c
    rcx = t28;

    // 0x1805b39d7: mov r14, rbx
    r14 = v3711;

    // 0x1805b39da: shr r14, 0x20
    r14 = t29;

    // 0x1805b39de: shr r14, cl
    r14 = t30;

    // 0x1805b39e1: xor r14, rbx
    r14 = t31;

    // 0x1805b39e4: imul r14, r10
    r14 = t32;

    // 0x1805b39e8: xor r14, rsi
    r14 = t33;

    // 0x1805b39f5: xor rcx, r14
    rcx = t34;

    // 0x1805b3a22: mov r12, r15
    r12 = v2881;

    // 0x1805b3a32: or rcx, r8
    rcx = t35;

    // 0x1805b3a35: sete bl
    rbx = t36;

    // 0x1805b3a42: mov r14, rax
    r14 = v3505;

    // 0x1805b3a45: xor r14, r8
    r14 = t37;

    // 0x1805b3a48: imul r14, r8
    r14 = t38;

    // 0x1805b3a4c: mov rcx, r14
    rcx = v3884;

    // 0x1805b3a4f: shr rcx, 0x3c
    rcx = t39;

    // 0x1805b3a53: mov r15, r14
    r15 = v3884;

    // 0x1805b3a56: shr r15, 0x20
    r15 = t40;

    // 0x1805b3a5a: shr r15, cl
    r15 = t41;

    // 0x1805b3a5d: xor r15, r14
    r15 = t42;

    // 0x1805b3a60: imul r15, r8
    r15 = t43;

    // 0x1805b3a64: xor r15, rsi
    r15 = t44;

    // 0x1805b3a77: sete r8b
    r8 = t45;

    // 0x1805b3a7b: and r8d, ebx
    r8 = t46;

    // 0x1805b3a7e: imul r8, r9
    r8 = t47;

    // 0x1805b3ab0: mov rax, qword ptr [rbp - 0x78]
    rax = v2991;

    // 0x1805b3ab4: mov r15, rax
    r15 = v3997;

    // 0x1805b3ab7: xor r15, r14
    r15 = v3995;

    // 0x1805b3abe: mov rcx, r15
    rcx = v4008;

    // 0x1805b3ac5: mov rbx, r15
    rbx = v4008;

    // 0x1805b3ad9: mov r9, rax
    r9 = v3997;

    // 0x1805b3adc: mov r10, rax
    r10 = v3997;

    // 0x1805b3adf: xor r9, r13
    r9 = v4037;

    // 0x1805b3ae6: mov rcx, r9
    rcx = v4050;

    // 0x1805b3aed: mov rdx, r9
    rdx = v4050;

    // 0x1805b3b15: mov rdi, rax
    rdi = v4110;

    // 0x1805b3b29: mov rbx, r10
    rbx = v4041;

    // 0x1805b3b2c: xor rbx, r9
    rbx = v4130;

    // 0x1805b3b33: mov rcx, rbx
    rcx = v4141;

    // 0x1805b3b3a: mov r14, rbx
    r14 = v4141;

    // 0x1805b3b5b: mov r9, rax
    r9 = v4190;

    // 0x1805b3b80: sub r15, r8
    r15 = t48;

    // 0x1805b3b83: add r15, 0x419cd
    r15 = t49;

    // 0x1805b3b8a: imul r15, rax
    r15 = v4253;

    // 0x1805b3b8e: mov rcx, rdi
    rcx = v4117;

    // 0x1805b3ba1: mov rax, r10
    rax = v4041;

    // 0x1805b3ba4: xor rax, r9
    rax = v4276;

    // 0x1805b3bab: mov rcx, rax
    rcx = v4287;

    // 0x1805b3bb2: mov r14, rax
    r14 = v4287;

    // 0x1805b3bbc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3277;

    // 0x1805b3bc0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3292;

    // 0x1805b3bfe: mov rdi, rcx
    rdi = v4384;

    // 0x1805b3c0f: mov rsi, r10
    rsi = v4041;

    // 0x1805b3c12: xor rsi, rax
    rsi = v4404;

    // 0x1805b3c19: mov rcx, rsi
    rcx = v4415;

    // 0x1805b3c20: mov r9, rsi
    r9 = v4415;

    // 0x1805b3c38: add r15, r8
    r15 = t50;

    // 0x1805b3c3b: mov rcx, r9
    rcx = v4455;

    // 0x1805b3c3e: sub rcx, r15
    rcx = t51;

    // 0x1805b3c4b: add r10, rcx
    r10 = t52;

    // 0x1805b3c5c: mov r13, r11
    r13 = v2848;

    // 0x1805b3c78: mov r11, rax
    r11 = v4538;

    // 0x1805b3c85: mov rax, qword ptr [rbp - 0x20]
    rax = v2818;

    // 0x1805b3c89: mov rsi, rax
    rsi = v4544;

    // 0x1805b3c8c: xor rsi, rdx
    rsi = t53;

    // 0x1805b3c8f: imul rsi, rdx
    rsi = t54;

    // 0x1805b3c93: mov rcx, rsi
    rcx = v4555;

    // 0x1805b3c96: shr rcx, 0x3c
    rcx = t55;

    // 0x1805b3c9a: mov r8, rsi
    r8 = v4555;

    // 0x1805b3c9d: shr r8, 0x20
    r8 = t56;

    // 0x1805b3ca1: shr r8, cl
    r8 = t57;

    // 0x1805b3ca4: add r10, r15
    r10 = v4473;

    // 0x1805b3ca7: xor r8, rsi
    r8 = t58;

    // 0x1805b3caa: imul r8, rdx
    r8 = t59;

    // 0x1805b3cb8: mov rdi, rax
    rdi = v4544;

    // 0x1805b3cbb: xor rdi, rdx
    rdi = t60;

    // 0x1805b3cbe: imul rdi, rdx
    rdi = t61;

    // 0x1805b3cc2: mov rcx, rdi
    rcx = v4614;

    // 0x1805b3cc5: shr rcx, 0x3c
    rcx = t62;

    // 0x1805b3cc9: mov rsi, rdi
    rsi = v4614;

    // 0x1805b3ccc: shr rsi, 0x20
    rsi = t63;

    // 0x1805b3cd0: shr rsi, cl
    rsi = t64;

    // 0x1805b3cd3: xor rsi, rdi
    rsi = t65;

    // 0x1805b3cd6: imul rsi, rdx
    rsi = t66;

    // 0x1805b3cda: xor r8, rsi
    r8 = t67;

    // 0x1805b3ce7: xor rdi, r8
    rdi = t68;

    // 0x1805b3cf4: mov r9, rax
    r9 = v4544;

    // 0x1805b3cf7: xor r9, rdx
    r9 = t69;

    // 0x1805b3cfa: imul r9, rdx
    r9 = t70;

    // 0x1805b3cfe: mov rcx, r9
    rcx = v4681;

    // 0x1805b3d01: shr rcx, 0x3c
    rcx = t71;

    // 0x1805b3d05: mov r8, r9
    r8 = v4681;

    // 0x1805b3d08: shr r8, 0x20
    r8 = t72;

    // 0x1805b3d0c: shr r8, cl
    r8 = t73;

    // 0x1805b3d0f: xor r8, r9
    r8 = t74;

    // 0x1805b3d12: imul r8, rdx
    r8 = t75;

    // 0x1805b3d16: xor r8, rsi
    r8 = t76;

    // 0x1805b3d23: mov r9, rax
    r9 = v4544;

    // 0x1805b3d26: xor r9, rdx
    r9 = t77;

    // 0x1805b3d29: imul r9, rdx
    r9 = t78;

    // 0x1805b3d2d: mov rcx, r9
    rcx = v4739;

    // 0x1805b3d30: shr rcx, 0x3c
    rcx = t79;

    // 0x1805b3d34: mov r14, r9
    r14 = v4739;

    // 0x1805b3d37: shr r14, 0x20
    r14 = t80;

    // 0x1805b3d3b: shr r14, cl
    r14 = t81;

    // 0x1805b3d48: xor rcx, r8
    rcx = t82;

    // 0x1805b3d4b: or rcx, rdi
    rcx = t83;

    // 0x1805b3d4e: xor r14, r9
    r14 = t84;

    // 0x1805b3d51: imul r14, rdx
    r14 = t85;

    // 0x1805b3d55: xor r14, rsi
    r14 = t86;

    // 0x1805b3d62: xor rdx, r14
    rdx = t87;

    // 0x1805b3d7c: sub r9, r10
    r9 = t88;

    // 0x1805b3d8a: imul r9, rdi
    r9 = v4833;

    // 0x1805b3d90: or rdx, rcx
    rdx = t89;

    // 0x1805b3d93: sete dil
    rdi = t90;

    // 0x1805b3d97: and r11d, edi
    r11 = t91;

    // 0x1805b3d9a: mov rbx, r11
    rbx = v4875;

    // 0x1805b3dae: xor rax, rdx
    rax = t92;

    // 0x1805b3db1: imul rax, rdx
    rax = t93;

    // 0x1805b3db5: mov rcx, rax
    rcx = v4904;

    // 0x1805b3db8: shr rcx, 0x3c
    rcx = t94;

    // 0x1805b3dbc: mov rdi, rax
    rdi = v4904;

    // 0x1805b3dbf: shr rdi, 0x20
    rdi = t95;

    // 0x1805b3dc3: shr rdi, cl
    rdi = t96;

    // 0x1805b3dc6: xor rdi, rax
    rdi = t97;

    // 0x1805b3dc9: imul rdi, rdx
    rdi = t98;

    // 0x1805b3dcd: xor rdi, rsi
    rdi = t99;

    // 0x1805b3dd0: sub rdi, r10
    rdi = t100;

    // 0x1805b3dd3: sub rdi, r9
    rdi = t101;

    // 0x1805b3de0: add rdx, rdi
    rdx = t102;

    // 0x1805b3ded: mov r11, qword ptr [rbp - 0x60]
    r11 = v2963;

    // 0x1805b3df1: mov r8, r11
    r8 = v4979;

    // 0x1805b3df4: xor r8, rdi
    r8 = t103;

    // 0x1805b3df7: imul r8, rdi
    r8 = t104;

    // 0x1805b3dfb: mov rcx, r8
    rcx = v4990;

    // 0x1805b3dfe: shr rcx, 0x3c
    rcx = t105;

    // 0x1805b3e02: mov rsi, r8
    rsi = v4990;

    // 0x1805b3e05: shr rsi, 0x20
    rsi = t106;

    // 0x1805b3e09: shr rsi, cl
    rsi = t107;

    // 0x1805b3e0c: xor rsi, r8
    rsi = t108;

    // 0x1805b3e19: mov r14, r11
    r14 = v4979;

    // 0x1805b3e1c: xor r14, r8
    r14 = t109;

    // 0x1805b3e1f: imul r14, r8
    r14 = t110;

    // 0x1805b3e23: mov rcx, r14
    rcx = v5037;

    // 0x1805b3e26: shr rcx, 0x3c
    rcx = t111;

    // 0x1805b3e2a: mov r15, r14
    r15 = v5037;

    // 0x1805b3e2d: shr r15, 0x20
    r15 = t112;

    // 0x1805b3e31: shr r15, cl
    r15 = t113;

    // 0x1805b3e34: imul rsi, rdi
    rsi = t114;

    // 0x1805b3e38: xor r15, r14
    r15 = t115;

    // 0x1805b3e3b: imul r15, r8
    r15 = t116;

    // 0x1805b3e3f: imul rdx, rbx
    rdx = t117;

    // 0x1805b3e4d: lea r12, [r9 + rdx]
    r12 = t118;

    // 0x1805b3e51: add r12, r10
    r12 = t119;

    // 0x1805b3e5e: sub r8, r12
    r8 = t120;

    // 0x1805b3e6c: xor r15, rsi
    r15 = t121;

    // 0x1805b3e96: mov rax, qword ptr [rbp - 0x28]
    rax = v3313;

    // 0x1805b3eac: mov rax, r11
    rax = v4979;

    // 0x1805b3eaf: xor rax, r14
    rax = t122;

    // 0x1805b3eb2: imul rax, r14
    rax = t123;

    // 0x1805b3eb6: mov rcx, rax
    rcx = v5203;

    // 0x1805b3eb9: shr rcx, 0x3c
    rcx = t124;

    // 0x1805b3ebd: mov r15, rax
    r15 = v5203;

    // 0x1805b3ec0: shr r15, 0x20
    r15 = t125;

    // 0x1805b3ec4: shr r15, cl
    r15 = t126;

    // 0x1805b3ec7: mov rcx, rbx
    rcx = v5165;

    // 0x1805b3eca: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3767;

    // 0x1805b3ed6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3457;

    // 0x1805b3eda: mov r13, qword ptr [rbp - 0x38]
    r13 = v3806;

    // 0x1805b3ee3: mov rbx, rcx
    rbx = v5232;

    // 0x1805b3ee6: xor r15, rax
    r15 = t127;

    // 0x1805b3ee9: imul r15, r14
    r15 = t128;

    // 0x1805b3eed: xor r15, rsi
    r15 = t129;

    // 0x1805b3efd: sete dil
    rdi = t130;

    // 0x1805b3f0f: mov r14, r11
    r14 = v4979;

    // 0x1805b3f12: xor r14, rax
    r14 = t131;

    // 0x1805b3f15: imul r14, rax
    r14 = t132;

    // 0x1805b3f19: mov rcx, r14
    rcx = v5307;

    // 0x1805b3f1c: shr rcx, 0x3c
    rcx = t133;

    // 0x1805b3f20: mov r15, r14
    r15 = v5307;

    // 0x1805b3f23: shr r15, 0x20
    r15 = t134;

    // 0x1805b3f27: shr r15, cl
    r15 = t135;

    // 0x1805b3f2a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3821;

    // 0x1805b3f2e: mov r13, qword ptr [rbp - 0x48]
    r13 = v3838;

    // 0x1805b3f36: xor r15, r14
    r15 = t136;

    // 0x1805b3f39: imul r15, rax
    r15 = t137;

    // 0x1805b3f3d: xor r15, rsi
    r15 = t138;

    // 0x1805b3f4d: sete r15b
    r15 = t139;

    // 0x1805b3f5f: mov r14, r11
    r14 = v4979;

    // 0x1805b3f62: xor r14, rax
    r14 = t140;

    // 0x1805b3f65: imul r14, rax
    r14 = t141;

    // 0x1805b3f69: mov rcx, r14
    rcx = v5396;

    // 0x1805b3f6c: shr rcx, 0x3c
    rcx = t142;

    // 0x1805b3f70: mov rbx, r14
    rbx = v5396;

    // 0x1805b3f73: shr rbx, 0x20
    rbx = t143;

    // 0x1805b3f77: shr rbx, cl
    rbx = t144;

    // 0x1805b3f7a: xor rbx, r14
    rbx = t145;

    // 0x1805b3f7d: imul rbx, rax
    rbx = t146;

    // 0x1805b3f81: xor rbx, rsi
    rbx = t147;

    // 0x1805b3f88: mov rax, rbx
    rax = v5436;

    // 0x1805b3f8b: sub rax, r10
    rax = t148;

    // 0x1805b3f8e: sub rax, r9
    rax = t149;

    // 0x1805b3f91: sub rax, rdx
    rax = t150;

    // 0x1805b3f94: sub rax, r8
    rax = v5472;

    // 0x1805b3fa1: add rcx, rax
    rcx = t151;

    // 0x1805b3fa4: add r12, qword ptr [rbp - 0xa0]
    r12 = t152;

    // 0x1805b3fab: add r12, r8
    r12 = v5498;

    // 0x1805b3fae: and dil, byte ptr [rbp - 0x28]
    rdi = t153;

    // 0x1805b3fb2: and dil, r15b
    rdi = t154;

    // 0x1805b3fb5: movzx eax, dil
    rax = t155;

    // 0x1805b3fc4: add r12, rcx
    r12 = v5506;

    // 0x1805b3fd1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4507;

    // 0x1805b3fdb: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x1805b3fdf: sub rax, rcx
    rax = t156;

    // 0x1805b3fec: add rdx, rax
    rdx = t157;

    // 0x1805b3ff3: mov rax, qword ptr [rbp - 0xc0]
    rax = v4360;

    // 0x1805b4001: mov r9b, byte ptr [rbp - 1]
    r9 = t158;

    // 0x1805b4005: mov edx, r9d
    rdx = t159;

    // 0x1805b4008: mov bl, byte ptr [rbp - 2]
    rbx = t160;

    // 0x1805b400b: or dl, bl
    rdx = t161;

    // 0x1805b4028: sub rax, r11
    rax = t162;

    // 0x1805b4035: add rdi, rax
    rdi = t163;

    // 0x1805b4038: mov r14, qword ptr [rbp - 0x30]
    r14 = v4384;

    // 0x1805b403c: or r14, qword ptr [rbp - 0x80]
    r14 = v4225;

    // 0x1805b4040: imul rdi, r14
    rdi = v5659;

    // 0x1805b4051: add r11, rdi
    r11 = t164;

    // 0x1805b4058: sub rdx, r11
    rdx = t165;

    // 0x1805b4065: add rsi, rdx
    rsi = t166;

    // 0x1805b4068: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4841;

    // 0x1805b406f: imul rsi, r11
    rsi = v5718;

    // 0x1805b4073: add rdi, rsi
    rdi = t167;

    // 0x1805b4076: neg rdi
    rdi = t168;

    // 0x1805b4079: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4875;

    // 0x1805b4080: imul rdi, r13
    rdi = t169;

    // 0x1805b4084: mov al, byte ptr [rbp - 3]
    rax = t170;

    // 0x1805b4087: or al, r9b
    rax = t171;

    // 0x1805b4090: or rdx, r13
    rdx = v5748;

    // 0x1805b4093: or r13, r11
    r13 = t172;

    // 0x1805b409d: mov r11, qword ptr [rbp - 0x20]
    r11 = v5125;

    // 0x1805b40a1: mov r15, r11
    r15 = v5800;

    // 0x1805b40a4: or r15, qword ptr [rbp - 0x18]
    r15 = v5532;

    // 0x1805b40a8: mov rbx, r13
    rbx = v5779;

    // 0x1805b40ab: or rbx, r15
    rbx = v5811;

    // 0x1805b40b2: or rbx, r8
    rbx = v5813;

    // 0x1805b40b5: imul rbx, qword ptr [rbp - 0x10]
    rbx = t173;

    // 0x1805b40c7: add rax, rbx
    rax = t174;

    // 0x1805b40d4: add rcx, r12
    rcx = t175;

    // 0x1805b40d7: add rcx, 0x18c2d
    rcx = t176;

    // 0x1805b40e2: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1805b40fc: mov rcx, r10
    rcx = v5564;

    // 0x1805b410f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2978;

    // 0x1805b4116: xor rbx, r9
    rbx = t177;

    // 0x1805b4119: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2946;

    // 0x1805b4120: mov rax, r10
    rax = v5934;

    // 0x1805b4123: sub rax, rbx
    rax = t178;

    // 0x1805b4126: or r8, r13
    r8 = v5779;

    // 0x1805b4129: imul r8, rax
    r8 = t179;

    // 0x1805b412d: add r8, rbx
    r8 = t180;

    // 0x1805b413a: sub rax, r8
    rax = t181;

    // 0x1805b414e: sub rbx, r8
    rbx = t182;

    // 0x1805b4151: add r8, rax
    r8 = v5957;

    // 0x1805b4154: sub rbx, rax
    rbx = v5988;

    // 0x1805b4161: add rax, rbx
    rax = t183;

    // 0x1805b4164: mov r11, qword ptr [rbp - 0x18]
    r11 = v5532;

    // 0x1805b416c: add rax, r8
    rax = v5996;

    // 0x1805b4181: mov rbx, rcx
    rbx = v5906;

    // 0x1805b4184: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5689;

    // 0x1805b4188: sub rax, rcx
    rax = t184;

    // 0x1805b418b: sub rax, rsi
    rax = t185;

    // 0x1805b418e: sub rax, rdi
    rax = t186;

    // 0x1805b419b: add r8, rax
    r8 = t187;

    // 0x1805b419e: add rsi, rcx
    rsi = t188;

    // 0x1805b41a1: add rsi, rdi
    rsi = t189;

    // 0x1805b41a8: add rsi, r8
    rsi = v6102;

    // 0x1805b41bd: mov r8, qword ptr [rbp - 0x88]
    r8 = v2846;

    // 0x1805b41e1: or rax, r11
    rax = v6162;

    // 0x1805b41e4: imul rax, rcx
    rax = v6143;

    // 0x1805b420e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3043;

    // 0x1805b4215: sub r9, rsi
    r9 = t190;

    // 0x1805b4218: or r14, r13
    r14 = t191;

    // 0x1805b421b: imul r14, r9
    r14 = t192;

    // 0x1805b421f: sub r10, rsi
    r10 = t193;

    // 0x1805b4222: sub r10, r14
    r10 = t194;

    // 0x1805b4229: add r10, r14
    r10 = v6232;

    // 0x1805b422c: add r10, rsi
    r10 = t195;

    // 0x1805b4241: mov r9, rbx
    r9 = v6056;

    // 0x1805b4261: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3505;

    // 0x1805b4268: imul esi, eax
    rsi = t196;

    // 0x1805b426b: xor rsi, rcx
    rsi = t197;

    // 0x1805b426e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2991;

    // 0x1805b4272: sub rcx, rsi
    rcx = t198;

    // 0x1805b4275: imul rcx, rdx
    rcx = t199;

    // 0x1805b4279: add rcx, rsi
    rcx = t200;

    // 0x1805b428a: sub rax, rcx
    rax = t201;

    // 0x1805b428d: mov rsi, rcx
    rsi = v6349;

    // 0x1805b429a: add rcx, rax
    rcx = t202;

    // 0x1805b42ab: mov r10, qword ptr [rbp - 0x20]
    r10 = v5125;

    // 0x1805b42b3: sub rax, rsi
    rax = t203;

    // 0x1805b42b6: add rsi, rcx
    rsi = v6371;

    // 0x1805b42b9: sub rax, rcx
    rax = v6395;

    // 0x1805b42c6: add rcx, rax
    rcx = t204;

    // 0x1805b42cd: add rcx, rsi
    rcx = v6403;

    // 0x1805b42d8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3017;

    // 0x1805b42df: mov r8, qword ptr [rbp - 0x98]
    r8 = v3346;

    // 0x1805b42e6: sub r8, rsi
    r8 = v6454;

    // 0x1805b42e9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3004;

    // 0x1805b42f0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3365;

    // 0x1805b42f7: sbb rdi, rcx
    rdi = v6466;

    // 0x1805b42fa: mov al, byte ptr [rbp - 0x40]
    rax = t205;

    // 0x1805b42fd: and al, byte ptr [rbp - 0x48]
    rax = t206;

    // 0x1805b4300: and al, byte ptr [rbp - 0x28]
    rax = t207;

    // 0x1805b4303: movzx eax, al
    rax = t208;

    // 0x1805b4306: or eax, r9d
    rax = t209;

    // 0x1805b4314: add r8, rsi
    r8 = v6452;

    // 0x1805b4337: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3030;

    // 0x1805b434e: or rdx, r15
    rdx = v5772;

    // 0x1805b4351: imul rdx, rcx
    rdx = v6586;

    // 0x1805b4362: add rcx, rdx
    rcx = t210;

    // 0x1805b437b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2805;

    // 0x1805b4382: add rax, rsi
    rax = v6632;

    // 0x1805b4392: add rcx, qword ptr [rbp - 0x50]
    rcx = t211;

    // 0x1805b43ae: add rdx, rax
    rdx = v6666;

    // 0x1805b43b5: add rdx, rcx
    rdx = v6668;

    // 0x1805b43ca: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4455;

    // 0x1805b43d4: mov rdx, rcx
    rdx = v6711;

    // 0x1805b43e8: add rcx, rax
    rcx = v6723;

    // 0x1805b43fd: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4225;

    // 0x1805b4401: imul rax, rsi
    rax = v6754;

    // 0x1805b440f: imul rsi, rcx
    rsi = v6762;

    // 0x1805b4425: sub rsi, rcx
    rsi = v6764;

    // 0x1805b4428: mov r8, rcx
    r8 = v6778;

    // 0x1805b4438: imul rcx, r13
    rcx = t212;

    // 0x1805b443c: sub rsi, rcx
    rsi = t213;

    // 0x1805b4449: add rdx, rsi
    rdx = t214;

    // 0x1805b4450: sub rsi, rdx
    rsi = v6806;

    // 0x1805b4453: mov rdi, rsi
    rdi = v6828;

    // 0x1805b4460: add rsi, rdi
    rsi = t215;

    // 0x1805b446e: add rax, r8
    rax = v6852;

    // 0x1805b4471: add rax, rcx
    rax = t216;

    // 0x1805b4474: add rax, rdx
    rax = v6868;

    // 0x1805b4477: add rax, rsi
    rax = v6876;

    // 0x1805b4484: add rcx, rax
    rcx = t217;

    // 0x1805b4487: add rcx, qword ptr [rbp - 0x10]
    rcx = t218;

    // 0x1805b4492: pop rbp
    rbp = v2057;

    // 0x1803f7a47: mov rsp, r12
    rsp = v5880;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5843;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6028;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6114;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6264;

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
    rax = v6433;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6607;

    // 0x180390143: pop rax
    rax = v6990;

    // 0x18039025e: pop rbx
    rbx = v6970;

    // 0x18039025f: pop rax
    rax = v7068;

    // 0x1803901b4: pop rax
    rax = v7195;

    // 0x181065b40: mov rax, qword ptr [r12]
    rax = v7622;

    // 0x180058d8a: mov rbp, rsp
    rbp = v7715;

    // 0x180058d94: mov rax, qword ptr [r12]
    rax = v7655;

    // 0x180058d9c: mov rax, qword ptr [r12 + 8]
    rax = v6936;

    // 0x180058da8: mov rax, qword ptr [r12 + 0x38]
    rax = v6942;

    // 0x180058db4: mov r10, qword ptr [r12 + 0x50]
    r10 = v7179;

    // 0x180058db9: mov rax, qword ptr [r12 + 0x78]
    rax = v7002;

    // 0x180058dc5: mov r11, qword ptr [r12 + 0x198]
    r11 = v7676;

    // 0x180058ded: mov rax, qword ptr [r12 + 0x80]
    rax = v6952;

    // 0x180058e03: mov rax, rcx
    rax = v7836;

    // 0x180058e16: imul rdx, rsi
    rdx = v7856;

    // 0x180058e3a: xor rdx, qword ptr [r12 + 0x120]
    rdx = t219;

    // 0x180058e49: mov rax, qword ptr [r12 + 0xa0]
    rax = v6958;

    // 0x180058e51: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v6962;

    // 0x180058e59: mov r8, qword ptr [r12 + 0x170]
    r8 = v7356;

    // 0x180058e72: mov rdi, qword ptr [r8 + rdi]
    rdi = v4841;

    // 0x180058e8a: mov r8, rcx
    r8 = v7836;

    // 0x180058e9d: imul r9, rsi
    r9 = v7974;

    // 0x180058eb5: mov r15, qword ptr [r8 + rdi]
    r15 = v4841;

    // 0x180058ec6: mov r13, r11
    r13 = v7791;

    // 0x180058ed9: imul rdi, rsi
    rdi = v8038;

    // 0x180058ef1: mov r10, r15
    r10 = v8015;

    // 0x180058efb: mov rcx, r10
    rcx = v8088;

    // 0x180058f02: mov r9, r10
    r9 = v8088;

    // 0x180058f16: mov rbx, r15
    rbx = v8015;

    // 0x180058f20: mov rcx, rbx
    rcx = v8128;

    // 0x180058f27: mov r8, rbx
    r8 = v8128;

    // 0x180058f2e: shr r8, cl
    r8 = v8143;

    // 0x180058f59: mov r10, r15
    r10 = v8015;

    // 0x180058f63: mov rcx, r10
    rcx = v8207;

    // 0x180058f6a: mov r11, r10
    r11 = v8207;

    // 0x180058f95: mov r11, r15
    r11 = v8015;

    // 0x180058fa3: mov rcx, r11
    rcx = v8285;

    // 0x180058faa: mov rbx, r11
    rbx = v8285;

    // 0x180058fdd: mov r10, r15
    r10 = v8015;

    // 0x180058fe7: mov rcx, r10
    rcx = v8368;

    // 0x180058fee: mov r11, r10
    r11 = v8368;

    // 0x180059016: mov r11, r8
    r11 = v8432;

    // 0x180059023: mov r10, rax
    r10 = v7921;

    // 0x180059026: xor r10, r9
    r10 = t220;

    // 0x180059029: imul r10, r9
    r10 = t221;

    // 0x18005902d: mov rcx, r10
    rcx = v8447;

    // 0x180059030: shr rcx, 0x3c
    rcx = t222;

    // 0x180059034: mov r8, r10
    r8 = v8447;

    // 0x180059037: shr r8, 0x20
    r8 = t223;

    // 0x18005903b: shr r8, cl
    r8 = t224;

    // 0x180059041: mov r15, r11
    r15 = v8476;

    // 0x180059048: xor r8, r10
    r8 = t225;

    // 0x18005904b: imul r8, r9
    r8 = t226;

    // 0x180059059: mov r11, rax
    r11 = v7921;

    // 0x18005905c: xor r11, r10
    r11 = t227;

    // 0x18005905f: imul r11, r10
    r11 = t228;

    // 0x180059063: mov rcx, r11
    rcx = v8518;

    // 0x180059066: shr rcx, 0x3c
    rcx = t229;

    // 0x18005906a: mov r9, r11
    r9 = v8518;

    // 0x18005906d: shr r9, 0x20
    r9 = t230;

    // 0x180059071: shr r9, cl
    r9 = t231;

    // 0x180059074: xor r9, r11
    r9 = t232;

    // 0x180059077: imul r9, r10
    r9 = t233;

    // 0x18005907b: xor r9, r8
    r9 = t234;

    // 0x180059088: mov r11, rax
    r11 = v7921;

    // 0x18005908b: xor r11, r10
    r11 = t235;

    // 0x18005908e: imul r11, r10
    r11 = t236;

    // 0x180059092: mov rcx, r11
    rcx = v8576;

    // 0x180059095: shr rcx, 0x3c
    rcx = t237;

    // 0x180059099: mov rbx, r11
    rbx = v8576;

    // 0x18005909c: shr rbx, 0x20
    rbx = t238;

    // 0x1800590a0: shr rbx, cl
    rbx = t239;

    // 0x1800590ad: xor rcx, r9
    rcx = t240;

    // 0x1800590b0: xor rbx, r11
    rbx = t241;

    // 0x1800590b3: imul rbx, r10
    rbx = t242;

    // 0x1800590b7: xor rbx, r8
    rbx = t243;

    // 0x1800590c4: xor r10, rbx
    r10 = t244;

    // 0x1800590da: sub r9, rdi
    r9 = v8654;

    // 0x1800590e5: imul r9, r11
    r9 = v8656;

    // 0x1800590e9: or r10, rcx
    r10 = t245;

    // 0x1800590ec: sete bl
    rbx = t246;

    // 0x1800590f9: mov r11, rax
    r11 = v7921;

    // 0x1800590fc: xor r11, r10
    r11 = t247;

    // 0x1800590ff: imul r11, r10
    r11 = t248;

    // 0x180059103: mov rcx, r11
    rcx = v8701;

    // 0x180059106: shr rcx, 0x3c
    rcx = t249;

    // 0x18005910a: mov r15, r11
    r15 = v8701;

    // 0x18005910d: shr r15, 0x20
    r15 = t250;

    // 0x180059111: shr r15, cl
    r15 = t251;

    // 0x180059114: and bl, sil
    rbx = t252;

    // 0x180059117: xor r15, r11
    r15 = t253;

    // 0x18005911a: imul r15, r10
    r15 = t254;

    // 0x18005911e: xor r15, r8
    r15 = t255;

    // 0x180059134: sete sil
    rsi = t256;

    // 0x180059138: mov r11, rsi
    r11 = v8783;

    // 0x180059145: xor rax, rsi
    rax = t257;

    // 0x180059148: imul rax, rsi
    rax = t258;

    // 0x18005914c: mov rcx, rax
    rcx = v8796;

    // 0x18005914f: shr rcx, 0x3c
    rcx = t259;

    // 0x180059153: mov r10, rax
    r10 = v8796;

    // 0x180059156: shr r10, 0x20
    r10 = t260;

    // 0x18005915a: shr r10, cl
    r10 = t261;

    // 0x18005915d: movzx ecx, bl
    rcx = t262;

    // 0x180059160: and r11d, ecx
    r11 = t263;

    // 0x180059167: xor r10, rax
    r10 = t264;

    // 0x18005916a: imul r10, rsi
    r10 = t265;

    // 0x18005916e: xor r10, r8
    r10 = t266;

    // 0x180059171: add r9, rdi
    r9 = v8677;

    // 0x180059174: sub r10, r9
    r10 = t267;

    // 0x180059181: add r15, r10
    r15 = t268;

    // 0x180059184: imul r15, r11
    r15 = t269;

    // 0x18005919a: add r15, r9
    r15 = t270;

    // 0x1800591a7: mov rsi, rdx
    rsi = v7923;

    // 0x1800591aa: xor rsi, r8
    rsi = t271;

    // 0x1800591ad: imul rsi, r8
    rsi = t272;

    // 0x1800591b1: mov rcx, rsi
    rcx = v8934;

    // 0x1800591b4: shr rcx, 0x3c
    rcx = t273;

    // 0x1800591b8: mov rdi, rsi
    rdi = v8934;

    // 0x1800591bb: shr rdi, 0x20
    rdi = t274;

    // 0x1800591bf: shr rdi, cl
    rdi = t275;

    // 0x1800591c2: xor rdi, rsi
    rdi = t276;

    // 0x1800591cf: mov r10, rdx
    r10 = v7923;

    // 0x1800591d2: xor r10, r9
    r10 = t277;

    // 0x1800591d5: imul r10, r9
    r10 = t278;

    // 0x1800591d9: mov rcx, r10
    rcx = v8981;

    // 0x1800591dc: shr rcx, 0x3c
    rcx = t279;

    // 0x1800591e0: mov rsi, r10
    rsi = v8981;

    // 0x1800591e3: shr rsi, 0x20
    rsi = t280;

    // 0x1800591e7: shr rsi, cl
    rsi = t281;

    // 0x1800591ea: imul rdi, r8
    rdi = t282;

    // 0x1800591ee: xor rsi, r10
    rsi = t283;

    // 0x1800591f1: imul rsi, r9
    rsi = t284;

    // 0x1800591f5: xor rdi, rsi
    rdi = t285;

    // 0x180059202: mov r9, rdx
    r9 = v7923;

    // 0x180059205: xor r9, r8
    r9 = t286;

    // 0x180059208: imul r9, r8
    r9 = t287;

    // 0x18005920c: mov rcx, r9
    rcx = v9043;

    // 0x18005920f: shr rcx, 0x3c
    rcx = t288;

    // 0x180059213: mov r10, r9
    r10 = v9043;

    // 0x180059216: shr r10, 0x20
    r10 = t289;

    // 0x18005921a: shr r10, cl
    r10 = t290;

    // 0x180059227: xor rcx, rdi
    rcx = t291;

    // 0x18005922a: xor r10, r9
    r10 = t292;

    // 0x18005922d: imul r10, r8
    r10 = t293;

    // 0x180059231: xor r10, rsi
    r10 = t294;

    // 0x18005923e: xor rdi, r10
    rdi = t295;

    // 0x180059252: mov r12, r8
    r12 = v9121;

    // 0x180059266: sub r14, r15
    r14 = t296;

    // 0x180059269: imul r14, r9
    r14 = v9152;

    // 0x18005926d: or rdi, rcx
    rdi = t297;

    // 0x180059270: sete bl
    rbx = t298;

    // 0x18005927d: mov r8, rdx
    r8 = v7923;

    // 0x180059280: xor r8, rdi
    r8 = t299;

    // 0x180059283: imul r8, rdi
    r8 = t300;

    // 0x180059287: mov rcx, r8
    rcx = v9184;

    // 0x18005928a: shr rcx, 0x3c
    rcx = t301;

    // 0x18005928e: mov r9, r8
    r9 = v9184;

    // 0x180059291: shr r9, 0x20
    r9 = t302;

    // 0x180059295: shr r9, cl
    r9 = t303;

    // 0x180059298: xor r9, r8
    r9 = t304;

    // 0x18005929b: imul r9, rdi
    r9 = t305;

    // 0x18005929f: and al, bl
    rax = t306;

    // 0x1800592a1: xor r9, rsi
    r9 = t307;

    // 0x1800592b3: sete dil
    rdi = t308;

    // 0x1800592b7: mov r8, rdi
    r8 = v9255;

    // 0x1800592c4: xor rdx, rdi
    rdx = t309;

    // 0x1800592c7: imul rdx, rdi
    rdx = t310;

    // 0x1800592cb: mov rcx, rdx
    rcx = v9268;

    // 0x1800592ce: shr rcx, 0x3c
    rcx = t311;

    // 0x1800592d2: mov rbx, rdx
    rbx = v9268;

    // 0x1800592d5: shr rbx, 0x20
    rbx = t312;

    // 0x1800592d9: shr rbx, cl
    rbx = t313;

    // 0x1800592dc: movzx eax, al
    rax = t314;

    // 0x1800592df: and r8d, eax
    r8 = t315;

    // 0x1800592e6: xor rbx, rdx
    rbx = t316;

    // 0x1800592e9: imul rbx, rdi
    rbx = t317;

    // 0x1800592ed: xor rbx, rsi
    rbx = t318;

    // 0x1800592f0: mov rax, rbx
    rax = v9331;

    // 0x1800592f3: sub rax, r15
    rax = t319;

    // 0x1800592f6: sub rax, r14
    rax = t320;

    // 0x180059303: add r11, rax
    r11 = t321;

    // 0x180059306: imul r11, r8
    r11 = t322;

    // 0x180059327: mov r9, qword ptr [rbp - 0x28]
    r9 = v7821;

    // 0x18005932b: mov rdi, r9
    rdi = v9391;

    // 0x18005932e: xor rdi, r10
    rdi = t323;

    // 0x180059331: imul rdi, r10
    rdi = t324;

    // 0x180059335: mov rcx, rdi
    rcx = v9402;

    // 0x180059338: shr rcx, 0x3c
    rcx = t325;

    // 0x18005933c: mov rdx, rdi
    rdx = v9402;

    // 0x18005933f: shr rdx, 0x20
    rdx = t326;

    // 0x180059343: shr rdx, cl
    rdx = t327;

    // 0x180059350: mov rax, r9
    rax = v9391;

    // 0x180059353: mov r13, r9
    r13 = v9391;

    // 0x180059356: xor rax, r8
    rax = t328;

    // 0x180059359: imul rax, r8
    rax = t329;

    // 0x18005935d: mov rcx, rax
    rcx = v9444;

    // 0x180059360: shr rcx, 0x3c
    rcx = t330;

    // 0x180059364: mov r9, rax
    r9 = v9444;

    // 0x180059367: shr r9, 0x20
    r9 = t331;

    // 0x18005936b: shr r9, cl
    r9 = t332;

    // 0x18005936e: xor rdx, rdi
    rdx = t333;

    // 0x180059371: imul rdx, r10
    rdx = t334;

    // 0x180059375: xor r9, rax
    r9 = t335;

    // 0x180059378: imul r9, r8
    r9 = t336;

    // 0x18005937c: xor r9, rdx
    r9 = t337;

    // 0x180059389: xor rax, r9
    rax = t338;

    // 0x180059396: mov r8, r13
    r8 = v9435;

    // 0x180059399: xor r8, rdi
    r8 = t339;

    // 0x18005939c: imul r8, rdi
    r8 = t340;

    // 0x1800593a0: mov rcx, r8
    rcx = v9522;

    // 0x1800593a3: shr rcx, 0x3c
    rcx = t341;

    // 0x1800593a7: mov r9, r8
    r9 = v9522;

    // 0x1800593aa: shr r9, 0x20
    r9 = t342;

    // 0x1800593ae: shr r9, cl
    r9 = t343;

    // 0x1800593b1: xor r9, r8
    r9 = t344;

    // 0x1800593b4: imul r9, rdi
    r9 = t345;

    // 0x1800593b8: xor r9, rdx
    r9 = t346;

    // 0x1800593c5: xor rcx, r9
    rcx = t347;

    // 0x1800593cf: lea rdi, [r14 + r11]
    rdi = t348;

    // 0x1800593d3: add rdi, r15
    rdi = t349;

    // 0x1800593e4: sub r8, rdi
    r8 = t350;

    // 0x1800593eb: or rcx, rax
    rcx = t351;

    // 0x1800593ee: sete al
    rax = t352;

    // 0x1800593fb: mov rdi, r13
    rdi = v9435;

    // 0x1800593fe: xor r13, r9
    r13 = t353;

    // 0x180059401: imul r13, r9
    r13 = t354;

    // 0x180059405: mov rcx, r13
    rcx = v9651;

    // 0x180059408: shr rcx, 0x3c
    rcx = t355;

    // 0x18005940c: mov r10, r13
    r10 = v9651;

    // 0x18005940f: shr r10, 0x20
    r10 = t356;

    // 0x180059413: shr r10, cl
    r10 = t357;

    // 0x180059416: xor r10, r13
    r10 = t358;

    // 0x180059419: imul r10, r9
    r10 = t359;

    // 0x180059420: xor r10, rdx
    r10 = t360;

    // 0x18005943d: mov rcx, qword ptr [rbp - 8]
    rcx = v8058;

    // 0x180059441: mov rax, qword ptr [rax + rcx]
    rax = v4841;

    // 0x180059449: sete r9b
    r9 = t361;

    // 0x180059457: mov r13, rdi
    r13 = v9642;

    // 0x18005945a: xor r13, r10
    r13 = t362;

    // 0x18005945d: imul r13, r10
    r13 = t363;

    // 0x180059461: mov rcx, r13
    rcx = v9752;

    // 0x180059464: shr rcx, 0x3c
    rcx = t364;

    // 0x180059468: mov rax, r13
    rax = v9752;

    // 0x18005946b: shr rax, 0x20
    rax = t365;

    // 0x18005946f: shr rax, cl
    rax = t366;

    // 0x180059479: xor rax, r13
    rax = t367;

    // 0x18005947c: imul rax, r10
    rax = t368;

    // 0x180059480: xor rax, rdx
    rax = t369;

    // 0x18005948d: add rcx, rax
    rcx = t370;

    // 0x180059494: sub rax, r15
    rax = t371;

    // 0x180059497: sub rax, r14
    rax = t372;

    // 0x18005949a: sub rax, r11
    rax = t373;

    // 0x18005949d: sub rax, r8
    rax = v9845;

    // 0x1800594aa: add rdx, rax
    rdx = t374;

    // 0x1800594ad: mov r14, qword ptr [rbp - 0x10]
    r14 = v9598;

    // 0x1800594b1: add r14, qword ptr [rbp - 0x40]
    r14 = t375;

    // 0x1800594b5: add r14, r8
    r14 = v9873;

    // 0x1800594b8: mov r11, r9
    r11 = v9783;

    // 0x1800594c3: add r14, rdx
    r14 = v9881;

    // 0x1800594d0: lea rdx, [rdi + r14]
    rdx = t376;

    // 0x1800594d4: add rdx, 0x65887
    rdx = t377;

    // 0x1800594db: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7618;

    // 0x1800594e2: mov r9, qword ptr [rbp - 0x18]
    r9 = v8830;

    // 0x1800594e6: or r9, qword ptr [rbp - 0x70]
    r9 = t378;

    // 0x1800594ea: mov rax, qword ptr [rbp - 0x90]
    rax = v7750;

    // 0x1800594f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8015;

    // 0x1800594f5: sub rax, rcx
    rax = t379;

    // 0x1800594f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v9578;

    // 0x1800594fc: mov r10, qword ptr [rbp - 0x68]
    r10 = v9132;

    // 0x180059500: or r8, r10
    r8 = v9962;

    // 0x180059503: or r8, r11
    r8 = v9964;

    // 0x180059506: or r8, r9
    r8 = t380;

    // 0x180059509: mov r11, qword ptr [rbp - 0x58]
    r11 = v9302;

    // 0x18005950d: or r8, r11
    r8 = t381;

    // 0x180059510: imul rax, r8
    rax = t382;

    // 0x180059514: add rax, rcx
    rax = t383;

    // 0x18005951b: mov rax, qword ptr [rbp - 0xa0]
    rax = v7763;

    // 0x180059522: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7903;

    // 0x180059529: sub rax, rcx
    rax = t384;

    // 0x18005952c: imul rax, r8
    rax = t385;

    // 0x180059530: add rax, rcx
    rax = t386;

    // 0x180059537: sub rbx, qword ptr [rbp - 0x38]
    rbx = t387;

    // 0x180059545: add rsi, rbx
    rsi = t388;

    // 0x180059548: mov rax, r9
    rax = v9941;

    // 0x18005954b: mov r15, r9
    r15 = v9941;

    // 0x18005954e: mov rbx, r9
    rbx = v9941;

    // 0x180059551: or rax, qword ptr [rbp - 0x78]
    rax = v10070;

    // 0x180059559: add r14, rdi
    r14 = t389;

    // 0x180059560: imul rsi, r11
    rsi = t390;

    // 0x180059575: imul r12, rax
    r12 = t391;

    // 0x180059583: add rdx, r12
    rdx = t392;

    // 0x180059586: imul rdx, r10
    rdx = v10133;

    // 0x18005958a: sub r12, rdx
    r12 = t393;

    // 0x18005958d: add rdi, r12
    rdi = t394;

    // 0x180059590: imul rdi, r11
    rdi = t395;

    // 0x180059594: or r11, r10
    r11 = t396;

    // 0x180059597: mov rax, qword ptr [rbp - 0xb0]
    rax = v7778;

    // 0x18005959e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7940;

    // 0x1800595a8: imul r15, rax
    r15 = t397;

    // 0x1800595b6: mov r9, qword ptr [rbp - 0x60]
    r9 = v8026;

    // 0x1800595c0: sub r10, r15
    r10 = t398;

    // 0x1800595cd: add r13, r10
    r13 = t399;

    // 0x1800595d0: lea r10, [r15 + rcx]
    r10 = t400;

    // 0x1800595d4: sub rax, r15
    rax = t401;

    // 0x1800595d7: imul r13, r11
    r13 = t402;

    // 0x1800595db: add r10, r13
    r10 = t403;

    // 0x1800595de: sub rax, r13
    rax = t404;

    // 0x1800595e1: mov r13, qword ptr [rbp - 0x20]
    r13 = v9578;

    // 0x1800595e5: mov r14, qword ptr [rbp - 0x48]
    r14 = v9783;

    // 0x1800595e9: or r13, r14
    r13 = v10257;

    // 0x1800595f0: add rax, r10
    rax = v10239;

    // 0x1800595f3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7618;

    // 0x1800595fb: mov rax, qword ptr [rbp - 0x28]
    rax = v7821;

    // 0x1800595ff: mov r10, qword ptr [rbp - 8]
    r10 = v9726;

    // 0x180059603: sub rax, r10
    rax = t405;

    // 0x180059606: imul rax, r8
    rax = t406;

    // 0x18005960a: add rax, r10
    rax = t407;

    // 0x180059614: mov rax, qword ptr [rbp - 0xa8]
    rax = v7925;

    // 0x18005961b: imul rbx, rax
    rbx = t408;

    // 0x180059629: imul r8, rbx
    r8 = t409;

    // 0x18005962d: add r8, rax
    r8 = t410;

    // 0x18005963a: imul r10, rax
    r10 = t411;

    // 0x180059648: imul r15, rbx
    r15 = t412;

    // 0x18005964c: add r10, r15
    r10 = t413;

    // 0x18005964f: imul r10, r11
    r10 = t414;

    // 0x180059653: add r8, r10
    r8 = t415;

    // 0x180059656: sub r15, r10
    r15 = t416;

    // 0x18005965d: add r15, r8
    r15 = v10370;

    // 0x180059674: mov r11, qword ptr [rbp - 0x38]
    r11 = v7776;

    // 0x180059678: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7737;

    // 0x180059680: add rbx, rsi
    rbx = t417;

    // 0x180059683: mov r15, rbx
    r15 = v10424;

    // 0x180059689: mov rbx, r11
    rbx = v10418;

    // 0x18005968c: sub r8, r15
    r8 = t418;

    // 0x180059699: add r11, r8
    r11 = t419;

    // 0x1800596a9: imul r11, r13
    r11 = 0x0;

    // 0x1800596ad: add rsi, r8
    rsi = t420;

    // 0x1800596b0: add rsi, r11
    rsi = v10476;

    // 0x1800596b3: mov r10, rcx
    r10 = v10278;

    // 0x1800596bd: mov rax, qword ptr [rbp - 0x50]
    rax = v9810;

    // 0x1800596c5: lea rcx, [rax + r8]
    rcx = v10464;

    // 0x1800596e1: imul rcx, qword ptr [rbp - 0x18]
    rcx = t421;

    // 0x1800596e6: sub r12, rdi
    r12 = t422;

    // 0x1800596f3: add rsi, r12
    rsi = t423;

    // 0x1800596f6: imul rsi, r13
    rsi = 0x0;

    // 0x1800596fa: mov rax, qword ptr [rbp - 0x10]
    rax = v10094;

    // 0x1800596fe: lea r8, [rbx + rax]
    r8 = t424;

    // 0x180059702: add r8, 0x65887
    r8 = t425;

    // 0x180059709: add rdx, rcx
    rdx = t426;

    // 0x18005970c: add rdx, rdi
    rdx = t427;

    // 0x18005970f: add rdx, rsi
    rdx = v10580;

    // 0x18005971c: add rax, rdx
    rax = t428;

    // 0x18005971f: add rax, r8
    rax = t429;

    // 0x180059722: mov r12, r10
    r12 = v10492;

    // 0x18005972c: pop rbp
    rbp = v6992;
    rsp = 0x7fff001fee38;

    // 0x1803befec: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10484;

    // 0x1803beff4: mov rax, qword ptr [r12 + 0x78]
    rax = v10270;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t437;
    *(uint8_t*)0x7fff001fee7e = t438;
    *(uint8_t*)0x7fff001fee7d = t439;
    *(uint8_t*)0x7fff001fee7c = t440;
    *(uint8_t*)0x7fff001fee7b = t441;
    *(uint8_t*)0x7fff001fee7a = t442;
    *(uint8_t*)0x7fff001fee79 = t443;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t451;
    *(uint8_t*)0x7fff001feebe = t452;
    *(uint8_t*)0x7fff001feebd = t453;
    *(uint8_t*)0x7fff001feebc = t454;
    *(uint8_t*)0x7fff001feebb = t455;
    *(uint8_t*)0x7fff001feeba = t456;
    *(uint8_t*)0x7fff001feeb9 = t457;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t458;
    *(uint8_t*)0x7fff001feec6 = t459;
    *(uint8_t*)0x7fff001feec5 = t460;
    *(uint8_t*)0x7fff001feec4 = t461;
    *(uint8_t*)0x7fff001feec3 = t462;
    *(uint8_t*)0x7fff001feec2 = t463;
    *(uint8_t*)0x7fff001feec1 = t464;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t465;
    *(uint8_t*)0x7fff001feee6 = t466;
    *(uint8_t*)0x7fff001feee5 = t467;
    *(uint8_t*)0x7fff001feee4 = t468;
    *(uint8_t*)0x7fff001feee3 = t469;
    *(uint8_t*)0x7fff001feee2 = t470;
    *(uint8_t*)0x7fff001feee1 = t471;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t472;
    *(uint8_t*)0x7fff001feefe = t473;
    *(uint8_t*)0x7fff001feefd = t474;
    *(uint8_t*)0x7fff001feefc = t475;
    *(uint8_t*)0x7fff001feefb = t476;
    *(uint8_t*)0x7fff001feefa = t477;
    *(uint8_t*)0x7fff001feef9 = t478;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t479;
    *(uint8_t*)0x7fff001fef0e = t480;
    *(uint8_t*)0x7fff001fef0d = t481;
    *(uint8_t*)0x7fff001fef0c = t482;
    *(uint8_t*)0x7fff001fef0b = t483;
    *(uint8_t*)0x7fff001fef0a = t484;
    *(uint8_t*)0x7fff001fef09 = t485;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t486;
    *(uint8_t*)0x7fff001fef36 = t487;
    *(uint8_t*)0x7fff001fef35 = t488;
    *(uint8_t*)0x7fff001fef34 = t489;
    *(uint8_t*)0x7fff001fef33 = t490;
    *(uint8_t*)0x7fff001fef32 = t491;
    *(uint8_t*)0x7fff001fef31 = t492;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t500;
    *(uint8_t*)0x7fff001fef7e = t501;
    *(uint8_t*)0x7fff001fef7d = t502;
    *(uint8_t*)0x7fff001fef7c = t503;
    *(uint8_t*)0x7fff001fef7b = t504;
    *(uint8_t*)0x7fff001fef7a = t505;
    *(uint8_t*)0x7fff001fef79 = t506;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t507;
    *(uint8_t*)0x7fff001fefbe = t508;
    *(uint8_t*)0x7fff001fefbd = t509;
    *(uint8_t*)0x7fff001fefbc = t510;
    *(uint8_t*)0x7fff001fefbb = t511;
    *(uint8_t*)0x7fff001fefba = t512;
    *(uint8_t*)0x7fff001fefb9 = t513;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e393c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18176303e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18176304c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181763061: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1805b3660: push rbp
    *(uint8_t*)0x7fff001fee37 = t507;
    *(uint8_t*)0x7fff001fee36 = t508;
    *(uint8_t*)0x7fff001fee35 = t509;
    *(uint8_t*)0x7fff001fee34 = t510;
    *(uint8_t*)0x7fff001fee33 = t511;
    *(uint8_t*)0x7fff001fee32 = t512;
    *(uint8_t*)0x7fff001fee31 = t513;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805b366f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1805b367b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t514;
    *(uint8_t*)0x7fff001fee16 = t515;
    *(uint8_t*)0x7fff001fee15 = t516;
    *(uint8_t*)0x7fff001fee14 = t517;
    *(uint8_t*)0x7fff001fee13 = t518;
    *(uint8_t*)0x7fff001fee12 = t519;
    *(uint8_t*)0x7fff001fee11 = t520;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1805b3684: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1805b36a7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xda392d58ce8cf737;

    // 0x1805b36bb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xda392d58ce8cf738;

    // 0x1805b36dc: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x1805b36f6: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1805b3702: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t528;
    *(uint8_t*)0x7fff001fed46 = t529;
    *(uint8_t*)0x7fff001fed45 = t530;
    *(uint8_t*)0x7fff001fed44 = t531;
    *(uint8_t*)0x7fff001fed43 = t532;
    *(uint8_t*)0x7fff001fed42 = t533;
    *(uint8_t*)0x7fff001fed41 = t534;
    *(uint64_t*)0x7fff001fed40 = v2946;

    // 0x1805b3715: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t535;
    *(uint8_t*)0x7fff001fedd6 = t536;
    *(uint8_t*)0x7fff001fedd5 = t537;
    *(uint8_t*)0x7fff001fedd4 = t538;
    *(uint8_t*)0x7fff001fedd3 = t539;
    *(uint8_t*)0x7fff001fedd2 = t540;
    *(uint8_t*)0x7fff001fedd1 = t541;
    *(uint64_t*)0x7fff001fedd0 = v2963;

    // 0x1805b3729: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t542;
    *(uint8_t*)0x7fff001fed4e = t543;
    *(uint8_t*)0x7fff001fed4d = t544;
    *(uint8_t*)0x7fff001fed4c = t545;
    *(uint8_t*)0x7fff001fed4b = t546;
    *(uint8_t*)0x7fff001fed4a = t547;
    *(uint8_t*)0x7fff001fed49 = t548;
    *(uint64_t*)0x7fff001fed48 = v2978;

    // 0x1805b3738: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2991;

    // 0x1805b3744: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3004;

    // 0x1805b3753: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3017;

    // 0x1805b3762: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3030;

    // 0x1805b3771: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x3a;
    *(uint8_t*)0x7fff001fed3e = 0x10;
    *(uint8_t*)0x7fff001fed3d = 0x93;
    *(uint8_t*)0x7fff001fed3c = 0x29;
    *(uint8_t*)0x7fff001fed3b = 0x84;
    *(uint8_t*)0x7fff001fed3a = 0xd6;
    *(uint8_t*)0x7fff001fed39 = 0x6f;
    *(uint64_t*)0x7fff001fed38 = v3043;

    // 0x1805b3778: mov qword ptr [rsi + rbx], rdi
    *(uint8_t*)0x7fff001fed07 = t542;
    *(uint8_t*)0x7fff001fed06 = t543;
    *(uint8_t*)0x7fff001fed05 = t544;
    *(uint8_t*)0x7fff001fed04 = t545;
    *(uint8_t*)0x7fff001fed03 = t546;
    *(uint8_t*)0x7fff001fed02 = t547;
    *(uint8_t*)0x7fff001fed01 = t548;
    *(uint64_t*)0x7fff001fed00 = v2978;

    // 0x1805b379d: mov qword ptr [rsi + rbx], r14
    *(uint8_t*)0x7fff001fed07 = t514;
    *(uint8_t*)0x7fff001fed06 = t515;
    *(uint8_t*)0x7fff001fed05 = t516;
    *(uint8_t*)0x7fff001fed04 = t517;
    *(uint8_t*)0x7fff001fed03 = t518;
    *(uint8_t*)0x7fff001fed02 = t519;
    *(uint8_t*)0x7fff001fed01 = t520;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x1805b37c2: mov qword ptr [rsi + rbx], r10
    *(uint8_t*)0x7fff001fed07 = t549;
    *(uint8_t*)0x7fff001fed06 = t550;
    *(uint8_t*)0x7fff001fed05 = t551;
    *(uint8_t*)0x7fff001fed04 = t552;
    *(uint8_t*)0x7fff001fed03 = t553;
    *(uint8_t*)0x7fff001fed02 = t554;
    *(uint8_t*)0x7fff001fed01 = t555;
    *(uint64_t*)0x7fff001fed00 = v2976;

    // 0x1805b3805: mov qword ptr [rsi + rbx], rdi
    *(uint64_t*)0x7fff001fed00 = v3181;

    // 0x1805b3819: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x1805b3854: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3277;

    // 0x1805b385b: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3292;

    // 0x1805b3867: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3313;

    // 0x1805b3887: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3346;

    // 0x1805b3892: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3365;

    // 0x1805b38f0: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3457;

    // 0x1805b39c2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t556;
    *(uint8_t*)0x7fff001fed5e = t557;
    *(uint8_t*)0x7fff001fed5d = t558;
    *(uint8_t*)0x7fff001fed5c = t559;
    *(uint8_t*)0x7fff001fed5b = t560;
    *(uint8_t*)0x7fff001fed5a = t561;
    *(uint8_t*)0x7fff001fed59 = t562;
    *(uint64_t*)0x7fff001fed58 = v3505;

    // 0x1805b39fc: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3767;

    // 0x1805b3a0f: mov dword ptr [rbp - 0x64], ebx
    *(uint32_t*)0x7fff001fedcc = 0xe572b36a;

    // 0x1805b3a16: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3806;

    // 0x1805b3a1e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3821;

    // 0x1805b3a2c: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3838;

    // 0x1805b3a74: cmp r15, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x1805b3a7b: and r8d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x1805b3a8c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bddf6a53f8bd40f;

    // 0x1805b3a9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bddf6a53f8bd410;

    // 0x1805b3b18: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xba;
    *(uint8_t*)0x7fff001fed6e = 0x39;
    *(uint8_t*)0x7fff001fed6d = 0x85;
    *(uint8_t*)0x7fff001fed6c = 0x1f;
    *(uint8_t*)0x7fff001fed6b = 0xfe;
    *(uint8_t*)0x7fff001fed6a = 0x7e;
    *(uint8_t*)0x7fff001fed69 = 0x70;
    *(uint64_t*)0x7fff001fed68 = v4110;

    // 0x1805b3b5e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0xb8;
    *(uint8_t*)0x7fff001fed65 = 0xc0;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x7a;
    *(uint8_t*)0x7fff001fed62 = 0x38;
    *(uint8_t*)0x7fff001fed61 = 0x3c;
    *(uint64_t*)0x7fff001fed60 = v4190;

    // 0x1805b3b72: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4225;

    // 0x1805b3bcb: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001fed00 = v4318;

    // 0x1805b3be9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0xf3;
    *(uint8_t*)0x7fff001fed74 = 0x89;
    *(uint8_t*)0x7fff001fed73 = 0x17;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v4360;

    // 0x1805b3c01: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4384;

    // 0x1805b3c34: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4455;

    // 0x1805b3c5f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb80d9918139de5d;

    // 0x1805b3c72: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb80d9918139de5e;

    // 0x1805b3d68: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4507;

    // 0x1805b3d83: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4841;

    // 0x1805b3d97: and r11d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1805b3d9d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t566;
    *(uint8_t*)0x7fff001fed86 = t567;
    *(uint8_t*)0x7fff001fed85 = t568;
    *(uint8_t*)0x7fff001fed84 = t569;
    *(uint8_t*)0x7fff001fed83 = t570;
    *(uint8_t*)0x7fff001fed82 = t571;
    *(uint8_t*)0x7fff001fed81 = t572;
    *(uint64_t*)0x7fff001fed80 = v4875;

    // 0x1805b3e43: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3836;

    // 0x1805b3e64: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5125;

    // 0x1805b3e79: cmp r15, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x1805b3e9a: movups xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffffd3de6a81e196cf0a;

    // 0x1805b3ed2: mov dword ptr [rbx + rcx], r13d
    *(uint32_t*)0x7fff001fed00 = 0xe572b36a;

    // 0x1805b3ede: mov qword ptr [r13 + rcx], rbx
    *(uint64_t*)0x7fff001fed00 = v5245;

    // 0x1805b3efa: cmp r15, rax
    *(bytes<0>*)<sym> = t574;

    // 0x1805b3f32: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fed07 = 0xe4;
    *(uint8_t*)0x7fff001fed06 = 0x2a;
    *(uint8_t*)0x7fff001fed05 = 0x55;
    *(uint8_t*)0x7fff001fed04 = 0x7d;
    *(uint8_t*)0x7fff001fed03 = 0x21;
    *(uint8_t*)0x7fff001fed02 = 0x8e;
    *(uint8_t*)0x7fff001fed01 = 0xbe;
    *(uint64_t*)0x7fff001fed00 = v5338;

    // 0x1805b3f4a: cmp r15, rax
    *(bytes<0>*)<sym> = t575;

    // 0x1805b3f84: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t576;
    *(uint8_t*)0x7fff001fede6 = t577;
    *(uint8_t*)0x7fff001fede5 = t578;
    *(uint8_t*)0x7fff001fede4 = t579;
    *(uint8_t*)0x7fff001fede3 = t580;
    *(uint8_t*)0x7fff001fede2 = t581;
    *(uint8_t*)0x7fff001fede1 = t582;
    *(uint64_t*)0x7fff001fede0 = v5436;

    // 0x1805b3fb5: movzx eax, dil
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1805b3fbc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5532;

    // 0x1805b3fef: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v5585;

    // 0x1805b4005: mov edx, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x1805b4054: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t593;
    *(uint8_t*)0x7fff001fedd6 = t594;
    *(uint8_t*)0x7fff001fedd5 = t595;
    *(uint8_t*)0x7fff001fedd4 = t596;
    *(uint8_t*)0x7fff001fedd3 = t597;
    *(uint8_t*)0x7fff001fedd2 = t598;
    *(uint8_t*)0x7fff001fedd1 = t599;
    *(uint64_t*)0x7fff001fedd0 = v5689;

    // 0x1805b40de: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v5861;

    // 0x1805b40e9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v5861;

    // 0x1805b40ed: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t607;
    *(uint8_t*)0x7fff001fee7e = t608;
    *(uint8_t*)0x7fff001fee7d = t609;
    *(uint8_t*)0x7fff001fee7c = t610;
    *(uint8_t*)0x7fff001fee7b = t611;
    *(uint8_t*)0x7fff001fee7a = t612;
    *(uint8_t*)0x7fff001fee79 = t613;
    *(uint64_t*)0x7fff001fee78 = v5843;

    // 0x1805b416f: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t614;
    *(uint8_t*)0x7fff001feebe = t615;
    *(uint8_t*)0x7fff001feebd = t616;
    *(uint8_t*)0x7fff001feebc = t617;
    *(uint8_t*)0x7fff001feebb = t618;
    *(uint8_t*)0x7fff001feeba = t619;
    *(uint8_t*)0x7fff001feeb9 = t620;
    *(uint64_t*)0x7fff001feeb8 = v6028;

    // 0x1805b41ab: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t621;
    *(uint8_t*)0x7fff001feec6 = t622;
    *(uint8_t*)0x7fff001feec5 = t623;
    *(uint8_t*)0x7fff001feec4 = t624;
    *(uint8_t*)0x7fff001feec3 = t625;
    *(uint8_t*)0x7fff001feec2 = t626;
    *(uint8_t*)0x7fff001feec1 = t627;
    *(uint64_t*)0x7fff001feec0 = v6114;

    // 0x1805b4206: mov qword ptr [r12 + 0xc0], rsi
    *(uint64_t*)0x7fff001fef00 = v6196;

    // 0x1805b422f: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t628;
    *(uint8_t*)0x7fff001fef66 = t629;
    *(uint8_t*)0x7fff001fef65 = t630;
    *(uint8_t*)0x7fff001fef64 = t631;
    *(uint8_t*)0x7fff001fef63 = t632;
    *(uint8_t*)0x7fff001fef62 = t633;
    *(uint8_t*)0x7fff001fef61 = t634;
    *(uint64_t*)0x7fff001fef60 = v6264;

    // 0x1805b4268: imul esi, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1805b42d0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v6433;

    // 0x1805b4303: movzx eax, al
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1805b4306: or eax, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x1805b431a: mov qword ptr [r12 + 0x180], r8
    *(uint64_t*)0x7fff001fefc0 = v6519;

    // 0x1805b4322: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v6527;

    // 0x1805b4365: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t646;
    *(uint8_t*)0x7fff001fefd6 = t647;
    *(uint8_t*)0x7fff001fefd5 = t648;
    *(uint8_t*)0x7fff001fefd4 = t649;
    *(uint8_t*)0x7fff001fefd3 = t650;
    *(uint8_t*)0x7fff001fefd2 = t651;
    *(uint8_t*)0x7fff001fefd1 = t652;
    *(uint64_t*)0x7fff001fefd0 = v6607;

    // 0x1805b43b8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6680;

    // 0x1805b43eb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6735;

    // 0x1803f7a61: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f7a66;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t653;
    *(uint8_t*)0x7fff001fee4e = t654;
    *(uint8_t*)0x7fff001fee4d = t655;
    *(uint8_t*)0x7fff001fee4c = t656;
    *(uint8_t*)0x7fff001fee4b = t657;
    *(uint8_t*)0x7fff001fee4a = t658;
    *(uint8_t*)0x7fff001fee49 = t659;
    *(uint64_t*)0x7fff001fee48 = v6936;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t660;
    *(uint8_t*)0x7fff001fee36 = t661;
    *(uint8_t*)0x7fff001fee35 = t662;
    *(uint8_t*)0x7fff001fee34 = t663;
    *(uint8_t*)0x7fff001fee33 = t664;
    *(uint8_t*)0x7fff001fee32 = t665;
    *(uint8_t*)0x7fff001fee31 = t666;
    *(uint64_t*)0x7fff001fee30 = v6990;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7054;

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
    *(uint8_t*)0x7fff001fee7f = t667;
    *(uint8_t*)0x7fff001fee7e = t668;
    *(uint8_t*)0x7fff001fee7d = t669;
    *(uint8_t*)0x7fff001fee7c = t670;
    *(uint8_t*)0x7fff001fee7b = t671;
    *(uint8_t*)0x7fff001fee7a = t672;
    *(uint8_t*)0x7fff001fee79 = t673;
    *(uint64_t*)0x7fff001fee78 = v6942;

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
    *(uint8_t*)0x7fff001fee2f = t674;
    *(uint8_t*)0x7fff001fee2e = t675;
    *(uint8_t*)0x7fff001fee2d = t676;
    *(uint8_t*)0x7fff001fee2c = t677;
    *(uint8_t*)0x7fff001fee2b = t678;
    *(uint8_t*)0x7fff001fee2a = t679;
    *(uint8_t*)0x7fff001fee29 = t680;
    *(uint64_t*)0x7fff001fee28 = v7068;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t681;
    *(uint8_t*)0x7fff001fee26 = t682;
    *(uint8_t*)0x7fff001fee25 = t683;
    *(uint8_t*)0x7fff001fee24 = t684;
    *(uint8_t*)0x7fff001fee23 = t685;
    *(uint8_t*)0x7fff001fee22 = t686;
    *(uint8_t*)0x7fff001fee21 = t687;
    *(uint64_t*)0x7fff001fee20 = v6970;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7179;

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
    *(uint64_t*)0x7fff001feeb8 = v7002;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t688;
    *(uint8_t*)0x7fff001feec6 = t689;
    *(uint8_t*)0x7fff001feec5 = t690;
    *(uint8_t*)0x7fff001feec4 = t691;
    *(uint8_t*)0x7fff001feec3 = t692;
    *(uint8_t*)0x7fff001feec2 = t693;
    *(uint8_t*)0x7fff001feec1 = t694;
    *(uint64_t*)0x7fff001feec0 = v6952;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7003;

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
    *(uint8_t*)0x7fff001feee7 = t695;
    *(uint8_t*)0x7fff001feee6 = t696;
    *(uint8_t*)0x7fff001feee5 = t697;
    *(uint8_t*)0x7fff001feee4 = t698;
    *(uint8_t*)0x7fff001feee3 = t699;
    *(uint8_t*)0x7fff001feee2 = t700;
    *(uint8_t*)0x7fff001feee1 = t701;
    *(uint64_t*)0x7fff001feee0 = v6958;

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
    *(uint8_t*)0x7fff001feeff = t702;
    *(uint8_t*)0x7fff001feefe = t703;
    *(uint8_t*)0x7fff001feefd = t704;
    *(uint8_t*)0x7fff001feefc = t705;
    *(uint8_t*)0x7fff001feefb = t706;
    *(uint8_t*)0x7fff001feefa = t707;
    *(uint8_t*)0x7fff001feef9 = t708;
    *(uint64_t*)0x7fff001feef8 = v6962;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v7195;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7343;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t716;
    *(uint8_t*)0x7fff001fef0e = t717;
    *(uint8_t*)0x7fff001fef0d = t718;
    *(uint8_t*)0x7fff001fef0c = t719;
    *(uint8_t*)0x7fff001fef0b = t720;
    *(uint8_t*)0x7fff001fef0a = t721;
    *(uint8_t*)0x7fff001fef09 = t722;
    *(uint64_t*)0x7fff001fef08 = v6964;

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
    *(uint8_t*)0x7fff001fef37 = t723;
    *(uint8_t*)0x7fff001fef36 = t724;
    *(uint8_t*)0x7fff001fef35 = t725;
    *(uint8_t*)0x7fff001fef34 = t726;
    *(uint8_t*)0x7fff001fef33 = t727;
    *(uint8_t*)0x7fff001fef32 = t728;
    *(uint8_t*)0x7fff001fef31 = t729;
    *(uint64_t*)0x7fff001fef30 = v7192;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6972;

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
    *(uint8_t*)0x7fff001fef67 = t730;
    *(uint8_t*)0x7fff001fef66 = t731;
    *(uint8_t*)0x7fff001fef65 = t732;
    *(uint8_t*)0x7fff001fef64 = t733;
    *(uint8_t*)0x7fff001fef63 = t734;
    *(uint8_t*)0x7fff001fef62 = t735;
    *(uint8_t*)0x7fff001fef61 = t736;
    *(uint64_t*)0x7fff001fef60 = v6978;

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
    *(uint8_t*)0x7fff001fef7f = t737;
    *(uint8_t*)0x7fff001fef7e = t738;
    *(uint8_t*)0x7fff001fef7d = t739;
    *(uint8_t*)0x7fff001fef7c = t740;
    *(uint8_t*)0x7fff001fef7b = t741;
    *(uint8_t*)0x7fff001fef7a = t742;
    *(uint8_t*)0x7fff001fef79 = t743;
    *(uint64_t*)0x7fff001fef78 = v6982;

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
    *(uint8_t*)0x7fff001fefb7 = t744;
    *(uint8_t*)0x7fff001fefb6 = t745;
    *(uint8_t*)0x7fff001fefb5 = t746;
    *(uint8_t*)0x7fff001fefb4 = t747;
    *(uint8_t*)0x7fff001fefb3 = t748;
    *(uint8_t*)0x7fff001fefb2 = t749;
    *(uint8_t*)0x7fff001fefb1 = t750;
    *(uint64_t*)0x7fff001fefb0 = v7356;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t751;
    *(uint8_t*)0x7fff001fefbe = t752;
    *(uint8_t*)0x7fff001fefbd = t753;
    *(uint8_t*)0x7fff001fefbc = t754;
    *(uint8_t*)0x7fff001fefbb = t755;
    *(uint8_t*)0x7fff001fefba = t756;
    *(uint8_t*)0x7fff001fefb9 = t757;
    *(uint64_t*)0x7fff001fefb8 = v6992;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t758;
    *(uint8_t*)0x7fff001fefd6 = t759;
    *(uint8_t*)0x7fff001fefd5 = t760;
    *(uint8_t*)0x7fff001fefd4 = t761;
    *(uint8_t*)0x7fff001fefd3 = t762;
    *(uint8_t*)0x7fff001fefd2 = t763;
    *(uint8_t*)0x7fff001fefd1 = t764;
    *(uint64_t*)0x7fff001fefd0 = v6996;

    // 0x1803f7a70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7622;

    // 0x181065b51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7655;

    // 0x181065b62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7676;

    // 0x180058d89: push rbp
    *(uint8_t*)0x7fff001fee37 = t751;
    *(uint8_t*)0x7fff001fee36 = t752;
    *(uint8_t*)0x7fff001fee35 = t753;
    *(uint8_t*)0x7fff001fee34 = t754;
    *(uint8_t*)0x7fff001fee33 = t755;
    *(uint8_t*)0x7fff001fee32 = t756;
    *(uint8_t*)0x7fff001fee31 = t757;
    *(uint64_t*)0x7fff001fee30 = v6992;

    // 0x180058d98: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xec;
    *(uint8_t*)0x7fff001fedf6 = 0x99;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0x80;
    *(uint8_t*)0x7fff001fedf3 = 0xad;
    *(uint8_t*)0x7fff001fedf2 = 0x5a;
    *(uint8_t*)0x7fff001fedf1 = 0x40;
    *(uint64_t*)0x7fff001fedf0 = v7737;

    // 0x180058da1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t765;
    *(uint8_t*)0x7fff001feda6 = t766;
    *(uint8_t*)0x7fff001feda5 = t767;
    *(uint8_t*)0x7fff001feda4 = t768;
    *(uint8_t*)0x7fff001feda3 = t769;
    *(uint8_t*)0x7fff001feda2 = t770;
    *(uint8_t*)0x7fff001feda1 = t771;
    *(uint64_t*)0x7fff001feda0 = v7750;

    // 0x180058dad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t772;
    *(uint8_t*)0x7fff001fed96 = t773;
    *(uint8_t*)0x7fff001fed95 = t774;
    *(uint8_t*)0x7fff001fed94 = t775;
    *(uint8_t*)0x7fff001fed93 = t776;
    *(uint8_t*)0x7fff001fed92 = t777;
    *(uint8_t*)0x7fff001fed91 = t778;
    *(uint64_t*)0x7fff001fed90 = v7763;

    // 0x180058dbe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x80;
    *(uint8_t*)0x7fff001fed82 = 0x3f;
    *(uint8_t*)0x7fff001fed81 = 0x7a;
    *(uint64_t*)0x7fff001fed80 = v7778;

    // 0x180058de6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x35f332b4813d06bc;

    // 0x180058df5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t779;
    *(uint8_t*)0x7fff001fee0e = t780;
    *(uint8_t*)0x7fff001fee0d = t781;
    *(uint8_t*)0x7fff001fee0c = t782;
    *(uint8_t*)0x7fff001fee0b = t783;
    *(uint8_t*)0x7fff001fee0a = t784;
    *(uint8_t*)0x7fff001fee09 = t785;
    *(uint64_t*)0x7fff001fee08 = v7821;

    // 0x180058e42: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t786;
    *(uint8_t*)0x7fff001fedae = t787;
    *(uint8_t*)0x7fff001fedad = t788;
    *(uint8_t*)0x7fff001fedac = t789;
    *(uint8_t*)0x7fff001fedab = t790;
    *(uint8_t*)0x7fff001fedaa = t791;
    *(uint8_t*)0x7fff001feda9 = t792;
    *(uint64_t*)0x7fff001feda8 = v7903;

    // 0x180058e61: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t793;
    *(uint8_t*)0x7fff001fed8e = t794;
    *(uint8_t*)0x7fff001fed8d = t795;
    *(uint8_t*)0x7fff001fed8c = t796;
    *(uint8_t*)0x7fff001fed8b = t797;
    *(uint8_t*)0x7fff001fed8a = t798;
    *(uint8_t*)0x7fff001fed89 = t799;
    *(uint64_t*)0x7fff001fed88 = v7925;

    // 0x180058e76: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7940;

    // 0x180058ea1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v7776;

    // 0x180058ee3: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v8058;

    // 0x180058f98: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8015;

    // 0x18005900f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7772ae84d7a6978a;

    // 0x180059044: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8476;

    // 0x1800590e1: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8664;

    // 0x18005912b: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v7618;

    // 0x180059131: cmp r15, rcx
    *(bytes<0>*)<sym> = t800;

    // 0x18005915d: movzx ecx, bl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x180059160: and r11d, ecx
    *(bytes<0>*)<sym> = t803;

    // 0x180059163: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t804;
    *(uint8_t*)0x7fff001fee1e = t805;
    *(uint8_t*)0x7fff001fee1d = t806;
    *(uint8_t*)0x7fff001fee1c = t807;
    *(uint8_t*)0x7fff001fee1b = t808;
    *(uint8_t*)0x7fff001fee1a = t809;
    *(uint8_t*)0x7fff001fee19 = t810;
    *(uint64_t*)0x7fff001fee18 = v8830;

    // 0x180059194: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x192d79de1b6d187e;

    // 0x180059241: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x92;
    *(uint8_t*)0x7fff001fedd6 = 0x7e;
    *(uint8_t*)0x7fff001fedd5 = 0x21;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint8_t*)0x7fff001fedd3 = 0xc1;
    *(uint8_t*)0x7fff001fedd2 = 0xcc;
    *(uint8_t*)0x7fff001fedd1 = 0xf3;
    *(uint64_t*)0x7fff001fedd0 = v8026;

    // 0x180059258: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9132;

    // 0x1800592b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x1800592dc: movzx eax, al
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x1800592df: and r8d, eax
    *(bytes<0>*)<sym> = t814;

    // 0x1800592e2: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t815;
    *(uint8_t*)0x7fff001fedde = t816;
    *(uint8_t*)0x7fff001feddd = t817;
    *(uint8_t*)0x7fff001feddc = t818;
    *(uint8_t*)0x7fff001feddb = t819;
    *(uint8_t*)0x7fff001fedda = t820;
    *(uint8_t*)0x7fff001fedd9 = t821;
    *(uint64_t*)0x7fff001fedd8 = v9302;

    // 0x180059316: cmp r13, rax
    *(bytes<0>*)<sym> = 0xda7f4c3c5db015c6;

    // 0x1800593cb: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9578;

    // 0x1800593d6: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t822;
    *(uint8_t*)0x7fff001fee26 = t823;
    *(uint8_t*)0x7fff001fee25 = t824;
    *(uint8_t*)0x7fff001fee24 = t825;
    *(uint8_t*)0x7fff001fee23 = t826;
    *(uint8_t*)0x7fff001fee22 = t827;
    *(uint8_t*)0x7fff001fee21 = t828;
    *(uint64_t*)0x7fff001fee20 = v9598;

    // 0x180059430: cmp r10, rax
    *(bytes<0>*)<sym> = t829;

    // 0x180059445: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9726;

    // 0x180059490: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t830;
    *(uint8_t*)0x7fff001fede6 = t831;
    *(uint8_t*)0x7fff001fede5 = t832;
    *(uint8_t*)0x7fff001fede4 = t833;
    *(uint8_t*)0x7fff001fede3 = t834;
    *(uint8_t*)0x7fff001fede2 = t835;
    *(uint8_t*)0x7fff001fede1 = t836;
    *(uint64_t*)0x7fff001fede0 = v9810;

    // 0x1800594bb: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9783;

    // 0x1800594df: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t837;
    *(uint8_t*)0x7fff001fee46 = t838;
    *(uint8_t*)0x7fff001fee45 = t839;
    *(uint8_t*)0x7fff001fee44 = t840;
    *(uint8_t*)0x7fff001fee43 = t841;
    *(uint8_t*)0x7fff001fee42 = t842;
    *(uint8_t*)0x7fff001fee41 = t843;
    *(uint64_t*)0x7fff001fee40 = v9918;

    // 0x180059517: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v9998;

    // 0x180059533: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t851;
    *(uint8_t*)0x7fff001fee7e = t852;
    *(uint8_t*)0x7fff001fee7d = t853;
    *(uint8_t*)0x7fff001fee7c = t854;
    *(uint8_t*)0x7fff001fee7b = t855;
    *(uint8_t*)0x7fff001fee7a = t856;
    *(uint8_t*)0x7fff001fee79 = t857;
    *(uint64_t*)0x7fff001fee78 = v10033;

    // 0x180059555: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t858;
    *(uint8_t*)0x7fff001fee1e = t859;
    *(uint8_t*)0x7fff001fee1d = t860;
    *(uint8_t*)0x7fff001fee1c = t861;
    *(uint8_t*)0x7fff001fee1b = t862;
    *(uint8_t*)0x7fff001fee1a = t863;
    *(uint8_t*)0x7fff001fee19 = t864;
    *(uint64_t*)0x7fff001fee18 = v10076;

    // 0x18005955c: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t865;
    *(uint8_t*)0x7fff001fee26 = t866;
    *(uint8_t*)0x7fff001fee25 = t867;
    *(uint8_t*)0x7fff001fee24 = t868;
    *(uint8_t*)0x7fff001fee23 = t869;
    *(uint8_t*)0x7fff001fee22 = t870;
    *(uint8_t*)0x7fff001fee21 = t871;
    *(uint64_t*)0x7fff001fee20 = v10094;

    // 0x1800595f7: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t872;
    *(uint8_t*)0x7fff001feebe = t873;
    *(uint8_t*)0x7fff001feebd = t874;
    *(uint8_t*)0x7fff001feebc = t875;
    *(uint8_t*)0x7fff001feebb = t876;
    *(uint8_t*)0x7fff001feeba = t877;
    *(uint8_t*)0x7fff001feeb9 = t878;
    *(uint64_t*)0x7fff001feeb8 = v10270;

    // 0x18005960d: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t879;
    *(uint8_t*)0x7fff001feec6 = t880;
    *(uint8_t*)0x7fff001feec5 = t881;
    *(uint8_t*)0x7fff001feec4 = t882;
    *(uint8_t*)0x7fff001feec3 = t883;
    *(uint8_t*)0x7fff001feec2 = t884;
    *(uint8_t*)0x7fff001feec1 = t885;
    *(uint64_t*)0x7fff001feec0 = v10307;

    // 0x180059660: mov qword ptr [rcx + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t886;
    *(uint8_t*)0x7fff001fefb6 = t887;
    *(uint8_t*)0x7fff001fefb5 = t888;
    *(uint8_t*)0x7fff001fefb4 = t889;
    *(uint8_t*)0x7fff001fefb3 = t890;
    *(uint8_t*)0x7fff001fefb2 = t891;
    *(uint8_t*)0x7fff001fefb1 = t892;
    *(uint64_t*)0x7fff001fefb0 = v10390;

    // 0x1800596b6: mov qword ptr [rcx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t893;
    *(uint8_t*)0x7fff001fefde = t894;
    *(uint8_t*)0x7fff001fefdd = t895;
    *(uint8_t*)0x7fff001fefdc = t896;
    *(uint8_t*)0x7fff001fefdb = t897;
    *(uint8_t*)0x7fff001fefda = t898;
    *(uint8_t*)0x7fff001fefd9 = t899;
    *(uint64_t*)0x7fff001fefd8 = v10484;

    // 0x1800596d0: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3c;
    *(uint8_t*)0x7fff001fefe1 = 0xd0;
    *(uint64_t*)0x7fff001fefe0 = v10513;
```
