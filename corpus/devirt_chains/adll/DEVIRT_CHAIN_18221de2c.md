# Devirtualized pseudocode — chain adll_18221de2c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221de2c` |
| seed | `0xac1ff93c40bf217e` |
| insns_emulated | `4127` |
| expected_insns | `1770` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd5ce3bc45298de7c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1687 |
| raw mem_writes | 6207 |
| stmts after lifting | 3482 |
| constant-only writes before fold | 1630 |
| constant-only writes after fold  | 1630 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1000 |
| CSE duplicate RHS avoided | 98 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x8f28bc6c79c03cf5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xd5ce3bc45298de7e
```

## CSE common sub-expressions

```
    t1 = (v3783 & v3779)
    t2 = (0x10 + v3781)
    t3 = (v3792 & v3779)
    t4 = (v3781 >> 0x21)
    t5 = zext<?>(v3816)
    t6 = (v3817 << 0x21)
    t7 = (v3825 | v3794)
    t8 = (v3839 - v3832)
    t9 = (v4066 - v4068)
   t10 = (v4190 - v4068)
   t11 = (v4222 >> 0x21)
   t12 = (0x8 + v4068)
   t13 = (v4231 & v4233)
   t14 = zext<?>(v4250)
   t15 = (v4251 << 0x21)
   t16 = (v4259 | v4235)
   t17 = (v4273 - v4266)
   t18 = (v4287 - v4266)
   t19 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t20 = (v5702 ^ v5700)
   t21 = (v5704 * v5700)
   t22 = (v5715 >> 0x3c)
   t23 = (v5724 >> 0x20)
   t24 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
   t25 = (v5742 ^ v5740)
   t26 = (v5744 * v5740)
   t27 = (v5755 >> 0x3c)
   t28 = (v5764 >> 0x20)
   t29 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
   t30 = (v5733 ^ v5711)
   t31 = (v5780 * v5700)
   t32 = (v5773 ^ v5751)
   t33 = (v5791 * v5740)
   t34 = (v5804 ^ v5802)
   t35 = (v5806 * v5802)
   t36 = (v5817 >> 0x3c)
   t37 = (v5826 >> 0x20)
   t38 = (v5828 >> (zext<64>(extract<7:0>(v5819)) & 0x3f))
   t39 = (v5835 ^ v5813)
   t40 = (v5842 * v5802)
   t41 = (v5849 ^ v5798)
   t42 = (v5862 ^ v5860)
   t43 = (v5864 * v5860)
   t44 = (v5875 >> 0x3c)
   t45 = (v5884 >> 0x20)
   t46 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
   t47 = (v5900 ^ v5853)
   t48 = (v5893 ^ v5871)
   t49 = (v5909 * v5860)
   t50 = (v5916 ^ v5798)
   t51 = (v5927 ^ v5920)
   t52 = (v5787 ^ v5798)
   t53 = (v5993 + v5975)
   t54 = (v5929 | v5902)
   t55 = concat(0x0, ((v6015 == 1) ? 0x1 : 0x0))
   t56 = (v6021 ^ v6019)
   t57 = (v6023 * v6019)
   t58 = (v6034 >> 0x3c)
   t59 = (v6043 >> 0x20)
   t60 = (v6045 >> (zext<64>(extract<7:0>(v6036)) & 0x3f))
   t61 = (v6052 ^ v6030)
   t62 = (v6059 * v6019)
   t63 = (v6066 ^ v5798)
   t64 = concat(0x0, ((v6092 == 1) ? 0x1 : 0x0))
   t65 = (v6102 ^ v6098)
   t66 = (v6104 * v6098)
   t67 = (v6115 >> 0x3c)
   t68 = (v6124 >> 0x20)
   t69 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
   t70 = zext<?>(v6140)
   t71 = (v6133 ^ v6111)
   t72 = (v6159 * v6098)
   t73 = (v6172 ^ v6170)
   t74 = (v6174 * v6170)
   t75 = (v6185 >> 0x3c)
   t76 = (v6194 >> 0x20)
   t77 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
   t78 = (v6203 ^ v6181)
   t79 = (v6210 * v6170)
   t80 = (v5995 * v6141)
   t81 = (v6166 ^ v6217)
   t82 = (v6232 ^ v6225)
   t83 = concat(0x0, ((v6246 == 1) ? 0x1 : 0x0))
   t84 = (v6263 ^ v6261)
   t85 = (v6265 * v6261)
   t86 = (v6276 >> 0x3c)
   t87 = (v6285 >> 0x20)
   t88 = (v6287 >> (zext<64>(extract<7:0>(v6278)) & 0x3f))
   t89 = (v6294 ^ v6272)
   t90 = (v6301 * v6261)
   t91 = (v6308 ^ v6217)
   t92 = (v6321 ^ v6319)
   t93 = (v6323 * v6319)
   t94 = (v6334 >> 0x3c)
   t95 = (v6343 >> 0x20)
   t96 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
   t97 = (v6359 ^ v6312)
   t98 = (v6352 ^ v6330)
   t99 = (v6368 * v6319)
  t100 = (v6375 ^ v6217)
  t101 = (v6386 ^ v6379)
  t102 = (v6388 | v6361)
  t103 = (v6241 | v6395)
  t104 = concat(0x0, ((v6425 == 0) ? 0x1 : 0x0))
  t105 = (v6449 - v6221)
  t106 = -(v6476)
  t107 = (v6478 & v6486)
  t108 = (v6497 - v5625)
  t109 = (v6463 >> 0x21)
  t110 = (v6499 & v6486)
  t111 = zext<?>(v6538)
  t112 = zext<?>(v6555)
  t113 = zext<?>(v6564)
  t114 = (v6565 << 0x21)
  t115 = (v6573 | v6523)
  t116 = (v6589 ^ v6587)
  t117 = (v6591 * v6587)
  t118 = (v6602 >> 0x3c)
  t119 = (v6611 >> 0x20)
  t120 = (v6613 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t121 = (v6620 ^ v6598)
  t122 = (v6627 * v6587)
  t123 = (v6640 ^ v6638)
  t124 = (v6642 * v6638)
  t125 = (v6653 >> 0x3c)
  t126 = (v6662 >> 0x20)
  t127 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t128 = (v6671 ^ v6649)
  t129 = (v6678 * v6638)
  t130 = (v6685 ^ v6634)
  t131 = (v6715 - v6689)
  t132 = (v6725 + v6717)
  t133 = (v6580 ^ v6735)
  t134 = (v6739 * v6735)
  t135 = (v6750 >> 0x3c)
  t136 = (v6759 >> 0x20)
  t137 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t138 = (v6768 ^ v6746)
  t139 = (v6775 * v6735)
  t140 = (v6782 ^ v6634)
  t141 = (v6795 ^ v6793)
  t142 = (v6808 * v6793)
  t143 = (v6819 >> 0x3c)
  t144 = (v6828 >> 0x20)
  t145 = (v6830 >> (zext<64>(extract<7:0>(v6821)) & 0x3f))
  t146 = (v6844 ^ v6786)
  t147 = (v6837 ^ v6815)
  t148 = (v6853 * v6793)
  t149 = (v6860 ^ v6634)
  t150 = (v6871 ^ v6864)
  t151 = (v6873 | v6846)
  t152 = concat(extract<63:8>(v6880), ((v6885 == 1) ? 0x1 : 0x0))
  t153 = (v6891 ^ v6889)
  t154 = (v6893 * v6889)
  t155 = (v6904 >> 0x3c)
  t156 = (v6913 >> 0x20)
  t157 = (v6915 >> (zext<64>(extract<7:0>(v6906)) & 0x3f))
  t158 = (v6922 ^ v6900)
  t159 = (v6929 * v6889)
  t160 = (v6936 ^ v6634)
  t161 = concat(0x0, ((v6966 == 1) ? 0x1 : 0x0))
  t162 = (v7073 - v7065)
  t163 = (v7083 + v7075)
  t164 = (v7197 - v7195)
  t165 = (v7207 + v7199)
  t166 = (v7221 ^ v7217)
  t167 = (v7223 * v7217)
  t168 = (v7234 >> 0x3c)
  t169 = (v7243 >> 0x20)
  t170 = (v7245 >> (zext<64>(extract<7:0>(v7236)) & 0x3f))
  t171 = (v7261 ^ v7259)
  t172 = (v7265 * v7259)
  t173 = (v7276 >> 0x3c)
  t174 = (v7285 >> 0x20)
  t175 = (v7287 >> (zext<64>(extract<7:0>(v7278)) & 0x3f))
  t176 = (v7252 ^ v7230)
  t177 = (v7301 * v7217)
  t178 = (v7294 ^ v7272)
  t179 = (v7312 * v7259)
  t180 = (v7319 ^ v7308)
  t181 = (v7330 ^ v7323)
  t182 = (v7341 ^ v7339)
  t183 = (v7343 * v7339)
  t184 = (v7354 >> 0x3c)
  t185 = (v7363 >> 0x20)
  t186 = (v7365 >> (zext<64>(extract<7:0>(v7356)) & 0x3f))
  t187 = (v7372 ^ v7350)
  t188 = (v7379 * v7339)
  t189 = (v7386 ^ v7308)
  t190 = (v7397 ^ v7390)
  t191 = (v7408 ^ v7406)
  t192 = (v7410 * v7406)
  t193 = (v7421 >> 0x3c)
  t194 = (v7430 >> 0x20)
  t195 = (v7432 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
  t196 = (v7399 | v7332)
  t197 = (v7439 ^ v7417)
  t198 = (v7453 * v7406)
  t199 = (v7460 ^ v7308)
  t200 = (v7471 ^ v7464)
  t201 = (v7518 - v7510)
  t202 = (v7473 | v7446)
  t203 = concat(0x0, ((v7555 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7601)
  t205 = (v7640 - v7065)
  t206 = (v7679 + v7671)
  t207 = (v7510 + v2792)
  t208 = (v7705 + v7697)
  t209 = (v7740 - v3100)
  t210 = concat(0x0, ((v7763 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7769)
  t212 = (v7770 | v2911)
  t213 = zext<?>(v7925)
  t214 = zext<?>(v7933)
  t215 = zext<?>(v7942)
  t216 = zext<?>(v7949)
  t217 = (v7742 * v8005)
  t218 = zext<?>(v8027)
  t219 = zext<?>(v8032)
  t220 = zext<?>(v8040)
  t221 = zext<?>(v8048)
  t222 = (v8056 >> 0x1a)
  t223 = zext<?>(v8065)
  t224 = zext<?>(v8081)
  t225 = (v8098 >> 0x19)
  t226 = zext<?>(v8127)
  t227 = concat(0x0, (((~(v8144) & ~(v8148)) == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, (((~(v8161) & ~(v8165)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v8169)
  t230 = zext<?>(v8178)
  t231 = zext<?>(v8189)
  t232 = zext<?>(v8198)
  t233 = (v8199 << 0x1a)
  t234 = (v8049 | v8209)
  t235 = zext<?>(v8225)
  t236 = zext<?>(v8233)
  t237 = (v8241 >> 0x34)
  t238 = (v8281 >> 0x33)
  t239 = zext<?>(v8308)
  t240 = concat(0x0, (((~(v8325) & ~(v8329)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v8333)
  t242 = concat(0x0, ((v8354 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v8358)
  t244 = zext<?>(v8366)
  t245 = concat(0x0, (((~(v8383) & ~(v8387)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v8391)
  t247 = zext<?>(v8400)
  t248 = concat(0x0, ((v8421 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v8425)
  t250 = zext<?>(v8433)
  t251 = zext<?>(v8441)
  t252 = zext<?>(v8450)
  t253 = zext<?>(v8459)
  t254 = zext<?>(v8468)
  t255 = (v8469 << 0x34)
  t256 = (v8216 & v8484)
  t257 = (v8486 | v8477)
  t258 = (v8500 - v8502)
  t259 = (v8504 - v8023)
  t260 = (v8023 + v8502)
  t261 = (v8547 - v8549)
  t262 = (v8551 * v8561)
  t263 = (v8579 + v8549)
  t264 = zext<?>(v8604)
  t265 = zext<?>(v8607)
  t266 = zext<?>(v8615)
  t267 = zext<?>(v8626)
  t268 = zext<?>(v8631)
  t269 = zext<?>(v8639)
  t270 = zext<?>(v8648)
  t271 = zext<?>(v8657)
  t272 = zext<?>(v8666)
  t273 = (v8674 >> 0x1f)
  t274 = (v8683 >> 0x1e)
  t275 = zext<?>(v8692)
  t276 = concat(0x0, ((v8709 == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, (((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8734)
  t279 = zext<?>(v8745)
  t280 = zext<?>(v8750)
  t281 = zext<?>(v8758)
  t282 = zext<?>(v8767)
  t283 = zext<?>(v8776)
  t284 = (v8768 << 0x1f)
  t285 = (v8667 | v8784)
  t286 = (v8798 >> 0x3e)
  t287 = concat(extract<63:8>(v8735), ((v8812 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, (((v8709 == 1) ? 0x1 : 0x0) & ((v8812 == 1) ? 0x1 : 0x0)))
  t289 = concat(extract<63:8>(v8735), ((v8825 == 1) ? 0x1 : 0x0))
  t290 = concat(extract<63:8>(v8735), (((v8825 == 1) ? 0x1 : 0x0) | (((v8709 == 1) ? 0x1 : 0x0) & ((v8812 == 1) ? 0x1 : 0x0))))
  t291 = zext<?>(v8840)
  t292 = zext<?>(v8849)
  t293 = concat(extract<63:8>(v8850), ((v8863 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, ((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8863 == 1) ? 0x1 : 0x0)))
  t295 = concat(extract<63:8>(v8850), (((~(v8876) & ~(v8880)) == 1) ? 0x1 : 0x0))
  t296 = concat(extract<63:8>(v8850), ((((~(v8876) & ~(v8880)) == 1) ? 0x1 : 0x0) | ((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8863 == 1) ? 0x1 : 0x0))))
  t297 = concat(extract<63:8>(v8735), ((((v8825 == 1) ? 0x1 : 0x0) | (((v8709 == 1) ? 0x1 : 0x0) & ((v8812 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8800)))
  t298 = concat(extract<63:8>(v8735), (((((v8825 == 1) ? 0x1 : 0x0) | (((v8709 == 1) ? 0x1 : 0x0) & ((v8812 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8800)) - (((((~(v8876) & ~(v8880)) == 1) ? 0x1 : 0x0) | ((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8863 == 1) ? 0x1 : 0x0))) + zext<?>(v8899))))
  t299 = (v8909 & v8791)
  t300 = concat(extract<63:8>(v8735), ((((((v8825 == 1) ? 0x1 : 0x0) | (((v8709 == 1) ? 0x1 : 0x0) & ((v8812 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8800)) - (((((~(v8876) & ~(v8880)) == 1) ? 0x1 : 0x0) | ((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8863 == 1) ? 0x1 : 0x0))) + zext<?>(v8899))) + 0x2))
  t301 = zext<?>(v8927)
  t302 = (v8928 << 0x3e)
  t303 = (v8911 | v8930)
  t304 = (v8944 - v8937)
  t305 = zext<?>(v8998)
  t306 = zext<?>(v9001)
  t307 = (v9002 + v9002)
  t308 = (v8502 + v9017)
  t309 = (v9019 - v9009)
  t310 = (v9021 & v9050)
  t311 = (v9059 >> 0x21)
  t312 = (v9068 >> 0x20)
  t313 = zext<?>(v9077)
  t314 = zext<?>(v9093)
  t315 = (v9023 & v9050)
  t316 = zext<?>(v9117)
  t317 = zext<?>(v9126)
  t318 = (v9127 << 0x21)
  t319 = (v9102 - v8937)
  t320 = (v9142 + v9135)
  t321 = (v9170 - v9162)
  t322 = (v9215 - v9162)
  t323 = zext<?>(v9260)
  t324 = zext<?>(v9265)
  t325 = zext<?>(v9293)
  t326 = (v9301 >> 0x1a)
  t327 = concat(0x0, (((~(v9344) & ~(v9348)) == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v9352)
  t329 = zext<?>(v9363)
  t330 = zext<?>(v9372)
  t331 = (v9373 << 0x1a)
  t332 = (v9294 | v9383)
  t333 = zext<?>(v9399)
  t334 = (v9407 >> 0x34)
  t335 = concat(0x0, (((~(v9455) & ~(v9459)) == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, ((v9475 == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v9479)
  t338 = zext<?>(v9487)
  t339 = zext<?>(v9542)
  t340 = zext<?>(v9551)
  t341 = (v9552 << 0x34)
  t342 = (v9390 & v9567)
  t343 = (v9569 - v9162)
  t344 = (v9576 + v9560)
  t345 = (v8493 - v9162)
  t346 = (v9679 - v9258)
  t347 = (v9695 - v9258)
  t348 = (v9748 ^ v9744)
  t349 = (v9750 * v9744)
  t350 = (v9761 >> 0x3c)
  t351 = (v9770 >> 0x20)
  t352 = (v9772 >> (zext<64>(extract<7:0>(v9763)) & 0x3f))
  t353 = (v9779 ^ v9757)
  t354 = (v9746 ^ v9793)
  t355 = (v9795 * v9793)
  t356 = (v9806 >> 0x3c)
  t357 = (v9815 >> 0x20)
  t358 = (v9817 >> (zext<64>(extract<7:0>(v9808)) & 0x3f))
  t359 = (v9786 * v9744)
  t360 = (v9824 ^ v9802)
  t361 = (v9835 * v9793)
  t362 = (v9842 ^ v9831)
  t363 = (v9853 ^ v9846)
  t364 = (v9862 - v9866)
  t365 = (v9855 * v9888)
  t366 = (v9890 - v9880)
  t367 = (v9902 + v9894)
  t368 = (v10034 - v9880)
  t369 = (v10054 + v10046)
  t370 = (v10182 - v9880)
  t371 = (v10214 + v10206)
  t372 = (v10243 & 0xffffffffffffff00)
  t373 = (v10245 - v9880)
  t374 = (v10260 + v10252)
  t375 = (v10289 + v10252)
  t376 = (v9864 - v10429)
  t377 = (v10466 + v10429)
  t378 = (v10598 * v8561)
  t379 = (v10817 + v3100)
  t380 = zext<?>(v10900)
  t381 = zext<?>(v10903)
  t382 = zext<?>(v10911)
  t383 = zext<?>(v10920)
  t384 = zext<?>(v10929)
  t385 = zext<?>(v10938)
  t386 = zext<?>(v10949)
  t387 = zext<?>(v10954)
  t388 = zext<?>(v10962)
  t389 = zext<?>(v10972)
  t390 = concat(0x0, ((v10989 == 1) ? 0x1 : 0x0))
  t391 = concat(0x0, (((~(v11006) & ~(v11010)) == 1) ? 0x1 : 0x0))
  t392 = zext<?>(v11016)
  t393 = zext<?>(v11027)
  t394 = zext<?>(v11032)
  t395 = zext<?>(v11041)
  t396 = (v11042 << 0x1a)
  t397 = (v10963 | v11052)
  t398 = zext<?>(v11066)
  t399 = zext<?>(v11074)
  t400 = zext<?>(v11084)
  t401 = concat(0x0, ((v11104 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v11108)
  t403 = concat(0x0, ((v11125 == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v11133)
  t405 = zext<?>(v11141)
  t406 = zext<?>(v11150)
  t407 = concat(0x0, ((v11171 == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v11175)
  t409 = concat(0x0, (((~(v11192) & ~(v11196)) == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v11200)
  t411 = zext<?>(v11208)
  t412 = zext<?>(v11216)
  t413 = zext<?>(v11225)
  t414 = zext<?>(v11234)
  t415 = (v11235 << 0x34)
  t416 = (v11059 & v11250)
  t417 = (v11252 + v11243)
  t418 = (v11259 + v11296)
  t419 = (v11315 - v11267)
  t420 = (v11779 - v11343)
  t421 = (v11781 - v11772)
  t422 = (v11799 + v11797)
  t423 = (v11823 + v11809)
  t424 = (v11854 * v8005)
  t425 = (v11852 + v11862)
  t426 = (v11868 - v11862)
  t427 = (v11917 - v11915)
  t428 = (v11927 + v11919)
  t429 = (v11945 - v11943)
  t430 = (v11955 + v11947)
  t431 = (v11969 - v11943)
  t432 = (v11987 + v11979)
  t433 = (v11915 + v2792)
  t434 = (v12025 + v12017)
  t435 = (v12054 * v12056)
  t436 = (v12062 + v12058)
  t437 = (v12056 * v12085)
  t438 = (v12085 + v12091)
  t439 = (v12119 + v12111)
  t440 = (v12141 + v12133)
  t441 = (v12087 + v3139)
  t442 = (v12195 + v12187)
  t443 = (v12197 + v11487)
  t444 = (v12249 * v12403)
  t445 = (v12409 >> 0x20)
  t446 = (v12418 >> 0x3c)
  t447 = (v12411 >> (zext<64>(extract<7:0>(v12420)) & 0x3f))
  t448 = (v12427 ^ v12405)
  t449 = (v12434 * v12403)
  t450 = (v12441 ^ v12399)
  t451 = (v12452 * v12445)
  t452 = -(v12454)
  t453 = (v12470 * v12445)
  t454 = -(v12472)
  t455 = (v12488 * v12445)
  t456 = -(v12490)
  t457 = (v12506 * v12445)
  t458 = -(v12508)
  t459 = (v12524 * v12445)
  t460 = (v12530 ^ v12399)
  t461 = (v12532 ^ v12526)
  t462 = (v12546 * v12445)
  t463 = (v12552 - v12548)
  t464 = extract<63:56>(v2056)
  t465 = extract<55:48>(v2056)
  t466 = extract<47:40>(v2056)
  t467 = extract<39:32>(v2056)
  t468 = extract<31:24>(v2056)
  t469 = extract<23:16>(v2056)
  t470 = extract<15:8>(v2056)
  t471 = extract<63:56>(v2055)
  t472 = extract<55:48>(v2055)
  t473 = extract<47:40>(v2055)
  t474 = extract<39:32>(v2055)
  t475 = extract<31:24>(v2055)
  t476 = extract<23:16>(v2055)
  t477 = extract<15:8>(v2055)
  t478 = extract<63:56>(v2049)
  t479 = extract<55:48>(v2049)
  t480 = extract<47:40>(v2049)
  t481 = extract<39:32>(v2049)
  t482 = extract<31:24>(v2049)
  t483 = extract<23:16>(v2049)
  t484 = extract<15:8>(v2049)
  t485 = extract<63:56>(v2053)
  t486 = extract<55:48>(v2053)
  t487 = extract<47:40>(v2053)
  t488 = extract<39:32>(v2053)
  t489 = extract<31:24>(v2053)
  t490 = extract<23:16>(v2053)
  t491 = extract<15:8>(v2053)
  t492 = extract<63:56>(v2054)
  t493 = extract<55:48>(v2054)
  t494 = extract<47:40>(v2054)
  t495 = extract<39:32>(v2054)
  t496 = extract<31:24>(v2054)
  t497 = extract<23:16>(v2054)
  t498 = extract<15:8>(v2054)
  t499 = extract<63:56>(v2050)
  t500 = extract<55:48>(v2050)
  t501 = extract<47:40>(v2050)
  t502 = extract<39:32>(v2050)
  t503 = extract<31:24>(v2050)
  t504 = extract<23:16>(v2050)
  t505 = extract<15:8>(v2050)
  t506 = extract<63:56>(v2059)
  t507 = extract<55:48>(v2059)
  t508 = extract<47:40>(v2059)
  t509 = extract<39:32>(v2059)
  t510 = extract<31:24>(v2059)
  t511 = extract<23:16>(v2059)
  t512 = extract<15:8>(v2059)
  t513 = extract<63:56>(v2058)
  t514 = extract<55:48>(v2058)
  t515 = extract<47:40>(v2058)
  t516 = extract<39:32>(v2058)
  t517 = extract<31:24>(v2058)
  t518 = extract<23:16>(v2058)
  t519 = extract<15:8>(v2058)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2048)
  t528 = extract<55:48>(v2048)
  t529 = extract<47:40>(v2048)
  t530 = extract<39:32>(v2048)
  t531 = extract<31:24>(v2048)
  t532 = extract<23:16>(v2048)
  t533 = extract<15:8>(v2048)
  t534 = extract<63:56>(v2051)
  t535 = extract<55:48>(v2051)
  t536 = extract<47:40>(v2051)
  t537 = extract<39:32>(v2051)
  t538 = extract<31:24>(v2051)
  t539 = extract<23:16>(v2051)
  t540 = extract<15:8>(v2051)
  t541 = extract<63:56>(v2981)
  t542 = extract<55:48>(v2981)
  t543 = extract<47:40>(v2981)
  t544 = extract<39:32>(v2981)
  t545 = extract<31:24>(v2981)
  t546 = extract<23:16>(v2981)
  t547 = extract<15:8>(v2981)
  t548 = extract<63:56>(v3007)
  t549 = extract<55:48>(v3007)
  t550 = extract<47:40>(v3007)
  t551 = extract<39:32>(v3007)
  t552 = extract<31:24>(v3007)
  t553 = extract<23:16>(v3007)
  t554 = extract<15:8>(v3007)
  t555 = extract<63:56>(v3020)
  t556 = extract<55:48>(v3020)
  t557 = extract<47:40>(v3020)
  t558 = extract<39:32>(v3020)
  t559 = extract<31:24>(v3020)
  t560 = extract<23:16>(v3020)
  t561 = extract<15:8>(v3020)
  t562 = extract<63:56>(v3035)
  t563 = extract<55:48>(v3035)
  t564 = extract<47:40>(v3035)
  t565 = extract<39:32>(v3035)
  t566 = extract<31:24>(v3035)
  t567 = extract<23:16>(v3035)
  t568 = extract<15:8>(v3035)
  t569 = extract<63:56>(v3048)
  t570 = extract<55:48>(v3048)
  t571 = extract<47:40>(v3048)
  t572 = extract<39:32>(v3048)
  t573 = extract<31:24>(v3048)
  t574 = extract<23:16>(v3048)
  t575 = extract<15:8>(v3048)
  t576 = extract<63:56>(v3061)
  t577 = extract<55:48>(v3061)
  t578 = extract<47:40>(v3061)
  t579 = extract<39:32>(v3061)
  t580 = extract<31:24>(v3061)
  t581 = extract<23:16>(v3061)
  t582 = extract<15:8>(v3061)
  t583 = extract<63:56>(v3074)
  t584 = extract<55:48>(v3074)
  t585 = extract<47:40>(v3074)
  t586 = extract<39:32>(v3074)
  t587 = extract<31:24>(v3074)
  t588 = extract<23:16>(v3074)
  t589 = extract<15:8>(v3074)
  t590 = extract<63:56>(v3087)
  t591 = extract<55:48>(v3087)
  t592 = extract<47:40>(v3087)
  t593 = extract<39:32>(v3087)
  t594 = extract<31:24>(v3087)
  t595 = extract<23:16>(v3087)
  t596 = extract<15:8>(v3087)
  t597 = extract<63:56>(v3100)
  t598 = extract<55:48>(v3100)
  t599 = extract<47:40>(v3100)
  t600 = extract<39:32>(v3100)
  t601 = extract<31:24>(v3100)
  t602 = extract<23:16>(v3100)
  t603 = extract<15:8>(v3100)
  t604 = extract<63:56>(v3113)
  t605 = extract<55:48>(v3113)
  t606 = extract<47:40>(v3113)
  t607 = extract<39:32>(v3113)
  t608 = extract<31:24>(v3113)
  t609 = extract<23:16>(v3113)
  t610 = extract<15:8>(v3113)
  t611 = extract<63:56>(v3033)
  t612 = extract<55:48>(v3033)
  t613 = extract<47:40>(v3033)
  t614 = extract<39:32>(v3033)
  t615 = extract<31:24>(v3033)
  t616 = extract<23:16>(v3033)
  t617 = extract<15:8>(v3033)
  t618 = extract<63:56>(v3526)
  t619 = extract<55:48>(v3526)
  t620 = extract<47:40>(v3526)
  t621 = extract<39:32>(v3526)
  t622 = extract<31:24>(v3526)
  t623 = extract<23:16>(v3526)
  t624 = extract<15:8>(v3526)
  t625 = (v3794 - v3785)
  t626 = (extract<31:0>(v3801) + zext<?>(v3810))
  t627 = (v4235 - 0x8)
  t628 = (extract<31:0>(v4224) + zext<?>(v4244))
  t629 = extract<63:56>(v5975)
  t630 = extract<55:48>(v5975)
  t631 = extract<47:40>(v5975)
  t632 = extract<39:32>(v5975)
  t633 = extract<31:24>(v5975)
  t634 = extract<23:16>(v5975)
  t635 = extract<15:8>(v5975)
  t636 = (v6070 - v6077)
  t637 = (extract<31:0>(v6096) & extract<31:0>(v6017))
  t638 = extract<63:56>(v6141)
  t639 = extract<55:48>(v6141)
  t640 = extract<47:40>(v6141)
  t641 = extract<39:32>(v6141)
  t642 = extract<31:24>(v6140)
  t643 = extract<23:16>(v6140)
  t644 = extract<15:8>(v6140)
  t645 = extract<63:56>(v6395)
  t646 = extract<55:48>(v6395)
  t647 = extract<47:40>(v6395)
  t648 = extract<39:32>(v6395)
  t649 = extract<31:24>(v6395)
  t650 = extract<23:16>(v6395)
  t651 = extract<15:8>(v6395)
  t652 = (v6523 - v6488)
  t653 = (0x1d2215d7 + zext<?>(v6532))
  t654 = (v6488 - 0x1)
  t655 = ((v6538 + 0xffffffff) + zext<?>(v6549))
  t656 = (v6555 - extract<31:0>(v6516))
  t657 = extract<63:56>(v6697)
  t658 = extract<55:48>(v6697)
  t659 = extract<47:40>(v6697)
  t660 = extract<39:32>(v6697)
  t661 = extract<31:24>(v6697)
  t662 = extract<23:16>(v6697)
  t663 = extract<15:8>(v6697)
  t664 = extract<63:56>(v6737)
  t665 = extract<55:48>(v6737)
  t666 = extract<47:40>(v6737)
  t667 = extract<39:32>(v6737)
  t668 = extract<31:24>(v6737)
  t669 = extract<23:16>(v6737)
  t670 = extract<15:8>(v6737)
  t671 = (v6940 - v6958)
  t672 = (extract<31:0>(v7557) | 0x1)
  t673 = extract<63:56>(v7719)
  t674 = extract<55:48>(v7719)
  t675 = extract<47:40>(v7719)
  t676 = extract<39:32>(v7719)
  t677 = extract<31:24>(v7719)
  t678 = extract<23:16>(v7719)
  t679 = extract<15:8>(v7719)
  t680 = (extract<31:0>(v7767) & extract<31:0>(v7765))
  t681 = (0x27dd3751 & extract<31:0>(v7738))
  t682 = (v7925 + v7925)
  t683 = extract<31:0>((v7915 + v7738))
  t684 = (v7942 - v7933)
  t685 = extract<63:56>(v8005)
  t686 = extract<55:48>(v8005)
  t687 = extract<47:40>(v8005)
  t688 = extract<39:32>(v8005)
  t689 = extract<31:24>(v8005)
  t690 = extract<23:16>(v8005)
  t691 = extract<15:8>(v8005)
  t692 = extract<31:0>(v7738)
  t693 = (v8027 & 0x3ffffff)
  t694 = (v7942 & 0x3ffffff)
  t695 = (v7949 & 0x3ffffff)
  t696 = extract<31:0>(v8058)
  t697 = extract<63:56>(v8058)
  t698 = extract<55:48>(v8058)
  t699 = extract<47:40>(v8058)
  t700 = extract<39:32>(v8058)
  t701 = extract<31:24>(v8058)
  t702 = extract<23:16>(v8058)
  t703 = extract<15:8>(v8058)
  t704 = (v8065 & 0x3ffffff)
  t705 = extract<63:56>(v8100)
  t706 = extract<55:48>(v8100)
  t707 = extract<47:40>(v8100)
  t708 = extract<39:32>(v8100)
  t709 = extract<31:24>(v8100)
  t710 = extract<23:16>(v8100)
  t711 = extract<15:8>(v8100)
  t712 = (0x38c4f793 & extract<31:0>(v8100))
  t713 = (v8032 - v8040)
  t714 = (v8048 - v8040)
  t715 = (extract<31:0>(v8068) + 0x9c627bc9)
  t716 = (v8169 + extract<31:0>(v8150))
  t717 = (v8178 - v8127)
  t718 = (v8189 - extract<31:0>(v8167))
  t719 = (v8178 & 0x3ffffff)
  t720 = (v8198 & 0x3ffffff)
  t721 = extract<63:56>(v8243)
  t722 = extract<55:48>(v8243)
  t723 = extract<47:40>(v8243)
  t724 = extract<39:32>(v8243)
  t725 = extract<31:24>(v8243)
  t726 = extract<23:16>(v8243)
  t727 = extract<15:8>(v8243)
  t728 = extract<63:56>(v8283)
  t729 = extract<55:48>(v8283)
  t730 = extract<47:40>(v8283)
  t731 = extract<39:32>(v8283)
  t732 = extract<31:24>(v8283)
  t733 = extract<23:16>(v8283)
  t734 = extract<15:8>(v8283)
  t735 = (0x1cce & extract<31:0>(v8283))
  t736 = (v8081 - v8225)
  t737 = (0x9c627bc9 + extract<31:0>(v8150))
  t738 = (v8333 & 0x3ffffff)
  t739 = (extract<31:0>(v8356) & extract<31:0>(v8150))
  t740 = (v8358 | extract<31:0>(v8331))
  t741 = (v8233 - v8225)
  t742 = (v8127 + extract<31:0>(v8167))
  t743 = -(v8391)
  t744 = (v8400 & 0x3ffffff)
  t745 = (extract<31:0>(v8423) & extract<31:0>(v8167))
  t746 = (v8425 | extract<31:0>(v8389))
  t747 = (v8433 + v8308)
  t748 = (0xe67 + extract<31:0>(v8243))
  t749 = (v8450 + v8366)
  t750 = (v8459 - v8441)
  t751 = extract<63:56>(v8528)
  t752 = extract<55:48>(v8528)
  t753 = extract<47:40>(v8528)
  t754 = extract<39:32>(v8528)
  t755 = extract<31:24>(v8528)
  t756 = extract<23:16>(v8528)
  t757 = extract<15:8>(v8528)
  t758 = extract<63:56>(v8561)
  t759 = extract<55:48>(v8561)
  t760 = extract<47:40>(v8561)
  t761 = extract<39:32>(v8561)
  t762 = extract<31:24>(v8561)
  t763 = extract<23:16>(v8561)
  t764 = extract<15:8>(v8561)
  t765 = extract<63:56>(v8583)
  t766 = extract<55:48>(v8583)
  t767 = extract<47:40>(v8583)
  t768 = extract<39:32>(v8583)
  t769 = extract<31:24>(v8583)
  t770 = extract<23:16>(v8583)
  t771 = extract<15:8>(v8583)
  t772 = extract<31:0>(v8602)
  t773 = (v8604 & 0xcc4fce5)
  t774 = (v8607 + v8607)
  t775 = extract<31:0>((v7738 + v8624))
  t776 = (v8626 & 0x7fffffff)
  t777 = -(v8615)
  t778 = (v8639 + extract<31:0>(v7738))
  t779 = (v8648 + 0x4cc4fce5)
  t780 = (v8657 & 0x7fffffff)
  t781 = (extract<31:0>(v8685) & 0x316e4a39)
  t782 = (v8631 - 0x4cc4fce5)
  t783 = (v8666 - v8631)
  t784 = (extract<31:0>(v8676) + extract<31:0>(v8715))
  t785 = extract<31:0>((v8735 + v8743))
  t786 = (v8745 & 0x7fffffff)
  t787 = (v8745 - v8692)
  t788 = (v8758 - extract<31:0>(v8732))
  t789 = (0x7fffffff & v8767)
  t790 = (v8734 & 0x7fffffff)
  t791 = (v8750 - 0x58b7251c)
  t792 = (v8692 + extract<31:0>(v8732))
  t793 = -(v8840)
  t794 = (v8849 & 0x7fffffff)
  t795 = (v8776 - v8750)
  t796 = ((((((v8825 == 1) ? 0x1 : 0x0) | (((v8709 == 1) ? 0x1 : 0x0) & ((v8812 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8800)) - (((((~(v8876) & ~(v8880)) == 1) ? 0x1 : 0x0) | ((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8863 == 1) ? 0x1 : 0x0))) + zext<?>(v8899))) + 0x2)
  t797 = zext<?>(v8926)
  t798 = extract<31:0>(v8996)
  t799 = (v8998 & 0x71d9c819)
  t800 = extract<63:56>(v9031)
  t801 = extract<55:48>(v9031)
  t802 = extract<47:40>(v9031)
  t803 = extract<39:32>(v9031)
  t804 = extract<31:24>(v9031)
  t805 = extract<23:16>(v9031)
  t806 = extract<15:8>(v9031)
  t807 = (extract<31:0>(v9070) & 0x2d3c12d7)
  t808 = (v9052 - v9017)
  t809 = (extract<31:0>(v9061) + zext<?>(v9087))
  t810 = (v9052 - v9102)
  t811 = (v9093 - (v9077 + zext<?>(v9111)))
  t812 = (v9117 + 0x569e096b)
  t813 = extract<63:56>(v9239)
  t814 = extract<55:48>(v9239)
  t815 = extract<47:40>(v9239)
  t816 = extract<39:32>(v9239)
  t817 = extract<31:24>(v9239)
  t818 = extract<23:16>(v9239)
  t819 = extract<15:8>(v9239)
  t820 = extract<31:0>(v9258)
  t821 = (v9260 - 0x9e5bf5a)
  t822 = (v9265 & 0x3ffffff)
  t823 = (0x21a40a6 - v9293)
  t824 = (extract<31:0>(v9303) + extract<31:0>(v9350))
  t825 = (v9352 - 0x910aebc2)
  t826 = (v9363 - 0x1)
  t827 = (v9372 & 0x3ffffff)
  t828 = (0x2f5143d - v9399)
  t829 = (v9352 & 0x3ffffff)
  t830 = (extract<31:0>(v9477) & extract<31:0>(v9350))
  t831 = (v9479 | extract<31:0>(v9461))
  t832 = (v9487 + extract<31:0>(v9409))
  t833 = (v9542 - 0x3a5)
  t834 = extract<63:56>(v9660)
  t835 = extract<55:48>(v9660)
  t836 = extract<47:40>(v9660)
  t837 = extract<39:32>(v9660)
  t838 = extract<31:24>(v9660)
  t839 = extract<23:16>(v9660)
  t840 = extract<15:8>(v9660)
  t841 = extract<63:56>(v10399)
  t842 = extract<55:48>(v10399)
  t843 = extract<47:40>(v10399)
  t844 = extract<39:32>(v10399)
  t845 = extract<31:24>(v10399)
  t846 = extract<23:16>(v10399)
  t847 = extract<15:8>(v10399)
  t848 = extract<63:56>(v10470)
  t849 = extract<55:48>(v10470)
  t850 = extract<47:40>(v10470)
  t851 = extract<39:32>(v10470)
  t852 = extract<31:24>(v10470)
  t853 = extract<23:16>(v10470)
  t854 = extract<15:8>(v10470)
  t855 = extract<63:56>(v10673)
  t856 = extract<55:48>(v10673)
  t857 = extract<47:40>(v10673)
  t858 = extract<39:32>(v10673)
  t859 = extract<31:24>(v10673)
  t860 = extract<23:16>(v10673)
  t861 = extract<15:8>(v10673)
  t862 = extract<31:0>(v10898)
  t863 = (v10900 & 0x1f6851)
  t864 = (v10903 + v10903)
  t865 = -(v10911)
  t866 = (v10920 + extract<31:0>(v10898))
  t867 = (v10929 + 0x21f6851)
  t868 = extract<31:0>((v10898 + v10947))
  t869 = (v10949 & 0x3ffffff)
  t870 = (v10938 & 0x3ffffff)
  t871 = (extract<31:0>(v10970) & 0x37613b7)
  t872 = (v10954 - 0x21f6851)
  t873 = (v10962 - v10954)
  t874 = (extract<31:0>(v11014) + extract<31:0>(v10995))
  t875 = extract<31:0>((v11017 + v11025))
  t876 = (v11027 - v10972)
  t877 = (v11032 - extract<31:0>(v11012))
  t878 = (v11027 & 0x3ffffff)
  t879 = (v11041 & 0x3ffffff)
  t880 = (extract<31:0>(v11082) & 0x31a)
  t881 = (v11016 & 0x3ffffff)
  t882 = (extract<31:0>(v11106) & extract<31:0>(v10995))
  t883 = (v11066 - 0x1bb09db)
  t884 = (extract<31:0>(v11131) | v11108)
  t885 = (v10972 + extract<31:0>(v11012))
  t886 = -(v11141)
  t887 = (v11150 & 0x3ffffff)
  t888 = (extract<31:0>(v11173) & extract<31:0>(v11012))
  t889 = (v11074 - v11066)
  t890 = (extract<31:0>(v11198) | v11175)
  t891 = (v11200 | v11084)
  t892 = (v11133 + extract<31:0>(v8243))
  t893 = (v11216 - v11208)
  t894 = (v11225 + 0x18d)
  t895 = extract<63:56>(v11487)
  t896 = extract<55:48>(v11487)
  t897 = extract<47:40>(v11487)
  t898 = extract<39:32>(v11487)
  t899 = extract<31:24>(v11487)
  t900 = extract<23:16>(v11487)
  t901 = extract<15:8>(v11487)
  t902 = extract<63:56>(v11500)
  t903 = extract<55:48>(v11500)
  t904 = extract<47:40>(v11500)
  t905 = extract<39:32>(v11500)
  t906 = extract<31:24>(v11500)
  t907 = extract<23:16>(v11500)
  t908 = extract<15:8>(v11500)
  t909 = extract<63:56>(v11513)
  t910 = extract<55:48>(v11513)
  t911 = extract<47:40>(v11513)
  t912 = extract<39:32>(v11513)
  t913 = extract<31:24>(v11513)
  t914 = extract<23:16>(v11513)
  t915 = extract<15:8>(v11513)
  t916 = extract<63:56>(v11526)
  t917 = extract<55:48>(v11526)
  t918 = extract<47:40>(v11526)
  t919 = extract<39:32>(v11526)
  t920 = extract<31:24>(v11526)
  t921 = extract<23:16>(v11526)
  t922 = extract<15:8>(v11526)
  t923 = extract<63:56>(v11539)
  t924 = extract<55:48>(v11539)
  t925 = extract<47:40>(v11539)
  t926 = extract<39:32>(v11539)
  t927 = extract<31:24>(v11539)
  t928 = extract<23:16>(v11539)
  t929 = extract<15:8>(v11539)
  t930 = extract<63:56>(v11565)
  t931 = extract<55:48>(v11565)
  t932 = extract<47:40>(v11565)
  t933 = extract<39:32>(v11565)
  t934 = extract<31:24>(v11565)
  t935 = extract<23:16>(v11565)
  t936 = extract<15:8>(v11565)
  t937 = extract<63:56>(v11578)
  t938 = extract<55:48>(v11578)
  t939 = extract<47:40>(v11578)
  t940 = extract<39:32>(v11578)
  t941 = extract<31:24>(v11578)
  t942 = extract<23:16>(v11578)
  t943 = extract<15:8>(v11578)
  t944 = extract<63:56>(v11591)
  t945 = extract<55:48>(v11591)
  t946 = extract<47:40>(v11591)
  t947 = extract<39:32>(v11591)
  t948 = extract<31:24>(v11591)
  t949 = extract<23:16>(v11591)
  t950 = extract<15:8>(v11591)
  t951 = extract<63:56>(v11831)
  t952 = extract<55:48>(v11831)
  t953 = extract<47:40>(v11831)
  t954 = extract<39:32>(v11831)
  t955 = extract<31:24>(v11831)
  t956 = extract<23:16>(v11831)
  t957 = extract<15:8>(v11831)
  t958 = extract<63:56>(v11896)
  t959 = extract<55:48>(v11896)
  t960 = extract<47:40>(v11896)
  t961 = extract<39:32>(v11896)
  t962 = extract<31:24>(v11896)
  t963 = extract<23:16>(v11896)
  t964 = extract<15:8>(v11896)
  t965 = extract<63:56>(v12035)
  t966 = extract<55:48>(v12035)
  t967 = extract<47:40>(v12035)
  t968 = extract<39:32>(v12035)
  t969 = extract<31:24>(v12035)
  t970 = extract<23:16>(v12035)
  t971 = extract<15:8>(v12035)
  t972 = extract<63:56>(v12247)
  t973 = extract<55:48>(v12247)
  t974 = extract<47:40>(v12247)
  t975 = extract<39:32>(v12247)
  t976 = extract<31:24>(v12247)
  t977 = extract<23:16>(v12247)
  t978 = extract<15:8>(v12247)
  t979 = extract<63:56>(v12243)
  t980 = extract<55:48>(v12243)
  t981 = extract<47:40>(v12243)
  t982 = extract<39:32>(v12243)
  t983 = extract<31:24>(v12243)
  t984 = extract<23:16>(v12243)
  t985 = extract<15:8>(v12243)
  t986 = extract<63:56>(v12285)
  t987 = extract<55:48>(v12285)
  t988 = extract<47:40>(v12285)
  t989 = extract<39:32>(v12285)
  t990 = extract<31:24>(v12285)
  t991 = extract<23:16>(v12285)
  t992 = extract<15:8>(v12285)
  t993 = extract<63:56>(v12275)
  t994 = extract<55:48>(v12275)
  t995 = extract<47:40>(v12275)
  t996 = extract<39:32>(v12275)
  t997 = extract<31:24>(v12275)
  t998 = extract<23:16>(v12275)
  t999 = extract<15:8>(v12275)
  t1000 = extract<63:56>(v12241)
  t1001 = extract<55:48>(v12241)
  t1002 = extract<47:40>(v12241)
  t1003 = extract<39:32>(v12241)
  t1004 = extract<31:24>(v12241)
  t1005 = extract<23:16>(v12241)
  t1006 = extract<15:8>(v12241)
  t1007 = extract<7:0>(v12548)
  t1008 = (0x2 * extract<7:0>(v12548))
  t1009 = (0x3 * extract<7:0>(v12548))
  t1010 = (0x4 * extract<7:0>(v12548))
  t1011 = (0x5 * extract<7:0>(v12548))
  t1012 = (0x6 * extract<7:0>(v12548))
  t1013 = (0x7 * extract<7:0>(v12548))
  t1014 = (0x8 * extract<7:0>(v12548))
  t1015 = (0x9 * extract<7:0>(v12548))
  t1016 = (0xa * extract<7:0>(v12548))
  t1017 = (0xb * extract<7:0>(v12548))
  t1018 = (0xc * extract<7:0>(v12548))
  t1019 = (0xd * extract<7:0>(v12548))
  t1020 = (0xe * extract<7:0>(v12548))
  t1021 = (0xf * extract<7:0>(v12548))
  t1022 = (0x10 * extract<7:0>(v12548))
  t1023 = (0x11 * extract<7:0>(v12548))
  t1024 = (0x12 * extract<7:0>(v12548))
  t1025 = (0x13 * extract<7:0>(v12548))
  t1026 = (0x14 * extract<7:0>(v12548))
  t1027 = (0x15 * extract<7:0>(v12548))
  t1028 = (0x16 * extract<7:0>(v12548))
  t1029 = (0x17 * extract<7:0>(v12548))
  t1030 = (0x18 * extract<7:0>(v12548))
  t1031 = (0x19 * extract<7:0>(v12548))
  t1032 = (0x1a * extract<7:0>(v12548))
  t1033 = (0x1b * extract<7:0>(v12548))
  t1034 = (0x1c * extract<7:0>(v12548))
  t1035 = (0x1d * extract<7:0>(v12548))
  t1036 = (0x1e * extract<7:0>(v12548))
  t1037 = (0x1f * extract<7:0>(v12548))
  t1038 = (0x20 * extract<7:0>(v12548))
  t1039 = (0x21 * extract<7:0>(v12548))
  t1040 = (0x22 * extract<7:0>(v12548))
  t1041 = (0x23 * extract<7:0>(v12548))
  t1042 = (0x24 * extract<7:0>(v12548))
  t1043 = (0x25 * extract<7:0>(v12548))
  t1044 = (0x26 * extract<7:0>(v12548))
  t1045 = (0x27 * extract<7:0>(v12548))
  t1046 = (0x28 * extract<7:0>(v12548))
  t1047 = (0x29 * extract<7:0>(v12548))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822c321c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18226eda9: mov rbp, rsp
    rbp = v2770;

    // 0x18226edb3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18226edbe: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18226edf7: mov rdi, rsi
    rdi = v2847;

    // 0x18226ee15: mov r14, qword ptr [r12 + 0x148]
    r14 = v2484;

    // 0x18226ee3f: mov rax, r9
    rax = v2926;

    // 0x18226ee52: or r13, rdi
    r13 = v2911;

    // 0x18226ee55: imul rdx, r13
    rdx = v2946;

    // 0x18226ee5f: mov r15, qword ptr [r12 + 8]
    r15 = v2056;

    // 0x18226ee77: mov rdi, qword ptr [r12 + 0x28]
    rdi = v2055;

    // 0x18226ee80: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18226ee89: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x18226ee8e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x18226ee9a: mov rsi, qword ptr [r12 + 0x68]
    rsi = v2050;

    // 0x18226eea3: mov rbx, qword ptr [r12 + 0xd8]
    rbx = v2059;

    // 0x18226eeb2: mov r10, qword ptr [r12 + 0x118]
    r10 = v2058;

    // 0x18226eec1: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x18226eecd: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x18226eed9: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x18226eee8: mov rsi, qword ptr [r12 + 0x188]
    rsi = v2598;

    // 0x18226eef7: mov rsi, qword ptr [r12 + 0x190]
    rsi = v2652;

    // 0x18226ef21: mov rsi, r9
    rsi = v2926;

    // 0x18226ef34: imul rdi, r13
    rdi = v3186;

    // 0x18226ef59: mov rsi, r9
    rsi = v2926;

    // 0x18226ef6c: imul rdi, r13
    rdi = v3248;

    // 0x18226ef91: mov rdx, r9
    rdx = v2926;

    // 0x18226efa4: imul rsi, r13
    rsi = v3310;

    // 0x18226efc9: mov rdx, r9
    rdx = v2926;

    // 0x18226efdc: imul rsi, r13
    rsi = v3372;

    // 0x18226f001: mov rdx, r9
    rdx = v2926;

    // 0x18226f014: imul rsi, r13
    rsi = v3434;

    // 0x18226f039: mov rdx, r9
    rdx = v2926;

    // 0x18226f04c: imul rsi, r13
    rsi = v3496;

    // 0x18226f060: mov rax, qword ptr [rbp - 0x18]
    rax = v3087;

    // 0x18226f072: mov rbx, r11
    rbx = v2805;

    // 0x18226f07c: mov rcx, r9
    rcx = v2926;

    // 0x18226f08f: imul rdx, r13
    rdx = v3573;

    // 0x18226f0f5: imul rdx, r13
    rdx = v3644;

    // 0x18226f11f: mov rdx, r15
    rdx = v3732;

    // 0x18226f132: imul rsi, r13
    rsi = v3746;

    // 0x18226f151: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3048;

    // 0x18226f155: mov rax, rdx
    rax = v3781;

    // 0x18226f158: and rax, rsi
    rax = t1;

    // 0x18226f15b: lea rcx, [rdx + 0x10]
    rcx = t2;

    // 0x18226f15f: and rcx, rsi
    rcx = t3;

    // 0x18226f162: shr rdx, 0x21
    rdx = t4;

    // 0x18226f169: adc edx, 0
    rdx = t5;

    // 0x18226f16c: shl rdx, 0x21
    rdx = t6;

    // 0x18226f170: or rdx, rcx
    rdx = t7;

    // 0x18226f173: mov rax, r15
    rax = v3732;

    // 0x18226f176: sub rax, rdx
    rax = t8;

    // 0x18226f179: imul rax, r13
    rax = v3841;

    // 0x18226f17d: mov rax, qword ptr [rax + rdx]
    rax = v3662;

    // 0x18226f18b: mov rsi, rax
    rsi = v3853;

    // 0x18226f18e: mov rdi, rax
    rdi = v3853;

    // 0x18226f198: mov rcx, rsi
    rcx = v3868;

    // 0x18226f19f: mov rax, rsi
    rax = v3868;

    // 0x18226f1ba: mov rsi, rdi
    rsi = v3859;

    // 0x18226f1c4: mov rcx, rdi
    rcx = v3919;

    // 0x18226f1cb: mov r9, rdi
    r9 = v3919;

    // 0x18226f1e9: mov rdi, rsi
    rdi = v3910;

    // 0x18226f1fa: mov rcx, rdi
    rcx = v3988;

    // 0x18226f201: mov r10, rdi
    r10 = v3988;

    // 0x18226f23a: mov rax, r14
    rax = v4064;

    // 0x18226f23d: mov r8, qword ptr [rbp - 0x90]
    r8 = v3113;

    // 0x18226f244: sub rax, r8
    rax = t9;

    // 0x18226f259: mov r10, rsi
    r10 = v3910;

    // 0x18226f263: mov rcx, r10
    rcx = v4105;

    // 0x18226f26a: mov r11, r10
    r11 = v4105;

    // 0x18226f299: mov rsi, rcx
    rsi = v4166;

    // 0x18226f2a0: mov rcx, r15
    rcx = v3732;

    // 0x18226f2a3: sub rcx, r8
    rcx = t10;

    // 0x18226f2a6: sub rcx, rax
    rcx = v4192;

    // 0x18226f2a9: add rax, r8
    rax = v4068;

    // 0x18226f2ac: imul rcx, r13
    rcx = v4200;

    // 0x18226f2b0: mov r9, qword ptr [rcx + rax]
    r9 = v3662;

    // 0x18226f2b4: mov rax, r8
    rax = v4068;

    // 0x18226f2b7: shr rax, 0x21
    rax = t11;

    // 0x18226f2bb: lea rcx, [r8 + 8]
    rcx = t12;

    // 0x18226f2c9: and rcx, rdi
    rcx = t13;

    // 0x18226f2d0: adc eax, 0
    rax = t14;

    // 0x18226f2d3: shl rax, 0x21
    rax = t15;

    // 0x18226f2d7: or rax, rcx
    rax = t16;

    // 0x18226f2da: mov rcx, r14
    rcx = v4064;

    // 0x18226f2dd: sub rcx, rax
    rcx = t17;

    // 0x18226f2e4: mov rdx, r15
    rdx = v3732;

    // 0x18226f2e7: sub rdx, rax
    rdx = t18;

    // 0x18226f2ea: add rax, rcx
    rax = v4266;

    // 0x18226f2ed: sub rdx, rcx
    rdx = v4289;

    // 0x18226f2f0: imul rdx, r13
    rdx = v4305;

    // 0x18226f2f4: mov r10, qword ptr [rdx + rax]
    r10 = v3662;

    // 0x18226f30c: mov rax, r14
    rax = v4064;

    // 0x18226f30f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2892;

    // 0x18226f319: mov r8, rax
    r8 = v4343;

    // 0x18226f320: mov rax, rcx
    rax = v4341;

    // 0x18226f337: mov rcx, r10
    rcx = v4317;

    // 0x18226f33a: mov rbx, rdi
    rbx = v4233;

    // 0x18226f347: mov rcx, r10
    rcx = v4317;

    // 0x18226f357: mov rdi, r9
    rdi = v4220;

    // 0x18226f35d: mov r11, r9
    r11 = v4220;

    // 0x18226f36b: mov r9, r10
    r9 = v4317;

    // 0x18226f393: or rbx, rdi
    rbx = v4487;

    // 0x18226f3a0: mov r11, rbx
    r11 = v4543;

    // 0x18226f3a3: mov r9, rbx
    r9 = v4543;

    // 0x18226f3a6: xor r11, r10
    r11 = v4550;

    // 0x18226f3ad: mov rcx, r11
    rcx = v4563;

    // 0x18226f3b4: mov rdi, r11
    rdi = v4563;

    // 0x18226f3cf: xor rbx, r11
    rbx = v4603;

    // 0x18226f3d6: mov rcx, rbx
    rcx = v4612;

    // 0x18226f3dd: mov rsi, rbx
    rsi = v4612;

    // 0x18226f408: mov rbx, r9
    rbx = v4554;

    // 0x18226f412: xor rbx, rdi
    rbx = v4668;

    // 0x18226f419: mov rcx, rbx
    rcx = v4690;

    // 0x18226f420: mov r15, rbx
    r15 = v4690;

    // 0x18226f44a: or rcx, r11
    rcx = v4661;

    // 0x18226f45b: mov rbx, r9
    rbx = v4554;

    // 0x18226f45e: xor rbx, r11
    rbx = v4773;

    // 0x18226f465: mov rcx, rbx
    rcx = v4784;

    // 0x18226f46c: mov r15, rbx
    r15 = v4784;

    // 0x18226f497: mov rbx, rcx
    rbx = v4845;

    // 0x18226f4a9: imul rcx, rbx
    rcx = v4865;

    // 0x18226f4b0: imul r12, r13
    r12 = v4886;

    // 0x18226f4c7: mov rax, qword ptr [rcx + rdx]
    rax = v3662;

    // 0x18226f4cb: mov rcx, rax
    rcx = v4924;

    // 0x18226f4d8: mov rdx, r14
    rdx = v4064;

    // 0x18226f4de: imul rdx, rbx
    rdx = v4940;

    // 0x18226f4f7: mov r9, r8
    r9 = v4960;

    // 0x18226f4fa: xor r9, r11
    r9 = v4962;

    // 0x18226f501: mov rcx, r9
    rcx = v4973;

    // 0x18226f508: mov rdi, r9
    rdi = v4973;

    // 0x18226f51f: mov r12, r8
    r12 = v4960;

    // 0x18226f522: xor r12, r15
    r12 = v5009;

    // 0x18226f529: mov rcx, r12
    rcx = v5020;

    // 0x18226f530: mov r9, r12
    r9 = v5020;

    // 0x18226f552: mov r15, r8
    r15 = v4960;

    // 0x18226f55c: xor r15, r11
    r15 = v5071;

    // 0x18226f563: mov rcx, r15
    rcx = v5093;

    // 0x18226f56a: mov r12, r15
    r12 = v5093;

    // 0x18226f59c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2879;

    // 0x18226f5a4: mov r10, qword ptr [rbp - 0x88]
    r10 = v2994;

    // 0x18226f5ab: mov rdi, r10
    rdi = v5175;

    // 0x18226f5b1: mov r12, r14
    r12 = v4064;

    // 0x18226f5ba: or r15, rcx
    r15 = v5124;

    // 0x18226f5cb: xor r8, r15
    r8 = v5213;

    // 0x18226f5d2: mov rcx, r8
    rcx = v5222;

    // 0x18226f5d9: mov r13, r8
    r13 = v5222;

    // 0x18226f607: imul r12, r15
    r12 = v5189;

    // 0x18226f60e: sub r12, rdx
    r12 = v5294;

    // 0x18226f611: mov r13, qword ptr [rbp - 0x28]
    r13 = v2847;

    // 0x18226f61d: mov rcx, rax
    rcx = v4924;

    // 0x18226f634: mov r8, rax
    r8 = v4924;

    // 0x18226f649: mov rcx, r14
    rcx = v4064;

    // 0x18226f64f: imul rcx, rbx
    rcx = v5388;

    // 0x18226f66d: mov r8, r10
    r8 = v5175;

    // 0x18226f68c: mov r8, r10
    r8 = v5175;

    // 0x18226f69d: lea rdx, [rdx + r11]
    rdx = v5514;

    // 0x18226f6a1: mov rax, qword ptr [r12 + rdx]
    rax = v3662;

    // 0x18226f6c3: or rdi, rdx
    rdi = v5550;

    // 0x18226f6d3: imul r14, r15
    r14 = v5564;

    // 0x18226f6da: sub r14, rcx
    r14 = v5595;

    // 0x18226f6dd: add rcx, r10
    rcx = v5175;

    // 0x18226f6e4: mov r10, r13
    r10 = v5310;

    // 0x18226f6e7: mov r13, qword ptr [r14 + rcx]
    r13 = t19;

    // 0x18226f6f5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2805;

    // 0x18226f6ff: mov rax, qword ptr [rbp - 0x38]
    rax = v4343;

    // 0x18226f713: mov rax, qword ptr [rbp - 0xa8]
    rax = v2892;

    // 0x18226f72d: imul rdx, r15
    rdx = v5650;

    // 0x18226f734: mov r14, rcx
    r14 = v5690;

    // 0x18226f741: mov rdi, r13
    rdi = v5625;

    // 0x18226f744: xor rdi, rax
    rdi = t20;

    // 0x18226f747: imul rdi, rax
    rdi = t21;

    // 0x18226f74b: mov rcx, rdi
    rcx = v5711;

    // 0x18226f74e: shr rcx, 0x3c
    rcx = t22;

    // 0x18226f752: mov rsi, rdi
    rsi = v5711;

    // 0x18226f755: shr rsi, 0x20
    rsi = t23;

    // 0x18226f759: shr rsi, cl
    rsi = t24;

    // 0x18226f766: mov r11, r13
    r11 = v5625;

    // 0x18226f769: xor r11, r8
    r11 = t25;

    // 0x18226f76c: imul r11, r8
    r11 = t26;

    // 0x18226f770: mov rcx, r11
    rcx = v5751;

    // 0x18226f773: shr rcx, 0x3c
    rcx = t27;

    // 0x18226f777: mov rdx, r11
    rdx = v5751;

    // 0x18226f77a: shr rdx, 0x20
    rdx = t28;

    // 0x18226f77e: shr rdx, cl
    rdx = t29;

    // 0x18226f781: xor rsi, rdi
    rsi = t30;

    // 0x18226f784: imul rsi, rax
    rsi = t31;

    // 0x18226f788: xor rdx, r11
    rdx = t32;

    // 0x18226f78b: imul rdx, r8
    rdx = t33;

    // 0x18226f799: mov r8, r13
    r8 = v5625;

    // 0x18226f79c: xor r8, rdi
    r8 = t34;

    // 0x18226f79f: imul r8, rdi
    r8 = t35;

    // 0x18226f7a3: mov rcx, r8
    rcx = v5813;

    // 0x18226f7a6: shr rcx, 0x3c
    rcx = t36;

    // 0x18226f7aa: mov rax, r8
    rax = v5813;

    // 0x18226f7ad: shr rax, 0x20
    rax = t37;

    // 0x18226f7b1: shr rax, cl
    rax = t38;

    // 0x18226f7b4: xor rax, r8
    rax = t39;

    // 0x18226f7b7: imul rax, rdi
    rax = t40;

    // 0x18226f7bb: xor rax, rdx
    rax = t41;

    // 0x18226f7c8: mov r8, r13
    r8 = v5625;

    // 0x18226f7cb: xor r8, rdi
    r8 = t42;

    // 0x18226f7ce: imul r8, rdi
    r8 = t43;

    // 0x18226f7d2: mov rcx, r8
    rcx = v5871;

    // 0x18226f7d5: shr rcx, 0x3c
    rcx = t44;

    // 0x18226f7d9: mov r11, r8
    r11 = v5871;

    // 0x18226f7dc: shr r11, 0x20
    r11 = t45;

    // 0x18226f7e0: shr r11, cl
    r11 = t46;

    // 0x18226f7ed: xor rcx, rax
    rcx = t47;

    // 0x18226f7f0: xor r11, r8
    r11 = t48;

    // 0x18226f7f3: imul r11, rdi
    r11 = t49;

    // 0x18226f7f7: xor r11, rdx
    r11 = t50;

    // 0x18226f804: xor r8, r11
    r8 = t51;

    // 0x18226f825: xor rsi, rdx
    rsi = t52;

    // 0x18226f839: add rax, rsi
    rax = t53;

    // 0x18226f83e: or r8, rcx
    r8 = t54;

    // 0x18226f841: sete dil
    rdi = t55;

    // 0x18226f84f: mov r11, r13
    r11 = v5625;

    // 0x18226f852: xor r11, r8
    r11 = t56;

    // 0x18226f855: imul r11, r8
    r11 = t57;

    // 0x18226f859: mov rcx, r11
    rcx = v6030;

    // 0x18226f85c: shr rcx, 0x3c
    rcx = t58;

    // 0x18226f860: mov rbx, r11
    rbx = v6030;

    // 0x18226f863: shr rbx, 0x20
    rbx = t59;

    // 0x18226f867: shr rbx, cl
    rbx = t60;

    // 0x18226f86a: xor rbx, r11
    rbx = t61;

    // 0x18226f86d: imul rbx, r8
    rbx = t62;

    // 0x18226f871: xor rbx, rdx
    rbx = t63;

    // 0x18226f883: sete dl
    rdx = t64;

    // 0x18226f886: mov rsi, rdx
    rsi = v6094;

    // 0x18226f893: mov r9, qword ptr [rbp - 0x90]
    r9 = v3113;

    // 0x18226f89a: mov r8, r9
    r8 = v6100;

    // 0x18226f89d: xor r8, rdx
    r8 = t65;

    // 0x18226f8a0: imul r8, rdx
    r8 = t66;

    // 0x18226f8a4: mov rcx, r8
    rcx = v6111;

    // 0x18226f8a7: shr rcx, 0x3c
    rcx = t67;

    // 0x18226f8ab: mov r11, r8
    r11 = v6111;

    // 0x18226f8ae: shr r11, 0x20
    r11 = t68;

    // 0x18226f8b2: shr r11, cl
    r11 = t69;

    // 0x18226f8b5: and esi, edi
    rsi = t70;

    // 0x18226f8be: xor r11, r8
    r11 = t71;

    // 0x18226f8c1: imul r11, rdx
    r11 = t72;

    // 0x18226f8cf: mov r8, r9
    r8 = v6100;

    // 0x18226f8d2: xor r8, rdi
    r8 = t73;

    // 0x18226f8d5: imul r8, rdi
    r8 = t74;

    // 0x18226f8d9: mov rcx, r8
    rcx = v6181;

    // 0x18226f8dc: shr rcx, 0x3c
    rcx = t75;

    // 0x18226f8e0: mov rdx, r8
    rdx = v6181;

    // 0x18226f8e3: shr rdx, 0x20
    rdx = t76;

    // 0x18226f8e7: shr rdx, cl
    rdx = t77;

    // 0x18226f8ea: xor rdx, r8
    rdx = t78;

    // 0x18226f8ed: imul rdx, rdi
    rdx = t79;

    // 0x18226f8f1: imul rax, rsi
    rax = t80;

    // 0x18226f8f5: xor r11, rdx
    r11 = t81;

    // 0x18226f904: xor rdi, r11
    rdi = t82;

    // 0x18226f907: sete cl
    rcx = t83;

    // 0x18226f91b: mov rbx, r9
    rbx = v6100;

    // 0x18226f91e: xor rbx, r8
    rbx = t84;

    // 0x18226f921: imul rbx, r8
    rbx = t85;

    // 0x18226f925: mov rcx, rbx
    rcx = v6272;

    // 0x18226f928: shr rcx, 0x3c
    rcx = t86;

    // 0x18226f92c: mov r11, rbx
    r11 = v6272;

    // 0x18226f92f: shr r11, 0x20
    r11 = t87;

    // 0x18226f933: shr r11, cl
    r11 = t88;

    // 0x18226f936: xor r11, rbx
    r11 = t89;

    // 0x18226f939: imul r11, r8
    r11 = t90;

    // 0x18226f93d: xor r11, rdx
    r11 = t91;

    // 0x18226f94a: mov rbx, r9
    rbx = v6100;

    // 0x18226f94d: xor rbx, r8
    rbx = t92;

    // 0x18226f950: imul rbx, r8
    rbx = t93;

    // 0x18226f954: mov rcx, rbx
    rcx = v6330;

    // 0x18226f957: shr rcx, 0x3c
    rcx = t94;

    // 0x18226f95b: mov r14, rbx
    r14 = v6330;

    // 0x18226f95e: shr r14, 0x20
    r14 = t95;

    // 0x18226f962: shr r14, cl
    r14 = t96;

    // 0x18226f96f: xor rcx, r11
    rcx = t97;

    // 0x18226f972: xor r14, rbx
    r14 = t98;

    // 0x18226f975: imul r14, r8
    r14 = t99;

    // 0x18226f979: xor r14, rdx
    r14 = t100;

    // 0x18226f986: xor rdx, r14
    rdx = t101;

    // 0x18226f989: or rdx, rcx
    rdx = t102;

    // 0x18226f995: or rdi, rdx
    rdi = t103;

    // 0x18226f998: setne cl
    rcx = t104;

    // 0x18226f99b: mov r9, qword ptr [rbp - 0x30]
    r9 = v2879;

    // 0x18226f9b0: sub r12, rax
    r12 = t105;

    // 0x18226f9b7: mov r8, r13
    r8 = v5625;

    // 0x18226f9c1: mov rcx, r13
    rcx = v5625;

    // 0x18226f9c4: neg rcx
    rcx = t106;

    // 0x18226f9d1: and rcx, r15
    rcx = t107;

    // 0x18226f9d4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5518;

    // 0x18226f9d8: mov rdi, rsi
    rdi = v6495;

    // 0x18226f9db: sub rdi, r13
    rdi = t108;

    // 0x18226f9de: mov r11, rsi
    r11 = v6495;

    // 0x18226f9e5: shr r8, 0x21
    r8 = t109;

    // 0x18226f9e9: and rdi, r15
    rdi = t110;

    // 0x18226f9ef: adc r11d, 0
    r11 = t111;

    // 0x18226f9f7: adc r11d, -1
    r11 = t112;

    // 0x18226f9fb: sub r11d, r8d
    r11 = t113;

    // 0x18226f9fe: shl r11, 0x21
    r11 = t114;

    // 0x18226fa02: or r11, rdi
    r11 = t115;

    // 0x18226fa0f: mov r8, r11
    r8 = v6580;

    // 0x18226fa12: xor r8, rdi
    r8 = t116;

    // 0x18226fa15: imul r8, rdi
    r8 = t117;

    // 0x18226fa19: mov rcx, r8
    rcx = v6598;

    // 0x18226fa1c: shr rcx, 0x3c
    rcx = t118;

    // 0x18226fa20: mov rbx, r8
    rbx = v6598;

    // 0x18226fa23: shr rbx, 0x20
    rbx = t119;

    // 0x18226fa27: shr rbx, cl
    rbx = t120;

    // 0x18226fa2a: xor rbx, r8
    rbx = t121;

    // 0x18226fa2d: imul rbx, rdi
    rbx = t122;

    // 0x18226fa3b: mov r8, r11
    r8 = v6580;

    // 0x18226fa3e: xor r8, rdi
    r8 = t123;

    // 0x18226fa41: imul r8, rdi
    r8 = t124;

    // 0x18226fa45: mov rcx, r8
    rcx = v6649;

    // 0x18226fa48: shr rcx, 0x3c
    rcx = t125;

    // 0x18226fa4c: mov rsi, r8
    rsi = v6649;

    // 0x18226fa4f: shr rsi, 0x20
    rsi = t126;

    // 0x18226fa53: shr rsi, cl
    rsi = t127;

    // 0x18226fa56: xor rsi, r8
    rsi = t128;

    // 0x18226fa59: imul rsi, rdi
    rsi = t129;

    // 0x18226fa5d: add r12, rax
    r12 = v6221;

    // 0x18226fa60: xor rsi, rbx
    rsi = t130;

    // 0x18226fa6a: mov rcx, rsi
    rcx = v6697;

    // 0x18226fa6d: sub rcx, r12
    rcx = t131;

    // 0x18226fa7a: add rdx, rcx
    rdx = t132;

    // 0x18226fa87: mov rax, r11
    rax = v6580;

    // 0x18226fa8a: xor r11, r8
    r11 = t133;

    // 0x18226fa8d: imul r11, r8
    r11 = t134;

    // 0x18226fa91: mov rcx, r11
    rcx = v6746;

    // 0x18226fa94: shr rcx, 0x3c
    rcx = t135;

    // 0x18226fa98: mov rdi, r11
    rdi = v6746;

    // 0x18226fa9b: shr rdi, 0x20
    rdi = t136;

    // 0x18226fa9f: shr rdi, cl
    rdi = t137;

    // 0x18226faa2: xor rdi, r11
    rdi = t138;

    // 0x18226faa5: imul rdi, r8
    rdi = t139;

    // 0x18226faa9: xor rdi, rbx
    rdi = t140;

    // 0x18226fab6: mov r11, rax
    r11 = v6737;

    // 0x18226fac0: xor r11, r8
    r11 = t141;

    // 0x18226fac3: imul r11, r8
    r11 = t142;

    // 0x18226fac7: mov rcx, r11
    rcx = v6815;

    // 0x18226faca: shr rcx, 0x3c
    rcx = t143;

    // 0x18226face: mov r14, r11
    r14 = v6815;

    // 0x18226fad1: shr r14, 0x20
    r14 = t144;

    // 0x18226fad5: shr r14, cl
    r14 = t145;

    // 0x18226fae2: xor rcx, rdi
    rcx = t146;

    // 0x18226fae5: xor r14, r11
    r14 = t147;

    // 0x18226fae8: imul r14, r8
    r14 = t148;

    // 0x18226faec: xor r14, rbx
    r14 = t149;

    // 0x18226faf9: xor rdi, r14
    rdi = t150;

    // 0x18226fafc: or rdi, rcx
    rdi = t151;

    // 0x18226faff: sete dil
    rdi = t152;

    // 0x18226fb0d: mov r11, rax
    r11 = v6737;

    // 0x18226fb10: xor r11, r8
    r11 = t153;

    // 0x18226fb13: imul r11, r8
    r11 = t154;

    // 0x18226fb17: mov rcx, r11
    rcx = v6900;

    // 0x18226fb1a: shr rcx, 0x3c
    rcx = t155;

    // 0x18226fb1e: mov r14, r11
    r14 = v6900;

    // 0x18226fb21: shr r14, 0x20
    r14 = t156;

    // 0x18226fb25: shr r14, cl
    r14 = t157;

    // 0x18226fb28: xor r14, r11
    r14 = t158;

    // 0x18226fb2b: imul r14, r8
    r14 = t159;

    // 0x18226fb2f: xor r14, rbx
    r14 = t160;

    // 0x18226fb32: mov rax, r9
    rax = v6429;

    // 0x18226fb4c: sete sil
    rsi = t161;

    // 0x18226fb63: mov r8, qword ptr [rbp - 0x100]
    r8 = v4554;

    // 0x18226fb6a: xor r8, rdi
    r8 = v6992;

    // 0x18226fb71: mov rcx, r8
    rcx = v7003;

    // 0x18226fb78: mov r11, r8
    r11 = v7003;

    // 0x18226fb9b: add rdx, r12
    rdx = v6689;

    // 0x18226fb9e: mov rcx, r11
    rcx = v7043;

    // 0x18226fba1: sub rcx, rdx
    rcx = t162;

    // 0x18226fbae: add r10, rcx
    r10 = t163;

    // 0x18226fbb1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4845;

    // 0x18226fbbb: mov r13, qword ptr [rbp - 0x40]
    r13 = v4166;

    // 0x18226fbcc: mov r8, qword ptr [rbp - 0x108]
    r8 = v3910;

    // 0x18226fbda: mov rcx, r8
    rcx = v7133;

    // 0x18226fbe1: mov r11, r8
    r11 = v7133;

    // 0x18226fc01: lea rsi, [rdx + r10]
    rsi = v7065;

    // 0x18226fc05: mov rcx, r11
    rcx = v7173;

    // 0x18226fc08: sub rcx, rsi
    rcx = t164;

    // 0x18226fc15: add r12, rcx
    r12 = t165;

    // 0x18226fc22: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3061;

    // 0x18226fc29: mov r11, r15
    r11 = v7219;

    // 0x18226fc2c: xor r11, rdi
    r11 = t166;

    // 0x18226fc2f: imul r11, rdi
    r11 = t167;

    // 0x18226fc33: mov rcx, r11
    rcx = v7230;

    // 0x18226fc36: shr rcx, 0x3c
    rcx = t168;

    // 0x18226fc3a: mov rbx, r11
    rbx = v7230;

    // 0x18226fc3d: shr rbx, 0x20
    rbx = t169;

    // 0x18226fc41: shr rbx, cl
    rbx = t170;

    // 0x18226fc4e: mov r14, r15
    r14 = v7219;

    // 0x18226fc51: mov rax, r15
    rax = v7219;

    // 0x18226fc54: xor r14, r8
    r14 = t171;

    // 0x18226fc57: imul r14, r8
    r14 = t172;

    // 0x18226fc5b: mov rcx, r14
    rcx = v7272;

    // 0x18226fc5e: shr rcx, 0x3c
    rcx = t173;

    // 0x18226fc62: mov r15, r14
    r15 = v7272;

    // 0x18226fc65: shr r15, 0x20
    r15 = t174;

    // 0x18226fc69: shr r15, cl
    r15 = t175;

    // 0x18226fc6c: xor rbx, r11
    rbx = t176;

    // 0x18226fc6f: imul rbx, rdi
    rbx = t177;

    // 0x18226fc73: xor r15, r14
    r15 = t178;

    // 0x18226fc76: imul r15, r8
    r15 = t179;

    // 0x18226fc7a: xor r15, rbx
    r15 = t180;

    // 0x18226fc87: xor rdi, r15
    rdi = t181;

    // 0x18226fc94: mov r11, rax
    r11 = v7263;

    // 0x18226fc97: xor r11, r8
    r11 = t182;

    // 0x18226fc9a: imul r11, r8
    r11 = t183;

    // 0x18226fc9e: mov rcx, r11
    rcx = v7350;

    // 0x18226fca1: shr rcx, 0x3c
    rcx = t184;

    // 0x18226fca5: mov r14, r11
    r14 = v7350;

    // 0x18226fca8: shr r14, 0x20
    r14 = t185;

    // 0x18226fcac: shr r14, cl
    r14 = t186;

    // 0x18226fcaf: xor r14, r11
    r14 = t187;

    // 0x18226fcb2: imul r14, r8
    r14 = t188;

    // 0x18226fcb6: xor r14, rbx
    r14 = t189;

    // 0x18226fcc3: xor r11, r14
    r11 = t190;

    // 0x18226fcd0: mov r14, rax
    r14 = v7263;

    // 0x18226fcd3: xor r14, r8
    r14 = t191;

    // 0x18226fcd6: imul r14, r8
    r14 = t192;

    // 0x18226fcda: mov rcx, r14
    rcx = v7417;

    // 0x18226fcdd: shr rcx, 0x3c
    rcx = t193;

    // 0x18226fce1: mov r15, r14
    r15 = v7417;

    // 0x18226fce4: shr r15, 0x20
    r15 = t194;

    // 0x18226fce8: shr r15, cl
    r15 = t195;

    // 0x18226fceb: or r11, rdi
    r11 = t196;

    // 0x18226fcee: xor r15, r14
    r15 = t197;

    // 0x18226fcf1: imul r15, r8
    r15 = t198;

    // 0x18226fcf5: xor r15, rbx
    r15 = t199;

    // 0x18226fd02: xor rcx, r15
    rcx = t200;

    // 0x18226fd05: mov r14, r13
    r14 = v7115;

    // 0x18226fd10: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x18226fd1a: mov r15, qword ptr [rbp - 0x28]
    r15 = v2847;

    // 0x18226fd21: add rsi, r12
    rsi = v7195;

    // 0x18226fd2e: sub rdi, rsi
    rdi = t201;

    // 0x18226fd3b: or rcx, r11
    rcx = t202;

    // 0x18226fd3e: sete al
    rax = t203;

    // 0x18226fd4b: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4960;

    // 0x18226fd52: mov r11, r13
    r11 = v7561;

    // 0x18226fd55: xor r11, r8
    r11 = v7559;

    // 0x18226fd5c: mov rcx, r11
    rcx = v7572;

    // 0x18226fd63: mov rbx, r11
    rbx = v7572;

    // 0x18226fd6d: or eax, dword ptr [rbp - 0xc8]
    rax = t204;

    // 0x18226fd76: mov r15, rax
    r15 = v7609;

    // 0x18226fd88: sub rbx, rdx
    rbx = t205;

    // 0x18226fd8b: sub rbx, r10
    rbx = v7647;

    // 0x18226fd8e: sub rbx, r12
    rbx = v7655;

    // 0x18226fd91: sub rbx, rdi
    rbx = v7663;

    // 0x18226fd9e: add rax, rbx
    rax = t206;

    // 0x18226fda1: add rsi, qword ptr [rbp - 0x128]
    rsi = t207;

    // 0x18226fda8: add rsi, rdi
    rsi = v7689;

    // 0x18226fdb5: add rcx, rsi
    rcx = t208;

    // 0x18226fdbc: add rcx, rax
    rcx = v7707;

    // 0x18226fdc6: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2981;

    // 0x18226fdcd: mov r12, r15
    r12 = v7738;

    // 0x18226fdd0: sub r12, qword ptr [rbp - 0x50]
    r12 = t209;

    // 0x18226fdde: sete al
    rax = t210;

    // 0x18226fde1: mov r10, qword ptr [rbp - 0x98]
    r10 = v6248;

    // 0x18226fde8: and r10d, eax
    r10 = t211;

    // 0x18226fdeb: or r10, qword ptr [rbp - 0x20]
    r10 = t212;

    // 0x18226fdf9: mov r8, r13
    r8 = v7561;

    // 0x18226fdfc: mov rsi, r13
    rsi = v7561;

    // 0x18226fdff: xor rsi, rax
    rsi = v7784;

    // 0x18226fe06: mov rcx, rsi
    rcx = v7797;

    // 0x18226fe0d: mov rdx, rsi
    rdx = v7797;

    // 0x18226fe24: xor r8, rsi
    r8 = v7833;

    // 0x18226fe2b: mov rcx, r8
    rcx = v7842;

    // 0x18226fe32: mov rdi, r8
    rdi = v7842;

    // 0x18226fe6a: and eax, r15d
    rax = t213;

    // 0x18226fe6d: add eax, eax
    rax = t214;

    // 0x18226fe6f: lea r13d, [rcx + r15]
    r13 = t215;

    // 0x18226fe73: mov rdx, rcx
    rdx = v7915;

    // 0x18226fe76: mov ecx, r13d
    rcx = t215;

    // 0x18226fe79: sub r13d, eax
    r13 = t216;

    // 0x18226fe7c: or r14, r9
    r14 = v7503;

    // 0x18226fe83: mov rax, r10
    rax = v7777;

    // 0x18226fe86: or rax, r14
    rax = v7976;

    // 0x18226fe89: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6974;

    // 0x18226fe8d: or rsi, qword ptr [rbp - 0x18]
    rsi = v7095;

    // 0x18226fe95: or rax, rsi
    rax = v7978;

    // 0x18226fe9f: imul r12, rax
    r12 = t217;

    // 0x18226fea3: mov esi, r15d
    rsi = t218;

    // 0x18226feab: and esi, eax
    rsi = t219;

    // 0x18226fead: and ecx, eax
    rcx = t220;

    // 0x18226feaf: and r13d, eax
    r13 = t221;

    // 0x18226feb2: mov r8, r15
    r8 = v7738;

    // 0x18226feb5: shr r8, 0x1a
    r8 = t222;

    // 0x18226feb9: mov edi, r8d
    rdi = t223;

    // 0x18226febc: mov r10, r8
    r10 = v8058;

    // 0x18226fec6: and edi, eax
    rdi = t224;

    // 0x18226fec8: mov r9, rdx
    r9 = v7945;

    // 0x18226fecf: mov r8, r15
    r8 = v7738;

    // 0x18226fed2: shr r8, 0x19
    r8 = t225;

    // 0x18226fedd: mov r11, rdx
    r11 = v7945;

    // 0x18226fee4: and edx, r8d
    rdx = t226;

    // 0x18226feeb: seta al
    rax = t227;

    // 0x18226fef4: seta r8b
    r8 = t228;

    // 0x18226fef8: add r10d, r9d
    r10 = t229;

    // 0x18226fefb: add r10d, eax
    r10 = t230;

    // 0x18226fefe: mov ecx, r10d
    rcx = t230;

    // 0x18226ff01: sub r10d, edx
    r10 = t231;

    // 0x18226ff04: sub r10d, r8d
    r10 = t232;

    // 0x18226ff07: mov esi, r10d
    rsi = t232;

    // 0x18226ff0a: shl r10, 0x1a
    r10 = t233;

    // 0x18226ff0e: or r13, r10
    r13 = t234;

    // 0x18226ff17: and ecx, r10d
    rcx = t235;

    // 0x18226ff1a: and esi, r10d
    rsi = t236;

    // 0x18226ff1d: mov rbx, r15
    rbx = v7738;

    // 0x18226ff20: shr rbx, 0x34
    rbx = t237;

    // 0x18226ff32: mov r10, r11
    r10 = v8118;

    // 0x18226ff39: mov r14, r15
    r14 = v7738;

    // 0x18226ff3c: shr r14, 0x33
    r14 = t238;

    // 0x18226ff4b: and r11d, r14d
    r11 = t239;

    // 0x18226ff53: seta r14b
    r14 = t240;

    // 0x18226ff57: add r9d, eax
    r9 = t241;

    // 0x18226ff63: sete dil
    rdi = t242;

    // 0x18226ff67: and edi, eax
    rdi = t243;

    // 0x18226ff69: or edi, r14d
    rdi = t244;

    // 0x18226ff70: seta al
    rax = t245;

    // 0x18226ff73: add edx, r8d
    rdx = t246;

    // 0x18226ff76: neg edx
    rdx = t247;

    // 0x18226ff80: sete cl
    rcx = t248;

    // 0x18226ff83: and ecx, r8d
    rcx = t249;

    // 0x18226ff86: or ecx, eax
    rcx = t250;

    // 0x18226ff88: add ecx, r11d
    rcx = t251;

    // 0x18226ff8b: add r10d, ebx
    r10 = t252;

    // 0x18226ff8e: add r10d, edi
    r10 = t253;

    // 0x18226ff91: sub r10d, ecx
    r10 = t254;

    // 0x18226ff94: shl r10, 0x34
    r10 = t255;

    // 0x18226ffa2: and r13, rax
    r13 = t256;

    // 0x18226ffa5: or r13, r10
    r13 = t257;

    // 0x18226ffa8: mov rcx, r13
    rcx = v8493;

    // 0x18226ffab: mov r11, qword ptr [rbp - 0x50]
    r11 = v3100;

    // 0x18226ffaf: sub rcx, r11
    rcx = t258;

    // 0x18226ffb2: sub rcx, r12
    rcx = t259;

    // 0x18226ffb5: lea rax, [r12 + r11]
    rax = t260;

    // 0x18226ffb9: mov r12, qword ptr [rbp - 0x28]
    r12 = v7609;

    // 0x18226ffc1: add rcx, rax
    rcx = v8520;

    // 0x18226ffcb: mov rax, qword ptr [rbp - 0x88]
    rax = v2994;

    // 0x18226ffd2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3113;

    // 0x18226ffd9: sub rax, rcx
    rax = t261;

    // 0x18226ffdc: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8005;

    // 0x18226ffe3: or rsi, r12
    rsi = v8559;

    // 0x18226ffed: imul rax, rsi
    rax = t262;

    // 0x18226fff1: add rax, rcx
    rax = t263;

    // 0x18226fffb: mov rdi, r15
    rdi = v7738;

    // 0x18226fffe: mov eax, edi
    rax = t264;

    // 0x182270000: and eax, 0xcc4fce5
    rax = t265;

    // 0x182270005: add eax, eax
    rax = t266;

    // 0x18227000c: lea ebx, [r15 + rsi]
    rbx = t267;

    // 0x182270015: and ebx, edx
    rbx = t268;

    // 0x182270017: neg eax
    rax = t269;

    // 0x182270019: add eax, r15d
    rax = t270;

    // 0x18227001c: add eax, 0x4cc4fce5
    rax = t271;

    // 0x182270021: and eax, edx
    rax = t272;

    // 0x182270023: mov r8, r15
    r8 = v7738;

    // 0x182270026: shr r8, 0x1f
    r8 = t273;

    // 0x18227002a: mov rcx, r15
    rcx = v7738;

    // 0x18227002d: shr rcx, 0x1e
    rcx = t274;

    // 0x182270031: and ecx, 0x316e4a39
    rcx = t275;

    // 0x18227003b: setb dil
    rdi = t276;

    // 0x182270043: seta sil
    rsi = t277;

    // 0x182270047: add r8d, edi
    r8 = t278;

    // 0x182270050: lea r10d, [r8 + r9]
    r10 = t279;

    // 0x182270054: mov ebx, r10d
    rbx = t279;

    // 0x182270057: and ebx, edx
    rbx = t280;

    // 0x182270059: sub r10d, ecx
    r10 = t281;

    // 0x18227005c: sub r10d, esi
    r10 = t282;

    // 0x18227005f: and edx, r10d
    rdx = t283;

    // 0x182270062: shl r10, 0x1f
    r10 = t284;

    // 0x182270066: or rax, r10
    rax = t285;

    // 0x182270069: mov r10, r15
    r10 = v7738;

    // 0x18227006c: shr r10, 0x3e
    r10 = t286;

    // 0x182270077: sete r8b
    r8 = t287;

    // 0x18227007b: and dil, r8b
    rdi = t288;

    // 0x182270081: setb r8b
    r8 = t289;

    // 0x182270085: or r8b, dil
    r8 = t290;

    // 0x182270088: add ecx, esi
    rcx = t291;

    // 0x18227008a: neg ecx
    rcx = t292;

    // 0x182270092: sete cl
    rcx = t293;

    // 0x182270095: and sil, cl
    rsi = t294;

    // 0x18227009a: seta cl
    rcx = t295;

    // 0x18227009d: or cl, sil
    rcx = t296;

    // 0x1822700a0: add r8b, r10b
    r8 = t297;

    // 0x1822700a8: sbb r8b, cl
    r8 = t298;

    // 0x1822700b5: and rdx, rax
    rdx = t299;

    // 0x1822700b8: add r8b, 2
    r8 = t300;

    // 0x1822700bc: movzx eax, r8b
    rax = t301;

    // 0x1822700c0: shl rax, 0x3e
    rax = t302;

    // 0x1822700c4: or rdx, rax
    rdx = t303;

    // 0x1822700c7: mov rax, qword ptr [rbp - 0x60]
    rax = v3007;

    // 0x1822700cb: sub rax, rdx
    rax = t304;

    // 0x1822700ce: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7958;

    // 0x1822700d2: or rcx, r12
    rcx = v8522;

    // 0x1822700d5: or rcx, qword ptr [rbp - 0x58]
    rcx = v7987;

    // 0x1822700dd: mov r10, qword ptr [rbp - 0x80]
    r10 = v6431;

    // 0x1822700e1: or rcx, r10
    rcx = v8981;

    // 0x1822700e8: mov r8, rcx
    r8 = v8990;

    // 0x1822700eb: mov r9, r11
    r9 = v8502;

    // 0x1822700ee: mov eax, r9d
    rax = t305;

    // 0x1822700f1: and eax, 0x71d9c819
    rax = t306;

    // 0x1822700f6: add rax, rax
    rax = t307;

    // 0x182270103: lea rcx, [r11 + rsi]
    rcx = t308;

    // 0x182270107: mov rdi, rcx
    rdi = v9019;

    // 0x18227010a: sub rcx, rax
    rcx = t309;

    // 0x18227010d: add r8, rdx
    r8 = v8937;

    // 0x182270121: and rdi, r11
    rdi = t310;

    // 0x182270124: mov rax, r9
    rax = v8996;

    // 0x182270127: shr rax, 0x21
    rax = t311;

    // 0x18227012b: mov r8, r9
    r8 = v8996;

    // 0x18227012e: shr r8, 0x20
    r8 = t312;

    // 0x182270132: and r8d, 0x2d3c12d7
    r8 = t313;

    // 0x18227013c: adc eax, 0
    rax = t314;

    // 0x18227013f: and rcx, r11
    rcx = t315;

    // 0x182270145: sbb eax, r8d
    rax = t316;

    // 0x182270148: add eax, 0x569e096b
    rax = t317;

    // 0x18227014d: shl rax, 0x21
    rax = t318;

    // 0x182270151: sub rcx, rdx
    rcx = t319;

    // 0x182270154: add rcx, rax
    rcx = t320;

    // 0x18227015b: add rcx, rdx
    rcx = v8937;

    // 0x18227015e: mov rax, qword ptr [rbp - 0x48]
    rax = v4924;

    // 0x182270162: sub rax, rcx
    rax = t321;

    // 0x18227016e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7095;

    // 0x182270172: or rdx, qword ptr [rbp - 0x40]
    rdx = v7115;

    // 0x18227017a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3020;

    // 0x18227017e: sub r8, rcx
    r8 = t322;

    // 0x182270181: sub r8, rax
    r8 = v9217;

    // 0x182270188: lea rdx, [rcx + rax]
    rdx = v9162;

    // 0x18227018c: add rdx, r8
    rdx = v9237;

    // 0x182270196: mov r12, qword ptr [rbp - 0x148]
    r12 = v5625;

    // 0x18227019d: mov r9d, r12d
    r9 = t323;

    // 0x1822701a0: mov r14, qword ptr [rbp - 0x10]
    r14 = v5518;

    // 0x1822701a4: sub r9d, r14d
    r9 = t324;

    // 0x1822701b3: and r9d, edi
    r9 = t325;

    // 0x1822701b6: mov r10, r12
    r10 = v9258;

    // 0x1822701b9: shr r10, 0x1a
    r10 = t326;

    // 0x1822701bd: mov rsi, r14
    rsi = v9263;

    // 0x1822701d2: seta bl
    rbx = t327;

    // 0x1822701d5: add r10d, ebx
    r10 = t328;

    // 0x1822701d8: mov eax, r10d
    rax = t328;

    // 0x1822701db: sub eax, esi
    rax = t329;

    // 0x1822701dd: sub eax, r11d
    rax = t330;

    // 0x1822701e0: mov edi, eax
    rdi = t330;

    // 0x1822701e2: shl rax, 0x1a
    rax = t331;

    // 0x1822701e6: or r9, rax
    r9 = t332;

    // 0x1822701ee: and edi, eax
    rdi = t333;

    // 0x1822701f0: mov r15, r12
    r15 = v9258;

    // 0x1822701f3: shr r15, 0x34
    r15 = t334;

    // 0x182270206: seta dl
    rdx = t335;

    // 0x182270212: sete al
    rax = t336;

    // 0x182270215: and eax, ebx
    rax = t337;

    // 0x182270217: or eax, edx
    rax = t338;

    // 0x18227022e: add eax, r15d
    rax = t339;

    // 0x182270231: sub eax, edi
    rax = t340;

    // 0x182270233: shl rax, 0x34
    rax = t341;

    // 0x182270241: and r9, rdx
    r9 = t342;

    // 0x182270244: sub r9, rcx
    r9 = t343;

    // 0x182270247: add r9, rax
    r9 = t344;

    // 0x18227024a: sub r13, rcx
    r13 = t345;

    // 0x18227024d: mov rax, qword ptr [rbp - 0x48]
    rax = v9180;

    // 0x182270251: sub r9, rax
    r9 = v9584;

    // 0x182270254: sub r13, rax
    r13 = v9592;

    // 0x182270257: sub r9, r8
    r9 = v9602;

    // 0x18227025a: sub r13, r8
    r13 = v9610;

    // 0x182270262: mov rax, qword ptr [rbp - 0x130]
    rax = v9239;

    // 0x182270269: add rax, r9
    rax = v9638;

    // 0x18227026c: sub r13, r9
    r13 = v9626;

    // 0x182270274: add r13, rax
    r13 = v9640;

    // 0x18227027b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3020;

    // 0x18227027f: sub rdx, r12
    rdx = t346;

    // 0x182270282: mov r9, qword ptr [rbp - 0x80]
    r9 = v6431;

    // 0x18227028a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3035;

    // 0x182270291: sub rcx, r12
    rcx = t347;

    // 0x182270294: sub rcx, rdx
    rcx = v9697;

    // 0x18227029c: add rcx, rdx
    rcx = v9691;

    // 0x18227029f: add rcx, r12
    rcx = v9258;

    // 0x1822702b3: mov r8, qword ptr [rbp - 0x170]
    r8 = v6737;

    // 0x1822702ba: mov rsi, r8
    rsi = v9746;

    // 0x1822702bd: xor rsi, rax
    rsi = t348;

    // 0x1822702c0: imul rsi, rax
    rsi = t349;

    // 0x1822702c4: mov rcx, rsi
    rcx = v9757;

    // 0x1822702c7: shr rcx, 0x3c
    rcx = t350;

    // 0x1822702cb: mov rdx, rsi
    rdx = v9757;

    // 0x1822702ce: shr rdx, 0x20
    rdx = t351;

    // 0x1822702d2: shr rdx, cl
    rdx = t352;

    // 0x1822702d5: xor rdx, rsi
    rdx = t353;

    // 0x1822702e2: xor r8, rsi
    r8 = t354;

    // 0x1822702e5: imul r8, rsi
    r8 = t355;

    // 0x1822702e9: mov rcx, r8
    rcx = v9802;

    // 0x1822702ec: shr rcx, 0x3c
    rcx = t356;

    // 0x1822702f0: mov rdi, r8
    rdi = v9802;

    // 0x1822702f3: shr rdi, 0x20
    rdi = t357;

    // 0x1822702f7: shr rdi, cl
    rdi = t358;

    // 0x1822702fa: imul rdx, rax
    rdx = t359;

    // 0x1822702fe: xor rdi, r8
    rdi = t360;

    // 0x182270301: imul rdi, rsi
    rdi = t361;

    // 0x182270305: xor rdi, rdx
    rdi = t362;

    // 0x182270312: xor rcx, rdi
    rcx = t363;

    // 0x182270315: mov r11, qword ptr [rbp - 0x70]
    r11 = v3048;

    // 0x182270319: mov r13, r11
    r13 = v9862;

    // 0x18227031c: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3061;

    // 0x182270323: sub r11, r14
    r11 = t364;

    // 0x18227032a: add r11, r14
    r11 = v9866;

    // 0x182270337: imul rcx, r8
    rcx = t365;

    // 0x18227033b: sub rcx, r11
    rcx = t366;

    // 0x182270348: add rax, rcx
    rax = t367;

    // 0x182270355: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4554;

    // 0x18227035c: mov rdi, rsi
    rdi = v9914;

    // 0x18227035f: xor rdi, rdx
    rdi = v9912;

    // 0x182270366: mov rcx, rdi
    rcx = v9925;

    // 0x18227036d: mov r9, rdi
    r9 = v9925;

    // 0x182270388: xor rsi, rdx
    rsi = v9965;

    // 0x18227038f: mov rcx, rsi
    rcx = v9974;

    // 0x182270396: mov rdi, rsi
    rdi = v9974;

    // 0x1822703c0: sub rcx, r11
    rcx = t368;

    // 0x1822703c3: sub rcx, rax
    rcx = v10038;

    // 0x1822703d0: add r9, rcx
    r9 = t369;

    // 0x1822703dd: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3910;

    // 0x1822703e4: mov rdi, rsi
    rdi = v10066;

    // 0x1822703ee: mov rcx, rdi
    rcx = v10077;

    // 0x1822703f5: mov r10, rdi
    r10 = v10077;

    // 0x182270417: mov rcx, rsi
    rcx = v10126;

    // 0x18227041e: mov rdx, rsi
    rdx = v10126;

    // 0x182270425: shr rdx, cl
    rdx = v10141;

    // 0x182270448: sub rdi, r11
    rdi = t370;

    // 0x18227044b: sub rdi, rax
    rdi = v10190;

    // 0x18227044e: sub rdi, r9
    rdi = v10198;

    // 0x18227045b: add rcx, rdi
    rcx = t371;

    // 0x18227045e: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2805;

    // 0x18227046e: mov rdi, r14
    rdi = v9866;

    // 0x182270471: and rdi, 0xffffffffffffff00
    rdi = t372;

    // 0x182270478: sub rdi, r11
    rdi = t373;

    // 0x18227047f: add r8, rdi
    r8 = t374;

    // 0x182270482: mov r10, qword ptr [rbp - 0x68]
    r10 = v7886;

    // 0x182270492: add rbx, rdi
    rbx = t375;

    // 0x182270495: lea r10, [r11 + rax]
    r10 = v9880;

    // 0x182270499: sub r8, rax
    r8 = v10262;

    // 0x18227049c: sub rbx, rax
    rbx = v10291;

    // 0x18227049f: add r10, r9
    r10 = v10299;

    // 0x1822704a2: sub r8, r9
    r8 = v10301;

    // 0x1822704a5: sub rbx, r9
    rbx = v10309;

    // 0x1822704a8: mov r9, qword ptr [rbp - 0x40]
    r9 = v7115;

    // 0x1822704b0: add r10, rcx
    r10 = v10317;

    // 0x1822704b3: sub r8, rcx
    r8 = v10325;

    // 0x1822704b6: sub rbx, rcx
    rbx = v10333;

    // 0x1822704b9: mov r11, qword ptr [rbp - 0x30]
    r11 = v7503;

    // 0x1822704c1: add r10, r8
    r10 = v10347;

    // 0x1822704c4: sub rbx, r8
    rbx = v10363;

    // 0x1822704c7: mov r15, qword ptr [rbp - 0x28]
    r15 = v7609;

    // 0x1822704cf: add rbx, r10
    rbx = v10377;

    // 0x1822704de: mov r14, qword ptr [rbp - 0x10]
    r14 = v5518;

    // 0x1822704e2: sub r13, r14
    r13 = t376;

    // 0x1822704eb: or rax, r15
    rax = v10441;

    // 0x1822704f2: imul r13, rax
    r13 = v10431;

    // 0x1822704f6: add r13, r14
    r13 = t377;

    // 0x1822704fd: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4220;

    // 0x182270504: mov rax, rcx
    rax = v10489;

    // 0x182270517: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4317;

    // 0x18227052b: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v4469;

    // 0x182270543: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5936;

    // 0x18227055d: or rdi, rsi
    rdi = v10520;

    // 0x182270560: mov rax, qword ptr [rbp - 0xe0]
    rax = v3074;

    // 0x182270567: sub rax, rdi
    rax = v10596;

    // 0x18227056a: imul rax, qword ptr [rbp - 0x138]
    rax = t378;

    // 0x182270572: mov rbx, rax
    rbx = v10606;

    // 0x18227057f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2892;

    // 0x182270586: mov rcx, rsi
    rcx = v10614;

    // 0x1822705b9: mov rcx, rdx
    rcx = v10647;

    // 0x1822705c6: add rbx, rdi
    rbx = v10610;

    // 0x1822705d0: mov r10, rsi
    r10 = v10614;

    // 0x1822705f2: sub r13, rax
    r13 = v10749;

    // 0x1822705f9: add r13, rax
    r13 = v10632;

    // 0x1822705fc: or r15, r11
    r15 = v10371;

    // 0x1822705ff: lea rcx, [rsi + r13]
    rcx = v10614;

    // 0x18227060a: add r13, rcx
    r13 = v10784;

    // 0x182270627: add rdi, r9
    rdi = v10817;

    // 0x18227062a: mov rax, r14
    rax = v10429;

    // 0x182270630: add r9, qword ptr [rbp - 0x50]
    r9 = t379;

    // 0x182270639: sub rax, rdi
    rax = v10835;

    // 0x182270645: sub r9, rdi
    r9 = v10843;

    // 0x182270648: sub r9, rax
    r9 = v10878;

    // 0x182270650: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2981;

    // 0x182270657: mov eax, ecx
    rax = t380;

    // 0x182270659: and eax, 0x1f6851
    rax = t381;

    // 0x18227065e: add eax, eax
    rax = t382;

    // 0x182270660: neg eax
    rax = t383;

    // 0x182270662: add eax, ecx
    rax = t384;

    // 0x182270664: add eax, 0x21f6851
    rax = t385;

    // 0x18227066f: lea ebx, [rcx + r10]
    rbx = t386;

    // 0x182270678: and ebx, ecx
    rbx = t387;

    // 0x18227067a: and eax, ecx
    rax = t388;

    // 0x18227067c: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8100;

    // 0x182270683: and edx, 0x37613b7
    rdx = t389;

    // 0x18227068f: setb r11b
    r11 = t390;

    // 0x182270698: seta r10b
    r10 = t391;

    // 0x18227069c: mov r8, qword ptr [rbp - 0x168]
    r8 = v8058;

    // 0x1822706a3: add r8d, r11d
    r8 = t392;

    // 0x1822706ac: lea r12d, [r8 + r14]
    r12 = t393;

    // 0x1822706b0: mov ebx, r12d
    rbx = t393;

    // 0x1822706b3: sub r12d, edx
    r12 = t394;

    // 0x1822706b6: sub r12d, r10d
    r12 = t395;

    // 0x1822706b9: mov r15d, r12d
    r15 = t395;

    // 0x1822706bc: shl r12, 0x1a
    r12 = t396;

    // 0x1822706c0: or rax, r12
    rax = t397;

    // 0x1822706c3: and ebx, ecx
    rbx = t398;

    // 0x1822706c5: and r15d, ecx
    r15 = t399;

    // 0x1822706c8: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8283;

    // 0x1822706cf: and ecx, 0x31a
    rcx = t400;

    // 0x1822706df: sete r12b
    r12 = t401;

    // 0x1822706e3: and r12d, r11d
    r12 = t402;

    // 0x1822706ec: setb r11b
    r11 = t403;

    // 0x1822706f0: or r11d, r12d
    r11 = t404;

    // 0x1822706f3: add edx, r10d
    rdx = t405;

    // 0x1822706f6: neg edx
    rdx = t406;

    // 0x182270701: sete r14b
    r14 = t407;

    // 0x182270705: and r14d, r10d
    r14 = t408;

    // 0x18227070e: seta r10b
    r10 = t409;

    // 0x182270712: or r10d, r14d
    r10 = t410;

    // 0x182270715: or r10d, ecx
    r10 = t411;

    // 0x182270718: add r11d, dword ptr [rbp - 0x150]
    r11 = t412;

    // 0x18227071f: sub r11d, r10d
    r11 = t413;

    // 0x182270722: add r11d, 0x18d
    r11 = t414;

    // 0x182270729: shl r11, 0x34
    r11 = t415;

    // 0x182270737: and rax, r8
    rax = t416;

    // 0x18227073a: add rax, r11
    rax = t417;

    // 0x18227073d: add rdi, rsi
    rdi = v10808;

    // 0x182270765: sub rcx, qword ptr [rbp - 0x10]
    rcx = v11294;

    // 0x18227076d: add rax, rcx
    rax = t418;

    // 0x182270770: sub rax, rdi
    rax = t419;

    // 0x182270773: sub rax, r9
    rax = v11323;

    // 0x18227077b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2892;

    // 0x182270793: mov r15, r8
    r15 = v11343;

    // 0x1822707a0: mov r12, rbx
    r12 = v11286;

    // 0x1822707c1: mov r14, r8
    r14 = v11343;

    // 0x1822707d5: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v2673;

    // 0x1822707dc: mov r15, qword ptr [rbp - 0xc8]
    r15 = v7719;

    // 0x1822707e6: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8528;

    // 0x1822707f1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8583;

    // 0x1822707fc: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9031;

    // 0x182270807: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9660;

    // 0x18227080f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9725;

    // 0x18227081a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10470;

    // 0x182270822: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10399;

    // 0x18227082d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10673;

    // 0x18227086c: add rdx, rsi
    rdx = v11657;

    // 0x182270876: add rdi, qword ptr [rbp - 0x10]
    rdi = v11267;

    // 0x18227087a: sub rdx, r9
    rdx = v11687;

    // 0x18227087d: add rdi, r9
    rdi = v11695;

    // 0x182270880: sub rdx, rax
    rdx = v11703;

    // 0x182270883: add rdi, rax
    rdi = v11711;

    // 0x182270893: mov r9, qword ptr [rbp - 0x28]
    r9 = v7609;

    // 0x18227089b: add rax, rdx
    rax = v11737;

    // 0x1822708b6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3113;

    // 0x1822708bd: sub rcx, r8
    rcx = t420;

    // 0x1822708c0: sub rcx, rax
    rcx = t421;

    // 0x1822708c3: mov rdx, rcx
    rdx = v11789;

    // 0x1822708d0: add rcx, rdx
    rcx = t422;

    // 0x1822708d3: imul rcx, qword ptr [rbp - 0x20]
    rcx = v11801;

    // 0x1822708e8: add rdx, rcx
    rdx = t423;

    // 0x1822708f2: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3126;

    // 0x1822708f9: mov rax, qword ptr [rbp - 0x110]
    rax = v4220;

    // 0x182270903: imul rcx, qword ptr [rbp - 0x98]
    rcx = t424;

    // 0x18227090b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8118;

    // 0x182270915: add rax, rcx
    rax = t425;

    // 0x182270918: sub rdx, rcx
    rdx = t426;

    // 0x18227091f: add rdx, rax
    rdx = v11876;

    // 0x182270929: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5975;

    // 0x182270930: mov rcx, qword ptr [rbp - 0x188]
    rcx = v6697;

    // 0x182270937: sub rcx, rsi
    rcx = t427;

    // 0x182270944: add rax, rcx
    rax = t428;

    // 0x182270947: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6974;

    // 0x18227094f: lea rcx, [rsi + rax]
    rcx = v11915;

    // 0x182270953: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7043;

    // 0x18227095a: sub r8, rcx
    r8 = t429;

    // 0x182270967: add rdx, r8
    rdx = t430;

    // 0x18227096f: mov r8, qword ptr [rbp - 0x180]
    r8 = v7173;

    // 0x182270976: sub r8, rcx
    r8 = t431;

    // 0x182270979: sub r8, rdx
    r8 = v11971;

    // 0x182270986: add rcx, r8
    rcx = t432;

    // 0x18227098e: add rsi, qword ptr [rbp - 0x128]
    rsi = t433;

    // 0x182270995: add rsi, rax
    rsi = v12001;

    // 0x182270998: add rsi, rdx
    rsi = v12009;

    // 0x1822709a5: add rax, rsi
    rax = t434;

    // 0x1822709a8: add rax, rcx
    rax = v12027;

    // 0x1822709bc: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6141;

    // 0x1822709c3: imul rcx, rdx
    rcx = t435;

    // 0x1822709d1: add rax, rcx
    rax = t436;

    // 0x1822709d9: mov r8, qword ptr [rbp - 0x60]
    r8 = v9197;

    // 0x1822709dd: or r8, rdi
    r8 = v11937;

    // 0x1822709ea: imul rdx, rsi
    rdx = t437;

    // 0x1822709ee: sub rcx, rax
    rcx = v12058;

    // 0x1822709f1: add rsi, rcx
    rsi = t438;

    // 0x1822709f8: sub rcx, r8
    rcx = v12091;

    // 0x182270a05: add rsi, rcx
    rsi = t439;

    // 0x182270a0d: sub rcx, rsi
    rcx = v12111;

    // 0x182270a1a: add rdi, rcx
    rdi = t440;

    // 0x182270a21: add rdx, qword ptr [rbp - 0x120]
    rdx = t441;

    // 0x182270a28: add rdx, rax
    rdx = v12155;

    // 0x182270a2b: add rdx, r8
    rdx = v12163;

    // 0x182270a2e: add rdx, rsi
    rdx = v12171;

    // 0x182270a31: add rdx, rdi
    rdx = v12179;

    // 0x182270a3e: add rax, rdx
    rax = t442;

    // 0x182270a41: add rax, r15
    rax = t443;

    // 0x182270a44: mov r12, r11
    r12 = v11485;

    // 0x182270a4e: pop rbp
    rbp = v2057;

    // 0x182224193: mov rsp, r12
    rsp = v12213;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v11500;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = v11513;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v11526;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v11539;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v11552;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v11565;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v11578;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v11591;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v11751;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v11831;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v11896;

    // 0x1800accaa: mov rbx, rdx
    rbx = v12249;

    // 0x1800accad: mov rsi, rcx
    rsi = v12295;

    // 0x1800accba: imul rdx, rax
    rdx = t444;

    // 0x1800accbe: mov r15, rdx
    r15 = v12405;

    // 0x1800accc1: shr r15, 0x20
    r15 = t445;

    // 0x1800accc5: mov rcx, rdx
    rcx = v12405;

    // 0x1800accc8: shr rcx, 0x3c
    rcx = t446;

    // 0x1800acccc: shr r15, cl
    r15 = t447;

    // 0x1800acccf: xor r15, rdx
    r15 = t448;

    // 0x1800accd2: imul r15, rax
    r15 = t449;

    // 0x1800accd6: xor r15, rbx
    r15 = t450;

    // 0x1800acce3: imul rax, r15
    rax = t451;

    // 0x1800accee: neg rax
    rax = t452;

    // 0x1800accf1: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x1800accff: imul rax, r15
    rax = t453;

    // 0x1800acd0a: neg rax
    rax = t454;

    // 0x1800acd0d: mov rdx, qword ptr [rcx + rax]
    rdx = 0x0;

    // 0x1800acd1b: imul rax, r15
    rax = t455;

    // 0x1800acd26: neg rax
    rax = t456;

    // 0x1800acd29: mov r14, qword ptr [rcx + rax]
    r14 = 0x0;

    // 0x1800acd37: imul rax, r15
    rax = t457;

    // 0x1800acd42: neg rax
    rax = t458;

    // 0x1800acd45: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800acd53: imul rax, r15
    rax = t459;

    // 0x1800acd61: xor r8, rbx
    r8 = t460;

    // 0x1800acd64: xor r8, rax
    r8 = t461;

    // 0x1800acd71: imul rax, r15
    rax = t462;

    // 0x1800acd7c: sub r9, rax
    r9 = t463;

    // 0x1800acd7f: call r9
    rsp = 0x7fff001fef98;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t471;
    *(uint8_t*)0x7fff001fee6e = t472;
    *(uint8_t*)0x7fff001fee6d = t473;
    *(uint8_t*)0x7fff001fee6c = t474;
    *(uint8_t*)0x7fff001fee6b = t475;
    *(uint8_t*)0x7fff001fee6a = t476;
    *(uint8_t*)0x7fff001fee69 = t477;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t478;
    *(uint8_t*)0x7fff001fee76 = t479;
    *(uint8_t*)0x7fff001fee75 = t480;
    *(uint8_t*)0x7fff001fee74 = t481;
    *(uint8_t*)0x7fff001fee73 = t482;
    *(uint8_t*)0x7fff001fee72 = t483;
    *(uint8_t*)0x7fff001fee71 = t484;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t485;
    *(uint8_t*)0x7fff001fee7e = t486;
    *(uint8_t*)0x7fff001fee7d = t487;
    *(uint8_t*)0x7fff001fee7c = t488;
    *(uint8_t*)0x7fff001fee7b = t489;
    *(uint8_t*)0x7fff001fee7a = t490;
    *(uint8_t*)0x7fff001fee79 = t491;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t492;
    *(uint8_t*)0x7fff001fee96 = t493;
    *(uint8_t*)0x7fff001fee95 = t494;
    *(uint8_t*)0x7fff001fee94 = t495;
    *(uint8_t*)0x7fff001fee93 = t496;
    *(uint8_t*)0x7fff001fee92 = t497;
    *(uint8_t*)0x7fff001fee91 = t498;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t499;
    *(uint8_t*)0x7fff001feeae = t500;
    *(uint8_t*)0x7fff001feead = t501;
    *(uint8_t*)0x7fff001feeac = t502;
    *(uint8_t*)0x7fff001feeab = t503;
    *(uint8_t*)0x7fff001feeaa = t504;
    *(uint8_t*)0x7fff001feea9 = t505;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t506;
    *(uint8_t*)0x7fff001fef1e = t507;
    *(uint8_t*)0x7fff001fef1d = t508;
    *(uint8_t*)0x7fff001fef1c = t509;
    *(uint8_t*)0x7fff001fef1b = t510;
    *(uint8_t*)0x7fff001fef1a = t511;
    *(uint8_t*)0x7fff001fef19 = t512;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t513;
    *(uint8_t*)0x7fff001fef5e = t514;
    *(uint8_t*)0x7fff001fef5d = t515;
    *(uint8_t*)0x7fff001fef5c = t516;
    *(uint8_t*)0x7fff001fef5b = t517;
    *(uint8_t*)0x7fff001fef5a = t518;
    *(uint8_t*)0x7fff001fef59 = t519;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t520;
    *(uint8_t*)0x7fff001fef76 = t521;
    *(uint8_t*)0x7fff001fef75 = t522;
    *(uint8_t*)0x7fff001fef74 = t523;
    *(uint8_t*)0x7fff001fef73 = t524;
    *(uint8_t*)0x7fff001fef72 = t525;
    *(uint8_t*)0x7fff001fef71 = t526;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t527;
    *(uint8_t*)0x7fff001fefa6 = t528;
    *(uint8_t*)0x7fff001fefa5 = t529;
    *(uint8_t*)0x7fff001fefa4 = t530;
    *(uint8_t*)0x7fff001fefa3 = t531;
    *(uint8_t*)0x7fff001fefa2 = t532;
    *(uint8_t*)0x7fff001fefa1 = t533;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t534;
    *(uint8_t*)0x7fff001fefae = t535;
    *(uint8_t*)0x7fff001fefad = t536;
    *(uint8_t*)0x7fff001fefac = t537;
    *(uint8_t*)0x7fff001fefab = t538;
    *(uint8_t*)0x7fff001fefaa = t539;
    *(uint8_t*)0x7fff001fefa9 = t540;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221de43: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822c322d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822c323e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18226eda8: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18226edb7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x5e;
    *(uint8_t*)0x7fff001fed0e = 0x40;
    *(uint8_t*)0x7fff001fed0d = 0x42;
    *(uint8_t*)0x7fff001fed0c = 0xda;
    *(uint8_t*)0x7fff001fed0b = 0x78;
    *(uint8_t*)0x7fff001fed0a = 0x50;
    *(uint8_t*)0x7fff001fed09 = 0xe9;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x18226eddd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8bff1174eea37f6f;

    // 0x18226ede0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18226edf0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8bff1174eea37f70;

    // 0x18226edfa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2847;

    // 0x18226ee0a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd9f1c10ac06de4c2;

    // 0x18226ee11: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2879;

    // 0x18226ee2a: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd9f1c10ac06de4c1;

    // 0x18226ee31: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2911;

    // 0x18226ee64: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t541;
    *(uint8_t*)0x7fff001fed3e = t542;
    *(uint8_t*)0x7fff001fed3d = t543;
    *(uint8_t*)0x7fff001fed3c = t544;
    *(uint8_t*)0x7fff001fed3b = t545;
    *(uint8_t*)0x7fff001fed3a = t546;
    *(uint8_t*)0x7fff001fed39 = t547;
    *(uint64_t*)0x7fff001fed38 = v2981;

    // 0x18226ee70: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2994;

    // 0x18226ee7c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x18226ee85: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t555;
    *(uint8_t*)0x7fff001fedbe = t556;
    *(uint8_t*)0x7fff001fedbd = t557;
    *(uint8_t*)0x7fff001fedbc = t558;
    *(uint8_t*)0x7fff001fedbb = t559;
    *(uint8_t*)0x7fff001fedba = t560;
    *(uint8_t*)0x7fff001fedb9 = t561;
    *(uint64_t*)0x7fff001fedb8 = v3020;

    // 0x18226ee93: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t562;
    *(uint8_t*)0x7fff001fed5e = t563;
    *(uint8_t*)0x7fff001fed5d = t564;
    *(uint8_t*)0x7fff001fed5c = t565;
    *(uint8_t*)0x7fff001fed5b = t566;
    *(uint8_t*)0x7fff001fed5a = t567;
    *(uint8_t*)0x7fff001fed59 = t568;
    *(uint64_t*)0x7fff001fed58 = v3035;

    // 0x18226ee9f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v3048;

    // 0x18226eeab: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t576;
    *(uint8_t*)0x7fff001fed46 = t577;
    *(uint8_t*)0x7fff001fed45 = t578;
    *(uint8_t*)0x7fff001fed44 = t579;
    *(uint8_t*)0x7fff001fed43 = t580;
    *(uint8_t*)0x7fff001fed42 = t581;
    *(uint8_t*)0x7fff001fed41 = t582;
    *(uint64_t*)0x7fff001fed40 = v3061;

    // 0x18226eeba: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t583;
    *(uint8_t*)0x7fff001fed56 = t584;
    *(uint8_t*)0x7fff001fed55 = t585;
    *(uint8_t*)0x7fff001fed54 = t586;
    *(uint8_t*)0x7fff001fed53 = t587;
    *(uint8_t*)0x7fff001fed52 = t588;
    *(uint8_t*)0x7fff001fed51 = t589;
    *(uint64_t*)0x7fff001fed50 = v3074;

    // 0x18226eec9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t590;
    *(uint8_t*)0x7fff001fee1e = t591;
    *(uint8_t*)0x7fff001fee1d = t592;
    *(uint8_t*)0x7fff001fee1c = t593;
    *(uint8_t*)0x7fff001fee1b = t594;
    *(uint8_t*)0x7fff001fee1a = t595;
    *(uint8_t*)0x7fff001fee19 = t596;
    *(uint64_t*)0x7fff001fee18 = v3087;

    // 0x18226eed5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t597;
    *(uint8_t*)0x7fff001fede6 = t598;
    *(uint8_t*)0x7fff001fede5 = t599;
    *(uint8_t*)0x7fff001fede4 = t600;
    *(uint8_t*)0x7fff001fede3 = t601;
    *(uint8_t*)0x7fff001fede2 = t602;
    *(uint8_t*)0x7fff001fede1 = t603;
    *(uint64_t*)0x7fff001fede0 = v3100;

    // 0x18226eee1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t604;
    *(uint8_t*)0x7fff001feda6 = t605;
    *(uint8_t*)0x7fff001feda5 = t606;
    *(uint8_t*)0x7fff001feda4 = t607;
    *(uint8_t*)0x7fff001feda3 = t608;
    *(uint8_t*)0x7fff001feda2 = t609;
    *(uint8_t*)0x7fff001feda1 = t610;
    *(uint64_t*)0x7fff001feda0 = v3113;

    // 0x18226eef0: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3126;

    // 0x18226eeff: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xbd;
    *(uint64_t*)0x7fff001fed10 = v3139;

    // 0x18226ef10: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fed87 = t548;
    *(uint8_t*)0x7fff001fed86 = t549;
    *(uint8_t*)0x7fff001fed85 = t550;
    *(uint8_t*)0x7fff001fed84 = t551;
    *(uint8_t*)0x7fff001fed83 = t552;
    *(uint8_t*)0x7fff001fed82 = t553;
    *(uint8_t*)0x7fff001fed81 = t554;
    *(uint64_t*)0x7fff001fed80 = v3007;

    // 0x18226ef48: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed87 = t562;
    *(uint8_t*)0x7fff001fed86 = t563;
    *(uint8_t*)0x7fff001fed85 = t564;
    *(uint8_t*)0x7fff001fed84 = t565;
    *(uint8_t*)0x7fff001fed83 = t566;
    *(uint8_t*)0x7fff001fed82 = t567;
    *(uint8_t*)0x7fff001fed81 = t568;
    *(uint64_t*)0x7fff001fed80 = v3035;

    // 0x18226ef80: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed87 = t611;
    *(uint8_t*)0x7fff001fed86 = t612;
    *(uint8_t*)0x7fff001fed85 = t613;
    *(uint8_t*)0x7fff001fed84 = t614;
    *(uint8_t*)0x7fff001fed83 = t615;
    *(uint8_t*)0x7fff001fed82 = t616;
    *(uint8_t*)0x7fff001fed81 = t617;
    *(uint64_t*)0x7fff001fed80 = v3033;

    // 0x18226efb8: mov qword ptr [rdx + rcx], r8
    *(uint64_t*)0x7fff001fed80 = v2994;

    // 0x18226eff0: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed87 = t583;
    *(uint8_t*)0x7fff001fed86 = t584;
    *(uint8_t*)0x7fff001fed85 = t585;
    *(uint8_t*)0x7fff001fed84 = t586;
    *(uint8_t*)0x7fff001fed83 = t587;
    *(uint8_t*)0x7fff001fed82 = t588;
    *(uint8_t*)0x7fff001fed81 = t589;
    *(uint64_t*)0x7fff001fed80 = v3074;

    // 0x18226f028: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fed87 = t576;
    *(uint8_t*)0x7fff001fed86 = t577;
    *(uint8_t*)0x7fff001fed85 = t578;
    *(uint8_t*)0x7fff001fed84 = t579;
    *(uint8_t*)0x7fff001fed83 = t580;
    *(uint8_t*)0x7fff001fed82 = t581;
    *(uint8_t*)0x7fff001fed81 = t582;
    *(uint64_t*)0x7fff001fed80 = v3061;

    // 0x18226f064: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed87 = t618;
    *(uint8_t*)0x7fff001fed86 = t619;
    *(uint8_t*)0x7fff001fed85 = t620;
    *(uint8_t*)0x7fff001fed84 = t621;
    *(uint8_t*)0x7fff001fed83 = t622;
    *(uint8_t*)0x7fff001fed82 = t623;
    *(uint8_t*)0x7fff001fed81 = t624;
    *(uint64_t*)0x7fff001fed80 = v3526;

    // 0x18226f078: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x18226f093: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2892;

    // 0x18226f0aa: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed87 = t541;
    *(uint8_t*)0x7fff001fed86 = t542;
    *(uint8_t*)0x7fff001fed85 = t543;
    *(uint8_t*)0x7fff001fed84 = t544;
    *(uint8_t*)0x7fff001fed83 = t545;
    *(uint8_t*)0x7fff001fed82 = t546;
    *(uint8_t*)0x7fff001fed81 = t547;
    *(uint64_t*)0x7fff001fed80 = v2981;

    // 0x18226f0f9: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed80 = v3681;

    // 0x18226f10a: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x1e;
    *(uint8_t*)0x7fff001fed96 = 0x7b;
    *(uint8_t*)0x7fff001fed95 = 0xcd;
    *(uint8_t*)0x7fff001fed94 = 0xbd;
    *(uint8_t*)0x7fff001fed93 = 0x1e;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x41;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x18226f143: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fed87 = 0x3a;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0x2b;
    *(uint8_t*)0x7fff001fed84 = 0xaf;
    *(uint64_t*)0x7fff001fed80 = v3662;

    // 0x18226f166: cmp rcx, rax
    *(bytes<0>*)<sym> = t625;

    // 0x18226f169: adc edx, 0
    *(bytes<0>*)<sym> = t626;

    // 0x18226f1ec: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x3a;
    *(uint8_t*)0x7fff001fed2e = 0x44;
    *(uint8_t*)0x7fff001fed2d = 0x2b;
    *(uint8_t*)0x7fff001fed2c = 0xaf;
    *(uint8_t*)0x7fff001fed2b = 0x9;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0xbf;
    *(uint64_t*)0x7fff001fed28 = v3910;

    // 0x18226f222: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3955;

    // 0x18226f288: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x372806d6ab9f9571;

    // 0x18226f29c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4166;

    // 0x18226f2cc: cmp rcx, 8
    *(bytes<0>*)<sym> = t627;

    // 0x18226f2d0: adc eax, 0
    *(bytes<0>*)<sym> = t628;

    // 0x18226f2f8: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x3a;
    *(uint8_t*)0x7fff001fec8e = 0x44;
    *(uint8_t*)0x7fff001fec8d = 0x2b;
    *(uint8_t*)0x7fff001fec8c = 0xaf;
    *(uint8_t*)0x7fff001fec8b = 0x9;
    *(uint8_t*)0x7fff001fec8a = 0xe5;
    *(uint8_t*)0x7fff001fec89 = 0xbf;
    *(uint64_t*)0x7fff001fec88 = v4317;

    // 0x18226f31c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4343;

    // 0x18226f323: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x18226f340: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x9;
    *(uint8_t*)0x7fff001fec7a = 0xe5;
    *(uint8_t*)0x7fff001fec79 = 0xbf;
    *(uint64_t*)0x7fff001fec78 = v4391;

    // 0x18226f350: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x3a;
    *(uint8_t*)0x7fff001fed26 = 0x44;
    *(uint8_t*)0x7fff001fed25 = 0x2b;
    *(uint8_t*)0x7fff001fed24 = 0xaf;
    *(uint8_t*)0x7fff001fed23 = 0x9;
    *(uint8_t*)0x7fff001fed22 = 0xe5;
    *(uint8_t*)0x7fff001fed21 = 0xbf;
    *(uint64_t*)0x7fff001fed20 = v4220;

    // 0x18226f364: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x1d;
    *(uint8_t*)0x7fff001fec82 = 0x22;
    *(uint8_t*)0x7fff001fec81 = 0x15;
    *(uint64_t*)0x7fff001fec80 = v4449;

    // 0x18226f372: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x1d;
    *(uint8_t*)0x7fff001fec92 = 0x22;
    *(uint8_t*)0x7fff001fec91 = 0x15;
    *(uint64_t*)0x7fff001fec90 = v4469;

    // 0x18226f37c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffff09e5bf5a;

    // 0x18226f385: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xf61a40a5;

    // 0x18226f40b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4554;

    // 0x18226f434: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4648;

    // 0x18226f48a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226f49a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4845;

    // 0x18226f555: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4960;

    // 0x18226f58b: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5060;

    // 0x18226f5f7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226f619: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4924;

    // 0x18226f63b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18226f67a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18226f693: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226f6a5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5518;

    // 0x18226f6cc: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v5283;

    // 0x18226f80b: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5936;

    // 0x18226f81f: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x2d;
    *(uint8_t*)0x7fff001fed4e = 0x9;
    *(uint8_t*)0x7fff001fed4d = 0x14;
    *(uint8_t*)0x7fff001fed4c = 0x8a;
    *(uint32_t*)0x7fff001fed4c = 0x2d09148a;

    // 0x18226f828: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t629;
    *(uint8_t*)0x7fff001fec9e = t630;
    *(uint8_t*)0x7fff001fec9d = t631;
    *(uint8_t*)0x7fff001fec9c = t632;
    *(uint8_t*)0x7fff001fec9b = t633;
    *(uint8_t*)0x7fff001fec9a = t634;
    *(uint8_t*)0x7fff001fec99 = t635;
    *(uint64_t*)0x7fff001fec98 = v5975;

    // 0x18226f880: cmp rbx, rcx
    *(bytes<0>*)<sym> = t636;

    // 0x18226f8b5: and esi, edi
    *(bytes<0>*)<sym> = t637;

    // 0x18226f8b7: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t638;
    *(uint8_t*)0x7fff001feca6 = t639;
    *(uint8_t*)0x7fff001feca5 = t640;
    *(uint8_t*)0x7fff001feca4 = t641;
    *(uint8_t*)0x7fff001feca3 = t642;
    *(uint8_t*)0x7fff001feca2 = t643;
    *(uint8_t*)0x7fff001feca1 = t644;
    *(uint64_t*)0x7fff001feca0 = v6141;

    // 0x18226f90a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6248;

    // 0x18226f98c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t645;
    *(uint8_t*)0x7fff001fed7e = t646;
    *(uint8_t*)0x7fff001fed7d = t647;
    *(uint8_t*)0x7fff001fed7c = t648;
    *(uint8_t*)0x7fff001fed7b = t649;
    *(uint8_t*)0x7fff001fed7a = t650;
    *(uint8_t*)0x7fff001fed79 = t651;
    *(uint64_t*)0x7fff001fed78 = v6395;

    // 0x18226f9a2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6431;

    // 0x18226f9ba: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = v1039;
    *(uint8_t*)0x7fff001fecee = v1037;
    *(uint8_t*)0x7fff001feced = v1035;
    *(uint8_t*)0x7fff001fecec = v1033;
    *(uint8_t*)0x7fff001feceb = v1031;
    *(uint8_t*)0x7fff001fecea = v1029;
    *(uint8_t*)0x7fff001fece9 = v1027;
    *(uint64_t*)0x7fff001fece8 = v5625;

    // 0x18226f9ec: cmp rdi, rcx
    *(bytes<0>*)<sym> = t652;

    // 0x18226f9ef: adc r11d, 0
    *(bytes<0>*)<sym> = t653;

    // 0x18226f9f3: cmp rcx, 1
    *(bytes<0>*)<sym> = t654;

    // 0x18226f9f7: adc r11d, -1
    *(bytes<0>*)<sym> = t655;

    // 0x18226f9fb: sub r11d, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x18226fa63: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t657;
    *(uint8_t*)0x7fff001fecae = t658;
    *(uint8_t*)0x7fff001fecad = t659;
    *(uint8_t*)0x7fff001fecac = t660;
    *(uint8_t*)0x7fff001fecab = t661;
    *(uint8_t*)0x7fff001fecaa = t662;
    *(uint8_t*)0x7fff001feca9 = t663;
    *(uint64_t*)0x7fff001feca8 = v6697;

    // 0x18226fab9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t664;
    *(uint8_t*)0x7fff001fecc6 = t665;
    *(uint8_t*)0x7fff001fecc5 = t666;
    *(uint8_t*)0x7fff001fecc4 = t667;
    *(uint8_t*)0x7fff001fecc3 = t668;
    *(uint8_t*)0x7fff001fecc2 = t669;
    *(uint8_t*)0x7fff001fecc1 = t670;
    *(uint64_t*)0x7fff001fecc0 = v6737;

    // 0x18226fb44: cmp r14, rdi
    *(bytes<0>*)<sym> = t671;

    // 0x18226fb55: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6974;

    // 0x18226fb90: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x39;
    *(uint8_t*)0x7fff001fed66 = 0x35;
    *(uint8_t*)0x7fff001fed65 = 0x6d;
    *(uint8_t*)0x7fff001fed64 = 0x22;
    *(uint8_t*)0x7fff001fed63 = 0x94;
    *(uint8_t*)0x7fff001fed62 = 0xd1;
    *(uint8_t*)0x7fff001fed61 = 0x9;
    *(uint64_t*)0x7fff001fed60 = v7043;

    // 0x18226fbb7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7095;

    // 0x18226fbf6: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x9a;
    *(uint8_t*)0x7fff001fecb6 = 0x7a;
    *(uint8_t*)0x7fff001fecb5 = 0x21;
    *(uint8_t*)0x7fff001fecb4 = 0xd8;
    *(uint8_t*)0x7fff001fecb3 = 0x98;
    *(uint8_t*)0x7fff001fecb2 = 0x1a;
    *(uint8_t*)0x7fff001fecb1 = 0xa7;
    *(uint64_t*)0x7fff001fecb0 = v7173;

    // 0x18226fd08: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7115;

    // 0x18226fd35: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7503;

    // 0x18226fd6d: or eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t672;

    // 0x18226fd79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7609;

    // 0x18226fdbf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t673;
    *(uint8_t*)0x7fff001fed6e = t674;
    *(uint8_t*)0x7fff001fed6d = t675;
    *(uint8_t*)0x7fff001fed6c = t676;
    *(uint8_t*)0x7fff001fed6b = t677;
    *(uint8_t*)0x7fff001fed6a = t678;
    *(uint8_t*)0x7fff001fed69 = t679;
    *(uint64_t*)0x7fff001fed68 = v7719;

    // 0x18226fdd6: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v6395;

    // 0x18226fde8: and r10d, eax
    *(bytes<0>*)<sym> = t680;

    // 0x18226fe4a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xfb;
    *(uint8_t*)0x7fff001fedce = 0x37;
    *(uint8_t*)0x7fff001fedcd = 0x5;
    *(uint8_t*)0x7fff001fedcc = 0x35;
    *(uint8_t*)0x7fff001fedcb = 0xc2;
    *(uint8_t*)0x7fff001fedca = 0x61;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint64_t*)0x7fff001fedc8 = v7886;

    // 0x18226fe6a: and eax, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x18226fe6d: add eax, eax
    *(bytes<0>*)<sym> = t682;

    // 0x18226fe6f: lea r13d, [rcx + r15]
    *(bytes<0>*)<sym> = t683;

    // 0x18226fe79: sub r13d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x18226fe7f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7958;

    // 0x18226fe91: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7987;

    // 0x18226fe98: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t685;
    *(uint8_t*)0x7fff001fed9e = t686;
    *(uint8_t*)0x7fff001fed9d = t687;
    *(uint8_t*)0x7fff001fed9c = t688;
    *(uint8_t*)0x7fff001fed9b = t689;
    *(uint8_t*)0x7fff001fed9a = t690;
    *(uint8_t*)0x7fff001fed99 = t691;
    *(uint64_t*)0x7fff001fed98 = v8005;

    // 0x18226fea3: mov esi, r15d
    *(bytes<0>*)<sym> = t692;

    // 0x18226feab: and esi, eax
    *(bytes<0>*)<sym> = t693;

    // 0x18226fead: and ecx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x18226feaf: and r13d, eax
    *(bytes<0>*)<sym> = t695;

    // 0x18226feb9: mov edi, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x18226febf: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t697;
    *(uint8_t*)0x7fff001fecce = t698;
    *(uint8_t*)0x7fff001feccd = t699;
    *(uint8_t*)0x7fff001feccc = t700;
    *(uint8_t*)0x7fff001feccb = t701;
    *(uint8_t*)0x7fff001fecca = t702;
    *(uint8_t*)0x7fff001fecc9 = t703;
    *(uint64_t*)0x7fff001fecc8 = v8058;

    // 0x18226fec6: and edi, eax
    *(bytes<0>*)<sym> = t704;

    // 0x18226fed6: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t705;
    *(uint8_t*)0x7fff001fecd6 = t706;
    *(uint8_t*)0x7fff001fecd5 = t707;
    *(uint8_t*)0x7fff001fecd4 = t708;
    *(uint8_t*)0x7fff001fecd3 = t709;
    *(uint8_t*)0x7fff001fecd2 = t710;
    *(uint8_t*)0x7fff001fecd1 = t711;
    *(uint64_t*)0x7fff001fecd0 = v8100;

    // 0x18226fee4: and edx, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x18226fee9: cmp esi, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x18226fef1: cmp r13d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x18226fef8: add r10d, r9d
    *(bytes<0>*)<sym> = t715;

    // 0x18226fefb: add r10d, eax
    *(bytes<0>*)<sym> = t716;

    // 0x18226ff01: sub r10d, edx
    *(bytes<0>*)<sym> = t717;

    // 0x18226ff04: sub r10d, r8d
    *(bytes<0>*)<sym> = t718;

    // 0x18226ff17: and ecx, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x18226ff1a: and esi, r10d
    *(bytes<0>*)<sym> = t720;

    // 0x18226ff24: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t721;
    *(uint8_t*)0x7fff001fece6 = t722;
    *(uint8_t*)0x7fff001fece5 = t723;
    *(uint8_t*)0x7fff001fece4 = t724;
    *(uint8_t*)0x7fff001fece3 = t725;
    *(uint8_t*)0x7fff001fece2 = t726;
    *(uint8_t*)0x7fff001fece1 = t727;
    *(uint64_t*)0x7fff001fece0 = v8243;

    // 0x18226ff2b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xe6;
    *(uint8_t*)0x7fff001fed76 = 0x71;
    *(uint8_t*)0x7fff001fed75 = 0x89;
    *(uint8_t*)0x7fff001fed74 = 0xef;
    *(uint8_t*)0x7fff001fed73 = 0x27;
    *(uint8_t*)0x7fff001fed72 = 0xdd;
    *(uint8_t*)0x7fff001fed71 = 0x37;
    *(uint64_t*)0x7fff001fed70 = v8118;

    // 0x18226ff40: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = t728;
    *(uint8_t*)0x7fff001fecde = t729;
    *(uint8_t*)0x7fff001fecdd = t730;
    *(uint8_t*)0x7fff001fecdc = t731;
    *(uint8_t*)0x7fff001fecdb = t732;
    *(uint8_t*)0x7fff001fecda = t733;
    *(uint8_t*)0x7fff001fecd9 = t734;
    *(uint64_t*)0x7fff001fecd8 = v8283;

    // 0x18226ff4b: and r11d, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x18226ff51: cmp edi, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x18226ff57: add r9d, eax
    *(bytes<0>*)<sym> = t737;

    // 0x18226ff5c: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t738;

    // 0x18226ff67: and edi, eax
    *(bytes<0>*)<sym> = t739;

    // 0x18226ff69: or edi, r14d
    *(bytes<0>*)<sym> = t740;

    // 0x18226ff6e: cmp esi, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x18226ff73: add edx, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x18226ff76: neg edx
    *(bytes<0>*)<sym> = t743;

    // 0x18226ff7a: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t744;

    // 0x18226ff83: and ecx, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x18226ff86: or ecx, eax
    *(bytes<0>*)<sym> = t746;

    // 0x18226ff88: add ecx, r11d
    *(bytes<0>*)<sym> = t747;

    // 0x18226ff8b: add r10d, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x18226ff8e: add r10d, edi
    *(bytes<0>*)<sym> = t749;

    // 0x18226ff91: sub r10d, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x18226ffc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t751;
    *(uint8_t*)0x7fff001fed7e = t752;
    *(uint8_t*)0x7fff001fed7d = t753;
    *(uint8_t*)0x7fff001fed7c = t754;
    *(uint8_t*)0x7fff001fed7b = t755;
    *(uint8_t*)0x7fff001fed7a = t756;
    *(uint8_t*)0x7fff001fed79 = t757;
    *(uint64_t*)0x7fff001fed78 = v8528;

    // 0x18226ffe6: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t758;
    *(uint8_t*)0x7fff001fecfe = t759;
    *(uint8_t*)0x7fff001fecfd = t760;
    *(uint8_t*)0x7fff001fecfc = t761;
    *(uint8_t*)0x7fff001fecfb = t762;
    *(uint8_t*)0x7fff001fecfa = t763;
    *(uint8_t*)0x7fff001fecf9 = t764;
    *(uint64_t*)0x7fff001fecf8 = v8561;

    // 0x18226fff4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint8_t*)0x7fff001fedab = t769;
    *(uint8_t*)0x7fff001fedaa = t770;
    *(uint8_t*)0x7fff001feda9 = t771;
    *(uint64_t*)0x7fff001feda8 = v8583;

    // 0x18226fffe: mov eax, edi
    *(bytes<0>*)<sym> = t772;

    // 0x182270000: and eax, 0xcc4fce5
    *(bytes<0>*)<sym> = t773;

    // 0x182270005: add eax, eax
    *(bytes<0>*)<sym> = t774;

    // 0x18227000c: lea ebx, [r15 + rsi]
    *(bytes<0>*)<sym> = t775;

    // 0x182270015: and ebx, edx
    *(bytes<0>*)<sym> = t776;

    // 0x182270017: neg eax
    *(bytes<0>*)<sym> = t777;

    // 0x182270019: add eax, r15d
    *(bytes<0>*)<sym> = t778;

    // 0x18227001c: add eax, 0x4cc4fce5
    *(bytes<0>*)<sym> = t779;

    // 0x182270021: and eax, edx
    *(bytes<0>*)<sym> = t780;

    // 0x182270031: and ecx, 0x316e4a39
    *(bytes<0>*)<sym> = t781;

    // 0x182270039: cmp ebx, esi
    *(bytes<0>*)<sym> = t782;

    // 0x182270041: cmp eax, ebx
    *(bytes<0>*)<sym> = t783;

    // 0x182270047: add r8d, edi
    *(bytes<0>*)<sym> = t784;

    // 0x182270050: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t785;

    // 0x182270057: and ebx, edx
    *(bytes<0>*)<sym> = t786;

    // 0x182270059: sub r10d, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x18227005c: sub r10d, esi
    *(bytes<0>*)<sym> = t788;

    // 0x18227005f: and edx, r10d
    *(bytes<0>*)<sym> = t789;

    // 0x182270070: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t790;

    // 0x18227007e: cmp ebx, r9d
    *(bytes<0>*)<sym> = t791;

    // 0x182270088: add ecx, esi
    *(bytes<0>*)<sym> = t792;

    // 0x18227008a: neg ecx
    *(bytes<0>*)<sym> = t793;

    // 0x18227008c: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t794;

    // 0x182270098: cmp edx, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x1822700bc: movzx eax, r8b
    *(bytes<0>*)<sym> = t796;
    *(bytes<0>*)<sym> = t797;

    // 0x1822700d9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8963;

    // 0x1822700ee: mov eax, r9d
    *(bytes<0>*)<sym> = t798;

    // 0x1822700f1: and eax, 0x71d9c819
    *(bytes<0>*)<sym> = t799;

    // 0x182270110: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t800;
    *(uint8_t*)0x7fff001fecf6 = t801;
    *(uint8_t*)0x7fff001fecf5 = t802;
    *(uint8_t*)0x7fff001fecf4 = t803;
    *(uint8_t*)0x7fff001fecf3 = t804;
    *(uint8_t*)0x7fff001fecf2 = t805;
    *(uint8_t*)0x7fff001fecf1 = t806;
    *(uint64_t*)0x7fff001fecf0 = v9031;

    // 0x182270132: and r8d, 0x2d3c12d7
    *(bytes<0>*)<sym> = t807;

    // 0x182270139: cmp rdi, rsi
    *(bytes<0>*)<sym> = t808;

    // 0x18227013c: adc eax, 0
    *(bytes<0>*)<sym> = t809;

    // 0x182270142: cmp rdi, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x182270145: sbb eax, r8d
    *(bytes<0>*)<sym> = t811;

    // 0x182270148: add eax, 0x569e096b
    *(bytes<0>*)<sym> = t812;

    // 0x18227016a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9180;

    // 0x182270176: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9197;

    // 0x18227018f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t813;
    *(uint8_t*)0x7fff001fed06 = t814;
    *(uint8_t*)0x7fff001fed05 = t815;
    *(uint8_t*)0x7fff001fed04 = t816;
    *(uint8_t*)0x7fff001fed03 = t817;
    *(uint8_t*)0x7fff001fed02 = t818;
    *(uint8_t*)0x7fff001fed01 = t819;
    *(uint64_t*)0x7fff001fed00 = v9239;

    // 0x18227019d: mov r9d, r12d
    *(bytes<0>*)<sym> = t820;

    // 0x1822701a4: sub r9d, r14d
    *(bytes<0>*)<sym> = t821;

    // 0x1822701b3: and r9d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1822701c7: test eax, eax
    *(bytes<0>*)<sym> = 0x21a40a6;

    // 0x1822701cf: cmp eax, r9d
    *(bytes<0>*)<sym> = t823;

    // 0x1822701d5: add r10d, ebx
    *(bytes<0>*)<sym> = t824;

    // 0x1822701db: sub eax, esi
    *(bytes<0>*)<sym> = t825;

    // 0x1822701dd: sub eax, r11d
    *(bytes<0>*)<sym> = t826;

    // 0x1822701ee: and edi, eax
    *(bytes<0>*)<sym> = t827;

    // 0x182270204: cmp esi, edi
    *(bytes<0>*)<sym> = t828;

    // 0x18227020b: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t829;

    // 0x182270215: and eax, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x182270217: or eax, edx
    *(bytes<0>*)<sym> = t831;

    // 0x18227021d: test esi, esi
    *(bytes<0>*)<sym> = 0x2f5143d;

    // 0x18227022e: add eax, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x182270231: sub eax, edi
    *(bytes<0>*)<sym> = t833;

    // 0x182270277: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t834;
    *(uint8_t*)0x7fff001fedee = t835;
    *(uint8_t*)0x7fff001feded = t836;
    *(uint8_t*)0x7fff001fedec = t837;
    *(uint8_t*)0x7fff001fedeb = t838;
    *(uint8_t*)0x7fff001fedea = t839;
    *(uint8_t*)0x7fff001fede9 = t840;
    *(uint64_t*)0x7fff001fede8 = v9660;

    // 0x1822702a2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = v1039;
    *(uint8_t*)0x7fff001fed5e = v1037;
    *(uint8_t*)0x7fff001fed5d = v1035;
    *(uint8_t*)0x7fff001fed5c = v1033;
    *(uint8_t*)0x7fff001fed5b = v1031;
    *(uint8_t*)0x7fff001fed5a = v1029;
    *(uint8_t*)0x7fff001fed59 = v1027;
    *(uint64_t*)0x7fff001fed58 = v9725;

    // 0x1822704d2: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t841;
    *(uint8_t*)0x7fff001fedbe = t842;
    *(uint8_t*)0x7fff001fedbd = t843;
    *(uint8_t*)0x7fff001fedbc = t844;
    *(uint8_t*)0x7fff001fedbb = t845;
    *(uint8_t*)0x7fff001fedba = t846;
    *(uint8_t*)0x7fff001fedb9 = t847;
    *(uint64_t*)0x7fff001fedb8 = v10399;

    // 0x1822704ee: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10448;

    // 0x1822704f9: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t848;
    *(uint8_t*)0x7fff001fedc6 = t849;
    *(uint8_t*)0x7fff001fedc5 = t850;
    *(uint8_t*)0x7fff001fedc4 = t851;
    *(uint8_t*)0x7fff001fedc3 = t852;
    *(uint8_t*)0x7fff001fedc2 = t853;
    *(uint8_t*)0x7fff001fedc1 = t854;
    *(uint64_t*)0x7fff001fedc0 = v10470;

    // 0x182270524: cmp rsi, qword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = 0xfffffffef61a40a6;

    // 0x182270535: cmp rax, 1
    *(bytes<0>*)<sym> = 0xf61a40a5;

    // 0x182270550: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed83 = 0x2d;
    *(uint8_t*)0x7fff001fed82 = 0x9;
    *(uint8_t*)0x7fff001fed81 = 0x14;
    *(uint32_t*)0x7fff001fed80 = 0x2d09148a;

    // 0x1822705c9: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t855;
    *(uint8_t*)0x7fff001fed56 = t856;
    *(uint8_t*)0x7fff001fed55 = t857;
    *(uint8_t*)0x7fff001fed54 = t858;
    *(uint8_t*)0x7fff001fed53 = t859;
    *(uint8_t*)0x7fff001fed52 = t860;
    *(uint8_t*)0x7fff001fed51 = t861;
    *(uint64_t*)0x7fff001fed50 = v10673;

    // 0x1822705db: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x182270641: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10863;

    // 0x182270657: mov eax, ecx
    *(bytes<0>*)<sym> = t862;

    // 0x182270659: and eax, 0x1f6851
    *(bytes<0>*)<sym> = t863;

    // 0x18227065e: add eax, eax
    *(bytes<0>*)<sym> = t864;

    // 0x182270660: neg eax
    *(bytes<0>*)<sym> = t865;

    // 0x182270662: add eax, ecx
    *(bytes<0>*)<sym> = t866;

    // 0x182270664: add eax, 0x21f6851
    *(bytes<0>*)<sym> = t867;

    // 0x18227066f: lea ebx, [rcx + r10]
    *(bytes<0>*)<sym> = t868;

    // 0x182270678: and ebx, ecx
    *(bytes<0>*)<sym> = t869;

    // 0x18227067a: and eax, ecx
    *(bytes<0>*)<sym> = t870;

    // 0x182270683: and edx, 0x37613b7
    *(bytes<0>*)<sym> = t871;

    // 0x18227068c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t872;

    // 0x182270696: cmp eax, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x1822706a3: add r8d, r11d
    *(bytes<0>*)<sym> = t874;

    // 0x1822706ac: lea r12d, [r8 + r14]
    *(bytes<0>*)<sym> = t875;

    // 0x1822706b3: sub r12d, edx
    *(bytes<0>*)<sym> = t876;

    // 0x1822706b6: sub r12d, r10d
    *(bytes<0>*)<sym> = t877;

    // 0x1822706c3: and ebx, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x1822706c5: and r15d, ecx
    *(bytes<0>*)<sym> = t879;

    // 0x1822706cf: and ecx, 0x31a
    *(bytes<0>*)<sym> = t880;

    // 0x1822706d8: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t881;

    // 0x1822706e3: and r12d, r11d
    *(bytes<0>*)<sym> = t882;

    // 0x1822706e9: cmp ebx, r14d
    *(bytes<0>*)<sym> = t883;

    // 0x1822706f0: or r11d, r12d
    *(bytes<0>*)<sym> = t884;

    // 0x1822706f3: add edx, r10d
    *(bytes<0>*)<sym> = t885;

    // 0x1822706f6: neg edx
    *(bytes<0>*)<sym> = t886;

    // 0x1822706fb: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t887;

    // 0x182270705: and r14d, r10d
    *(bytes<0>*)<sym> = t888;

    // 0x18227070b: cmp r15d, ebx
    *(bytes<0>*)<sym> = t889;

    // 0x182270712: or r10d, r14d
    *(bytes<0>*)<sym> = t890;

    // 0x182270715: or r10d, ecx
    *(bytes<0>*)<sym> = t891;

    // 0x182270718: add r11d, dword ptr [rbp - 0x150]
    *(bytes<0>*)<sym> = t892;

    // 0x18227071f: sub r11d, r10d
    *(bytes<0>*)<sym> = t893;

    // 0x182270722: add r11d, 0x18d
    *(bytes<0>*)<sym> = t894;

    // 0x182270769: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x1b;
    *(uint8_t*)0x7fff001fede6 = 0x7f;
    *(uint8_t*)0x7fff001fede5 = 0x6f;
    *(uint8_t*)0x7fff001fede4 = 0x70;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0xe9;
    *(uint8_t*)0x7fff001fede1 = 0xa6;
    *(uint64_t*)0x7fff001fede0 = v11296;

    // 0x1822707aa: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffffff28;

    // 0x1822707d2: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822707e3: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v11487;

    // 0x1822707ed: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t902;
    *(uint8_t*)0x7fff001fee4e = t903;
    *(uint8_t*)0x7fff001fee4d = t904;
    *(uint8_t*)0x7fff001fee4c = t905;
    *(uint8_t*)0x7fff001fee4b = t906;
    *(uint8_t*)0x7fff001fee4a = t907;
    *(uint8_t*)0x7fff001fee49 = t908;
    *(uint64_t*)0x7fff001fee48 = v11500;

    // 0x1822707f8: mov qword ptr [r11 + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = t909;
    *(uint8_t*)0x7fff001fee56 = t910;
    *(uint8_t*)0x7fff001fee55 = t911;
    *(uint8_t*)0x7fff001fee54 = t912;
    *(uint8_t*)0x7fff001fee53 = t913;
    *(uint8_t*)0x7fff001fee52 = t914;
    *(uint8_t*)0x7fff001fee51 = t915;
    *(uint64_t*)0x7fff001fee50 = v11513;

    // 0x182270803: mov qword ptr [r11 + 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t916;
    *(uint8_t*)0x7fff001fee6e = t917;
    *(uint8_t*)0x7fff001fee6d = t918;
    *(uint8_t*)0x7fff001fee6c = t919;
    *(uint8_t*)0x7fff001fee6b = t920;
    *(uint8_t*)0x7fff001fee6a = t921;
    *(uint8_t*)0x7fff001fee69 = t922;
    *(uint64_t*)0x7fff001fee68 = v11526;

    // 0x18227080b: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t923;
    *(uint8_t*)0x7fff001fee76 = t924;
    *(uint8_t*)0x7fff001fee75 = t925;
    *(uint8_t*)0x7fff001fee74 = t926;
    *(uint8_t*)0x7fff001fee73 = t927;
    *(uint8_t*)0x7fff001fee72 = t928;
    *(uint8_t*)0x7fff001fee71 = t929;
    *(uint64_t*)0x7fff001fee70 = v11539;

    // 0x182270816: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = v1039;
    *(uint8_t*)0x7fff001fee96 = v1037;
    *(uint8_t*)0x7fff001fee95 = v1035;
    *(uint8_t*)0x7fff001fee94 = v1033;
    *(uint8_t*)0x7fff001fee93 = v1031;
    *(uint8_t*)0x7fff001fee92 = v1029;
    *(uint8_t*)0x7fff001fee91 = v1027;
    *(uint64_t*)0x7fff001fee90 = v11552;

    // 0x18227081e: mov qword ptr [r11 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t930;
    *(uint8_t*)0x7fff001feeae = t931;
    *(uint8_t*)0x7fff001feead = t932;
    *(uint8_t*)0x7fff001feeac = t933;
    *(uint8_t*)0x7fff001feeab = t934;
    *(uint8_t*)0x7fff001feeaa = t935;
    *(uint8_t*)0x7fff001feea9 = t936;
    *(uint64_t*)0x7fff001feea8 = v11565;

    // 0x182270826: mov qword ptr [r11 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = t937;
    *(uint8_t*)0x7fff001fef1e = t938;
    *(uint8_t*)0x7fff001fef1d = t939;
    *(uint8_t*)0x7fff001fef1c = t940;
    *(uint8_t*)0x7fff001fef1b = t941;
    *(uint8_t*)0x7fff001fef1a = t942;
    *(uint8_t*)0x7fff001fef19 = t943;
    *(uint64_t*)0x7fff001fef18 = v11578;

    // 0x182270834: mov qword ptr [r11 + 0x118], rcx
    *(uint8_t*)0x7fff001fef5f = t944;
    *(uint8_t*)0x7fff001fef5e = t945;
    *(uint8_t*)0x7fff001fef5d = t946;
    *(uint8_t*)0x7fff001fef5c = t947;
    *(uint8_t*)0x7fff001fef5b = t948;
    *(uint8_t*)0x7fff001fef5a = t949;
    *(uint8_t*)0x7fff001fef59 = t950;
    *(uint64_t*)0x7fff001fef58 = v11591;

    // 0x18227083f: mov qword ptr [r11 + 0x148], r13
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v10798;

    // 0x182270848: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18227089e: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x2;
    *(uint64_t*)0x7fff001fefa0 = v11751;

    // 0x1822708eb: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t951;
    *(uint8_t*)0x7fff001fefae = t952;
    *(uint8_t*)0x7fff001fefad = t953;
    *(uint8_t*)0x7fff001fefac = t954;
    *(uint8_t*)0x7fff001fefab = t955;
    *(uint8_t*)0x7fff001fefaa = t956;
    *(uint8_t*)0x7fff001fefa9 = t957;
    *(uint64_t*)0x7fff001fefa8 = v11831;

    // 0x182270922: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t958;
    *(uint8_t*)0x7fff001fefce = t959;
    *(uint8_t*)0x7fff001fefcd = t960;
    *(uint8_t*)0x7fff001fefcc = t961;
    *(uint8_t*)0x7fff001fefcb = t962;
    *(uint8_t*)0x7fff001fefca = t963;
    *(uint8_t*)0x7fff001fefc9 = t964;
    *(uint64_t*)0x7fff001fefc8 = v11896;

    // 0x1822709ab: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t965;
    *(uint8_t*)0x7fff001fefde = t966;
    *(uint8_t*)0x7fff001fefdd = t967;
    *(uint8_t*)0x7fff001fefdc = t968;
    *(uint8_t*)0x7fff001fefdb = t969;
    *(uint8_t*)0x7fff001fefda = t970;
    *(uint8_t*)0x7fff001fefd9 = t971;
    *(uint64_t*)0x7fff001fefd8 = v12035;

    // 0x182224196: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x18222419b;

    // 0x1822241a3: call 0x1800acc9d
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1822241a8;

    // 0x1800acc9d: push r15
    *(uint8_t*)0x7fff001feff7 = t972;
    *(uint8_t*)0x7fff001feff6 = t973;
    *(uint8_t*)0x7fff001feff5 = t974;
    *(uint8_t*)0x7fff001feff4 = t975;
    *(uint8_t*)0x7fff001feff3 = t976;
    *(uint8_t*)0x7fff001feff2 = t977;
    *(uint8_t*)0x7fff001feff1 = t978;
    *(uint64_t*)0x7fff001feff0 = v12247;

    // 0x1800acc9f: push r14
    *(uint8_t*)0x7fff001fefef = v1039;
    *(uint8_t*)0x7fff001fefee = v1037;
    *(uint8_t*)0x7fff001fefed = v1035;
    *(uint8_t*)0x7fff001fefec = v1033;
    *(uint8_t*)0x7fff001fefeb = v1031;
    *(uint8_t*)0x7fff001fefea = v1029;
    *(uint8_t*)0x7fff001fefe9 = v1027;
    *(uint64_t*)0x7fff001fefe8 = v12255;

    // 0x1800acca1: push r12
    *(uint8_t*)0x7fff001fefe7 = t979;
    *(uint8_t*)0x7fff001fefe6 = t980;
    *(uint8_t*)0x7fff001fefe5 = t981;
    *(uint8_t*)0x7fff001fefe4 = t982;
    *(uint8_t*)0x7fff001fefe3 = t983;
    *(uint8_t*)0x7fff001fefe2 = t984;
    *(uint8_t*)0x7fff001fefe1 = t985;
    *(uint64_t*)0x7fff001fefe0 = v12243;

    // 0x1800acca3: push rsi
    *(uint8_t*)0x7fff001fefdf = t986;
    *(uint8_t*)0x7fff001fefde = t987;
    *(uint8_t*)0x7fff001fefdd = t988;
    *(uint8_t*)0x7fff001fefdc = t989;
    *(uint8_t*)0x7fff001fefdb = t990;
    *(uint8_t*)0x7fff001fefda = t991;
    *(uint8_t*)0x7fff001fefd9 = t992;
    *(uint64_t*)0x7fff001fefd8 = v12285;

    // 0x1800acca4: push rdi
    *(uint8_t*)0x7fff001fefd7 = t993;
    *(uint8_t*)0x7fff001fefd6 = t994;
    *(uint8_t*)0x7fff001fefd5 = t995;
    *(uint8_t*)0x7fff001fefd4 = t996;
    *(uint8_t*)0x7fff001fefd3 = t997;
    *(uint8_t*)0x7fff001fefd2 = t998;
    *(uint8_t*)0x7fff001fefd1 = t999;
    *(uint64_t*)0x7fff001fefd0 = v12275;

    // 0x1800acca5: push rbx
    *(uint8_t*)0x7fff001fefcf = t1000;
    *(uint8_t*)0x7fff001fefce = t1001;
    *(uint8_t*)0x7fff001fefcd = t1002;
    *(uint8_t*)0x7fff001fefcc = t1003;
    *(uint8_t*)0x7fff001fefcb = t1004;
    *(uint8_t*)0x7fff001fefca = t1005;
    *(uint8_t*)0x7fff001fefc9 = t1006;
    *(uint64_t*)0x7fff001fefc8 = v12241;

    // 0x1800acd7f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0xa;
    *(uint8_t*)0x7fff001fef99 = 0xcd;
    *(uint64_t*)0x7fff001fef98 = 0x1800acd82;

    // 0xd5ce3bc45298ccf0: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1007;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1007;

    // 0xd5ce3bc45298ccf2: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1008;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1008;

    // 0xd5ce3bc45298ccf4: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1009;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1009;

    // 0xd5ce3bc45298ccf6: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1010;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1010;

    // 0xd5ce3bc45298ccf8: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1011;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1011;

    // 0xd5ce3bc45298ccfa: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1012;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1012;

    // 0xd5ce3bc45298ccfc: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1013;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1013;

    // 0xd5ce3bc45298ccfe: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1014;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1014;

    // 0xd5ce3bc45298cd00: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1015;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1015;

    // 0xd5ce3bc45298cd02: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1016;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1016;

    // 0xd5ce3bc45298cd04: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1017;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1017;

    // 0xd5ce3bc45298cd06: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1018;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1018;

    // 0xd5ce3bc45298cd08: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1019;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1019;

    // 0xd5ce3bc45298cd0a: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1020;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1020;

    // 0xd5ce3bc45298cd0c: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1021;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1021;

    // 0xd5ce3bc45298cd0e: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1022;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1022;

    // 0xd5ce3bc45298cd10: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1023;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1023;

    // 0xd5ce3bc45298cd12: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1024;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1024;

    // 0xd5ce3bc45298cd14: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1025;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1025;

    // 0xd5ce3bc45298cd16: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1026;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1026;

    // 0xd5ce3bc45298cd18: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1027;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1027;

    // 0xd5ce3bc45298cd1a: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1028;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1028;

    // 0xd5ce3bc45298cd1c: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1029;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1029;

    // 0xd5ce3bc45298cd1e: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1030;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1030;

    // 0xd5ce3bc45298cd20: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1031;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1031;

    // 0xd5ce3bc45298cd22: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1032;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1032;

    // 0xd5ce3bc45298cd24: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1033;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1033;

    // 0xd5ce3bc45298cd26: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1034;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1034;

    // 0xd5ce3bc45298cd28: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1035;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1035;

    // 0xd5ce3bc45298cd2a: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1036;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1036;

    // 0xd5ce3bc45298cd2c: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1037;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1037;

    // 0xd5ce3bc45298cd2e: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1038;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1038;

    // 0xd5ce3bc45298cd30: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1039;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1039;

    // 0xd5ce3bc45298cd32: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1040;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1040;

    // 0xd5ce3bc45298cd34: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1041;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1041;

    // 0xd5ce3bc45298cd36: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1042;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1042;

    // 0xd5ce3bc45298cd38: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1043;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1043;

    // 0xd5ce3bc45298cd3a: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1044;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1044;

    // 0xd5ce3bc45298cd3c: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1045;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1045;

    // 0xd5ce3bc45298cd3e: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1046;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1046;

    // 0xd5ce3bc45298cd40: add byte ptr [rax], al
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1047;
    *(uint8_t*)0x8f28bc6c79c03cf5 = t1047;
```
