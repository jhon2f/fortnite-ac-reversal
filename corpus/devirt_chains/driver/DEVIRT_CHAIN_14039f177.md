# Devirtualized pseudocode — chain driver_14039f177

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f177` |
| seed | `0xcaf4cd1189308775` |
| insns_emulated | `1523` |
| expected_insns | `1462` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403b285b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1317 |
| raw mem_writes | 1826 |
| stmts after lifting | 3143 |
| constant-only writes before fold | 1717 |
| constant-only writes after fold  | 1717 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1227 |
| CSE duplicate RHS avoided | 29 |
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
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3318 ^ v3316)
    t2 = (v3320 * v3316)
    t3 = (v3331 >> 0x3c)
    t4 = (v3340 >> 0x20)
    t5 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
    t6 = (v3349 ^ v3327)
    t7 = (v3365 ^ v3363)
    t8 = (v3367 * v3363)
    t9 = (v3378 >> 0x3c)
   t10 = (v3387 >> 0x20)
   t11 = (v3389 >> (zext<64>(extract<7:0>(v3380)) & 0x3f))
   t12 = (v3356 * v3316)
   t13 = (v3396 ^ v3374)
   t14 = (v3407 * v3363)
   t15 = (v3414 ^ v3403)
   t16 = concat(0x0, ((v3496 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3500)
   t18 = (v3512 ^ v3510)
   t19 = (v3514 * v3510)
   t20 = (v3525 >> 0x3c)
   t21 = (v3534 >> 0x20)
   t22 = (v3536 >> (zext<64>(extract<7:0>(v3527)) & 0x3f))
   t23 = (v3543 ^ v3521)
   t24 = (v3550 * v3510)
   t25 = (v3557 ^ v3403)
   t26 = concat(0x0, ((v3583 == 1) ? 0x1 : 0x0))
   t27 = (v3589 ^ v3587)
   t28 = (v3591 * v3587)
   t29 = (v3602 >> 0x3c)
   t30 = (v3611 >> 0x20)
   t31 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t32 = (v3620 ^ v3598)
   t33 = (v3627 * v3587)
   t34 = concat(extract<63:8>(v3638), (((v3496 == 1) ? 0x1 : 0x0) & ((v3583 == 1) ? 0x1 : 0x0)))
   t35 = (v3634 ^ v3403)
   t36 = concat(0x0, ((v3671 == 1) ? 0x1 : 0x0))
   t37 = (v3301 ^ v3773)
   t38 = (v3775 * v3773)
   t39 = (v3786 >> 0x3c)
   t40 = (v3795 >> 0x20)
   t41 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t42 = (v3804 ^ v3782)
   t43 = (v3830 * v3773)
   t44 = (v3837 ^ v3403)
   t45 = (v3880 + v3872)
   t46 = zext<?>(v3980)
   t47 = zext<?>(v3990)
   t48 = (v5072 ^ v5068)
   t49 = (v5074 * v5068)
   t50 = (v5085 >> 0x3c)
   t51 = (v5094 >> 0x20)
   t52 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
   t53 = (v5103 ^ v5081)
   t54 = (v5135 * v5068)
   t55 = (v5148 ^ v5146)
   t56 = (v5150 * v5146)
   t57 = (v5161 >> 0x3c)
   t58 = (v5170 >> 0x20)
   t59 = (v5172 >> (zext<64>(extract<7:0>(v5163)) & 0x3f))
   t60 = (v5179 ^ v5157)
   t61 = (v5186 * v5146)
   t62 = (v5142 ^ v5193)
   t63 = (v5206 ^ v5204)
   t64 = (v5208 * v5204)
   t65 = (v5219 >> 0x3c)
   t66 = (v5228 >> 0x20)
   t67 = (v5230 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
   t68 = (v5244 + v5197)
   t69 = (v5237 ^ v5215)
   t70 = (v5254 * v5204)
   t71 = (v5261 ^ v5193)
   t72 = (v5274 ^ v5272)
   t73 = (v5276 * v5272)
   t74 = (v5287 >> 0x3c)
   t75 = (v5296 >> 0x20)
   t76 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t77 = (v5312 ^ v5265)
   t78 = (v5305 ^ v5283)
   t79 = (v5321 * v5272)
   t80 = (v5328 ^ v5193)
   t81 = (v5339 ^ v5332)
   t82 = (v5341 | v5314)
   t83 = concat(0x0, ((v5375 == 1) ? 0x1 : 0x0))
   t84 = (v5381 ^ v5379)
   t85 = (v5383 * v5379)
   t86 = (v5394 >> 0x3c)
   t87 = (v5403 >> 0x20)
   t88 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t89 = (v5412 ^ v5390)
   t90 = (v5419 * v5379)
   t91 = (v5426 ^ v5193)
   t92 = concat(0x0, ((v5445 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5451)
   t94 = (v5452 * v5246)
   t95 = (v5467 ^ v5463)
   t96 = (v5469 * v5463)
   t97 = (v5480 >> 0x3c)
   t98 = (v5489 >> 0x20)
   t99 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
  t100 = (v5507 ^ v5505)
  t101 = (v5509 * v5505)
  t102 = (v5520 >> 0x3c)
  t103 = (v5529 >> 0x20)
  t104 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t105 = (v5498 ^ v5476)
  t106 = (v5545 * v5463)
  t107 = (v5538 ^ v5516)
  t108 = (v5556 * v5505)
  t109 = (v5552 ^ v5563)
  t110 = (v5574 ^ v5567)
  t111 = (v5585 ^ v5583)
  t112 = (v5587 * v5583)
  t113 = (v5598 >> 0x3c)
  t114 = (v5607 >> 0x20)
  t115 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
  t116 = (v5616 ^ v5594)
  t117 = (v5623 * v5583)
  t118 = (v5630 ^ v5563)
  t119 = (v5641 ^ v5634)
  t120 = (v5683 - v5459)
  t121 = (v5643 | v5576)
  t122 = concat(extract<63:8>(v5634), ((v5702 == 1) ? 0x1 : 0x0))
  t123 = (v5708 ^ v5706)
  t124 = (v5710 * v5706)
  t125 = (v5721 >> 0x3c)
  t126 = (v5730 >> 0x20)
  t127 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t128 = (v5739 ^ v5717)
  t129 = (v5746 * v5706)
  t130 = (v5753 ^ v5563)
  t131 = concat(0x0, ((v5779 == 1) ? 0x1 : 0x0))
  t132 = (v5809 ^ v5807)
  t133 = (v5811 * v5807)
  t134 = (v5822 >> 0x3c)
  t135 = (v5831 >> 0x20)
  t136 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
  t137 = (v5840 ^ v5818)
  t138 = (v5847 * v5807)
  t139 = (v5854 ^ v5563)
  t140 = (v5858 - v5459)
  t141 = (v5894 + v5886)
  t142 = (v5906 ^ v5904)
  t143 = (v5908 * v5904)
  t144 = (v5919 >> 0x3c)
  t145 = (v5928 >> 0x20)
  t146 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
  t147 = (v5963 - v5948)
  t148 = (v5937 ^ v5915)
  t149 = (v5981 * v5904)
  t150 = (v5994 ^ v5992)
  t151 = (v5996 * v5992)
  t152 = (v6007 >> 0x3c)
  t153 = (v6016 >> 0x20)
  t154 = (v6018 >> (zext<64>(extract<7:0>(v6009)) & 0x3f))
  t155 = (v6025 ^ v6003)
  t156 = (v6032 * v5992)
  t157 = (v5988 ^ v6039)
  t158 = (v6050 ^ v6043)
  t159 = (v6061 ^ v6059)
  t160 = (v6063 * v6059)
  t161 = (v6074 >> 0x3c)
  t162 = (v6083 >> 0x20)
  t163 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t164 = (v6092 ^ v6070)
  t165 = (v6099 * v6059)
  t166 = (v6106 ^ v6039)
  t167 = (v6117 ^ v6110)
  t168 = (v6119 | v6052)
  t169 = concat(0x967da3, ((v6159 == 1) ? 0x1 : 0x0))
  t170 = (v6165 ^ v6163)
  t171 = (v6167 * v6163)
  t172 = (v6178 >> 0x3c)
  t173 = (v6187 >> 0x20)
  t174 = (v6189 >> (zext<64>(extract<7:0>(v6180)) & 0x3f))
  t175 = (v6196 ^ v6174)
  t176 = (v6203 * v6163)
  t177 = (v6210 ^ v6039)
  t178 = concat(0x0, ((v6243 == 1) ? 0x1 : 0x0))
  t179 = (v6251 ^ v6249)
  t180 = (v6253 * v6249)
  t181 = (v6264 >> 0x3c)
  t182 = (v6273 >> 0x20)
  t183 = (v6275 >> (zext<64>(extract<7:0>(v6266)) & 0x3f))
  t184 = (v6282 ^ v6260)
  t185 = (v6309 * v6249)
  t186 = (v6316 ^ v6039)
  t187 = (v6320 - v5948)
  t188 = (v6362 + v6354)
  t189 = (v6461 - v5948)
  t190 = (v6499 + v6491)
  t191 = (v6509 + v5950)
  t192 = (v6554 + v6566)
  t193 = zext<?>(v6595)
  t194 = zext<?>(v6598)
  t195 = (v6606 >> 0x1c)
  t196 = zext<?>(v6615)
  t197 = zext<?>(v6623)
  t198 = zext<?>(v6631)
  t199 = zext<?>(v6650)
  t200 = zext<?>(v6653)
  t201 = zext<?>(v6661)
  t202 = zext<?>(v6669)
  t203 = zext<?>(v6672)
  t204 = zext<?>(v6680)
  t205 = zext<?>(v6688)
  t206 = zext<?>(v6700)
  t207 = zext<?>(v6703)
  t208 = zext<?>(v6711)
  t209 = zext<?>(v6720)
  t210 = zext<?>(v6725)
  t211 = zext<?>(v6733)
  t212 = zext<?>(v6742)
  t213 = zext<?>(v6745)
  t214 = zext<?>(v6754)
  t215 = (v6698 >> 0x1d)
  t216 = zext<?>(v6769)
  t217 = zext<?>(v6772)
  t218 = zext<?>(v6782)
  t219 = zext<?>(v6798)
  t220 = zext<?>(v6809)
  t221 = zext<?>(v6817)
  t222 = zext<?>(v6825)
  t223 = zext<?>(v6830)
  t224 = concat(0x0, ((v6847 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6855)
  t226 = zext<?>(v6863)
  t227 = zext<?>(v6874)
  t228 = zext<?>(v6882)
  t229 = zext<?>(v6885)
  t230 = zext<?>(v6894)
  t231 = concat(0x0, (((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v6944)
  t233 = zext<?>(v6955)
  t234 = zext<?>(v6964)
  t235 = (v6965 << 0x1d)
  t236 = (v6755 | v6975)
  t237 = (v6989 >> 0x3a)
  t238 = zext<?>(v6998)
  t239 = zext<?>(v7006)
  t240 = concat(extract<63:8>(v6999), (extract<7:0>(v6998) & extract<7:0>(v6991)))
  t241 = concat(extract<63:8>(v7007), (extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))))
  t242 = zext<?>(v7024)
  t243 = zext<?>(v7032)
  t244 = concat(extract<63:8>(v7007), ((extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))) + zext<?>(v7042)))
  t245 = concat(0x15e107, ((v7077 == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, ((v7090 == 1) ? 0x1 : 0x0))
  t247 = concat(0x0, (((v6847 == 1) ? 0x1 : 0x0) & ((v7090 == 1) ? 0x1 : 0x0)))
  t248 = concat(0x0, ((((v6847 == 1) ? 0x1 : 0x0) & ((v7090 == 1) ? 0x1 : 0x0)) | ((v7077 == 1) ? 0x1 : 0x0)))
  t249 = zext<?>(v7110)
  t250 = concat(extract<63:8>(v7007), (((extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))) + zext<?>(v7042)) - zext<?>(v7120)))
  t251 = zext<?>(v7134)
  t252 = concat(extract<63:8>(v7111), (extract<7:0>(v7110) | extract<7:0>((v7126 + v7126))))
  t253 = concat(extract<63:8>(v7111), ((extract<7:0>(v7110) | extract<7:0>((v7126 + v7126))) & 0x29))
  t254 = zext<?>(v7151)
  t255 = zext<?>(v7159)
  t256 = concat(extract<63:8>(v7135), ((v7173 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v7135), (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0))
  t259 = concat(extract<63:8>(v7135), ((((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0) | ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0))))
  t260 = concat(extract<63:8>(v7135), (((((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0) | ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0))) + ((extract<7:0>(v7110) | extract<7:0>((v7126 + v7126))) & 0x29)))
  t261 = concat(extract<63:8>(v7007), ((((extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))) + zext<?>(v7042)) - zext<?>(v7120)) + ((((v6847 == 1) ? 0x1 : 0x0) & ((v7090 == 1) ? 0x1 : 0x0)) | ((v7077 == 1) ? 0x1 : 0x0))))
  t262 = concat(extract<63:8>(v7007), (((((extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))) + zext<?>(v7042)) - zext<?>(v7120)) + ((((v6847 == 1) ? 0x1 : 0x0) & ((v7090 == 1) ? 0x1 : 0x0)) | ((v7077 == 1) ? 0x1 : 0x0))) - (((((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0) | ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0))) + ((extract<7:0>(v7110) | extract<7:0>((v7126 + v7126))) & 0x29))))
  t263 = concat(extract<63:8>(v7007), ((((((extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))) + zext<?>(v7042)) - zext<?>(v7120)) + ((((v6847 == 1) ? 0x1 : 0x0) & ((v7090 == 1) ? 0x1 : 0x0)) | ((v7077 == 1) ? 0x1 : 0x0))) - (((((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0) | ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0))) + ((extract<7:0>(v7110) | extract<7:0>((v7126 + v7126))) & 0x29))) + 0x14))
  t264 = zext<?>(v7234)
  t265 = (v7235 << 0x3a)
  t266 = (v6982 & v7244)
  t267 = (v7246 | v7237)
  t268 = (v7307 - v7253)
  t269 = (v7317 + v7253)
  t270 = (v7887 - v7400)
  t271 = (v7897 + v7400)
  t272 = (v7957 + v6320)
  t273 = (v7959 + v7977)
  t274 = (v8072 - v5459)
  t275 = (v8096 + v8088)
  t276 = (v8112 + v8110)
  t277 = (v8130 + v8122)
  t278 = (v8185 + v7657)
  t279 = zext<?>(v8301)
  t280 = zext<?>(v8362)
  t281 = zext<?>(v8453)
  t282 = zext<?>(v8514)
  t283 = zext<?>(v8545)
  t284 = zext<?>(v8576)
  t285 = zext<?>(v8757)
  t286 = zext<?>(v8848)
  t287 = zext<?>(v8909)
  t288 = zext<?>(v9000)
  t289 = (v9053 + v9051)
  t290 = (v9074 + v9051)
  t291 = (v9055 + 0x140003dc3)
  t292 = (v9103 + v9095)
  t293 = (v9154 ^ v9152)
  t294 = concat(0x0, (((~(v9174) & ~(v9178)) == 1) ? 0x1 : 0x0))
  t295 = (v9156 + v9137)
  t296 = (v9190 - v9182)
  t297 = (v9200 + v9192)
  t298 = (v9202 * v9180)
  t299 = (v9210 + v9182)
  t300 = (v9235 ^ v9152)
  t301 = (v9262 + v9237)
  t302 = (0xffffffffffffffff + zext<?>(v9266))
  t303 = (v9663 ^ v9661)
  t304 = (v9665 * v9661)
  t305 = (v9676 >> 0x3c)
  t306 = (v9685 >> 0x20)
  t307 = (v9687 >> (zext<64>(extract<7:0>(v9678)) & 0x3f))
  t308 = (v9694 ^ v9672)
  t309 = (v9710 ^ v9708)
  t310 = (v9712 * v9708)
  t311 = (v9723 >> 0x3c)
  t312 = (v9732 >> 0x20)
  t313 = (v9734 >> (zext<64>(extract<7:0>(v9725)) & 0x3f))
  t314 = (v9701 * v9661)
  t315 = (v9741 ^ v9719)
  t316 = (v9752 * v9708)
  t317 = zext<?>(v9786)
  t318 = zext<?>(v9800)
  t319 = (v9759 ^ v9748)
  t320 = concat(0x0, ((v9843 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v9847)
  t322 = (v9859 ^ v9857)
  t323 = (v9861 * v9857)
  t324 = (v9872 >> 0x3c)
  t325 = (v9881 >> 0x20)
  t326 = (v9883 >> (zext<64>(extract<7:0>(v9874)) & 0x3f))
  t327 = (v9890 ^ v9868)
  t328 = (v9897 * v9857)
  t329 = (v9904 ^ v9748)
  t330 = concat(0x0, ((v9930 == 1) ? 0x1 : 0x0))
  t331 = (v9936 ^ v9934)
  t332 = (v9938 * v9934)
  t333 = (v9949 >> 0x3c)
  t334 = (v9958 >> 0x20)
  t335 = (v9960 >> (zext<64>(extract<7:0>(v9951)) & 0x3f))
  t336 = (v9967 ^ v9945)
  t337 = (v9974 * v9934)
  t338 = concat(extract<63:8>(v9985), (((v9843 == 1) ? 0x1 : 0x0) & ((v9930 == 1) ? 0x1 : 0x0)))
  t339 = zext<?>(v9994)
  t340 = concat(extract<63:8>(v9995), ((((~(v9174) & ~(v9178)) == 1) ? 0x1 : 0x0) & (((v9843 == 1) ? 0x1 : 0x0) & ((v9930 == 1) ? 0x1 : 0x0))))
  t341 = (v9981 ^ v9748)
  t342 = concat(0x0, ((v10019 == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v10033)
  t344 = zext<?>(v10036)
  t345 = (v10044 | v9808)
  t346 = (v10064 * v10046)
  t347 = (v10070 + v10066)
  t348 = zext<?>(v10080)
  t349 = zext<?>(v10083)
  t350 = zext<?>(v10086)
  t351 = (v10072 * 0x7fff001ff000)
  t352 = zext<?>(v10120)
  t353 = (v9646 ^ v10128)
  t354 = (v10130 * v10128)
  t355 = (v10141 >> 0x3c)
  t356 = (v10150 >> 0x20)
  t357 = (v10152 >> (zext<64>(extract<7:0>(v10143)) & 0x3f))
  t358 = zext<?>(v10168)
  t359 = (v10159 ^ v10137)
  t360 = (v10186 * v10128)
  t361 = (v10193 ^ v9748)
  t362 = (v10206 * v10222)
  t363 = (v10214 - v10224)
  t364 = (v10236 + v10228)
  t365 = (v10238 * v10037)
  t366 = (v10224 + v10250)
  t367 = (v10260 + v10252)
  t368 = (v10262 + v10246)
  t369 = -(v9237)
  t370 = -((v10308 + zext<?>(v10302)))
  t371 = (v10318 + v10300)
  t372 = ((v10310 + v10308) + zext<?>(v10322))
  t373 = zext<?>(v10336)
  t374 = zext<?>(v10339)
  t375 = zext<?>(v10347)
  t376 = zext<?>(v10355)
  t377 = zext<?>(v10363)
  t378 = (v10328 * v10364)
  t379 = (v10320 * v10364)
  t380 = (v10375 + v9264)
  t381 = ((v10371 + v9283) + zext<?>(v10381))
  t382 = (v10417 + v10250)
  t383 = (v10438 * v10046)
  t384 = (v10440 + v9137)
  t385 = (v10452 + v10444)
  t386 = (v10454 + v10270)
  t387 = zext<?>(v10550)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = (v3474 - v3481)
  t473 = extract<31:0>(v3498)
  t474 = (v3561 - v3568)
  t475 = (v3656 - v3663)
  t476 = ((v3671 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v3675)
  t478 = (extract<31:0>(v3585) & extract<31:0>(v3675))
  t479 = extract<63:56>(v4119)
  t480 = extract<55:48>(v4119)
  t481 = extract<47:40>(v4119)
  t482 = extract<39:32>(v4119)
  t483 = extract<31:24>(v4119)
  t484 = extract<23:16>(v4119)
  t485 = extract<15:8>(v4119)
  t486 = extract<63:56>(v4324)
  t487 = extract<55:48>(v4324)
  t488 = extract<47:40>(v4324)
  t489 = extract<39:32>(v4324)
  t490 = extract<31:24>(v4324)
  t491 = extract<23:16>(v4324)
  t492 = extract<15:8>(v4324)
  t493 = (v5430 - v5437)
  t494 = (extract<31:0>(v5449) & extract<31:0>(v5377))
  t495 = (v5764 - v5771)
  t496 = extract<63:56>(v5865)
  t497 = extract<55:48>(v5865)
  t498 = extract<47:40>(v5865)
  t499 = extract<39:32>(v5865)
  t500 = extract<31:24>(v5865)
  t501 = extract<23:16>(v5865)
  t502 = extract<15:8>(v5865)
  t503 = extract<63:56>(v5459)
  t504 = extract<55:48>(v5459)
  t505 = extract<47:40>(v5459)
  t506 = extract<39:32>(v5459)
  t507 = extract<31:24>(v5459)
  t508 = extract<23:16>(v5459)
  t509 = extract<15:8>(v5459)
  t510 = (v6221 - v6228)
  t511 = extract<63:56>(v6320)
  t512 = extract<55:48>(v6320)
  t513 = extract<47:40>(v6320)
  t514 = extract<39:32>(v6320)
  t515 = extract<31:24>(v6320)
  t516 = extract<23:16>(v6320)
  t517 = extract<15:8>(v6320)
  t518 = extract<63:56>(v6511)
  t519 = extract<55:48>(v6511)
  t520 = extract<47:40>(v6511)
  t521 = extract<39:32>(v6511)
  t522 = extract<31:24>(v6511)
  t523 = extract<23:16>(v6511)
  t524 = extract<15:8>(v6511)
  t525 = extract<63:56>(v6576)
  t526 = extract<55:48>(v6576)
  t527 = extract<47:40>(v6576)
  t528 = extract<39:32>(v6576)
  t529 = extract<31:24>(v6576)
  t530 = extract<23:16>(v6576)
  t531 = extract<15:8>(v6576)
  t532 = extract<31:0>(v5465)
  t533 = (v6595 & 0xff80000)
  t534 = (extract<31:0>(v6608) << 0x9)
  t535 = (v6598 >> 0x13)
  t536 = (v6623 | v6615)
  t537 = extract<63:56>(v5465)
  t538 = extract<55:48>(v5465)
  t539 = extract<47:40>(v5465)
  t540 = extract<39:32>(v5465)
  t541 = extract<31:24>(v5465)
  t542 = extract<23:16>(v5465)
  t543 = extract<15:8>(v5465)
  t544 = (v6650 & 0x3fff)
  t545 = (v6653 << 0x9)
  t546 = (v6669 << 0x9)
  t547 = (v6672 & 0xf800000)
  t548 = (v6680 | v6661)
  t549 = extract<31:0>(v6698)
  t550 = (v6700 & 0x65c0027)
  t551 = (v6703 + v6703)
  t552 = extract<31:0>((v6698 + v6696))
  t553 = (v6720 & 0x1fffffff)
  t554 = -(v6711)
  t555 = extract<31:0>((v6698 + v6734))
  t556 = (v6742 + 0x65c0027)
  t557 = (v6745 & 0x1fffffff)
  t558 = extract<31:0>(v6762)
  t559 = (v6769 & 0x1fffffff)
  t560 = (v6688 >> 0x1)
  t561 = (v6688 - v6661)
  t562 = (v6631 + zext<?>(v6792))
  t563 = (v6798 << 0x1b)
  t564 = (v6809 | v6782)
  t565 = extract<31:0>((v6762 + v6818))
  t566 = (v6825 & 0x1fffffff)
  t567 = (v6725 - 0x65c0027)
  t568 = (v6817 & extract<31:0>(v6762))
  t569 = (v6825 - v6855)
  t570 = (v6863 & 0x1fffffff)
  t571 = extract<31:0>((v6864 + v6853))
  t572 = (v6863 + v6863)
  t573 = (v6885 & 0xbc20fa2)
  t574 = (v6754 - v6725)
  t575 = (0x15e107d1 + v6882)
  t576 = (v6944 - extract<31:0>(v6917))
  t577 = (v6955 - v6894)
  t578 = (v6798 >> 0x2)
  t579 = extract<31:0>((v6999 + v6991))
  t580 = (v6944 & 0x1fffffff)
  t581 = (v6964 & 0x1fffffff)
  t582 = (v6830 - v6772)
  t583 = (v7024 - 0x15e107d1)
  t584 = (v6882 & 0x1fffffff)
  t585 = (v6874 >> 0x1c)
  t586 = (v6830 - v6874)
  t587 = extract<31:0>((v7126 + v7126))
  t588 = (v6894 | extract<31:0>(v6917))
  t589 = -(v7151)
  t590 = (v7159 & 0x1fffffff)
  t591 = (v7032 - v7024)
  t592 = ((((((extract<7:0>((v6999 + v6991)) - (extract<7:0>(v6998) & extract<7:0>(v6991))) + zext<?>(v7042)) - zext<?>(v7120)) + ((((v6847 == 1) ? 0x1 : 0x0) & ((v7090 == 1) ? 0x1 : 0x0)) | ((v7077 == 1) ? 0x1 : 0x0))) - (((((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0) | ((((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0))) + ((extract<7:0>(v7110) | extract<7:0>((v7126 + v7126))) & 0x29))) + 0x14)
  t593 = zext<?>(v7233)
  t594 = extract<63:56>(v7321)
  t595 = extract<55:48>(v7321)
  t596 = extract<47:40>(v7321)
  t597 = extract<39:32>(v7321)
  t598 = extract<31:24>(v7321)
  t599 = extract<23:16>(v7321)
  t600 = extract<15:8>(v7321)
  t601 = extract<63:56>(v7657)
  t602 = extract<55:48>(v7657)
  t603 = extract<47:40>(v7657)
  t604 = extract<39:32>(v7657)
  t605 = extract<31:24>(v7657)
  t606 = extract<23:16>(v7657)
  t607 = extract<15:8>(v7657)
  t608 = extract<63:56>(v7672)
  t609 = extract<55:48>(v7672)
  t610 = extract<47:40>(v7672)
  t611 = extract<39:32>(v7672)
  t612 = extract<31:24>(v7672)
  t613 = extract<23:16>(v7672)
  t614 = extract<15:8>(v7672)
  t615 = extract<63:56>(v7909)
  t616 = extract<55:48>(v7909)
  t617 = extract<47:40>(v7909)
  t618 = extract<39:32>(v7909)
  t619 = extract<31:24>(v7909)
  t620 = extract<23:16>(v7909)
  t621 = extract<15:8>(v7909)
  t622 = extract<63:56>(v8140)
  t623 = extract<55:48>(v8140)
  t624 = extract<47:40>(v8140)
  t625 = extract<39:32>(v8140)
  t626 = extract<31:24>(v8140)
  t627 = extract<23:16>(v8140)
  t628 = extract<15:8>(v8140)
  t629 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v7947, v7948, v7949, v7950, v7951, v7952, v7953, v7954)
  t630 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t631 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t632 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t633 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v7936, v7937, v7938, v7939, v7940, v7941, v7942, v7943)
  t634 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t635 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t636 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t637 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t638 = concat(v7675, v7676, v7677, v7678, v7679, v7680, v7681, v7682, v7662, v7663, v7664, v7665, v7666, v7667, v7668, v7669)
  t639 = extract<63:56>(v9055)
  t640 = extract<55:48>(v9055)
  t641 = extract<47:40>(v9055)
  t642 = extract<39:32>(v9055)
  t643 = extract<31:24>(v9055)
  t644 = extract<23:16>(v9055)
  t645 = extract<15:8>(v9055)
  t646 = extract<63:56>(v9076)
  t647 = extract<55:48>(v9076)
  t648 = extract<47:40>(v9076)
  t649 = extract<39:32>(v9076)
  t650 = extract<31:24>(v9076)
  t651 = extract<23:16>(v9076)
  t652 = extract<15:8>(v9076)
  t653 = extract<63:56>(v8211)
  t654 = extract<55:48>(v8211)
  t655 = extract<47:40>(v8211)
  t656 = extract<39:32>(v8211)
  t657 = extract<31:24>(v8211)
  t658 = extract<23:16>(v8211)
  t659 = extract<15:8>(v8211)
  t660 = (v9152 - v9163)
  t661 = extract<63:56>(v9216)
  t662 = extract<55:48>(v9216)
  t663 = extract<47:40>(v9216)
  t664 = extract<39:32>(v9216)
  t665 = extract<31:24>(v9216)
  t666 = extract<23:16>(v9216)
  t667 = extract<15:8>(v9216)
  t668 = extract<63:56>(v9237)
  t669 = extract<55:48>(v9237)
  t670 = extract<47:40>(v9237)
  t671 = extract<39:32>(v9237)
  t672 = extract<31:24>(v9237)
  t673 = extract<23:16>(v9237)
  t674 = extract<15:8>(v9237)
  t675 = extract<63:56>(v9264)
  t676 = extract<55:48>(v9264)
  t677 = extract<47:40>(v9264)
  t678 = extract<39:32>(v9264)
  t679 = extract<31:24>(v9264)
  t680 = extract<23:16>(v9264)
  t681 = extract<15:8>(v9264)
  t682 = extract<63:56>(v9283)
  t683 = extract<55:48>(v9283)
  t684 = extract<47:40>(v9283)
  t685 = extract<39:32>(v9283)
  t686 = extract<31:24>(v9283)
  t687 = extract<23:16>(v9283)
  t688 = extract<15:8>(v9283)
  t689 = extract<63:56>(v9765)
  t690 = extract<55:48>(v9765)
  t691 = extract<47:40>(v9765)
  t692 = extract<39:32>(v9765)
  t693 = extract<31:24>(v9765)
  t694 = extract<23:16>(v9765)
  t695 = extract<15:8>(v9765)
  t696 = extract<31:0>(v9784)
  t697 = (v9786 & extract<31:0>(v9214))
  t698 = extract<63:56>(v9801)
  t699 = extract<55:48>(v9801)
  t700 = extract<47:40>(v9801)
  t701 = extract<39:32>(v9801)
  t702 = extract<31:24>(v9800)
  t703 = extract<23:16>(v9800)
  t704 = extract<15:8>(v9800)
  t705 = (v9821 - v9828)
  t706 = extract<31:0>(v9845)
  t707 = ((v9843 == 1) ? 0x1 : 0x0)
  t708 = (v9908 - v9915)
  t709 = extract<31:0>(v9214)
  t710 = (v10004 - v10011)
  t711 = ((v10019 == 1) ? 0x1 : 0x0)
  t712 = extract<31:0>(v10023)
  t713 = ((((~(v9174) & ~(v9178)) == 1) ? 0x1 : 0x0) & (((v9843 == 1) ? 0x1 : 0x0) & ((v9930 == 1) ? 0x1 : 0x0)))
  t714 = zext<?>(v10032)
  t715 = (v10033 & extract<31:0>(v10023))
  t716 = extract<63:56>(v10046)
  t717 = extract<55:48>(v10046)
  t718 = extract<47:40>(v10046)
  t719 = extract<39:32>(v10046)
  t720 = extract<31:24>(v10046)
  t721 = extract<23:16>(v10046)
  t722 = extract<15:8>(v10046)
  t723 = zext<?>(v9264)
  t724 = zext<?>(v9291)
  t725 = concat(v9291, v9264)
  t726 = extract<63:56>(v9291)
  t727 = extract<55:48>(v9291)
  t728 = extract<47:40>(v9291)
  t729 = extract<39:32>(v9291)
  t730 = extract<31:24>(v9291)
  t731 = extract<23:16>(v9291)
  t732 = extract<15:8>(v9291)
  t733 = (extract<31:0>(v9784) ^ 0x94245ff5)
  t734 = (v10120 + 0xeb48acf0)
  t735 = extract<31:24>(v10168)
  t736 = extract<23:16>(v10168)
  t737 = extract<15:8>(v10168)
  t738 = extract<63:56>(v10270)
  t739 = extract<55:48>(v10270)
  t740 = extract<47:40>(v10270)
  t741 = extract<39:32>(v10270)
  t742 = extract<31:24>(v10270)
  t743 = extract<23:16>(v10270)
  t744 = extract<15:8>(v10270)
  t745 = extract<63:56>(v10089)
  t746 = extract<55:48>(v10089)
  t747 = extract<47:40>(v10089)
  t748 = extract<39:32>(v10089)
  t749 = extract<31:24>(v10089)
  t750 = extract<23:16>(v10089)
  t751 = extract<15:8>(v10089)
  t752 = (v10336 & concat(v9794, v9795, v9796, v9797))
  t753 = (extract<31:0>(v9932) & extract<31:0>(v10023))
  t754 = (v10347 & v10339)
  t755 = (v10355 | v9800)
  t756 = extract<63:56>(v10387)
  t757 = extract<55:48>(v10387)
  t758 = extract<47:40>(v10387)
  t759 = extract<39:32>(v10387)
  t760 = extract<31:24>(v10387)
  t761 = extract<23:16>(v10387)
  t762 = extract<15:8>(v10387)
  t763 = extract<63:56>(v10379)
  t764 = extract<55:48>(v10379)
  t765 = extract<47:40>(v10379)
  t766 = extract<39:32>(v10379)
  t767 = extract<31:24>(v10379)
  t768 = extract<23:16>(v10379)
  t769 = extract<15:8>(v10379)
  t770 = extract<63:56>(v10419)
  t771 = extract<55:48>(v10419)
  t772 = extract<47:40>(v10419)
  t773 = extract<39:32>(v10419)
  t774 = extract<31:24>(v10419)
  t775 = extract<23:16>(v10419)
  t776 = extract<15:8>(v10419)
  t777 = concat(v10396, v10397, v10398, v10399, v10400, v10401, v10402, v10403, v10407, v10408, v10409, v10410, v10411, v10412, v10413, v10414)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142aba0f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14022a846: mov rbp, rsp
    rbp = v2770;

    // 0x14022a84d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14022a859: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14022a861: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14022a8a4: mov r15, rdi
    r15 = v2835;

    // 0x14022a8a7: add rsi, rcx
    rsi = v2837;

    // 0x14022a8d6: mov r14, rcx
    r14 = v2938;

    // 0x14022a8e7: mov rdi, rax
    rdi = v2805;

    // 0x14022a8ea: xor rdi, rsi
    rdi = v2959;

    // 0x14022a8f1: mov rcx, rdi
    rcx = v2970;

    // 0x14022a8f8: mov rdx, rdi
    rdx = v2970;

    // 0x14022a913: mov rdi, rax
    rdi = v2805;

    // 0x14022a916: xor rdi, rsi
    rdi = v3010;

    // 0x14022a91d: mov rcx, rdi
    rcx = v3021;

    // 0x14022a924: mov r8, rdi
    r8 = v3021;

    // 0x14022a94f: mov r9, rax
    r9 = v2805;

    // 0x14022a952: xor r9, r8
    r9 = v3078;

    // 0x14022a959: mov rcx, r9
    rcx = v3089;

    // 0x14022a960: mov rdi, r9
    rdi = v3089;

    // 0x14022a97e: mov r9, rax
    r9 = v2805;

    // 0x14022a981: xor r9, r8
    r9 = v3136;

    // 0x14022a988: mov rcx, r9
    rcx = v3147;

    // 0x14022a98f: mov r10, r9
    r10 = v3147;

    // 0x14022a9d0: xor rax, r8
    rax = v3228;

    // 0x14022a9d7: mov rcx, rax
    rcx = v3237;

    // 0x14022a9de: mov r9, rax
    r9 = v3237;

    // 0x14022aa01: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14022aa1c: mov rsi, r10
    rsi = v3301;

    // 0x14022aa1f: xor rsi, rax
    rsi = t1;

    // 0x14022aa22: imul rsi, rax
    rsi = t2;

    // 0x14022aa26: mov rcx, rsi
    rcx = v3327;

    // 0x14022aa29: shr rcx, 0x3c
    rcx = t3;

    // 0x14022aa2d: mov r9, rsi
    r9 = v3327;

    // 0x14022aa30: shr r9, 0x20
    r9 = t4;

    // 0x14022aa34: shr r9, cl
    r9 = t5;

    // 0x14022aa37: xor r9, rsi
    r9 = t6;

    // 0x14022aa44: mov rdi, r10
    rdi = v3301;

    // 0x14022aa47: xor rdi, rsi
    rdi = t7;

    // 0x14022aa4a: imul rdi, rsi
    rdi = t8;

    // 0x14022aa4e: mov rcx, rdi
    rcx = v3374;

    // 0x14022aa51: shr rcx, 0x3c
    rcx = t9;

    // 0x14022aa55: mov r8, rdi
    r8 = v3374;

    // 0x14022aa58: shr r8, 0x20
    r8 = t10;

    // 0x14022aa5c: shr r8, cl
    r8 = t11;

    // 0x14022aa5f: imul r9, rax
    r9 = t12;

    // 0x14022aa63: xor r8, rdi
    r8 = t13;

    // 0x14022aa66: imul r8, rsi
    r8 = t14;

    // 0x14022aa6a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14022aa6e: add rax, rbx
    rax = v3418;

    // 0x14022aa75: mov rdx, r11
    rdx = v2807;

    // 0x14022aa81: mov r13, rax
    r13 = v3454;

    // 0x14022aa88: xor r8, r9
    r8 = t15;

    // 0x14022aa9a: sete cl
    rcx = t16;

    // 0x14022aa9d: mov r11d, ecx
    r11 = t17;

    // 0x14022aaad: mov rsi, r10
    rsi = v3301;

    // 0x14022aab0: xor rsi, rax
    rsi = t18;

    // 0x14022aab3: imul rsi, rax
    rsi = t19;

    // 0x14022aab7: mov rcx, rsi
    rcx = v3521;

    // 0x14022aaba: shr rcx, 0x3c
    rcx = t20;

    // 0x14022aabe: mov rdi, rsi
    rdi = v3521;

    // 0x14022aac1: shr rdi, 0x20
    rdi = t21;

    // 0x14022aac5: shr rdi, cl
    rdi = t22;

    // 0x14022aac8: xor rdi, rsi
    rdi = t23;

    // 0x14022aacb: imul rdi, rax
    rdi = t24;

    // 0x14022aacf: xor rdi, r9
    rdi = t25;

    // 0x14022aae1: sete sil
    rsi = t26;

    // 0x14022aaef: mov rdi, r10
    rdi = v3301;

    // 0x14022aaf2: xor rdi, rax
    rdi = t27;

    // 0x14022aaf5: imul rdi, rax
    rdi = t28;

    // 0x14022aaf9: mov rcx, rdi
    rcx = v3598;

    // 0x14022aafc: shr rcx, 0x3c
    rcx = t29;

    // 0x14022ab00: mov r8, rdi
    r8 = v3598;

    // 0x14022ab03: shr r8, 0x20
    r8 = t30;

    // 0x14022ab07: shr r8, cl
    r8 = t31;

    // 0x14022ab0a: xor r8, rdi
    r8 = t32;

    // 0x14022ab0d: imul r8, rax
    r8 = t33;

    // 0x14022ab11: mov eax, r11d
    rax = t17;

    // 0x14022ab14: and al, sil
    rax = t34;

    // 0x14022ab1c: xor r8, r9
    r8 = t35;

    // 0x14022ab31: sete al
    rax = t36;

    // 0x14022ab3e: mov rcx, r11
    rcx = v3686;

    // 0x14022ab41: or rcx, r13
    rcx = v3461;

    // 0x14022ab60: add rdi, rax
    rdi = v3719;

    // 0x14022ab94: mov r8, qword ptr [rbp - 0x40]
    r8 = v2871;

    // 0x14022abae: xor r10, r15
    r10 = t37;

    // 0x14022abb1: imul r10, r15
    r10 = t38;

    // 0x14022abb5: mov rcx, r10
    rcx = v3782;

    // 0x14022abb8: shr rcx, 0x3c
    rcx = t39;

    // 0x14022abbc: mov r14, r10
    r14 = v3782;

    // 0x14022abbf: shr r14, 0x20
    r14 = t40;

    // 0x14022abc3: shr r14, cl
    r14 = t41;

    // 0x14022abc6: mov rcx, rdx
    rcx = v3766;

    // 0x14022abdd: xor r14, r10
    r14 = t42;

    // 0x14022abe0: imul r14, r15
    r14 = t43;

    // 0x14022abe4: xor r14, r9
    r14 = t44;

    // 0x14022abf1: sub rdx, rbx
    rdx = v3848;

    // 0x14022abf4: sub r14, rbx
    r14 = v3841;

    // 0x14022abf7: mov r10, qword ptr [rbp - 0x18]
    r10 = v3454;

    // 0x14022abff: sub r14, rdx
    r14 = v3858;

    // 0x14022ac0c: add r9, r14
    r9 = t45;

    // 0x14022ac13: mov r8, qword ptr [rbp - 0x38]
    r8 = v3420;

    // 0x14022ac17: add rdx, r8
    rdx = v3894;

    // 0x14022ac27: add rcx, r9
    rcx = v3906;

    // 0x14022ac57: mov edx, dword ptr [rbp - 8]
    rdx = t46;

    // 0x14022ac5d: and esi, dword ptr [rbp - 4]
    rsi = t47;

    // 0x14022ac6d: add rdi, qword ptr [rbp - 0x10]
    rdi = v2919;

    // 0x14022aca9: add rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x14022acc1: pop rbp
    rbp = v2057;

    // 0x142114be4: mov rbp, rsp
    rbp = v4124;

    // 0x142114bee: mov rax, qword ptr [r12]
    rax = v3914;

    // 0x142114bf6: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x142114bfb: mov r8, qword ptr [r12 + 0xa8]
    r8 = v3735;

    // 0x142114c03: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142114c0f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142114c1e: mov r13, qword ptr [r12 + 0x198]
    r13 = v4060;

    // 0x142114c99: mov rcx, rdi
    rcx = v4281;

    // 0x142114ca3: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142114cb3: mov rcx, rsi
    rcx = v4163;

    // 0x142114d21: mov r9, rax
    r9 = v4435;

    // 0x142114d67: or r14, rax
    r14 = v4561;

    // 0x142114d7a: mov rcx, qword ptr [rcx + r11]
    rcx = v4281;

    // 0x142114d8c: mov rsi, rcx
    rsi = v4601;

    // 0x142114d8f: mov rdi, rcx
    rdi = v4601;

    // 0x142114d99: mov rcx, rsi
    rcx = v4618;

    // 0x142114da0: mov rdx, rsi
    rdx = v4618;

    // 0x142114db4: mov r9, rdi
    r9 = v4609;

    // 0x142114dbe: mov rcx, r9
    rcx = v4658;

    // 0x142114dc5: mov rbx, r9
    rbx = v4658;

    // 0x142114df7: mov r8, rdi
    r8 = v4609;

    // 0x142114e05: mov rcx, r8
    rcx = v4747;

    // 0x142114e0c: mov r9, r8
    r9 = v4747;

    // 0x142114e20: mov r10, rdx
    r10 = v4694;

    // 0x142114e34: mov rdx, r14
    rdx = v4577;

    // 0x142114e50: mov r14, qword ptr [rbp - 0x60]
    r14 = v4161;

    // 0x142114e6d: mov r8, rdi
    r8 = v4609;

    // 0x142114e77: mov rcx, r8
    rcx = v4899;

    // 0x142114e7e: mov r9, r8
    r9 = v4899;

    // 0x142114eb1: mov rcx, r14
    rcx = v4854;

    // 0x142114eb7: sub rcx, r11
    rcx = v4984;

    // 0x142114eba: lea r10, [rcx + rax]
    r10 = v4992;

    // 0x142114edc: mov rdx, r13
    rdx = v4189;

    // 0x142114f00: mov r11, rcx
    r11 = v5058;

    // 0x142114f0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4324;

    // 0x142114f11: mov r9, rdi
    r9 = v5070;

    // 0x142114f14: xor r9, rax
    r9 = t48;

    // 0x142114f17: imul r9, rax
    r9 = t49;

    // 0x142114f1b: mov rcx, r9
    rcx = v5081;

    // 0x142114f1e: shr rcx, 0x3c
    rcx = t50;

    // 0x142114f22: mov r8, r9
    r8 = v5081;

    // 0x142114f25: shr r8, 0x20
    r8 = t51;

    // 0x142114f29: shr r8, cl
    r8 = t52;

    // 0x142114f2c: mov r13, qword ptr [rbp - 8]
    r13 = v4249;

    // 0x142114f34: add r11, rsi
    r11 = v5112;

    // 0x142114f3e: xor r8, r9
    r8 = t53;

    // 0x142114f41: imul r8, rax
    r8 = t54;

    // 0x142114f4f: mov r9, rdi
    r9 = v5070;

    // 0x142114f52: xor r9, rsi
    r9 = t55;

    // 0x142114f55: imul r9, rsi
    r9 = t56;

    // 0x142114f59: mov rcx, r9
    rcx = v5157;

    // 0x142114f5c: shr rcx, 0x3c
    rcx = t57;

    // 0x142114f60: mov rax, r9
    rax = v5157;

    // 0x142114f63: shr rax, 0x20
    rax = t58;

    // 0x142114f67: shr rax, cl
    rax = t59;

    // 0x142114f6a: xor rax, r9
    rax = t60;

    // 0x142114f6d: imul rax, rsi
    rax = t61;

    // 0x142114f71: xor r8, rax
    r8 = t62;

    // 0x142114f7e: mov r14, rdi
    r14 = v5070;

    // 0x142114f81: xor r14, rbx
    r14 = t63;

    // 0x142114f84: imul r14, rbx
    r14 = t64;

    // 0x142114f88: mov rcx, r14
    rcx = v5215;

    // 0x142114f8b: shr rcx, 0x3c
    rcx = t65;

    // 0x142114f8f: mov r9, r14
    r9 = v5215;

    // 0x142114f92: shr r9, 0x20
    r9 = t66;

    // 0x142114f96: shr r9, cl
    r9 = t67;

    // 0x142114fa3: add rsi, r8
    rsi = t68;

    // 0x142114fa6: xor r9, r14
    r9 = t69;

    // 0x142114fa9: imul r9, rbx
    r9 = t70;

    // 0x142114fad: xor r9, rax
    r9 = t71;

    // 0x142114fba: mov rbx, rdi
    rbx = v5070;

    // 0x142114fbd: xor rbx, r8
    rbx = t72;

    // 0x142114fc0: imul rbx, r8
    rbx = t73;

    // 0x142114fc4: mov rcx, rbx
    rcx = v5283;

    // 0x142114fc7: shr rcx, 0x3c
    rcx = t74;

    // 0x142114fcb: mov r14, rbx
    r14 = v5283;

    // 0x142114fce: shr r14, 0x20
    r14 = t75;

    // 0x142114fd2: shr r14, cl
    r14 = t76;

    // 0x142114fdf: xor rcx, r9
    rcx = t77;

    // 0x142114fe2: xor r14, rbx
    r14 = t78;

    // 0x142114fe5: imul r14, r8
    r14 = t79;

    // 0x142114fe9: xor r14, rax
    r14 = t80;

    // 0x142114ff6: xor r8, r14
    r8 = t81;

    // 0x142115006: or r8, rcx
    r8 = t82;

    // 0x142115009: sete bl
    rbx = t83;

    // 0x142115016: mov r9, rdi
    r9 = v5070;

    // 0x142115019: xor r9, r8
    r9 = t84;

    // 0x14211501c: imul r9, r8
    r9 = t85;

    // 0x142115020: mov rcx, r9
    rcx = v5390;

    // 0x142115023: shr rcx, 0x3c
    rcx = t86;

    // 0x142115027: mov r14, r9
    r14 = v5390;

    // 0x14211502a: shr r14, 0x20
    r14 = t87;

    // 0x14211502e: shr r14, cl
    r14 = t88;

    // 0x142115031: xor r14, r9
    r14 = t89;

    // 0x142115034: imul r14, r8
    r14 = t90;

    // 0x142115038: xor r14, rax
    r14 = t91;

    // 0x14211504e: sete r13b
    r13 = t92;

    // 0x142115052: and r13d, ebx
    r13 = t93;

    // 0x142115055: imul r13, rsi
    r13 = t94;

    // 0x142115063: mov r10, r15
    r10 = v4159;

    // 0x142115066: mov r9, r15
    r9 = v4159;

    // 0x142115069: xor r9, r8
    r9 = t95;

    // 0x14211506c: imul r9, r8
    r9 = t96;

    // 0x142115070: mov rcx, r9
    rcx = v5476;

    // 0x142115073: shr rcx, 0x3c
    rcx = t97;

    // 0x142115077: mov rsi, r9
    rsi = v5476;

    // 0x14211507a: shr rsi, 0x20
    rsi = t98;

    // 0x14211507e: shr rsi, cl
    rsi = t99;

    // 0x14211508b: mov r14, r15
    r14 = v4159;

    // 0x14211508e: xor r14, rbx
    r14 = t100;

    // 0x142115091: imul r14, rbx
    r14 = t101;

    // 0x142115095: mov rcx, r14
    rcx = v5516;

    // 0x142115098: shr rcx, 0x3c
    rcx = t102;

    // 0x14211509c: mov rax, r14
    rax = v5516;

    // 0x14211509f: shr rax, 0x20
    rax = t103;

    // 0x1421150a3: shr rax, cl
    rax = t104;

    // 0x1421150a6: xor rsi, r9
    rsi = t105;

    // 0x1421150a9: imul rsi, r8
    rsi = t106;

    // 0x1421150ad: xor rax, r14
    rax = t107;

    // 0x1421150b0: imul rax, rbx
    rax = t108;

    // 0x1421150b4: xor rsi, rax
    rsi = t109;

    // 0x1421150c1: xor r8, rsi
    r8 = t110;

    // 0x1421150ce: mov r9, r15
    r9 = v4159;

    // 0x1421150d1: xor r9, rsi
    r9 = t111;

    // 0x1421150d4: imul r9, rsi
    r9 = t112;

    // 0x1421150d8: mov rcx, r9
    rcx = v5594;

    // 0x1421150db: shr rcx, 0x3c
    rcx = t113;

    // 0x1421150df: mov rbx, r9
    rbx = v5594;

    // 0x1421150e2: shr rbx, 0x20
    rbx = t114;

    // 0x1421150e6: shr rbx, cl
    rbx = t115;

    // 0x1421150e9: xor rbx, r9
    rbx = t116;

    // 0x1421150ec: imul rbx, rsi
    rbx = t117;

    // 0x1421150f0: xor rbx, rax
    rbx = t118;

    // 0x1421150fd: xor rcx, rbx
    rcx = t119;

    // 0x142115100: mov rdi, rdx
    rdi = v5028;

    // 0x14211511a: sub r11, r13
    r11 = t120;

    // 0x142115121: or rcx, r8
    rcx = t121;

    // 0x142115124: sete bl
    rbx = t122;

    // 0x142115131: mov r8, r15
    r8 = v4159;

    // 0x142115134: xor r8, rsi
    r8 = t123;

    // 0x142115137: imul r8, rsi
    r8 = t124;

    // 0x14211513b: mov rcx, r8
    rcx = v5717;

    // 0x14211513e: shr rcx, 0x3c
    rcx = t125;

    // 0x142115142: mov r9, r8
    r9 = v5717;

    // 0x142115145: shr r9, 0x20
    r9 = t126;

    // 0x142115149: shr r9, cl
    r9 = t127;

    // 0x14211514c: xor r9, r8
    r9 = t128;

    // 0x14211514f: imul r9, rsi
    r9 = t129;

    // 0x142115156: xor r9, rax
    r9 = t130;

    // 0x14211516b: sete sil
    rsi = t131;

    // 0x142115175: mov rbx, rsi
    rbx = v5787;

    // 0x142115186: mov rsi, r15
    rsi = v4159;

    // 0x142115189: xor rsi, rdx
    rsi = t132;

    // 0x14211518c: imul rsi, rdx
    rsi = t133;

    // 0x142115190: mov rcx, rsi
    rcx = v5818;

    // 0x142115193: shr rcx, 0x3c
    rcx = t134;

    // 0x142115197: mov r8, rsi
    r8 = v5818;

    // 0x14211519a: shr r8, 0x20
    r8 = t135;

    // 0x14211519e: shr r8, cl
    r8 = t136;

    // 0x1421151a1: xor r8, rsi
    r8 = t137;

    // 0x1421151a4: imul r8, rdx
    r8 = t138;

    // 0x1421151a8: xor r8, rax
    r8 = t139;

    // 0x1421151ab: sub r8, r13
    r8 = t140;

    // 0x1421151b5: mov rax, r8
    rax = v5865;

    // 0x1421151b8: sub rax, r11
    rax = v5884;

    // 0x1421151c5: add rdx, rax
    rdx = t141;

    // 0x1421151d2: mov r9, r15
    r9 = v4159;

    // 0x1421151d5: xor r9, rsi
    r9 = t142;

    // 0x1421151d8: imul r9, rsi
    r9 = t143;

    // 0x1421151dc: mov rcx, r9
    rcx = v5915;

    // 0x1421151df: shr rcx, 0x3c
    rcx = t144;

    // 0x1421151e3: mov r8, r9
    r8 = v5915;

    // 0x1421151e6: shr r8, 0x20
    r8 = t145;

    // 0x1421151ea: shr r8, cl
    r8 = t146;

    // 0x1421151f1: lea r15, [r11 + r13]
    r15 = v5459;

    // 0x1421151f5: mov r12, r13
    r12 = v5459;

    // 0x142115209: sub r13, r15
    r13 = t147;

    // 0x14211520c: sub r13, rdx
    r13 = v5965;

    // 0x14211520f: xor r8, r9
    r8 = t148;

    // 0x142115212: imul r8, rsi
    r8 = t149;

    // 0x142115220: mov rbx, r10
    rbx = v5465;

    // 0x142115223: xor rbx, r9
    rbx = t150;

    // 0x142115226: imul rbx, r9
    rbx = t151;

    // 0x14211522a: mov rcx, rbx
    rcx = v6003;

    // 0x14211522d: shr rcx, 0x3c
    rcx = t152;

    // 0x142115231: mov rsi, rbx
    rsi = v6003;

    // 0x142115234: shr rsi, 0x20
    rsi = t153;

    // 0x142115238: shr rsi, cl
    rsi = t154;

    // 0x14211523b: xor rsi, rbx
    rsi = t155;

    // 0x14211523e: imul rsi, r9
    rsi = t156;

    // 0x142115242: xor r8, rsi
    r8 = t157;

    // 0x14211524f: xor r9, r8
    r9 = t158;

    // 0x14211525c: mov rbx, r10
    rbx = v5465;

    // 0x14211525f: xor rbx, r8
    rbx = t159;

    // 0x142115262: imul rbx, r8
    rbx = t160;

    // 0x142115266: mov rcx, rbx
    rcx = v6070;

    // 0x142115269: shr rcx, 0x3c
    rcx = t161;

    // 0x14211526d: mov r14, rbx
    r14 = v6070;

    // 0x142115270: shr r14, 0x20
    r14 = t162;

    // 0x142115274: shr r14, cl
    r14 = t163;

    // 0x142115277: xor r14, rbx
    r14 = t164;

    // 0x14211527a: imul r14, r8
    r14 = t165;

    // 0x14211527e: xor r14, rsi
    r14 = t166;

    // 0x14211528b: xor rcx, r14
    rcx = t167;

    // 0x142115290: mov rdi, qword ptr [rbp - 8]
    rdi = v4249;

    // 0x1421152a3: or rcx, r9
    rcx = t168;

    // 0x1421152a6: sete bl
    rbx = t169;

    // 0x1421152b3: mov r9, r10
    r9 = v5465;

    // 0x1421152b6: xor r9, r8
    r9 = t170;

    // 0x1421152b9: imul r9, r8
    r9 = t171;

    // 0x1421152bd: mov rcx, r9
    rcx = v6174;

    // 0x1421152c0: shr rcx, 0x3c
    rcx = t172;

    // 0x1421152c4: mov r14, r9
    r14 = v6174;

    // 0x1421152c7: shr r14, 0x20
    r14 = t173;

    // 0x1421152cb: shr r14, cl
    r14 = t174;

    // 0x1421152ce: xor r14, r9
    r14 = t175;

    // 0x1421152d1: imul r14, r8
    r14 = t176;

    // 0x1421152d8: xor r14, rsi
    r14 = t177;

    // 0x1421152eb: sete r8b
    r8 = t178;

    // 0x1421152ef: mov r14, r8
    r14 = v6245;

    // 0x1421152fc: mov rax, r10
    rax = v5465;

    // 0x1421152ff: xor rax, r8
    rax = t179;

    // 0x142115302: imul rax, r8
    rax = t180;

    // 0x142115306: mov rcx, rax
    rcx = v6260;

    // 0x142115309: shr rcx, 0x3c
    rcx = t181;

    // 0x14211530d: mov r9, rax
    r9 = v6260;

    // 0x142115310: shr r9, 0x20
    r9 = t182;

    // 0x142115314: shr r9, cl
    r9 = t183;

    // 0x142115321: xor r9, rax
    r9 = t184;

    // 0x142115324: imul r9, r8
    r9 = t185;

    // 0x142115328: xor r9, rsi
    r9 = t186;

    // 0x142115332: sub r9, r15
    r9 = t187;

    // 0x142115335: sub r9, rdx
    r9 = v6338;

    // 0x142115338: sub r9, r13
    r9 = v6346;

    // 0x142115345: add rsi, r9
    rsi = t188;

    // 0x142115348: mov r9, qword ptr [rbp - 0x18]
    r9 = v4960;

    // 0x14211535d: mov r8, qword ptr [rbp - 0x70]
    r8 = v4609;

    // 0x142115368: mov rcx, r8
    rcx = v6403;

    // 0x14211536f: mov rax, r8
    rax = v6403;

    // 0x142115388: mov rcx, rax
    rcx = v6443;

    // 0x14211538b: sub rcx, r15
    rcx = t189;

    // 0x142115392: sub rcx, rdx
    rcx = v6463;

    // 0x142115395: sub rcx, r13
    rcx = v6475;

    // 0x142115398: sub rcx, rsi
    rcx = v6483;

    // 0x1421153a5: add rax, rcx
    rax = t190;

    // 0x1421153a8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4146;

    // 0x1421153ac: add rcx, r12
    rcx = t191;

    // 0x1421153b3: add r11, rcx
    r11 = v6511;

    // 0x1421153b6: add r11, rdx
    r11 = v6530;

    // 0x1421153b9: add r11, r13
    r11 = v6538;

    // 0x1421153bc: add r11, rsi
    r11 = v6546;

    // 0x1421153cd: add r11, rcx
    r11 = t192;

    // 0x1421153d0: add r11, rax
    r11 = v6568;

    // 0x1421153da: mov edx, r10d
    rdx = t193;

    // 0x1421153dd: and edx, 0xff80000
    rdx = t194;

    // 0x1421153e3: mov rax, r10
    rax = v5465;

    // 0x1421153e6: shr rax, 0x1c
    rax = t195;

    // 0x1421153ea: shl eax, 9
    rax = t196;

    // 0x1421153ed: shr edx, 0x13
    rdx = t197;

    // 0x1421153f0: or edx, eax
    rdx = t198;

    // 0x1421153f6: mov esi, r10d
    rsi = t199;

    // 0x1421153f9: and esi, 0x3fff
    rsi = t200;

    // 0x1421153ff: shl esi, 9
    rsi = t201;

    // 0x142115402: mov ebx, r10d
    rbx = t202;

    // 0x142115405: shl ebx, 9
    rbx = t203;

    // 0x142115408: and ebx, 0xf800000
    rbx = t204;

    // 0x14211540e: or ebx, esi
    rbx = t205;

    // 0x142115416: mov r9, qword ptr [rbp - 0x10]
    r9 = v4324;

    // 0x14211541a: mov ecx, r9d
    rcx = t206;

    // 0x14211541d: and ecx, r13d
    rcx = t207;

    // 0x142115420: add ecx, ecx
    rcx = t208;

    // 0x142115422: lea eax, [r9 + r13]
    rax = t209;

    // 0x14211542c: and eax, r14d
    rax = t210;

    // 0x14211542f: neg ecx
    rcx = t211;

    // 0x142115431: lea edi, [r9 + rcx]
    rdi = t212;

    // 0x142115435: add edi, 0x65c0027
    rdi = t213;

    // 0x14211543b: and edi, r14d
    rdi = t214;

    // 0x14211543e: shr r9, 0x1d
    r9 = t215;

    // 0x142115442: mov r12d, r9d
    r12 = t216;

    // 0x142115445: and r12d, r14d
    r12 = t217;

    // 0x142115448: mov r10d, ebx
    r10 = t205;

    // 0x14211544b: shr r10d, 1
    r10 = t218;

    // 0x142115450: adc edx, 0
    rdx = t219;

    // 0x142115453: mov r15d, edx
    r15 = t219;

    // 0x142115456: shl r15d, 0x1b
    r15 = t220;

    // 0x14211545a: or r15d, r10d
    r15 = t221;

    // 0x14211545d: lea r10d, [r9 + r15]
    r10 = t222;

    // 0x142115461: mov r8d, r10d
    r8 = t222;

    // 0x142115464: and r8d, r14d
    r8 = t223;

    // 0x14211546c: setb sil
    rsi = t224;

    // 0x142115470: and r15d, r9d
    r15 = t225;

    // 0x142115473: sub r10d, r15d
    r10 = t226;

    // 0x142115476: mov ebx, r10d
    rbx = t226;

    // 0x142115479: and ebx, r14d
    rbx = t227;

    // 0x14211547c: lea r15d, [r10 + rsi]
    r15 = t228;

    // 0x142115480: add r10d, r10d
    r10 = t229;

    // 0x142115483: and r10d, 0xbc20fa2
    r10 = t230;

    // 0x14211548f: seta r13b
    r13 = t231;

    // 0x142115493: mov rax, qword ptr [rbp - 0x28]
    rax = v4577;

    // 0x142115497: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4837;

    // 0x14211549e: add rax, rcx
    rax = v6919;

    // 0x1421154aa: add eax, r15d
    rax = t232;

    // 0x1421154ad: mov r11d, eax
    r11 = t232;

    // 0x1421154b0: sub eax, r13d
    rax = t233;

    // 0x1421154b3: sub eax, r10d
    rax = t234;

    // 0x1421154b6: mov r9d, eax
    r9 = t234;

    // 0x1421154b9: shl rax, 0x1d
    rax = t235;

    // 0x1421154bd: or rdi, rax
    rdi = t236;

    // 0x1421154c0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4324;

    // 0x1421154c4: shr rcx, 0x3a
    rcx = t237;

    // 0x1421154c8: shr edx, 2
    rdx = t238;

    // 0x1421154cb: lea eax, [rdx + rcx]
    rax = t239;

    // 0x1421154ce: and dl, cl
    rdx = t240;

    // 0x1421154d0: sub al, dl
    rax = t241;

    // 0x1421154d2: and r11d, r14d
    r11 = t242;

    // 0x1421154d5: and r9d, r14d
    r9 = t243;

    // 0x1421154db: adc al, 0
    rax = t244;

    // 0x1421154dd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5116;

    // 0x1421154e4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5348;

    // 0x1421154eb: mov r12, qword ptr [rbp - 0x28]
    r12 = v6923;

    // 0x1421154fb: setb cl
    rcx = t245;

    // 0x142115505: sete dl
    rdx = t246;

    // 0x142115508: and sil, dl
    rsi = t247;

    // 0x14211550b: or sil, cl
    rsi = t248;

    // 0x14211550e: mov ecx, ebx
    rcx = t227;

    // 0x142115510: shr ecx, 0x1c
    rcx = t249;

    // 0x142115516: sbb al, 0
    rax = t250;

    // 0x142115518: lea edx, [rax + rax]
    rdx = t251;

    // 0x14211551b: or cl, dl
    rcx = t252;

    // 0x14211551d: and cl, 0x29
    rcx = t253;

    // 0x142115520: or r10d, r13d
    r10 = t254;

    // 0x142115523: neg r10d
    r10 = t255;

    // 0x14211552d: sete dl
    rdx = t256;

    // 0x142115530: and r13b, dl
    r13 = t257;

    // 0x142115536: seta dl
    rdx = t258;

    // 0x142115539: or dl, r13b
    rdx = t259;

    // 0x14211553c: add dl, cl
    rdx = t260;

    // 0x14211553e: add al, sil
    rax = t261;

    // 0x142115541: sub al, dl
    rax = t262;

    // 0x142115543: add al, 0x14
    rax = t263;

    // 0x142115545: movzx eax, al
    rax = t264;

    // 0x142115548: shl rax, 0x3a
    rax = t265;

    // 0x142115556: and rdi, rcx
    rdi = t266;

    // 0x142115559: or rdi, rax
    rdi = t267;

    // 0x14211555c: mov rax, qword ptr [rbp - 0x48]
    rax = v5028;

    // 0x142115568: or rcx, qword ptr [rbp - 0x30]
    rcx = v4219;

    // 0x14211556c: mov r13, qword ptr [rbp - 0x18]
    r13 = v6374;

    // 0x142115570: or r13, qword ptr [rbp - 0x40]
    r13 = v6291;

    // 0x142115574: or rcx, r13
    rcx = v7273;

    // 0x14211557b: mov rax, qword ptr [rbp - 0x38]
    rax = v5465;

    // 0x14211557f: sub rax, rdi
    rax = t268;

    // 0x142115582: imul rax, rcx
    rax = v7309;

    // 0x142115586: add rax, rdi
    rax = t269;

    // 0x14211558d: mov r11, qword ptr [rbp - 0x58]
    r11 = v5787;

    // 0x142115591: or r11, qword ptr [rbp - 0x68]
    r11 = v5665;

    // 0x142115595: mov r10, r11
    r10 = v7342;

    // 0x142115598: or r10, qword ptr [rbp - 0x50]
    r10 = v6137;

    // 0x14211559c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4161;

    // 0x1421155b6: add rsi, qword ptr [rbp - 0xc8]
    rsi = v4435;

    // 0x1421155cf: add r10, rax
    r10 = v7386;

    // 0x1421155dc: mov r12, qword ptr [rbp - 0x70]
    r12 = v4609;

    // 0x1421155e0: mov r9, r12
    r9 = v7400;

    // 0x1421155ea: mov rcx, r9
    rcx = v7411;

    // 0x1421155f1: mov rdi, r9
    rdi = v7411;

    // 0x142115605: mov rbx, r12
    rbx = v7400;

    // 0x14211560f: mov rcx, rbx
    rcx = v7451;

    // 0x142115616: mov r15, rbx
    r15 = v7451;

    // 0x142115656: mov r9, rdx
    r9 = v7358;

    // 0x14211565d: mov r8, rcx
    r8 = v7520;

    // 0x14211568f: mov r14, qword ptr [rbp - 0x88]
    r14 = v6576;

    // 0x142115696: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2673;

    // 0x1421156a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7321;

    // 0x1421156ec: add rcx, rsi
    rcx = v7372;

    // 0x142115700: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5028;

    // 0x14211574e: add rdi, r11
    rdi = v7834;

    // 0x142115751: mov r8, qword ptr [rbp - 0x50]
    r8 = v6137;

    // 0x142115759: sub r11, rdi
    r11 = v7830;

    // 0x142115766: add rdx, r11
    rdx = v7858;

    // 0x142115774: or r13, r8
    r13 = v7844;

    // 0x142115777: mov r8, qword ptr [rbp - 0x10]
    r8 = v4324;

    // 0x14211577b: sub r8, r12
    r8 = t270;

    // 0x14211577e: imul r8, qword ptr [rbp - 0x30]
    r8 = v7889;

    // 0x142115783: add r8, r12
    r8 = t271;

    // 0x142115786: mov r10, r8
    r10 = v7901;

    // 0x142115789: mov r8, r12
    r8 = v7400;

    // 0x14211578c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4176;

    // 0x142115793: sub r8, r9
    r8 = v7911;

    // 0x14211579a: add r13, r9
    r13 = v7913;

    // 0x1421157b5: add r8, qword ptr [rbp - 0xa0]
    r8 = t272;

    // 0x1421157bc: mov r10, qword ptr [rbp - 0x80]
    r10 = v4146;

    // 0x1421157c3: sub r10, rcx
    r10 = v7969;

    // 0x1421157c6: add r8, r10
    r8 = t273;

    // 0x1421157dc: sub r10, r8
    r10 = v7977;

    // 0x1421157e7: add rcx, rax
    rcx = v7784;

    // 0x1421157ea: add rcx, r8
    rcx = v8027;

    // 0x1421157fa: add rax, r9
    rax = v8045;

    // 0x142115809: sub rax, qword ptr [rbp - 0x90]
    rax = t274;

    // 0x142115815: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5865;

    // 0x14211581c: sub r8, rax
    r8 = v8086;

    // 0x142115829: add rcx, r8
    rcx = t275;

    // 0x142115831: mov r8, qword ptr [rbp - 0x78]
    r8 = v4163;

    // 0x142115835: mov r9, qword ptr [rbp - 8]
    r9 = v6511;

    // 0x142115839: add r9, r8
    r9 = t276;

    // 0x14211583c: add r9, rax
    r9 = v8114;

    // 0x142115849: add rax, r9
    rax = t277;

    // 0x14211584c: add rax, rcx
    rax = v8132;

    // 0x142115856: add rsi, r8
    rsi = v8110;

    // 0x142115859: add rsi, rdi
    rsi = v8159;

    // 0x14211585c: add rsi, rdx
    rsi = v8167;

    // 0x14211586c: add rax, r14
    rax = t278;

    // 0x14211586f: mov r12, r15
    r12 = v7659;

    // 0x142115879: pop rbp
    rbp = v4119;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v8053;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8140;

    // 0x14038d534: mov rsp, r12
    rsp = v8201;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t279;
    zmm0 = t280;
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;

    // 0x14038d56b: mov r12, rsp
    r12 = v9023;

    // 0x1414db5d6: mov rax, qword ptr [r12]
    rax = v7657;

    // 0x1414db5e4: add rcx, rax
    rcx = t289;

    // 0x1414db5f5: add rdx, rax
    rdx = t290;

    // 0x1414db600: add rcx, qword ptr [r12 + 0xc0]
    rcx = t291;

    // 0x1414db612: add rax, rcx
    rax = t292;

    // 0x14022a846: mov rbp, rsp
    rbp = v9115;

    // 0x14022a861: mov r11, qword ptr [r12 + 0x198]
    r11 = v9076;

    // 0x14022a873: xor rcx, r11
    rcx = t293;

    // 0x14022a885: seta dil
    rdi = t294;

    // 0x14022a889: add rcx, rsi
    rcx = t295;

    // 0x14022a890: sub rdx, rcx
    rdx = t296;

    // 0x14022a89d: add rsi, rdx
    rsi = t297;

    // 0x14022a8a0: imul rsi, rdi
    rsi = t298;

    // 0x14022a8a4: mov r15, rdi
    r15 = v9180;

    // 0x14022a8a7: add rsi, rcx
    rsi = t299;

    // 0x14022a8b8: xor rsi, r11
    rsi = t300;

    // 0x14022a8cb: add rdx, rsi
    rdx = t301;

    // 0x14022a8d2: adc rcx, -1
    rcx = t302;

    // 0x14022a8d6: mov r14, rcx
    r14 = v9283;

    // 0x14022a8e7: mov rdi, rax
    rdi = v9150;

    // 0x14022a8ea: xor rdi, rsi
    rdi = v9304;

    // 0x14022a8f1: mov rcx, rdi
    rcx = v9315;

    // 0x14022a8f8: mov rdx, rdi
    rdx = v9315;

    // 0x14022a913: mov rdi, rax
    rdi = v9150;

    // 0x14022a916: xor rdi, rsi
    rdi = v9355;

    // 0x14022a91d: mov rcx, rdi
    rcx = v9366;

    // 0x14022a924: mov r8, rdi
    r8 = v9366;

    // 0x14022a94f: mov r9, rax
    r9 = v9150;

    // 0x14022a952: xor r9, r8
    r9 = v9423;

    // 0x14022a959: mov rcx, r9
    rcx = v9434;

    // 0x14022a960: mov rdi, r9
    rdi = v9434;

    // 0x14022a97e: mov r9, rax
    r9 = v9150;

    // 0x14022a981: xor r9, r8
    r9 = v9481;

    // 0x14022a988: mov rcx, r9
    rcx = v9492;

    // 0x14022a98f: mov r10, r9
    r10 = v9492;

    // 0x14022a9d0: xor rax, r8
    rax = v9573;

    // 0x14022a9d7: mov rcx, rax
    rcx = v9582;

    // 0x14022a9de: mov r9, rax
    r9 = v9582;

    // 0x14022aa01: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14022aa1c: mov rsi, r10
    rsi = v9646;

    // 0x14022aa1f: xor rsi, rax
    rsi = t303;

    // 0x14022aa22: imul rsi, rax
    rsi = t304;

    // 0x14022aa26: mov rcx, rsi
    rcx = v9672;

    // 0x14022aa29: shr rcx, 0x3c
    rcx = t305;

    // 0x14022aa2d: mov r9, rsi
    r9 = v9672;

    // 0x14022aa30: shr r9, 0x20
    r9 = t306;

    // 0x14022aa34: shr r9, cl
    r9 = t307;

    // 0x14022aa37: xor r9, rsi
    r9 = t308;

    // 0x14022aa44: mov rdi, r10
    rdi = v9646;

    // 0x14022aa47: xor rdi, rsi
    rdi = t309;

    // 0x14022aa4a: imul rdi, rsi
    rdi = t310;

    // 0x14022aa4e: mov rcx, rdi
    rcx = v9719;

    // 0x14022aa51: shr rcx, 0x3c
    rcx = t311;

    // 0x14022aa55: mov r8, rdi
    r8 = v9719;

    // 0x14022aa58: shr r8, 0x20
    r8 = t312;

    // 0x14022aa5c: shr r8, cl
    r8 = t313;

    // 0x14022aa5f: imul r9, rax
    r9 = t314;

    // 0x14022aa63: xor r8, rdi
    r8 = t315;

    // 0x14022aa66: imul r8, rsi
    r8 = t316;

    // 0x14022aa6a: mov rax, qword ptr [r12]
    rax = v9055;

    // 0x14022aa6e: add rax, rbx
    rax = v9763;

    // 0x14022aa75: mov rdx, r11
    rdx = v9152;

    // 0x14022aa78: mov eax, edx
    rax = t317;

    // 0x14022aa7e: and eax, r15d
    rax = t318;

    // 0x14022aa81: mov r13, rax
    r13 = v9801;

    // 0x14022aa88: xor r8, r9
    r8 = t319;

    // 0x14022aa9a: sete cl
    rcx = t320;

    // 0x14022aa9d: mov r11d, ecx
    r11 = t321;

    // 0x14022aaad: mov rsi, r10
    rsi = v9646;

    // 0x14022aab0: xor rsi, rax
    rsi = t322;

    // 0x14022aab3: imul rsi, rax
    rsi = t323;

    // 0x14022aab7: mov rcx, rsi
    rcx = v9868;

    // 0x14022aaba: shr rcx, 0x3c
    rcx = t324;

    // 0x14022aabe: mov rdi, rsi
    rdi = v9868;

    // 0x14022aac1: shr rdi, 0x20
    rdi = t325;

    // 0x14022aac5: shr rdi, cl
    rdi = t326;

    // 0x14022aac8: xor rdi, rsi
    rdi = t327;

    // 0x14022aacb: imul rdi, rax
    rdi = t328;

    // 0x14022aacf: xor rdi, r9
    rdi = t329;

    // 0x14022aae1: sete sil
    rsi = t330;

    // 0x14022aaef: mov rdi, r10
    rdi = v9646;

    // 0x14022aaf2: xor rdi, rax
    rdi = t331;

    // 0x14022aaf5: imul rdi, rax
    rdi = t332;

    // 0x14022aaf9: mov rcx, rdi
    rcx = v9945;

    // 0x14022aafc: shr rcx, 0x3c
    rcx = t333;

    // 0x14022ab00: mov r8, rdi
    r8 = v9945;

    // 0x14022ab03: shr r8, 0x20
    r8 = t334;

    // 0x14022ab07: shr r8, cl
    r8 = t335;

    // 0x14022ab0a: xor r8, rdi
    r8 = t336;

    // 0x14022ab0d: imul r8, rax
    r8 = t337;

    // 0x14022ab11: mov eax, r11d
    rax = t321;

    // 0x14022ab14: and al, sil
    rax = t338;

    // 0x14022ab17: mov ecx, r15d
    rcx = t339;

    // 0x14022ab1a: and cl, al
    rcx = t340;

    // 0x14022ab1c: xor r8, r9
    r8 = t341;

    // 0x14022ab31: sete al
    rax = t342;

    // 0x14022ab37: movzx r11d, cl
    r11 = t343;

    // 0x14022ab3b: and r11d, eax
    r11 = t344;

    // 0x14022ab3e: mov rcx, r11
    rcx = v10037;

    // 0x14022ab41: or rcx, r13
    rcx = t345;

    // 0x14022ab52: imul rax, rcx
    rax = t346;

    // 0x14022ab60: add rdi, rax
    rdi = t347;

    // 0x14022ab63: movq xmm0, qword ptr [rbp - 0x10]
    zmm0 = t348;

    // 0x14022ab68: movq xmm1, r14
    zmm1 = t349;

    // 0x14022ab6d: punpcklqdq xmm0, xmm1
    zmm0 = t350;

    // 0x14022ab71: imul rdi, qword ptr [r12 + 0xa8]
    rdi = t351;

    // 0x14022ab94: mov r8, qword ptr [rbp - 0x40]
    r8 = v9216;

    // 0x14022ab9e: xor edx, 0x94245ff5
    rdx = t352;

    // 0x14022abae: xor r10, r15
    r10 = t353;

    // 0x14022abb1: imul r10, r15
    r10 = t354;

    // 0x14022abb5: mov rcx, r10
    rcx = v10137;

    // 0x14022abb8: shr rcx, 0x3c
    rcx = t355;

    // 0x14022abbc: mov r14, r10
    r14 = v10137;

    // 0x14022abbf: shr r14, 0x20
    r14 = t356;

    // 0x14022abc3: shr r14, cl
    r14 = t357;

    // 0x14022abc6: mov rcx, rdx
    rcx = v10121;

    // 0x14022abc9: add ecx, 0xeb48acf0
    rcx = t358;

    // 0x14022abdd: xor r14, r10
    r14 = t359;

    // 0x14022abe0: imul r14, r15
    r14 = t360;

    // 0x14022abe4: xor r14, r9
    r14 = t361;

    // 0x14022abf1: sub rdx, rbx
    rdx = v10204;

    // 0x14022abf4: sub r14, rbx
    r14 = v10197;

    // 0x14022abf7: mov r10, qword ptr [rbp - 0x18]
    r10 = v9801;

    // 0x14022abfb: imul rdx, r10
    rdx = t362;

    // 0x14022abff: sub r14, rdx
    r14 = t363;

    // 0x14022ac0c: add r9, r14
    r9 = t364;

    // 0x14022ac0f: imul r9, r11
    r9 = t365;

    // 0x14022ac13: mov r8, qword ptr [rbp - 0x38]
    r8 = v9765;

    // 0x14022ac17: add rdx, r8
    rdx = t366;

    // 0x14022ac24: add rcx, rdx
    rcx = t367;

    // 0x14022ac27: add rcx, r9
    rcx = t368;

    // 0x14022ac36: sub r13, qword ptr [rbp - 0x48]
    r13 = t369;

    // 0x14022ac44: sbb rax, rdx
    rax = t370;

    // 0x14022ac51: add rdi, r13
    rdi = t371;

    // 0x14022ac54: adc rax, rdx
    rax = t372;

    // 0x14022ac57: mov edx, dword ptr [rbp - 8]
    rdx = t373;

    // 0x14022ac5a: and edx, dword ptr [rbp - 0x28]
    rdx = t374;

    // 0x14022ac5d: and esi, dword ptr [rbp - 4]
    rsi = t375;

    // 0x14022ac60: and esi, edx
    rsi = t376;

    // 0x14022ac62: or esi, r10d
    rsi = t377;

    // 0x14022ac65: imul rax, rsi
    rax = t378;

    // 0x14022ac69: imul rdi, rsi
    rdi = t379;

    // 0x14022ac6d: add rdi, qword ptr [rbp - 0x10]
    rdi = t380;

    // 0x14022ac71: adc rax, qword ptr [rbp - 0x20]
    rax = t381;

    // 0x14022ac8f: add rax, r8
    rax = t382;

    // 0x14022aca4: imul rax, qword ptr [rbp - 0x30]
    rax = t383;

    // 0x14022aca9: add rax, qword ptr [rbp - 0x50]
    rax = t384;

    // 0x14022acb7: add rdx, rax
    rdx = t385;

    // 0x14022acba: add rdx, rcx
    rdx = t386;

    // 0x14022acc1: pop rbp
    rbp = v8211;

    // 0x1403b284b: mov rsp, r12
    rsp = v9032;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7672;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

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
    zmm0 = t387;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7909;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b285b: ret
    rsp = 0x7fff001ff050;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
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
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14039f18e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142aba102: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142aba113: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14022a845: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14022a855: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14022a882: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe0b2d80a134728fa;

    // 0x14022a8aa: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2871;

    // 0x14022a8bb: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2892;

    // 0x14022a8ce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2919;

    // 0x14022a8d9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2938;

    // 0x14022a9fe: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcd8114253c801bfb;

    // 0x14022aa71: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3420;

    // 0x14022aa7a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2869;

    // 0x14022aa84: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3454;

    // 0x14022aa97: cmp r8, rax
    *(bytes<0>*)<sym> = t472;

    // 0x14022aa9d: mov r11d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x14022aaa0: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = t473;

    // 0x14022aade: cmp rdi, rax
    *(bytes<0>*)<sym> = t474;

    // 0x14022ab29: cmp r8, rax
    *(bytes<0>*)<sym> = t475;

    // 0x14022ab34: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2c = t476;
    *(uint32_t*)0x7fff001fee2c = t477;

    // 0x14022ab44: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3695;

    // 0x14022ab98: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x14032bce7 = 0x0;
    *(uint8_t*)0x14032bce6 = 0x0;
    *(uint8_t*)0x14032bce5 = 0x0;
    *(uint8_t*)0x14032bce4 = 0x0;
    *(uint8_t*)0x14032bce3 = 0x0;
    *(uint8_t*)0x14032bce2 = 0x0;
    *(uint8_t*)0x14032bce1 = 0x0;
    *(uint8_t*)0x14032bce0 = 0x0;
    *(uint8_t*)0x14032bcdf = 0x0;
    *(uint8_t*)0x14032bcde = 0x0;
    *(uint8_t*)0x14032bcdd = 0x0;
    *(uint8_t*)0x14032bcdc = 0x0;
    *(uint128_t*)0x14032bcd8 = 0x0;

    // 0x14022abd9: mov dword ptr [rdx + r8], ecx
    *(uint8_t*)0x14032bcdb = 0x0;
    *(uint8_t*)0x14032bcda = 0x0;
    *(uint8_t*)0x14032bcd9 = 0x0;
    *(uint32_t*)0x14032bcd8 = 0x0;

    // 0x14022ac2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v3914;

    // 0x14022ac2e: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v3735;

    // 0x14022ac57: mov edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t473;

    // 0x14022ac5d: and esi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t478;

    // 0x14022ac75: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v4028;

    // 0x14022ac7d: mov qword ptr [r12 + 0x160], rdi
    *(uint64_t*)0x7fff001fefa0 = v4020;

    // 0x14022ac92: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v4060;

    // 0x142114be3: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v4119;

    // 0x142114bf2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0xa5;
    *(uint8_t*)0x7fff001fedb5 = 0xaa;
    *(uint8_t*)0x7fff001fedb4 = 0x4f;
    *(uint8_t*)0x7fff001fedb3 = 0xf5;
    *(uint8_t*)0x7fff001fedb2 = 0x38;
    *(uint8_t*)0x7fff001fedb1 = 0x85;
    *(uint64_t*)0x7fff001fedb0 = v4146;

    // 0x142114c0b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v4163;

    // 0x142114c17: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4176;

    // 0x142114c26: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142114c39: cmp r13, rax
    *(bytes<0>*)<sym> = 0x76f78aa70c6f7019;

    // 0x142114c3f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4219;

    // 0x142114c50: cmp r13, rax
    *(bytes<0>*)<sym> = 0x76f78aa70c6f701a;

    // 0x142114c71: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xdf;
    *(uint8_t*)0x7fff001fedd6 = 0x50;
    *(uint8_t*)0x7fff001fedd5 = 0x30;
    *(uint8_t*)0x7fff001fedd4 = 0xa2;
    *(uint8_t*)0x7fff001fedd3 = 0xa6;
    *(uint8_t*)0x7fff001fedd2 = 0x88;
    *(uint8_t*)0x7fff001fedd1 = 0x90;
    *(uint64_t*)0x7fff001fedd0 = v4161;

    // 0x142114cab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v4324;

    // 0x142114caf: mov qword ptr [rcx + r11], rdx
    *(uint64_t*)0x7fff001fed50 = v4302;

    // 0x142114cf3: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4249;

    // 0x142114d24: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4435;

    // 0x142114d35: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x40;

    // 0x142114d4a: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142114d4f: mov qword ptr [rdx + r11], rdi
    *(uint8_t*)0x7fff001fed57 = 0x2a;
    *(uint8_t*)0x7fff001fed56 = 0x65;
    *(uint8_t*)0x7fff001fed55 = 0x5f;
    *(uint8_t*)0x7fff001fed54 = 0x37;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0x3d;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v4281;

    // 0x142114d77: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa02eb2e7d2caeec4;

    // 0x142114dfa: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x2a;
    *(uint8_t*)0x7fff001fedc6 = 0x65;
    *(uint8_t*)0x7fff001fedc5 = 0x5f;
    *(uint8_t*)0x7fff001fedc4 = 0x37;
    *(uint8_t*)0x7fff001fedc3 = 0xcb;
    *(uint8_t*)0x7fff001fedc2 = 0x3d;
    *(uint8_t*)0x7fff001fedc1 = 0xbd;
    *(uint64_t*)0x7fff001fedc0 = v4609;

    // 0x142114e23: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4694;

    // 0x142114e37: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v4577;

    // 0x142114e42: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4837;

    // 0x142114e9c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x64c309ec0869d588;

    // 0x142114ea9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4960;

    // 0x142114f37: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5116;

    // 0x142114ffd: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5348;

    // 0x142115045: cmp r14, rax
    *(bytes<0>*)<sym> = t493;

    // 0x142115052: and r13d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x142115103: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x58;
    *(uint8_t*)0x7fff001fedee = 0x12;
    *(uint8_t*)0x7fff001feded = 0xbf;
    *(uint8_t*)0x7fff001fedec = 0x36;
    *(uint8_t*)0x7fff001fedeb = 0x96;
    *(uint8_t*)0x7fff001fedea = 0x7d;
    *(uint8_t*)0x7fff001fede9 = 0xa3;
    *(uint64_t*)0x7fff001fede8 = v5028;

    // 0x14211510c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5665;

    // 0x142115163: cmp r9, rcx
    *(bytes<0>*)<sym> = t495;

    // 0x142115178: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5787;

    // 0x1421151ae: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t496;
    *(uint8_t*)0x7fff001fed7e = t497;
    *(uint8_t*)0x7fff001fed7d = t498;
    *(uint8_t*)0x7fff001fed7c = t499;
    *(uint8_t*)0x7fff001fed7b = t500;
    *(uint8_t*)0x7fff001fed7a = t501;
    *(uint8_t*)0x7fff001fed79 = t502;
    *(uint64_t*)0x7fff001fed78 = v5865;

    // 0x1421151f8: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t503;
    *(uint8_t*)0x7fff001feda6 = t504;
    *(uint8_t*)0x7fff001feda5 = t505;
    *(uint8_t*)0x7fff001feda4 = t506;
    *(uint8_t*)0x7fff001feda3 = t507;
    *(uint8_t*)0x7fff001feda2 = t508;
    *(uint8_t*)0x7fff001feda1 = t509;
    *(uint64_t*)0x7fff001feda0 = v5459;

    // 0x14211529b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6137;

    // 0x1421152e8: cmp r14, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x14211531d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6291;

    // 0x14211532b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t511;
    *(uint8_t*)0x7fff001fed96 = t512;
    *(uint8_t*)0x7fff001fed95 = t513;
    *(uint8_t*)0x7fff001fed94 = t514;
    *(uint8_t*)0x7fff001fed93 = t515;
    *(uint8_t*)0x7fff001fed92 = t516;
    *(uint8_t*)0x7fff001fed91 = t517;
    *(uint64_t*)0x7fff001fed90 = v6320;

    // 0x14211534f: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6374;

    // 0x142115384: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6443;

    // 0x1421153af: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t518;
    *(uint8_t*)0x7fff001fee2e = t519;
    *(uint8_t*)0x7fff001fee2d = t520;
    *(uint8_t*)0x7fff001fee2c = t521;
    *(uint8_t*)0x7fff001fee2b = t522;
    *(uint8_t*)0x7fff001fee2a = t523;
    *(uint8_t*)0x7fff001fee29 = t524;
    *(uint64_t*)0x7fff001fee28 = v6511;

    // 0x1421153d3: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v6576;

    // 0x1421153da: mov edx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x1421153dd: and edx, 0xff80000
    *(bytes<0>*)<sym> = t533;

    // 0x1421153ea: shl eax, 9
    *(bytes<0>*)<sym> = t534;

    // 0x1421153ed: shr edx, 0x13
    *(bytes<0>*)<sym> = t535;

    // 0x1421153f0: or edx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1421153f2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t537;
    *(uint8_t*)0x7fff001fedfe = t538;
    *(uint8_t*)0x7fff001fedfd = t539;
    *(uint8_t*)0x7fff001fedfc = t540;
    *(uint8_t*)0x7fff001fedfb = t541;
    *(uint8_t*)0x7fff001fedfa = t542;
    *(uint8_t*)0x7fff001fedf9 = t543;
    *(uint64_t*)0x7fff001fedf8 = v5465;

    // 0x1421153f6: mov esi, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x1421153f9: and esi, 0x3fff
    *(bytes<0>*)<sym> = t544;

    // 0x1421153ff: shl esi, 9
    *(bytes<0>*)<sym> = t545;

    // 0x142115402: mov ebx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x142115405: shl ebx, 9
    *(bytes<0>*)<sym> = t546;

    // 0x142115408: and ebx, 0xf800000
    *(bytes<0>*)<sym> = t547;

    // 0x14211540e: or ebx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x14211541a: mov ecx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x14211541d: and ecx, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x142115420: add ecx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x142115422: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t552;

    // 0x14211542c: and eax, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x14211542f: neg ecx
    *(bytes<0>*)<sym> = t554;

    // 0x142115431: lea edi, [r9 + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x142115435: add edi, 0x65c0027
    *(bytes<0>*)<sym> = t556;

    // 0x14211543b: and edi, r14d
    *(bytes<0>*)<sym> = t557;

    // 0x142115442: mov r12d, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x142115445: and r12d, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x14211544b: shr r10d, 1
    *(bytes<0>*)<sym> = t560;

    // 0x14211544e: cmp ebx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x142115450: adc edx, 0
    *(bytes<0>*)<sym> = t562;

    // 0x142115456: shl r15d, 0x1b
    *(bytes<0>*)<sym> = t563;

    // 0x14211545a: or r15d, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x14211545d: lea r10d, [r9 + r15]
    *(bytes<0>*)<sym> = t565;

    // 0x142115464: and r8d, r14d
    *(bytes<0>*)<sym> = t566;

    // 0x142115469: cmp eax, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x142115470: and r15d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x142115473: sub r10d, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x142115479: and ebx, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x14211547c: lea r15d, [r10 + rsi]
    *(bytes<0>*)<sym> = t571;

    // 0x142115480: add r10d, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x142115483: and r10d, 0xbc20fa2
    *(bytes<0>*)<sym> = t573;

    // 0x14211548d: cmp edi, eax
    *(bytes<0>*)<sym> = t574;

    // 0x1421154a1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v6923;

    // 0x1421154aa: add eax, r15d
    *(bytes<0>*)<sym> = t575;

    // 0x1421154b0: sub eax, r13d
    *(bytes<0>*)<sym> = t576;

    // 0x1421154b3: sub eax, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1421154c8: shr edx, 2
    *(bytes<0>*)<sym> = t578;

    // 0x1421154cb: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x1421154d2: and r11d, r14d
    *(bytes<0>*)<sym> = t580;

    // 0x1421154d5: and r9d, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x1421154d8: cmp r8d, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x1421154ef: mov qword ptr [rdx + r12], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v7056;

    // 0x1421154f8: cmp r11d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x1421154fe: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t584;

    // 0x142115510: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t585;

    // 0x142115513: cmp r8d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x142115518: lea edx, [rax + rax]
    *(bytes<0>*)<sym> = t587;

    // 0x142115520: or r10d, r13d
    *(bytes<0>*)<sym> = t588;

    // 0x142115523: neg r10d
    *(bytes<0>*)<sym> = t589;

    // 0x142115526: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t590;

    // 0x142115533: cmp r9d, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x142115545: movzx eax, al
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x142115577: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7289;

    // 0x142115589: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t594;
    *(uint8_t*)0x7fff001fedfe = t595;
    *(uint8_t*)0x7fff001fedfd = t596;
    *(uint8_t*)0x7fff001fedfc = t597;
    *(uint8_t*)0x7fff001fedfb = t598;
    *(uint8_t*)0x7fff001fedfa = t599;
    *(uint8_t*)0x7fff001fedf9 = t600;
    *(uint64_t*)0x7fff001fedf8 = v7321;

    // 0x14211566c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xf9777000;

    // 0x14211568c: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x57e7aeb;

    // 0x14211569d: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = t601;
    *(uint8_t*)0x7fff001fee46 = t602;
    *(uint8_t*)0x7fff001fee45 = t603;
    *(uint8_t*)0x7fff001fee44 = t604;
    *(uint8_t*)0x7fff001fee43 = t605;
    *(uint8_t*)0x7fff001fee42 = t606;
    *(uint8_t*)0x7fff001fee41 = t607;
    *(uint64_t*)0x7fff001fee40 = v7657;

    // 0x1421156a4: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v7672;

    // 0x1421156ab: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1a818515;

    // 0x1421156ef: mov qword ptr [r15 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v7761;

    // 0x14211579d: mov qword ptr [r15 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v7927;

    // 0x1421157a4: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t615;
    *(uint8_t*)0x7fff001fefb6 = t616;
    *(uint8_t*)0x7fff001fefb5 = t617;
    *(uint8_t*)0x7fff001fefb4 = t618;
    *(uint8_t*)0x7fff001fefb3 = t619;
    *(uint8_t*)0x7fff001fefb2 = t620;
    *(uint8_t*)0x7fff001fefb1 = t621;
    *(uint64_t*)0x7fff001fefb0 = v7909;

    // 0x1421157fd: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8053;

    // 0x14211584f: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t622;
    *(uint8_t*)0x7fff001fefe6 = t623;
    *(uint8_t*)0x7fff001fefe5 = t624;
    *(uint8_t*)0x7fff001fefe4 = t625;
    *(uint8_t*)0x7fff001fefe3 = t626;
    *(uint8_t*)0x7fff001fefe2 = t627;
    *(uint8_t*)0x7fff001fefe1 = t628;
    *(uint64_t*)0x7fff001fefe0 = v8140;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v8215;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t629;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v7947;
    *(uint8_t*)0x7fff001feffe = v7948;
    *(uint8_t*)0x7fff001feffd = v7949;
    *(uint8_t*)0x7fff001feffc = v7950;
    *(uint8_t*)0x7fff001feffb = v7951;
    *(uint8_t*)0x7fff001feffa = v7952;
    *(uint8_t*)0x7fff001feff9 = v7953;
    *(uint128_t*)0x7fff001feff8 = v8301;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v8362;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t631;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2535;
    *(uint8_t*)0x7fff001fefb6 = v2536;
    *(uint8_t*)0x7fff001fefb5 = v2537;
    *(uint8_t*)0x7fff001fefb4 = v2538;
    *(uint8_t*)0x7fff001fefb3 = v2539;
    *(uint8_t*)0x7fff001fefb2 = v2540;
    *(uint8_t*)0x7fff001fefb1 = v2541;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v8453;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t632;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v8514;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t633;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v7936;
    *(uint8_t*)0x7fff001fef7e = v7937;
    *(uint8_t*)0x7fff001fef7d = v7938;
    *(uint8_t*)0x7fff001fef7c = v7939;
    *(uint8_t*)0x7fff001fef7b = v7940;
    *(uint8_t*)0x7fff001fef7a = v7941;
    *(uint8_t*)0x7fff001fef79 = v7942;
    *(uint128_t*)0x7fff001fef78 = v8545;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t634;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2450;
    *(uint8_t*)0x7fff001fef76 = v2451;
    *(uint8_t*)0x7fff001fef75 = v2452;
    *(uint8_t*)0x7fff001fef74 = v2453;
    *(uint8_t*)0x7fff001fef73 = v2454;
    *(uint8_t*)0x7fff001fef72 = v2455;
    *(uint8_t*)0x7fff001fef71 = v2456;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v8576;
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
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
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
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t635;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v8757;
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
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t636;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v8848;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t637;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v2124;
    *(uint8_t*)0x7fff001feebe = v2125;
    *(uint8_t*)0x7fff001feebd = v2126;
    *(uint8_t*)0x7fff001feebc = v2127;
    *(uint8_t*)0x7fff001feebb = v2128;
    *(uint8_t*)0x7fff001feeba = v2129;
    *(uint8_t*)0x7fff001feeb9 = v2130;
    *(uint128_t*)0x7fff001feeb8 = v8909;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t638;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v7675;
    *(uint8_t*)0x7fff001fee96 = v7676;
    *(uint8_t*)0x7fff001fee95 = v7677;
    *(uint8_t*)0x7fff001fee94 = v7678;
    *(uint8_t*)0x7fff001fee93 = v7679;
    *(uint8_t*)0x7fff001fee92 = v7680;
    *(uint8_t*)0x7fff001fee91 = v7681;
    *(uint8_t*)0x7fff001fee8f = v7662;
    *(uint8_t*)0x7fff001fee8e = v7663;
    *(uint8_t*)0x7fff001fee8d = v7664;
    *(uint8_t*)0x7fff001fee8c = v7665;
    *(uint8_t*)0x7fff001fee8b = v7666;
    *(uint8_t*)0x7fff001fee8a = v7667;
    *(uint8_t*)0x7fff001fee89 = v7668;
    *(uint128_t*)0x7fff001fee88 = v9000;

    // 0x1414db5e7: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t639;
    *(uint8_t*)0x7fff001fee8e = t640;
    *(uint8_t*)0x7fff001fee8d = t641;
    *(uint8_t*)0x7fff001fee8c = t642;
    *(uint8_t*)0x7fff001fee8b = t643;
    *(uint8_t*)0x7fff001fee8a = t644;
    *(uint8_t*)0x7fff001fee89 = t645;
    *(uint64_t*)0x7fff001fee88 = v9055;

    // 0x1414db5f8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t646;
    *(uint8_t*)0x7fff001ff026 = t647;
    *(uint8_t*)0x7fff001ff025 = t648;
    *(uint8_t*)0x7fff001ff024 = t649;
    *(uint8_t*)0x7fff001ff023 = t650;
    *(uint8_t*)0x7fff001ff022 = t651;
    *(uint8_t*)0x7fff001ff021 = t652;
    *(uint64_t*)0x7fff001ff020 = v9076;

    // 0x14022a845: push rbp
    *(uint8_t*)0x7fff001fee77 = t653;
    *(uint8_t*)0x7fff001fee76 = t654;
    *(uint8_t*)0x7fff001fee75 = t655;
    *(uint8_t*)0x7fff001fee74 = t656;
    *(uint8_t*)0x7fff001fee73 = t657;
    *(uint8_t*)0x7fff001fee72 = t658;
    *(uint8_t*)0x7fff001fee71 = t659;
    *(uint64_t*)0x7fff001fee70 = v8211;

    // 0x14022a855: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v9137;

    // 0x14022a882: cmp r11, rdx
    *(bytes<0>*)<sym> = t660;

    // 0x14022a8aa: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee37 = t661;
    *(uint8_t*)0x7fff001fee36 = t662;
    *(uint8_t*)0x7fff001fee35 = t663;
    *(uint8_t*)0x7fff001fee34 = t664;
    *(uint8_t*)0x7fff001fee33 = t665;
    *(uint8_t*)0x7fff001fee32 = t666;
    *(uint8_t*)0x7fff001fee31 = t667;
    *(uint64_t*)0x7fff001fee30 = v9216;

    // 0x14022a8bb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fee2f = t668;
    *(uint8_t*)0x7fff001fee2e = t669;
    *(uint8_t*)0x7fff001fee2d = t670;
    *(uint8_t*)0x7fff001fee2c = t671;
    *(uint8_t*)0x7fff001fee2b = t672;
    *(uint8_t*)0x7fff001fee2a = t673;
    *(uint8_t*)0x7fff001fee29 = t674;
    *(uint64_t*)0x7fff001fee28 = v9237;

    // 0x14022a8ce: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee67 = t675;
    *(uint8_t*)0x7fff001fee66 = t676;
    *(uint8_t*)0x7fff001fee65 = t677;
    *(uint8_t*)0x7fff001fee64 = t678;
    *(uint8_t*)0x7fff001fee63 = t679;
    *(uint8_t*)0x7fff001fee62 = t680;
    *(uint8_t*)0x7fff001fee61 = t681;
    *(uint64_t*)0x7fff001fee60 = v9264;

    // 0x14022a8d9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee57 = t682;
    *(uint8_t*)0x7fff001fee56 = t683;
    *(uint8_t*)0x7fff001fee55 = t684;
    *(uint8_t*)0x7fff001fee54 = t685;
    *(uint8_t*)0x7fff001fee53 = t686;
    *(uint8_t*)0x7fff001fee52 = t687;
    *(uint8_t*)0x7fff001fee51 = t688;
    *(uint64_t*)0x7fff001fee50 = v9283;

    // 0x14022a9fe: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcd8114253c801bfb;

    // 0x14022aa71: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee3f = t689;
    *(uint8_t*)0x7fff001fee3e = t690;
    *(uint8_t*)0x7fff001fee3d = t691;
    *(uint8_t*)0x7fff001fee3c = t692;
    *(uint8_t*)0x7fff001fee3b = t693;
    *(uint8_t*)0x7fff001fee3a = t694;
    *(uint8_t*)0x7fff001fee39 = t695;
    *(uint64_t*)0x7fff001fee38 = v9765;

    // 0x14022aa78: mov eax, edx
    *(bytes<0>*)<sym> = t696;

    // 0x14022aa7a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9214;

    // 0x14022aa7e: and eax, r15d
    *(bytes<0>*)<sym> = t697;

    // 0x14022aa84: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t698;
    *(uint8_t*)0x7fff001fee5e = t699;
    *(uint8_t*)0x7fff001fee5d = t700;
    *(uint8_t*)0x7fff001fee5c = t701;
    *(uint8_t*)0x7fff001fee5b = t702;
    *(uint8_t*)0x7fff001fee5a = t703;
    *(uint8_t*)0x7fff001fee59 = t704;
    *(uint64_t*)0x7fff001fee58 = v9801;

    // 0x14022aa97: cmp r8, rax
    *(bytes<0>*)<sym> = t705;

    // 0x14022aa9d: mov r11d, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x14022aaa0: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = t707;
    *(uint32_t*)0x7fff001fee68 = t706;

    // 0x14022aade: cmp rdi, rax
    *(bytes<0>*)<sym> = t708;

    // 0x14022ab17: mov ecx, r15d
    *(bytes<0>*)<sym> = t709;

    // 0x14022ab29: cmp r8, rax
    *(bytes<0>*)<sym> = t710;

    // 0x14022ab34: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = t711;
    *(uint32_t*)0x7fff001fee6c = t712;

    // 0x14022ab37: movzx r11d, cl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x14022ab3b: and r11d, eax
    *(bytes<0>*)<sym> = t715;

    // 0x14022ab44: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v10046;

    // 0x14022ab63: movq xmm0, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t723;

    // 0x14022ab68: movq xmm1, r14
    *(bytes<0>*)<sym> = t724;

    // 0x14022ab6d: punpcklqdq xmm0, xmm1
    *(bytes<0>*)<sym> = t725;

    // 0x14022ab98: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001fee1f = t726;
    *(uint8_t*)0x7fff001fee1e = t727;
    *(uint8_t*)0x7fff001fee1d = t728;
    *(uint8_t*)0x7fff001fee1c = t729;
    *(uint8_t*)0x7fff001fee1b = t730;
    *(uint8_t*)0x7fff001fee1a = t731;
    *(uint8_t*)0x7fff001fee19 = t732;
    *(uint8_t*)0x7fff001fee17 = t675;
    *(uint8_t*)0x7fff001fee16 = t676;
    *(uint8_t*)0x7fff001fee15 = t677;
    *(uint8_t*)0x7fff001fee14 = t678;
    *(uint8_t*)0x7fff001fee13 = t679;
    *(uint8_t*)0x7fff001fee12 = t680;
    *(uint8_t*)0x7fff001fee11 = t681;
    *(uint128_t*)0x7fff001fee10 = v10086;

    // 0x14022ab9e: xor edx, 0x94245ff5
    *(bytes<0>*)<sym> = t733;

    // 0x14022abc9: add ecx, 0xeb48acf0
    *(bytes<0>*)<sym> = t734;

    // 0x14022abd9: mov dword ptr [rdx + r8], ecx
    *(uint8_t*)0x7fff001fee13 = t735;
    *(uint8_t*)0x7fff001fee12 = t736;
    *(uint8_t*)0x7fff001fee11 = t737;
    *(uint32_t*)0x7fff001fee10 = v10168;

    // 0x14022ac2a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t738;
    *(uint8_t*)0x7fff001fee8e = t739;
    *(uint8_t*)0x7fff001fee8d = t740;
    *(uint8_t*)0x7fff001fee8c = t741;
    *(uint8_t*)0x7fff001fee8b = t742;
    *(uint8_t*)0x7fff001fee8a = t743;
    *(uint8_t*)0x7fff001fee89 = t744;
    *(uint64_t*)0x7fff001fee88 = v10270;

    // 0x14022ac2e: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001fef37 = t745;
    *(uint8_t*)0x7fff001fef36 = t746;
    *(uint8_t*)0x7fff001fef35 = t747;
    *(uint8_t*)0x7fff001fef34 = t748;
    *(uint8_t*)0x7fff001fef33 = t749;
    *(uint8_t*)0x7fff001fef32 = t750;
    *(uint8_t*)0x7fff001fef31 = t751;
    *(uint64_t*)0x7fff001fef30 = v10089;

    // 0x14022ac57: mov edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t706;

    // 0x14022ac5a: and edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t752;

    // 0x14022ac5d: and esi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t753;

    // 0x14022ac60: and esi, edx
    *(bytes<0>*)<sym> = t754;

    // 0x14022ac62: or esi, r10d
    *(bytes<0>*)<sym> = t755;

    // 0x14022ac75: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001feff7 = t756;
    *(uint8_t*)0x7fff001feff6 = t757;
    *(uint8_t*)0x7fff001feff5 = t758;
    *(uint8_t*)0x7fff001feff4 = t759;
    *(uint8_t*)0x7fff001feff3 = t760;
    *(uint8_t*)0x7fff001feff2 = t761;
    *(uint8_t*)0x7fff001feff1 = t762;
    *(uint64_t*)0x7fff001feff0 = v10387;

    // 0x14022ac7d: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v10379;

    // 0x14022ac92: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff027 = t770;
    *(uint8_t*)0x7fff001ff026 = t771;
    *(uint8_t*)0x7fff001ff025 = t772;
    *(uint8_t*)0x7fff001ff024 = t773;
    *(uint8_t*)0x7fff001ff023 = t774;
    *(uint8_t*)0x7fff001ff022 = t775;
    *(uint8_t*)0x7fff001ff021 = t776;
    *(uint64_t*)0x7fff001ff020 = v10419;

    // 0x1403b284e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x3b;
    *(uint8_t*)0x7fff001fee81 = 0x28;
    *(uint64_t*)0x7fff001fee80 = 0x1403b2853;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t777;
```
