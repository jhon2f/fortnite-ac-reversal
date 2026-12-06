# Devirtualized pseudocode — chain bdll_1803afe99

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803afe99` |
| seed | `0xdd0f9fb06de2943d` |
| insns_emulated | `4117` |
| expected_insns | `1610` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd60591d25f4073a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1524 |
| raw mem_writes | 6588 |
| stmts after lifting | 3376 |
| constant-only writes before fold | 1695 |
| constant-only writes after fold  | 1695 |
| byte-stores coalesced | 177 |
| stmts killed by DCE | 1111 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x96cae3aaa1976201
   rcx = 0x7c0a8ce9686dfb0c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xd60591d25f4073a4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v4304), 0x0)
    t2 = (v5016 ^ v5012)
    t3 = (v5018 * v5012)
    t4 = (v5029 >> 0x3c)
    t5 = (v5038 >> 0x20)
    t6 = (v5040 >> (zext<64>(extract<7:0>(v5031)) & 0x3f))
    t7 = (v5047 ^ v5025)
    t8 = (v5074 * v5012)
    t9 = (v5087 ^ v5085)
   t10 = (v5089 * v5085)
   t11 = (v5100 >> 0x3c)
   t12 = (v5109 >> 0x20)
   t13 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
   t14 = (v5118 ^ v5096)
   t15 = (v5125 * v5085)
   t16 = (v5081 ^ v5132)
   t17 = (v5143 ^ v5136)
   t18 = (v5154 ^ v5152)
   t19 = (v5156 * v5152)
   t20 = (v5167 >> 0x3c)
   t21 = (v5176 >> 0x20)
   t22 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t23 = (v5185 ^ v5163)
   t24 = (v5192 * v5152)
   t25 = (v5199 ^ v5132)
   t26 = (v5212 ^ v5210)
   t27 = (v5214 * v5210)
   t28 = (v5225 >> 0x3c)
   t29 = (v5234 >> 0x20)
   t30 = (v5236 >> (zext<64>(extract<7:0>(v5227)) & 0x3f))
   t31 = (v5250 ^ v5203)
   t32 = (v5252 | v5145)
   t33 = (v5243 ^ v5221)
   t34 = (v5266 * v5210)
   t35 = (v5273 ^ v5132)
   t36 = (v5284 ^ v5277)
   t37 = (v5286 | v5259)
   t38 = concat(0x0, ((v5345 == 1) ? 0x1 : 0x0))
   t39 = (v5353 ^ v5351)
   t40 = (v5355 * v5351)
   t41 = (v5366 >> 0x3c)
   t42 = (v5375 >> 0x20)
   t43 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
   t44 = (v5384 ^ v5362)
   t45 = (v5426 * v5351)
   t46 = (v5433 ^ v5132)
   t47 = (v5460 + v5452)
   t48 = (v5910 ^ v5906)
   t49 = (v5912 * v5906)
   t50 = (v5923 >> 0x3c)
   t51 = (v5932 >> 0x20)
   t52 = (v5934 >> (zext<64>(extract<7:0>(v5925)) & 0x3f))
   t53 = (v5950 ^ v5948)
   t54 = (v5952 * v5948)
   t55 = (v5963 >> 0x3c)
   t56 = (v5972 >> 0x20)
   t57 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t58 = (v5941 ^ v5919)
   t59 = (v5988 * v5906)
   t60 = (v5981 ^ v5959)
   t61 = (v5999 * v5948)
   t62 = (v6006 ^ v5995)
   t63 = (v6017 ^ v6010)
   t64 = (v6028 ^ v6026)
   t65 = (v6030 * v6026)
   t66 = (v6041 >> 0x3c)
   t67 = (v6050 >> 0x20)
   t68 = (v6052 >> (zext<64>(extract<7:0>(v6043)) & 0x3f))
   t69 = (v6059 ^ v6037)
   t70 = (v6066 * v6026)
   t71 = (v6073 ^ v5995)
   t72 = (v6084 ^ v6077)
   t73 = (v6095 ^ v6093)
   t74 = (v6097 * v6093)
   t75 = (v6108 >> 0x3c)
   t76 = (v6117 >> 0x20)
   t77 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
   t78 = (v6086 | v6019)
   t79 = (v6126 ^ v6104)
   t80 = (v6140 * v6093)
   t81 = (v6147 ^ v5995)
   t82 = (v6158 ^ v6151)
   t83 = (v6160 | v6133)
   t84 = concat(0x0, ((v6226 == 1) ? 0x1 : 0x0))
   t85 = (v5908 ^ v6241)
   t86 = (v6243 * v6241)
   t87 = (v6254 >> 0x3c)
   t88 = (v6263 >> 0x20)
   t89 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
   t90 = (v6272 ^ v6250)
   t91 = (v6279 * v6241)
   t92 = (v6286 ^ v5995)
   t93 = (v6329 + v6321)
   t94 = (v6453 - v6446)
   t95 = (v6463 + v6455)
   t96 = (v6483 + v6561)
   t97 = (v6602 - v6437)
   t98 = (v6616 - v6437)
   t99 = (v6626 + v6437)
  t100 = (v6612 + v6437)
  t101 = (v6657 - v6649)
  t102 = (v6673 - v6649)
  t103 = (v6696 + v6688)
  t104 = zext<?>(v6733)
  t105 = zext<?>(v6736)
  t106 = zext<?>(v6744)
  t107 = zext<?>(v6755)
  t108 = zext<?>(v6760)
  t109 = zext<?>(v6768)
  t110 = zext<?>(v6777)
  t111 = zext<?>(v6780)
  t112 = zext<?>(v6789)
  t113 = (v6797 >> 0x1c)
  t114 = (v6806 >> 0x1b)
  t115 = zext<?>(v6817)
  t116 = concat(0x0, ((v6834 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6876)
  t119 = zext<?>(v6887)
  t120 = zext<?>(v6892)
  t121 = zext<?>(v6900)
  t122 = zext<?>(v6909)
  t123 = zext<?>(v6918)
  t124 = (v6910 << 0x1c)
  t125 = (v6790 | v6926)
  t126 = (v6808 >> 0x38)
  t127 = (v6940 >> 0x37)
  t128 = concat(extract<63:8>(v6949), (extract<7:0>(v6949) & 0x37))
  t129 = concat(extract<63:8>(v6877), ((v6968 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((v6834 == 1) ? 0x1 : 0x0) & ((v6968 == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v6877), ((v6981 == 1) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v6877), (((v6981 == 1) ? 0x1 : 0x0) | (((v6834 == 1) ? 0x1 : 0x0) & ((v6968 == 1) ? 0x1 : 0x0))))
  t133 = zext<?>(v6996)
  t134 = zext<?>(v7005)
  t135 = concat(extract<63:8>(v7006), ((v7019 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) & ((v7019 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v7053), (((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v7053), ((((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0) | ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) & ((v7019 == 1) ? 0x1 : 0x0))))
  t139 = concat(extract<63:8>(v7053), (((((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0) | ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) & ((v7019 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6949) & 0x37)))
  t140 = concat(extract<63:8>(v6877), ((((v6981 == 1) ? 0x1 : 0x0) | (((v6834 == 1) ? 0x1 : 0x0) & ((v6968 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6942)))
  t141 = (v7104 & v6933)
  t142 = (v7106 - v6649)
  t143 = concat(extract<63:8>(v6877), (((((v6981 == 1) ? 0x1 : 0x0) | (((v6834 == 1) ? 0x1 : 0x0) & ((v6968 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6942)) - (((((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0) | ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) & ((v7019 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6949) & 0x37))))
  t144 = concat(extract<63:8>(v6877), ((((((v6981 == 1) ? 0x1 : 0x0) | (((v6834 == 1) ? 0x1 : 0x0) & ((v6968 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6942)) - (((((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0) | ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) & ((v7019 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6949) & 0x37))) + 0x9b))
  t145 = zext<?>(v7138)
  t146 = (v7139 << 0x38)
  t147 = (v7113 + v7141)
  t148 = (v7225 + v7210)
  t149 = (v7248 - v7235)
  t150 = (v7264 + v7256)
  t151 = (v7235 + v7276)
  t152 = (v7383 * v7385)
  t153 = (v7385 * v7464)
  t154 = (v7480 + v2963)
  t155 = (v7529 - v7531)
  t156 = (v7564 - v7566)
  t157 = (v7210 + v3079)
  t158 = (v7683 + v7276)
  t159 = (v8209 ^ v7580)
  t160 = (v8259 + v7307)
  t161 = (v8391 ^ v8389)
  t162 = (v8393 * v8389)
  t163 = (v8404 >> 0x3c)
  t164 = (v8413 >> 0x20)
  t165 = (v8415 >> (zext<64>(extract<7:0>(v8406)) & 0x3f))
  t166 = (v8422 ^ v8400)
  t167 = (v8438 ^ v8436)
  t168 = (v8440 * v8436)
  t169 = (v8451 >> 0x3c)
  t170 = (v8460 >> 0x20)
  t171 = (v8462 >> (zext<64>(extract<7:0>(v8453)) & 0x3f))
  t172 = (v8429 * v8389)
  t173 = (v8469 ^ v8447)
  t174 = (v8480 * v8436)
  t175 = (v8495 ^ v8493)
  t176 = (v8497 * v8493)
  t177 = (v8508 >> 0x3c)
  t178 = (v8517 >> 0x20)
  t179 = (v8519 >> (zext<64>(extract<7:0>(v8510)) & 0x3f))
  t180 = (v8526 ^ v8504)
  t181 = (v8533 * v8493)
  t182 = (v8540 ^ v8476)
  t183 = (v8551 ^ v8544)
  t184 = (v8562 ^ v8560)
  t185 = (v8564 * v8560)
  t186 = (v8575 >> 0x3c)
  t187 = (v8584 >> 0x20)
  t188 = (v8586 >> (zext<64>(extract<7:0>(v8577)) & 0x3f))
  t189 = (v8593 ^ v8571)
  t190 = (v8600 * v8560)
  t191 = (v8607 ^ v8476)
  t192 = (v8618 ^ v8611)
  t193 = (v8491 ^ v8476)
  t194 = (v8645 + v8627)
  t195 = (v8620 | v8553)
  t196 = concat(0x0, ((v8667 == 1) ? 0x1 : 0x0))
  t197 = (v8673 ^ v8671)
  t198 = (v8675 * v8671)
  t199 = (v8686 >> 0x3c)
  t200 = (v8695 >> 0x20)
  t201 = (v8697 >> (zext<64>(extract<7:0>(v8688)) & 0x3f))
  t202 = (v8704 ^ v8682)
  t203 = (v8711 * v8671)
  t204 = (v8718 ^ v8476)
  t205 = concat(0x0, ((v8737 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v8743)
  t207 = (v8766 ^ v8764)
  t208 = (v8768 * v8764)
  t209 = (v8779 >> 0x3c)
  t210 = (v8788 >> 0x20)
  t211 = (v8790 >> (zext<64>(extract<7:0>(v8781)) & 0x3f))
  t212 = (v8797 ^ v8775)
  t213 = (v8813 ^ v8811)
  t214 = (v8815 * v8811)
  t215 = (v8826 >> 0x3c)
  t216 = (v8835 >> 0x20)
  t217 = (v8837 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t218 = (v8804 * v8764)
  t219 = (v8844 ^ v8822)
  t220 = (v8855 * v8811)
  t221 = (v8862 ^ v8851)
  t222 = (v8875 ^ v8873)
  t223 = (v8877 * v8873)
  t224 = (v8888 >> 0x3c)
  t225 = (v8897 >> 0x20)
  t226 = (v8899 >> (zext<64>(extract<7:0>(v8890)) & 0x3f))
  t227 = (v8913 ^ v8866)
  t228 = (v8906 ^ v8884)
  t229 = (v8922 * v8873)
  t230 = (v8929 ^ v8851)
  t231 = (v8940 ^ v8933)
  t232 = (v8942 | v8915)
  t233 = (v8958 ^ v8956)
  t234 = (v8960 * v8956)
  t235 = (v8971 >> 0x3c)
  t236 = (v8980 >> 0x20)
  t237 = (v8982 >> (zext<64>(extract<7:0>(v8973)) & 0x3f))
  t238 = (v8989 ^ v8967)
  t239 = (v8996 * v8956)
  t240 = (v9003 ^ v8851)
  t241 = (v9014 ^ v9007)
  t242 = (v8647 * v8751)
  t243 = (v9047 - v9023)
  t244 = (v9016 | v8949)
  t245 = concat(0x0, ((v9066 == 1) ? 0x1 : 0x0))
  t246 = (v9094 ^ v9092)
  t247 = (v9096 * v9092)
  t248 = (v9107 >> 0x3c)
  t249 = (v9116 >> 0x20)
  t250 = (v9118 >> (zext<64>(extract<7:0>(v9109)) & 0x3f))
  t251 = (v9125 ^ v9103)
  t252 = (v9132 * v9092)
  t253 = (v9139 ^ v8851)
  t254 = (v9143 - v9150)
  t255 = (v9166 + v9158)
  t256 = (v9190 ^ v9188)
  t257 = (v9192 * v9188)
  t258 = (v9203 >> 0x3c)
  t259 = (v9212 >> 0x20)
  t260 = (v9214 >> (zext<64>(extract<7:0>(v9205)) & 0x3f))
  t261 = (v9230 ^ v9228)
  t262 = (v9232 * v9228)
  t263 = (v9243 >> 0x3c)
  t264 = (v9252 >> 0x20)
  t265 = (v9254 >> (zext<64>(extract<7:0>(v9245)) & 0x3f))
  t266 = (v9221 ^ v9199)
  t267 = (v9268 * v9188)
  t268 = (v9261 ^ v9239)
  t269 = (v9279 * v9228)
  t270 = (v9286 ^ v9275)
  t271 = (v9297 ^ v9290)
  t272 = (v9308 ^ v9306)
  t273 = (v9310 * v9306)
  t274 = (v9321 >> 0x3c)
  t275 = (v9330 >> 0x20)
  t276 = (v9332 >> (zext<64>(extract<7:0>(v9323)) & 0x3f))
  t277 = (v9339 ^ v9317)
  t278 = (v9346 * v9306)
  t279 = (v9353 ^ v9275)
  t280 = (v9364 ^ v9357)
  t281 = (v9382 - v9180)
  t282 = (v9366 | v9299)
  t283 = concat(0x626967, ((v9403 == 1) ? 0x1 : 0x0))
  t284 = (v9409 ^ v9407)
  t285 = (v9411 * v9407)
  t286 = (v9422 >> 0x3c)
  t287 = (v9431 >> 0x20)
  t288 = (v9433 >> (zext<64>(extract<7:0>(v9424)) & 0x3f))
  t289 = (v9440 ^ v9418)
  t290 = (v9454 * v9407)
  t291 = (v9461 ^ v9275)
  t292 = concat(0x0, ((v9498 == 1) ? 0x1 : 0x0))
  t293 = (v8348 ^ v9504)
  t294 = (v9506 * v9504)
  t295 = (v9517 >> 0x3c)
  t296 = (v9526 >> 0x20)
  t297 = (v9528 >> (zext<64>(extract<7:0>(v9519)) & 0x3f))
  t298 = (v9535 ^ v9513)
  t299 = (v9562 * v9504)
  t300 = (v9569 ^ v9275)
  t301 = (v9591 - v9180)
  t302 = (v9609 + v9601)
  t303 = (v9648 ^ v9646)
  t304 = (v9650 * v9646)
  t305 = (v9661 >> 0x3c)
  t306 = (v9670 >> 0x20)
  t307 = (v9672 >> (zext<64>(extract<7:0>(v9663)) & 0x3f))
  t308 = (v9679 ^ v9657)
  t309 = (v9695 ^ v9693)
  t310 = (v9697 * v9693)
  t311 = (v9708 >> 0x3c)
  t312 = (v9717 >> 0x20)
  t313 = (v9719 >> (zext<64>(extract<7:0>(v9710)) & 0x3f))
  t314 = (v9686 * v9646)
  t315 = (v9726 ^ v9704)
  t316 = (v9737 * v9693)
  t317 = (v9733 ^ v9744)
  t318 = (v9757 ^ v9755)
  t319 = (v9759 * v9755)
  t320 = (v9770 >> 0x3c)
  t321 = (v9779 >> 0x20)
  t322 = (v9781 >> (zext<64>(extract<7:0>(v9772)) & 0x3f))
  t323 = (v9795 ^ v9748)
  t324 = (v9788 ^ v9766)
  t325 = (v9804 * v9755)
  t326 = (v9811 ^ v9744)
  t327 = (v9822 ^ v9815)
  t328 = (v9824 | v9797)
  t329 = (v9840 ^ v9838)
  t330 = (v9842 * v9838)
  t331 = (v9853 >> 0x3c)
  t332 = (v9862 >> 0x20)
  t333 = (v9864 >> (zext<64>(extract<7:0>(v9855)) & 0x3f))
  t334 = (v9871 ^ v9849)
  t335 = (v9878 * v9838)
  t336 = (v9885 ^ v9744)
  t337 = (v9896 ^ v9889)
  t338 = (v9924 - v9916)
  t339 = (v9898 | v9831)
  t340 = concat(0x0, ((v9963 == 1) ? 0x1 : 0x0))
  t341 = (v8307 ^ v9974)
  t342 = (v9976 * v9974)
  t343 = (v9987 >> 0x3c)
  t344 = (v9996 >> 0x20)
  t345 = (v9998 >> (zext<64>(extract<7:0>(v9989)) & 0x3f))
  t346 = (v10005 ^ v9983)
  t347 = (v10012 * v9974)
  t348 = (v10019 ^ v9744)
  t349 = (v10030 - v9180)
  t350 = (v10064 + v10056)
  t351 = (v9916 + v8294)
  t352 = (v10082 + v10105)
  t353 = (v10147 - v10145)
  t354 = (v10149 - v10138)
  t355 = (v10165 + v10157)
  t356 = (v10224 * v10226)
  t357 = (v10232 + v10228)
  t358 = (v10267 + v10259)
  t359 = (v10216 + v10355)
  t360 = (v10391 - v10393)
  t361 = (v10403 * v10226)
  t362 = (v10428 >> 0x29)
  t363 = (v10430 - v10393)
  t364 = (v10405 + v10393)
  t365 = (v10437 - v10405)
  t366 = (v10395 - v10405)
  t367 = zext<?>(v10556)
  t368 = (v10566 + v10564)
  t369 = (v10557 + v10564)
  t370 = (v10626 * v10615)
  t371 = (v10615 * v10568)
  t372 = (v10653 - v10649)
  t373 = (v10655 - v10663)
  t374 = (v10584 + v10665)
  t375 = (v10568 - v10649)
  t376 = (v10705 + v10649)
  t377 = (v10729 + v10721)
  t378 = (v10760 * v10768)
  t379 = (v10785 - v10768)
  t380 = (v10795 + v10768)
  t381 = (v10617 * v8156)
  t382 = (v10818 + v8177)
  t383 = (v10843 - v10845)
  t384 = (v10869 - v10861)
  t385 = (v10879 + v10871)
  t386 = (v10893 - v10861)
  t387 = (v10023 - v10861)
  t388 = (v10939 + v10931)
  t389 = (v10861 + v8294)
  t390 = (v10973 + v10965)
  t391 = (v11025 + v11017)
  t392 = (v11047 + v11039)
  t393 = (v11069 + v11061)
  t394 = (v11083 + v7902)
  t395 = (v11133 + v11125)
  t396 = (v11135 + v10115)
  t397 = (v11367 * v11365)
  t398 = (v11373 >> 0x20)
  t399 = (v11382 >> 0x3c)
  t400 = (v11375 >> (zext<64>(extract<7:0>(v11384)) & 0x3f))
  t401 = (v11391 ^ v11369)
  t402 = (v11398 * v11365)
  t403 = (v11405 ^ v11363)
  t404 = (v11438 * v11420)
  t405 = (v11444 ^ v11446)
  t406 = (v11448 ^ v11440)
  t407 = (v11462 * v11420)
  t408 = (v11468 - v11464)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2056)
  t424 = extract<55:48>(v2056)
  t425 = extract<47:40>(v2056)
  t426 = extract<39:32>(v2056)
  t427 = extract<31:24>(v2056)
  t428 = extract<23:16>(v2056)
  t429 = extract<15:8>(v2056)
  t430 = extract<63:56>(v2048)
  t431 = extract<55:48>(v2048)
  t432 = extract<47:40>(v2048)
  t433 = extract<39:32>(v2048)
  t434 = extract<31:24>(v2048)
  t435 = extract<23:16>(v2048)
  t436 = extract<15:8>(v2048)
  t437 = extract<63:56>(v2049)
  t438 = extract<55:48>(v2049)
  t439 = extract<47:40>(v2049)
  t440 = extract<39:32>(v2049)
  t441 = extract<31:24>(v2049)
  t442 = extract<23:16>(v2049)
  t443 = extract<15:8>(v2049)
  t444 = extract<63:56>(v2055)
  t445 = extract<55:48>(v2055)
  t446 = extract<47:40>(v2055)
  t447 = extract<39:32>(v2055)
  t448 = extract<31:24>(v2055)
  t449 = extract<23:16>(v2055)
  t450 = extract<15:8>(v2055)
  t451 = extract<63:56>(v2054)
  t452 = extract<55:48>(v2054)
  t453 = extract<47:40>(v2054)
  t454 = extract<39:32>(v2054)
  t455 = extract<31:24>(v2054)
  t456 = extract<23:16>(v2054)
  t457 = extract<15:8>(v2054)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2247)
  t466 = extract<55:48>(v2247)
  t467 = extract<47:40>(v2247)
  t468 = extract<39:32>(v2247)
  t469 = extract<31:24>(v2247)
  t470 = extract<23:16>(v2247)
  t471 = extract<15:8>(v2247)
  t472 = extract<63:56>(v2058)
  t473 = extract<55:48>(v2058)
  t474 = extract<47:40>(v2058)
  t475 = extract<39:32>(v2058)
  t476 = extract<31:24>(v2058)
  t477 = extract<23:16>(v2058)
  t478 = extract<15:8>(v2058)
  t479 = extract<63:56>(v2053)
  t480 = extract<55:48>(v2053)
  t481 = extract<47:40>(v2053)
  t482 = extract<39:32>(v2053)
  t483 = extract<31:24>(v2053)
  t484 = extract<23:16>(v2053)
  t485 = extract<15:8>(v2053)
  t486 = extract<63:56>(v2057)
  t487 = extract<55:48>(v2057)
  t488 = extract<47:40>(v2057)
  t489 = extract<39:32>(v2057)
  t490 = extract<31:24>(v2057)
  t491 = extract<23:16>(v2057)
  t492 = extract<15:8>(v2057)
  t493 = extract<63:56>(v2805)
  t494 = extract<55:48>(v2805)
  t495 = extract<47:40>(v2805)
  t496 = extract<39:32>(v2805)
  t497 = extract<31:24>(v2805)
  t498 = extract<23:16>(v2805)
  t499 = extract<15:8>(v2805)
  t500 = extract<63:56>(v2818)
  t501 = extract<55:48>(v2818)
  t502 = extract<47:40>(v2818)
  t503 = extract<39:32>(v2818)
  t504 = extract<31:24>(v2818)
  t505 = extract<23:16>(v2818)
  t506 = extract<15:8>(v2818)
  t507 = extract<63:56>(v2963)
  t508 = extract<55:48>(v2963)
  t509 = extract<47:40>(v2963)
  t510 = extract<39:32>(v2963)
  t511 = extract<31:24>(v2963)
  t512 = extract<23:16>(v2963)
  t513 = extract<15:8>(v2963)
  t514 = extract<63:56>(v2984)
  t515 = extract<55:48>(v2984)
  t516 = extract<47:40>(v2984)
  t517 = extract<39:32>(v2984)
  t518 = extract<31:24>(v2984)
  t519 = extract<23:16>(v2984)
  t520 = extract<15:8>(v2984)
  t521 = extract<63:56>(v2999)
  t522 = extract<55:48>(v2999)
  t523 = extract<47:40>(v2999)
  t524 = extract<39:32>(v2999)
  t525 = extract<31:24>(v2999)
  t526 = extract<23:16>(v2999)
  t527 = extract<15:8>(v2999)
  t528 = extract<63:56>(v3012)
  t529 = extract<55:48>(v3012)
  t530 = extract<47:40>(v3012)
  t531 = extract<39:32>(v3012)
  t532 = extract<31:24>(v3012)
  t533 = extract<23:16>(v3012)
  t534 = extract<15:8>(v3012)
  t535 = extract<63:56>(v3025)
  t536 = extract<55:48>(v3025)
  t537 = extract<47:40>(v3025)
  t538 = extract<39:32>(v3025)
  t539 = extract<31:24>(v3025)
  t540 = extract<23:16>(v3025)
  t541 = extract<15:8>(v3025)
  t542 = extract<63:56>(v3051)
  t543 = extract<55:48>(v3051)
  t544 = extract<47:40>(v3051)
  t545 = extract<39:32>(v3051)
  t546 = extract<31:24>(v3051)
  t547 = extract<23:16>(v3051)
  t548 = extract<15:8>(v3051)
  t549 = extract<63:56>(v3079)
  t550 = extract<55:48>(v3079)
  t551 = extract<47:40>(v3079)
  t552 = extract<39:32>(v3079)
  t553 = extract<31:24>(v3079)
  t554 = extract<23:16>(v3079)
  t555 = extract<15:8>(v3079)
  t556 = extract<63:56>(v3064)
  t557 = extract<55:48>(v3064)
  t558 = extract<47:40>(v3064)
  t559 = extract<39:32>(v3064)
  t560 = extract<31:24>(v3064)
  t561 = extract<23:16>(v3064)
  t562 = extract<15:8>(v3064)
  t563 = extract<63:56>(v4272)
  t564 = extract<55:48>(v4272)
  t565 = extract<47:40>(v4272)
  t566 = extract<39:32>(v4272)
  t567 = extract<31:24>(v4272)
  t568 = extract<23:16>(v4272)
  t569 = extract<15:8>(v4272)
  t570 = extract<63:56>(v4289)
  t571 = extract<55:48>(v4289)
  t572 = extract<47:40>(v4289)
  t573 = extract<39:32>(v4289)
  t574 = extract<31:24>(v4289)
  t575 = extract<23:16>(v4289)
  t576 = extract<15:8>(v4289)
  t577 = extract<63:56>(v4304)
  t578 = extract<55:48>(v4304)
  t579 = extract<47:40>(v4304)
  t580 = extract<39:32>(v4304)
  t581 = extract<31:24>(v4304)
  t582 = extract<23:16>(v4304)
  t583 = extract<15:8>(v4304)
  t584 = extract<63:56>(v4321)
  t585 = extract<55:48>(v4321)
  t586 = extract<47:40>(v4321)
  t587 = extract<39:32>(v4321)
  t588 = extract<31:24>(v4321)
  t589 = extract<23:16>(v4321)
  t590 = extract<15:8>(v4321)
  t591 = extract<63:56>(v6576)
  t592 = extract<55:48>(v6576)
  t593 = extract<47:40>(v6576)
  t594 = extract<39:32>(v6576)
  t595 = extract<31:24>(v6576)
  t596 = extract<23:16>(v6576)
  t597 = extract<15:8>(v6576)
  t598 = extract<63:56>(v6630)
  t599 = extract<55:48>(v6630)
  t600 = extract<47:40>(v6630)
  t601 = extract<39:32>(v6630)
  t602 = extract<31:24>(v6630)
  t603 = extract<23:16>(v6630)
  t604 = extract<15:8>(v6630)
  t605 = extract<63:56>(v6712)
  t606 = extract<55:48>(v6712)
  t607 = extract<47:40>(v6712)
  t608 = extract<39:32>(v6712)
  t609 = extract<31:24>(v6712)
  t610 = extract<23:16>(v6712)
  t611 = extract<15:8>(v6712)
  t612 = extract<31:0>(v6731)
  t613 = (v6733 & 0x5eca8a6)
  t614 = (v6736 + v6736)
  t615 = extract<31:0>((v6731 + v6753))
  t616 = (v6755 & 0xfffffff)
  t617 = -(v6744)
  t618 = extract<31:0>((v6731 + v6769))
  t619 = (v6777 + 0xdeca8a6)
  t620 = (v6780 & 0xfffffff)
  t621 = (extract<31:0>(v6810) & 0xd94e3f5)
  t622 = (v6760 - 0xdeca8a6)
  t623 = (v6789 - v6760)
  t624 = (extract<31:0>(v6799) + extract<31:0>(v6840))
  t625 = extract<31:0>((v6877 + v6885))
  t626 = (v6887 & 0xfffffff)
  t627 = (v6887 - v6817)
  t628 = (v6900 - extract<31:0>(v6857))
  t629 = (0xfffffff & v6909)
  t630 = (v6876 & 0xfffffff)
  t631 = (v6892 - 0xeca71fa)
  t632 = (v6817 + extract<31:0>(v6857))
  t633 = -(v6996)
  t634 = (v7005 & 0xfffffff)
  t635 = (v6918 - v6892)
  t636 = extract<63:56>(v7053)
  t637 = extract<55:48>(v7053)
  t638 = extract<47:40>(v7053)
  t639 = extract<39:32>(v7053)
  t640 = extract<31:24>(v7053)
  t641 = extract<23:16>(v7053)
  t642 = extract<15:8>(v7053)
  t643 = extract<63:56>(v7068)
  t644 = extract<55:48>(v7068)
  t645 = extract<47:40>(v7068)
  t646 = extract<39:32>(v7068)
  t647 = extract<31:24>(v7068)
  t648 = extract<23:16>(v7068)
  t649 = extract<15:8>(v7068)
  t650 = ((((((v6981 == 1) ? 0x1 : 0x0) | (((v6834 == 1) ? 0x1 : 0x0) & ((v6968 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6942)) - (((((~(v7032) & ~(v7036)) == 1) ? 0x1 : 0x0) | ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) & ((v7019 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6949) & 0x37))) + 0x9b)
  t651 = zext<?>(v7137)
  t652 = extract<63:56>(v7178)
  t653 = extract<55:48>(v7178)
  t654 = extract<47:40>(v7178)
  t655 = extract<39:32>(v7178)
  t656 = extract<31:24>(v7178)
  t657 = extract<23:16>(v7178)
  t658 = extract<15:8>(v7178)
  t659 = extract<63:56>(v7307)
  t660 = extract<55:48>(v7307)
  t661 = extract<47:40>(v7307)
  t662 = extract<39:32>(v7307)
  t663 = extract<31:24>(v7307)
  t664 = extract<23:16>(v7307)
  t665 = extract<15:8>(v7307)
  t666 = extract<63:56>(v7510)
  t667 = extract<55:48>(v7510)
  t668 = extract<47:40>(v7510)
  t669 = extract<39:32>(v7510)
  t670 = extract<31:24>(v7510)
  t671 = extract<23:16>(v7510)
  t672 = extract<15:8>(v7510)
  t673 = extract<63:56>(v7545)
  t674 = extract<55:48>(v7545)
  t675 = extract<47:40>(v7545)
  t676 = extract<39:32>(v7545)
  t677 = extract<31:24>(v7545)
  t678 = extract<23:16>(v7545)
  t679 = extract<15:8>(v7545)
  t680 = extract<63:56>(v7580)
  t681 = extract<55:48>(v7580)
  t682 = extract<47:40>(v7580)
  t683 = extract<39:32>(v7580)
  t684 = extract<31:24>(v7580)
  t685 = extract<23:16>(v7580)
  t686 = extract<15:8>(v7580)
  t687 = extract<63:56>(v7687)
  t688 = extract<55:48>(v7687)
  t689 = extract<47:40>(v7687)
  t690 = extract<39:32>(v7687)
  t691 = extract<31:24>(v7687)
  t692 = extract<23:16>(v7687)
  t693 = extract<15:8>(v7687)
  t694 = extract<63:56>(v7873)
  t695 = extract<55:48>(v7873)
  t696 = extract<47:40>(v7873)
  t697 = extract<39:32>(v7873)
  t698 = extract<31:24>(v7873)
  t699 = extract<23:16>(v7873)
  t700 = extract<15:8>(v7873)
  t701 = extract<63:56>(v8221)
  t702 = extract<55:48>(v8221)
  t703 = extract<47:40>(v8221)
  t704 = extract<39:32>(v8221)
  t705 = extract<31:24>(v8221)
  t706 = extract<23:16>(v8221)
  t707 = extract<15:8>(v8221)
  t708 = extract<63:56>(v8267)
  t709 = extract<55:48>(v8267)
  t710 = extract<47:40>(v8267)
  t711 = extract<39:32>(v8267)
  t712 = extract<31:24>(v8267)
  t713 = extract<23:16>(v8267)
  t714 = extract<15:8>(v8267)
  t715 = extract<63:56>(v8309)
  t716 = extract<55:48>(v8309)
  t717 = extract<47:40>(v8309)
  t718 = extract<39:32>(v8309)
  t719 = extract<31:24>(v8309)
  t720 = extract<23:16>(v8309)
  t721 = extract<15:8>(v8309)
  t722 = extract<63:56>(v8322)
  t723 = extract<55:48>(v8322)
  t724 = extract<47:40>(v8322)
  t725 = extract<39:32>(v8322)
  t726 = extract<31:24>(v8322)
  t727 = extract<23:16>(v8322)
  t728 = extract<15:8>(v8322)
  t729 = extract<63:56>(v8335)
  t730 = extract<55:48>(v8335)
  t731 = extract<47:40>(v8335)
  t732 = extract<39:32>(v8335)
  t733 = extract<31:24>(v8335)
  t734 = extract<23:16>(v8335)
  t735 = extract<15:8>(v8335)
  t736 = extract<63:56>(v8350)
  t737 = extract<55:48>(v8350)
  t738 = extract<47:40>(v8350)
  t739 = extract<39:32>(v8350)
  t740 = extract<31:24>(v8350)
  t741 = extract<23:16>(v8350)
  t742 = extract<15:8>(v8350)
  t743 = extract<63:56>(v8363)
  t744 = extract<55:48>(v8363)
  t745 = extract<47:40>(v8363)
  t746 = extract<39:32>(v8363)
  t747 = extract<31:24>(v8363)
  t748 = extract<23:16>(v8363)
  t749 = extract<15:8>(v8363)
  t750 = extract<63:56>(v8627)
  t751 = extract<55:48>(v8627)
  t752 = extract<47:40>(v8627)
  t753 = extract<39:32>(v8627)
  t754 = extract<31:24>(v8627)
  t755 = extract<23:16>(v8627)
  t756 = extract<15:8>(v8627)
  t757 = (v8722 - v8729)
  t758 = (extract<31:0>(v8741) & extract<31:0>(v8669))
  t759 = extract<63:56>(v8744)
  t760 = extract<55:48>(v8744)
  t761 = extract<47:40>(v8744)
  t762 = extract<39:32>(v8744)
  t763 = extract<31:24>(v8743)
  t764 = extract<23:16>(v8743)
  t765 = extract<15:8>(v8743)
  t766 = (v9465 - v9472)
  t767 = extract<63:56>(v9573)
  t768 = extract<55:48>(v9573)
  t769 = extract<47:40>(v9573)
  t770 = extract<39:32>(v9573)
  t771 = extract<31:24>(v9573)
  t772 = extract<23:16>(v9573)
  t773 = extract<15:8>(v9573)
  t774 = extract<63:56>(v10115)
  t775 = extract<55:48>(v10115)
  t776 = extract<47:40>(v10115)
  t777 = extract<39:32>(v10115)
  t778 = extract<31:24>(v10115)
  t779 = extract<23:16>(v10115)
  t780 = extract<15:8>(v10115)
  t781 = extract<63:56>(v10123)
  t782 = extract<55:48>(v10123)
  t783 = extract<47:40>(v10123)
  t784 = extract<39:32>(v10123)
  t785 = extract<31:24>(v10123)
  t786 = extract<23:16>(v10123)
  t787 = extract<15:8>(v10123)
  t788 = extract<63:56>(v10359)
  t789 = extract<55:48>(v10359)
  t790 = extract<47:40>(v10359)
  t791 = extract<39:32>(v10359)
  t792 = extract<31:24>(v10359)
  t793 = extract<23:16>(v10359)
  t794 = extract<15:8>(v10359)
  t795 = extract<63:56>(v10518)
  t796 = extract<55:48>(v10518)
  t797 = extract<47:40>(v10518)
  t798 = extract<39:32>(v10518)
  t799 = extract<31:24>(v10518)
  t800 = extract<23:16>(v10518)
  t801 = extract<15:8>(v10518)
  t802 = (extract<31:0>(v10426) & 0x465b6cad)
  t803 = extract<63:56>(v10634)
  t804 = extract<55:48>(v10634)
  t805 = extract<47:40>(v10634)
  t806 = extract<39:32>(v10634)
  t807 = extract<31:24>(v10634)
  t808 = extract<23:16>(v10634)
  t809 = extract<15:8>(v10634)
  t810 = extract<63:56>(v10739)
  t811 = extract<55:48>(v10739)
  t812 = extract<47:40>(v10739)
  t813 = extract<39:32>(v10739)
  t814 = extract<31:24>(v10739)
  t815 = extract<23:16>(v10739)
  t816 = extract<15:8>(v10739)
  t817 = extract<63:56>(v10770)
  t818 = extract<55:48>(v10770)
  t819 = extract<47:40>(v10770)
  t820 = extract<39:32>(v10770)
  t821 = extract<31:24>(v10770)
  t822 = extract<23:16>(v10770)
  t823 = extract<15:8>(v10770)
  t824 = extract<63:56>(v10799)
  t825 = extract<55:48>(v10799)
  t826 = extract<47:40>(v10799)
  t827 = extract<39:32>(v10799)
  t828 = extract<31:24>(v10799)
  t829 = extract<23:16>(v10799)
  t830 = extract<15:8>(v10799)
  t831 = extract<63:56>(v10822)
  t832 = extract<55:48>(v10822)
  t833 = extract<47:40>(v10822)
  t834 = extract<39:32>(v10822)
  t835 = extract<31:24>(v10822)
  t836 = extract<23:16>(v10822)
  t837 = extract<15:8>(v10822)
  t838 = extract<63:56>(v10989)
  t839 = extract<55:48>(v10989)
  t840 = extract<47:40>(v10989)
  t841 = extract<39:32>(v10989)
  t842 = extract<31:24>(v10989)
  t843 = extract<23:16>(v10989)
  t844 = extract<15:8>(v10989)
  t845 = extract<63:56>(v11201)
  t846 = extract<55:48>(v11201)
  t847 = extract<47:40>(v11201)
  t848 = extract<39:32>(v11201)
  t849 = extract<31:24>(v11201)
  t850 = extract<23:16>(v11201)
  t851 = extract<15:8>(v11201)
  t852 = extract<63:56>(v11205)
  t853 = extract<55:48>(v11205)
  t854 = extract<47:40>(v11205)
  t855 = extract<39:32>(v11205)
  t856 = extract<31:24>(v11205)
  t857 = extract<23:16>(v11205)
  t858 = extract<15:8>(v11205)
  t859 = extract<63:56>(v11225)
  t860 = extract<55:48>(v11225)
  t861 = extract<47:40>(v11225)
  t862 = extract<39:32>(v11225)
  t863 = extract<31:24>(v11225)
  t864 = extract<23:16>(v11225)
  t865 = extract<15:8>(v11225)
  t866 = extract<63:56>(v11221)
  t867 = extract<55:48>(v11221)
  t868 = extract<47:40>(v11221)
  t869 = extract<39:32>(v11221)
  t870 = extract<31:24>(v11221)
  t871 = extract<23:16>(v11221)
  t872 = extract<15:8>(v11221)
  t873 = extract<63:56>(v11179)
  t874 = extract<55:48>(v11179)
  t875 = extract<47:40>(v11179)
  t876 = extract<39:32>(v11179)
  t877 = extract<31:24>(v11179)
  t878 = extract<23:16>(v11179)
  t879 = extract<15:8>(v11179)
  t880 = extract<63:56>(v11235)
  t881 = extract<55:48>(v11235)
  t882 = extract<47:40>(v11235)
  t883 = extract<39:32>(v11235)
  t884 = extract<31:24>(v11235)
  t885 = extract<23:16>(v11235)
  t886 = extract<15:8>(v11235)
  t887 = extract<63:56>(v11213)
  t888 = extract<55:48>(v11213)
  t889 = extract<47:40>(v11213)
  t890 = extract<39:32>(v11213)
  t891 = extract<31:24>(v11213)
  t892 = extract<23:16>(v11213)
  t893 = extract<15:8>(v11213)
  t894 = extract<63:56>(v11363)
  t895 = extract<55:48>(v11363)
  t896 = extract<47:40>(v11363)
  t897 = extract<39:32>(v11363)
  t898 = extract<31:24>(v11363)
  t899 = extract<23:16>(v11363)
  t900 = extract<15:8>(v11363)
  t901 = extract<7:0>(v11464)
  t902 = (0x2 * extract<7:0>(v11464))
  t903 = (0x3 * extract<7:0>(v11464))
  t904 = (0x4 * extract<7:0>(v11464))
  t905 = (0x5 * extract<7:0>(v11464))
  t906 = (0x6 * extract<7:0>(v11464))
  t907 = (0x7 * extract<7:0>(v11464))
  t908 = (0x8 * extract<7:0>(v11464))
  t909 = (0x9 * extract<7:0>(v11464))
  t910 = (0xa * extract<7:0>(v11464))
  t911 = (0xb * extract<7:0>(v11464))
  t912 = (0xc * extract<7:0>(v11464))
  t913 = (0xd * extract<7:0>(v11464))
  t914 = (0xe * extract<7:0>(v11464))
  t915 = (0xf * extract<7:0>(v11464))
  t916 = (0x10 * extract<7:0>(v11464))
  t917 = (0x11 * extract<7:0>(v11464))
  t918 = (0x12 * extract<7:0>(v11464))
  t919 = (0x13 * extract<7:0>(v11464))
  t920 = (0x14 * extract<7:0>(v11464))
  t921 = (0x15 * extract<7:0>(v11464))
  t922 = (0x16 * extract<7:0>(v11464))
  t923 = (0x17 * extract<7:0>(v11464))
  t924 = (0x18 * extract<7:0>(v11464))
  t925 = (0x19 * extract<7:0>(v11464))
  t926 = (0x1a * extract<7:0>(v11464))
  t927 = (0x1b * extract<7:0>(v11464))
  t928 = (0x1c * extract<7:0>(v11464))
  t929 = (0x1d * extract<7:0>(v11464))
  t930 = (0x1e * extract<7:0>(v11464))
  t931 = (0x1f * extract<7:0>(v11464))
  t932 = (0x20 * extract<7:0>(v11464))
  t933 = (0x21 * extract<7:0>(v11464))
  t934 = (0x22 * extract<7:0>(v11464))
  t935 = (0x23 * extract<7:0>(v11464))
  t936 = (0x24 * extract<7:0>(v11464))
  t937 = (0x25 * extract<7:0>(v11464))
  t938 = (0x26 * extract<7:0>(v11464))
  t939 = (0x27 * extract<7:0>(v11464))
  t940 = (0x28 * extract<7:0>(v11464))
  t941 = (0x29 * extract<7:0>(v11464))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808fb77d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181240057: mov rbp, rsp
    rbp = v2770;

    // 0x181240061: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18124006c: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181240075: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181240081: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x181240089: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1812400ac: mov rcx, r14
    rcx = v2863;

    // 0x1812400e6: mov rbx, rsi
    rbx = v2921;

    // 0x1812400e9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18124010b: imul rcx, rdx
    rcx = v2877;

    // 0x18124010f: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18124011e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181240136: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x181240145: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x181240154: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18124016c: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18124017b: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181240183: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x181240192: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x181240259: mov rdx, r11
    rdx = v3133;

    // 0x1812402f5: sub rax, rcx
    rax = v3457;

    // 0x1812402f8: mov r10, rcx
    r10 = v3444;

    // 0x181240308: mov r14, rcx
    r14 = v3477;

    // 0x18124031b: mov r12, rdx
    r12 = v3313;

    // 0x181240374: add rcx, rdx
    rcx = v3573;

    // 0x18124037b: mov rax, qword ptr [rbp - 8]
    rax = v3277;

    // 0x1812403b4: add r10, r11
    r10 = v3681;

    // 0x1812403ec: sub rax, r8
    rax = v3763;

    // 0x1812403ef: add r8, r11
    r8 = v3681;

    // 0x18124043a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3066;

    // 0x181240462: mov r8, r10
    r8 = v3883;

    // 0x1812404b0: mov rax, qword ptr [rbp - 0x70]
    rax = v3038;

    // 0x1812404b4: mov rcx, qword ptr [rbp - 8]
    rcx = v3606;

    // 0x1812404ce: mov rsi, r11
    rsi = v4106;

    // 0x1812404dd: mov rcx, r10
    rcx = v3883;

    // 0x18124052c: mov rax, qword ptr [rbp - 0xc8]
    rax = v3051;

    // 0x18124053a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3621;

    // 0x181240542: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x181240546: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3636;

    // 0x181240551: mov rax, qword ptr [rbp - 0xd0]
    rax = v3079;

    // 0x181240558: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3651;

    // 0x181240563: seta al
    rax = t1;

    // 0x181240566: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3025;

    // 0x18124056a: mov r9, qword ptr [rbp - 0x20]
    r9 = v3666;

    // 0x181240572: mov rsi, rcx
    rsi = v4274;

    // 0x18124059b: add r15, rax
    r15 = v4391;

    // 0x1812405a8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2833;

    // 0x1812405b9: mov r14, qword ptr [rbp - 0x100]
    r14 = v3870;

    // 0x1812405c4: add rsi, r15
    rsi = v4336;

    // 0x1812405c7: sub rax, r15
    rax = v4418;

    // 0x1812405e4: mov r15, rdx
    r15 = v4409;

    // 0x1812405e7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2925;

    // 0x1812405f4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2923;

    // 0x1812405fc: add rsi, rcx
    rsi = v4432;

    // 0x181240603: sub rdx, rcx
    rdx = v4479;

    // 0x181240613: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3745;

    // 0x18124061e: mov r13, r10
    r13 = v3883;

    // 0x181240621: sub rdx, r10
    rdx = v4532;

    // 0x181240638: mov rax, qword ptr [rbp - 0xc0]
    rax = v2999;

    // 0x18124063f: sub rax, r10
    rax = v4571;

    // 0x181240646: sub rdx, rax
    rdx = v4552;

    // 0x181240649: add rax, r10
    rax = v3883;

    // 0x18124064c: mov r10, qword ptr [rbp - 0x28]
    r10 = v2902;

    // 0x181240654: add rdx, rax
    rdx = v4593;

    // 0x181240665: mov rdx, r13
    rdx = v4540;

    // 0x181240668: xor rdx, rax
    rdx = v4626;

    // 0x18124066f: mov rcx, rdx
    rcx = v4637;

    // 0x181240676: mov rsi, rdx
    rsi = v4637;

    // 0x18124068d: mov r8, r13
    r8 = v4540;

    // 0x181240690: xor r8, rdi
    r8 = v4673;

    // 0x181240697: mov rcx, r8
    rcx = v4684;

    // 0x18124069e: mov rdx, r8
    rdx = v4684;

    // 0x1812406c0: mov r8, r13
    r8 = v4540;

    // 0x1812406c3: xor r8, rdi
    r8 = v4735;

    // 0x1812406ca: mov rcx, r8
    rcx = v4746;

    // 0x1812406d1: mov r9, r8
    r9 = v4746;

    // 0x181240709: mov r8, r13
    r8 = v4540;

    // 0x18124070c: xor r8, rsi
    r8 = v4812;

    // 0x181240713: mov rcx, r8
    rcx = v4823;

    // 0x18124071a: mov r9, r8
    r9 = v4823;

    // 0x181240721: shr r9, cl
    r9 = v4838;

    // 0x181240756: mov r8, r13
    r8 = v4540;

    // 0x181240759: xor r8, rdi
    r8 = v4910;

    // 0x181240760: mov rcx, r8
    rcx = v4921;

    // 0x181240767: mov r9, r8
    r9 = v4921;

    // 0x181240771: mov rax, qword ptr [rbp - 0x60]
    rax = v3683;

    // 0x181240775: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3702;

    // 0x18124079c: mov r10, rdx
    r10 = v5008;

    // 0x1812407a9: mov rax, qword ptr [rbp - 0xb8]
    rax = v3012;

    // 0x1812407b0: mov r8, rax
    r8 = v5014;

    // 0x1812407b3: xor r8, rdx
    r8 = t2;

    // 0x1812407b6: imul r8, rdx
    r8 = t3;

    // 0x1812407ba: mov rcx, r8
    rcx = v5025;

    // 0x1812407bd: shr rcx, 0x3c
    rcx = t4;

    // 0x1812407c1: mov rdi, r8
    rdi = v5025;

    // 0x1812407c4: shr rdi, 0x20
    rdi = t5;

    // 0x1812407c8: shr rdi, cl
    rdi = t6;

    // 0x1812407ce: mov r11, r10
    r11 = v5054;

    // 0x1812407d5: xor rdi, r8
    rdi = t7;

    // 0x1812407d8: imul rdi, rdx
    rdi = t8;

    // 0x1812407e6: mov r8, rax
    r8 = v5014;

    // 0x1812407e9: xor r8, rsi
    r8 = t9;

    // 0x1812407ec: imul r8, rsi
    r8 = t10;

    // 0x1812407f0: mov rcx, r8
    rcx = v5096;

    // 0x1812407f3: shr rcx, 0x3c
    rcx = t11;

    // 0x1812407f7: mov rdx, r8
    rdx = v5096;

    // 0x1812407fa: shr rdx, 0x20
    rdx = t12;

    // 0x1812407fe: shr rdx, cl
    rdx = t13;

    // 0x181240801: xor rdx, r8
    rdx = t14;

    // 0x181240804: imul rdx, rsi
    rdx = t15;

    // 0x181240808: xor rdi, rdx
    rdi = t16;

    // 0x181240815: xor rsi, rdi
    rsi = t17;

    // 0x181240822: mov r9, rax
    r9 = v5014;

    // 0x181240825: xor r9, r8
    r9 = t18;

    // 0x181240828: imul r9, r8
    r9 = t19;

    // 0x18124082c: mov rcx, r9
    rcx = v5163;

    // 0x18124082f: shr rcx, 0x3c
    rcx = t20;

    // 0x181240833: mov rdi, r9
    rdi = v5163;

    // 0x181240836: shr rdi, 0x20
    rdi = t21;

    // 0x18124083a: shr rdi, cl
    rdi = t22;

    // 0x18124083d: xor rdi, r9
    rdi = t23;

    // 0x181240840: imul rdi, r8
    rdi = t24;

    // 0x181240844: xor rdi, rdx
    rdi = t25;

    // 0x181240851: mov r9, rax
    r9 = v5014;

    // 0x181240854: xor r9, r8
    r9 = t26;

    // 0x181240857: imul r9, r8
    r9 = t27;

    // 0x18124085b: mov rcx, r9
    rcx = v5221;

    // 0x18124085e: shr rcx, 0x3c
    rcx = t28;

    // 0x181240862: mov r10, r9
    r10 = v5221;

    // 0x181240865: shr r10, 0x20
    r10 = t29;

    // 0x181240869: shr r10, cl
    r10 = t30;

    // 0x181240876: xor rcx, rdi
    rcx = t31;

    // 0x181240879: or rcx, rsi
    rcx = t32;

    // 0x18124087c: xor r10, r9
    r10 = t33;

    // 0x18124087f: imul r10, r8
    r10 = t34;

    // 0x181240883: xor r10, rdx
    r10 = t35;

    // 0x181240890: xor rdi, r10
    rdi = t36;

    // 0x181240897: mov r12, r15
    r12 = v4467;

    // 0x1812408ae: sub rsi, rbx
    rsi = v5319;

    // 0x1812408b8: or rdi, rcx
    rdi = t37;

    // 0x1812408bb: sete r8b
    r8 = t38;

    // 0x1812408bf: mov r10, r8
    r10 = v5347;

    // 0x1812408cc: mov r8, rax
    r8 = v5014;

    // 0x1812408cf: xor r8, rdi
    r8 = t39;

    // 0x1812408d2: imul r8, rdi
    r8 = t40;

    // 0x1812408d6: mov rcx, r8
    rcx = v5362;

    // 0x1812408d9: shr rcx, 0x3c
    rcx = t41;

    // 0x1812408dd: mov r9, r8
    r9 = v5362;

    // 0x1812408e0: shr r9, 0x20
    r9 = t42;

    // 0x1812408e4: shr r9, cl
    r9 = t43;

    // 0x1812408e7: mov rax, qword ptr [rbp - 0x38]
    rax = v3585;

    // 0x1812408eb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3779;

    // 0x1812408ef: mov r11, qword ptr [rbp - 0x48]
    r11 = v3808;

    // 0x1812408fe: xor r9, r8
    r9 = t44;

    // 0x181240901: imul r9, rdi
    r9 = t45;

    // 0x181240905: xor r9, rdx
    r9 = t46;

    // 0x181240908: add rsi, rbx
    rsi = v5293;

    // 0x18124090b: sub r9, rsi
    r9 = v5437;

    // 0x181240918: add r14, r9
    r14 = t47;

    // 0x18124091f: add r14, rsi
    r14 = v5444;

    // 0x18124092c: mov rsi, r13
    rsi = v4540;

    // 0x18124092f: xor rsi, rdx
    rsi = v5482;

    // 0x181240936: mov rcx, rsi
    rcx = v5493;

    // 0x18124093d: mov rax, rsi
    rax = v5493;

    // 0x181240954: mov r8, r13
    r8 = v4540;

    // 0x181240957: xor r8, rdi
    r8 = v5529;

    // 0x18124095e: mov rcx, r8
    rcx = v5540;

    // 0x181240965: mov rsi, r8
    rsi = v5540;

    // 0x181240987: mov rdi, r13
    rdi = v4540;

    // 0x18124098a: xor rdi, rdx
    rdi = v5591;

    // 0x181240991: mov rcx, rdi
    rcx = v5602;

    // 0x181240998: mov r8, rdi
    r8 = v5602;

    // 0x1812409c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2923;

    // 0x1812409d9: sub r15, r14
    r15 = v5678;

    // 0x1812409f9: mov rdi, r13
    rdi = v4540;

    // 0x1812409fc: xor rdi, rsi
    rdi = v5721;

    // 0x181240a03: mov rcx, rdi
    rcx = v5732;

    // 0x181240a0a: mov r8, rdi
    r8 = v5732;

    // 0x181240a11: shr r8, cl
    r8 = v5747;

    // 0x181240a31: mov r10, rsi
    r10 = v5796;

    // 0x181240a3e: mov rdi, r13
    rdi = v4540;

    // 0x181240a41: xor rdi, rsi
    rdi = v5800;

    // 0x181240a48: mov rcx, rdi
    rcx = v5811;

    // 0x181240a4f: mov r8, rdi
    r8 = v5811;

    // 0x181240a5f: mov r13, r10
    r13 = v5842;

    // 0x181240a70: sub r8, r14
    r8 = v5873;

    // 0x181240a73: sub r8, r15
    r8 = v5880;

    // 0x181240a8d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2963;

    // 0x181240a94: mov r8, rsi
    r8 = v5908;

    // 0x181240a97: xor r8, rdi
    r8 = t48;

    // 0x181240a9a: imul r8, rdi
    r8 = t49;

    // 0x181240a9e: mov rcx, r8
    rcx = v5919;

    // 0x181240aa1: shr rcx, 0x3c
    rcx = t50;

    // 0x181240aa5: mov rax, r8
    rax = v5919;

    // 0x181240aa8: shr rax, 0x20
    rax = t51;

    // 0x181240aac: shr rax, cl
    rax = t52;

    // 0x181240ab9: mov r10, rsi
    r10 = v5908;

    // 0x181240abc: xor r10, r9
    r10 = t53;

    // 0x181240abf: imul r10, r9
    r10 = t54;

    // 0x181240ac3: mov rcx, r10
    rcx = v5959;

    // 0x181240ac6: shr rcx, 0x3c
    rcx = t55;

    // 0x181240aca: mov rbx, r10
    rbx = v5959;

    // 0x181240acd: shr rbx, 0x20
    rbx = t56;

    // 0x181240ad1: shr rbx, cl
    rbx = t57;

    // 0x181240ad4: xor rax, r8
    rax = t58;

    // 0x181240ad7: imul rax, rdi
    rax = t59;

    // 0x181240adb: xor rbx, r10
    rbx = t60;

    // 0x181240ade: imul rbx, r9
    rbx = t61;

    // 0x181240ae2: xor rbx, rax
    rbx = t62;

    // 0x181240aef: xor rdi, rbx
    rdi = t63;

    // 0x181240afc: mov r9, rsi
    r9 = v5908;

    // 0x181240aff: xor r9, r8
    r9 = t64;

    // 0x181240b02: imul r9, r8
    r9 = t65;

    // 0x181240b06: mov rcx, r9
    rcx = v6037;

    // 0x181240b09: shr rcx, 0x3c
    rcx = t66;

    // 0x181240b0d: mov r10, r9
    r10 = v6037;

    // 0x181240b10: shr r10, 0x20
    r10 = t67;

    // 0x181240b14: shr r10, cl
    r10 = t68;

    // 0x181240b17: xor r10, r9
    r10 = t69;

    // 0x181240b1a: imul r10, r8
    r10 = t70;

    // 0x181240b1e: xor r10, rax
    r10 = t71;

    // 0x181240b2b: xor r9, r10
    r9 = t72;

    // 0x181240b38: mov r10, rsi
    r10 = v5908;

    // 0x181240b3b: xor r10, r8
    r10 = t73;

    // 0x181240b3e: imul r10, r8
    r10 = t74;

    // 0x181240b42: mov rcx, r10
    rcx = v6104;

    // 0x181240b45: shr rcx, 0x3c
    rcx = t75;

    // 0x181240b49: mov rbx, r10
    rbx = v6104;

    // 0x181240b4c: shr rbx, 0x20
    rbx = t76;

    // 0x181240b50: shr rbx, cl
    rbx = t77;

    // 0x181240b53: or r9, rdi
    r9 = t78;

    // 0x181240b56: xor rbx, r10
    rbx = t79;

    // 0x181240b59: imul rbx, r8
    rbx = t80;

    // 0x181240b5d: xor rbx, rax
    rbx = t81;

    // 0x181240b6a: xor rcx, rbx
    rcx = t82;

    // 0x181240b71: mov r10, qword ptr [rbp - 0x28]
    r10 = v2902;

    // 0x181240b7b: mov r13, r12
    r13 = v5297;

    // 0x181240b82: add rdi, r14
    rdi = v5474;

    // 0x181240b8f: sub r8, rdi
    r8 = v6194;

    // 0x181240b9e: or rcx, r9
    rcx = t83;

    // 0x181240ba6: sete cl
    rcx = t84;

    // 0x181240bac: mov rdx, rcx
    rdx = v6232;

    // 0x181240bb9: xor rsi, r9
    rsi = t85;

    // 0x181240bbc: imul rsi, r9
    rsi = t86;

    // 0x181240bc0: mov rcx, rsi
    rcx = v6250;

    // 0x181240bc3: shr rcx, 0x3c
    rcx = t87;

    // 0x181240bc7: mov rbx, rsi
    rbx = v6250;

    // 0x181240bca: shr rbx, 0x20
    rbx = t88;

    // 0x181240bce: shr rbx, cl
    rbx = t89;

    // 0x181240bd1: xor rbx, rsi
    rbx = t90;

    // 0x181240bd4: imul rbx, r9
    rbx = t91;

    // 0x181240bd8: xor rbx, rax
    rbx = t92;

    // 0x181240bdb: sub rbx, r14
    rbx = v6290;

    // 0x181240bde: sub rbx, r15
    rbx = v6297;

    // 0x181240be1: sub rbx, r11
    rbx = v6305;

    // 0x181240be4: sub rbx, r8
    rbx = v6313;

    // 0x181240bf1: add rax, rbx
    rax = t93;

    // 0x181240bf4: add rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x181240bfb: add rdi, r8
    rdi = v6339;

    // 0x181240c0f: mov r9, rdx
    r9 = v6239;

    // 0x181240c16: add rcx, rax
    rcx = v6357;

    // 0x181240c1d: mov rax, qword ptr [rbp - 0x68]
    rax = v4085;

    // 0x181240c25: mov r8, qword ptr [rbp - 0x30]
    r8 = v4033;

    // 0x181240c29: or r8, rax
    r8 = v6410;

    // 0x181240c39: mov rax, qword ptr [rbp - 0x20]
    rax = v4347;

    // 0x181240c41: or r8, rax
    r8 = v6421;

    // 0x181240c51: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2818;

    // 0x181240c58: sub rcx, rax
    rcx = t94;

    // 0x181240c65: add rdx, rcx
    rdx = t95;

    // 0x181240c75: mov rbx, rcx
    rbx = v6475;

    // 0x181240c7b: mov r11, r13
    r11 = v6182;

    // 0x181240c80: mov r10, qword ptr [rbp - 8]
    r10 = v5688;

    // 0x181240c84: mov rdi, r10
    rdi = v6491;

    // 0x181240c87: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3840;

    // 0x181240c8b: or rdi, rcx
    rdi = v6495;

    // 0x181240c94: or rax, qword ptr [rbp - 0x38]
    rax = v5408;

    // 0x181240c98: or rdi, rax
    rdi = v6497;

    // 0x181240c9b: or r12, r9
    r12 = v6369;

    // 0x181240ca2: mov r13, qword ptr [rbp - 0x10]
    r13 = v5842;

    // 0x181240ca6: or r12, r13
    r12 = v6545;

    // 0x181240ca9: or r12, rdi
    r12 = v6520;

    // 0x181240cac: imul rdx, r12
    rdx = v6465;

    // 0x181240cb4: add rbx, rdx
    rbx = t96;

    // 0x181240cbb: or rax, rcx
    rax = v6495;

    // 0x181240cbe: mov r9, qword ptr [rbp - 0x90]
    r9 = v2963;

    // 0x181240cc5: sub r9, r8
    r9 = t97;

    // 0x181240cc8: imul r9, rax
    r9 = v6604;

    // 0x181240ccc: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x181240cd0: sub rax, r8
    rax = t98;

    // 0x181240cd3: imul rax, r12
    rax = v6618;

    // 0x181240cd7: add rax, r8
    rax = t99;

    // 0x181240cde: add r9, r8
    r9 = t100;

    // 0x181240ceb: sub rbx, r9
    rbx = t101;

    // 0x181240cff: sub rax, r9
    rax = t102;

    // 0x181240d02: sub rax, rbx
    rax = v6680;

    // 0x181240d0f: add r15, rax
    r15 = t103;

    // 0x181240d16: lea rax, [r9 + rbx]
    rax = v6649;

    // 0x181240d1a: add rax, r15
    rax = v6710;

    // 0x181240d21: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2984;

    // 0x181240d28: mov eax, esi
    rax = t104;

    // 0x181240d2a: and eax, 0x5eca8a6
    rax = t105;

    // 0x181240d2f: add eax, eax
    rax = t106;

    // 0x181240d36: lea r8d, [rsi + rdx]
    r8 = t107;

    // 0x181240d40: and r8d, r13d
    r8 = t108;

    // 0x181240d43: neg eax
    rax = t109;

    // 0x181240d45: lea r11d, [rsi + rax]
    r11 = t110;

    // 0x181240d49: add r11d, 0xdeca8a6
    r11 = t111;

    // 0x181240d50: and r11d, r13d
    r11 = t112;

    // 0x181240d53: mov rcx, rsi
    rcx = v6731;

    // 0x181240d56: shr rcx, 0x1c
    rcx = t113;

    // 0x181240d5a: mov rax, rsi
    rax = v6731;

    // 0x181240d5d: mov r10, rsi
    r10 = v6731;

    // 0x181240d60: shr rax, 0x1b
    rax = t114;

    // 0x181240d64: and eax, 0xd94e3f5
    rax = t115;

    // 0x181240d6e: setb sil
    rsi = t116;

    // 0x181240d78: seta r14b
    r14 = t117;

    // 0x181240d7c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4493;

    // 0x181240d80: mov r8, qword ptr [rbp - 0x70]
    r8 = v4607;

    // 0x181240d84: mov r12, qword ptr [rbp - 0x58]
    r12 = v4879;

    // 0x181240d8c: add ecx, esi
    rcx = t118;

    // 0x181240d94: lea edx, [rcx + r8]
    rdx = t119;

    // 0x181240d98: mov r12d, edx
    r12 = t119;

    // 0x181240d9b: and r12d, r13d
    r12 = t120;

    // 0x181240d9e: sub edx, eax
    rdx = t121;

    // 0x181240da0: sub edx, r14d
    rdx = t122;

    // 0x181240da3: and r13d, edx
    r13 = t123;

    // 0x181240da6: shl rdx, 0x1c
    rdx = t124;

    // 0x181240daa: or r11, rdx
    r11 = t125;

    // 0x181240dad: mov rdx, r10
    rdx = v6808;

    // 0x181240db0: shr r10, 0x38
    r10 = t126;

    // 0x181240db4: shr rdx, 0x37
    rdx = t127;

    // 0x181240db8: and dl, 0x37
    rdx = t128;

    // 0x181240dc1: sete cl
    rcx = t129;

    // 0x181240dc4: and sil, cl
    rsi = t130;

    // 0x181240dca: setb cl
    rcx = t131;

    // 0x181240dcd: or cl, sil
    rcx = t132;

    // 0x181240dd0: add eax, r14d
    rax = t133;

    // 0x181240dd3: neg eax
    rax = t134;

    // 0x181240dda: sete al
    rax = t135;

    // 0x181240ddd: and r14b, al
    r14 = t136;

    // 0x181240de3: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x181240dea: mov rax, qword ptr [rbp - 0x28]
    rax = v6382;

    // 0x181240df2: mov rax, qword ptr [rbp - 0x18]
    rax = v6630;

    // 0x181240dfb: seta al
    rax = t137;

    // 0x181240dfe: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6576;

    // 0x181240e07: or al, r14b
    rax = t138;

    // 0x181240e0a: add al, dl
    rax = t139;

    // 0x181240e0c: add cl, r10b
    rcx = t140;

    // 0x181240e19: and rdx, r11
    rdx = t141;

    // 0x181240e1c: sub rdx, r9
    rdx = t142;

    // 0x181240e1f: sub cl, al
    rcx = t143;

    // 0x181240e21: add cl, 0x9b
    rcx = t144;

    // 0x181240e24: movzx eax, cl
    rax = t145;

    // 0x181240e27: shl rax, 0x38
    rax = t146;

    // 0x181240e2b: add rdx, rax
    rdx = t147;

    // 0x181240e2e: sub rdx, rbx
    rdx = v7148;

    // 0x181240e31: sub rdx, r15
    rdx = v7156;

    // 0x181240e34: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6527;

    // 0x181240e3c: add rdx, qword ptr [rbp - 0x80]
    rdx = v6712;

    // 0x181240e4f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2833;

    // 0x181240e66: or rdi, qword ptr [rbp - 0x10]
    rdi = v6520;

    // 0x181240e6a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2984;

    // 0x181240e71: add rcx, r8
    rcx = t148;

    // 0x181240e74: imul rdi, rcx
    rdi = v7227;

    // 0x181240e88: sub rcx, rdi
    rcx = t149;

    // 0x181240e95: add rdx, rcx
    rdx = t150;

    // 0x181240ead: add rdi, rcx
    rdi = t151;

    // 0x181240eb0: add rdi, rdx
    rdi = v7299;

    // 0x181240ec5: mov r14, qword ptr [rbp - 0x40]
    r14 = v5054;

    // 0x181240ed7: add r9, rsi
    r9 = v7334;

    // 0x181240eda: mov rax, qword ptr [rbp - 0x60]
    rax = v5301;

    // 0x181240ee2: sub rsi, r9
    rsi = v7330;

    // 0x181240eef: add r10, rsi
    r10 = v7358;

    // 0x181240ef2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5408;

    // 0x181240efa: or rdx, rax
    rdx = v7344;

    // 0x181240f0b: mov rax, qword ptr [rbp - 0xc0]
    rax = v2999;

    // 0x181240f12: imul rbx, rax
    rbx = t152;

    // 0x181240f16: sub rsi, r10
    rsi = v7350;

    // 0x181240f23: add rcx, rsi
    rcx = v7399;

    // 0x181240f26: mov r13, qword ptr [rbp - 8]
    r13 = v5688;

    // 0x181240f2e: sub rsi, rcx
    rsi = v7391;

    // 0x181240f3b: add r15, rsi
    r15 = v7423;

    // 0x181240f3e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5842;

    // 0x181240f46: or rdi, r13
    rdi = v7409;

    // 0x181240f49: or rdx, rdi
    rdx = v7439;

    // 0x181240f4c: or rdx, r14
    rdx = v7328;

    // 0x181240f65: add r13, rbx
    r13 = v7387;

    // 0x181240f68: imul rax, r14
    rax = t153;

    // 0x181240f6c: add rax, qword ptr [rbp - 0x90]
    rax = t154;

    // 0x181240f77: add rdx, rax
    rdx = v7484;

    // 0x181240f7a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6527;

    // 0x181240f82: add rdx, r13
    rdx = v7472;

    // 0x181240f8d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2818;

    // 0x181240f94: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3012;

    // 0x181240f9b: sub rdx, r11
    rdx = t155;

    // 0x181240fa2: add rdx, r11
    rdx = v7531;

    // 0x181240fad: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2984;

    // 0x181240fb4: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3051;

    // 0x181240fbb: sub rdx, r11
    rdx = t156;

    // 0x181240fc2: add rdx, r11
    rdx = v7566;

    // 0x181240fde: mov rax, qword ptr [rbp - 0xb0]
    rax = v3066;

    // 0x181240fe5: sub rdx, rax
    rdx = v7601;

    // 0x181240ff9: add rax, r11
    rax = v7628;

    // 0x181240ffc: mov rdx, rax
    rdx = v7632;

    // 0x181240fff: mov rax, qword ptr [rbp - 0x98]
    rax = v4552;

    // 0x181241006: sub rax, r11
    rax = v7642;

    // 0x18124100d: add rax, rdx
    rax = v7640;

    // 0x181241018: add r8, qword ptr [rbp - 0xd0]
    r8 = t157;

    // 0x18124101f: imul r8, qword ptr [rbp - 0x68]
    r8 = v7675;

    // 0x181241024: add r8, qword ptr [rbp - 0x18]
    r8 = t158;

    // 0x181241050: add rdi, rdx
    rdi = v7714;

    // 0x18124106a: sub rsi, r15
    rsi = v7415;

    // 0x181241077: add rdi, rsi
    rdi = v7755;

    // 0x18124107f: sub rsi, rdi
    rsi = v7747;

    // 0x18124108c: add r8, rsi
    r8 = v7777;

    // 0x181241094: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2925;

    // 0x18124109b: add rdx, r9
    rdx = v7791;

    // 0x18124109e: add rdx, r10
    rdx = v7799;

    // 0x1812410a1: add rdx, rcx
    rdx = v7807;

    // 0x1812410a4: add rdx, r15
    rdx = v7815;

    // 0x1812410a7: add rdx, rdi
    rdx = v7823;

    // 0x1812410aa: add rdx, r8
    rdx = v7831;

    // 0x1812410c5: pop rbp
    rbp = v2057;

    // 0x18111e8df: mov rbp, rsp
    rbp = v7878;

    // 0x18111e8e9: mov r13, r12
    r13 = v7038;

    // 0x18111e8ec: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x18111e8f8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18111e900: mov rax, qword ptr [r12 + 0x170]
    rax = v7656;

    // 0x18111e908: mov r12, qword ptr [r12 + 0x198]
    r12 = v7722;

    // 0x18111e97b: mov r8, r9
    r8 = v7915;

    // 0x18111e981: mov rbx, r8
    rbx = v8031;

    // 0x18111e995: mov r11, r9
    r11 = v7915;

    // 0x18111e99f: sub r8, rdx
    r8 = v8075;

    // 0x18111e9b6: add rcx, rdx
    rcx = v8105;

    // 0x18111e9b9: add rcx, r9
    rcx = v8113;

    // 0x18111e9f0: mov rdx, rax
    rdx = v8177;

    // 0x18111ea18: xor r9, qword ptr [r13 + 0x120]
    r9 = t159;

    // 0x18111ea3d: add rbx, qword ptr [r13 + 0x80]
    rbx = t160;

    // 0x18111ea48: add r8, rdx
    r8 = v8185;

    // 0x18111ea4b: mov rax, qword ptr [r13]
    rax = v7040;

    // 0x18111ea53: mov rax, qword ptr [r13 + 8]
    rax = v7053;

    // 0x18111ea57: mov rdx, qword ptr [r13 + 0x38]
    rdx = v7068;

    // 0x18111ea5f: mov rdx, qword ptr [r13 + 0x78]
    rdx = v7178;

    // 0x18111ea6a: mov rdx, qword ptr [r13 + 0xa0]
    rdx = v7510;

    // 0x18111ea78: mov rdx, qword ptr [r13 + 0xb8]
    rdx = v7545;

    // 0x18111ea7f: mov r9, qword ptr [r13 + 0xc8]
    r9 = v2051;

    // 0x18111ea8d: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2247;

    // 0x18111eab3: mov r10, rax
    r10 = v8307;

    // 0x18111eab6: xor r10, r8
    r10 = t161;

    // 0x18111eab9: imul r10, r8
    r10 = t162;

    // 0x18111eabd: mov rcx, r10
    rcx = v8400;

    // 0x18111eac0: shr rcx, 0x3c
    rcx = t163;

    // 0x18111eac4: mov r9, r10
    r9 = v8400;

    // 0x18111eac7: shr r9, 0x20
    r9 = t164;

    // 0x18111eacb: shr r9, cl
    r9 = t165;

    // 0x18111eace: xor r9, r10
    r9 = t166;

    // 0x18111eadb: mov r11, rax
    r11 = v8307;

    // 0x18111eade: xor r11, r10
    r11 = t167;

    // 0x18111eae1: imul r11, r10
    r11 = t168;

    // 0x18111eae5: mov rcx, r11
    rcx = v8447;

    // 0x18111eae8: shr rcx, 0x3c
    rcx = t169;

    // 0x18111eaec: mov rbx, r11
    rbx = v8447;

    // 0x18111eaef: shr rbx, 0x20
    rbx = t170;

    // 0x18111eaf3: shr rbx, cl
    rbx = t171;

    // 0x18111eaf6: imul r9, r8
    r9 = t172;

    // 0x18111eafa: xor rbx, r11
    rbx = t173;

    // 0x18111eafd: imul rbx, r10
    rbx = t174;

    // 0x18111eb01: mov r14, rbx
    r14 = v8487;

    // 0x18111eb0e: mov r10, rax
    r10 = v8307;

    // 0x18111eb11: xor r10, r8
    r10 = t175;

    // 0x18111eb14: imul r10, r8
    r10 = t176;

    // 0x18111eb18: mov rcx, r10
    rcx = v8504;

    // 0x18111eb1b: shr rcx, 0x3c
    rcx = t177;

    // 0x18111eb1f: mov r11, r10
    r11 = v8504;

    // 0x18111eb22: shr r11, 0x20
    r11 = t178;

    // 0x18111eb26: shr r11, cl
    r11 = t179;

    // 0x18111eb29: xor r11, r10
    r11 = t180;

    // 0x18111eb2c: imul r11, r8
    r11 = t181;

    // 0x18111eb30: xor r11, r9
    r11 = t182;

    // 0x18111eb3d: xor r10, r11
    r10 = t183;

    // 0x18111eb4a: mov r11, rax
    r11 = v8307;

    // 0x18111eb4d: xor r11, r8
    r11 = t184;

    // 0x18111eb50: imul r11, r8
    r11 = t185;

    // 0x18111eb54: mov rcx, r11
    rcx = v8571;

    // 0x18111eb57: shr rcx, 0x3c
    rcx = t186;

    // 0x18111eb5b: mov rbx, r11
    rbx = v8571;

    // 0x18111eb5e: shr rbx, 0x20
    rbx = t187;

    // 0x18111eb62: shr rbx, cl
    rbx = t188;

    // 0x18111eb65: xor rbx, r11
    rbx = t189;

    // 0x18111eb68: imul rbx, r8
    rbx = t190;

    // 0x18111eb6c: xor rbx, r9
    rbx = t191;

    // 0x18111eb79: xor rcx, rbx
    rcx = t192;

    // 0x18111eb7c: xor r14, r9
    r14 = t193;

    // 0x18111eb90: add r8, r14
    r8 = t194;

    // 0x18111eb95: or rcx, r10
    rcx = t195;

    // 0x18111eb98: sete bl
    rbx = t196;

    // 0x18111eba5: mov r11, rax
    r11 = v8307;

    // 0x18111eba8: xor r11, r10
    r11 = t197;

    // 0x18111ebab: imul r11, r10
    r11 = t198;

    // 0x18111ebaf: mov rcx, r11
    rcx = v8682;

    // 0x18111ebb2: shr rcx, 0x3c
    rcx = t199;

    // 0x18111ebb6: mov r14, r11
    r14 = v8682;

    // 0x18111ebb9: shr r14, 0x20
    r14 = t200;

    // 0x18111ebbd: shr r14, cl
    r14 = t201;

    // 0x18111ebc0: xor r14, r11
    r14 = t202;

    // 0x18111ebc3: imul r14, r10
    r14 = t203;

    // 0x18111ebc7: xor r14, r9
    r14 = t204;

    // 0x18111ebdc: sete cl
    rcx = t205;

    // 0x18111ebdf: and ecx, ebx
    rcx = t206;

    // 0x18111ebe1: mov r15, rcx
    r15 = v8744;

    // 0x18111ebf2: mov r11, rax
    r11 = v8307;

    // 0x18111ebf5: xor r11, r10
    r11 = t207;

    // 0x18111ebf8: imul r11, r10
    r11 = t208;

    // 0x18111ebfc: mov rcx, r11
    rcx = v8775;

    // 0x18111ebff: shr rcx, 0x3c
    rcx = t209;

    // 0x18111ec03: mov r9, r11
    r9 = v8775;

    // 0x18111ec06: shr r9, 0x20
    r9 = t210;

    // 0x18111ec0a: shr r9, cl
    r9 = t211;

    // 0x18111ec0d: xor r9, r11
    r9 = t212;

    // 0x18111ec1a: mov r14, rax
    r14 = v8307;

    // 0x18111ec1d: xor r14, rbx
    r14 = t213;

    // 0x18111ec20: imul r14, rbx
    r14 = t214;

    // 0x18111ec24: mov rcx, r14
    rcx = v8822;

    // 0x18111ec27: shr rcx, 0x3c
    rcx = t215;

    // 0x18111ec2b: mov r11, r14
    r11 = v8822;

    // 0x18111ec2e: shr r11, 0x20
    r11 = t216;

    // 0x18111ec32: shr r11, cl
    r11 = t217;

    // 0x18111ec35: imul r9, r10
    r9 = t218;

    // 0x18111ec39: xor r11, r14
    r11 = t219;

    // 0x18111ec3c: imul r11, rbx
    r11 = t220;

    // 0x18111ec40: xor r11, r9
    r11 = t221;

    // 0x18111ec4d: mov rbx, rax
    rbx = v8307;

    // 0x18111ec50: xor rbx, r10
    rbx = t222;

    // 0x18111ec53: imul rbx, r10
    rbx = t223;

    // 0x18111ec57: mov rcx, rbx
    rcx = v8884;

    // 0x18111ec5a: shr rcx, 0x3c
    rcx = t224;

    // 0x18111ec5e: mov r14, rbx
    r14 = v8884;

    // 0x18111ec61: shr r14, 0x20
    r14 = t225;

    // 0x18111ec65: shr r14, cl
    r14 = t226;

    // 0x18111ec72: xor rcx, r11
    rcx = t227;

    // 0x18111ec75: xor r14, rbx
    r14 = t228;

    // 0x18111ec78: imul r14, r10
    r14 = t229;

    // 0x18111ec7c: xor r14, r9
    r14 = t230;

    // 0x18111ec89: xor r11, r14
    r11 = t231;

    // 0x18111ec8c: or r11, rcx
    r11 = t232;

    // 0x18111ec99: mov rbx, rax
    rbx = v8307;

    // 0x18111ec9c: xor rbx, r10
    rbx = t233;

    // 0x18111ec9f: imul rbx, r10
    rbx = t234;

    // 0x18111eca3: mov rcx, rbx
    rcx = v8967;

    // 0x18111eca6: shr rcx, 0x3c
    rcx = t235;

    // 0x18111ecaa: mov r14, rbx
    r14 = v8967;

    // 0x18111ecad: shr r14, 0x20
    r14 = t236;

    // 0x18111ecb1: shr r14, cl
    r14 = t237;

    // 0x18111ecb4: xor r14, rbx
    r14 = t238;

    // 0x18111ecb7: imul r14, r10
    r14 = t239;

    // 0x18111ecbb: xor r14, r9
    r14 = t240;

    // 0x18111ecc8: xor rcx, r14
    rcx = t241;

    // 0x18111eccb: imul r8, r15
    r8 = t242;

    // 0x18111ece2: sub r10, r8
    r10 = t243;

    // 0x18111ece9: or rcx, r11
    rcx = t244;

    // 0x18111ecf1: sete cl
    rcx = t245;

    // 0x18111ecf6: mov r14, rcx
    r14 = v9072;

    // 0x18111ed07: mov r11, rax
    r11 = v8307;

    // 0x18111ed0a: xor r11, rdi
    r11 = t246;

    // 0x18111ed0d: imul r11, rdi
    r11 = t247;

    // 0x18111ed11: mov rcx, r11
    rcx = v9103;

    // 0x18111ed14: shr rcx, 0x3c
    rcx = t248;

    // 0x18111ed18: mov rbx, r11
    rbx = v9103;

    // 0x18111ed1b: shr rbx, 0x20
    rbx = t249;

    // 0x18111ed1f: shr rbx, cl
    rbx = t250;

    // 0x18111ed22: xor rbx, r11
    rbx = t251;

    // 0x18111ed25: imul rbx, rdi
    rbx = t252;

    // 0x18111ed29: xor rbx, r9
    rbx = t253;

    // 0x18111ed2c: add r10, r8
    r10 = v9023;

    // 0x18111ed2f: sub rbx, r10
    rbx = t254;

    // 0x18111ed3c: add rdi, rbx
    rdi = t255;

    // 0x18111ed43: add rdi, r10
    rdi = v9150;

    // 0x18111ed50: mov r10, rdx
    r10 = v8348;

    // 0x18111ed53: xor r10, r8
    r10 = t256;

    // 0x18111ed56: imul r10, r8
    r10 = t257;

    // 0x18111ed5a: mov rcx, r10
    rcx = v9199;

    // 0x18111ed5d: shr rcx, 0x3c
    rcx = t258;

    // 0x18111ed61: mov r9, r10
    r9 = v9199;

    // 0x18111ed64: shr r9, 0x20
    r9 = t259;

    // 0x18111ed68: shr r9, cl
    r9 = t260;

    // 0x18111ed75: mov rbx, rdx
    rbx = v8348;

    // 0x18111ed78: xor rbx, r11
    rbx = t261;

    // 0x18111ed7b: imul rbx, r11
    rbx = t262;

    // 0x18111ed7f: mov rcx, rbx
    rcx = v9239;

    // 0x18111ed82: shr rcx, 0x3c
    rcx = t263;

    // 0x18111ed86: mov r14, rbx
    r14 = v9239;

    // 0x18111ed89: shr r14, 0x20
    r14 = t264;

    // 0x18111ed8d: shr r14, cl
    r14 = t265;

    // 0x18111ed90: xor r9, r10
    r9 = t266;

    // 0x18111ed93: imul r9, r8
    r9 = t267;

    // 0x18111ed97: xor r14, rbx
    r14 = t268;

    // 0x18111ed9a: imul r14, r11
    r14 = t269;

    // 0x18111ed9e: xor r14, r9
    r14 = t270;

    // 0x18111edab: xor r10, r14
    r10 = t271;

    // 0x18111edb8: mov r11, rdx
    r11 = v8348;

    // 0x18111edbb: xor r11, r8
    r11 = t272;

    // 0x18111edbe: imul r11, r8
    r11 = t273;

    // 0x18111edc2: mov rcx, r11
    rcx = v9317;

    // 0x18111edc5: shr rcx, 0x3c
    rcx = t274;

    // 0x18111edc9: mov rbx, r11
    rbx = v9317;

    // 0x18111edcc: shr rbx, 0x20
    rbx = t275;

    // 0x18111edd0: shr rbx, cl
    rbx = t276;

    // 0x18111edd3: xor rbx, r11
    rbx = t277;

    // 0x18111edd6: imul rbx, r8
    rbx = t278;

    // 0x18111edda: xor rbx, r9
    rbx = t279;

    // 0x18111ede7: xor rcx, rbx
    rcx = t280;

    // 0x18111edfa: sub r15, rdi
    r15 = t281;

    // 0x18111ee05: or rcx, r10
    rcx = t282;

    // 0x18111ee08: sete bl
    rbx = t283;

    // 0x18111ee15: mov r11, rdx
    r11 = v8348;

    // 0x18111ee18: xor r11, r10
    r11 = t284;

    // 0x18111ee1b: imul r11, r10
    r11 = t285;

    // 0x18111ee1f: mov rcx, r11
    rcx = v9418;

    // 0x18111ee22: shr rcx, 0x3c
    rcx = t286;

    // 0x18111ee26: mov r14, r11
    r14 = v9418;

    // 0x18111ee29: shr r14, 0x20
    r14 = t287;

    // 0x18111ee2d: shr r14, cl
    r14 = t288;

    // 0x18111ee33: xor r14, r11
    r14 = t289;

    // 0x18111ee36: imul r14, r10
    r14 = t290;

    // 0x18111ee3a: xor r14, r9
    r14 = t291;

    // 0x18111ee50: sete sil
    rsi = t292;

    // 0x18111ee54: mov r10, rsi
    r10 = v9500;

    // 0x18111ee61: xor rdx, rsi
    rdx = t293;

    // 0x18111ee64: imul rdx, rsi
    rdx = t294;

    // 0x18111ee68: mov rcx, rdx
    rcx = v9513;

    // 0x18111ee6b: shr rcx, 0x3c
    rcx = t295;

    // 0x18111ee6f: mov r11, rdx
    r11 = v9513;

    // 0x18111ee72: shr r11, 0x20
    r11 = t296;

    // 0x18111ee76: shr r11, cl
    r11 = t297;

    // 0x18111ee83: xor r11, rdx
    r11 = t298;

    // 0x18111ee86: imul r11, rsi
    r11 = t299;

    // 0x18111ee8a: xor r11, r9
    r11 = t300;

    // 0x18111ee91: mov rcx, r11
    rcx = v9573;

    // 0x18111ee94: sub rcx, rdi
    rcx = t301;

    // 0x18111ee97: sub rcx, r15
    rcx = v9593;

    // 0x18111eea4: add rdx, rcx
    rdx = t302;

    // 0x18111eeb7: mov r13, r12
    r13 = v7919;

    // 0x18111eec1: mov r14, rsi
    r14 = v9642;

    // 0x18111eece: mov r9, rax
    r9 = v8307;

    // 0x18111eed1: xor r9, r10
    r9 = t303;

    // 0x18111eed4: imul r9, r10
    r9 = t304;

    // 0x18111eed8: mov rcx, r9
    rcx = v9657;

    // 0x18111eedb: shr rcx, 0x3c
    rcx = t305;

    // 0x18111eedf: mov rsi, r9
    rsi = v9657;

    // 0x18111eee2: shr rsi, 0x20
    rsi = t306;

    // 0x18111eee6: shr rsi, cl
    rsi = t307;

    // 0x18111eee9: xor rsi, r9
    rsi = t308;

    // 0x18111eef6: mov rbx, rax
    rbx = v8307;

    // 0x18111eef9: xor rbx, r11
    rbx = t309;

    // 0x18111eefc: imul rbx, r11
    rbx = t310;

    // 0x18111ef00: mov rcx, rbx
    rcx = v9704;

    // 0x18111ef03: shr rcx, 0x3c
    rcx = t311;

    // 0x18111ef07: mov r9, rbx
    r9 = v9704;

    // 0x18111ef0a: shr r9, 0x20
    r9 = t312;

    // 0x18111ef0e: shr r9, cl
    r9 = t313;

    // 0x18111ef11: imul rsi, r10
    rsi = t314;

    // 0x18111ef15: xor r9, rbx
    r9 = t315;

    // 0x18111ef18: imul r9, r11
    r9 = t316;

    // 0x18111ef1c: xor rsi, r9
    rsi = t317;

    // 0x18111ef29: mov r11, rax
    r11 = v8307;

    // 0x18111ef2c: xor r11, r10
    r11 = t318;

    // 0x18111ef2f: imul r11, r10
    r11 = t319;

    // 0x18111ef33: mov rcx, r11
    rcx = v9766;

    // 0x18111ef36: shr rcx, 0x3c
    rcx = t320;

    // 0x18111ef3a: mov rbx, r11
    rbx = v9766;

    // 0x18111ef3d: shr rbx, 0x20
    rbx = t321;

    // 0x18111ef41: shr rbx, cl
    rbx = t322;

    // 0x18111ef4e: xor rcx, rsi
    rcx = t323;

    // 0x18111ef51: xor rbx, r11
    rbx = t324;

    // 0x18111ef54: imul rbx, r10
    rbx = t325;

    // 0x18111ef58: xor rbx, r9
    rbx = t326;

    // 0x18111ef65: xor rsi, rbx
    rsi = t327;

    // 0x18111ef68: or rsi, rcx
    rsi = t328;

    // 0x18111ef75: mov r11, rax
    r11 = v8307;

    // 0x18111ef78: xor r11, r10
    r11 = t329;

    // 0x18111ef7b: imul r11, r10
    r11 = t330;

    // 0x18111ef7f: mov rcx, r11
    rcx = v9849;

    // 0x18111ef82: shr rcx, 0x3c
    rcx = t331;

    // 0x18111ef86: mov rbx, r11
    rbx = v9849;

    // 0x18111ef89: shr rbx, 0x20
    rbx = t332;

    // 0x18111ef8d: shr rbx, cl
    rbx = t333;

    // 0x18111ef90: xor rbx, r11
    rbx = t334;

    // 0x18111ef93: imul rbx, r10
    rbx = t335;

    // 0x18111ef97: xor rbx, r9
    rbx = t336;

    // 0x18111efa4: xor rcx, rbx
    rcx = t337;

    // 0x18111efb1: add r11, rdi
    r11 = v9180;

    // 0x18111efbe: sub rbx, r11
    rbx = t338;

    // 0x18111efd0: or rcx, rsi
    rcx = t339;

    // 0x18111efd3: sete r10b
    r10 = t340;

    // 0x18111efe4: xor rax, rsi
    rax = t341;

    // 0x18111efe7: imul rax, rsi
    rax = t342;

    // 0x18111efeb: mov rcx, rax
    rcx = v9983;

    // 0x18111efee: shr rcx, 0x3c
    rcx = t343;

    // 0x18111eff2: mov r12, rax
    r12 = v9983;

    // 0x18111eff5: shr r12, 0x20
    r12 = t344;

    // 0x18111eff9: shr r12, cl
    r12 = t345;

    // 0x18111effc: xor r12, rax
    r12 = t346;

    // 0x18111efff: imul r12, rsi
    r12 = t347;

    // 0x18111f003: xor r12, r9
    r12 = t348;

    // 0x18111f006: mov rax, r12
    rax = v10023;

    // 0x18111f009: sub rax, rdi
    rax = t349;

    // 0x18111f00c: sub rax, r15
    rax = v10032;

    // 0x18111f00f: sub rax, rdx
    rax = v10040;

    // 0x18111f012: sub rax, rbx
    rax = v10048;

    // 0x18111f01f: add rcx, rax
    rcx = t350;

    // 0x18111f022: add r11, qword ptr [rbp - 0x40]
    r11 = t351;

    // 0x18111f026: add r11, rbx
    r11 = v10074;

    // 0x18111f03b: add r11, rax
    r11 = t352;

    // 0x18111f03e: add r11, rcx
    r11 = v10107;

    // 0x18111f041: mov r9, r11
    r9 = v10115;

    // 0x18111f055: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7915;

    // 0x18111f059: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8309;

    // 0x18111f05d: sub rcx, rdx
    rcx = t353;

    // 0x18111f060: sub rcx, rax
    rcx = t354;

    // 0x18111f06d: add rbx, rcx
    rbx = t355;

    // 0x18111f081: or r10, qword ptr [rbp - 0x18]
    r10 = v7947;

    // 0x18111f09f: mov rax, qword ptr [rbp - 0x30]
    rax = v8744;

    // 0x18111f0a3: imul rdx, rax
    rdx = t356;

    // 0x18111f0b1: add rsi, rdx
    rsi = t357;

    // 0x18111f0b4: mov r15, qword ptr [rbp - 0x80]
    r15 = v9029;

    // 0x18111f0c0: sub rdx, rsi
    rdx = v10228;

    // 0x18111f0cd: add r11, rdx
    r11 = t358;

    // 0x18111f0d0: mov rsi, qword ptr [rbp - 8]
    rsi = v9072;

    // 0x18111f0dc: or rsi, r14
    rsi = v9967;

    // 0x18111f0e3: or r10, r8
    r10 = v10199;

    // 0x18111f0e6: mov r14, qword ptr [rbp - 0x68]
    r14 = v9934;

    // 0x18111f0ea: or r10, r14
    r10 = v10312;

    // 0x18111f0ed: mov r11, qword ptr [rbp - 0x70]
    r11 = v9544;

    // 0x18111f0f1: or r10, r11
    r10 = v10321;

    // 0x18111f0f4: or r10, rsi
    r10 = v10330;

    // 0x18111f0fb: imul rbx, r10
    rbx = v10167;

    // 0x18111f0ff: add rcx, rbx
    rcx = t359;

    // 0x18111f102: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7900;

    // 0x18111f10d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8322;

    // 0x18111f114: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8221;

    // 0x18111f11b: sub rdi, r9
    rdi = t360;

    // 0x18111f11e: mov rbx, rdi
    rbx = v10395;

    // 0x18111f121: imul rbx, rax
    rbx = t361;

    // 0x18111f12e: mov r10, qword ptr [rbp - 0x98]
    r10 = v8363;

    // 0x18111f135: mov rax, r10
    rax = v10426;

    // 0x18111f138: shr rax, cl
    rax = t362;

    // 0x18111f13b: sub rax, r9
    rax = t363;

    // 0x18111f13e: lea r13, [rbx + r9]
    r13 = t364;

    // 0x18111f142: sub rax, rbx
    rax = t365;

    // 0x18111f145: sub rdi, rbx
    rdi = t366;

    // 0x18111f148: mov r9, r15
    r9 = v10242;

    // 0x18111f14f: add r13, rax
    r13 = v10445;

    // 0x18111f152: sub rdi, rax
    rdi = v10455;

    // 0x18111f155: mov r15, r14
    r15 = v10319;

    // 0x18111f158: mov rcx, r14
    rcx = v10319;

    // 0x18111f15b: or rcx, r8
    rcx = v9392;

    // 0x18111f15e: mov rax, rcx
    rax = v10489;

    // 0x18111f161: mov r14, r11
    r14 = v10328;

    // 0x18111f164: or rax, r11
    rax = v10328;

    // 0x18111f167: or rax, rsi
    rax = v10294;

    // 0x18111f16e: add rdi, r13
    rdi = v10469;

    // 0x18111f171: mov r11, qword ptr [rbp - 0x28]
    r11 = v7900;

    // 0x18111f179: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9632;

    // 0x18111f189: and r10d, ebx
    r10 = t367;

    // 0x18111f196: mov r8, qword ptr [rbp - 0x20]
    r8 = v8267;

    // 0x18111f19a: add r8, rbx
    r8 = t368;

    // 0x18111f19d: add r10, rbx
    r10 = t369;

    // 0x18111f1a0: mov rdi, r10
    rdi = v10576;

    // 0x18111f1a3: or rcx, r9
    rcx = v10463;

    // 0x18111f1a6: mov r10, r9
    r10 = v10463;

    // 0x18111f1a9: or rcx, r14
    rcx = v10498;

    // 0x18111f1ac: or rcx, rsi
    rcx = v10294;

    // 0x18111f1bd: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8744;

    // 0x18111f1c1: or rcx, rbx
    rcx = v10615;

    // 0x18111f1d5: imul rsi, rbx
    rsi = t370;

    // 0x18111f1dd: imul rbx, r8
    rbx = t371;

    // 0x18111f1e1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v8031;

    // 0x18111f1e8: sub r13, rbx
    r13 = t372;

    // 0x18111f1eb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8241;

    // 0x18111f1f2: sub r13, rsi
    r13 = t373;

    // 0x18111f1f5: add rdi, r13
    rdi = t374;

    // 0x18111f1fc: sub r8, rbx
    r8 = t375;

    // 0x18111f1ff: sub r8, rdi
    r8 = v10685;

    // 0x18111f20a: add rsi, rbx
    rsi = t376;

    // 0x18111f20d: add rsi, rdi
    rsi = v10713;

    // 0x18111f21a: add rax, rsi
    rax = t377;

    // 0x18111f21d: add rax, r8
    rax = v10731;

    // 0x18111f231: add rax, r9
    rax = v10758;

    // 0x18111f234: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8335;

    // 0x18111f23b: imul rax, rsi
    rax = t378;

    // 0x18111f246: mov rax, qword ptr [rbp - 0xb8]
    rax = v8350;

    // 0x18111f24d: sub rax, rsi
    rax = t379;

    // 0x18111f250: imul rax, qword ptr [rbp - 8]
    rax = v10787;

    // 0x18111f255: add rax, rsi
    rax = t380;

    // 0x18111f25f: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t381;

    // 0x18111f267: add rcx, qword ptr [rbp - 0xc8]
    rcx = t382;

    // 0x18111f275: mov rdi, r11
    rdi = v10526;

    // 0x18111f282: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8627;

    // 0x18111f289: sub rax, rcx
    rax = t383;

    // 0x18111f28c: mov r8, qword ptr [rbp - 0x50]
    r8 = v9392;

    // 0x18111f294: add rax, rcx
    rax = v10845;

    // 0x18111f297: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9573;

    // 0x18111f29b: sub rsi, rax
    rsi = t384;

    // 0x18111f2a8: add rcx, rsi
    rcx = t385;

    // 0x18111f2b9: sub rbx, rax
    rbx = t386;

    // 0x18111f2bc: sub rbx, rcx
    rbx = v10895;

    // 0x18111f2c3: sub r12, rax
    r12 = t387;

    // 0x18111f2c6: sub r12, rcx
    r12 = v10915;

    // 0x18111f2c9: sub r12, rbx
    r12 = v10923;

    // 0x18111f2d6: add rsi, r12
    rsi = t388;

    // 0x18111f2d9: add rax, qword ptr [rbp - 0x40]
    rax = t389;

    // 0x18111f2dd: add rax, rcx
    rax = v10949;

    // 0x18111f2e0: add rax, rbx
    rax = v10957;

    // 0x18111f2ed: add rcx, rax
    rcx = t390;

    // 0x18111f2f0: mov r11, qword ptr [rbp - 0x58]
    r11 = v9967;

    // 0x18111f2f8: add rcx, rsi
    rcx = v10975;

    // 0x18111f302: or r14, r8
    r14 = v10855;

    // 0x18111f305: mov r8, qword ptr [rbp - 0x10]
    r8 = v10279;

    // 0x18111f309: sub rdx, r8
    rdx = v10259;

    // 0x18111f316: add rax, rdx
    rax = t391;

    // 0x18111f31d: sub rdx, rax
    rdx = v11017;

    // 0x18111f32a: add rcx, rdx
    rcx = t392;

    // 0x18111f331: sub rdx, rcx
    rdx = v11039;

    // 0x18111f33e: add rsi, rdx
    rsi = t393;

    // 0x18111f345: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10634;

    // 0x18111f349: add rdx, qword ptr [rbp - 0xd8]
    rdx = t394;

    // 0x18111f350: add rdx, qword ptr [rbp - 0x18]
    rdx = v11085;

    // 0x18111f354: add rdx, r8
    rdx = v11093;

    // 0x18111f357: add rdx, rax
    rdx = v11101;

    // 0x18111f35a: add rdx, rcx
    rdx = v11109;

    // 0x18111f35d: add rdx, rsi
    rdx = v11117;

    // 0x18111f36a: add rax, rdx
    rax = t395;

    // 0x18111f36d: add rax, qword ptr [rbp - 0x60]
    rax = t396;

    // 0x18111f371: mov r12, rdi
    r12 = v10841;

    // 0x18111f37b: pop rbp
    rbp = v7873;

    // 0x1803c46c2: mov rsp, r12
    rsp = v11151;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7053;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10359;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10518;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10739;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10770;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7545;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10799;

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
    rsi = v7580;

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
    rax = v10822;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7687;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801f7724: mov rsi, rdx
    rsi = v11195;

    // 0x1801f7727: mov r8, rcx
    r8 = v11193;

    // 0x1801f7734: mov rdx, rcx
    rdx = v11193;

    // 0x1801f7737: imul rdx, rax
    rdx = t397;

    // 0x1801f773b: mov r14, rdx
    r14 = v11369;

    // 0x1801f773e: shr r14, 0x20
    r14 = t398;

    // 0x1801f7742: mov rcx, rdx
    rcx = v11369;

    // 0x1801f7745: shr rcx, 0x3c
    rcx = t399;

    // 0x1801f7749: shr r14, cl
    r14 = t400;

    // 0x1801f774c: xor r14, rdx
    r14 = t401;

    // 0x1801f774f: imul r14, rax
    r14 = t402;

    // 0x1801f7758: xor r14, r8
    r14 = t403;

    // 0x1801f77c0: mov rdx, qword ptr [rsi + 0xe58]
    rdx = 0x0;

    // 0x1801f77d1: imul rax, r14
    rax = t404;

    // 0x1801f77df: mov rdi, qword ptr [rsp + 0x20]
    rdi = v11363;

    // 0x1801f77e4: xor rcx, rdi
    rcx = t405;

    // 0x1801f77e7: xor rcx, rax
    rcx = t406;

    // 0x1801f77f4: imul rax, r14
    rax = t407;

    // 0x1801f77ff: sub r8, rax
    r8 = t408;

    // 0x1801f7802: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee7f = t416;
    *(uint8_t*)0x7fff001fee7e = t417;
    *(uint8_t*)0x7fff001fee7d = t418;
    *(uint8_t*)0x7fff001fee7c = t419;
    *(uint8_t*)0x7fff001fee7b = t420;
    *(uint8_t*)0x7fff001fee7a = t421;
    *(uint8_t*)0x7fff001fee79 = t422;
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
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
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
    *(uint8_t*)0x7fff001feebf = t430;
    *(uint8_t*)0x7fff001feebe = t431;
    *(uint8_t*)0x7fff001feebd = t432;
    *(uint8_t*)0x7fff001feebc = t433;
    *(uint8_t*)0x7fff001feebb = t434;
    *(uint8_t*)0x7fff001feeba = t435;
    *(uint8_t*)0x7fff001feeb9 = t436;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t437;
    *(uint8_t*)0x7fff001feec6 = t438;
    *(uint8_t*)0x7fff001feec5 = t439;
    *(uint8_t*)0x7fff001feec4 = t440;
    *(uint8_t*)0x7fff001feec3 = t441;
    *(uint8_t*)0x7fff001feec2 = t442;
    *(uint8_t*)0x7fff001feec1 = t443;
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
    *(uint8_t*)0x7fff001feee7 = t444;
    *(uint8_t*)0x7fff001feee6 = t445;
    *(uint8_t*)0x7fff001feee5 = t446;
    *(uint8_t*)0x7fff001feee4 = t447;
    *(uint8_t*)0x7fff001feee3 = t448;
    *(uint8_t*)0x7fff001feee2 = t449;
    *(uint8_t*)0x7fff001feee1 = t450;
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
    *(uint8_t*)0x7fff001feeff = t451;
    *(uint8_t*)0x7fff001feefe = t452;
    *(uint8_t*)0x7fff001feefd = t453;
    *(uint8_t*)0x7fff001feefc = t454;
    *(uint8_t*)0x7fff001feefb = t455;
    *(uint8_t*)0x7fff001feefa = t456;
    *(uint8_t*)0x7fff001feef9 = t457;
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
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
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
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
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
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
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
    *(uint8_t*)0x7fff001fef7f = t479;
    *(uint8_t*)0x7fff001fef7e = t480;
    *(uint8_t*)0x7fff001fef7d = t481;
    *(uint8_t*)0x7fff001fef7c = t482;
    *(uint8_t*)0x7fff001fef7b = t483;
    *(uint8_t*)0x7fff001fef7a = t484;
    *(uint8_t*)0x7fff001fef79 = t485;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t486;
    *(uint8_t*)0x7fff001fefbe = t487;
    *(uint8_t*)0x7fff001fefbd = t488;
    *(uint8_t*)0x7fff001fefbc = t489;
    *(uint8_t*)0x7fff001fefbb = t490;
    *(uint8_t*)0x7fff001fefba = t491;
    *(uint8_t*)0x7fff001fefb9 = t492;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803afeb0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808fb78e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808fb79f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181240056: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181240065: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xeb;
    *(uint8_t*)0x7fff001fed56 = 0x5d;
    *(uint8_t*)0x7fff001fed55 = 0xbc;
    *(uint8_t*)0x7fff001fed54 = 0xfa;
    *(uint8_t*)0x7fff001fed53 = 0x12;
    *(uint8_t*)0x7fff001fed52 = 0x51;
    *(uint8_t*)0x7fff001fed51 = 0x30;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x181240071: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x18124007a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t500;
    *(uint8_t*)0x7fff001fed5e = t501;
    *(uint8_t*)0x7fff001fed5d = t502;
    *(uint8_t*)0x7fff001fed5c = t503;
    *(uint8_t*)0x7fff001fed5b = t504;
    *(uint8_t*)0x7fff001fed5a = t505;
    *(uint8_t*)0x7fff001fed59 = t506;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x1812400a1: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1812400cc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb84064d61e8765ea;

    // 0x1812400df: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc8685df9c250788e;

    // 0x1812400ee: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2925;

    // 0x1812400ff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc8685df9c250788d;

    // 0x181240114: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t507;
    *(uint8_t*)0x7fff001feda6 = t508;
    *(uint8_t*)0x7fff001feda5 = t509;
    *(uint8_t*)0x7fff001feda4 = t510;
    *(uint8_t*)0x7fff001feda3 = t511;
    *(uint8_t*)0x7fff001feda2 = t512;
    *(uint8_t*)0x7fff001feda1 = t513;
    *(uint64_t*)0x7fff001feda0 = v2963;

    // 0x181240126: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t514;
    *(uint8_t*)0x7fff001fed96 = t515;
    *(uint8_t*)0x7fff001fed95 = t516;
    *(uint8_t*)0x7fff001fed94 = t517;
    *(uint8_t*)0x7fff001fed93 = t518;
    *(uint8_t*)0x7fff001fed92 = t519;
    *(uint8_t*)0x7fff001fed91 = t520;
    *(uint64_t*)0x7fff001fed90 = v2984;

    // 0x18124013e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t521;
    *(uint8_t*)0x7fff001fed76 = t522;
    *(uint8_t*)0x7fff001fed75 = t523;
    *(uint8_t*)0x7fff001fed74 = t524;
    *(uint8_t*)0x7fff001fed73 = t525;
    *(uint8_t*)0x7fff001fed72 = t526;
    *(uint8_t*)0x7fff001fed71 = t527;
    *(uint64_t*)0x7fff001fed70 = v2999;

    // 0x18124014d: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t528;
    *(uint8_t*)0x7fff001fed7e = t529;
    *(uint8_t*)0x7fff001fed7d = t530;
    *(uint8_t*)0x7fff001fed7c = t531;
    *(uint8_t*)0x7fff001fed7b = t532;
    *(uint8_t*)0x7fff001fed7a = t533;
    *(uint8_t*)0x7fff001fed79 = t534;
    *(uint64_t*)0x7fff001fed78 = v3012;

    // 0x18124015c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t535;
    *(uint8_t*)0x7fff001fedbe = t536;
    *(uint8_t*)0x7fff001fedbd = t537;
    *(uint8_t*)0x7fff001fedbc = t538;
    *(uint8_t*)0x7fff001fedbb = t539;
    *(uint8_t*)0x7fff001fedba = t540;
    *(uint8_t*)0x7fff001fedb9 = t541;
    *(uint64_t*)0x7fff001fedb8 = v3025;

    // 0x181240168: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3038;

    // 0x181240174: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t542;
    *(uint8_t*)0x7fff001fed6e = t543;
    *(uint8_t*)0x7fff001fed6d = t544;
    *(uint8_t*)0x7fff001fed6c = t545;
    *(uint8_t*)0x7fff001fed6b = t546;
    *(uint8_t*)0x7fff001fed6a = t547;
    *(uint8_t*)0x7fff001fed69 = t548;
    *(uint64_t*)0x7fff001fed68 = v3051;

    // 0x18124018b: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3066;

    // 0x18124019a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t549;
    *(uint8_t*)0x7fff001fed66 = t550;
    *(uint8_t*)0x7fff001fed65 = t551;
    *(uint8_t*)0x7fff001fed64 = t552;
    *(uint8_t*)0x7fff001fed63 = t553;
    *(uint8_t*)0x7fff001fed62 = t554;
    *(uint8_t*)0x7fff001fed61 = t555;
    *(uint64_t*)0x7fff001fed60 = v3079;

    // 0x1812401bc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1812401da: mov qword ptr [rdx + r14], r8
    *(uint8_t*)0x7fff001fed17 = t521;
    *(uint8_t*)0x7fff001fed16 = t522;
    *(uint8_t*)0x7fff001fed15 = t523;
    *(uint8_t*)0x7fff001fed14 = t524;
    *(uint8_t*)0x7fff001fed13 = t525;
    *(uint8_t*)0x7fff001fed12 = t526;
    *(uint8_t*)0x7fff001fed11 = t527;
    *(uint64_t*)0x7fff001fed10 = v2999;

    // 0x1812401ff: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fed17 = t528;
    *(uint8_t*)0x7fff001fed16 = t529;
    *(uint8_t*)0x7fff001fed15 = t530;
    *(uint8_t*)0x7fff001fed14 = t531;
    *(uint8_t*)0x7fff001fed13 = t532;
    *(uint8_t*)0x7fff001fed12 = t533;
    *(uint8_t*)0x7fff001fed11 = t534;
    *(uint64_t*)0x7fff001fed10 = v3012;

    // 0x181240224: mov qword ptr [rdx + r14], rax
    *(uint8_t*)0x7fff001fed17 = t556;
    *(uint8_t*)0x7fff001fed16 = t557;
    *(uint8_t*)0x7fff001fed15 = t558;
    *(uint8_t*)0x7fff001fed14 = t559;
    *(uint8_t*)0x7fff001fed13 = t560;
    *(uint8_t*)0x7fff001fed12 = t561;
    *(uint8_t*)0x7fff001fed11 = t562;
    *(uint64_t*)0x7fff001fed10 = v3064;

    // 0x181240245: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3277;

    // 0x1812402dd: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x18124031e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x2;
    *(uint64_t*)0x7fff001fed48 = v3313;

    // 0x181240377: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3585;

    // 0x181240383: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3606;

    // 0x18124038b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3621;

    // 0x181240393: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3636;

    // 0x18124039e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3651;

    // 0x1812403a9: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3666;

    // 0x1812403b7: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3683;

    // 0x1812403bf: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3702;

    // 0x1812403c6: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2902;

    // 0x1812403d8: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x1812403e2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3745;

    // 0x1812403f2: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3779;

    // 0x181240407: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3808;

    // 0x181240417: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xff0e810b007b1f59;

    // 0x18124041d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3840;

    // 0x18124042d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xff0e810b007b1f5a;

    // 0x181240433: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3870;

    // 0x18124046b: cmp esi, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x181240483: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x20;

    // 0x18124048d: cmp r15d, 0x3fffff8
    *(bytes<0>*)<sym> = 0xfc000020;

    // 0x1812404a4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4033;

    // 0x1812404aa: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x19;

    // 0x1812404b8: mov qword ptr [rcx + r11], rax
    *(uint64_t*)0x7fff001fed10 = v4068;

    // 0x1812404c6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4085;

    // 0x1812404e6: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812404f9: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124050b: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18124051d: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3ffffff;

    // 0x18124052a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18124053e: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed17 = t563;
    *(uint8_t*)0x7fff001fed16 = t564;
    *(uint8_t*)0x7fff001fed15 = t565;
    *(uint8_t*)0x7fff001fed14 = t566;
    *(uint8_t*)0x7fff001fed13 = t567;
    *(uint8_t*)0x7fff001fed12 = t568;
    *(uint8_t*)0x7fff001fed11 = t569;
    *(uint64_t*)0x7fff001fed10 = v4272;

    // 0x18124054d: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed17 = t570;
    *(uint8_t*)0x7fff001fed16 = t571;
    *(uint8_t*)0x7fff001fed15 = t572;
    *(uint8_t*)0x7fff001fed14 = t573;
    *(uint8_t*)0x7fff001fed13 = t574;
    *(uint8_t*)0x7fff001fed12 = t575;
    *(uint8_t*)0x7fff001fed11 = t576;
    *(uint64_t*)0x7fff001fed10 = v4289;

    // 0x18124055f: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed17 = t577;
    *(uint8_t*)0x7fff001fed16 = t578;
    *(uint8_t*)0x7fff001fed15 = t579;
    *(uint8_t*)0x7fff001fed14 = t580;
    *(uint8_t*)0x7fff001fed13 = t581;
    *(uint8_t*)0x7fff001fed12 = t582;
    *(uint8_t*)0x7fff001fed11 = t583;
    *(uint64_t*)0x7fff001fed10 = v4304;

    // 0x18124056e: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001fed17 = t584;
    *(uint8_t*)0x7fff001fed16 = t585;
    *(uint8_t*)0x7fff001fed15 = t586;
    *(uint8_t*)0x7fff001fed14 = t587;
    *(uint8_t*)0x7fff001fed13 = t588;
    *(uint8_t*)0x7fff001fed12 = t589;
    *(uint8_t*)0x7fff001fed11 = t590;
    *(uint64_t*)0x7fff001fed10 = v4321;

    // 0x18124057d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4347;

    // 0x1812405ff: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4493;

    // 0x181240631: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4552;

    // 0x181240657: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4607;

    // 0x18124073f: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4879;

    // 0x18124077c: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x181240796: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3334f4057168e65c;

    // 0x1812407d1: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5054;

    // 0x1812408a0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5301;

    // 0x1812408f3: mov qword ptr [r11 + rcx], rax
    *(uint64_t*)0x7fff001fed10 = v5391;

    // 0x1812408fa: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5408;

    // 0x1812409df: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5688;

    // 0x181240a2a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x547ce48834c7052f;

    // 0x181240a62: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5842;

    // 0x181240b9a: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v6204;

    // 0x181240c12: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6239;

    // 0x181240c19: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6382;

    // 0x181240c9e: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v6527;

    // 0x181240cb0: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v6554;

    // 0x181240cb7: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t591;
    *(uint8_t*)0x7fff001fee16 = t592;
    *(uint8_t*)0x7fff001fee15 = t593;
    *(uint8_t*)0x7fff001fee14 = t594;
    *(uint8_t*)0x7fff001fee13 = t595;
    *(uint8_t*)0x7fff001fee12 = t596;
    *(uint8_t*)0x7fff001fee11 = t597;
    *(uint64_t*)0x7fff001fee10 = v6576;

    // 0x181240cda: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t598;
    *(uint8_t*)0x7fff001fee1e = t599;
    *(uint8_t*)0x7fff001fee1d = t600;
    *(uint8_t*)0x7fff001fee1c = t601;
    *(uint8_t*)0x7fff001fee1b = t602;
    *(uint8_t*)0x7fff001fee1a = t603;
    *(uint8_t*)0x7fff001fee19 = t604;
    *(uint64_t*)0x7fff001fee18 = v6630;

    // 0x181240d1d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t605;
    *(uint8_t*)0x7fff001fedb6 = t606;
    *(uint8_t*)0x7fff001fedb5 = t607;
    *(uint8_t*)0x7fff001fedb4 = t608;
    *(uint8_t*)0x7fff001fedb3 = t609;
    *(uint8_t*)0x7fff001fedb2 = t610;
    *(uint8_t*)0x7fff001fedb1 = t611;
    *(uint64_t*)0x7fff001fedb0 = v6712;

    // 0x181240d28: mov eax, esi
    *(bytes<0>*)<sym> = t612;

    // 0x181240d2a: and eax, 0x5eca8a6
    *(bytes<0>*)<sym> = t613;

    // 0x181240d2f: add eax, eax
    *(bytes<0>*)<sym> = t614;

    // 0x181240d36: lea r8d, [rsi + rdx]
    *(bytes<0>*)<sym> = t615;

    // 0x181240d40: and r8d, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x181240d43: neg eax
    *(bytes<0>*)<sym> = t617;

    // 0x181240d45: lea r11d, [rsi + rax]
    *(bytes<0>*)<sym> = t618;

    // 0x181240d49: add r11d, 0xdeca8a6
    *(bytes<0>*)<sym> = t619;

    // 0x181240d50: and r11d, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x181240d64: and eax, 0xd94e3f5
    *(bytes<0>*)<sym> = t621;

    // 0x181240d6b: cmp r8d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x181240d75: cmp r11d, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x181240d88: mov qword ptr [r12 + rdx], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6861;

    // 0x181240d8c: add ecx, esi
    *(bytes<0>*)<sym> = t624;

    // 0x181240d94: lea edx, [rcx + r8]
    *(bytes<0>*)<sym> = t625;

    // 0x181240d9b: and r12d, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x181240d9e: sub edx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x181240da0: sub edx, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x181240da3: and r13d, edx
    *(bytes<0>*)<sym> = t629;

    // 0x181240dbb: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t630;

    // 0x181240dc7: cmp r12d, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x181240dd0: add eax, r14d
    *(bytes<0>*)<sym> = t632;

    // 0x181240dd3: neg eax
    *(bytes<0>*)<sym> = t633;

    // 0x181240dd5: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t634;

    // 0x181240de0: cmp r13d, r12d
    *(bytes<0>*)<sym> = t635;

    // 0x181240dee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7040;

    // 0x181240df6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t636;
    *(uint8_t*)0x7fff001fee4e = t637;
    *(uint8_t*)0x7fff001fee4d = t638;
    *(uint8_t*)0x7fff001fee4c = t639;
    *(uint8_t*)0x7fff001fee4b = t640;
    *(uint8_t*)0x7fff001fee4a = t641;
    *(uint8_t*)0x7fff001fee49 = t642;
    *(uint64_t*)0x7fff001fee48 = v7053;

    // 0x181240e02: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t643;
    *(uint8_t*)0x7fff001fee7e = t644;
    *(uint8_t*)0x7fff001fee7d = t645;
    *(uint8_t*)0x7fff001fee7c = t646;
    *(uint8_t*)0x7fff001fee7b = t647;
    *(uint8_t*)0x7fff001fee7a = t648;
    *(uint8_t*)0x7fff001fee79 = t649;
    *(uint64_t*)0x7fff001fee78 = v7068;

    // 0x181240e24: movzx eax, cl
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x181240e40: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t652;
    *(uint8_t*)0x7fff001feebe = t653;
    *(uint8_t*)0x7fff001feebd = t654;
    *(uint8_t*)0x7fff001feebc = t655;
    *(uint8_t*)0x7fff001feebb = t656;
    *(uint8_t*)0x7fff001feeba = t657;
    *(uint8_t*)0x7fff001feeb9 = t658;
    *(uint64_t*)0x7fff001feeb8 = v7178;

    // 0x181240ea5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7276;

    // 0x181240eb3: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t659;
    *(uint8_t*)0x7fff001feec6 = t660;
    *(uint8_t*)0x7fff001feec5 = t661;
    *(uint8_t*)0x7fff001feec4 = t662;
    *(uint8_t*)0x7fff001feec3 = t663;
    *(uint8_t*)0x7fff001feec2 = t664;
    *(uint8_t*)0x7fff001feec1 = t665;
    *(uint64_t*)0x7fff001feec0 = v7307;

    // 0x181240f85: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t666;
    *(uint8_t*)0x7fff001feee6 = t667;
    *(uint8_t*)0x7fff001feee5 = t668;
    *(uint8_t*)0x7fff001feee4 = t669;
    *(uint8_t*)0x7fff001feee3 = t670;
    *(uint8_t*)0x7fff001feee2 = t671;
    *(uint8_t*)0x7fff001feee1 = t672;
    *(uint64_t*)0x7fff001feee0 = v7510;

    // 0x181240fa5: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t673;
    *(uint8_t*)0x7fff001feefe = t674;
    *(uint8_t*)0x7fff001feefd = t675;
    *(uint8_t*)0x7fff001feefc = t676;
    *(uint8_t*)0x7fff001feefb = t677;
    *(uint8_t*)0x7fff001feefa = t678;
    *(uint8_t*)0x7fff001feef9 = t679;
    *(uint64_t*)0x7fff001feef8 = v7545;

    // 0x181240fc5: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t680;
    *(uint8_t*)0x7fff001fef66 = t681;
    *(uint8_t*)0x7fff001fef65 = t682;
    *(uint8_t*)0x7fff001fef64 = t683;
    *(uint8_t*)0x7fff001fef63 = t684;
    *(uint8_t*)0x7fff001fef62 = t685;
    *(uint8_t*)0x7fff001fef61 = t686;
    *(uint64_t*)0x7fff001fef60 = v7580;

    // 0x181241010: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7656;

    // 0x181241028: mov qword ptr [r12 + 0x178], r8
    *(uint8_t*)0x7fff001fefbf = t687;
    *(uint8_t*)0x7fff001fefbe = t688;
    *(uint8_t*)0x7fff001fefbd = t689;
    *(uint8_t*)0x7fff001fefbc = t690;
    *(uint8_t*)0x7fff001fefbb = t691;
    *(uint8_t*)0x7fff001fefba = t692;
    *(uint8_t*)0x7fff001fefb9 = t693;
    *(uint64_t*)0x7fff001fefb8 = v7687;

    // 0x181241053: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7722;

    // 0x18111e8de: push rbp
    *(uint8_t*)0x7fff001fee37 = t694;
    *(uint8_t*)0x7fff001fee36 = t695;
    *(uint8_t*)0x7fff001fee35 = t696;
    *(uint8_t*)0x7fff001fee34 = t697;
    *(uint8_t*)0x7fff001fee33 = t698;
    *(uint8_t*)0x7fff001fee32 = t699;
    *(uint8_t*)0x7fff001fee31 = t700;
    *(uint64_t*)0x7fff001fee30 = v7873;

    // 0x18111e8f1: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v7902;

    // 0x18111e929: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xe3641a356275a097;

    // 0x18111e930: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7947;

    // 0x18111e940: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xe3641a356275a098;

    // 0x18111e974: cmp r12, r8
    *(bytes<0>*)<sym> = 0xb52963ef3ab43058;

    // 0x18111e984: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0x80;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xe0;
    *(uint8_t*)0x7fff001fed81 = 0x10;
    *(uint64_t*)0x7fff001fed80 = v8031;

    // 0x18111e998: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7915;

    // 0x18111e9dc: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xfe;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xd0;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v8156;

    // 0x18111e9f3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x80;
    *(uint8_t*)0x7fff001fed6a = 0x2f;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v8177;

    // 0x18111ea1f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t701;
    *(uint8_t*)0x7fff001fed96 = t702;
    *(uint8_t*)0x7fff001fed95 = t703;
    *(uint8_t*)0x7fff001fed94 = t704;
    *(uint8_t*)0x7fff001fed93 = t705;
    *(uint8_t*)0x7fff001fed92 = t706;
    *(uint8_t*)0x7fff001fed91 = t707;
    *(uint64_t*)0x7fff001fed90 = v8221;

    // 0x18111ea33: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x5;
    *(uint8_t*)0x7fff001fed8e = 0x7c;
    *(uint8_t*)0x7fff001fed8d = 0xf9;
    *(uint8_t*)0x7fff001fed8c = 0x50;
    *(uint8_t*)0x7fff001fed8b = 0xd9;
    *(uint8_t*)0x7fff001fed8a = 0x5a;
    *(uint8_t*)0x7fff001fed89 = 0x9c;
    *(uint64_t*)0x7fff001fed88 = v8241;

    // 0x18111ea44: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t708;
    *(uint8_t*)0x7fff001fee16 = t709;
    *(uint8_t*)0x7fff001fee15 = t710;
    *(uint8_t*)0x7fff001fee14 = t711;
    *(uint8_t*)0x7fff001fee13 = t712;
    *(uint8_t*)0x7fff001fee12 = t713;
    *(uint8_t*)0x7fff001fee11 = t714;
    *(uint64_t*)0x7fff001fee10 = v8267;

    // 0x18111ea4f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x42;
    *(uint8_t*)0x7fff001fedf6 = 0x82;
    *(uint8_t*)0x7fff001fedf5 = 0xaa;
    *(uint8_t*)0x7fff001fedf4 = 0x75;
    *(uint8_t*)0x7fff001fedf3 = 0xa9;
    *(uint8_t*)0x7fff001fedf2 = 0x5a;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v8294;

    // 0x18111ea5b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t715;
    *(uint8_t*)0x7fff001fee26 = t716;
    *(uint8_t*)0x7fff001fee25 = t717;
    *(uint8_t*)0x7fff001fee24 = t718;
    *(uint8_t*)0x7fff001fee23 = t719;
    *(uint8_t*)0x7fff001fee22 = t720;
    *(uint8_t*)0x7fff001fee21 = t721;
    *(uint64_t*)0x7fff001fee20 = v8309;

    // 0x18111ea63: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t722;
    *(uint8_t*)0x7fff001feda6 = t723;
    *(uint8_t*)0x7fff001feda5 = t724;
    *(uint8_t*)0x7fff001feda4 = t725;
    *(uint8_t*)0x7fff001feda3 = t726;
    *(uint8_t*)0x7fff001feda2 = t727;
    *(uint8_t*)0x7fff001feda1 = t728;
    *(uint64_t*)0x7fff001feda0 = v8322;

    // 0x18111ea71: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t729;
    *(uint8_t*)0x7fff001fed76 = t730;
    *(uint8_t*)0x7fff001fed75 = t731;
    *(uint8_t*)0x7fff001fed74 = t732;
    *(uint8_t*)0x7fff001fed73 = t733;
    *(uint8_t*)0x7fff001fed72 = t734;
    *(uint8_t*)0x7fff001fed71 = t735;
    *(uint64_t*)0x7fff001fed70 = v8335;

    // 0x18111ea86: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t736;
    *(uint8_t*)0x7fff001fed7e = t737;
    *(uint8_t*)0x7fff001fed7d = t738;
    *(uint8_t*)0x7fff001fed7c = t739;
    *(uint8_t*)0x7fff001fed7b = t740;
    *(uint8_t*)0x7fff001fed7a = t741;
    *(uint8_t*)0x7fff001fed79 = t742;
    *(uint64_t*)0x7fff001fed78 = v8350;

    // 0x18111ea94: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t743;
    *(uint8_t*)0x7fff001fed9e = t744;
    *(uint8_t*)0x7fff001fed9d = t745;
    *(uint8_t*)0x7fff001fed9c = t746;
    *(uint8_t*)0x7fff001fed9b = t747;
    *(uint8_t*)0x7fff001fed9a = t748;
    *(uint8_t*)0x7fff001fed99 = t749;
    *(uint64_t*)0x7fff001fed98 = v8363;

    // 0x18111eaa5: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x1;
    *(uint8_t*)0x7fff001ff153 = 0x80;
    *(uint8_t*)0x7fff001ff152 = 0x2f;
    *(uint8_t*)0x7fff001ff151 = 0x42;
    *(uint64_t*)0x7fff001ff150 = v8286;

    // 0x18111eb7f: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t750;
    *(uint8_t*)0x7fff001fedae = t751;
    *(uint8_t*)0x7fff001fedad = t752;
    *(uint8_t*)0x7fff001fedac = t753;
    *(uint8_t*)0x7fff001fedab = t754;
    *(uint8_t*)0x7fff001fedaa = t755;
    *(uint8_t*)0x7fff001feda9 = t756;
    *(uint64_t*)0x7fff001feda8 = v8627;

    // 0x18111ebd4: cmp r14, rcx
    *(bytes<0>*)<sym> = t757;

    // 0x18111ebdf: and ecx, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x18111ebe4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t759;
    *(uint8_t*)0x7fff001fee06 = t760;
    *(uint8_t*)0x7fff001fee05 = t761;
    *(uint8_t*)0x7fff001fee04 = t762;
    *(uint8_t*)0x7fff001fee03 = t763;
    *(uint8_t*)0x7fff001fee02 = t764;
    *(uint8_t*)0x7fff001fee01 = t765;
    *(uint64_t*)0x7fff001fee00 = v8744;

    // 0x18111ecd4: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9029;

    // 0x18111ecf9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9072;

    // 0x18111ee47: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v7900;

    // 0x18111ee4d: cmp r14, rcx
    *(bytes<0>*)<sym> = t766;

    // 0x18111ee7f: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9544;

    // 0x18111ee8d: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t767;
    *(uint8_t*)0x7fff001fedbe = t768;
    *(uint8_t*)0x7fff001fedbd = t769;
    *(uint8_t*)0x7fff001fedbc = t770;
    *(uint8_t*)0x7fff001fedbb = t771;
    *(uint8_t*)0x7fff001fedba = t772;
    *(uint8_t*)0x7fff001fedb9 = t773;
    *(uint64_t*)0x7fff001fedb8 = v9573;

    // 0x18111eeba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x894914427568ce4a;

    // 0x18111efc5: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9934;

    // 0x18111f02d: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9967;

    // 0x18111f044: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t774;
    *(uint8_t*)0x7fff001fedd6 = t775;
    *(uint8_t*)0x7fff001fedd5 = t776;
    *(uint8_t*)0x7fff001fedd4 = t777;
    *(uint8_t*)0x7fff001fedd3 = t778;
    *(uint8_t*)0x7fff001fedd2 = t779;
    *(uint8_t*)0x7fff001fedd1 = t780;
    *(uint64_t*)0x7fff001fedd0 = v10115;

    // 0x18111f073: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x54;
    *(uint8_t*)0x7fff001fedee = 0x71;
    *(uint8_t*)0x7fff001feded = 0xa6;
    *(uint8_t*)0x7fff001fedec = 0xce;
    *(uint8_t*)0x7fff001fedeb = 0x62;
    *(uint8_t*)0x7fff001fedea = 0x69;
    *(uint8_t*)0x7fff001fede9 = 0x67;
    *(uint64_t*)0x7fff001fede8 = v9632;

    // 0x18111f0bc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10244;

    // 0x18111f0d8: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10279;

    // 0x18111f0df: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9392;

    // 0x18111f0f7: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10337;

    // 0x18111f106: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t781;
    *(uint8_t*)0x7fff001fee46 = t782;
    *(uint8_t*)0x7fff001fee45 = t783;
    *(uint8_t*)0x7fff001fee44 = t784;
    *(uint8_t*)0x7fff001fee43 = t785;
    *(uint8_t*)0x7fff001fee42 = t786;
    *(uint8_t*)0x7fff001fee41 = t787;
    *(uint64_t*)0x7fff001fee40 = v10123;

    // 0x18111f109: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t788;
    *(uint8_t*)0x7fff001fee7e = t789;
    *(uint8_t*)0x7fff001fee7d = t790;
    *(uint8_t*)0x7fff001fee7c = t791;
    *(uint8_t*)0x7fff001fee7b = t792;
    *(uint8_t*)0x7fff001fee7a = t793;
    *(uint8_t*)0x7fff001fee79 = t794;
    *(uint64_t*)0x7fff001fee78 = v10359;

    // 0x18111f175: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t795;
    *(uint8_t*)0x7fff001feebe = t796;
    *(uint8_t*)0x7fff001feebd = t797;
    *(uint8_t*)0x7fff001feebc = t798;
    *(uint8_t*)0x7fff001feebb = t799;
    *(uint8_t*)0x7fff001feeba = t800;
    *(uint8_t*)0x7fff001feeb9 = t801;
    *(uint64_t*)0x7fff001feeb8 = v10518;

    // 0x18111f189: and r10d, ebx
    *(bytes<0>*)<sym> = t802;

    // 0x18111f1d9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t803;
    *(uint8_t*)0x7fff001fee16 = t804;
    *(uint8_t*)0x7fff001fee15 = t805;
    *(uint8_t*)0x7fff001fee14 = t806;
    *(uint8_t*)0x7fff001fee13 = t807;
    *(uint8_t*)0x7fff001fee12 = t808;
    *(uint8_t*)0x7fff001fee11 = t809;
    *(uint64_t*)0x7fff001fee10 = v10634;

    // 0x18111f220: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t810;
    *(uint8_t*)0x7fff001feec6 = t811;
    *(uint8_t*)0x7fff001feec5 = t812;
    *(uint8_t*)0x7fff001feec4 = t813;
    *(uint8_t*)0x7fff001feec3 = t814;
    *(uint8_t*)0x7fff001feec2 = t815;
    *(uint8_t*)0x7fff001feec1 = t816;
    *(uint64_t*)0x7fff001feec0 = v10739;

    // 0x18111f23f: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t817;
    *(uint8_t*)0x7fff001feee6 = t818;
    *(uint8_t*)0x7fff001feee5 = t819;
    *(uint8_t*)0x7fff001feee4 = t820;
    *(uint8_t*)0x7fff001feee3 = t821;
    *(uint8_t*)0x7fff001feee2 = t822;
    *(uint8_t*)0x7fff001feee1 = t823;
    *(uint64_t*)0x7fff001feee0 = v10770;

    // 0x18111f258: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t824;
    *(uint8_t*)0x7fff001fef0e = t825;
    *(uint8_t*)0x7fff001fef0d = t826;
    *(uint8_t*)0x7fff001fef0c = t827;
    *(uint8_t*)0x7fff001fef0b = t828;
    *(uint8_t*)0x7fff001fef0a = t829;
    *(uint8_t*)0x7fff001fef09 = t830;
    *(uint64_t*)0x7fff001fef08 = v10799;

    // 0x18111f26e: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t831;
    *(uint8_t*)0x7fff001fefb6 = t832;
    *(uint8_t*)0x7fff001fefb5 = t833;
    *(uint8_t*)0x7fff001fefb4 = t834;
    *(uint8_t*)0x7fff001fefb3 = t835;
    *(uint8_t*)0x7fff001fefb2 = t836;
    *(uint8_t*)0x7fff001fefb1 = t837;
    *(uint64_t*)0x7fff001fefb0 = v10822;

    // 0x18111f2fb: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t838;
    *(uint8_t*)0x7fff001fefde = t839;
    *(uint8_t*)0x7fff001fefdd = t840;
    *(uint8_t*)0x7fff001fefdc = t841;
    *(uint8_t*)0x7fff001fefdb = t842;
    *(uint8_t*)0x7fff001fefda = t843;
    *(uint8_t*)0x7fff001fefd9 = t844;
    *(uint64_t*)0x7fff001fefd8 = v10989;

    // 0x1803c46c5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803c46ca;

    // 0x1803c46d2: call 0x1801f7714
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1803c46d7;

    // 0x1801f7714: push r15
    *(uint8_t*)0x7fff001feff7 = t845;
    *(uint8_t*)0x7fff001feff6 = t846;
    *(uint8_t*)0x7fff001feff5 = t847;
    *(uint8_t*)0x7fff001feff4 = t848;
    *(uint8_t*)0x7fff001feff3 = t849;
    *(uint8_t*)0x7fff001feff2 = t850;
    *(uint8_t*)0x7fff001feff1 = t851;
    *(uint64_t*)0x7fff001feff0 = v11201;

    // 0x1801f7716: push r14
    *(uint8_t*)0x7fff001fefef = t852;
    *(uint8_t*)0x7fff001fefee = t853;
    *(uint8_t*)0x7fff001fefed = t854;
    *(uint8_t*)0x7fff001fefec = t855;
    *(uint8_t*)0x7fff001fefeb = t856;
    *(uint8_t*)0x7fff001fefea = t857;
    *(uint8_t*)0x7fff001fefe9 = t858;
    *(uint64_t*)0x7fff001fefe8 = v11205;

    // 0x1801f7718: push r13
    *(uint8_t*)0x7fff001fefe7 = t859;
    *(uint8_t*)0x7fff001fefe6 = t860;
    *(uint8_t*)0x7fff001fefe5 = t861;
    *(uint8_t*)0x7fff001fefe4 = t862;
    *(uint8_t*)0x7fff001fefe3 = t863;
    *(uint8_t*)0x7fff001fefe2 = t864;
    *(uint8_t*)0x7fff001fefe1 = t865;
    *(uint64_t*)0x7fff001fefe0 = v11225;

    // 0x1801f771a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11215;

    // 0x1801f771c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t866;
    *(uint8_t*)0x7fff001fefd6 = t867;
    *(uint8_t*)0x7fff001fefd5 = t868;
    *(uint8_t*)0x7fff001fefd4 = t869;
    *(uint8_t*)0x7fff001fefd3 = t870;
    *(uint8_t*)0x7fff001fefd2 = t871;
    *(uint8_t*)0x7fff001fefd1 = t872;
    *(uint64_t*)0x7fff001fefd0 = v11221;

    // 0x1801f771d: push rdi
    *(uint8_t*)0x7fff001fefcf = t873;
    *(uint8_t*)0x7fff001fefce = t874;
    *(uint8_t*)0x7fff001fefcd = t875;
    *(uint8_t*)0x7fff001fefcc = t876;
    *(uint8_t*)0x7fff001fefcb = t877;
    *(uint8_t*)0x7fff001fefca = t878;
    *(uint8_t*)0x7fff001fefc9 = t879;
    *(uint64_t*)0x7fff001fefc8 = v11179;

    // 0x1801f771e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t880;
    *(uint8_t*)0x7fff001fefc6 = t881;
    *(uint8_t*)0x7fff001fefc5 = t882;
    *(uint8_t*)0x7fff001fefc4 = t883;
    *(uint8_t*)0x7fff001fefc3 = t884;
    *(uint8_t*)0x7fff001fefc2 = t885;
    *(uint8_t*)0x7fff001fefc1 = t886;
    *(uint64_t*)0x7fff001fefc0 = v11235;

    // 0x1801f771f: push rbx
    *(uint8_t*)0x7fff001fefbf = t887;
    *(uint8_t*)0x7fff001fefbe = t888;
    *(uint8_t*)0x7fff001fefbd = t889;
    *(uint8_t*)0x7fff001fefbc = t890;
    *(uint8_t*)0x7fff001fefbb = t891;
    *(uint8_t*)0x7fff001fefba = t892;
    *(uint8_t*)0x7fff001fefb9 = t893;
    *(uint64_t*)0x7fff001fefb8 = v11213;

    // 0x1801f7753: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefb7 = t894;
    *(uint8_t*)0x7fff001fefb6 = t895;
    *(uint8_t*)0x7fff001fefb5 = t896;
    *(uint8_t*)0x7fff001fefb4 = t897;
    *(uint8_t*)0x7fff001fefb3 = t898;
    *(uint8_t*)0x7fff001fefb2 = t899;
    *(uint8_t*)0x7fff001fefb1 = t900;
    *(uint64_t*)0x7fff001fefb0 = v11363;

    // 0x1801f775b: cmp qword ptr [rsi + 0xe48], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801f7802: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0x78;
    *(uint64_t*)0x7fff001fef88 = 0x1801f7805;

    // 0xd60591d25f4060d2: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t901;
    *(uint8_t*)0x96cae3aaa1976201 = t901;

    // 0xd60591d25f4060d4: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t902;
    *(uint8_t*)0x96cae3aaa1976201 = t902;

    // 0xd60591d25f4060d6: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t903;
    *(uint8_t*)0x96cae3aaa1976201 = t903;

    // 0xd60591d25f4060d8: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t904;
    *(uint8_t*)0x96cae3aaa1976201 = t904;

    // 0xd60591d25f4060da: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t905;
    *(uint8_t*)0x96cae3aaa1976201 = t905;

    // 0xd60591d25f4060dc: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t906;
    *(uint8_t*)0x96cae3aaa1976201 = t906;

    // 0xd60591d25f4060de: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t907;
    *(uint8_t*)0x96cae3aaa1976201 = t907;

    // 0xd60591d25f4060e0: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t908;
    *(uint8_t*)0x96cae3aaa1976201 = t908;

    // 0xd60591d25f4060e2: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t909;
    *(uint8_t*)0x96cae3aaa1976201 = t909;

    // 0xd60591d25f4060e4: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t910;
    *(uint8_t*)0x96cae3aaa1976201 = t910;

    // 0xd60591d25f4060e6: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t911;
    *(uint8_t*)0x96cae3aaa1976201 = t911;

    // 0xd60591d25f4060e8: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t912;
    *(uint8_t*)0x96cae3aaa1976201 = t912;

    // 0xd60591d25f4060ea: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t913;
    *(uint8_t*)0x96cae3aaa1976201 = t913;

    // 0xd60591d25f4060ec: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t914;
    *(uint8_t*)0x96cae3aaa1976201 = t914;

    // 0xd60591d25f4060ee: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t915;
    *(uint8_t*)0x96cae3aaa1976201 = t915;

    // 0xd60591d25f4060f0: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t916;
    *(uint8_t*)0x96cae3aaa1976201 = t916;

    // 0xd60591d25f4060f2: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t917;
    *(uint8_t*)0x96cae3aaa1976201 = t917;

    // 0xd60591d25f4060f4: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t918;
    *(uint8_t*)0x96cae3aaa1976201 = t918;

    // 0xd60591d25f4060f6: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t919;
    *(uint8_t*)0x96cae3aaa1976201 = t919;

    // 0xd60591d25f4060f8: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t920;
    *(uint8_t*)0x96cae3aaa1976201 = t920;

    // 0xd60591d25f4060fa: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t921;
    *(uint8_t*)0x96cae3aaa1976201 = t921;

    // 0xd60591d25f4060fc: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t922;
    *(uint8_t*)0x96cae3aaa1976201 = t922;

    // 0xd60591d25f4060fe: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t923;
    *(uint8_t*)0x96cae3aaa1976201 = t923;

    // 0xd60591d25f406100: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t924;
    *(uint8_t*)0x96cae3aaa1976201 = t924;

    // 0xd60591d25f406102: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t925;
    *(uint8_t*)0x96cae3aaa1976201 = t925;

    // 0xd60591d25f406104: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t926;
    *(uint8_t*)0x96cae3aaa1976201 = t926;

    // 0xd60591d25f406106: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t927;
    *(uint8_t*)0x96cae3aaa1976201 = t927;

    // 0xd60591d25f406108: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t928;
    *(uint8_t*)0x96cae3aaa1976201 = t928;

    // 0xd60591d25f40610a: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t929;
    *(uint8_t*)0x96cae3aaa1976201 = t929;

    // 0xd60591d25f40610c: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t930;
    *(uint8_t*)0x96cae3aaa1976201 = t930;

    // 0xd60591d25f40610e: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t931;
    *(uint8_t*)0x96cae3aaa1976201 = t931;

    // 0xd60591d25f406110: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t932;
    *(uint8_t*)0x96cae3aaa1976201 = t932;

    // 0xd60591d25f406112: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t933;
    *(uint8_t*)0x96cae3aaa1976201 = t933;

    // 0xd60591d25f406114: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t934;
    *(uint8_t*)0x96cae3aaa1976201 = t934;

    // 0xd60591d25f406116: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t935;
    *(uint8_t*)0x96cae3aaa1976201 = t935;

    // 0xd60591d25f406118: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t936;
    *(uint8_t*)0x96cae3aaa1976201 = t936;

    // 0xd60591d25f40611a: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t937;
    *(uint8_t*)0x96cae3aaa1976201 = t937;

    // 0xd60591d25f40611c: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t938;
    *(uint8_t*)0x96cae3aaa1976201 = t938;

    // 0xd60591d25f40611e: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t939;
    *(uint8_t*)0x96cae3aaa1976201 = t939;

    // 0xd60591d25f406120: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t940;
    *(uint8_t*)0x96cae3aaa1976201 = t940;

    // 0xd60591d25f406122: add byte ptr [rax], al
    *(uint8_t*)0x96cae3aaa1976201 = t941;
    *(uint8_t*)0x96cae3aaa1976201 = t941;
```
