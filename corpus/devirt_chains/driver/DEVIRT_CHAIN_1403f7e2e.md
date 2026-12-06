# Devirtualized pseudocode — chain driver_1403f7e2e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f7e2e` |
| seed | `0x3eebd0dcf3ed6d28` |
| insns_emulated | `4000` |
| expected_insns | `1308` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb86a5ffbd15cd6a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1516 |
| raw mem_writes | 7931 |
| stmts after lifting | 5417 |
| constant-only writes before fold | 3101 |
| constant-only writes after fold  | 3101 |
| byte-stores coalesced | 412 |
| stmts killed by DCE | 2260 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0xd705e45cd4b0149c
   rcx = 0xbfa2b3795ad8fe9c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea8
   rip = 0xb86a5ffbd15cd6a6
```

## CSE common sub-expressions

```
    t1 = (v4073 ^ v4069)
    t2 = (v4075 * v4069)
    t3 = (v4086 >> 0x3c)
    t4 = (v4095 >> 0x20)
    t5 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
    t6 = (v4104 ^ v4082)
    t7 = (v4120 ^ v4118)
    t8 = (v4122 * v4118)
    t9 = (v4133 >> 0x3c)
   t10 = (v4142 >> 0x20)
   t11 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t12 = (v4111 * v4069)
   t13 = (v4151 ^ v4129)
   t14 = (v4162 * v4118)
   t15 = (v4169 ^ v4158)
   t16 = (v4182 ^ v4180)
   t17 = (v4184 * v4180)
   t18 = (v4195 >> 0x3c)
   t19 = (v4204 >> 0x20)
   t20 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t21 = (v4220 ^ v4173)
   t22 = (v4213 ^ v4191)
   t23 = (v4229 * v4180)
   t24 = (v4236 ^ v4158)
   t25 = (v4247 ^ v4240)
   t26 = (v4249 | v4222)
   t27 = concat(0x0, ((v4272 == 1) ? 0x1 : 0x0))
   t28 = (v4071 ^ v4276)
   t29 = (v4278 * v4276)
   t30 = (v4289 >> 0x3c)
   t31 = (v4298 >> 0x20)
   t32 = (v4300 >> (zext<64>(extract<7:0>(v4291)) & 0x3f))
   t33 = (v4307 ^ v4285)
   t34 = (v4314 * v4276)
   t35 = (v4321 ^ v4158)
   t36 = concat(0x0, ((v4340 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4346)
   t38 = (v4450 * v4452)
   t39 = (v4469 * v4454)
   t40 = (v4471 - v4452)
   t41 = (v4371 + v4486)
   t42 = (v4532 + 0x48a391460706806e)
   t43 = concat(extract<63:8>(v4452), 0x1)
   t44 = (v4637 * v4650)
   t45 = (v4667 * v4652)
   t46 = (v4669 - v4650)
   t47 = (v4446 + v4684)
   t48 = (v4813 ^ v4809)
   t49 = (v4815 * v4809)
   t50 = (v4826 >> 0x3c)
   t51 = (v4835 >> 0x20)
   t52 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t53 = (v4844 ^ v4822)
   t54 = (v4855 * v4809)
   t55 = (v4862 ^ v4158)
   t56 = (v4884 + v4866)
   t57 = (v4886 * v4448)
   t58 = (v4898 - v4894)
   t59 = (v4931 * v3193)
   t60 = zext<?>(v4945)
   t61 = zext<?>(v4948)
   t62 = zext<?>(v4956)
   t63 = zext<?>(v4959)
   t64 = (v4978 >> 0x1a)
   t65 = zext<?>(v4987)
   t66 = zext<?>(v4990)
   t67 = concat(0x0, (((~(v5007) & ~(v5011)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5015)
   t69 = zext<?>(v5024)
   t70 = (v5025 << 0x1a)
   t71 = (v4960 | v5035)
   t72 = (v4939 >> 0x34)
   t73 = zext<?>(v5065)
   t74 = zext<?>(v5074)
   t75 = concat(0x0, (((~(v5091) & ~(v5095)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v5111 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5115)
   t78 = zext<?>(v5123)
   t79 = zext<?>(v5131)
   t80 = (v5132 << 0x34)
   t81 = (v5042 & v5147)
   t82 = (v5149 | v5140)
   t83 = (v5165 ^ v5163)
   t84 = (v5167 * v5163)
   t85 = (v5178 >> 0x3c)
   t86 = (v5187 >> 0x20)
   t87 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
   t88 = (v5196 ^ v5174)
   t89 = (v5203 * v5163)
   t90 = (v5216 ^ v5214)
   t91 = (v5218 * v5214)
   t92 = (v5229 >> 0x3c)
   t93 = (v5238 >> 0x20)
   t94 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
   t95 = (v5247 ^ v5225)
   t96 = (v5254 * v5214)
   t97 = (v5261 ^ v5210)
   t98 = (v5283 - v4912)
   t99 = (v5293 + v5285)
  t100 = (v5625 ^ v5623)
  t101 = (v5627 * v5623)
  t102 = (v5638 >> 0x3c)
  t103 = (v5647 >> 0x20)
  t104 = (v5649 >> (zext<64>(extract<7:0>(v5640)) & 0x3f))
  t105 = (v5656 ^ v5634)
  t106 = (v5663 * v5623)
  t107 = (v5670 ^ v5210)
  t108 = (v5681 ^ v5674)
  t109 = (v5705 ^ v5703)
  t110 = (v5707 * v5703)
  t111 = (v5718 >> 0x3c)
  t112 = (v5727 >> 0x20)
  t113 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
  t114 = (v5736 ^ v5714)
  t115 = (v5743 * v5703)
  t116 = (v5750 ^ v5210)
  t117 = (v5761 ^ v5754)
  t118 = (v5156 ^ v5783)
  t119 = (v5785 * v5783)
  t120 = (v5796 >> 0x3c)
  t121 = (v5805 >> 0x20)
  t122 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t123 = (v5814 ^ v5792)
  t124 = (v5821 * v5783)
  t125 = (v5828 ^ v5210)
  t126 = (v5839 ^ v5832)
  t127 = (v5859 | v5690)
  t128 = (v5861 | v5841)
  t129 = concat(extract<63:8>(v5868), ((v5873 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5885)
  t131 = (v5912 ^ v5908)
  t132 = (v5914 * v5908)
  t133 = (v5925 >> 0x3c)
  t134 = (v5934 >> 0x20)
  t135 = (v5936 >> (zext<64>(extract<7:0>(v5927)) & 0x3f))
  t136 = (v5943 ^ v5921)
  t137 = (v5959 ^ v5957)
  t138 = (v5961 * v5957)
  t139 = (v5972 >> 0x3c)
  t140 = (v5981 >> 0x20)
  t141 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
  t142 = (v5950 * v5908)
  t143 = (v5990 ^ v5968)
  t144 = (v6001 * v5957)
  t145 = (v6042 - v6029)
  t146 = -(v6029)
  t147 = (v6008 ^ v5997)
  t148 = concat(0x48a39146070680, ((v6092 == 1) ? 0x1 : 0x0))
  t149 = (v6102 ^ v6100)
  t150 = (v6104 * v6100)
  t151 = (v6115 >> 0x3c)
  t152 = (v6124 >> 0x20)
  t153 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
  t154 = (v6133 ^ v6111)
  t155 = (v6140 * v6100)
  t156 = (v6147 ^ v5997)
  t157 = concat(extract<63:8>(v4158), ((v6166 == 1) ? 0x1 : 0x0))
  t158 = (v6176 ^ v6174)
  t159 = (v6178 * v6174)
  t160 = (v6189 >> 0x3c)
  t161 = (v6198 >> 0x20)
  t162 = (v6200 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
  t163 = (v6207 ^ v6185)
  t164 = (v6214 * v6174)
  t165 = (v6221 ^ v5997)
  t166 = concat(0x71c5d11134ed2e, ((v6240 == 1) ? 0x1 : 0x0))
  t167 = (v5910 ^ v6248)
  t168 = (v6250 * v6248)
  t169 = (v6261 >> 0x3c)
  t170 = (v6270 >> 0x20)
  t171 = (v6272 >> (zext<64>(extract<7:0>(v6263)) & 0x3f))
  t172 = (v6279 ^ v6257)
  t173 = (v6286 * v6248)
  t174 = (v6293 ^ v5997)
  t175 = (v6315 - v4912)
  t176 = (v6341 + v6333)
  t177 = zext<?>(v6351)
  t178 = concat(extract<63:8>(v6352), (((v6166 == 1) ? 0x1 : 0x0) & ((v6092 == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v6352), ((((v6166 == 1) ? 0x1 : 0x0) & ((v6092 == 1) ? 0x1 : 0x0)) & ((v6240 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v6369)
  t181 = (v6408 ^ v6404)
  t182 = (v6410 * v6404)
  t183 = (v6421 >> 0x3c)
  t184 = (v6430 >> 0x20)
  t185 = (v6432 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t186 = (v6446 + v6396)
  t187 = (v6439 ^ v6417)
  t188 = (v6456 * v6404)
  t189 = (v6469 ^ v6467)
  t190 = (v6471 * v6467)
  t191 = (v6482 >> 0x3c)
  t192 = (v6491 >> 0x20)
  t193 = (v6493 >> (zext<64>(extract<7:0>(v6484)) & 0x3f))
  t194 = (v6500 ^ v6478)
  t195 = (v6507 * v6467)
  t196 = (v6514 ^ v6463)
  t197 = (v6527 ^ v6525)
  t198 = (v6529 * v6525)
  t199 = (v6540 >> 0x3c)
  t200 = (v6549 >> 0x20)
  t201 = (v6551 >> (zext<64>(extract<7:0>(v6542)) & 0x3f))
  t202 = (v6565 ^ v6518)
  t203 = (v6558 ^ v6536)
  t204 = (v6574 * v6525)
  t205 = (v6581 ^ v6463)
  t206 = (v6592 ^ v6585)
  t207 = (v6594 | v6567)
  t208 = (v6610 ^ v6608)
  t209 = (v6612 * v6608)
  t210 = (v6623 >> 0x3c)
  t211 = (v6632 >> 0x20)
  t212 = (v6634 >> (zext<64>(extract<7:0>(v6625)) & 0x3f))
  t213 = (v6641 ^ v6619)
  t214 = (v6648 * v6608)
  t215 = (v6655 ^ v6463)
  t216 = (v6666 ^ v6659)
  t217 = (v6668 | v6601)
  t218 = concat(0x0, ((v6715 == 1) ? 0x1 : 0x0))
  t219 = (v6723 ^ v6721)
  t220 = (v6725 * v6721)
  t221 = (v6736 >> 0x3c)
  t222 = (v6745 >> 0x20)
  t223 = (v6747 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
  t224 = (v6754 ^ v6732)
  t225 = (v6761 * v6721)
  t226 = (v6768 ^ v6463)
  t227 = (v6790 - v4912)
  t228 = (v6834 + v6826)
  t229 = (v4912 + v3063)
  t230 = (v6923 & v6919)
  t231 = (v6925 + v6925)
  t232 = (v6919 + v6406)
  t233 = (v6940 - v6932)
  t234 = (v6960 & v6958)
  t235 = (v6948 & v6958)
  t236 = (v6950 & v6958)
  t237 = (v6983 >> 0x28)
  t238 = (v6992 >> 0x27)
  t239 = zext<?>(v7001)
  t240 = concat(0x0, (((~(v7018) & ~(v7022)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7026)
  t242 = zext<?>(v7042)
  t243 = zext<?>(v7051)
  t244 = zext<?>(v7060)
  t245 = (v7061 << 0x28)
  t246 = (v7069 | v6976)
  t247 = (v7083 * v4448)
  t248 = (v7089 * v7085)
  t249 = (v7085 * v7095)
  t250 = (v7097 + v7076)
  t251 = (v7091 - v7076)
  t252 = (v7117 * v7124)
  t253 = (v7126 + v7109)
  t254 = (v7109 + v7124)
  t255 = (v7260 * v7258)
  t256 = (v7262 + v3089)
  t257 = zext<?>(v7276)
  t258 = zext<?>(v7281)
  t259 = zext<?>(v7298)
  t260 = zext<?>(v7301)
  t261 = zext<?>(v7309)
  t262 = zext<?>(v7318)
  t263 = zext<?>(v7321)
  t264 = zext<?>(v7329)
  t265 = zext<?>(v7338)
  t266 = zext<?>(v7347)
  t267 = zext<?>(v7356)
  t268 = (v7364 >> 0x1a)
  t269 = zext<?>(v7373)
  t270 = zext<?>(v7389)
  t271 = (v7408 >> 0x19)
  t272 = zext<?>(v7417)
  t273 = zext<?>(v7420)
  t274 = concat(0x0, (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v7453)
  t276 = zext<?>(v7456)
  t277 = zext<?>(v7467)
  t278 = zext<?>(v7476)
  t279 = (v7477 << 0x1a)
  t280 = (v7357 | v7487)
  t281 = zext<?>(v7501)
  t282 = (v7509 >> 0x34)
  t283 = (v6921 >> 0x33)
  t284 = zext<?>(v7549)
  t285 = zext<?>(v7552)
  t286 = zext<?>(v7560)
  t287 = concat(0x0, (((~(v7577) & ~(v7581)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v7585)
  t289 = zext<?>(v7594)
  t290 = concat(0x0, ((v7615 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v7619)
  t292 = zext<?>(v7627)
  t293 = zext<?>(v7635)
  t294 = zext<?>(v7652)
  t295 = concat(extract<63:16>(v7653), (extract<15:0>(v7518) + zext<?>(v7646)))
  t296 = zext<?>(v7663)
  t297 = zext<?>(v7672)
  t298 = (v7673 << 0x34)
  t299 = (v7494 & v7688)
  t300 = (v7690 | v7681)
  t301 = (v7704 * v7697)
  t302 = (v7711 + v4684)
  t303 = (v7824 - v7822)
  t304 = concat(extract<63:8>(v7595), 0x1)
  t305 = (v7878 | v5763)
  t306 = (v7880 | v5683)
  t307 = concat(extract<63:8>(v7887), ((v7892 == 0) ? 0x1 : 0x0))
  t308 = concat(extract<63:8>(v7887), (((v7892 == 0) ? 0x1 : 0x0) & 0x1))
  t309 = concat(extract<63:8>(v7887), ((((v7892 == 0) ? 0x1 : 0x0) & 0x1) | 0x1))
  t310 = concat(0x0, (0x1d & ((((v7892 == 0) ? 0x1 : 0x0) & 0x1) | 0x1)))
  t311 = zext<?>(v7918)
  t312 = (v7921 * v7826)
  t313 = -(v7928)
  t314 = (v7928 + v7822)
  t315 = (v8167 * v8165)
  t316 = (v8169 + v3154)
  t317 = (v8248 * v8250)
  t318 = (v8256 * v8252)
  t319 = (v8252 * v8262)
  t320 = (v8264 + v8250)
  t321 = (v8276 - v8250)
  t322 = (v8288 - v8286)
  t323 = zext<?>(v8321)
  t324 = zext<?>(v8324)
  t325 = zext<?>(v8332)
  t326 = zext<?>(v8341)
  t327 = zext<?>(v8350)
  t328 = zext<?>(v8353)
  t329 = zext<?>(v8362)
  t330 = zext<?>(v8367)
  t331 = zext<?>(v8375)
  t332 = zext<?>(v8385)
  t333 = concat(0x0, (((~(v8402) & ~(v8406)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v8420)
  t335 = zext<?>(v8431)
  t336 = zext<?>(v8440)
  t337 = (v8441 << 0x1a)
  t338 = (v8376 | v8451)
  t339 = zext<?>(v8465)
  t340 = zext<?>(v8473)
  t341 = zext<?>(v8483)
  t342 = concat(0x0, (((~(v8500) & ~(v8504)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v8508)
  t344 = zext<?>(v8517)
  t345 = concat(0x0, ((v8538 == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v8542)
  t347 = zext<?>(v8550)
  t348 = zext<?>(v8558)
  t349 = (0x9a53e + (v8575 + v8577))
  t350 = concat(extract<63:16>(v8679), (extract<15:0>(v8679) + zext<?>(v8569)))
  t351 = zext<?>(v8702)
  t352 = (v8458 & v8711)
  t353 = zext<?>(v8720)
  t354 = (v8721 << 0x34)
  t355 = (v8713 | v8729)
  t356 = (v8743 * v8736)
  t357 = (v8750 + v8278)
  t358 = (v8809 - v8807)
  t359 = (v8844 - v8842)
  t360 = (v8879 - v8877)
  t361 = concat(0x463716b536279, ((v6166 == 1) ? 0x1 : 0x0))
  t362 = concat(0x463716b536279, (((v6166 == 1) ? 0x1 : 0x0) & ((v6240 == 1) ? 0x1 : 0x0)))
  t363 = concat(0x463716b536279, ((((v6166 == 1) ? 0x1 : 0x0) & ((v6240 == 1) ? 0x1 : 0x0)) & ((v6092 == 1) ? 0x1 : 0x0)))
  t364 = zext<?>(v8969)
  t365 = concat(extract<63:8>(v8689), 0x1c)
  t366 = concat(extract<63:8>(v8689), 0x1d)
  t367 = (v9068 * v9070)
  t368 = (v9076 * v9070)
  t369 = (v9070 - v8877)
  t370 = (v9072 - v9107)
  t371 = (v9078 - v9107)
  t372 = (v9176 - v9178)
  t373 = (v9200 - v9192)
  t374 = (v9210 + v9202)
  t375 = (v9224 - v9192)
  t376 = (v9246 - v9192)
  t377 = (v9274 + v9272)
  t378 = (v9288 - v9192)
  t379 = (v9316 - v9314)
  t380 = (v9332 + v9324)
  t381 = (v9192 + v9314)
  t382 = (v9374 + v9366)
  t383 = (v9437 + v6772)
  t384 = (v9499 * v9492)
  t385 = (v9507 * v9492)
  t386 = (v9519 + v9515)
  t387 = (v9541 + v9533)
  t388 = (v9567 + v9565)
  t389 = (v9501 + v9451)
  t390 = (v9613 + v9605)
  t391 = (v9615 + v8579)
  t392 = zext<?>(v10437)
  t393 = zext<?>(v10514)
  t394 = zext<?>(v10591)
  t395 = zext<?>(v10744)
  t396 = zext<?>(v10973)
  t397 = zext<?>(v11012)
  t398 = zext<?>(v11089)
  t399 = zext<?>(v11204)
  t400 = zext<?>(v11243)
  t401 = zext<?>(v11282)
  t402 = (v11554 ^ v11416)
  t403 = (v11430 & 0xffffffffffffff00)
  t404 = (v11629 | 0x3)
  t405 = zext<?>(v12457)
  t406 = zext<?>(v12610)
  t407 = zext<?>(v12763)
  t408 = zext<?>(v13030)
  t409 = zext<?>(v13107)
  t410 = zext<?>(v13222)
  t411 = zext<?>(v13261)
  t412 = zext<?>(v13300)
  t413 = zext<?>(v13450)
  t414 = (v13455 ^ v13453)
  t415 = (v13762 * v13760)
  t416 = (v13768 >> 0x20)
  t417 = (v13777 >> 0x3c)
  t418 = (v13770 >> (zext<64>(extract<7:0>(v13779)) & 0x3f))
  t419 = (v13786 ^ v13764)
  t420 = (v13793 * v13760)
  t421 = (v13800 ^ v13758)
  t422 = (v13811 * v13804)
  t423 = (v13817 ^ v13758)
  t424 = (v13819 ^ v13813)
  t425 = (v13833 * v13804)
  t426 = (v13839 ^ v13835)
  t427 = (v13848 * v13804)
  t428 = (v13854 - v13850)
  t429 = extract<63:56>(v2048)
  t430 = extract<55:48>(v2048)
  t431 = extract<47:40>(v2048)
  t432 = extract<39:32>(v2048)
  t433 = extract<31:24>(v2048)
  t434 = extract<23:16>(v2048)
  t435 = extract<15:8>(v2048)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2054)
  t444 = extract<55:48>(v2054)
  t445 = extract<47:40>(v2054)
  t446 = extract<39:32>(v2054)
  t447 = extract<31:24>(v2054)
  t448 = extract<23:16>(v2054)
  t449 = extract<15:8>(v2054)
  t450 = extract<63:56>(v2058)
  t451 = extract<55:48>(v2058)
  t452 = extract<47:40>(v2058)
  t453 = extract<39:32>(v2058)
  t454 = extract<31:24>(v2058)
  t455 = extract<23:16>(v2058)
  t456 = extract<15:8>(v2058)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2053)
  t472 = extract<55:48>(v2053)
  t473 = extract<47:40>(v2053)
  t474 = extract<39:32>(v2053)
  t475 = extract<31:24>(v2053)
  t476 = extract<23:16>(v2053)
  t477 = extract<15:8>(v2053)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2057)
  t486 = extract<55:48>(v2057)
  t487 = extract<47:40>(v2057)
  t488 = extract<39:32>(v2057)
  t489 = extract<31:24>(v2057)
  t490 = extract<23:16>(v2057)
  t491 = extract<15:8>(v2057)
  t492 = extract<63:56>(v2403)
  t493 = extract<55:48>(v2403)
  t494 = extract<47:40>(v2403)
  t495 = extract<39:32>(v2403)
  t496 = extract<31:24>(v2403)
  t497 = extract<23:16>(v2403)
  t498 = extract<15:8>(v2403)
  t499 = extract<63:56>(v2059)
  t500 = extract<55:48>(v2059)
  t501 = extract<47:40>(v2059)
  t502 = extract<39:32>(v2059)
  t503 = extract<31:24>(v2059)
  t504 = extract<23:16>(v2059)
  t505 = extract<15:8>(v2059)
  t506 = extract<63:56>(v2049)
  t507 = extract<55:48>(v2049)
  t508 = extract<47:40>(v2049)
  t509 = extract<39:32>(v2049)
  t510 = extract<31:24>(v2049)
  t511 = extract<23:16>(v2049)
  t512 = extract<15:8>(v2049)
  t513 = extract<63:56>(v3076)
  t514 = extract<55:48>(v3076)
  t515 = extract<47:40>(v3076)
  t516 = extract<39:32>(v3076)
  t517 = extract<31:24>(v3076)
  t518 = extract<23:16>(v3076)
  t519 = extract<15:8>(v3076)
  t520 = extract<63:56>(v3102)
  t521 = extract<55:48>(v3102)
  t522 = extract<47:40>(v3102)
  t523 = extract<39:32>(v3102)
  t524 = extract<31:24>(v3102)
  t525 = extract<23:16>(v3102)
  t526 = extract<15:8>(v3102)
  t527 = extract<63:56>(v3115)
  t528 = extract<55:48>(v3115)
  t529 = extract<47:40>(v3115)
  t530 = extract<39:32>(v3115)
  t531 = extract<31:24>(v3115)
  t532 = extract<23:16>(v3115)
  t533 = extract<15:8>(v3115)
  t534 = extract<63:56>(v3154)
  t535 = extract<55:48>(v3154)
  t536 = extract<47:40>(v3154)
  t537 = extract<39:32>(v3154)
  t538 = extract<31:24>(v3154)
  t539 = extract<23:16>(v3154)
  t540 = extract<15:8>(v3154)
  t541 = extract<63:56>(v3167)
  t542 = extract<55:48>(v3167)
  t543 = extract<47:40>(v3167)
  t544 = extract<39:32>(v3167)
  t545 = extract<31:24>(v3167)
  t546 = extract<23:16>(v3167)
  t547 = extract<15:8>(v3167)
  t548 = extract<63:56>(v3180)
  t549 = extract<55:48>(v3180)
  t550 = extract<47:40>(v3180)
  t551 = extract<39:32>(v3180)
  t552 = extract<31:24>(v3180)
  t553 = extract<23:16>(v3180)
  t554 = extract<15:8>(v3180)
  t555 = extract<63:56>(v3193)
  t556 = extract<55:48>(v3193)
  t557 = extract<47:40>(v3193)
  t558 = extract<39:32>(v3193)
  t559 = extract<31:24>(v3193)
  t560 = extract<23:16>(v3193)
  t561 = extract<15:8>(v3193)
  t562 = extract<63:56>(v3206)
  t563 = extract<55:48>(v3206)
  t564 = extract<47:40>(v3206)
  t565 = extract<39:32>(v3206)
  t566 = extract<31:24>(v3206)
  t567 = extract<23:16>(v3206)
  t568 = extract<15:8>(v3206)
  t569 = extract<63:56>(v3245)
  t570 = extract<55:48>(v3245)
  t571 = extract<47:40>(v3245)
  t572 = extract<39:32>(v3245)
  t573 = extract<31:24>(v3245)
  t574 = extract<23:16>(v3245)
  t575 = extract<15:8>(v3245)
  t576 = (v4325 - v4332)
  t577 = (extract<31:0>(v4344) & extract<31:0>(v4274))
  t578 = extract<63:56>(v4454)
  t579 = extract<55:48>(v4454)
  t580 = extract<47:40>(v4454)
  t581 = extract<39:32>(v4454)
  t582 = extract<31:24>(v4454)
  t583 = extract<23:16>(v4454)
  t584 = extract<15:8>(v4454)
  t585 = extract<63:56>(v4471)
  t586 = extract<55:48>(v4471)
  t587 = extract<47:40>(v4471)
  t588 = extract<39:32>(v4471)
  t589 = extract<31:24>(v4471)
  t590 = extract<23:16>(v4471)
  t591 = extract<15:8>(v4471)
  t592 = extract<63:56>(v4540)
  t593 = extract<55:48>(v4540)
  t594 = extract<47:40>(v4540)
  t595 = extract<39:32>(v4540)
  t596 = extract<31:24>(v4540)
  t597 = extract<23:16>(v4540)
  t598 = extract<15:8>(v4540)
  t599 = extract<63:56>(v4448)
  t600 = extract<55:48>(v4448)
  t601 = extract<47:40>(v4448)
  t602 = extract<39:32>(v4448)
  t603 = extract<31:24>(v4346)
  t604 = extract<23:16>(v4346)
  t605 = extract<15:8>(v4346)
  t606 = extract<63:56>(v4652)
  t607 = extract<55:48>(v4652)
  t608 = extract<47:40>(v4652)
  t609 = extract<39:32>(v4652)
  t610 = extract<31:24>(v4652)
  t611 = extract<23:16>(v4652)
  t612 = extract<15:8>(v4652)
  t613 = extract<63:56>(v4669)
  t614 = extract<55:48>(v4669)
  t615 = extract<47:40>(v4669)
  t616 = extract<39:32>(v4669)
  t617 = extract<31:24>(v4669)
  t618 = extract<23:16>(v4669)
  t619 = extract<15:8>(v4669)
  t620 = extract<63:56>(v4684)
  t621 = extract<55:48>(v4684)
  t622 = extract<47:40>(v4684)
  t623 = extract<39:32>(v4684)
  t624 = extract<31:24>(v4684)
  t625 = extract<23:16>(v4684)
  t626 = extract<15:8>(v4684)
  t627 = extract<63:56>(v4703)
  t628 = extract<55:48>(v4703)
  t629 = extract<47:40>(v4703)
  t630 = extract<39:32>(v4703)
  t631 = extract<31:24>(v4703)
  t632 = extract<23:16>(v4703)
  t633 = extract<15:8>(v4703)
  t634 = extract<63:56>(v4866)
  t635 = extract<55:48>(v4866)
  t636 = extract<47:40>(v4866)
  t637 = extract<39:32>(v4866)
  t638 = extract<31:24>(v4866)
  t639 = extract<23:16>(v4866)
  t640 = extract<15:8>(v4866)
  t641 = extract<31:0>(v4939)
  t642 = (v4945 & 0x3ffffff)
  t643 = extract<31:0>((v4853 + v4939))
  t644 = (v4956 & 0x3ffffff)
  t645 = extract<31:0>(v4980)
  t646 = (v4987 & 0x3ffffff)
  t647 = (v4948 - v4959)
  t648 = (0x28e45181 + extract<31:0>(v5013))
  t649 = (extract<31:0>(v4980) + v5015)
  t650 = (extract<31:0>(v5058) + 0x48a)
  t651 = (v5024 & 0x3ffffff)
  t652 = (v4990 - v5074)
  t653 = (v5015 & 0x3ffffff)
  t654 = (extract<31:0>(v5113) & extract<31:0>(v5013))
  t655 = (v5115 | extract<31:0>(v5097))
  t656 = (v5123 + v5065)
  t657 = extract<63:56>(v5265)
  t658 = extract<55:48>(v5265)
  t659 = extract<47:40>(v5265)
  t660 = extract<39:32>(v5265)
  t661 = extract<31:24>(v5265)
  t662 = extract<23:16>(v5265)
  t663 = extract<15:8>(v5265)
  t664 = extract<63:56>(v5683)
  t665 = extract<55:48>(v5683)
  t666 = extract<47:40>(v5683)
  t667 = extract<39:32>(v5683)
  t668 = extract<31:24>(v5683)
  t669 = extract<23:16>(v5683)
  t670 = extract<15:8>(v5683)
  t671 = extract<63:56>(v5763)
  t672 = extract<55:48>(v5763)
  t673 = extract<47:40>(v5763)
  t674 = extract<39:32>(v5763)
  t675 = extract<31:24>(v5763)
  t676 = extract<23:16>(v5763)
  t677 = extract<15:8>(v5763)
  t678 = extract<63:56>(v5841)
  t679 = extract<55:48>(v5841)
  t680 = extract<47:40>(v5841)
  t681 = extract<39:32>(v5841)
  t682 = extract<31:24>(v5841)
  t683 = extract<23:16>(v5841)
  t684 = extract<15:8>(v5841)
  t685 = ((v5873 == 1) ? 0x1 : 0x0)
  t686 = zext<?>(v5884)
  t687 = (v6077 - v6084)
  t688 = ((v6092 == 1) ? 0x1 : 0x0)
  t689 = (v6151 - v6158)
  t690 = ((v6166 == 1) ? 0x1 : 0x0)
  t691 = (v6225 - v6232)
  t692 = ((v6240 == 1) ? 0x1 : 0x0)
  t693 = extract<63:56>(v6297)
  t694 = extract<55:48>(v6297)
  t695 = extract<47:40>(v6297)
  t696 = extract<39:32>(v6297)
  t697 = extract<31:24>(v6297)
  t698 = extract<23:16>(v6297)
  t699 = extract<15:8>(v6297)
  t700 = extract<31:0>(v6168)
  t701 = ((((v6166 == 1) ? 0x1 : 0x0) & ((v6092 == 1) ? 0x1 : 0x0)) & ((v6240 == 1) ? 0x1 : 0x0))
  t702 = zext<?>(v6368)
  t703 = extract<63:56>(v6772)
  t704 = extract<55:48>(v6772)
  t705 = extract<47:40>(v6772)
  t706 = extract<39:32>(v6772)
  t707 = extract<31:24>(v6772)
  t708 = extract<23:16>(v6772)
  t709 = extract<15:8>(v6772)
  t710 = extract<63:56>(v6900)
  t711 = extract<55:48>(v6900)
  t712 = extract<47:40>(v6900)
  t713 = extract<39:32>(v6900)
  t714 = extract<31:24>(v6900)
  t715 = extract<23:16>(v6900)
  t716 = extract<15:8>(v6900)
  t717 = (extract<31:0>(v6994) & 0xd6deb0)
  t718 = (v6976 - v6969)
  t719 = (extract<31:0>(v7024) | v7001)
  t720 = (v6969 - v6962)
  t721 = (extract<31:0>(v6985) + zext<?>(v7036))
  t722 = (v7042 - v7026)
  t723 = (v7051 + 0xffeb6f58)
  t724 = extract<63:56>(v7239)
  t725 = extract<55:48>(v7239)
  t726 = extract<47:40>(v7239)
  t727 = extract<39:32>(v7239)
  t728 = extract<31:24>(v7239)
  t729 = extract<23:16>(v7239)
  t730 = extract<15:8>(v7239)
  t731 = extract<31:0>(v6921)
  t732 = (v7276 & 0x3ffffff)
  t733 = extract<31:24>(v7281)
  t734 = extract<23:16>(v7281)
  t735 = extract<15:8>(v7281)
  t736 = (v7298 & 0x1ae0afc)
  t737 = (v7301 + v7301)
  t738 = extract<31:0>((0x3ae0afc + v6406))
  t739 = (v7318 & 0x3ffffff)
  t740 = -(v7309)
  t741 = (v7329 + extract<31:0>(v6406))
  t742 = (v7338 + 0x3ae0afc)
  t743 = (v7347 & 0x3ffffff)
  t744 = extract<31:0>(v7366)
  t745 = extract<63:56>(v7366)
  t746 = extract<55:48>(v7366)
  t747 = extract<47:40>(v7366)
  t748 = extract<39:32>(v7366)
  t749 = extract<31:24>(v7366)
  t750 = extract<23:16>(v7366)
  t751 = extract<15:8>(v7366)
  t752 = (v7373 & 0x3ffffff)
  t753 = extract<31:24>(v7389)
  t754 = extract<23:16>(v7389)
  t755 = extract<15:8>(v7389)
  t756 = extract<7:0>(v7389)
  t757 = extract<31:0>(v7410)
  t758 = (v7417 & 0x2ff2213)
  t759 = (v7356 - v7321)
  t760 = (v7321 - v7281)
  t761 = extract<31:0>(v7376)
  t762 = ((v7453 + 0x37f9109) + zext<?>(v7447))
  t763 = (v7456 - v7420)
  t764 = (v7467 - extract<31:0>(v7443))
  t765 = (v7476 & 0x3ffffff)
  t766 = extract<63:56>(v7511)
  t767 = extract<55:48>(v7511)
  t768 = extract<47:40>(v7511)
  t769 = extract<39:32>(v7511)
  t770 = extract<31:24>(v7511)
  t771 = extract<23:16>(v7511)
  t772 = extract<15:8>(v7511)
  t773 = extract<63:56>(v7531)
  t774 = extract<55:48>(v7531)
  t775 = extract<47:40>(v7531)
  t776 = extract<39:32>(v7531)
  t777 = extract<31:24>(v7531)
  t778 = extract<23:16>(v7531)
  t779 = extract<15:8>(v7531)
  t780 = extract<31:0>(v7531)
  t781 = (v7549 & 0x3eb)
  t782 = (v7456 & 0x3ffffff)
  t783 = (v7501 - v7560)
  t784 = (v7420 + extract<31:0>(v7443))
  t785 = -(v7585)
  t786 = (v7594 & 0x3ffffff)
  t787 = (extract<31:0>(v7617) & extract<31:0>(v7443))
  t788 = (v7619 | extract<31:0>(v7583))
  t789 = (v7627 + v7552)
  t790 = (v7560 - v7389)
  t791 = extract<31:0>(v7518)
  t792 = (extract<31:0>(v7655) - v7635)
  t793 = (v7663 + 0x9f5)
  t794 = extract<63:56>(v7794)
  t795 = extract<55:48>(v7794)
  t796 = extract<47:40>(v7794)
  t797 = extract<39:32>(v7794)
  t798 = extract<31:24>(v7794)
  t799 = extract<23:16>(v7794)
  t800 = extract<15:8>(v7794)
  t801 = (0x1d & ((((v7892 == 0) ? 0x1 : 0x0) & 0x1) | 0x1))
  t802 = zext<?>(v7917)
  t803 = extract<63:56>(v7962)
  t804 = extract<55:48>(v7962)
  t805 = extract<47:40>(v7962)
  t806 = extract<39:32>(v7962)
  t807 = extract<31:24>(v7962)
  t808 = extract<23:16>(v7962)
  t809 = extract<15:8>(v7962)
  t810 = extract<63:56>(v8229)
  t811 = extract<55:48>(v8229)
  t812 = extract<47:40>(v8229)
  t813 = extract<39:32>(v8229)
  t814 = extract<31:24>(v8229)
  t815 = extract<23:16>(v8229)
  t816 = extract<15:8>(v8229)
  t817 = extract<63:56>(v8302)
  t818 = extract<55:48>(v8302)
  t819 = extract<47:40>(v8302)
  t820 = extract<39:32>(v8302)
  t821 = extract<31:24>(v8302)
  t822 = extract<23:16>(v8302)
  t823 = extract<15:8>(v8302)
  t824 = extract<31:0>(v8286)
  t825 = (v8321 & 0x121473e)
  t826 = (v8324 + v8324)
  t827 = -(v8332)
  t828 = extract<31:0>((v8286 + v8342))
  t829 = (v8350 + 0x321473e)
  t830 = extract<31:0>((0x321473e + v8286))
  t831 = (v8362 & 0x3ffffff)
  t832 = (v8353 & 0x3ffffff)
  t833 = (extract<31:0>(v7410) & 0x32d5d69)
  t834 = (v8375 - v8367)
  t835 = (v8367 - v7281)
  t836 = ((extract<31:0>(v8418) + 0x396aeb4) + zext<?>(v8412))
  t837 = (v8420 - v8385)
  t838 = (v8431 - extract<31:0>(v8408))
  t839 = (v8440 & 0x3ffffff)
  t840 = (v8420 & 0x3ffffff)
  t841 = (extract<31:0>(v8481) & 0x261)
  t842 = (v8465 - v8473)
  t843 = (v8385 + extract<31:0>(v8408))
  t844 = -(v8508)
  t845 = (v8517 & 0x3ffffff)
  t846 = (extract<31:0>(v8540) & extract<31:0>(v8408))
  t847 = (v8542 | extract<31:0>(v8506))
  t848 = (v8550 + v8483)
  t849 = (v8473 - v7389)
  t850 = extract<63:56>(v8579)
  t851 = extract<55:48>(v8579)
  t852 = extract<47:40>(v8579)
  t853 = extract<39:32>(v8579)
  t854 = extract<31:24>(v8579)
  t855 = extract<23:16>(v8579)
  t856 = extract<15:8>(v8579)
  t857 = extract<63:56>(v8605)
  t858 = extract<55:48>(v8605)
  t859 = extract<47:40>(v8605)
  t860 = extract<39:32>(v8605)
  t861 = extract<31:24>(v8605)
  t862 = extract<23:16>(v8605)
  t863 = extract<15:8>(v8605)
  t864 = extract<63:56>(v8618)
  t865 = extract<55:48>(v8618)
  t866 = extract<47:40>(v8618)
  t867 = extract<39:32>(v8618)
  t868 = extract<31:24>(v8618)
  t869 = extract<23:16>(v8618)
  t870 = extract<15:8>(v8618)
  t871 = extract<63:56>(v8631)
  t872 = extract<55:48>(v8631)
  t873 = extract<47:40>(v8631)
  t874 = extract<39:32>(v8631)
  t875 = extract<31:24>(v8631)
  t876 = extract<23:16>(v8631)
  t877 = extract<15:8>(v8631)
  t878 = extract<63:56>(v8644)
  t879 = extract<55:48>(v8644)
  t880 = extract<47:40>(v8644)
  t881 = extract<39:32>(v8644)
  t882 = extract<31:24>(v8644)
  t883 = extract<23:16>(v8644)
  t884 = extract<15:8>(v8644)
  t885 = extract<63:56>(v8689)
  t886 = extract<55:48>(v8689)
  t887 = extract<47:40>(v8689)
  t888 = extract<39:32>(v8689)
  t889 = extract<31:24>(v8689)
  t890 = extract<23:16>(v8689)
  t891 = extract<15:8>(v8689)
  t892 = (extract<31:0>(v8681) - v8558)
  t893 = (v8702 + 0x930)
  t894 = extract<63:56>(v8788)
  t895 = extract<55:48>(v8788)
  t896 = extract<47:40>(v8788)
  t897 = extract<39:32>(v8788)
  t898 = extract<31:24>(v8788)
  t899 = extract<23:16>(v8788)
  t900 = extract<15:8>(v8788)
  t901 = extract<63:56>(v8823)
  t902 = extract<55:48>(v8823)
  t903 = extract<47:40>(v8823)
  t904 = extract<39:32>(v8823)
  t905 = extract<31:24>(v8823)
  t906 = extract<23:16>(v8823)
  t907 = extract<15:8>(v8823)
  t908 = extract<63:56>(v8858)
  t909 = extract<55:48>(v8858)
  t910 = extract<47:40>(v8858)
  t911 = extract<39:32>(v8858)
  t912 = extract<31:24>(v8858)
  t913 = extract<23:16>(v8858)
  t914 = extract<15:8>(v8858)
  t915 = extract<63:56>(v8893)
  t916 = extract<55:48>(v8893)
  t917 = extract<47:40>(v8893)
  t918 = extract<39:32>(v8893)
  t919 = extract<31:24>(v8893)
  t920 = extract<23:16>(v8893)
  t921 = extract<15:8>(v8893)
  t922 = ((((v6166 == 1) ? 0x1 : 0x0) & ((v6240 == 1) ? 0x1 : 0x0)) & ((v6092 == 1) ? 0x1 : 0x0))
  t923 = zext<?>(v8968)
  t924 = extract<63:56>(v9157)
  t925 = extract<55:48>(v9157)
  t926 = extract<47:40>(v9157)
  t927 = extract<39:32>(v9157)
  t928 = extract<31:24>(v9157)
  t929 = extract<23:16>(v9157)
  t930 = extract<15:8>(v9157)
  t931 = extract<63:56>(v9388)
  t932 = extract<55:48>(v9388)
  t933 = extract<47:40>(v9388)
  t934 = extract<39:32>(v9388)
  t935 = extract<31:24>(v9388)
  t936 = extract<23:16>(v9388)
  t937 = extract<15:8>(v9388)
  t938 = extract<63:56>(v9657)
  t939 = extract<55:48>(v9657)
  t940 = extract<47:40>(v9657)
  t941 = extract<39:32>(v9657)
  t942 = extract<31:24>(v9657)
  t943 = extract<23:16>(v9657)
  t944 = extract<15:8>(v9657)
  t945 = extract<63:56>(v9663)
  t946 = extract<55:48>(v9663)
  t947 = extract<47:40>(v9663)
  t948 = extract<39:32>(v9663)
  t949 = extract<31:24>(v9663)
  t950 = extract<23:16>(v9663)
  t951 = extract<15:8>(v9663)
  t952 = extract<63:56>(v9667)
  t953 = extract<55:48>(v9667)
  t954 = extract<47:40>(v9667)
  t955 = extract<39:32>(v9667)
  t956 = extract<31:24>(v9667)
  t957 = extract<23:16>(v9667)
  t958 = extract<15:8>(v9667)
  t959 = extract<63:56>(v9669)
  t960 = extract<55:48>(v9669)
  t961 = extract<47:40>(v9669)
  t962 = extract<39:32>(v9669)
  t963 = extract<31:24>(v9669)
  t964 = extract<23:16>(v9669)
  t965 = extract<15:8>(v9669)
  t966 = extract<63:56>(v9677)
  t967 = extract<55:48>(v9677)
  t968 = extract<47:40>(v9677)
  t969 = extract<39:32>(v9677)
  t970 = extract<31:24>(v9677)
  t971 = extract<23:16>(v9677)
  t972 = extract<15:8>(v9677)
  t973 = extract<63:56>(v9707)
  t974 = extract<55:48>(v9707)
  t975 = extract<47:40>(v9707)
  t976 = extract<39:32>(v9707)
  t977 = extract<31:24>(v9707)
  t978 = extract<23:16>(v9707)
  t979 = extract<15:8>(v9707)
  t980 = extract<63:56>(v9687)
  t981 = extract<55:48>(v9687)
  t982 = extract<47:40>(v9687)
  t983 = extract<39:32>(v9687)
  t984 = extract<31:24>(v9687)
  t985 = extract<23:16>(v9687)
  t986 = extract<15:8>(v9687)
  t987 = extract<63:56>(v9691)
  t988 = extract<55:48>(v9691)
  t989 = extract<47:40>(v9691)
  t990 = extract<39:32>(v9691)
  t991 = extract<31:24>(v9691)
  t992 = extract<23:16>(v9691)
  t993 = extract<15:8>(v9691)
  t994 = extract<63:56>(v9693)
  t995 = extract<55:48>(v9693)
  t996 = extract<47:40>(v9693)
  t997 = extract<39:32>(v9693)
  t998 = extract<31:24>(v9693)
  t999 = extract<23:16>(v9693)
  t1000 = extract<15:8>(v9693)
  t1001 = extract<63:56>(v9699)
  t1002 = extract<55:48>(v9699)
  t1003 = extract<47:40>(v9699)
  t1004 = extract<39:32>(v9699)
  t1005 = extract<31:24>(v9699)
  t1006 = extract<23:16>(v9699)
  t1007 = extract<15:8>(v9699)
  t1008 = extract<63:56>(v10079)
  t1009 = extract<55:48>(v10079)
  t1010 = extract<47:40>(v10079)
  t1011 = extract<39:32>(v10079)
  t1012 = extract<31:24>(v10079)
  t1013 = extract<23:16>(v10079)
  t1014 = extract<15:8>(v10079)
  t1015 = extract<63:56>(v9709)
  t1016 = extract<55:48>(v9709)
  t1017 = extract<47:40>(v9709)
  t1018 = extract<39:32>(v9709)
  t1019 = extract<31:24>(v9709)
  t1020 = extract<23:16>(v9709)
  t1021 = extract<15:8>(v9709)
  t1022 = extract<63:56>(v9713)
  t1023 = extract<55:48>(v9713)
  t1024 = extract<47:40>(v9713)
  t1025 = extract<39:32>(v9713)
  t1026 = extract<31:24>(v9713)
  t1027 = extract<23:16>(v9713)
  t1028 = extract<15:8>(v9713)
  t1029 = concat(v9770, v9771, v9772, v9773, v9774, v9775, v9776, v9777, v9751, v9752, v9753, v9754, v9755, v9756, v9757, v9758)
  t1030 = concat(v9800, v9801, v9802, v9803, v9804, v9805, v9806, v9807, v9781, v9782, v9783, v9784, v9785, v9786, v9787, v9788)
  t1031 = concat(v9841, v9842, v9843, v9844, v9845, v9846, v9847, v9848, v9830, v9831, v9832, v9833, v9834, v9835, v9836, v9837)
  t1032 = concat(v9947, v9948, v9949, v9950, v9951, v9952, v9953, v9954, v9909, v9910, v9911, v9912, v9913, v9914, v9915, v9916)
  t1033 = concat(v10137, v10138, v10139, v10140, v10141, v10142, v10143, v10144, v10126, v10127, v10128, v10129, v10130, v10131, v10132, v10133)
  t1034 = concat(v10159, v10160, v10161, v10162, v10163, v10164, v10165, v10166, v10148, v10149, v10150, v10151, v10152, v10153, v10154, v10155)
  t1035 = concat(v10200, v10201, v10202, v10203, v10204, v10205, v10206, v10207, v10181, v10182, v10183, v10184, v10185, v10186, v10187, v10188)
  t1036 = concat(v10260, v10261, v10262, v10263, v10264, v10265, v10266, v10267, v10241, v10242, v10243, v10244, v10245, v10246, v10247, v10248)
  t1037 = concat(v10290, v10291, v10292, v10293, v10294, v10295, v10296, v10297, v10271, v10272, v10273, v10274, v10275, v10276, v10277, v10278)
  t1038 = concat(v10301, v10302, v10303, v10304, v10305, v10306, v10307, v10308, v10282, v10283, v10284, v10285, v10286, v10287, v10288, v10289)
  t1039 = extract<63:56>(v11418)
  t1040 = extract<55:48>(v11418)
  t1041 = extract<47:40>(v11418)
  t1042 = extract<39:32>(v11418)
  t1043 = extract<31:24>(v11418)
  t1044 = extract<23:16>(v11418)
  t1045 = extract<15:8>(v11418)
  t1046 = extract<63:56>(v11420)
  t1047 = extract<55:48>(v11420)
  t1048 = extract<47:40>(v11420)
  t1049 = extract<39:32>(v11420)
  t1050 = extract<31:24>(v11420)
  t1051 = extract<23:16>(v11420)
  t1052 = extract<15:8>(v11420)
  t1053 = extract<63:56>(v11428)
  t1054 = extract<55:48>(v11428)
  t1055 = extract<47:40>(v11428)
  t1056 = extract<39:32>(v11428)
  t1057 = extract<31:24>(v11428)
  t1058 = extract<23:16>(v11428)
  t1059 = extract<15:8>(v11428)
  t1060 = extract<63:56>(v11426)
  t1061 = extract<55:48>(v11426)
  t1062 = extract<47:40>(v11426)
  t1063 = extract<39:32>(v11426)
  t1064 = extract<31:24>(v11426)
  t1065 = extract<23:16>(v11426)
  t1066 = extract<15:8>(v11426)
  t1067 = extract<63:56>(v11556)
  t1068 = extract<55:48>(v11556)
  t1069 = extract<47:40>(v11556)
  t1070 = extract<39:32>(v11556)
  t1071 = extract<31:24>(v11556)
  t1072 = extract<23:16>(v11556)
  t1073 = extract<15:8>(v11556)
  t1074 = extract<63:56>(v11430)
  t1075 = extract<55:48>(v11430)
  t1076 = extract<47:40>(v11430)
  t1077 = extract<39:32>(v11430)
  t1078 = extract<31:24>(v11430)
  t1079 = extract<23:16>(v11430)
  t1080 = extract<15:8>(v11430)
  t1081 = extract<63:56>(v11416)
  t1082 = extract<55:48>(v11416)
  t1083 = extract<47:40>(v11416)
  t1084 = extract<39:32>(v11416)
  t1085 = extract<31:24>(v11416)
  t1086 = extract<23:16>(v11416)
  t1087 = extract<15:8>(v11416)
  t1088 = extract<63:56>(v11636)
  t1089 = extract<55:48>(v11636)
  t1090 = extract<47:40>(v11636)
  t1091 = extract<39:32>(v11636)
  t1092 = extract<31:24>(v11636)
  t1093 = extract<23:16>(v11636)
  t1094 = extract<15:8>(v11636)
  t1095 = extract<63:56>(v11677)
  t1096 = extract<55:48>(v11677)
  t1097 = extract<47:40>(v11677)
  t1098 = extract<39:32>(v11677)
  t1099 = extract<31:24>(v11677)
  t1100 = extract<23:16>(v11677)
  t1101 = extract<15:8>(v11677)
  t1102 = extract<63:56>(v11687)
  t1103 = extract<55:48>(v11687)
  t1104 = extract<47:40>(v11687)
  t1105 = extract<39:32>(v11687)
  t1106 = extract<31:24>(v11687)
  t1107 = extract<23:16>(v11687)
  t1108 = extract<15:8>(v11687)
  t1109 = extract<63:56>(v11689)
  t1110 = extract<55:48>(v11689)
  t1111 = extract<47:40>(v11689)
  t1112 = extract<39:32>(v11689)
  t1113 = extract<31:24>(v11689)
  t1114 = extract<23:16>(v11689)
  t1115 = extract<15:8>(v11689)
  t1116 = extract<63:56>(v11697)
  t1117 = extract<55:48>(v11697)
  t1118 = extract<47:40>(v11697)
  t1119 = extract<39:32>(v11697)
  t1120 = extract<31:24>(v11697)
  t1121 = extract<23:16>(v11697)
  t1122 = extract<15:8>(v11697)
  t1123 = extract<63:56>(v11727)
  t1124 = extract<55:48>(v11727)
  t1125 = extract<47:40>(v11727)
  t1126 = extract<39:32>(v11727)
  t1127 = extract<31:24>(v11727)
  t1128 = extract<23:16>(v11727)
  t1129 = extract<15:8>(v11727)
  t1130 = extract<63:56>(v11711)
  t1131 = extract<55:48>(v11711)
  t1132 = extract<47:40>(v11711)
  t1133 = extract<39:32>(v11711)
  t1134 = extract<31:24>(v11711)
  t1135 = extract<23:16>(v11711)
  t1136 = extract<15:8>(v11711)
  t1137 = extract<63:56>(v11713)
  t1138 = extract<55:48>(v11713)
  t1139 = extract<47:40>(v11713)
  t1140 = extract<39:32>(v11713)
  t1141 = extract<31:24>(v11713)
  t1142 = extract<23:16>(v11713)
  t1143 = extract<15:8>(v11713)
  t1144 = extract<63:56>(v11719)
  t1145 = extract<55:48>(v11719)
  t1146 = extract<47:40>(v11719)
  t1147 = extract<39:32>(v11719)
  t1148 = extract<31:24>(v11719)
  t1149 = extract<23:16>(v11719)
  t1150 = extract<15:8>(v11719)
  t1151 = extract<63:56>(v12099)
  t1152 = extract<55:48>(v12099)
  t1153 = extract<47:40>(v12099)
  t1154 = extract<39:32>(v12099)
  t1155 = extract<31:24>(v12099)
  t1156 = extract<23:16>(v12099)
  t1157 = extract<15:8>(v12099)
  t1158 = extract<63:56>(v11729)
  t1159 = extract<55:48>(v11729)
  t1160 = extract<47:40>(v11729)
  t1161 = extract<39:32>(v11729)
  t1162 = extract<31:24>(v11729)
  t1163 = extract<23:16>(v11729)
  t1164 = extract<15:8>(v11729)
  t1165 = extract<63:56>(v11733)
  t1166 = extract<55:48>(v11733)
  t1167 = extract<47:40>(v11733)
  t1168 = extract<39:32>(v11733)
  t1169 = extract<31:24>(v11733)
  t1170 = extract<23:16>(v11733)
  t1171 = extract<15:8>(v11733)
  t1172 = concat(v11790, v11791, v11792, v11793, v11794, v11795, v11796, v11797, v11771, v11772, v11773, v11774, v11775, v11776, v11777, v11778)
  t1173 = concat(v11861, v11862, v11863, v11864, v11865, v11866, v11867, v11868, v11850, v11851, v11852, v11853, v11854, v11855, v11856, v11857)
  t1174 = concat(v11967, v11968, v11969, v11970, v11971, v11972, v11973, v11974, v11929, v11930, v11931, v11932, v11933, v11934, v11935, v11936)
  t1175 = concat(v12179, v12180, v12181, v12182, v12183, v12184, v12185, v12186, v12168, v12169, v12170, v12171, v12172, v12173, v12174, v12175)
  t1176 = concat(v12220, v12221, v12222, v12223, v12224, v12225, v12226, v12227, v12201, v12202, v12203, v12204, v12205, v12206, v12207, v12208)
  t1177 = concat(v12280, v12281, v12282, v12283, v12284, v12285, v12286, v12287, v12261, v12262, v12263, v12264, v12265, v12266, v12267, v12268)
  t1178 = concat(v12310, v12311, v12312, v12313, v12314, v12315, v12316, v12317, v12291, v12292, v12293, v12294, v12295, v12296, v12297, v12298)
  t1179 = concat(v12321, v12322, v12323, v12324, v12325, v12326, v12327, v12328, v12302, v12303, v12304, v12305, v12306, v12307, v12308, v12309)
  t1180 = extract<31:0>(v11733)
  t1181 = extract<63:56>(v13436)
  t1182 = extract<55:48>(v13436)
  t1183 = extract<47:40>(v13436)
  t1184 = extract<39:32>(v13436)
  t1185 = extract<31:24>(v13436)
  t1186 = extract<23:16>(v13436)
  t1187 = extract<15:8>(v13436)
  t1188 = extract<63:56>(v13438)
  t1189 = extract<55:48>(v13438)
  t1190 = extract<47:40>(v13438)
  t1191 = extract<39:32>(v13438)
  t1192 = extract<31:24>(v13438)
  t1193 = extract<23:16>(v13438)
  t1194 = extract<15:8>(v13438)
  t1195 = extract<63:56>(v13448)
  t1196 = extract<55:48>(v13448)
  t1197 = extract<47:40>(v13448)
  t1198 = extract<39:32>(v13448)
  t1199 = extract<31:24>(v13448)
  t1200 = extract<23:16>(v13448)
  t1201 = extract<15:8>(v13448)
  t1202 = extract<63:56>(v13446)
  t1203 = extract<55:48>(v13446)
  t1204 = extract<47:40>(v13446)
  t1205 = extract<39:32>(v13446)
  t1206 = extract<31:24>(v13446)
  t1207 = extract<23:16>(v13446)
  t1208 = extract<15:8>(v13446)
  t1209 = extract<63:56>(v13457)
  t1210 = extract<55:48>(v13457)
  t1211 = extract<47:40>(v13457)
  t1212 = extract<39:32>(v13457)
  t1213 = extract<31:24>(v13457)
  t1214 = extract<23:16>(v13457)
  t1215 = extract<15:8>(v13457)
  t1216 = extract<63:56>(v13451)
  t1217 = extract<55:48>(v13451)
  t1218 = extract<47:40>(v13451)
  t1219 = extract<39:32>(v13451)
  t1220 = extract<63:56>(v13684)
  t1221 = extract<55:48>(v13684)
  t1222 = extract<47:40>(v13684)
  t1223 = extract<39:32>(v13684)
  t1224 = extract<7:0>(v13850)
  t1225 = (0x2 * extract<7:0>(v13850))
  t1226 = (0x3 * extract<7:0>(v13850))
  t1227 = (0x4 * extract<7:0>(v13850))
  t1228 = (0x5 * extract<7:0>(v13850))
  t1229 = (0x6 * extract<7:0>(v13850))
  t1230 = (0x7 * extract<7:0>(v13850))
  t1231 = (0x8 * extract<7:0>(v13850))
  t1232 = (0x9 * extract<7:0>(v13850))
  t1233 = (0xa * extract<7:0>(v13850))
  t1234 = (0xb * extract<7:0>(v13850))
  t1235 = (0xc * extract<7:0>(v13850))
  t1236 = (0xd * extract<7:0>(v13850))
  t1237 = (0xe * extract<7:0>(v13850))
  t1238 = (0xf * extract<7:0>(v13850))
  t1239 = (0x10 * extract<7:0>(v13850))
  t1240 = (0x11 * extract<7:0>(v13850))
  t1241 = (0x12 * extract<7:0>(v13850))
  t1242 = (0x13 * extract<7:0>(v13850))
  t1243 = (0x14 * extract<7:0>(v13850))
  t1244 = (0x15 * extract<7:0>(v13850))
  t1245 = (0x16 * extract<7:0>(v13850))
  t1246 = (0x17 * extract<7:0>(v13850))
  t1247 = (0x18 * extract<7:0>(v13850))
  t1248 = (0x19 * extract<7:0>(v13850))
  t1249 = (0x1a * extract<7:0>(v13850))
  t1250 = (0x1b * extract<7:0>(v13850))
  t1251 = (0x1c * extract<7:0>(v13850))
  t1252 = (0x1d * extract<7:0>(v13850))
  t1253 = (0x1e * extract<7:0>(v13850))
  t1254 = (0x1f * extract<7:0>(v13850))
  t1255 = (0x20 * extract<7:0>(v13850))
  t1256 = (0x21 * extract<7:0>(v13850))
  t1257 = (0x22 * extract<7:0>(v13850))
  t1258 = (0x23 * extract<7:0>(v13850))
  t1259 = (0x24 * extract<7:0>(v13850))
  t1260 = (0x25 * extract<7:0>(v13850))
  t1261 = (0x26 * extract<7:0>(v13850))
  t1262 = (0x27 * extract<7:0>(v13850))
  t1263 = (0x28 * extract<7:0>(v13850))
  t1264 = (0x29 * extract<7:0>(v13850))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140133c31: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140df181c: mov rbp, rsp
    rbp = v2770;

    // 0x140df1826: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140df1851: mov r8, rdx
    r8 = v2825;

    // 0x140df1866: mov rdi, rdx
    rdi = v2846;

    // 0x140df1897: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140df18bc: mov rdx, rsi
    rdx = v2929;

    // 0x140df18bf: mov r14, rsi
    r14 = v2929;

    // 0x140df18d6: imul rsi, rcx
    rsi = v2962;

    // 0x140df1923: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140df192e: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140df1940: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140df1949: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140df1958: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140df1967: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140df1976: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140df1985: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140df1994: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140df19a3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140df19b2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140df19df: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140df1a2c: add r11, rsi
    r11 = v3281;

    // 0x140df1a43: mov r15, r8
    r15 = v2827;

    // 0x140df1a58: mov rcx, r9
    rcx = v2907;

    // 0x140df1a69: mov r14, r13
    r14 = v3362;

    // 0x140df1a79: mov r9, r13
    r9 = v3362;

    // 0x140df1a9a: sub rdx, rsi
    rdx = v3447;

    // 0x140df1a9d: sub rdx, rdi
    rdx = v3455;

    // 0x140df1aa3: add r11, rdi
    r11 = v3471;

    // 0x140df1aa6: mov rax, qword ptr [rbp - 0x10]
    rax = v2894;

    // 0x140df1aae: add r11, rdx
    r11 = v3479;

    // 0x140df1af6: sub rsi, rdi
    rsi = v3569;

    // 0x140df1b06: add rdi, rdx
    rdi = v3530;

    // 0x140df1b1a: mov r10, rax
    r10 = v3487;

    // 0x140df1b1d: add rdx, r8
    rdx = v3605;

    // 0x140df1b5e: mov rdx, r10
    rdx = v3617;

    // 0x140df1b96: mov rdi, r8
    rdi = v3631;

    // 0x140df1b9f: mov rsi, r9
    rsi = v3388;

    // 0x140df1bee: mov r10, rcx
    r10 = v3678;

    // 0x140df1c04: mov rcx, rdi
    rcx = v3778;

    // 0x140df1c4e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3102;

    // 0x140df1c52: mov rax, rsi
    rax = v4071;

    // 0x140df1c55: xor rax, r12
    rax = t1;

    // 0x140df1c58: imul rax, r12
    rax = t2;

    // 0x140df1c5c: mov rcx, rax
    rcx = v4082;

    // 0x140df1c5f: shr rcx, 0x3c
    rcx = t3;

    // 0x140df1c63: mov r14, rax
    r14 = v4082;

    // 0x140df1c66: shr r14, 0x20
    r14 = t4;

    // 0x140df1c6a: shr r14, cl
    r14 = t5;

    // 0x140df1c6d: xor r14, rax
    r14 = t6;

    // 0x140df1c7a: mov rdx, rsi
    rdx = v4071;

    // 0x140df1c7d: xor rdx, r10
    rdx = t7;

    // 0x140df1c80: imul rdx, r10
    rdx = t8;

    // 0x140df1c84: mov rcx, rdx
    rcx = v4129;

    // 0x140df1c87: shr rcx, 0x3c
    rcx = t9;

    // 0x140df1c8b: mov rax, rdx
    rax = v4129;

    // 0x140df1c8e: shr rax, 0x20
    rax = t10;

    // 0x140df1c92: shr rax, cl
    rax = t11;

    // 0x140df1c95: imul r14, r12
    r14 = t12;

    // 0x140df1c99: xor rax, rdx
    rax = t13;

    // 0x140df1c9c: imul rax, r10
    rax = t14;

    // 0x140df1ca0: xor rax, r14
    rax = t15;

    // 0x140df1cad: mov r10, rsi
    r10 = v4071;

    // 0x140df1cb0: xor r10, rdx
    r10 = t16;

    // 0x140df1cb3: imul r10, rdx
    r10 = t17;

    // 0x140df1cb7: mov rcx, r10
    rcx = v4191;

    // 0x140df1cba: shr rcx, 0x3c
    rcx = t18;

    // 0x140df1cbe: mov r12, r10
    r12 = v4191;

    // 0x140df1cc1: shr r12, 0x20
    r12 = t19;

    // 0x140df1cc5: shr r12, cl
    r12 = t20;

    // 0x140df1cd2: xor rcx, rax
    rcx = t21;

    // 0x140df1cd5: xor r12, r10
    r12 = t22;

    // 0x140df1cd8: imul r12, rdx
    r12 = t23;

    // 0x140df1cdc: xor r12, r14
    r12 = t24;

    // 0x140df1ce9: xor rax, r12
    rax = t25;

    // 0x140df1cf4: or rax, rcx
    rax = t26;

    // 0x140df1cf7: sete r12b
    r12 = t27;

    // 0x140df1d05: xor rsi, rax
    rsi = t28;

    // 0x140df1d08: imul rsi, rax
    rsi = t29;

    // 0x140df1d0c: mov rcx, rsi
    rcx = v4285;

    // 0x140df1d0f: shr rcx, 0x3c
    rcx = t30;

    // 0x140df1d13: mov r10, rsi
    r10 = v4285;

    // 0x140df1d16: shr r10, 0x20
    r10 = t31;

    // 0x140df1d1a: shr r10, cl
    r10 = t32;

    // 0x140df1d1d: xor r10, rsi
    r10 = t33;

    // 0x140df1d20: imul r10, rax
    r10 = t34;

    // 0x140df1d24: xor r10, r14
    r10 = t35;

    // 0x140df1d39: sete al
    rax = t36;

    // 0x140df1d3c: and eax, r12d
    rax = t37;

    // 0x140df1d3f: mov rdx, rax
    rdx = v4347;

    // 0x140df1d68: mov rax, qword ptr [rbp - 0x38]
    rax = v3698;

    // 0x140df1d95: mov rax, qword ptr [rbp - 0x18]
    rax = v2846;

    // 0x140df1d99: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x140df1da3: mov r8, rdx
    r8 = v4354;

    // 0x140df1da6: mov r9, rdx
    r9 = v4354;

    // 0x140df1da9: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3154;

    // 0x140df1db0: imul r9, rdx
    r9 = t38;

    // 0x140df1dc5: imul r10, r9
    r10 = t39;

    // 0x140df1dd0: sub r10, rdx
    r10 = t40;

    // 0x140df1dd3: add r12, r10
    r12 = t41;

    // 0x140df1de4: mov r9, rax
    r9 = v4502;

    // 0x140df1dee: sub r10, r12
    r10 = v4486;

    // 0x140df1df1: add r10, qword ptr [r11 + rsi]
    r10 = t42;

    // 0x140df1e11: mov r11, rcx
    r11 = v4437;

    // 0x140df1e21: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2929;

    // 0x140df1e28: mov dl, byte ptr [rbp - 1]
    rdx = t43;

    // 0x140df1e2b: or dl, byte ptr [rbp - 0x78]
    rdx = t43;

    // 0x140df1e31: imul rdx, rsi
    rdx = v4595;

    // 0x140df1e4a: mov r15, r8
    r15 = v4448;

    // 0x140df1e51: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3089;

    // 0x140df1e55: imul r15, rdi
    r15 = t44;

    // 0x140df1e67: imul r10, r15
    r10 = t45;

    // 0x140df1e72: sub r10, rdi
    r10 = t46;

    // 0x140df1e7c: add rbx, r10
    rbx = t47;

    // 0x140df1e86: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3790;

    // 0x140df1e8d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3360;

    // 0x140df1eac: add rax, rcx
    rax = v4789;

    // 0x140df1eb9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3102;

    // 0x140df1ebd: mov rsi, r12
    rsi = v4811;

    // 0x140df1ec0: xor rsi, rdx
    rsi = t48;

    // 0x140df1ec3: imul rsi, rdx
    rsi = t49;

    // 0x140df1ec7: mov rcx, rsi
    rcx = v4822;

    // 0x140df1eca: shr rcx, 0x3c
    rcx = t50;

    // 0x140df1ece: mov r10, rsi
    r10 = v4822;

    // 0x140df1ed1: shr r10, 0x20
    r10 = t51;

    // 0x140df1ed5: shr r10, cl
    r10 = t52;

    // 0x140df1ee6: xor r10, rsi
    r10 = t53;

    // 0x140df1ee9: imul r10, rdx
    r10 = t54;

    // 0x140df1eed: xor r10, r14
    r10 = t55;

    // 0x140df1f01: add rax, r10
    rax = t56;

    // 0x140df1f04: imul rax, r8
    rax = t57;

    // 0x140df1f12: sub r15, rax
    r15 = t58;

    // 0x140df1f19: add r15, rax
    r15 = v4894;

    // 0x140df1f36: imul rax, qword ptr [rbp - 0xc8]
    rax = t59;

    // 0x140df1f44: mov ebx, eax
    rbx = t60;

    // 0x140df1f46: and ebx, r9d
    rbx = t61;

    // 0x140df1f49: lea edx, [rdi + rax]
    rdx = t62;

    // 0x140df1f4c: and edx, r9d
    rdx = t63;

    // 0x140df1f4f: mov rcx, rdi
    rcx = v4853;

    // 0x140df1f52: mov r10, rdi
    r10 = v4853;

    // 0x140df1f59: mov r8, rax
    r8 = v4939;

    // 0x140df1f5c: shr r8, 0x1a
    r8 = t64;

    // 0x140df1f60: mov edi, r8d
    rdi = t65;

    // 0x140df1f63: and edi, r9d
    rdi = t66;

    // 0x140df1f6a: seta sil
    rsi = t67;

    // 0x140df1f6e: add ecx, esi
    rcx = t68;

    // 0x140df1f70: add r8d, ecx
    r8 = t69;

    // 0x140df1f73: mov ebx, r8d
    rbx = t69;

    // 0x140df1f76: shl r8, 0x1a
    r8 = t70;

    // 0x140df1f7a: or rdx, r8
    rdx = t71;

    // 0x140df1f7d: mov r8, r10
    r8 = v4969;

    // 0x140df1f84: shr rax, 0x34
    rax = t72;

    // 0x140df1f88: add eax, r8d
    rax = t73;

    // 0x140df1f8b: and ebx, r9d
    rbx = t74;

    // 0x140df1f93: seta r8b
    r8 = t75;

    // 0x140df1f9f: sete dil
    rdi = t76;

    // 0x140df1fa3: and edi, esi
    rdi = t77;

    // 0x140df1fa5: or edi, r8d
    rdi = t78;

    // 0x140df1fa8: add edi, eax
    rdi = t79;

    // 0x140df1faa: shl rdi, 0x34
    rdi = t80;

    // 0x140df1fb8: and rdx, rax
    rdx = t81;

    // 0x140df1fbb: or rdx, rdi
    rdx = t82;

    // 0x140df1fc8: mov rdi, rdx
    rdi = v5156;

    // 0x140df1fcb: xor rdi, rsi
    rdi = t83;

    // 0x140df1fce: imul rdi, rsi
    rdi = t84;

    // 0x140df1fd2: mov rcx, rdi
    rcx = v5174;

    // 0x140df1fd5: shr rcx, 0x3c
    rcx = t85;

    // 0x140df1fd9: mov rax, rdi
    rax = v5174;

    // 0x140df1fdc: shr rax, 0x20
    rax = t86;

    // 0x140df1fe0: shr rax, cl
    rax = t87;

    // 0x140df1fe3: xor rax, rdi
    rax = t88;

    // 0x140df1fe6: imul rax, rsi
    rax = t89;

    // 0x140df1ff4: mov rdi, rdx
    rdi = v5156;

    // 0x140df1ff7: xor rdi, rsi
    rdi = t90;

    // 0x140df1ffa: imul rdi, rsi
    rdi = t91;

    // 0x140df1ffe: mov rcx, rdi
    rcx = v5225;

    // 0x140df2001: shr rcx, 0x3c
    rcx = t92;

    // 0x140df2005: mov r8, rdi
    r8 = v5225;

    // 0x140df2008: shr r8, 0x20
    r8 = t93;

    // 0x140df200c: shr r8, cl
    r8 = t94;

    // 0x140df200f: xor r8, rdi
    r8 = t95;

    // 0x140df2012: imul r8, rsi
    r8 = t96;

    // 0x140df2016: xor r8, rax
    r8 = t97;

    // 0x140df2020: mov rcx, r8
    rcx = v5265;

    // 0x140df2023: sub rcx, r15
    rcx = t98;

    // 0x140df2030: add rsi, rcx
    rsi = t99;

    // 0x140df203d: mov rbx, r10
    rbx = v4969;

    // 0x140df2040: mov rdi, r10
    rdi = v4969;

    // 0x140df204a: mov rcx, rdi
    rcx = v5316;

    // 0x140df2051: mov r8, rdi
    r8 = v5316;

    // 0x140df2068: mov r11, rbx
    r11 = v5305;

    // 0x140df2072: mov rcx, r11
    rcx = v5363;

    // 0x140df2079: mov rdi, r11
    rdi = v5363;

    // 0x140df209b: mov r10, rbx
    r10 = v5305;

    // 0x140df20ac: mov rcx, r10
    rcx = v5436;

    // 0x140df20b3: mov r11, r10
    r11 = v5436;

    // 0x140df20ca: mov r13, rcx
    r13 = v5467;

    // 0x140df20eb: mov r11, rcx
    r11 = v5507;

    // 0x140df20ff: mov r9, rbx
    r9 = v5305;

    // 0x140df2109: mov rcx, r9
    rcx = v5538;

    // 0x140df2110: mov r10, r9
    r10 = v5538;

    // 0x140df2138: mov rcx, r11
    rcx = v5514;

    // 0x140df214e: mov r8, rdx
    r8 = v5156;

    // 0x140df2151: xor r8, rdi
    r8 = t100;

    // 0x140df2154: imul r8, rdi
    r8 = t101;

    // 0x140df2158: mov rcx, r8
    rcx = v5634;

    // 0x140df215b: shr rcx, 0x3c
    rcx = t102;

    // 0x140df215f: mov r9, r8
    r9 = v5634;

    // 0x140df2162: shr r9, 0x20
    r9 = t103;

    // 0x140df2166: shr r9, cl
    r9 = t104;

    // 0x140df2169: xor r9, r8
    r9 = t105;

    // 0x140df216c: imul r9, rdi
    r9 = t106;

    // 0x140df2170: xor r9, rax
    r9 = t107;

    // 0x140df217d: xor rcx, r9
    rcx = t108;

    // 0x140df2180: mov r10, rcx
    r10 = v5683;

    // 0x140df2194: mov r8, rdx
    r8 = v5156;

    // 0x140df2197: xor r8, rdi
    r8 = t109;

    // 0x140df219a: imul r8, rdi
    r8 = t110;

    // 0x140df219e: mov rcx, r8
    rcx = v5714;

    // 0x140df21a1: shr rcx, 0x3c
    rcx = t111;

    // 0x140df21a5: mov r9, r8
    r9 = v5714;

    // 0x140df21a8: shr r9, 0x20
    r9 = t112;

    // 0x140df21ac: shr r9, cl
    r9 = t113;

    // 0x140df21af: xor r9, r8
    r9 = t114;

    // 0x140df21b2: imul r9, rdi
    r9 = t115;

    // 0x140df21b6: xor r9, rax
    r9 = t116;

    // 0x140df21c3: xor rcx, r9
    rcx = t117;

    // 0x140df21c6: mov r9, rcx
    r9 = v5763;

    // 0x140df21da: xor rdx, rdi
    rdx = t118;

    // 0x140df21dd: imul rdx, rdi
    rdx = t119;

    // 0x140df21e1: mov rcx, rdx
    rcx = v5792;

    // 0x140df21e4: shr rcx, 0x3c
    rcx = t120;

    // 0x140df21e8: mov r8, rdx
    r8 = v5792;

    // 0x140df21eb: shr r8, 0x20
    r8 = t121;

    // 0x140df21ef: shr r8, cl
    r8 = t122;

    // 0x140df21f2: xor r8, rdx
    r8 = t123;

    // 0x140df21f5: imul r8, rdi
    r8 = t124;

    // 0x140df21f9: xor r8, rax
    r8 = t125;

    // 0x140df2206: xor rcx, r8
    rcx = t126;

    // 0x140df2210: mov rax, r9
    rax = v5770;

    // 0x140df2213: or rax, r10
    rax = t127;

    // 0x140df2216: or rax, rcx
    rax = t128;

    // 0x140df2219: sete al
    rax = t129;

    // 0x140df221c: or al, bl
    rax = t129;

    // 0x140df221e: movzx eax, al
    rax = t130;

    // 0x140df2224: mov r11, rax
    r11 = v5888;

    // 0x140df2235: mov r13, r12
    r13 = v4811;

    // 0x140df2238: mov rdi, r12
    rdi = v4811;

    // 0x140df223b: xor rdi, rax
    rdi = t131;

    // 0x140df223e: imul rdi, rax
    rdi = t132;

    // 0x140df2242: mov rcx, rdi
    rcx = v5921;

    // 0x140df2245: shr rcx, 0x3c
    rcx = t133;

    // 0x140df2249: mov rdx, rdi
    rdx = v5921;

    // 0x140df224c: shr rdx, 0x20
    rdx = t134;

    // 0x140df2250: shr rdx, cl
    rdx = t135;

    // 0x140df2253: xor rdx, rdi
    rdx = t136;

    // 0x140df2260: mov r8, r12
    r8 = v4811;

    // 0x140df2263: xor r8, rdi
    r8 = t137;

    // 0x140df2266: imul r8, rdi
    r8 = t138;

    // 0x140df226a: mov rcx, r8
    rcx = v5968;

    // 0x140df226d: shr rcx, 0x3c
    rcx = t139;

    // 0x140df2271: mov r10, r8
    r10 = v5968;

    // 0x140df2274: shr r10, 0x20
    r10 = t140;

    // 0x140df2278: shr r10, cl
    r10 = t141;

    // 0x140df227b: imul rdx, rax
    rdx = t142;

    // 0x140df227f: xor r10, r8
    r10 = t143;

    // 0x140df2282: imul r10, rdi
    r10 = t144;

    // 0x140df2286: mov r12, rsi
    r12 = v5295;

    // 0x140df228d: mov r11, qword ptr [rbp - 0x78]
    r11 = v2827;

    // 0x140df2297: lea r9, [r15 + r12]
    r9 = v4912;

    // 0x140df22a9: sub rsi, r9
    rsi = t145;

    // 0x140df22ac: neg r9
    r9 = t146;

    // 0x140df22ba: xor r10, rdx
    r10 = t147;

    // 0x140df22ca: sete bl
    rbx = t148;

    // 0x140df22da: mov r8, r13
    r8 = v5910;

    // 0x140df22dd: xor r8, rdi
    r8 = t149;

    // 0x140df22e0: imul r8, rdi
    r8 = t150;

    // 0x140df22e4: mov rcx, r8
    rcx = v6111;

    // 0x140df22e7: shr rcx, 0x3c
    rcx = t151;

    // 0x140df22eb: mov r10, r8
    r10 = v6111;

    // 0x140df22ee: shr r10, 0x20
    r10 = t152;

    // 0x140df22f2: shr r10, cl
    r10 = t153;

    // 0x140df22f5: xor r10, r8
    r10 = t154;

    // 0x140df22f8: imul r10, rdi
    r10 = t155;

    // 0x140df22fc: xor r10, rdx
    r10 = t156;

    // 0x140df230c: sete r14b
    r14 = t157;

    // 0x140df231e: mov r8, r13
    r8 = v5910;

    // 0x140df2321: xor r8, rdi
    r8 = t158;

    // 0x140df2324: imul r8, rdi
    r8 = t159;

    // 0x140df2328: mov rcx, r8
    rcx = v6185;

    // 0x140df232b: shr rcx, 0x3c
    rcx = t160;

    // 0x140df232f: mov r10, r8
    r10 = v6185;

    // 0x140df2332: shr r10, 0x20
    r10 = t161;

    // 0x140df2336: shr r10, cl
    r10 = t162;

    // 0x140df2339: xor r10, r8
    r10 = t163;

    // 0x140df233c: imul r10, rdi
    r10 = t164;

    // 0x140df2340: xor r10, rdx
    r10 = t165;

    // 0x140df2350: sete al
    rax = t166;

    // 0x140df2360: xor r13, rdi
    r13 = t167;

    // 0x140df2363: imul r13, rdi
    r13 = t168;

    // 0x140df2367: mov rcx, r13
    rcx = v6257;

    // 0x140df236a: shr rcx, 0x3c
    rcx = t169;

    // 0x140df236e: mov r10, r13
    r10 = v6257;

    // 0x140df2371: shr r10, 0x20
    r10 = t170;

    // 0x140df2375: shr r10, cl
    r10 = t171;

    // 0x140df2378: xor r10, r13
    r10 = t172;

    // 0x140df237b: imul r10, rdi
    r10 = t173;

    // 0x140df237f: xor r10, rdx
    r10 = t174;

    // 0x140df2389: mov rcx, r10
    rcx = v6297;

    // 0x140df238c: sub rcx, r15
    rcx = t175;

    // 0x140df238f: sub rcx, r12
    rcx = v6317;

    // 0x140df2392: sub rcx, rsi
    rcx = v6325;

    // 0x140df239f: add rdi, rcx
    rdi = t176;

    // 0x140df23a2: mov ecx, r14d
    rcx = t177;

    // 0x140df23a5: and cl, bl
    rcx = t178;

    // 0x140df23a7: and cl, al
    rcx = t179;

    // 0x140df23a9: movzx ecx, cl
    rcx = t180;

    // 0x140df23be: sub r9, rdx
    r9 = v6052;

    // 0x140df23cb: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3115;

    // 0x140df23d2: mov rbx, r13
    rbx = v6406;

    // 0x140df23d5: xor rbx, r11
    rbx = t181;

    // 0x140df23d8: imul rbx, r11
    rbx = t182;

    // 0x140df23dc: mov rcx, rbx
    rcx = v6417;

    // 0x140df23df: shr rcx, 0x3c
    rcx = t183;

    // 0x140df23e3: mov r8, rbx
    r8 = v6417;

    // 0x140df23e6: shr r8, 0x20
    r8 = t184;

    // 0x140df23ea: shr r8, cl
    r8 = t185;

    // 0x140df23f7: add r10, r9
    r10 = t186;

    // 0x140df23fa: xor r8, rbx
    r8 = t187;

    // 0x140df23fd: imul r8, r11
    r8 = t188;

    // 0x140df240b: mov rbx, r13
    rbx = v6406;

    // 0x140df240e: xor rbx, r11
    rbx = t189;

    // 0x140df2411: imul rbx, r11
    rbx = t190;

    // 0x140df2415: mov rcx, rbx
    rcx = v6478;

    // 0x140df2418: shr rcx, 0x3c
    rcx = t191;

    // 0x140df241c: mov r9, rbx
    r9 = v6478;

    // 0x140df241f: shr r9, 0x20
    r9 = t192;

    // 0x140df2423: shr r9, cl
    r9 = t193;

    // 0x140df2426: xor r9, rbx
    r9 = t194;

    // 0x140df2429: imul r9, r11
    r9 = t195;

    // 0x140df242d: xor r9, r8
    r9 = t196;

    // 0x140df243a: mov rbx, r13
    rbx = v6406;

    // 0x140df243d: xor rbx, r11
    rbx = t197;

    // 0x140df2440: imul rbx, r11
    rbx = t198;

    // 0x140df2444: mov rcx, rbx
    rcx = v6536;

    // 0x140df2447: shr rcx, 0x3c
    rcx = t199;

    // 0x140df244b: mov r14, rbx
    r14 = v6536;

    // 0x140df244e: shr r14, 0x20
    r14 = t200;

    // 0x140df2452: shr r14, cl
    r14 = t201;

    // 0x140df245f: xor rcx, r9
    rcx = t202;

    // 0x140df2462: xor r14, rbx
    r14 = t203;

    // 0x140df2465: imul r14, r11
    r14 = t204;

    // 0x140df2469: xor r14, r8
    r14 = t205;

    // 0x140df2476: xor r9, r14
    r9 = t206;

    // 0x140df2479: or r9, rcx
    r9 = t207;

    // 0x140df2486: mov rbx, r13
    rbx = v6406;

    // 0x140df2489: xor rbx, r11
    rbx = t208;

    // 0x140df248c: imul rbx, r11
    rbx = t209;

    // 0x140df2490: mov rcx, rbx
    rcx = v6619;

    // 0x140df2493: shr rcx, 0x3c
    rcx = t210;

    // 0x140df2497: mov r14, rbx
    r14 = v6619;

    // 0x140df249a: shr r14, 0x20
    r14 = t211;

    // 0x140df249e: shr r14, cl
    r14 = t212;

    // 0x140df24a1: xor r14, rbx
    r14 = t213;

    // 0x140df24a4: imul r14, r11
    r14 = t214;

    // 0x140df24a8: xor r14, r8
    r14 = t215;

    // 0x140df24b5: xor rcx, r14
    rcx = t216;

    // 0x140df24b8: mov r14, qword ptr [rbp - 0x10]
    r14 = v2894;

    // 0x140df24d4: or rcx, r9
    rcx = t217;

    // 0x140df24d7: sete r11b
    r11 = t218;

    // 0x140df24db: mov rbx, r11
    rbx = v6717;

    // 0x140df24e8: mov r11, r13
    r11 = v6406;

    // 0x140df24eb: xor r11, r9
    r11 = t219;

    // 0x140df24ee: imul r11, r9
    r11 = t220;

    // 0x140df24f2: mov rcx, r11
    rcx = v6732;

    // 0x140df24f5: shr rcx, 0x3c
    rcx = t221;

    // 0x140df24f9: mov r12, r11
    r12 = v6732;

    // 0x140df24fc: shr r12, 0x20
    r12 = t222;

    // 0x140df2500: shr r12, cl
    r12 = t223;

    // 0x140df2503: xor r12, r11
    r12 = t224;

    // 0x140df2506: imul r12, r9
    r12 = t225;

    // 0x140df250a: xor r12, r8
    r12 = t226;

    // 0x140df2514: mov rcx, r12
    rcx = v6772;

    // 0x140df2517: sub rcx, r15
    rcx = t227;

    // 0x140df251a: mov r8, qword ptr [rbp - 0x58]
    r8 = v6014;

    // 0x140df251e: sub rcx, r8
    rcx = v6792;

    // 0x140df2521: sub rcx, rsi
    rcx = v6802;

    // 0x140df2524: sub rcx, rdi
    rcx = v6810;

    // 0x140df2527: sub rcx, r10
    rcx = v6818;

    // 0x140df2534: add rax, rcx
    rax = t228;

    // 0x140df253a: add r15, qword ptr [rbp - 0xd0]
    r15 = t229;

    // 0x140df2541: add r15, r8
    r15 = v6851;

    // 0x140df2544: add r15, rdx
    r15 = v6859;

    // 0x140df2547: add r15, r10
    r15 = v6867;

    // 0x140df254e: mov r10, rbx
    r10 = v6844;

    // 0x140df2558: add r15, rax
    r15 = v6875;

    // 0x140df2569: mov r15, r13
    r15 = v6406;

    // 0x140df256c: mov rcx, r13
    rcx = v6406;

    // 0x140df256f: and rcx, rax
    rcx = t230;

    // 0x140df2572: add rcx, rcx
    rcx = t231;

    // 0x140df2575: add rax, r13
    rax = t232;

    // 0x140df2578: mov rdx, rax
    rdx = v6940;

    // 0x140df257b: sub rax, rcx
    rax = t233;

    // 0x140df2588: mov rsi, r13
    rsi = v6406;

    // 0x140df258b: and rsi, rcx
    rsi = t234;

    // 0x140df258e: and rdx, rcx
    rdx = t235;

    // 0x140df2591: and rax, rcx
    rax = t236;

    // 0x140df2594: mov rcx, r13
    rcx = v6406;

    // 0x140df2597: shr rcx, 0x28
    rcx = t237;

    // 0x140df259b: mov rdi, r13
    rdi = v6406;

    // 0x140df259e: shr rdi, 0x27
    rdi = t238;

    // 0x140df25a2: and edi, 0xd6deb0
    rdi = t239;

    // 0x140df25ad: seta bl
    rbx = t240;

    // 0x140df25b0: or ebx, edi
    rbx = t241;

    // 0x140df25b5: adc ecx, 0
    rcx = t242;

    // 0x140df25b8: sub ecx, ebx
    rcx = t243;

    // 0x140df25ba: add ecx, 0xffeb6f58
    rcx = t244;

    // 0x140df25c0: shl rcx, 0x28
    rcx = t245;

    // 0x140df25c4: or rcx, rax
    rcx = t246;

    // 0x140df25c7: mov rax, rcx
    rax = v7076;

    // 0x140df25ca: imul rax, qword ptr [rbp - 0x70]
    rax = t247;

    // 0x140df25d9: imul rdi, rax
    rdi = t248;

    // 0x140df25e7: imul rax, rdx
    rax = t249;

    // 0x140df25eb: add rax, rcx
    rax = t250;

    // 0x140df25ee: sub rdi, rcx
    rdi = t251;

    // 0x140df25f4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3076;

    // 0x140df25f8: imul rdx, rcx
    rdx = t252;

    // 0x140df25fc: add rdx, rdi
    rdx = t253;

    // 0x140df25ff: add rdi, rcx
    rdi = t254;

    // 0x140df2602: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4502;

    // 0x140df260d: add rax, rdx
    rax = v7101;

    // 0x140df2610: sub rdi, rdx
    rdi = v7138;

    // 0x140df2613: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6372;

    // 0x140df261a: or rdx, qword ptr [rbp - 0x50]
    rdx = v6060;

    // 0x140df2622: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6686;

    // 0x140df2629: or rcx, r10
    rcx = v6887;

    // 0x140df2633: mov rsi, rdx
    rsi = v7170;

    // 0x140df2636: or rsi, rcx
    rsi = v7190;

    // 0x140df2639: or rsi, qword ptr [rbp - 0x18]
    rsi = v5888;

    // 0x140df2645: add rdi, rax
    rdi = v7152;

    // 0x140df2659: mov r12, qword ptr [rbp - 0x60]
    r12 = v4652;

    // 0x140df265d: imul r12, rax
    r12 = t255;

    // 0x140df2661: add r12, qword ptr [rbp - 0x48]
    r12 = t256;

    // 0x140df2665: mov r10, r12
    r10 = v7266;

    // 0x140df2668: mov ecx, r15d
    rcx = t257;

    // 0x140df2670: and ecx, edi
    rcx = t258;

    // 0x140df2672: mov r11d, ecx
    r11 = t258;

    // 0x140df2678: mov ecx, r15d
    rcx = t259;

    // 0x140df267b: and ecx, 0x1ae0afc
    rcx = t260;

    // 0x140df2681: add ecx, ecx
    rcx = t261;

    // 0x140df2683: lea esi, [r13 + 0x3ae0afc]
    rsi = t262;

    // 0x140df268a: and esi, edi
    rsi = t263;

    // 0x140df268c: neg ecx
    rcx = t264;

    // 0x140df268e: add ecx, r13d
    rcx = t265;

    // 0x140df2691: add ecx, 0x3ae0afc
    rcx = t266;

    // 0x140df2697: and ecx, edi
    rcx = t267;

    // 0x140df2699: mov rbx, r13
    rbx = v6406;

    // 0x140df269c: shr rbx, 0x1a
    rbx = t268;

    // 0x140df26a0: mov r8d, ebx
    r8 = t269;

    // 0x140df26a3: mov r14, rbx
    r14 = v7366;

    // 0x140df26aa: and r8d, edi
    r8 = t270;

    // 0x140df26ad: mov ebx, r8d
    rbx = t270;

    // 0x140df26bd: mov r12, r15
    r12 = v6921;

    // 0x140df26c0: shr r12, 0x19
    r12 = t271;

    // 0x140df26c4: mov edi, r12d
    rdi = t272;

    // 0x140df26c7: and edi, 0x2ff2213
    rdi = t273;

    // 0x140df26d1: seta dl
    rdx = t274;

    // 0x140df26d7: mov esi, r14d
    rsi = t275;

    // 0x140df26da: adc esi, 0x37f9109
    rsi = t276;

    // 0x140df26e0: mov r8d, esi
    r8 = t276;

    // 0x140df26e3: sub r8d, edi
    r8 = t277;

    // 0x140df26e6: sub r8d, edx
    r8 = t278;

    // 0x140df26e9: mov r14d, r8d
    r14 = t278;

    // 0x140df26ec: shl r8, 0x1a
    r8 = t279;

    // 0x140df26f0: or rcx, r8
    rcx = t280;

    // 0x140df26f3: and r14d, r13d
    r14 = t281;

    // 0x140df26f6: mov r8, r15
    r8 = v6921;

    // 0x140df26f9: shr r8, 0x34
    r8 = t282;

    // 0x140df26fd: mov r11, r8
    r11 = v7511;

    // 0x140df2707: shr r15, 0x33
    r15 = t283;

    // 0x140df2712: mov r8d, r15d
    r8 = t284;

    // 0x140df2715: and r8d, 0x3eb
    r8 = t285;

    // 0x140df271c: and esi, r13d
    rsi = t286;

    // 0x140df2725: seta r13b
    r13 = t287;

    // 0x140df2729: add edi, edx
    rdi = t288;

    // 0x140df272b: neg edi
    rdi = t289;

    // 0x140df2736: sete r14b
    r14 = t290;

    // 0x140df273a: and r14d, edx
    r14 = t291;

    // 0x140df273d: or r14d, r13d
    r14 = t292;

    // 0x140df2740: add r14d, r8d
    r14 = t293;

    // 0x140df2745: mov edx, r11d
    rdx = t294;

    // 0x140df2748: adc dx, 0
    rdx = t295;

    // 0x140df274c: sub edx, r14d
    rdx = t296;

    // 0x140df274f: add edx, 0x9f5
    rdx = t297;

    // 0x140df2755: shl rdx, 0x34
    rdx = t298;

    // 0x140df2763: and rcx, rsi
    rcx = t299;

    // 0x140df2766: or rcx, rdx
    rcx = t300;

    // 0x140df276c: imul rax, rcx
    rax = t301;

    // 0x140df2770: add rax, qword ptr [rbp - 0x140]
    rax = t302;

    // 0x140df277b: add r10, rax
    r10 = v7274;

    // 0x140df277e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4669;

    // 0x140df2785: sub rdx, rax
    rdx = v7735;

    // 0x140df2788: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4703;

    // 0x140df278c: sub rcx, rax
    rcx = v7745;

    // 0x140df278f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5888;

    // 0x140df2793: mov r13, rbx
    r13 = v7755;

    // 0x140df2796: mov r14, qword ptr [rbp - 0x10]
    r14 = v7170;

    // 0x140df279a: or r13, r14
    r13 = v7759;

    // 0x140df27a1: add r10, rdx
    r10 = v7727;

    // 0x140df27a4: sub rcx, rdx
    rcx = v7747;

    // 0x140df27a7: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7190;

    // 0x140df27b2: add rcx, r10
    rcx = v7772;

    // 0x140df27b9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5587;

    // 0x140df27c7: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5305;

    // 0x140df27ce: mov r10, qword ptr [rbp - 0x20]
    r10 = v3102;

    // 0x140df27d2: sub r10, r9
    r10 = t303;

    // 0x140df27d5: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x140df27e1: mov dil, byte ptr [rbp - 1]
    rdi = t304;

    // 0x140df27fa: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5841;

    // 0x140df2801: or rsi, qword ptr [rbp - 0x108]
    rsi = t305;

    // 0x140df2808: or rsi, qword ptr [rbp - 0x110]
    rsi = t306;

    // 0x140df280f: setne sil
    rsi = t307;

    // 0x140df2813: and sil, dl
    rsi = t308;

    // 0x140df2816: or sil, dil
    rsi = t309;

    // 0x140df2819: and cl, sil
    rcx = t310;

    // 0x140df281c: movzx ecx, cl
    rcx = t311;

    // 0x140df281f: or rcx, r14
    rcx = v7919;

    // 0x140df2822: imul rcx, r10
    rcx = t312;

    // 0x140df2826: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4559;

    // 0x140df282d: sub rsi, rcx
    rsi = t313;

    // 0x140df2830: add rcx, r9
    rcx = t314;

    // 0x140df2837: add rsi, rcx
    rsi = v7950;

    // 0x140df283e: mov rcx, r14
    rcx = v7759;

    // 0x140df2841: mov r9, r14
    r9 = v7759;

    // 0x140df2844: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3360;

    // 0x140df285a: add rdx, rsi
    rdx = v7985;

    // 0x140df2879: add r11, rsi
    r11 = v8007;

    // 0x140df2880: add r11, rdx
    r11 = v7997;

    // 0x140df289d: or rax, rbx
    rax = v7862;

    // 0x140df28a0: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3141;

    // 0x140df28a7: lea rsi, [rdx + rdi]
    rsi = v8048;

    // 0x140df28ab: imul rax, rsi
    rax = v8065;

    // 0x140df28cb: add rsi, rdx
    rsi = v8048;

    // 0x140df28ce: add r14, rdx
    r14 = v8048;

    // 0x140df28de: sub r14, rsi
    r14 = v8107;

    // 0x140df28e1: add rax, rsi
    rax = v8115;

    // 0x140df28f5: add rbx, r14
    rbx = v8153;

    // 0x140df2902: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4454;

    // 0x140df2909: imul rcx, rax
    rcx = t315;

    // 0x140df290d: add rcx, qword ptr [rbp - 0xc0]
    rcx = t316;

    // 0x140df2914: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4504;

    // 0x140df291b: add rcx, rdx
    rcx = v8173;

    // 0x140df291e: mov rax, qword ptr [rbp - 0x160]
    rax = v4471;

    // 0x140df2925: sub rax, rdx
    rax = v8191;

    // 0x140df292c: add rcx, rax
    rcx = v8183;

    // 0x140df292f: mov rdx, rax
    rdx = v8201;

    // 0x140df2932: mov rax, qword ptr [rbp - 0x88]
    rax = v4540;

    // 0x140df2939: sub rax, rdx
    rax = v8215;

    // 0x140df2940: add rax, rcx
    rax = v8205;

    // 0x140df294a: mov r10, qword ptr [rbp - 0x70]
    r10 = v4448;

    // 0x140df294e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3167;

    // 0x140df2955: imul r10, rax
    r10 = t317;

    // 0x140df2963: imul r13, r10
    r13 = t318;

    // 0x140df2971: imul r10, rdi
    r10 = t319;

    // 0x140df2975: add r10, rax
    r10 = t320;

    // 0x140df2978: mov r14, r13
    r14 = v8258;

    // 0x140df297b: sub r14, rax
    r14 = t321;

    // 0x140df297e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3115;

    // 0x140df2985: mov rax, qword ptr [rbp - 0x38]
    rax = v4422;

    // 0x140df2989: sub rax, rcx
    rax = t322;

    // 0x140df2990: add rax, rcx
    rax = v8286;

    // 0x140df2997: mov eax, ecx
    rax = t323;

    // 0x140df2999: and eax, 0x121473e
    rax = t324;

    // 0x140df299e: add eax, eax
    rax = t325;

    // 0x140df29a0: neg eax
    rax = t326;

    // 0x140df29a2: lea edx, [rcx + rax]
    rdx = t327;

    // 0x140df29a5: add edx, 0x321473e
    rdx = t328;

    // 0x140df29ab: lea eax, [rcx + 0x321473e]
    rax = t329;

    // 0x140df29b6: and eax, ecx
    rax = t330;

    // 0x140df29b8: and edx, ecx
    rdx = t331;

    // 0x140df29c0: and r12d, 0x32d5d69
    r12 = t332;

    // 0x140df29cb: seta sil
    rsi = t333;

    // 0x140df29d2: mov r9, qword ptr [rbp - 0x48]
    r9 = v7366;

    // 0x140df29d6: adc r9d, 0x396aeb4
    r9 = t334;

    // 0x140df29dd: mov eax, r9d
    rax = t334;

    // 0x140df29e0: sub eax, r12d
    rax = t335;

    // 0x140df29e3: sub eax, esi
    rax = t336;

    // 0x140df29e5: mov ecx, eax
    rcx = t336;

    // 0x140df29e7: shl rax, 0x1a
    rax = t337;

    // 0x140df29eb: or rdx, rax
    rdx = t338;

    // 0x140df29ee: and ecx, r8d
    rcx = t339;

    // 0x140df29f1: and r9d, r8d
    r9 = t340;

    // 0x140df29f4: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7531;

    // 0x140df29fb: and r8d, 0x261
    r8 = t341;

    // 0x140df2a07: seta al
    rax = t342;

    // 0x140df2a0a: add r12d, esi
    r12 = t343;

    // 0x140df2a0d: neg r12d
    r12 = t344;

    // 0x140df2a19: sete cl
    rcx = t345;

    // 0x140df2a1c: and ecx, esi
    rcx = t346;

    // 0x140df2a1e: or ecx, eax
    rcx = t347;

    // 0x140df2a20: add ecx, r8d
    rcx = t348;

    // 0x140df2a34: mov rax, qword ptr [rbp - 0x58]
    rax = v6900;

    // 0x140df2a38: lea rsi, [rsi + rax + 0x9a53e]
    rsi = t349;

    // 0x140df2a44: mov r12, qword ptr [rbp - 0x190]
    r12 = v2673;

    // 0x140df2a4f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7239;

    // 0x140df2a5b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7794;

    // 0x140df2a64: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7962;

    // 0x140df2a6d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8302;

    // 0x140df2a89: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7511;

    // 0x140df2a90: adc si, 0
    rsi = t350;

    // 0x140df2a94: mov r8, qword ptr [rbp - 0x88]
    r8 = v8229;

    // 0x140df2aa3: sub esi, ecx
    rsi = t351;

    // 0x140df2aaf: and rdx, rax
    rdx = t352;

    // 0x140df2ab2: add esi, 0x930
    rsi = t353;

    // 0x140df2ab8: shl rsi, 0x34
    rsi = t354;

    // 0x140df2abc: or rdx, rsi
    rdx = t355;

    // 0x140df2ac2: imul rdi, rdx
    rdi = t356;

    // 0x140df2ac6: add rdi, r14
    rdi = t357;

    // 0x140df2ac9: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4502;

    // 0x140df2ad4: add r10, rdi
    r10 = v8268;

    // 0x140df2ad7: sub r13, rdi
    r13 = v8258;

    // 0x140df2adf: add r13, r10
    r13 = v8768;

    // 0x140df2aea: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3180;

    // 0x140df2af1: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4396;

    // 0x140df2af8: sub rcx, rax
    rcx = t358;

    // 0x140df2aff: add rcx, rax
    rcx = v8807;

    // 0x140df2b0a: mov rax, qword ptr [rbp - 0xc8]
    rax = v3193;

    // 0x140df2b11: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4383;

    // 0x140df2b18: sub rcx, rax
    rcx = t359;

    // 0x140df2b1f: add rcx, rax
    rcx = v8842;

    // 0x140df2b2a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3206;

    // 0x140df2b31: mov rax, qword ptr [rbp - 0x188]
    rax = v4409;

    // 0x140df2b38: sub rax, rdi
    rax = t360;

    // 0x140df2b3f: add rax, rdi
    rax = v8877;

    // 0x140df2b4a: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3232;

    // 0x140df2b62: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3219;

    // 0x140df2b7c: mov cl, byte ptr [rbp - 3]
    rcx = t361;

    // 0x140df2b7f: and cl, byte ptr [rbp - 2]
    rcx = t362;

    // 0x140df2b82: and cl, byte ptr [rbp - 4]
    rcx = t363;

    // 0x140df2b85: movzx ecx, cl
    rcx = t364;

    // 0x140df2b8b: mov r8b, byte ptr [rbp - 0x20]
    r8 = t365;

    // 0x140df2b8f: or r8b, byte ptr [rbp - 5]
    r8 = t366;

    // 0x140df2b93: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6686;

    // 0x140df2ba3: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6844;

    // 0x140df2baa: or rdx, r13
    rdx = v8999;

    // 0x140df2bad: or rcx, rdx
    rcx = v9008;

    // 0x140df2bb0: imul rsi, rcx
    rsi = v8944;

    // 0x140df2bb4: imul rcx, rax
    rcx = v8936;

    // 0x140df2be0: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v3245;

    // 0x140df2be7: imul rax, rdx
    rax = t367;

    // 0x140df2bf5: imul rcx, rdx
    rcx = t368;

    // 0x140df2bf9: sub rdx, rdi
    rdx = t369;

    // 0x140df2bfc: mov r14, qword ptr [rbp - 0x18]
    r14 = v5888;

    // 0x140df2c00: mov rsi, r14
    rsi = v9090;

    // 0x140df2c03: mov r10, r9
    r10 = v8762;

    // 0x140df2c06: or rsi, r9
    rsi = v8762;

    // 0x140df2c0d: add rsi, rdi
    rsi = v8877;

    // 0x140df2c10: sub rax, rsi
    rax = t370;

    // 0x140df2c13: mov r9, qword ptr [rbp - 0x10]
    r9 = v7170;

    // 0x140df2c1b: sub rcx, rsi
    rcx = t371;

    // 0x140df2c1e: sub rcx, rax
    rcx = v9129;

    // 0x140df2c21: add rax, rsi
    rax = v9107;

    // 0x140df2c28: add rax, rcx
    rax = v9145;

    // 0x140df2c3d: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4866;

    // 0x140df2c44: sub rax, rcx
    rax = t372;

    // 0x140df2c4b: add rax, rcx
    rax = v9178;

    // 0x140df2c4e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5265;

    // 0x140df2c55: sub rcx, rax
    rcx = t373;

    // 0x140df2c62: add rdx, rcx
    rdx = t374;

    // 0x140df2c73: sub rsi, rax
    rsi = t375;

    // 0x140df2c76: sub rsi, rdx
    rsi = v9226;

    // 0x140df2c7e: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6297;

    // 0x140df2c85: sub rcx, rax
    rcx = t376;

    // 0x140df2c88: sub rcx, rdx
    rcx = v9248;

    // 0x140df2c8b: sub rcx, rsi
    rcx = v9256;

    // 0x140df2c8e: mov rdi, rcx
    rdi = v9264;

    // 0x140df2c9b: add rcx, rdi
    rcx = t377;

    // 0x140df2ca6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5305;

    // 0x140df2cad: sub r11, rax
    r11 = t378;

    // 0x140df2cb0: sub r11, rdx
    r11 = v9290;

    // 0x140df2cb3: sub r11, rsi
    r11 = v9298;

    // 0x140df2cb6: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3063;

    // 0x140df2cbd: sub r11, rcx
    r11 = v9306;

    // 0x140df2cc0: sub r11, r8
    r11 = t379;

    // 0x140df2ccd: add rdi, r11
    rdi = t380;

    // 0x140df2cd0: add rax, r8
    rax = t381;

    // 0x140df2cd3: add rax, rdx
    rax = v9342;

    // 0x140df2cd6: add rax, rsi
    rax = v9350;

    // 0x140df2cd9: add rax, rcx
    rax = v9358;

    // 0x140df2ce6: add rcx, rax
    rcx = t382;

    // 0x140df2ced: add rcx, rdi
    rcx = v9376;

    // 0x140df2d25: add rax, qword ptr [rbp - 0x130]
    rax = t383;

    // 0x140df2d30: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3128;

    // 0x140df2d47: add rcx, rax
    rcx = v9463;

    // 0x140df2d52: mov rcx, r10
    rcx = v9094;

    // 0x140df2d55: or rcx, qword ptr [rbp - 0x70]
    rcx = v4448;

    // 0x140df2d63: imul rax, rcx
    rax = t384;

    // 0x140df2d78: imul rdx, rcx
    rdx = t385;

    // 0x140df2d86: add rcx, rdx
    rcx = t386;

    // 0x140df2d8d: sub rdx, rcx
    rdx = v9515;

    // 0x140df2d9a: add rdi, rdx
    rdi = t387;

    // 0x140df2da1: sub rdx, rdi
    rdx = v9533;

    // 0x140df2da4: mov r8, rdi
    r8 = v9551;

    // 0x140df2da7: mov rdi, rdx
    rdi = v9555;

    // 0x140df2db4: add rdx, rdi
    rdx = t388;

    // 0x140df2dbb: add rax, rsi
    rax = t389;

    // 0x140df2dbe: add rax, rcx
    rax = v9581;

    // 0x140df2dc1: add rax, r8
    rax = v9589;

    // 0x140df2dc4: add rax, rdx
    rax = v9597;

    // 0x140df2dd1: add rcx, rax
    rcx = t390;

    // 0x140df2dd4: add rcx, qword ptr [rbp - 0x30]
    rcx = t391;

    // 0x140df2ddf: pop rbp
    rbp = v2057;

    // 0x14046df62: mov rsp, r12
    rsp = v8592;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8605;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8618;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8631;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8644;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8157;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8689;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8788;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8823;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8858;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8893;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9157;

    // 0x14038d2f8: pop rax
    rax = v9689;

    // 0x14038d313: pop rax
    rax = v9957;

    // 0x14038d3d5: pop rbx
    rbx = v9707;

    // 0x14038d3d6: pop rax
    rax = v10004;

    // 0x14024732d: mov rax, qword ptr [r12 + 0xb8]
    rax = v10066;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10382;

    // 0x14038efcd: mov rsp, r12
    rsp = v10349;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t392;
    zmm0 = t393;
    zmm0 = t394;
    zmm0 = t395;
    zmm0 = t396;
    zmm0 = t397;
    zmm0 = t398;
    zmm0 = t399;
    zmm0 = t400;
    zmm0 = t401;

    // 0x14038f004: mov r12, rsp
    r12 = v10422;

    // 0x1428d2367: mov rcx, qword ptr [r12]
    rcx = v9657;

    // 0x1428d236b: mov rdx, qword ptr [r12 + 0x48]
    rdx = v9669;

    // 0x1428d2370: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9677;

    // 0x1428d2388: mov r8, qword ptr [r12 + 0x148]
    r8 = v10079;

    // 0x1428d2390: mov r9, qword ptr [r12 + 0x150]
    r9 = v9709;

    // 0x1428d2398: mov r10, qword ptr [r12 + 0x168]
    r10 = v9713;

    // 0x1428d2402: xor rsi, rcx
    rsi = t402;

    // 0x1428d2436: and r10, 0xffffffffffffff00
    r10 = t403;

    // 0x1428d243d: or r10, 3
    r10 = t404;

    // 0x14048a8cb: mov rsp, r12
    rsp = v11397;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11556;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v9667;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9669;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11430;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11500;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9691;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9693;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9699;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10079;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11416;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11636;

    // 0x14038d2f8: pop rax
    rax = v11709;

    // 0x14038d313: pop rax
    rax = v11977;

    // 0x14038d3d5: pop rbx
    rbx = v11727;

    // 0x14038d3d6: pop rax
    rax = v12024;

    // 0x142b7801a: mov rax, qword ptr [r12 + 0xb8]
    rax = v12086;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12402;

    // 0x14038efcd: mov rsp, r12
    rsp = v12369;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t405;
    zmm0 = t406;
    zmm0 = t407;
    zmm0 = t408;
    zmm0 = t409;
    zmm0 = t410;
    zmm0 = t411;
    zmm0 = t412;

    // 0x14038f004: mov r12, rsp
    r12 = v12442;

    // 0x140f281c7: mov rdx, qword ptr [r12 + 0x48]
    rdx = v11689;

    // 0x140f281cc: mov rsi, qword ptr [r12 + 0x80]
    rsi = v11697;

    // 0x140f281ec: mov r9, qword ptr [r12 + 0x148]
    r9 = v12099;

    // 0x140f281f4: mov r10, qword ptr [r12 + 0x150]
    r10 = v11729;

    // 0x140f281fc: mov r11d, dword ptr [r12 + 0x168]
    r11 = t413;

    // 0x140f2820e: mov r14, qword ptr [r12]
    r14 = v11677;

    // 0x140f28212: xor r14, rbx
    r14 = t414;

    // 0x1403ca858: mov rsp, r12
    rsp = v13415;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v13457;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v11687;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11689;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v13444;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v13453;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11711;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v11713;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11719;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13451;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v13434;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13690;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13634;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13634;

    // 0x1401b0898: imul rdx, rax
    rdx = t415;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13764;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t416;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13764;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t417;

    // 0x1401b08aa: shr rbx, cl
    rbx = t418;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t419;

    // 0x1401b08b0: imul rbx, rax
    rbx = t420;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t421;

    // 0x1401b08c1: imul rax, rbx
    rax = t422;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t423;

    // 0x1401b08d2: xor rcx, rax
    rcx = t424;

    // 0x1401b08df: imul rax, rbx
    rax = t425;

    // 0x1401b08ed: xor r8, rax
    r8 = t426;

    // 0x1401b08fa: imul rax, rbx
    rax = t427;

    // 0x1401b0905: sub r9, rax
    r9 = t428;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001feea8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t471;
    *(uint8_t*)0x7fff001fef3e = t472;
    *(uint8_t*)0x7fff001fef3d = t473;
    *(uint8_t*)0x7fff001fef3c = t474;
    *(uint8_t*)0x7fff001fef3b = t475;
    *(uint8_t*)0x7fff001fef3a = t476;
    *(uint8_t*)0x7fff001fef39 = t477;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t478;
    *(uint8_t*)0x7fff001fef46 = t479;
    *(uint8_t*)0x7fff001fef45 = t480;
    *(uint8_t*)0x7fff001fef44 = t481;
    *(uint8_t*)0x7fff001fef43 = t482;
    *(uint8_t*)0x7fff001fef42 = t483;
    *(uint8_t*)0x7fff001fef41 = t484;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t485;
    *(uint8_t*)0x7fff001fef66 = t486;
    *(uint8_t*)0x7fff001fef65 = t487;
    *(uint8_t*)0x7fff001fef64 = t488;
    *(uint8_t*)0x7fff001fef63 = t489;
    *(uint8_t*)0x7fff001fef62 = t490;
    *(uint8_t*)0x7fff001fef61 = t491;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t492;
    *(uint8_t*)0x7fff001fef96 = t493;
    *(uint8_t*)0x7fff001fef95 = t494;
    *(uint8_t*)0x7fff001fef94 = t495;
    *(uint8_t*)0x7fff001fef93 = t496;
    *(uint8_t*)0x7fff001fef92 = t497;
    *(uint8_t*)0x7fff001fef91 = t498;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t499;
    *(uint8_t*)0x7fff001fef9e = t500;
    *(uint8_t*)0x7fff001fef9d = t501;
    *(uint8_t*)0x7fff001fef9c = t502;
    *(uint8_t*)0x7fff001fef9b = t503;
    *(uint8_t*)0x7fff001fef9a = t504;
    *(uint8_t*)0x7fff001fef99 = t505;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f7e45: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140133c42: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140133c53: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140df181b: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140df1838: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe776dfd876ae6e3b;

    // 0x140df184b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb9a72da3af85dee2;

    // 0x140df1860: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe776dfd876ae6e3c;

    // 0x140df1869: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x140df1877: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb9a72da3af85dee1;

    // 0x140df188c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x657e72c2d871e674;

    // 0x140df1893: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2894;

    // 0x140df18c2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2929;

    // 0x140df18ed: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0xa7;
    *(uint8_t*)0x7fff001fec6e = 0xfc;
    *(uint8_t*)0x7fff001fec6d = 0xdd;
    *(uint8_t*)0x7fff001fec6c = 0xc4;
    *(uint8_t*)0x7fff001fec6b = 0x4f;
    *(uint8_t*)0x7fff001fec6a = 0xbd;
    *(uint8_t*)0x7fff001fec69 = 0x4e;
    *(uint64_t*)0x7fff001fec68 = v2992;

    // 0x140df1903: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x48;
    *(uint8_t*)0x7fff001fec5e = 0xa3;
    *(uint8_t*)0x7fff001fec5d = 0x91;
    *(uint8_t*)0x7fff001fec5c = 0x46;
    *(uint8_t*)0x7fff001fec5b = 0x7;
    *(uint8_t*)0x7fff001fec5a = 0x6;
    *(uint8_t*)0x7fff001fec59 = 0x80;
    *(uint64_t*)0x7fff001fec58 = v3019;

    // 0x140df190e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3038;

    // 0x140df1927: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3063;

    // 0x140df1933: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t513;
    *(uint8_t*)0x7fff001fedce = t514;
    *(uint8_t*)0x7fff001fedcd = t515;
    *(uint8_t*)0x7fff001fedcc = t516;
    *(uint8_t*)0x7fff001fedcb = t517;
    *(uint8_t*)0x7fff001fedca = t518;
    *(uint8_t*)0x7fff001fedc9 = t519;
    *(uint64_t*)0x7fff001fedc8 = v3076;

    // 0x140df193c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3089;

    // 0x140df1945: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t520;
    *(uint8_t*)0x7fff001fee16 = t521;
    *(uint8_t*)0x7fff001fee15 = t522;
    *(uint8_t*)0x7fff001fee14 = t523;
    *(uint8_t*)0x7fff001fee13 = t524;
    *(uint8_t*)0x7fff001fee12 = t525;
    *(uint8_t*)0x7fff001fee11 = t526;
    *(uint64_t*)0x7fff001fee10 = v3102;

    // 0x140df1951: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t527;
    *(uint8_t*)0x7fff001fed7e = t528;
    *(uint8_t*)0x7fff001fed7d = t529;
    *(uint8_t*)0x7fff001fed7c = t530;
    *(uint8_t*)0x7fff001fed7b = t531;
    *(uint8_t*)0x7fff001fed7a = t532;
    *(uint8_t*)0x7fff001fed79 = t533;
    *(uint64_t*)0x7fff001fed78 = v3115;

    // 0x140df1960: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x40;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x3d;
    *(uint64_t*)0x7fff001fec48 = v3128;

    // 0x140df196f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3141;

    // 0x140df197e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t534;
    *(uint8_t*)0x7fff001fed76 = t535;
    *(uint8_t*)0x7fff001fed75 = t536;
    *(uint8_t*)0x7fff001fed74 = t537;
    *(uint8_t*)0x7fff001fed73 = t538;
    *(uint8_t*)0x7fff001fed72 = t539;
    *(uint8_t*)0x7fff001fed71 = t540;
    *(uint64_t*)0x7fff001fed70 = v3154;

    // 0x140df198d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t541;
    *(uint8_t*)0x7fff001fec96 = t542;
    *(uint8_t*)0x7fff001fec95 = t543;
    *(uint8_t*)0x7fff001fec94 = t544;
    *(uint8_t*)0x7fff001fec93 = t545;
    *(uint8_t*)0x7fff001fec92 = t546;
    *(uint8_t*)0x7fff001fec91 = t547;
    *(uint64_t*)0x7fff001fec90 = v3167;

    // 0x140df199c: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t548;
    *(uint8_t*)0x7fff001fec8e = t549;
    *(uint8_t*)0x7fff001fec8d = t550;
    *(uint8_t*)0x7fff001fec8c = t551;
    *(uint8_t*)0x7fff001fec8b = t552;
    *(uint8_t*)0x7fff001fec8a = t553;
    *(uint8_t*)0x7fff001fec89 = t554;
    *(uint64_t*)0x7fff001fec88 = v3180;

    // 0x140df19ab: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t555;
    *(uint8_t*)0x7fff001fed6e = t556;
    *(uint8_t*)0x7fff001fed6d = t557;
    *(uint8_t*)0x7fff001fed6c = t558;
    *(uint8_t*)0x7fff001fed6b = t559;
    *(uint8_t*)0x7fff001fed6a = t560;
    *(uint8_t*)0x7fff001fed69 = t561;
    *(uint64_t*)0x7fff001fed68 = v3193;

    // 0x140df19ba: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t562;
    *(uint8_t*)0x7fff001fec86 = t563;
    *(uint8_t*)0x7fff001fec85 = t564;
    *(uint8_t*)0x7fff001fec84 = t565;
    *(uint8_t*)0x7fff001fec83 = t566;
    *(uint8_t*)0x7fff001fec82 = t567;
    *(uint8_t*)0x7fff001fec81 = t568;
    *(uint64_t*)0x7fff001fec80 = v3206;

    // 0x140df19c9: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3219;

    // 0x140df19d8: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3232;

    // 0x140df19e7: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t569;
    *(uint8_t*)0x7fff001fec66 = t570;
    *(uint8_t*)0x7fff001fec65 = t571;
    *(uint8_t*)0x7fff001fec64 = t572;
    *(uint8_t*)0x7fff001fec63 = t573;
    *(uint8_t*)0x7fff001fec62 = t574;
    *(uint8_t*)0x7fff001fec61 = t575;
    *(uint64_t*)0x7fff001fec60 = v3245;

    // 0x140df19f8: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint8_t*)0x7fff001fec37 = 0x48;
    *(uint8_t*)0x7fff001fec36 = 0xa3;
    *(uint8_t*)0x7fff001fec35 = 0x91;
    *(uint8_t*)0x7fff001fec34 = 0x46;
    *(uint8_t*)0x7fff001fec33 = 0x7;
    *(uint8_t*)0x7fff001fec32 = 0x6;
    *(uint8_t*)0x7fff001fec31 = 0x80;
    *(uint128_t*)0x7fff001fec30 = 0x48a391460706806e;

    // 0x140df1a46: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2827;

    // 0x140df1a80: cmp r8, r14
    *(bytes<0>*)<sym> = 0x120;

    // 0x140df1a8c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x140df1acb: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x140df1b36: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x2433bf000;

    // 0x140df1b49: mov qword ptr [rdi + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0xe0;
    *(uint64_t*)0x7fff001ff008 = v3619;

    // 0x140df1b65: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3698;

    // 0x140df1b75: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2433bf000;

    // 0x140df1b99: cmp r15, r14
    *(bytes<0>*)<sym> = 0x138;

    // 0x140df1bbd: cmp r9, r14
    *(bytes<0>*)<sym> = 0x140;

    // 0x140df1bdf: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2433bf000;

    // 0x140df1c07: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2433bf000;

    // 0x140df1c0c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3790;

    // 0x140df1c2b: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x158;

    // 0x140df1c3d: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x140df1d31: cmp r10, rax
    *(bytes<0>*)<sym> = t576;

    // 0x140df1d3c: and eax, r12d
    *(bytes<0>*)<sym> = t577;

    // 0x140df1d70: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x48;
    *(uint8_t*)0x7fff001fecbe = 0xa3;
    *(uint8_t*)0x7fff001fecbd = 0x91;
    *(uint8_t*)0x7fff001fecbc = 0x46;
    *(uint8_t*)0x7fff001fecbb = 0x7;
    *(uint8_t*)0x7fff001fecba = 0x6;
    *(uint8_t*)0x7fff001fecb9 = 0x80;
    *(uint64_t*)0x7fff001fecb8 = v4383;

    // 0x140df1d7b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x48;
    *(uint8_t*)0x7fff001fecc6 = 0xa3;
    *(uint8_t*)0x7fff001fecc5 = 0x91;
    *(uint8_t*)0x7fff001fecc4 = 0x46;
    *(uint8_t*)0x7fff001fecc3 = 0x7;
    *(uint8_t*)0x7fff001fecc2 = 0x6;
    *(uint8_t*)0x7fff001fecc1 = 0x80;
    *(uint64_t*)0x7fff001fecc0 = v4396;

    // 0x140df1d86: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x48;
    *(uint8_t*)0x7fff001fecae = 0xa3;
    *(uint8_t*)0x7fff001fecad = 0x91;
    *(uint8_t*)0x7fff001fecac = 0x46;
    *(uint8_t*)0x7fff001fecab = 0x7;
    *(uint8_t*)0x7fff001fecaa = 0x6;
    *(uint8_t*)0x7fff001feca9 = 0x80;
    *(uint64_t*)0x7fff001feca8 = v4409;

    // 0x140df1d91: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4422;

    // 0x140df1db4: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t578;
    *(uint8_t*)0x7fff001fecde = t579;
    *(uint8_t*)0x7fff001fecdd = t580;
    *(uint8_t*)0x7fff001fecdc = t581;
    *(uint8_t*)0x7fff001fecdb = t582;
    *(uint8_t*)0x7fff001fecda = t583;
    *(uint8_t*)0x7fff001fecd9 = t584;
    *(uint64_t*)0x7fff001fecd8 = v4454;

    // 0x140df1dc9: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t585;
    *(uint8_t*)0x7fff001fecd6 = t586;
    *(uint8_t*)0x7fff001fecd5 = t587;
    *(uint8_t*)0x7fff001fecd4 = t588;
    *(uint8_t*)0x7fff001fecd3 = t589;
    *(uint8_t*)0x7fff001fecd2 = t590;
    *(uint8_t*)0x7fff001fecd1 = t591;
    *(uint64_t*)0x7fff001fecd0 = v4471;

    // 0x140df1ddd: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4504;

    // 0x140df1de7: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4502;

    // 0x140df1df5: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t592;
    *(uint8_t*)0x7fff001fedae = t593;
    *(uint8_t*)0x7fff001fedad = t594;
    *(uint8_t*)0x7fff001fedac = t595;
    *(uint8_t*)0x7fff001fedab = t596;
    *(uint8_t*)0x7fff001fedaa = t597;
    *(uint8_t*)0x7fff001feda9 = t598;
    *(uint64_t*)0x7fff001feda8 = v4540;

    // 0x140df1e00: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4559;

    // 0x140df1e4d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t599;
    *(uint8_t*)0x7fff001fedc6 = t600;
    *(uint8_t*)0x7fff001fedc5 = t601;
    *(uint8_t*)0x7fff001fedc4 = t602;
    *(uint8_t*)0x7fff001fedc3 = t603;
    *(uint8_t*)0x7fff001fedc2 = t604;
    *(uint8_t*)0x7fff001fedc1 = t605;
    *(uint64_t*)0x7fff001fedc0 = v4448;

    // 0x140df1e59: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t606;
    *(uint8_t*)0x7fff001fedd6 = t607;
    *(uint8_t*)0x7fff001fedd5 = t608;
    *(uint8_t*)0x7fff001fedd4 = t609;
    *(uint8_t*)0x7fff001fedd3 = t610;
    *(uint8_t*)0x7fff001fedd2 = t611;
    *(uint8_t*)0x7fff001fedd1 = t612;
    *(uint64_t*)0x7fff001fedd0 = v4652;

    // 0x140df1e6b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t613;
    *(uint8_t*)0x7fff001fecee = t614;
    *(uint8_t*)0x7fff001feced = t615;
    *(uint8_t*)0x7fff001fecec = t616;
    *(uint8_t*)0x7fff001feceb = t617;
    *(uint8_t*)0x7fff001fecea = t618;
    *(uint8_t*)0x7fff001fece9 = t619;
    *(uint64_t*)0x7fff001fece8 = v4669;

    // 0x140df1e75: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t620;
    *(uint8_t*)0x7fff001fecf6 = t621;
    *(uint8_t*)0x7fff001fecf5 = t622;
    *(uint8_t*)0x7fff001fecf4 = t623;
    *(uint8_t*)0x7fff001fecf3 = t624;
    *(uint8_t*)0x7fff001fecf2 = t625;
    *(uint8_t*)0x7fff001fecf1 = t626;
    *(uint64_t*)0x7fff001fecf0 = v4684;

    // 0x140df1e7f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t627;
    *(uint8_t*)0x7fff001fee0e = t628;
    *(uint8_t*)0x7fff001fee0d = t629;
    *(uint8_t*)0x7fff001fee0c = t630;
    *(uint8_t*)0x7fff001fee0b = t631;
    *(uint8_t*)0x7fff001fee0a = t632;
    *(uint8_t*)0x7fff001fee09 = t633;
    *(uint64_t*)0x7fff001fee08 = v4703;

    // 0x140df1e83: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x2433bf000;

    // 0x140df1ef0: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t634;
    *(uint8_t*)0x7fff001fecb6 = t635;
    *(uint8_t*)0x7fff001fecb5 = t636;
    *(uint8_t*)0x7fff001fecb4 = t637;
    *(uint8_t*)0x7fff001fecb3 = t638;
    *(uint8_t*)0x7fff001fecb2 = t639;
    *(uint8_t*)0x7fff001fecb1 = t640;
    *(uint64_t*)0x7fff001fecb0 = v4866;

    // 0x140df1f44: mov ebx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x140df1f46: and ebx, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x140df1f49: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t643;

    // 0x140df1f4c: and edx, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x140df1f60: mov edi, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x140df1f63: and edi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x140df1f68: cmp ebx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x140df1f6e: add ecx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x140df1f70: add r8d, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x140df1f88: add eax, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x140df1f8b: and ebx, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x140df1f91: cmp edi, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x140df1f99: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t653;

    // 0x140df1fa3: and edi, esi
    *(bytes<0>*)<sym> = t654;

    // 0x140df1fa5: or edi, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x140df1fa8: add edi, eax
    *(bytes<0>*)<sym> = t656;

    // 0x140df2019: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t657;
    *(uint8_t*)0x7fff001fecce = t658;
    *(uint8_t*)0x7fff001feccd = t659;
    *(uint8_t*)0x7fff001feccc = t660;
    *(uint8_t*)0x7fff001feccb = t661;
    *(uint8_t*)0x7fff001fecca = t662;
    *(uint8_t*)0x7fff001fecc9 = t663;
    *(uint64_t*)0x7fff001fecc8 = v5265;

    // 0x140df209e: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v5305;

    // 0x140df20cd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xa7;
    *(uint8_t*)0x7fff001fed16 = 0x96;
    *(uint8_t*)0x7fff001fed15 = 0x4b;
    *(uint8_t*)0x7fff001fed14 = 0x11;
    *(uint8_t*)0x7fff001fed13 = 0x53;
    *(uint8_t*)0x7fff001fed12 = 0xd5;
    *(uint8_t*)0x7fff001fed11 = 0xc7;
    *(uint64_t*)0x7fff001fed10 = v5467;

    // 0x140df20ee: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x17;
    *(uint8_t*)0x7fff001fed0e = 0xb5;
    *(uint8_t*)0x7fff001fed0d = 0x3a;
    *(uint8_t*)0x7fff001fed0c = 0x6f;
    *(uint8_t*)0x7fff001fed0b = 0xd4;
    *(uint8_t*)0x7fff001fed0a = 0x55;
    *(uint8_t*)0x7fff001fed09 = 0xe3;
    *(uint64_t*)0x7fff001fed08 = v5507;

    // 0x140df2131: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x2;
    *(uint8_t*)0x7fff001fed1e = 0x28;
    *(uint8_t*)0x7fff001fed1d = 0x74;
    *(uint8_t*)0x7fff001fed1c = 0x15;
    *(uint8_t*)0x7fff001fed1b = 0x28;
    *(uint8_t*)0x7fff001fed1a = 0x4d;
    *(uint8_t*)0x7fff001fed19 = 0xed;
    *(uint64_t*)0x7fff001fed18 = v5587;

    // 0x140df2183: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t664;
    *(uint8_t*)0x7fff001fed26 = t665;
    *(uint8_t*)0x7fff001fed25 = t666;
    *(uint8_t*)0x7fff001fed24 = t667;
    *(uint8_t*)0x7fff001fed23 = t668;
    *(uint8_t*)0x7fff001fed22 = t669;
    *(uint8_t*)0x7fff001fed21 = t670;
    *(uint64_t*)0x7fff001fed20 = v5683;

    // 0x140df21c9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t671;
    *(uint8_t*)0x7fff001fed2e = t672;
    *(uint8_t*)0x7fff001fed2d = t673;
    *(uint8_t*)0x7fff001fed2c = t674;
    *(uint8_t*)0x7fff001fed2b = t675;
    *(uint8_t*)0x7fff001fed2a = t676;
    *(uint8_t*)0x7fff001fed29 = t677;
    *(uint64_t*)0x7fff001fed28 = v5763;

    // 0x140df2209: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t678;
    *(uint8_t*)0x7fff001fed36 = t679;
    *(uint8_t*)0x7fff001fed35 = t680;
    *(uint8_t*)0x7fff001fed34 = t681;
    *(uint8_t*)0x7fff001fed33 = t682;
    *(uint8_t*)0x7fff001fed32 = t683;
    *(uint8_t*)0x7fff001fed31 = t684;
    *(uint64_t*)0x7fff001fed30 = v5841;

    // 0x140df221e: movzx eax, al
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x140df2227: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5888;

    // 0x140df229b: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6014;

    // 0x140df22b2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6060;

    // 0x140df22c7: cmp r10, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x140df22cd: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t688;
    *(uint8_t*)0x7fff001fee2c = t688;

    // 0x140df2309: cmp r10, rcx
    *(bytes<0>*)<sym> = t689;

    // 0x140df2310: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t690;
    *(uint8_t*)0x7fff001fee2d = t690;

    // 0x140df234d: cmp r10, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x140df2353: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t692;
    *(uint8_t*)0x7fff001fee2e = t692;

    // 0x140df2382: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t693;
    *(uint8_t*)0x7fff001fecfe = t694;
    *(uint8_t*)0x7fff001fecfd = t695;
    *(uint8_t*)0x7fff001fecfc = t696;
    *(uint8_t*)0x7fff001fecfb = t697;
    *(uint8_t*)0x7fff001fecfa = t698;
    *(uint8_t*)0x7fff001fecf9 = t699;
    *(uint64_t*)0x7fff001fecf8 = v6297;

    // 0x140df23a2: mov ecx, r14d
    *(bytes<0>*)<sym> = t700;

    // 0x140df23a9: movzx ecx, cl
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x140df23af: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6372;

    // 0x140df24c6: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6686;

    // 0x140df250d: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t703;
    *(uint8_t*)0x7fff001fed06 = t704;
    *(uint8_t*)0x7fff001fed05 = t705;
    *(uint8_t*)0x7fff001fed04 = t706;
    *(uint8_t*)0x7fff001fed03 = t707;
    *(uint8_t*)0x7fff001fed02 = t708;
    *(uint8_t*)0x7fff001fed01 = t709;
    *(uint64_t*)0x7fff001fed00 = v6772;

    // 0x140df2551: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v6844;

    // 0x140df255b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t710;
    *(uint8_t*)0x7fff001fedde = t711;
    *(uint8_t*)0x7fff001feddd = t712;
    *(uint8_t*)0x7fff001feddc = t713;
    *(uint8_t*)0x7fff001feddb = t714;
    *(uint8_t*)0x7fff001fedda = t715;
    *(uint8_t*)0x7fff001fedd9 = t716;
    *(uint64_t*)0x7fff001fedd8 = v6900;

    // 0x140df25a2: and edi, 0xd6deb0
    *(bytes<0>*)<sym> = t717;

    // 0x140df25aa: cmp rax, rdx
    *(bytes<0>*)<sym> = t718;

    // 0x140df25b0: or ebx, edi
    *(bytes<0>*)<sym> = t719;

    // 0x140df25b2: cmp rdx, rsi
    *(bytes<0>*)<sym> = t720;

    // 0x140df25b5: adc ecx, 0
    *(bytes<0>*)<sym> = t721;

    // 0x140df25b8: sub ecx, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x140df25ba: add ecx, 0xffeb6f58
    *(bytes<0>*)<sym> = t723;

    // 0x140df261e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7170;

    // 0x140df262c: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v7190;

    // 0x140df263d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7217;

    // 0x140df2648: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t724;
    *(uint8_t*)0x7fff001fed46 = t725;
    *(uint8_t*)0x7fff001fed45 = t726;
    *(uint8_t*)0x7fff001fed44 = t727;
    *(uint8_t*)0x7fff001fed43 = t728;
    *(uint8_t*)0x7fff001fed42 = t729;
    *(uint8_t*)0x7fff001fed41 = t730;
    *(uint64_t*)0x7fff001fed40 = v7239;

    // 0x140df2668: mov ecx, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x140df2670: and ecx, edi
    *(bytes<0>*)<sym> = t732;

    // 0x140df2675: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t733;
    *(uint8_t*)0x7fff001fedd2 = t734;
    *(uint8_t*)0x7fff001fedd1 = t735;
    *(uint32_t*)0x7fff001fedd0 = v7281;

    // 0x140df2678: mov ecx, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x140df267b: and ecx, 0x1ae0afc
    *(bytes<0>*)<sym> = t736;

    // 0x140df2681: add ecx, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x140df2683: lea esi, [r13 + 0x3ae0afc]
    *(bytes<0>*)<sym> = t738;

    // 0x140df268a: and esi, edi
    *(bytes<0>*)<sym> = t739;

    // 0x140df268c: neg ecx
    *(bytes<0>*)<sym> = t740;

    // 0x140df268e: add ecx, r13d
    *(bytes<0>*)<sym> = t741;

    // 0x140df2691: add ecx, 0x3ae0afc
    *(bytes<0>*)<sym> = t742;

    // 0x140df2697: and ecx, edi
    *(bytes<0>*)<sym> = t743;

    // 0x140df26a0: mov r8d, ebx
    *(bytes<0>*)<sym> = t744;

    // 0x140df26a6: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t745;
    *(uint8_t*)0x7fff001fedee = t746;
    *(uint8_t*)0x7fff001feded = t747;
    *(uint8_t*)0x7fff001fedec = t748;
    *(uint8_t*)0x7fff001fedeb = t749;
    *(uint8_t*)0x7fff001fedea = t750;
    *(uint8_t*)0x7fff001fede9 = t751;
    *(uint64_t*)0x7fff001fede8 = v7366;

    // 0x140df26aa: and r8d, edi
    *(bytes<0>*)<sym> = t752;

    // 0x140df26b0: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = t753;
    *(uint8_t*)0x7fff001feda6 = t754;
    *(uint8_t*)0x7fff001feda5 = t755;
    *(uint8_t*)0x7fff001feda4 = t756;
    *(uint32_t*)0x7fff001feda4 = v7389;

    // 0x140df26c4: mov edi, r12d
    *(bytes<0>*)<sym> = t757;

    // 0x140df26c7: and edi, 0x2ff2213
    *(bytes<0>*)<sym> = t758;

    // 0x140df26cf: cmp ecx, esi
    *(bytes<0>*)<sym> = t759;

    // 0x140df26d4: cmp esi, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x140df26d7: mov esi, r14d
    *(bytes<0>*)<sym> = t761;

    // 0x140df26da: adc esi, 0x37f9109
    *(bytes<0>*)<sym> = t762;

    // 0x140df26e3: sub r8d, edi
    *(bytes<0>*)<sym> = t763;

    // 0x140df26e6: sub r8d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x140df26f3: and r14d, r13d
    *(bytes<0>*)<sym> = t765;

    // 0x140df2700: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t766;
    *(uint8_t*)0x7fff001fed56 = t767;
    *(uint8_t*)0x7fff001fed55 = t768;
    *(uint8_t*)0x7fff001fed54 = t769;
    *(uint8_t*)0x7fff001fed53 = t770;
    *(uint8_t*)0x7fff001fed52 = t771;
    *(uint8_t*)0x7fff001fed51 = t772;
    *(uint64_t*)0x7fff001fed50 = v7511;

    // 0x140df270b: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t773;
    *(uint8_t*)0x7fff001fed4e = t774;
    *(uint8_t*)0x7fff001fed4d = t775;
    *(uint8_t*)0x7fff001fed4c = t776;
    *(uint8_t*)0x7fff001fed4b = t777;
    *(uint8_t*)0x7fff001fed4a = t778;
    *(uint8_t*)0x7fff001fed49 = t779;
    *(uint64_t*)0x7fff001fed48 = v7531;

    // 0x140df2712: mov r8d, r15d
    *(bytes<0>*)<sym> = t780;

    // 0x140df2715: and r8d, 0x3eb
    *(bytes<0>*)<sym> = t781;

    // 0x140df271c: and esi, r13d
    *(bytes<0>*)<sym> = t782;

    // 0x140df2722: cmp r14d, esi
    *(bytes<0>*)<sym> = t783;

    // 0x140df2729: add edi, edx
    *(bytes<0>*)<sym> = t784;

    // 0x140df272b: neg edi
    *(bytes<0>*)<sym> = t785;

    // 0x140df2730: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t786;

    // 0x140df273a: and r14d, edx
    *(bytes<0>*)<sym> = t787;

    // 0x140df273d: or r14d, r13d
    *(bytes<0>*)<sym> = t788;

    // 0x140df2740: add r14d, r8d
    *(bytes<0>*)<sym> = t789;

    // 0x140df2743: cmp esi, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x140df2745: mov edx, r11d
    *(bytes<0>*)<sym> = t791;

    // 0x140df274c: sub edx, r14d
    *(bytes<0>*)<sym> = t792;

    // 0x140df274f: add edx, 0x9f5
    *(bytes<0>*)<sym> = t793;

    // 0x140df27b5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t794;
    *(uint8_t*)0x7fff001fee0e = t795;
    *(uint8_t*)0x7fff001fee0d = t796;
    *(uint8_t*)0x7fff001fee0c = t797;
    *(uint8_t*)0x7fff001fee0b = t798;
    *(uint8_t*)0x7fff001fee0a = t799;
    *(uint8_t*)0x7fff001fee09 = t800;
    *(uint64_t*)0x7fff001fee08 = v7794;

    // 0x140df281c: movzx ecx, cl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x140df283a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t803;
    *(uint8_t*)0x7fff001fedb6 = t804;
    *(uint8_t*)0x7fff001fedb5 = t805;
    *(uint8_t*)0x7fff001fedb4 = t806;
    *(uint8_t*)0x7fff001fedb3 = t807;
    *(uint8_t*)0x7fff001fedb2 = t808;
    *(uint8_t*)0x7fff001fedb1 = t809;
    *(uint64_t*)0x7fff001fedb0 = v7962;

    // 0x140df2943: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t810;
    *(uint8_t*)0x7fff001fedae = t811;
    *(uint8_t*)0x7fff001fedad = t812;
    *(uint8_t*)0x7fff001fedac = t813;
    *(uint8_t*)0x7fff001fedab = t814;
    *(uint8_t*)0x7fff001fedaa = t815;
    *(uint8_t*)0x7fff001feda9 = t816;
    *(uint64_t*)0x7fff001feda8 = v8229;

    // 0x140df2993: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t817;
    *(uint8_t*)0x7fff001fedfe = t818;
    *(uint8_t*)0x7fff001fedfd = t819;
    *(uint8_t*)0x7fff001fedfc = t820;
    *(uint8_t*)0x7fff001fedfb = t821;
    *(uint8_t*)0x7fff001fedfa = t822;
    *(uint8_t*)0x7fff001fedf9 = t823;
    *(uint64_t*)0x7fff001fedf8 = v8302;

    // 0x140df2997: mov eax, ecx
    *(bytes<0>*)<sym> = t824;

    // 0x140df2999: and eax, 0x121473e
    *(bytes<0>*)<sym> = t825;

    // 0x140df299e: add eax, eax
    *(bytes<0>*)<sym> = t826;

    // 0x140df29a0: neg eax
    *(bytes<0>*)<sym> = t827;

    // 0x140df29a2: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t828;

    // 0x140df29a5: add edx, 0x321473e
    *(bytes<0>*)<sym> = t829;

    // 0x140df29ab: lea eax, [rcx + 0x321473e]
    *(bytes<0>*)<sym> = t830;

    // 0x140df29b6: and eax, ecx
    *(bytes<0>*)<sym> = t831;

    // 0x140df29b8: and edx, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x140df29c0: and r12d, 0x32d5d69
    *(bytes<0>*)<sym> = t833;

    // 0x140df29c9: cmp edx, eax
    *(bytes<0>*)<sym> = t834;

    // 0x140df29cf: cmp eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t835;

    // 0x140df29d6: adc r9d, 0x396aeb4
    *(bytes<0>*)<sym> = t836;

    // 0x140df29e0: sub eax, r12d
    *(bytes<0>*)<sym> = t837;

    // 0x140df29e3: sub eax, esi
    *(bytes<0>*)<sym> = t838;

    // 0x140df29ee: and ecx, r8d
    *(bytes<0>*)<sym> = t839;

    // 0x140df29f1: and r9d, r8d
    *(bytes<0>*)<sym> = t840;

    // 0x140df29fb: and r8d, 0x261
    *(bytes<0>*)<sym> = t841;

    // 0x140df2a04: cmp ecx, r9d
    *(bytes<0>*)<sym> = t842;

    // 0x140df2a0a: add r12d, esi
    *(bytes<0>*)<sym> = t843;

    // 0x140df2a0d: neg r12d
    *(bytes<0>*)<sym> = t844;

    // 0x140df2a12: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t845;

    // 0x140df2a1c: and ecx, esi
    *(bytes<0>*)<sym> = t846;

    // 0x140df2a1e: or ecx, eax
    *(bytes<0>*)<sym> = t847;

    // 0x140df2a20: add ecx, r8d
    *(bytes<0>*)<sym> = t848;

    // 0x140df2a23: cmp r9d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t849;

    // 0x140df2a40: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t850;
    *(uint8_t*)0x7fff001fee06 = t851;
    *(uint8_t*)0x7fff001fee05 = t852;
    *(uint8_t*)0x7fff001fee04 = t853;
    *(uint8_t*)0x7fff001fee03 = t854;
    *(uint8_t*)0x7fff001fee02 = t855;
    *(uint8_t*)0x7fff001fee01 = t856;
    *(uint64_t*)0x7fff001fee00 = v8579;

    // 0x140df2a4b: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t850;
    *(uint8_t*)0x7fff001fee46 = t851;
    *(uint8_t*)0x7fff001fee45 = t852;
    *(uint8_t*)0x7fff001fee44 = t853;
    *(uint8_t*)0x7fff001fee43 = t854;
    *(uint8_t*)0x7fff001fee42 = t855;
    *(uint8_t*)0x7fff001fee41 = t856;
    *(uint64_t*)0x7fff001fee40 = v8579;

    // 0x140df2a56: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t857;
    *(uint8_t*)0x7fff001fee4e = t858;
    *(uint8_t*)0x7fff001fee4d = t859;
    *(uint8_t*)0x7fff001fee4c = t860;
    *(uint8_t*)0x7fff001fee4b = t861;
    *(uint8_t*)0x7fff001fee4a = t862;
    *(uint8_t*)0x7fff001fee49 = t863;
    *(uint64_t*)0x7fff001fee48 = v8605;

    // 0x140df2a5f: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t864;
    *(uint8_t*)0x7fff001fee8e = t865;
    *(uint8_t*)0x7fff001fee8d = t866;
    *(uint8_t*)0x7fff001fee8c = t867;
    *(uint8_t*)0x7fff001fee8b = t868;
    *(uint8_t*)0x7fff001fee8a = t869;
    *(uint8_t*)0x7fff001fee89 = t870;
    *(uint64_t*)0x7fff001fee88 = v8618;

    // 0x140df2a68: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t871;
    *(uint8_t*)0x7fff001fee96 = t872;
    *(uint8_t*)0x7fff001fee95 = t873;
    *(uint8_t*)0x7fff001fee94 = t874;
    *(uint8_t*)0x7fff001fee93 = t875;
    *(uint8_t*)0x7fff001fee92 = t876;
    *(uint8_t*)0x7fff001fee91 = t877;
    *(uint64_t*)0x7fff001fee90 = v8631;

    // 0x140df2a71: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t878;
    *(uint8_t*)0x7fff001feece = t879;
    *(uint8_t*)0x7fff001feecd = t880;
    *(uint8_t*)0x7fff001feecc = t881;
    *(uint8_t*)0x7fff001feecb = t882;
    *(uint8_t*)0x7fff001feeca = t883;
    *(uint8_t*)0x7fff001feec9 = t884;
    *(uint64_t*)0x7fff001feec8 = v8644;

    // 0x140df2a79: mov qword ptr [r12 + 0xa8], r11
    *(uint64_t*)0x7fff001feee8 = v8029;

    // 0x140df2a81: mov qword ptr [r12 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v8157;

    // 0x140df2a9b: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t885;
    *(uint8_t*)0x7fff001fef3e = t886;
    *(uint8_t*)0x7fff001fef3d = t887;
    *(uint8_t*)0x7fff001fef3c = t888;
    *(uint8_t*)0x7fff001fef3b = t889;
    *(uint8_t*)0x7fff001fef3a = t890;
    *(uint8_t*)0x7fff001fef39 = t891;
    *(uint64_t*)0x7fff001fef38 = v8689;

    // 0x140df2aa3: sub esi, ecx
    *(bytes<0>*)<sym> = t892;

    // 0x140df2ab2: add esi, 0x930
    *(bytes<0>*)<sym> = t893;

    // 0x140df2ae2: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t894;
    *(uint8_t*)0x7fff001fef46 = t895;
    *(uint8_t*)0x7fff001fef45 = t896;
    *(uint8_t*)0x7fff001fef44 = t897;
    *(uint8_t*)0x7fff001fef43 = t898;
    *(uint8_t*)0x7fff001fef42 = t899;
    *(uint8_t*)0x7fff001fef41 = t900;
    *(uint64_t*)0x7fff001fef40 = v8788;

    // 0x140df2b02: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t901;
    *(uint8_t*)0x7fff001fef66 = t902;
    *(uint8_t*)0x7fff001fef65 = t903;
    *(uint8_t*)0x7fff001fef64 = t904;
    *(uint8_t*)0x7fff001fef63 = t905;
    *(uint8_t*)0x7fff001fef62 = t906;
    *(uint8_t*)0x7fff001fef61 = t907;
    *(uint64_t*)0x7fff001fef60 = v8823;

    // 0x140df2b22: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t908;
    *(uint8_t*)0x7fff001fef96 = t909;
    *(uint8_t*)0x7fff001fef95 = t910;
    *(uint8_t*)0x7fff001fef94 = t911;
    *(uint8_t*)0x7fff001fef93 = t912;
    *(uint8_t*)0x7fff001fef92 = t913;
    *(uint8_t*)0x7fff001fef91 = t914;
    *(uint64_t*)0x7fff001fef90 = v8858;

    // 0x140df2b42: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t915;
    *(uint8_t*)0x7fff001fef9e = t916;
    *(uint8_t*)0x7fff001fef9d = t917;
    *(uint8_t*)0x7fff001fef9c = t918;
    *(uint8_t*)0x7fff001fef9b = t919;
    *(uint8_t*)0x7fff001fef9a = t920;
    *(uint8_t*)0x7fff001fef99 = t921;
    *(uint64_t*)0x7fff001fef98 = v8893;

    // 0x140df2b85: movzx ecx, cl
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t923;

    // 0x140df2bc6: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v9038;

    // 0x140df2bce: mov qword ptr [r12 + 0x160], rcx
    *(uint64_t*)0x7fff001fefa0 = v9030;

    // 0x140df2c2b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t924;
    *(uint8_t*)0x7fff001fefb6 = t925;
    *(uint8_t*)0x7fff001fefb5 = t926;
    *(uint8_t*)0x7fff001fefb4 = t927;
    *(uint8_t*)0x7fff001fefb3 = t928;
    *(uint8_t*)0x7fff001fefb2 = t929;
    *(uint8_t*)0x7fff001fefb1 = t930;
    *(uint64_t*)0x7fff001fefb0 = v9157;

    // 0x140df2cf0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t931;
    *(uint8_t*)0x7fff001fefde = t932;
    *(uint8_t*)0x7fff001fefdd = t933;
    *(uint8_t*)0x7fff001fefdc = t934;
    *(uint8_t*)0x7fff001fefdb = t935;
    *(uint8_t*)0x7fff001fefda = t936;
    *(uint8_t*)0x7fff001fefd9 = t937;
    *(uint64_t*)0x7fff001fefd8 = v9388;

    // 0x140df2d13: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9418;

    // 0x140df2d4a: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9471;

    // 0x14046df72: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14046df76;

    // 0x1403f4b0e: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403f4b13;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t938;
    *(uint8_t*)0x7fff001fee3e = t939;
    *(uint8_t*)0x7fff001fee3d = t940;
    *(uint8_t*)0x7fff001fee3c = t941;
    *(uint8_t*)0x7fff001fee3b = t942;
    *(uint8_t*)0x7fff001fee3a = t943;
    *(uint8_t*)0x7fff001fee39 = t944;
    *(uint64_t*)0x7fff001fee38 = v9657;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t945;
    *(uint8_t*)0x7fff001fee66 = t946;
    *(uint8_t*)0x7fff001fee65 = t947;
    *(uint8_t*)0x7fff001fee64 = t948;
    *(uint8_t*)0x7fff001fee63 = t949;
    *(uint8_t*)0x7fff001fee62 = t950;
    *(uint8_t*)0x7fff001fee61 = t951;
    *(uint64_t*)0x7fff001fee60 = v9663;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t952;
    *(uint8_t*)0x7fff001fee7e = t953;
    *(uint8_t*)0x7fff001fee7d = t954;
    *(uint8_t*)0x7fff001fee7c = t955;
    *(uint8_t*)0x7fff001fee7b = t956;
    *(uint8_t*)0x7fff001fee7a = t957;
    *(uint8_t*)0x7fff001fee79 = t958;
    *(uint64_t*)0x7fff001fee78 = v9667;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t959;
    *(uint8_t*)0x7fff001fee86 = t960;
    *(uint8_t*)0x7fff001fee85 = t961;
    *(uint8_t*)0x7fff001fee84 = t962;
    *(uint8_t*)0x7fff001fee83 = t963;
    *(uint8_t*)0x7fff001fee82 = t964;
    *(uint8_t*)0x7fff001fee81 = t965;
    *(uint64_t*)0x7fff001fee80 = v9669;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t966;
    *(uint8_t*)0x7fff001feebe = t967;
    *(uint8_t*)0x7fff001feebd = t968;
    *(uint8_t*)0x7fff001feebc = t969;
    *(uint8_t*)0x7fff001feebb = t970;
    *(uint8_t*)0x7fff001feeba = t971;
    *(uint8_t*)0x7fff001feeb9 = t972;
    *(uint64_t*)0x7fff001feeb8 = v9677;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9689;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9943;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9957;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9991;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v10004;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t973;
    *(uint8_t*)0x7fff001fee1e = t974;
    *(uint8_t*)0x7fff001fee1d = t975;
    *(uint8_t*)0x7fff001fee1c = t976;
    *(uint8_t*)0x7fff001fee1b = t977;
    *(uint8_t*)0x7fff001fee1a = t978;
    *(uint8_t*)0x7fff001fee19 = t979;
    *(uint64_t*)0x7fff001fee18 = v9707;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v10066;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t980;
    *(uint8_t*)0x7fff001fef1e = t981;
    *(uint8_t*)0x7fff001fef1d = t982;
    *(uint8_t*)0x7fff001fef1c = t983;
    *(uint8_t*)0x7fff001fef1b = t984;
    *(uint8_t*)0x7fff001fef1a = t985;
    *(uint8_t*)0x7fff001fef19 = t986;
    *(uint64_t*)0x7fff001fef18 = v9687;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v10082;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t987;
    *(uint8_t*)0x7fff001fef2e = t988;
    *(uint8_t*)0x7fff001fef2d = t989;
    *(uint8_t*)0x7fff001fef2c = t990;
    *(uint8_t*)0x7fff001fef2b = t991;
    *(uint8_t*)0x7fff001fef2a = t992;
    *(uint8_t*)0x7fff001fef29 = t993;
    *(uint64_t*)0x7fff001fef28 = v9691;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t994;
    *(uint8_t*)0x7fff001fef36 = t995;
    *(uint8_t*)0x7fff001fef35 = t996;
    *(uint8_t*)0x7fff001fef34 = t997;
    *(uint8_t*)0x7fff001fef33 = t998;
    *(uint8_t*)0x7fff001fef32 = t999;
    *(uint8_t*)0x7fff001fef31 = t1000;
    *(uint64_t*)0x7fff001fef30 = v9693;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9695;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1001;
    *(uint8_t*)0x7fff001fef56 = t1002;
    *(uint8_t*)0x7fff001fef55 = t1003;
    *(uint8_t*)0x7fff001fef54 = t1004;
    *(uint8_t*)0x7fff001fef53 = t1005;
    *(uint8_t*)0x7fff001fef52 = t1006;
    *(uint8_t*)0x7fff001fef51 = t1007;
    *(uint64_t*)0x7fff001fef50 = v9699;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9701;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1008;
    *(uint8_t*)0x7fff001fef86 = t1009;
    *(uint8_t*)0x7fff001fef85 = t1010;
    *(uint8_t*)0x7fff001fef84 = t1011;
    *(uint8_t*)0x7fff001fef83 = t1012;
    *(uint8_t*)0x7fff001fef82 = t1013;
    *(uint8_t*)0x7fff001fef81 = t1014;
    *(uint64_t*)0x7fff001fef80 = v10079;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1015;
    *(uint8_t*)0x7fff001fef8e = t1016;
    *(uint8_t*)0x7fff001fef8d = t1017;
    *(uint8_t*)0x7fff001fef8c = t1018;
    *(uint8_t*)0x7fff001fef8b = t1019;
    *(uint8_t*)0x7fff001fef8a = t1020;
    *(uint8_t*)0x7fff001fef89 = t1021;
    *(uint64_t*)0x7fff001fef88 = v9709;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t1022;
    *(uint8_t*)0x7fff001fefa6 = t1023;
    *(uint8_t*)0x7fff001fefa5 = t1024;
    *(uint8_t*)0x7fff001fefa4 = t1025;
    *(uint8_t*)0x7fff001fefa3 = t1026;
    *(uint8_t*)0x7fff001fefa2 = t1027;
    *(uint8_t*)0x7fff001fefa1 = t1028;
    *(uint64_t*)0x7fff001fefa0 = v9713;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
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

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x140247335: mov qword ptr [r12 + 0x190], 0xffffffffffffff68
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff68;

    // 0x140247348: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10382;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10404;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1029;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v9770;
    *(uint8_t*)0x7fff001fedae = v9771;
    *(uint8_t*)0x7fff001fedad = v9772;
    *(uint8_t*)0x7fff001fedac = v9773;
    *(uint8_t*)0x7fff001fedab = v9774;
    *(uint8_t*)0x7fff001fedaa = v9775;
    *(uint8_t*)0x7fff001feda9 = v9776;
    *(uint8_t*)0x7fff001feda7 = v9751;
    *(uint8_t*)0x7fff001feda6 = v9752;
    *(uint8_t*)0x7fff001feda5 = v9753;
    *(uint8_t*)0x7fff001feda4 = v9754;
    *(uint8_t*)0x7fff001feda3 = v9755;
    *(uint8_t*)0x7fff001feda2 = v9756;
    *(uint8_t*)0x7fff001feda1 = v9757;
    *(uint128_t*)0x7fff001feda0 = v10437;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1030;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v9800;
    *(uint8_t*)0x7fff001fedce = v9801;
    *(uint8_t*)0x7fff001fedcd = v9802;
    *(uint8_t*)0x7fff001fedcc = v9803;
    *(uint8_t*)0x7fff001fedcb = v9804;
    *(uint8_t*)0x7fff001fedca = v9805;
    *(uint8_t*)0x7fff001fedc9 = v9806;
    *(uint8_t*)0x7fff001fedc7 = v9781;
    *(uint8_t*)0x7fff001fedc6 = v9782;
    *(uint8_t*)0x7fff001fedc5 = v9783;
    *(uint8_t*)0x7fff001fedc4 = v9784;
    *(uint8_t*)0x7fff001fedc3 = v9785;
    *(uint8_t*)0x7fff001fedc2 = v9786;
    *(uint8_t*)0x7fff001fedc1 = v9787;
    *(uint128_t*)0x7fff001fedc0 = v10514;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1031;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v9841;
    *(uint8_t*)0x7fff001fedee = v9842;
    *(uint8_t*)0x7fff001feded = v9843;
    *(uint8_t*)0x7fff001fedec = v9844;
    *(uint8_t*)0x7fff001fedeb = v9845;
    *(uint8_t*)0x7fff001fedea = v9846;
    *(uint8_t*)0x7fff001fede9 = v9847;
    *(uint8_t*)0x7fff001fede7 = v9830;
    *(uint8_t*)0x7fff001fede6 = v9831;
    *(uint8_t*)0x7fff001fede5 = v9832;
    *(uint8_t*)0x7fff001fede4 = v9833;
    *(uint8_t*)0x7fff001fede3 = v9834;
    *(uint8_t*)0x7fff001fede2 = v9835;
    *(uint8_t*)0x7fff001fede1 = v9836;
    *(uint128_t*)0x7fff001fede0 = v10591;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1032;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v9947;
    *(uint8_t*)0x7fff001fee2e = v9948;
    *(uint8_t*)0x7fff001fee2d = v9949;
    *(uint8_t*)0x7fff001fee2c = v9950;
    *(uint8_t*)0x7fff001fee2b = v9951;
    *(uint8_t*)0x7fff001fee2a = v9952;
    *(uint8_t*)0x7fff001fee29 = v9953;
    *(uint8_t*)0x7fff001fee27 = v9909;
    *(uint8_t*)0x7fff001fee26 = v9910;
    *(uint8_t*)0x7fff001fee25 = v9911;
    *(uint8_t*)0x7fff001fee24 = v9912;
    *(uint8_t*)0x7fff001fee23 = v9913;
    *(uint8_t*)0x7fff001fee22 = v9914;
    *(uint8_t*)0x7fff001fee21 = v9915;
    *(uint128_t*)0x7fff001fee20 = v10744;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1033;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v10137;
    *(uint8_t*)0x7fff001fee8e = v10138;
    *(uint8_t*)0x7fff001fee8d = v10139;
    *(uint8_t*)0x7fff001fee8c = v10140;
    *(uint8_t*)0x7fff001fee8b = v10141;
    *(uint8_t*)0x7fff001fee8a = v10142;
    *(uint8_t*)0x7fff001fee89 = v10143;
    *(uint8_t*)0x7fff001fee87 = v10126;
    *(uint8_t*)0x7fff001fee86 = v10127;
    *(uint8_t*)0x7fff001fee85 = v10128;
    *(uint8_t*)0x7fff001fee84 = v10129;
    *(uint8_t*)0x7fff001fee83 = v10130;
    *(uint8_t*)0x7fff001fee82 = v10131;
    *(uint8_t*)0x7fff001fee81 = v10132;
    *(uint128_t*)0x7fff001fee80 = v10973;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1034;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v10159;
    *(uint8_t*)0x7fff001fee9e = v10160;
    *(uint8_t*)0x7fff001fee9d = v10161;
    *(uint8_t*)0x7fff001fee9c = v10162;
    *(uint8_t*)0x7fff001fee9b = v10163;
    *(uint8_t*)0x7fff001fee9a = v10164;
    *(uint8_t*)0x7fff001fee99 = v10165;
    *(uint8_t*)0x7fff001fee97 = v10148;
    *(uint8_t*)0x7fff001fee96 = v10149;
    *(uint8_t*)0x7fff001fee95 = v10150;
    *(uint8_t*)0x7fff001fee94 = v10151;
    *(uint8_t*)0x7fff001fee93 = v10152;
    *(uint8_t*)0x7fff001fee92 = v10153;
    *(uint8_t*)0x7fff001fee91 = v10154;
    *(uint128_t*)0x7fff001fee90 = v11012;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1035;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v10200;
    *(uint8_t*)0x7fff001feebe = v10201;
    *(uint8_t*)0x7fff001feebd = v10202;
    *(uint8_t*)0x7fff001feebc = v10203;
    *(uint8_t*)0x7fff001feebb = v10204;
    *(uint8_t*)0x7fff001feeba = v10205;
    *(uint8_t*)0x7fff001feeb9 = v10206;
    *(uint8_t*)0x7fff001feeb7 = v10181;
    *(uint8_t*)0x7fff001feeb6 = v10182;
    *(uint8_t*)0x7fff001feeb5 = v10183;
    *(uint8_t*)0x7fff001feeb4 = v10184;
    *(uint8_t*)0x7fff001feeb3 = v10185;
    *(uint8_t*)0x7fff001feeb2 = v10186;
    *(uint8_t*)0x7fff001feeb1 = v10187;
    *(uint128_t*)0x7fff001feeb0 = v11089;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1036;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v10260;
    *(uint8_t*)0x7fff001feeee = v10261;
    *(uint8_t*)0x7fff001feeed = v10262;
    *(uint8_t*)0x7fff001feeec = v10263;
    *(uint8_t*)0x7fff001feeeb = v10264;
    *(uint8_t*)0x7fff001feeea = v10265;
    *(uint8_t*)0x7fff001feee9 = v10266;
    *(uint8_t*)0x7fff001feee7 = v10241;
    *(uint8_t*)0x7fff001feee6 = v10242;
    *(uint8_t*)0x7fff001feee5 = v10243;
    *(uint8_t*)0x7fff001feee4 = v10244;
    *(uint8_t*)0x7fff001feee3 = v10245;
    *(uint8_t*)0x7fff001feee2 = v10246;
    *(uint8_t*)0x7fff001feee1 = v10247;
    *(uint128_t*)0x7fff001feee0 = v11204;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1037;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v10290;
    *(uint8_t*)0x7fff001feefe = v10291;
    *(uint8_t*)0x7fff001feefd = v10292;
    *(uint8_t*)0x7fff001feefc = v10293;
    *(uint8_t*)0x7fff001feefb = v10294;
    *(uint8_t*)0x7fff001feefa = v10295;
    *(uint8_t*)0x7fff001feef9 = v10296;
    *(uint8_t*)0x7fff001feef7 = v10271;
    *(uint8_t*)0x7fff001feef6 = v10272;
    *(uint8_t*)0x7fff001feef5 = v10273;
    *(uint8_t*)0x7fff001feef4 = v10274;
    *(uint8_t*)0x7fff001feef3 = v10275;
    *(uint8_t*)0x7fff001feef2 = v10276;
    *(uint8_t*)0x7fff001feef1 = v10277;
    *(uint128_t*)0x7fff001feef0 = v11243;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1038;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v10301;
    *(uint8_t*)0x7fff001fef0e = v10302;
    *(uint8_t*)0x7fff001fef0d = v10303;
    *(uint8_t*)0x7fff001fef0c = v10304;
    *(uint8_t*)0x7fff001fef0b = v10305;
    *(uint8_t*)0x7fff001fef0a = v10306;
    *(uint8_t*)0x7fff001fef09 = v10307;
    *(uint8_t*)0x7fff001fef07 = v10282;
    *(uint8_t*)0x7fff001fef06 = v10283;
    *(uint8_t*)0x7fff001fef05 = v10284;
    *(uint8_t*)0x7fff001fef04 = v10285;
    *(uint8_t*)0x7fff001fef03 = v10286;
    *(uint8_t*)0x7fff001fef02 = v10287;
    *(uint8_t*)0x7fff001fef01 = v10288;
    *(uint128_t*)0x7fff001fef00 = v11282;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d23a0: mov qword ptr [rdi - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t1039;
    *(uint8_t*)0x7fff001feff6 = t1040;
    *(uint8_t*)0x7fff001feff5 = t1041;
    *(uint8_t*)0x7fff001feff4 = t1042;
    *(uint8_t*)0x7fff001feff3 = t1043;
    *(uint8_t*)0x7fff001feff2 = t1044;
    *(uint8_t*)0x7fff001feff1 = t1045;
    *(uint64_t*)0x7fff001feff0 = v11418;

    // 0x1428d23a4: mov qword ptr [rdi - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t1046;
    *(uint8_t*)0x7fff001fefee = t1047;
    *(uint8_t*)0x7fff001fefed = t1048;
    *(uint8_t*)0x7fff001fefec = t1049;
    *(uint8_t*)0x7fff001fefeb = t1050;
    *(uint8_t*)0x7fff001fefea = t1051;
    *(uint8_t*)0x7fff001fefe9 = t1052;
    *(uint64_t*)0x7fff001fefe8 = v11420;

    // 0x1428d23a8: mov qword ptr [rdi - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t1053;
    *(uint8_t*)0x7fff001fefe6 = t1054;
    *(uint8_t*)0x7fff001fefe5 = t1055;
    *(uint8_t*)0x7fff001fefe4 = t1056;
    *(uint8_t*)0x7fff001fefe3 = t1057;
    *(uint8_t*)0x7fff001fefe2 = t1058;
    *(uint8_t*)0x7fff001fefe1 = t1059;
    *(uint64_t*)0x7fff001fefe0 = v11428;

    // 0x1428d23ac: mov qword ptr [rdi - 0x20], r8
    *(uint8_t*)0x7fff001fefdf = t1060;
    *(uint8_t*)0x7fff001fefde = t1061;
    *(uint8_t*)0x7fff001fefdd = t1062;
    *(uint8_t*)0x7fff001fefdc = t1063;
    *(uint8_t*)0x7fff001fefdb = t1064;
    *(uint8_t*)0x7fff001fefda = t1065;
    *(uint8_t*)0x7fff001fefd9 = t1066;
    *(uint64_t*)0x7fff001fefd8 = v11426;

    // 0x1428d23b4: mov qword ptr [rdi - 0x28], 0xeac7072
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0x70;
    *(uint64_t*)0x7fff001fefd0 = 0xeac7072;

    // 0x1428d23bc: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v11476;

    // 0x1428d23ca: mov qword ptr [rdi - 0x70], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0xb;
    *(uint8_t*)0x7fff001fef89 = 0x3;
    *(uint64_t*)0x7fff001fef88 = v11500;

    // 0x1428d23ce: mov dword ptr [rdi - 0x58], 0x240
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x2;
    *(uint32_t*)0x7fff001fefa0 = 0x240;

    // 0x1428d23d5: mov dword ptr [rdi - 0x60], 1
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint32_t*)0x7fff001fef98 = 0x1;

    // 0x1428d23dc: mov dword ptr [rdi - 0x68], 0x802
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x8;
    *(uint32_t*)0x7fff001fef90 = 0x802;

    // 0x1428d23e3: mov dword ptr [rdi - 0x78], 0x8300
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x83;
    *(uint32_t*)0x7fff001fef80 = 0x8300;

    // 0x1428d23f1: mov qword ptr [rdi - 0x90], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0xb;
    *(uint8_t*)0x7fff001fef69 = 0x4;
    *(uint64_t*)0x7fff001fef68 = v11541;

    // 0x1428d2405: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001feda7 = t1067;
    *(uint8_t*)0x7fff001feda6 = t1068;
    *(uint8_t*)0x7fff001feda5 = t1069;
    *(uint8_t*)0x7fff001feda4 = t1070;
    *(uint8_t*)0x7fff001feda3 = t1071;
    *(uint8_t*)0x7fff001feda2 = t1072;
    *(uint8_t*)0x7fff001feda1 = t1073;
    *(uint64_t*)0x7fff001feda0 = v11556;

    // 0x1428d2409: mov qword ptr [r12 + 0x28], 0x6eb818ca
    *(uint64_t*)0x7fff001fedc8 = 0x6eb818ca;

    // 0x1428d2412: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001fee27 = t1074;
    *(uint8_t*)0x7fff001fee26 = t1075;
    *(uint8_t*)0x7fff001fee25 = t1076;
    *(uint8_t*)0x7fff001fee24 = t1077;
    *(uint8_t*)0x7fff001fee23 = t1078;
    *(uint8_t*)0x7fff001fee22 = t1079;
    *(uint8_t*)0x7fff001fee21 = t1080;
    *(uint64_t*)0x7fff001fee20 = v11430;

    // 0x1428d2426: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee88 = v11500;

    // 0x1428d242e: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001feef7 = t1081;
    *(uint8_t*)0x7fff001feef6 = t1082;
    *(uint8_t*)0x7fff001feef5 = t1083;
    *(uint8_t*)0x7fff001feef4 = t1084;
    *(uint8_t*)0x7fff001feef3 = t1085;
    *(uint8_t*)0x7fff001feef2 = t1086;
    *(uint8_t*)0x7fff001feef1 = t1087;
    *(uint64_t*)0x7fff001feef0 = v11416;

    // 0x1428d2441: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef0f = t1088;
    *(uint8_t*)0x7fff001fef0e = t1089;
    *(uint8_t*)0x7fff001fef0d = t1090;
    *(uint8_t*)0x7fff001fef0c = t1091;
    *(uint8_t*)0x7fff001fef0b = t1092;
    *(uint8_t*)0x7fff001fef0a = t1093;
    *(uint8_t*)0x7fff001fef09 = t1094;
    *(uint64_t*)0x7fff001fef08 = v11636;

    // 0x14048a8db: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x48;
    *(uint8_t*)0x7fff001fef59 = 0xa8;
    *(uint64_t*)0x7fff001fef58 = 0x14048a8df;

    // 0x14049b2f5: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed90 = 0x14049b2fa;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed9f = t1095;
    *(uint8_t*)0x7fff001fed9e = t1096;
    *(uint8_t*)0x7fff001fed9d = t1097;
    *(uint8_t*)0x7fff001fed9c = t1098;
    *(uint8_t*)0x7fff001fed9b = t1099;
    *(uint8_t*)0x7fff001fed9a = t1100;
    *(uint8_t*)0x7fff001fed99 = t1101;
    *(uint64_t*)0x7fff001fed98 = v11677;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fedc0 = v11683;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001feddf = t1102;
    *(uint8_t*)0x7fff001fedde = t1103;
    *(uint8_t*)0x7fff001feddd = t1104;
    *(uint8_t*)0x7fff001feddc = t1105;
    *(uint8_t*)0x7fff001feddb = t1106;
    *(uint8_t*)0x7fff001fedda = t1107;
    *(uint8_t*)0x7fff001fedd9 = t1108;
    *(uint64_t*)0x7fff001fedd8 = v11687;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t1109;
    *(uint8_t*)0x7fff001fede6 = t1110;
    *(uint8_t*)0x7fff001fede5 = t1111;
    *(uint8_t*)0x7fff001fede4 = t1112;
    *(uint8_t*)0x7fff001fede3 = t1113;
    *(uint8_t*)0x7fff001fede2 = t1114;
    *(uint8_t*)0x7fff001fede1 = t1115;
    *(uint64_t*)0x7fff001fede0 = v11689;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee1f = t1116;
    *(uint8_t*)0x7fff001fee1e = t1117;
    *(uint8_t*)0x7fff001fee1d = t1118;
    *(uint8_t*)0x7fff001fee1c = t1119;
    *(uint8_t*)0x7fff001fee1b = t1120;
    *(uint8_t*)0x7fff001fee1a = t1121;
    *(uint8_t*)0x7fff001fee19 = t1122;
    *(uint64_t*)0x7fff001fee18 = v11697;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed88 = v11709;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee20 = v11963;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed88 = v11977;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee38 = v12011;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed88 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed80 = v12024;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed7f = t1123;
    *(uint8_t*)0x7fff001fed7e = t1124;
    *(uint8_t*)0x7fff001fed7d = t1125;
    *(uint8_t*)0x7fff001fed7c = t1126;
    *(uint8_t*)0x7fff001fed7b = t1127;
    *(uint8_t*)0x7fff001fed7a = t1128;
    *(uint8_t*)0x7fff001fed79 = t1129;
    *(uint64_t*)0x7fff001fed78 = v11727;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee50 = v12086;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fee78 = v11707;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee80 = v12102;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee8f = t1130;
    *(uint8_t*)0x7fff001fee8e = t1131;
    *(uint8_t*)0x7fff001fee8d = t1132;
    *(uint8_t*)0x7fff001fee8c = t1133;
    *(uint8_t*)0x7fff001fee8b = t1134;
    *(uint8_t*)0x7fff001fee8a = t1135;
    *(uint8_t*)0x7fff001fee89 = t1136;
    *(uint64_t*)0x7fff001fee88 = v11711;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee97 = t1137;
    *(uint8_t*)0x7fff001fee96 = t1138;
    *(uint8_t*)0x7fff001fee95 = t1139;
    *(uint8_t*)0x7fff001fee94 = t1140;
    *(uint8_t*)0x7fff001fee93 = t1141;
    *(uint8_t*)0x7fff001fee92 = t1142;
    *(uint8_t*)0x7fff001fee91 = t1143;
    *(uint64_t*)0x7fff001fee90 = v11713;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee98 = v11715;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feeb7 = t1144;
    *(uint8_t*)0x7fff001feeb6 = t1145;
    *(uint8_t*)0x7fff001feeb5 = t1146;
    *(uint8_t*)0x7fff001feeb4 = t1147;
    *(uint8_t*)0x7fff001feeb3 = t1148;
    *(uint8_t*)0x7fff001feeb2 = t1149;
    *(uint8_t*)0x7fff001feeb1 = t1150;
    *(uint64_t*)0x7fff001feeb0 = v11719;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feeb8 = v11721;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feee7 = t1151;
    *(uint8_t*)0x7fff001feee6 = t1152;
    *(uint8_t*)0x7fff001feee5 = t1153;
    *(uint8_t*)0x7fff001feee4 = t1154;
    *(uint8_t*)0x7fff001feee3 = t1155;
    *(uint8_t*)0x7fff001feee2 = t1156;
    *(uint8_t*)0x7fff001feee1 = t1157;
    *(uint64_t*)0x7fff001feee0 = v12099;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feeef = t1158;
    *(uint8_t*)0x7fff001feeee = t1159;
    *(uint8_t*)0x7fff001feeed = t1160;
    *(uint8_t*)0x7fff001feeec = t1161;
    *(uint8_t*)0x7fff001feeeb = t1162;
    *(uint8_t*)0x7fff001feeea = t1163;
    *(uint8_t*)0x7fff001feee9 = t1164;
    *(uint64_t*)0x7fff001feee8 = v11729;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef07 = t1165;
    *(uint8_t*)0x7fff001fef06 = t1166;
    *(uint8_t*)0x7fff001fef05 = t1167;
    *(uint8_t*)0x7fff001fef04 = t1168;
    *(uint8_t*)0x7fff001fef03 = t1169;
    *(uint8_t*)0x7fff001fef02 = t1170;
    *(uint8_t*)0x7fff001fef01 = t1171;
    *(uint64_t*)0x7fff001fef00 = v11733;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x142b78022: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef2f = 0xff;
    *(uint8_t*)0x7fff001fef2e = 0xff;
    *(uint8_t*)0x7fff001fef2d = 0xff;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0xff;
    *(uint8_t*)0x7fff001fef2a = 0xff;
    *(uint8_t*)0x7fff001fef29 = 0xff;
    *(uint64_t*)0x7fff001fef28 = 0xffffffffffffff98;

    // 0x142b78035: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef30 = v12402;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12424;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1172;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v11790;
    *(uint8_t*)0x7fff001fed3e = v11791;
    *(uint8_t*)0x7fff001fed3d = v11792;
    *(uint8_t*)0x7fff001fed3c = v11793;
    *(uint8_t*)0x7fff001fed3b = v11794;
    *(uint8_t*)0x7fff001fed3a = v11795;
    *(uint8_t*)0x7fff001fed39 = v11796;
    *(uint8_t*)0x7fff001fed37 = v11771;
    *(uint8_t*)0x7fff001fed36 = v11772;
    *(uint8_t*)0x7fff001fed35 = v11773;
    *(uint8_t*)0x7fff001fed34 = v11774;
    *(uint8_t*)0x7fff001fed33 = v11775;
    *(uint8_t*)0x7fff001fed32 = v11776;
    *(uint8_t*)0x7fff001fed31 = v11777;
    *(uint128_t*)0x7fff001fed30 = v12457;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x6e;
    *(uint8_t*)0x7fff001fed5a = 0xb8;
    *(uint8_t*)0x7fff001fed59 = 0x18;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x6eb818ca0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1173;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v11861;
    *(uint8_t*)0x7fff001fed7e = v11862;
    *(uint8_t*)0x7fff001fed7d = v11863;
    *(uint8_t*)0x7fff001fed7c = v11864;
    *(uint8_t*)0x7fff001fed7b = v11865;
    *(uint8_t*)0x7fff001fed7a = v11866;
    *(uint8_t*)0x7fff001fed79 = v11867;
    *(uint8_t*)0x7fff001fed77 = v11850;
    *(uint8_t*)0x7fff001fed76 = v11851;
    *(uint8_t*)0x7fff001fed75 = v11852;
    *(uint8_t*)0x7fff001fed74 = v11853;
    *(uint8_t*)0x7fff001fed73 = v11854;
    *(uint8_t*)0x7fff001fed72 = v11855;
    *(uint8_t*)0x7fff001fed71 = v11856;
    *(uint128_t*)0x7fff001fed70 = v12610;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1174;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v11967;
    *(uint8_t*)0x7fff001fedbe = v11968;
    *(uint8_t*)0x7fff001fedbd = v11969;
    *(uint8_t*)0x7fff001fedbc = v11970;
    *(uint8_t*)0x7fff001fedbb = v11971;
    *(uint8_t*)0x7fff001fedba = v11972;
    *(uint8_t*)0x7fff001fedb9 = v11973;
    *(uint8_t*)0x7fff001fedb7 = v11929;
    *(uint8_t*)0x7fff001fedb6 = v11930;
    *(uint8_t*)0x7fff001fedb5 = v11931;
    *(uint8_t*)0x7fff001fedb4 = v11932;
    *(uint8_t*)0x7fff001fedb3 = v11933;
    *(uint8_t*)0x7fff001fedb2 = v11934;
    *(uint8_t*)0x7fff001fedb1 = v11935;
    *(uint128_t*)0x7fff001fedb0 = v12763;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xef;
    *(uint128_t*)0x7fff001fedd0 = 0x7fff001fef58;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x21;
    *(uint128_t*)0x7fff001fee10 = 0x1400b03b80000000000002110;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1175;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v12179;
    *(uint8_t*)0x7fff001fee2e = v12180;
    *(uint8_t*)0x7fff001fee2d = v12181;
    *(uint8_t*)0x7fff001fee2c = v12182;
    *(uint8_t*)0x7fff001fee2b = v12183;
    *(uint8_t*)0x7fff001fee2a = v12184;
    *(uint8_t*)0x7fff001fee29 = v12185;
    *(uint8_t*)0x7fff001fee27 = v12168;
    *(uint8_t*)0x7fff001fee26 = v12169;
    *(uint8_t*)0x7fff001fee25 = v12170;
    *(uint8_t*)0x7fff001fee24 = v12171;
    *(uint8_t*)0x7fff001fee23 = v12172;
    *(uint8_t*)0x7fff001fee22 = v12173;
    *(uint8_t*)0x7fff001fee21 = v12174;
    *(uint128_t*)0x7fff001fee20 = v13030;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1176;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v12220;
    *(uint8_t*)0x7fff001fee4e = v12221;
    *(uint8_t*)0x7fff001fee4d = v12222;
    *(uint8_t*)0x7fff001fee4c = v12223;
    *(uint8_t*)0x7fff001fee4b = v12224;
    *(uint8_t*)0x7fff001fee4a = v12225;
    *(uint8_t*)0x7fff001fee49 = v12226;
    *(uint8_t*)0x7fff001fee47 = v12201;
    *(uint8_t*)0x7fff001fee46 = v12202;
    *(uint8_t*)0x7fff001fee45 = v12203;
    *(uint8_t*)0x7fff001fee44 = v12204;
    *(uint8_t*)0x7fff001fee43 = v12205;
    *(uint8_t*)0x7fff001fee42 = v12206;
    *(uint8_t*)0x7fff001fee41 = v12207;
    *(uint128_t*)0x7fff001fee40 = v13107;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1177;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v12280;
    *(uint8_t*)0x7fff001fee7e = v12281;
    *(uint8_t*)0x7fff001fee7d = v12282;
    *(uint8_t*)0x7fff001fee7c = v12283;
    *(uint8_t*)0x7fff001fee7b = v12284;
    *(uint8_t*)0x7fff001fee7a = v12285;
    *(uint8_t*)0x7fff001fee79 = v12286;
    *(uint8_t*)0x7fff001fee77 = v12261;
    *(uint8_t*)0x7fff001fee76 = v12262;
    *(uint8_t*)0x7fff001fee75 = v12263;
    *(uint8_t*)0x7fff001fee74 = v12264;
    *(uint8_t*)0x7fff001fee73 = v12265;
    *(uint8_t*)0x7fff001fee72 = v12266;
    *(uint8_t*)0x7fff001fee71 = v12267;
    *(uint128_t*)0x7fff001fee70 = v13222;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1178;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v12310;
    *(uint8_t*)0x7fff001fee8e = v12311;
    *(uint8_t*)0x7fff001fee8d = v12312;
    *(uint8_t*)0x7fff001fee8c = v12313;
    *(uint8_t*)0x7fff001fee8b = v12314;
    *(uint8_t*)0x7fff001fee8a = v12315;
    *(uint8_t*)0x7fff001fee89 = v12316;
    *(uint8_t*)0x7fff001fee87 = v12291;
    *(uint8_t*)0x7fff001fee86 = v12292;
    *(uint8_t*)0x7fff001fee85 = v12293;
    *(uint8_t*)0x7fff001fee84 = v12294;
    *(uint8_t*)0x7fff001fee83 = v12295;
    *(uint8_t*)0x7fff001fee82 = v12296;
    *(uint8_t*)0x7fff001fee81 = v12297;
    *(uint128_t*)0x7fff001fee80 = v13261;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1179;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v12321;
    *(uint8_t*)0x7fff001fee9e = v12322;
    *(uint8_t*)0x7fff001fee9d = v12323;
    *(uint8_t*)0x7fff001fee9c = v12324;
    *(uint8_t*)0x7fff001fee9b = v12325;
    *(uint8_t*)0x7fff001fee9a = v12326;
    *(uint8_t*)0x7fff001fee99 = v12327;
    *(uint8_t*)0x7fff001fee97 = v12302;
    *(uint8_t*)0x7fff001fee96 = v12303;
    *(uint8_t*)0x7fff001fee95 = v12304;
    *(uint8_t*)0x7fff001fee94 = v12305;
    *(uint8_t*)0x7fff001fee93 = v12306;
    *(uint8_t*)0x7fff001fee92 = v12307;
    *(uint8_t*)0x7fff001fee91 = v12308;
    *(uint128_t*)0x7fff001fee90 = v13300;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f281fc: mov r11d, dword ptr [r12 + 0x168]
    *(bytes<0>*)<sym> = t1180;

    // 0x140f28215: mov qword ptr [rdi - 8], rdx
    *(uint8_t*)0x7fff001fef57 = t1181;
    *(uint8_t*)0x7fff001fef56 = t1182;
    *(uint8_t*)0x7fff001fef55 = t1183;
    *(uint8_t*)0x7fff001fef54 = t1184;
    *(uint8_t*)0x7fff001fef53 = t1185;
    *(uint8_t*)0x7fff001fef52 = t1186;
    *(uint8_t*)0x7fff001fef51 = t1187;
    *(uint64_t*)0x7fff001fef50 = v13436;

    // 0x140f28219: mov qword ptr [rdi - 0x10], rsi
    *(uint8_t*)0x7fff001fef4f = t1188;
    *(uint8_t*)0x7fff001fef4e = t1189;
    *(uint8_t*)0x7fff001fef4d = t1190;
    *(uint8_t*)0x7fff001fef4c = t1191;
    *(uint8_t*)0x7fff001fef4b = t1192;
    *(uint8_t*)0x7fff001fef4a = t1193;
    *(uint8_t*)0x7fff001fef49 = t1194;
    *(uint64_t*)0x7fff001fef48 = v13438;

    // 0x140f2821d: mov qword ptr [rdi - 0x18], r10
    *(uint8_t*)0x7fff001fef47 = t1195;
    *(uint8_t*)0x7fff001fef46 = t1196;
    *(uint8_t*)0x7fff001fef45 = t1197;
    *(uint8_t*)0x7fff001fef44 = t1198;
    *(uint8_t*)0x7fff001fef43 = t1199;
    *(uint8_t*)0x7fff001fef42 = t1200;
    *(uint8_t*)0x7fff001fef41 = t1201;
    *(uint64_t*)0x7fff001fef40 = v13448;

    // 0x140f28221: mov qword ptr [rdi - 0x20], r9
    *(uint8_t*)0x7fff001fef3f = t1202;
    *(uint8_t*)0x7fff001fef3e = t1203;
    *(uint8_t*)0x7fff001fef3d = t1204;
    *(uint8_t*)0x7fff001fef3c = t1205;
    *(uint8_t*)0x7fff001fef3b = t1206;
    *(uint8_t*)0x7fff001fef3a = t1207;
    *(uint8_t*)0x7fff001fef39 = t1208;
    *(uint64_t*)0x7fff001fef38 = v13446;

    // 0x140f28229: mov qword ptr [rdi - 0x28], 0xeacfba5
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xfb;
    *(uint64_t*)0x7fff001fef30 = 0xeacfba5;

    // 0x140f28231: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v13508;

    // 0x140f2823f: mov qword ptr [rdi - 0x60], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x1b;
    *(uint8_t*)0x7fff001feef9 = 0x8;
    *(uint64_t*)0x7fff001feef8 = v13532;

    // 0x140f28243: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fed37 = t1209;
    *(uint8_t*)0x7fff001fed36 = t1210;
    *(uint8_t*)0x7fff001fed35 = t1211;
    *(uint8_t*)0x7fff001fed34 = t1212;
    *(uint8_t*)0x7fff001fed33 = t1213;
    *(uint8_t*)0x7fff001fed32 = t1214;
    *(uint8_t*)0x7fff001fed31 = t1215;
    *(uint64_t*)0x7fff001fed30 = v13457;

    // 0x140f28247: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x21;
    *(uint64_t*)0x7fff001fedb0 = v13444;

    // 0x140f2824f: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fee1f = 0x21;
    *(uint8_t*)0x7fff001fee1e = 0xd4;
    *(uint8_t*)0x7fff001fee1d = 0x93;
    *(uint8_t*)0x7fff001fee1c = 0xba;
    *(uint8_t*)0x7fff001fee1b = 0x5;
    *(uint8_t*)0x7fff001fee1a = 0x91;
    *(uint8_t*)0x7fff001fee19 = 0xde;
    *(uint64_t*)0x7fff001fee18 = v13453;

    // 0x140f28257: mov qword ptr [r12 + 0x148], r11
    *(uint8_t*)0x7fff001fee7f = t1216;
    *(uint8_t*)0x7fff001fee7e = t1217;
    *(uint8_t*)0x7fff001fee7d = t1218;
    *(uint8_t*)0x7fff001fee7c = t1219;
    *(uint8_t*)0x7fff001fee7b = t1169;
    *(uint8_t*)0x7fff001fee7a = t1170;
    *(uint8_t*)0x7fff001fee79 = t1171;
    *(uint64_t*)0x7fff001fee78 = v13451;

    // 0x140f2825f: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x6e;
    *(uint8_t*)0x7fff001fee82 = 0xb8;
    *(uint8_t*)0x7fff001fee81 = 0x18;
    *(uint64_t*)0x7fff001fee80 = v13434;

    // 0x140f28267: mov qword ptr [r12 + 0x168], 0x68
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = 0x68;

    // 0x1403ca85b: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x3c;
    *(uint8_t*)0x7fff001fed29 = 0xa8;
    *(uint64_t*)0x7fff001fed28 = 0x1403ca860;

    // 0x1403ca868: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0x3c;
    *(uint8_t*)0x7fff001feee9 = 0xa8;
    *(uint64_t*)0x7fff001feee8 = 0x1403ca86c;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x21;
    *(uint64_t*)0x7fff001feee0 = v13654;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x6e;
    *(uint8_t*)0x7fff001feeda = 0xb8;
    *(uint8_t*)0x7fff001feed9 = 0x18;
    *(uint64_t*)0x7fff001feed8 = v13686;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001feed7 = t1220;
    *(uint8_t*)0x7fff001feed6 = t1221;
    *(uint8_t*)0x7fff001feed5 = t1222;
    *(uint8_t*)0x7fff001feed4 = t1223;
    *(uint8_t*)0x7fff001feed3 = t1169;
    *(uint8_t*)0x7fff001feed2 = t1170;
    *(uint8_t*)0x7fff001feed1 = t1171;
    *(uint64_t*)0x7fff001feed0 = v13684;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x1b;
    *(uint8_t*)0x7fff001feea9 = 0x9;
    *(uint64_t*)0x7fff001feea8 = 0x1401b090d;

    // 0xb86a5ffbd15cc696: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1224;
    *(uint8_t*)0xd705e45cd4b0149c = t1224;

    // 0xb86a5ffbd15cc698: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1225;
    *(uint8_t*)0xd705e45cd4b0149c = t1225;

    // 0xb86a5ffbd15cc69a: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1226;
    *(uint8_t*)0xd705e45cd4b0149c = t1226;

    // 0xb86a5ffbd15cc69c: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1227;
    *(uint8_t*)0xd705e45cd4b0149c = t1227;

    // 0xb86a5ffbd15cc69e: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1228;
    *(uint8_t*)0xd705e45cd4b0149c = t1228;

    // 0xb86a5ffbd15cc6a0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1229;
    *(uint8_t*)0xd705e45cd4b0149c = t1229;

    // 0xb86a5ffbd15cc6a2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1230;
    *(uint8_t*)0xd705e45cd4b0149c = t1230;

    // 0xb86a5ffbd15cc6a4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1231;
    *(uint8_t*)0xd705e45cd4b0149c = t1231;

    // 0xb86a5ffbd15cc6a6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1232;
    *(uint8_t*)0xd705e45cd4b0149c = t1232;

    // 0xb86a5ffbd15cc6a8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1233;
    *(uint8_t*)0xd705e45cd4b0149c = t1233;

    // 0xb86a5ffbd15cc6aa: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1234;
    *(uint8_t*)0xd705e45cd4b0149c = t1234;

    // 0xb86a5ffbd15cc6ac: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1235;
    *(uint8_t*)0xd705e45cd4b0149c = t1235;

    // 0xb86a5ffbd15cc6ae: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1236;
    *(uint8_t*)0xd705e45cd4b0149c = t1236;

    // 0xb86a5ffbd15cc6b0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1237;
    *(uint8_t*)0xd705e45cd4b0149c = t1237;

    // 0xb86a5ffbd15cc6b2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1238;
    *(uint8_t*)0xd705e45cd4b0149c = t1238;

    // 0xb86a5ffbd15cc6b4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1239;
    *(uint8_t*)0xd705e45cd4b0149c = t1239;

    // 0xb86a5ffbd15cc6b6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1240;
    *(uint8_t*)0xd705e45cd4b0149c = t1240;

    // 0xb86a5ffbd15cc6b8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1241;
    *(uint8_t*)0xd705e45cd4b0149c = t1241;

    // 0xb86a5ffbd15cc6ba: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1242;
    *(uint8_t*)0xd705e45cd4b0149c = t1242;

    // 0xb86a5ffbd15cc6bc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1243;
    *(uint8_t*)0xd705e45cd4b0149c = t1243;

    // 0xb86a5ffbd15cc6be: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1244;
    *(uint8_t*)0xd705e45cd4b0149c = t1244;

    // 0xb86a5ffbd15cc6c0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1245;
    *(uint8_t*)0xd705e45cd4b0149c = t1245;

    // 0xb86a5ffbd15cc6c2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1246;
    *(uint8_t*)0xd705e45cd4b0149c = t1246;

    // 0xb86a5ffbd15cc6c4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1247;
    *(uint8_t*)0xd705e45cd4b0149c = t1247;

    // 0xb86a5ffbd15cc6c6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1248;
    *(uint8_t*)0xd705e45cd4b0149c = t1248;

    // 0xb86a5ffbd15cc6c8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1249;
    *(uint8_t*)0xd705e45cd4b0149c = t1249;

    // 0xb86a5ffbd15cc6ca: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1250;
    *(uint8_t*)0xd705e45cd4b0149c = t1250;

    // 0xb86a5ffbd15cc6cc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1251;
    *(uint8_t*)0xd705e45cd4b0149c = t1251;

    // 0xb86a5ffbd15cc6ce: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1252;
    *(uint8_t*)0xd705e45cd4b0149c = t1252;

    // 0xb86a5ffbd15cc6d0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1253;
    *(uint8_t*)0xd705e45cd4b0149c = t1253;

    // 0xb86a5ffbd15cc6d2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1254;
    *(uint8_t*)0xd705e45cd4b0149c = t1254;

    // 0xb86a5ffbd15cc6d4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1255;
    *(uint8_t*)0xd705e45cd4b0149c = t1255;

    // 0xb86a5ffbd15cc6d6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1256;
    *(uint8_t*)0xd705e45cd4b0149c = t1256;

    // 0xb86a5ffbd15cc6d8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1257;
    *(uint8_t*)0xd705e45cd4b0149c = t1257;

    // 0xb86a5ffbd15cc6da: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1258;
    *(uint8_t*)0xd705e45cd4b0149c = t1258;

    // 0xb86a5ffbd15cc6dc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1259;
    *(uint8_t*)0xd705e45cd4b0149c = t1259;

    // 0xb86a5ffbd15cc6de: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1260;
    *(uint8_t*)0xd705e45cd4b0149c = t1260;

    // 0xb86a5ffbd15cc6e0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1261;
    *(uint8_t*)0xd705e45cd4b0149c = t1261;

    // 0xb86a5ffbd15cc6e2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1262;
    *(uint8_t*)0xd705e45cd4b0149c = t1262;

    // 0xb86a5ffbd15cc6e4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1263;
    *(uint8_t*)0xd705e45cd4b0149c = t1263;

    // 0xb86a5ffbd15cc6e6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t1264;
    *(uint8_t*)0xd705e45cd4b0149c = t1264;
```
