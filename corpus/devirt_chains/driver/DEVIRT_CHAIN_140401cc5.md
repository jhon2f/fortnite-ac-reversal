# Devirtualized pseudocode — chain driver_140401cc5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140401cc5` |
| seed | `0xd0731bb562aac908` |
| insns_emulated | `4000` |
| expected_insns | `1333` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f408` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1603 |
| raw mem_writes | 7821 |
| stmts after lifting | 5568 |
| constant-only writes before fold | 3341 |
| constant-only writes after fold  | 3341 |
| byte-stores coalesced | 413 |
| stmts killed by DCE | 2448 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f40a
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
  t215 = (v7622 + v7614)
  t216 = (v7468 + v2805)
  t217 = (v7648 + v7640)
  t218 = (v7729 - v7748)
  t219 = (v7762 * v7748)
  t220 = (v7764 - v7758)
  t221 = (v7768 * v7442)
  t222 = zext<?>(v7782)
  t223 = zext<?>(v7785)
  t224 = zext<?>(v7793)
  t225 = zext<?>(v7804)
  t226 = zext<?>(v7809)
  t227 = zext<?>(v7817)
  t228 = zext<?>(v7826)
  t229 = zext<?>(v7835)
  t230 = zext<?>(v7844)
  t231 = (v7852 >> 0x17)
  t232 = (v7861 >> 0x16)
  t233 = zext<?>(v7870)
  t234 = concat(0x0, ((v7887 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v7904) & ~(v7908)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7912)
  t237 = zext<?>(v7923)
  t238 = zext<?>(v7928)
  t239 = zext<?>(v7937)
  t240 = (v7938 << 0x17)
  t241 = (v7948 | v7845)
  t242 = zext<?>(v7964)
  t243 = zext<?>(v7972)
  t244 = (v7980 >> 0x2e)
  t245 = (v7780 >> 0x2d)
  t246 = zext<?>(v7996)
  t247 = concat(0x0, ((v8013 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((v8033 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v8037)
  t250 = zext<?>(v8045)
  t251 = concat(0x0, (((~(v8062) & ~(v8066)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v8070)
  t253 = zext<?>(v8079)
  t254 = concat(0x0, ((v8100 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v8104)
  t256 = zext<?>(v8112)
  t257 = zext<?>(v8120)
  t258 = zext<?>(v8128)
  t259 = zext<?>(v8137)
  t260 = zext<?>(v8146)
  t261 = (v8147 << 0x2e)
  t262 = (v7955 & v8162)
  t263 = (v8164 + v8155)
  t264 = (v7758 + v7748)
  t265 = (v7758 + v7776)
  t266 = -(v8181)
  t267 = (v8197 - v7748)
  t268 = (v8199 + v8171)
  t269 = (v7776 + v8179)
  t270 = concat(extract<63:8>(v8155), 0x0)
  t271 = concat(extract<63:8>(v8155), 0xde)
  t272 = (v8368 * v8350)
  t273 = (v8768 - v8370)
  t274 = (v8791 + v8784)
  t275 = (v8370 + v4468)
  t276 = (v8872 * v8880)
  t277 = (v8882 + v8862)
  t278 = (v8838 + v8886)
  t279 = -(v8886)
  t280 = (v8933 - v7701)
  t281 = (v8943 + v8935)
  t282 = (v8945 * v8977)
  t283 = (v8984 + v7729)
  t284 = (v9035 | v6567)
  t285 = (v9037 | v9028)
  t286 = (v9044 | v8957)
  t287 = (v9051 | v6615)
  t288 = (v9058 * v9020)
  t289 = (v9081 + v9065)
  t290 = (v9129 * v8977)
  t291 = (v9143 + v9137)
  t292 = (v9028 | v8957)
  t293 = concat(extract<63:8>(v8957), 0xde)
  t294 = concat(extract<63:8>(v9151), ((v6604 == 0) ? 0x1 : 0x0))
  t295 = concat(extract<63:8>(v9151), (((v6604 == 0) ? 0x1 : 0x0) & 0xde))
  t296 = zext<?>(v9205)
  t297 = (v9170 | v9206)
  t298 = (v9215 - v9217)
  t299 = (v9208 * v9219)
  t300 = (v9227 + v9217)
  t301 = (v9258 - v9260)
  t302 = (v9262 + v9251)
  t303 = (v9294 * v9350)
  t304 = extract<127:64>((0xffffffffffffffff * zext<?>(v9350)))
  t305 = (v9350 * v9306)
  t306 = (v9373 | v9358)
  t307 = (v9357 + v9292)
  t308 = ((v9377 + v9304) + zext<?>(v9386))
  t309 = (v9424 - v9422)
  t310 = (v9426 * v8350)
  t311 = (v9241 - v9422)
  t312 = (v9438 + v9251)
  t313 = (v9422 + v9434)
  t314 = (v9446 - v9434)
  t315 = (v9495 - v9493)
  t316 = (v9505 + v9497)
  t317 = (v9507 * v9348)
  t318 = (v9519 - v9493)
  t319 = (v9521 - v9515)
  t320 = (v9539 + v9537)
  t321 = (v9551 + v9515)
  t322 = (v9567 + v9559)
  t323 = (v9600 * v9602)
  t324 = (v9608 * v9602)
  t325 = (v9614 | v6567)
  t326 = (v9623 + v9610)
  t327 = (v9616 * v9625)
  t328 = (v9610 - v9633)
  t329 = (v9645 + v9637)
  t330 = (v9637 - v9655)
  t331 = (v9667 + v9659)
  t332 = (v9669 * v9348)
  t333 = (v9659 - v9677)
  t334 = (v9689 + v9681)
  t335 = (v9711 + v9703)
  t336 = (v9604 + v9493)
  t337 = (v9725 + v9633)
  t338 = (v9733 + v9655)
  t339 = (v9741 + v9677)
  t340 = (v9773 + v9765)
  t341 = (v9775 + v7680)
  t342 = zext<?>(v9873)
  t343 = zext<?>(v10600)
  t344 = zext<?>(v10677)
  t345 = zext<?>(v10754)
  t346 = zext<?>(v10907)
  t347 = zext<?>(v11136)
  t348 = zext<?>(v11175)
  t349 = zext<?>(v11252)
  t350 = zext<?>(v11367)
  t351 = zext<?>(v11406)
  t352 = zext<?>(v11445)
  t353 = (v11800 ^ v11786)
  t354 = zext<?>(v12027)
  t355 = zext<?>(v12906)
  t356 = zext<?>(v13059)
  t357 = zext<?>(v13288)
  t358 = zext<?>(v13327)
  t359 = zext<?>(v13518)
  t360 = zext<?>(v13557)
  t361 = zext<?>(v13596)
  t362 = (v13906 ^ v13754)
  t363 = (v13972 ^ v13754)
  t364 = (v14011 ^ v13754)
  t365 = zext<?>(v14161)
  t366 = (v14236 * v14234)
  t367 = (v14242 >> 0x20)
  t368 = (v14251 >> 0x3c)
  t369 = (v14244 >> (zext<64>(extract<7:0>(v14253)) & 0x3f))
  t370 = (v14260 ^ v14238)
  t371 = (v14267 * v14234)
  t372 = (v14274 ^ v14232)
  t373 = (v14285 * v14278)
  t374 = (v14291 ^ v14232)
  t375 = (v14293 ^ v14287)
  t376 = (v14307 * v14278)
  t377 = (v14313 ^ v14309)
  t378 = (v14322 * v14278)
  t379 = (v14328 - v14324)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2818)
  t465 = extract<55:48>(v2818)
  t466 = extract<47:40>(v2818)
  t467 = extract<39:32>(v2818)
  t468 = extract<31:24>(v2818)
  t469 = extract<23:16>(v2818)
  t470 = extract<15:8>(v2818)
  t471 = extract<63:56>(v2922)
  t472 = extract<55:48>(v2922)
  t473 = extract<47:40>(v2922)
  t474 = extract<39:32>(v2922)
  t475 = extract<31:24>(v2922)
  t476 = extract<23:16>(v2922)
  t477 = extract<15:8>(v2922)
  t478 = extract<63:56>(v2957)
  t479 = extract<55:48>(v2957)
  t480 = extract<47:40>(v2957)
  t481 = extract<39:32>(v2957)
  t482 = extract<31:24>(v2957)
  t483 = extract<23:16>(v2957)
  t484 = extract<15:8>(v2957)
  t485 = extract<63:56>(v3037)
  t486 = extract<55:48>(v3037)
  t487 = extract<47:40>(v3037)
  t488 = extract<39:32>(v3037)
  t489 = extract<31:24>(v3037)
  t490 = extract<23:16>(v3037)
  t491 = extract<15:8>(v3037)
  t492 = extract<63:56>(v3063)
  t493 = extract<55:48>(v3063)
  t494 = extract<47:40>(v3063)
  t495 = extract<39:32>(v3063)
  t496 = extract<31:24>(v3063)
  t497 = extract<23:16>(v3063)
  t498 = extract<15:8>(v3063)
  t499 = extract<63:56>(v3076)
  t500 = extract<55:48>(v3076)
  t501 = extract<47:40>(v3076)
  t502 = extract<39:32>(v3076)
  t503 = extract<31:24>(v3076)
  t504 = extract<23:16>(v3076)
  t505 = extract<15:8>(v3076)
  t506 = extract<63:56>(v3089)
  t507 = extract<55:48>(v3089)
  t508 = extract<47:40>(v3089)
  t509 = extract<39:32>(v3089)
  t510 = extract<31:24>(v3089)
  t511 = extract<23:16>(v3089)
  t512 = extract<15:8>(v3089)
  t513 = extract<63:56>(v3102)
  t514 = extract<55:48>(v3102)
  t515 = extract<47:40>(v3102)
  t516 = extract<39:32>(v3102)
  t517 = extract<31:24>(v3102)
  t518 = extract<23:16>(v3102)
  t519 = extract<15:8>(v3102)
  t520 = extract<63:56>(v3115)
  t521 = extract<55:48>(v3115)
  t522 = extract<47:40>(v3115)
  t523 = extract<39:32>(v3115)
  t524 = extract<31:24>(v3115)
  t525 = extract<23:16>(v3115)
  t526 = extract<15:8>(v3115)
  t527 = extract<63:56>(v3154)
  t528 = extract<55:48>(v3154)
  t529 = extract<47:40>(v3154)
  t530 = extract<39:32>(v3154)
  t531 = extract<31:24>(v3154)
  t532 = extract<23:16>(v3154)
  t533 = extract<15:8>(v3154)
  t534 = extract<63:56>(v3658)
  t535 = extract<55:48>(v3658)
  t536 = extract<47:40>(v3658)
  t537 = extract<39:32>(v3658)
  t538 = extract<31:24>(v3658)
  t539 = extract<23:16>(v3658)
  t540 = extract<15:8>(v3658)
  t541 = extract<63:56>(v4360)
  t542 = extract<55:48>(v4360)
  t543 = extract<47:40>(v4360)
  t544 = extract<39:32>(v4360)
  t545 = extract<31:24>(v4360)
  t546 = extract<23:16>(v4360)
  t547 = extract<15:8>(v4360)
  t548 = extract<63:56>(v4435)
  t549 = extract<55:48>(v4435)
  t550 = extract<47:40>(v4435)
  t551 = extract<39:32>(v4435)
  t552 = extract<31:24>(v4435)
  t553 = extract<23:16>(v4435)
  t554 = extract<15:8>(v4435)
  t555 = extract<63:56>(v5401)
  t556 = extract<55:48>(v5401)
  t557 = extract<47:40>(v5401)
  t558 = extract<39:32>(v5401)
  t559 = extract<31:24>(v5401)
  t560 = extract<23:16>(v5401)
  t561 = extract<15:8>(v5401)
  t562 = extract<63:56>(v5511)
  t563 = extract<55:48>(v5511)
  t564 = extract<47:40>(v5511)
  t565 = extract<39:32>(v5511)
  t566 = extract<31:24>(v5511)
  t567 = extract<23:16>(v5511)
  t568 = extract<15:8>(v5511)
  t569 = (v6241 - v6248)
  t570 = (extract<31:0>(v6260) & extract<31:0>(v6188))
  t571 = extract<63:56>(v6263)
  t572 = extract<55:48>(v6263)
  t573 = extract<47:40>(v6263)
  t574 = extract<39:32>(v6263)
  t575 = extract<31:24>(v6262)
  t576 = extract<23:16>(v6262)
  t577 = extract<15:8>(v6262)
  t578 = ((v6604 == 0) ? 0x1 : 0x0)
  t579 = (extract<31:0>(v6608) & 0x1)
  t580 = extract<63:56>(v6615)
  t581 = extract<55:48>(v6615)
  t582 = extract<47:40>(v6615)
  t583 = extract<39:32>(v6615)
  t584 = extract<31:24>(v6614)
  t585 = extract<23:16>(v6614)
  t586 = extract<15:8>(v6614)
  t587 = (v7025 - v7032)
  t588 = extract<63:56>(v7093)
  t589 = extract<55:48>(v7093)
  t590 = extract<47:40>(v7093)
  t591 = extract<39:32>(v7093)
  t592 = extract<31:24>(v7093)
  t593 = extract<23:16>(v7093)
  t594 = extract<15:8>(v7093)
  t595 = extract<63:56>(v7119)
  t596 = extract<55:48>(v7119)
  t597 = extract<47:40>(v7119)
  t598 = extract<39:32>(v7119)
  t599 = extract<31:24>(v7119)
  t600 = extract<23:16>(v7119)
  t601 = extract<15:8>(v7119)
  t602 = (((v6963 == 1) ? 0x1 : 0x0) & 0x1)
  t603 = zext<?>(v7165)
  t604 = (extract<31:0>(v7051) & v7166)
  t605 = extract<63:56>(v7177)
  t606 = extract<55:48>(v7177)
  t607 = extract<47:40>(v7177)
  t608 = extract<39:32>(v7177)
  t609 = extract<31:24>(v7169)
  t610 = extract<23:16>(v7169)
  t611 = extract<15:8>(v7169)
  t612 = extract<63:56>(v7570)
  t613 = extract<55:48>(v7570)
  t614 = extract<47:40>(v7570)
  t615 = extract<39:32>(v7570)
  t616 = extract<31:24>(v7570)
  t617 = extract<23:16>(v7570)
  t618 = extract<15:8>(v7570)
  t619 = extract<63:56>(v7680)
  t620 = extract<55:48>(v7680)
  t621 = extract<47:40>(v7680)
  t622 = extract<39:32>(v7680)
  t623 = extract<31:24>(v7680)
  t624 = extract<23:16>(v7680)
  t625 = extract<15:8>(v7680)
  t626 = extract<31:0>(v7780)
  t627 = (v7782 & 0x8d859)
  t628 = (v7785 + v7785)
  t629 = extract<31:0>((v7802 + v7780))
  t630 = (v7804 & 0x7fffff)
  t631 = -(v7793)
  t632 = (v7817 + extract<31:0>(v7780))
  t633 = (v7826 + 0x48d859)
  t634 = (v7835 & 0x7fffff)
  t635 = (extract<31:0>(v7863) & 0x565ec9)
  t636 = (v7809 - 0x48d859)
  t637 = (v7844 - v7809)
  t638 = (extract<31:0>(v7854) + extract<31:0>(v7893))
  t639 = extract<31:0>((v7913 + v7921))
  t640 = (v7923 - v7870)
  t641 = (v7928 - extract<31:0>(v7910))
  t642 = (v7923 & 0x7fffff)
  t643 = (v7937 & 0x7fffff)
  t644 = (extract<31:0>(v7989) & 0x327ec)
  t645 = (v7964 - 0x2b2f64)
  t646 = (v7912 & 0x7fffff)
  t647 = (extract<31:0>(v8035) & extract<31:0>(v7893))
  t648 = (v8037 | extract<31:0>(v8019))
  t649 = (v7972 - v7964)
  t650 = (v7870 + extract<31:0>(v7910))
  t651 = -(v8070)
  t652 = (v8079 & 0x7fffff)
  t653 = (extract<31:0>(v8102) & extract<31:0>(v7910))
  t654 = (v8104 | extract<31:0>(v8068))
  t655 = (v8112 | v7996)
  t656 = (v8045 + extract<31:0>(v7982))
  t657 = (v8128 - v8120)
  t658 = (v8137 + 0x193f6)
  t659 = extract<63:56>(v8350)
  t660 = extract<55:48>(v8350)
  t661 = extract<47:40>(v8350)
  t662 = extract<39:32>(v8350)
  t663 = extract<63:56>(v8719)
  t664 = extract<55:48>(v8719)
  t665 = extract<47:40>(v8719)
  t666 = extract<39:32>(v8719)
  t667 = extract<31:24>(v8719)
  t668 = extract<23:16>(v8719)
  t669 = extract<15:8>(v8719)
  t670 = extract<63:56>(v8251)
  t671 = extract<55:48>(v8251)
  t672 = extract<47:40>(v8251)
  t673 = extract<39:32>(v8251)
  t674 = extract<31:24>(v8251)
  t675 = extract<23:16>(v8251)
  t676 = extract<15:8>(v8251)
  t677 = extract<63:56>(v8819)
  t678 = extract<55:48>(v8819)
  t679 = extract<47:40>(v8819)
  t680 = extract<39:32>(v8819)
  t681 = extract<31:24>(v8819)
  t682 = extract<23:16>(v8819)
  t683 = extract<15:8>(v8819)
  t684 = extract<63:56>(v8914)
  t685 = extract<55:48>(v8914)
  t686 = extract<47:40>(v8914)
  t687 = extract<39:32>(v8914)
  t688 = extract<31:24>(v8914)
  t689 = extract<23:16>(v8914)
  t690 = extract<15:8>(v8914)
  t691 = extract<63:56>(v8988)
  t692 = extract<55:48>(v8988)
  t693 = extract<47:40>(v8988)
  t694 = extract<39:32>(v8988)
  t695 = extract<31:24>(v8988)
  t696 = extract<23:16>(v8988)
  t697 = extract<15:8>(v8988)
  t698 = extract<63:56>(v9089)
  t699 = extract<55:48>(v9089)
  t700 = extract<47:40>(v9089)
  t701 = extract<39:32>(v9089)
  t702 = extract<31:24>(v9089)
  t703 = extract<23:16>(v9089)
  t704 = extract<15:8>(v9089)
  t705 = extract<63:56>(v9151)
  t706 = extract<55:48>(v9151)
  t707 = extract<47:40>(v9151)
  t708 = extract<39:32>(v9151)
  t709 = extract<31:24>(v9151)
  t710 = extract<23:16>(v9151)
  t711 = extract<15:8>(v9151)
  t712 = (((v6604 == 0) ? 0x1 : 0x0) & 0xde)
  t713 = zext<?>(v9204)
  t714 = extract<63:56>(v9231)
  t715 = extract<55:48>(v9231)
  t716 = extract<47:40>(v9231)
  t717 = extract<39:32>(v9231)
  t718 = extract<31:24>(v9231)
  t719 = extract<23:16>(v9231)
  t720 = extract<15:8>(v9231)
  t721 = extract<63:56>(v9282)
  t722 = extract<55:48>(v9282)
  t723 = extract<47:40>(v9282)
  t724 = extract<39:32>(v9282)
  t725 = extract<31:24>(v9282)
  t726 = extract<23:16>(v9282)
  t727 = extract<15:8>(v9282)
  t728 = extract<63:56>(v9392)
  t729 = extract<55:48>(v9392)
  t730 = extract<47:40>(v9392)
  t731 = extract<39:32>(v9392)
  t732 = extract<31:24>(v9392)
  t733 = extract<23:16>(v9392)
  t734 = extract<15:8>(v9392)
  t735 = extract<63:56>(v9384)
  t736 = extract<55:48>(v9384)
  t737 = extract<47:40>(v9384)
  t738 = extract<39:32>(v9384)
  t739 = extract<31:24>(v9384)
  t740 = extract<23:16>(v9384)
  t741 = extract<15:8>(v9384)
  t742 = extract<63:56>(v9474)
  t743 = extract<55:48>(v9474)
  t744 = extract<47:40>(v9474)
  t745 = extract<39:32>(v9474)
  t746 = extract<31:24>(v9474)
  t747 = extract<23:16>(v9474)
  t748 = extract<15:8>(v9474)
  t749 = extract<63:56>(v9581)
  t750 = extract<55:48>(v9581)
  t751 = extract<47:40>(v9581)
  t752 = extract<39:32>(v9581)
  t753 = extract<31:24>(v9581)
  t754 = extract<23:16>(v9581)
  t755 = extract<15:8>(v9581)
  t756 = concat(v9401, v9402, v9403, v9404, v9405, v9406, v9407, v9408, v9412, v9413, v9414, v9415, v9416, v9417, v9418, v9419)
  t757 = extract<63:56>(v9819)
  t758 = extract<55:48>(v9819)
  t759 = extract<47:40>(v9819)
  t760 = extract<39:32>(v9819)
  t761 = extract<31:24>(v9819)
  t762 = extract<23:16>(v9819)
  t763 = extract<15:8>(v9819)
  t764 = extract<63:56>(v9825)
  t765 = extract<55:48>(v9825)
  t766 = extract<47:40>(v9825)
  t767 = extract<39:32>(v9825)
  t768 = extract<31:24>(v9825)
  t769 = extract<23:16>(v9825)
  t770 = extract<15:8>(v9825)
  t771 = extract<63:56>(v9829)
  t772 = extract<55:48>(v9829)
  t773 = extract<47:40>(v9829)
  t774 = extract<39:32>(v9829)
  t775 = extract<31:24>(v9829)
  t776 = extract<23:16>(v9829)
  t777 = extract<15:8>(v9829)
  t778 = extract<63:56>(v9831)
  t779 = extract<55:48>(v9831)
  t780 = extract<47:40>(v9831)
  t781 = extract<39:32>(v9831)
  t782 = extract<31:24>(v9831)
  t783 = extract<23:16>(v9831)
  t784 = extract<15:8>(v9831)
  t785 = extract<63:56>(v9839)
  t786 = extract<55:48>(v9839)
  t787 = extract<47:40>(v9839)
  t788 = extract<39:32>(v9839)
  t789 = extract<31:24>(v9839)
  t790 = extract<23:16>(v9839)
  t791 = extract<15:8>(v9839)
  t792 = extract<63:56>(v9851)
  t793 = extract<55:48>(v9851)
  t794 = extract<47:40>(v9851)
  t795 = extract<39:32>(v9851)
  t796 = extract<31:24>(v9851)
  t797 = extract<23:16>(v9851)
  t798 = extract<15:8>(v9851)
  t799 = extract<63:56>(v10120)
  t800 = extract<55:48>(v10120)
  t801 = extract<47:40>(v10120)
  t802 = extract<39:32>(v10120)
  t803 = extract<31:24>(v10120)
  t804 = extract<23:16>(v10120)
  t805 = extract<15:8>(v10120)
  t806 = extract<63:56>(v10167)
  t807 = extract<55:48>(v10167)
  t808 = extract<47:40>(v10167)
  t809 = extract<39:32>(v10167)
  t810 = extract<31:24>(v10167)
  t811 = extract<23:16>(v10167)
  t812 = extract<15:8>(v10167)
  t813 = extract<63:56>(v9869)
  t814 = extract<55:48>(v9869)
  t815 = extract<47:40>(v9869)
  t816 = extract<39:32>(v9869)
  t817 = extract<31:24>(v9869)
  t818 = extract<23:16>(v9869)
  t819 = extract<15:8>(v9869)
  t820 = extract<63:56>(v9849)
  t821 = extract<55:48>(v9849)
  t822 = extract<47:40>(v9849)
  t823 = extract<39:32>(v9849)
  t824 = extract<31:24>(v9849)
  t825 = extract<23:16>(v9849)
  t826 = extract<15:8>(v9849)
  t827 = extract<63:56>(v10245)
  t828 = extract<55:48>(v10245)
  t829 = extract<47:40>(v10245)
  t830 = extract<39:32>(v10245)
  t831 = extract<31:24>(v10245)
  t832 = extract<23:16>(v10245)
  t833 = extract<15:8>(v10245)
  t834 = extract<63:56>(v9853)
  t835 = extract<55:48>(v9853)
  t836 = extract<47:40>(v9853)
  t837 = extract<39:32>(v9853)
  t838 = extract<31:24>(v9853)
  t839 = extract<23:16>(v9853)
  t840 = extract<15:8>(v9853)
  t841 = extract<63:56>(v9855)
  t842 = extract<55:48>(v9855)
  t843 = extract<47:40>(v9855)
  t844 = extract<39:32>(v9855)
  t845 = extract<31:24>(v9855)
  t846 = extract<23:16>(v9855)
  t847 = extract<15:8>(v9855)
  t848 = extract<63:56>(v9861)
  t849 = extract<55:48>(v9861)
  t850 = extract<47:40>(v9861)
  t851 = extract<39:32>(v9861)
  t852 = extract<31:24>(v9861)
  t853 = extract<23:16>(v9861)
  t854 = extract<15:8>(v9861)
  t855 = extract<63:56>(v10242)
  t856 = extract<55:48>(v10242)
  t857 = extract<47:40>(v10242)
  t858 = extract<39:32>(v10242)
  t859 = extract<31:24>(v10242)
  t860 = extract<23:16>(v10242)
  t861 = extract<15:8>(v10242)
  t862 = extract<63:56>(v9871)
  t863 = extract<55:48>(v9871)
  t864 = extract<47:40>(v9871)
  t865 = extract<39:32>(v9871)
  t866 = extract<31:24>(v9871)
  t867 = extract<23:16>(v9871)
  t868 = extract<15:8>(v9871)
  t869 = extract<63:56>(v9876)
  t870 = extract<55:48>(v9876)
  t871 = extract<47:40>(v9876)
  t872 = extract<39:32>(v9876)
  t873 = extract<31:24>(v9876)
  t874 = extract<23:16>(v9876)
  t875 = extract<15:8>(v9876)
  t876 = concat(v9933, v9934, v9935, v9936, v9937, v9938, v9939, v9940, v9914, v9915, v9916, v9917, v9918, v9919, v9920, v9921)
  t877 = concat(v9963, v9964, v9965, v9966, v9967, v9968, v9969, v9970, v9944, v9945, v9946, v9947, v9948, v9949, v9950, v9951)
  t878 = concat(v10004, v10005, v10006, v10007, v10008, v10009, v10010, v10011, v9993, v9994, v9995, v9996, v9997, v9998, v9999, v10000)
  t879 = concat(v10110, v10111, v10112, v10113, v10114, v10115, v10116, v10117, v10072, v10073, v10074, v10075, v10076, v10077, v10078, v10079)
  t880 = concat(v10300, v10301, v10302, v10303, v10304, v10305, v10306, v10307, v10289, v10290, v10291, v10292, v10293, v10294, v10295, v10296)
  t881 = concat(v10322, v10323, v10324, v10325, v10326, v10327, v10328, v10329, v10311, v10312, v10313, v10314, v10315, v10316, v10317, v10318)
  t882 = concat(v10363, v10364, v10365, v10366, v10367, v10368, v10369, v10370, v10344, v10345, v10346, v10347, v10348, v10349, v10350, v10351)
  t883 = concat(v10423, v10424, v10425, v10426, v10427, v10428, v10429, v10430, v10404, v10405, v10406, v10407, v10408, v10409, v10410, v10411)
  t884 = concat(v10453, v10454, v10455, v10456, v10457, v10458, v10459, v10460, v10434, v10435, v10436, v10437, v10438, v10439, v10440, v10441)
  t885 = concat(v10464, v10465, v10466, v10467, v10468, v10469, v10470, v10471, v10445, v10446, v10447, v10448, v10449, v10450, v10451, v10452)
  t886 = extract<63:56>(v11589)
  t887 = extract<55:48>(v11589)
  t888 = extract<47:40>(v11589)
  t889 = extract<39:32>(v11589)
  t890 = extract<31:24>(v11589)
  t891 = extract<23:16>(v11589)
  t892 = extract<15:8>(v11589)
  t893 = extract<63:56>(v11581)
  t894 = extract<55:48>(v11581)
  t895 = extract<47:40>(v11581)
  t896 = extract<39:32>(v11581)
  t897 = extract<31:24>(v11581)
  t898 = extract<23:16>(v11581)
  t899 = extract<15:8>(v11581)
  t900 = extract<63:56>(v11583)
  t901 = extract<55:48>(v11583)
  t902 = extract<47:40>(v11583)
  t903 = extract<39:32>(v11583)
  t904 = extract<31:24>(v11583)
  t905 = extract<23:16>(v11583)
  t906 = extract<15:8>(v11583)
  t907 = extract<63:56>(v11593)
  t908 = extract<55:48>(v11593)
  t909 = extract<47:40>(v11593)
  t910 = extract<39:32>(v11593)
  t911 = extract<31:24>(v11593)
  t912 = extract<23:16>(v11593)
  t913 = extract<15:8>(v11593)
  t914 = extract<63:56>(v11591)
  t915 = extract<55:48>(v11591)
  t916 = extract<47:40>(v11591)
  t917 = extract<39:32>(v11591)
  t918 = extract<31:24>(v11591)
  t919 = extract<23:16>(v11591)
  t920 = extract<15:8>(v11591)
  t921 = extract<63:56>(v11579)
  t922 = extract<55:48>(v11579)
  t923 = extract<47:40>(v11579)
  t924 = extract<39:32>(v11579)
  t925 = extract<31:24>(v11579)
  t926 = extract<23:16>(v11579)
  t927 = extract<15:8>(v11579)
  t928 = extract<63:56>(v11843)
  t929 = extract<55:48>(v11843)
  t930 = extract<47:40>(v11843)
  t931 = extract<39:32>(v11843)
  t932 = extract<31:24>(v11843)
  t933 = extract<23:16>(v11843)
  t934 = extract<15:8>(v11843)
  t935 = extract<63:56>(v11849)
  t936 = extract<55:48>(v11849)
  t937 = extract<47:40>(v11849)
  t938 = extract<39:32>(v11849)
  t939 = extract<31:24>(v11849)
  t940 = extract<23:16>(v11849)
  t941 = extract<15:8>(v11849)
  t942 = extract<63:56>(v11932)
  t943 = extract<55:48>(v11932)
  t944 = extract<47:40>(v11932)
  t945 = extract<39:32>(v11932)
  t946 = extract<31:24>(v11932)
  t947 = extract<23:16>(v11932)
  t948 = extract<15:8>(v11932)
  t949 = concat(v11457, v11458, v11459, v11460, v11461, v11462, v11463, v11464, v11410, v11411, v11412, v11413, v11414, v11415, v11416, v11417)
  t950 = extract<63:56>(v11983)
  t951 = extract<55:48>(v11983)
  t952 = extract<47:40>(v11983)
  t953 = extract<39:32>(v11983)
  t954 = extract<31:24>(v11983)
  t955 = extract<23:16>(v11983)
  t956 = extract<15:8>(v11983)
  t957 = extract<63:56>(v11985)
  t958 = extract<55:48>(v11985)
  t959 = extract<47:40>(v11985)
  t960 = extract<39:32>(v11985)
  t961 = extract<31:24>(v11985)
  t962 = extract<23:16>(v11985)
  t963 = extract<15:8>(v11985)
  t964 = extract<63:56>(v11993)
  t965 = extract<55:48>(v11993)
  t966 = extract<47:40>(v11993)
  t967 = extract<39:32>(v11993)
  t968 = extract<31:24>(v11993)
  t969 = extract<23:16>(v11993)
  t970 = extract<15:8>(v11993)
  t971 = extract<63:56>(v12023)
  t972 = extract<55:48>(v12023)
  t973 = extract<47:40>(v12023)
  t974 = extract<39:32>(v12023)
  t975 = extract<31:24>(v12023)
  t976 = extract<23:16>(v12023)
  t977 = extract<15:8>(v12023)
  t978 = extract<63:56>(v12003)
  t979 = extract<55:48>(v12003)
  t980 = extract<47:40>(v12003)
  t981 = extract<39:32>(v12003)
  t982 = extract<31:24>(v12003)
  t983 = extract<23:16>(v12003)
  t984 = extract<15:8>(v12003)
  t985 = extract<63:56>(v12007)
  t986 = extract<55:48>(v12007)
  t987 = extract<47:40>(v12007)
  t988 = extract<39:32>(v12007)
  t989 = extract<31:24>(v12007)
  t990 = extract<23:16>(v12007)
  t991 = extract<15:8>(v12007)
  t992 = extract<63:56>(v12009)
  t993 = extract<55:48>(v12009)
  t994 = extract<47:40>(v12009)
  t995 = extract<39:32>(v12009)
  t996 = extract<31:24>(v12009)
  t997 = extract<23:16>(v12009)
  t998 = extract<15:8>(v12009)
  t999 = extract<63:56>(v12396)
  t1000 = extract<55:48>(v12396)
  t1001 = extract<47:40>(v12396)
  t1002 = extract<39:32>(v12396)
  t1003 = extract<31:24>(v12396)
  t1004 = extract<23:16>(v12396)
  t1005 = extract<15:8>(v12396)
  t1006 = extract<63:56>(v12030)
  t1007 = extract<55:48>(v12030)
  t1008 = extract<47:40>(v12030)
  t1009 = extract<39:32>(v12030)
  t1010 = extract<31:24>(v12030)
  t1011 = extract<23:16>(v12030)
  t1012 = extract<15:8>(v12030)
  t1013 = concat(v12158, v12159, v12160, v12161, v12162, v12163, v12164, v12165, v12147, v12148, v12149, v12150, v12151, v12152, v12153, v12154)
  t1014 = concat(v12264, v12265, v12266, v12267, v12268, v12269, v12270, v12271, v12226, v12227, v12228, v12229, v12230, v12231, v12232, v12233)
  t1015 = concat(v12454, v12455, v12456, v12457, v12458, v12459, v12460, v12461, v12443, v12444, v12445, v12446, v12447, v12448, v12449, v12450)
  t1016 = concat(v12476, v12477, v12478, v12479, v12480, v12481, v12482, v12483, v12465, v12466, v12467, v12468, v12469, v12470, v12471, v12472)
  t1017 = concat(v12577, v12578, v12579, v12580, v12581, v12582, v12583, v12584, v12558, v12559, v12560, v12561, v12562, v12563, v12564, v12565)
  t1018 = concat(v12607, v12608, v12609, v12610, v12611, v12612, v12613, v12614, v12588, v12589, v12590, v12591, v12592, v12593, v12594, v12595)
  t1019 = concat(v12618, v12619, v12620, v12621, v12622, v12623, v12624, v12625, v12599, v12600, v12601, v12602, v12603, v12604, v12605, v12606)
  t1020 = extract<63:56>(v13746)
  t1021 = extract<55:48>(v13746)
  t1022 = extract<47:40>(v13746)
  t1023 = extract<39:32>(v13746)
  t1024 = extract<31:24>(v13746)
  t1025 = extract<23:16>(v13746)
  t1026 = extract<15:8>(v13746)
  t1027 = extract<63:56>(v13736)
  t1028 = extract<55:48>(v13736)
  t1029 = extract<47:40>(v13736)
  t1030 = extract<39:32>(v13736)
  t1031 = extract<31:24>(v13736)
  t1032 = extract<23:16>(v13736)
  t1033 = extract<15:8>(v13736)
  t1034 = extract<63:56>(v13744)
  t1035 = extract<55:48>(v13744)
  t1036 = extract<47:40>(v13744)
  t1037 = extract<39:32>(v13744)
  t1038 = extract<31:24>(v13744)
  t1039 = extract<23:16>(v13744)
  t1040 = extract<15:8>(v13744)
  t1041 = extract<63:56>(v13734)
  t1042 = extract<55:48>(v13734)
  t1043 = extract<47:40>(v13734)
  t1044 = extract<39:32>(v13734)
  t1045 = extract<31:24>(v13734)
  t1046 = extract<23:16>(v13734)
  t1047 = extract<15:8>(v13734)
  t1048 = extract<63:56>(v13738)
  t1049 = extract<55:48>(v13738)
  t1050 = extract<47:40>(v13738)
  t1051 = extract<39:32>(v13738)
  t1052 = extract<31:24>(v13738)
  t1053 = extract<23:16>(v13738)
  t1054 = extract<15:8>(v13738)
  t1055 = extract<63:56>(v13750)
  t1056 = extract<55:48>(v13750)
  t1057 = extract<47:40>(v13750)
  t1058 = extract<39:32>(v13750)
  t1059 = extract<31:24>(v13750)
  t1060 = extract<23:16>(v13750)
  t1061 = extract<15:8>(v13750)
  t1062 = extract<63:56>(v13908)
  t1063 = extract<55:48>(v13908)
  t1064 = extract<47:40>(v13908)
  t1065 = extract<39:32>(v13908)
  t1066 = extract<31:24>(v13908)
  t1067 = extract<23:16>(v13908)
  t1068 = extract<15:8>(v13908)
  t1069 = extract<63:56>(v13974)
  t1070 = extract<55:48>(v13974)
  t1071 = extract<47:40>(v13974)
  t1072 = extract<39:32>(v13974)
  t1073 = extract<31:24>(v13974)
  t1074 = extract<23:16>(v13974)
  t1075 = extract<15:8>(v13974)
  t1076 = extract<63:56>(v14013)
  t1077 = extract<55:48>(v14013)
  t1078 = extract<47:40>(v14013)
  t1079 = extract<39:32>(v14013)
  t1080 = extract<31:24>(v14013)
  t1081 = extract<23:16>(v14013)
  t1082 = extract<15:8>(v14013)
  t1083 = extract<63:56>(v14047)
  t1084 = extract<55:48>(v14047)
  t1085 = extract<47:40>(v14047)
  t1086 = extract<39:32>(v14047)
  t1087 = extract<31:24>(v14047)
  t1088 = extract<23:16>(v14047)
  t1089 = extract<15:8>(v14047)
  t1090 = concat(v13608, v13609, v13610, v13611, v13612, v13613, v13614, v13615, v13561, v13562, v13563, v13564, v13565, v13566, v13567, v13568)
  t1091 = extract<63:56>(v14157)
  t1092 = extract<55:48>(v14157)
  t1093 = extract<47:40>(v14157)
  t1094 = extract<39:32>(v14157)
  t1095 = extract<31:24>(v14157)
  t1096 = extract<23:16>(v14157)
  t1097 = extract<15:8>(v14157)
  t1098 = extract<7:0>(v14324)
  t1099 = (0x2 * extract<7:0>(v14324))
  t1100 = (0x3 * extract<7:0>(v14324))
  t1101 = (0x4 * extract<7:0>(v14324))
  t1102 = (0x5 * extract<7:0>(v14324))
  t1103 = (0x6 * extract<7:0>(v14324))
  t1104 = (0x7 * extract<7:0>(v14324))
  t1105 = (0x8 * extract<7:0>(v14324))
  t1106 = (0x9 * extract<7:0>(v14324))
  t1107 = (0xa * extract<7:0>(v14324))
  t1108 = (0xb * extract<7:0>(v14324))
  t1109 = (0xc * extract<7:0>(v14324))
  t1110 = (0xd * extract<7:0>(v14324))
  t1111 = (0xe * extract<7:0>(v14324))
  t1112 = (0xf * extract<7:0>(v14324))
  t1113 = (0x10 * extract<7:0>(v14324))
  t1114 = (0x11 * extract<7:0>(v14324))
  t1115 = (0x12 * extract<7:0>(v14324))
  t1116 = (0x13 * extract<7:0>(v14324))
  t1117 = (0x14 * extract<7:0>(v14324))
  t1118 = (0x15 * extract<7:0>(v14324))
  t1119 = (0x16 * extract<7:0>(v14324))
  t1120 = (0x17 * extract<7:0>(v14324))
  t1121 = (0x18 * extract<7:0>(v14324))
  t1122 = (0x19 * extract<7:0>(v14324))
  t1123 = (0x1a * extract<7:0>(v14324))
  t1124 = (0x1b * extract<7:0>(v14324))
  t1125 = (0x1c * extract<7:0>(v14324))
  t1126 = (0x1d * extract<7:0>(v14324))
  t1127 = (0x1e * extract<7:0>(v14324))
  t1128 = (0x1f * extract<7:0>(v14324))
  t1129 = (0x20 * extract<7:0>(v14324))
  t1130 = (0x21 * extract<7:0>(v14324))
  t1131 = (0x22 * extract<7:0>(v14324))
  t1132 = (0x23 * extract<7:0>(v14324))
  t1133 = (0x24 * extract<7:0>(v14324))
  t1134 = (0x25 * extract<7:0>(v14324))
  t1135 = (0x26 * extract<7:0>(v14324))
  t1136 = (0x27 * extract<7:0>(v14324))
  t1137 = (0x28 * extract<7:0>(v14324))
  t1138 = (0x29 * extract<7:0>(v14324))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016b7ee: mov rax, qword ptr [r12]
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

    // 0x1427869ff: add r14, rax
    r14 = v3892;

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

    // 0x142786bb3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2846;

    // 0x142786bbd: mov rdx, r10
    rdx = v4498;

    // 0x142786bc0: mov rax, r10
    rax = v4498;

    // 0x142786bda: add rcx, rsi
    rcx = v4572;

    // 0x142786c0c: mov r15, r8
    r15 = v4623;

    // 0x142786c0f: mov r10, qword ptr [rbp - 0x70]
    r10 = v2998;

    // 0x142786c16: mov rdx, r15
    rdx = v4629;

    // 0x142786c30: add rcx, rsi
    rcx = v4661;

    // 0x142786c4e: mov rdx, r8
    rdx = v4623;

    // 0x142786c51: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2831;

    // 0x142786c72: add rcx, rsi
    rcx = v4724;

    // 0x142786c90: mov rdx, r15
    rdx = v4629;

    // 0x142786caa: add rcx, rsi
    rcx = v4794;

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

    // 0x142786d2b: add rdx, rsi
    rdx = v4942;

    // 0x142786d38: mov r9, qword ptr [rbp - 0x98]
    r9 = v2972;

    // 0x142786d3f: sub rsi, r9
    rsi = v4964;

    // 0x142786d47: mov r8, qword ptr [rbp - 0x10]
    r8 = v2985;

    // 0x142786d4b: sbb rdi, r8
    rdi = v4976;

    // 0x142786d4e: imul rdi, r12
    rdi = v4980;

    // 0x142786d52: imul rsi, r12
    rsi = v4968;

    // 0x142786d56: add rsi, r9
    rsi = v4992;

    // 0x142786d59: adc rdi, r8
    rdi = v4988;

    // 0x142786d86: mov rsi, r15
    rsi = v4629;

    // 0x142786da0: add rdx, rdi
    rdx = v5072;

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

    // 0x142786e1d: add rdx, rsi
    rdx = v5212;

    // 0x142786e31: mov r8, qword ptr [rbp - 0x40]
    r8 = v3024;

    // 0x142786e35: sub rcx, r8
    rcx = v5234;

    // 0x142786e44: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3011;

    // 0x142786e48: sbb rsi, rdi
    rsi = v5257;

    // 0x142786e4b: imul rsi, r12
    rsi = v5272;

    // 0x142786e4f: imul rcx, r12
    rcx = v4928;

    // 0x142786e53: add rcx, r8
    rcx = v5284;

    // 0x142786e56: adc rsi, rdi
    rsi = v5280;

    // 0x142786e76: mov r14, qword ptr [rbp - 0x30]
    r14 = v2922;

    // 0x142786e81: sub rcx, r14
    rcx = t5;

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

    // 0x142786fd5: add r9, rdi
    r9 = v5756;

    // 0x142786fec: mov r8, qword ptr [rbp - 0x38]
    r8 = v3742;

    // 0x142787016: imul rdi, r12
    rdi = v5818;

    // 0x142787031: add rdi, rax
    rdi = v5873;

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
    rcx = v7606;

    // 0x1427875e7: add rax, rcx
    rax = t215;

    // 0x1427875ea: add r9, qword ptr [rbp - 0xd0]
    r9 = t216;

    // 0x1427875f1: add r9, r11
    r9 = v7632;

    // 0x1427875fe: add rcx, r9
    rcx = t217;

    // 0x14278760c: add rcx, rax
    rcx = v7650;

    // 0x14278763f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2818;

    // 0x142787646: sub rax, r10
    rax = t218;

    // 0x142787649: imul rax, qword ptr [rbp - 0x28]
    rax = v7750;

    // 0x142787658: imul r8, r10
    r8 = t219;

    // 0x14278765c: sub r8, rax
    r8 = t220;

    // 0x14278765f: imul r8, r12
    r8 = t221;

    // 0x142787663: mov r13, qword ptr [rbp - 0x118]
    r13 = v2957;

    // 0x14278766a: mov ecx, r13d
    rcx = t222;

    // 0x14278766d: and ecx, 0x8d859
    rcx = t223;

    // 0x142787673: add ecx, ecx
    rcx = t224;

    // 0x14278767a: lea ebx, [rdx + r13]
    rbx = t225;

    // 0x142787683: and ebx, esi
    rbx = t226;

    // 0x142787685: neg ecx
    rcx = t227;

    // 0x142787687: add ecx, r13d
    rcx = t228;

    // 0x14278768a: add ecx, 0x48d859
    rcx = t229;

    // 0x142787690: and ecx, esi
    rcx = t230;

    // 0x142787692: mov r9, r13
    r9 = v7780;

    // 0x142787695: shr r9, 0x17
    r9 = t231;

    // 0x142787699: mov rsi, r13
    rsi = v7780;

    // 0x14278769c: shr rsi, 0x16
    rsi = t232;

    // 0x1427876a0: and esi, 0x565ec9
    rsi = t233;

    // 0x1427876ab: setb r11b
    r11 = t234;

    // 0x1427876b3: seta dil
    rdi = t235;

    // 0x1427876b7: add r9d, r11d
    r9 = t236;

    // 0x1427876bf: lea edx, [r9 + rbx]
    rdx = t237;

    // 0x1427876c3: mov r14d, edx
    r14 = t237;

    // 0x1427876c6: sub edx, esi
    rdx = t238;

    // 0x1427876c8: sub edx, edi
    rdx = t239;

    // 0x1427876ca: mov r15d, edx
    r15 = t239;

    // 0x1427876cd: shl rdx, 0x17
    rdx = t240;

    // 0x1427876d1: or rdx, rcx
    rdx = t241;

    // 0x1427876d9: and r14d, ecx
    r14 = t242;

    // 0x1427876dc: and r15d, ecx
    r15 = t243;

    // 0x1427876df: mov rcx, r13
    rcx = v7780;

    // 0x1427876e2: shr rcx, 0x2e
    rcx = t244;

    // 0x1427876e6: shr r13, 0x2d
    r13 = t245;

    // 0x1427876ea: and r13d, 0x327ec
    r13 = t246;

    // 0x1427876f7: setb r12b
    r12 = t247;

    // 0x142787704: sete bl
    rbx = t248;

    // 0x142787707: and ebx, r11d
    rbx = t249;

    // 0x14278770a: or ebx, r12d
    rbx = t250;

    // 0x142787713: seta r9b
    r9 = t251;

    // 0x142787717: add esi, edi
    rsi = t252;

    // 0x142787719: neg esi
    rsi = t253;

    // 0x142787724: sete r11b
    r11 = t254;

    // 0x142787728: and r11d, edi
    r11 = t255;

    // 0x14278772b: or r11d, r9d
    r11 = t256;

    // 0x14278772e: or r11d, r13d
    r11 = t257;

    // 0x142787731: add ebx, ecx
    rbx = t258;

    // 0x142787733: sub ebx, r11d
    rbx = t259;

    // 0x142787736: add ebx, 0x193f6
    rbx = t260;

    // 0x14278773c: shl rbx, 0x2e
    rbx = t261;

    // 0x14278774a: and rdx, rcx
    rdx = t262;

    // 0x14278774d: add rdx, rbx
    rdx = t263;

    // 0x142787750: lea rcx, [rax + r10]
    rcx = t264;

    // 0x142787754: add rax, r8
    rax = t265;

    // 0x142787757: neg rax
    rax = t266;

    // 0x14278775a: mov rsi, rax
    rsi = v8189;

    // 0x14278775d: sub rsi, r10
    rsi = t267;

    // 0x142787760: add rsi, rdx
    rsi = t268;

    // 0x142787763: add r8, rcx
    r8 = t269;

    // 0x142787766: mov r14, qword ptr [rbp - 0x18]
    r14 = v7486;

    // 0x14278776e: sub rax, rsi
    rax = v8189;

    // 0x142787771: add r8, rsi
    r8 = v8215;

    // 0x142787774: mov r15, qword ptr [rbp - 0x10]
    r15 = v7658;

    // 0x14278777c: add r8, rax
    r8 = v8237;

    // 0x14278777f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3050;

    // 0x142787786: mov rdi, r9
    rdi = v8259;

    // 0x142787797: mov rax, rdi
    rax = v8263;

    // 0x14278779d: mov rsi, rax
    rsi = v8274;

    // 0x1427877c9: mov bl, byte ptr [rbp - 0x58]
    rbx = t270;

    // 0x1427877cc: or bl, byte ptr [rbp - 0x48]
    rbx = t271;

    // 0x1427877de: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7177;

    // 0x1427877e2: or rdi, r9
    rdi = v8348;

    // 0x1427877e9: mov r11, qword ptr [rbp - 0x120]
    r11 = v3658;

    // 0x1427877f0: imul r11, rdi
    r11 = t272;

    // 0x1427877f4: or r15, r14
    r15 = v8223;

    // 0x1427877f7: add rax, rsi
    rax = v8279;

    // 0x14278782a: mov r14, rax
    r14 = v8381;

    // 0x14278783d: mov rcx, rax
    rcx = v8381;

    // 0x14278785c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5511;

    // 0x142787860: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5599;

    // 0x142787867: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6159;

    // 0x142787885: mov r12, rax
    r12 = v8381;

    // 0x1427878b9: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5770;

    // 0x1427878c0: mov r13, qword ptr [rbp - 0x100]
    r13 = v5885;

    // 0x1427878d2: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2673;

    // 0x1427878d9: mov rax, qword ptr [rbp - 0x30]
    rax = v7680;

    // 0x14278790a: sub rsi, r11
    rsi = t273;

    // 0x14278790d: add rsi, r12
    rsi = t274;

    // 0x142787910: add r11, qword ptr [rbp - 0xa0]
    r11 = t275;

    // 0x14278791b: add r11, rsi
    r11 = v8807;

    // 0x142787922: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2831;

    // 0x142787929: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5548;

    // 0x14278793d: mov r9, qword ptr [rbp - 0x28]
    r9 = v6941;

    // 0x142787941: imul rax, r9
    rax = v8852;

    // 0x142787956: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7177;

    // 0x14278795a: imul rcx, rsi
    rcx = t276;

    // 0x14278795e: add rcx, rax
    rcx = t277;

    // 0x142787961: add rdx, rcx
    rdx = t278;

    // 0x142787964: neg rcx
    rcx = t279;

    // 0x14278796b: add rcx, rdx
    rcx = v8894;

    // 0x142787972: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5401;

    // 0x142787979: sub rcx, qword ptr [rbp - 0xd8]
    rcx = t280;

    // 0x14278798a: add rax, rcx
    rax = t281;

    // 0x14278798d: mov rcx, rsi
    rcx = v8880;

    // 0x142787990: mov r13, qword ptr [rbp - 0x10]
    r13 = v7658;

    // 0x142787994: or rcx, r13
    rcx = v8953;

    // 0x142787997: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8330;

    // 0x14278799e: mov rdx, r12
    rdx = v8964;

    // 0x1427879a1: mov r11, qword ptr [rbp - 0x18]
    r11 = v7486;

    // 0x1427879a5: or rdx, r11
    rdx = v8968;

    // 0x1427879a8: or rdx, rcx
    rdx = v8957;

    // 0x1427879ab: imul rax, rdx
    rax = t282;

    // 0x1427879af: add rax, qword ptr [rbp - 0xe0]
    rax = t283;

    // 0x1427879c4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2846;

    // 0x1427879db: or r9, r11
    r9 = v8860;

    // 0x1427879de: mov r8, qword ptr [rbp - 0x38]
    r8 = v6263;

    // 0x1427879e2: or r8, qword ptr [rbp - 0x50]
    r8 = t284;

    // 0x1427879e6: or r8, r9
    r8 = t285;

    // 0x1427879e9: or r8, rcx
    r8 = t286;

    // 0x1427879ec: or r8, qword ptr [rbp - 0x40]
    r8 = t287;

    // 0x1427879f0: imul r8, rdi
    r8 = t288;

    // 0x1427879f4: mov r11, qword ptr [rbp - 0x68]
    r11 = v3637;

    // 0x142787a08: add rdi, r8
    rdi = t289;

    // 0x142787a1f: mov rax, qword ptr [rbp - 0xb0]
    rax = v3050;

    // 0x142787a36: imul rdi, rdx
    rdi = t290;

    // 0x142787a47: add rdx, rdi
    rdx = t291;

    // 0x142787a51: or r9, rcx
    r9 = t292;

    // 0x142787a57: mov cl, byte ptr [rbp - 0x48]
    rcx = t293;

    // 0x142787a5a: or cl, al
    rcx = t293;

    // 0x142787a5c: mov dl, byte ptr [rbp - 1]
    rdx = t294;

    // 0x142787a5f: or dl, al
    rdx = t294;

    // 0x142787a61: and dl, cl
    rdx = t295;

    // 0x142787a63: movzx ecx, dl
    rcx = t296;

    // 0x142787a66: or r9, rcx
    r9 = t297;

    // 0x142787a69: mov rax, qword ptr [rbp - 0x138]
    rax = v3076;

    // 0x142787a70: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3167;

    // 0x142787a77: sub rax, rcx
    rax = t298;

    // 0x142787a7a: imul r9, rax
    r9 = t299;

    // 0x142787a7e: add r9, rcx
    r9 = t300;

    // 0x142787a9b: mov rdi, rcx
    rdi = v9241;

    // 0x142787a9e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3115;

    // 0x142787aa5: sub rdi, rax
    rdi = t301;

    // 0x142787aa8: add rdi, rsi
    rdi = t302;

    // 0x142787aaf: add rdi, rax
    rdi = v9260;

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
    r9 = v8964;

    // 0x142787ae5: or r9, r13
    r9 = v8955;

    // 0x142787ae8: mov r12, qword ptr [rbp - 0x20]
    r12 = v7177;

    // 0x142787aec: or r9, r12
    r9 = v9348;

    // 0x142787aef: mul r9
    rax = t303;
    rdx = t304;

    // 0x142787af9: imul r9, r8
    r9 = t305;

    // 0x142787afd: or r9, rdx
    r9 = t306;

    // 0x142787b00: add rax, r11
    rax = t307;

    // 0x142787b03: adc r9, r14
    r9 = t308;

    // 0x142787b14: mov rax, qword ptr [rbp - 0x148]
    rax = v3063;

    // 0x142787b1b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3154;

    // 0x142787b22: sub rdx, rax
    rdx = t309;

    // 0x142787b25: imul rdx, qword ptr [rbp - 0x58]
    rdx = t310;

    // 0x142787b2a: sub rcx, rax
    rcx = t311;

    // 0x142787b2d: add rcx, rsi
    rcx = t312;

    // 0x142787b30: add rax, rdx
    rax = t313;

    // 0x142787b33: sub rcx, rdx
    rcx = t314;

    // 0x142787b3a: add rcx, rax
    rcx = v9454;

    // 0x142787b44: mov r9, qword ptr [rbp - 0x70]
    r9 = v2998;

    // 0x142787b48: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7119;

    // 0x142787b4f: sub rcx, r9
    rcx = t315;

    // 0x142787b5c: add rax, rcx
    rax = t316;

    // 0x142787b5f: imul rax, r12
    rax = t317;

    // 0x142787b63: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7570;

    // 0x142787b6a: sub rcx, r9
    rcx = t318;

    // 0x142787b6d: sub rcx, rax
    rcx = t319;

    // 0x142787b70: mov rdx, rcx
    rdx = v9529;

    // 0x142787b7d: add rcx, rdx
    rcx = t320;

    // 0x142787b80: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2805;

    // 0x142787b8a: add rdx, rax
    rdx = t321;

    // 0x142787b97: add rax, rdx
    rax = t322;

    // 0x142787b9e: add rax, rcx
    rax = v9569;

    // 0x142787bb2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6263;

    // 0x142787bb6: imul rax, rdx
    rax = t323;

    // 0x142787bc4: imul rcx, rdx
    rcx = t324;

    // 0x142787bc8: mov r10, qword ptr [rbp - 0x40]
    r10 = v6615;

    // 0x142787bcc: or r10, qword ptr [rbp - 0x50]
    r10 = t325;

    // 0x142787bda: add rdx, rcx
    rdx = t326;

    // 0x142787bdd: imul r10, rdx
    r10 = t327;

    // 0x142787be1: sub rcx, r10
    rcx = t328;

    // 0x142787bee: add rdx, rcx
    rdx = t329;

    // 0x142787bf1: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9647;

    // 0x142787bf6: sub rcx, rdx
    rcx = t330;

    // 0x142787c03: add rsi, rcx
    rsi = t331;

    // 0x142787c06: imul rsi, r12
    rsi = t332;

    // 0x142787c0a: sub rcx, rsi
    rcx = t333;

    // 0x142787c17: add rdi, rcx
    rdi = t334;

    // 0x142787c1f: sub rcx, rdi
    rcx = v9681;

    // 0x142787c2c: add r8, rcx
    r8 = t335;

    // 0x142787c33: add rax, r9
    rax = t336;

    // 0x142787c36: add rax, r10
    rax = t337;

    // 0x142787c39: add rax, rdx
    rax = t338;

    // 0x142787c3c: add rax, rsi
    rax = t339;

    // 0x142787c3f: add rax, rdi
    rax = v9749;

    // 0x142787c42: add rax, r8
    rax = v9757;

    // 0x142787c4f: add rcx, rax
    rcx = t340;

    // 0x142787c52: add rcx, qword ptr [rbp - 0x30]
    rcx = t341;

    // 0x142787c56: mov r12, rbx
    r12 = v8717;

    // 0x142787c60: pop rbp
    rbp = v2057;

    // 0x140393ef4: mov rsp, r12
    rsp = v9791;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8251;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8819;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8914;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8988;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9151;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9231;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9282;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t342;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9474;

    // 0x14038d2f8: pop rax
    rax = v9851;

    // 0x14038d313: pop rax
    rax = v10120;

    // 0x14038d3d5: pop rbx
    rbx = v9869;

    // 0x14038d3d6: pop rax
    rax = v10167;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v10229;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10545;

    // 0x14038efcd: mov rsp, r12
    rsp = v10512;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t343;
    zmm0 = t344;
    zmm0 = t345;
    zmm0 = t346;
    zmm0 = t347;
    zmm0 = t348;
    zmm0 = t349;
    zmm0 = t350;
    zmm0 = t351;
    zmm0 = t352;

    // 0x14038f004: mov r12, rsp
    r12 = v10585;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v9819;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v9831;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9839;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v9861;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v10242;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v9871;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11717;

    // 0x140080a06: mov rbp, rsp
    rbp = v11756;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v11687;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v9876;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v11741;

    // 0x140080a3f: xor rsi, rcx
    rsi = t353;

    // 0x140080a59: cmove r11, r8
    r11 = v11790;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v11819;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v9825;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v9839;

    // 0x140080a6f: cmove rbx, r8
    rbx = v11839;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v11788;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v10242;

    // 0x140080a84: cmove r14, rcx
    r14 = v11786;

    // 0x140080a91: cmovne r9, r8
    r9 = v11862;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v11802;

    // 0x140080ace: cmovne rax, rdi
    rax = v11811;

    // 0x140080ad6: pop rbp
    rbp = v11739;

    // 0x1403fe230: mov rsp, r12
    rsp = v11560;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11837;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11864;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v9829;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9831;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11843;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9849;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11845;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9853;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9855;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11650;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11849;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t354;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11932;

    // 0x14038d2f8: pop rax
    rax = v12005;

    // 0x14038d313: pop rax
    rax = v12274;

    // 0x14038d3d5: pop rbx
    rbx = v12023;

    // 0x14038d3d6: pop rax
    rax = v12321;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v12383;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12699;

    // 0x14038efcd: mov rsp, r12
    rsp = v12666;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;
    zmm0 = t360;
    zmm0 = t361;

    // 0x14038f004: mov r12, rsp
    r12 = v12739;

    // 0x141d0f858: mov r8, qword ptr [r12 + 0x40]
    r8 = v11983;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v11985;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v11993;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v12007;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v12009;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v12396;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v12030;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t362;

    // 0x141d0f943: xor rsi, rdx
    rsi = t363;

    // 0x141d0f964: xor rcx, rdx
    rcx = t364;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v13937;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v14013;

    // 0x14045d391: mov rsp, r12
    rsp = v13711;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14047;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v13893;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13908;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12003;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13974;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13992;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14013;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t365;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v14045;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14164;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14107;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14107;

    // 0x1401b0898: imul rdx, rax
    rdx = t366;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14238;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t367;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14238;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t368;

    // 0x1401b08aa: shr rbx, cl
    rbx = t369;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t370;

    // 0x1401b08b0: imul rbx, rax
    rbx = t371;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t372;

    // 0x1401b08c1: imul rax, rbx
    rax = t373;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t374;

    // 0x1401b08d2: xor rcx, rax
    rcx = t375;

    // 0x1401b08df: imul rax, rbx
    rax = t376;

    // 0x1401b08ed: xor r8, rax
    r8 = t377;

    // 0x1401b08fa: imul rax, rbx
    rax = t378;

    // 0x1401b0905: sub r9, rax
    r9 = t379;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140401cdc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016b7ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016b80d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14016b822: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14278660b: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14278661a: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x142786626: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x142786632: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x142786660: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6cc1964ae56633e9;

    // 0x142786673: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6cc1964ae56633ea;

    // 0x14278669f: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t471;
    *(uint8_t*)0x7fff001fee06 = t472;
    *(uint8_t*)0x7fff001fee05 = t473;
    *(uint8_t*)0x7fff001fee04 = t474;
    *(uint8_t*)0x7fff001fee03 = t475;
    *(uint8_t*)0x7fff001fee02 = t476;
    *(uint8_t*)0x7fff001fee01 = t477;
    *(uint64_t*)0x7fff001fee00 = v2922;

    // 0x1427866b8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t478;
    *(uint8_t*)0x7fff001fed1e = t479;
    *(uint8_t*)0x7fff001fed1d = t480;
    *(uint8_t*)0x7fff001fed1c = t481;
    *(uint8_t*)0x7fff001fed1b = t482;
    *(uint8_t*)0x7fff001fed1a = t483;
    *(uint8_t*)0x7fff001fed19 = t484;
    *(uint64_t*)0x7fff001fed18 = v2957;

    // 0x1427866d0: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2972;

    // 0x1427866df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2985;

    // 0x1427866eb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2998;

    // 0x1427866f7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3011;

    // 0x142786703: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3024;

    // 0x14278670f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t485;
    *(uint8_t*)0x7fff001fede6 = t486;
    *(uint8_t*)0x7fff001fede5 = t487;
    *(uint8_t*)0x7fff001fede4 = t488;
    *(uint8_t*)0x7fff001fede3 = t489;
    *(uint8_t*)0x7fff001fede2 = t490;
    *(uint8_t*)0x7fff001fede1 = t491;
    *(uint64_t*)0x7fff001fede0 = v3037;

    // 0x14278671b: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3050;

    // 0x14278672a: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t492;
    *(uint8_t*)0x7fff001fecee = t493;
    *(uint8_t*)0x7fff001feced = t494;
    *(uint8_t*)0x7fff001fecec = t495;
    *(uint8_t*)0x7fff001feceb = t496;
    *(uint8_t*)0x7fff001fecea = t497;
    *(uint8_t*)0x7fff001fece9 = t498;
    *(uint64_t*)0x7fff001fece8 = v3063;

    // 0x142786739: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t499;
    *(uint8_t*)0x7fff001fecfe = t500;
    *(uint8_t*)0x7fff001fecfd = t501;
    *(uint8_t*)0x7fff001fecfc = t502;
    *(uint8_t*)0x7fff001fecfb = t503;
    *(uint8_t*)0x7fff001fecfa = t504;
    *(uint8_t*)0x7fff001fecf9 = t505;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x142786748: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t506;
    *(uint8_t*)0x7fff001fee16 = t507;
    *(uint8_t*)0x7fff001fee15 = t508;
    *(uint8_t*)0x7fff001fee14 = t509;
    *(uint8_t*)0x7fff001fee13 = t510;
    *(uint8_t*)0x7fff001fee12 = t511;
    *(uint8_t*)0x7fff001fee11 = t512;
    *(uint64_t*)0x7fff001fee10 = v3089;

    // 0x142786754: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t513;
    *(uint8_t*)0x7fff001fed96 = t514;
    *(uint8_t*)0x7fff001fed95 = t515;
    *(uint8_t*)0x7fff001fed94 = t516;
    *(uint8_t*)0x7fff001fed93 = t517;
    *(uint8_t*)0x7fff001fed92 = t518;
    *(uint8_t*)0x7fff001fed91 = t519;
    *(uint64_t*)0x7fff001fed90 = v3102;

    // 0x142786763: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t520;
    *(uint8_t*)0x7fff001fed76 = t521;
    *(uint8_t*)0x7fff001fed75 = t522;
    *(uint8_t*)0x7fff001fed74 = t523;
    *(uint8_t*)0x7fff001fed73 = t524;
    *(uint8_t*)0x7fff001fed72 = t525;
    *(uint8_t*)0x7fff001fed71 = t526;
    *(uint64_t*)0x7fff001fed70 = v3115;

    // 0x142786772: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3128;

    // 0x142786781: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3141;

    // 0x142786790: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t527;
    *(uint8_t*)0x7fff001fecd6 = t528;
    *(uint8_t*)0x7fff001fecd5 = t529;
    *(uint8_t*)0x7fff001fecd4 = t530;
    *(uint8_t*)0x7fff001fecd3 = t531;
    *(uint8_t*)0x7fff001fecd2 = t532;
    *(uint8_t*)0x7fff001fecd1 = t533;
    *(uint64_t*)0x7fff001fecd0 = v3154;

    // 0x14278679f: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3167;

    // 0x1427867b5: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecc7 = t499;
    *(uint8_t*)0x7fff001fecc6 = t500;
    *(uint8_t*)0x7fff001fecc5 = t501;
    *(uint8_t*)0x7fff001fecc4 = t502;
    *(uint8_t*)0x7fff001fecc3 = t503;
    *(uint8_t*)0x7fff001fecc2 = t504;
    *(uint8_t*)0x7fff001fecc1 = t505;
    *(uint64_t*)0x7fff001fecc0 = v3076;

    // 0x1427867ed: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecc7 = t471;
    *(uint8_t*)0x7fff001fecc6 = t472;
    *(uint8_t*)0x7fff001fecc5 = t473;
    *(uint8_t*)0x7fff001fecc4 = t474;
    *(uint8_t*)0x7fff001fecc3 = t475;
    *(uint8_t*)0x7fff001fecc2 = t476;
    *(uint8_t*)0x7fff001fecc1 = t477;
    *(uint64_t*)0x7fff001fecc0 = v2922;

    // 0x142786825: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecc7 = t492;
    *(uint8_t*)0x7fff001fecc6 = t493;
    *(uint8_t*)0x7fff001fecc5 = t494;
    *(uint8_t*)0x7fff001fecc4 = t495;
    *(uint8_t*)0x7fff001fecc3 = t496;
    *(uint8_t*)0x7fff001fecc2 = t497;
    *(uint8_t*)0x7fff001fecc1 = t498;
    *(uint64_t*)0x7fff001fecc0 = v3063;

    // 0x14278685d: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fecc0 = v2831;

    // 0x142786895: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecc7 = t478;
    *(uint8_t*)0x7fff001fecc6 = t479;
    *(uint8_t*)0x7fff001fecc5 = t480;
    *(uint8_t*)0x7fff001fecc4 = t481;
    *(uint8_t*)0x7fff001fecc3 = t482;
    *(uint8_t*)0x7fff001fecc2 = t483;
    *(uint8_t*)0x7fff001fecc1 = t484;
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
    *(uint64_t*)0x7fff001fed00 = v3639;

    // 0x142786953: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t534;
    *(uint8_t*)0x7fff001fed16 = t535;
    *(uint8_t*)0x7fff001fed15 = t536;
    *(uint8_t*)0x7fff001fed14 = t537;
    *(uint8_t*)0x7fff001fed13 = t538;
    *(uint8_t*)0x7fff001fed12 = t539;
    *(uint8_t*)0x7fff001fed11 = t540;
    *(uint64_t*)0x7fff001fed10 = v3658;

    // 0x14278696b: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x20f9c2c77e54081b;

    // 0x14278697e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x20f9c2c77e54081c;

    // 0x142786985: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x142786993: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fecc7 = t520;
    *(uint8_t*)0x7fff001fecc6 = t521;
    *(uint8_t*)0x7fff001fecc5 = t522;
    *(uint8_t*)0x7fff001fecc4 = t523;
    *(uint8_t*)0x7fff001fecc3 = t524;
    *(uint8_t*)0x7fff001fecc2 = t525;
    *(uint8_t*)0x7fff001fecc1 = t526;
    *(uint64_t*)0x7fff001fecc0 = v3115;

    // 0x14278699e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3637;

    // 0x1427869a2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3742;

    // 0x1427869b0: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v2846;

    // 0x1427869e1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcdc67057a3bd71b6;

    // 0x1427869e8: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3847;

    // 0x142786a02: mov qword ptr [rbp - 0x128], r12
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
    *(uint8_t*)0x7fff001fecc7 = t541;
    *(uint8_t*)0x7fff001fecc6 = t542;
    *(uint8_t*)0x7fff001fecc5 = t543;
    *(uint8_t*)0x7fff001fecc4 = t544;
    *(uint8_t*)0x7fff001fecc3 = t545;
    *(uint8_t*)0x7fff001fecc2 = t546;
    *(uint8_t*)0x7fff001fecc1 = t547;
    *(uint64_t*)0x7fff001fecc0 = v4360;

    // 0x142786b62: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x14032915f = t548;
    *(uint8_t*)0x14032915e = t549;
    *(uint8_t*)0x14032915d = t550;
    *(uint8_t*)0x14032915c = t551;
    *(uint8_t*)0x14032915b = t552;
    *(uint8_t*)0x14032915a = t553;
    *(uint8_t*)0x140329159 = t554;
    *(uint64_t*)0x140329158 = v4435;

    // 0x142786b7b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4468;

    // 0x142786ba5: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint8_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint128_t*)0x7fff001ff1a0 = 0x0;

    // 0x142786bf5: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff1b3 = 0xd6;
    *(uint8_t*)0x7fff001ff1b2 = 0x63;
    *(uint8_t*)0x7fff001ff1b1 = 0x3;
    *(uint8_t*)0x7fff001ff1b0 = 0x45;
    *(uint32_t*)0x7fff001ff1b0 = 0xd6630345;

    // 0x142786c7f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x6000000003a7 = 0x0;
    *(uint8_t*)0x6000000003a6 = 0x0;
    *(uint8_t*)0x6000000003a5 = 0xff;
    *(uint8_t*)0x6000000003a4 = 0xff;
    *(uint8_t*)0x6000000003a3 = 0xff;
    *(uint8_t*)0x6000000003a2 = 0xff;
    *(uint8_t*)0x6000000003a1 = 0xff;
    *(uint8_t*)0x6000000003a0 = 0xff;
    *(uint8_t*)0x60000000039f = 0x0;
    *(uint8_t*)0x60000000039e = 0xff;
    *(uint8_t*)0x60000000039d = 0xff;
    *(uint8_t*)0x60000000039c = 0xff;
    *(uint8_t*)0x60000000039b = 0xff;
    *(uint8_t*)0x60000000039a = 0x15;
    *(uint8_t*)0x600000000399 = 0x8d;
    *(uint128_t*)0x600000000398 = 0xffffffffffff00ffffffff158d48;

    // 0x142786d74: movdqu xmmword ptr [rsi + rdx], xmm1
    *(uint8_t*)0x600000000397 = 0xcb;
    *(uint8_t*)0x600000000396 = 0x8b;
    *(uint8_t*)0x600000000395 = 0x48;
    *(uint8_t*)0x600000000394 = 0x0;
    *(uint8_t*)0x600000000393 = 0x24;
    *(uint8_t*)0x600000000392 = 0x44;
    *(uint8_t*)0x600000000391 = 0x8d;
    *(uint8_t*)0x600000000390 = 0x4c;
    *(uint8_t*)0x60000000038f = 0x80;
    *(uint8_t*)0x60000000038e = 0x0;
    *(uint8_t*)0x60000000038d = 0x0;
    *(uint8_t*)0x60000000038c = 0x0;
    *(uint8_t*)0x60000000038b = 0x0;
    *(uint8_t*)0x60000000038a = 0x0;
    *(uint8_t*)0x600000000389 = 0x0;
    *(uint128_t*)0x600000000388 = 0xcb8b480024448d4c800000000000000b;

    // 0x142786e2a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5234;

    // 0x142786e3d: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5257;

    // 0x142786e71: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x600000000387 = 0x0;
    *(uint8_t*)0x600000000386 = 0x0;
    *(uint8_t*)0x600000000385 = 0x0;
    *(uint8_t*)0x600000000384 = 0x0;
    *(uint8_t*)0x600000000383 = 0x45;
    *(uint8_t*)0x600000000382 = 0x47;
    *(uint8_t*)0x600000000381 = 0x41;
    *(uint8_t*)0x600000000380 = 0x50;
    *(uint8_t*)0x60000000037f = 0x0;
    *(uint8_t*)0x60000000037e = 0x0;
    *(uint8_t*)0x60000000037d = 0x0;
    *(uint8_t*)0x60000000037c = 0x0;
    *(uint8_t*)0x60000000037b = 0x0;
    *(uint8_t*)0x60000000037a = 0x0;
    *(uint8_t*)0x600000000379 = 0x0;
    *(uint128_t*)0x600000000378 = 0x454741500000000000000001;

    // 0x142786e88: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5343;

    // 0x142786ec2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t555;
    *(uint8_t*)0x7fff001fedae = t556;
    *(uint8_t*)0x7fff001fedad = t557;
    *(uint8_t*)0x7fff001fedac = t558;
    *(uint8_t*)0x7fff001fedab = t559;
    *(uint8_t*)0x7fff001fedaa = t560;
    *(uint8_t*)0x7fff001feda9 = t561;
    *(uint64_t*)0x7fff001feda8 = v5401;

    // 0x142786f0f: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t562;
    *(uint8_t*)0x7fff001fedbe = t563;
    *(uint8_t*)0x7fff001fedbd = t564;
    *(uint8_t*)0x7fff001fedbc = t565;
    *(uint8_t*)0x7fff001fedbb = t566;
    *(uint8_t*)0x7fff001fedba = t567;
    *(uint8_t*)0x7fff001fedb9 = t568;
    *(uint64_t*)0x7fff001fedb8 = v5511;

    // 0x142786f30: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5548;

    // 0x142786f58: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v5599;

    // 0x142786fd8: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v5770;

    // 0x142787034: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v5885;

    // 0x142787123: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v6159;

    // 0x14278716c: cmp r8, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x142787177: and ecx, esi
    *(bytes<0>*)<sym> = t570;

    // 0x14278717c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t571;
    *(uint8_t*)0x7fff001fedfe = t572;
    *(uint8_t*)0x7fff001fedfd = t573;
    *(uint8_t*)0x7fff001fedfc = t574;
    *(uint8_t*)0x7fff001fedfb = t575;
    *(uint8_t*)0x7fff001fedfa = t576;
    *(uint8_t*)0x7fff001fedf9 = t577;
    *(uint64_t*)0x7fff001fedf8 = v6263;

    // 0x142787280: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6567;

    // 0x1427872a0: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t578;
    *(uint8_t*)0x7fff001fee2f = t578;

    // 0x1427872a4: and ecx, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x1427872aa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t580;
    *(uint8_t*)0x7fff001fedf6 = t581;
    *(uint8_t*)0x7fff001fedf5 = t582;
    *(uint8_t*)0x7fff001fedf4 = t583;
    *(uint8_t*)0x7fff001fedf3 = t584;
    *(uint8_t*)0x7fff001fedf2 = t585;
    *(uint8_t*)0x7fff001fedf1 = t586;
    *(uint64_t*)0x7fff001fedf0 = v6615;

    // 0x1427873bf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6941;

    // 0x14278740b: cmp r9, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x142787442: mov qword ptr [r10 + r13], rcx
    *(uint8_t*)0x7 = t588;
    *(uint8_t*)0x6 = t589;
    *(uint8_t*)0x5 = t590;
    *(uint8_t*)0x4 = t591;
    *(uint8_t*)0x3 = t592;
    *(uint8_t*)0x2 = t593;
    *(uint8_t*)0x1 = t594;
    *(uint64_t*)0x0 = v7093;

    // 0x142787450: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t595;
    *(uint8_t*)0x7fff001fed46 = t596;
    *(uint8_t*)0x7fff001fed45 = t597;
    *(uint8_t*)0x7fff001fed44 = t598;
    *(uint8_t*)0x7fff001fed43 = t599;
    *(uint8_t*)0x7fff001fed42 = t600;
    *(uint8_t*)0x7fff001fed41 = t601;
    *(uint64_t*)0x7fff001fed40 = v7119;

    // 0x14278746d: movzx ecx, bl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x142787470: and r11d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x142787560: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t605;
    *(uint8_t*)0x7fff001fee16 = t606;
    *(uint8_t*)0x7fff001fee15 = t607;
    *(uint8_t*)0x7fff001fee14 = t608;
    *(uint8_t*)0x7fff001fee13 = t609;
    *(uint8_t*)0x7fff001fee12 = t610;
    *(uint8_t*)0x7fff001fee11 = t611;
    *(uint64_t*)0x7fff001fee10 = v7177;

    // 0x142787586: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7486;

    // 0x1427875c7: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t612;
    *(uint8_t*)0x7fff001fed4e = t613;
    *(uint8_t*)0x7fff001fed4d = t614;
    *(uint8_t*)0x7fff001fed4c = t615;
    *(uint8_t*)0x7fff001fed4b = t616;
    *(uint8_t*)0x7fff001fed4a = t617;
    *(uint8_t*)0x7fff001fed49 = t618;
    *(uint64_t*)0x7fff001fed48 = v7570;

    // 0x142787604: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7658;

    // 0x14278760f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t619;
    *(uint8_t*)0x7fff001fee06 = t620;
    *(uint8_t*)0x7fff001fee05 = t621;
    *(uint8_t*)0x7fff001fee04 = t622;
    *(uint8_t*)0x7fff001fee03 = t623;
    *(uint8_t*)0x7fff001fee02 = t624;
    *(uint8_t*)0x7fff001fee01 = t625;
    *(uint64_t*)0x7fff001fee00 = v7680;

    // 0x142787620: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v7701;

    // 0x142787638: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7729;

    // 0x14278766a: mov ecx, r13d
    *(bytes<0>*)<sym> = t626;

    // 0x14278766d: and ecx, 0x8d859
    *(bytes<0>*)<sym> = t627;

    // 0x142787673: add ecx, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x14278767a: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t629;

    // 0x142787683: and ebx, esi
    *(bytes<0>*)<sym> = t630;

    // 0x142787685: neg ecx
    *(bytes<0>*)<sym> = t631;

    // 0x142787687: add ecx, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x14278768a: add ecx, 0x48d859
    *(bytes<0>*)<sym> = t633;

    // 0x142787690: and ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x1427876a0: and esi, 0x565ec9
    *(bytes<0>*)<sym> = t635;

    // 0x1427876a9: cmp ebx, edx
    *(bytes<0>*)<sym> = t636;

    // 0x1427876b1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x1427876b7: add r9d, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x1427876bf: lea edx, [r9 + rbx]
    *(bytes<0>*)<sym> = t639;

    // 0x1427876c6: sub edx, esi
    *(bytes<0>*)<sym> = t640;

    // 0x1427876c8: sub edx, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1427876d9: and r14d, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1427876dc: and r15d, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1427876ea: and r13d, 0x327ec
    *(bytes<0>*)<sym> = t644;

    // 0x1427876f4: cmp r14d, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x1427876fd: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t646;

    // 0x142787707: and ebx, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x14278770a: or ebx, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x142787710: cmp r15d, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x142787717: add esi, edi
    *(bytes<0>*)<sym> = t650;

    // 0x142787719: neg esi
    *(bytes<0>*)<sym> = t651;

    // 0x14278771e: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t652;

    // 0x142787728: and r11d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x14278772b: or r11d, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x14278772e: or r11d, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x142787731: add ebx, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x142787733: sub ebx, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x142787736: add ebx, 0x193f6
    *(bytes<0>*)<sym> = t658;

    // 0x1427877d7: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v8330;

    // 0x1427877e5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t659;
    *(uint8_t*)0x7fff001fedde = t660;
    *(uint8_t*)0x7fff001feddd = t661;
    *(uint8_t*)0x7fff001feddc = t662;
    *(uint8_t*)0x7fff001feddb = t609;
    *(uint8_t*)0x7fff001fedda = t610;
    *(uint8_t*)0x7fff001fedd9 = t611;
    *(uint64_t*)0x7fff001fedd8 = v8350;

    // 0x14278784c: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142787853: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x6fe44c;

    // 0x14278786e: mov qword ptr [r10 + rsi], rbx
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x7f;
    *(uint8_t*)0xc = 0xff;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x1f;
    *(uint8_t*)0x9 = 0xf0;
    *(uint64_t*)0x8 = v8537;

    // 0x1427878a9: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427878c7: mov qword ptr [rdi + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v8682;

    // 0x1427878cf: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x96be5;

    // 0x1427878dd: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t663;
    *(uint8_t*)0x7fff001fee46 = t664;
    *(uint8_t*)0x7fff001fee45 = t665;
    *(uint8_t*)0x7fff001fee44 = t666;
    *(uint8_t*)0x7fff001fee43 = t667;
    *(uint8_t*)0x7fff001fee42 = t668;
    *(uint8_t*)0x7fff001fee41 = t669;
    *(uint64_t*)0x7fff001fee40 = v8719;

    // 0x1427878e0: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t670;
    *(uint8_t*)0x7fff001fee4e = t671;
    *(uint8_t*)0x7fff001fee4d = t672;
    *(uint8_t*)0x7fff001fee4c = t673;
    *(uint8_t*)0x7fff001fee4b = t674;
    *(uint8_t*)0x7fff001fee4a = t675;
    *(uint8_t*)0x7fff001fee49 = t676;
    *(uint64_t*)0x7fff001fee48 = v8251;

    // 0x14278791e: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t677;
    *(uint8_t*)0x7fff001fee76 = t678;
    *(uint8_t*)0x7fff001fee75 = t679;
    *(uint8_t*)0x7fff001fee74 = t680;
    *(uint8_t*)0x7fff001fee73 = t681;
    *(uint8_t*)0x7fff001fee72 = t682;
    *(uint8_t*)0x7fff001fee71 = t683;
    *(uint64_t*)0x7fff001fee70 = v8819;

    // 0x14278796e: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t684;
    *(uint8_t*)0x7fff001fee8e = t685;
    *(uint8_t*)0x7fff001fee8d = t686;
    *(uint8_t*)0x7fff001fee8c = t687;
    *(uint8_t*)0x7fff001fee8b = t688;
    *(uint8_t*)0x7fff001fee8a = t689;
    *(uint8_t*)0x7fff001fee89 = t690;
    *(uint64_t*)0x7fff001fee88 = v8914;

    // 0x1427879b6: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t691;
    *(uint8_t*)0x7fff001fee96 = t692;
    *(uint8_t*)0x7fff001fee95 = t693;
    *(uint8_t*)0x7fff001fee94 = t694;
    *(uint8_t*)0x7fff001fee93 = t695;
    *(uint8_t*)0x7fff001fee92 = t696;
    *(uint8_t*)0x7fff001fee91 = t697;
    *(uint64_t*)0x7fff001fee90 = v8988;

    // 0x142787a0b: mov qword ptr [rbx + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t698;
    *(uint8_t*)0x7fff001feeee = t699;
    *(uint8_t*)0x7fff001feeed = t700;
    *(uint8_t*)0x7fff001feeec = t701;
    *(uint8_t*)0x7fff001feeeb = t702;
    *(uint8_t*)0x7fff001feeea = t703;
    *(uint8_t*)0x7fff001feee9 = t704;
    *(uint64_t*)0x7fff001feee8 = v9089;

    // 0x142787a4a: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v9151;

    // 0x142787a63: movzx ecx, dl
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x142787ad4: mov qword ptr [rbx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t714;
    *(uint8_t*)0x7fff001fef46 = t715;
    *(uint8_t*)0x7fff001fef45 = t716;
    *(uint8_t*)0x7fff001fef44 = t717;
    *(uint8_t*)0x7fff001fef43 = t718;
    *(uint8_t*)0x7fff001fef42 = t719;
    *(uint8_t*)0x7fff001fef41 = t720;
    *(uint64_t*)0x7fff001fef40 = v9231;

    // 0x142787af2: mov qword ptr [rbx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t721;
    *(uint8_t*)0x7fff001fef9e = t722;
    *(uint8_t*)0x7fff001fef9d = t723;
    *(uint8_t*)0x7fff001fef9c = t724;
    *(uint8_t*)0x7fff001fef9b = t725;
    *(uint8_t*)0x7fff001fef9a = t726;
    *(uint8_t*)0x7fff001fef99 = t727;
    *(uint64_t*)0x7fff001fef98 = v9282;

    // 0x142787b06: mov qword ptr [rbx + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t728;
    *(uint8_t*)0x7fff001fefae = t729;
    *(uint8_t*)0x7fff001fefad = t730;
    *(uint8_t*)0x7fff001fefac = t731;
    *(uint8_t*)0x7fff001fefab = t732;
    *(uint8_t*)0x7fff001fefaa = t733;
    *(uint8_t*)0x7fff001fefa9 = t734;
    *(uint64_t*)0x7fff001fefa8 = v9392;

    // 0x142787b0d: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t735;
    *(uint8_t*)0x7fff001fefa6 = t736;
    *(uint8_t*)0x7fff001fefa5 = t737;
    *(uint8_t*)0x7fff001fefa4 = t738;
    *(uint8_t*)0x7fff001fefa3 = t739;
    *(uint8_t*)0x7fff001fefa2 = t740;
    *(uint8_t*)0x7fff001fefa1 = t741;
    *(uint64_t*)0x7fff001fefa0 = v9384;

    // 0x142787b3d: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t742;
    *(uint8_t*)0x7fff001fefb6 = t743;
    *(uint8_t*)0x7fff001fefb5 = t744;
    *(uint8_t*)0x7fff001fefb4 = t745;
    *(uint8_t*)0x7fff001fefb3 = t746;
    *(uint8_t*)0x7fff001fefb2 = t747;
    *(uint8_t*)0x7fff001fefb1 = t748;
    *(uint64_t*)0x7fff001fefb0 = v9474;

    // 0x142787ba1: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t749;
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint8_t*)0x7fff001fefdc = t752;
    *(uint8_t*)0x7fff001fefdb = t753;
    *(uint8_t*)0x7fff001fefda = t754;
    *(uint8_t*)0x7fff001fefd9 = t755;
    *(uint64_t*)0x7fff001fefd8 = v9581;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t756;

    // 0x140393f04: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x140393f08;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t757;
    *(uint8_t*)0x7fff001fee3e = t758;
    *(uint8_t*)0x7fff001fee3d = t759;
    *(uint8_t*)0x7fff001fee3c = t760;
    *(uint8_t*)0x7fff001fee3b = t761;
    *(uint8_t*)0x7fff001fee3a = t762;
    *(uint8_t*)0x7fff001fee39 = t763;
    *(uint64_t*)0x7fff001fee38 = v9819;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t764;
    *(uint8_t*)0x7fff001fee66 = t765;
    *(uint8_t*)0x7fff001fee65 = t766;
    *(uint8_t*)0x7fff001fee64 = t767;
    *(uint8_t*)0x7fff001fee63 = t768;
    *(uint8_t*)0x7fff001fee62 = t769;
    *(uint8_t*)0x7fff001fee61 = t770;
    *(uint64_t*)0x7fff001fee60 = v9825;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t771;
    *(uint8_t*)0x7fff001fee7e = t772;
    *(uint8_t*)0x7fff001fee7d = t773;
    *(uint8_t*)0x7fff001fee7c = t774;
    *(uint8_t*)0x7fff001fee7b = t775;
    *(uint8_t*)0x7fff001fee7a = t776;
    *(uint8_t*)0x7fff001fee79 = t777;
    *(uint64_t*)0x7fff001fee78 = v9829;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t778;
    *(uint8_t*)0x7fff001fee86 = t779;
    *(uint8_t*)0x7fff001fee85 = t780;
    *(uint8_t*)0x7fff001fee84 = t781;
    *(uint8_t*)0x7fff001fee83 = t782;
    *(uint8_t*)0x7fff001fee82 = t783;
    *(uint8_t*)0x7fff001fee81 = t784;
    *(uint64_t*)0x7fff001fee80 = v9831;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t785;
    *(uint8_t*)0x7fff001feebe = t786;
    *(uint8_t*)0x7fff001feebd = t787;
    *(uint8_t*)0x7fff001feebc = t788;
    *(uint8_t*)0x7fff001feebb = t789;
    *(uint8_t*)0x7fff001feeba = t790;
    *(uint8_t*)0x7fff001feeb9 = t791;
    *(uint64_t*)0x7fff001feeb8 = v9839;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t792;
    *(uint8_t*)0x7fff001fee2e = t793;
    *(uint8_t*)0x7fff001fee2d = t794;
    *(uint8_t*)0x7fff001fee2c = t795;
    *(uint8_t*)0x7fff001fee2b = t796;
    *(uint8_t*)0x7fff001fee2a = t797;
    *(uint8_t*)0x7fff001fee29 = t798;
    *(uint64_t*)0x7fff001fee28 = v9851;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v10106;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t799;
    *(uint8_t*)0x7fff001fee2e = t800;
    *(uint8_t*)0x7fff001fee2d = t801;
    *(uint8_t*)0x7fff001fee2c = t802;
    *(uint8_t*)0x7fff001fee2b = t803;
    *(uint8_t*)0x7fff001fee2a = t804;
    *(uint8_t*)0x7fff001fee29 = t805;
    *(uint64_t*)0x7fff001fee28 = v10120;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v10154;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t806;
    *(uint8_t*)0x7fff001fee26 = t807;
    *(uint8_t*)0x7fff001fee25 = t808;
    *(uint8_t*)0x7fff001fee24 = t809;
    *(uint8_t*)0x7fff001fee23 = t810;
    *(uint8_t*)0x7fff001fee22 = t811;
    *(uint8_t*)0x7fff001fee21 = t812;
    *(uint64_t*)0x7fff001fee20 = v10167;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t813;
    *(uint8_t*)0x7fff001fee1e = t814;
    *(uint8_t*)0x7fff001fee1d = t815;
    *(uint8_t*)0x7fff001fee1c = t816;
    *(uint8_t*)0x7fff001fee1b = t817;
    *(uint8_t*)0x7fff001fee1a = t818;
    *(uint8_t*)0x7fff001fee19 = t819;
    *(uint64_t*)0x7fff001fee18 = v9869;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v10229;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t820;
    *(uint8_t*)0x7fff001fef1e = t821;
    *(uint8_t*)0x7fff001fef1d = t822;
    *(uint8_t*)0x7fff001fef1c = t823;
    *(uint8_t*)0x7fff001fef1b = t824;
    *(uint8_t*)0x7fff001fef1a = t825;
    *(uint8_t*)0x7fff001fef19 = t826;
    *(uint64_t*)0x7fff001fef18 = v9849;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t827;
    *(uint8_t*)0x7fff001fef26 = t828;
    *(uint8_t*)0x7fff001fef25 = t829;
    *(uint8_t*)0x7fff001fef24 = t830;
    *(uint8_t*)0x7fff001fef23 = t831;
    *(uint8_t*)0x7fff001fef22 = t832;
    *(uint8_t*)0x7fff001fef21 = t833;
    *(uint64_t*)0x7fff001fef20 = v10245;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t834;
    *(uint8_t*)0x7fff001fef2e = t835;
    *(uint8_t*)0x7fff001fef2d = t836;
    *(uint8_t*)0x7fff001fef2c = t837;
    *(uint8_t*)0x7fff001fef2b = t838;
    *(uint8_t*)0x7fff001fef2a = t839;
    *(uint8_t*)0x7fff001fef29 = t840;
    *(uint64_t*)0x7fff001fef28 = v9853;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t841;
    *(uint8_t*)0x7fff001fef36 = t842;
    *(uint8_t*)0x7fff001fef35 = t843;
    *(uint8_t*)0x7fff001fef34 = t844;
    *(uint8_t*)0x7fff001fef33 = t845;
    *(uint8_t*)0x7fff001fef32 = t846;
    *(uint8_t*)0x7fff001fef31 = t847;
    *(uint64_t*)0x7fff001fef30 = v9855;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9857;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t848;
    *(uint8_t*)0x7fff001fef56 = t849;
    *(uint8_t*)0x7fff001fef55 = t850;
    *(uint8_t*)0x7fff001fef54 = t851;
    *(uint8_t*)0x7fff001fef53 = t852;
    *(uint8_t*)0x7fff001fef52 = t853;
    *(uint8_t*)0x7fff001fef51 = t854;
    *(uint64_t*)0x7fff001fef50 = v9861;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v9863;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = t855;
    *(uint8_t*)0x7fff001fef86 = t856;
    *(uint8_t*)0x7fff001fef85 = t857;
    *(uint8_t*)0x7fff001fef84 = t858;
    *(uint8_t*)0x7fff001fef83 = t859;
    *(uint8_t*)0x7fff001fef82 = t860;
    *(uint8_t*)0x7fff001fef81 = t861;
    *(uint64_t*)0x7fff001fef80 = v10242;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t862;
    *(uint8_t*)0x7fff001fef8e = t863;
    *(uint8_t*)0x7fff001fef8d = t864;
    *(uint8_t*)0x7fff001fef8c = t865;
    *(uint8_t*)0x7fff001fef8b = t866;
    *(uint8_t*)0x7fff001fef8a = t867;
    *(uint8_t*)0x7fff001fef89 = t868;
    *(uint64_t*)0x7fff001fef88 = v9871;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v9401;
    *(uint8_t*)0x7fff001fef9e = v9402;
    *(uint8_t*)0x7fff001fef9d = v9403;
    *(uint8_t*)0x7fff001fef9c = v9404;
    *(uint8_t*)0x7fff001fef9b = v9405;
    *(uint8_t*)0x7fff001fef9a = v9406;
    *(uint8_t*)0x7fff001fef99 = v9407;
    *(uint8_t*)0x7fff001fef97 = v9412;
    *(uint8_t*)0x7fff001fef96 = v9413;
    *(uint8_t*)0x7fff001fef95 = v9414;
    *(uint8_t*)0x7fff001fef94 = v9415;
    *(uint8_t*)0x7fff001fef93 = v9416;
    *(uint8_t*)0x7fff001fef92 = v9417;
    *(uint8_t*)0x7fff001fef91 = v9418;
    *(uint128_t*)0x7fff001fef90 = v9873;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t869;
    *(uint8_t*)0x7fff001fefa6 = t870;
    *(uint8_t*)0x7fff001fefa5 = t871;
    *(uint8_t*)0x7fff001fefa4 = t872;
    *(uint8_t*)0x7fff001fefa3 = t873;
    *(uint8_t*)0x7fff001fefa2 = t874;
    *(uint8_t*)0x7fff001fefa1 = t875;
    *(uint64_t*)0x7fff001fefa0 = v9876;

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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10545;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10567;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t876;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v9933;
    *(uint8_t*)0x7fff001fed5e = v9934;
    *(uint8_t*)0x7fff001fed5d = v9935;
    *(uint8_t*)0x7fff001fed5c = v9936;
    *(uint8_t*)0x7fff001fed5b = v9937;
    *(uint8_t*)0x7fff001fed5a = v9938;
    *(uint8_t*)0x7fff001fed59 = v9939;
    *(uint8_t*)0x7fff001fed57 = v9914;
    *(uint8_t*)0x7fff001fed56 = v9915;
    *(uint8_t*)0x7fff001fed55 = v9916;
    *(uint8_t*)0x7fff001fed54 = v9917;
    *(uint8_t*)0x7fff001fed53 = v9918;
    *(uint8_t*)0x7fff001fed52 = v9919;
    *(uint8_t*)0x7fff001fed51 = v9920;
    *(uint128_t*)0x7fff001fed50 = v10600;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t877;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v9963;
    *(uint8_t*)0x7fff001fed7e = v9964;
    *(uint8_t*)0x7fff001fed7d = v9965;
    *(uint8_t*)0x7fff001fed7c = v9966;
    *(uint8_t*)0x7fff001fed7b = v9967;
    *(uint8_t*)0x7fff001fed7a = v9968;
    *(uint8_t*)0x7fff001fed79 = v9969;
    *(uint8_t*)0x7fff001fed77 = v9944;
    *(uint8_t*)0x7fff001fed76 = v9945;
    *(uint8_t*)0x7fff001fed75 = v9946;
    *(uint8_t*)0x7fff001fed74 = v9947;
    *(uint8_t*)0x7fff001fed73 = v9948;
    *(uint8_t*)0x7fff001fed72 = v9949;
    *(uint8_t*)0x7fff001fed71 = v9950;
    *(uint128_t*)0x7fff001fed70 = v10677;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t878;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v10004;
    *(uint8_t*)0x7fff001fed9e = v10005;
    *(uint8_t*)0x7fff001fed9d = v10006;
    *(uint8_t*)0x7fff001fed9c = v10007;
    *(uint8_t*)0x7fff001fed9b = v10008;
    *(uint8_t*)0x7fff001fed9a = v10009;
    *(uint8_t*)0x7fff001fed99 = v10010;
    *(uint8_t*)0x7fff001fed97 = v9993;
    *(uint8_t*)0x7fff001fed96 = v9994;
    *(uint8_t*)0x7fff001fed95 = v9995;
    *(uint8_t*)0x7fff001fed94 = v9996;
    *(uint8_t*)0x7fff001fed93 = v9997;
    *(uint8_t*)0x7fff001fed92 = v9998;
    *(uint8_t*)0x7fff001fed91 = v9999;
    *(uint128_t*)0x7fff001fed90 = v10754;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t879;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v10110;
    *(uint8_t*)0x7fff001fedde = v10111;
    *(uint8_t*)0x7fff001feddd = v10112;
    *(uint8_t*)0x7fff001feddc = v10113;
    *(uint8_t*)0x7fff001feddb = v10114;
    *(uint8_t*)0x7fff001fedda = v10115;
    *(uint8_t*)0x7fff001fedd9 = v10116;
    *(uint8_t*)0x7fff001fedd7 = v10072;
    *(uint8_t*)0x7fff001fedd6 = v10073;
    *(uint8_t*)0x7fff001fedd5 = v10074;
    *(uint8_t*)0x7fff001fedd4 = v10075;
    *(uint8_t*)0x7fff001fedd3 = v10076;
    *(uint8_t*)0x7fff001fedd2 = v10077;
    *(uint8_t*)0x7fff001fedd1 = v10078;
    *(uint128_t*)0x7fff001fedd0 = v10907;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t880;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v10300;
    *(uint8_t*)0x7fff001fee3e = v10301;
    *(uint8_t*)0x7fff001fee3d = v10302;
    *(uint8_t*)0x7fff001fee3c = v10303;
    *(uint8_t*)0x7fff001fee3b = v10304;
    *(uint8_t*)0x7fff001fee3a = v10305;
    *(uint8_t*)0x7fff001fee39 = v10306;
    *(uint8_t*)0x7fff001fee37 = v10289;
    *(uint8_t*)0x7fff001fee36 = v10290;
    *(uint8_t*)0x7fff001fee35 = v10291;
    *(uint8_t*)0x7fff001fee34 = v10292;
    *(uint8_t*)0x7fff001fee33 = v10293;
    *(uint8_t*)0x7fff001fee32 = v10294;
    *(uint8_t*)0x7fff001fee31 = v10295;
    *(uint128_t*)0x7fff001fee30 = v11136;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t881;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v10322;
    *(uint8_t*)0x7fff001fee4e = v10323;
    *(uint8_t*)0x7fff001fee4d = v10324;
    *(uint8_t*)0x7fff001fee4c = v10325;
    *(uint8_t*)0x7fff001fee4b = v10326;
    *(uint8_t*)0x7fff001fee4a = v10327;
    *(uint8_t*)0x7fff001fee49 = v10328;
    *(uint8_t*)0x7fff001fee47 = v10311;
    *(uint8_t*)0x7fff001fee46 = v10312;
    *(uint8_t*)0x7fff001fee45 = v10313;
    *(uint8_t*)0x7fff001fee44 = v10314;
    *(uint8_t*)0x7fff001fee43 = v10315;
    *(uint8_t*)0x7fff001fee42 = v10316;
    *(uint8_t*)0x7fff001fee41 = v10317;
    *(uint128_t*)0x7fff001fee40 = v11175;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t882;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v10363;
    *(uint8_t*)0x7fff001fee6e = v10364;
    *(uint8_t*)0x7fff001fee6d = v10365;
    *(uint8_t*)0x7fff001fee6c = v10366;
    *(uint8_t*)0x7fff001fee6b = v10367;
    *(uint8_t*)0x7fff001fee6a = v10368;
    *(uint8_t*)0x7fff001fee69 = v10369;
    *(uint8_t*)0x7fff001fee67 = v10344;
    *(uint8_t*)0x7fff001fee66 = v10345;
    *(uint8_t*)0x7fff001fee65 = v10346;
    *(uint8_t*)0x7fff001fee64 = v10347;
    *(uint8_t*)0x7fff001fee63 = v10348;
    *(uint8_t*)0x7fff001fee62 = v10349;
    *(uint8_t*)0x7fff001fee61 = v10350;
    *(uint128_t*)0x7fff001fee60 = v11252;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t883;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v10423;
    *(uint8_t*)0x7fff001fee9e = v10424;
    *(uint8_t*)0x7fff001fee9d = v10425;
    *(uint8_t*)0x7fff001fee9c = v10426;
    *(uint8_t*)0x7fff001fee9b = v10427;
    *(uint8_t*)0x7fff001fee9a = v10428;
    *(uint8_t*)0x7fff001fee99 = v10429;
    *(uint8_t*)0x7fff001fee97 = v10404;
    *(uint8_t*)0x7fff001fee96 = v10405;
    *(uint8_t*)0x7fff001fee95 = v10406;
    *(uint8_t*)0x7fff001fee94 = v10407;
    *(uint8_t*)0x7fff001fee93 = v10408;
    *(uint8_t*)0x7fff001fee92 = v10409;
    *(uint8_t*)0x7fff001fee91 = v10410;
    *(uint128_t*)0x7fff001fee90 = v11367;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t884;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v10453;
    *(uint8_t*)0x7fff001feeae = v10454;
    *(uint8_t*)0x7fff001feead = v10455;
    *(uint8_t*)0x7fff001feeac = v10456;
    *(uint8_t*)0x7fff001feeab = v10457;
    *(uint8_t*)0x7fff001feeaa = v10458;
    *(uint8_t*)0x7fff001feea9 = v10459;
    *(uint8_t*)0x7fff001feea7 = v10434;
    *(uint8_t*)0x7fff001feea6 = v10435;
    *(uint8_t*)0x7fff001feea5 = v10436;
    *(uint8_t*)0x7fff001feea4 = v10437;
    *(uint8_t*)0x7fff001feea3 = v10438;
    *(uint8_t*)0x7fff001feea2 = v10439;
    *(uint8_t*)0x7fff001feea1 = v10440;
    *(uint128_t*)0x7fff001feea0 = v11406;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t885;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v10464;
    *(uint8_t*)0x7fff001feebe = v10465;
    *(uint8_t*)0x7fff001feebd = v10466;
    *(uint8_t*)0x7fff001feebc = v10467;
    *(uint8_t*)0x7fff001feebb = v10468;
    *(uint8_t*)0x7fff001feeba = v10469;
    *(uint8_t*)0x7fff001feeb9 = v10470;
    *(uint8_t*)0x7fff001feeb7 = v10445;
    *(uint8_t*)0x7fff001feeb6 = v10446;
    *(uint8_t*)0x7fff001feeb5 = v10447;
    *(uint8_t*)0x7fff001feeb4 = v10448;
    *(uint8_t*)0x7fff001feeb3 = v10449;
    *(uint8_t*)0x7fff001feeb2 = v10450;
    *(uint8_t*)0x7fff001feeb1 = v10451;
    *(uint128_t*)0x7fff001feeb0 = v11445;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t886;
    *(uint8_t*)0x7fff001feff6 = t887;
    *(uint8_t*)0x7fff001feff5 = t888;
    *(uint8_t*)0x7fff001feff4 = t889;
    *(uint8_t*)0x7fff001feff3 = t890;
    *(uint8_t*)0x7fff001feff2 = t891;
    *(uint8_t*)0x7fff001feff1 = t892;
    *(uint64_t*)0x7fff001feff0 = v11589;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t893;
    *(uint8_t*)0x7fff001fefee = t894;
    *(uint8_t*)0x7fff001fefed = t895;
    *(uint8_t*)0x7fff001fefec = t896;
    *(uint8_t*)0x7fff001fefeb = t897;
    *(uint8_t*)0x7fff001fefea = t898;
    *(uint8_t*)0x7fff001fefe9 = t899;
    *(uint64_t*)0x7fff001fefe8 = v11581;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t900;
    *(uint8_t*)0x7fff001fefe6 = t901;
    *(uint8_t*)0x7fff001fefe5 = t902;
    *(uint8_t*)0x7fff001fefe4 = t903;
    *(uint8_t*)0x7fff001fefe3 = t904;
    *(uint8_t*)0x7fff001fefe2 = t905;
    *(uint8_t*)0x7fff001fefe1 = t906;
    *(uint64_t*)0x7fff001fefe0 = v11583;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t907;
    *(uint8_t*)0x7fff001fefde = t908;
    *(uint8_t*)0x7fff001fefdd = t909;
    *(uint8_t*)0x7fff001fefdc = t910;
    *(uint8_t*)0x7fff001fefdb = t911;
    *(uint8_t*)0x7fff001fefda = t912;
    *(uint8_t*)0x7fff001fefd9 = t913;
    *(uint64_t*)0x7fff001fefd8 = v11593;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t914;
    *(uint8_t*)0x7fff001fefd6 = t915;
    *(uint8_t*)0x7fff001fefd5 = t916;
    *(uint8_t*)0x7fff001fefd4 = t917;
    *(uint8_t*)0x7fff001fefd3 = t918;
    *(uint8_t*)0x7fff001fefd2 = t919;
    *(uint8_t*)0x7fff001fefd1 = t920;
    *(uint64_t*)0x7fff001fefd0 = v11591;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t921;
    *(uint8_t*)0x7fff001fef96 = t922;
    *(uint8_t*)0x7fff001fef95 = t923;
    *(uint8_t*)0x7fff001fef94 = t924;
    *(uint8_t*)0x7fff001fef93 = t925;
    *(uint8_t*)0x7fff001fef92 = t926;
    *(uint8_t*)0x7fff001fef91 = t927;
    *(uint64_t*)0x7fff001fef90 = v11579;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v11663;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v11687;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v11650;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v11717;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v11741;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v11739;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v11741;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v11798;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v11837;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v11864;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t928;
    *(uint8_t*)0x7fff001fedd6 = t929;
    *(uint8_t*)0x7fff001fedd5 = t930;
    *(uint8_t*)0x7fff001fedd4 = t931;
    *(uint8_t*)0x7fff001fedd3 = t932;
    *(uint8_t*)0x7fff001fedd2 = t933;
    *(uint8_t*)0x7fff001fedd1 = t934;
    *(uint64_t*)0x7fff001fedd0 = v11843;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v11845;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t935;
    *(uint8_t*)0x7fff001fee9e = t936;
    *(uint8_t*)0x7fff001fee9d = t937;
    *(uint8_t*)0x7fff001fee9c = t938;
    *(uint8_t*)0x7fff001fee9b = t939;
    *(uint8_t*)0x7fff001fee9a = t940;
    *(uint8_t*)0x7fff001fee99 = t941;
    *(uint64_t*)0x7fff001fee98 = v11849;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t942;
    *(uint8_t*)0x7fff001feebe = t943;
    *(uint8_t*)0x7fff001feebd = t944;
    *(uint8_t*)0x7fff001feebc = t945;
    *(uint8_t*)0x7fff001feebb = t946;
    *(uint8_t*)0x7fff001feeba = t947;
    *(uint8_t*)0x7fff001feeb9 = t948;
    *(uint64_t*)0x7fff001feeb8 = v11932;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t949;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v11973;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v11979;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed8f = t950;
    *(uint8_t*)0x7fff001fed8e = t951;
    *(uint8_t*)0x7fff001fed8d = t952;
    *(uint8_t*)0x7fff001fed8c = t953;
    *(uint8_t*)0x7fff001fed8b = t954;
    *(uint8_t*)0x7fff001fed8a = t955;
    *(uint8_t*)0x7fff001fed89 = t956;
    *(uint64_t*)0x7fff001fed88 = v11983;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t957;
    *(uint8_t*)0x7fff001fed96 = t958;
    *(uint8_t*)0x7fff001fed95 = t959;
    *(uint8_t*)0x7fff001fed94 = t960;
    *(uint8_t*)0x7fff001fed93 = t961;
    *(uint8_t*)0x7fff001fed92 = t962;
    *(uint8_t*)0x7fff001fed91 = t963;
    *(uint64_t*)0x7fff001fed90 = v11985;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t964;
    *(uint8_t*)0x7fff001fedce = t965;
    *(uint8_t*)0x7fff001fedcd = t966;
    *(uint8_t*)0x7fff001fedcc = t967;
    *(uint8_t*)0x7fff001fedcb = t968;
    *(uint8_t*)0x7fff001fedca = t969;
    *(uint8_t*)0x7fff001fedc9 = t970;
    *(uint64_t*)0x7fff001fedc8 = v11993;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v12005;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v12260;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v12274;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v12308;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v12321;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t971;
    *(uint8_t*)0x7fff001fed2e = t972;
    *(uint8_t*)0x7fff001fed2d = t973;
    *(uint8_t*)0x7fff001fed2c = t974;
    *(uint8_t*)0x7fff001fed2b = t975;
    *(uint8_t*)0x7fff001fed2a = t976;
    *(uint8_t*)0x7fff001fed29 = t977;
    *(uint64_t*)0x7fff001fed28 = v12023;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v12383;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t978;
    *(uint8_t*)0x7fff001fee2e = t979;
    *(uint8_t*)0x7fff001fee2d = t980;
    *(uint8_t*)0x7fff001fee2c = t981;
    *(uint8_t*)0x7fff001fee2b = t982;
    *(uint8_t*)0x7fff001fee2a = t983;
    *(uint8_t*)0x7fff001fee29 = t984;
    *(uint64_t*)0x7fff001fee28 = v12003;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v12399;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t985;
    *(uint8_t*)0x7fff001fee3e = t986;
    *(uint8_t*)0x7fff001fee3d = t987;
    *(uint8_t*)0x7fff001fee3c = t988;
    *(uint8_t*)0x7fff001fee3b = t989;
    *(uint8_t*)0x7fff001fee3a = t990;
    *(uint8_t*)0x7fff001fee39 = t991;
    *(uint64_t*)0x7fff001fee38 = v12007;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t992;
    *(uint8_t*)0x7fff001fee46 = t993;
    *(uint8_t*)0x7fff001fee45 = t994;
    *(uint8_t*)0x7fff001fee44 = t995;
    *(uint8_t*)0x7fff001fee43 = t996;
    *(uint8_t*)0x7fff001fee42 = t997;
    *(uint8_t*)0x7fff001fee41 = t998;
    *(uint64_t*)0x7fff001fee40 = v12009;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v12011;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v12015;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v12017;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t999;
    *(uint8_t*)0x7fff001fee96 = t1000;
    *(uint8_t*)0x7fff001fee95 = t1001;
    *(uint8_t*)0x7fff001fee94 = t1002;
    *(uint8_t*)0x7fff001fee93 = t1003;
    *(uint8_t*)0x7fff001fee92 = t1004;
    *(uint8_t*)0x7fff001fee91 = t1005;
    *(uint64_t*)0x7fff001fee90 = v12396;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v12025;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = v11457;
    *(uint8_t*)0x7fff001feeae = v11458;
    *(uint8_t*)0x7fff001feead = v11459;
    *(uint8_t*)0x7fff001feeac = v11460;
    *(uint8_t*)0x7fff001feeab = v11461;
    *(uint8_t*)0x7fff001feeaa = v11462;
    *(uint8_t*)0x7fff001feea9 = v11463;
    *(uint8_t*)0x7fff001feea7 = v11410;
    *(uint8_t*)0x7fff001feea6 = v11411;
    *(uint8_t*)0x7fff001feea5 = v11412;
    *(uint8_t*)0x7fff001feea4 = v11413;
    *(uint8_t*)0x7fff001feea3 = v11414;
    *(uint8_t*)0x7fff001feea2 = v11415;
    *(uint8_t*)0x7fff001feea1 = v11416;
    *(uint128_t*)0x7fff001feea0 = v12027;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t1006;
    *(uint8_t*)0x7fff001feeb6 = t1007;
    *(uint8_t*)0x7fff001feeb5 = t1008;
    *(uint8_t*)0x7fff001feeb4 = t1009;
    *(uint8_t*)0x7fff001feeb3 = t1010;
    *(uint8_t*)0x7fff001feeb2 = t1011;
    *(uint8_t*)0x7fff001feeb1 = t1012;
    *(uint64_t*)0x7fff001feeb0 = v12030;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v12699;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12721;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0xb;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1013;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v12158;
    *(uint8_t*)0x7fff001fecce = v12159;
    *(uint8_t*)0x7fff001feccd = v12160;
    *(uint8_t*)0x7fff001feccc = v12161;
    *(uint8_t*)0x7fff001feccb = v12162;
    *(uint8_t*)0x7fff001fecca = v12163;
    *(uint8_t*)0x7fff001fecc9 = v12164;
    *(uint8_t*)0x7fff001fecc7 = v12147;
    *(uint8_t*)0x7fff001fecc6 = v12148;
    *(uint8_t*)0x7fff001fecc5 = v12149;
    *(uint8_t*)0x7fff001fecc4 = v12150;
    *(uint8_t*)0x7fff001fecc3 = v12151;
    *(uint8_t*)0x7fff001fecc2 = v12152;
    *(uint8_t*)0x7fff001fecc1 = v12153;
    *(uint128_t*)0x7fff001fecc0 = v12906;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1014;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v12264;
    *(uint8_t*)0x7fff001fed0e = v12265;
    *(uint8_t*)0x7fff001fed0d = v12266;
    *(uint8_t*)0x7fff001fed0c = v12267;
    *(uint8_t*)0x7fff001fed0b = v12268;
    *(uint8_t*)0x7fff001fed0a = v12269;
    *(uint8_t*)0x7fff001fed09 = v12270;
    *(uint8_t*)0x7fff001fed07 = v12226;
    *(uint8_t*)0x7fff001fed06 = v12227;
    *(uint8_t*)0x7fff001fed05 = v12228;
    *(uint8_t*)0x7fff001fed04 = v12229;
    *(uint8_t*)0x7fff001fed03 = v12230;
    *(uint8_t*)0x7fff001fed02 = v12231;
    *(uint8_t*)0x7fff001fed01 = v12232;
    *(uint128_t*)0x7fff001fed00 = v13059;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1015;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v12454;
    *(uint8_t*)0x7fff001fed6e = v12455;
    *(uint8_t*)0x7fff001fed6d = v12456;
    *(uint8_t*)0x7fff001fed6c = v12457;
    *(uint8_t*)0x7fff001fed6b = v12458;
    *(uint8_t*)0x7fff001fed6a = v12459;
    *(uint8_t*)0x7fff001fed69 = v12460;
    *(uint8_t*)0x7fff001fed67 = v12443;
    *(uint8_t*)0x7fff001fed66 = v12444;
    *(uint8_t*)0x7fff001fed65 = v12445;
    *(uint8_t*)0x7fff001fed64 = v12446;
    *(uint8_t*)0x7fff001fed63 = v12447;
    *(uint8_t*)0x7fff001fed62 = v12448;
    *(uint8_t*)0x7fff001fed61 = v12449;
    *(uint128_t*)0x7fff001fed60 = v13288;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1016;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v12476;
    *(uint8_t*)0x7fff001fed7e = v12477;
    *(uint8_t*)0x7fff001fed7d = v12478;
    *(uint8_t*)0x7fff001fed7c = v12479;
    *(uint8_t*)0x7fff001fed7b = v12480;
    *(uint8_t*)0x7fff001fed7a = v12481;
    *(uint8_t*)0x7fff001fed79 = v12482;
    *(uint8_t*)0x7fff001fed77 = v12465;
    *(uint8_t*)0x7fff001fed76 = v12466;
    *(uint8_t*)0x7fff001fed75 = v12467;
    *(uint8_t*)0x7fff001fed74 = v12468;
    *(uint8_t*)0x7fff001fed73 = v12469;
    *(uint8_t*)0x7fff001fed72 = v12470;
    *(uint8_t*)0x7fff001fed71 = v12471;
    *(uint128_t*)0x7fff001fed70 = v13327;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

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
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1017;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v12577;
    *(uint8_t*)0x7fff001fedce = v12578;
    *(uint8_t*)0x7fff001fedcd = v12579;
    *(uint8_t*)0x7fff001fedcc = v12580;
    *(uint8_t*)0x7fff001fedcb = v12581;
    *(uint8_t*)0x7fff001fedca = v12582;
    *(uint8_t*)0x7fff001fedc9 = v12583;
    *(uint8_t*)0x7fff001fedc7 = v12558;
    *(uint8_t*)0x7fff001fedc6 = v12559;
    *(uint8_t*)0x7fff001fedc5 = v12560;
    *(uint8_t*)0x7fff001fedc4 = v12561;
    *(uint8_t*)0x7fff001fedc3 = v12562;
    *(uint8_t*)0x7fff001fedc2 = v12563;
    *(uint8_t*)0x7fff001fedc1 = v12564;
    *(uint128_t*)0x7fff001fedc0 = v13518;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1018;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v12607;
    *(uint8_t*)0x7fff001fedde = v12608;
    *(uint8_t*)0x7fff001feddd = v12609;
    *(uint8_t*)0x7fff001feddc = v12610;
    *(uint8_t*)0x7fff001feddb = v12611;
    *(uint8_t*)0x7fff001fedda = v12612;
    *(uint8_t*)0x7fff001fedd9 = v12613;
    *(uint8_t*)0x7fff001fedd7 = v12588;
    *(uint8_t*)0x7fff001fedd6 = v12589;
    *(uint8_t*)0x7fff001fedd5 = v12590;
    *(uint8_t*)0x7fff001fedd4 = v12591;
    *(uint8_t*)0x7fff001fedd3 = v12592;
    *(uint8_t*)0x7fff001fedd2 = v12593;
    *(uint8_t*)0x7fff001fedd1 = v12594;
    *(uint128_t*)0x7fff001fedd0 = v13557;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1019;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v12618;
    *(uint8_t*)0x7fff001fedee = v12619;
    *(uint8_t*)0x7fff001feded = v12620;
    *(uint8_t*)0x7fff001fedec = v12621;
    *(uint8_t*)0x7fff001fedeb = v12622;
    *(uint8_t*)0x7fff001fedea = v12623;
    *(uint8_t*)0x7fff001fede9 = v12624;
    *(uint8_t*)0x7fff001fede7 = v12599;
    *(uint8_t*)0x7fff001fede6 = v12600;
    *(uint8_t*)0x7fff001fede5 = v12601;
    *(uint8_t*)0x7fff001fede4 = v12602;
    *(uint8_t*)0x7fff001fede3 = v12603;
    *(uint8_t*)0x7fff001fede2 = v12604;
    *(uint8_t*)0x7fff001fede1 = v12605;
    *(uint128_t*)0x7fff001fede0 = v13596;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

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
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v13748;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t1020;
    *(uint8_t*)0x7fff001feefe = t1021;
    *(uint8_t*)0x7fff001feefd = t1022;
    *(uint8_t*)0x7fff001feefc = t1023;
    *(uint8_t*)0x7fff001feefb = t1024;
    *(uint8_t*)0x7fff001feefa = t1025;
    *(uint8_t*)0x7fff001feef9 = t1026;
    *(uint64_t*)0x7fff001feef8 = v13746;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t1027;
    *(uint8_t*)0x7fff001feef6 = t1028;
    *(uint8_t*)0x7fff001feef5 = t1029;
    *(uint8_t*)0x7fff001feef4 = t1030;
    *(uint8_t*)0x7fff001feef3 = t1031;
    *(uint8_t*)0x7fff001feef2 = t1032;
    *(uint8_t*)0x7fff001feef1 = t1033;
    *(uint64_t*)0x7fff001feef0 = v13736;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t1034;
    *(uint8_t*)0x7fff001feeee = t1035;
    *(uint8_t*)0x7fff001feeed = t1036;
    *(uint8_t*)0x7fff001feeec = t1037;
    *(uint8_t*)0x7fff001feeeb = t1038;
    *(uint8_t*)0x7fff001feeea = t1039;
    *(uint8_t*)0x7fff001feee9 = t1040;
    *(uint64_t*)0x7fff001feee8 = v13744;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = t1041;
    *(uint8_t*)0x7fff001feee6 = t1042;
    *(uint8_t*)0x7fff001feee5 = t1043;
    *(uint8_t*)0x7fff001feee4 = t1044;
    *(uint8_t*)0x7fff001feee3 = t1045;
    *(uint8_t*)0x7fff001feee2 = t1046;
    *(uint8_t*)0x7fff001feee1 = t1047;
    *(uint64_t*)0x7fff001feee0 = v13734;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t1048;
    *(uint8_t*)0x7fff001feede = t1049;
    *(uint8_t*)0x7fff001feedd = t1050;
    *(uint8_t*)0x7fff001feedc = t1051;
    *(uint8_t*)0x7fff001feedb = t1052;
    *(uint8_t*)0x7fff001feeda = t1053;
    *(uint8_t*)0x7fff001feed9 = t1054;
    *(uint64_t*)0x7fff001feed8 = v13738;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13752;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t1055;
    *(uint8_t*)0x7fff001feece = t1056;
    *(uint8_t*)0x7fff001feecd = t1057;
    *(uint8_t*)0x7fff001feecc = t1058;
    *(uint8_t*)0x7fff001feecb = t1059;
    *(uint8_t*)0x7fff001feeca = t1060;
    *(uint8_t*)0x7fff001feec9 = t1061;
    *(uint64_t*)0x7fff001feec8 = v13750;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13730;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v13862;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v13893;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t1062;
    *(uint8_t*)0x7fff001fecce = t1063;
    *(uint8_t*)0x7fff001feccd = t1064;
    *(uint8_t*)0x7fff001feccc = t1065;
    *(uint8_t*)0x7fff001feccb = t1066;
    *(uint8_t*)0x7fff001fecca = t1067;
    *(uint8_t*)0x7fff001fecc9 = t1068;
    *(uint64_t*)0x7fff001fecc8 = v13908;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v13937;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t1069;
    *(uint8_t*)0x7fff001fed7e = t1070;
    *(uint8_t*)0x7fff001fed7d = t1071;
    *(uint8_t*)0x7fff001fed7c = t1072;
    *(uint8_t*)0x7fff001fed7b = t1073;
    *(uint8_t*)0x7fff001fed7a = t1074;
    *(uint8_t*)0x7fff001fed79 = t1075;
    *(uint64_t*)0x7fff001fed78 = v13974;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v13992;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t1076;
    *(uint8_t*)0x7fff001fedce = t1077;
    *(uint8_t*)0x7fff001fedcd = t1078;
    *(uint8_t*)0x7fff001fedcc = t1079;
    *(uint8_t*)0x7fff001fedcb = t1080;
    *(uint8_t*)0x7fff001fedca = t1081;
    *(uint8_t*)0x7fff001fedc9 = t1082;
    *(uint64_t*)0x7fff001fedc8 = v14013;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v14049;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t1083;
    *(uint8_t*)0x7fff001fec86 = t1084;
    *(uint8_t*)0x7fff001fec85 = t1085;
    *(uint8_t*)0x7fff001fec84 = t1086;
    *(uint8_t*)0x7fff001fec83 = t1087;
    *(uint8_t*)0x7fff001fec82 = t1088;
    *(uint8_t*)0x7fff001fec81 = t1089;
    *(uint64_t*)0x7fff001fec80 = v14047;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v14045;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t1090;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v14127;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14159;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t1091;
    *(uint8_t*)0x7fff001fee26 = t1092;
    *(uint8_t*)0x7fff001fee25 = t1093;
    *(uint8_t*)0x7fff001fee24 = t1094;
    *(uint8_t*)0x7fff001fee23 = t1095;
    *(uint8_t*)0x7fff001fee22 = t1096;
    *(uint8_t*)0x7fff001fee21 = t1097;
    *(uint64_t*)0x7fff001fee20 = v14157;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1098;
    *(uint8_t*)0x107df725c1f9f68a = t1098;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1099;
    *(uint8_t*)0x107df725c1f9f68a = t1099;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1100;
    *(uint8_t*)0x107df725c1f9f68a = t1100;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1101;
    *(uint8_t*)0x107df725c1f9f68a = t1101;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1102;
    *(uint8_t*)0x107df725c1f9f68a = t1102;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1103;
    *(uint8_t*)0x107df725c1f9f68a = t1103;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1104;
    *(uint8_t*)0x107df725c1f9f68a = t1104;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1105;
    *(uint8_t*)0x107df725c1f9f68a = t1105;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1106;
    *(uint8_t*)0x107df725c1f9f68a = t1106;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1107;
    *(uint8_t*)0x107df725c1f9f68a = t1107;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1108;
    *(uint8_t*)0x107df725c1f9f68a = t1108;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1109;
    *(uint8_t*)0x107df725c1f9f68a = t1109;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1110;
    *(uint8_t*)0x107df725c1f9f68a = t1110;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1111;
    *(uint8_t*)0x107df725c1f9f68a = t1111;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1112;
    *(uint8_t*)0x107df725c1f9f68a = t1112;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1113;
    *(uint8_t*)0x107df725c1f9f68a = t1113;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1114;
    *(uint8_t*)0x107df725c1f9f68a = t1114;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1115;
    *(uint8_t*)0x107df725c1f9f68a = t1115;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1116;
    *(uint8_t*)0x107df725c1f9f68a = t1116;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1117;
    *(uint8_t*)0x107df725c1f9f68a = t1117;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1118;
    *(uint8_t*)0x107df725c1f9f68a = t1118;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1119;
    *(uint8_t*)0x107df725c1f9f68a = t1119;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1120;
    *(uint8_t*)0x107df725c1f9f68a = t1120;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1121;
    *(uint8_t*)0x107df725c1f9f68a = t1121;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1122;
    *(uint8_t*)0x107df725c1f9f68a = t1122;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1123;
    *(uint8_t*)0x107df725c1f9f68a = t1123;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1124;
    *(uint8_t*)0x107df725c1f9f68a = t1124;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1125;
    *(uint8_t*)0x107df725c1f9f68a = t1125;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1126;
    *(uint8_t*)0x107df725c1f9f68a = t1126;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1127;
    *(uint8_t*)0x107df725c1f9f68a = t1127;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1128;
    *(uint8_t*)0x107df725c1f9f68a = t1128;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1129;
    *(uint8_t*)0x107df725c1f9f68a = t1129;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1130;
    *(uint8_t*)0x107df725c1f9f68a = t1130;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1131;
    *(uint8_t*)0x107df725c1f9f68a = t1131;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1132;
    *(uint8_t*)0x107df725c1f9f68a = t1132;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1133;
    *(uint8_t*)0x107df725c1f9f68a = t1133;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1134;
    *(uint8_t*)0x107df725c1f9f68a = t1134;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1135;
    *(uint8_t*)0x107df725c1f9f68a = t1135;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1136;
    *(uint8_t*)0x107df725c1f9f68a = t1136;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1137;
    *(uint8_t*)0x107df725c1f9f68a = t1137;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t1138;
    *(uint8_t*)0x107df725c1f9f68a = t1138;
```
