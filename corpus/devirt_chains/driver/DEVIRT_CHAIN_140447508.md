# Devirtualized pseudocode — chain driver_140447508

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447508` |
| seed | `0xc5bad8cd27ea63d3` |
| insns_emulated | `3972` |
| expected_insns | `1333` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x175cfac3e4d75bfc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1274 |
| raw mem_writes | 6593 |
| stmts after lifting | 2855 |
| constant-only writes before fold | 1441 |
| constant-only writes after fold  | 1441 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 845 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x175cfac3e4d74818
   rcx = 0x4e537d8bd3223669
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x175cfac3e4d75bfe
```

## CSE common sub-expressions

```
    t1 = (v3180 + v3639)
    t2 = (v4391 - v4413)
    t3 = (v4415 + v4406)
    t4 = (v4431 + v4413)
    t5 = (v5333 - v5331)
    t6 = (v5397 - v5182)
    t7 = (v5401 + v5422)
    t8 = (v5429 - v5360)
    t9 = (v5437 - v5391)
   t10 = (v5453 + v5445)
   t11 = -(v5463)
   t12 = (v5503 + v5463)
   t13 = (v5908 ^ v5904)
   t14 = (v5910 * v5904)
   t15 = (v5921 >> 0x3c)
   t16 = (v5930 >> 0x20)
   t17 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
   t18 = (v5948 ^ v5946)
   t19 = (v5950 * v5946)
   t20 = (v5961 >> 0x3c)
   t21 = (v5970 >> 0x20)
   t22 = (v5972 >> (zext<64>(extract<7:0>(v5963)) & 0x3f))
   t23 = (v5939 ^ v5917)
   t24 = (v5986 * v5904)
   t25 = (v5979 ^ v5957)
   t26 = (v5997 * v5946)
   t27 = (v6004 ^ v5993)
   t28 = (v6015 + v6008)
   t29 = (v6027 ^ v6025)
   t30 = (v6029 * v6025)
   t31 = (v6040 >> 0x3c)
   t32 = (v6049 >> 0x20)
   t33 = (v6051 >> (zext<64>(extract<7:0>(v6042)) & 0x3f))
   t34 = (v6058 ^ v6036)
   t35 = (v6065 * v6025)
   t36 = (v6072 ^ v5993)
   t37 = (v6083 ^ v6076)
   t38 = (v6094 ^ v6092)
   t39 = (v6096 * v6092)
   t40 = (v6107 >> 0x3c)
   t41 = (v6116 >> 0x20)
   t42 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
   t43 = (v6125 ^ v6103)
   t44 = (v6132 * v6092)
   t45 = (v6139 ^ v5993)
   t46 = (v6150 ^ v6143)
   t47 = (v6152 | v6085)
   t48 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
   t49 = (v6192 ^ v6190)
   t50 = (v6194 * v6190)
   t51 = (v6205 >> 0x3c)
   t52 = (v6214 >> 0x20)
   t53 = (v6216 >> (zext<64>(extract<7:0>(v6207)) & 0x3f))
   t54 = (v6223 ^ v6201)
   t55 = (v6230 * v6190)
   t56 = (v6237 ^ v5993)
   t57 = concat(0x0, ((v6256 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v6262)
   t59 = (v6285 ^ v6283)
   t60 = (v6287 * v6283)
   t61 = (v6298 >> 0x3c)
   t62 = (v6307 >> 0x20)
   t63 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
   t64 = (v6325 ^ v6323)
   t65 = (v6329 * v6323)
   t66 = (v6340 >> 0x3c)
   t67 = (v6349 >> 0x20)
   t68 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
   t69 = (v6316 ^ v6294)
   t70 = (v6365 * v6283)
   t71 = (v6358 ^ v6336)
   t72 = (v6376 * v6323)
   t73 = (v6372 ^ v6383)
   t74 = (v6394 ^ v6387)
   t75 = (v6405 ^ v6403)
   t76 = (v6407 * v6403)
   t77 = (v6418 >> 0x3c)
   t78 = (v6427 >> 0x20)
   t79 = (v6429 >> (zext<64>(extract<7:0>(v6420)) & 0x3f))
   t80 = (v6436 ^ v6414)
   t81 = (v6443 * v6403)
   t82 = (v6450 ^ v6383)
   t83 = (v6461 ^ v6454)
   t84 = (v6472 ^ v6470)
   t85 = (v6474 * v6470)
   t86 = (v6485 >> 0x3c)
   t87 = (v6494 >> 0x20)
   t88 = (v6496 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t89 = (v6463 | v6396)
   t90 = (v6503 ^ v6481)
   t91 = (v6517 * v6470)
   t92 = (v6524 ^ v6383)
   t93 = (v6535 ^ v6528)
   t94 = (v6017 * v6270)
   t95 = (v6585 - v6544)
   t96 = (v6537 | v6510)
   t97 = concat(0x0, ((v6604 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6614)
   t99 = (v6637 ^ v6635)
  t100 = (v6639 * v6635)
  t101 = (v6650 >> 0x3c)
  t102 = (v6659 >> 0x20)
  t103 = (v6661 >> (zext<64>(extract<7:0>(v6652)) & 0x3f))
  t104 = (v6668 ^ v6646)
  t105 = (v6675 * v6635)
  t106 = (v6682 ^ v6383)
  t107 = (v6595 + v6544)
  t108 = (v6686 - v6693)
  t109 = (v6709 + v6701)
  t110 = (v6711 * v6622)
  t111 = (v6719 + v6693)
  t112 = (v6735 ^ v6731)
  t113 = (v6737 * v6731)
  t114 = (v6748 >> 0x3c)
  t115 = (v6757 >> 0x20)
  t116 = (v6759 >> (zext<64>(extract<7:0>(v6750)) & 0x3f))
  t117 = (v6775 ^ v6773)
  t118 = (v6779 * v6773)
  t119 = (v6790 >> 0x3c)
  t120 = (v6799 >> 0x20)
  t121 = (v6801 >> (zext<64>(extract<7:0>(v6792)) & 0x3f))
  t122 = (v6766 ^ v6744)
  t123 = (v6815 * v6731)
  t124 = (v6808 ^ v6786)
  t125 = (v6826 * v6773)
  t126 = (v6833 ^ v6822)
  t127 = (v6844 ^ v6837)
  t128 = (v6857 ^ v6853)
  t129 = (v6859 * v6853)
  t130 = (v6870 >> 0x3c)
  t131 = (v6879 >> 0x20)
  t132 = (v6881 >> (zext<64>(extract<7:0>(v6872)) & 0x3f))
  t133 = (v6888 ^ v6866)
  t134 = (v6895 * v6853)
  t135 = (v6902 ^ v6822)
  t136 = (v6913 ^ v6906)
  t137 = (v6931 - v6723)
  t138 = (v6915 | v6846)
  t139 = concat(0x0, ((v6963 == 1) ? 0x1 : 0x0))
  t140 = (v6969 ^ v6967)
  t141 = (v6971 * v6967)
  t142 = (v6982 >> 0x3c)
  t143 = (v6991 >> 0x20)
  t144 = (v6993 >> (zext<64>(extract<7:0>(v6984)) & 0x3f))
  t145 = concat(0x0, (((v6963 == 1) ? 0x1 : 0x0) & 0x1))
  t146 = (v7000 ^ v6978)
  t147 = (v7014 * v6967)
  t148 = (v7021 ^ v6822)
  t149 = concat(0x0, ((v7047 == 1) ? 0x1 : 0x0))
  t150 = (v7055 ^ v7053)
  t151 = (v7057 * v7053)
  t152 = (v7068 >> 0x3c)
  t153 = (v7077 >> 0x20)
  t154 = (v7079 >> (zext<64>(extract<7:0>(v7070)) & 0x3f))
  t155 = (v7086 ^ v7064)
  t156 = (v7108 * v7053)
  t157 = (v7115 ^ v6822)
  t158 = (v7137 - v6723)
  t159 = (v7139 - v6954)
  t160 = (v7155 + v7147)
  t161 = zext<?>(v7166)
  t162 = zext<?>(v7169)
  t163 = (v7181 ^ v7179)
  t164 = (v7183 * v7179)
  t165 = (v7194 >> 0x3c)
  t166 = (v7203 >> 0x20)
  t167 = (v7205 >> (zext<64>(extract<7:0>(v7196)) & 0x3f))
  t168 = (v7212 ^ v7190)
  t169 = (v7228 ^ v7226)
  t170 = (v7230 * v7226)
  t171 = (v7241 >> 0x3c)
  t172 = (v7250 >> 0x20)
  t173 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
  t174 = (v7219 * v7179)
  t175 = (v7259 ^ v7237)
  t176 = (v7270 * v7226)
  t177 = (v7266 ^ v7277)
  t178 = (v7290 ^ v7288)
  t179 = (v7292 * v7288)
  t180 = (v7303 >> 0x3c)
  t181 = (v7312 >> 0x20)
  t182 = (v7314 >> (zext<64>(extract<7:0>(v7305)) & 0x3f))
  t183 = (v7328 ^ v7281)
  t184 = (v7321 ^ v7299)
  t185 = (v7337 * v7288)
  t186 = (v7344 ^ v7277)
  t187 = (v7355 ^ v7348)
  t188 = (v7357 | v7330)
  t189 = (v7373 ^ v7371)
  t190 = (v7375 * v7371)
  t191 = (v7386 >> 0x3c)
  t192 = (v7395 >> 0x20)
  t193 = (v7397 >> (zext<64>(extract<7:0>(v7388)) & 0x3f))
  t194 = (v7404 ^ v7382)
  t195 = (v7411 * v7371)
  t196 = (v7418 ^ v7277)
  t197 = (v7429 ^ v7422)
  t198 = (v7157 * v7177)
  t199 = (v6954 + v7438)
  t200 = (v7466 + v6723)
  t201 = (v7476 - v7468)
  t202 = (v7431 | v7364)
  t203 = concat(0x0, ((v7515 == 1) ? 0x1 : 0x0))
  t204 = (v7521 ^ v7519)
  t205 = (v7523 * v7519)
  t206 = (v7534 >> 0x3c)
  t207 = (v7543 >> 0x20)
  t208 = (v7545 >> (zext<64>(extract<7:0>(v7536)) & 0x3f))
  t209 = (v7552 ^ v7530)
  t210 = (v7559 * v7519)
  t211 = (v7566 ^ v7277)
  t212 = (v7588 - v6723)
  t213 = (v7590 - v6954)
  t214 = (v7598 - v7438)
  t215 = (v7606 - v7499)
  t216 = (v7622 + v7614)
  t217 = (v7468 + v2805)
  t218 = (v7632 + v7499)
  t219 = (v7648 + v7640)
  t220 = zext<?>(v7658)
  t221 = (v7624 * v7659)
  t222 = (v7650 + v7677)
  t223 = (v7730 - v7749)
  t224 = (v7763 * v7749)
  t225 = (v7765 - v7759)
  t226 = (v7769 * v7442)
  t227 = zext<?>(v7783)
  t228 = zext<?>(v7786)
  t229 = zext<?>(v7794)
  t230 = zext<?>(v7805)
  t231 = zext<?>(v7810)
  t232 = zext<?>(v7818)
  t233 = zext<?>(v7827)
  t234 = zext<?>(v7836)
  t235 = zext<?>(v7845)
  t236 = (v7853 >> 0x17)
  t237 = (v7862 >> 0x16)
  t238 = zext<?>(v7871)
  t239 = concat(0x0, ((v7888 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, (((~(v7905) & ~(v7909)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7913)
  t242 = zext<?>(v7924)
  t243 = zext<?>(v7929)
  t244 = zext<?>(v7938)
  t245 = (v7939 << 0x17)
  t246 = (v7949 | v7846)
  t247 = zext<?>(v7965)
  t248 = zext<?>(v7973)
  t249 = (v7981 >> 0x2e)
  t250 = (v7781 >> 0x2d)
  t251 = zext<?>(v7997)
  t252 = concat(0x0, ((v8014 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, ((v8034 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v8038)
  t255 = zext<?>(v8046)
  t256 = concat(0x0, (((~(v8063) & ~(v8067)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8071)
  t258 = zext<?>(v8080)
  t259 = concat(0x0, ((v8101 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v8105)
  t261 = zext<?>(v8113)
  t262 = zext<?>(v8121)
  t263 = zext<?>(v8129)
  t264 = zext<?>(v8138)
  t265 = zext<?>(v8147)
  t266 = (v8148 << 0x2e)
  t267 = (v7956 & v8163)
  t268 = (v8165 + v8156)
  t269 = (v7759 + v7749)
  t270 = (v7759 + v7777)
  t271 = -(v8182)
  t272 = (v8198 - v7749)
  t273 = (v8200 + v8172)
  t274 = (v7777 + v8180)
  t275 = (v8190 - v8226)
  t276 = (v8216 + v8226)
  t277 = (v8230 * v8246)
  t278 = (v8238 + v8248)
  t279 = concat(extract<63:8>(v8156), 0x0)
  t280 = concat(extract<63:8>(v8156), 0x86)
  t281 = (v8369 * v8351)
  t282 = (v8246 | v8224)
  t283 = (v8769 - v8371)
  t284 = (v8792 + v8785)
  t285 = (v8371 + v4468)
  t286 = (v8800 * v8375)
  t287 = (v8808 + v8816)
  t288 = (v8873 * v8881)
  t289 = (v8883 + v8863)
  t290 = (v8839 + v8887)
  t291 = -(v8887)
  t292 = (v8903 * v8375)
  t293 = (v8911 + v8895)
  t294 = (v8934 - v7702)
  t295 = (v8944 + v8936)
  t296 = (v8954 | v8956)
  t297 = (v8971 | v8958)
  t298 = (v8946 * v8978)
  t299 = (v8985 + v7730)
  t300 = (v9036 | v6567)
  t301 = (v9038 | v9029)
  t302 = (v9045 | v8958)
  t303 = (v9052 | v6615)
  t304 = (v9059 * v9021)
  t305 = (v9082 + v9066)
  t306 = (v9130 * v8978)
  t307 = (v9144 + v9138)
  t308 = (v9029 | v8958)
  t309 = concat(extract<63:8>(v8958), 0x86)
  t310 = concat(extract<63:8>(v9152), ((v6604 == 0) ? 0x1 : 0x0))
  t311 = concat(extract<63:8>(v9152), (((v6604 == 0) ? 0x1 : 0x0) & 0x86))
  t312 = zext<?>(v9206)
  t313 = (v9171 | v9207)
  t314 = (v9216 - v9218)
  t315 = (v9209 * v9220)
  t316 = (v9228 + v9218)
  t317 = (v9259 - v9261)
  t318 = (v9263 + v9252)
  t319 = (v9271 * v8375)
  t320 = (v9279 + v9261)
  t321 = (v9335 | v8956)
  t322 = (v9342 | v9349)
  t323 = (v9295 * v9351)
  t324 = extract<127:64>((0xffffffff7fb8b563 * zext<?>(v9351)))
  t325 = (v9351 * v9307)
  t326 = (v9374 | v9359)
  t327 = (v9358 + v9293)
  t328 = (v9378 + zext<?>(v9387))
  t329 = (v9425 - v9423)
  t330 = (v9427 * v8351)
  t331 = (v9242 - v9423)
  t332 = (v9439 + v9252)
  t333 = (v9423 + v9435)
  t334 = (v9447 - v9435)
  t335 = (v9463 * v8375)
  t336 = (v9471 + v9455)
  t337 = (v9496 - v9494)
  t338 = (v9506 + v9498)
  t339 = (v9508 * v9349)
  t340 = (v9520 - v9494)
  t341 = (v9522 - v9516)
  t342 = (v9540 + v9538)
  t343 = (v9552 + v9516)
  t344 = (v9568 + v9560)
  t345 = (v9542 * v8956)
  t346 = (v9570 + v9578)
  t347 = (v9601 * v9603)
  t348 = (v9609 * v9603)
  t349 = (v9615 | v6567)
  t350 = (v9624 + v9611)
  t351 = (v9617 * v9626)
  t352 = (v9611 - v9634)
  t353 = (v9646 + v9638)
  t354 = (v9638 - v9656)
  t355 = (v9668 + v9660)
  t356 = (v9670 * v9349)
  t357 = (v9660 - v9678)
  t358 = (v9690 + v9682)
  t359 = (v9682 - v9700)
  t360 = (v9712 + v9704)
  t361 = (v9714 * v8956)
  t362 = (v9605 + v9494)
  t363 = (v9726 + v9634)
  t364 = (v9734 + v9656)
  t365 = (v9742 + v9678)
  t366 = (v9750 + v9700)
  t367 = (v9758 + v9722)
  t368 = (v9774 + v9766)
  t369 = (v9776 + v7681)
  t370 = zext<?>(v9874)
  t371 = (v9963 * v9961)
  t372 = (v9969 >> 0x20)
  t373 = (v9978 >> 0x3c)
  t374 = (v9971 >> (zext<64>(extract<7:0>(v9980)) & 0x3f))
  t375 = (v9987 ^ v9965)
  t376 = (v9994 * v9961)
  t377 = (v10001 ^ v9957)
  t378 = (v10025 * v10005)
  t379 = (v10031 ^ v9957)
  t380 = (v10033 ^ v10027)
  t381 = (v10005 * v9959)
  t382 = (v10051 - v10047)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2054)
  t398 = extract<55:48>(v2054)
  t399 = extract<47:40>(v2054)
  t400 = extract<39:32>(v2054)
  t401 = extract<31:24>(v2054)
  t402 = extract<23:16>(v2054)
  t403 = extract<15:8>(v2054)
  t404 = extract<63:56>(v2058)
  t405 = extract<55:48>(v2058)
  t406 = extract<47:40>(v2058)
  t407 = extract<39:32>(v2058)
  t408 = extract<31:24>(v2058)
  t409 = extract<23:16>(v2058)
  t410 = extract<15:8>(v2058)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2053)
  t426 = extract<55:48>(v2053)
  t427 = extract<47:40>(v2053)
  t428 = extract<39:32>(v2053)
  t429 = extract<31:24>(v2053)
  t430 = extract<23:16>(v2053)
  t431 = extract<15:8>(v2053)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v2403)
  t447 = extract<55:48>(v2403)
  t448 = extract<47:40>(v2403)
  t449 = extract<39:32>(v2403)
  t450 = extract<31:24>(v2403)
  t451 = extract<23:16>(v2403)
  t452 = extract<15:8>(v2403)
  t453 = extract<63:56>(v2059)
  t454 = extract<55:48>(v2059)
  t455 = extract<47:40>(v2059)
  t456 = extract<39:32>(v2059)
  t457 = extract<31:24>(v2059)
  t458 = extract<23:16>(v2059)
  t459 = extract<15:8>(v2059)
  t460 = extract<63:56>(v2049)
  t461 = extract<55:48>(v2049)
  t462 = extract<47:40>(v2049)
  t463 = extract<39:32>(v2049)
  t464 = extract<31:24>(v2049)
  t465 = extract<23:16>(v2049)
  t466 = extract<15:8>(v2049)
  t467 = extract<63:56>(v2818)
  t468 = extract<55:48>(v2818)
  t469 = extract<47:40>(v2818)
  t470 = extract<39:32>(v2818)
  t471 = extract<31:24>(v2818)
  t472 = extract<23:16>(v2818)
  t473 = extract<15:8>(v2818)
  t474 = extract<63:56>(v2922)
  t475 = extract<55:48>(v2922)
  t476 = extract<47:40>(v2922)
  t477 = extract<39:32>(v2922)
  t478 = extract<31:24>(v2922)
  t479 = extract<23:16>(v2922)
  t480 = extract<15:8>(v2922)
  t481 = extract<63:56>(v2957)
  t482 = extract<55:48>(v2957)
  t483 = extract<47:40>(v2957)
  t484 = extract<39:32>(v2957)
  t485 = extract<31:24>(v2957)
  t486 = extract<23:16>(v2957)
  t487 = extract<15:8>(v2957)
  t488 = extract<63:56>(v3037)
  t489 = extract<55:48>(v3037)
  t490 = extract<47:40>(v3037)
  t491 = extract<39:32>(v3037)
  t492 = extract<31:24>(v3037)
  t493 = extract<23:16>(v3037)
  t494 = extract<15:8>(v3037)
  t495 = extract<63:56>(v3063)
  t496 = extract<55:48>(v3063)
  t497 = extract<47:40>(v3063)
  t498 = extract<39:32>(v3063)
  t499 = extract<31:24>(v3063)
  t500 = extract<23:16>(v3063)
  t501 = extract<15:8>(v3063)
  t502 = extract<63:56>(v3076)
  t503 = extract<55:48>(v3076)
  t504 = extract<47:40>(v3076)
  t505 = extract<39:32>(v3076)
  t506 = extract<31:24>(v3076)
  t507 = extract<23:16>(v3076)
  t508 = extract<15:8>(v3076)
  t509 = extract<63:56>(v3089)
  t510 = extract<55:48>(v3089)
  t511 = extract<47:40>(v3089)
  t512 = extract<39:32>(v3089)
  t513 = extract<31:24>(v3089)
  t514 = extract<23:16>(v3089)
  t515 = extract<15:8>(v3089)
  t516 = extract<63:56>(v3102)
  t517 = extract<55:48>(v3102)
  t518 = extract<47:40>(v3102)
  t519 = extract<39:32>(v3102)
  t520 = extract<31:24>(v3102)
  t521 = extract<23:16>(v3102)
  t522 = extract<15:8>(v3102)
  t523 = extract<63:56>(v3115)
  t524 = extract<55:48>(v3115)
  t525 = extract<47:40>(v3115)
  t526 = extract<39:32>(v3115)
  t527 = extract<31:24>(v3115)
  t528 = extract<23:16>(v3115)
  t529 = extract<15:8>(v3115)
  t530 = extract<63:56>(v3154)
  t531 = extract<55:48>(v3154)
  t532 = extract<47:40>(v3154)
  t533 = extract<39:32>(v3154)
  t534 = extract<31:24>(v3154)
  t535 = extract<23:16>(v3154)
  t536 = extract<15:8>(v3154)
  t537 = extract<63:56>(v3658)
  t538 = extract<55:48>(v3658)
  t539 = extract<47:40>(v3658)
  t540 = extract<39:32>(v3658)
  t541 = extract<31:24>(v3658)
  t542 = extract<23:16>(v3658)
  t543 = extract<15:8>(v3658)
  t544 = extract<63:56>(v4360)
  t545 = extract<55:48>(v4360)
  t546 = extract<47:40>(v4360)
  t547 = extract<39:32>(v4360)
  t548 = extract<31:24>(v4360)
  t549 = extract<23:16>(v4360)
  t550 = extract<15:8>(v4360)
  t551 = extract<63:56>(v4435)
  t552 = extract<55:48>(v4435)
  t553 = extract<47:40>(v4435)
  t554 = extract<39:32>(v4435)
  t555 = extract<31:24>(v4435)
  t556 = extract<23:16>(v4435)
  t557 = extract<15:8>(v4435)
  t558 = extract<63:56>(v5343)
  t559 = extract<55:48>(v5343)
  t560 = extract<47:40>(v5343)
  t561 = extract<39:32>(v5343)
  t562 = extract<31:24>(v5343)
  t563 = extract<23:16>(v5343)
  t564 = extract<15:8>(v5343)
  t565 = extract<63:56>(v5401)
  t566 = extract<55:48>(v5401)
  t567 = extract<47:40>(v5401)
  t568 = extract<39:32>(v5401)
  t569 = extract<31:24>(v5401)
  t570 = extract<23:16>(v5401)
  t571 = extract<15:8>(v5401)
  t572 = extract<63:56>(v5511)
  t573 = extract<55:48>(v5511)
  t574 = extract<47:40>(v5511)
  t575 = extract<39:32>(v5511)
  t576 = extract<31:24>(v5511)
  t577 = extract<23:16>(v5511)
  t578 = extract<15:8>(v5511)
  t579 = extract<63:56>(v6159)
  t580 = extract<55:48>(v6159)
  t581 = extract<47:40>(v6159)
  t582 = extract<39:32>(v6159)
  t583 = extract<31:24>(v6159)
  t584 = extract<23:16>(v6159)
  t585 = extract<15:8>(v6159)
  t586 = (v6241 - v6248)
  t587 = (extract<31:0>(v6260) & extract<31:0>(v6188))
  t588 = extract<63:56>(v6263)
  t589 = extract<55:48>(v6263)
  t590 = extract<47:40>(v6263)
  t591 = extract<39:32>(v6263)
  t592 = extract<31:24>(v6262)
  t593 = extract<23:16>(v6262)
  t594 = extract<15:8>(v6262)
  t595 = ((v6604 == 0) ? 0x1 : 0x0)
  t596 = (extract<31:0>(v6608) & 0x1)
  t597 = extract<63:56>(v6615)
  t598 = extract<55:48>(v6615)
  t599 = extract<47:40>(v6615)
  t600 = extract<39:32>(v6615)
  t601 = extract<31:24>(v6614)
  t602 = extract<23:16>(v6614)
  t603 = extract<15:8>(v6614)
  t604 = (v7025 - v7032)
  t605 = extract<63:56>(v7093)
  t606 = extract<55:48>(v7093)
  t607 = extract<47:40>(v7093)
  t608 = extract<39:32>(v7093)
  t609 = extract<31:24>(v7093)
  t610 = extract<23:16>(v7093)
  t611 = extract<15:8>(v7093)
  t612 = extract<63:56>(v7119)
  t613 = extract<55:48>(v7119)
  t614 = extract<47:40>(v7119)
  t615 = extract<39:32>(v7119)
  t616 = extract<31:24>(v7119)
  t617 = extract<23:16>(v7119)
  t618 = extract<15:8>(v7119)
  t619 = (((v6963 == 1) ? 0x1 : 0x0) & 0x1)
  t620 = zext<?>(v7165)
  t621 = (extract<31:0>(v7051) & v7166)
  t622 = extract<63:56>(v7177)
  t623 = extract<55:48>(v7177)
  t624 = extract<47:40>(v7177)
  t625 = extract<39:32>(v7177)
  t626 = extract<31:24>(v7169)
  t627 = extract<23:16>(v7169)
  t628 = extract<15:8>(v7169)
  t629 = extract<63:56>(v7570)
  t630 = extract<55:48>(v7570)
  t631 = extract<47:40>(v7570)
  t632 = extract<39:32>(v7570)
  t633 = extract<31:24>(v7570)
  t634 = extract<23:16>(v7570)
  t635 = extract<15:8>(v7570)
  t636 = (extract<31:0>(v7517) & 0x1)
  t637 = extract<63:56>(v7659)
  t638 = extract<55:48>(v7659)
  t639 = extract<47:40>(v7659)
  t640 = extract<39:32>(v7659)
  t641 = extract<31:24>(v7658)
  t642 = extract<23:16>(v7658)
  t643 = extract<15:8>(v7658)
  t644 = extract<63:56>(v7681)
  t645 = extract<55:48>(v7681)
  t646 = extract<47:40>(v7681)
  t647 = extract<39:32>(v7681)
  t648 = extract<31:24>(v7681)
  t649 = extract<23:16>(v7681)
  t650 = extract<15:8>(v7681)
  t651 = extract<31:0>(v7781)
  t652 = (v7783 & 0x8d859)
  t653 = (v7786 + v7786)
  t654 = extract<31:0>((v7803 + v7781))
  t655 = (v7805 & 0x7fffff)
  t656 = -(v7794)
  t657 = (v7818 + extract<31:0>(v7781))
  t658 = (v7827 + 0x48d859)
  t659 = (v7836 & 0x7fffff)
  t660 = (extract<31:0>(v7864) & 0x565ec9)
  t661 = (v7810 - 0x48d859)
  t662 = (v7845 - v7810)
  t663 = (extract<31:0>(v7855) + extract<31:0>(v7894))
  t664 = extract<31:0>((v7914 + v7922))
  t665 = (v7924 - v7871)
  t666 = (v7929 - extract<31:0>(v7911))
  t667 = (v7924 & 0x7fffff)
  t668 = (v7938 & 0x7fffff)
  t669 = (extract<31:0>(v7990) & 0x327ec)
  t670 = (v7965 - 0x2b2f64)
  t671 = (v7913 & 0x7fffff)
  t672 = (extract<31:0>(v8036) & extract<31:0>(v7894))
  t673 = (v8038 | extract<31:0>(v8020))
  t674 = (v7973 - v7965)
  t675 = (v7871 + extract<31:0>(v7911))
  t676 = -(v8071)
  t677 = (v8080 & 0x7fffff)
  t678 = (extract<31:0>(v8103) & extract<31:0>(v7911))
  t679 = (v8105 | extract<31:0>(v8069))
  t680 = (v8113 | v7997)
  t681 = (v8046 + extract<31:0>(v7983))
  t682 = (v8129 - v8121)
  t683 = (v8138 + 0x193f6)
  t684 = extract<63:56>(v8351)
  t685 = extract<55:48>(v8351)
  t686 = extract<47:40>(v8351)
  t687 = extract<39:32>(v8351)
  t688 = extract<63:56>(v8720)
  t689 = extract<55:48>(v8720)
  t690 = extract<47:40>(v8720)
  t691 = extract<39:32>(v8720)
  t692 = extract<31:24>(v8720)
  t693 = extract<23:16>(v8720)
  t694 = extract<15:8>(v8720)
  t695 = extract<63:56>(v8252)
  t696 = extract<55:48>(v8252)
  t697 = extract<47:40>(v8252)
  t698 = extract<39:32>(v8252)
  t699 = extract<31:24>(v8252)
  t700 = extract<23:16>(v8252)
  t701 = extract<15:8>(v8252)
  t702 = extract<63:56>(v8820)
  t703 = extract<55:48>(v8820)
  t704 = extract<47:40>(v8820)
  t705 = extract<39:32>(v8820)
  t706 = extract<31:24>(v8820)
  t707 = extract<23:16>(v8820)
  t708 = extract<15:8>(v8820)
  t709 = extract<63:56>(v8915)
  t710 = extract<55:48>(v8915)
  t711 = extract<47:40>(v8915)
  t712 = extract<39:32>(v8915)
  t713 = extract<31:24>(v8915)
  t714 = extract<23:16>(v8915)
  t715 = extract<15:8>(v8915)
  t716 = extract<63:56>(v8989)
  t717 = extract<55:48>(v8989)
  t718 = extract<47:40>(v8989)
  t719 = extract<39:32>(v8989)
  t720 = extract<31:24>(v8989)
  t721 = extract<23:16>(v8989)
  t722 = extract<15:8>(v8989)
  t723 = extract<63:56>(v9090)
  t724 = extract<55:48>(v9090)
  t725 = extract<47:40>(v9090)
  t726 = extract<39:32>(v9090)
  t727 = extract<31:24>(v9090)
  t728 = extract<23:16>(v9090)
  t729 = extract<15:8>(v9090)
  t730 = extract<63:56>(v9152)
  t731 = extract<55:48>(v9152)
  t732 = extract<47:40>(v9152)
  t733 = extract<39:32>(v9152)
  t734 = extract<31:24>(v9152)
  t735 = extract<23:16>(v9152)
  t736 = extract<15:8>(v9152)
  t737 = (((v6604 == 0) ? 0x1 : 0x0) & 0x86)
  t738 = zext<?>(v9205)
  t739 = extract<63:56>(v9232)
  t740 = extract<55:48>(v9232)
  t741 = extract<47:40>(v9232)
  t742 = extract<39:32>(v9232)
  t743 = extract<31:24>(v9232)
  t744 = extract<23:16>(v9232)
  t745 = extract<15:8>(v9232)
  t746 = extract<63:56>(v9283)
  t747 = extract<55:48>(v9283)
  t748 = extract<47:40>(v9283)
  t749 = extract<39:32>(v9283)
  t750 = extract<31:24>(v9283)
  t751 = extract<23:16>(v9283)
  t752 = extract<15:8>(v9283)
  t753 = extract<63:56>(v9393)
  t754 = extract<55:48>(v9393)
  t755 = extract<47:40>(v9393)
  t756 = extract<39:32>(v9393)
  t757 = extract<31:24>(v9393)
  t758 = extract<23:16>(v9393)
  t759 = extract<15:8>(v9393)
  t760 = extract<63:56>(v9385)
  t761 = extract<55:48>(v9385)
  t762 = extract<47:40>(v9385)
  t763 = extract<39:32>(v9385)
  t764 = extract<31:24>(v9385)
  t765 = extract<23:16>(v9385)
  t766 = extract<15:8>(v9385)
  t767 = extract<63:56>(v9475)
  t768 = extract<55:48>(v9475)
  t769 = extract<47:40>(v9475)
  t770 = extract<39:32>(v9475)
  t771 = extract<31:24>(v9475)
  t772 = extract<23:16>(v9475)
  t773 = extract<15:8>(v9475)
  t774 = extract<63:56>(v9582)
  t775 = extract<55:48>(v9582)
  t776 = extract<47:40>(v9582)
  t777 = extract<39:32>(v9582)
  t778 = extract<31:24>(v9582)
  t779 = extract<23:16>(v9582)
  t780 = extract<15:8>(v9582)
  t781 = concat(v9402, v9403, v9404, v9405, v9406, v9407, v9408, v9409, v9413, v9414, v9415, v9416, v9417, v9418, v9419, v9420)
  t782 = extract<63:56>(v9832)
  t783 = extract<55:48>(v9832)
  t784 = extract<47:40>(v9832)
  t785 = extract<39:32>(v9832)
  t786 = extract<31:24>(v9832)
  t787 = extract<23:16>(v9832)
  t788 = extract<15:8>(v9832)
  t789 = extract<63:56>(v9840)
  t790 = extract<55:48>(v9840)
  t791 = extract<47:40>(v9840)
  t792 = extract<39:32>(v9840)
  t793 = extract<31:24>(v9840)
  t794 = extract<23:16>(v9840)
  t795 = extract<15:8>(v9840)
  t796 = extract<63:56>(v9872)
  t797 = extract<55:48>(v9872)
  t798 = extract<47:40>(v9872)
  t799 = extract<39:32>(v9872)
  t800 = extract<31:24>(v9872)
  t801 = extract<23:16>(v9872)
  t802 = extract<15:8>(v9872)
  t803 = extract<63:56>(v9870)
  t804 = extract<55:48>(v9870)
  t805 = extract<47:40>(v9870)
  t806 = extract<39:32>(v9870)
  t807 = extract<31:24>(v9870)
  t808 = extract<23:16>(v9870)
  t809 = extract<15:8>(v9870)
  t810 = extract<63:56>(v9826)
  t811 = extract<55:48>(v9826)
  t812 = extract<47:40>(v9826)
  t813 = extract<39:32>(v9826)
  t814 = extract<31:24>(v9826)
  t815 = extract<23:16>(v9826)
  t816 = extract<15:8>(v9826)
  t817 = extract<7:0>(v10053)
  t818 = (0x2 * extract<7:0>(v10053))
  t819 = (0x3 * extract<7:0>(v10053))
  t820 = (0x4 * extract<7:0>(v10053))
  t821 = (0x5 * extract<7:0>(v10053))
  t822 = (0x6 * extract<7:0>(v10053))
  t823 = (0x7 * extract<7:0>(v10053))
  t824 = (0x8 * extract<7:0>(v10053))
  t825 = (0x9 * extract<7:0>(v10053))
  t826 = (0xa * extract<7:0>(v10053))
  t827 = (0xb * extract<7:0>(v10053))
  t828 = (0xc * extract<7:0>(v10053))
  t829 = (0xd * extract<7:0>(v10053))
  t830 = (0xe * extract<7:0>(v10053))
  t831 = (0xf * extract<7:0>(v10053))
  t832 = (0x10 * extract<7:0>(v10053))
  t833 = (0x11 * extract<7:0>(v10053))
  t834 = (0x12 * extract<7:0>(v10053))
  t835 = (0x13 * extract<7:0>(v10053))
  t836 = (0x14 * extract<7:0>(v10053))
  t837 = (0x15 * extract<7:0>(v10053))
  t838 = (0x16 * extract<7:0>(v10053))
  t839 = (0x17 * extract<7:0>(v10053))
  t840 = (0x18 * extract<7:0>(v10053))
  t841 = (0x19 * extract<7:0>(v10053))
  t842 = (0x1a * extract<7:0>(v10053))
  t843 = (0x1b * extract<7:0>(v10053))
  t844 = (0x1c * extract<7:0>(v10053))
  t845 = (0x1d * extract<7:0>(v10053))
  t846 = (0x1e * extract<7:0>(v10053))
  t847 = (0x1f * extract<7:0>(v10053))
  t848 = (0x20 * extract<7:0>(v10053))
  t849 = (0x21 * extract<7:0>(v10053))
  t850 = (0x22 * extract<7:0>(v10053))
  t851 = (0x23 * extract<7:0>(v10053))
  t852 = (0x24 * extract<7:0>(v10053))
  t853 = (0x25 * extract<7:0>(v10053))
  t854 = (0x26 * extract<7:0>(v10053))
  t855 = (0x27 * extract<7:0>(v10053))
  t856 = (0x28 * extract<7:0>(v10053))
  t857 = (0x29 * extract<7:0>(v10053))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140019343: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14278660c: mov rbp, rsp
    rbp = v2783;

    // 0x142786616: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142786621: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142786639: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142786641: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x142786684: mov rcx, rdx
    rcx = v2892;

    // 0x142786687: mov r13, rdx
    r13 = v2892;

    // 0x14278669a: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1427866a3: imul rdx, rsi
    rdx = v2914;

    // 0x1427866a7: mov r11, rsi
    r11 = v2888;

    // 0x1427866b0: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1427866e3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142786707: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142786713: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142786722: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x142786731: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142786740: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14278674c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14278675b: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142786788: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142786797: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1427867a6: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1427867c6: mov rcx, r13
    rcx = v2902;

    // 0x1427867d9: imul rdx, r11
    rdx = v3216;

    // 0x1427867fe: mov rcx, r13
    rcx = v2902;

    // 0x142786811: imul rdx, r11
    rdx = v3278;

    // 0x142786836: mov rcx, r13
    rcx = v2902;

    // 0x142786849: imul rdx, r11
    rdx = v3340;

    // 0x14278686e: mov rcx, r13
    rcx = v2902;

    // 0x142786881: imul rdx, r11
    rdx = v3402;

    // 0x1427868a6: mov rsi, r13
    rsi = v2902;

    // 0x1427868a9: mov rax, r13
    rax = v2902;

    // 0x1427868bc: imul rdx, r11
    rdx = v3466;

    // 0x1427868d3: mov rax, rsi
    rax = v3452;

    // 0x1427868ed: imul rdx, r11
    rdx = v3526;

    // 0x142786908: mov rdx, rsi
    rdx = v3452;

    // 0x142786940: mov rdx, rsi
    rdx = v3616;

    // 0x142786943: mov r9, rdi
    r9 = v2844;

    // 0x142786950: add r8, rdx
    r8 = t1;

    // 0x14278695a: mov rdx, rax
    rdx = v3586;

    // 0x14278695d: imul rdx, r11
    rdx = v3677;

    // 0x142786997: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2998;

    // 0x1427869d0: imul rsi, rdi
    rsi = v3818;

    // 0x1427869fb: imul rax, r8
    rax = v3884;

    // 0x142786a0f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3050;

    // 0x142786a39: mov rdi, rsi
    rdi = v3925;

    // 0x142786a48: mov r9, rsi
    r9 = v3925;

    // 0x142786aa9: mov r8, rsi
    r8 = v3925;

    // 0x142786aac: mov rax, rsi
    rax = v3925;

    // 0x142786b21: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3089;

    // 0x142786b43: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3102;

    // 0x142786b4a: sub rcx, rdx
    rcx = t2;

    // 0x142786b4d: add rcx, rax
    rcx = t3;

    // 0x142786b50: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4423;

    // 0x142786b55: add rcx, rdx
    rcx = t4;

    // 0x142786b70: mov r12, qword ptr [rbp - 0x68]
    r12 = v3637;

    // 0x142786b85: mov r14, qword ptr [rbp - 0x60]
    r14 = v3847;

    // 0x142786b8c: mov r10, qword ptr [rbp - 0x88]
    r10 = v3452;

    // 0x142786b93: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3616;

    // 0x142786ba1: imul rdx, r13
    rdx = v4502;

    // 0x142786bb3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2846;

    // 0x142786bbd: mov rdx, r10
    rdx = v4498;

    // 0x142786bc0: mov rax, r10
    rax = v4498;

    // 0x142786bd3: imul rsi, r13
    rsi = v4560;

    // 0x142786c0c: mov r15, r8
    r15 = v4623;

    // 0x142786c0f: mov r10, qword ptr [rbp - 0x70]
    r10 = v2998;

    // 0x142786c16: mov rdx, r15
    rdx = v4629;

    // 0x142786c29: imul rsi, r13
    rsi = v4649;

    // 0x142786c4e: mov rdx, r8
    rdx = v4623;

    // 0x142786c51: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2831;

    // 0x142786c6b: imul rsi, r13
    rsi = v4712;

    // 0x142786c90: mov rdx, r15
    rdx = v4629;

    // 0x142786ca3: imul rsi, r13
    rsi = v4782;

    // 0x142786cc9: mov rcx, rax
    rcx = v4548;

    // 0x142786cdc: mov rdi, rsi
    rdi = v4835;

    // 0x142786cdf: mov r11, qword ptr [rbp - 0x28]
    r11 = v2939;

    // 0x142786ce3: imul rdi, r11
    rdi = v4843;

    // 0x142786ce7: mov rcx, r8
    rcx = v4692;

    // 0x142786d19: mov r12, qword ptr [rbp - 0x18]
    r12 = v3714;

    // 0x142786d1d: imul r9, r12
    r9 = v4896;

    // 0x142786d27: imul rsi, r14
    rsi = v4934;

    // 0x142786d38: mov r9, qword ptr [rbp - 0x98]
    r9 = v2972;

    // 0x142786d3f: sub rsi, r9
    rsi = v4964;

    // 0x142786d47: mov r8, qword ptr [rbp - 0x10]
    r8 = v2985;

    // 0x142786d4b: sbb rdi, r8
    rdi = v4976;

    // 0x142786d52: imul rsi, r12
    rsi = v4968;

    // 0x142786d56: add rsi, r9
    rsi = v4992;

    // 0x142786d86: mov rsi, r15
    rsi = v4629;

    // 0x142786d99: imul rdi, r13
    rdi = v5060;

    // 0x142786dbf: mov rdi, rax
    rdi = v4548;

    // 0x142786dc2: mov r10, rax
    r10 = v4548;

    // 0x142786de5: mov rcx, rsi
    rcx = v5115;

    // 0x142786de8: mov r9, r11
    r9 = v4845;

    // 0x142786deb: imul rcx, r11
    rcx = v5140;

    // 0x142786e05: mov r11, qword ptr [rbp - 0x68]
    r11 = v3637;

    // 0x142786e0f: imul r8, r12
    r8 = v5166;

    // 0x142786e19: imul rsi, r14
    rsi = v5204;

    // 0x142786e31: mov r8, qword ptr [rbp - 0x40]
    r8 = v3024;

    // 0x142786e35: sub rcx, r8
    rcx = v5234;

    // 0x142786e44: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3011;

    // 0x142786e48: sbb rsi, rdi
    rsi = v5257;

    // 0x142786e4f: imul rcx, r12
    rcx = v5249;

    // 0x142786e53: add rcx, r8
    rcx = v5284;

    // 0x142786e76: mov r14, qword ptr [rbp - 0x30]
    r14 = v2922;

    // 0x142786e81: sub rcx, r14
    rcx = t5;

    // 0x142786e84: imul rcx, r13
    rcx = v5335;

    // 0x142786e99: mov rdx, r10
    rdx = v5103;

    // 0x142786eac: mov rdi, rcx
    rdi = v5379;

    // 0x142786eaf: mov r8, rcx
    r8 = v5379;

    // 0x142786eb2: imul rdi, r9
    rdi = v5387;

    // 0x142786eb6: mov r10, r9
    r10 = v5142;

    // 0x142786eb9: mov rcx, r14
    rcx = v5331;

    // 0x142786ebc: mov r13, r14
    r13 = v5331;

    // 0x142786ebf: sub rcx, r11
    rcx = t6;

    // 0x142786ed6: add rcx, rdx
    rcx = t7;

    // 0x142786ed9: sub rcx, rax
    rcx = t8;

    // 0x142786edc: sub rcx, rdi
    rcx = t9;

    // 0x142786ee9: add rsi, rcx
    rsi = t10;

    // 0x142786eec: imul rsi, r12
    rsi = v5455;

    // 0x142786ef0: mov r14, r8
    r14 = v5389;

    // 0x142786ef6: sub r14, rsi
    r14 = t11;

    // 0x142786f0c: add rdi, rsi
    rdi = t12;

    // 0x142786f51: imul r8, r12
    r8 = v5577;

    // 0x142786f7c: imul rsi, r10
    rsi = v5637;

    // 0x142786f80: mov r10, qword ptr [rbp - 0x70]
    r10 = v2998;

    // 0x142786fad: imul r8, r12
    r8 = v5685;

    // 0x142786fcd: mov r11, qword ptr [rbp - 0x60]
    r11 = v3847;

    // 0x142786fd1: imul rdi, r11
    rdi = v5732;

    // 0x142786fec: mov r8, qword ptr [rbp - 0x38]
    r8 = v3742;

    // 0x142787016: imul rdi, r12
    rdi = v5818;

    // 0x14278702d: imul rax, r11
    rax = v5865;

    // 0x142787045: mov r10, qword ptr [rbp - 0x50]
    r10 = v3037;

    // 0x142787049: mov rsi, r10
    rsi = v5906;

    // 0x14278704c: xor rsi, rax
    rsi = t13;

    // 0x14278704f: imul rsi, rax
    rsi = t14;

    // 0x142787053: mov rcx, rsi
    rcx = v5917;

    // 0x142787056: shr rcx, 0x3c
    rcx = t15;

    // 0x14278705a: mov rdx, rsi
    rdx = v5917;

    // 0x14278705d: shr rdx, 0x20
    rdx = t16;

    // 0x142787061: shr rdx, cl
    rdx = t17;

    // 0x14278706e: mov r8, r10
    r8 = v5906;

    // 0x142787071: xor r8, rdi
    r8 = t18;

    // 0x142787074: imul r8, rdi
    r8 = t19;

    // 0x142787078: mov rcx, r8
    rcx = v5957;

    // 0x14278707b: shr rcx, 0x3c
    rcx = t20;

    // 0x14278707f: mov r9, r8
    r9 = v5957;

    // 0x142787082: shr r9, 0x20
    r9 = t21;

    // 0x142787086: shr r9, cl
    r9 = t22;

    // 0x142787089: xor rdx, rsi
    rdx = t23;

    // 0x14278708c: imul rdx, rax
    rdx = t24;

    // 0x142787090: xor r9, r8
    r9 = t25;

    // 0x142787093: imul r9, rdi
    r9 = t26;

    // 0x142787097: xor r9, rdx
    r9 = t27;

    // 0x1427870a4: add rax, r9
    rax = t28;

    // 0x1427870b1: mov rdi, r10
    rdi = v5906;

    // 0x1427870b4: xor rdi, rsi
    rdi = t29;

    // 0x1427870b7: imul rdi, rsi
    rdi = t30;

    // 0x1427870bb: mov rcx, rdi
    rcx = v6036;

    // 0x1427870be: shr rcx, 0x3c
    rcx = t31;

    // 0x1427870c2: mov r8, rdi
    r8 = v6036;

    // 0x1427870c5: shr r8, 0x20
    r8 = t32;

    // 0x1427870c9: shr r8, cl
    r8 = t33;

    // 0x1427870cc: xor r8, rdi
    r8 = t34;

    // 0x1427870cf: imul r8, rsi
    r8 = t35;

    // 0x1427870d3: xor r8, rdx
    r8 = t36;

    // 0x1427870e0: xor rdi, r8
    rdi = t37;

    // 0x1427870ed: mov r8, r10
    r8 = v5906;

    // 0x1427870f0: xor r8, rsi
    r8 = t38;

    // 0x1427870f3: imul r8, rsi
    r8 = t39;

    // 0x1427870f7: mov rcx, r8
    rcx = v6103;

    // 0x1427870fa: shr rcx, 0x3c
    rcx = t40;

    // 0x1427870fe: mov r9, r8
    r9 = v6103;

    // 0x142787101: shr r9, 0x20
    r9 = t41;

    // 0x142787105: shr r9, cl
    r9 = t42;

    // 0x142787108: xor r9, r8
    r9 = t43;

    // 0x14278710b: imul r9, rsi
    r9 = t44;

    // 0x14278710f: xor r9, rdx
    r9 = t45;

    // 0x14278711c: xor rcx, r9
    rcx = t46;

    // 0x14278711f: imul r14, r11
    r14 = v5477;

    // 0x14278712c: or rcx, rdi
    rcx = t47;

    // 0x14278712f: sete sil
    rsi = t48;

    // 0x14278713d: mov r9, r10
    r9 = v5906;

    // 0x142787140: xor r9, rdi
    r9 = t49;

    // 0x142787143: imul r9, rdi
    r9 = t50;

    // 0x142787147: mov rcx, r9
    rcx = v6201;

    // 0x14278714a: shr rcx, 0x3c
    rcx = t51;

    // 0x14278714e: mov r8, r9
    r8 = v6201;

    // 0x142787151: shr r8, 0x20
    r8 = t52;

    // 0x142787155: shr r8, cl
    r8 = t53;

    // 0x142787158: xor r8, r9
    r8 = t54;

    // 0x14278715b: imul r8, rdi
    r8 = t55;

    // 0x14278715f: xor r8, rdx
    r8 = t56;

    // 0x142787174: sete cl
    rcx = t57;

    // 0x142787177: and ecx, esi
    rcx = t58;

    // 0x142787179: mov r11, rcx
    r11 = v6263;

    // 0x14278718a: mov r8, r13
    r8 = v5399;

    // 0x14278718d: xor r8, rsi
    r8 = t59;

    // 0x142787190: imul r8, rsi
    r8 = t60;

    // 0x142787194: mov rcx, r8
    rcx = v6294;

    // 0x142787197: shr rcx, 0x3c
    rcx = t61;

    // 0x14278719b: mov rdi, r8
    rdi = v6294;

    // 0x14278719e: shr rdi, 0x20
    rdi = t62;

    // 0x1427871a2: shr rdi, cl
    rdi = t63;

    // 0x1427871af: mov r10, r13
    r10 = v5399;

    // 0x1427871b2: mov r15, r13
    r15 = v5399;

    // 0x1427871b5: xor r10, r9
    r10 = t64;

    // 0x1427871b8: imul r10, r9
    r10 = t65;

    // 0x1427871bc: mov rcx, r10
    rcx = v6336;

    // 0x1427871bf: shr rcx, 0x3c
    rcx = t66;

    // 0x1427871c3: mov rdx, r10
    rdx = v6336;

    // 0x1427871c6: shr rdx, 0x20
    rdx = t67;

    // 0x1427871ca: shr rdx, cl
    rdx = t68;

    // 0x1427871cd: xor rdi, r8
    rdi = t69;

    // 0x1427871d0: imul rdi, rsi
    rdi = t70;

    // 0x1427871d4: xor rdx, r10
    rdx = t71;

    // 0x1427871d7: imul rdx, r9
    rdx = t72;

    // 0x1427871db: xor rdi, rdx
    rdi = t73;

    // 0x1427871e8: xor rsi, rdi
    rsi = t74;

    // 0x1427871f5: mov r8, r13
    r8 = v5399;

    // 0x1427871f8: xor r8, rdi
    r8 = t75;

    // 0x1427871fb: imul r8, rdi
    r8 = t76;

    // 0x1427871ff: mov rcx, r8
    rcx = v6414;

    // 0x142787202: shr rcx, 0x3c
    rcx = t77;

    // 0x142787206: mov r9, r8
    r9 = v6414;

    // 0x142787209: shr r9, 0x20
    r9 = t78;

    // 0x14278720d: shr r9, cl
    r9 = t79;

    // 0x142787210: xor r9, r8
    r9 = t80;

    // 0x142787213: imul r9, rdi
    r9 = t81;

    // 0x142787217: xor r9, rdx
    r9 = t82;

    // 0x142787224: xor rdi, r9
    rdi = t83;

    // 0x142787231: mov r9, r13
    r9 = v5399;

    // 0x142787234: xor r9, r8
    r9 = t84;

    // 0x142787237: imul r9, r8
    r9 = t85;

    // 0x14278723b: mov rcx, r9
    rcx = v6481;

    // 0x14278723e: shr rcx, 0x3c
    rcx = t86;

    // 0x142787242: mov r10, r9
    r10 = v6481;

    // 0x142787245: shr r10, 0x20
    r10 = t87;

    // 0x142787249: shr r10, cl
    r10 = t88;

    // 0x14278724c: or rdi, rsi
    rdi = t89;

    // 0x14278724f: xor r10, r9
    r10 = t90;

    // 0x142787252: imul r10, r8
    r10 = t91;

    // 0x142787256: xor r10, rdx
    r10 = t92;

    // 0x142787263: xor rcx, r10
    rcx = t93;

    // 0x142787266: imul rax, r11
    rax = t94;

    // 0x14278726a: mov rsi, rbx
    rsi = v4537;

    // 0x142787276: mov r14, rsi
    r14 = v6548;

    // 0x142787279: mov r8, qword ptr [rbp - 0x28]
    r8 = v2939;

    // 0x14278728e: sub rsi, rax
    rsi = t95;

    // 0x142787291: imul rsi, r9
    rsi = v6587;

    // 0x142787295: or rcx, rdi
    rcx = t96;

    // 0x14278729d: sete cl
    rcx = t97;

    // 0x1427872a4: and ecx, r8d
    rcx = t98;

    // 0x1427872a7: mov r10, rcx
    r10 = v6615;

    // 0x1427872b8: mov r8, r13
    r8 = v5399;

    // 0x1427872bb: xor r8, rdi
    r8 = t99;

    // 0x1427872be: imul r8, rdi
    r8 = t100;

    // 0x1427872c2: mov rcx, r8
    rcx = v6646;

    // 0x1427872c5: shr rcx, 0x3c
    rcx = t101;

    // 0x1427872c9: mov r9, r8
    r9 = v6646;

    // 0x1427872cc: shr r9, 0x20
    r9 = t102;

    // 0x1427872d0: shr r9, cl
    r9 = t103;

    // 0x1427872d3: xor r9, r8
    r9 = t104;

    // 0x1427872d6: imul r9, rdi
    r9 = t105;

    // 0x1427872da: xor r9, rdx
    r9 = t106;

    // 0x1427872dd: add rsi, rax
    rsi = t107;

    // 0x1427872e0: sub r9, rsi
    r9 = t108;

    // 0x1427872ed: add rdx, r9
    rdx = t109;

    // 0x1427872f0: imul rdx, r10
    rdx = t110;

    // 0x1427872f4: add rdx, rsi
    rdx = t111;

    // 0x142787301: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3115;

    // 0x142787308: mov rdi, r10
    rdi = v6733;

    // 0x14278730b: xor rdi, rax
    rdi = t112;

    // 0x14278730e: imul rdi, rax
    rdi = t113;

    // 0x142787312: mov rcx, rdi
    rcx = v6744;

    // 0x142787315: shr rcx, 0x3c
    rcx = t114;

    // 0x142787319: mov rsi, rdi
    rsi = v6744;

    // 0x14278731c: shr rsi, 0x20
    rsi = t115;

    // 0x142787320: shr rsi, cl
    rsi = t116;

    // 0x14278732d: mov r9, r10
    r9 = v6733;

    // 0x142787330: mov r11, r10
    r11 = v6733;

    // 0x142787333: xor r9, r8
    r9 = t117;

    // 0x142787336: imul r9, r8
    r9 = t118;

    // 0x14278733a: mov rcx, r9
    rcx = v6786;

    // 0x14278733d: shr rcx, 0x3c
    rcx = t119;

    // 0x142787341: mov r10, r9
    r10 = v6786;

    // 0x142787344: shr r10, 0x20
    r10 = t120;

    // 0x142787348: shr r10, cl
    r10 = t121;

    // 0x14278734b: xor rsi, rdi
    rsi = t122;

    // 0x14278734e: imul rsi, rax
    rsi = t123;

    // 0x142787352: xor r10, r9
    r10 = t124;

    // 0x142787355: imul r10, r8
    r10 = t125;

    // 0x142787359: xor r10, rsi
    r10 = t126;

    // 0x142787366: xor rdi, r10
    rdi = t127;

    // 0x142787373: mov r10, r11
    r10 = v6777;

    // 0x142787376: mov r8, r11
    r8 = v6777;

    // 0x142787379: xor r8, rax
    r8 = t128;

    // 0x14278737c: imul r8, rax
    r8 = t129;

    // 0x142787380: mov rcx, r8
    rcx = v6866;

    // 0x142787383: shr rcx, 0x3c
    rcx = t130;

    // 0x142787387: mov r9, r8
    r9 = v6866;

    // 0x14278738a: shr r9, 0x20
    r9 = t131;

    // 0x14278738e: shr r9, cl
    r9 = t132;

    // 0x142787391: xor r9, r8
    r9 = t133;

    // 0x142787394: imul r9, rax
    r9 = t134;

    // 0x142787398: xor r9, rsi
    r9 = t135;

    // 0x1427873a5: xor rcx, r9
    rcx = t136;

    // 0x1427873b8: sub rax, rdx
    rax = t137;

    // 0x1427873c3: imul rax, r8
    rax = v6933;

    // 0x1427873c7: or rcx, rdi
    rcx = t138;

    // 0x1427873ca: sete bl
    rbx = t139;

    // 0x1427873d7: mov r8, r11
    r8 = v6777;

    // 0x1427873da: xor r8, rdi
    r8 = t140;

    // 0x1427873dd: imul r8, rdi
    r8 = t141;

    // 0x1427873e1: mov rcx, r8
    rcx = v6978;

    // 0x1427873e4: shr rcx, 0x3c
    rcx = t142;

    // 0x1427873e8: mov r9, r8
    r9 = v6978;

    // 0x1427873eb: shr r9, 0x20
    r9 = t143;

    // 0x1427873ef: shr r9, cl
    r9 = t144;

    // 0x1427873f2: and bl, r12b
    rbx = t145;

    // 0x1427873f5: xor r9, r8
    r9 = t146;

    // 0x1427873f8: imul r9, rdi
    r9 = t147;

    // 0x1427873fc: xor r9, rsi
    r9 = t148;

    // 0x14278740e: sete dil
    rdi = t149;

    // 0x142787412: mov r11, rdi
    r11 = v7049;

    // 0x14278741f: mov r8, r10
    r8 = v6855;

    // 0x142787422: xor r8, rdi
    r8 = t150;

    // 0x142787425: imul r8, rdi
    r8 = t151;

    // 0x142787429: mov rcx, r8
    rcx = v7064;

    // 0x14278742c: shr rcx, 0x3c
    rcx = t152;

    // 0x142787430: mov r9, r8
    r9 = v7064;

    // 0x142787433: shr r9, 0x20
    r9 = t153;

    // 0x142787437: shr r9, cl
    r9 = t154;

    // 0x14278743a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3089;

    // 0x14278743e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5343;

    // 0x142787446: xor r9, r8
    r9 = t155;

    // 0x142787449: imul r9, rdi
    r9 = t156;

    // 0x14278744d: xor r9, rsi
    r9 = t157;

    // 0x142787457: mov rcx, r9
    rcx = v7119;

    // 0x14278745a: sub rcx, rdx
    rcx = t158;

    // 0x14278745d: sub rcx, rax
    rcx = t159;

    // 0x14278746a: add rsi, rcx
    rsi = t160;

    // 0x14278746d: movzx ecx, bl
    rcx = t161;

    // 0x142787470: and r11d, ecx
    r11 = t162;

    // 0x142787473: mov rbx, r11
    rbx = v7170;

    // 0x142787480: mov rdi, r13
    rdi = v5399;

    // 0x142787483: xor rdi, r9
    rdi = t163;

    // 0x142787486: imul rdi, r9
    rdi = t164;

    // 0x14278748a: mov rcx, rdi
    rcx = v7190;

    // 0x14278748d: shr rcx, 0x3c
    rcx = t165;

    // 0x142787491: mov r8, rdi
    r8 = v7190;

    // 0x142787494: shr r8, 0x20
    r8 = t166;

    // 0x142787498: shr r8, cl
    r8 = t167;

    // 0x14278749b: xor r8, rdi
    r8 = t168;

    // 0x1427874a8: mov r11, r13
    r11 = v5399;

    // 0x1427874ab: xor r11, r10
    r11 = t169;

    // 0x1427874ae: imul r11, r10
    r11 = t170;

    // 0x1427874b2: mov rcx, r11
    rcx = v7237;

    // 0x1427874b5: shr rcx, 0x3c
    rcx = t171;

    // 0x1427874b9: mov rdi, r11
    rdi = v7237;

    // 0x1427874bc: shr rdi, 0x20
    rdi = t172;

    // 0x1427874c0: shr rdi, cl
    rdi = t173;

    // 0x1427874c3: imul r8, r9
    r8 = t174;

    // 0x1427874c7: xor rdi, r11
    rdi = t175;

    // 0x1427874ca: imul rdi, r10
    rdi = t176;

    // 0x1427874ce: xor r8, rdi
    r8 = t177;

    // 0x1427874db: mov r10, r13
    r10 = v5399;

    // 0x1427874de: xor r10, r9
    r10 = t178;

    // 0x1427874e1: imul r10, r9
    r10 = t179;

    // 0x1427874e5: mov rcx, r10
    rcx = v7299;

    // 0x1427874e8: shr rcx, 0x3c
    rcx = t180;

    // 0x1427874ec: mov r11, r10
    r11 = v7299;

    // 0x1427874ef: shr r11, 0x20
    r11 = t181;

    // 0x1427874f3: shr r11, cl
    r11 = t182;

    // 0x142787500: xor rcx, r8
    rcx = t183;

    // 0x142787503: xor r11, r10
    r11 = t184;

    // 0x142787506: imul r11, r9
    r11 = t185;

    // 0x14278750a: xor r11, rdi
    r11 = t186;

    // 0x142787517: xor r8, r11
    r8 = t187;

    // 0x14278751a: or r8, rcx
    r8 = t188;

    // 0x142787527: mov r10, r13
    r10 = v5399;

    // 0x14278752a: xor r10, r9
    r10 = t189;

    // 0x14278752d: imul r10, r9
    r10 = t190;

    // 0x142787531: mov rcx, r10
    rcx = v7382;

    // 0x142787534: shr rcx, 0x3c
    rcx = t191;

    // 0x142787538: mov r11, r10
    r11 = v7382;

    // 0x14278753b: shr r11, 0x20
    r11 = t192;

    // 0x14278753f: shr r11, cl
    r11 = t193;

    // 0x142787542: xor r11, r10
    r11 = t194;

    // 0x142787545: imul r11, r9
    r11 = t195;

    // 0x142787549: xor r11, rdi
    r11 = t196;

    // 0x142787556: xor rcx, r11
    rcx = t197;

    // 0x142787559: imul rsi, rbx
    rsi = t198;

    // 0x14278755d: mov r12, rbx
    r12 = v7177;

    // 0x142787564: mov r13, qword ptr [rbp - 0x60]
    r13 = v3847;

    // 0x14278756e: lea r9, [rax + rsi]
    r9 = t199;

    // 0x142787572: add r9, rdx
    r9 = t200;

    // 0x14278757f: sub r11, r9
    r11 = t201;

    // 0x14278758a: imul r11, r10
    r11 = v7478;

    // 0x142787591: or rcx, r8
    rcx = t202;

    // 0x142787594: sete r10b
    r10 = t203;

    // 0x1427875a2: mov rbx, r15
    rbx = v6327;

    // 0x1427875a5: xor rbx, r8
    rbx = t204;

    // 0x1427875a8: imul rbx, r8
    rbx = t205;

    // 0x1427875ac: mov rcx, rbx
    rcx = v7530;

    // 0x1427875af: shr rcx, 0x3c
    rcx = t206;

    // 0x1427875b3: mov r15, rbx
    r15 = v7530;

    // 0x1427875b6: shr r15, 0x20
    r15 = t207;

    // 0x1427875ba: shr r15, cl
    r15 = t208;

    // 0x1427875bd: xor r15, rbx
    r15 = t209;

    // 0x1427875c0: imul r15, r8
    r15 = t210;

    // 0x1427875c4: xor r15, rdi
    r15 = t211;

    // 0x1427875ce: mov rcx, r15
    rcx = v7570;

    // 0x1427875d1: sub rcx, rdx
    rcx = t212;

    // 0x1427875d4: sub rcx, rax
    rcx = t213;

    // 0x1427875d7: sub rcx, rsi
    rcx = t214;

    // 0x1427875da: sub rcx, r11
    rcx = t215;

    // 0x1427875e7: add rax, rcx
    rax = t216;

    // 0x1427875ea: add r9, qword ptr [rbp - 0xd0]
    r9 = t217;

    // 0x1427875f1: add r9, r11
    r9 = t218;

    // 0x1427875fe: add rcx, r9
    rcx = t219;

    // 0x142787601: and r10d, r13d
    r10 = t220;

    // 0x142787608: imul rax, r10
    rax = t221;

    // 0x14278760c: add rcx, rax
    rcx = t222;

    // 0x14278763f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x142787646: sub rax, r10
    rax = t223;

    // 0x142787649: imul rax, qword ptr [rbp - 0x28]
    rax = v7751;

    // 0x142787658: imul r8, r10
    r8 = t224;

    // 0x14278765c: sub r8, rax
    r8 = t225;

    // 0x14278765f: imul r8, r12
    r8 = t226;

    // 0x142787663: mov r13, qword ptr [rbp - 0x118]
    r13 = v2957;

    // 0x14278766a: mov ecx, r13d
    rcx = t227;

    // 0x14278766d: and ecx, 0x8d859
    rcx = t228;

    // 0x142787673: add ecx, ecx
    rcx = t229;

    // 0x14278767a: lea ebx, [rdx + r13]
    rbx = t230;

    // 0x142787683: and ebx, esi
    rbx = t231;

    // 0x142787685: neg ecx
    rcx = t232;

    // 0x142787687: add ecx, r13d
    rcx = t233;

    // 0x14278768a: add ecx, 0x48d859
    rcx = t234;

    // 0x142787690: and ecx, esi
    rcx = t235;

    // 0x142787692: mov r9, r13
    r9 = v7781;

    // 0x142787695: shr r9, 0x17
    r9 = t236;

    // 0x142787699: mov rsi, r13
    rsi = v7781;

    // 0x14278769c: shr rsi, 0x16
    rsi = t237;

    // 0x1427876a0: and esi, 0x565ec9
    rsi = t238;

    // 0x1427876ab: setb r11b
    r11 = t239;

    // 0x1427876b3: seta dil
    rdi = t240;

    // 0x1427876b7: add r9d, r11d
    r9 = t241;

    // 0x1427876bf: lea edx, [r9 + rbx]
    rdx = t242;

    // 0x1427876c3: mov r14d, edx
    r14 = t242;

    // 0x1427876c6: sub edx, esi
    rdx = t243;

    // 0x1427876c8: sub edx, edi
    rdx = t244;

    // 0x1427876ca: mov r15d, edx
    r15 = t244;

    // 0x1427876cd: shl rdx, 0x17
    rdx = t245;

    // 0x1427876d1: or rdx, rcx
    rdx = t246;

    // 0x1427876d9: and r14d, ecx
    r14 = t247;

    // 0x1427876dc: and r15d, ecx
    r15 = t248;

    // 0x1427876df: mov rcx, r13
    rcx = v7781;

    // 0x1427876e2: shr rcx, 0x2e
    rcx = t249;

    // 0x1427876e6: shr r13, 0x2d
    r13 = t250;

    // 0x1427876ea: and r13d, 0x327ec
    r13 = t251;

    // 0x1427876f7: setb r12b
    r12 = t252;

    // 0x142787704: sete bl
    rbx = t253;

    // 0x142787707: and ebx, r11d
    rbx = t254;

    // 0x14278770a: or ebx, r12d
    rbx = t255;

    // 0x142787713: seta r9b
    r9 = t256;

    // 0x142787717: add esi, edi
    rsi = t257;

    // 0x142787719: neg esi
    rsi = t258;

    // 0x142787724: sete r11b
    r11 = t259;

    // 0x142787728: and r11d, edi
    r11 = t260;

    // 0x14278772b: or r11d, r9d
    r11 = t261;

    // 0x14278772e: or r11d, r13d
    r11 = t262;

    // 0x142787731: add ebx, ecx
    rbx = t263;

    // 0x142787733: sub ebx, r11d
    rbx = t264;

    // 0x142787736: add ebx, 0x193f6
    rbx = t265;

    // 0x14278773c: shl rbx, 0x2e
    rbx = t266;

    // 0x14278774a: and rdx, rcx
    rdx = t267;

    // 0x14278774d: add rdx, rbx
    rdx = t268;

    // 0x142787750: lea rcx, [rax + r10]
    rcx = t269;

    // 0x142787754: add rax, r8
    rax = t270;

    // 0x142787757: neg rax
    rax = t271;

    // 0x14278775a: mov rsi, rax
    rsi = v8190;

    // 0x14278775d: sub rsi, r10
    rsi = t272;

    // 0x142787760: add rsi, rdx
    rsi = t273;

    // 0x142787763: add r8, rcx
    r8 = t274;

    // 0x142787766: mov r14, qword ptr [rbp - 0x18]
    r14 = v7486;

    // 0x14278776a: imul rsi, r14
    rsi = v8208;

    // 0x14278776e: sub rax, rsi
    rax = t275;

    // 0x142787771: add r8, rsi
    r8 = t276;

    // 0x142787774: mov r15, qword ptr [rbp - 0x10]
    r15 = v7659;

    // 0x142787778: imul rax, r15
    rax = t277;

    // 0x14278777c: add r8, rax
    r8 = t278;

    // 0x14278777f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3050;

    // 0x142787786: mov rdi, r9
    rdi = v8260;

    // 0x142787797: mov rax, rdi
    rax = v8264;

    // 0x14278779d: mov rsi, rax
    rsi = v8275;

    // 0x1427877c9: mov bl, byte ptr [rbp - 0x58]
    rbx = t279;

    // 0x1427877cc: or bl, byte ptr [rbp - 0x48]
    rbx = t280;

    // 0x1427877de: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7177;

    // 0x1427877e2: or rdi, r9
    rdi = v8349;

    // 0x1427877e9: mov r11, qword ptr [rbp - 0x120]
    r11 = v3658;

    // 0x1427877f0: imul r11, rdi
    r11 = t281;

    // 0x1427877f4: or r15, r14
    r15 = t282;

    // 0x1427877f7: add rax, rsi
    rax = v8280;

    // 0x14278782a: mov r14, rax
    r14 = v8382;

    // 0x14278783d: mov rcx, rax
    rcx = v8382;

    // 0x14278785c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5511;

    // 0x142787860: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5599;

    // 0x142787867: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6159;

    // 0x142787885: mov r12, rax
    r12 = v8382;

    // 0x1427878b9: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5770;

    // 0x1427878c0: mov r13, qword ptr [rbp - 0x100]
    r13 = v5885;

    // 0x1427878d2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2673;

    // 0x1427878d9: mov rax, qword ptr [rbp - 0x30]
    rax = v7681;

    // 0x14278790a: sub rsi, r11
    rsi = t283;

    // 0x14278790d: add rsi, r12
    rsi = t284;

    // 0x142787910: add r11, qword ptr [rbp - 0xa0]
    r11 = t285;

    // 0x142787917: imul rsi, r15
    rsi = t286;

    // 0x14278791b: add r11, rsi
    r11 = t287;

    // 0x142787922: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2831;

    // 0x142787929: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5548;

    // 0x14278793d: mov r9, qword ptr [rbp - 0x28]
    r9 = v6941;

    // 0x142787941: imul rax, r9
    rax = v8853;

    // 0x142787956: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7177;

    // 0x14278795a: imul rcx, rsi
    rcx = t288;

    // 0x14278795e: add rcx, rax
    rcx = t289;

    // 0x142787961: add rdx, rcx
    rdx = t290;

    // 0x142787964: neg rcx
    rcx = t291;

    // 0x142787967: imul rcx, r15
    rcx = t292;

    // 0x14278796b: add rcx, rdx
    rcx = t293;

    // 0x142787972: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5401;

    // 0x142787979: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t294;

    // 0x14278798a: add rax, rcx
    rax = t295;

    // 0x14278798d: mov rcx, rsi
    rcx = v8881;

    // 0x142787990: mov r13, qword ptr [rbp - 0x10]
    r13 = v7659;

    // 0x142787994: or rcx, r13
    rcx = t296;

    // 0x142787997: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8331;

    // 0x14278799e: mov rdx, r12
    rdx = v8965;

    // 0x1427879a1: mov r11, qword ptr [rbp - 0x18]
    r11 = v7486;

    // 0x1427879a5: or rdx, r11
    rdx = v8969;

    // 0x1427879a8: or rdx, rcx
    rdx = t297;

    // 0x1427879ab: imul rax, rdx
    rax = t298;

    // 0x1427879af: add rax, qword ptr [rbp - 0xe0]
    rax = t299;

    // 0x1427879c4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2846;

    // 0x1427879db: or r9, r11
    r9 = v8861;

    // 0x1427879de: mov r8, qword ptr [rbp - 0x38]
    r8 = v6263;

    // 0x1427879e2: or r8, qword ptr [rbp - 0x50]
    r8 = t300;

    // 0x1427879e6: or r8, r9
    r8 = t301;

    // 0x1427879e9: or r8, rcx
    r8 = t302;

    // 0x1427879ec: or r8, qword ptr [rbp - 0x40]
    r8 = t303;

    // 0x1427879f0: imul r8, rdi
    r8 = t304;

    // 0x1427879f4: mov r11, qword ptr [rbp - 0x68]
    r11 = v3637;

    // 0x142787a08: add rdi, r8
    rdi = t305;

    // 0x142787a1f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3050;

    // 0x142787a36: imul rdi, rdx
    rdi = t306;

    // 0x142787a47: add rdx, rdi
    rdx = t307;

    // 0x142787a51: or r9, rcx
    r9 = t308;

    // 0x142787a57: mov cl, byte ptr [rbp - 0x48]
    rcx = t309;

    // 0x142787a5a: or cl, al
    rcx = t309;

    // 0x142787a5c: mov dl, byte ptr [rbp - 1]
    rdx = t310;

    // 0x142787a5f: or dl, al
    rdx = t310;

    // 0x142787a61: and dl, cl
    rdx = t311;

    // 0x142787a63: movzx ecx, dl
    rcx = t312;

    // 0x142787a66: or r9, rcx
    r9 = t313;

    // 0x142787a69: mov rax, qword ptr [rbp - 0x138]
    rax = v3076;

    // 0x142787a70: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3167;

    // 0x142787a77: sub rax, rcx
    rax = t314;

    // 0x142787a7a: imul r9, rax
    r9 = t315;

    // 0x142787a7e: add r9, rcx
    r9 = t316;

    // 0x142787a9b: mov rdi, rcx
    rdi = v9242;

    // 0x142787a9e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3115;

    // 0x142787aa5: sub rdi, rax
    rdi = t317;

    // 0x142787aa8: add rdi, rsi
    rdi = t318;

    // 0x142787aab: imul rdi, r15
    rdi = t319;

    // 0x142787aaf: add rdi, rax
    rdi = t320;

    // 0x142787ab2: mov rax, qword ptr [rbp - 0x150]
    rax = v3141;

    // 0x142787ab9: mov r11, qword ptr [rbp - 0x98]
    r11 = v5234;

    // 0x142787ac3: mov r8, qword ptr [rbp - 0x158]
    r8 = v3128;

    // 0x142787aca: mov r14, qword ptr [rbp - 0x90]
    r14 = v5257;

    // 0x142787adb: mov r9, qword ptr [rbp - 0x60]
    r9 = v3847;

    // 0x142787ae2: or r9, r12
    r9 = v9328;

    // 0x142787ae5: or r9, r13
    r9 = t321;

    // 0x142787ae8: mov r12, qword ptr [rbp - 0x20]
    r12 = v7177;

    // 0x142787aec: or r9, r12
    r9 = t322;

    // 0x142787aef: mul r9
    rax = t323;
    rdx = t324;

    // 0x142787af9: imul r9, r8
    r9 = t325;

    // 0x142787afd: or r9, rdx
    r9 = t326;

    // 0x142787b00: add rax, r11
    rax = t327;

    // 0x142787b03: adc r9, r14
    r9 = t328;

    // 0x142787b14: mov rax, qword ptr [rbp - 0x148]
    rax = v3063;

    // 0x142787b1b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3154;

    // 0x142787b22: sub rdx, rax
    rdx = t329;

    // 0x142787b25: imul rdx, qword ptr [rbp - 0x58]
    rdx = t330;

    // 0x142787b2a: sub rcx, rax
    rcx = t331;

    // 0x142787b2d: add rcx, rsi
    rcx = t332;

    // 0x142787b30: add rax, rdx
    rax = t333;

    // 0x142787b33: sub rcx, rdx
    rcx = t334;

    // 0x142787b36: imul rcx, r15
    rcx = t335;

    // 0x142787b3a: add rcx, rax
    rcx = t336;

    // 0x142787b44: mov r9, qword ptr [rbp - 0x70]
    r9 = v2998;

    // 0x142787b48: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7119;

    // 0x142787b4f: sub rcx, r9
    rcx = t337;

    // 0x142787b5c: add rax, rcx
    rax = t338;

    // 0x142787b5f: imul rax, r12
    rax = t339;

    // 0x142787b63: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7570;

    // 0x142787b6a: sub rcx, r9
    rcx = t340;

    // 0x142787b6d: sub rcx, rax
    rcx = t341;

    // 0x142787b70: mov rdx, rcx
    rdx = v9530;

    // 0x142787b7d: add rcx, rdx
    rcx = t342;

    // 0x142787b80: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x142787b8a: add rdx, rax
    rdx = t343;

    // 0x142787b97: add rax, rdx
    rax = t344;

    // 0x142787b9a: imul rcx, r13
    rcx = t345;

    // 0x142787b9e: add rax, rcx
    rax = t346;

    // 0x142787bb2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6263;

    // 0x142787bb6: imul rax, rdx
    rax = t347;

    // 0x142787bc4: imul rcx, rdx
    rcx = t348;

    // 0x142787bc8: mov r10, qword ptr [rbp - 0x40]
    r10 = v6615;

    // 0x142787bcc: or r10, qword ptr [rbp - 0x50]
    r10 = t349;

    // 0x142787bda: add rdx, rcx
    rdx = t350;

    // 0x142787bdd: imul r10, rdx
    r10 = t351;

    // 0x142787be1: sub rcx, r10
    rcx = t352;

    // 0x142787bee: add rdx, rcx
    rdx = t353;

    // 0x142787bf1: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9648;

    // 0x142787bf6: sub rcx, rdx
    rcx = t354;

    // 0x142787c03: add rsi, rcx
    rsi = t355;

    // 0x142787c06: imul rsi, r12
    rsi = t356;

    // 0x142787c0a: sub rcx, rsi
    rcx = t357;

    // 0x142787c17: add rdi, rcx
    rdi = t358;

    // 0x142787c1a: imul rdi, qword ptr [rbp - 0x18]
    rdi = v9692;

    // 0x142787c1f: sub rcx, rdi
    rcx = t359;

    // 0x142787c2c: add r8, rcx
    r8 = t360;

    // 0x142787c2f: imul r8, r13
    r8 = t361;

    // 0x142787c33: add rax, r9
    rax = t362;

    // 0x142787c36: add rax, r10
    rax = t363;

    // 0x142787c39: add rax, rdx
    rax = t364;

    // 0x142787c3c: add rax, rsi
    rax = t365;

    // 0x142787c3f: add rax, rdi
    rax = t366;

    // 0x142787c42: add rax, r8
    rax = t367;

    // 0x142787c4f: add rcx, rax
    rcx = t368;

    // 0x142787c52: add rcx, qword ptr [rbp - 0x30]
    rcx = t369;

    // 0x142787c56: mov r12, rbx
    r12 = v8718;

    // 0x142787c60: pop rbp
    rbp = v2057;

    // 0x1403f17da: mov rsp, r12
    rsp = v9792;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8252;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8820;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8915;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8989;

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
    rax = v9152;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9232;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9283;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t370;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9475;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v9877;

    // 0x14001603c: mov rax, rcx
    rax = v9820;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v9820;

    // 0x140016056: imul r10, r9
    r10 = t371;

    // 0x14001605a: mov rbx, r10
    rbx = v9965;

    // 0x14001605d: shr rbx, 0x20
    rbx = t372;

    // 0x140016061: mov rcx, r10
    rcx = v9965;

    // 0x140016064: shr rcx, 0x3c
    rcx = t373;

    // 0x140016068: shr rbx, cl
    rbx = t374;

    // 0x14001606b: xor rbx, r10
    rbx = t375;

    // 0x14001606e: imul rbx, r9
    rbx = t376;

    // 0x140016072: xor rbx, rax
    rbx = t377;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t378;

    // 0x140016099: xor rdi, rax
    rdi = t379;

    // 0x14001609c: xor rdi, rcx
    rdi = t380;

    // 0x14001609f: imul rbx, rdx
    rbx = t381;

    // 0x1400160aa: sub rax, rbx
    rax = t382;

    // 0x1400160ad: mov rcx, rdi
    rcx = v10040;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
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
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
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
    *(uint8_t*)0x7fff001fee97 = t397;
    *(uint8_t*)0x7fff001fee96 = t398;
    *(uint8_t*)0x7fff001fee95 = t399;
    *(uint8_t*)0x7fff001fee94 = t400;
    *(uint8_t*)0x7fff001fee93 = t401;
    *(uint8_t*)0x7fff001fee92 = t402;
    *(uint8_t*)0x7fff001fee91 = t403;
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
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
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
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t432;
    *(uint8_t*)0x7fff001fef46 = t433;
    *(uint8_t*)0x7fff001fef45 = t434;
    *(uint8_t*)0x7fff001fef44 = t435;
    *(uint8_t*)0x7fff001fef43 = t436;
    *(uint8_t*)0x7fff001fef42 = t437;
    *(uint8_t*)0x7fff001fef41 = t438;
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
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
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
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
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

    // 0x14044751f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140019354: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140019362: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140019377: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14278660b: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14278661a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x6d;
    *(uint8_t*)0x7fff001fed66 = 0xa2;
    *(uint8_t*)0x7fff001fed65 = 0x94;
    *(uint8_t*)0x7fff001fed64 = 0x9c;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x94;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x142786626: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t467;
    *(uint8_t*)0x7fff001fed8e = t468;
    *(uint8_t*)0x7fff001fed8d = t469;
    *(uint8_t*)0x7fff001fed8c = t470;
    *(uint8_t*)0x7fff001fed8b = t471;
    *(uint8_t*)0x7fff001fed8a = t472;
    *(uint8_t*)0x7fff001fed89 = t473;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x142786632: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x142786660: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9ff76be7bb427c91;

    // 0x142786663: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142786673: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9ff76be7bb427c92;

    // 0x14278669f: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t474;
    *(uint8_t*)0x7fff001fee06 = t475;
    *(uint8_t*)0x7fff001fee05 = t476;
    *(uint8_t*)0x7fff001fee04 = t477;
    *(uint8_t*)0x7fff001fee03 = t478;
    *(uint8_t*)0x7fff001fee02 = t479;
    *(uint8_t*)0x7fff001fee01 = t480;
    *(uint64_t*)0x7fff001fee00 = v2922;

    // 0x1427866b8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t481;
    *(uint8_t*)0x7fff001fed1e = t482;
    *(uint8_t*)0x7fff001fed1d = t483;
    *(uint8_t*)0x7fff001fed1c = t484;
    *(uint8_t*)0x7fff001fed1b = t485;
    *(uint8_t*)0x7fff001fed1a = t486;
    *(uint8_t*)0x7fff001fed19 = t487;
    *(uint64_t*)0x7fff001fed18 = v2957;

    // 0x1427866d0: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x1427866df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2985;

    // 0x1427866eb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2998;

    // 0x1427866f7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3011;

    // 0x142786703: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3024;

    // 0x14278670f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t488;
    *(uint8_t*)0x7fff001fede6 = t489;
    *(uint8_t*)0x7fff001fede5 = t490;
    *(uint8_t*)0x7fff001fede4 = t491;
    *(uint8_t*)0x7fff001fede3 = t492;
    *(uint8_t*)0x7fff001fede2 = t493;
    *(uint8_t*)0x7fff001fede1 = t494;
    *(uint64_t*)0x7fff001fede0 = v3037;

    // 0x14278671b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3050;

    // 0x14278672a: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t495;
    *(uint8_t*)0x7fff001fecee = t496;
    *(uint8_t*)0x7fff001feced = t497;
    *(uint8_t*)0x7fff001fecec = t498;
    *(uint8_t*)0x7fff001feceb = t499;
    *(uint8_t*)0x7fff001fecea = t500;
    *(uint8_t*)0x7fff001fece9 = t501;
    *(uint64_t*)0x7fff001fece8 = v3063;

    // 0x142786739: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t502;
    *(uint8_t*)0x7fff001fecfe = t503;
    *(uint8_t*)0x7fff001fecfd = t504;
    *(uint8_t*)0x7fff001fecfc = t505;
    *(uint8_t*)0x7fff001fecfb = t506;
    *(uint8_t*)0x7fff001fecfa = t507;
    *(uint8_t*)0x7fff001fecf9 = t508;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x142786748: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t509;
    *(uint8_t*)0x7fff001fee16 = t510;
    *(uint8_t*)0x7fff001fee15 = t511;
    *(uint8_t*)0x7fff001fee14 = t512;
    *(uint8_t*)0x7fff001fee13 = t513;
    *(uint8_t*)0x7fff001fee12 = t514;
    *(uint8_t*)0x7fff001fee11 = t515;
    *(uint64_t*)0x7fff001fee10 = v3089;

    // 0x142786754: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t516;
    *(uint8_t*)0x7fff001fed96 = t517;
    *(uint8_t*)0x7fff001fed95 = t518;
    *(uint8_t*)0x7fff001fed94 = t519;
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint64_t*)0x7fff001fed90 = v3102;

    // 0x142786763: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t523;
    *(uint8_t*)0x7fff001fed76 = t524;
    *(uint8_t*)0x7fff001fed75 = t525;
    *(uint8_t*)0x7fff001fed74 = t526;
    *(uint8_t*)0x7fff001fed73 = t527;
    *(uint8_t*)0x7fff001fed72 = t528;
    *(uint8_t*)0x7fff001fed71 = t529;
    *(uint64_t*)0x7fff001fed70 = v3115;

    // 0x142786772: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3128;

    // 0x142786781: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3141;

    // 0x142786790: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t530;
    *(uint8_t*)0x7fff001fecd6 = t531;
    *(uint8_t*)0x7fff001fecd5 = t532;
    *(uint8_t*)0x7fff001fecd4 = t533;
    *(uint8_t*)0x7fff001fecd3 = t534;
    *(uint8_t*)0x7fff001fecd2 = t535;
    *(uint8_t*)0x7fff001fecd1 = t536;
    *(uint64_t*)0x7fff001fecd0 = v3154;

    // 0x14278679f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xca;
    *(uint8_t*)0x7fff001fecf6 = 0xbf;
    *(uint8_t*)0x7fff001fecf5 = 0xcd;
    *(uint8_t*)0x7fff001fecf4 = 0x74;
    *(uint8_t*)0x7fff001fecf3 = 0x73;
    *(uint8_t*)0x7fff001fecf2 = 0x9;
    *(uint8_t*)0x7fff001fecf1 = 0xcd;
    *(uint64_t*)0x7fff001fecf0 = v3167;

    // 0x1427867b5: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecc7 = t502;
    *(uint8_t*)0x7fff001fecc6 = t503;
    *(uint8_t*)0x7fff001fecc5 = t504;
    *(uint8_t*)0x7fff001fecc4 = t505;
    *(uint8_t*)0x7fff001fecc3 = t506;
    *(uint8_t*)0x7fff001fecc2 = t507;
    *(uint8_t*)0x7fff001fecc1 = t508;
    *(uint64_t*)0x7fff001fecc0 = v3076;

    // 0x1427867ed: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecc7 = t474;
    *(uint8_t*)0x7fff001fecc6 = t475;
    *(uint8_t*)0x7fff001fecc5 = t476;
    *(uint8_t*)0x7fff001fecc4 = t477;
    *(uint8_t*)0x7fff001fecc3 = t478;
    *(uint8_t*)0x7fff001fecc2 = t479;
    *(uint8_t*)0x7fff001fecc1 = t480;
    *(uint64_t*)0x7fff001fecc0 = v2922;

    // 0x142786825: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecc7 = t495;
    *(uint8_t*)0x7fff001fecc6 = t496;
    *(uint8_t*)0x7fff001fecc5 = t497;
    *(uint8_t*)0x7fff001fecc4 = t498;
    *(uint8_t*)0x7fff001fecc3 = t499;
    *(uint8_t*)0x7fff001fecc2 = t500;
    *(uint8_t*)0x7fff001fecc1 = t501;
    *(uint64_t*)0x7fff001fecc0 = v3063;

    // 0x14278685d: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fecc0 = v2831;

    // 0x142786895: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecc7 = t481;
    *(uint8_t*)0x7fff001fecc6 = t482;
    *(uint8_t*)0x7fff001fecc5 = t483;
    *(uint8_t*)0x7fff001fecc4 = t484;
    *(uint8_t*)0x7fff001fecc3 = t485;
    *(uint8_t*)0x7fff001fecc2 = t486;
    *(uint8_t*)0x7fff001fecc1 = t487;
    *(uint64_t*)0x7fff001fecc0 = v2957;

    // 0x1427868d6: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3452;

    // 0x1427868f1: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x142786928: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3596;

    // 0x142786939: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3616;

    // 0x142786949: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x34;
    *(uint8_t*)0x7fff001fed06 = 0xd9;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0xa1;
    *(uint8_t*)0x7fff001fed03 = 0x19;
    *(uint8_t*)0x7fff001fed02 = 0xb4;
    *(uint8_t*)0x7fff001fed01 = 0x57;
    *(uint64_t*)0x7fff001fed00 = v3639;

    // 0x142786953: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t537;
    *(uint8_t*)0x7fff001fed16 = t538;
    *(uint8_t*)0x7fff001fed15 = t539;
    *(uint8_t*)0x7fff001fed14 = t540;
    *(uint8_t*)0x7fff001fed13 = t541;
    *(uint8_t*)0x7fff001fed12 = t542;
    *(uint8_t*)0x7fff001fed11 = t543;
    *(uint64_t*)0x7fff001fed10 = v3658;

    // 0x14278696b: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x542f9864543050c3;

    // 0x14278697e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x542f9864543050c4;

    // 0x142786985: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x142786993: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fecc7 = t523;
    *(uint8_t*)0x7fff001fecc6 = t524;
    *(uint8_t*)0x7fff001fecc5 = t525;
    *(uint8_t*)0x7fff001fecc4 = t526;
    *(uint8_t*)0x7fff001fecc3 = t527;
    *(uint8_t*)0x7fff001fecc2 = t528;
    *(uint8_t*)0x7fff001fecc1 = t529;
    *(uint64_t*)0x7fff001fecc0 = v3115;

    // 0x14278699e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v3637;

    // 0x1427869a2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3742;

    // 0x1427869b0: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xe2;
    *(uint8_t*)0x7fff001fed7e = 0xc8;
    *(uint8_t*)0x7fff001fed7d = 0x27;
    *(uint8_t*)0x7fff001fed7c = 0xfa;
    *(uint8_t*)0x7fff001fed7b = 0x71;
    *(uint8_t*)0x7fff001fed7a = 0x35;
    *(uint8_t*)0x7fff001fed79 = 0x9b;
    *(uint64_t*)0x7fff001fed78 = v2846;

    // 0x1427869e1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfc45f47999ba5e;

    // 0x1427869e8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3847;

    // 0x142786a02: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x142786a45: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x142786a62: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x1288830;

    // 0x142786a70: cmp r15d, 0xf618d0
    *(bytes<0>*)<sym> = 0xff288830;

    // 0x142786a83: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142786aca: cmp edx, 0x7f9e59
    *(bytes<0>*)<sym> = 0xff0bd6;

    // 0x142786ad6: cmp ebx, 0x100f42b
    *(bytes<0>*)<sym> = 0xfeff0bd6;

    // 0x142786af0: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142786afe: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142786b10: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0xff0bd5;

    // 0x142786b25: mov qword ptr [rsi + r13], rdi
    *(uint8_t*)0x7fff001fecc7 = t544;
    *(uint8_t*)0x7fff001fecc6 = t545;
    *(uint8_t*)0x7fff001fecc5 = t546;
    *(uint8_t*)0x7fff001fecc4 = t547;
    *(uint8_t*)0x7fff001fecc3 = t548;
    *(uint8_t*)0x7fff001fecc2 = t549;
    *(uint8_t*)0x7fff001fecc1 = t550;
    *(uint64_t*)0x7fff001fecc0 = v4360;

    // 0x142786b62: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001fecc7 = t551;
    *(uint8_t*)0x7fff001fecc6 = t552;
    *(uint8_t*)0x7fff001fecc5 = t553;
    *(uint8_t*)0x7fff001fecc4 = t554;
    *(uint8_t*)0x7fff001fecc3 = t555;
    *(uint8_t*)0x7fff001fecc2 = t556;
    *(uint8_t*)0x7fff001fecc1 = t557;
    *(uint64_t*)0x7fff001fecc0 = v4435;

    // 0x142786b7b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xcb;
    *(uint8_t*)0x7fff001fed96 = 0x26;
    *(uint8_t*)0x7fff001fed95 = 0x54;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xe6;
    *(uint8_t*)0x7fff001fed92 = 0x4b;
    *(uint8_t*)0x7fff001fed91 = 0xa8;
    *(uint64_t*)0x7fff001fed90 = v4468;

    // 0x142786bf5: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fecc0 = 0x80474a9d;

    // 0x142786e2a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x47;
    *(uint8_t*)0x7fff001fed99 = 0x4a;
    *(uint64_t*)0x7fff001fed98 = v5234;

    // 0x142786e3d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5257;

    // 0x142786e71: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x80474a9d;

    // 0x142786e88: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
    *(uint64_t*)0x7fff001fee20 = v5343;

    // 0x142786ec2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t565;
    *(uint8_t*)0x7fff001fedae = t566;
    *(uint8_t*)0x7fff001fedad = t567;
    *(uint8_t*)0x7fff001fedac = t568;
    *(uint8_t*)0x7fff001fedab = t569;
    *(uint8_t*)0x7fff001fedaa = t570;
    *(uint8_t*)0x7fff001feda9 = t571;
    *(uint64_t*)0x7fff001feda8 = v5401;

    // 0x142786f0f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t572;
    *(uint8_t*)0x7fff001fedbe = t573;
    *(uint8_t*)0x7fff001fedbd = t574;
    *(uint8_t*)0x7fff001fedbc = t575;
    *(uint8_t*)0x7fff001fedbb = t576;
    *(uint8_t*)0x7fff001fedba = t577;
    *(uint8_t*)0x7fff001fedb9 = t578;
    *(uint64_t*)0x7fff001fedb8 = v5511;

    // 0x142786f30: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xdf;
    *(uint8_t*)0x7fff001fedb6 = 0xc2;
    *(uint8_t*)0x7fff001fedb5 = 0xc7;
    *(uint8_t*)0x7fff001fedb4 = 0xb;
    *(uint8_t*)0x7fff001fedb3 = 0x5b;
    *(uint8_t*)0x7fff001fedb2 = 0x20;
    *(uint8_t*)0x7fff001fedb1 = 0x50;
    *(uint64_t*)0x7fff001fedb0 = v5548;

    // 0x142786f58: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x4d;
    *(uint8_t*)0x7fff001fed26 = 0x2a;
    *(uint8_t*)0x7fff001fed25 = 0x94;
    *(uint8_t*)0x7fff001fed24 = 0x5f;
    *(uint8_t*)0x7fff001fed23 = 0xa9;
    *(uint8_t*)0x7fff001fed22 = 0xb3;
    *(uint8_t*)0x7fff001fed21 = 0xa8;
    *(uint64_t*)0x7fff001fed20 = v5599;

    // 0x142786fd8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0xd6;
    *(uint8_t*)0x7fff001fed2d = 0xf;
    *(uint8_t*)0x7fff001fed2c = 0x27;
    *(uint8_t*)0x7fff001fed2b = 0x51;
    *(uint8_t*)0x7fff001fed2a = 0xd1;
    *(uint8_t*)0x7fff001fed29 = 0xb9;
    *(uint64_t*)0x7fff001fed28 = v5770;

    // 0x142787034: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x1;
    *(uint8_t*)0x7fff001fed31 = 0x60;
    *(uint64_t*)0x7fff001fed30 = v5885;

    // 0x142787123: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t579;
    *(uint8_t*)0x7fff001fed3e = t580;
    *(uint8_t*)0x7fff001fed3d = t581;
    *(uint8_t*)0x7fff001fed3c = t582;
    *(uint8_t*)0x7fff001fed3b = t583;
    *(uint8_t*)0x7fff001fed3a = t584;
    *(uint8_t*)0x7fff001fed39 = t585;
    *(uint64_t*)0x7fff001fed38 = v6159;

    // 0x14278716c: cmp r8, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x142787177: and ecx, esi
    *(bytes<0>*)<sym> = t587;

    // 0x14278717c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t588;
    *(uint8_t*)0x7fff001fedfe = t589;
    *(uint8_t*)0x7fff001fedfd = t590;
    *(uint8_t*)0x7fff001fedfc = t591;
    *(uint8_t*)0x7fff001fedfb = t592;
    *(uint8_t*)0x7fff001fedfa = t593;
    *(uint8_t*)0x7fff001fedf9 = t594;
    *(uint64_t*)0x7fff001fedf8 = v6263;

    // 0x142787280: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6567;

    // 0x1427872a0: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t595;
    *(uint8_t*)0x7fff001fee2f = t595;

    // 0x1427872a4: and ecx, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x1427872aa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t597;
    *(uint8_t*)0x7fff001fedf6 = t598;
    *(uint8_t*)0x7fff001fedf5 = t599;
    *(uint8_t*)0x7fff001fedf4 = t600;
    *(uint8_t*)0x7fff001fedf3 = t601;
    *(uint8_t*)0x7fff001fedf2 = t602;
    *(uint8_t*)0x7fff001fedf1 = t603;
    *(uint64_t*)0x7fff001fedf0 = v6615;

    // 0x1427873bf: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6941;

    // 0x14278740b: cmp r9, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x142787442: mov qword ptr [r10 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = t605;
    *(uint8_t*)0x7fff001fecc6 = t606;
    *(uint8_t*)0x7fff001fecc5 = t607;
    *(uint8_t*)0x7fff001fecc4 = t608;
    *(uint8_t*)0x7fff001fecc3 = t609;
    *(uint8_t*)0x7fff001fecc2 = t610;
    *(uint8_t*)0x7fff001fecc1 = t611;
    *(uint64_t*)0x7fff001fecc0 = v7093;

    // 0x142787450: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t612;
    *(uint8_t*)0x7fff001fed46 = t613;
    *(uint8_t*)0x7fff001fed45 = t614;
    *(uint8_t*)0x7fff001fed44 = t615;
    *(uint8_t*)0x7fff001fed43 = t616;
    *(uint8_t*)0x7fff001fed42 = t617;
    *(uint8_t*)0x7fff001fed41 = t618;
    *(uint64_t*)0x7fff001fed40 = v7119;

    // 0x14278746d: movzx ecx, bl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x142787470: and r11d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x142787560: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t622;
    *(uint8_t*)0x7fff001fee16 = t623;
    *(uint8_t*)0x7fff001fee15 = t624;
    *(uint8_t*)0x7fff001fee14 = t625;
    *(uint8_t*)0x7fff001fee13 = t626;
    *(uint8_t*)0x7fff001fee12 = t627;
    *(uint8_t*)0x7fff001fee11 = t628;
    *(uint64_t*)0x7fff001fee10 = v7177;

    // 0x142787586: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7486;

    // 0x1427875c7: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t629;
    *(uint8_t*)0x7fff001fed4e = t630;
    *(uint8_t*)0x7fff001fed4d = t631;
    *(uint8_t*)0x7fff001fed4c = t632;
    *(uint8_t*)0x7fff001fed4b = t633;
    *(uint8_t*)0x7fff001fed4a = t634;
    *(uint8_t*)0x7fff001fed49 = t635;
    *(uint64_t*)0x7fff001fed48 = v7570;

    // 0x142787601: and r10d, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x142787604: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v7659;

    // 0x14278760f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t644;
    *(uint8_t*)0x7fff001fee06 = t645;
    *(uint8_t*)0x7fff001fee05 = t646;
    *(uint8_t*)0x7fff001fee04 = t647;
    *(uint8_t*)0x7fff001fee03 = t648;
    *(uint8_t*)0x7fff001fee02 = t649;
    *(uint8_t*)0x7fff001fee01 = t650;
    *(uint64_t*)0x7fff001fee00 = v7681;

    // 0x142787620: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xae;
    *(uint8_t*)0x7fff001fed5e = 0xe4;
    *(uint8_t*)0x7fff001fed5d = 0x9c;
    *(uint8_t*)0x7fff001fed5c = 0xb6;
    *(uint8_t*)0x7fff001fed5b = 0xa5;
    *(uint8_t*)0x7fff001fed5a = 0x4b;
    *(uint8_t*)0x7fff001fed59 = 0x5c;
    *(uint64_t*)0x7fff001fed58 = v7702;

    // 0x142787638: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xcb;
    *(uint8_t*)0x7fff001fed56 = 0x26;
    *(uint8_t*)0x7fff001fed55 = 0x33;
    *(uint8_t*)0x7fff001fed54 = 0xa4;
    *(uint8_t*)0x7fff001fed53 = 0x56;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0xb7;
    *(uint64_t*)0x7fff001fed50 = v7730;

    // 0x14278766a: mov ecx, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x14278766d: and ecx, 0x8d859
    *(bytes<0>*)<sym> = t652;

    // 0x142787673: add ecx, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x14278767a: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t654;

    // 0x142787683: and ebx, esi
    *(bytes<0>*)<sym> = t655;

    // 0x142787685: neg ecx
    *(bytes<0>*)<sym> = t656;

    // 0x142787687: add ecx, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x14278768a: add ecx, 0x48d859
    *(bytes<0>*)<sym> = t658;

    // 0x142787690: and ecx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1427876a0: and esi, 0x565ec9
    *(bytes<0>*)<sym> = t660;

    // 0x1427876a9: cmp ebx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x1427876b1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x1427876b7: add r9d, r11d
    *(bytes<0>*)<sym> = t663;

    // 0x1427876bf: lea edx, [r9 + rbx]
    *(bytes<0>*)<sym> = t664;

    // 0x1427876c6: sub edx, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1427876c8: sub edx, edi
    *(bytes<0>*)<sym> = t666;

    // 0x1427876d9: and r14d, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x1427876dc: and r15d, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x1427876ea: and r13d, 0x327ec
    *(bytes<0>*)<sym> = t669;

    // 0x1427876f4: cmp r14d, ebx
    *(bytes<0>*)<sym> = t670;

    // 0x1427876fd: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t671;

    // 0x142787707: and ebx, r11d
    *(bytes<0>*)<sym> = t672;

    // 0x14278770a: or ebx, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x142787710: cmp r15d, r14d
    *(bytes<0>*)<sym> = t674;

    // 0x142787717: add esi, edi
    *(bytes<0>*)<sym> = t675;

    // 0x142787719: neg esi
    *(bytes<0>*)<sym> = t676;

    // 0x14278771e: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t677;

    // 0x142787728: and r11d, edi
    *(bytes<0>*)<sym> = t678;

    // 0x14278772b: or r11d, r9d
    *(bytes<0>*)<sym> = t679;

    // 0x14278772e: or r11d, r13d
    *(bytes<0>*)<sym> = t680;

    // 0x142787731: add ebx, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x142787733: sub ebx, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x142787736: add ebx, 0x193f6
    *(bytes<0>*)<sym> = t683;

    // 0x1427877d7: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8331;

    // 0x1427877e5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t684;
    *(uint8_t*)0x7fff001fedde = t685;
    *(uint8_t*)0x7fff001feddd = t686;
    *(uint8_t*)0x7fff001feddc = t687;
    *(uint8_t*)0x7fff001feddb = t626;
    *(uint8_t*)0x7fff001fedda = t627;
    *(uint8_t*)0x7fff001fedd9 = t628;
    *(uint64_t*)0x7fff001fedd8 = v8351;

    // 0x14278784c: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142787853: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x6fe44c;

    // 0x14278786e: mov qword ptr [r10 + rsi], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x4d;
    *(uint8_t*)0x7fff001fecc6 = 0x2a;
    *(uint8_t*)0x7fff001fecc5 = 0x94;
    *(uint8_t*)0x7fff001fecc4 = 0x5f;
    *(uint8_t*)0x7fff001fecc3 = 0xa9;
    *(uint8_t*)0x7fff001fecc2 = 0xb3;
    *(uint8_t*)0x7fff001fecc1 = 0xa8;
    *(uint64_t*)0x7fff001fecc0 = v8538;

    // 0x1427878a9: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427878c7: mov qword ptr [rdi + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v8683;

    // 0x1427878cf: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x96be5;

    // 0x1427878dd: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v8720;

    // 0x1427878e0: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t695;
    *(uint8_t*)0x7fff001fee4e = t696;
    *(uint8_t*)0x7fff001fee4d = t697;
    *(uint8_t*)0x7fff001fee4c = t698;
    *(uint8_t*)0x7fff001fee4b = t699;
    *(uint8_t*)0x7fff001fee4a = t700;
    *(uint8_t*)0x7fff001fee49 = t701;
    *(uint64_t*)0x7fff001fee48 = v8252;

    // 0x14278791e: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t702;
    *(uint8_t*)0x7fff001fee76 = t703;
    *(uint8_t*)0x7fff001fee75 = t704;
    *(uint8_t*)0x7fff001fee74 = t705;
    *(uint8_t*)0x7fff001fee73 = t706;
    *(uint8_t*)0x7fff001fee72 = t707;
    *(uint8_t*)0x7fff001fee71 = t708;
    *(uint64_t*)0x7fff001fee70 = v8820;

    // 0x14278796e: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t709;
    *(uint8_t*)0x7fff001fee8e = t710;
    *(uint8_t*)0x7fff001fee8d = t711;
    *(uint8_t*)0x7fff001fee8c = t712;
    *(uint8_t*)0x7fff001fee8b = t713;
    *(uint8_t*)0x7fff001fee8a = t714;
    *(uint8_t*)0x7fff001fee89 = t715;
    *(uint64_t*)0x7fff001fee88 = v8915;

    // 0x1427879b6: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t716;
    *(uint8_t*)0x7fff001fee96 = t717;
    *(uint8_t*)0x7fff001fee95 = t718;
    *(uint8_t*)0x7fff001fee94 = t719;
    *(uint8_t*)0x7fff001fee93 = t720;
    *(uint8_t*)0x7fff001fee92 = t721;
    *(uint8_t*)0x7fff001fee91 = t722;
    *(uint64_t*)0x7fff001fee90 = v8989;

    // 0x142787a0b: mov qword ptr [rbx + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t723;
    *(uint8_t*)0x7fff001feeee = t724;
    *(uint8_t*)0x7fff001feeed = t725;
    *(uint8_t*)0x7fff001feeec = t726;
    *(uint8_t*)0x7fff001feeeb = t727;
    *(uint8_t*)0x7fff001feeea = t728;
    *(uint8_t*)0x7fff001feee9 = t729;
    *(uint64_t*)0x7fff001feee8 = v9090;

    // 0x142787a4a: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v9152;

    // 0x142787a63: movzx ecx, dl
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x142787ad4: mov qword ptr [rbx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t739;
    *(uint8_t*)0x7fff001fef46 = t740;
    *(uint8_t*)0x7fff001fef45 = t741;
    *(uint8_t*)0x7fff001fef44 = t742;
    *(uint8_t*)0x7fff001fef43 = t743;
    *(uint8_t*)0x7fff001fef42 = t744;
    *(uint8_t*)0x7fff001fef41 = t745;
    *(uint64_t*)0x7fff001fef40 = v9232;

    // 0x142787af2: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t746;
    *(uint8_t*)0x7fff001fef9e = t747;
    *(uint8_t*)0x7fff001fef9d = t748;
    *(uint8_t*)0x7fff001fef9c = t749;
    *(uint8_t*)0x7fff001fef9b = t750;
    *(uint8_t*)0x7fff001fef9a = t751;
    *(uint8_t*)0x7fff001fef99 = t752;
    *(uint64_t*)0x7fff001fef98 = v9283;

    // 0x142787b06: mov qword ptr [rbx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t753;
    *(uint8_t*)0x7fff001fefae = t754;
    *(uint8_t*)0x7fff001fefad = t755;
    *(uint8_t*)0x7fff001fefac = t756;
    *(uint8_t*)0x7fff001fefab = t757;
    *(uint8_t*)0x7fff001fefaa = t758;
    *(uint8_t*)0x7fff001fefa9 = t759;
    *(uint64_t*)0x7fff001fefa8 = v9393;

    // 0x142787b0d: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t760;
    *(uint8_t*)0x7fff001fefa6 = t761;
    *(uint8_t*)0x7fff001fefa5 = t762;
    *(uint8_t*)0x7fff001fefa4 = t763;
    *(uint8_t*)0x7fff001fefa3 = t764;
    *(uint8_t*)0x7fff001fefa2 = t765;
    *(uint8_t*)0x7fff001fefa1 = t766;
    *(uint64_t*)0x7fff001fefa0 = v9385;

    // 0x142787b3d: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v9475;

    // 0x142787ba1: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t774;
    *(uint8_t*)0x7fff001fefde = t775;
    *(uint8_t*)0x7fff001fefdd = t776;
    *(uint8_t*)0x7fff001fefdc = t777;
    *(uint8_t*)0x7fff001fefdb = t778;
    *(uint8_t*)0x7fff001fefda = t779;
    *(uint8_t*)0x7fff001fefd9 = t780;
    *(uint64_t*)0x7fff001fefd8 = v9582;

    // 0x1403f17dd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1403f17e2;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t781;

    // 0x1403f17ea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1403f17ee;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t782;
    *(uint8_t*)0x7fff001feff6 = t783;
    *(uint8_t*)0x7fff001feff5 = t784;
    *(uint8_t*)0x7fff001feff4 = t785;
    *(uint8_t*)0x7fff001feff3 = t786;
    *(uint8_t*)0x7fff001feff2 = t787;
    *(uint8_t*)0x7fff001feff1 = t788;
    *(uint64_t*)0x7fff001feff0 = v9832;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t789;
    *(uint8_t*)0x7fff001fefee = t790;
    *(uint8_t*)0x7fff001fefed = t791;
    *(uint8_t*)0x7fff001fefec = t792;
    *(uint8_t*)0x7fff001fefeb = t793;
    *(uint8_t*)0x7fff001fefea = t794;
    *(uint8_t*)0x7fff001fefe9 = t795;
    *(uint64_t*)0x7fff001fefe8 = v9840;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t796;
    *(uint8_t*)0x7fff001fefe6 = t797;
    *(uint8_t*)0x7fff001fefe5 = t798;
    *(uint8_t*)0x7fff001fefe4 = t799;
    *(uint8_t*)0x7fff001fefe3 = t800;
    *(uint8_t*)0x7fff001fefe2 = t801;
    *(uint8_t*)0x7fff001fefe1 = t802;
    *(uint64_t*)0x7fff001fefe0 = v9872;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t803;
    *(uint8_t*)0x7fff001fefde = t804;
    *(uint8_t*)0x7fff001fefdd = t805;
    *(uint8_t*)0x7fff001fefdc = t806;
    *(uint8_t*)0x7fff001fefdb = t807;
    *(uint8_t*)0x7fff001fefda = t808;
    *(uint8_t*)0x7fff001fefd9 = t809;
    *(uint64_t*)0x7fff001fefd8 = v9870;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = t810;
    *(uint8_t*)0x7fff001ff0c6 = t811;
    *(uint8_t*)0x7fff001ff0c5 = t812;
    *(uint8_t*)0x7fff001ff0c4 = t813;
    *(uint8_t*)0x7fff001ff0c3 = t814;
    *(uint8_t*)0x7fff001ff0c2 = t815;
    *(uint8_t*)0x7fff001ff0c1 = t816;
    *(uint64_t*)0x7fff001ff0c0 = v9826;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x175cfac3e4d74818: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t817;
    *(uint8_t*)0x175cfac3e4d74818 = t817;

    // 0x175cfac3e4d7481a: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t818;
    *(uint8_t*)0x175cfac3e4d74818 = t818;

    // 0x175cfac3e4d7481c: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t819;
    *(uint8_t*)0x175cfac3e4d74818 = t819;

    // 0x175cfac3e4d7481e: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t820;
    *(uint8_t*)0x175cfac3e4d74818 = t820;

    // 0x175cfac3e4d74820: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t821;
    *(uint8_t*)0x175cfac3e4d74818 = t821;

    // 0x175cfac3e4d74822: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t822;
    *(uint8_t*)0x175cfac3e4d74818 = t822;

    // 0x175cfac3e4d74824: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t823;
    *(uint8_t*)0x175cfac3e4d74818 = t823;

    // 0x175cfac3e4d74826: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t824;
    *(uint8_t*)0x175cfac3e4d74818 = t824;

    // 0x175cfac3e4d74828: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t825;
    *(uint8_t*)0x175cfac3e4d74818 = t825;

    // 0x175cfac3e4d7482a: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t826;
    *(uint8_t*)0x175cfac3e4d74818 = t826;

    // 0x175cfac3e4d7482c: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t827;
    *(uint8_t*)0x175cfac3e4d74818 = t827;

    // 0x175cfac3e4d7482e: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t828;
    *(uint8_t*)0x175cfac3e4d74818 = t828;

    // 0x175cfac3e4d74830: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t829;
    *(uint8_t*)0x175cfac3e4d74818 = t829;

    // 0x175cfac3e4d74832: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t830;
    *(uint8_t*)0x175cfac3e4d74818 = t830;

    // 0x175cfac3e4d74834: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t831;
    *(uint8_t*)0x175cfac3e4d74818 = t831;

    // 0x175cfac3e4d74836: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t832;
    *(uint8_t*)0x175cfac3e4d74818 = t832;

    // 0x175cfac3e4d74838: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t833;
    *(uint8_t*)0x175cfac3e4d74818 = t833;

    // 0x175cfac3e4d7483a: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t834;
    *(uint8_t*)0x175cfac3e4d74818 = t834;

    // 0x175cfac3e4d7483c: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t835;
    *(uint8_t*)0x175cfac3e4d74818 = t835;

    // 0x175cfac3e4d7483e: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t836;
    *(uint8_t*)0x175cfac3e4d74818 = t836;

    // 0x175cfac3e4d74840: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t837;
    *(uint8_t*)0x175cfac3e4d74818 = t837;

    // 0x175cfac3e4d74842: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t838;
    *(uint8_t*)0x175cfac3e4d74818 = t838;

    // 0x175cfac3e4d74844: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t839;
    *(uint8_t*)0x175cfac3e4d74818 = t839;

    // 0x175cfac3e4d74846: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t840;
    *(uint8_t*)0x175cfac3e4d74818 = t840;

    // 0x175cfac3e4d74848: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t841;
    *(uint8_t*)0x175cfac3e4d74818 = t841;

    // 0x175cfac3e4d7484a: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t842;
    *(uint8_t*)0x175cfac3e4d74818 = t842;

    // 0x175cfac3e4d7484c: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t843;
    *(uint8_t*)0x175cfac3e4d74818 = t843;

    // 0x175cfac3e4d7484e: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t844;
    *(uint8_t*)0x175cfac3e4d74818 = t844;

    // 0x175cfac3e4d74850: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t845;
    *(uint8_t*)0x175cfac3e4d74818 = t845;

    // 0x175cfac3e4d74852: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t846;
    *(uint8_t*)0x175cfac3e4d74818 = t846;

    // 0x175cfac3e4d74854: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t847;
    *(uint8_t*)0x175cfac3e4d74818 = t847;

    // 0x175cfac3e4d74856: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t848;
    *(uint8_t*)0x175cfac3e4d74818 = t848;

    // 0x175cfac3e4d74858: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t849;
    *(uint8_t*)0x175cfac3e4d74818 = t849;

    // 0x175cfac3e4d7485a: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t850;
    *(uint8_t*)0x175cfac3e4d74818 = t850;

    // 0x175cfac3e4d7485c: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t851;
    *(uint8_t*)0x175cfac3e4d74818 = t851;

    // 0x175cfac3e4d7485e: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t852;
    *(uint8_t*)0x175cfac3e4d74818 = t852;

    // 0x175cfac3e4d74860: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t853;
    *(uint8_t*)0x175cfac3e4d74818 = t853;

    // 0x175cfac3e4d74862: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t854;
    *(uint8_t*)0x175cfac3e4d74818 = t854;

    // 0x175cfac3e4d74864: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t855;
    *(uint8_t*)0x175cfac3e4d74818 = t855;

    // 0x175cfac3e4d74866: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t856;
    *(uint8_t*)0x175cfac3e4d74818 = t856;

    // 0x175cfac3e4d74868: add byte ptr [rax], al
    *(uint8_t*)0x175cfac3e4d74818 = t857;
    *(uint8_t*)0x175cfac3e4d74818 = t857;
```
