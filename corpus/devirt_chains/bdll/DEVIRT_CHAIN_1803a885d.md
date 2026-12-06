# Devirtualized pseudocode — chain bdll_1803a885d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a885d` |
| seed | `0xd3b63b065ecbc91b` |
| insns_emulated | `3757` |
| expected_insns | `1355` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd4be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1319 |
| raw mem_writes | 6091 |
| stmts after lifting | 2914 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 861 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd4c0
```

## CSE common sub-expressions

```
    t1 = (v2943 * v2930)
    t2 = extract<127:64>((zext<?>(v2943) * 0x9316fe2f799acd3b))
    t3 = (v2928 * v2861)
    t4 = (v2946 + v2950)
    t5 = (v2930 * v2792)
    t6 = (v2962 + v2954)
    t7 = (v2966 + zext<?>(v2976))
    t8 = (v3012 * v2792)
    t9 = (v3018 * v3031)
   t10 = extract<127:64>((zext<?>(v3018) * 0x904cdcb9b1e2f3e1))
   t11 = (v3034 + v3014)
   t12 = (v3038 + zext<?>(v3050))
   t13 = (v3088 ^ v3086)
   t14 = (v3092 * v3086)
   t15 = (v3103 >> 0x3c)
   t16 = (v3112 >> 0x20)
   t17 = (v3114 >> (zext<64>(extract<7:0>(v3105)) & 0x3f))
   t18 = (v3121 ^ v3099)
   t19 = (v3137 ^ v3135)
   t20 = (v3139 * v3135)
   t21 = (v3150 >> 0x3c)
   t22 = (v3159 >> 0x20)
   t23 = (v3161 >> (zext<64>(extract<7:0>(v3152)) & 0x3f))
   t24 = (v3128 * v3086)
   t25 = (v3168 ^ v3146)
   t26 = (v3179 * v3135)
   t27 = (v3192 ^ v3190)
   t28 = (v3194 * v3190)
   t29 = (v3205 >> 0x3c)
   t30 = (v3214 >> 0x20)
   t31 = (v3216 >> (zext<64>(extract<7:0>(v3207)) & 0x3f))
   t32 = (v3223 ^ v3201)
   t33 = (v3230 * v3190)
   t34 = (v3186 ^ v3175)
   t35 = (v3259 + v3241)
   t36 = (v3237 ^ v3175)
   t37 = concat(extract<63:8>(v2055), ((v3284 == 1) ? 0x1 : 0x0))
   t38 = (v3307 ^ v3292)
   t39 = (v3309 * v3292)
   t40 = (v3320 >> 0x3c)
   t41 = (v3329 >> 0x20)
   t42 = (v3331 >> (zext<64>(extract<7:0>(v3322)) & 0x3f))
   t43 = (v3338 ^ v3316)
   t44 = (v3345 * v3292)
   t45 = (v3352 ^ v3175)
   t46 = concat(0x0, ((v3378 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3382)
   t48 = (v3394 ^ v3392)
   t49 = (v3396 * v3392)
   t50 = (v3407 >> 0x3c)
   t51 = (v3416 >> 0x20)
   t52 = (v3418 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t53 = (v3425 ^ v3403)
   t54 = (v3432 * v3392)
   t55 = (v3439 ^ v3175)
   t56 = concat(extract<63:8>(v3450), (((v3378 == 1) ? 0x1 : 0x0) & ((v3284 == 1) ? 0x1 : 0x0)))
   t57 = concat(0x0, ((v3474 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3536)
   t59 = zext<?>(v3651)
   t60 = zext<?>(v3654)
   t61 = (v3261 * v3655)
   t62 = (v3724 - v3673)
   t63 = (v4009 - v4016)
   t64 = (v4043 + v4024)
   t65 = (v4202 - v4119)
   t66 = (v4502 - v4119)
   t67 = (v4533 + v4525)
   t68 = (v4825 - v4817)
   t69 = (v4983 - v4119)
   t70 = (v5022 + v5014)
   t71 = (v4817 + v3476)
   t72 = (v5059 + v5051)
   t73 = (v5098 * v5094)
   t74 = extract<127:64>((zext<?>(v5098) * 0x6ce901d0866532c5))
   t75 = (v5107 * v5096)
   t76 = (v5101 + v5109)
   t77 = (v5094 * v5121)
   t78 = (v5123 + v5113)
   t79 = zext<?>(v5171)
   t80 = concat(extract<63:8>(v5172), (((v3474 == 1) ? 0x1 : 0x0) & ((v3284 == 1) ? 0x1 : 0x0)))
   t81 = zext<?>(v5182)
   t82 = zext<?>(v5185)
   t83 = zext<?>(v5188)
   t84 = (v5278 * v2974)
   t85 = extract<127:64>((zext<?>(v5278) * zext<?>(v2974)))
   t86 = (v5285 * v5271)
   t87 = (v5281 + v5287)
   t88 = (v5280 + v5105)
   t89 = ((v5291 + v5127) + zext<?>(v5301))
   t90 = (v5455 - v5354)
   t91 = (v5465 + v5457)
   t92 = (v5481 + v5475)
   t93 = (v5547 * v5540)
   t94 = (v5553 + v5549)
   t95 = (v5555 * v5563)
   t96 = (v5580 * v5121)
   t97 = (v5582 + v2861)
   t98 = (v5586 * v5540)
   t99 = (v5598 * v5121)
  t100 = (v5594 + v5600)
  t101 = (v5735 * v5604)
  t102 = (v5604 * v5741)
  t103 = extract<127:64>((zext<?>(v5604) * 0x6fb323464e1d0c1f))
  t104 = (v5750 + v5737)
  t105 = (v5760 * v5271)
  t106 = (v5766 * v3048)
  t107 = extract<127:64>((zext<?>(v5766) * zext<?>(v3048)))
  t108 = (v5769 + v5762)
  t109 = (v5768 + v5748)
  t110 = ((v5773 + v5752) + zext<?>(v5783))
  t111 = (v5823 + v3241)
  t112 = (v5841 & v5839)
  t113 = (0xc + v5563)
  t114 = (v5850 & v5839)
  t115 = (v5831 * v5859)
  t116 = (v5563 >> 0x24)
  t117 = zext<?>(v5880)
  t118 = (v5881 << 0x24)
  t119 = (v5889 | v5852)
  t120 = (v5896 - v5861)
  t121 = (v5911 + v5903)
  t122 = (v5943 * v5859)
  t123 = (v5945 + v5927)
  t124 = (v5821 - v5861)
  t125 = (v5989 + v5981)
  t126 = (v6007 + v5999)
  t127 = (v6095 * v5859)
  t128 = (v6101 + v6097)
  t129 = (v6123 + v6115)
  t130 = (v6145 + v6137)
  t131 = (v6167 + v6159)
  t132 = (v6189 + v6181)
  t133 = (v6211 + v6203)
  t134 = (v6273 + v6265)
  t135 = (v6275 + v5073)
  t136 = zext<?>(v6435)
  t137 = zext<?>(v6438)
  t138 = zext<?>(v6448)
  t139 = (v6326 - v6467)
  t140 = (v6482 * v6449)
  t141 = (v6490 + v6316)
  t142 = (v6515 + 0xfffffffffffffef8)
  t143 = (v6517 - v6494)
  t144 = (v6533 + v6525)
  t145 = (v6555 * v6469)
  t146 = (v6563 ^ v6561)
  t147 = (v6567 * v6561)
  t148 = (v6578 >> 0x3c)
  t149 = (v6587 >> 0x20)
  t150 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
  t151 = (v6605 ^ v6603)
  t152 = (v6607 * v6603)
  t153 = (v6618 >> 0x3c)
  t154 = (v6627 >> 0x20)
  t155 = (v6629 >> (zext<64>(extract<7:0>(v6620)) & 0x3f))
  t156 = (v6596 ^ v6574)
  t157 = (v6643 * v6561)
  t158 = (v6636 ^ v6614)
  t159 = (v6654 * v6603)
  t160 = (v6661 ^ v6650)
  t161 = (v6672 ^ v6665)
  t162 = concat(extract<63:8>(v6614), ((v6679 == 0) ? 0x1 : 0x0))
  t163 = (v6707 ^ v6694)
  t164 = (v6709 * v6694)
  t165 = (v6720 >> 0x3c)
  t166 = (v6729 >> 0x20)
  t167 = (v6731 >> (zext<64>(extract<7:0>(v6722)) & 0x3f))
  t168 = (v6738 ^ v6716)
  t169 = (v6745 * v6694)
  t170 = (v6752 ^ v6650)
  t171 = (v6774 ^ v6756)
  t172 = concat(0x6471c9b73154a7, ((v6781 == 0) ? 0x1 : 0x0))
  t173 = (v6798 ^ v6796)
  t174 = (v6800 * v6796)
  t175 = (v6811 >> 0x3c)
  t176 = (v6820 >> 0x20)
  t177 = (v6822 >> (zext<64>(extract<7:0>(v6813)) & 0x3f))
  t178 = (v6829 ^ v6807)
  t179 = (v6836 * v6796)
  t180 = (v6843 ^ v6650)
  t181 = concat(0x0, ((v6869 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v6807), ((v6869 == 0) ? 0x1 : 0x0))
  t183 = (v6890 ^ v6888)
  t184 = (v6892 * v6888)
  t185 = (v6903 >> 0x3c)
  t186 = (v6912 >> 0x20)
  t187 = (v6914 >> (zext<64>(extract<7:0>(v6905)) & 0x3f))
  t188 = (v6921 ^ v6899)
  t189 = (v6928 * v6888)
  t190 = (v6941 ^ v6939)
  t191 = (v6943 * v6939)
  t192 = (v6954 >> 0x3c)
  t193 = (v6963 >> 0x20)
  t194 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t195 = (v6972 ^ v6950)
  t196 = (v6979 * v6939)
  t197 = (v6935 ^ v6986)
  t198 = (v6997 ^ v6990)
  t199 = (v7008 ^ v7006)
  t200 = (v7021 * v7006)
  t201 = (v7032 >> 0x3c)
  t202 = (v7041 >> 0x20)
  t203 = (v7043 >> (zext<64>(extract<7:0>(v7034)) & 0x3f))
  t204 = (v7050 ^ v7028)
  t205 = (v7057 * v7006)
  t206 = (v7064 ^ v6986)
  t207 = (v6886 ^ v7075)
  t208 = (v7077 * v7075)
  t209 = (v7088 >> 0x3c)
  t210 = (v7097 >> 0x20)
  t211 = (v7099 >> (zext<64>(extract<7:0>(v7090)) & 0x3f))
  t212 = (v7113 ^ v7068)
  t213 = (v7115 | v6999)
  t214 = (v7106 ^ v7084)
  t215 = (v7129 * v7075)
  t216 = (v7136 ^ v6986)
  t217 = (v7147 ^ v7140)
  t218 = concat(extract<63:8>(v6439), 0x0)
  t219 = (v7149 | v7122)
  t220 = concat(0x0, ((v7186 == 1) ? 0x1 : 0x0))
  t221 = concat(extract<63:8>(v6807), (((v6869 == 0) ? 0x1 : 0x0) | ((v6781 == 0) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v6807), ((((v6869 == 0) ? 0x1 : 0x0) | ((v6781 == 0) ? 0x1 : 0x0)) | ((v6679 == 0) ? 0x1 : 0x0)))
  t223 = concat(0xe71aa5, (0x86 & ((((v6869 == 0) ? 0x1 : 0x0) | ((v6781 == 0) ? 0x1 : 0x0)) | ((v6679 == 0) ? 0x1 : 0x0))))
  t224 = zext<?>(v7297)
  t225 = (v7309 * v7302)
  t226 = (v7317 * v7315)
  t227 = extract<127:64>((zext<?>(v7317) * 0xf7600fa7887e83f4))
  t228 = (v7326 + v7311)
  t229 = (v7336 * v7302)
  t230 = (v7344 * v7342)
  t231 = extract<127:64>((zext<?>(v7344) * 0xf441c3de7a909022))
  t232 = (v7347 + v7338)
  t233 = (v7346 + v7359)
  t234 = ((v7380 + v7351) + zext<?>(v7363))
  t235 = (v7401 + v7324)
  t236 = ((v7422 + v7328) + zext<?>(v7405))
  t237 = (v7490 * v7483)
  t238 = (v7496 + v7492)
  t239 = (v7498 * v5606)
  t240 = (v7614 * v7403)
  t241 = (v7616 * v7361)
  t242 = (v8030 * v6449)
  t243 = (v8072 - v8042)
  t244 = (v8086 | v6674)
  t245 = concat(0x0, ((v8093 == 1) ? 0x1 : 0x0))
  t246 = (v8097 * v6326)
  t247 = (v8099 * v7483)
  t248 = concat(0x0, (0x1 & ((v8093 == 1) ? 0x1 : 0x0)))
  t249 = (v8103 + v8114)
  t250 = (v8114 ^ v8135)
  t251 = (v8137 * v8135)
  t252 = (v8148 >> 0x3c)
  t253 = (v8157 >> 0x20)
  t254 = (v8159 >> (zext<64>(extract<7:0>(v8150)) & 0x3f))
  t255 = zext<?>(v8174)
  t256 = zext<?>(v8179)
  t257 = (v8166 ^ v8144)
  t258 = (v8187 * v8135)
  t259 = (v8194 ^ v6650)
  t260 = (v8198 - v8042)
  t261 = (v8205 - v8082)
  t262 = (v8221 + v8213)
  t263 = (v8223 * v8180)
  t264 = (v8082 + v8231)
  t265 = (v8042 + v8235)
  t266 = (v8239 - v8237)
  t267 = (v8263 ^ v8261)
  t268 = (v8265 * v8261)
  t269 = (v8276 >> 0x3c)
  t270 = (v8285 >> 0x20)
  t271 = (v8287 >> (zext<64>(extract<7:0>(v8278)) & 0x3f))
  t272 = (v8301 - v8253)
  t273 = (v8294 ^ v8272)
  t274 = (v8311 * v8261)
  t275 = (v8318 ^ v6986)
  t276 = (v8329 + v8331)
  t277 = (v8333 + v8322)
  t278 = (v8322 - v8042)
  t279 = (v8360 - v8082)
  t280 = (v8368 - v8231)
  t281 = (v8404 + v8396)
  t282 = (v8042 + v8331)
  t283 = (v8414 + v8235)
  t284 = (v8446 + v8438)
  t285 = (v8483 * v8485)
  t286 = extract<127:64>((zext<?>(v8483) * zext<?>(v8485)))
  t287 = (v8492 * v8485)
  t288 = (v8488 + v8494)
  t289 = (v8498 + v7894)
  t290 = (v8551 | v8553)
  t291 = (v8562 | v8180)
  t292 = (v8617 * v8549)
  t293 = -(v8625)
  t294 = (v8637 + v8629)
  t295 = (v8629 - v8649)
  t296 = (v8672 + v8664)
  t297 = (v8674 * v8180)
  t298 = (v8697 | v8647)
  t299 = (v8706 - v8708)
  t300 = (v8718 * v8710)
  t301 = -(v8708)
  t302 = (v8742 - v8720)
  t303 = (v8750 * v8699)
  t304 = (v8758 + v8720)
  t305 = (v8708 + v8773)
  t306 = (v8710 - v8773)
  t307 = -(v8773)
  t308 = (v8884 - v8891)
  t309 = (v8901 + v8893)
  t310 = (v8903 * v8608)
  t311 = (v8891 + v8911)
  t312 = (v8917 - v8924)
  t313 = (v8940 + v8932)
  t314 = (v8942 * v8699)
  t315 = (v8911 + v8959)
  t316 = -(v8963)
  t317 = (v8952 - v8924)
  t318 = (v8985 - v8959)
  t319 = (v9009 + v9001)
  t320 = (v8959 + v8924)
  t321 = (v9090 * v8576)
  t322 = (v9096 + v9092)
  t323 = (v9098 * v7575)
  t324 = (v9295 * v9297)
  t325 = (v9303 * v9297)
  t326 = extract<127:64>((zext<?>(v9303) * zext<?>(v9297)))
  t327 = (v9306 + v9299)
  t328 = (v9310 + v7909)
  t329 = (v9348 - v9350)
  t330 = (v9360 + v9352)
  t331 = (v9398 + v9390)
  t332 = (v8664 - v9454)
  t333 = (v9464 + v9456)
  t334 = (v9486 + v9478)
  t335 = (v9508 + v9500)
  t336 = (v8625 + v9446)
  t337 = (v9522 + v8649)
  t338 = (v9530 + v9454)
  t339 = (v9570 + v9562)
  t340 = (v9572 + v8462)
  t341 = zext<?>(v9628)
  t342 = zext<?>(v9675)
  t343 = (v9782 * v9780)
  t344 = (v9788 >> 0x20)
  t345 = (v9797 >> 0x3c)
  t346 = (v9790 >> (zext<64>(extract<7:0>(v9799)) & 0x3f))
  t347 = (v9806 ^ v9784)
  t348 = (v9813 * v9780)
  t349 = (v9820 ^ v9778)
  t350 = (v9831 * v9824)
  t351 = -(v9833)
  t352 = (v9849 * v9824)
  t353 = -(v9851)
  t354 = (v9867 * v9824)
  t355 = -(v9869)
  t356 = (v9885 * v9824)
  t357 = -(v9887)
  t358 = (v9903 * v9824)
  t359 = (v9909 ^ v9778)
  t360 = (v9911 ^ v9905)
  t361 = (v9925 * v9824)
  t362 = (v9931 - v9927)
  t363 = extract<63:56>(v2059)
  t364 = extract<55:48>(v2059)
  t365 = extract<47:40>(v2059)
  t366 = extract<39:32>(v2059)
  t367 = extract<31:24>(v2059)
  t368 = extract<23:16>(v2059)
  t369 = extract<15:8>(v2059)
  t370 = extract<63:56>(v2050)
  t371 = extract<55:48>(v2050)
  t372 = extract<47:40>(v2050)
  t373 = extract<39:32>(v2050)
  t374 = extract<31:24>(v2050)
  t375 = extract<23:16>(v2050)
  t376 = extract<15:8>(v2050)
  t377 = extract<63:56>(v2056)
  t378 = extract<55:48>(v2056)
  t379 = extract<47:40>(v2056)
  t380 = extract<39:32>(v2056)
  t381 = extract<31:24>(v2056)
  t382 = extract<23:16>(v2056)
  t383 = extract<15:8>(v2056)
  t384 = extract<63:56>(v2048)
  t385 = extract<55:48>(v2048)
  t386 = extract<47:40>(v2048)
  t387 = extract<39:32>(v2048)
  t388 = extract<31:24>(v2048)
  t389 = extract<23:16>(v2048)
  t390 = extract<15:8>(v2048)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2055)
  t399 = extract<55:48>(v2055)
  t400 = extract<47:40>(v2055)
  t401 = extract<39:32>(v2055)
  t402 = extract<31:24>(v2055)
  t403 = extract<23:16>(v2055)
  t404 = extract<15:8>(v2055)
  t405 = extract<63:56>(v2054)
  t406 = extract<55:48>(v2054)
  t407 = extract<47:40>(v2054)
  t408 = extract<39:32>(v2054)
  t409 = extract<31:24>(v2054)
  t410 = extract<23:16>(v2054)
  t411 = extract<15:8>(v2054)
  t412 = extract<63:56>(v2051)
  t413 = extract<55:48>(v2051)
  t414 = extract<47:40>(v2051)
  t415 = extract<39:32>(v2051)
  t416 = extract<31:24>(v2051)
  t417 = extract<23:16>(v2051)
  t418 = extract<15:8>(v2051)
  t419 = extract<63:56>(v2247)
  t420 = extract<55:48>(v2247)
  t421 = extract<47:40>(v2247)
  t422 = extract<39:32>(v2247)
  t423 = extract<31:24>(v2247)
  t424 = extract<23:16>(v2247)
  t425 = extract<15:8>(v2247)
  t426 = extract<63:56>(v2058)
  t427 = extract<55:48>(v2058)
  t428 = extract<47:40>(v2058)
  t429 = extract<39:32>(v2058)
  t430 = extract<31:24>(v2058)
  t431 = extract<23:16>(v2058)
  t432 = extract<15:8>(v2058)
  t433 = extract<63:56>(v2053)
  t434 = extract<55:48>(v2053)
  t435 = extract<47:40>(v2053)
  t436 = extract<39:32>(v2053)
  t437 = extract<31:24>(v2053)
  t438 = extract<23:16>(v2053)
  t439 = extract<15:8>(v2053)
  t440 = extract<63:56>(v2057)
  t441 = extract<55:48>(v2057)
  t442 = extract<47:40>(v2057)
  t443 = extract<39:32>(v2057)
  t444 = extract<31:24>(v2057)
  t445 = extract<23:16>(v2057)
  t446 = extract<15:8>(v2057)
  t447 = extract<63:56>(v2861)
  t448 = extract<55:48>(v2861)
  t449 = extract<47:40>(v2861)
  t450 = extract<39:32>(v2861)
  t451 = extract<31:24>(v2861)
  t452 = extract<23:16>(v2861)
  t453 = extract<15:8>(v2861)
  t454 = extract<63:56>(v2974)
  t455 = extract<55:48>(v2974)
  t456 = extract<47:40>(v2974)
  t457 = extract<39:32>(v2974)
  t458 = extract<31:24>(v2974)
  t459 = extract<23:16>(v2974)
  t460 = extract<15:8>(v2974)
  t461 = extract<63:56>(v2993)
  t462 = extract<55:48>(v2993)
  t463 = extract<47:40>(v2993)
  t464 = extract<39:32>(v2993)
  t465 = extract<31:24>(v2993)
  t466 = extract<23:16>(v2993)
  t467 = extract<15:8>(v2993)
  t468 = extract<63:56>(v2792)
  t469 = extract<55:48>(v2792)
  t470 = extract<47:40>(v2792)
  t471 = extract<39:32>(v2792)
  t472 = extract<31:24>(v2792)
  t473 = extract<23:16>(v2792)
  t474 = extract<15:8>(v2792)
  t475 = extract<63:56>(v3048)
  t476 = extract<55:48>(v3048)
  t477 = extract<47:40>(v3048)
  t478 = extract<39:32>(v3048)
  t479 = extract<31:24>(v3048)
  t480 = extract<23:16>(v3048)
  t481 = extract<15:8>(v3048)
  t482 = extract<63:56>(v3067)
  t483 = extract<55:48>(v3067)
  t484 = extract<47:40>(v3067)
  t485 = extract<39:32>(v3067)
  t486 = extract<31:24>(v3067)
  t487 = extract<23:16>(v3067)
  t488 = extract<15:8>(v3067)
  t489 = extract<63:56>(v3241)
  t490 = extract<55:48>(v3241)
  t491 = extract<47:40>(v3241)
  t492 = extract<39:32>(v3241)
  t493 = extract<31:24>(v3241)
  t494 = extract<23:16>(v3241)
  t495 = extract<15:8>(v3241)
  t496 = (v3269 - v3276)
  t497 = ((v3284 == 1) ? 0x1 : 0x0)
  t498 = extract<63:56>(v3090)
  t499 = extract<55:48>(v3090)
  t500 = extract<47:40>(v3090)
  t501 = extract<39:32>(v3090)
  t502 = extract<31:24>(v3090)
  t503 = extract<23:16>(v3090)
  t504 = extract<15:8>(v3090)
  t505 = (v3356 - v3363)
  t506 = extract<31:0>(v3380)
  t507 = ((v3378 == 1) ? 0x1 : 0x0)
  t508 = (v3443 - v3459)
  t509 = extract<63:56>(v3502)
  t510 = extract<55:48>(v3502)
  t511 = extract<47:40>(v3502)
  t512 = extract<39:32>(v3502)
  t513 = extract<31:24>(v3502)
  t514 = extract<23:16>(v3502)
  t515 = extract<15:8>(v3502)
  t516 = extract<63:56>(v3515)
  t517 = extract<55:48>(v3515)
  t518 = extract<47:40>(v3515)
  t519 = extract<39:32>(v3515)
  t520 = extract<31:24>(v3515)
  t521 = extract<23:16>(v3515)
  t522 = extract<15:8>(v3515)
  t523 = extract<31:0>(v3534)
  t524 = (((v3378 == 1) ? 0x1 : 0x0) & ((v3284 == 1) ? 0x1 : 0x0))
  t525 = zext<?>(v3650)
  t526 = (v3651 & v3536)
  t527 = extract<63:56>(v3655)
  t528 = extract<55:48>(v3655)
  t529 = extract<47:40>(v3655)
  t530 = extract<39:32>(v3655)
  t531 = extract<31:24>(v3654)
  t532 = extract<23:16>(v3654)
  t533 = extract<15:8>(v3654)
  t534 = extract<63:56>(v5073)
  t535 = extract<55:48>(v5073)
  t536 = extract<47:40>(v5073)
  t537 = extract<39:32>(v5073)
  t538 = extract<31:24>(v5073)
  t539 = extract<23:16>(v5073)
  t540 = extract<15:8>(v5073)
  t541 = (((v3474 == 1) ? 0x1 : 0x0) & ((v3284 == 1) ? 0x1 : 0x0))
  t542 = zext<?>(v5181)
  t543 = (v5185 & v5182)
  t544 = extract<63:56>(v5081)
  t545 = extract<55:48>(v5081)
  t546 = extract<47:40>(v5081)
  t547 = extract<39:32>(v5081)
  t548 = extract<31:24>(v5081)
  t549 = extract<23:16>(v5081)
  t550 = extract<15:8>(v5081)
  t551 = extract<63:56>(v5299)
  t552 = extract<55:48>(v5299)
  t553 = extract<47:40>(v5299)
  t554 = extract<39:32>(v5299)
  t555 = extract<31:24>(v5299)
  t556 = extract<23:16>(v5299)
  t557 = extract<15:8>(v5299)
  t558 = extract<63:56>(v5307)
  t559 = extract<55:48>(v5307)
  t560 = extract<47:40>(v5307)
  t561 = extract<39:32>(v5307)
  t562 = extract<31:24>(v5307)
  t563 = extract<23:16>(v5307)
  t564 = extract<15:8>(v5307)
  t565 = extract<63:56>(v5436)
  t566 = extract<55:48>(v5436)
  t567 = extract<47:40>(v5436)
  t568 = extract<39:32>(v5436)
  t569 = extract<31:24>(v5436)
  t570 = extract<23:16>(v5436)
  t571 = extract<15:8>(v5436)
  t572 = extract<63:56>(v5489)
  t573 = extract<55:48>(v5489)
  t574 = extract<47:40>(v5489)
  t575 = extract<39:32>(v5489)
  t576 = extract<31:24>(v5489)
  t577 = extract<23:16>(v5489)
  t578 = extract<15:8>(v5489)
  t579 = extract<63:56>(v5565)
  t580 = extract<55:48>(v5565)
  t581 = extract<47:40>(v5565)
  t582 = extract<39:32>(v5565)
  t583 = extract<31:24>(v5565)
  t584 = extract<23:16>(v5565)
  t585 = extract<15:8>(v5565)
  t586 = extract<63:56>(v5606)
  t587 = extract<55:48>(v5606)
  t588 = extract<47:40>(v5606)
  t589 = extract<39:32>(v5606)
  t590 = extract<31:24>(v5606)
  t591 = extract<23:16>(v5606)
  t592 = extract<15:8>(v5606)
  t593 = extract<63:56>(v5781)
  t594 = extract<55:48>(v5781)
  t595 = extract<47:40>(v5781)
  t596 = extract<39:32>(v5781)
  t597 = extract<31:24>(v5781)
  t598 = extract<23:16>(v5781)
  t599 = extract<15:8>(v5781)
  t600 = extract<63:56>(v5789)
  t601 = extract<55:48>(v5789)
  t602 = extract<47:40>(v5789)
  t603 = extract<39:32>(v5789)
  t604 = extract<31:24>(v5789)
  t605 = extract<23:16>(v5789)
  t606 = extract<15:8>(v5789)
  t607 = (v5852 - v5843)
  t608 = (extract<31:0>(v5865) + zext<?>(v5874))
  t609 = extract<63:56>(v6023)
  t610 = extract<55:48>(v6023)
  t611 = extract<47:40>(v6023)
  t612 = extract<39:32>(v6023)
  t613 = extract<31:24>(v6023)
  t614 = extract<23:16>(v6023)
  t615 = extract<15:8>(v6023)
  t616 = extract<63:56>(v6299)
  t617 = extract<55:48>(v6299)
  t618 = extract<47:40>(v6299)
  t619 = extract<39:32>(v6299)
  t620 = extract<31:24>(v6299)
  t621 = extract<23:16>(v6299)
  t622 = extract<15:8>(v6299)
  t623 = extract<63:56>(v6328)
  t624 = extract<55:48>(v6328)
  t625 = extract<47:40>(v6328)
  t626 = extract<39:32>(v6328)
  t627 = extract<31:24>(v6328)
  t628 = extract<23:16>(v6328)
  t629 = extract<15:8>(v6328)
  t630 = extract<31:0>(v6328)
  t631 = (v6435 >> 0x6)
  t632 = (v6438 & 0x1)
  t633 = extract<63:56>(v6449)
  t634 = extract<55:48>(v6449)
  t635 = extract<47:40>(v6449)
  t636 = extract<39:32>(v6449)
  t637 = extract<31:24>(v6448)
  t638 = extract<23:16>(v6448)
  t639 = extract<15:8>(v6448)
  t640 = extract<63:56>(v6326)
  t641 = extract<55:48>(v6326)
  t642 = extract<47:40>(v6326)
  t643 = extract<39:32>(v6326)
  t644 = extract<31:24>(v6326)
  t645 = extract<23:16>(v6326)
  t646 = extract<15:8>(v6326)
  t647 = extract<63:56>(v6674)
  t648 = extract<55:48>(v6674)
  t649 = extract<47:40>(v6674)
  t650 = extract<39:32>(v6674)
  t651 = extract<31:24>(v6674)
  t652 = extract<23:16>(v6674)
  t653 = extract<15:8>(v6674)
  t654 = extract<63:56>(v6565)
  t655 = extract<55:48>(v6565)
  t656 = extract<47:40>(v6565)
  t657 = extract<39:32>(v6565)
  t658 = extract<31:24>(v6565)
  t659 = extract<23:16>(v6565)
  t660 = extract<15:8>(v6565)
  t661 = extract<63:56>(v6650)
  t662 = extract<55:48>(v6650)
  t663 = extract<47:40>(v6650)
  t664 = extract<39:32>(v6650)
  t665 = extract<31:24>(v6650)
  t666 = extract<23:16>(v6650)
  t667 = extract<15:8>(v6650)
  t668 = extract<63:56>(v6776)
  t669 = extract<55:48>(v6776)
  t670 = extract<47:40>(v6776)
  t671 = extract<39:32>(v6776)
  t672 = extract<31:24>(v6776)
  t673 = extract<23:16>(v6776)
  t674 = extract<15:8>(v6776)
  t675 = (v6847 - v6854)
  t676 = extract<63:56>(v6886)
  t677 = extract<55:48>(v6886)
  t678 = extract<47:40>(v6886)
  t679 = extract<39:32>(v6886)
  t680 = extract<31:24>(v6886)
  t681 = extract<23:16>(v6886)
  t682 = extract<15:8>(v6886)
  t683 = (0x86 & ((((v6869 == 0) ? 0x1 : 0x0) | ((v6781 == 0) ? 0x1 : 0x0)) | ((v6679 == 0) ? 0x1 : 0x0)))
  t684 = zext<?>(v7296)
  t685 = extract<63:56>(v7361)
  t686 = extract<55:48>(v7361)
  t687 = extract<47:40>(v7361)
  t688 = extract<39:32>(v7361)
  t689 = extract<31:24>(v7361)
  t690 = extract<23:16>(v7361)
  t691 = extract<15:8>(v7361)
  t692 = extract<63:56>(v7382)
  t693 = extract<55:48>(v7382)
  t694 = extract<47:40>(v7382)
  t695 = extract<39:32>(v7382)
  t696 = extract<31:24>(v7382)
  t697 = extract<23:16>(v7382)
  t698 = extract<15:8>(v7382)
  t699 = extract<63:56>(v7403)
  t700 = extract<55:48>(v7403)
  t701 = extract<47:40>(v7403)
  t702 = extract<39:32>(v7403)
  t703 = extract<31:24>(v7403)
  t704 = extract<23:16>(v7403)
  t705 = extract<15:8>(v7403)
  t706 = extract<63:56>(v7424)
  t707 = extract<55:48>(v7424)
  t708 = extract<47:40>(v7424)
  t709 = extract<39:32>(v7424)
  t710 = extract<31:24>(v7424)
  t711 = extract<23:16>(v7424)
  t712 = extract<15:8>(v7424)
  t713 = extract<63:56>(v7508)
  t714 = extract<55:48>(v7508)
  t715 = extract<47:40>(v7508)
  t716 = extract<39:32>(v7508)
  t717 = extract<31:24>(v7508)
  t718 = extract<23:16>(v7508)
  t719 = extract<15:8>(v7508)
  t720 = extract<63:56>(v7523)
  t721 = extract<55:48>(v7523)
  t722 = extract<47:40>(v7523)
  t723 = extract<39:32>(v7523)
  t724 = extract<31:24>(v7523)
  t725 = extract<23:16>(v7523)
  t726 = extract<15:8>(v7523)
  t727 = extract<63:56>(v7549)
  t728 = extract<55:48>(v7549)
  t729 = extract<47:40>(v7549)
  t730 = extract<39:32>(v7549)
  t731 = extract<31:24>(v7549)
  t732 = extract<23:16>(v7549)
  t733 = extract<15:8>(v7549)
  t734 = extract<63:56>(v7562)
  t735 = extract<55:48>(v7562)
  t736 = extract<47:40>(v7562)
  t737 = extract<39:32>(v7562)
  t738 = extract<31:24>(v7562)
  t739 = extract<23:16>(v7562)
  t740 = extract<15:8>(v7562)
  t741 = extract<63:56>(v7601)
  t742 = extract<55:48>(v7601)
  t743 = extract<47:40>(v7601)
  t744 = extract<39:32>(v7601)
  t745 = extract<31:24>(v7601)
  t746 = extract<23:16>(v7601)
  t747 = extract<15:8>(v7601)
  t748 = extract<63:56>(v7894)
  t749 = extract<55:48>(v7894)
  t750 = extract<47:40>(v7894)
  t751 = extract<39:32>(v7894)
  t752 = extract<31:24>(v7894)
  t753 = extract<23:16>(v7894)
  t754 = extract<15:8>(v7894)
  t755 = extract<63:56>(v7909)
  t756 = extract<55:48>(v7909)
  t757 = extract<47:40>(v7909)
  t758 = extract<39:32>(v7909)
  t759 = extract<31:24>(v7909)
  t760 = extract<23:16>(v7909)
  t761 = extract<15:8>(v7909)
  t762 = extract<63:56>(v8116)
  t763 = extract<55:48>(v8116)
  t764 = extract<47:40>(v8116)
  t765 = extract<39:32>(v8116)
  t766 = extract<31:24>(v8116)
  t767 = extract<23:16>(v8116)
  t768 = extract<15:8>(v8116)
  t769 = (0x1 & ((v8093 == 1) ? 0x1 : 0x0))
  t770 = zext<?>(v8173)
  t771 = (extract<31:0>(v8177) & v8174)
  t772 = extract<63:56>(v8341)
  t773 = extract<55:48>(v8341)
  t774 = extract<47:40>(v8341)
  t775 = extract<39:32>(v8341)
  t776 = extract<31:24>(v8341)
  t777 = extract<23:16>(v8341)
  t778 = extract<15:8>(v8341)
  t779 = extract<63:56>(v8462)
  t780 = extract<55:48>(v8462)
  t781 = extract<47:40>(v8462)
  t782 = extract<39:32>(v8462)
  t783 = extract<31:24>(v8462)
  t784 = extract<23:16>(v8462)
  t785 = extract<15:8>(v8462)
  t786 = extract<63:56>(v8470)
  t787 = extract<55:48>(v8470)
  t788 = extract<47:40>(v8470)
  t789 = extract<39:32>(v8470)
  t790 = extract<31:24>(v8470)
  t791 = extract<23:16>(v8470)
  t792 = extract<15:8>(v8470)
  t793 = extract<63:56>(v8487)
  t794 = extract<55:48>(v8487)
  t795 = extract<47:40>(v8487)
  t796 = extract<39:32>(v8487)
  t797 = extract<31:24>(v8487)
  t798 = extract<23:16>(v8487)
  t799 = extract<15:8>(v8487)
  t800 = extract<63:56>(v8506)
  t801 = extract<55:48>(v8506)
  t802 = extract<47:40>(v8506)
  t803 = extract<39:32>(v8506)
  t804 = extract<31:24>(v8506)
  t805 = extract<23:16>(v8506)
  t806 = extract<15:8>(v8506)
  t807 = extract<63:56>(v8649)
  t808 = extract<55:48>(v8649)
  t809 = extract<47:40>(v8649)
  t810 = extract<39:32>(v8649)
  t811 = extract<31:24>(v8649)
  t812 = extract<23:16>(v8649)
  t813 = extract<15:8>(v8649)
  t814 = extract<63:56>(v8682)
  t815 = extract<55:48>(v8682)
  t816 = extract<47:40>(v8682)
  t817 = extract<39:32>(v8682)
  t818 = extract<31:24>(v8682)
  t819 = extract<23:16>(v8682)
  t820 = extract<15:8>(v8682)
  t821 = extract<63:56>(v8699)
  t822 = extract<55:48>(v8699)
  t823 = extract<47:40>(v8699)
  t824 = extract<39:32>(v8699)
  t825 = extract<31:24>(v8699)
  t826 = extract<23:16>(v8699)
  t827 = extract<15:8>(v8699)
  t828 = extract<63:56>(v8861)
  t829 = extract<55:48>(v8861)
  t830 = extract<47:40>(v8861)
  t831 = extract<39:32>(v8861)
  t832 = extract<31:24>(v8861)
  t833 = extract<23:16>(v8861)
  t834 = extract<15:8>(v8861)
  t835 = extract<63:56>(v9071)
  t836 = extract<55:48>(v9071)
  t837 = extract<47:40>(v9071)
  t838 = extract<39:32>(v9071)
  t839 = extract<31:24>(v9071)
  t840 = extract<23:16>(v9071)
  t841 = extract<15:8>(v9071)
  t842 = extract<63:56>(v9106)
  t843 = extract<55:48>(v9106)
  t844 = extract<47:40>(v9106)
  t845 = extract<39:32>(v9106)
  t846 = extract<31:24>(v9106)
  t847 = extract<23:16>(v9106)
  t848 = extract<15:8>(v9106)
  t849 = extract<63:56>(v9121)
  t850 = extract<55:48>(v9121)
  t851 = extract<47:40>(v9121)
  t852 = extract<39:32>(v9121)
  t853 = extract<31:24>(v9121)
  t854 = extract<23:16>(v9121)
  t855 = extract<15:8>(v9121)
  t856 = extract<63:56>(v9134)
  t857 = extract<55:48>(v9134)
  t858 = extract<47:40>(v9134)
  t859 = extract<39:32>(v9134)
  t860 = extract<31:24>(v9134)
  t861 = extract<23:16>(v9134)
  t862 = extract<15:8>(v9134)
  t863 = extract<63:56>(v9305)
  t864 = extract<55:48>(v9305)
  t865 = extract<47:40>(v9305)
  t866 = extract<39:32>(v9305)
  t867 = extract<31:24>(v9305)
  t868 = extract<23:16>(v9305)
  t869 = extract<15:8>(v9305)
  t870 = extract<63:56>(v9318)
  t871 = extract<55:48>(v9318)
  t872 = extract<47:40>(v9318)
  t873 = extract<39:32>(v9318)
  t874 = extract<31:24>(v9318)
  t875 = extract<23:16>(v9318)
  t876 = extract<15:8>(v9318)
  t877 = extract<63:56>(v9412)
  t878 = extract<55:48>(v9412)
  t879 = extract<47:40>(v9412)
  t880 = extract<39:32>(v9412)
  t881 = extract<31:24>(v9412)
  t882 = extract<23:16>(v9412)
  t883 = extract<15:8>(v9412)
  t884 = extract<63:56>(v9431)
  t885 = extract<55:48>(v9431)
  t886 = extract<47:40>(v9431)
  t887 = extract<39:32>(v9431)
  t888 = extract<31:24>(v9431)
  t889 = extract<23:16>(v9431)
  t890 = extract<15:8>(v9431)
  t891 = concat(v8539, v8540, v8541, v8542, v8543, v8544, v8545, v8546, v8528, v8529, v8530, v8531, v8532, v8533, v8534, v8535)
  t892 = concat(v9338, v9339, v9340, v9341, v9342, v9343, v9344, v9345, v9327, v9328, v9329, v9330, v9331, v9332, v9333, v9334)
  t893 = extract<63:56>(v9639)
  t894 = extract<55:48>(v9639)
  t895 = extract<47:40>(v9639)
  t896 = extract<39:32>(v9639)
  t897 = extract<31:24>(v9639)
  t898 = extract<23:16>(v9639)
  t899 = extract<15:8>(v9639)
  t900 = extract<63:56>(v9643)
  t901 = extract<55:48>(v9643)
  t902 = extract<47:40>(v9643)
  t903 = extract<39:32>(v9643)
  t904 = extract<31:24>(v9643)
  t905 = extract<23:16>(v9643)
  t906 = extract<15:8>(v9643)
  t907 = extract<63:56>(v9653)
  t908 = extract<55:48>(v9653)
  t909 = extract<47:40>(v9653)
  t910 = extract<39:32>(v9653)
  t911 = extract<31:24>(v9653)
  t912 = extract<23:16>(v9653)
  t913 = extract<15:8>(v9653)
  t914 = extract<63:56>(v9659)
  t915 = extract<55:48>(v9659)
  t916 = extract<47:40>(v9659)
  t917 = extract<39:32>(v9659)
  t918 = extract<31:24>(v9659)
  t919 = extract<23:16>(v9659)
  t920 = extract<15:8>(v9659)
  t921 = extract<63:56>(v9616)
  t922 = extract<55:48>(v9616)
  t923 = extract<47:40>(v9616)
  t924 = extract<39:32>(v9616)
  t925 = extract<31:24>(v9616)
  t926 = extract<23:16>(v9616)
  t927 = extract<15:8>(v9616)
  t928 = extract<63:56>(v9651)
  t929 = extract<55:48>(v9651)
  t930 = extract<47:40>(v9651)
  t931 = extract<39:32>(v9651)
  t932 = extract<31:24>(v9651)
  t933 = extract<23:16>(v9651)
  t934 = extract<15:8>(v9651)
  t935 = extract<7:0>(v9927)
  t936 = (0x2 * extract<7:0>(v9927))
  t937 = (0x3 * extract<7:0>(v9927))
  t938 = (0x4 * extract<7:0>(v9927))
  t939 = (0x5 * extract<7:0>(v9927))
  t940 = (0x6 * extract<7:0>(v9927))
  t941 = (0x7 * extract<7:0>(v9927))
  t942 = (0x8 * extract<7:0>(v9927))
  t943 = (0x9 * extract<7:0>(v9927))
  t944 = (0xa * extract<7:0>(v9927))
  t945 = (0xb * extract<7:0>(v9927))
  t946 = (0xc * extract<7:0>(v9927))
  t947 = (0xd * extract<7:0>(v9927))
  t948 = (0xe * extract<7:0>(v9927))
  t949 = (0xf * extract<7:0>(v9927))
  t950 = (0x10 * extract<7:0>(v9927))
  t951 = (0x11 * extract<7:0>(v9927))
  t952 = (0x12 * extract<7:0>(v9927))
  t953 = (0x13 * extract<7:0>(v9927))
  t954 = (0x14 * extract<7:0>(v9927))
  t955 = (0x15 * extract<7:0>(v9927))
  t956 = (0x16 * extract<7:0>(v9927))
  t957 = (0x17 * extract<7:0>(v9927))
  t958 = (0x18 * extract<7:0>(v9927))
  t959 = (0x19 * extract<7:0>(v9927))
  t960 = (0x1a * extract<7:0>(v9927))
  t961 = (0x1b * extract<7:0>(v9927))
  t962 = (0x1c * extract<7:0>(v9927))
  t963 = (0x1d * extract<7:0>(v9927))
  t964 = (0x1e * extract<7:0>(v9927))
  t965 = (0x1f * extract<7:0>(v9927))
  t966 = (0x20 * extract<7:0>(v9927))
  t967 = (0x21 * extract<7:0>(v9927))
  t968 = (0x22 * extract<7:0>(v9927))
  t969 = (0x23 * extract<7:0>(v9927))
  t970 = (0x24 * extract<7:0>(v9927))
  t971 = (0x25 * extract<7:0>(v9927))
  t972 = (0x26 * extract<7:0>(v9927))
  t973 = (0x27 * extract<7:0>(v9927))
  t974 = (0x28 * extract<7:0>(v9927))
  t975 = (0x29 * extract<7:0>(v9927))
  t976 = (0x2a * extract<7:0>(v9927))
  t977 = (0x2b * extract<7:0>(v9927))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f272b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ce2215: mov rbp, rsp
    rbp = v2770;

    // 0x180ce221f: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180ce2227: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180ce2273: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180ce22af: imul rsi, rdx
    rsi = v2825;

    // 0x180ce22ce: mov rax, r9
    rax = v2861;

    // 0x180ce22d1: mul r8
    rax = t1;
    rdx = t2;

    // 0x180ce22d4: imul rcx, r9
    rcx = t3;

    // 0x180ce22d8: add rdx, rcx
    rdx = t4;

    // 0x180ce22db: imul r8, rdi
    r8 = t5;

    // 0x180ce22df: add r8, rdx
    r8 = t6;

    // 0x180ce22e2: add rax, qword ptr [r12 + 0x68]
    rax = v2945;

    // 0x180ce22ee: adc r8, qword ptr [r12 + 0x70]
    r8 = t7;

    // 0x180ce2304: imul rcx, rdi
    rcx = t8;

    // 0x180ce2308: mov rax, rdi
    rax = v2792;

    // 0x180ce231c: mul rdx
    rax = t9;
    rdx = t10;

    // 0x180ce231f: add rdx, rcx
    rdx = t11;

    // 0x180ce2322: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ce232a: add rax, qword ptr [r12 + 0x180]
    rax = v3033;

    // 0x180ce2339: adc rdx, qword ptr [r12 + 0x188]
    rdx = t12;

    // 0x180ce2352: mov rdi, rcx
    rdi = v3046;

    // 0x180ce2355: mov r9, rcx
    r9 = v3046;

    // 0x180ce2358: xor rdi, rax
    rdi = t13;

    // 0x180ce235b: imul rdi, rax
    rdi = t14;

    // 0x180ce235f: mov rcx, rdi
    rcx = v3099;

    // 0x180ce2362: shr rcx, 0x3c
    rcx = t15;

    // 0x180ce2366: mov rdx, rdi
    rdx = v3099;

    // 0x180ce2369: shr rdx, 0x20
    rdx = t16;

    // 0x180ce236d: shr rdx, cl
    rdx = t17;

    // 0x180ce2370: xor rdx, rdi
    rdx = t18;

    // 0x180ce237d: mov r8, r9
    r8 = v3090;

    // 0x180ce2380: xor r8, rdi
    r8 = t19;

    // 0x180ce2383: imul r8, rdi
    r8 = t20;

    // 0x180ce2387: mov rcx, r8
    rcx = v3146;

    // 0x180ce238a: shr rcx, 0x3c
    rcx = t21;

    // 0x180ce238e: mov r10, r8
    r10 = v3146;

    // 0x180ce2391: shr r10, 0x20
    r10 = t22;

    // 0x180ce2395: shr r10, cl
    r10 = t23;

    // 0x180ce2398: imul rdx, rax
    rdx = t24;

    // 0x180ce239c: xor r10, r8
    r10 = t25;

    // 0x180ce239f: imul r10, rdi
    r10 = t26;

    // 0x180ce23ad: mov rdi, r9
    rdi = v3090;

    // 0x180ce23b0: xor rdi, rax
    rdi = t27;

    // 0x180ce23b3: imul rdi, rax
    rdi = t28;

    // 0x180ce23b7: mov rcx, rdi
    rcx = v3201;

    // 0x180ce23ba: shr rcx, 0x3c
    rcx = t29;

    // 0x180ce23be: mov r8, rdi
    r8 = v3201;

    // 0x180ce23c1: shr r8, 0x20
    r8 = t30;

    // 0x180ce23c5: shr r8, cl
    r8 = t31;

    // 0x180ce23c8: xor r8, rdi
    r8 = t32;

    // 0x180ce23cb: imul r8, rax
    r8 = t33;

    // 0x180ce23cf: xor r10, rdx
    r10 = t34;

    // 0x180ce23e3: add r11, r10
    r11 = t35;

    // 0x180ce23e6: xor r8, rdx
    r8 = t36;

    // 0x180ce23f6: sete r15b
    r15 = t37;

    // 0x180ce2408: mov r10, r9
    r10 = v3090;

    // 0x180ce2412: mov r8, r9
    r8 = v3090;

    // 0x180ce2415: xor r8, rdi
    r8 = t38;

    // 0x180ce2418: imul r8, rdi
    r8 = t39;

    // 0x180ce241c: mov rcx, r8
    rcx = v3316;

    // 0x180ce241f: shr rcx, 0x3c
    rcx = t40;

    // 0x180ce2423: mov r9, r8
    r9 = v3316;

    // 0x180ce2426: shr r9, 0x20
    r9 = t41;

    // 0x180ce242a: shr r9, cl
    r9 = t42;

    // 0x180ce242d: xor r9, r8
    r9 = t43;

    // 0x180ce2430: imul r9, rdi
    r9 = t44;

    // 0x180ce2434: xor r9, rdx
    r9 = t45;

    // 0x180ce2446: sete dil
    rdi = t46;

    // 0x180ce244a: mov r13d, edi
    r13 = t47;

    // 0x180ce245a: mov r8, r10
    r8 = v3294;

    // 0x180ce245d: xor r8, rdi
    r8 = t48;

    // 0x180ce2460: imul r8, rdi
    r8 = t49;

    // 0x180ce2464: mov rcx, r8
    rcx = v3403;

    // 0x180ce2467: shr rcx, 0x3c
    rcx = t50;

    // 0x180ce246b: mov r9, r8
    r9 = v3403;

    // 0x180ce246e: shr r9, 0x20
    r9 = t51;

    // 0x180ce2472: shr r9, cl
    r9 = t52;

    // 0x180ce2475: xor r9, r8
    r9 = t53;

    // 0x180ce2478: imul r9, rdi
    r9 = t54;

    // 0x180ce247c: xor r9, rdx
    r9 = t55;

    // 0x180ce247f: mov edx, r13d
    rdx = t47;

    // 0x180ce2482: and dl, r15b
    rdx = t56;

    // 0x180ce2494: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180ce249c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180ce24a8: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180ce24b4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ce24c3: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180ce24d9: sete dil
    rdi = t57;

    // 0x180ce24dd: mov eax, edi
    rax = t58;

    // 0x180ce24ec: mov r8, r9
    r8 = v3532;

    // 0x180ce24ef: xor r8, rdi
    r8 = v3546;

    // 0x180ce24f6: mov rcx, r8
    rcx = v3557;

    // 0x180ce24fd: mov rsi, r8
    rsi = v3557;

    // 0x180ce2518: mov r8, r9
    r8 = v3532;

    // 0x180ce251b: mov r13, r9
    r13 = v3532;

    // 0x180ce251e: xor r8, rdi
    r8 = v3597;

    // 0x180ce2525: mov rcx, r8
    rcx = v3610;

    // 0x180ce252c: mov r9, r8
    r9 = v3610;

    // 0x180ce253d: movzx ecx, dl
    rcx = t59;

    // 0x180ce2540: and ecx, eax
    rcx = t60;

    // 0x180ce2546: imul r11, rcx
    r11 = t61;

    // 0x180ce256f: sub rdx, r11
    rdx = t62;

    // 0x180ce2596: mov r8, r13
    r8 = v3601;

    // 0x180ce2599: xor r8, rdi
    r8 = v3761;

    // 0x180ce25a0: mov rcx, r8
    rcx = v3772;

    // 0x180ce25a7: mov r9, r8
    r9 = v3772;

    // 0x180ce25ae: shr r9, cl
    r9 = v3787;

    // 0x180ce25db: mov r8, r13
    r8 = v3601;

    // 0x180ce25e5: xor r8, rbx
    r8 = v3845;

    // 0x180ce25ec: mov rcx, r8
    rcx = v3867;

    // 0x180ce25f3: mov r9, r8
    r9 = v3867;

    // 0x180ce2631: mov r8, r13
    r8 = v3601;

    // 0x180ce2634: xor r8, rdi
    r8 = v3958;

    // 0x180ce263b: mov rcx, r8
    rcx = v3969;

    // 0x180ce2642: mov r10, r8
    r10 = v3969;

    // 0x180ce2656: add rdx, r11
    rdx = v3673;

    // 0x180ce2659: sub r10, rdx
    r10 = t63;

    // 0x180ce266a: add r12, r10
    r12 = t64;

    // 0x180ce2673: mov r8, rax
    r8 = v4055;

    // 0x180ce2684: mov rdi, r15
    rdi = v3528;

    // 0x180ce2687: xor rdi, rsi
    rdi = v4075;

    // 0x180ce268e: mov rcx, rdi
    rcx = v4086;

    // 0x180ce2695: mov rax, rdi
    rax = v4086;

    // 0x180ce26a3: add r12, rdx
    r12 = v4016;

    // 0x180ce26b7: mov rsi, r15
    rsi = v3528;

    // 0x180ce26ba: xor rsi, rdx
    rsi = v4138;

    // 0x180ce26c1: mov rcx, rsi
    rcx = v4149;

    // 0x180ce26c8: mov rdi, rsi
    rdi = v4149;

    // 0x180ce26cf: shr rdi, cl
    rdi = v4164;

    // 0x180ce26d9: mov r11, r14
    r11 = v2794;

    // 0x180ce26f0: sub rdx, r12
    rdx = t65;

    // 0x180ce26fe: mov r9, rdx
    r9 = v4225;

    // 0x180ce2721: mov rsi, r15
    rsi = v3528;

    // 0x180ce2724: xor rsi, rdx
    rsi = v4254;

    // 0x180ce272b: mov rcx, rsi
    rcx = v4265;

    // 0x180ce2732: mov rdi, rsi
    rdi = v4265;

    // 0x180ce2764: mov rsi, r15
    rsi = v3528;

    // 0x180ce2767: xor rsi, rdx
    rsi = v4331;

    // 0x180ce276e: mov rcx, rsi
    rcx = v4342;

    // 0x180ce2775: mov rdi, rsi
    rdi = v4342;

    // 0x180ce27b3: mov rdi, r15
    rdi = v3528;

    // 0x180ce27b6: xor rdi, rsi
    rdi = v4433;

    // 0x180ce27bd: mov rcx, rdi
    rcx = v4444;

    // 0x180ce27c4: mov r8, rdi
    r8 = v4444;

    // 0x180ce27df: mov rax, r8
    rax = v4484;

    // 0x180ce27e2: sub rax, r12
    rax = t66;

    // 0x180ce27e5: mov r14, r9
    r14 = v4229;

    // 0x180ce27ec: sub rax, r9
    rax = v4504;

    // 0x180ce27f9: add r9, rax
    r9 = t67;

    // 0x180ce2816: mov rdi, r11
    rdi = v4189;

    // 0x180ce282e: mov rsi, r15
    rsi = v3528;

    // 0x180ce2831: xor rsi, rdx
    rsi = v4599;

    // 0x180ce2838: mov rcx, rsi
    rcx = v4610;

    // 0x180ce283f: mov rax, rsi
    rax = v4610;

    // 0x180ce285a: mov rsi, r15
    rsi = v3528;

    // 0x180ce285d: xor rsi, rdx
    rsi = v4650;

    // 0x180ce2864: mov rcx, rsi
    rcx = v4661;

    // 0x180ce286b: mov rbx, rsi
    rbx = v4661;

    // 0x180ce2896: mov rsi, r15
    rsi = v3528;

    // 0x180ce2899: xor rsi, rdx
    rsi = v4717;

    // 0x180ce28a0: mov rcx, rsi
    rcx = v4728;

    // 0x180ce28a7: mov rbx, rsi
    rbx = v4728;

    // 0x180ce28de: add rdx, r12
    rdx = v4119;

    // 0x180ce28eb: sub rsi, rdx
    rsi = t68;

    // 0x180ce2903: mov r11, r15
    r11 = v3528;

    // 0x180ce2906: xor r11, rdi
    r11 = v4848;

    // 0x180ce290d: mov rcx, r11
    rcx = v4859;

    // 0x180ce2914: mov r14, r11
    r14 = v4859;

    // 0x180ce2949: mov r11, r15
    r11 = v3528;

    // 0x180ce294c: xor r11, rdi
    r11 = v4932;

    // 0x180ce2953: mov rcx, r11
    rcx = v4943;

    // 0x180ce295a: mov r14, r11
    r14 = v4943;

    // 0x180ce296e: sub r14, r12
    r14 = t69;

    // 0x180ce2971: sub r14, qword ptr [rbp - 0x10]
    r14 = v4990;

    // 0x180ce2975: sub r14, r9
    r14 = v4998;

    // 0x180ce2978: sub r14, rsi
    r14 = v5006;

    // 0x180ce2985: add rax, r14
    rax = t70;

    // 0x180ce298c: mov r14, r13
    r14 = v4930;

    // 0x180ce2992: add rdx, qword ptr [rbp - 0x70]
    rdx = t71;

    // 0x180ce2996: add rdx, rsi
    rdx = v5043;

    // 0x180ce29a3: add rcx, rdx
    rcx = t72;

    // 0x180ce29aa: add rcx, rax
    rcx = v5061;

    // 0x180ce29ad: mov r9, rcx
    r9 = v5073;

    // 0x180ce29be: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2861;

    // 0x180ce29c2: mov rax, rdi
    rax = v5096;

    // 0x180ce29c5: mul rsi
    rax = t73;
    rdx = t74;

    // 0x180ce29c8: mov rcx, rax
    rcx = v5100;

    // 0x180ce29d5: imul rax, rdi
    rax = t75;

    // 0x180ce29d9: add rdx, rax
    rdx = t76;

    // 0x180ce29dc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2792;

    // 0x180ce29e3: imul rsi, r8
    rsi = t77;

    // 0x180ce29e7: add rsi, rdx
    rsi = t78;

    // 0x180ce29ef: mov r11, qword ptr [rbp - 0x78]
    r11 = v4189;

    // 0x180ce2a02: mov eax, dword ptr [rbp - 0x28]
    rax = t79;

    // 0x180ce2a05: and al, byte ptr [rbp - 3]
    rax = t80;

    // 0x180ce2a08: movzx eax, al
    rax = t81;

    // 0x180ce2a0b: mov edi, dword ptr [rbp - 0x2c]
    rdi = t82;

    // 0x180ce2a0e: and edi, eax
    rdi = t83;

    // 0x180ce2a10: or edi, ebx
    rdi = t83;

    // 0x180ce2a22: or r10d, edi
    r10 = t83;

    // 0x180ce2a36: or r10d, r14d
    r10 = t83;

    // 0x180ce2a39: or r10d, edx
    r10 = t83;

    // 0x180ce2a3c: mov rax, r10
    rax = v5271;

    // 0x180ce2a3f: mul qword ptr [rbp - 0xb8]
    rax = t84;
    rdx = t85;

    // 0x180ce2a46: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2993;

    // 0x180ce2a4d: imul rdi, r10
    rdi = t86;

    // 0x180ce2a51: add rdx, rdi
    rdx = t87;

    // 0x180ce2a54: add rax, rcx
    rax = t88;

    // 0x180ce2a57: adc rdx, rsi
    rdx = t89;

    // 0x180ce2a5a: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x180ce2a76: mov rcx, r11
    rcx = v5137;

    // 0x180ce2a84: or rcx, qword ptr [rbp - 0xc8]
    rcx = v2894;

    // 0x180ce2a8b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3502;

    // 0x180ce2a92: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3601;

    // 0x180ce2a99: sub rdx, rsi
    rdx = v5379;

    // 0x180ce2a9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4545;

    // 0x180ce2aa0: or rdi, qword ptr [rbp - 0x48]
    rdi = v4212;

    // 0x180ce2aa4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4797;

    // 0x180ce2aa8: or rcx, rbx
    rcx = v5372;

    // 0x180ce2aab: or rcx, r14
    rcx = v5402;

    // 0x180ce2aae: or rcx, rdi
    rcx = v5409;

    // 0x180ce2ab1: mov r11, qword ptr [rbp - 0x40]
    r11 = v4055;

    // 0x180ce2ab5: or rcx, r11
    rcx = v5416;

    // 0x180ce2ab8: imul rdx, rcx
    rdx = v5383;

    // 0x180ce2abc: add rdx, rsi
    rdx = v5432;

    // 0x180ce2ac4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3515;

    // 0x180ce2acb: sub rsi, rax
    rsi = t90;

    // 0x180ce2ad8: add rdx, rsi
    rdx = t91;

    // 0x180ce2adb: imul rdx, rcx
    rdx = v5467;

    // 0x180ce2aec: add rcx, rdx
    rcx = t92;

    // 0x180ce2af7: mov r9, qword ptr [rbp - 0x58]
    r9 = v3706;

    // 0x180ce2afb: or r9, qword ptr [rbp - 0x60]
    r9 = v3655;

    // 0x180ce2aff: or r9, rdi
    r9 = v5510;

    // 0x180ce2b02: mov rcx, rbx
    rcx = v5400;

    // 0x180ce2b05: or rcx, r14
    rcx = v5036;

    // 0x180ce2b08: or rcx, r9
    rcx = v5517;

    // 0x180ce2b0b: or rcx, r11
    rcx = v5533;

    // 0x180ce2b18: imul rdx, rcx
    rdx = t93;

    // 0x180ce2b26: add rsi, rdx
    rsi = t94;

    // 0x180ce2b29: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3090;

    // 0x180ce2b30: imul rsi, r13
    rsi = t95;

    // 0x180ce2b46: imul rdx, r8
    rdx = t96;

    // 0x180ce2b4a: add rdx, qword ptr [rbp - 0x68]
    rdx = t97;

    // 0x180ce2b4e: imul rdx, rcx
    rdx = t98;

    // 0x180ce2b5c: imul rcx, r8
    rcx = t99;

    // 0x180ce2b60: mov rax, r8
    rax = v5121;

    // 0x180ce2b63: add rdx, rcx
    rdx = t100;

    // 0x180ce2b80: or r9, r11
    r9 = v5517;

    // 0x180ce2b91: mov rcx, r9
    rcx = v5640;

    // 0x180ce2b98: add rcx, rsi
    rcx = v5629;

    // 0x180ce2bb1: add rdx, r9
    rdx = v5660;

    // 0x180ce2bb4: add r15, r9
    r15 = v5660;

    // 0x180ce2bbb: add rcx, rdx
    rcx = v5690;

    // 0x180ce2bbe: sub r15, rdx
    r15 = v5682;

    // 0x180ce2bc5: mov r11, r14
    r11 = v5036;

    // 0x180ce2bc8: add r15, rcx
    r15 = v5694;

    // 0x180ce2bdd: imul r8, rax
    r8 = t101;

    // 0x180ce2beb: mul rcx
    rax = t102;
    rdx = t103;

    // 0x180ce2bee: mov rcx, rax
    rcx = v5743;

    // 0x180ce2bf1: mov rsi, rdx
    rsi = v5744;

    // 0x180ce2bf4: add rsi, r8
    rsi = t104;

    // 0x180ce2bf7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3067;

    // 0x180ce2bfe: imul r8, r10
    r8 = t105;

    // 0x180ce2c02: mov rax, r10
    rax = v5271;

    // 0x180ce2c05: mul qword ptr [rbp - 0xe8]
    rax = t106;
    rdx = t107;

    // 0x180ce2c0c: add rdx, r8
    rdx = t108;

    // 0x180ce2c0f: add rax, rcx
    rax = t109;

    // 0x180ce2c12: adc rdx, rsi
    rdx = t110;

    // 0x180ce2c2f: mov r8, qword ptr [rbp - 0x70]
    r8 = v3476;

    // 0x180ce2c36: add rax, qword ptr [rbp - 0xd8]
    rax = t111;

    // 0x180ce2c47: mov rdx, r13
    rdx = v5563;

    // 0x180ce2c4a: and rdx, rcx
    rdx = t112;

    // 0x180ce2c4d: lea rsi, [r13 + 0xc]
    rsi = t113;

    // 0x180ce2c51: and rsi, rcx
    rsi = t114;

    // 0x180ce2c54: mov r10, qword ptr [rbp - 0x60]
    r10 = v3655;

    // 0x180ce2c58: imul rax, r10
    rax = t115;

    // 0x180ce2c5c: shr r13, 0x24
    r13 = t116;

    // 0x180ce2c63: adc r13d, 0
    r13 = t117;

    // 0x180ce2c67: shl r13, 0x24
    r13 = t118;

    // 0x180ce2c6b: or r13, rsi
    r13 = t119;

    // 0x180ce2c6e: sub r13, rax
    r13 = t120;

    // 0x180ce2c7b: add rdx, r13
    rdx = t121;

    // 0x180ce2c8c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3489;

    // 0x180ce2c96: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4212;

    // 0x180ce2ca8: imul rcx, r10
    rcx = t122;

    // 0x180ce2cac: add rcx, rdi
    rcx = t123;

    // 0x180ce2caf: sub rdi, rsi
    rdi = v5927;

    // 0x180ce2cb2: add rsi, r8
    rsi = v5821;

    // 0x180ce2cb5: sub r8, rax
    r8 = t124;

    // 0x180ce2cb8: sub r8, rdx
    r8 = v5973;

    // 0x180ce2cc5: add r9, r8
    r9 = t125;

    // 0x180ce2cc8: add rdx, rax
    rdx = v5861;

    // 0x180ce2cd5: add rax, rdx
    rax = t126;

    // 0x180ce2cd8: mov r14, qword ptr [rbp - 0x38]
    r14 = v4797;

    // 0x180ce2ce0: add rax, r9
    rax = v6009;

    // 0x180ce2d0c: mov r9, qword ptr [rbp - 0x50]
    r9 = v4545;

    // 0x180ce2d14: add rdx, rax
    rdx = v6062;

    // 0x180ce2d29: imul rax, r10
    rax = t127;

    // 0x180ce2d37: add rdx, rax
    rdx = t128;

    // 0x180ce2d3f: sub rax, rdx
    rax = v6097;

    // 0x180ce2d4c: add rsi, rax
    rsi = t129;

    // 0x180ce2d54: sub rax, rsi
    rax = v6115;

    // 0x180ce2d61: add rdi, rax
    rdi = t130;

    // 0x180ce2d68: sub rax, rdi
    rax = v6137;

    // 0x180ce2d75: add r8, rax
    r8 = t131;

    // 0x180ce2d7c: sub rax, r8
    rax = v6159;

    // 0x180ce2d89: add r9, rax
    r9 = t132;

    // 0x180ce2d90: sub rax, r9
    rax = v6181;

    // 0x180ce2d9d: add r10, rax
    r10 = t133;

    // 0x180ce2da4: add rcx, rdx
    rcx = v5949;

    // 0x180ce2da7: add rcx, rsi
    rcx = v6225;

    // 0x180ce2daa: add rcx, rdi
    rcx = v6233;

    // 0x180ce2dad: add rcx, r8
    rcx = v6241;

    // 0x180ce2db0: add rcx, r9
    rcx = v6249;

    // 0x180ce2db3: add rcx, r10
    rcx = v6257;

    // 0x180ce2dc0: add rax, rcx
    rax = t134;

    // 0x180ce2dc3: add rax, qword ptr [rbp - 0x10]
    rax = t135;

    // 0x180ce2dce: pop rbp
    rbp = v2057;

    // 0x1811f8750: mov rbp, rsp
    rbp = v6304;

    // 0x1811f875a: mov r9, qword ptr [r12 + 0x120]
    r9 = v5565;

    // 0x1811f8762: mov rax, qword ptr [r12 + 0x198]
    rax = v6023;

    // 0x1811f8771: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v6076;

    // 0x1811f877d: mov r10, r12
    r10 = v5315;

    // 0x1811f87d0: mov r12d, eax
    r12 = t136;

    // 0x1811f87d3: shr r12d, 6
    r12 = t137;

    // 0x1811f87d7: mov edx, r12d
    rdx = t137;

    // 0x1811f87da: and edx, 1
    rdx = t138;

    // 0x1811f87e8: mov rax, r9
    rax = v6326;

    // 0x1811f87f2: sub r9, r8
    r9 = t139;

    // 0x1811f87f5: imul r9, rdx
    r9 = t140;

    // 0x1811f8800: mov rsi, r10
    rsi = v6354;

    // 0x1811f8807: lea r8, [r9 + rbp]
    r8 = t141;

    // 0x1811f880b: add r8, -0x108
    r8 = t142;

    // 0x1811f8812: sub r8, rcx
    r8 = t143;

    // 0x1811f881f: add r9, r8
    r9 = t144;

    // 0x1811f8826: add r9, rcx
    r9 = v6494;

    // 0x1811f8833: imul rcx, rax
    rcx = t145;

    // 0x1811f8841: mov r8, rcx
    r8 = v6557;

    // 0x1811f8844: mov rdx, rcx
    rdx = v6557;

    // 0x1811f8847: xor r8, rdi
    r8 = t146;

    // 0x1811f884a: imul r8, rdi
    r8 = t147;

    // 0x1811f884e: mov rcx, r8
    rcx = v6574;

    // 0x1811f8851: shr rcx, 0x3c
    rcx = t148;

    // 0x1811f8855: mov rax, r8
    rax = v6574;

    // 0x1811f8858: shr rax, 0x20
    rax = t149;

    // 0x1811f885c: shr rax, cl
    rax = t150;

    // 0x1811f8869: mov rbx, rdx
    rbx = v6565;

    // 0x1811f886c: xor rbx, r10
    rbx = t151;

    // 0x1811f886f: imul rbx, r10
    rbx = t152;

    // 0x1811f8873: mov rcx, rbx
    rcx = v6614;

    // 0x1811f8876: shr rcx, 0x3c
    rcx = t153;

    // 0x1811f887a: mov r14, rbx
    r14 = v6614;

    // 0x1811f887d: shr r14, 0x20
    r14 = t154;

    // 0x1811f8881: shr r14, cl
    r14 = t155;

    // 0x1811f8884: xor rax, r8
    rax = t156;

    // 0x1811f8887: imul rax, rdi
    rax = t157;

    // 0x1811f888b: xor r14, rbx
    r14 = t158;

    // 0x1811f888e: imul r14, r10
    r14 = t159;

    // 0x1811f8892: xor r14, rax
    r14 = t160;

    // 0x1811f889f: xor rcx, r14
    rcx = t161;

    // 0x1811f88a9: setne bl
    rbx = t162;

    // 0x1811f88ba: mov r8, rdx
    r8 = v6565;

    // 0x1811f88bd: xor r8, rdi
    r8 = t163;

    // 0x1811f88c0: imul r8, rdi
    r8 = t164;

    // 0x1811f88c4: mov rcx, r8
    rcx = v6716;

    // 0x1811f88c7: shr rcx, 0x3c
    rcx = t165;

    // 0x1811f88cb: mov r10, r8
    r10 = v6716;

    // 0x1811f88ce: shr r10, 0x20
    r10 = t166;

    // 0x1811f88d2: shr r10, cl
    r10 = t167;

    // 0x1811f88d5: xor r10, r8
    r10 = t168;

    // 0x1811f88d8: imul r10, rdi
    r10 = t169;

    // 0x1811f88dc: xor r10, rax
    r10 = t170;

    // 0x1811f88ed: xor rcx, r10
    rcx = t171;

    // 0x1811f88f7: setne dil
    rdi = t172;

    // 0x1811f8905: mov r10, rdx
    r10 = v6565;

    // 0x1811f8908: xor r10, r8
    r10 = t173;

    // 0x1811f890b: imul r10, r8
    r10 = t174;

    // 0x1811f890f: mov rcx, r10
    rcx = v6807;

    // 0x1811f8912: shr rcx, 0x3c
    rcx = t175;

    // 0x1811f8916: mov r14, r10
    r14 = v6807;

    // 0x1811f8919: shr r14, 0x20
    r14 = t176;

    // 0x1811f891d: shr r14, cl
    r14 = t177;

    // 0x1811f8920: xor r14, r10
    r14 = t178;

    // 0x1811f8923: imul r14, r8
    r14 = t179;

    // 0x1811f8927: xor r14, rax
    r14 = t180;

    // 0x1811f8939: sete al
    rax = t181;

    // 0x1811f8940: setne r10b
    r10 = t182;

    // 0x1811f8944: mov rdx, qword ptr [rsi + 0x80]
    rdx = v5489;

    // 0x1811f8955: mov r14, rdx
    r14 = v6886;

    // 0x1811f8958: xor r14, r8
    r14 = t183;

    // 0x1811f895b: imul r14, r8
    r14 = t184;

    // 0x1811f895f: mov rcx, r14
    rcx = v6899;

    // 0x1811f8962: shr rcx, 0x3c
    rcx = t185;

    // 0x1811f8966: mov r15, r14
    r15 = v6899;

    // 0x1811f8969: shr r15, 0x20
    r15 = t186;

    // 0x1811f896d: shr r15, cl
    r15 = t187;

    // 0x1811f8970: xor r15, r14
    r15 = t188;

    // 0x1811f8973: imul r15, r8
    r15 = t189;

    // 0x1811f8981: mov r13, rdx
    r13 = v6886;

    // 0x1811f8984: xor r13, r14
    r13 = t190;

    // 0x1811f8987: imul r13, r14
    r13 = t191;

    // 0x1811f898b: mov rcx, r13
    rcx = v6950;

    // 0x1811f898e: shr rcx, 0x3c
    rcx = t192;

    // 0x1811f8992: mov r8, r13
    r8 = v6950;

    // 0x1811f8995: shr r8, 0x20
    r8 = t193;

    // 0x1811f8999: shr r8, cl
    r8 = t194;

    // 0x1811f899c: xor r8, r13
    r8 = t195;

    // 0x1811f899f: imul r8, r14
    r8 = t196;

    // 0x1811f89a3: xor r15, r8
    r15 = t197;

    // 0x1811f89b0: xor r14, r15
    r14 = t198;

    // 0x1811f89bd: mov rax, rdx
    rax = v6886;

    // 0x1811f89c4: xor rax, r13
    rax = t199;

    // 0x1811f89c7: imul rax, r13
    rax = t200;

    // 0x1811f89cb: mov rcx, rax
    rcx = v7028;

    // 0x1811f89ce: shr rcx, 0x3c
    rcx = t201;

    // 0x1811f89d2: mov r15, rax
    r15 = v7028;

    // 0x1811f89d5: shr r15, 0x20
    r15 = t202;

    // 0x1811f89d9: shr r15, cl
    r15 = t203;

    // 0x1811f89dc: xor r15, rax
    r15 = t204;

    // 0x1811f89df: imul r15, r13
    r15 = t205;

    // 0x1811f89e3: xor r15, r8
    r15 = t206;

    // 0x1811f89f0: xor rdx, rsi
    rdx = t207;

    // 0x1811f89f3: imul rdx, rsi
    rdx = t208;

    // 0x1811f89f7: mov rcx, rdx
    rcx = v7084;

    // 0x1811f89fa: shr rcx, 0x3c
    rcx = t209;

    // 0x1811f89fe: mov r13, rdx
    r13 = v7084;

    // 0x1811f8a01: shr r13, 0x20
    r13 = t210;

    // 0x1811f8a05: shr r13, cl
    r13 = t211;

    // 0x1811f8a12: xor rcx, r15
    rcx = t212;

    // 0x1811f8a15: or rcx, r14
    rcx = t213;

    // 0x1811f8a18: xor r13, rdx
    r13 = t214;

    // 0x1811f8a1b: imul r13, rsi
    r13 = t215;

    // 0x1811f8a1f: xor r13, r8
    r13 = t216;

    // 0x1811f8a2c: xor rax, r13
    rax = t217;

    // 0x1811f8a32: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6341;

    // 0x1811f8a39: and r12b, r11b
    r12 = t218;

    // 0x1811f8a3e: or rax, rcx
    rax = t219;

    // 0x1811f8a41: sete dl
    rdx = t220;

    // 0x1811f8a44: mov r15, rdx
    r15 = v7188;

    // 0x1811f8a47: or r10b, dil
    r10 = t221;

    // 0x1811f8a4d: or bl, dl
    rbx = t162;

    // 0x1811f8a4f: or r10b, bl
    r10 = t222;

    // 0x1811f8a52: mov rcx, rsi
    rcx = v7158;

    // 0x1811f8a5b: and al, r10b
    rax = t223;

    // 0x1811f8a68: or r11, rdx
    r11 = v7240;

    // 0x1811f8a6b: mov r13, rdx
    r13 = v7240;

    // 0x1811f8a72: or r11, r15
    r11 = v7242;

    // 0x1811f8a75: mov r12, r15
    r12 = v7242;

    // 0x1811f8a7c: movzx ebx, al
    rbx = t224;

    // 0x1811f8a7f: mov rsi, rbx
    rsi = v7298;

    // 0x1811f8a82: or rsi, r11
    rsi = v7300;

    // 0x1811f8a8f: imul r10, rsi
    r10 = t225;

    // 0x1811f8a9d: mov rax, rsi
    rax = v7302;

    // 0x1811f8aa0: mul rcx
    rax = t226;
    rdx = t227;

    // 0x1811f8aa3: mov rdi, rax
    rdi = v7319;

    // 0x1811f8aa6: mov rcx, rdx
    rcx = v7320;

    // 0x1811f8aa9: add rcx, r10
    rcx = t228;

    // 0x1811f8ab6: imul r10, rsi
    r10 = t229;

    // 0x1811f8ac4: mov rax, rsi
    rax = v7302;

    // 0x1811f8ac7: mul rdx
    rax = t230;
    rdx = t231;

    // 0x1811f8aca: add rdx, r10
    rdx = t232;

    // 0x1811f8ad7: add rax, rsi
    rax = t233;

    // 0x1811f8ae8: adc rax, rdx
    rax = t234;

    // 0x1811f8afc: add r15, rdi
    r15 = t235;

    // 0x1811f8b10: adc rax, rcx
    rax = t236;

    // 0x1811f8b1f: mov r10, r12
    r10 = v7283;

    // 0x1811f8b22: or r10, rax
    r10 = v7443;

    // 0x1811f8b29: or r10, r13
    r10 = v7263;

    // 0x1811f8b2c: or r10, rbx
    r10 = v7298;

    // 0x1811f8b39: imul rax, r10
    rax = t237;

    // 0x1811f8b47: add rcx, rax
    rcx = t238;

    // 0x1811f8b4a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6354;

    // 0x1811f8b4e: imul rcx, qword ptr [rdx + 0x138]
    rcx = t239;

    // 0x1811f8b5d: mov rax, qword ptr [rdx]
    rax = v5081;

    // 0x1811f8b64: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x1811f8b6f: mov rax, qword ptr [rdx + 0x68]
    rax = v5299;

    // 0x1811f8b7a: mov rax, qword ptr [rdx + 0x78]
    rax = v5436;

    // 0x1811f8b93: mov rax, qword ptr [rdx + 0x170]
    rax = v5716;

    // 0x1811f8b9e: mov rax, qword ptr [rdx + 0x180]
    rax = v5781;

    // 0x1811f8bac: mov r14, qword ptr [rdx + 0x70]
    r14 = v5307;

    // 0x1811f8bb0: mov rbx, qword ptr [rdx + 0x188]
    rbx = v5789;

    // 0x1811f8bcf: mov rsi, rax
    rsi = v7620;

    // 0x1811f8bd2: mov rdi, rax
    rdi = v7620;

    // 0x1811f8bd5: xor rsi, rdx
    rsi = v7622;

    // 0x1811f8bdc: mov rcx, rsi
    rcx = v7635;

    // 0x1811f8be3: mov rax, rsi
    rax = v7635;

    // 0x1811f8bfe: mov rsi, rdi
    rsi = v7626;

    // 0x1811f8c01: mov r9, rdi
    r9 = v7626;

    // 0x1811f8c04: xor rsi, rdx
    rsi = v7675;

    // 0x1811f8c0b: mov rcx, rsi
    rcx = v7688;

    // 0x1811f8c12: mov rdi, rsi
    rdi = v7688;

    // 0x1811f8c3d: mov rdi, r9
    rdi = v7679;

    // 0x1811f8c40: mov r11, r9
    r11 = v7679;

    // 0x1811f8c43: xor rdi, rdx
    rdi = v7745;

    // 0x1811f8c4a: mov rcx, rdi
    rcx = v7758;

    // 0x1811f8c51: mov r9, rdi
    r9 = v7758;

    // 0x1811f8c6f: mov rdi, r11
    rdi = v7749;

    // 0x1811f8c72: mov r12, r11
    r12 = v7749;

    // 0x1811f8c7c: xor rdi, rdx
    rdi = v7805;

    // 0x1811f8c83: mov rcx, rdi
    rcx = v7829;

    // 0x1811f8c8a: mov r11, rdi
    r11 = v7829;

    // 0x1811f8cb8: imul r14, r15
    r14 = t240;

    // 0x1811f8cc3: imul rbx, qword ptr [rbp - 0x68]
    rbx = t241;

    // 0x1811f8ce1: mov r9, r12
    r9 = v7809;

    // 0x1811f8ce4: xor r9, rdi
    r9 = v7940;

    // 0x1811f8ceb: mov rcx, r9
    rcx = v7951;

    // 0x1811f8cf2: mov r11, r9
    r11 = v7951;

    // 0x1811f8d2b: sub rdx, rsi
    rdx = v8028;

    // 0x1811f8d2e: imul rdx, qword ptr [rbp - 0x10]
    rdx = t242;

    // 0x1811f8d33: add rdx, rsi
    rdx = v8038;

    // 0x1811f8d36: mov rax, qword ptr [rbp - 0x48]
    rax = v6341;

    // 0x1811f8d50: sub rdi, rdx
    rdi = t243;

    // 0x1811f8d53: imul rdi, rax
    rdi = v8074;

    // 0x1811f8d57: mov rax, qword ptr [rbp - 0x90]
    rax = v6776;

    // 0x1811f8d5e: or rax, qword ptr [rbp - 0xa0]
    rax = t244;

    // 0x1811f8d65: sete cl
    rcx = t245;

    // 0x1811f8d72: imul rsi, qword ptr [rbp - 0x88]
    rsi = t246;

    // 0x1811f8d7a: imul rsi, r10
    rsi = t247;

    // 0x1811f8d7e: and bl, cl
    rbx = t248;

    // 0x1811f8d80: mov rax, qword ptr [rbp - 0x40]
    rax = v6565;

    // 0x1811f8d84: add rsi, rax
    rsi = t249;

    // 0x1811f8d95: xor rax, rsi
    rax = t250;

    // 0x1811f8d98: imul rax, rsi
    rax = t251;

    // 0x1811f8d9c: mov rcx, rax
    rcx = v8144;

    // 0x1811f8d9f: shr rcx, 0x3c
    rcx = t252;

    // 0x1811f8da3: mov r9, rax
    r9 = v8144;

    // 0x1811f8da6: shr r9, 0x20
    r9 = t253;

    // 0x1811f8daa: shr r9, cl
    r9 = t254;

    // 0x1811f8dad: movzx ecx, bl
    rcx = t255;

    // 0x1811f8db0: mov r14, qword ptr [rbp - 0x30]
    r14 = v6871;

    // 0x1811f8db4: and r14d, ecx
    r14 = t256;

    // 0x1811f8db7: xor r9, rax
    r9 = t257;

    // 0x1811f8dba: imul r9, rsi
    r9 = t258;

    // 0x1811f8dbe: xor r9, qword ptr [rbp - 0x38]
    r9 = t259;

    // 0x1811f8dc2: sub r9, rdx
    r9 = t260;

    // 0x1811f8dc5: sub r9, rdi
    r9 = t261;

    // 0x1811f8dd2: add r10, r9
    r10 = t262;

    // 0x1811f8dd5: imul r10, r14
    r10 = t263;

    // 0x1811f8dd9: lea rsi, [rdi + r10]
    rsi = t264;

    // 0x1811f8ddd: lea r11, [rdx + rsi]
    r11 = t265;

    // 0x1811f8deb: sub r9, r11
    r9 = t266;

    // 0x1811f8df3: add r11, r9
    r11 = v8237;

    // 0x1811f8e00: mov r15, qword ptr [rbp - 0x80]
    r15 = v6886;

    // 0x1811f8e04: xor r15, rbx
    r15 = t267;

    // 0x1811f8e07: imul r15, rbx
    r15 = t268;

    // 0x1811f8e0b: mov rcx, r15
    rcx = v8272;

    // 0x1811f8e0e: shr rcx, 0x3c
    rcx = t269;

    // 0x1811f8e12: mov rax, r15
    rax = v8272;

    // 0x1811f8e15: shr rax, 0x20
    rax = t270;

    // 0x1811f8e19: shr rax, cl
    rax = t271;

    // 0x1811f8e26: sub rcx, r11
    rcx = t272;

    // 0x1811f8e29: xor rax, r15
    rax = t273;

    // 0x1811f8e2c: imul rax, rbx
    rax = t274;

    // 0x1811f8e30: xor rax, r8
    rax = t275;

    // 0x1811f8e3d: mov r11, qword ptr [rbp - 0x50]
    r11 = v7523;

    // 0x1811f8e41: add r8, r11
    r8 = t276;

    // 0x1811f8e44: add r8, rax
    r8 = t277;

    // 0x1811f8e4b: sub rax, rdx
    rax = t278;

    // 0x1811f8e4e: sub rax, rdi
    rax = t279;

    // 0x1811f8e51: sub rax, r10
    rax = t280;

    // 0x1811f8e59: sub rax, r9
    rax = v8376;

    // 0x1811f8e5c: sub rax, rcx
    rax = v8388;

    // 0x1811f8e69: add r8, rax
    r8 = t281;

    // 0x1811f8e6c: add rdx, r11
    rdx = t282;

    // 0x1811f8e6f: add rdx, rsi
    rdx = t283;

    // 0x1811f8e72: add rdx, r9
    rdx = v8422;

    // 0x1811f8e75: add rdx, rcx
    rdx = v8430;

    // 0x1811f8e82: add rax, rdx
    rax = t284;

    // 0x1811f8e85: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7242;

    // 0x1811f8e8d: add rax, r8
    rax = v8448;

    // 0x1811f8e90: mov r8, rax
    r8 = v8462;

    // 0x1811f8e97: mov rax, qword ptr [rbp - 0xa8]
    rax = v7403;

    // 0x1811f8e9e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7549;

    // 0x1811f8ea5: mul rsi
    rax = t285;
    rdx = t286;

    // 0x1811f8ea8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7424;

    // 0x1811f8eac: imul rcx, rsi
    rcx = t287;

    // 0x1811f8eb0: add rdx, rcx
    rdx = t288;

    // 0x1811f8eb3: add rdx, qword ptr [rbp - 0xb0]
    rdx = t289;

    // 0x1811f8eba: mov r13, qword ptr [rbp - 0x58]
    r13 = v6354;

    // 0x1811f8eca: mov rax, qword ptr [rbp - 0x10]
    rax = v6449;

    // 0x1811f8ece: mov r11, rax
    r11 = v8549;

    // 0x1811f8ed1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8054;

    // 0x1811f8ed8: or r11, rcx
    r11 = t290;

    // 0x1811f8edb: or r11, qword ptr [rbp - 0x28]
    r11 = v8555;

    // 0x1811f8edf: or r11, r14
    r11 = t291;

    // 0x1811f8ee2: or r11, r12
    r11 = v8569;

    // 0x1811f8f05: mov r15, r12
    r15 = v8017;

    // 0x1811f8f08: or r15, rax
    r15 = v8549;

    // 0x1811f8f15: add r9, r10
    r9 = v8615;

    // 0x1811f8f18: imul r9, rax
    r9 = t292;

    // 0x1811f8f1c: sub r10, r9
    r10 = t293;

    // 0x1811f8f29: add rdx, r10
    rdx = t294;

    // 0x1811f8f2c: mov rax, rcx
    rax = v8553;

    // 0x1811f8f2f: imul rdx, rcx
    rdx = v8639;

    // 0x1811f8f37: sub r10, rdx
    r10 = t295;

    // 0x1811f8f44: add rcx, r10
    rcx = t296;

    // 0x1811f8f47: imul rcx, r14
    rcx = t297;

    // 0x1811f8f4f: mov rdi, r14
    rdi = v8180;

    // 0x1811f8f52: or rdi, rax
    rdi = t298;

    // 0x1811f8f55: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6326;

    // 0x1811f8f5c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7562;

    // 0x1811f8f63: sub rcx, rdx
    rcx = t299;

    // 0x1811f8f66: mov rsi, r15
    rsi = v8608;

    // 0x1811f8f69: imul rsi, rcx
    rsi = t300;

    // 0x1811f8f77: mov r8, qword ptr [rbp - 0x78]
    r8 = v7588;

    // 0x1811f8f7f: mov rax, qword ptr [rbp - 0xb8]
    rax = v7749;

    // 0x1811f8f86: add r8, rax
    r8 = v8732;

    // 0x1811f8f89: sub rax, rdx
    rax = t301;

    // 0x1811f8f8c: sub rax, rsi
    rax = t302;

    // 0x1811f8f8f: imul rax, rdi
    rax = t303;

    // 0x1811f8f97: add rax, rsi
    rax = t304;

    // 0x1811f8f9a: add rdx, rax
    rdx = t305;

    // 0x1811f8f9d: sub rcx, rax
    rcx = t306;

    // 0x1811f8fa0: neg rax
    rax = t307;

    // 0x1811f8fa3: mov rsi, rax
    rsi = v8797;

    // 0x1811f8fa6: mov r12, qword ptr [rbp - 0x70]
    r12 = v7443;

    // 0x1811f8fae: add rdx, rsi
    rdx = v8781;

    // 0x1811f8fb1: sub rcx, rsi
    rcx = v8789;

    // 0x1811f8fb4: sub rax, rsi
    rax = v8797;

    // 0x1811f8fbc: add rdx, rcx
    rdx = v8813;

    // 0x1811f8fbf: sub rax, rcx
    rax = v8829;

    // 0x1811f8fc6: add rax, rdx
    rax = v8841;

    // 0x1811f8fd7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6341;

    // 0x1811f8fde: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6886;

    // 0x1811f8fe2: sub rax, rbx
    rax = t308;

    // 0x1811f8fef: add rcx, rax
    rcx = t309;

    // 0x1811f8ff2: imul rcx, r15
    rcx = t310;

    // 0x1811f9003: add rbx, rcx
    rbx = t311;

    // 0x1811f9006: sub rax, rbx
    rax = t312;

    // 0x1811f9013: add rsi, rax
    rsi = t313;

    // 0x1811f9023: imul rsi, rdi
    rsi = t314;

    // 0x1811f9027: add rcx, rsi
    rcx = t315;

    // 0x1811f902a: neg rcx
    rcx = t316;

    // 0x1811f902d: mov rdi, rcx
    rdi = v8971;

    // 0x1811f9034: sub rax, rbx
    rax = t317;

    // 0x1811f9037: sub rax, rsi
    rax = t318;

    // 0x1811f903a: sub rax, rdi
    rax = v8993;

    // 0x1811f9047: add rdx, rax
    rdx = t319;

    // 0x1811f904a: add rsi, rbx
    rsi = t320;

    // 0x1811f904d: sub rcx, rdi
    rcx = v8971;

    // 0x1811f9050: add rsi, rdi
    rsi = v9019;

    // 0x1811f9053: mov rdi, qword ptr [rbp - 8]
    rdi = v7240;

    // 0x1811f905b: sub rcx, rdx
    rcx = v9027;

    // 0x1811f905e: add rsi, rdx
    rsi = v9035;

    // 0x1811f9061: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7242;

    // 0x1811f9069: add rsi, rcx
    rsi = v9057;

    // 0x1811f907d: imul rax, r11
    rax = t321;

    // 0x1811f908b: add rcx, rax
    rcx = t322;

    // 0x1811f908e: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t323;

    // 0x1811f909d: mov rax, qword ptr [rbp - 0x18]
    rax = v8116;

    // 0x1811f90a8: mov rax, qword ptr [rbp - 0xe0]
    rax = v7508;

    // 0x1811f90c4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7588;

    // 0x1811f90cc: sub rax, r15
    rax = v9155;

    // 0x1811f90d4: add rax, r15
    rax = v9147;

    // 0x1811f90ec: add rcx, rax
    rcx = v9171;

    // 0x1811f90ef: sub r14, rax
    r14 = v9192;

    // 0x1811f90f2: sub r8, rax
    r8 = v8734;

    // 0x1811f90f5: mov rax, r14
    rax = v9204;

    // 0x1811f90fc: add rcx, rax
    rcx = v9222;

    // 0x1811f90ff: sub r8, rax
    r8 = v9212;

    // 0x1811f9102: sub r14, rax
    r14 = v9204;

    // 0x1811f9109: add rcx, r8
    rcx = v9250;

    // 0x1811f910c: sub r14, r8
    r14 = v9242;

    // 0x1811f910f: mov rsi, rdx
    rsi = v9065;

    // 0x1811f9116: add r14, rcx
    r14 = v9254;

    // 0x1811f9120: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7382;

    // 0x1811f9127: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7601;

    // 0x1811f912e: imul rcx, rdx
    rcx = t324;

    // 0x1811f9132: mov rax, qword ptr [rbp - 0x68]
    rax = v7361;

    // 0x1811f9136: mul rdx
    rax = t325;
    rdx = t326;

    // 0x1811f9139: add rdx, rcx
    rdx = t327;

    // 0x1811f913c: add rdx, qword ptr [rbp - 0xd0]
    rdx = t328;

    // 0x1811f9151: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6328;

    // 0x1811f9158: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7523;

    // 0x1811f915c: sub rcx, rbx
    rcx = t329;

    // 0x1811f9169: add rax, rcx
    rax = t330;

    // 0x1811f917a: add rax, rcx
    rax = v9362;

    // 0x1811f918b: add rcx, rbx
    rcx = v9350;

    // 0x1811f9198: add rdx, rcx
    rdx = t331;

    // 0x1811f919f: add rdx, rax
    rdx = v9400;

    // 0x1811f91a9: mov rax, qword ptr [rbp - 0x38]
    rax = v8341;

    // 0x1811f91b4: mov r11, qword ptr [rbp - 0x30]
    r11 = v8585;

    // 0x1811f91b8: add r11, qword ptr [rbp - 0xf8]
    r11 = v7536;

    // 0x1811f91bf: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8682;

    // 0x1811f91c3: sub r10, rbx
    r10 = t332;

    // 0x1811f91d0: add rax, r10
    rax = t333;

    // 0x1811f91d7: sub r10, rax
    r10 = v9456;

    // 0x1811f91e4: add rcx, r10
    rcx = t334;

    // 0x1811f91eb: sub r10, rcx
    r10 = v9478;

    // 0x1811f91f8: add rdx, r10
    rdx = t335;

    // 0x1811f91ff: add r9, r11
    r9 = t336;

    // 0x1811f9202: add r9, qword ptr [rbp - 0x10]
    r9 = t337;

    // 0x1811f9206: add r9, rbx
    r9 = t338;

    // 0x1811f9209: add r9, rax
    r9 = v9538;

    // 0x1811f920c: add r9, rcx
    r9 = v9546;

    // 0x1811f920f: add r9, rdx
    r9 = v9554;

    // 0x1811f921c: add rax, r9
    rax = t339;

    // 0x1811f921f: add rax, qword ptr [rbp - 0x40]
    rax = t340;

    // 0x1811f9223: mov r12, r13
    r12 = v8514;

    // 0x1811f922d: pop rbp
    rbp = v6299;

    // 0x1803acddf: mov rsp, r12
    rsp = v9588;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = t341;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8861;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9071;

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
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9106;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9121;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9134;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9276;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t342;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9633;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9631;

    // 0x180185aad: mov rdx, rcx
    rdx = v9631;

    // 0x180185ab0: imul rdx, rax
    rdx = t343;

    // 0x180185ab4: mov r15, rdx
    r15 = v9784;

    // 0x180185ab7: shr r15, 0x20
    r15 = t344;

    // 0x180185abb: mov rcx, rdx
    rcx = v9784;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t345;

    // 0x180185ac2: shr r15, cl
    r15 = t346;

    // 0x180185ac5: xor r15, rdx
    r15 = t347;

    // 0x180185ac8: imul r15, rax
    r15 = t348;

    // 0x180185acc: xor r15, rbx
    r15 = t349;

    // 0x180185ad9: imul rax, r15
    rax = t350;

    // 0x180185ae4: neg rax
    rax = t351;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t352;

    // 0x180185b00: neg rax
    rax = t353;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t354;

    // 0x180185b1c: neg rax
    rax = t355;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t356;

    // 0x180185b38: neg rax
    rax = t357;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t358;

    // 0x180185b57: xor r8, rbx
    r8 = t359;

    // 0x180185b5a: xor r8, rax
    r8 = t360;

    // 0x180185b67: imul rax, r15
    rax = t361;

    // 0x180185b72: sub r9, rax
    r9 = t362;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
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
    *(uint8_t*)0x7fff001fee7f = t370;
    *(uint8_t*)0x7fff001fee7e = t371;
    *(uint8_t*)0x7fff001fee7d = t372;
    *(uint8_t*)0x7fff001fee7c = t373;
    *(uint8_t*)0x7fff001fee7b = t374;
    *(uint8_t*)0x7fff001fee7a = t375;
    *(uint8_t*)0x7fff001fee79 = t376;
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
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t384;
    *(uint8_t*)0x7fff001feebe = t385;
    *(uint8_t*)0x7fff001feebd = t386;
    *(uint8_t*)0x7fff001feebc = t387;
    *(uint8_t*)0x7fff001feebb = t388;
    *(uint8_t*)0x7fff001feeba = t389;
    *(uint8_t*)0x7fff001feeb9 = t390;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t391;
    *(uint8_t*)0x7fff001feec6 = t392;
    *(uint8_t*)0x7fff001feec5 = t393;
    *(uint8_t*)0x7fff001feec4 = t394;
    *(uint8_t*)0x7fff001feec3 = t395;
    *(uint8_t*)0x7fff001feec2 = t396;
    *(uint8_t*)0x7fff001feec1 = t397;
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
    *(uint8_t*)0x7fff001feee7 = t398;
    *(uint8_t*)0x7fff001feee6 = t399;
    *(uint8_t*)0x7fff001feee5 = t400;
    *(uint8_t*)0x7fff001feee4 = t401;
    *(uint8_t*)0x7fff001feee3 = t402;
    *(uint8_t*)0x7fff001feee2 = t403;
    *(uint8_t*)0x7fff001feee1 = t404;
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
    *(uint8_t*)0x7fff001feeff = t405;
    *(uint8_t*)0x7fff001feefe = t406;
    *(uint8_t*)0x7fff001feefd = t407;
    *(uint8_t*)0x7fff001feefc = t408;
    *(uint8_t*)0x7fff001feefb = t409;
    *(uint8_t*)0x7fff001feefa = t410;
    *(uint8_t*)0x7fff001feef9 = t411;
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
    *(uint8_t*)0x7fff001fef0f = t412;
    *(uint8_t*)0x7fff001fef0e = t413;
    *(uint8_t*)0x7fff001fef0d = t414;
    *(uint8_t*)0x7fff001fef0c = t415;
    *(uint8_t*)0x7fff001fef0b = t416;
    *(uint8_t*)0x7fff001fef0a = t417;
    *(uint8_t*)0x7fff001fef09 = t418;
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
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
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
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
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
    *(uint8_t*)0x7fff001fef7f = t433;
    *(uint8_t*)0x7fff001fef7e = t434;
    *(uint8_t*)0x7fff001fef7d = t435;
    *(uint8_t*)0x7fff001fef7c = t436;
    *(uint8_t*)0x7fff001fef7b = t437;
    *(uint8_t*)0x7fff001fef7a = t438;
    *(uint8_t*)0x7fff001fef79 = t439;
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
    *(uint8_t*)0x7fff001fefbf = t440;
    *(uint8_t*)0x7fff001fefbe = t441;
    *(uint8_t*)0x7fff001fefbd = t442;
    *(uint8_t*)0x7fff001fefbc = t443;
    *(uint8_t*)0x7fff001fefbb = t444;
    *(uint8_t*)0x7fff001fefba = t445;
    *(uint8_t*)0x7fff001fefb9 = t446;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a8874: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f273c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f274d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ce2214: push rbp
    *(uint8_t*)0x7fff001fee37 = t440;
    *(uint8_t*)0x7fff001fee36 = t441;
    *(uint8_t*)0x7fff001fee35 = t442;
    *(uint8_t*)0x7fff001fee34 = t443;
    *(uint8_t*)0x7fff001fee33 = t444;
    *(uint8_t*)0x7fff001fee32 = t445;
    *(uint8_t*)0x7fff001fee31 = t446;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ce2267: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9f5bb26cf1c62658;

    // 0x180ce2270: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180ce2287: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc16a1e1630517d62;

    // 0x180ce2297: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc16a1e1630517d61;

    // 0x180ce22a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2894;

    // 0x180ce22ca: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v2861;

    // 0x180ce22e7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v2974;

    // 0x180ce22f3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t461;
    *(uint8_t*)0x7fff001fed76 = t462;
    *(uint8_t*)0x7fff001fed75 = t463;
    *(uint8_t*)0x7fff001fed74 = t464;
    *(uint8_t*)0x7fff001fed73 = t465;
    *(uint8_t*)0x7fff001fed72 = t466;
    *(uint8_t*)0x7fff001fed71 = t467;
    *(uint64_t*)0x7fff001fed70 = v2993;

    // 0x180ce230b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t468;
    *(uint8_t*)0x7fff001fed8e = t469;
    *(uint8_t*)0x7fff001fed8d = t470;
    *(uint8_t*)0x7fff001fed8c = t471;
    *(uint8_t*)0x7fff001fed8b = t472;
    *(uint8_t*)0x7fff001fed8a = t473;
    *(uint8_t*)0x7fff001fed89 = t474;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180ce2332: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t475;
    *(uint8_t*)0x7fff001fed4e = t476;
    *(uint8_t*)0x7fff001fed4d = t477;
    *(uint8_t*)0x7fff001fed4c = t478;
    *(uint8_t*)0x7fff001fed4b = t479;
    *(uint8_t*)0x7fff001fed4a = t480;
    *(uint8_t*)0x7fff001fed49 = t481;
    *(uint64_t*)0x7fff001fed48 = v3048;

    // 0x180ce2341: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v3067;

    // 0x180ce23d2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t489;
    *(uint8_t*)0x7fff001fed5e = t490;
    *(uint8_t*)0x7fff001fed5d = t491;
    *(uint8_t*)0x7fff001fed5c = t492;
    *(uint8_t*)0x7fff001fed5b = t493;
    *(uint8_t*)0x7fff001fed5a = t494;
    *(uint8_t*)0x7fff001fed59 = t495;
    *(uint64_t*)0x7fff001fed58 = v3241;

    // 0x180ce23f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x180ce23fa: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t497;
    *(uint8_t*)0x7fff001fee2d = t497;

    // 0x180ce240b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t498;
    *(uint8_t*)0x7fff001fed86 = t499;
    *(uint8_t*)0x7fff001fed85 = t500;
    *(uint8_t*)0x7fff001fed84 = t501;
    *(uint8_t*)0x7fff001fed83 = t502;
    *(uint8_t*)0x7fff001fed82 = t503;
    *(uint8_t*)0x7fff001fed81 = t504;
    *(uint64_t*)0x7fff001fed80 = v3090;

    // 0x180ce2443: cmp r9, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x180ce244a: mov r13d, edi
    *(bytes<0>*)<sym> = t506;

    // 0x180ce244d: mov dword ptr [rbp - 0x2c], edi
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint32_t*)0x7fff001fee04 = t506;

    // 0x180ce2491: cmp r9, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x180ce2498: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3476;

    // 0x180ce24a1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3489;

    // 0x180ce24ad: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t509;
    *(uint8_t*)0x7fff001fed9e = t510;
    *(uint8_t*)0x7fff001fed9d = t511;
    *(uint8_t*)0x7fff001fed9c = t512;
    *(uint8_t*)0x7fff001fed9b = t513;
    *(uint8_t*)0x7fff001fed9a = t514;
    *(uint8_t*)0x7fff001fed99 = t515;
    *(uint64_t*)0x7fff001fed98 = v3502;

    // 0x180ce24bc: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t516;
    *(uint8_t*)0x7fff001fed96 = t517;
    *(uint8_t*)0x7fff001fed95 = t518;
    *(uint8_t*)0x7fff001fed94 = t519;
    *(uint8_t*)0x7fff001fed93 = t520;
    *(uint8_t*)0x7fff001fed92 = t521;
    *(uint8_t*)0x7fff001fed91 = t522;
    *(uint64_t*)0x7fff001fed90 = v3515;

    // 0x180ce24dd: mov eax, edi
    *(bytes<0>*)<sym> = t523;

    // 0x180ce24df: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = t523;

    // 0x180ce253d: movzx ecx, dl
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x180ce2540: and ecx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x180ce2542: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t527;
    *(uint8_t*)0x7fff001fedd6 = t528;
    *(uint8_t*)0x7fff001fedd5 = t529;
    *(uint8_t*)0x7fff001fedd4 = t530;
    *(uint8_t*)0x7fff001fedd3 = t531;
    *(uint8_t*)0x7fff001fedd2 = t532;
    *(uint8_t*)0x7fff001fedd1 = t533;
    *(uint64_t*)0x7fff001fedd0 = v3655;

    // 0x180ce2550: mov dword ptr [rbp - 0x1c], ebx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180ce2555: mov dword ptr [rbp - 0x24], eax
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180ce2561: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3706;

    // 0x180ce2583: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfa5bafcbb9c9df80;

    // 0x180ce25c7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd0ab84fda2e61ea0;

    // 0x180ce25ce: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180ce25de: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3601;

    // 0x180ce261b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4bd5df0338696421;

    // 0x180ce265c: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x180ce2676: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4055;

    // 0x180ce26f6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4212;

    // 0x180ce270e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x498fbcb0f1ec4370;

    // 0x180ce2753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6310535d6a0fd2b2;

    // 0x180ce279d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7210c1ddf2a46dee;

    // 0x180ce27a6: mov dword ptr [rbp - 0x14], esi
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180ce27d8: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4484;

    // 0x180ce27e8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4229;

    // 0x180ce2801: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4545;

    // 0x180ce2819: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4189;

    // 0x180ce281d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8dd87d9c819f6b92;

    // 0x180ce28d6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4797;

    // 0x180ce2938: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bd8f79e1cd4680c;

    // 0x180ce29b0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v5073;

    // 0x180ce2a02: mov eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t523;

    // 0x180ce2a08: movzx eax, al
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x180ce2a0b: mov edi, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t506;

    // 0x180ce2a0e: and edi, eax
    *(bytes<0>*)<sym> = t543;

    // 0x180ce2a5e: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t544;
    *(uint8_t*)0x7fff001fee46 = t545;
    *(uint8_t*)0x7fff001fee45 = t546;
    *(uint8_t*)0x7fff001fee44 = t547;
    *(uint8_t*)0x7fff001fee43 = t548;
    *(uint8_t*)0x7fff001fee42 = t549;
    *(uint8_t*)0x7fff001fee41 = t550;
    *(uint64_t*)0x7fff001fee40 = v5081;

    // 0x180ce2a62: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t551;
    *(uint8_t*)0x7fff001feeae = t552;
    *(uint8_t*)0x7fff001feead = t553;
    *(uint8_t*)0x7fff001feeac = t554;
    *(uint8_t*)0x7fff001feeab = t555;
    *(uint8_t*)0x7fff001feeaa = t556;
    *(uint8_t*)0x7fff001feea9 = t557;
    *(uint64_t*)0x7fff001feea8 = v5299;

    // 0x180ce2a67: mov qword ptr [r12 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = t558;
    *(uint8_t*)0x7fff001feeb6 = t559;
    *(uint8_t*)0x7fff001feeb5 = t560;
    *(uint8_t*)0x7fff001feeb4 = t561;
    *(uint8_t*)0x7fff001feeb3 = t562;
    *(uint8_t*)0x7fff001feeb2 = t563;
    *(uint8_t*)0x7fff001feeb1 = t564;
    *(uint64_t*)0x7fff001feeb0 = v5307;

    // 0x180ce2abf: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t565;
    *(uint8_t*)0x7fff001feebe = t566;
    *(uint8_t*)0x7fff001feebd = t567;
    *(uint8_t*)0x7fff001feebc = t568;
    *(uint8_t*)0x7fff001feebb = t569;
    *(uint8_t*)0x7fff001feeba = t570;
    *(uint8_t*)0x7fff001feeb9 = t571;
    *(uint64_t*)0x7fff001feeb8 = v5436;

    // 0x180ce2aef: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t572;
    *(uint8_t*)0x7fff001feec6 = t573;
    *(uint8_t*)0x7fff001feec5 = t574;
    *(uint8_t*)0x7fff001feec4 = t575;
    *(uint8_t*)0x7fff001feec3 = t576;
    *(uint8_t*)0x7fff001feec2 = t577;
    *(uint8_t*)0x7fff001feec1 = t578;
    *(uint64_t*)0x7fff001feec0 = v5489;

    // 0x180ce2b34: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t579;
    *(uint8_t*)0x7fff001fef66 = t580;
    *(uint8_t*)0x7fff001fef65 = t581;
    *(uint8_t*)0x7fff001fef64 = t582;
    *(uint8_t*)0x7fff001fef63 = t583;
    *(uint8_t*)0x7fff001fef62 = t584;
    *(uint8_t*)0x7fff001fef61 = t585;
    *(uint64_t*)0x7fff001fef60 = v5565;

    // 0x180ce2b66: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t586;
    *(uint8_t*)0x7fff001fef7e = t587;
    *(uint8_t*)0x7fff001fef7d = t588;
    *(uint8_t*)0x7fff001fef7c = t589;
    *(uint8_t*)0x7fff001fef7b = t590;
    *(uint8_t*)0x7fff001fef7a = t591;
    *(uint8_t*)0x7fff001fef79 = t592;
    *(uint64_t*)0x7fff001fef78 = v5606;

    // 0x180ce2bcb: mov qword ptr [r12 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v5716;

    // 0x180ce2c15: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t593;
    *(uint8_t*)0x7fff001fefc6 = t594;
    *(uint8_t*)0x7fff001fefc5 = t595;
    *(uint8_t*)0x7fff001fefc4 = t596;
    *(uint8_t*)0x7fff001fefc3 = t597;
    *(uint8_t*)0x7fff001fefc2 = t598;
    *(uint8_t*)0x7fff001fefc1 = t599;
    *(uint64_t*)0x7fff001fefc0 = v5781;

    // 0x180ce2c1d: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t600;
    *(uint8_t*)0x7fff001fefce = t601;
    *(uint8_t*)0x7fff001fefcd = t602;
    *(uint8_t*)0x7fff001fefcc = t603;
    *(uint8_t*)0x7fff001fefcb = t604;
    *(uint8_t*)0x7fff001fefca = t605;
    *(uint8_t*)0x7fff001fefc9 = t606;
    *(uint64_t*)0x7fff001fefc8 = v5789;

    // 0x180ce2c60: cmp rsi, rdx
    *(bytes<0>*)<sym> = t607;

    // 0x180ce2c63: adc r13d, 0
    *(bytes<0>*)<sym> = t608;

    // 0x180ce2ce3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t609;
    *(uint8_t*)0x7fff001fefde = t610;
    *(uint8_t*)0x7fff001fefdd = t611;
    *(uint8_t*)0x7fff001fefdc = t612;
    *(uint8_t*)0x7fff001fefdb = t613;
    *(uint8_t*)0x7fff001fefda = t614;
    *(uint8_t*)0x7fff001fefd9 = t615;
    *(uint64_t*)0x7fff001fefd8 = v6023;

    // 0x180ce2d17: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6076;

    // 0x1811f874f: push rbp
    *(uint8_t*)0x7fff001fee37 = t616;
    *(uint8_t*)0x7fff001fee36 = t617;
    *(uint8_t*)0x7fff001fee35 = t618;
    *(uint8_t*)0x7fff001fee34 = t619;
    *(uint8_t*)0x7fff001fee33 = t620;
    *(uint8_t*)0x7fff001fee32 = t621;
    *(uint8_t*)0x7fff001fee31 = t622;
    *(uint64_t*)0x7fff001fee30 = v6299;

    // 0x1811f876a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t623;
    *(uint8_t*)0x7fff001fed36 = t624;
    *(uint8_t*)0x7fff001fed35 = t625;
    *(uint8_t*)0x7fff001fed34 = t626;
    *(uint8_t*)0x7fff001fed33 = t627;
    *(uint8_t*)0x7fff001fed32 = t628;
    *(uint8_t*)0x7fff001fed31 = t629;
    *(uint64_t*)0x7fff001fed30 = v6328;

    // 0x1811f8779: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xe2;
    *(uint8_t*)0x7fff001fedee = 0xcf;
    *(uint8_t*)0x7fff001feded = 0x25;
    *(uint8_t*)0x7fff001fedec = 0x24;
    *(uint8_t*)0x7fff001fedeb = 0xe7;
    *(uint8_t*)0x7fff001fedea = 0x1a;
    *(uint8_t*)0x7fff001fede9 = 0xa5;
    *(uint64_t*)0x7fff001fede8 = v6341;

    // 0x1811f879a: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf64907891bdafa4a;

    // 0x1811f87ad: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x42b425790800f264;

    // 0x1811f87b4: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1811f87c1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x42b425790800f263;

    // 0x1811f87d0: mov r12d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x1811f87d3: shr r12d, 6
    *(bytes<0>*)<sym> = t631;

    // 0x1811f87da: and edx, 1
    *(bytes<0>*)<sym> = t632;

    // 0x1811f87dd: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t633;
    *(uint8_t*)0x7fff001fee26 = t634;
    *(uint8_t*)0x7fff001fee25 = t635;
    *(uint8_t*)0x7fff001fee24 = t636;
    *(uint8_t*)0x7fff001fee23 = t637;
    *(uint8_t*)0x7fff001fee22 = t638;
    *(uint8_t*)0x7fff001fee21 = t639;
    *(uint64_t*)0x7fff001fee20 = v6449;

    // 0x1811f87eb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t640;
    *(uint8_t*)0x7fff001fedae = t641;
    *(uint8_t*)0x7fff001fedad = t642;
    *(uint8_t*)0x7fff001fedac = t643;
    *(uint8_t*)0x7fff001fedab = t644;
    *(uint8_t*)0x7fff001fedaa = t645;
    *(uint8_t*)0x7fff001feda9 = t646;
    *(uint64_t*)0x7fff001feda8 = v6326;

    // 0x1811f8803: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v6354;

    // 0x1811f88a2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t647;
    *(uint8_t*)0x7fff001fed96 = t648;
    *(uint8_t*)0x7fff001fed95 = t649;
    *(uint8_t*)0x7fff001fed94 = t650;
    *(uint8_t*)0x7fff001fed93 = t651;
    *(uint8_t*)0x7fff001fed92 = t652;
    *(uint8_t*)0x7fff001fed91 = t653;
    *(uint64_t*)0x7fff001fed90 = v6674;

    // 0x1811f88b6: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t654;
    *(uint8_t*)0x7fff001fedf6 = t655;
    *(uint8_t*)0x7fff001fedf5 = t656;
    *(uint8_t*)0x7fff001fedf4 = t657;
    *(uint8_t*)0x7fff001fedf3 = t658;
    *(uint8_t*)0x7fff001fedf2 = t659;
    *(uint8_t*)0x7fff001fedf1 = t660;
    *(uint64_t*)0x7fff001fedf0 = v6565;

    // 0x1811f88df: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t661;
    *(uint8_t*)0x7fff001fedfe = t662;
    *(uint8_t*)0x7fff001fedfd = t663;
    *(uint8_t*)0x7fff001fedfc = t664;
    *(uint8_t*)0x7fff001fedfb = t665;
    *(uint8_t*)0x7fff001fedfa = t666;
    *(uint8_t*)0x7fff001fedf9 = t667;
    *(uint64_t*)0x7fff001fedf8 = v6650;

    // 0x1811f88f0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t668;
    *(uint8_t*)0x7fff001feda6 = t669;
    *(uint8_t*)0x7fff001feda5 = t670;
    *(uint8_t*)0x7fff001feda4 = t671;
    *(uint8_t*)0x7fff001feda3 = t672;
    *(uint8_t*)0x7fff001feda2 = t673;
    *(uint8_t*)0x7fff001feda1 = t674;
    *(uint64_t*)0x7fff001feda0 = v6776;

    // 0x1811f8936: cmp r14, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x1811f893c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6871;

    // 0x1811f89c0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t676;
    *(uint8_t*)0x7fff001fedb6 = t677;
    *(uint8_t*)0x7fff001fedb5 = t678;
    *(uint8_t*)0x7fff001fedb4 = t679;
    *(uint8_t*)0x7fff001fedb3 = t680;
    *(uint8_t*)0x7fff001fedb2 = t681;
    *(uint8_t*)0x7fff001fedb1 = t682;
    *(uint64_t*)0x7fff001fedb0 = v6886;

    // 0x1811f8a6e: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7240;

    // 0x1811f8a78: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7242;

    // 0x1811f8a7c: movzx ebx, al
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x1811f8ada: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t685;
    *(uint8_t*)0x7fff001fedce = t686;
    *(uint8_t*)0x7fff001fedcd = t687;
    *(uint8_t*)0x7fff001fedcc = t688;
    *(uint8_t*)0x7fff001fedcb = t689;
    *(uint8_t*)0x7fff001fedca = t690;
    *(uint8_t*)0x7fff001fedc9 = t691;
    *(uint64_t*)0x7fff001fedc8 = v7361;

    // 0x1811f8aeb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t692;
    *(uint8_t*)0x7fff001fed46 = t693;
    *(uint8_t*)0x7fff001fed45 = t694;
    *(uint8_t*)0x7fff001fed44 = t695;
    *(uint8_t*)0x7fff001fed43 = t696;
    *(uint8_t*)0x7fff001fed42 = t697;
    *(uint8_t*)0x7fff001fed41 = t698;
    *(uint64_t*)0x7fff001fed40 = v7382;

    // 0x1811f8aff: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t699;
    *(uint8_t*)0x7fff001fed8e = t700;
    *(uint8_t*)0x7fff001fed8d = t701;
    *(uint8_t*)0x7fff001fed8c = t702;
    *(uint8_t*)0x7fff001fed8b = t703;
    *(uint8_t*)0x7fff001fed8a = t704;
    *(uint8_t*)0x7fff001fed89 = t705;
    *(uint64_t*)0x7fff001fed88 = v7403;

    // 0x1811f8b13: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t706;
    *(uint8_t*)0x7fff001fee16 = t707;
    *(uint8_t*)0x7fff001fee15 = t708;
    *(uint8_t*)0x7fff001fee14 = t709;
    *(uint8_t*)0x7fff001fee13 = t710;
    *(uint8_t*)0x7fff001fee12 = t711;
    *(uint8_t*)0x7fff001fee11 = t712;
    *(uint64_t*)0x7fff001fee10 = v7424;

    // 0x1811f8b1b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7443;

    // 0x1811f8b25: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v7458;

    // 0x1811f8b56: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t713;
    *(uint8_t*)0x7fff001fed56 = t714;
    *(uint8_t*)0x7fff001fed55 = t715;
    *(uint8_t*)0x7fff001fed54 = t716;
    *(uint8_t*)0x7fff001fed53 = t717;
    *(uint8_t*)0x7fff001fed52 = t718;
    *(uint8_t*)0x7fff001fed51 = t719;
    *(uint64_t*)0x7fff001fed50 = v7508;

    // 0x1811f8b60: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t720;
    *(uint8_t*)0x7fff001fede6 = t721;
    *(uint8_t*)0x7fff001fede5 = t722;
    *(uint8_t*)0x7fff001fede4 = t723;
    *(uint8_t*)0x7fff001fede3 = t724;
    *(uint8_t*)0x7fff001fede2 = t725;
    *(uint8_t*)0x7fff001fede1 = t726;
    *(uint64_t*)0x7fff001fede0 = v7523;

    // 0x1811f8b68: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v7536;

    // 0x1811f8b73: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t727;
    *(uint8_t*)0x7fff001fed76 = t728;
    *(uint8_t*)0x7fff001fed75 = t729;
    *(uint8_t*)0x7fff001fed74 = t730;
    *(uint8_t*)0x7fff001fed73 = t731;
    *(uint8_t*)0x7fff001fed72 = t732;
    *(uint8_t*)0x7fff001fed71 = t733;
    *(uint64_t*)0x7fff001fed70 = v7549;

    // 0x1811f8b7e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t734;
    *(uint8_t*)0x7fff001fed6e = t735;
    *(uint8_t*)0x7fff001fed6d = t736;
    *(uint8_t*)0x7fff001fed6c = t737;
    *(uint8_t*)0x7fff001fed6b = t738;
    *(uint8_t*)0x7fff001fed6a = t739;
    *(uint8_t*)0x7fff001fed69 = t740;
    *(uint64_t*)0x7fff001fed68 = v7562;

    // 0x1811f8b8c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v7575;

    // 0x1811f8b9a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7588;

    // 0x1811f8ba5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t741;
    *(uint8_t*)0x7fff001fed4e = t742;
    *(uint8_t*)0x7fff001fed4d = t743;
    *(uint8_t*)0x7fff001fed4c = t744;
    *(uint8_t*)0x7fff001fed4b = t745;
    *(uint8_t*)0x7fff001fed4a = t746;
    *(uint8_t*)0x7fff001fed49 = t747;
    *(uint64_t*)0x7fff001fed48 = v7601;

    // 0x1811f8c75: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7749;

    // 0x1811f8cbc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t748;
    *(uint8_t*)0x7fff001fed86 = t749;
    *(uint8_t*)0x7fff001fed85 = t750;
    *(uint8_t*)0x7fff001fed84 = t751;
    *(uint8_t*)0x7fff001fed83 = t752;
    *(uint8_t*)0x7fff001fed82 = t753;
    *(uint8_t*)0x7fff001fed81 = t754;
    *(uint64_t*)0x7fff001fed80 = v7894;

    // 0x1811f8cc8: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t755;
    *(uint8_t*)0x7fff001fed66 = t756;
    *(uint8_t*)0x7fff001fed65 = t757;
    *(uint8_t*)0x7fff001fed64 = t758;
    *(uint8_t*)0x7fff001fed63 = t759;
    *(uint8_t*)0x7fff001fed62 = t760;
    *(uint8_t*)0x7fff001fed61 = t761;
    *(uint64_t*)0x7fff001fed60 = v7909;

    // 0x1811f8d13: cmp r11, rax
    *(bytes<0>*)<sym> = 0x19bd5c3d8e58f9e0;

    // 0x1811f8d3f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8054;

    // 0x1811f8d87: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t762;
    *(uint8_t*)0x7fff001fee1e = t763;
    *(uint8_t*)0x7fff001fee1d = t764;
    *(uint8_t*)0x7fff001fee1c = t765;
    *(uint8_t*)0x7fff001fee1b = t766;
    *(uint8_t*)0x7fff001fee1a = t767;
    *(uint8_t*)0x7fff001fee19 = t768;
    *(uint64_t*)0x7fff001fee18 = v8116;

    // 0x1811f8dad: movzx ecx, bl
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x1811f8db4: and r14d, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x1811f8e47: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t772;
    *(uint8_t*)0x7fff001fedfe = t773;
    *(uint8_t*)0x7fff001fedfd = t774;
    *(uint8_t*)0x7fff001fedfc = t775;
    *(uint8_t*)0x7fff001fedfb = t776;
    *(uint8_t*)0x7fff001fedfa = t777;
    *(uint8_t*)0x7fff001fedf9 = t778;
    *(uint64_t*)0x7fff001fedf8 = v8341;

    // 0x1811f8e93: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t779;
    *(uint8_t*)0x7fff001fedf6 = t780;
    *(uint8_t*)0x7fff001fedf5 = t781;
    *(uint8_t*)0x7fff001fedf4 = t782;
    *(uint8_t*)0x7fff001fedf3 = t783;
    *(uint8_t*)0x7fff001fedf2 = t784;
    *(uint8_t*)0x7fff001fedf1 = t785;
    *(uint64_t*)0x7fff001fedf0 = v8462;

    // 0x1811f8ebe: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t786;
    *(uint8_t*)0x7fff001fee46 = t787;
    *(uint8_t*)0x7fff001fee45 = t788;
    *(uint8_t*)0x7fff001fee44 = t789;
    *(uint8_t*)0x7fff001fee43 = t790;
    *(uint8_t*)0x7fff001fee42 = t791;
    *(uint8_t*)0x7fff001fee41 = t792;
    *(uint64_t*)0x7fff001fee40 = v8470;

    // 0x1811f8ec2: mov qword ptr [r13 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t793;
    *(uint8_t*)0x7fff001feeae = t794;
    *(uint8_t*)0x7fff001feead = t795;
    *(uint8_t*)0x7fff001feeac = t796;
    *(uint8_t*)0x7fff001feeab = t797;
    *(uint8_t*)0x7fff001feeaa = t798;
    *(uint8_t*)0x7fff001feea9 = t799;
    *(uint64_t*)0x7fff001feea8 = v8487;

    // 0x1811f8ec6: mov qword ptr [r13 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = t800;
    *(uint8_t*)0x7fff001feeb6 = t801;
    *(uint8_t*)0x7fff001feeb5 = t802;
    *(uint8_t*)0x7fff001feeb4 = t803;
    *(uint8_t*)0x7fff001feeb3 = t804;
    *(uint8_t*)0x7fff001feeb2 = t805;
    *(uint8_t*)0x7fff001feeb1 = t806;
    *(uint64_t*)0x7fff001feeb0 = v8506;

    // 0x1811f8ef3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8585;

    // 0x1811f8f33: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t807;
    *(uint8_t*)0x7fff001fee26 = t808;
    *(uint8_t*)0x7fff001fee25 = t809;
    *(uint8_t*)0x7fff001fee24 = t810;
    *(uint8_t*)0x7fff001fee23 = t811;
    *(uint8_t*)0x7fff001fee22 = t812;
    *(uint8_t*)0x7fff001fee21 = t813;
    *(uint64_t*)0x7fff001fee20 = v8649;

    // 0x1811f8f4b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t814;
    *(uint8_t*)0x7fff001fee0e = t815;
    *(uint8_t*)0x7fff001fee0d = t816;
    *(uint8_t*)0x7fff001fee0c = t817;
    *(uint8_t*)0x7fff001fee0b = t818;
    *(uint8_t*)0x7fff001fee0a = t819;
    *(uint8_t*)0x7fff001fee09 = t820;
    *(uint64_t*)0x7fff001fee08 = v8682;

    // 0x1811f8f93: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t821;
    *(uint8_t*)0x7fff001fee16 = t822;
    *(uint8_t*)0x7fff001fee15 = t823;
    *(uint8_t*)0x7fff001fee14 = t824;
    *(uint8_t*)0x7fff001fee13 = t825;
    *(uint8_t*)0x7fff001fee12 = t826;
    *(uint8_t*)0x7fff001fee11 = t827;
    *(uint64_t*)0x7fff001fee10 = v8699;

    // 0x1811f8fc9: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t828;
    *(uint8_t*)0x7fff001feebe = t829;
    *(uint8_t*)0x7fff001feebd = t830;
    *(uint8_t*)0x7fff001feebc = t831;
    *(uint8_t*)0x7fff001feebb = t832;
    *(uint8_t*)0x7fff001feeba = t833;
    *(uint8_t*)0x7fff001feeb9 = t834;
    *(uint64_t*)0x7fff001feeb8 = v8861;

    // 0x1811f906c: mov qword ptr [r13 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t835;
    *(uint8_t*)0x7fff001feec6 = t836;
    *(uint8_t*)0x7fff001feec5 = t837;
    *(uint8_t*)0x7fff001feec4 = t838;
    *(uint8_t*)0x7fff001feec3 = t839;
    *(uint8_t*)0x7fff001feec2 = t840;
    *(uint8_t*)0x7fff001feec1 = t841;
    *(uint64_t*)0x7fff001feec0 = v9071;

    // 0x1811f9096: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t842;
    *(uint8_t*)0x7fff001fef3e = t843;
    *(uint8_t*)0x7fff001fef3d = t844;
    *(uint8_t*)0x7fff001fef3c = t845;
    *(uint8_t*)0x7fff001fef3b = t846;
    *(uint8_t*)0x7fff001fef3a = t847;
    *(uint8_t*)0x7fff001fef39 = t848;
    *(uint64_t*)0x7fff001fef38 = v9106;

    // 0x1811f90a1: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t849;
    *(uint8_t*)0x7fff001fef66 = t850;
    *(uint8_t*)0x7fff001fef65 = t851;
    *(uint8_t*)0x7fff001fef64 = t852;
    *(uint8_t*)0x7fff001fef63 = t853;
    *(uint8_t*)0x7fff001fef62 = t854;
    *(uint8_t*)0x7fff001fef61 = t855;
    *(uint64_t*)0x7fff001fef60 = v9121;

    // 0x1811f90af: mov qword ptr [r13 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t856;
    *(uint8_t*)0x7fff001fef7e = t857;
    *(uint8_t*)0x7fff001fef7d = t858;
    *(uint8_t*)0x7fff001fef7c = t859;
    *(uint8_t*)0x7fff001fef7b = t860;
    *(uint8_t*)0x7fff001fef7a = t861;
    *(uint8_t*)0x7fff001fef79 = t862;
    *(uint64_t*)0x7fff001fef78 = v9134;

    // 0x1811f9119: mov qword ptr [r13 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9276;

    // 0x1811f9143: mov qword ptr [r13 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t863;
    *(uint8_t*)0x7fff001fefc6 = t864;
    *(uint8_t*)0x7fff001fefc5 = t865;
    *(uint8_t*)0x7fff001fefc4 = t866;
    *(uint8_t*)0x7fff001fefc3 = t867;
    *(uint8_t*)0x7fff001fefc2 = t868;
    *(uint8_t*)0x7fff001fefc1 = t869;
    *(uint64_t*)0x7fff001fefc0 = v9305;

    // 0x1811f914a: mov qword ptr [r13 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t870;
    *(uint8_t*)0x7fff001fefce = t871;
    *(uint8_t*)0x7fff001fefcd = t872;
    *(uint8_t*)0x7fff001fefcc = t873;
    *(uint8_t*)0x7fff001fefcb = t874;
    *(uint8_t*)0x7fff001fefca = t875;
    *(uint8_t*)0x7fff001fefc9 = t876;
    *(uint64_t*)0x7fff001fefc8 = v9318;

    // 0x1811f91a2: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t877;
    *(uint8_t*)0x7fff001fefde = t878;
    *(uint8_t*)0x7fff001fefdd = t879;
    *(uint8_t*)0x7fff001fefdc = t880;
    *(uint8_t*)0x7fff001fefdb = t881;
    *(uint8_t*)0x7fff001fefda = t882;
    *(uint8_t*)0x7fff001fefd9 = t883;
    *(uint64_t*)0x7fff001fefd8 = v9412;

    // 0x1811f91ad: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v9431;

    // 0x1803acde2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1803acde7;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    *(bytes<0>*)<sym> = t891;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t892;

    // 0x1803acdef: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1803acdf4;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t893;
    *(uint8_t*)0x7fff001feff6 = t894;
    *(uint8_t*)0x7fff001feff5 = t895;
    *(uint8_t*)0x7fff001feff4 = t896;
    *(uint8_t*)0x7fff001feff3 = t897;
    *(uint8_t*)0x7fff001feff2 = t898;
    *(uint8_t*)0x7fff001feff1 = t899;
    *(uint64_t*)0x7fff001feff0 = v9639;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t900;
    *(uint8_t*)0x7fff001fefee = t901;
    *(uint8_t*)0x7fff001fefed = t902;
    *(uint8_t*)0x7fff001fefec = t903;
    *(uint8_t*)0x7fff001fefeb = t904;
    *(uint8_t*)0x7fff001fefea = t905;
    *(uint8_t*)0x7fff001fefe9 = t906;
    *(uint64_t*)0x7fff001fefe8 = v9643;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t907;
    *(uint8_t*)0x7fff001fefe6 = t908;
    *(uint8_t*)0x7fff001fefe5 = t909;
    *(uint8_t*)0x7fff001fefe4 = t910;
    *(uint8_t*)0x7fff001fefe3 = t911;
    *(uint8_t*)0x7fff001fefe2 = t912;
    *(uint8_t*)0x7fff001fefe1 = t913;
    *(uint64_t*)0x7fff001fefe0 = v9653;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t914;
    *(uint8_t*)0x7fff001fefde = t915;
    *(uint8_t*)0x7fff001fefdd = t916;
    *(uint8_t*)0x7fff001fefdc = t917;
    *(uint8_t*)0x7fff001fefdb = t918;
    *(uint8_t*)0x7fff001fefda = t919;
    *(uint8_t*)0x7fff001fefd9 = t920;
    *(uint64_t*)0x7fff001fefd8 = v9659;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t921;
    *(uint8_t*)0x7fff001fefd6 = t922;
    *(uint8_t*)0x7fff001fefd5 = t923;
    *(uint8_t*)0x7fff001fefd4 = t924;
    *(uint8_t*)0x7fff001fefd3 = t925;
    *(uint8_t*)0x7fff001fefd2 = t926;
    *(uint8_t*)0x7fff001fefd1 = t927;
    *(uint64_t*)0x7fff001fefd0 = v9616;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t928;
    *(uint8_t*)0x7fff001fefce = t929;
    *(uint8_t*)0x7fff001fefcd = t930;
    *(uint8_t*)0x7fff001fefcc = t931;
    *(uint8_t*)0x7fff001fefcb = t932;
    *(uint8_t*)0x7fff001fefca = t933;
    *(uint8_t*)0x7fff001fefc9 = t934;
    *(uint64_t*)0x7fff001fefc8 = v9651;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xc81c892fb47dc32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xc81c892fb47dc32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;
```
