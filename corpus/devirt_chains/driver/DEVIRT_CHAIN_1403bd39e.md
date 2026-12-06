# Devirtualized pseudocode — chain driver_1403bd39e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd39e` |
| seed | `0xfb1c71032d9e4f64` |
| insns_emulated | `3584` |
| expected_insns | `1140` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd8c4ef812ce86e12` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1081 |
| raw mem_writes | 6099 |
| stmts after lifting | 2554 |
| constant-only writes before fold | 1257 |
| constant-only writes after fold  | 1257 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xe975efdd1c8f1a34
   rcx = 0x82beaab998b4d6f8
   rdx = 0xd8c4ef812ce85bac
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd8c4ef812ce86e14
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2820)
    t2 = (v2830 - v2794)
    t3 = (v2842 + v2832)
    t4 = (v2850 * v2828)
    t5 = (v2904 + v2794)
    t6 = (v2906 + v2813)
    t7 = (v2933 - v2794)
    t8 = (v2852 + v2935)
    t9 = (v2943 - v2865)
   t10 = (v2865 + v2914)
   t11 = (v3214 + v2832)
   t12 = (v3222 * v2869)
   t13 = (v3214 + v2935)
   t14 = (v3230 - v3226)
   t15 = (v3205 + v2794)
   t16 = (v3246 + v3226)
   t17 = (v3254 + v3262)
   t18 = (v3328 + v2832)
   t19 = (v3336 * v2869)
   t20 = (v3319 + v3338)
   t21 = (v3344 - v3351)
   t22 = (v3367 + v3359)
   t23 = (v3328 + v2935)
   t24 = (v3439 - v3338)
   t25 = (v3447 - v3416)
   t26 = (v3351 + v2794)
   t27 = (v3463 + v3416)
   t28 = (v3471 + v3479)
   t29 = (v3567 + v2832)
   t30 = (v3575 * v3224)
   t31 = (v3567 + v2935)
   t32 = (v3581 - v3577)
   t33 = (v3558 + v2794)
   t34 = (v3597 + v3577)
   t35 = (v3605 + v3613)
   t36 = (v2832 + v3651)
   t37 = (v3651 + v2935)
   t38 = (v3659 * v3224)
   t39 = (v3667 - v3675)
   t40 = (v3642 + v2794)
   t41 = (v3689 + v3675)
   t42 = (v3708 + v3716)
   t43 = (v3853 * v3679)
   t44 = (v3869 - v3855)
   t45 = (v3885 + v3855)
   t46 = (v3893 + v3901)
   t47 = (v3932 * v3679)
   t48 = (v3940 + v3915)
   t49 = (v3861 - v3957)
   t50 = (v3965 + v3930)
   t51 = (v3957 + v3833)
   t52 = (v3998 - v3990)
   t53 = (v4000 + v3983)
   t54 = (v4008 - v4018)
   t55 = (v4030 + v4022)
   t56 = (v3973 - v4018)
   t57 = (v3990 + v4018)
   t58 = (v4078 - v4040)
   t59 = (v4086 + v4040)
   t60 = (v4102 + v4110)
   t61 = (v4142 * v3944)
   t62 = (v4132 - v4150)
   t63 = (v4162 + v4154)
   t64 = (v4154 - v4172)
   t65 = (v4296 + v4289)
   t66 = (v4304 + v4314)
   t67 = (v4338 + v4150)
   t68 = (v4331 - v4340)
   t69 = (v4348 - v4172)
   t70 = (v4373 - v4369)
   t71 = (v4389 + v4381)
   t72 = (v4150 + v4130)
   t73 = (v4399 + v4172)
   t74 = (v4407 + v4369)
   t75 = (v4415 + v4434)
   t76 = zext<?>(v5010)
   t77 = (v5097 | v4918)
   t78 = (v5108 * v5106)
   t79 = (v5442 ^ v5438)
   t80 = (v5444 * v5438)
   t81 = (v5455 >> 0x3c)
   t82 = (v5483 >> 0x18)
   t83 = zext<?>(v5494)
   t84 = (v5487 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t85 = (v5526 ^ v5524)
   t86 = (v5528 * v5524)
   t87 = (v5539 >> 0x3c)
   t88 = (v5548 >> 0x18)
   t89 = zext<?>(v5559)
   t90 = (v5552 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
   t91 = (v5497 ^ v5451)
   t92 = (v5569 * v5438)
   t93 = (v5562 ^ v5535)
   t94 = (v5580 * v5524)
   t95 = (v5099 * v5591)
   t96 = (v5599 + v5593)
   t97 = (v5662 + v5641)
   t98 = (v5576 ^ v5587)
   t99 = concat(0x0, ((v5700 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5704)
  t101 = (v5718 ^ v5714)
  t102 = (v5720 * v5714)
  t103 = (v5731 >> 0x3c)
  t104 = (v5740 >> 0x18)
  t105 = zext<?>(v5751)
  t106 = (v5744 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t107 = (v5754 ^ v5727)
  t108 = (v5761 * v5714)
  t109 = (v5768 ^ v5587)
  t110 = concat(extract<63:8>(v5440), ((v5787 == 1) ? 0x1 : 0x0))
  t111 = (v5797 ^ v5795)
  t112 = (v5799 * v5795)
  t113 = (v5810 >> 0x3c)
  t114 = (v5819 >> 0x18)
  t115 = zext<?>(v5830)
  t116 = (v5823 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
  t117 = (v5833 ^ v5806)
  t118 = (v5840 * v5795)
  t119 = concat(extract<63:8>(v5851), (((v5700 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v5851), ((((v5700 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)) & 0x1))
  t121 = (v5847 ^ v5587)
  t122 = concat(0x0, ((v5889 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5893)
  t124 = (v5905 ^ v5903)
  t125 = (v5907 * v5903)
  t126 = (v5918 >> 0x3c)
  t127 = (v5927 >> 0x18)
  t128 = zext<?>(v5938)
  t129 = (v5931 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t130 = (v5941 ^ v5914)
  t131 = (v5948 * v5903)
  t132 = (v5955 ^ v5587)
  t133 = (v5641 + v5959)
  t134 = (v5977 - v5676)
  t135 = (v5998 + v5990)
  t136 = zext<?>(v6009)
  t137 = zext<?>(v6012)
  t138 = (v6000 * v6013)
  t139 = (v5676 + v6031)
  t140 = (v6048 - v6035)
  t141 = (v6062 ^ v6058)
  t142 = (v6064 * v6058)
  t143 = (v6075 >> 0x3c)
  t144 = (v6114 >> 0x20)
  t145 = zext<?>(v6125)
  t146 = (v6118 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
  t147 = (v6135 + v6050)
  t148 = (v6147 ^ v6145)
  t149 = (v6149 * v6145)
  t150 = (v6160 >> 0x3c)
  t151 = (v6169 >> 0x20)
  t152 = zext<?>(v6180)
  t153 = (v6173 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
  t154 = (v6128 ^ v6071)
  t155 = (v6190 * v6058)
  t156 = (v6183 ^ v6156)
  t157 = (v6201 * v6145)
  t158 = (v6197 ^ v6208)
  t159 = concat(0x0, ((v6262 == 1) ? 0x1 : 0x0))
  t160 = (v6268 ^ v6266)
  t161 = (v6270 * v6266)
  t162 = (v6281 >> 0x3c)
  t163 = (v6290 >> 0x20)
  t164 = zext<?>(v6301)
  t165 = (v6294 >> (zext<64>(extract<7:0>(v6283)) & 0x3f))
  t166 = (v6304 ^ v6277)
  t167 = (v6311 * v6266)
  t168 = (v6318 ^ v6208)
  t169 = concat(0x0, ((v6337 == 1) ? 0x1 : 0x0))
  t170 = (v6347 ^ v6345)
  t171 = (v6349 * v6345)
  t172 = (v6360 >> 0x3c)
  t173 = (v6369 >> 0x20)
  t174 = zext<?>(v6380)
  t175 = (v6373 >> (zext<64>(extract<7:0>(v6362)) & 0x3f))
  t176 = (v6383 ^ v6356)
  t177 = (v6390 * v6345)
  t178 = zext<?>(v6401)
  t179 = concat(extract<63:8>(v6402), (((v6262 == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v6402), ((((v6262 == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)) & 0x1))
  t181 = (v6397 ^ v6208)
  t182 = concat(0x0, ((v6440 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6444)
  t184 = (v6456 ^ v6454)
  t185 = (v6458 * v6454)
  t186 = (v6469 >> 0x3c)
  t187 = (v6478 >> 0x20)
  t188 = zext<?>(v6489)
  t189 = (v6482 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
  t190 = (v6492 ^ v6465)
  t191 = (v6499 * v6454)
  t192 = (v6506 ^ v6208)
  t193 = (v5641 + v6510)
  t194 = (v6528 - v5676)
  t195 = (v6536 - v6031)
  t196 = (v6544 - v6236)
  t197 = (v6560 + v6552)
  t198 = (v6570 + v2988)
  t199 = (v6580 + v6035)
  t200 = (v6588 + v6236)
  t201 = (v6606 + v6604)
  t202 = zext<?>(v6617)
  t203 = zext<?>(v6620)
  t204 = (v6562 * v6621)
  t205 = (v6608 + v6628)
  t206 = zext<?>(v6653)
  t207 = zext<?>(v6656)
  t208 = (v6657 + v6657)
  t209 = (v6651 + v6672)
  t210 = (v6674 - v6664)
  t211 = (v6676 & v6714)
  t212 = (v6678 & v6714)
  t213 = (v6732 - v6707)
  t214 = (v6751 | v6013)
  t215 = (v6764 | v6753)
  t216 = (v6734 * v6771)
  t217 = (v6793 >> 0x26)
  t218 = (v6651 >> 0x25)
  t219 = zext<?>(v6809)
  t220 = concat(0x0, (((~(v6826) & ~(v6830)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6834)
  t222 = zext<?>(v6850)
  t223 = zext<?>(v6859)
  t224 = (v6789 + v6707)
  t225 = zext<?>(v6876)
  t226 = (v6877 << 0x26)
  t227 = (v6723 - v6868)
  t228 = (v6892 + v6885)
  t229 = (v6908 * v6730)
  t230 = (v6910 - v6868)
  t231 = (v6920 - v6916)
  t232 = (v6916 + v6868)
  t233 = (v6928 * v6621)
  t234 = (v6936 + v6944)
  t235 = (v6963 | v6753)
  t236 = (v6988 * v6990)
  t237 = (v6990 - v6996)
  t238 = (v6998 * v6970)
  t239 = (v6992 - v6996)
  t240 = (v6996 + v7006)
  t241 = (v7010 - v7006)
  t242 = (v7026 * v6621)
  t243 = (v7045 + v7018)
  t244 = (v7057 * v7059)
  t245 = (v7061 * v6621)
  t246 = (v7065 + v7059)
  t247 = zext<?>(v7128)
  t248 = concat(extract<63:8>(v7129), (((v6440 == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v7129), ((((v6440 == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)) & 0x1))
  t250 = zext<?>(v7174)
  t251 = concat(extract<63:8>(v7175), (((v5889 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)))
  t252 = concat(extract<63:8>(v7175), ((((v5889 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)) & 0x1))
  t253 = zext<?>(v7192)
  t254 = zext<?>(v7195)
  t255 = zext<?>(v7198)
  t256 = zext<?>(v7206)
  t257 = zext<?>(v7242)
  t258 = zext<?>(v7245)
  t259 = zext<?>(v7260)
  t260 = zext<?>(v7268)
  t261 = (v7280 * v7112)
  t262 = extract<127:64>((zext<?>(v7280) * 0x87e03aed17e03e64))
  t263 = (v7282 + v3757)
  t264 = ((v7287 + v3776) + zext<?>(v7297))
  t265 = concat(extract<63:8>(v7683), 0x0)
  t266 = (v7798 | v7800)
  t267 = (v7809 - v7791)
  t268 = (v7811 * v7802)
  t269 = (v7819 + v7791)
  t270 = (v7855 * v7863)
  t271 = -(v7865)
  t272 = (v7883 + v7865)
  t273 = -(v7887)
  t274 = (v7897 + v7917)
  t275 = (v7935 | v7937)
  t276 = (v7925 * v7939)
  t277 = (v7905 + v7946)
  t278 = (v7907 - v7946)
  t279 = (v7950 + v7982)
  t280 = (v8025 * v8027)
  t281 = (v8029 * v7800)
  t282 = (v8033 + v8027)
  t283 = (v8056 * v8058)
  t284 = (v8060 * v7800)
  t285 = (v8064 + v8058)
  t286 = (v8087 + v2796)
  t287 = (v8089 - v2794)
  t288 = (v8097 * v7802)
  t289 = (v8105 + v2914)
  t290 = (v7844 | v7863)
  t291 = (v8135 * v8137)
  t292 = (v8143 * v8137)
  t293 = (v8137 - v8149)
  t294 = (v8128 * v8151)
  t295 = (v8163 + v8149)
  t296 = (v8139 - v8165)
  t297 = (v8173 * v7939)
  t298 = (v8185 - v8165)
  t299 = (v8187 - v8181)
  t300 = (v8145 - v8165)
  t301 = (v8203 - v8181)
  t302 = (v8181 + v8165)
  t303 = (v8211 - v8227)
  t304 = (v8219 + v8227)
  t305 = (v8231 * v7800)
  t306 = (v8239 + v8247)
  t307 = (v8332 - v8324)
  t308 = (v8342 + v8334)
  t309 = (v8344 * v7933)
  t310 = (v8352 + v8356)
  t311 = (v8358 + v8324)
  t312 = (v8368 - v8360)
  t313 = (v8378 + v8352)
  t314 = (v8394 + v8386)
  t315 = (v8370 * v7800)
  t316 = (v8396 + v8404)
  t317 = (v8429 + v6510)
  t318 = (v8458 * v8466)
  t319 = (v8474 * v8466)
  t320 = (v8486 + v8482)
  t321 = (v8482 - v8496)
  t322 = (v8510 + v8508)
  t323 = (v8512 * v7800)
  t324 = (v8468 + v3066)
  t325 = (v8524 + v8496)
  t326 = (v8532 + v8520)
  t327 = (v8548 + v8540)
  t328 = (v8550 + v7622)
  t329 = zext<?>(v8622)
  t330 = (v8709 * v8707)
  t331 = (v8715 >> 0x20)
  t332 = (v8724 >> 0x3c)
  t333 = (v8717 >> (zext<64>(extract<7:0>(v8726)) & 0x3f))
  t334 = (v8733 ^ v8711)
  t335 = (v8740 * v8707)
  t336 = (v8747 ^ v8705)
  t337 = concat(extract<63:8>(v8645), 0x0)
  t338 = (v8762 * v8751)
  t339 = (v8768 ^ v8705)
  t340 = (v8770 ^ v8764)
  t341 = (v8784 * v8751)
  t342 = (v8790 - v8786)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v2796)
  t428 = extract<55:48>(v2796)
  t429 = extract<47:40>(v2796)
  t430 = extract<39:32>(v2796)
  t431 = extract<31:24>(v2796)
  t432 = extract<23:16>(v2796)
  t433 = extract<15:8>(v2796)
  t434 = (extract<31:0>(v2796) >> 0x1f)
  t435 = extract<63:56>(v2914)
  t436 = extract<55:48>(v2914)
  t437 = extract<47:40>(v2914)
  t438 = extract<39:32>(v2914)
  t439 = extract<31:24>(v2914)
  t440 = extract<23:16>(v2914)
  t441 = extract<15:8>(v2914)
  t442 = extract<63:56>(v3001)
  t443 = extract<55:48>(v3001)
  t444 = extract<47:40>(v3001)
  t445 = extract<39:32>(v3001)
  t446 = extract<31:24>(v3001)
  t447 = extract<23:16>(v3001)
  t448 = extract<15:8>(v3001)
  t449 = extract<63:56>(v3014)
  t450 = extract<55:48>(v3014)
  t451 = extract<47:40>(v3014)
  t452 = extract<39:32>(v3014)
  t453 = extract<31:24>(v3014)
  t454 = extract<23:16>(v3014)
  t455 = extract<15:8>(v3014)
  t456 = extract<63:56>(v3040)
  t457 = extract<55:48>(v3040)
  t458 = extract<47:40>(v3040)
  t459 = extract<39:32>(v3040)
  t460 = extract<31:24>(v3040)
  t461 = extract<23:16>(v3040)
  t462 = extract<15:8>(v3040)
  t463 = extract<63:56>(v3053)
  t464 = extract<55:48>(v3053)
  t465 = extract<47:40>(v3053)
  t466 = extract<39:32>(v3053)
  t467 = extract<31:24>(v3053)
  t468 = extract<23:16>(v3053)
  t469 = extract<15:8>(v3053)
  t470 = extract<63:56>(v3105)
  t471 = extract<55:48>(v3105)
  t472 = extract<47:40>(v3105)
  t473 = extract<39:32>(v3105)
  t474 = extract<31:24>(v3105)
  t475 = extract<23:16>(v3105)
  t476 = extract<15:8>(v3105)
  t477 = extract<63:56>(v3131)
  t478 = extract<55:48>(v3131)
  t479 = extract<47:40>(v3131)
  t480 = extract<39:32>(v3131)
  t481 = extract<31:24>(v3131)
  t482 = extract<23:16>(v3131)
  t483 = extract<15:8>(v3131)
  t484 = extract<63:56>(v3144)
  t485 = extract<55:48>(v3144)
  t486 = extract<47:40>(v3144)
  t487 = extract<39:32>(v3144)
  t488 = extract<31:24>(v3144)
  t489 = extract<23:16>(v3144)
  t490 = extract<15:8>(v3144)
  t491 = extract<63:56>(v3157)
  t492 = extract<55:48>(v3157)
  t493 = extract<47:40>(v3157)
  t494 = extract<39:32>(v3157)
  t495 = extract<31:24>(v3157)
  t496 = extract<23:16>(v3157)
  t497 = extract<15:8>(v3157)
  t498 = extract<63:56>(v3170)
  t499 = extract<55:48>(v3170)
  t500 = extract<47:40>(v3170)
  t501 = extract<39:32>(v3170)
  t502 = extract<31:24>(v3170)
  t503 = extract<23:16>(v3170)
  t504 = extract<15:8>(v3170)
  t505 = extract<63:56>(v3627)
  t506 = extract<55:48>(v3627)
  t507 = extract<47:40>(v3627)
  t508 = extract<39:32>(v3627)
  t509 = extract<31:24>(v3627)
  t510 = extract<23:16>(v3627)
  t511 = extract<15:8>(v3627)
  t512 = extract<63:56>(v2794)
  t513 = extract<55:48>(v2794)
  t514 = extract<47:40>(v2794)
  t515 = extract<39:32>(v2794)
  t516 = extract<31:24>(v2794)
  t517 = extract<23:16>(v2794)
  t518 = extract<15:8>(v2794)
  t519 = extract<63:56>(v3679)
  t520 = extract<55:48>(v3679)
  t521 = extract<47:40>(v3679)
  t522 = extract<39:32>(v3679)
  t523 = extract<31:24>(v2820)
  t524 = extract<23:16>(v2820)
  t525 = extract<15:8>(v2820)
  t526 = extract<63:56>(v4438)
  t527 = extract<55:48>(v4438)
  t528 = extract<47:40>(v4438)
  t529 = extract<39:32>(v4438)
  t530 = extract<31:24>(v4438)
  t531 = extract<23:16>(v4438)
  t532 = extract<15:8>(v4438)
  t533 = (0x1 & v2820)
  t534 = extract<63:56>(v5011)
  t535 = extract<55:48>(v5011)
  t536 = extract<47:40>(v5011)
  t537 = extract<39:32>(v5011)
  t538 = extract<31:24>(v5010)
  t539 = extract<23:16>(v5010)
  t540 = extract<15:8>(v5010)
  t541 = extract<63:56>(v5110)
  t542 = extract<55:48>(v5110)
  t543 = extract<47:40>(v5110)
  t544 = extract<39:32>(v5110)
  t545 = extract<31:24>(v5110)
  t546 = extract<23:16>(v5110)
  t547 = extract<15:8>(v5110)
  t548 = extract<31:0>(v5457)
  t549 = extract<31:0>(v5541)
  t550 = (v5678 - v5685)
  t551 = extract<31:0>(v5702)
  t552 = ((v5700 == 1) ? 0x1 : 0x0)
  t553 = extract<31:0>(v5733)
  t554 = (v5772 - v5779)
  t555 = ((v5787 == 1) ? 0x1 : 0x0)
  t556 = extract<31:0>(v5812)
  t557 = (v5867 - v5874)
  t558 = extract<31:0>(v5891)
  t559 = ((v5889 == 1) ? 0x1 : 0x0)
  t560 = extract<31:0>(v5920)
  t561 = extract<63:56>(v5959)
  t562 = extract<55:48>(v5959)
  t563 = extract<47:40>(v5959)
  t564 = extract<39:32>(v5959)
  t565 = extract<31:24>(v5959)
  t566 = extract<23:16>(v5959)
  t567 = extract<15:8>(v5959)
  t568 = extract<63:56>(v5676)
  t569 = extract<55:48>(v5676)
  t570 = extract<47:40>(v5676)
  t571 = extract<39:32>(v5676)
  t572 = extract<31:24>(v5676)
  t573 = extract<23:16>(v5676)
  t574 = extract<15:8>(v5676)
  t575 = ((((v5700 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)) & 0x1)
  t576 = zext<?>(v6008)
  t577 = (v6009 & v5893)
  t578 = extract<63:56>(v6013)
  t579 = extract<55:48>(v6013)
  t580 = extract<47:40>(v6013)
  t581 = extract<39:32>(v6013)
  t582 = extract<31:24>(v6012)
  t583 = extract<23:16>(v6012)
  t584 = extract<15:8>(v6012)
  t585 = extract<63:56>(v6035)
  t586 = extract<55:48>(v6035)
  t587 = extract<47:40>(v6035)
  t588 = extract<39:32>(v6035)
  t589 = extract<31:24>(v6035)
  t590 = extract<23:16>(v6035)
  t591 = extract<15:8>(v6035)
  t592 = extract<31:0>(v6077)
  t593 = extract<31:0>(v6162)
  t594 = (v6240 - v6247)
  t595 = extract<31:0>(v6283)
  t596 = (v6322 - v6329)
  t597 = ((v6337 == 1) ? 0x1 : 0x0)
  t598 = extract<31:0>(v6362)
  t599 = extract<31:0>(v6264)
  t600 = (v6418 - v6425)
  t601 = extract<31:0>(v6442)
  t602 = ((v6440 == 1) ? 0x1 : 0x0)
  t603 = extract<31:0>(v6471)
  t604 = extract<63:56>(v6510)
  t605 = extract<55:48>(v6510)
  t606 = extract<47:40>(v6510)
  t607 = extract<39:32>(v6510)
  t608 = extract<31:24>(v6510)
  t609 = extract<23:16>(v6510)
  t610 = extract<15:8>(v6510)
  t611 = ((((v6262 == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)) & 0x1)
  t612 = zext<?>(v6616)
  t613 = (v6617 & v6444)
  t614 = extract<63:56>(v6632)
  t615 = extract<55:48>(v6632)
  t616 = extract<47:40>(v6632)
  t617 = extract<39:32>(v6632)
  t618 = extract<31:24>(v6632)
  t619 = extract<23:16>(v6632)
  t620 = extract<15:8>(v6632)
  t621 = extract<31:0>(v6651)
  t622 = (v6653 & 0xae3ba4e7)
  t623 = extract<63:56>(v6771)
  t624 = extract<55:48>(v6771)
  t625 = extract<47:40>(v6771)
  t626 = extract<39:32>(v6771)
  t627 = extract<31:24>(v6771)
  t628 = extract<23:16>(v6771)
  t629 = extract<15:8>(v6771)
  t630 = (extract<31:0>(v6802) & 0x38b879c)
  t631 = (v6723 - v6716)
  t632 = (extract<31:0>(v6832) | v6809)
  t633 = (v6716 - v6672)
  t634 = (extract<31:0>(v6795) + zext<?>(v6844))
  t635 = (v6850 - v6834)
  t636 = (v6859 + 0x3c5c3ce)
  t637 = extract<63:56>(v6970)
  t638 = extract<55:48>(v6970)
  t639 = extract<47:40>(v6970)
  t640 = extract<39:32>(v6970)
  t641 = extract<31:24>(v6970)
  t642 = extract<23:16>(v6970)
  t643 = extract<15:8>(v6970)
  t644 = extract<63:56>(v6621)
  t645 = extract<55:48>(v6621)
  t646 = extract<47:40>(v6621)
  t647 = extract<39:32>(v6621)
  t648 = extract<31:24>(v6620)
  t649 = extract<23:16>(v6620)
  t650 = extract<15:8>(v6620)
  t651 = extract<63:56>(v7069)
  t652 = extract<55:48>(v7069)
  t653 = extract<47:40>(v7069)
  t654 = extract<39:32>(v7069)
  t655 = extract<31:24>(v7069)
  t656 = extract<23:16>(v7069)
  t657 = extract<15:8>(v7069)
  t658 = ((((v5889 == 1) ? 0x1 : 0x0) & ((v5787 == 1) ? 0x1 : 0x0)) & 0x1)
  t659 = zext<?>(v7191)
  t660 = (v7195 & v7192)
  t661 = (v7198 | 0x1)
  t662 = ((((v6440 == 1) ? 0x1 : 0x0) & ((v6337 == 1) ? 0x1 : 0x0)) & 0x1)
  t663 = zext<?>(v7241)
  t664 = (extract<31:0>(v6264) & v7242)
  t665 = (v7245 | v7206)
  t666 = (v7260 | v5010)
  t667 = extract<63:56>(v7295)
  t668 = extract<55:48>(v7295)
  t669 = extract<47:40>(v7295)
  t670 = extract<39:32>(v7295)
  t671 = extract<31:24>(v7295)
  t672 = extract<23:16>(v7295)
  t673 = extract<15:8>(v7295)
  t674 = extract<63:56>(v7314)
  t675 = extract<55:48>(v7314)
  t676 = extract<47:40>(v7314)
  t677 = extract<39:32>(v7314)
  t678 = extract<31:24>(v7314)
  t679 = extract<23:16>(v7314)
  t680 = extract<15:8>(v7314)
  t681 = extract<63:56>(v7622)
  t682 = extract<55:48>(v7622)
  t683 = extract<47:40>(v7622)
  t684 = extract<39:32>(v7622)
  t685 = extract<31:24>(v7622)
  t686 = extract<23:16>(v7622)
  t687 = extract<15:8>(v7622)
  t688 = extract<63:56>(v6948)
  t689 = extract<55:48>(v6948)
  t690 = extract<47:40>(v6948)
  t691 = extract<39:32>(v6948)
  t692 = extract<31:24>(v6948)
  t693 = extract<23:16>(v6948)
  t694 = extract<15:8>(v6948)
  t695 = extract<63:56>(v7049)
  t696 = extract<55:48>(v7049)
  t697 = extract<47:40>(v7049)
  t698 = extract<39:32>(v7049)
  t699 = extract<31:24>(v7049)
  t700 = extract<23:16>(v7049)
  t701 = extract<15:8>(v7049)
  t702 = extract<63:56>(v7657)
  t703 = extract<55:48>(v7657)
  t704 = extract<47:40>(v7657)
  t705 = extract<39:32>(v7657)
  t706 = extract<31:24>(v7657)
  t707 = extract<23:16>(v7657)
  t708 = extract<15:8>(v7657)
  t709 = extract<63:56>(v7670)
  t710 = extract<55:48>(v7670)
  t711 = extract<47:40>(v7670)
  t712 = extract<39:32>(v7670)
  t713 = extract<31:24>(v7670)
  t714 = extract<23:16>(v7670)
  t715 = extract<15:8>(v7670)
  t716 = extract<63:56>(v7683)
  t717 = extract<55:48>(v7683)
  t718 = extract<47:40>(v7683)
  t719 = extract<39:32>(v7683)
  t720 = extract<31:24>(v7683)
  t721 = extract<23:16>(v7683)
  t722 = extract<15:8>(v7683)
  t723 = extract<63:56>(v7823)
  t724 = extract<55:48>(v7823)
  t725 = extract<47:40>(v7823)
  t726 = extract<39:32>(v7823)
  t727 = extract<31:24>(v7823)
  t728 = extract<23:16>(v7823)
  t729 = extract<15:8>(v7823)
  t730 = extract<63:56>(v8006)
  t731 = extract<55:48>(v8006)
  t732 = extract<47:40>(v8006)
  t733 = extract<39:32>(v8006)
  t734 = extract<31:24>(v8006)
  t735 = extract<23:16>(v8006)
  t736 = extract<15:8>(v8006)
  t737 = extract<63:56>(v8037)
  t738 = extract<55:48>(v8037)
  t739 = extract<47:40>(v8037)
  t740 = extract<39:32>(v8037)
  t741 = extract<31:24>(v8037)
  t742 = extract<23:16>(v8037)
  t743 = extract<15:8>(v8037)
  t744 = extract<63:56>(v8068)
  t745 = extract<55:48>(v8068)
  t746 = extract<47:40>(v8068)
  t747 = extract<39:32>(v8068)
  t748 = extract<31:24>(v8068)
  t749 = extract<23:16>(v8068)
  t750 = extract<15:8>(v8068)
  t751 = extract<63:56>(v8109)
  t752 = extract<55:48>(v8109)
  t753 = extract<47:40>(v8109)
  t754 = extract<39:32>(v8109)
  t755 = extract<31:24>(v8109)
  t756 = extract<23:16>(v8109)
  t757 = extract<15:8>(v8109)
  t758 = extract<63:56>(v8251)
  t759 = extract<55:48>(v8251)
  t760 = extract<47:40>(v8251)
  t761 = extract<39:32>(v8251)
  t762 = extract<31:24>(v8251)
  t763 = extract<23:16>(v8251)
  t764 = extract<15:8>(v8251)
  t765 = extract<63:56>(v8408)
  t766 = extract<55:48>(v8408)
  t767 = extract<47:40>(v8408)
  t768 = extract<39:32>(v8408)
  t769 = extract<31:24>(v8408)
  t770 = extract<23:16>(v8408)
  t771 = extract<15:8>(v8408)
  t772 = extract<63:56>(v8437)
  t773 = extract<55:48>(v8437)
  t774 = extract<47:40>(v8437)
  t775 = extract<39:32>(v8437)
  t776 = extract<31:24>(v8437)
  t777 = extract<23:16>(v8437)
  t778 = extract<15:8>(v8437)
  t779 = concat(v7673, v7674, v7675, v7676, v7677, v7678, v7679, v7680, v7686, v7687, v7688, v7689, v7690, v7691, v7692, v7693)
  t780 = extract<63:56>(v8614)
  t781 = extract<55:48>(v8614)
  t782 = extract<47:40>(v8614)
  t783 = extract<39:32>(v8614)
  t784 = extract<31:24>(v8614)
  t785 = extract<23:16>(v8614)
  t786 = extract<15:8>(v8614)
  t787 = extract<63:56>(v8645)
  t788 = extract<55:48>(v8645)
  t789 = extract<47:40>(v8645)
  t790 = extract<39:32>(v8645)
  t791 = extract<31:24>(v8645)
  t792 = extract<23:16>(v8645)
  t793 = extract<15:8>(v8645)
  t794 = extract<7:0>(v8786)
  t795 = (0x2 * extract<7:0>(v8786))
  t796 = (0x3 * extract<7:0>(v8786))
  t797 = (0x4 * extract<7:0>(v8786))
  t798 = (0x5 * extract<7:0>(v8786))
  t799 = (0x6 * extract<7:0>(v8786))
  t800 = (0x7 * extract<7:0>(v8786))
  t801 = (0x8 * extract<7:0>(v8786))
  t802 = (0x9 * extract<7:0>(v8786))
  t803 = (0xa * extract<7:0>(v8786))
  t804 = (0xb * extract<7:0>(v8786))
  t805 = (0xc * extract<7:0>(v8786))
  t806 = (0xd * extract<7:0>(v8786))
  t807 = (0xe * extract<7:0>(v8786))
  t808 = (0xf * extract<7:0>(v8786))
  t809 = (0x10 * extract<7:0>(v8786))
  t810 = (0x11 * extract<7:0>(v8786))
  t811 = (0x12 * extract<7:0>(v8786))
  t812 = (0x13 * extract<7:0>(v8786))
  t813 = (0x14 * extract<7:0>(v8786))
  t814 = (0x15 * extract<7:0>(v8786))
  t815 = (0x16 * extract<7:0>(v8786))
  t816 = (0x17 * extract<7:0>(v8786))
  t817 = (0x18 * extract<7:0>(v8786))
  t818 = (0x19 * extract<7:0>(v8786))
  t819 = (0x1a * extract<7:0>(v8786))
  t820 = (0x1b * extract<7:0>(v8786))
  t821 = (0x1c * extract<7:0>(v8786))
  t822 = (0x1d * extract<7:0>(v8786))
  t823 = (0x1e * extract<7:0>(v8786))
  t824 = (0x1f * extract<7:0>(v8786))
  t825 = (0x20 * extract<7:0>(v8786))
  t826 = (0x21 * extract<7:0>(v8786))
  t827 = (0x22 * extract<7:0>(v8786))
  t828 = (0x23 * extract<7:0>(v8786))
  t829 = (0x24 * extract<7:0>(v8786))
  t830 = (0x25 * extract<7:0>(v8786))
  t831 = (0x26 * extract<7:0>(v8786))
  t832 = (0x27 * extract<7:0>(v8786))
  t833 = (0x28 * extract<7:0>(v8786))
  t834 = (0x29 * extract<7:0>(v8786))
  t835 = (0x2a * extract<7:0>(v8786))
  t836 = (0x2b * extract<7:0>(v8786))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428ec808: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409f04fb: mov rbp, rsp
    rbp = v2770;

    // 0x1409f0505: mov r11, r12
    r11 = v2673;

    // 0x1409f0508: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1409f0510: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1409f051f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1409f0534: shr esi, 0x1f
    rsi = t1;

    // 0x1409f0537: mov r9, rsi
    r9 = v2821;

    // 0x1409f0541: sub rsi, r13
    rsi = t2;

    // 0x1409f0551: lea rdx, [rcx + rsi]
    rdx = t3;

    // 0x1409f0555: mov r10, rcx
    r10 = v2842;

    // 0x1409f055f: imul rdx, r9
    rdx = t4;

    // 0x1409f0563: mov r14, r9
    r14 = v2828;

    // 0x1409f0595: add rcx, r13
    rcx = t5;

    // 0x1409f0598: add rcx, rax
    rcx = t6;

    // 0x1409f05a9: sub r9, r13
    r9 = t7;

    // 0x1409f05ac: add r10, r9
    r10 = t8;

    // 0x1409f05af: sub r10, rdx
    r10 = t9;

    // 0x1409f05b2: imul r10, r12
    r10 = v2951;

    // 0x1409f05b6: add rdx, rcx
    rdx = t10;

    // 0x1409f05c8: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1409f05d2: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x1409f05da: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x1409f05ed: mov rax, qword ptr [r11 + 0x50]
    rax = v2054;

    // 0x1409f05f5: mov rax, qword ptr [r11 + 0x88]
    rax = v2058;

    // 0x1409f0603: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1409f062a: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1409f0638: mov rax, qword ptr [r11 + 0xf0]
    rax = v2406;

    // 0x1409f0646: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x1409f0654: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x1409f0662: mov rax, qword ptr [r11 + 0x158]
    rax = v2059;

    // 0x1409f0670: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x1409f0685: mov rax, qword ptr [r11 + 0xa8]
    rax = v2315;

    // 0x1409f06aa: lea r11, [r10 + rsi]
    r11 = t11;

    // 0x1409f06ae: mov rdi, r14
    rdi = v2869;

    // 0x1409f06b1: imul r11, r14
    r11 = t12;

    // 0x1409f06b5: add r10, r9
    r10 = t13;

    // 0x1409f06b8: sub r10, r11
    r10 = t14;

    // 0x1409f06bb: add rdx, r13
    rdx = t15;

    // 0x1409f06be: add rdx, r11
    rdx = t16;

    // 0x1409f06c1: imul r10, r12
    r10 = v3238;

    // 0x1409f06c5: add rdx, r10
    rdx = t17;

    // 0x1409f0711: lea rbx, [r11 + rsi]
    rbx = t18;

    // 0x1409f0715: imul rbx, r14
    rbx = t19;

    // 0x1409f0726: add r10, rbx
    r10 = t20;

    // 0x1409f0729: sub rdx, r10
    rdx = t21;

    // 0x1409f0736: add r14, rdx
    r14 = t22;

    // 0x1409f0751: imul r14, r12
    r14 = v3369;

    // 0x1409f0767: add r11, r9
    r11 = t23;

    // 0x1409f076a: sub r11, rbx
    r11 = t24;

    // 0x1409f076d: sub r11, r14
    r11 = t25;

    // 0x1409f0770: add r10, r13
    r10 = t26;

    // 0x1409f0773: add r10, r14
    r10 = t27;

    // 0x1409f0776: imul r11, rdx
    r11 = v3455;

    // 0x1409f077a: add r10, r11
    r10 = t28;

    // 0x1409f078a: mov r15, r8
    r15 = v2809;

    // 0x1409f07d1: lea rbx, [r11 + rsi]
    rbx = t29;

    // 0x1409f07d5: imul rbx, rdi
    rbx = t30;

    // 0x1409f07d9: add r11, r9
    r11 = t31;

    // 0x1409f07dc: sub r11, rbx
    r11 = t32;

    // 0x1409f07df: add r10, r13
    r10 = t33;

    // 0x1409f07e2: add r10, rbx
    r10 = t34;

    // 0x1409f07e5: imul r11, r12
    r11 = v3589;

    // 0x1409f07e9: add r10, r11
    r10 = t35;

    // 0x1409f07f6: mov rax, qword ptr [rbp - 0x40]
    rax = v3040;

    // 0x1409f0818: add rsi, r11
    rsi = t36;

    // 0x1409f081b: add r11, r9
    r11 = t37;

    // 0x1409f081e: imul rsi, rdi
    rsi = t38;

    // 0x1409f0822: mov rax, rdi
    rax = v3224;

    // 0x1409f0825: sub r11, rsi
    r11 = t39;

    // 0x1409f0828: add r10, r13
    r10 = t40;

    // 0x1409f0832: add r10, rsi
    r10 = t41;

    // 0x1409f0835: imul r11, r12
    r11 = v3681;

    // 0x1409f0839: add r10, r11
    r10 = t42;

    // 0x1409f08a3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x1409f08bb: imul rbx, rax
    rbx = t43;

    // 0x1409f08cc: sub r11, rbx
    r11 = t44;

    // 0x1409f08d2: add r10, rbx
    r10 = t45;

    // 0x1409f08d5: imul r11, r12
    r11 = v3877;

    // 0x1409f08d9: add r10, r11
    r10 = t46;

    // 0x1409f08f9: imul r8, rax
    r8 = t47;

    // 0x1409f08fd: mov rcx, rax
    rcx = v3679;

    // 0x1409f0904: add r8, r11
    r8 = t48;

    // 0x1409f0907: sub r9, r8
    r9 = t49;

    // 0x1409f090a: add r9, rbx
    r9 = t50;

    // 0x1409f091a: add r8, rdi
    r8 = t51;

    // 0x1409f091d: mov rbx, r13
    rbx = v2794;

    // 0x1409f0920: sub rbx, r8
    rbx = t52;

    // 0x1409f0923: add rbx, r11
    rbx = t53;

    // 0x1409f0926: mov r11, r9
    r11 = v3973;

    // 0x1409f0929: imul r11, r12
    r11 = v4016;

    // 0x1409f092d: sub rbx, r11
    rbx = t54;

    // 0x1409f093a: add r14, rbx
    r14 = t55;

    // 0x1409f093d: imul r14, rdx
    r14 = v4032;

    // 0x1409f0966: sub r9, r11
    r9 = t56;

    // 0x1409f0969: add r8, r11
    r8 = t57;

    // 0x1409f096c: sub r9, r14
    r9 = t58;

    // 0x1409f096f: add r8, r14
    r8 = t59;

    // 0x1409f0972: imul r9, rsi
    r9 = v4094;

    // 0x1409f0976: mov r13, rsi
    r13 = v4061;

    // 0x1409f0979: add r8, r9
    r8 = t60;

    // 0x1409f0994: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3397;

    // 0x1409f09a5: imul rax, rcx
    rax = t61;

    // 0x1409f09a9: sub r8, rax
    r8 = t62;

    // 0x1409f09b3: add rcx, r8
    rcx = t63;

    // 0x1409f09b6: imul rcx, r12
    rcx = v4164;

    // 0x1409f09cc: mov r11, rsi
    r11 = v4126;

    // 0x1409f09f1: mov r10, rsi
    r10 = v4126;

    // 0x1409f0a0d: sub r8, rcx
    r8 = t64;

    // 0x1409f0a10: add r8, r11
    r8 = t65;

    // 0x1409f0a1b: add r8, r9
    r8 = t66;

    // 0x1409f0a2b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3379;

    // 0x1409f0a2f: add rsi, rax
    rsi = t67;

    // 0x1409f0a32: sub r9, rsi
    r9 = t68;

    // 0x1409f0a35: mov rsi, rdx
    rsi = v3437;

    // 0x1409f0a3c: imul r8, rdx
    r8 = v4321;

    // 0x1409f0a40: sub r9, rcx
    r9 = t69;

    // 0x1409f0a43: sub r9, r8
    r9 = t70;

    // 0x1409f0a50: add rdx, r9
    rdx = t71;

    // 0x1409f0a53: add rax, rdi
    rax = t72;

    // 0x1409f0a56: add rax, rcx
    rax = t73;

    // 0x1409f0a59: add rax, r8
    rax = t74;

    // 0x1409f0a60: imul rdx, r13
    rdx = v4391;

    // 0x1409f0a64: add rax, rdx
    rax = t75;

    // 0x1409f0a8f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x1409f0aa6: imul rdx, rsi
    rdx = v4506;

    // 0x1409f0add: mov rsi, rcx
    rsi = v4571;

    // 0x1409f0aea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3118;

    // 0x1409f0af1: mov r11, rdi
    r11 = v4583;

    // 0x1409f0af4: xor r11, r10
    r11 = v4581;

    // 0x1409f0afb: mov rdx, r11
    rdx = v4594;

    // 0x1409f0b09: mov r9, r11
    r9 = v4594;

    // 0x1409f0b16: imul r8, r13
    r8 = v4545;

    // 0x1409f0b35: mov r11, rdi
    r11 = v4583;

    // 0x1409f0b38: xor r11, r10
    r11 = v4678;

    // 0x1409f0b3f: mov rdx, r11
    rdx = v4689;

    // 0x1409f0b46: mov r8, r11
    r8 = v4689;

    // 0x1409f0b74: mov r11, rdi
    r11 = v4583;

    // 0x1409f0b77: xor r11, r9
    r11 = v4749;

    // 0x1409f0b7e: mov rdx, r11
    rdx = v4760;

    // 0x1409f0b85: mov rbx, r11
    rbx = v4760;

    // 0x1409f0bb6: mov r11, rdi
    r11 = v4583;

    // 0x1409f0bb9: xor r11, r10
    r11 = v4827;

    // 0x1409f0bc0: mov rdx, r11
    rdx = v4838;

    // 0x1409f0bc7: mov rbx, r11
    rbx = v4838;

    // 0x1409f0bf8: mov rbx, rcx
    rbx = v4911;

    // 0x1409f0c07: mov rsi, rcx
    rsi = v4945;

    // 0x1409f0c14: mov r10, rdi
    r10 = v4583;

    // 0x1409f0c17: xor r10, r8
    r10 = v4949;

    // 0x1409f0c1e: mov rdx, r10
    rdx = v4960;

    // 0x1409f0c2c: mov r9, r10
    r9 = v4960;

    // 0x1409f0c39: and esi, dword ptr [rbp - 0x18]
    rsi = t76;

    // 0x1409f0c3c: mov r11, rsi
    r11 = v5011;

    // 0x1409f0c54: mov r10, rdi
    r10 = v4583;

    // 0x1409f0c57: xor r10, r8
    r10 = v5042;

    // 0x1409f0c5e: mov rdx, r10
    rdx = v5053;

    // 0x1409f0c65: mov rsi, r10
    rsi = v5053;

    // 0x1409f0c6f: shr rsi, cl
    rsi = v5070;

    // 0x1409f0c79: mov r8, r11
    r8 = v5018;

    // 0x1409f0c7c: or r8, rbx
    r8 = t77;

    // 0x1409f0c89: mov rdx, r8
    rdx = v5099;

    // 0x1409f0c8c: imul rdx, rcx
    rdx = t78;

    // 0x1409f0cc0: mov r10, rdi
    r10 = v4583;

    // 0x1409f0cc3: xor r10, r9
    r10 = v5164;

    // 0x1409f0cca: mov rdx, r10
    rdx = v5175;

    // 0x1409f0cd1: mov r11, r10
    r11 = v5175;

    // 0x1409f0cdb: shr r11, cl
    r11 = v5192;

    // 0x1409f0d14: mov r11, rdi
    r11 = v4583;

    // 0x1409f0d17: xor r11, r10
    r11 = v5267;

    // 0x1409f0d1e: mov rdx, r11
    rdx = v5278;

    // 0x1409f0d25: mov r14, r11
    r14 = v5278;

    // 0x1409f0d71: mov r10, rdi
    r10 = v4583;

    // 0x1409f0d74: xor r10, r9
    r10 = v5381;

    // 0x1409f0d7b: mov rdx, r10
    rdx = v5392;

    // 0x1409f0d82: mov rdi, r10
    rdi = v5392;

    // 0x1409f0d96: mov r14, rdi
    r14 = v5432;

    // 0x1409f0da3: mov r9, qword ptr [rbp - 0x30]
    r9 = v3001;

    // 0x1409f0da7: mov r11, r9
    r11 = v5440;

    // 0x1409f0daa: xor r11, rbx
    r11 = t79;

    // 0x1409f0dad: imul r11, rbx
    r11 = t80;

    // 0x1409f0db1: mov rdx, r11
    rdx = v5451;

    // 0x1409f0db4: shr rdx, 0x3c
    rdx = t81;

    // 0x1409f0db8: mov r13, r15
    r13 = v3502;

    // 0x1409f0dc2: mov r10, r11
    r10 = v5451;

    // 0x1409f0dc7: shr r10, cl
    r10 = t82;

    // 0x1409f0dca: mov ecx, edx
    rcx = t83;

    // 0x1409f0dcc: shr r10, cl
    r10 = t84;

    // 0x1409f0dd2: mov r12, r14
    r12 = v5504;

    // 0x1409f0de6: mov r15, r9
    r15 = v5440;

    // 0x1409f0de9: xor r15, r14
    r15 = t85;

    // 0x1409f0dec: imul r15, r14
    r15 = t86;

    // 0x1409f0df0: mov rdx, r15
    rdx = v5535;

    // 0x1409f0df3: shr rdx, 0x3c
    rdx = t87;

    // 0x1409f0df7: mov rsi, r15
    rsi = v5535;

    // 0x1409f0dfc: shr rsi, cl
    rsi = t88;

    // 0x1409f0dff: mov ecx, edx
    rcx = t89;

    // 0x1409f0e01: shr rsi, cl
    rsi = t90;

    // 0x1409f0e04: xor r10, r11
    r10 = t91;

    // 0x1409f0e07: imul r10, rbx
    r10 = t92;

    // 0x1409f0e0b: xor rsi, r15
    rsi = t93;

    // 0x1409f0e0e: imul rsi, r14
    rsi = t94;

    // 0x1409f0e1c: imul r8, rcx
    r8 = t95;

    // 0x1409f0e2d: add rdx, r8
    rdx = t96;

    // 0x1409f0e39: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3437;

    // 0x1409f0e42: sub r8, rdx
    r8 = v5593;

    // 0x1409f0e59: add rdx, r8
    rdx = t97;

    // 0x1409f0e5c: imul rdx, rcx
    rdx = v5664;

    // 0x1409f0e60: mov r12, rdx
    r12 = v5672;

    // 0x1409f0e63: xor r10, rsi
    r10 = t98;

    // 0x1409f0e75: sete dl
    rdx = t99;

    // 0x1409f0e78: mov ebx, edx
    rbx = t100;

    // 0x1409f0e87: mov r15, r9
    r15 = v5440;

    // 0x1409f0e8a: mov r11, r9
    r11 = v5440;

    // 0x1409f0e8d: xor r11, r10
    r11 = t101;

    // 0x1409f0e90: imul r11, r10
    r11 = t102;

    // 0x1409f0e94: mov rdx, r11
    rdx = v5727;

    // 0x1409f0e97: shr rdx, 0x3c
    rdx = t103;

    // 0x1409f0e9b: mov r14, r11
    r14 = v5727;

    // 0x1409f0ea0: shr r14, cl
    r14 = t104;

    // 0x1409f0ea3: mov ecx, edx
    rcx = t105;

    // 0x1409f0ea5: shr r14, cl
    r14 = t106;

    // 0x1409f0ea8: xor r14, r11
    r14 = t107;

    // 0x1409f0eab: imul r14, r10
    r14 = t108;

    // 0x1409f0eaf: xor r14, rsi
    r14 = t109;

    // 0x1409f0ebf: sete r9b
    r9 = t110;

    // 0x1409f0ed1: mov r11, r15
    r11 = v5716;

    // 0x1409f0ed4: xor r11, r10
    r11 = t111;

    // 0x1409f0ed7: imul r11, r10
    r11 = t112;

    // 0x1409f0edb: mov rdx, r11
    rdx = v5806;

    // 0x1409f0ede: shr rdx, 0x3c
    rdx = t113;

    // 0x1409f0ee2: mov r14, r11
    r14 = v5806;

    // 0x1409f0ee7: shr r14, cl
    r14 = t114;

    // 0x1409f0eea: mov ecx, edx
    rcx = t115;

    // 0x1409f0eec: shr r14, cl
    r14 = t116;

    // 0x1409f0eef: xor r14, r11
    r14 = t117;

    // 0x1409f0ef2: imul r14, r10
    r14 = t118;

    // 0x1409f0ef6: mov r10d, ebx
    r10 = t100;

    // 0x1409f0ef9: and r10b, r9b
    r10 = t119;

    // 0x1409f0efc: and r10b, dil
    r10 = t120;

    // 0x1409f0eff: xor r14, rsi
    r14 = t121;

    // 0x1409f0f11: sete dl
    rdx = t122;

    // 0x1409f0f14: mov ebx, edx
    rbx = t123;

    // 0x1409f0f23: mov r14, r15
    r14 = v5716;

    // 0x1409f0f26: xor r14, r11
    r14 = t124;

    // 0x1409f0f29: imul r14, r11
    r14 = t125;

    // 0x1409f0f2d: mov rdx, r14
    rdx = v5914;

    // 0x1409f0f30: shr rdx, 0x3c
    rdx = t126;

    // 0x1409f0f34: mov rdi, r14
    rdi = v5914;

    // 0x1409f0f39: shr rdi, cl
    rdi = t127;

    // 0x1409f0f3c: mov ecx, edx
    rcx = t128;

    // 0x1409f0f3e: shr rdi, cl
    rdi = t129;

    // 0x1409f0f41: xor rdi, r14
    rdi = t130;

    // 0x1409f0f44: imul rdi, r11
    rdi = t131;

    // 0x1409f0f48: xor rdi, rsi
    rdi = t132;

    // 0x1409f0f52: lea rax, [r8 + rdi]
    rax = t133;

    // 0x1409f0f5d: sub rax, r12
    rax = t134;

    // 0x1409f0f6a: add r9, rax
    r9 = t135;

    // 0x1409f0f6d: movzx eax, r10b
    rax = t136;

    // 0x1409f0f71: and eax, ebx
    rax = t137;

    // 0x1409f0f7a: imul r9, rax
    r9 = t138;

    // 0x1409f0f7e: lea rax, [r12 + r9]
    rax = t139;

    // 0x1409f0f86: mov r14, r8
    r14 = v5641;

    // 0x1409f0f89: sub r14, rax
    r14 = t140;

    // 0x1409f0f96: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3053;

    // 0x1409f0f9d: mov r11, rbx
    r11 = v6060;

    // 0x1409f0fa0: xor r11, rdi
    r11 = t141;

    // 0x1409f0fa3: imul r11, rdi
    r11 = t142;

    // 0x1409f0fa7: mov rax, r11
    rax = v6071;

    // 0x1409f0faa: shr rax, 0x3c
    rax = t143;

    // 0x1409f0fae: mov r15, r13
    r15 = v5464;

    // 0x1409f0fc1: mov rsi, r11
    rsi = v6071;

    // 0x1409f0fc6: shr rsi, cl
    rsi = t144;

    // 0x1409f0fc9: mov ecx, eax
    rcx = t145;

    // 0x1409f0fcb: shr rsi, cl
    rsi = t146;

    // 0x1409f0fd8: add r13, r14
    r13 = t147;

    // 0x1409f0fe5: mov rax, rbx
    rax = v6060;

    // 0x1409f0fe8: xor rax, r14
    rax = t148;

    // 0x1409f0feb: imul rax, r14
    rax = t149;

    // 0x1409f0fef: mov r10, rax
    r10 = v6156;

    // 0x1409f0ff2: shr r10, 0x3c
    r10 = t150;

    // 0x1409f0ff6: mov r12, rax
    r12 = v6156;

    // 0x1409f0ffb: shr r12, cl
    r12 = t151;

    // 0x1409f0ffe: mov ecx, r10d
    rcx = t152;

    // 0x1409f1001: shr r12, cl
    r12 = t153;

    // 0x1409f1004: xor rsi, r11
    rsi = t154;

    // 0x1409f1007: imul rsi, rdi
    rsi = t155;

    // 0x1409f100b: xor r12, rax
    r12 = t156;

    // 0x1409f100e: imul r12, r14
    r12 = t157;

    // 0x1409f1015: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4114;

    // 0x1409f1026: imul r13, rax
    r13 = v6137;

    // 0x1409f102a: xor rsi, r12
    rsi = t158;

    // 0x1409f103d: sete r15b
    r15 = t159;

    // 0x1409f104b: mov r10, rbx
    r10 = v6060;

    // 0x1409f104e: xor r10, r14
    r10 = t160;

    // 0x1409f1051: imul r10, r14
    r10 = t161;

    // 0x1409f1055: mov rsi, r10
    rsi = v6277;

    // 0x1409f1058: shr rsi, 0x3c
    rsi = t162;

    // 0x1409f105c: mov r11, r10
    r11 = v6277;

    // 0x1409f1061: shr r11, cl
    r11 = t163;

    // 0x1409f1064: mov ecx, esi
    rcx = t164;

    // 0x1409f1066: shr r11, cl
    r11 = t165;

    // 0x1409f1069: xor r11, r10
    r11 = t166;

    // 0x1409f106c: imul r11, r14
    r11 = t167;

    // 0x1409f1070: xor r11, r12
    r11 = t168;

    // 0x1409f1080: sete al
    rax = t169;

    // 0x1409f1090: mov r10, rbx
    r10 = v6060;

    // 0x1409f1093: xor r10, r11
    r10 = t170;

    // 0x1409f1096: imul r10, r11
    r10 = t171;

    // 0x1409f109a: mov rsi, r10
    rsi = v6356;

    // 0x1409f109d: shr rsi, 0x3c
    rsi = t172;

    // 0x1409f10a1: mov r14, r10
    r14 = v6356;

    // 0x1409f10a6: shr r14, cl
    r14 = t173;

    // 0x1409f10a9: mov ecx, esi
    rcx = t174;

    // 0x1409f10ab: shr r14, cl
    r14 = t175;

    // 0x1409f10ae: xor r14, r10
    r14 = t176;

    // 0x1409f10b1: imul r14, r11
    r14 = t177;

    // 0x1409f10b5: mov r11d, r15d
    r11 = t178;

    // 0x1409f10b8: and r11b, al
    r11 = t179;

    // 0x1409f10bb: and r11b, dil
    r11 = t180;

    // 0x1409f10be: xor r14, r12
    r14 = t181;

    // 0x1409f10d0: sete al
    rax = t182;

    // 0x1409f10d3: mov r10d, eax
    r10 = t183;

    // 0x1409f10e3: mov r14, rbx
    r14 = v6060;

    // 0x1409f10e6: xor r14, rax
    r14 = t184;

    // 0x1409f10e9: imul r14, rax
    r14 = t185;

    // 0x1409f10ed: mov rsi, r14
    rsi = v6465;

    // 0x1409f10f0: shr rsi, 0x3c
    rsi = t186;

    // 0x1409f10f4: mov rdi, r14
    rdi = v6465;

    // 0x1409f10f9: shr rdi, cl
    rdi = t187;

    // 0x1409f10fc: mov ecx, esi
    rcx = t188;

    // 0x1409f10fe: shr rdi, cl
    rdi = t189;

    // 0x1409f1101: xor rdi, r14
    rdi = t190;

    // 0x1409f1104: imul rdi, rax
    rdi = t191;

    // 0x1409f1108: xor rdi, r12
    rdi = t192;

    // 0x1409f1112: add r8, rdi
    r8 = t193;

    // 0x1409f1115: sub r8, qword ptr [rbp - 0xc0]
    r8 = t194;

    // 0x1409f111c: sub r8, r9
    r8 = t195;

    // 0x1409f111f: sub r8, r13
    r8 = t196;

    // 0x1409f112c: add rcx, r8
    rcx = t197;

    // 0x1409f112f: mov rax, qword ptr [rbp - 0x60]
    rax = v5110;

    // 0x1409f1133: add rax, qword ptr [rbp - 0xb8]
    rax = t198;

    // 0x1409f113a: add rax, qword ptr [rbp - 0x58]
    rax = v6572;

    // 0x1409f113e: add rax, qword ptr [rbp - 0x50]
    rax = t199;

    // 0x1409f1142: add rax, r13
    rax = t200;

    // 0x1409f1145: mov rdx, rax
    rdx = v6596;

    // 0x1409f1152: add rax, rdx
    rax = t201;

    // 0x1409f1155: movzx r12d, r11b
    r12 = t202;

    // 0x1409f1159: and r12d, r10d
    r12 = t203;

    // 0x1409f115c: imul rcx, r12
    rcx = t204;

    // 0x1409f1160: add rax, rcx
    rax = t205;

    // 0x1409f1167: mov r14, rbx
    r14 = v6060;

    // 0x1409f116a: mov ecx, r14d
    rcx = t206;

    // 0x1409f116d: and ecx, 0xae3ba4e7
    rcx = t207;

    // 0x1409f1173: add rcx, rcx
    rcx = t208;

    // 0x1409f117b: lea r9, [r14 + rbx]
    r9 = t209;

    // 0x1409f117f: mov rsi, r9
    rsi = v6674;

    // 0x1409f1182: sub r9, rcx
    r9 = t210;

    // 0x1409f1185: mov rax, qword ptr [rbp - 0x98]
    rax = v5464;

    // 0x1409f1194: mov r11, qword ptr [rbp - 0x48]
    r11 = v4065;

    // 0x1409f11a5: and rsi, rcx
    rsi = t211;

    // 0x1409f11a8: and r9, rcx
    r9 = t212;

    // 0x1409f11ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v3001;

    // 0x1409f11af: mov rdx, r10
    rdx = v6730;

    // 0x1409f11b2: sub rdx, r11
    rdx = t213;

    // 0x1409f11b5: mov rax, qword ptr [rbp - 0x38]
    rax = v4911;

    // 0x1409f11c0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5011;

    // 0x1409f11c4: or rcx, qword ptr [rbp - 0xa0]
    rcx = t214;

    // 0x1409f11cb: mov rdi, rax
    rdi = v6744;

    // 0x1409f11ce: mov r13, qword ptr [rbp - 0x10]
    r13 = v5363;

    // 0x1409f11d2: or rdi, r13
    rdi = v6760;

    // 0x1409f11d5: or rdi, rcx
    rdi = t215;

    // 0x1409f11dc: imul rdx, rdi
    rdx = t216;

    // 0x1409f11e0: mov rdi, r14
    rdi = v6651;

    // 0x1409f11e3: shr rdi, 0x26
    rdi = t217;

    // 0x1409f11e7: shr r14, 0x25
    r14 = t218;

    // 0x1409f11eb: and r14d, 0x38b879c
    r14 = t219;

    // 0x1409f11f8: seta r8b
    r8 = t220;

    // 0x1409f11fc: or r8d, r14d
    r8 = t221;

    // 0x1409f1202: adc edi, 0
    rdi = t222;

    // 0x1409f1205: sub edi, r8d
    rdi = t223;

    // 0x1409f1208: add rdx, r11
    rdx = t224;

    // 0x1409f120b: add edi, 0x3c5c3ce
    rdi = t225;

    // 0x1409f1211: shl rdi, 0x26
    rdi = t226;

    // 0x1409f1215: sub r9, rdx
    r9 = t227;

    // 0x1409f1218: add r9, rdi
    r9 = t228;

    // 0x1409f1225: imul rsi, r10
    rsi = t229;

    // 0x1409f1229: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6223;

    // 0x1409f1230: imul r9, rdi
    r9 = v6900;

    // 0x1409f1234: sub rsi, rdx
    rsi = t230;

    // 0x1409f1237: sub rsi, r9
    rsi = t231;

    // 0x1409f123a: add r9, rdx
    r9 = t232;

    // 0x1409f123d: imul rsi, r12
    rsi = t233;

    // 0x1409f1241: add r9, rsi
    r9 = t234;

    // 0x1409f1247: or rax, r13
    rax = v6956;

    // 0x1409f124a: or rax, rcx
    rax = t235;

    // 0x1409f125b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3014;

    // 0x1409f1262: imul r11, rcx
    r11 = t236;

    // 0x1409f1266: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3157;

    // 0x1409f126d: sub rcx, rdx
    rcx = t237;

    // 0x1409f1270: imul rcx, rax
    rcx = t238;

    // 0x1409f1274: sub r11, rdx
    r11 = t239;

    // 0x1409f1277: add rdx, rcx
    rdx = t240;

    // 0x1409f127a: sub r11, rcx
    r11 = t241;

    // 0x1409f1281: imul r11, r12
    r11 = t242;

    // 0x1409f1285: add r11, rdx
    r11 = t243;

    // 0x1409f1292: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3040;

    // 0x1409f1296: imul rax, rcx
    rax = t244;

    // 0x1409f129a: imul rax, r12
    rax = t245;

    // 0x1409f129e: add rax, rcx
    rax = t246;

    // 0x1409f12a5: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3092;

    // 0x1409f12bd: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3079;

    // 0x1409f12d7: mov eax, dword ptr [rbp - 0x74]
    rax = t247;

    // 0x1409f12da: and al, byte ptr [rbp - 1]
    rax = t248;

    // 0x1409f12dd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4114;

    // 0x1409f12e1: and al, cl
    rax = t249;

    // 0x1409f12e3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3437;

    // 0x1409f12ea: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2902;

    // 0x1409f12fd: mov r8d, dword ptr [rbp - 0x78]
    r8 = t250;

    // 0x1409f1301: and r8b, byte ptr [rbp - 2]
    r8 = t251;

    // 0x1409f1305: and r8b, sil
    r8 = t252;

    // 0x1409f1308: movzx esi, r8b
    rsi = t253;

    // 0x1409f130c: mov r8d, dword ptr [rbp - 0x7c]
    r8 = t254;

    // 0x1409f1310: and r8d, esi
    r8 = t255;

    // 0x1409f1313: or r8d, ecx
    r8 = t256;

    // 0x1409f132e: movzx esi, al
    rsi = t257;

    // 0x1409f1331: and r15d, esi
    r15 = t258;

    // 0x1409f1334: or r15d, ecx
    r15 = t258;

    // 0x1409f1337: or r15d, r8d
    r15 = t259;

    // 0x1409f133a: or r15d, dword ptr [rbp - 0x18]
    r15 = t260;

    // 0x1409f1342: mov rax, r15
    rax = v7269;

    // 0x1409f1345: mul rdx
    rax = t261;
    rdx = t262;

    // 0x1409f1348: add rdx, rbx
    rdx = v7283;

    // 0x1409f134b: add rax, qword ptr [rbp - 0x118]
    rax = t263;

    // 0x1409f1356: adc rdx, qword ptr [rbp - 0x120]
    rdx = t264;

    // 0x1409f1361: mov r8, qword ptr [rbp - 0x48]
    r8 = v4065;

    // 0x1409f1368: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3027;

    // 0x1409f1385: mov r10, rdx
    r10 = v7337;

    // 0x1409f1388: mov r14, rdx
    r14 = v7337;

    // 0x1409f1394: mov rbx, r8
    rbx = v7333;

    // 0x1409f13c8: or rdi, rdx
    rdi = v7495;

    // 0x1409f13f1: mov r15, qword ptr [rbp - 0x100]
    r15 = v4438;

    // 0x1409f13f8: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4648;

    // 0x1409f1417: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1409f141e: mov r14, qword ptr [rbp - 0x58]
    r14 = v6632;

    // 0x1409f142d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7069;

    // 0x1409f1435: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7314;

    // 0x1409f1440: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7295;

    // 0x1409f144b: mov r11, rax
    r11 = v7620;

    // 0x1409f145e: sete cl
    rcx = t265;

    // 0x1409f1461: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7527;

    // 0x1409f148d: or rax, rcx
    rax = v7775;

    // 0x1409f1490: mov r13, qword ptr [rbp - 0x30]
    r13 = v6970;

    // 0x1409f1494: mov r12, qword ptr [rbp - 0x50]
    r12 = v6621;

    // 0x1409f1498: or r13, r12
    r13 = t266;

    // 0x1409f149b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3105;

    // 0x1409f14a2: sub rcx, rax
    rcx = t267;

    // 0x1409f14a5: imul rcx, r13
    rcx = t268;

    // 0x1409f14a9: add rcx, rax
    rcx = t269;

    // 0x1409f14b3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5363;

    // 0x1409f14b7: or r9, qword ptr [rbp - 0x38]
    r9 = v4911;

    // 0x1409f14bb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3118;

    // 0x1409f14c2: mov rax, qword ptr [rbp - 0x158]
    rax = v3285;

    // 0x1409f14c9: sub rax, rdi
    rax = v7853;

    // 0x1409f14cc: mov r8, qword ptr [rbp - 0x18]
    r8 = v5011;

    // 0x1409f14d0: imul rax, r8
    rax = t270;

    // 0x1409f14e2: sub rcx, rax
    rcx = t271;

    // 0x1409f14e5: imul rcx, r9
    rcx = v7875;

    // 0x1409f14e9: add rcx, rax
    rcx = t272;

    // 0x1409f14fd: lea rdx, [rcx + rdi]
    rdx = v7887;

    // 0x1409f1501: neg rcx
    rcx = t273;

    // 0x1409f1504: mov rax, rcx
    rax = v7907;

    // 0x1409f1507: sub rax, rdi
    rax = v7915;

    // 0x1409f150a: add rsi, rax
    rsi = t274;

    // 0x1409f150d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6013;

    // 0x1409f1514: mov rax, rbx
    rax = v7933;

    // 0x1409f1517: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5649;

    // 0x1409f151e: or rax, r10
    rax = t275;

    // 0x1409f1521: imul rsi, rax
    rsi = t276;

    // 0x1409f1525: add rdx, rsi
    rdx = t277;

    // 0x1409f1528: sub rcx, rsi
    rcx = t278;

    // 0x1409f1539: add rsi, rcx
    rsi = v7958;

    // 0x1409f153c: mov r15, qword ptr [rbp - 0x90]
    r15 = v6223;

    // 0x1409f1543: imul rcx, r15
    rcx = v7958;

    // 0x1409f1547: add rdx, rcx
    rdx = t279;

    // 0x1409f1551: add rsi, rdx
    rsi = v7986;

    // 0x1409f1565: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3131;

    // 0x1409f156c: imul rcx, rdi
    rcx = t280;

    // 0x1409f1570: imul rcx, r12
    rcx = t281;

    // 0x1409f1574: add rcx, rdi
    rcx = t282;

    // 0x1409f1588: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3144;

    // 0x1409f158f: imul rcx, rdx
    rcx = t283;

    // 0x1409f1593: imul rcx, r12
    rcx = t284;

    // 0x1409f1597: add rcx, rdx
    rcx = t285;

    // 0x1409f15a1: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2842;

    // 0x1409f15a8: add rcx, qword ptr [rbp - 0x190]
    rcx = t286;

    // 0x1409f15af: sub rcx, qword ptr [rbp - 0x150]
    rcx = t287;

    // 0x1409f15b6: imul rcx, r13
    rcx = t288;

    // 0x1409f15ba: add rcx, qword ptr [rbp - 0x188]
    rcx = t289;

    // 0x1409f15c8: or r9, r8
    r9 = t290;

    // 0x1409f15d5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3170;

    // 0x1409f15dc: imul rcx, rsi
    rcx = t291;

    // 0x1409f15ea: imul rdx, rsi
    rdx = t292;

    // 0x1409f15ee: mov r8, qword ptr [rbp - 0x148]
    r8 = v4126;

    // 0x1409f15f5: sub rsi, r8
    rsi = t293;

    // 0x1409f15f8: imul r9, rsi
    r9 = t294;

    // 0x1409f15fc: mov rsi, r9
    rsi = v8159;

    // 0x1409f15ff: add rsi, r8
    rsi = t295;

    // 0x1409f1602: sub rcx, rsi
    rcx = t296;

    // 0x1409f1605: imul rcx, rax
    rcx = t297;

    // 0x1409f1609: mov rax, rdi
    rax = v8027;

    // 0x1409f160c: sub rax, rsi
    rax = t298;

    // 0x1409f160f: sub rax, rcx
    rax = t299;

    // 0x1409f1612: sub rdx, rsi
    rdx = t300;

    // 0x1409f1615: sub rdx, rcx
    rdx = t301;

    // 0x1409f1618: add rcx, rsi
    rcx = t302;

    // 0x1409f161b: imul rax, r15
    rax = v8195;

    // 0x1409f161f: sub rdx, rax
    rdx = t303;

    // 0x1409f1622: add rcx, rax
    rcx = t304;

    // 0x1409f1625: imul rdx, r12
    rdx = t305;

    // 0x1409f1629: add rcx, rdx
    rcx = t306;

    // 0x1409f1633: mov rax, r10
    rax = v7937;

    // 0x1409f163c: mov rcx, rax
    rcx = v8279;

    // 0x1409f1653: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5504;

    // 0x1409f1660: imul rcx, rax
    rcx = v8310;

    // 0x1409f1667: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5959;

    // 0x1409f166e: sub rdx, rcx
    rdx = t307;

    // 0x1409f167b: add rax, rdx
    rax = t308;

    // 0x1409f167e: imul rax, rbx
    rax = t309;

    // 0x1409f1682: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2988;

    // 0x1409f1689: lea rdx, [rax + rdi]
    rdx = t310;

    // 0x1409f168d: add rdx, rcx
    rdx = t311;

    // 0x1409f169a: sub rsi, rdx
    rsi = t312;

    // 0x1409f16a0: add rcx, rax
    rcx = t313;

    // 0x1409f16ad: add rax, rcx
    rax = t314;

    // 0x1409f16b0: imul rsi, r12
    rsi = t315;

    // 0x1409f16b4: add rax, rsi
    rax = t316;

    // 0x1409f16cb: add rax, qword ptr [rbp - 0xc8]
    rax = t317;

    // 0x1409f16ea: mov rax, qword ptr [rbp - 0x60]
    rax = v6771;

    // 0x1409f16ee: imul rsi, rax
    rsi = t318;

    // 0x1409f1703: imul rcx, rax
    rcx = t319;

    // 0x1409f1711: add rax, rcx
    rax = t320;

    // 0x1409f1714: imul rax, r15
    rax = v8488;

    // 0x1409f1718: sub rcx, rax
    rcx = t321;

    // 0x1409f171b: mov rdx, rcx
    rdx = v8500;

    // 0x1409f1728: add rcx, rdx
    rcx = t322;

    // 0x1409f172b: imul rcx, r12
    rcx = t323;

    // 0x1409f172f: add rsi, qword ptr [rbp - 0x68]
    rsi = t324;

    // 0x1409f1733: add rsi, rax
    rsi = t325;

    // 0x1409f1736: add rsi, rcx
    rsi = t326;

    // 0x1409f1743: add rax, rsi
    rax = t327;

    // 0x1409f1746: add rax, r14
    rax = t328;

    // 0x1409f1749: mov r12, r11
    r12 = v7696;

    // 0x1409f1753: pop rbp
    rbp = v2057;

    // 0x140498f2f: mov rsp, r12
    rsp = v8566;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6948;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7049;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7657;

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
    zmm6 = t329;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7823;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8006;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8037;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8068;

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
    rbx = v8109;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8251;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8594;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8594;

    // 0x140016112: imul r9, r8
    r9 = t330;

    // 0x140016116: mov r10, r9
    r10 = v8711;

    // 0x140016119: shr r10, 0x20
    r10 = t331;

    // 0x14001611d: mov rcx, r9
    rcx = v8711;

    // 0x140016120: shr rcx, 0x3c
    rcx = t332;

    // 0x140016124: shr r10, cl
    r10 = t333;

    // 0x140016127: xor r10, r9
    r10 = t334;

    // 0x14001612a: imul r10, r8
    r10 = t335;

    // 0x14001612e: xor r10, rax
    r10 = t336;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t337;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t338;

    // 0x140016155: xor rcx, rax
    rcx = t339;

    // 0x140016158: xor rcx, rdx
    rcx = t340;

    // 0x140016165: imul rax, r10
    rax = t341;

    // 0x140016170: sub rdx, rax
    rdx = t342;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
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
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x1403bd3b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428ec819: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428ec82a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409f04fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409f0518: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t427;
    *(uint8_t*)0x7fff001feca6 = t428;
    *(uint8_t*)0x7fff001feca5 = t429;
    *(uint8_t*)0x7fff001feca4 = t430;
    *(uint8_t*)0x7fff001feca3 = t431;
    *(uint8_t*)0x7fff001feca2 = t432;
    *(uint8_t*)0x7fff001feca1 = t433;
    *(uint64_t*)0x7fff001feca0 = v2796;

    // 0x1409f0534: shr esi, 0x1f
    *(bytes<0>*)<sym> = t434;

    // 0x1409f0558: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x68;
    *(uint8_t*)0x7fff001fecb6 = 0x20;
    *(uint8_t*)0x7fff001fecb5 = 0x49;
    *(uint8_t*)0x7fff001fecb4 = 0xc;
    *(uint8_t*)0x7fff001fecb3 = 0xe8;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v2842;

    // 0x1409f0570: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x84302605925218b7;

    // 0x1409f0573: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1409f0584: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x84302605925218b8;

    // 0x1409f059b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t435;
    *(uint8_t*)0x7fff001fecae = t436;
    *(uint8_t*)0x7fff001fecad = t437;
    *(uint8_t*)0x7fff001fecac = t438;
    *(uint8_t*)0x7fff001fecab = t439;
    *(uint8_t*)0x7fff001fecaa = t440;
    *(uint8_t*)0x7fff001feca9 = t441;
    *(uint64_t*)0x7fff001feca8 = v2914;

    // 0x1409f05cb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x25;
    *(uint8_t*)0x7fff001fed7e = 0xe4;
    *(uint8_t*)0x7fff001fed7d = 0x67;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0xd2;
    *(uint8_t*)0x7fff001fed7a = 0xd;
    *(uint8_t*)0x7fff001fed79 = 0x4e;
    *(uint64_t*)0x7fff001fed78 = v2988;

    // 0x1409f05d6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t442;
    *(uint8_t*)0x7fff001fee06 = t443;
    *(uint8_t*)0x7fff001fee05 = t444;
    *(uint8_t*)0x7fff001fee04 = t445;
    *(uint8_t*)0x7fff001fee03 = t446;
    *(uint8_t*)0x7fff001fee02 = t447;
    *(uint8_t*)0x7fff001fee01 = t448;
    *(uint64_t*)0x7fff001fee00 = v3001;

    // 0x1409f05de: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t449;
    *(uint8_t*)0x7fff001fed06 = t450;
    *(uint8_t*)0x7fff001fed05 = t451;
    *(uint8_t*)0x7fff001fed04 = t452;
    *(uint8_t*)0x7fff001fed03 = t453;
    *(uint8_t*)0x7fff001fed02 = t454;
    *(uint8_t*)0x7fff001fed01 = t455;
    *(uint64_t*)0x7fff001fed00 = v3014;

    // 0x1409f05e9: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3027;

    // 0x1409f05f1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v3040;

    // 0x1409f05fc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v3053;

    // 0x1409f060a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3066;

    // 0x1409f0615: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3079;

    // 0x1409f0623: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3092;

    // 0x1409f0631: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t470;
    *(uint8_t*)0x7fff001fecd6 = t471;
    *(uint8_t*)0x7fff001fecd5 = t472;
    *(uint8_t*)0x7fff001fecd4 = t473;
    *(uint8_t*)0x7fff001fecd3 = t474;
    *(uint8_t*)0x7fff001fecd2 = t475;
    *(uint8_t*)0x7fff001fecd1 = t476;
    *(uint64_t*)0x7fff001fecd0 = v3105;

    // 0x1409f063f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3118;

    // 0x1409f064d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t477;
    *(uint8_t*)0x7fff001fecce = t478;
    *(uint8_t*)0x7fff001feccd = t479;
    *(uint8_t*)0x7fff001feccc = t480;
    *(uint8_t*)0x7fff001feccb = t481;
    *(uint8_t*)0x7fff001fecca = t482;
    *(uint8_t*)0x7fff001fecc9 = t483;
    *(uint64_t*)0x7fff001fecc8 = v3131;

    // 0x1409f065b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t484;
    *(uint8_t*)0x7fff001fecc6 = t485;
    *(uint8_t*)0x7fff001fecc5 = t486;
    *(uint8_t*)0x7fff001fecc4 = t487;
    *(uint8_t*)0x7fff001fecc3 = t488;
    *(uint8_t*)0x7fff001fecc2 = t489;
    *(uint8_t*)0x7fff001fecc1 = t490;
    *(uint64_t*)0x7fff001fecc0 = v3144;

    // 0x1409f0669: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t491;
    *(uint8_t*)0x7fff001fed0e = t492;
    *(uint8_t*)0x7fff001fed0d = t493;
    *(uint8_t*)0x7fff001fed0c = t494;
    *(uint8_t*)0x7fff001fed0b = t495;
    *(uint8_t*)0x7fff001fed0a = t496;
    *(uint8_t*)0x7fff001fed09 = t497;
    *(uint64_t*)0x7fff001fed08 = v3157;

    // 0x1409f0677: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1409f067e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t498;
    *(uint8_t*)0x7fff001fecbe = t499;
    *(uint8_t*)0x7fff001fecbd = t500;
    *(uint8_t*)0x7fff001fecbc = t501;
    *(uint8_t*)0x7fff001fecbb = t502;
    *(uint8_t*)0x7fff001fecba = t503;
    *(uint8_t*)0x7fff001fecb9 = t504;
    *(uint64_t*)0x7fff001fecb8 = v3170;

    // 0x1409f06e2: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x68;
    *(uint8_t*)0x7fff001fecde = 0x1f;
    *(uint8_t*)0x7fff001fecdd = 0xa5;
    *(uint8_t*)0x7fff001fecdc = 0xc;
    *(uint8_t*)0x7fff001fecdb = 0xd7;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xbe;
    *(uint64_t*)0x7fff001fecd8 = v3285;

    // 0x1409f06f3: mov qword ptr [r10 + rdx], r11
    *(uint64_t*)0x7fff001fec80 = v3285;

    // 0x1409f0746: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3379;

    // 0x1409f074d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3397;

    // 0x1409f0761: cmp r8, r15
    *(bytes<0>*)<sym> = 0x4fddad9beda684fa;

    // 0x1409f07b3: mov dword ptr [r11 + r10], ebx
    *(uint32_t*)0x7fff001fec80 = 0x700c44f1;

    // 0x1409f07fa: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fec87 = t505;
    *(uint8_t*)0x7fff001fec86 = t506;
    *(uint8_t*)0x7fff001fec85 = t507;
    *(uint8_t*)0x7fff001fec84 = t508;
    *(uint8_t*)0x7fff001fec83 = t509;
    *(uint8_t*)0x7fff001fec82 = t510;
    *(uint8_t*)0x7fff001fec81 = t511;
    *(uint64_t*)0x7fff001fec80 = v3627;

    // 0x1409f082b: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t512;
    *(uint8_t*)0x7fff001fece6 = t513;
    *(uint8_t*)0x7fff001fece5 = t514;
    *(uint8_t*)0x7fff001fece4 = t515;
    *(uint8_t*)0x7fff001fece3 = t516;
    *(uint8_t*)0x7fff001fece2 = t517;
    *(uint8_t*)0x7fff001fece1 = t518;
    *(uint64_t*)0x7fff001fece0 = v2794;

    // 0x1409f0849: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x4c;
    *(uint8_t*)0x7fff001fed2e = 0x68;
    *(uint8_t*)0x7fff001fed2d = 0x14;
    *(uint8_t*)0x7fff001fed2c = 0xe4;
    *(uint8_t*)0x7fff001fed2b = 0x1c;
    *(uint8_t*)0x7fff001fed2a = 0xaf;
    *(uint8_t*)0x7fff001fed29 = 0x5f;
    *(uint64_t*)0x7fff001fed28 = v3730;

    // 0x1409f085f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0x1f;
    *(uint8_t*)0x7fff001fed1d = 0xc5;
    *(uint8_t*)0x7fff001fed1c = 0x12;
    *(uint8_t*)0x7fff001fed1b = 0xe8;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v3757;

    // 0x1409f086a: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v3776;

    // 0x1409f0889: movdqu xmmword ptr [r8 + r10], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0x78;
    *(uint8_t*)0x7fff001fec86 = 0x1f;
    *(uint8_t*)0x7fff001fec85 = 0xc5;
    *(uint8_t*)0x7fff001fec84 = 0x12;
    *(uint8_t*)0x7fff001fec83 = 0xe8;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xc1;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffff781fc512e81fc19c;

    // 0x1409f0900: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t519;
    *(uint8_t*)0x7fff001fee1e = t520;
    *(uint8_t*)0x7fff001fee1d = t521;
    *(uint8_t*)0x7fff001fee1c = t522;
    *(uint8_t*)0x7fff001fee1b = t523;
    *(uint8_t*)0x7fff001fee1a = t524;
    *(uint8_t*)0x7fff001fee19 = t525;
    *(uint64_t*)0x7fff001fee18 = v3679;

    // 0x1409f094d: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x22b59363ba3243e2;

    // 0x1409f0962: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4065;

    // 0x1409f09cf: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x78;
    *(uint8_t*)0x7fff001fecee = 0x1f;
    *(uint8_t*)0x7fff001feced = 0xc5;
    *(uint8_t*)0x7fff001fecec = 0x12;
    *(uint8_t*)0x7fff001feceb = 0xe8;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xc1;
    *(uint64_t*)0x7fff001fece8 = v4126;

    // 0x1409f09e0: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x68;

    // 0x1409f09f8: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409f0a38: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3437;

    // 0x1409f0a5c: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4114;

    // 0x1409f0a67: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t526;
    *(uint8_t*)0x7fff001fed36 = t527;
    *(uint8_t*)0x7fff001fed35 = t528;
    *(uint8_t*)0x7fff001fed34 = t529;
    *(uint8_t*)0x7fff001fed33 = t530;
    *(uint8_t*)0x7fff001fed32 = t531;
    *(uint8_t*)0x7fff001fed31 = t532;
    *(uint64_t*)0x7fff001fed30 = v4438;

    // 0x1409f0a88: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xd9;
    *(uint8_t*)0x7fff001fed26 = 0x50;
    *(uint8_t*)0x7fff001fed25 = 0x69;
    *(uint8_t*)0x7fff001fed24 = 0x3f;
    *(uint8_t*)0x7fff001fed23 = 0xdd;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x34;
    *(uint64_t*)0x7fff001fed20 = v4468;

    // 0x1409f0b1d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0x60;
    *(uint64_t*)0x7fff001fed38 = v4648;

    // 0x1409f0bee: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2902;

    // 0x1409f0bfb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4911;

    // 0x1409f0c39: and esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t533;

    // 0x1409f0c3f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t534;
    *(uint8_t*)0x7fff001fee1e = t535;
    *(uint8_t*)0x7fff001fee1d = t536;
    *(uint8_t*)0x7fff001fee1c = t537;
    *(uint8_t*)0x7fff001fee1b = t538;
    *(uint8_t*)0x7fff001fee1a = t539;
    *(uint8_t*)0x7fff001fee19 = t540;
    *(uint64_t*)0x7fff001fee18 = v5011;

    // 0x1409f0c90: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t541;
    *(uint8_t*)0x7fff001fedd6 = t542;
    *(uint8_t*)0x7fff001fedd5 = t543;
    *(uint8_t*)0x7fff001fedd4 = t544;
    *(uint8_t*)0x7fff001fedd3 = t545;
    *(uint8_t*)0x7fff001fedd2 = t546;
    *(uint8_t*)0x7fff001fedd1 = t547;
    *(uint64_t*)0x7fff001fedd0 = v5110;

    // 0x1409f0ca3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd9f756cea49fa5cc;

    // 0x1409f0cac: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1409f0cb2: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1409f0cfa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x673bd25936d6805a;

    // 0x1409f0d03: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1409f0d06: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1409f0d46: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3a6712a84dc4605;

    // 0x1409f0d51: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1409f0d57: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1409f0d63: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x1409f0dca: mov ecx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x1409f0dd5: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x9e;
    *(uint8_t*)0x7fff001fed56 = 0xfc;
    *(uint8_t*)0x7fff001fed55 = 0x35;
    *(uint8_t*)0x7fff001fed54 = 0x58;
    *(uint8_t*)0x7fff001fed53 = 0xbe;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0xb7;
    *(uint64_t*)0x7fff001fed50 = v5504;

    // 0x1409f0dff: mov ecx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1409f0e35: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5615;

    // 0x1409f0e48: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5649;

    // 0x1409f0e72: cmp r10, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x1409f0e78: mov ebx, edx
    *(bytes<0>*)<sym> = t551;

    // 0x1409f0e7a: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t552;
    *(uint32_t*)0x7fff001fedb4 = t551;

    // 0x1409f0ea3: mov ecx, edx
    *(bytes<0>*)<sym> = t553;

    // 0x1409f0ebc: cmp r14, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x1409f0ec3: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t555;
    *(uint8_t*)0x7fff001fee2e = t555;

    // 0x1409f0eea: mov ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1409f0f0e: cmp r14, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x1409f0f14: mov ebx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1409f0f16: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = t559;
    *(uint32_t*)0x7fff001fedb8 = t558;

    // 0x1409f0f3c: mov ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1409f0f4b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t561;
    *(uint8_t*)0x7fff001fed5e = t562;
    *(uint8_t*)0x7fff001fed5d = t563;
    *(uint8_t*)0x7fff001fed5c = t564;
    *(uint8_t*)0x7fff001fed5b = t565;
    *(uint8_t*)0x7fff001fed5a = t566;
    *(uint8_t*)0x7fff001fed59 = t567;
    *(uint64_t*)0x7fff001fed58 = v5959;

    // 0x1409f0f56: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t568;
    *(uint8_t*)0x7fff001fed76 = t569;
    *(uint8_t*)0x7fff001fed75 = t570;
    *(uint8_t*)0x7fff001fed74 = t571;
    *(uint8_t*)0x7fff001fed73 = t572;
    *(uint8_t*)0x7fff001fed72 = t573;
    *(uint8_t*)0x7fff001fed71 = t574;
    *(uint64_t*)0x7fff001fed70 = v5676;

    // 0x1409f0f6d: movzx eax, r10b
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x1409f0f71: and eax, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1409f0f73: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t578;
    *(uint8_t*)0x7fff001fed96 = t579;
    *(uint8_t*)0x7fff001fed95 = t580;
    *(uint8_t*)0x7fff001fed94 = t581;
    *(uint8_t*)0x7fff001fed93 = t582;
    *(uint8_t*)0x7fff001fed92 = t583;
    *(uint8_t*)0x7fff001fed91 = t584;
    *(uint64_t*)0x7fff001fed90 = v6013;

    // 0x1409f0f82: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t585;
    *(uint8_t*)0x7fff001fede6 = t586;
    *(uint8_t*)0x7fff001fede5 = t587;
    *(uint8_t*)0x7fff001fede4 = t588;
    *(uint8_t*)0x7fff001fede3 = t589;
    *(uint8_t*)0x7fff001fede2 = t590;
    *(uint8_t*)0x7fff001fede1 = t591;
    *(uint64_t*)0x7fff001fede0 = v6035;

    // 0x1409f0fb1: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xd7;
    *(uint8_t*)0x7fff001fed9e = 0x7e;
    *(uint8_t*)0x7fff001fed9d = 0x82;
    *(uint8_t*)0x7fff001fed9c = 0x9d;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0xf5;
    *(uint8_t*)0x7fff001fed99 = 0xaa;
    *(uint64_t*)0x7fff001fed98 = v5464;

    // 0x1409f0fc9: mov ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1409f0ffe: mov ecx, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x1409f101f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6223;

    // 0x1409f103a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x1409f1064: mov ecx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x1409f107d: cmp r11, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x1409f1083: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t597;
    *(uint8_t*)0x7fff001fee2f = t597;

    // 0x1409f10a9: mov ecx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x1409f10b5: mov r11d, r15d
    *(bytes<0>*)<sym> = t599;

    // 0x1409f10cd: cmp r14, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x1409f10d3: mov r10d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1409f10d6: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t602;
    *(uint32_t*)0x7fff001fedbc = t601;

    // 0x1409f10fc: mov ecx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1409f110b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t604;
    *(uint8_t*)0x7fff001fed6e = t605;
    *(uint8_t*)0x7fff001fed6d = t606;
    *(uint8_t*)0x7fff001fed6c = t607;
    *(uint8_t*)0x7fff001fed6b = t608;
    *(uint8_t*)0x7fff001fed6a = t609;
    *(uint8_t*)0x7fff001fed69 = t610;
    *(uint64_t*)0x7fff001fed68 = v6510;

    // 0x1409f1155: movzx r12d, r11b
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x1409f1159: and r12d, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x1409f1163: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t614;
    *(uint8_t*)0x7fff001fedde = t615;
    *(uint8_t*)0x7fff001feddd = t616;
    *(uint8_t*)0x7fff001feddc = t617;
    *(uint8_t*)0x7fff001feddb = t618;
    *(uint8_t*)0x7fff001fedda = t619;
    *(uint8_t*)0x7fff001fedd9 = t620;
    *(uint64_t*)0x7fff001fedd8 = v6632;

    // 0x1409f116a: mov ecx, r14d
    *(bytes<0>*)<sym> = t621;

    // 0x1409f116d: and ecx, 0xae3ba4e7
    *(bytes<0>*)<sym> = t622;

    // 0x1409f11d8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t623;
    *(uint8_t*)0x7fff001fedd6 = t624;
    *(uint8_t*)0x7fff001fedd5 = t625;
    *(uint8_t*)0x7fff001fedd4 = t626;
    *(uint8_t*)0x7fff001fedd3 = t627;
    *(uint8_t*)0x7fff001fedd2 = t628;
    *(uint8_t*)0x7fff001fedd1 = t629;
    *(uint64_t*)0x7fff001fedd0 = v6771;

    // 0x1409f11eb: and r14d, 0x38b879c
    *(bytes<0>*)<sym> = t630;

    // 0x1409f11f5: cmp r9, rsi
    *(bytes<0>*)<sym> = t631;

    // 0x1409f11fc: or r8d, r14d
    *(bytes<0>*)<sym> = t632;

    // 0x1409f11ff: cmp rsi, rbx
    *(bytes<0>*)<sym> = t633;

    // 0x1409f1202: adc edi, 0
    *(bytes<0>*)<sym> = t634;

    // 0x1409f1205: sub edi, r8d
    *(bytes<0>*)<sym> = t635;

    // 0x1409f120b: add edi, 0x3c5c3ce
    *(bytes<0>*)<sym> = t636;

    // 0x1409f124d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t637;
    *(uint8_t*)0x7fff001fee06 = t638;
    *(uint8_t*)0x7fff001fee05 = t639;
    *(uint8_t*)0x7fff001fee04 = t640;
    *(uint8_t*)0x7fff001fee03 = t641;
    *(uint8_t*)0x7fff001fee02 = t642;
    *(uint8_t*)0x7fff001fee01 = t643;
    *(uint64_t*)0x7fff001fee00 = v6970;

    // 0x1409f127d: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t644;
    *(uint8_t*)0x7fff001fede6 = t645;
    *(uint8_t*)0x7fff001fede5 = t646;
    *(uint8_t*)0x7fff001fede4 = t647;
    *(uint8_t*)0x7fff001fede3 = t648;
    *(uint8_t*)0x7fff001fede2 = t649;
    *(uint8_t*)0x7fff001fede1 = t650;
    *(uint64_t*)0x7fff001fede0 = v6621;

    // 0x1409f12a1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t651;
    *(uint8_t*)0x7fff001fedf6 = t652;
    *(uint8_t*)0x7fff001fedf5 = t653;
    *(uint8_t*)0x7fff001fedf4 = t654;
    *(uint8_t*)0x7fff001fedf3 = t655;
    *(uint8_t*)0x7fff001fedf2 = t656;
    *(uint8_t*)0x7fff001fedf1 = t657;
    *(uint64_t*)0x7fff001fedf0 = v7069;

    // 0x1409f12d7: mov eax, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t601;

    // 0x1409f12fd: mov r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t558;

    // 0x1409f1308: movzx esi, r8b
    *(bytes<0>*)<sym> = t658;
    *(bytes<0>*)<sym> = t659;

    // 0x1409f130c: mov r8d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t551;

    // 0x1409f1310: and r8d, esi
    *(bytes<0>*)<sym> = t660;

    // 0x1409f1313: or r8d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x1409f132e: movzx esi, al
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x1409f1331: and r15d, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1409f1337: or r15d, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x1409f133a: or r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t666;

    // 0x1409f1352: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t667;
    *(uint8_t*)0x7fff001fee0e = t668;
    *(uint8_t*)0x7fff001fee0d = t669;
    *(uint8_t*)0x7fff001fee0c = t670;
    *(uint8_t*)0x7fff001fee0b = t671;
    *(uint8_t*)0x7fff001fee0a = t672;
    *(uint8_t*)0x7fff001fee09 = t673;
    *(uint64_t*)0x7fff001fee08 = v7295;

    // 0x1409f135d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t674;
    *(uint8_t*)0x7fff001fee16 = t675;
    *(uint8_t*)0x7fff001fee15 = t676;
    *(uint8_t*)0x7fff001fee14 = t677;
    *(uint8_t*)0x7fff001fee13 = t678;
    *(uint8_t*)0x7fff001fee12 = t679;
    *(uint8_t*)0x7fff001fee11 = t680;
    *(uint64_t*)0x7fff001fee10 = v7314;

    // 0x1409f13a5: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xf7e03e64;

    // 0x1409f13af: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xf7e03a64;

    // 0x1409f13cf: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7509;

    // 0x1409f13d7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7527;

    // 0x1409f13e1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfe03aed2;

    // 0x1409f13ff: mov qword ptr [r14 + r15], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7568;

    // 0x1409f1406: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x1fc512e;

    // 0x1409f1415: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfe01aed2;

    // 0x1409f1422: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t681;
    *(uint8_t*)0x7fff001fee46 = t682;
    *(uint8_t*)0x7fff001fee45 = t683;
    *(uint8_t*)0x7fff001fee44 = t684;
    *(uint8_t*)0x7fff001fee43 = t685;
    *(uint8_t*)0x7fff001fee42 = t686;
    *(uint8_t*)0x7fff001fee41 = t687;
    *(uint64_t*)0x7fff001fee40 = v7622;

    // 0x1409f1425: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t688;
    *(uint8_t*)0x7fff001fee4e = t689;
    *(uint8_t*)0x7fff001fee4d = t690;
    *(uint8_t*)0x7fff001fee4c = t691;
    *(uint8_t*)0x7fff001fee4b = t692;
    *(uint8_t*)0x7fff001fee4a = t693;
    *(uint8_t*)0x7fff001fee49 = t694;
    *(uint64_t*)0x7fff001fee48 = v6948;

    // 0x1409f1429: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t695;
    *(uint8_t*)0x7fff001fee76 = t696;
    *(uint8_t*)0x7fff001fee75 = t697;
    *(uint8_t*)0x7fff001fee74 = t698;
    *(uint8_t*)0x7fff001fee73 = t699;
    *(uint8_t*)0x7fff001fee72 = t700;
    *(uint8_t*)0x7fff001fee71 = t701;
    *(uint64_t*)0x7fff001fee70 = v7049;

    // 0x1409f1431: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t702;
    *(uint8_t*)0x7fff001fee96 = t703;
    *(uint8_t*)0x7fff001fee95 = t704;
    *(uint8_t*)0x7fff001fee94 = t705;
    *(uint8_t*)0x7fff001fee93 = t706;
    *(uint8_t*)0x7fff001fee92 = t707;
    *(uint8_t*)0x7fff001fee91 = t708;
    *(uint64_t*)0x7fff001fee90 = v7657;

    // 0x1409f1439: mov qword ptr [rax + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = t709;
    *(uint8_t*)0x7fff001fef26 = t710;
    *(uint8_t*)0x7fff001fef25 = t711;
    *(uint8_t*)0x7fff001fef24 = t712;
    *(uint8_t*)0x7fff001fef23 = t713;
    *(uint8_t*)0x7fff001fef22 = t714;
    *(uint8_t*)0x7fff001fef21 = t715;
    *(uint64_t*)0x7fff001fef20 = v7670;

    // 0x1409f1444: mov qword ptr [rax + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = t716;
    *(uint8_t*)0x7fff001fef1e = t717;
    *(uint8_t*)0x7fff001fef1d = t718;
    *(uint8_t*)0x7fff001fef1c = t719;
    *(uint8_t*)0x7fff001fef1b = t720;
    *(uint8_t*)0x7fff001fef1a = t721;
    *(uint8_t*)0x7fff001fef19 = t722;
    *(uint64_t*)0x7fff001fef18 = v7683;

    // 0x1409f1457: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0xe01aed2;

    // 0x1409f14ac: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t723;
    *(uint8_t*)0x7fff001fef2e = t724;
    *(uint8_t*)0x7fff001fef2d = t725;
    *(uint8_t*)0x7fff001fef2c = t726;
    *(uint8_t*)0x7fff001fef2b = t727;
    *(uint8_t*)0x7fff001fef2a = t728;
    *(uint8_t*)0x7fff001fef29 = t729;
    *(uint64_t*)0x7fff001fef28 = v7823;

    // 0x1409f1554: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v8006;

    // 0x1409f1577: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t737;
    *(uint8_t*)0x7fff001fef3e = t738;
    *(uint8_t*)0x7fff001fef3d = t739;
    *(uint8_t*)0x7fff001fef3c = t740;
    *(uint8_t*)0x7fff001fef3b = t741;
    *(uint8_t*)0x7fff001fef3a = t742;
    *(uint8_t*)0x7fff001fef39 = t743;
    *(uint64_t*)0x7fff001fef38 = v8037;

    // 0x1409f159a: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t744;
    *(uint8_t*)0x7fff001fef46 = t745;
    *(uint8_t*)0x7fff001fef45 = t746;
    *(uint8_t*)0x7fff001fef44 = t747;
    *(uint8_t*)0x7fff001fef43 = t748;
    *(uint8_t*)0x7fff001fef42 = t749;
    *(uint8_t*)0x7fff001fef41 = t750;
    *(uint64_t*)0x7fff001fef40 = v8068;

    // 0x1409f15c1: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t751;
    *(uint8_t*)0x7fff001fef96 = t752;
    *(uint8_t*)0x7fff001fef95 = t753;
    *(uint8_t*)0x7fff001fef94 = t754;
    *(uint8_t*)0x7fff001fef93 = t755;
    *(uint8_t*)0x7fff001fef92 = t756;
    *(uint8_t*)0x7fff001fef91 = t757;
    *(uint64_t*)0x7fff001fef90 = v8109;

    // 0x1409f162c: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t758;
    *(uint8_t*)0x7fff001fefb6 = t759;
    *(uint8_t*)0x7fff001fefb5 = t760;
    *(uint8_t*)0x7fff001fefb4 = t761;
    *(uint8_t*)0x7fff001fefb3 = t762;
    *(uint8_t*)0x7fff001fefb2 = t763;
    *(uint8_t*)0x7fff001fefb1 = t764;
    *(uint64_t*)0x7fff001fefb0 = v8251;

    // 0x1409f16b7: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t765;
    *(uint8_t*)0x7fff001fefde = t766;
    *(uint8_t*)0x7fff001fefdd = t767;
    *(uint8_t*)0x7fff001fefdc = t768;
    *(uint8_t*)0x7fff001fefdb = t769;
    *(uint8_t*)0x7fff001fefda = t770;
    *(uint8_t*)0x7fff001fefd9 = t771;
    *(uint64_t*)0x7fff001fefd8 = v8408;

    // 0x1409f16d2: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint8_t*)0x7fff001fefe4 = t775;
    *(uint8_t*)0x7fff001fefe3 = t776;
    *(uint8_t*)0x7fff001fefe2 = t777;
    *(uint8_t*)0x7fff001fefe1 = t778;
    *(uint64_t*)0x7fff001fefe0 = v8437;

    // 0x140498f32: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140498f37;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t779;

    // 0x140498f3f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140498f43;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t780;
    *(uint8_t*)0x7fff001feff6 = t781;
    *(uint8_t*)0x7fff001feff5 = t782;
    *(uint8_t*)0x7fff001feff4 = t783;
    *(uint8_t*)0x7fff001feff3 = t784;
    *(uint8_t*)0x7fff001feff2 = t785;
    *(uint8_t*)0x7fff001feff1 = t786;
    *(uint64_t*)0x7fff001feff0 = v8614;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t787;
    *(uint8_t*)0x7fff001fefee = t788;
    *(uint8_t*)0x7fff001fefed = t789;
    *(uint8_t*)0x7fff001fefec = t790;
    *(uint8_t*)0x7fff001fefeb = t791;
    *(uint8_t*)0x7fff001fefea = t792;
    *(uint8_t*)0x7fff001fefe9 = t793;
    *(uint64_t*)0x7fff001fefe8 = v8645;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xd8c4ef812ce85bac: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t794;
    *(uint8_t*)0xe975efdd1c8f1a34 = t794;

    // 0xd8c4ef812ce85bae: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t795;
    *(uint8_t*)0xe975efdd1c8f1a34 = t795;

    // 0xd8c4ef812ce85bb0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t796;
    *(uint8_t*)0xe975efdd1c8f1a34 = t796;

    // 0xd8c4ef812ce85bb2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t797;
    *(uint8_t*)0xe975efdd1c8f1a34 = t797;

    // 0xd8c4ef812ce85bb4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t798;
    *(uint8_t*)0xe975efdd1c8f1a34 = t798;

    // 0xd8c4ef812ce85bb6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t799;
    *(uint8_t*)0xe975efdd1c8f1a34 = t799;

    // 0xd8c4ef812ce85bb8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t800;
    *(uint8_t*)0xe975efdd1c8f1a34 = t800;

    // 0xd8c4ef812ce85bba: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t801;
    *(uint8_t*)0xe975efdd1c8f1a34 = t801;

    // 0xd8c4ef812ce85bbc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t802;
    *(uint8_t*)0xe975efdd1c8f1a34 = t802;

    // 0xd8c4ef812ce85bbe: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t803;
    *(uint8_t*)0xe975efdd1c8f1a34 = t803;

    // 0xd8c4ef812ce85bc0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t804;
    *(uint8_t*)0xe975efdd1c8f1a34 = t804;

    // 0xd8c4ef812ce85bc2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t805;
    *(uint8_t*)0xe975efdd1c8f1a34 = t805;

    // 0xd8c4ef812ce85bc4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t806;
    *(uint8_t*)0xe975efdd1c8f1a34 = t806;

    // 0xd8c4ef812ce85bc6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t807;
    *(uint8_t*)0xe975efdd1c8f1a34 = t807;

    // 0xd8c4ef812ce85bc8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t808;
    *(uint8_t*)0xe975efdd1c8f1a34 = t808;

    // 0xd8c4ef812ce85bca: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t809;
    *(uint8_t*)0xe975efdd1c8f1a34 = t809;

    // 0xd8c4ef812ce85bcc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t810;
    *(uint8_t*)0xe975efdd1c8f1a34 = t810;

    // 0xd8c4ef812ce85bce: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t811;
    *(uint8_t*)0xe975efdd1c8f1a34 = t811;

    // 0xd8c4ef812ce85bd0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t812;
    *(uint8_t*)0xe975efdd1c8f1a34 = t812;

    // 0xd8c4ef812ce85bd2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t813;
    *(uint8_t*)0xe975efdd1c8f1a34 = t813;

    // 0xd8c4ef812ce85bd4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t814;
    *(uint8_t*)0xe975efdd1c8f1a34 = t814;

    // 0xd8c4ef812ce85bd6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t815;
    *(uint8_t*)0xe975efdd1c8f1a34 = t815;

    // 0xd8c4ef812ce85bd8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t816;
    *(uint8_t*)0xe975efdd1c8f1a34 = t816;

    // 0xd8c4ef812ce85bda: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t817;
    *(uint8_t*)0xe975efdd1c8f1a34 = t817;

    // 0xd8c4ef812ce85bdc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t818;
    *(uint8_t*)0xe975efdd1c8f1a34 = t818;

    // 0xd8c4ef812ce85bde: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t819;
    *(uint8_t*)0xe975efdd1c8f1a34 = t819;

    // 0xd8c4ef812ce85be0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t820;
    *(uint8_t*)0xe975efdd1c8f1a34 = t820;

    // 0xd8c4ef812ce85be2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t821;
    *(uint8_t*)0xe975efdd1c8f1a34 = t821;

    // 0xd8c4ef812ce85be4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t822;
    *(uint8_t*)0xe975efdd1c8f1a34 = t822;

    // 0xd8c4ef812ce85be6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t823;
    *(uint8_t*)0xe975efdd1c8f1a34 = t823;

    // 0xd8c4ef812ce85be8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t824;
    *(uint8_t*)0xe975efdd1c8f1a34 = t824;

    // 0xd8c4ef812ce85bea: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t825;
    *(uint8_t*)0xe975efdd1c8f1a34 = t825;

    // 0xd8c4ef812ce85bec: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t826;
    *(uint8_t*)0xe975efdd1c8f1a34 = t826;

    // 0xd8c4ef812ce85bee: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t827;
    *(uint8_t*)0xe975efdd1c8f1a34 = t827;

    // 0xd8c4ef812ce85bf0: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t828;
    *(uint8_t*)0xe975efdd1c8f1a34 = t828;

    // 0xd8c4ef812ce85bf2: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t829;
    *(uint8_t*)0xe975efdd1c8f1a34 = t829;

    // 0xd8c4ef812ce85bf4: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t830;
    *(uint8_t*)0xe975efdd1c8f1a34 = t830;

    // 0xd8c4ef812ce85bf6: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t831;
    *(uint8_t*)0xe975efdd1c8f1a34 = t831;

    // 0xd8c4ef812ce85bf8: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t832;
    *(uint8_t*)0xe975efdd1c8f1a34 = t832;

    // 0xd8c4ef812ce85bfa: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t833;
    *(uint8_t*)0xe975efdd1c8f1a34 = t833;

    // 0xd8c4ef812ce85bfc: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t834;
    *(uint8_t*)0xe975efdd1c8f1a34 = t834;

    // 0xd8c4ef812ce85bfe: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t835;
    *(uint8_t*)0xe975efdd1c8f1a34 = t835;

    // 0xd8c4ef812ce85c00: add byte ptr [rax], al
    *(uint8_t*)0xe975efdd1c8f1a34 = t836;
    *(uint8_t*)0xe975efdd1c8f1a34 = t836;
```
