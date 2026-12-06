# Devirtualized pseudocode — chain driver_1403fd049

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fd049` |
| seed | `0x7de5beb380c3365c` |
| insns_emulated | `1834` |
| expected_insns | `1738` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1400f8723)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400f8723` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1661 |
| raw mem_writes | 1635 |
| stmts after lifting | 3296 |
| constant-only writes before fold | 1616 |
| constant-only writes after fold  | 1616 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 1108 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xf35ff34b19ef847a
   rcx = 0x612e3e3a
   rdx = 0x0
   r12 = 0x7fff001ff040
   r13 = 0x0
   rsp = 0x7fff001fefb0
   rip = 0x1400f8723
```

## CSE common sub-expressions

```
    t1 = (v2971 & v2897)
    t2 = (v2986 + v2986)
    t3 = (v2897 + v3001)
    t4 = (v3003 - v2993)
    t5 = (v3005 & v3015)
    t6 = (v3024 >> 0x24)
    t7 = (v2973 >> 0x23)
    t8 = zext<?>(v3040)
    t9 = zext<?>(v3056)
   t10 = (v3007 & v3015)
   t11 = zext<?>(v3093)
   t12 = zext<?>(v3115)
   t13 = (v3116 << 0x24)
   t14 = (v3124 | v3065)
   t15 = (v4782 ^ v4778)
   t16 = (v4784 * v4778)
   t17 = (v4795 >> 0x3c)
   t18 = (v4804 >> 0x20)
   t19 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t20 = (v4813 ^ v4791)
   t21 = (v4828 * v4778)
   t22 = (v4841 ^ v4839)
   t23 = (v4843 * v4839)
   t24 = (v4854 >> 0x3c)
   t25 = (v4863 >> 0x20)
   t26 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
   t27 = (v4872 ^ v4850)
   t28 = (v4879 * v4839)
   t29 = (v4835 ^ v4886)
   t30 = (v4897 ^ v4890)
   t31 = (v4908 ^ v4906)
   t32 = (v4910 * v4906)
   t33 = (v4921 >> 0x3c)
   t34 = (v4930 >> 0x20)
   t35 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t36 = (v4939 ^ v4917)
   t37 = (v4946 * v4906)
   t38 = (v4953 ^ v4886)
   t39 = (v4966 ^ v4964)
   t40 = (v4968 * v4964)
   t41 = (v4979 >> 0x3c)
   t42 = (v4988 >> 0x20)
   t43 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t44 = (v5004 ^ v4957)
   t45 = (v5006 | v4899)
   t46 = (v4997 ^ v4975)
   t47 = (v5020 * v4964)
   t48 = (v5027 ^ v4886)
   t49 = (v5038 ^ v5031)
   t50 = (v5040 | v5013)
   t51 = concat(0x0, ((v5090 == 1) ? 0x1 : 0x0))
   t52 = (v5118 ^ v5116)
   t53 = (v5120 * v5116)
   t54 = (v5131 >> 0x3c)
   t55 = (v5140 >> 0x20)
   t56 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
   t57 = (v5149 ^ v5127)
   t58 = (v5156 * v5116)
   t59 = (v5163 ^ v4886)
   t60 = (v5185 - v4820)
   t61 = (v5203 + v5195)
   t62 = (v5217 ^ v5213)
   t63 = (v5219 * v5213)
   t64 = (v5230 >> 0x3c)
   t65 = (v5239 >> 0x20)
   t66 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t67 = (v5248 ^ v5226)
   t68 = (v5264 ^ v5262)
   t69 = (v5266 * v5262)
   t70 = (v5277 >> 0x3c)
   t71 = (v5286 >> 0x20)
   t72 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t73 = (v5255 * v5213)
   t74 = (v5295 ^ v5273)
   t75 = (v5306 * v5262)
   t76 = (v5313 ^ v5302)
   t77 = (v5326 ^ v5324)
   t78 = (v5330 * v5324)
   t79 = (v5341 >> 0x3c)
   t80 = (v5350 >> 0x20)
   t81 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t82 = (v5366 ^ v5317)
   t83 = (v5359 ^ v5337)
   t84 = (v5375 * v5324)
   t85 = (v5382 ^ v5302)
   t86 = (v5393 ^ v5386)
   t87 = (v5395 | v5368)
   t88 = concat(extract<63:8>(v5459), ((v5464 == 1) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v5459), 0x0)
   t90 = (v5328 ^ v5475)
   t91 = (v5479 * v5475)
   t92 = (v5490 >> 0x3c)
   t93 = (v5499 >> 0x20)
   t94 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t95 = (v5508 ^ v5486)
   t96 = (v5515 * v5475)
   t97 = (v5522 ^ v5302)
   t98 = concat(0x0, ((v5541 == 1) ? 0x1 : 0x0))
   t99 = (v5571 ^ v5569)
  t100 = (v5573 * v5569)
  t101 = (v5584 >> 0x3c)
  t102 = (v5593 >> 0x20)
  t103 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
  t104 = (v5602 ^ v5580)
  t105 = (v5609 * v5569)
  t106 = (v5616 ^ v5302)
  t107 = (v5638 - v4820)
  t108 = (v5672 + v5664)
  t109 = (v6249 - v6240)
  t110 = (v6251 + v6259)
  t111 = (v6240 + v6304)
  t112 = (v6338 - v6319)
  t113 = (v6340 + v6259)
  t114 = (v6393 + v5620)
  t115 = (v6444 + v6436)
  t116 = (v6565 - v6557)
  t117 = (v6575 + v6567)
  t118 = (v6816 - v6808)
  t119 = (v6843 - v6845)
  t120 = (v6871 + v6863)
  t121 = (v6927 + v6919)
  t122 = (v6988 - v6979)
  t123 = (v6990 + v6998)
  t124 = (v6979 + v7012)
  t125 = (v7024 - v7016)
  t126 = (v7026 + v6998)
  t127 = (v7000 - v7048)
  t128 = (v6830 - v7016)
  t129 = (v7094 + v7086)
  t130 = (v7148 + v7140)
  t131 = (v7221 - v7213)
  t132 = (v7223 + v7231)
  t133 = (v7194 & v7247)
  t134 = (v7249 - v7213)
  t135 = (v7256 - v7243)
  t136 = (v7264 + v7231)
  t137 = (v7243 + v7204)
  t138 = (v7296 - v7286)
  t139 = (v7233 - v7284)
  t140 = (v7341 + v7333)
  t141 = (v7213 + v7284)
  t142 = (v7397 + v7389)
  t143 = -(v7432)
  t144 = (v7451 + v7432)
  t145 = (v7478 - v7476)
  t146 = (v7247 >> 0x24)
  t147 = (v7507 - v7476)
  t148 = (v7514 - v7488)
  t149 = (v7476 + v7534)
  t150 = (v7550 - v7534)
  t151 = -(v7572)
  t152 = (v8368 ^ v8366)
  t153 = (v8370 * v8366)
  t154 = (v8381 >> 0x3c)
  t155 = (v8390 >> 0x20)
  t156 = (v8392 >> (zext<64>(extract<7:0>(v8383)) & 0x3f))
  t157 = (v8408 ^ v8406)
  t158 = (v8410 * v8406)
  t159 = (v8421 >> 0x3c)
  t160 = (v8430 >> 0x20)
  t161 = (v8432 >> (zext<64>(extract<7:0>(v8423)) & 0x3f))
  t162 = (v8399 ^ v8377)
  t163 = (v8446 * v8366)
  t164 = (v8439 ^ v8417)
  t165 = (v8457 * v8406)
  t166 = (v8453 ^ v8464)
  t167 = (v8475 + v8468)
  t168 = (v8487 ^ v8485)
  t169 = (v8489 * v8485)
  t170 = (v8500 >> 0x3c)
  t171 = (v8509 >> 0x20)
  t172 = (v8511 >> (zext<64>(extract<7:0>(v8502)) & 0x3f))
  t173 = (v8518 ^ v8496)
  t174 = (v8525 * v8485)
  t175 = (v8532 ^ v8464)
  t176 = (v8543 ^ v8536)
  t177 = (v8554 ^ v8552)
  t178 = (v8556 * v8552)
  t179 = (v8567 >> 0x3c)
  t180 = (v8576 >> 0x20)
  t181 = (v8578 >> (zext<64>(extract<7:0>(v8569)) & 0x3f))
  t182 = (v8585 ^ v8563)
  t183 = (v8592 * v8552)
  t184 = (v8599 ^ v8464)
  t185 = (v8610 ^ v8603)
  t186 = (v8612 | v8545)
  t187 = concat(0x0, ((v8646 == 1) ? 0x1 : 0x0))
  t188 = (v8328 ^ v8650)
  t189 = (v8652 * v8650)
  t190 = (v8663 >> 0x3c)
  t191 = (v8672 >> 0x20)
  t192 = (v8674 >> (zext<64>(extract<7:0>(v8665)) & 0x3f))
  t193 = (v8681 ^ v8659)
  t194 = (v8688 * v8650)
  t195 = (v8695 ^ v8464)
  t196 = concat(0x0, ((v8721 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v8725)
  t198 = (v8726 * v8477)
  t199 = (v8741 ^ v8739)
  t200 = (v8743 * v8739)
  t201 = (v8754 >> 0x3c)
  t202 = (v8763 >> 0x20)
  t203 = (v8765 >> (zext<64>(extract<7:0>(v8756)) & 0x3f))
  t204 = (v8781 ^ v8779)
  t205 = (v8783 * v8779)
  t206 = (v8794 >> 0x3c)
  t207 = (v8803 >> 0x20)
  t208 = (v8805 >> (zext<64>(extract<7:0>(v8796)) & 0x3f))
  t209 = (v8772 ^ v8750)
  t210 = (v8819 * v8739)
  t211 = (v8812 ^ v8790)
  t212 = (v8830 * v8779)
  t213 = (v8837 ^ v8826)
  t214 = (v8848 ^ v8841)
  t215 = (v8859 ^ v8857)
  t216 = (v8861 * v8857)
  t217 = (v8872 >> 0x3c)
  t218 = (v8881 >> 0x20)
  t219 = (v8883 >> (zext<64>(extract<7:0>(v8874)) & 0x3f))
  t220 = (v8890 ^ v8868)
  t221 = (v8897 * v8857)
  t222 = (v8904 ^ v8826)
  t223 = (v8915 ^ v8908)
  t224 = (v8926 ^ v8924)
  t225 = (v8928 * v8924)
  t226 = (v8939 >> 0x3c)
  t227 = (v8948 >> 0x20)
  t228 = (v8950 >> (zext<64>(extract<7:0>(v8941)) & 0x3f))
  t229 = (v8917 | v8850)
  t230 = (v8957 ^ v8935)
  t231 = (v8971 * v8924)
  t232 = (v8978 ^ v8826)
  t233 = (v8989 ^ v8982)
  t234 = (v9007 - v8733)
  t235 = (v9009 + 0x96a66)
  t236 = (v8991 | v8964)
  t237 = concat(0x0, ((v9047 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v9057)
  t239 = (v9080 ^ v9078)
  t240 = (v9082 * v9078)
  t241 = (v9093 >> 0x3c)
  t242 = (v9102 >> 0x20)
  t243 = (v9104 >> (zext<64>(extract<7:0>(v9095)) & 0x3f))
  t244 = (v9111 ^ v9089)
  t245 = (v9118 * v9078)
  t246 = (v9125 ^ v8826)
  t247 = (v9038 + v8733)
  t248 = (v9155 - v9147)
  t249 = (v9165 + v9157)
  t250 = (v9192 ^ v9190)
  t251 = (v9194 * v9190)
  t252 = (v9205 >> 0x3c)
  t253 = (v9214 >> 0x20)
  t254 = (v9216 >> (zext<64>(extract<7:0>(v9207)) & 0x3f))
  t255 = (v9167 * v9065)
  t256 = (v9230 + v9147)
  t257 = (v9223 ^ v9201)
  t258 = (v9242 * v9190)
  t259 = (v9255 ^ v9253)
  t260 = (v9257 * v9253)
  t261 = (v9268 >> 0x3c)
  t262 = (v9277 >> 0x20)
  t263 = (v9279 >> (zext<64>(extract<7:0>(v9270)) & 0x3f))
  t264 = (v9286 ^ v9264)
  t265 = (v9293 * v9253)
  t266 = (v9249 ^ v9300)
  t267 = (v9313 ^ v9311)
  t268 = (v9315 * v9311)
  t269 = (v9326 >> 0x3c)
  t270 = (v9335 >> 0x20)
  t271 = (v9337 >> (zext<64>(extract<7:0>(v9328)) & 0x3f))
  t272 = (v9351 ^ v9304)
  t273 = (v9344 ^ v9322)
  t274 = (v9373 * v9311)
  t275 = (v9380 ^ v9300)
  t276 = (v9391 ^ v9384)
  t277 = (v9420 - v9234)
  t278 = (v9447 | v9393)
  t279 = concat(0x0, ((v9454 == 1) ? 0x1 : 0x0))
  t280 = (v9467 ^ v9465)
  t281 = (v9469 * v9465)
  t282 = (v9480 >> 0x3c)
  t283 = (v9489 >> 0x20)
  t284 = (v9491 >> (zext<64>(extract<7:0>(v9482)) & 0x3f))
  t285 = (v9498 ^ v9476)
  t286 = (v9505 * v9465)
  t287 = (v9512 ^ v9300)
  t288 = (v9523 ^ v9516)
  t289 = concat(0x0, ((v9530 == 1) ? 0x1 : 0x0))
  t290 = (v9188 ^ v9569)
  t291 = (v9571 * v9569)
  t292 = (v9582 >> 0x3c)
  t293 = (v9591 >> 0x20)
  t294 = (v9593 >> (zext<64>(extract<7:0>(v9584)) & 0x3f))
  t295 = (v9600 ^ v9578)
  t296 = (v9607 * v9569)
  t297 = (v9614 ^ v9300)
  t298 = (v9636 - v9234)
  t299 = (v9658 ^ v9656)
  t300 = (v9660 * v9656)
  t301 = (v9671 >> 0x3c)
  t302 = (v9680 >> 0x20)
  t303 = (v9682 >> (zext<64>(extract<7:0>(v9673)) & 0x3f))
  t304 = (v9696 + v9646)
  t305 = (v9689 ^ v9667)
  t306 = (v9706 * v9656)
  t307 = (v9719 ^ v9717)
  t308 = (v9721 * v9717)
  t309 = (v9732 >> 0x3c)
  t310 = (v9741 >> 0x20)
  t311 = (v9743 >> (zext<64>(extract<7:0>(v9734)) & 0x3f))
  t312 = (v9750 ^ v9728)
  t313 = (v9757 * v9717)
  t314 = (v9764 ^ v9713)
  t315 = (v9775 ^ v9768)
  t316 = (v9786 ^ v9784)
  t317 = (v9788 * v9784)
  t318 = (v9799 >> 0x3c)
  t319 = (v9808 >> 0x20)
  t320 = (v9810 >> (zext<64>(extract<7:0>(v9801)) & 0x3f))
  t321 = (v9817 ^ v9795)
  t322 = (v9824 * v9784)
  t323 = (v9831 ^ v9713)
  t324 = (v9844 ^ v9842)
  t325 = (v9846 * v9842)
  t326 = (v9857 >> 0x3c)
  t327 = (v9866 >> 0x20)
  t328 = (v9868 >> (zext<64>(extract<7:0>(v9859)) & 0x3f))
  t329 = (v9882 ^ v9835)
  t330 = (v9884 | v9777)
  t331 = (v9875 ^ v9853)
  t332 = (v9898 * v9842)
  t333 = (v9905 ^ v9713)
  t334 = (v9916 ^ v9909)
  t335 = (v9970 - v9962)
  t336 = (v9918 | v9891)
  t337 = concat(0x0, ((v10009 == 1) ? 0x1 : 0x0))
  t338 = (v9654 ^ v10015)
  t339 = (v10017 * v10015)
  t340 = (v10028 >> 0x3c)
  t341 = (v10037 >> 0x20)
  t342 = (v10039 >> (zext<64>(extract<7:0>(v10030)) & 0x3f))
  t343 = (v10046 ^ v10024)
  t344 = (v10071 * v10015)
  t345 = (v10078 ^ v9713)
  t346 = (v10100 - v9234)
  t347 = (v10134 + v10126)
  t348 = (v9962 + v10146)
  t349 = (v10175 + v10167)
  t350 = zext<?>(v10210)
  t351 = zext<?>(v10213)
  t352 = zext<?>(v10221)
  t353 = zext<?>(v10224)
  t354 = zext<?>(v10232)
  t355 = zext<?>(v10241)
  t356 = zext<?>(v10244)
  t357 = zext<?>(v10252)
  t358 = zext<?>(v10261)
  t359 = zext<?>(v10264)
  t360 = zext<?>(v10273)
  t361 = (v10281 >> 0x16)
  t362 = zext<?>(v10290)
  t363 = zext<?>(v10293)
  t364 = (v10301 >> 0x15)
  t365 = zext<?>(v10312)
  t366 = concat(0x0, (((~(v10329) & ~(v10333)) == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v10442)
  t368 = zext<?>(v10453)
  t369 = zext<?>(v10462)
  t370 = (v10463 << 0x16)
  t371 = (v10473 | v10274)
  t372 = zext<?>(v10487)
  t373 = zext<?>(v10495)
  t374 = (v10516 >> 0x2c)
  t375 = (v10503 >> 0x2b)
  t376 = zext<?>(v10532)
  t377 = zext<?>(v10540)
  t378 = zext<?>(v10549)
  t379 = concat(0x0, ((v10570 == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v10574)
  t381 = concat(0x0, (((~(v10591) & ~(v10595)) == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v10599)
  t383 = zext<?>(v10607)
  t384 = zext<?>(v10624)
  t385 = zext<?>(v10633)
  t386 = (v10642 & v10480)
  t387 = zext<?>(v10651)
  t388 = (v10652 << 0x2c)
  t389 = (v10644 | v10660)
  t390 = concat(extract<63:8>(v10496), 0x0)
  t391 = concat(extract<63:8>(v10496), 0x9c)
  t392 = (v10337 - v10667)
  t393 = (v10720 * v10694)
  t394 = (v10771 - v10667)
  t395 = (v10773 - v10722)
  t396 = (v10722 + v10667)
  t397 = (v10795 - v10793)
  t398 = (v10712 - v10821)
  t399 = (v10873 - v10754)
  t400 = (v10883 + v10875)
  t401 = (v10893 | v9393)
  t402 = concat(extract<63:8>(v10875), 0x1)
  t403 = (v10895 | v9353)
  t404 = concat(extract<63:8>(v10918), ((v10923 == 0) ? 0x1 : 0x0))
  t405 = concat(extract<63:8>(v10918), (((v10923 == 0) ? 0x1 : 0x0) | 0x1))
  t406 = concat(extract<63:8>(v10918), ((((v10923 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d))
  t407 = zext<?>(v10942)
  t408 = (v10885 * v10945)
  t409 = (v10952 + v10763)
  t410 = concat(0xc9c8a08784c9c6, ((v9047 == 0) ? 0x1 : 0x0))
  t411 = concat(0x0, (0x9c & ((v9047 == 0) ? 0x1 : 0x0)))
  t412 = zext<?>(v10998)
  t413 = (v11024 - v11026)
  t414 = (v11028 * v10945)
  t415 = (v11036 + v11026)
  t416 = (v11017 * v11069)
  t417 = (v11075 | v9025)
  t418 = (v10667 - v10404)
  t419 = (v11084 * v11077)
  t420 = (v11100 & v11096)
  t421 = (v11102 + v11102)
  t422 = (v11096 + v11098)
  t423 = (v11117 - v11109)
  t424 = (v11125 & v11135)
  t425 = (v11127 & v11135)
  t426 = (v11071 + v11153)
  t427 = (v11169 >> 0x2a)
  t428 = (v11098 >> 0x29)
  t429 = zext<?>(v11185)
  t430 = concat(0x0, (((~(v11204) & ~(v11208)) == 1) ? 0x1 : 0x0))
  t431 = zext<?>(v11212)
  t432 = zext<?>(v11293)
  t433 = zext<?>(v11302)
  t434 = zext<?>(v11311)
  t435 = (v11312 << 0x2a)
  t436 = (v11320 | v11144)
  t437 = (v11092 + v10404)
  t438 = (v11342 - v11334)
  t439 = (v11358 - v11334)
  t440 = (v11407 - v10973)
  t441 = (v11409 + v11067)
  t442 = (v11417 * v10694)
  t443 = (v11327 - v10973)
  t444 = (v11067 - v11419)
  t445 = (v11423 + v11431)
  t446 = (v11059 + v11431)
  t447 = (v11431 + v11409)
  t448 = (v11419 + v11153)
  t449 = (v11548 - v11546)
  t450 = (v11558 + v11550)
  t451 = (v11574 - v11546)
  t452 = (v11594 + v11592)
  t453 = (v11546 + v10146)
  t454 = (v11620 + v11612)
  t455 = (v11669 * v9058)
  t456 = (v11663 - v11677)
  t457 = (v11689 + v11681)
  t458 = (v11711 + v11703)
  t459 = (v11733 + v11725)
  t460 = (v11757 + v11755)
  t461 = (v11771 + v11677)
  t462 = (v11819 + v11811)
  t463 = (v11821 + v10189)
  t464 = (v12003 * v12001)
  t465 = (v12009 >> 0x20)
  t466 = (v12018 >> 0x3c)
  t467 = (v12011 >> (zext<64>(extract<7:0>(v12020)) & 0x3f))
  t468 = (v12034 + 0x8)
  t469 = (v12005 ^ v12027)
  t470 = (v12055 * v12001)
  t471 = (v12062 ^ v11999)
  t472 = (v12073 * v12066)
  t473 = (v12079 ^ v11999)
  t474 = (v12081 ^ v12075)
  t475 = (v12095 * v12066)
  t476 = (v12101 - v12097)
  t477 = zext<?>(v12120)
  t478 = zext<?>(v12125)
  t479 = extract<63:56>(v2048)
  t480 = extract<55:48>(v2048)
  t481 = extract<47:40>(v2048)
  t482 = extract<39:32>(v2048)
  t483 = extract<31:24>(v2048)
  t484 = extract<23:16>(v2048)
  t485 = extract<15:8>(v2048)
  t486 = extract<63:56>(v2050)
  t487 = extract<55:48>(v2050)
  t488 = extract<47:40>(v2050)
  t489 = extract<39:32>(v2050)
  t490 = extract<31:24>(v2050)
  t491 = extract<23:16>(v2050)
  t492 = extract<15:8>(v2050)
  t493 = extract<63:56>(v2054)
  t494 = extract<55:48>(v2054)
  t495 = extract<47:40>(v2054)
  t496 = extract<39:32>(v2054)
  t497 = extract<31:24>(v2054)
  t498 = extract<23:16>(v2054)
  t499 = extract<15:8>(v2054)
  t500 = extract<63:56>(v2058)
  t501 = extract<55:48>(v2058)
  t502 = extract<47:40>(v2058)
  t503 = extract<39:32>(v2058)
  t504 = extract<31:24>(v2058)
  t505 = extract<23:16>(v2058)
  t506 = extract<15:8>(v2058)
  t507 = extract<63:56>(v2056)
  t508 = extract<55:48>(v2056)
  t509 = extract<47:40>(v2056)
  t510 = extract<39:32>(v2056)
  t511 = extract<31:24>(v2056)
  t512 = extract<23:16>(v2056)
  t513 = extract<15:8>(v2056)
  t514 = extract<63:56>(v2051)
  t515 = extract<55:48>(v2051)
  t516 = extract<47:40>(v2051)
  t517 = extract<39:32>(v2051)
  t518 = extract<31:24>(v2051)
  t519 = extract<23:16>(v2051)
  t520 = extract<15:8>(v2051)
  t521 = extract<63:56>(v2053)
  t522 = extract<55:48>(v2053)
  t523 = extract<47:40>(v2053)
  t524 = extract<39:32>(v2053)
  t525 = extract<31:24>(v2053)
  t526 = extract<23:16>(v2053)
  t527 = extract<15:8>(v2053)
  t528 = extract<63:56>(v2055)
  t529 = extract<55:48>(v2055)
  t530 = extract<47:40>(v2055)
  t531 = extract<39:32>(v2055)
  t532 = extract<31:24>(v2055)
  t533 = extract<23:16>(v2055)
  t534 = extract<15:8>(v2055)
  t535 = extract<63:56>(v2057)
  t536 = extract<55:48>(v2057)
  t537 = extract<47:40>(v2057)
  t538 = extract<39:32>(v2057)
  t539 = extract<31:24>(v2057)
  t540 = extract<23:16>(v2057)
  t541 = extract<15:8>(v2057)
  t542 = extract<63:56>(v2403)
  t543 = extract<55:48>(v2403)
  t544 = extract<47:40>(v2403)
  t545 = extract<39:32>(v2403)
  t546 = extract<31:24>(v2403)
  t547 = extract<23:16>(v2403)
  t548 = extract<15:8>(v2403)
  t549 = extract<63:56>(v2059)
  t550 = extract<55:48>(v2059)
  t551 = extract<47:40>(v2059)
  t552 = extract<39:32>(v2059)
  t553 = extract<31:24>(v2059)
  t554 = extract<23:16>(v2059)
  t555 = extract<15:8>(v2059)
  t556 = extract<63:56>(v2049)
  t557 = extract<55:48>(v2049)
  t558 = extract<47:40>(v2049)
  t559 = extract<39:32>(v2049)
  t560 = extract<31:24>(v2049)
  t561 = extract<23:16>(v2049)
  t562 = extract<15:8>(v2049)
  t563 = extract<63:56>(v2897)
  t564 = extract<55:48>(v2897)
  t565 = extract<47:40>(v2897)
  t566 = extract<39:32>(v2897)
  t567 = extract<31:24>(v2897)
  t568 = extract<23:16>(v2897)
  t569 = extract<15:8>(v2897)
  t570 = (extract<31:0>(v3033) & 0xca14d81)
  t571 = (v3017 - v3001)
  t572 = (extract<31:0>(v3026) + zext<?>(v3050))
  t573 = (v3017 - v3065)
  t574 = (v3056 - (v3040 + zext<?>(v3074)))
  t575 = extract<63:56>(v3102)
  t576 = extract<55:48>(v3102)
  t577 = extract<47:40>(v3102)
  t578 = extract<39:32>(v3102)
  t579 = extract<31:24>(v3102)
  t580 = extract<23:16>(v3102)
  t581 = extract<15:8>(v3102)
  t582 = (v3093 + 0x650a6c0)
  t583 = extract<63:56>(v3131)
  t584 = extract<55:48>(v3131)
  t585 = extract<47:40>(v3131)
  t586 = extract<39:32>(v3131)
  t587 = extract<31:24>(v3131)
  t588 = extract<23:16>(v3131)
  t589 = extract<15:8>(v3131)
  t590 = extract<63:56>(v3149)
  t591 = extract<55:48>(v3149)
  t592 = extract<47:40>(v3149)
  t593 = extract<39:32>(v3149)
  t594 = extract<31:24>(v3149)
  t595 = extract<23:16>(v3149)
  t596 = extract<15:8>(v3149)
  t597 = extract<63:56>(v3188)
  t598 = extract<55:48>(v3188)
  t599 = extract<47:40>(v3188)
  t600 = extract<39:32>(v3188)
  t601 = extract<31:24>(v3188)
  t602 = extract<23:16>(v3188)
  t603 = extract<15:8>(v3188)
  t604 = extract<63:56>(v3214)
  t605 = extract<55:48>(v3214)
  t606 = extract<47:40>(v3214)
  t607 = extract<39:32>(v3214)
  t608 = extract<31:24>(v3214)
  t609 = extract<23:16>(v3214)
  t610 = extract<15:8>(v3214)
  t611 = extract<63:56>(v3227)
  t612 = extract<55:48>(v3227)
  t613 = extract<47:40>(v3227)
  t614 = extract<39:32>(v3227)
  t615 = extract<31:24>(v3227)
  t616 = extract<23:16>(v3227)
  t617 = extract<15:8>(v3227)
  t618 = extract<63:56>(v3240)
  t619 = extract<55:48>(v3240)
  t620 = extract<47:40>(v3240)
  t621 = extract<39:32>(v3240)
  t622 = extract<31:24>(v3240)
  t623 = extract<23:16>(v3240)
  t624 = extract<15:8>(v3240)
  t625 = extract<63:56>(v3253)
  t626 = extract<55:48>(v3253)
  t627 = extract<47:40>(v3253)
  t628 = extract<39:32>(v3253)
  t629 = extract<31:24>(v3253)
  t630 = extract<23:16>(v3253)
  t631 = extract<15:8>(v3253)
  t632 = extract<63:56>(v5167)
  t633 = extract<55:48>(v5167)
  t634 = extract<47:40>(v5167)
  t635 = extract<39:32>(v5167)
  t636 = extract<31:24>(v5167)
  t637 = extract<23:16>(v5167)
  t638 = extract<15:8>(v5167)
  t639 = (v5526 - v5533)
  t640 = extract<63:56>(v5620)
  t641 = extract<55:48>(v5620)
  t642 = extract<47:40>(v5620)
  t643 = extract<39:32>(v5620)
  t644 = extract<31:24>(v5620)
  t645 = extract<23:16>(v5620)
  t646 = extract<15:8>(v5620)
  t647 = extract<63:56>(v6261)
  t648 = extract<55:48>(v6261)
  t649 = extract<47:40>(v6261)
  t650 = extract<39:32>(v6261)
  t651 = extract<31:24>(v6261)
  t652 = extract<23:16>(v6261)
  t653 = extract<15:8>(v6261)
  t654 = extract<63:56>(v6304)
  t655 = extract<55:48>(v6304)
  t656 = extract<47:40>(v6304)
  t657 = extract<39:32>(v6304)
  t658 = extract<31:24>(v6304)
  t659 = extract<23:16>(v6304)
  t660 = extract<15:8>(v6304)
  t661 = extract<63:56>(v6319)
  t662 = extract<55:48>(v6319)
  t663 = extract<47:40>(v6319)
  t664 = extract<39:32>(v6319)
  t665 = extract<31:24>(v6319)
  t666 = extract<23:16>(v6319)
  t667 = extract<15:8>(v6319)
  t668 = extract<63:56>(v6943)
  t669 = extract<55:48>(v6943)
  t670 = extract<47:40>(v6943)
  t671 = extract<39:32>(v6943)
  t672 = extract<31:24>(v6943)
  t673 = extract<23:16>(v6943)
  t674 = extract<15:8>(v6943)
  t675 = extract<63:56>(v7162)
  t676 = extract<55:48>(v7162)
  t677 = extract<47:40>(v7162)
  t678 = extract<39:32>(v7162)
  t679 = extract<31:24>(v7162)
  t680 = extract<23:16>(v7162)
  t681 = extract<15:8>(v7162)
  t682 = extract<63:56>(v7413)
  t683 = extract<55:48>(v7413)
  t684 = extract<47:40>(v7413)
  t685 = extract<39:32>(v7413)
  t686 = extract<31:24>(v7413)
  t687 = extract<23:16>(v7413)
  t688 = extract<15:8>(v7413)
  t689 = extract<63:56>(v7455)
  t690 = extract<55:48>(v7455)
  t691 = extract<47:40>(v7455)
  t692 = extract<39:32>(v7455)
  t693 = extract<31:24>(v7455)
  t694 = extract<23:16>(v7455)
  t695 = extract<15:8>(v7455)
  t696 = extract<63:56>(v7620)
  t697 = extract<55:48>(v7620)
  t698 = extract<47:40>(v7620)
  t699 = extract<39:32>(v7620)
  t700 = extract<31:24>(v7620)
  t701 = extract<23:16>(v7620)
  t702 = extract<15:8>(v7620)
  t703 = extract<63:56>(v7941)
  t704 = extract<55:48>(v7941)
  t705 = extract<47:40>(v7941)
  t706 = extract<39:32>(v7941)
  t707 = extract<31:24>(v7941)
  t708 = extract<23:16>(v7941)
  t709 = extract<15:8>(v7941)
  t710 = (v8699 - v8706)
  t711 = (extract<31:0>(v8723) & extract<31:0>(v8648))
  t712 = ((v9047 == 0) ? 0x1 : 0x0)
  t713 = (extract<31:0>(v9051) & 0x1)
  t714 = extract<63:56>(v9058)
  t715 = extract<55:48>(v9058)
  t716 = extract<47:40>(v9058)
  t717 = extract<39:32>(v9058)
  t718 = extract<31:24>(v9057)
  t719 = extract<23:16>(v9057)
  t720 = extract<15:8>(v9057)
  t721 = extract<63:56>(v9129)
  t722 = extract<55:48>(v9129)
  t723 = extract<47:40>(v9129)
  t724 = extract<39:32>(v9129)
  t725 = extract<31:24>(v9129)
  t726 = extract<23:16>(v9129)
  t727 = extract<15:8>(v9129)
  t728 = extract<63:56>(v9353)
  t729 = extract<55:48>(v9353)
  t730 = extract<47:40>(v9353)
  t731 = extract<39:32>(v9353)
  t732 = extract<31:24>(v9353)
  t733 = extract<23:16>(v9353)
  t734 = extract<15:8>(v9353)
  t735 = extract<63:56>(v9393)
  t736 = extract<55:48>(v9393)
  t737 = extract<47:40>(v9393)
  t738 = extract<39:32>(v9393)
  t739 = extract<31:24>(v9393)
  t740 = extract<23:16>(v9393)
  t741 = extract<15:8>(v9393)
  t742 = extract<63:56>(v9525)
  t743 = extract<55:48>(v9525)
  t744 = extract<47:40>(v9525)
  t745 = extract<39:32>(v9525)
  t746 = extract<31:24>(v9525)
  t747 = extract<23:16>(v9525)
  t748 = extract<15:8>(v9525)
  t749 = extract<63:56>(v9618)
  t750 = extract<55:48>(v9618)
  t751 = extract<47:40>(v9618)
  t752 = extract<39:32>(v9618)
  t753 = extract<31:24>(v9618)
  t754 = extract<23:16>(v9618)
  t755 = extract<15:8>(v9618)
  t756 = extract<63:56>(v10082)
  t757 = extract<55:48>(v10082)
  t758 = extract<47:40>(v10082)
  t759 = extract<39:32>(v10082)
  t760 = extract<31:24>(v10082)
  t761 = extract<23:16>(v10082)
  t762 = extract<15:8>(v10082)
  t763 = extract<63:56>(v10189)
  t764 = extract<55:48>(v10189)
  t765 = extract<47:40>(v10189)
  t766 = extract<39:32>(v10189)
  t767 = extract<31:24>(v10189)
  t768 = extract<23:16>(v10189)
  t769 = extract<15:8>(v10189)
  t770 = extract<31:0>(v8737)
  t771 = (v10210 & 0x3fffff)
  t772 = (v10221 & 0x144918)
  t773 = (v10224 + v10224)
  t774 = extract<31:0>((0x344918 + v8737))
  t775 = (v10241 & 0x3fffff)
  t776 = -(v10232)
  t777 = extract<31:0>((v10253 + v8737))
  t778 = (v10261 + 0x344918)
  t779 = (v10264 & 0x3fffff)
  t780 = extract<31:0>(v10283)
  t781 = (v10290 & 0x3fffff)
  t782 = (extract<31:0>(v10305) & 0x33575f)
  t783 = (v10273 - v10244)
  t784 = extract<63:56>(v10339)
  t785 = extract<55:48>(v10339)
  t786 = extract<47:40>(v10339)
  t787 = extract<39:32>(v10339)
  t788 = extract<31:24>(v10339)
  t789 = extract<23:16>(v10339)
  t790 = extract<15:8>(v10339)
  t791 = extract<63:56>(v10365)
  t792 = extract<55:48>(v10365)
  t793 = extract<47:40>(v10365)
  t794 = extract<39:32>(v10365)
  t795 = extract<31:24>(v10365)
  t796 = extract<23:16>(v10365)
  t797 = extract<15:8>(v10365)
  t798 = extract<63:56>(v10378)
  t799 = extract<55:48>(v10378)
  t800 = extract<47:40>(v10378)
  t801 = extract<39:32>(v10378)
  t802 = extract<31:24>(v10378)
  t803 = extract<23:16>(v10378)
  t804 = extract<15:8>(v10378)
  t805 = extract<63:56>(v10391)
  t806 = extract<55:48>(v10391)
  t807 = extract<47:40>(v10391)
  t808 = extract<39:32>(v10391)
  t809 = extract<31:24>(v10391)
  t810 = extract<23:16>(v10391)
  t811 = extract<15:8>(v10391)
  t812 = (v10244 - v10213)
  t813 = ((extract<31:0>(v10283) + 0x39abaf) + zext<?>(v10436))
  t814 = (v10442 - v10312)
  t815 = (v10453 - extract<31:0>(v10335))
  t816 = (v10462 & 0x3fffff)
  t817 = (v10442 & 0x3fffff)
  t818 = extract<63:56>(v10303)
  t819 = extract<55:48>(v10303)
  t820 = extract<47:40>(v10303)
  t821 = extract<39:32>(v10303)
  t822 = extract<31:24>(v10303)
  t823 = extract<23:16>(v10303)
  t824 = extract<15:8>(v10303)
  t825 = (extract<31:0>(v10525) & 0x449c3)
  t826 = (v10312 + extract<31:0>(v10335))
  t827 = -(v10540)
  t828 = (v10549 & 0x3fffff)
  t829 = (extract<31:0>(v10572) & extract<31:0>(v10335))
  t830 = (v10487 - v10495)
  t831 = (extract<31:0>(v10597) | v10574)
  t832 = (v10599 + v10532)
  t833 = (v10495 - v10293)
  t834 = (extract<31:0>(v10518) + zext<?>(v10618))
  t835 = (v10624 - v10607)
  t836 = (v10633 + 0x224e1)
  t837 = extract<63:56>(v10694)
  t838 = extract<55:48>(v10694)
  t839 = extract<47:40>(v10694)
  t840 = extract<39:32>(v10694)
  t841 = ((((v10923 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d)
  t842 = zext<?>(v10941)
  t843 = (0x9c & ((v9047 == 0) ? 0x1 : 0x0))
  t844 = zext<?>(v10997)
  t845 = extract<63:56>(v11040)
  t846 = extract<55:48>(v11040)
  t847 = extract<47:40>(v11040)
  t848 = extract<39:32>(v11040)
  t849 = extract<31:24>(v11040)
  t850 = extract<23:16>(v11040)
  t851 = extract<15:8>(v11040)
  t852 = (extract<31:0>(v11178) & 0x2a2d9a)
  t853 = (v11144 - v11137)
  t854 = (extract<31:0>(v11210) | v11185)
  t855 = (v11137 - v11220)
  t856 = extract<63:56>(v11232)
  t857 = extract<55:48>(v11232)
  t858 = extract<47:40>(v11232)
  t859 = extract<39:32>(v11232)
  t860 = extract<31:24>(v11232)
  t861 = extract<23:16>(v11232)
  t862 = extract<15:8>(v11232)
  t863 = extract<63:56>(v10865)
  t864 = extract<55:48>(v10865)
  t865 = extract<47:40>(v10865)
  t866 = extract<39:32>(v10865)
  t867 = extract<31:24>(v10865)
  t868 = extract<23:16>(v10865)
  t869 = extract<15:8>(v10865)
  t870 = extract<63:56>(v10956)
  t871 = extract<55:48>(v10956)
  t872 = extract<47:40>(v10956)
  t873 = extract<39:32>(v10956)
  t874 = extract<31:24>(v10956)
  t875 = extract<23:16>(v10956)
  t876 = extract<15:8>(v10956)
  t877 = extract<63:56>(v11161)
  t878 = extract<55:48>(v11161)
  t879 = extract<47:40>(v11161)
  t880 = extract<39:32>(v11161)
  t881 = extract<31:24>(v11161)
  t882 = extract<23:16>(v11161)
  t883 = extract<15:8>(v11161)
  t884 = extract<63:56>(v11278)
  t885 = extract<55:48>(v11278)
  t886 = extract<47:40>(v11278)
  t887 = extract<39:32>(v11278)
  t888 = extract<31:24>(v11278)
  t889 = extract<23:16>(v11278)
  t890 = extract<15:8>(v11278)
  t891 = (extract<31:0>(v11171) + zext<?>(v11224))
  t892 = (v11293 - v11212)
  t893 = (v11302 + 0x1516cd)
  t894 = extract<63:56>(v11388)
  t895 = extract<55:48>(v11388)
  t896 = extract<47:40>(v11388)
  t897 = extract<39:32>(v11388)
  t898 = extract<31:24>(v11388)
  t899 = extract<23:16>(v11388)
  t900 = extract<15:8>(v11388)
  t901 = extract<63:56>(v11527)
  t902 = extract<55:48>(v11527)
  t903 = extract<47:40>(v11527)
  t904 = extract<39:32>(v11527)
  t905 = extract<31:24>(v11527)
  t906 = extract<23:16>(v11527)
  t907 = extract<15:8>(v11527)
  t908 = extract<63:56>(v11634)
  t909 = extract<55:48>(v11634)
  t910 = extract<47:40>(v11634)
  t911 = extract<39:32>(v11634)
  t912 = extract<31:24>(v11634)
  t913 = extract<23:16>(v11634)
  t914 = extract<15:8>(v11634)
  t915 = extract<63:56>(v11877)
  t916 = extract<55:48>(v11877)
  t917 = extract<47:40>(v11877)
  t918 = extract<39:32>(v11877)
  t919 = extract<31:24>(v11877)
  t920 = extract<23:16>(v11877)
  t921 = extract<15:8>(v11877)
  t922 = extract<63:56>(v11885)
  t923 = extract<55:48>(v11885)
  t924 = extract<47:40>(v11885)
  t925 = extract<39:32>(v11885)
  t926 = extract<31:24>(v11885)
  t927 = extract<23:16>(v11885)
  t928 = extract<15:8>(v11885)
  t929 = extract<63:56>(v11917)
  t930 = extract<55:48>(v11917)
  t931 = extract<47:40>(v11917)
  t932 = extract<39:32>(v11917)
  t933 = extract<31:24>(v11917)
  t934 = extract<23:16>(v11917)
  t935 = extract<15:8>(v11917)
  t936 = extract<63:56>(v11915)
  t937 = extract<55:48>(v11915)
  t938 = extract<47:40>(v11915)
  t939 = extract<39:32>(v11915)
  t940 = extract<31:24>(v11915)
  t941 = extract<23:16>(v11915)
  t942 = extract<15:8>(v11915)
  t943 = -(v12038)
  t944 = (extract<31:0>(v12066) * 0xe31258cb)
  t945 = (v12120 ^ 0xb7ee5fdb)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14185d162: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f44c2f: mov rbp, rsp
    rbp = v2770;

    // 0x141f44c39: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141f44c41: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141f44c60: mov rcx, rdi
    rcx = v2807;

    // 0x141f44c87: mov r9, r8
    r9 = v2852;

    // 0x141f44ca6: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141f44cc9: mov rcx, r8
    rcx = v2916;

    // 0x141f44ccc: or rcx, r9
    rcx = v2929;

    // 0x141f44ccf: imul rcx, rdx
    rcx = v2827;

    // 0x141f44cd6: mov r15, rsi
    r15 = v2792;

    // 0x141f44ced: mov r11, r10
    r11 = v2897;

    // 0x141f44cf4: and rdx, r10
    rdx = t1;

    // 0x141f44cf7: add rdx, rdx
    rdx = t2;

    // 0x141f44d04: lea rcx, [r10 + r9]
    rcx = t3;

    // 0x141f44d08: mov r10, rcx
    r10 = v3003;

    // 0x141f44d0b: sub rcx, rdx
    rcx = t4;

    // 0x141f44d18: and r10, rdx
    r10 = t5;

    // 0x141f44d1b: mov rsi, r11
    rsi = v2973;

    // 0x141f44d1e: shr rsi, 0x24
    rsi = t6;

    // 0x141f44d22: shr r11, 0x23
    r11 = t7;

    // 0x141f44d26: and r11d, 0xca14d81
    r11 = t8;

    // 0x141f44d30: adc esi, 0
    rsi = t9;

    // 0x141f44d33: and rcx, rdx
    rcx = t10;

    // 0x141f44d39: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141f44d44: sbb esi, r11d
    rsi = t11;

    // 0x141f44d47: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141f44d53: add esi, 0x650a6c0
    rsi = t12;

    // 0x141f44d59: shl rsi, 0x24
    rsi = t13;

    // 0x141f44d5d: or rsi, rcx
    rsi = t14;

    // 0x141f44d67: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141f44d7f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141f44d8b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141f44d9a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141f44da9: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141f44db8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141f44dc7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141f44dd6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141f44e00: mov r9, rax
    r9 = v3279;

    // 0x141f44e03: xor r9, rdx
    r9 = v3281;

    // 0x141f44e0a: mov rcx, r9
    rcx = v3292;

    // 0x141f44e11: mov rsi, r9
    rsi = v3292;

    // 0x141f44e25: mov rbx, rax
    rbx = v3279;

    // 0x141f44e28: xor rbx, r10
    rbx = v3321;

    // 0x141f44e2f: mov rcx, rbx
    rcx = v3332;

    // 0x141f44e36: mov r14, rbx
    r14 = v3332;

    // 0x141f44e68: mov r9, rax
    r9 = v3279;

    // 0x141f44e6b: mov r11, rax
    r11 = v3279;

    // 0x141f44e6e: xor r9, rdx
    r9 = v3399;

    // 0x141f44e75: mov rcx, r9
    rcx = v3412;

    // 0x141f44e7c: mov rbx, r9
    rbx = v3412;

    // 0x141f44e83: shr rbx, cl
    rbx = v3427;

    // 0x141f44eab: mov rdx, r13
    rdx = v2794;

    // 0x141f44ebb: mov r9, rbx
    r9 = v3492;

    // 0x141f44ed1: or rcx, r10
    rcx = v3392;

    // 0x141f44ee9: mov r12, rax
    r12 = v3279;

    // 0x141f44eec: xor r12, r10
    r12 = v3536;

    // 0x141f44ef3: mov rcx, r12
    rcx = v3558;

    // 0x141f44efa: mov r13, r12
    r13 = v3558;

    // 0x141f44f2a: imul r9, rax
    r9 = v3512;

    // 0x141f44f5e: sub rdi, r10
    rdi = v3685;

    // 0x141f44f99: mov rsi, r11
    rsi = v3403;

    // 0x141f44f9c: xor r11, rax
    r11 = v3760;

    // 0x141f44fa3: mov rcx, r11
    rcx = v3771;

    // 0x141f44faa: mov r13, r11
    r13 = v3771;

    // 0x141f44fd2: mov r11, rsi
    r11 = v3762;

    // 0x141f44fd5: xor r11, rax
    r11 = v3821;

    // 0x141f44fdc: mov rcx, r11
    rcx = v3832;

    // 0x141f44fe3: mov rdx, r11
    rdx = v3832;

    // 0x141f44ff7: mov rbx, rdx
    rbx = v3868;

    // 0x141f45011: mov rax, rsi
    rax = v3762;

    // 0x141f45018: xor rax, r11
    rax = v3890;

    // 0x141f4501f: mov rcx, rax
    rcx = v3912;

    // 0x141f45026: mov r13, rax
    r13 = v3912;

    // 0x141f4504e: or rax, rdx
    rax = v3883;

    // 0x141f4505f: xor rsi, rax
    rsi = v3995;

    // 0x141f45066: mov rcx, rsi
    rcx = v4004;

    // 0x141f4506d: mov r11, rsi
    r11 = v4004;

    // 0x141f450a0: imul r12, rax
    r12 = v3802;

    // 0x141f450a4: sub r15, r10
    r15 = v4083;

    // 0x141f450aa: sub r15, rdi
    r15 = v4103;

    // 0x141f450c4: add r8, r10
    r8 = v4137;

    // 0x141f450c7: add r8, rdi
    r8 = v4145;

    // 0x141f450ca: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3730;

    // 0x141f450d2: add r8, rax
    r8 = v4153;

    // 0x141f450df: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3481;

    // 0x141f45106: mov r11, qword ptr [rbp - 0x18]
    r11 = v2884;

    // 0x141f4511e: sub rax, rdx
    rax = v4228;

    // 0x141f45132: add rcx, rdx
    rcx = v4254;

    // 0x141f45146: add rax, rdi
    rax = v4272;

    // 0x141f45161: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3201;

    // 0x141f45168: mov rax, r15
    rax = v4307;

    // 0x141f4516b: xor rax, rdx
    rax = v4305;

    // 0x141f45172: mov rcx, rax
    rcx = v4318;

    // 0x141f45179: mov rsi, rax
    rsi = v4318;

    // 0x141f45186: mov r9, rsi
    r9 = v4347;

    // 0x141f45193: mov rsi, r15
    rsi = v4307;

    // 0x141f45196: xor rsi, rax
    rsi = v4356;

    // 0x141f4519d: mov rcx, rsi
    rcx = v4367;

    // 0x141f451a4: mov rdi, rsi
    rdi = v4367;

    // 0x141f451c3: mov rdx, r15
    rdx = v4307;

    // 0x141f451c6: xor rdx, rax
    rdx = v4411;

    // 0x141f451cd: mov rcx, rdx
    rcx = v4422;

    // 0x141f451d4: mov rsi, rdx
    rsi = v4422;

    // 0x141f451ff: mov rdx, r15
    rdx = v4307;

    // 0x141f45202: xor rdx, rax
    rdx = v4478;

    // 0x141f45209: mov rcx, rdx
    rcx = v4489;

    // 0x141f45210: mov rsi, rdx
    rsi = v4489;

    // 0x141f45259: mov rsi, r15
    rsi = v4307;

    // 0x141f4525c: xor rsi, rax
    rsi = v4589;

    // 0x141f45263: mov rcx, rsi
    rcx = v4600;

    // 0x141f4526a: mov r10, rsi
    r10 = v4600;

    // 0x141f45296: mov r8, rax
    r8 = v4661;

    // 0x141f452a7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3762;

    // 0x141f452ab: xor rsi, rax
    rsi = v4681;

    // 0x141f452b2: mov rcx, rsi
    rcx = v4692;

    // 0x141f452b9: mov rdi, rsi
    rdi = v4692;

    // 0x141f452d6: mov rcx, rdi
    rcx = v4732;

    // 0x141f452d9: sub rcx, rdx
    rcx = v4754;

    // 0x141f452e9: imul rbx, qword ptr [rbp - 0x28]
    rbx = v4766;

    // 0x141f452f8: mov r14, qword ptr [rbp - 0x10]
    r14 = v2897;

    // 0x141f452fc: mov rdi, r14
    rdi = v4780;

    // 0x141f452ff: xor rdi, rsi
    rdi = t15;

    // 0x141f45302: imul rdi, rsi
    rdi = t16;

    // 0x141f45306: mov rcx, rdi
    rcx = v4791;

    // 0x141f45309: shr rcx, 0x3c
    rcx = t17;

    // 0x141f4530d: mov r9, rdi
    r9 = v4791;

    // 0x141f45310: shr r9, 0x20
    r9 = t18;

    // 0x141f45314: shr r9, cl
    r9 = t19;

    // 0x141f45317: add rbx, rdx
    rbx = v4774;

    // 0x141f4531a: xor r9, rdi
    r9 = t20;

    // 0x141f4531d: imul r9, rsi
    r9 = t21;

    // 0x141f4532b: mov rdi, r14
    rdi = v4780;

    // 0x141f4532e: xor rdi, rsi
    rdi = t22;

    // 0x141f45331: imul rdi, rsi
    rdi = t23;

    // 0x141f45335: mov rcx, rdi
    rcx = v4850;

    // 0x141f45338: shr rcx, 0x3c
    rcx = t24;

    // 0x141f4533c: mov rdx, rdi
    rdx = v4850;

    // 0x141f4533f: shr rdx, 0x20
    rdx = t25;

    // 0x141f45343: shr rdx, cl
    rdx = t26;

    // 0x141f45346: xor rdx, rdi
    rdx = t27;

    // 0x141f45349: imul rdx, rsi
    rdx = t28;

    // 0x141f4534d: xor r9, rdx
    r9 = t29;

    // 0x141f4535a: xor rdi, r9
    rdi = t30;

    // 0x141f45367: mov r8, r14
    r8 = v4780;

    // 0x141f4536a: xor r8, rsi
    r8 = t31;

    // 0x141f4536d: imul r8, rsi
    r8 = t32;

    // 0x141f45371: mov rcx, r8
    rcx = v4917;

    // 0x141f45374: shr rcx, 0x3c
    rcx = t33;

    // 0x141f45378: mov r9, r8
    r9 = v4917;

    // 0x141f4537b: shr r9, 0x20
    r9 = t34;

    // 0x141f4537f: shr r9, cl
    r9 = t35;

    // 0x141f45382: xor r9, r8
    r9 = t36;

    // 0x141f45385: imul r9, rsi
    r9 = t37;

    // 0x141f45389: xor r9, rdx
    r9 = t38;

    // 0x141f45396: mov r8, r14
    r8 = v4780;

    // 0x141f45399: xor r8, rsi
    r8 = t39;

    // 0x141f4539c: imul r8, rsi
    r8 = t40;

    // 0x141f453a0: mov rcx, r8
    rcx = v4975;

    // 0x141f453a3: shr rcx, 0x3c
    rcx = t41;

    // 0x141f453a7: mov r10, r8
    r10 = v4975;

    // 0x141f453aa: shr r10, 0x20
    r10 = t42;

    // 0x141f453ae: shr r10, cl
    r10 = t43;

    // 0x141f453bb: xor rcx, r9
    rcx = t44;

    // 0x141f453be: or rcx, rdi
    rcx = t45;

    // 0x141f453c1: xor r10, r8
    r10 = t46;

    // 0x141f453c4: imul r10, rsi
    r10 = t47;

    // 0x141f453c8: xor r10, rdx
    r10 = t48;

    // 0x141f453d5: xor rsi, r10
    rsi = t49;

    // 0x141f453d8: mov r13, r12
    r13 = v4177;

    // 0x141f453de: mov rdi, r11
    rdi = v4213;

    // 0x141f453fb: or rsi, rcx
    rsi = t50;

    // 0x141f45403: sete al
    rax = t51;

    // 0x141f45408: mov r12, rax
    r12 = v5096;

    // 0x141f4541c: mov rdi, r14
    rdi = v4780;

    // 0x141f4541f: xor rdi, rsi
    rdi = t52;

    // 0x141f45422: imul rdi, rsi
    rdi = t53;

    // 0x141f45426: mov rcx, rdi
    rcx = v5127;

    // 0x141f45429: shr rcx, 0x3c
    rcx = t54;

    // 0x141f4542d: mov rax, rdi
    rax = v5127;

    // 0x141f45430: shr rax, 0x20
    rax = t55;

    // 0x141f45434: shr rax, cl
    rax = t56;

    // 0x141f45437: xor rax, rdi
    rax = t57;

    // 0x141f4543a: imul rax, rsi
    rax = t58;

    // 0x141f4543e: xor rax, rdx
    rax = t59;

    // 0x141f45445: mov rcx, rax
    rcx = v5167;

    // 0x141f45448: sub rcx, rbx
    rcx = t60;

    // 0x141f4544b: sub rcx, r9
    rcx = v5187;

    // 0x141f45458: add r8, rcx
    r8 = t61;

    // 0x141f45465: mov rax, qword ptr [rbp - 0xb0]
    rax = v3188;

    // 0x141f4546c: mov rdi, rax
    rdi = v5215;

    // 0x141f4546f: xor rdi, rsi
    rdi = t62;

    // 0x141f45472: imul rdi, rsi
    rdi = t63;

    // 0x141f45476: mov rcx, rdi
    rcx = v5226;

    // 0x141f45479: shr rcx, 0x3c
    rcx = t64;

    // 0x141f4547d: mov rdx, rdi
    rdx = v5226;

    // 0x141f45480: shr rdx, 0x20
    rdx = t65;

    // 0x141f45484: shr rdx, cl
    rdx = t66;

    // 0x141f45487: xor rdx, rdi
    rdx = t67;

    // 0x141f45494: mov r11, rax
    r11 = v5215;

    // 0x141f45497: xor r11, r10
    r11 = t68;

    // 0x141f4549a: imul r11, r10
    r11 = t69;

    // 0x141f4549e: mov rcx, r11
    rcx = v5273;

    // 0x141f454a1: shr rcx, 0x3c
    rcx = t70;

    // 0x141f454a5: mov rdi, r11
    rdi = v5273;

    // 0x141f454a8: shr rdi, 0x20
    rdi = t71;

    // 0x141f454ac: shr rdi, cl
    rdi = t72;

    // 0x141f454af: imul rdx, rsi
    rdx = t73;

    // 0x141f454b3: xor rdi, r11
    rdi = t74;

    // 0x141f454b6: imul rdi, r10
    rdi = t75;

    // 0x141f454ba: xor rdi, rdx
    rdi = t76;

    // 0x141f454c7: mov r10, rax
    r10 = v5215;

    // 0x141f454ca: mov r14, rax
    r14 = v5215;

    // 0x141f454cd: xor r10, rsi
    r10 = t77;

    // 0x141f454d0: imul r10, rsi
    r10 = t78;

    // 0x141f454d4: mov rcx, r10
    rcx = v5337;

    // 0x141f454d7: shr rcx, 0x3c
    rcx = t79;

    // 0x141f454db: mov r11, r10
    r11 = v5337;

    // 0x141f454de: shr r11, 0x20
    r11 = t80;

    // 0x141f454e2: shr r11, cl
    r11 = t81;

    // 0x141f454ef: xor rcx, rdi
    rcx = t82;

    // 0x141f454f2: xor r11, r10
    r11 = t83;

    // 0x141f454f5: imul r11, rsi
    r11 = t84;

    // 0x141f454f9: xor r11, rdx
    r11 = t85;

    // 0x141f45506: xor rsi, r11
    rsi = t86;

    // 0x141f4550d: mov rax, qword ptr [rbp - 8]
    rax = v2852;

    // 0x141f4551f: lea r10, [rdi + rbx]
    r10 = v4820;

    // 0x141f4553c: or rsi, rcx
    rsi = t87;

    // 0x141f4553f: sete sil
    rsi = t88;

    // 0x141f45543: and sil, al
    rsi = t89;

    // 0x141f45550: mov rax, r14
    rax = v5328;

    // 0x141f45553: xor r14, r11
    r14 = t90;

    // 0x141f45556: imul r14, r11
    r14 = t91;

    // 0x141f4555a: mov rcx, r14
    rcx = v5486;

    // 0x141f4555d: shr rcx, 0x3c
    rcx = t92;

    // 0x141f45561: mov r12, r14
    r12 = v5486;

    // 0x141f45564: shr r12, 0x20
    r12 = t93;

    // 0x141f45568: shr r12, cl
    r12 = t94;

    // 0x141f4556b: xor r12, r14
    r12 = t95;

    // 0x141f4556e: imul r12, r11
    r12 = t96;

    // 0x141f45572: xor r12, rdx
    r12 = t97;

    // 0x141f45588: sete r11b
    r11 = t98;

    // 0x141f45593: mov r14, r11
    r14 = v5549;

    // 0x141f455a4: mov r11, rax
    r11 = v5477;

    // 0x141f455a7: xor r11, rsi
    r11 = t99;

    // 0x141f455aa: imul r11, rsi
    r11 = t100;

    // 0x141f455ae: mov rcx, r11
    rcx = v5580;

    // 0x141f455b1: shr rcx, 0x3c
    rcx = t101;

    // 0x141f455b5: mov rax, r11
    rax = v5580;

    // 0x141f455b8: shr rax, 0x20
    rax = t102;

    // 0x141f455bc: shr rax, cl
    rax = t103;

    // 0x141f455bf: xor rax, r11
    rax = t104;

    // 0x141f455c2: imul rax, rsi
    rax = t105;

    // 0x141f455c6: xor rax, rdx
    rax = t106;

    // 0x141f455cd: mov rcx, rax
    rcx = v5620;

    // 0x141f455d0: sub rcx, rbx
    rcx = t107;

    // 0x141f455d3: sub rcx, r9
    rcx = v5640;

    // 0x141f455d6: sub rcx, r8
    rcx = v5648;

    // 0x141f455d9: sub rcx, rdi
    rcx = v5656;

    // 0x141f455e6: add rdx, rcx
    rdx = t108;

    // 0x141f455f5: add r10, rax
    r10 = v5430;

    // 0x141f4560f: mov r10, r15
    r10 = v4307;

    // 0x141f45612: xor r10, rsi
    r10 = v5717;

    // 0x141f45619: mov rcx, r10
    rcx = v5728;

    // 0x141f45620: mov r12, r10
    r12 = v5728;

    // 0x141f45637: mov r10, r15
    r10 = v4307;

    // 0x141f4563a: xor r10, r11
    r10 = v5764;

    // 0x141f45641: mov rcx, r10
    rcx = v5775;

    // 0x141f45648: mov rax, r10
    rax = v5775;

    // 0x141f4566a: mov r10, r15
    r10 = v4307;

    // 0x141f4566d: xor r10, rsi
    r10 = v5826;

    // 0x141f45674: mov rcx, r10
    rcx = v5837;

    // 0x141f4567b: mov r11, r10
    r11 = v5837;

    // 0x141f456b6: xor r15, rsi
    r15 = v5909;

    // 0x141f456bd: mov rcx, r15
    rcx = v5918;

    // 0x141f456c4: mov r11, r15
    r11 = v5918;

    // 0x141f456e5: mov r15, qword ptr [rbp - 0x30]
    r15 = v3730;

    // 0x141f456ec: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3481;

    // 0x141f4570f: mov r14, rax
    r14 = v6015;

    // 0x141f4571c: mov r10, qword ptr [rbp - 0x20]
    r10 = v3762;

    // 0x141f45720: xor r10, rax
    r10 = v6024;

    // 0x141f45727: mov rcx, r10
    rcx = v6035;

    // 0x141f4572e: mov r11, r10
    r11 = v6035;

    // 0x141f4574e: mov rax, r11
    rax = v6093;

    // 0x141f45754: sub rax, r9
    rax = v6113;

    // 0x141f45757: sub rax, r8
    rax = v6121;

    // 0x141f4575a: sub rax, rdi
    rax = v6129;

    // 0x141f4575d: sub rax, rdx
    rax = v6137;

    // 0x141f45760: sub rax, r13
    rax = v6145;

    // 0x141f45770: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3080;

    // 0x141f4577a: add rbx, qword ptr [rbp - 0x48]
    rbx = v6173;

    // 0x141f4577e: add rbx, qword ptr [rbp - 8]
    rbx = v6181;

    // 0x141f45782: add rbx, r13
    rbx = v6189;

    // 0x141f45796: add rax, rcx
    rax = v6207;

    // 0x141f457aa: mov r13, rsi
    r13 = v5978;

    // 0x141f457ad: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3102;

    // 0x141f457b4: sub rdx, rdi
    rdx = t109;

    // 0x141f457c1: add rdx, rax
    rdx = t110;

    // 0x141f457cb: mov r14, qword ptr [rbp - 0x28]
    r14 = v3619;

    // 0x141f457cf: mov rcx, r14
    rcx = v6280;

    // 0x141f457d2: mov r15, qword ptr [rbp - 0x50]
    r15 = v4661;

    // 0x141f457d6: or rcx, r15
    rcx = v6282;

    // 0x141f457dd: imul rcx, rdx
    rcx = v6261;

    // 0x141f457e5: add rdi, rcx
    rdi = t111;

    // 0x141f457ec: mov r12, qword ptr [rbp - 0x88]
    r12 = v3227;

    // 0x141f457f3: sub r12, rdi
    r12 = t112;

    // 0x141f457f6: add r12, rax
    r12 = t113;

    // 0x141f45807: mov rax, r15
    rax = v6284;

    // 0x141f45818: mov rcx, rax
    rcx = v6366;

    // 0x141f4581b: mov rax, qword ptr [rbp - 0x40]
    rax = v3175;

    // 0x141f4581f: add rcx, rax
    rcx = v6372;

    // 0x141f4583a: add rax, qword ptr [rbp - 0x60]
    rax = t114;

    // 0x141f4583e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5442;

    // 0x141f4584a: sub rax, rdx
    rax = v6411;

    // 0x141f45857: add rdx, rax
    rdx = t115;

    // 0x141f4585a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5549;

    // 0x141f45866: or r11, rcx
    r11 = v6419;

    // 0x141f45876: or r8, qword ptr [rbp - 0x90]
    r8 = v2916;

    // 0x141f45887: lea rsi, [rbx + rax]
    rsi = v6498;

    // 0x141f4588b: imul rsi, r14
    rsi = v6500;

    // 0x141f45896: mov rax, qword ptr [rbp - 0x80]
    rax = v4545;

    // 0x141f458b3: imul r14, rcx
    r14 = v6534;

    // 0x141f458ba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5167;

    // 0x141f458be: sub rdx, rax
    rdx = t116;

    // 0x141f458cb: add rcx, rdx
    rcx = t117;

    // 0x141f458db: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5096;

    // 0x141f458f0: sub rax, rcx
    rax = v6611;

    // 0x141f45903: mov r10, qword ptr [rbp - 0x18]
    r10 = v5987;

    // 0x141f45907: or r8, r10
    r8 = v6491;

    // 0x141f4590a: or r8, rdi
    r8 = v6647;

    // 0x141f4590d: or r8, r11
    r8 = v6654;

    // 0x141f4592b: mov rax, qword ptr [rbp - 0xb8]
    rax = v5053;

    // 0x141f4593a: sub rbx, rdx
    rbx = v6683;

    // 0x141f45948: sub rbx, r15
    rbx = v6718;

    // 0x141f45964: mov r9, r11
    r9 = v6471;

    // 0x141f45967: or r9, rdi
    r9 = v6594;

    // 0x141f4596e: mov rax, qword ptr [rbp - 0x48]
    rax = v6304;

    // 0x141f45972: add rax, r12
    rax = v6806;

    // 0x141f45975: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6261;

    // 0x141f4597c: sub rdi, rax
    rdi = t118;

    // 0x141f45989: mov r11, r13
    r11 = v6247;

    // 0x141f4598f: mov rdx, rdi
    rdx = v6818;

    // 0x141f45996: mov rcx, rsi
    rcx = v6830;

    // 0x141f45999: mov r15, qword ptr [rbp - 0x68]
    r15 = v6319;

    // 0x141f4599d: sub rcx, r15
    rcx = t119;

    // 0x141f459a0: sub rcx, r12
    rcx = v6847;

    // 0x141f459a3: sub rcx, rdx
    rcx = v6855;

    // 0x141f459b0: add rax, rcx
    rax = t120;

    // 0x141f459b3: add r12, r15
    r12 = v6845;

    // 0x141f459b6: sub rdi, rdx
    rdi = v6818;

    // 0x141f459b9: add r12, rdx
    r12 = v6881;

    // 0x141f459c0: mov r13, r10
    r13 = v6645;

    // 0x141f459c3: sub rdi, rax
    rdi = v6889;

    // 0x141f459c6: add r12, rax
    r12 = v6897;

    // 0x141f459d3: add rax, r12
    rax = t121;

    // 0x141f459d6: mov r10, qword ptr [rbp - 0x20]
    r10 = v6064;

    // 0x141f459de: add rax, rdi
    rax = v6929;

    // 0x141f459e1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x141f459e8: mov rdx, qword ptr [rbp - 8]
    rdx = v6219;

    // 0x141f45a00: mov rdi, r11
    rdi = v6828;

    // 0x141f45a03: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3149;

    // 0x141f45a0a: sub rbx, rax
    rbx = t122;

    // 0x141f45a17: add rbx, rcx
    rbx = t123;

    // 0x141f45a1a: mov r15, qword ptr [rbp - 0x78]
    r15 = v6286;

    // 0x141f45a1e: mov rdx, r15
    rdx = v7008;

    // 0x141f45a21: imul rdx, rbx
    rdx = v7000;

    // 0x141f45a25: add rax, rdx
    rax = t124;

    // 0x141f45a28: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3162;

    // 0x141f45a2f: sub r12, rax
    r12 = t125;

    // 0x141f45a32: add r12, rcx
    r12 = t126;

    // 0x141f45a35: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5053;

    // 0x141f45a40: add rdx, r12
    rdx = v7012;

    // 0x141f45a43: sub rbx, rdx
    rbx = t127;

    // 0x141f45a46: mov rcx, rbx
    rcx = v7056;

    // 0x141f45a4d: sub rsi, rax
    rsi = t128;

    // 0x141f45a50: sub rsi, r12
    rsi = v7070;

    // 0x141f45a53: sub rsi, rcx
    rsi = v7078;

    // 0x141f45a60: add rdx, rsi
    rdx = t129;

    // 0x141f45a63: add r12, rax
    r12 = v7016;

    // 0x141f45a66: sub rbx, rcx
    rbx = v7056;

    // 0x141f45a69: add r12, rcx
    r12 = v7104;

    // 0x141f45a70: sub rbx, rdx
    rbx = v7112;

    // 0x141f45a73: add r12, rdx
    r12 = v7120;

    // 0x141f45a80: add rax, r12
    rax = t130;

    // 0x141f45a87: add rax, rbx
    rax = v7150;

    // 0x141f45a8a: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x141f45abd: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2792;

    // 0x141f45ac7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3188;

    // 0x141f45ace: sub rdx, rbx
    rdx = t131;

    // 0x141f45adb: add rdx, r13
    rdx = t132;

    // 0x141f45ade: mov rsi, r15
    rsi = v7008;

    // 0x141f45ae1: imul rsi, rdx
    rsi = v7233;

    // 0x141f45ae5: mov r10, qword ptr [rbp - 0x100]
    r10 = v3240;

    // 0x141f45aec: and rcx, r10
    rcx = t133;

    // 0x141f45aef: sub rcx, rbx
    rcx = t134;

    // 0x141f45af2: sub rcx, rsi
    rcx = t135;

    // 0x141f45af5: add rcx, r13
    rcx = t136;

    // 0x141f45afc: lea r13, [rsi + rcx]
    r13 = v7243;

    // 0x141f45b00: add rsi, rax
    rsi = t137;

    // 0x141f45b10: sub rax, rsi
    rax = t138;

    // 0x141f45b13: sub rax, rcx
    rax = v7303;

    // 0x141f45b16: sub rdx, r13
    rdx = t139;

    // 0x141f45b19: mov rcx, rdx
    rcx = v7319;

    // 0x141f45b20: sub rax, rcx
    rax = v7311;

    // 0x141f45b2d: add rsi, rax
    rsi = t140;

    // 0x141f45b30: add rbx, r13
    rbx = t141;

    // 0x141f45b33: sub rdx, rcx
    rdx = v7319;

    // 0x141f45b36: add rbx, rcx
    rbx = v7351;

    // 0x141f45b39: mov r13, qword ptr [rbp - 0x18]
    r13 = v5987;

    // 0x141f45b41: sub rdx, rsi
    rdx = v7359;

    // 0x141f45b44: add rbx, rsi
    rbx = v7367;

    // 0x141f45b51: add rax, rbx
    rax = t142;

    // 0x141f45b54: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6064;

    // 0x141f45b5c: add rax, rdx
    rax = v7399;

    // 0x141f45b67: mov rax, qword ptr [rbp - 0x108]
    rax = v3131;

    // 0x141f45b6e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3201;

    // 0x141f45b75: sub rcx, rax
    rcx = t143;

    // 0x141f45b78: or r8, rbx
    r8 = v6661;

    // 0x141f45b7b: imul r8, rcx
    r8 = v7436;

    // 0x141f45b7f: add r8, rax
    r8 = t144;

    // 0x141f45b8c: mov rax, qword ptr [rbp - 0x118]
    rax = v3214;

    // 0x141f45b93: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3253;

    // 0x141f45b9a: sub rsi, rax
    rsi = t145;

    // 0x141f45b9d: imul r15, rsi
    r15 = v7480;

    // 0x141f45ba7: shr r10, cl
    r10 = t146;

    // 0x141f45baa: sub r10, rax
    r10 = t147;

    // 0x141f45bad: sub r10, r15
    r10 = t148;

    // 0x141f45bb4: add r10, r15
    r10 = v7488;

    // 0x141f45bb7: add rax, r10
    rax = t149;

    // 0x141f45bba: mov rcx, rsi
    rcx = v7480;

    // 0x141f45bbd: sub rcx, r10
    rcx = t150;

    // 0x141f45bc4: add rax, r9
    rax = v7542;

    // 0x141f45bc7: add r10, r9
    r10 = v7534;

    // 0x141f45bca: sub rcx, r9
    rcx = v7552;

    // 0x141f45bcd: neg r10
    r10 = t151;

    // 0x141f45bd4: add rax, r10
    rax = v7564;

    // 0x141f45bd7: sub rcx, r10
    rcx = v7580;

    // 0x141f45bde: add rcx, rax
    rcx = v7600;

    // 0x141f45be9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6534;

    // 0x141f45bed: mov rax, qword ptr [rbp - 0xe0]
    rax = v6596;

    // 0x141f45bf4: sub rcx, rax
    rcx = v7639;

    // 0x141f45bfe: add r14, rax
    r14 = v7659;

    // 0x141f45c01: mov rax, qword ptr [rbp - 0xd8]
    rax = v6668;

    // 0x141f45c08: sub rcx, rax
    rcx = v7651;

    // 0x141f45c0b: add r14, rax
    r14 = v7667;

    // 0x141f45c1f: add rax, rcx
    rax = v7695;

    // 0x141f45c2a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6421;

    // 0x141f45c2e: add rdx, qword ptr [rbp - 0x38]
    rdx = v4732;

    // 0x141f45c32: mov rax, qword ptr [rbp - 0x30]
    rax = v6093;

    // 0x141f45c39: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6456;

    // 0x141f45c3d: sub rax, rsi
    rax = v7738;

    // 0x141f45c40: mov rcx, rax
    rcx = v7748;

    // 0x141f45c57: add rdx, rsi
    rdx = v7768;

    // 0x141f45c6b: add rcx, rax
    rcx = v7786;

    // 0x141f45c76: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6778;

    // 0x141f45c7a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6749;

    // 0x141f45c7e: sub rsi, rdx
    rsi = v7819;

    // 0x141f45c92: sub rsi, rax
    rsi = v7821;

    // 0x141f45ca6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6374;

    // 0x141f45cb4: add rcx, qword ptr [rbp - 0x28]
    rcx = v7867;

    // 0x141f45cb8: add rcx, qword ptr [rbp - 0x80]
    rcx = v7875;

    // 0x141f45cbc: add rcx, rdx
    rcx = v7883;

    // 0x141f45cbf: add rcx, rax
    rcx = v7891;

    // 0x141f45cc2: add rcx, rsi
    rcx = v7899;

    // 0x141f45cdd: pop rbp
    rbp = v2057;

    // 0x142219893: mov rbp, rsp
    rbp = v7946;

    // 0x14221989d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7798;

    // 0x1422198c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422198fe: imul rsi, rdx
    rsi = v8045;

    // 0x142219905: mov r9, rdi
    r9 = v8057;

    // 0x14221994f: add r9, rsi
    r9 = v8065;

    // 0x14221997a: sub rdi, rsi
    rdi = v8186;

    // 0x14221998a: mov r14, rcx
    r14 = v8204;

    // 0x1422199cb: sub rsi, rdi
    rsi = v8263;

    // 0x1422199db: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1422199ed: add rcx, rdi
    rcx = v8302;

    // 0x1422199fd: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142219a09: mov r13, r9
    r13 = v8175;

    // 0x142219a10: add rdi, r8
    rdi = v8320;

    // 0x142219a21: mov r10, rsi
    r10 = v8328;

    // 0x142219a24: xor r10, r8
    r10 = t152;

    // 0x142219a27: imul r10, r8
    r10 = t153;

    // 0x142219a2b: mov rcx, r10
    rcx = v8377;

    // 0x142219a2e: shr rcx, 0x3c
    rcx = t154;

    // 0x142219a32: mov r9, r10
    r9 = v8377;

    // 0x142219a35: shr r9, 0x20
    r9 = t155;

    // 0x142219a39: shr r9, cl
    r9 = t156;

    // 0x142219a46: mov rbx, rsi
    rbx = v8328;

    // 0x142219a49: xor rbx, r11
    rbx = t157;

    // 0x142219a4c: imul rbx, r11
    rbx = t158;

    // 0x142219a50: mov rcx, rbx
    rcx = v8417;

    // 0x142219a53: shr rcx, 0x3c
    rcx = t159;

    // 0x142219a57: mov rdi, rbx
    rdi = v8417;

    // 0x142219a5a: shr rdi, 0x20
    rdi = t160;

    // 0x142219a5e: shr rdi, cl
    rdi = t161;

    // 0x142219a61: xor r9, r10
    r9 = t162;

    // 0x142219a64: imul r9, r8
    r9 = t163;

    // 0x142219a68: xor rdi, rbx
    rdi = t164;

    // 0x142219a6b: imul rdi, r11
    rdi = t165;

    // 0x142219a6f: xor r9, rdi
    r9 = t166;

    // 0x142219a7c: add r8, r9
    r8 = t167;

    // 0x142219a89: mov r10, rsi
    r10 = v8328;

    // 0x142219a8c: xor r10, r9
    r10 = t168;

    // 0x142219a8f: imul r10, r9
    r10 = t169;

    // 0x142219a93: mov rcx, r10
    rcx = v8496;

    // 0x142219a96: shr rcx, 0x3c
    rcx = t170;

    // 0x142219a9a: mov r11, r10
    r11 = v8496;

    // 0x142219a9d: shr r11, 0x20
    r11 = t171;

    // 0x142219aa1: shr r11, cl
    r11 = t172;

    // 0x142219aa4: xor r11, r10
    r11 = t173;

    // 0x142219aa7: imul r11, r9
    r11 = t174;

    // 0x142219aab: xor r11, rdi
    r11 = t175;

    // 0x142219ab8: xor r9, r11
    r9 = t176;

    // 0x142219ac5: mov r11, rsi
    r11 = v8328;

    // 0x142219ac8: xor r11, r10
    r11 = t177;

    // 0x142219acb: imul r11, r10
    r11 = t178;

    // 0x142219acf: mov rcx, r11
    rcx = v8563;

    // 0x142219ad2: shr rcx, 0x3c
    rcx = t179;

    // 0x142219ad6: mov rbx, r11
    rbx = v8563;

    // 0x142219ad9: shr rbx, 0x20
    rbx = t180;

    // 0x142219add: shr rbx, cl
    rbx = t181;

    // 0x142219ae0: xor rbx, r11
    rbx = t182;

    // 0x142219ae3: imul rbx, r10
    rbx = t183;

    // 0x142219ae7: xor rbx, rdi
    rbx = t184;

    // 0x142219af4: xor rcx, rbx
    rcx = t185;

    // 0x142219b04: or rcx, r9
    rcx = t186;

    // 0x142219b07: sete bl
    rbx = t187;

    // 0x142219b14: xor rsi, r9
    rsi = t188;

    // 0x142219b17: imul rsi, r9
    rsi = t189;

    // 0x142219b1b: mov rcx, rsi
    rcx = v8659;

    // 0x142219b1e: shr rcx, 0x3c
    rcx = t190;

    // 0x142219b22: mov r10, rsi
    r10 = v8659;

    // 0x142219b25: shr r10, 0x20
    r10 = t191;

    // 0x142219b29: shr r10, cl
    r10 = t192;

    // 0x142219b2c: xor r10, rsi
    r10 = t193;

    // 0x142219b2f: imul r10, r9
    r10 = t194;

    // 0x142219b33: xor r10, rdi
    r10 = t195;

    // 0x142219b45: sete sil
    rsi = t196;

    // 0x142219b49: and esi, ebx
    rsi = t197;

    // 0x142219b4b: imul rsi, r8
    rsi = t198;

    // 0x142219b4f: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142219b61: mov r9, r13
    r9 = v8737;

    // 0x142219b64: xor r9, r8
    r9 = t199;

    // 0x142219b67: imul r9, r8
    r9 = t200;

    // 0x142219b6b: mov rcx, r9
    rcx = v8750;

    // 0x142219b6e: shr rcx, 0x3c
    rcx = t201;

    // 0x142219b72: mov rdi, r9
    rdi = v8750;

    // 0x142219b75: shr rdi, 0x20
    rdi = t202;

    // 0x142219b79: shr rdi, cl
    rdi = t203;

    // 0x142219b86: mov r11, r13
    r11 = v8737;

    // 0x142219b89: xor r11, r10
    r11 = t204;

    // 0x142219b8c: imul r11, r10
    r11 = t205;

    // 0x142219b90: mov rcx, r11
    rcx = v8790;

    // 0x142219b93: shr rcx, 0x3c
    rcx = t206;

    // 0x142219b97: mov rbx, r11
    rbx = v8790;

    // 0x142219b9a: shr rbx, 0x20
    rbx = t207;

    // 0x142219b9e: shr rbx, cl
    rbx = t208;

    // 0x142219ba1: xor rdi, r9
    rdi = t209;

    // 0x142219ba4: imul rdi, r8
    rdi = t210;

    // 0x142219ba8: xor rbx, r11
    rbx = t211;

    // 0x142219bab: imul rbx, r10
    rbx = t212;

    // 0x142219baf: xor rbx, rdi
    rbx = t213;

    // 0x142219bbc: xor r8, rbx
    r8 = t214;

    // 0x142219bc9: mov r10, r13
    r10 = v8737;

    // 0x142219bcc: xor r10, r9
    r10 = t215;

    // 0x142219bcf: imul r10, r9
    r10 = t216;

    // 0x142219bd3: mov rcx, r10
    rcx = v8868;

    // 0x142219bd6: shr rcx, 0x3c
    rcx = t217;

    // 0x142219bda: mov r11, r10
    r11 = v8868;

    // 0x142219bdd: shr r11, 0x20
    r11 = t218;

    // 0x142219be1: shr r11, cl
    r11 = t219;

    // 0x142219be4: xor r11, r10
    r11 = t220;

    // 0x142219be7: imul r11, r9
    r11 = t221;

    // 0x142219beb: xor r11, rdi
    r11 = t222;

    // 0x142219bf8: xor r9, r11
    r9 = t223;

    // 0x142219c05: mov r11, r13
    r11 = v8737;

    // 0x142219c08: xor r11, r10
    r11 = t224;

    // 0x142219c0b: imul r11, r10
    r11 = t225;

    // 0x142219c0f: mov rcx, r11
    rcx = v8935;

    // 0x142219c12: shr rcx, 0x3c
    rcx = t226;

    // 0x142219c16: mov rbx, r11
    rbx = v8935;

    // 0x142219c19: shr rbx, 0x20
    rbx = t227;

    // 0x142219c1d: shr rbx, cl
    rbx = t228;

    // 0x142219c20: or r9, r8
    r9 = t229;

    // 0x142219c23: xor rbx, r11
    rbx = t230;

    // 0x142219c26: imul rbx, r10
    rbx = t231;

    // 0x142219c2a: xor rbx, rdi
    rbx = t232;

    // 0x142219c37: xor rcx, rbx
    rcx = t233;

    // 0x142219c49: sub r8, rsi
    r8 = t234;

    // 0x142219c4c: add r8, 0x96a66
    r8 = t235;

    // 0x142219c5b: imul r8, r10
    r8 = v9017;

    // 0x142219c5f: or rcx, r9
    rcx = t236;

    // 0x142219c67: sete cl
    rcx = t237;

    // 0x142219c6e: and ecx, edx
    rcx = t238;

    // 0x142219c70: mov r10, rcx
    r10 = v9058;

    // 0x142219c81: mov r9, r13
    r9 = v8737;

    // 0x142219c84: xor r9, rdx
    r9 = t239;

    // 0x142219c87: imul r9, rdx
    r9 = t240;

    // 0x142219c8b: mov rcx, r9
    rcx = v9089;

    // 0x142219c8e: shr rcx, 0x3c
    rcx = t241;

    // 0x142219c92: mov r11, r9
    r11 = v9089;

    // 0x142219c95: shr r11, 0x20
    r11 = t242;

    // 0x142219c99: shr r11, cl
    r11 = t243;

    // 0x142219c9c: xor r11, r9
    r11 = t244;

    // 0x142219c9f: imul r11, rdx
    r11 = t245;

    // 0x142219ca3: xor r11, rdi
    r11 = t246;

    // 0x142219cad: add r8, rsi
    r8 = t247;

    // 0x142219cb0: mov rcx, r11
    rcx = v9129;

    // 0x142219cb3: sub rcx, r8
    rcx = t248;

    // 0x142219cc0: add r14, rcx
    r14 = t249;

    // 0x142219cc3: mov r11, r12
    r11 = v7170;

    // 0x142219cca: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7455;

    // 0x142219cdc: mov r9, rdx
    r9 = v9188;

    // 0x142219cdf: xor r9, rsi
    r9 = t250;

    // 0x142219ce2: imul r9, rsi
    r9 = t251;

    // 0x142219ce6: mov rcx, r9
    rcx = v9201;

    // 0x142219ce9: shr rcx, 0x3c
    rcx = t252;

    // 0x142219ced: mov rdi, r9
    rdi = v9201;

    // 0x142219cf0: shr rdi, 0x20
    rdi = t253;

    // 0x142219cf4: shr rdi, cl
    rdi = t254;

    // 0x142219cf7: imul r14, r10
    r14 = t255;

    // 0x142219cfb: add r14, r8
    r14 = t256;

    // 0x142219cfe: xor rdi, r9
    rdi = t257;

    // 0x142219d01: imul rdi, rsi
    rdi = t258;

    // 0x142219d0f: mov r9, rdx
    r9 = v9188;

    // 0x142219d12: xor r9, r8
    r9 = t259;

    // 0x142219d15: imul r9, r8
    r9 = t260;

    // 0x142219d19: mov rcx, r9
    rcx = v9264;

    // 0x142219d1c: shr rcx, 0x3c
    rcx = t261;

    // 0x142219d20: mov rsi, r9
    rsi = v9264;

    // 0x142219d23: shr rsi, 0x20
    rsi = t262;

    // 0x142219d27: shr rsi, cl
    rsi = t263;

    // 0x142219d2a: xor rsi, r9
    rsi = t264;

    // 0x142219d2d: imul rsi, r8
    rsi = t265;

    // 0x142219d31: xor rdi, rsi
    rdi = t266;

    // 0x142219d3e: mov r9, rdx
    r9 = v9188;

    // 0x142219d41: xor r9, r8
    r9 = t267;

    // 0x142219d44: imul r9, r8
    r9 = t268;

    // 0x142219d48: mov rcx, r9
    rcx = v9322;

    // 0x142219d4b: shr rcx, 0x3c
    rcx = t269;

    // 0x142219d4f: mov r10, r9
    r10 = v9322;

    // 0x142219d52: shr r10, 0x20
    r10 = t270;

    // 0x142219d56: shr r10, cl
    r10 = t271;

    // 0x142219d63: xor rcx, rdi
    rcx = t272;

    // 0x142219d66: mov rdi, rcx
    rdi = v9353;

    // 0x142219d70: xor r10, r9
    r10 = t273;

    // 0x142219d73: imul r10, r8
    r10 = t274;

    // 0x142219d77: xor r10, rsi
    r10 = t275;

    // 0x142219d84: xor r8, r10
    r8 = t276;

    // 0x142219d9d: sub r12, r14
    r12 = t277;

    // 0x142219dab: mov rcx, rdi
    rcx = v9360;

    // 0x142219dae: or rcx, r8
    rcx = t278;

    // 0x142219db1: sete bl
    rbx = t279;

    // 0x142219dc0: mov rdi, rdx
    rdi = v9188;

    // 0x142219dc3: xor rdi, rax
    rdi = t280;

    // 0x142219dc6: imul rdi, rax
    rdi = t281;

    // 0x142219dca: mov rcx, rdi
    rcx = v9476;

    // 0x142219dcd: shr rcx, 0x3c
    rcx = t282;

    // 0x142219dd1: mov r8, rdi
    r8 = v9476;

    // 0x142219dd4: shr r8, 0x20
    r8 = t283;

    // 0x142219dd8: shr r8, cl
    r8 = t284;

    // 0x142219ddb: xor r8, rdi
    r8 = t285;

    // 0x142219dde: imul r8, rax
    r8 = t286;

    // 0x142219de2: xor r8, rsi
    r8 = t287;

    // 0x142219def: xor rax, r8
    rax = t288;

    // 0x142219dfe: sete cl
    rcx = t289;

    // 0x142219e06: mov rdi, rcx
    rdi = v9549;

    // 0x142219e17: xor rdx, rax
    rdx = t290;

    // 0x142219e1a: imul rdx, rax
    rdx = t291;

    // 0x142219e1e: mov rcx, rdx
    rcx = v9578;

    // 0x142219e21: shr rcx, 0x3c
    rcx = t292;

    // 0x142219e25: mov r8, rdx
    r8 = v9578;

    // 0x142219e28: shr r8, 0x20
    r8 = t293;

    // 0x142219e2c: shr r8, cl
    r8 = t294;

    // 0x142219e2f: xor r8, rdx
    r8 = t295;

    // 0x142219e32: imul r8, rax
    r8 = t296;

    // 0x142219e36: xor r8, rsi
    r8 = t297;

    // 0x142219e40: mov rdx, r8
    rdx = v9618;

    // 0x142219e43: sub rdx, r14
    rdx = t298;

    // 0x142219e46: sub rdx, r12
    rdx = v9638;

    // 0x142219e49: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x142219e57: mov r10, rax
    r10 = v9654;

    // 0x142219e5a: xor r10, rsi
    r10 = t299;

    // 0x142219e5d: imul r10, rsi
    r10 = t300;

    // 0x142219e61: mov rcx, r10
    rcx = v9667;

    // 0x142219e64: shr rcx, 0x3c
    rcx = t301;

    // 0x142219e68: mov r8, r10
    r8 = v9667;

    // 0x142219e6b: shr r8, 0x20
    r8 = t302;

    // 0x142219e6f: shr r8, cl
    r8 = t303;

    // 0x142219e7c: add r9, rdx
    r9 = t304;

    // 0x142219e7f: xor r8, r10
    r8 = t305;

    // 0x142219e82: imul r8, rsi
    r8 = t306;

    // 0x142219e90: mov rsi, rax
    rsi = v9654;

    // 0x142219e93: xor rsi, rdx
    rsi = t307;

    // 0x142219e96: imul rsi, rdx
    rsi = t308;

    // 0x142219e9a: mov rcx, rsi
    rcx = v9728;

    // 0x142219e9d: shr rcx, 0x3c
    rcx = t309;

    // 0x142219ea1: mov r10, rsi
    r10 = v9728;

    // 0x142219ea4: shr r10, 0x20
    r10 = t310;

    // 0x142219ea8: shr r10, cl
    r10 = t311;

    // 0x142219eab: xor r10, rsi
    r10 = t312;

    // 0x142219eae: imul r10, rdx
    r10 = t313;

    // 0x142219eb2: xor r10, r8
    r10 = t314;

    // 0x142219ebf: xor rdx, r10
    rdx = t315;

    // 0x142219ecc: mov r11, rax
    r11 = v9654;

    // 0x142219ecf: xor r11, r10
    r11 = t316;

    // 0x142219ed2: imul r11, r10
    r11 = t317;

    // 0x142219ed6: mov rcx, r11
    rcx = v9795;

    // 0x142219ed9: shr rcx, 0x3c
    rcx = t318;

    // 0x142219edd: mov rsi, r11
    rsi = v9795;

    // 0x142219ee0: shr rsi, 0x20
    rsi = t319;

    // 0x142219ee4: shr rsi, cl
    rsi = t320;

    // 0x142219ee7: xor rsi, r11
    rsi = t321;

    // 0x142219eea: imul rsi, r10
    rsi = t322;

    // 0x142219eee: xor rsi, r8
    rsi = t323;

    // 0x142219efb: mov r11, rax
    r11 = v9654;

    // 0x142219efe: xor r11, r10
    r11 = t324;

    // 0x142219f01: imul r11, r10
    r11 = t325;

    // 0x142219f05: mov rcx, r11
    rcx = v9853;

    // 0x142219f08: shr rcx, 0x3c
    rcx = t326;

    // 0x142219f0c: mov rbx, r11
    rbx = v9853;

    // 0x142219f0f: shr rbx, 0x20
    rbx = t327;

    // 0x142219f13: shr rbx, cl
    rbx = t328;

    // 0x142219f20: xor rcx, rsi
    rcx = t329;

    // 0x142219f23: or rcx, rdx
    rcx = t330;

    // 0x142219f26: xor rbx, r11
    rbx = t331;

    // 0x142219f29: imul rbx, r10
    rbx = t332;

    // 0x142219f2d: xor rbx, r8
    rbx = t333;

    // 0x142219f3a: xor r10, rbx
    r10 = t334;

    // 0x142219f4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8175;

    // 0x142219f5c: add rdx, r14
    rdx = v9234;

    // 0x142219f69: sub rsi, rdx
    rsi = t335;

    // 0x142219f7b: or r10, rcx
    r10 = t336;

    // 0x142219f7e: sete r11b
    r11 = t337;

    // 0x142219f82: mov r15, r11
    r15 = v10011;

    // 0x142219f8f: xor rax, r10
    rax = t338;

    // 0x142219f92: imul rax, r10
    rax = t339;

    // 0x142219f96: mov rcx, rax
    rcx = v10024;

    // 0x142219f99: shr rcx, 0x3c
    rcx = t340;

    // 0x142219f9d: mov r11, rax
    r11 = v10024;

    // 0x142219fa0: shr r11, 0x20
    r11 = t341;

    // 0x142219fa4: shr r11, cl
    r11 = t342;

    // 0x142219fae: xor r11, rax
    r11 = t343;

    // 0x142219fb1: imul r11, r10
    r11 = t344;

    // 0x142219fb5: xor r11, r8
    r11 = t345;

    // 0x142219fbf: mov rax, r11
    rax = v10082;

    // 0x142219fc2: sub rax, r14
    rax = t346;

    // 0x142219fc5: sub rax, r12
    rax = v10102;

    // 0x142219fc8: sub rax, r9
    rax = v10110;

    // 0x142219fcb: sub rax, rsi
    rax = v10118;

    // 0x142219fd8: add rcx, rax
    rcx = t347;

    // 0x142219fdb: mov r8, qword ptr [rbp - 0x48]
    r8 = v7170;

    // 0x142219fdf: mov rax, qword ptr [r8]
    rax = v6953;

    // 0x142219fe9: add rdx, rax
    rdx = t348;

    // 0x142219fec: add rdx, rsi
    rdx = v10159;

    // 0x142219ff9: add rax, rdx
    rax = t349;

    // 0x14221a000: add rax, rcx
    rax = v10177;

    // 0x14221a00c: mov esi, r13d
    rsi = t350;

    // 0x14221a00f: and esi, edx
    rsi = t351;

    // 0x14221a011: mov eax, r13d
    rax = t352;

    // 0x14221a014: and eax, 0x144918
    rax = t353;

    // 0x14221a019: add eax, eax
    rax = t354;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    r12 = t355;

    // 0x14221a022: and r12d, edx
    r12 = t356;

    // 0x14221a025: neg eax
    rax = t357;

    // 0x14221a027: lea r15d, [rax + r13]
    r15 = t358;

    // 0x14221a02b: add r15d, 0x344918
    r15 = t359;

    // 0x14221a032: and r15d, edx
    r15 = t360;

    // 0x14221a035: mov rax, r13
    rax = v8737;

    // 0x14221a038: shr rax, 0x16
    rax = t361;

    // 0x14221a03c: mov ecx, eax
    rcx = t362;

    // 0x14221a03e: and ecx, edx
    rcx = t363;

    // 0x14221a040: mov rdi, r13
    rdi = v8737;

    // 0x14221a043: mov r14, r13
    r14 = v8737;

    // 0x14221a046: shr rdi, 0x15
    rdi = t364;

    // 0x14221a04a: and edi, 0x33575f
    rdi = t365;

    // 0x14221a056: seta r11b
    r11 = t366;

    // 0x14221a05a: mov r13, qword ptr [r8 + 8]
    r13 = v6943;

    // 0x14221a05e: mov r9, qword ptr [r8 + 0x30]
    r9 = v7162;

    // 0x14221a071: mov r9, qword ptr [r8 + 0xe8]
    r9 = v7413;

    // 0x14221a07c: mov r9, qword ptr [r8 + 0x100]
    r9 = v2055;

    // 0x14221a087: mov r9, qword ptr [r8 + 0x170]
    r9 = v7620;

    // 0x14221a095: mov r9, qword ptr [r8 + 0x198]
    r9 = v7707;

    // 0x14221a0a0: mov r8, qword ptr [rbp - 0x20]
    r8 = v8139;

    // 0x14221a0a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v8347;

    // 0x14221a0a8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8619;

    // 0x14221a0b6: adc eax, 0x39abaf
    rax = t367;

    // 0x14221a0bb: mov esi, eax
    rsi = t367;

    // 0x14221a0bd: sub esi, edi
    rsi = t368;

    // 0x14221a0bf: sub esi, r11d
    rsi = t369;

    // 0x14221a0c2: mov r12d, esi
    r12 = t369;

    // 0x14221a0c5: shl rsi, 0x16
    rsi = t370;

    // 0x14221a0c9: or rsi, r15
    rsi = t371;

    // 0x14221a0cc: and r12d, edx
    r12 = t372;

    // 0x14221a0cf: and eax, edx
    rax = t373;

    // 0x14221a0d1: mov r8, r14
    r8 = v10303;

    // 0x14221a0d8: mov rdx, r14
    rdx = v10303;

    // 0x14221a0db: shr rdx, 0x2c
    rdx = t374;

    // 0x14221a0df: shr r8, 0x2b
    r8 = t375;

    // 0x14221a0e3: and r8d, 0x449c3
    r8 = t376;

    // 0x14221a0ea: add edi, r11d
    rdi = t377;

    // 0x14221a0ed: neg edi
    rdi = t378;

    // 0x14221a0f8: sete r9b
    r9 = t379;

    // 0x14221a0fc: and r9d, r11d
    r9 = t380;

    // 0x14221a104: seta dil
    rdi = t381;

    // 0x14221a108: or edi, r9d
    rdi = t382;

    // 0x14221a10b: add edi, r8d
    rdi = t383;

    // 0x14221a110: adc edx, 0
    rdx = t384;

    // 0x14221a113: sub edx, edi
    rdx = t385;

    // 0x14221a11f: and r10, rsi
    r10 = t386;

    // 0x14221a122: add edx, 0x224e1
    rdx = t387;

    // 0x14221a128: shl rdx, 0x2c
    rdx = t388;

    // 0x14221a12c: or r10, rdx
    r10 = t389;

    // 0x14221a12f: mov al, byte ptr [rbp - 1]
    rax = t390;

    // 0x14221a132: or al, bl
    rax = t391;

    // 0x14221a13c: or rax, qword ptr [rbp - 0x28]
    rax = v9058;

    // 0x14221a144: sub r13, r10
    r13 = t392;

    // 0x14221a147: mov rsi, r13
    rsi = v10712;

    // 0x14221a14a: imul rsi, rax
    rsi = t393;

    // 0x14221a14e: mov r14, qword ptr [rbp - 0x38]
    r14 = v9549;

    // 0x14221a152: mov rax, r14
    rax = v10726;

    // 0x14221a155: mov r12, qword ptr [rbp - 0x68]
    r12 = v9430;

    // 0x14221a159: or rax, r12
    rax = v10730;

    // 0x14221a16a: mov r15, qword ptr [rbp - 0x88]
    r15 = v7968;

    // 0x14221a181: mov r8, rcx
    r8 = v10763;

    // 0x14221a184: sub r8, r10
    r8 = t394;

    // 0x14221a187: sub r8, rsi
    r8 = t395;

    // 0x14221a18e: lea r9, [rsi + r10]
    r9 = t396;

    // 0x14221a192: mov r11, qword ptr [rbp - 0x58]
    r11 = v10378;

    // 0x14221a196: sub r11, r9
    r11 = t397;

    // 0x14221a199: add r9, r8
    r9 = v10793;

    // 0x14221a19c: sub r11, r8
    r11 = v10797;

    // 0x14221a19f: add r8, rsi
    r8 = v10722;

    // 0x14221a1a2: sub r13, r8
    r13 = t398;

    // 0x14221a1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v9980;

    // 0x14221a1ad: add r9, r11
    r9 = v10805;

    // 0x14221a1b0: sub r13, r11
    r13 = v10829;

    // 0x14221a1b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v10053;

    // 0x14221a1bb: add r13, r9
    r13 = v10843;

    // 0x14221a1be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10339;

    // 0x14221a1c2: sub rsi, rdx
    rsi = t399;

    // 0x14221a1cf: add r8, rsi
    r8 = t400;

    // 0x14221a1d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9525;

    // 0x14221a1d9: or rdx, qword ptr [rbp - 0xb8]
    rdx = t401;

    // 0x14221a1e0: or r11, rax
    r11 = v10837;

    // 0x14221a1e3: mov sil, byte ptr [rbp - 3]
    rsi = t402;

    // 0x14221a1ea: or rdx, qword ptr [rbp - 0xc0]
    rdx = t403;

    // 0x14221a1f1: setne dl
    rdx = t404;

    // 0x14221a1f4: or dl, sil
    rdx = t405;

    // 0x14221a1f7: and dl, bl
    rdx = t406;

    // 0x14221a1f9: movzx edx, dl
    rdx = t407;

    // 0x14221a1fc: or rdx, r11
    rdx = v10943;

    // 0x14221a1ff: imul r8, rdx
    r8 = t408;

    // 0x14221a203: add r8, rcx
    r8 = t409;

    // 0x14221a21a: mov cl, byte ptr [rbp - 2]
    rcx = t410;

    // 0x14221a21d: or cl, byte ptr [rbp - 1]
    rcx = t410;

    // 0x14221a220: and dil, cl
    rdi = t411;

    // 0x14221a223: movzx ecx, dil
    rcx = t412;

    // 0x14221a227: mov rax, r11
    rax = v10902;

    // 0x14221a22a: or rax, r12
    rax = v10730;

    // 0x14221a22d: or rcx, r14
    rcx = v10999;

    // 0x14221a230: or rcx, rax
    rcx = v11010;

    // 0x14221a233: mov rax, qword ptr [rbp - 0x10]
    rax = v10365;

    // 0x14221a237: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10352;

    // 0x14221a23e: sub rax, rdi
    rax = t413;

    // 0x14221a241: imul rax, rdx
    rax = t414;

    // 0x14221a245: add rax, rdi
    rax = t415;

    // 0x14221a25d: imul rcx, rax
    rcx = t416;

    // 0x14221a261: mov rax, qword ptr [rbp - 0x28]
    rax = v9058;

    // 0x14221a265: or rax, qword ptr [rbp - 0x70]
    rax = t417;

    // 0x14221a269: sub r10, qword ptr [rbp - 0x50]
    r10 = t418;

    // 0x14221a26d: imul r10, rax
    r10 = t419;

    // 0x14221a27b: mov rax, qword ptr [rbp - 0x80]
    rax = v10303;

    // 0x14221a27f: mov r9, rax
    r9 = v11098;

    // 0x14221a282: and r9, rdx
    r9 = t420;

    // 0x14221a285: add r9, r9
    r9 = t421;

    // 0x14221a288: add rdx, rax
    rdx = t422;

    // 0x14221a28b: mov rsi, rdx
    rsi = v11117;

    // 0x14221a28e: sub rdx, r9
    rdx = t423;

    // 0x14221a29b: and rsi, r9
    rsi = t424;

    // 0x14221a29e: and rdx, r9
    rdx = t425;

    // 0x14221a2ae: add rcx, r9
    rcx = t426;

    // 0x14221a2b1: mov r15, rax
    r15 = v11098;

    // 0x14221a2b4: shr r15, 0x2a
    r15 = t427;

    // 0x14221a2b8: shr rax, 0x29
    rax = t428;

    // 0x14221a2bc: and eax, 0x2a2d9a
    rax = t429;

    // 0x14221a2c1: mov r12, rax
    r12 = v11186;

    // 0x14221a2c9: seta al
    rax = t430;

    // 0x14221a2cc: or eax, r12d
    rax = t431;

    // 0x14221a2dc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7170;

    // 0x14221a2e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v10189;

    // 0x14221a2f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11040;

    // 0x14221a2fe: mov r13, rsi
    r13 = v11230;

    // 0x14221a301: adc r15d, 0
    r15 = t432;

    // 0x14221a305: sub r15d, eax
    r15 = t433;

    // 0x14221a308: add r15d, 0x1516cd
    r15 = t434;

    // 0x14221a30f: shl r15, 0x2a
    r15 = t435;

    // 0x14221a313: or r15, rdx
    r15 = t436;

    // 0x14221a316: add r10, qword ptr [rbp - 0x50]
    r10 = t437;

    // 0x14221a31a: mov rax, r15
    rax = v11327;

    // 0x14221a31d: sub rax, r10
    rax = t438;

    // 0x14221a320: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10732;

    // 0x14221a328: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10378;

    // 0x14221a32c: sub rcx, r10
    rcx = t439;

    // 0x14221a32f: sub rcx, rax
    rcx = v11360;

    // 0x14221a336: add rax, r10
    rax = v11334;

    // 0x14221a339: add rax, rcx
    rax = v11380;

    // 0x14221a343: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10391;

    // 0x14221a34a: sub rcx, rbx
    rcx = t440;

    // 0x14221a34d: lea rax, [rcx + r14]
    rax = t441;

    // 0x14221a351: imul rax, qword ptr [rbp - 0x20]
    rax = t442;

    // 0x14221a356: sub r15, rbx
    r15 = t443;

    // 0x14221a359: sub r14, rax
    r14 = t444;

    // 0x14221a35c: add r15, r14
    r15 = t445;

    // 0x14221a363: add rdi, r14
    rdi = t446;

    // 0x14221a366: add r14, rcx
    r14 = t447;

    // 0x14221a369: add rax, r9
    rax = t448;

    // 0x14221a36c: sub rdi, r15
    rdi = v11451;

    // 0x14221a36f: sub r14, r15
    r14 = v11459;

    // 0x14221a372: add rax, r15
    rax = v11467;

    // 0x14221a375: mov r9, qword ptr [rbp - 0x40]
    r9 = v9980;

    // 0x14221a37d: sub r14, rdi
    r14 = v11483;

    // 0x14221a380: add rax, rdi
    rax = v11491;

    // 0x14221a383: mov r10, qword ptr [rbp - 0x30]
    r10 = v10053;

    // 0x14221a38b: add rax, r14
    rax = v11513;

    // 0x14221a395: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9129;

    // 0x14221a39c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9618;

    // 0x14221a3a3: sub rcx, rdx
    rcx = t449;

    // 0x14221a3b0: add rax, rcx
    rax = t450;

    // 0x14221a3b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9549;

    // 0x14221a3bb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10082;

    // 0x14221a3c2: sub rcx, rdx
    rcx = t451;

    // 0x14221a3c5: sub rcx, rax
    rcx = v11576;

    // 0x14221a3c8: mov rsi, rcx
    rsi = v11584;

    // 0x14221a3d5: add rcx, rsi
    rcx = t452;

    // 0x14221a3d8: add rdx, qword ptr [rbp - 0xa8]
    rdx = t453;

    // 0x14221a3df: add rdx, rax
    rdx = v11604;

    // 0x14221a3ec: add rax, rdx
    rax = t454;

    // 0x14221a3f3: add rax, rcx
    rax = v11622;

    // 0x14221a407: mov r8, qword ptr [rbp - 0x70]
    r8 = v9025;

    // 0x14221a40b: imul rax, r8
    rax = v11653;

    // 0x14221a419: imul r8, rcx
    r8 = v11661;

    // 0x14221a42a: imul rcx, qword ptr [rbp - 0x28]
    rcx = t455;

    // 0x14221a42f: sub r8, rcx
    r8 = t456;

    // 0x14221a43c: add rdx, r8
    rdx = t457;

    // 0x14221a444: sub r8, rdx
    r8 = v11681;

    // 0x14221a451: add rsi, r8
    rsi = t458;

    // 0x14221a458: sub r8, rsi
    r8 = v11703;

    // 0x14221a465: add rdi, r8
    rdi = t459;

    // 0x14221a46c: sub r8, rdi
    r8 = v11725;

    // 0x14221a46f: mov r9, r8
    r9 = v11747;

    // 0x14221a47c: add r8, r9
    r8 = t460;

    // 0x14221a48a: add rax, rcx
    rax = t461;

    // 0x14221a48d: add rax, rdx
    rax = v11779;

    // 0x14221a490: add rax, rsi
    rax = v11787;

    // 0x14221a493: add rax, rdi
    rax = v11795;

    // 0x14221a496: add rax, r8
    rax = v11803;

    // 0x14221a4a3: add rcx, rax
    rcx = t462;

    // 0x14221a4a6: add rcx, qword ptr [rbp - 0x60]
    rcx = t463;

    // 0x14221a4aa: mov r12, r13
    r12 = v11291;

    // 0x14221a4b4: pop rbp
    rbp = v7941;

    // 0x14045660f: mov rsp, r12
    rsp = v11837;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10865;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10956;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11161;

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
    r9 = v11278;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7455;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11388;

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
    rdx = v11527;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400f8670: sub rsp, 0x28
    rsp = 0x7fff001fefb0;

    // 0x1400f8674: mov rax, rcx
    rax = v11865;

    // 0x1400f8677: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400f8681: mov rbx, rcx
    rbx = v11865;

    // 0x1400f8684: imul rbx, r8
    rbx = t464;

    // 0x1400f8688: mov r9, rbx
    r9 = v12005;

    // 0x1400f868b: shr r9, 0x20
    r9 = t465;

    // 0x1400f868f: mov rcx, rbx
    rcx = v12005;

    // 0x1400f8692: shr rcx, 0x3c
    rcx = t466;

    // 0x1400f8696: shr r9, cl
    r9 = t467;

    // 0x1400f8699: mov rsi, rdx
    rsi = v11921;

    // 0x1400f869c: mov rdx, qword ptr [rdx + 8]
    rdx = 0x0;

    // 0x1400f86a0: add rsi, 8
    rsi = t468;

    // 0x1400f86a9: xor rbx, r9
    rbx = t469;

    // 0x1400f86ac: imul rbx, r8
    rbx = t470;

    // 0x1400f86b0: xor rbx, rax
    rbx = t471;

    // 0x1400f86bd: imul rcx, rbx
    rcx = t472;

    // 0x1400f86cb: xor rdi, rax
    rdi = t473;

    // 0x1400f86ce: xor rdi, rcx
    rdi = t474;

    // 0x1400f86db: imul rax, rbx
    rax = t475;

    // 0x1400f86e6: sub r14, rax
    r14 = t476;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    rcx = t477;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    rcx = t478;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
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
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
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
    *(uint8_t*)0x7fff001fee97 = t493;
    *(uint8_t*)0x7fff001fee96 = t494;
    *(uint8_t*)0x7fff001fee95 = t495;
    *(uint8_t*)0x7fff001fee94 = t496;
    *(uint8_t*)0x7fff001fee93 = t497;
    *(uint8_t*)0x7fff001fee92 = t498;
    *(uint8_t*)0x7fff001fee91 = t499;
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
    *(uint8_t*)0x7fff001feecf = t500;
    *(uint8_t*)0x7fff001feece = t501;
    *(uint8_t*)0x7fff001feecd = t502;
    *(uint8_t*)0x7fff001feecc = t503;
    *(uint8_t*)0x7fff001feecb = t504;
    *(uint8_t*)0x7fff001feeca = t505;
    *(uint8_t*)0x7fff001feec9 = t506;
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
    *(uint8_t*)0x7fff001fee27 = t507;
    *(uint8_t*)0x7fff001fee26 = t508;
    *(uint8_t*)0x7fff001fee25 = t509;
    *(uint8_t*)0x7fff001fee24 = t510;
    *(uint8_t*)0x7fff001fee23 = t511;
    *(uint8_t*)0x7fff001fee22 = t512;
    *(uint8_t*)0x7fff001fee21 = t513;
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
    *(uint8_t*)0x7fff001fef2f = t514;
    *(uint8_t*)0x7fff001fef2e = t515;
    *(uint8_t*)0x7fff001fef2d = t516;
    *(uint8_t*)0x7fff001fef2c = t517;
    *(uint8_t*)0x7fff001fef2b = t518;
    *(uint8_t*)0x7fff001fef2a = t519;
    *(uint8_t*)0x7fff001fef29 = t520;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t521;
    *(uint8_t*)0x7fff001fef3e = t522;
    *(uint8_t*)0x7fff001fef3d = t523;
    *(uint8_t*)0x7fff001fef3c = t524;
    *(uint8_t*)0x7fff001fef3b = t525;
    *(uint8_t*)0x7fff001fef3a = t526;
    *(uint8_t*)0x7fff001fef39 = t527;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t528;
    *(uint8_t*)0x7fff001fef46 = t529;
    *(uint8_t*)0x7fff001fef45 = t530;
    *(uint8_t*)0x7fff001fef44 = t531;
    *(uint8_t*)0x7fff001fef43 = t532;
    *(uint8_t*)0x7fff001fef42 = t533;
    *(uint8_t*)0x7fff001fef41 = t534;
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
    *(uint8_t*)0x7fff001fef67 = t535;
    *(uint8_t*)0x7fff001fef66 = t536;
    *(uint8_t*)0x7fff001fef65 = t537;
    *(uint8_t*)0x7fff001fef64 = t538;
    *(uint8_t*)0x7fff001fef63 = t539;
    *(uint8_t*)0x7fff001fef62 = t540;
    *(uint8_t*)0x7fff001fef61 = t541;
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
    *(uint8_t*)0x7fff001fef97 = t542;
    *(uint8_t*)0x7fff001fef96 = t543;
    *(uint8_t*)0x7fff001fef95 = t544;
    *(uint8_t*)0x7fff001fef94 = t545;
    *(uint8_t*)0x7fff001fef93 = t546;
    *(uint8_t*)0x7fff001fef92 = t547;
    *(uint8_t*)0x7fff001fef91 = t548;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t549;
    *(uint8_t*)0x7fff001fef9e = t550;
    *(uint8_t*)0x7fff001fef9d = t551;
    *(uint8_t*)0x7fff001fef9c = t552;
    *(uint8_t*)0x7fff001fef9b = t553;
    *(uint8_t*)0x7fff001fef9a = t554;
    *(uint8_t*)0x7fff001fef99 = t555;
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
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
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

    // 0x1403fd060: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14185d173: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14185d184: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f44c2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t535;
    *(uint8_t*)0x7fff001fee36 = t536;
    *(uint8_t*)0x7fff001fee35 = t537;
    *(uint8_t*)0x7fff001fee34 = t538;
    *(uint8_t*)0x7fff001fee33 = t539;
    *(uint8_t*)0x7fff001fee32 = t540;
    *(uint8_t*)0x7fff001fee31 = t541;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f44c80: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb007b19af48b2c62;

    // 0x141f44c8a: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x141f44c9b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf7fa94a0f719c988;

    // 0x141f44ca2: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x141f44cbb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf7fa94a0f719c987;

    // 0x141f44cc2: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2916;

    // 0x141f44cd9: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141f44cf0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x141f44d26: and r11d, 0xca14d81
    *(bytes<0>*)<sym> = t570;

    // 0x141f44d2d: cmp r10, r9
    *(bytes<0>*)<sym> = t571;

    // 0x141f44d30: adc esi, 0
    *(bytes<0>*)<sym> = t572;

    // 0x141f44d36: cmp r10, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x141f44d3d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3080;

    // 0x141f44d44: sbb esi, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x141f44d4c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t575;
    *(uint8_t*)0x7fff001fed9e = t576;
    *(uint8_t*)0x7fff001fed9d = t577;
    *(uint8_t*)0x7fff001fed9c = t578;
    *(uint8_t*)0x7fff001fed9b = t579;
    *(uint8_t*)0x7fff001fed9a = t580;
    *(uint8_t*)0x7fff001fed99 = t581;
    *(uint64_t*)0x7fff001fed98 = v3102;

    // 0x141f44d53: add esi, 0x650a6c0
    *(bytes<0>*)<sym> = t582;

    // 0x141f44d60: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t583;
    *(uint8_t*)0x7fff001fed2e = t584;
    *(uint8_t*)0x7fff001fed2d = t585;
    *(uint8_t*)0x7fff001fed2c = t586;
    *(uint8_t*)0x7fff001fed2b = t587;
    *(uint8_t*)0x7fff001fed2a = t588;
    *(uint8_t*)0x7fff001fed29 = t589;
    *(uint64_t*)0x7fff001fed28 = v3131;

    // 0x141f44d6c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t590;
    *(uint8_t*)0x7fff001fed46 = t591;
    *(uint8_t*)0x7fff001fed45 = t592;
    *(uint8_t*)0x7fff001fed44 = t593;
    *(uint8_t*)0x7fff001fed43 = t594;
    *(uint8_t*)0x7fff001fed42 = t595;
    *(uint8_t*)0x7fff001fed41 = t596;
    *(uint64_t*)0x7fff001fed40 = v3149;

    // 0x141f44d78: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3162;

    // 0x141f44d87: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x141f44d93: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t597;
    *(uint8_t*)0x7fff001fed86 = t598;
    *(uint8_t*)0x7fff001fed85 = t599;
    *(uint8_t*)0x7fff001fed84 = t600;
    *(uint8_t*)0x7fff001fed83 = t601;
    *(uint8_t*)0x7fff001fed82 = t602;
    *(uint8_t*)0x7fff001fed81 = t603;
    *(uint64_t*)0x7fff001fed80 = v3188;

    // 0x141f44da2: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3201;

    // 0x141f44db1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t604;
    *(uint8_t*)0x7fff001fed1e = t605;
    *(uint8_t*)0x7fff001fed1d = t606;
    *(uint8_t*)0x7fff001fed1c = t607;
    *(uint8_t*)0x7fff001fed1b = t608;
    *(uint8_t*)0x7fff001fed1a = t609;
    *(uint8_t*)0x7fff001fed19 = t610;
    *(uint64_t*)0x7fff001fed18 = v3214;

    // 0x141f44dc0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t611;
    *(uint8_t*)0x7fff001fedae = t612;
    *(uint8_t*)0x7fff001fedad = t613;
    *(uint8_t*)0x7fff001fedac = t614;
    *(uint8_t*)0x7fff001fedab = t615;
    *(uint8_t*)0x7fff001fedaa = t616;
    *(uint8_t*)0x7fff001feda9 = t617;
    *(uint64_t*)0x7fff001feda8 = v3227;

    // 0x141f44dcf: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t618;
    *(uint8_t*)0x7fff001fed36 = t619;
    *(uint8_t*)0x7fff001fed35 = t620;
    *(uint8_t*)0x7fff001fed34 = t621;
    *(uint8_t*)0x7fff001fed33 = t622;
    *(uint8_t*)0x7fff001fed32 = t623;
    *(uint8_t*)0x7fff001fed31 = t624;
    *(uint64_t*)0x7fff001fed30 = v3240;

    // 0x141f44dde: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t625;
    *(uint8_t*)0x7fff001fed26 = t626;
    *(uint8_t*)0x7fff001fed25 = t627;
    *(uint8_t*)0x7fff001fed24 = t628;
    *(uint8_t*)0x7fff001fed23 = t629;
    *(uint8_t*)0x7fff001fed22 = t630;
    *(uint8_t*)0x7fff001fed21 = t631;
    *(uint64_t*)0x7fff001fed20 = v3253;

    // 0x141f44def: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed0f = t583;
    *(uint8_t*)0x7fff001fed0e = t584;
    *(uint8_t*)0x7fff001fed0d = t585;
    *(uint8_t*)0x7fff001fed0c = t586;
    *(uint8_t*)0x7fff001fed0b = t587;
    *(uint8_t*)0x7fff001fed0a = t588;
    *(uint8_t*)0x7fff001fed09 = t589;
    *(uint64_t*)0x7fff001fed08 = v3131;

    // 0x141f44e8d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3368;

    // 0x141f44ee2: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141f44f18: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f44f26: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3619;

    // 0x141f44f38: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3481;

    // 0x141f44f75: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8ab4ceaacf82f074;

    // 0x141f44f7b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3730;

    // 0x141f45014: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3762;

    // 0x141f4503a: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3879;

    // 0x141f4508b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f45099: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4065;

    // 0x141f45153: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0xf;
    *(uint8_t*)0x7fff001fed11 = 0x85;
    *(uint64_t*)0x7fff001fed10 = v4284;

    // 0x141f45234: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4545;

    // 0x141f45288: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa38e64f30bf4ac0;

    // 0x141f45299: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4661;

    // 0x141f452ce: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4732;

    // 0x141f453e3: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5053;

    // 0x141f4540b: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5096;

    // 0x141f45441: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t632;
    *(uint8_t*)0x7fff001fee26 = t633;
    *(uint8_t*)0x7fff001fee25 = t634;
    *(uint8_t*)0x7fff001fee24 = t635;
    *(uint8_t*)0x7fff001fee23 = t636;
    *(uint8_t*)0x7fff001fee22 = t637;
    *(uint8_t*)0x7fff001fee21 = t638;
    *(uint64_t*)0x7fff001fee20 = v5167;

    // 0x141f4551b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5417;

    // 0x141f45534: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v5442;

    // 0x141f4557f: cmp r12, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x141f45596: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5549;

    // 0x141f455c9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t640;
    *(uint8_t*)0x7fff001fedd6 = t641;
    *(uint8_t*)0x7fff001fedd5 = t642;
    *(uint8_t*)0x7fff001fedd4 = t643;
    *(uint8_t*)0x7fff001fedd3 = t644;
    *(uint8_t*)0x7fff001fedd2 = t645;
    *(uint8_t*)0x7fff001fedd1 = t646;
    *(uint64_t*)0x7fff001fedd0 = v5620;

    // 0x141f455f1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5686;

    // 0x141f456f9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5987;

    // 0x141f4573b: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v6064;

    // 0x141f4574a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6093;

    // 0x141f45799: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2c = 0xfa;
    *(uint8_t*)0x7fff001fee2b = 0xbb;
    *(uint8_t*)0x7fff001fee2a = 0x1d;
    *(uint8_t*)0x7fff001fee29 = 0x9d;
    *(uint64_t*)0x7fff001fee28 = v6219;

    // 0x141f457c4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t647;
    *(uint8_t*)0x7fff001fed9e = t648;
    *(uint8_t*)0x7fff001fed9d = t649;
    *(uint8_t*)0x7fff001fed9c = t650;
    *(uint8_t*)0x7fff001fed9b = t651;
    *(uint8_t*)0x7fff001fed9a = t652;
    *(uint8_t*)0x7fff001fed99 = t653;
    *(uint64_t*)0x7fff001fed98 = v6261;

    // 0x141f457d9: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6286;

    // 0x141f457e1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t654;
    *(uint8_t*)0x7fff001fedee = t655;
    *(uint8_t*)0x7fff001feded = t656;
    *(uint8_t*)0x7fff001fedec = t657;
    *(uint8_t*)0x7fff001fedeb = t658;
    *(uint8_t*)0x7fff001fedea = t659;
    *(uint8_t*)0x7fff001fede9 = t660;
    *(uint64_t*)0x7fff001fede8 = v6304;

    // 0x141f457e8: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t661;
    *(uint8_t*)0x7fff001fedce = t662;
    *(uint8_t*)0x7fff001fedcd = t663;
    *(uint8_t*)0x7fff001fedcc = t664;
    *(uint8_t*)0x7fff001fedcb = t665;
    *(uint8_t*)0x7fff001fedca = t666;
    *(uint8_t*)0x7fff001fedc9 = t667;
    *(uint64_t*)0x7fff001fedc8 = v6319;

    // 0x141f45822: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6374;

    // 0x141f45846: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6421;

    // 0x141f45862: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6456;

    // 0x141f4588f: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6502;

    // 0x141f4589e: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6519;

    // 0x141f458af: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6534;

    // 0x141f458e6: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6596;

    // 0x141f45914: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6668;

    // 0x141f45936: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6703;

    // 0x141f45944: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v6734;

    // 0x141f4594b: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6749;

    // 0x141f45960: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v6778;

    // 0x141f459ec: mov qword ptr [rcx], rdx
    *(uint64_t*)0x7fff001fee40 = v6953;

    // 0x141f459ef: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t668;
    *(uint8_t*)0x7fff001fee4e = t669;
    *(uint8_t*)0x7fff001fee4d = t670;
    *(uint8_t*)0x7fff001fee4c = t671;
    *(uint8_t*)0x7fff001fee4b = t672;
    *(uint8_t*)0x7fff001fee4a = t673;
    *(uint8_t*)0x7fff001fee49 = t674;
    *(uint64_t*)0x7fff001fee48 = v6943;

    // 0x141f45a91: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t675;
    *(uint8_t*)0x7fff001fee76 = t676;
    *(uint8_t*)0x7fff001fee75 = t677;
    *(uint8_t*)0x7fff001fee74 = t678;
    *(uint8_t*)0x7fff001fee73 = t679;
    *(uint8_t*)0x7fff001fee72 = t680;
    *(uint8_t*)0x7fff001fee71 = t681;
    *(uint64_t*)0x7fff001fee70 = v7162;

    // 0x141f45b5f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t682;
    *(uint8_t*)0x7fff001fef2e = t683;
    *(uint8_t*)0x7fff001fef2d = t684;
    *(uint8_t*)0x7fff001fef2c = t685;
    *(uint8_t*)0x7fff001fef2b = t686;
    *(uint8_t*)0x7fff001fef2a = t687;
    *(uint8_t*)0x7fff001fef29 = t688;
    *(uint64_t*)0x7fff001fef28 = v7413;

    // 0x141f45b82: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t689;
    *(uint8_t*)0x7fff001fef36 = t690;
    *(uint8_t*)0x7fff001fef35 = t691;
    *(uint8_t*)0x7fff001fef34 = t692;
    *(uint8_t*)0x7fff001fef33 = t693;
    *(uint8_t*)0x7fff001fef32 = t694;
    *(uint8_t*)0x7fff001fef31 = t695;
    *(uint64_t*)0x7fff001fef30 = v7455;

    // 0x141f45be1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t696;
    *(uint8_t*)0x7fff001fefb6 = t697;
    *(uint8_t*)0x7fff001fefb5 = t698;
    *(uint8_t*)0x7fff001fefb4 = t699;
    *(uint8_t*)0x7fff001fefb3 = t700;
    *(uint8_t*)0x7fff001fefb2 = t701;
    *(uint8_t*)0x7fff001fefb1 = t702;
    *(uint64_t*)0x7fff001fefb0 = v7620;

    // 0x141f45c22: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7707;

    // 0x141f45c6e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7798;

    // 0x142219892: push rbp
    *(uint8_t*)0x7fff001fee37 = t703;
    *(uint8_t*)0x7fff001fee36 = t704;
    *(uint8_t*)0x7fff001fee35 = t705;
    *(uint8_t*)0x7fff001fee34 = t706;
    *(uint8_t*)0x7fff001fee33 = t707;
    *(uint8_t*)0x7fff001fee32 = t708;
    *(uint8_t*)0x7fff001fee31 = t709;
    *(uint64_t*)0x7fff001fee30 = v7941;

    // 0x1422198af: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6e3de229b34a43;

    // 0x1422198b2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1422198c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6e3de229b34a44;

    // 0x1422198d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v8003;

    // 0x142219912: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca261c2628616fc5;

    // 0x142219915: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x142219925: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xca261c2628616fc6;

    // 0x142219952: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8139;

    // 0x142219963: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb3dd9af9424b44f0;

    // 0x1422199e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v8289;

    // 0x142219a0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8175;

    // 0x142219a13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8347;

    // 0x142219afb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8619;

    // 0x142219b42: cmp r10, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x142219b49: and esi, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x142219c57: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9025;

    // 0x142219c6a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t712;
    *(uint8_t*)0x7fff001fee2e = t712;

    // 0x142219c6e: and ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x142219c73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t714;
    *(uint8_t*)0x7fff001fee0e = t715;
    *(uint8_t*)0x7fff001fee0d = t716;
    *(uint8_t*)0x7fff001fee0c = t717;
    *(uint8_t*)0x7fff001fee0b = t718;
    *(uint8_t*)0x7fff001fee0a = t719;
    *(uint8_t*)0x7fff001fee09 = t720;
    *(uint64_t*)0x7fff001fee08 = v9058;

    // 0x142219ca6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t721;
    *(uint8_t*)0x7fff001fed5e = t722;
    *(uint8_t*)0x7fff001fed5d = t723;
    *(uint8_t*)0x7fff001fed5c = t724;
    *(uint8_t*)0x7fff001fed5b = t725;
    *(uint8_t*)0x7fff001fed5a = t726;
    *(uint8_t*)0x7fff001fed59 = t727;
    *(uint64_t*)0x7fff001fed58 = v9129;

    // 0x142219cc6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7170;

    // 0x142219d69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t728;
    *(uint8_t*)0x7fff001fed76 = t729;
    *(uint8_t*)0x7fff001fed75 = t730;
    *(uint8_t*)0x7fff001fed74 = t731;
    *(uint8_t*)0x7fff001fed73 = t732;
    *(uint8_t*)0x7fff001fed72 = t733;
    *(uint8_t*)0x7fff001fed71 = t734;
    *(uint64_t*)0x7fff001fed70 = v9353;

    // 0x142219d87: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t735;
    *(uint8_t*)0x7fff001fed7e = t736;
    *(uint8_t*)0x7fff001fed7d = t737;
    *(uint8_t*)0x7fff001fed7c = t738;
    *(uint8_t*)0x7fff001fed7b = t739;
    *(uint8_t*)0x7fff001fed7a = t740;
    *(uint8_t*)0x7fff001fed79 = t741;
    *(uint64_t*)0x7fff001fed78 = v9393;

    // 0x142219da3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9430;

    // 0x142219df2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t742;
    *(uint8_t*)0x7fff001fed96 = t743;
    *(uint8_t*)0x7fff001fed95 = t744;
    *(uint8_t*)0x7fff001fed94 = t745;
    *(uint8_t*)0x7fff001fed93 = t746;
    *(uint8_t*)0x7fff001fed92 = t747;
    *(uint8_t*)0x7fff001fed91 = t748;
    *(uint64_t*)0x7fff001fed90 = v9525;

    // 0x142219e09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9549;

    // 0x142219e39: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t749;
    *(uint8_t*)0x7fff001fed6e = t750;
    *(uint8_t*)0x7fff001fed6d = t751;
    *(uint8_t*)0x7fff001fed6c = t752;
    *(uint8_t*)0x7fff001fed6b = t753;
    *(uint8_t*)0x7fff001fed6a = t754;
    *(uint8_t*)0x7fff001fed69 = t755;
    *(uint64_t*)0x7fff001fed68 = v9618;

    // 0x142219f41: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x78;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x48;
    *(uint8_t*)0x7fff001fedac = 0x80;
    *(uint8_t*)0x7fff001fedab = 0x88;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0xc4;
    *(uint64_t*)0x7fff001feda8 = v7968;

    // 0x142219f70: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9980;

    // 0x142219faa: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10053;

    // 0x142219fb8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t756;
    *(uint8_t*)0x7fff001fed86 = t757;
    *(uint8_t*)0x7fff001fed85 = t758;
    *(uint8_t*)0x7fff001fed84 = t759;
    *(uint8_t*)0x7fff001fed83 = t760;
    *(uint8_t*)0x7fff001fed82 = t761;
    *(uint8_t*)0x7fff001fed81 = t762;
    *(uint64_t*)0x7fff001fed80 = v10082;

    // 0x142219fe2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x28;
    *(uint8_t*)0x7fff001fed8e = 0x56;
    *(uint8_t*)0x7fff001fed8d = 0x59;
    *(uint8_t*)0x7fff001fed8c = 0xfa;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x9d;
    *(uint64_t*)0x7fff001fed88 = v10146;

    // 0x14221a003: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t763;
    *(uint8_t*)0x7fff001fedd6 = t764;
    *(uint8_t*)0x7fff001fedd5 = t765;
    *(uint8_t*)0x7fff001fedd4 = t766;
    *(uint8_t*)0x7fff001fedd3 = t767;
    *(uint8_t*)0x7fff001fedd2 = t768;
    *(uint8_t*)0x7fff001fedd1 = t769;
    *(uint64_t*)0x7fff001fedd0 = v10189;

    // 0x14221a00c: mov esi, r13d
    *(bytes<0>*)<sym> = t770;

    // 0x14221a00f: and esi, edx
    *(bytes<0>*)<sym> = t771;

    // 0x14221a011: mov eax, r13d
    *(bytes<0>*)<sym> = t770;

    // 0x14221a014: and eax, 0x144918
    *(bytes<0>*)<sym> = t772;

    // 0x14221a019: add eax, eax
    *(bytes<0>*)<sym> = t773;

    // 0x14221a01b: lea r12d, [r13 + 0x344918]
    *(bytes<0>*)<sym> = t774;

    // 0x14221a022: and r12d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x14221a025: neg eax
    *(bytes<0>*)<sym> = t776;

    // 0x14221a027: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t777;

    // 0x14221a02b: add r15d, 0x344918
    *(bytes<0>*)<sym> = t778;

    // 0x14221a032: and r15d, edx
    *(bytes<0>*)<sym> = t779;

    // 0x14221a03c: mov ecx, eax
    *(bytes<0>*)<sym> = t780;

    // 0x14221a03e: and ecx, edx
    *(bytes<0>*)<sym> = t781;

    // 0x14221a04a: and edi, 0x33575f
    *(bytes<0>*)<sym> = t782;

    // 0x14221a053: cmp r15d, r12d
    *(bytes<0>*)<sym> = t783;

    // 0x14221a062: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t784;
    *(uint8_t*)0x7fff001fedbe = t785;
    *(uint8_t*)0x7fff001fedbd = t786;
    *(uint8_t*)0x7fff001fedbc = t787;
    *(uint8_t*)0x7fff001fedbb = t788;
    *(uint8_t*)0x7fff001fedba = t789;
    *(uint8_t*)0x7fff001fedb9 = t790;
    *(uint64_t*)0x7fff001fedb8 = v10339;

    // 0x14221a06a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v10352;

    // 0x14221a078: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t791;
    *(uint8_t*)0x7fff001fee26 = t792;
    *(uint8_t*)0x7fff001fee25 = t793;
    *(uint8_t*)0x7fff001fee24 = t794;
    *(uint8_t*)0x7fff001fee23 = t795;
    *(uint8_t*)0x7fff001fee22 = t796;
    *(uint8_t*)0x7fff001fee21 = t797;
    *(uint64_t*)0x7fff001fee20 = v10365;

    // 0x14221a083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t798;
    *(uint8_t*)0x7fff001fedde = t799;
    *(uint8_t*)0x7fff001feddd = t800;
    *(uint8_t*)0x7fff001feddc = t801;
    *(uint8_t*)0x7fff001feddb = t802;
    *(uint8_t*)0x7fff001fedda = t803;
    *(uint8_t*)0x7fff001fedd9 = t804;
    *(uint64_t*)0x7fff001fedd8 = v10378;

    // 0x14221a08e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t805;
    *(uint8_t*)0x7fff001fed9e = t806;
    *(uint8_t*)0x7fff001fed9d = t807;
    *(uint8_t*)0x7fff001fed9c = t808;
    *(uint8_t*)0x7fff001fed9b = t809;
    *(uint8_t*)0x7fff001fed9a = t810;
    *(uint8_t*)0x7fff001fed99 = t811;
    *(uint64_t*)0x7fff001fed98 = v10391;

    // 0x14221a09c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xe9;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0x63;
    *(uint8_t*)0x7fff001fede3 = 0xdb;
    *(uint8_t*)0x7fff001fede2 = 0xf0;
    *(uint8_t*)0x7fff001fede1 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v10404;

    // 0x14221a0af: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0x86;
    *(uint64_t*)0x7fff001ff008 = v10419;

    // 0x14221a0b3: cmp r12d, esi
    *(bytes<0>*)<sym> = t812;

    // 0x14221a0b6: adc eax, 0x39abaf
    *(bytes<0>*)<sym> = t813;

    // 0x14221a0bd: sub esi, edi
    *(bytes<0>*)<sym> = t814;

    // 0x14221a0bf: sub esi, r11d
    *(bytes<0>*)<sym> = t815;

    // 0x14221a0cc: and r12d, edx
    *(bytes<0>*)<sym> = t816;

    // 0x14221a0cf: and eax, edx
    *(bytes<0>*)<sym> = t817;

    // 0x14221a0d4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t818;
    *(uint8_t*)0x7fff001fedb6 = t819;
    *(uint8_t*)0x7fff001fedb5 = t820;
    *(uint8_t*)0x7fff001fedb4 = t821;
    *(uint8_t*)0x7fff001fedb3 = t822;
    *(uint8_t*)0x7fff001fedb2 = t823;
    *(uint8_t*)0x7fff001fedb1 = t824;
    *(uint64_t*)0x7fff001fedb0 = v10303;

    // 0x14221a0e3: and r8d, 0x449c3
    *(bytes<0>*)<sym> = t825;

    // 0x14221a0ea: add edi, r11d
    *(bytes<0>*)<sym> = t826;

    // 0x14221a0ed: neg edi
    *(bytes<0>*)<sym> = t827;

    // 0x14221a0f2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t828;

    // 0x14221a0fc: and r9d, r11d
    *(bytes<0>*)<sym> = t829;

    // 0x14221a101: cmp r12d, eax
    *(bytes<0>*)<sym> = t830;

    // 0x14221a108: or edi, r9d
    *(bytes<0>*)<sym> = t831;

    // 0x14221a10b: add edi, r8d
    *(bytes<0>*)<sym> = t832;

    // 0x14221a10e: cmp eax, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x14221a110: adc edx, 0
    *(bytes<0>*)<sym> = t834;

    // 0x14221a113: sub edx, edi
    *(bytes<0>*)<sym> = t835;

    // 0x14221a122: add edx, 0x224e1
    *(bytes<0>*)<sym> = t836;

    // 0x14221a140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t837;
    *(uint8_t*)0x7fff001fee16 = t838;
    *(uint8_t*)0x7fff001fee15 = t839;
    *(uint8_t*)0x7fff001fee14 = t840;
    *(uint8_t*)0x7fff001fee13 = t718;
    *(uint8_t*)0x7fff001fee12 = t719;
    *(uint8_t*)0x7fff001fee11 = t720;
    *(uint64_t*)0x7fff001fee10 = v10694;

    // 0x14221a15c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10732;

    // 0x14221a1f9: movzx edx, dl
    *(bytes<0>*)<sym> = t841;
    *(bytes<0>*)<sym> = t842;

    // 0x14221a223: movzx ecx, dil
    *(bytes<0>*)<sym> = t843;
    *(bytes<0>*)<sym> = t844;

    // 0x14221a248: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t845;
    *(uint8_t*)0x7fff001fee26 = t846;
    *(uint8_t*)0x7fff001fee25 = t847;
    *(uint8_t*)0x7fff001fee24 = t848;
    *(uint8_t*)0x7fff001fee23 = t849;
    *(uint8_t*)0x7fff001fee22 = t850;
    *(uint8_t*)0x7fff001fee21 = t851;
    *(uint64_t*)0x7fff001fee20 = v11040;

    // 0x14221a2bc: and eax, 0x2a2d9a
    *(bytes<0>*)<sym> = t852;

    // 0x14221a2c6: cmp rdx, rsi
    *(bytes<0>*)<sym> = t853;

    // 0x14221a2cc: or eax, r12d
    *(bytes<0>*)<sym> = t854;

    // 0x14221a2d9: cmp rsi, r12
    *(bytes<0>*)<sym> = t855;

    // 0x14221a2e4: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fee47 = t856;
    *(uint8_t*)0x7fff001fee46 = t857;
    *(uint8_t*)0x7fff001fee45 = t858;
    *(uint8_t*)0x7fff001fee44 = t859;
    *(uint8_t*)0x7fff001fee43 = t860;
    *(uint8_t*)0x7fff001fee42 = t861;
    *(uint8_t*)0x7fff001fee41 = t862;
    *(uint64_t*)0x7fff001fee40 = v11232;

    // 0x14221a2e7: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t863;
    *(uint8_t*)0x7fff001fee4e = t864;
    *(uint8_t*)0x7fff001fee4d = t865;
    *(uint8_t*)0x7fff001fee4c = t866;
    *(uint8_t*)0x7fff001fee4b = t867;
    *(uint8_t*)0x7fff001fee4a = t868;
    *(uint8_t*)0x7fff001fee49 = t869;
    *(uint64_t*)0x7fff001fee48 = v10865;

    // 0x14221a2eb: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t870;
    *(uint8_t*)0x7fff001fee76 = t871;
    *(uint8_t*)0x7fff001fee75 = t872;
    *(uint8_t*)0x7fff001fee74 = t873;
    *(uint8_t*)0x7fff001fee73 = t874;
    *(uint8_t*)0x7fff001fee72 = t875;
    *(uint8_t*)0x7fff001fee71 = t876;
    *(uint64_t*)0x7fff001fee70 = v10956;

    // 0x14221a2ef: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t877;
    *(uint8_t*)0x7fff001fee8e = t878;
    *(uint8_t*)0x7fff001fee8d = t879;
    *(uint8_t*)0x7fff001fee8c = t880;
    *(uint8_t*)0x7fff001fee8b = t881;
    *(uint8_t*)0x7fff001fee8a = t882;
    *(uint8_t*)0x7fff001fee89 = t883;
    *(uint64_t*)0x7fff001fee88 = v11161;

    // 0x14221a2f7: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t884;
    *(uint8_t*)0x7fff001fef2e = t885;
    *(uint8_t*)0x7fff001fef2d = t886;
    *(uint8_t*)0x7fff001fef2c = t887;
    *(uint8_t*)0x7fff001fef2b = t888;
    *(uint8_t*)0x7fff001fef2a = t889;
    *(uint8_t*)0x7fff001fef29 = t890;
    *(uint64_t*)0x7fff001fef28 = v11278;

    // 0x14221a301: adc r15d, 0
    *(bytes<0>*)<sym> = t891;

    // 0x14221a305: sub r15d, eax
    *(bytes<0>*)<sym> = t892;

    // 0x14221a308: add r15d, 0x1516cd
    *(bytes<0>*)<sym> = t893;

    // 0x14221a33c: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t894;
    *(uint8_t*)0x7fff001fef46 = t895;
    *(uint8_t*)0x7fff001fef45 = t896;
    *(uint8_t*)0x7fff001fef44 = t897;
    *(uint8_t*)0x7fff001fef43 = t898;
    *(uint8_t*)0x7fff001fef42 = t899;
    *(uint8_t*)0x7fff001fef41 = t900;
    *(uint64_t*)0x7fff001fef40 = v11388;

    // 0x14221a38e: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t901;
    *(uint8_t*)0x7fff001fefb6 = t902;
    *(uint8_t*)0x7fff001fefb5 = t903;
    *(uint8_t*)0x7fff001fefb4 = t904;
    *(uint8_t*)0x7fff001fefb3 = t905;
    *(uint8_t*)0x7fff001fefb2 = t906;
    *(uint8_t*)0x7fff001fefb1 = t907;
    *(uint64_t*)0x7fff001fefb0 = v11527;

    // 0x14221a3f6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t908;
    *(uint8_t*)0x7fff001fefde = t909;
    *(uint8_t*)0x7fff001fefdd = t910;
    *(uint8_t*)0x7fff001fefdc = t911;
    *(uint8_t*)0x7fff001fefdb = t912;
    *(uint8_t*)0x7fff001fefda = t913;
    *(uint8_t*)0x7fff001fefd9 = t914;
    *(uint64_t*)0x7fff001fefd8 = v11634;

    // 0x140456612: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x140456617;

    // 0x14045661f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x140456623;

    // 0x1400f866b: push r14
    *(uint8_t*)0x7fff001feff7 = t915;
    *(uint8_t*)0x7fff001feff6 = t916;
    *(uint8_t*)0x7fff001feff5 = t917;
    *(uint8_t*)0x7fff001feff4 = t918;
    *(uint8_t*)0x7fff001feff3 = t919;
    *(uint8_t*)0x7fff001feff2 = t920;
    *(uint8_t*)0x7fff001feff1 = t921;
    *(uint64_t*)0x7fff001feff0 = v11877;

    // 0x1400f866d: push rsi
    *(uint8_t*)0x7fff001fefef = t922;
    *(uint8_t*)0x7fff001fefee = t923;
    *(uint8_t*)0x7fff001fefed = t924;
    *(uint8_t*)0x7fff001fefec = t925;
    *(uint8_t*)0x7fff001fefeb = t926;
    *(uint8_t*)0x7fff001fefea = t927;
    *(uint8_t*)0x7fff001fefe9 = t928;
    *(uint64_t*)0x7fff001fefe8 = v11885;

    // 0x1400f866e: push rdi
    *(uint8_t*)0x7fff001fefe7 = t929;
    *(uint8_t*)0x7fff001fefe6 = t930;
    *(uint8_t*)0x7fff001fefe5 = t931;
    *(uint8_t*)0x7fff001fefe4 = t932;
    *(uint8_t*)0x7fff001fefe3 = t933;
    *(uint8_t*)0x7fff001fefe2 = t934;
    *(uint8_t*)0x7fff001fefe1 = t935;
    *(uint64_t*)0x7fff001fefe0 = v11917;

    // 0x1400f866f: push rbx
    *(uint8_t*)0x7fff001fefdf = t936;
    *(uint8_t*)0x7fff001fefde = t937;
    *(uint8_t*)0x7fff001fefdd = t938;
    *(uint8_t*)0x7fff001fefdc = t939;
    *(uint8_t*)0x7fff001fefdb = t940;
    *(uint8_t*)0x7fff001fefda = t941;
    *(uint8_t*)0x7fff001fefd9 = t942;
    *(uint64_t*)0x7fff001fefd8 = v11915;

    // 0x1400f86a4: cmp rdx, rsi
    *(bytes<0>*)<sym> = t943;

    // 0x1400f86e9: cmp qword ptr [rdx + 8], rsi
    *(bytes<0>*)<sym> = t943;

    // 0x1400f8717: imul ecx, ebx, 0xe31258cb
    *(bytes<0>*)<sym> = t944;

    // 0x1400f871d: xor ecx, 0xb7ee5fdb
    *(bytes<0>*)<sym> = t945;
```
