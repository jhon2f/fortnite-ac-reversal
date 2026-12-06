# Devirtualized pseudocode — chain bdll_1803d08fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d08fd` |
| seed | `0xc95f99d7f688cf2e` |
| insns_emulated | `1223` |
| expected_insns | `2612` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1113 |
| raw mem_writes | 1117 |
| stmts after lifting | 2230 |
| constant-only writes before fold | 1269 |
| constant-only writes after fold  | 1269 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v4110 * v3001)
    t2 = (v4116 & v4112)
    t3 = (v4125 & v4127)
    t4 = (v4143 >> 0x24)
    t5 = zext<?>(v4160)
    t6 = (v4161 << 0x24)
    t7 = (v4169 | v4129)
    t8 = (v4183 - v4176)
    t9 = (v4356 & v4127)
   t10 = zext<?>(v4386)
   t11 = (v4387 << 0x24)
   t12 = (v4395 | v4364)
   t13 = (v4531 - v4402)
   t14 = (v4946 * v3001)
   t15 = (v4954 ^ v4952)
   t16 = (v4958 * v4952)
   t17 = (v4969 >> 0x3c)
   t18 = (v4978 >> 0x20)
   t19 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t20 = (v4987 ^ v4965)
   t21 = (v5004 * v4952)
   t22 = (v5017 ^ v5015)
   t23 = (v5019 * v5015)
   t24 = (v5030 >> 0x3c)
   t25 = (v5039 >> 0x20)
   t26 = (v5041 >> (zext<64>(extract<7:0>(v5032)) & 0x3f))
   t27 = (v5048 ^ v5026)
   t28 = (v5055 * v5015)
   t29 = (v5062 ^ v5011)
   t30 = (v5073 ^ v5066)
   t31 = (v5084 ^ v5082)
   t32 = (v5097 * v5082)
   t33 = (v5108 >> 0x3c)
   t34 = (v5117 >> 0x20)
   t35 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t36 = (v5126 ^ v5104)
   t37 = (v5133 * v5082)
   t38 = (v5140 ^ v5011)
   t39 = (v5151 ^ v5144)
   t40 = (v5153 | v5075)
   t41 = concat(0x0, ((v5172 == 1) ? 0x1 : 0x0))
   t42 = (v5178 ^ v5176)
   t43 = (v5180 * v5176)
   t44 = (v5191 >> 0x3c)
   t45 = (v5200 >> 0x20)
   t46 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t47 = (v5209 ^ v5187)
   t48 = (v5216 * v5176)
   t49 = (v5223 ^ v5011)
   t50 = concat(0x0, ((v5242 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5248)
   t52 = (v4996 * v5256)
   t53 = (v5278 - v5286)
   t54 = (v5298 + v5290)
   t55 = (v5312 - v5286)
   t56 = (v5286 + v5310)
   t57 = (v5328 + v5332)
   t58 = (v5320 - v5332)
   t59 = (v5356 & v5352)
   t60 = (v5358 + v5358)
   t61 = (v5352 + v5354)
   t62 = (v5373 - v5365)
   t63 = (v5391 & v5393)
   t64 = (v5381 & v5393)
   t65 = (v5383 & v5393)
   t66 = (v5422 >> 0x24)
   t67 = (v5354 >> 0x23)
   t68 = zext<?>(v5438)
   t69 = concat(0x0, (((~(v5457) & ~(v5461)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5465)
   t71 = zext<?>(v5481)
   t72 = zext<?>(v5499)
   t73 = zext<?>(v5508)
   t74 = (v5509 << 0x24)
   t75 = (v5517 | v5409)
   t76 = (v5542 - v5524)
   t77 = (v5558 + v5550)
   t78 = (v5568 + v5524)
   t79 = (v5699 ^ v5697)
   t80 = (v5701 * v5697)
   t81 = (v5712 >> 0x3c)
   t82 = (v5721 >> 0x20)
   t83 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
   t84 = (v5730 ^ v5708)
   t85 = (v5743 * v5697)
   t86 = (v5750 ^ v5011)
   t87 = (v5761 + v5754)
   t88 = (v5763 * v5249)
   t89 = (v6025 - v5986)
   t90 = (v6035 + v5986)
   t91 = (v6245 - v6237)
   t92 = (v6255 + v6247)
   t93 = (v6023 - v6269)
   t94 = (v6351 - v6269)
   t95 = (v6353 - v6307)
   t96 = (v6514 + v6269)
   t97 = (v6516 + v6307)
   t98 = (v6524 + v6556)
   t99 = (v6750 - v6269)
  t100 = (v6752 - v6307)
  t101 = (v6760 - v6556)
  t102 = (v6816 + v6768)
  t103 = (v6846 - v6269)
  t104 = (v6853 - v6307)
  t105 = (v6861 - v6556)
  t106 = (v6910 + v6902)
  t107 = (v6920 + v6894)
  t108 = -(v6949)
  t109 = (v6951 * v6959)
  t110 = (v6949 + v6961)
  t111 = -(v6965)
  t112 = (v6998 - v6965)
  t113 = (v7008 - v6965)
  t114 = (v6965 + v6994)
  t115 = (v7000 + v3098)
  t116 = (v7020 - v6994)
  t117 = (v6961 + v6994)
  t118 = (v7010 - v6994)
  t119 = (v7028 + v7052)
  t120 = (v7018 + v7064)
  t121 = (v7036 + v7064)
  t122 = (v7044 - v7064)
  t123 = -(v7076)
  t124 = (v7068 + v7107)
  t125 = (v7084 - v7107)
  t126 = (v7129 + v7111)
  t127 = (v7143 - v7145)
  t128 = (v5524 + v7147)
  t129 = (v7155 * v6959)
  t130 = (v7180 - v7163)
  t131 = (v7194 - v7163)
  t132 = (v7163 + v7190)
  t133 = (v7202 - v7190)
  t134 = (v7141 - v7210)
  t135 = (v7210 + v7145)
  t136 = (v7212 - v7236)
  t137 = (v7228 + v7236)
  t138 = (v7256 + v7248)
  t139 = (v7258 + v7266)
  t140 = (v7282 - v7289)
  t141 = (v7299 + v7291)
  t142 = (v7301 * v7167)
  t143 = (v7289 + v7309)
  t144 = -(v7313)
  t145 = (v7313 + v7329)
  t146 = (v7309 + v7329)
  t147 = (v7337 - v7329)
  t148 = -(v7347)
  t149 = (v7345 + v7371)
  t150 = (v7355 - v7371)
  t151 = (v7402 + v7375)
  t152 = (v7416 - v7414)
  t153 = (v7418 + v3098)
  t154 = -(v7414)
  t155 = (v7426 - v7444)
  t156 = (v7448 + v7456)
  t157 = (v7466 + v7444)
  t158 = (v7414 + v7470)
  t159 = -(v7470)
  t160 = (v7501 + v7478)
  t161 = concat(extract<63:8>(v7190), 0x0)
  t162 = -(v7715)
  t163 = (v7715 + v7727)
  t164 = (v7739 - v7731)
  t165 = (v7731 + v7751)
  t166 = (v7751 + v7727)
  t167 = (v7719 - v7763)
  t168 = -(v7763)
  t169 = (v7811 + v7793)
  t170 = (v7866 ^ v7862)
  t171 = (v7868 * v7862)
  t172 = (v7879 >> 0x3c)
  t173 = (v7888 >> 0x20)
  t174 = (v7890 >> (zext<64>(extract<7:0>(v7881)) & 0x3f))
  t175 = (v7864 ^ v7911)
  t176 = (v7913 * v7911)
  t177 = (v7924 >> 0x3c)
  t178 = (v7933 >> 0x20)
  t179 = (v7935 >> (zext<64>(extract<7:0>(v7926)) & 0x3f))
  t180 = zext<?>(v7949)
  t181 = zext<?>(v7957)
  t182 = zext<?>(v7962)
  t183 = zext<?>(v7970)
  t184 = zext<?>(v7975)
  t185 = zext<?>(v7987)
  t186 = zext<?>(v7995)
  t187 = zext<?>(v8008)
  t188 = zext<?>(v8024)
  t189 = concat(extract<63:8>(v7983), (extract<7:0>(v7975) ^ 0x19))
  t190 = concat(extract<63:8>(v7983), ((extract<7:0>(v7975) ^ 0x19) + 0xf8))
  t191 = zext<?>(v8049)
  t192 = zext<?>(v8054)
  t193 = zext<?>(v8079)
  t194 = zext<?>(v8092)
  t195 = zext<?>(v8102)
  t196 = zext<?>(v8116)
  t197 = (v8117 + v8112)
  t198 = (v8124 * v8140)
  t199 = (v8086 + v8142)
  t200 = (v8132 - v8142)
  t201 = (v8196 + v8146)
  t202 = (v8330 * v8140)
  t203 = (v8336 * v8140)
  t204 = (v8338 + v8342)
  t205 = (v8338 - v8346)
  t206 = (v8358 + v8350)
  t207 = (v8342 + v8372)
  t208 = (v8372 - v8388)
  t209 = (v8400 + v8392)
  t210 = (v8392 - v8410)
  t211 = (v8422 + v8414)
  t212 = (v8444 + v8436)
  t213 = (v8332 + v2961)
  t214 = (v8458 + v8346)
  t215 = (v8474 + v8388)
  t216 = (v8482 + v8410)
  t217 = (v8498 + v8454)
  t218 = (v8506 + v6926)
  t219 = (v8522 + v8514)
  t220 = (v8678 * v8676)
  t221 = (v8684 >> 0x20)
  t222 = (v8693 >> 0x3c)
  t223 = (v8686 >> (zext<64>(extract<7:0>(v8695)) & 0x3f))
  t224 = (v8702 ^ v8680)
  t225 = (v8709 * v8676)
  t226 = (v8716 ^ v8564)
  t227 = (v8727 * v8720)
  t228 = (v8733 ^ v8729)
  t229 = (v8742 * v8720)
  t230 = (v8748 ^ v8744)
  t231 = (v8757 * v8720)
  t232 = (v8763 ^ v8759)
  t233 = (v8782 * v8674)
  t234 = extract<127:64>((zext<?>(v8782) * zext<?>(v8674)))
  t235 = extract<63:0>(bvudiv(concat(v8785, v8784), zext<?>(v8672)))
  t236 = extract<63:0>(bvurem(concat(v8785, v8784), zext<?>(v8672)))
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2247)
  t294 = extract<55:48>(v2247)
  t295 = extract<47:40>(v2247)
  t296 = extract<39:32>(v2247)
  t297 = extract<31:24>(v2247)
  t298 = extract<23:16>(v2247)
  t299 = extract<15:8>(v2247)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2805)
  t322 = extract<55:48>(v2805)
  t323 = extract<47:40>(v2805)
  t324 = extract<39:32>(v2805)
  t325 = extract<31:24>(v2805)
  t326 = extract<23:16>(v2805)
  t327 = extract<15:8>(v2805)
  t328 = extract<63:56>(v2919)
  t329 = extract<55:48>(v2919)
  t330 = extract<47:40>(v2919)
  t331 = extract<39:32>(v2919)
  t332 = extract<31:24>(v2919)
  t333 = extract<23:16>(v2919)
  t334 = extract<15:8>(v2919)
  t335 = extract<63:56>(v3001)
  t336 = extract<55:48>(v3001)
  t337 = extract<47:40>(v3001)
  t338 = extract<39:32>(v3001)
  t339 = extract<31:24>(v3001)
  t340 = extract<23:16>(v3001)
  t341 = extract<15:8>(v3001)
  t342 = extract<63:56>(v3014)
  t343 = extract<55:48>(v3014)
  t344 = extract<47:40>(v3014)
  t345 = extract<39:32>(v3014)
  t346 = extract<31:24>(v3014)
  t347 = extract<23:16>(v3014)
  t348 = extract<15:8>(v3014)
  t349 = extract<63:56>(v3027)
  t350 = extract<55:48>(v3027)
  t351 = extract<47:40>(v3027)
  t352 = extract<39:32>(v3027)
  t353 = extract<31:24>(v3027)
  t354 = extract<23:16>(v3027)
  t355 = extract<15:8>(v3027)
  t356 = extract<63:56>(v3040)
  t357 = extract<55:48>(v3040)
  t358 = extract<47:40>(v3040)
  t359 = extract<39:32>(v3040)
  t360 = extract<31:24>(v3040)
  t361 = extract<23:16>(v3040)
  t362 = extract<15:8>(v3040)
  t363 = extract<63:56>(v3053)
  t364 = extract<55:48>(v3053)
  t365 = extract<47:40>(v3053)
  t366 = extract<39:32>(v3053)
  t367 = extract<31:24>(v3053)
  t368 = extract<23:16>(v3053)
  t369 = extract<15:8>(v3053)
  t370 = extract<63:56>(v3066)
  t371 = extract<55:48>(v3066)
  t372 = extract<47:40>(v3066)
  t373 = extract<39:32>(v3066)
  t374 = extract<31:24>(v3066)
  t375 = extract<23:16>(v3066)
  t376 = extract<15:8>(v3066)
  t377 = (v4129 - v4118)
  t378 = (extract<31:0>(v4145) + zext<?>(v4154))
  t379 = (extract<31:0>(v4145) + zext<?>(v4380))
  t380 = extract<63:56>(v4541)
  t381 = extract<55:48>(v4541)
  t382 = extract<47:40>(v4541)
  t383 = extract<39:32>(v4541)
  t384 = extract<31:24>(v4541)
  t385 = extract<23:16>(v4541)
  t386 = extract<15:8>(v4541)
  t387 = extract<63:56>(v4956)
  t388 = extract<55:48>(v4956)
  t389 = extract<47:40>(v4956)
  t390 = extract<39:32>(v4956)
  t391 = extract<31:24>(v4956)
  t392 = extract<23:16>(v4956)
  t393 = extract<15:8>(v4956)
  t394 = (v5227 - v5234)
  t395 = (extract<31:0>(v5246) & extract<31:0>(v5174))
  t396 = extract<63:56>(v5249)
  t397 = extract<55:48>(v5249)
  t398 = extract<47:40>(v5249)
  t399 = extract<39:32>(v5249)
  t400 = extract<31:24>(v5248)
  t401 = extract<23:16>(v5248)
  t402 = extract<15:8>(v5248)
  t403 = (extract<31:0>(v5431) & 0xf26c878)
  t404 = (v5409 - v5402)
  t405 = (extract<31:0>(v5463) | v5438)
  t406 = (v5402 - v5395)
  t407 = (extract<31:0>(v5424) + zext<?>(v5475))
  t408 = (v5481 - v5465)
  t409 = (v5499 + 0x793643c)
  t410 = extract<63:56>(v5572)
  t411 = extract<55:48>(v5572)
  t412 = extract<47:40>(v5572)
  t413 = extract<39:32>(v5572)
  t414 = extract<31:24>(v5572)
  t415 = extract<23:16>(v5572)
  t416 = extract<15:8>(v5572)
  t417 = extract<63:56>(v6926)
  t418 = extract<55:48>(v6926)
  t419 = extract<47:40>(v6926)
  t420 = extract<39:32>(v6926)
  t421 = extract<31:24>(v6926)
  t422 = extract<23:16>(v6926)
  t423 = extract<15:8>(v6926)
  t424 = extract<63:56>(v7552)
  t425 = extract<55:48>(v7552)
  t426 = extract<47:40>(v7552)
  t427 = extract<39:32>(v7552)
  t428 = extract<31:24>(v7552)
  t429 = extract<23:16>(v7552)
  t430 = extract<15:8>(v7552)
  t431 = extract<63:56>(v7133)
  t432 = extract<55:48>(v7133)
  t433 = extract<47:40>(v7133)
  t434 = extract<39:32>(v7133)
  t435 = extract<31:24>(v7133)
  t436 = extract<23:16>(v7133)
  t437 = extract<15:8>(v7133)
  t438 = extract<63:56>(v7272)
  t439 = extract<55:48>(v7272)
  t440 = extract<47:40>(v7272)
  t441 = extract<39:32>(v7272)
  t442 = extract<31:24>(v7272)
  t443 = extract<23:16>(v7272)
  t444 = extract<15:8>(v7272)
  t445 = extract<63:56>(v7406)
  t446 = extract<55:48>(v7406)
  t447 = extract<47:40>(v7406)
  t448 = extract<39:32>(v7406)
  t449 = extract<31:24>(v7406)
  t450 = extract<23:16>(v7406)
  t451 = extract<15:8>(v7406)
  t452 = extract<63:56>(v7505)
  t453 = extract<55:48>(v7505)
  t454 = extract<47:40>(v7505)
  t455 = extract<39:32>(v7505)
  t456 = extract<31:24>(v7505)
  t457 = extract<23:16>(v7505)
  t458 = extract<15:8>(v7505)
  t459 = extract<63:56>(v7663)
  t460 = extract<55:48>(v7663)
  t461 = extract<47:40>(v7663)
  t462 = extract<39:32>(v7663)
  t463 = extract<31:24>(v7663)
  t464 = extract<23:16>(v7663)
  t465 = extract<15:8>(v7663)
  t466 = extract<63:56>(v7696)
  t467 = extract<55:48>(v7696)
  t468 = extract<47:40>(v7696)
  t469 = extract<39:32>(v7696)
  t470 = extract<31:24>(v7696)
  t471 = extract<23:16>(v7696)
  t472 = extract<15:8>(v7696)
  t473 = extract<63:56>(v7815)
  t474 = extract<55:48>(v7815)
  t475 = extract<47:40>(v7815)
  t476 = extract<39:32>(v7815)
  t477 = extract<31:24>(v7815)
  t478 = extract<23:16>(v7815)
  t479 = extract<15:8>(v7815)
  t480 = (extract<31:0>(v7875) ^ extract<31:0>(v7897))
  t481 = (0xa7176925 * v7949)
  t482 = (extract<31:0>(v7920) ^ extract<31:0>(v7942))
  t483 = (0xad373775 * v7962)
  t484 = (v7970 ^ v7957)
  t485 = (v7975 ^ 0x910594af)
  t486 = (v7987 + 0xf822e0c0)
  t487 = (v7975 ^ 0x7556151)
  t488 = (v8008 + 0x23390800)
  t489 = ((extract<7:0>(v7975) ^ 0x19) + 0xf8)
  t490 = zext<?>(v8048)
  t491 = (v8049 & 0x1f)
  t492 = (0x2e3fb667 * v8054)
  t493 = (v8024 << (zext<?>(v8048) & 0x1f))
  t494 = (v8024 >> (zext<32>(extract<7:0>(v8079)) & 0x1f))
  t495 = (v8102 | v8092)
  t496 = extract<63:56>(v8200)
  t497 = extract<55:48>(v8200)
  t498 = extract<47:40>(v8200)
  t499 = extract<39:32>(v8200)
  t500 = extract<31:24>(v8200)
  t501 = extract<23:16>(v8200)
  t502 = extract<15:8>(v8200)
  t503 = extract<63:56>(v8600)
  t504 = extract<55:48>(v8600)
  t505 = extract<47:40>(v8600)
  t506 = extract<39:32>(v8600)
  t507 = extract<31:24>(v8600)
  t508 = extract<23:16>(v8600)
  t509 = extract<15:8>(v8600)
  t510 = extract<63:56>(v8558)
  t511 = extract<55:48>(v8558)
  t512 = extract<47:40>(v8558)
  t513 = extract<39:32>(v8558)
  t514 = extract<31:24>(v8558)
  t515 = extract<23:16>(v8558)
  t516 = extract<15:8>(v8558)
  t517 = extract<63:56>(v8592)
  t518 = extract<55:48>(v8592)
  t519 = extract<47:40>(v8592)
  t520 = extract<39:32>(v8592)
  t521 = extract<31:24>(v8592)
  t522 = extract<23:16>(v8592)
  t523 = extract<15:8>(v8592)
  t524 = (v8750 & v8735)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ba77d7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801d169e: mov rbp, rsp
    rbp = v2770;

    // 0x1801d16a8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1801d16b3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1801d16bc: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1801d16c4: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1801d171e: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1801d1743: imul rcx, rdx
    rcx = v2851;

    // 0x1801d1747: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1801d175d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1801d1766: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1801d1775: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1801d1784: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1801d1793: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1801d17a2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1801d17b1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1801d17d8: mov rdi, r9
    rdi = v2820;

    // 0x1801d17e9: mov r11, rax
    r11 = v3098;

    // 0x1801d1800: mov rcx, rdx
    rcx = v3094;

    // 0x1801d1819: sub r9, rdx
    r9 = v3178;

    // 0x1801d182c: mov r8, rdi
    r8 = v3105;

    // 0x1801d182f: mov rdi, rdx
    rdi = v3094;

    // 0x1801d184c: mov r10, rdx
    r10 = v3094;

    // 0x1801d185d: mov r15, rdx
    r15 = v3094;

    // 0x1801d1860: xor r15, r9
    r15 = v3278;

    // 0x1801d1867: mov rcx, r15
    rcx = v3289;

    // 0x1801d186e: mov r14, r15
    r14 = v3289;

    // 0x1801d1892: mov r15, rdx
    r15 = v3094;

    // 0x1801d1895: xor r15, rdi
    r15 = v3345;

    // 0x1801d189c: mov rcx, r15
    rcx = v3356;

    // 0x1801d18a3: mov r9, r15
    r9 = v3356;

    // 0x1801d18c8: mov r12, rdx
    r12 = v3094;

    // 0x1801d18cb: xor r12, r15
    r12 = v3403;

    // 0x1801d18d2: mov rcx, r12
    rcx = v3425;

    // 0x1801d18d9: mov rdi, r12
    rdi = v3425;

    // 0x1801d1904: xor rdx, r14
    rdx = v3481;

    // 0x1801d190b: mov rcx, rdx
    rcx = v3490;

    // 0x1801d1912: mov r15, rdx
    r15 = v3490;

    // 0x1801d194c: mov rdi, r11
    rdi = v3136;

    // 0x1801d1972: imul rax, rcx
    rax = v3151;

    // 0x1801d1979: mov rax, qword ptr [rbp - 0xb8]
    rax = v2961;

    // 0x1801d19a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3079;

    // 0x1801d19b8: mov r10, rcx
    r10 = v3696;

    // 0x1801d19bb: mov r11, rcx
    r11 = v3696;

    // 0x1801d19be: xor r10, r9
    r10 = v3698;

    // 0x1801d19c5: mov rcx, r10
    rcx = v3711;

    // 0x1801d19cc: mov rdi, r10
    rdi = v3711;

    // 0x1801d19e0: mov r14, r11
    r14 = v3702;

    // 0x1801d19e3: mov r15, r11
    r15 = v3702;

    // 0x1801d19e6: xor r14, rbx
    r14 = v3740;

    // 0x1801d19ed: mov rcx, r14
    rcx = v3753;

    // 0x1801d19f4: mov r11, r14
    r11 = v3753;

    // 0x1801d1a2d: mov r10, r15
    r10 = v3744;

    // 0x1801d1a30: xor r10, rdi
    r10 = v3820;

    // 0x1801d1a37: mov rcx, r10
    rcx = v3842;

    // 0x1801d1a3e: mov rbx, r10
    rbx = v3842;

    // 0x1801d1a66: mov r14, qword ptr [rbp - 0x20]
    r14 = v2906;

    // 0x1801d1a6a: imul rdx, r14
    rdx = v3636;

    // 0x1801d1a70: or rcx, r9
    rcx = v3813;

    // 0x1801d1a81: mov r10, r15
    r10 = v3744;

    // 0x1801d1a84: xor r10, r9
    r10 = v3931;

    // 0x1801d1a8b: mov rcx, r10
    rcx = v3942;

    // 0x1801d1a92: mov rbx, r10
    rbx = v3942;

    // 0x1801d1ac0: imul rax, r13
    rax = v3686;

    // 0x1801d1ac8: mov r12, qword ptr [rbp - 0x28]
    r12 = v3109;

    // 0x1801d1acc: mov rcx, r12
    rcx = v4025;

    // 0x1801d1ae5: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x1801d1aef: mov r11, qword ptr [rbp - 0x18]
    r11 = v2876;

    // 0x1801d1af3: imul rax, r11
    rax = v4055;

    // 0x1801d1b19: imul rcx, qword ptr [rbp - 0x70]
    rcx = t1;

    // 0x1801d1b28: and rax, rcx
    rax = t2;

    // 0x1801d1b2b: lea rsi, [rdi + rcx]
    rsi = v4112;

    // 0x1801d1b39: and rsi, rdx
    rsi = t3;

    // 0x1801d1b40: mov rbx, rcx
    rbx = v4112;

    // 0x1801d1b43: shr rbx, 0x24
    rbx = t4;

    // 0x1801d1b4a: adc edi, ebx
    rdi = t5;

    // 0x1801d1b4c: shl rdi, 0x24
    rdi = t6;

    // 0x1801d1b50: or rdi, rsi
    rdi = t7;

    // 0x1801d1b57: sub rax, rdi
    rax = t8;

    // 0x1801d1b5a: imul rax, r14
    rax = v4185;

    // 0x1801d1ba9: imul rsi, r14
    rsi = v4227;

    // 0x1801d1bc0: imul r10, r13
    r10 = v4254;

    // 0x1801d1bcd: imul r9, r11
    r9 = v4296;

    // 0x1801d1be9: mov rax, r11
    rax = v4334;

    // 0x1801d1bef: add rcx, r11
    rcx = v4112;

    // 0x1801d1bf2: and rcx, rdx
    rcx = t9;

    // 0x1801d1bfc: adc r11d, ebx
    r11 = t10;

    // 0x1801d1bff: shl r11, 0x24
    r11 = t11;

    // 0x1801d1c03: or r11, rcx
    r11 = t12;

    // 0x1801d1c5d: sub r10, r11
    r10 = t13;

    // 0x1801d1c60: imul r10, r14
    r10 = v4533;

    // 0x1801d1c68: mov r10, rsi
    r10 = v4463;

    // 0x1801d1d33: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x1801d1d48: mov r13, qword ptr [rbp - 0x68]
    r13 = v3204;

    // 0x1801d1d5c: imul rcx, qword ptr [rbp - 0x70]
    rcx = t14;

    // 0x1801d1d6b: mov r9, rcx
    r9 = v4948;

    // 0x1801d1d6e: mov r10, rcx
    r10 = v4948;

    // 0x1801d1d71: xor r9, rdi
    r9 = t15;

    // 0x1801d1d74: imul r9, rdi
    r9 = t16;

    // 0x1801d1d78: mov rcx, r9
    rcx = v4965;

    // 0x1801d1d7b: shr rcx, 0x3c
    rcx = t17;

    // 0x1801d1d7f: mov r14, r9
    r14 = v4965;

    // 0x1801d1d82: shr r14, 0x20
    r14 = t18;

    // 0x1801d1d86: shr r14, cl
    r14 = t19;

    // 0x1801d1d96: xor r14, r9
    r14 = t20;

    // 0x1801d1d99: imul r14, rdi
    r14 = t21;

    // 0x1801d1da7: mov rdi, r10
    rdi = v4956;

    // 0x1801d1daa: xor rdi, rsi
    rdi = t22;

    // 0x1801d1dad: imul rdi, rsi
    rdi = t23;

    // 0x1801d1db1: mov rcx, rdi
    rcx = v5026;

    // 0x1801d1db4: shr rcx, 0x3c
    rcx = t24;

    // 0x1801d1db8: mov r9, rdi
    r9 = v5026;

    // 0x1801d1dbb: shr r9, 0x20
    r9 = t25;

    // 0x1801d1dbf: shr r9, cl
    r9 = t26;

    // 0x1801d1dc2: xor r9, rdi
    r9 = t27;

    // 0x1801d1dc5: imul r9, rsi
    r9 = t28;

    // 0x1801d1dc9: xor r9, r14
    r9 = t29;

    // 0x1801d1dd6: xor rdi, r9
    rdi = t30;

    // 0x1801d1de3: mov r9, r10
    r9 = v4956;

    // 0x1801d1dea: xor r9, rsi
    r9 = t31;

    // 0x1801d1ded: imul r9, rsi
    r9 = t32;

    // 0x1801d1df1: mov rcx, r9
    rcx = v5104;

    // 0x1801d1df4: shr rcx, 0x3c
    rcx = t33;

    // 0x1801d1df8: mov rbx, r9
    rbx = v5104;

    // 0x1801d1dfb: shr rbx, 0x20
    rbx = t34;

    // 0x1801d1dff: shr rbx, cl
    rbx = t35;

    // 0x1801d1e02: xor rbx, r9
    rbx = t36;

    // 0x1801d1e05: imul rbx, rsi
    rbx = t37;

    // 0x1801d1e09: xor rbx, r14
    rbx = t38;

    // 0x1801d1e16: xor rcx, rbx
    rcx = t39;

    // 0x1801d1e1b: or rcx, rdi
    rcx = t40;

    // 0x1801d1e1e: sete sil
    rsi = t41;

    // 0x1801d1e2c: mov r9, r10
    r9 = v4956;

    // 0x1801d1e2f: xor r9, rdi
    r9 = t42;

    // 0x1801d1e32: imul r9, rdi
    r9 = t43;

    // 0x1801d1e36: mov rcx, r9
    rcx = v5187;

    // 0x1801d1e39: shr rcx, 0x3c
    rcx = t44;

    // 0x1801d1e3d: mov rbx, r9
    rbx = v5187;

    // 0x1801d1e40: shr rbx, 0x20
    rbx = t45;

    // 0x1801d1e44: shr rbx, cl
    rbx = t46;

    // 0x1801d1e47: xor rbx, r9
    rbx = t47;

    // 0x1801d1e4a: imul rbx, rdi
    rbx = t48;

    // 0x1801d1e4e: xor rbx, r14
    rbx = t49;

    // 0x1801d1e63: sete cl
    rcx = t50;

    // 0x1801d1e66: and ecx, esi
    rcx = t51;

    // 0x1801d1e68: mov rax, rcx
    rax = v5249;

    // 0x1801d1e7f: imul r8, rax
    r8 = t52;

    // 0x1801d1e83: sub rcx, r8
    rcx = t53;

    // 0x1801d1e90: add rsi, rcx
    rsi = t54;

    // 0x1801d1e9e: sub rcx, r8
    rcx = t55;

    // 0x1801d1ea1: lea rdx, [r8 + rax]
    rdx = t56;

    // 0x1801d1ea5: mov r10, qword ptr [rbp - 0x20]
    r10 = v2906;

    // 0x1801d1ea9: imul rsi, r10
    rsi = v5300;

    // 0x1801d1ead: add rdx, rsi
    rdx = t57;

    // 0x1801d1eb0: sub rcx, rsi
    rcx = t58;

    // 0x1801d1ebd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2805;

    // 0x1801d1ec1: mov r8, rbx
    r8 = v5354;

    // 0x1801d1ec4: and r8, rsi
    r8 = t59;

    // 0x1801d1ec7: add r8, r8
    r8 = t60;

    // 0x1801d1eca: add rsi, rbx
    rsi = t61;

    // 0x1801d1ecd: mov rdi, rsi
    rdi = v5373;

    // 0x1801d1ed0: sub rsi, r8
    rsi = t62;

    // 0x1801d1ed3: mov r9, rbx
    r9 = v5354;

    // 0x1801d1ee0: and r9, rax
    r9 = t63;

    // 0x1801d1ee3: and rdi, rax
    rdi = t64;

    // 0x1801d1ee6: and rsi, rax
    rsi = t65;

    // 0x1801d1ee9: mov r12, qword ptr [rbp - 0x18]
    r12 = v2876;

    // 0x1801d1eed: imul rcx, r12
    rcx = v5344;

    // 0x1801d1ef1: mov r8, rbx
    r8 = v5354;

    // 0x1801d1ef4: shr r8, 0x24
    r8 = t66;

    // 0x1801d1ef8: shr rbx, 0x23
    rbx = t67;

    // 0x1801d1efc: and ebx, 0xf26c878
    rbx = t68;

    // 0x1801d1f02: mov rax, rbx
    rax = v5439;

    // 0x1801d1f0a: seta bl
    rbx = t69;

    // 0x1801d1f0d: or ebx, eax
    rbx = t70;

    // 0x1801d1f12: adc r8d, 0
    r8 = t71;

    // 0x1801d1f16: mov rax, qword ptr [rbp - 0x40]
    rax = v4541;

    // 0x1801d1f1e: sub r8d, ebx
    r8 = t72;

    // 0x1801d1f21: add r8d, 0x793643c
    r8 = t73;

    // 0x1801d1f28: shl r8, 0x24
    r8 = t74;

    // 0x1801d1f2c: or r8, rsi
    r8 = t75;

    // 0x1801d1f3c: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x1801d1f43: sub rsi, r8
    rsi = t76;

    // 0x1801d1f50: add rdi, rsi
    rdi = t77;

    // 0x1801d1f53: imul rdi, r10
    rdi = v5560;

    // 0x1801d1f57: add rdi, r8
    rdi = t78;

    // 0x1801d1f6b: mov r15, r13
    r15 = v4929;

    // 0x1801d1f6e: mov rdx, rax
    rdx = v5540;

    // 0x1801d1f88: imul rcx, r10
    rcx = v5624;

    // 0x1801d1f8c: mov r11, r10
    r11 = v5330;

    // 0x1801d1fbb: imul rsi, qword ptr [rbp - 0x50]
    rsi = v5677;

    // 0x1801d1fcd: mov r9, qword ptr [rbp - 0x80]
    r9 = v4956;

    // 0x1801d1fd1: xor r9, rdi
    r9 = t79;

    // 0x1801d1fd4: imul r9, rdi
    r9 = t80;

    // 0x1801d1fd8: mov rcx, r9
    rcx = v5708;

    // 0x1801d1fdb: shr rcx, 0x3c
    rcx = t81;

    // 0x1801d1fdf: mov r10, r9
    r10 = v5708;

    // 0x1801d1fe2: shr r10, 0x20
    r10 = t82;

    // 0x1801d1fe6: shr r10, cl
    r10 = t83;

    // 0x1801d1fe9: imul rsi, r12
    rsi = v5689;

    // 0x1801d1ff1: xor r10, r9
    r10 = t84;

    // 0x1801d1ff4: imul r10, rdi
    r10 = t85;

    // 0x1801d1ff8: xor r10, r14
    r10 = t86;

    // 0x1801d2005: add rax, r10
    rax = t87;

    // 0x1801d2012: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3079;

    // 0x1801d2016: mov rdi, rbx
    rdi = v5773;

    // 0x1801d2019: xor rdi, rsi
    rdi = v5771;

    // 0x1801d2020: mov rcx, rdi
    rcx = v5784;

    // 0x1801d2027: mov rdx, rdi
    rdx = v5784;

    // 0x1801d203e: mov r10, rbx
    r10 = v5773;

    // 0x1801d2041: xor r10, r9
    r10 = v5820;

    // 0x1801d2048: mov rcx, r10
    rcx = v5831;

    // 0x1801d204f: mov rdi, r10
    rdi = v5831;

    // 0x1801d2071: mov r9, rbx
    r9 = v5773;

    // 0x1801d2074: mov r14, rbx
    r14 = v5773;

    // 0x1801d2077: xor r9, rsi
    r9 = v5882;

    // 0x1801d207e: mov rcx, r9
    rcx = v5895;

    // 0x1801d2085: mov r10, r9
    r10 = v5895;

    // 0x1801d209c: mov r12, rcx
    r12 = v5926;

    // 0x1801d20bd: mov r10, rcx
    r10 = v5966;

    // 0x1801d20c7: imul rax, qword ptr [rbp - 0x28]
    rax = t88;

    // 0x1801d20e9: mov rdi, r9
    rdi = v6023;

    // 0x1801d20ec: sub rdi, rax
    rdi = t89;

    // 0x1801d20ef: imul rdi, rsi
    rdi = v6027;

    // 0x1801d20f3: mov rcx, r12
    rcx = v5933;

    // 0x1801d2106: mov r10, r14
    r10 = v5886;

    // 0x1801d2109: mov r12, r14
    r12 = v5886;

    // 0x1801d210c: xor r10, rsi
    r10 = v6050;

    // 0x1801d2113: mov rcx, r10
    rcx = v6063;

    // 0x1801d211a: mov r14, r10
    r14 = v6063;

    // 0x1801d214a: mov r10, rcx
    r10 = v6144;

    // 0x1801d2157: mov r14, r12
    r14 = v6054;

    // 0x1801d215a: xor r14, rsi
    r14 = v6148;

    // 0x1801d2161: mov rcx, r14
    rcx = v6159;

    // 0x1801d2168: mov r12, r14
    r12 = v6159;

    // 0x1801d218d: add rdi, rax
    rdi = t90;

    // 0x1801d2190: mov rax, r12
    rax = v6219;

    // 0x1801d2193: sub rax, rdi
    rax = t91;

    // 0x1801d21a0: add rsi, rax
    rsi = t92;

    // 0x1801d21a7: add rsi, rdi
    rsi = v6237;

    // 0x1801d21aa: mov rax, r11
    rax = v5636;

    // 0x1801d21ba: sub r9, rsi
    r9 = t93;

    // 0x1801d21bd: imul r9, rax
    r9 = v6299;

    // 0x1801d21cb: mov rbx, r13
    rbx = v5741;

    // 0x1801d21ce: xor rbx, rax
    rbx = v6311;

    // 0x1801d21d5: mov rcx, rbx
    rcx = v6322;

    // 0x1801d21dc: mov rdx, rbx
    rdx = v6322;

    // 0x1801d21f0: sub rdi, rsi
    rdi = t94;

    // 0x1801d21f3: sub rdi, r9
    rdi = t95;

    // 0x1801d2207: mov r14, r13
    r14 = v5741;

    // 0x1801d220a: xor r14, rbx
    r14 = v6380;

    // 0x1801d2211: mov rcx, r14
    rcx = v6391;

    // 0x1801d2218: mov rax, r14
    rax = v6391;

    // 0x1801d2236: mov r14, r13
    r14 = v5741;

    // 0x1801d2239: xor r14, rbx
    r14 = v6438;

    // 0x1801d2240: mov rcx, r14
    rcx = v6449;

    // 0x1801d2247: mov r12, r14
    r12 = v6449;

    // 0x1801d2275: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2792;

    // 0x1801d227c: add rdx, rsi
    rdx = t96;

    // 0x1801d227f: add rdx, r9
    rdx = t97;

    // 0x1801d2285: mov r11, qword ptr [rbp - 0x18]
    r11 = v2876;

    // 0x1801d2294: imul rdi, r10
    rdi = v6361;

    // 0x1801d2298: add rdx, rdi
    rdx = t98;

    // 0x1801d22ab: mov r15, r13
    r15 = v5741;

    // 0x1801d22b5: xor r15, r14
    r15 = v6577;

    // 0x1801d22bc: mov rcx, r15
    rcx = v6599;

    // 0x1801d22c3: mov r12, r15
    r12 = v6599;

    // 0x1801d22f8: mov r12, r13
    r12 = v5741;

    // 0x1801d22fb: xor r12, r15
    r12 = v6672;

    // 0x1801d2302: mov rcx, r12
    rcx = v6683;

    // 0x1801d2309: mov r14, r12
    r14 = v6683;

    // 0x1801d232a: mov rax, r14
    rax = v6732;

    // 0x1801d232d: sub rax, rsi
    rax = t99;

    // 0x1801d2330: sub rax, r9
    rax = t100;

    // 0x1801d2333: sub rax, rdi
    rax = t101;

    // 0x1801d2340: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3744;

    // 0x1801d2347: xor r14, rbx
    r14 = v6776;

    // 0x1801d234e: mov rcx, r14
    rcx = v6787;

    // 0x1801d2355: mov r15, r14
    r15 = v6787;

    // 0x1801d235c: shr r15, cl
    r15 = v6802;

    // 0x1801d2369: add rcx, rax
    rcx = t102;

    // 0x1801d236c: mov rax, qword ptr [rbp - 0x50]
    rax = v4003;

    // 0x1801d2381: sub r15, rsi
    r15 = t103;

    // 0x1801d2384: sub r15, r9
    r15 = t104;

    // 0x1801d2387: sub r15, rdi
    r15 = t105;

    // 0x1801d238e: mov r14, r10
    r14 = v6714;

    // 0x1801d2398: add rdx, rcx
    rdx = v6560;

    // 0x1801d239b: sub r15, rcx
    r15 = v6869;

    // 0x1801d23a8: add rcx, r15
    rcx = t106;

    // 0x1801d23ab: imul rcx, rax
    rcx = v6912;

    // 0x1801d23af: mov r10, rax
    r10 = v6828;

    // 0x1801d23b2: add rcx, rdx
    rcx = t107;

    // 0x1801d23b9: mov r11, qword ptr [rbp - 0x88]
    r11 = v4334;

    // 0x1801d23c0: mov rcx, r11
    rcx = v6945;

    // 0x1801d23c3: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2919;

    // 0x1801d23ca: sub rcx, rsi
    rcx = t108;

    // 0x1801d23cd: mov r15, qword ptr [rbp - 0x28]
    r15 = v5249;

    // 0x1801d23d1: imul rcx, r15
    rcx = t109;

    // 0x1801d23d5: add rsi, rcx
    rsi = t110;

    // 0x1801d23d8: mov r13, qword ptr [rbp - 0x40]
    r13 = v6190;

    // 0x1801d23dc: or r13, qword ptr [rbp - 0x48]
    r13 = v6005;

    // 0x1801d23e0: mov r12, qword ptr [rbp - 0x90]
    r12 = v4097;

    // 0x1801d23e7: mov r9, r12
    r9 = v6982;

    // 0x1801d23ea: sub r9, rsi
    r9 = t111;

    // 0x1801d23ed: imul r9, r13
    r9 = v6986;

    // 0x1801d23f1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x1801d23f5: sub rdx, rsi
    rdx = t112;

    // 0x1801d23f8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3027;

    // 0x1801d23ff: sub rdi, rsi
    rdi = t113;

    // 0x1801d2402: lea rbx, [rsi + r9]
    rbx = t114;

    // 0x1801d2406: add rdx, qword ptr [rbp - 0x98]
    rdx = t115;

    // 0x1801d240d: sub rdx, r9
    rdx = t116;

    // 0x1801d2410: add rcx, r9
    rcx = t117;

    // 0x1801d2413: sub rdi, r9
    rdi = t118;

    // 0x1801d2420: add rdx, rax
    rdx = t119;

    // 0x1801d2423: mov rax, qword ptr [rbp - 0x10]
    rax = v6286;

    // 0x1801d2427: imul rdx, rax
    rdx = v7054;

    // 0x1801d242b: add rbx, rdx
    rbx = t120;

    // 0x1801d242e: add rcx, rdx
    rcx = t121;

    // 0x1801d2431: sub rdi, rdx
    rdi = t122;

    // 0x1801d2434: or r14, qword ptr [rbp - 0x20]
    r14 = v6543;

    // 0x1801d2438: neg rcx
    rcx = t123;

    // 0x1801d243b: imul rcx, r14
    rcx = v7099;

    // 0x1801d243f: add rbx, rcx
    rbx = t124;

    // 0x1801d2442: sub rdi, rcx
    rdi = t125;

    // 0x1801d2445: mov rsi, r10
    rsi = v6924;

    // 0x1801d2448: imul rdi, r10
    rdi = v7119;

    // 0x1801d244c: add rdi, rbx
    rdi = t126;

    // 0x1801d2459: mov r9, rbx
    r9 = v7141;

    // 0x1801d245c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3001;

    // 0x1801d2460: sub r9, rdx
    r9 = t127;

    // 0x1801d2463: add r8, r9
    r8 = t128;

    // 0x1801d2466: imul r8, r15
    r8 = t129;

    // 0x1801d246a: mov rcx, r15
    rcx = v6959;

    // 0x1801d246d: mov r10, rax
    r10 = v7062;

    // 0x1801d2473: mov rax, qword ptr [rbp - 0x38]
    rax = v3079;

    // 0x1801d2477: lea r15, [r9 + rax]
    r15 = v7147;

    // 0x1801d247b: sub r15, r8
    r15 = t130;

    // 0x1801d247e: imul r15, r10
    r15 = v7182;

    // 0x1801d2482: add r9, r12
    r9 = v7147;

    // 0x1801d2485: sub r9, r8
    r9 = t131;

    // 0x1801d2488: lea r12, [r8 + r15]
    r12 = t132;

    // 0x1801d248c: sub r9, r15
    r9 = t133;

    // 0x1801d248f: sub rbx, r12
    rbx = t134;

    // 0x1801d2492: add r12, rdx
    r12 = t135;

    // 0x1801d2495: imul rbx, r14
    rbx = v7220;

    // 0x1801d2499: sub r9, rbx
    r9 = t136;

    // 0x1801d249c: add r12, rbx
    r12 = t137;

    // 0x1801d24a9: add r8, r12
    r8 = t138;

    // 0x1801d24ac: imul r9, rsi
    r9 = v7240;

    // 0x1801d24b0: mov rax, rsi
    rax = v7127;

    // 0x1801d24b3: add r8, r9
    r8 = t139;

    // 0x1801d24c4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3014;

    // 0x1801d24cb: sub r9, rdx
    r9 = t140;

    // 0x1801d24d8: add rbx, r9
    rbx = t141;

    // 0x1801d24db: imul rbx, rcx
    rbx = t142;

    // 0x1801d24df: add rdx, rbx
    rdx = t143;

    // 0x1801d24e2: sub r11, rdx
    r11 = t144;

    // 0x1801d24e5: imul r11, r10
    r11 = v7321;

    // 0x1801d24e9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5741;

    // 0x1801d24f0: mov r9, rcx
    r9 = v7333;

    // 0x1801d24f3: sub r9, rdx
    r9 = t144;

    // 0x1801d24f6: lea r12, [rdx + r11]
    r12 = t145;

    // 0x1801d24fa: add rbx, r11
    rbx = t146;

    // 0x1801d24fd: sub r9, r11
    r9 = t147;

    // 0x1801d2500: neg rbx
    rbx = t148;

    // 0x1801d2503: imul rbx, r14
    rbx = v7363;

    // 0x1801d2507: add r12, rbx
    r12 = t149;

    // 0x1801d250a: sub r9, rbx
    r9 = t150;

    // 0x1801d2511: imul r9, rsi
    r9 = v7383;

    // 0x1801d2515: add r9, r12
    r9 = t151;

    // 0x1801d2518: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3027;

    // 0x1801d251f: mov r11, qword ptr [rbp - 0x30]
    r11 = v2818;

    // 0x1801d2523: sub r11, rdx
    r11 = t152;

    // 0x1801d2526: add r11, qword ptr [rbp - 0x98]
    r11 = t153;

    // 0x1801d252d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4097;

    // 0x1801d2534: sub rsi, rdx
    rsi = t154;

    // 0x1801d2537: imul rsi, r13
    rsi = v7436;

    // 0x1801d253b: sub r11, rsi
    r11 = t155;

    // 0x1801d2548: add r11, rbx
    r11 = t156;

    // 0x1801d254b: imul r11, qword ptr [rbp - 0x10]
    r11 = v7458;

    // 0x1801d2550: add r11, rsi
    r11 = t157;

    // 0x1801d2553: add rdx, r11
    rdx = t158;

    // 0x1801d2559: neg r11
    r11 = t159;

    // 0x1801d255c: imul r11, r14
    r11 = v7493;

    // 0x1801d2560: add r11, rdx
    r11 = t160;

    // 0x1801d2563: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6126;

    // 0x1801d2571: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3040;

    // 0x1801d2578: sub rdx, rcx
    rdx = v7522;

    // 0x1801d257b: mov r15b, byte ptr [rbp - 2]
    r15 = t161;

    // 0x1801d258c: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x1801d2593: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6926;

    // 0x1801d25bd: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3619;

    // 0x1801d25d6: or r8, r14
    r8 = v7486;

    // 0x1801d25d9: imul rdx, r8
    rdx = v7524;

    // 0x1801d25dd: add rdx, rcx
    rdx = v7659;

    // 0x1801d25e8: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3053;

    // 0x1801d25ef: sub rdx, rcx
    rdx = v7682;

    // 0x1801d25f2: imul rdx, r8
    rdx = v7684;

    // 0x1801d25f6: add rdx, rcx
    rdx = v7692;

    // 0x1801d2601: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3066;

    // 0x1801d2608: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4334;

    // 0x1801d260f: sub rsi, rdi
    rsi = t162;

    // 0x1801d2612: imul r10, rsi
    r10 = v7719;

    // 0x1801d2616: add rdi, r10
    rdi = t163;

    // 0x1801d2623: sub rdx, rdi
    rdx = t164;

    // 0x1801d2626: mov r14, qword ptr [rbp - 0x20]
    r14 = v6543;

    // 0x1801d262a: imul rdx, r14
    rdx = v7741;

    // 0x1801d262e: add rdi, rdx
    rdi = t165;

    // 0x1801d2631: add rdx, r10
    rdx = t166;

    // 0x1801d2634: sub rsi, rdx
    rsi = t167;

    // 0x1801d2637: neg rdx
    rdx = t168;

    // 0x1801d263a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6714;

    // 0x1801d2645: add rdi, rdx
    rdi = v7755;

    // 0x1801d2648: sub rsi, rdx
    rsi = v7771;

    // 0x1801d264b: mov r10, qword ptr [rbp - 0x50]
    r10 = v7127;

    // 0x1801d264f: imul rsi, r10
    rsi = v7801;

    // 0x1801d2653: add rsi, rdi
    rsi = t169;

    // 0x1801d265e: mov rax, qword ptr [rbp - 0x68]
    rax = v3204;

    // 0x1801d266a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4556;

    // 0x1801d267d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4956;

    // 0x1801d2681: mov r8, rbx
    r8 = v7864;

    // 0x1801d2684: xor r8, rdx
    r8 = t170;

    // 0x1801d2687: imul r8, rdx
    r8 = t171;

    // 0x1801d268b: mov rcx, r8
    rcx = v7875;

    // 0x1801d268e: shr rcx, 0x3c
    rcx = t172;

    // 0x1801d2692: mov r9, r8
    r9 = v7875;

    // 0x1801d2695: shr r9, 0x20
    r9 = t173;

    // 0x1801d2699: shr r9, cl
    r9 = t174;

    // 0x1801d26a9: xor rbx, rdi
    rbx = t175;

    // 0x1801d26ac: imul rbx, rdi
    rbx = t176;

    // 0x1801d26b0: mov rcx, rbx
    rcx = v7920;

    // 0x1801d26b3: shr rcx, 0x3c
    rcx = t177;

    // 0x1801d26b7: mov r11, rbx
    r11 = v7920;

    // 0x1801d26ba: shr r11, 0x20
    r11 = t178;

    // 0x1801d26be: shr r11, cl
    r11 = t179;

    // 0x1801d26c1: xor r8d, r9d
    r8 = t180;

    // 0x1801d26c4: imul edx, r8d
    rdx = t181;

    // 0x1801d26c8: xor ebx, r11d
    rbx = t182;

    // 0x1801d26cb: imul edi, ebx
    rdi = t183;

    // 0x1801d26ce: xor edi, edx
    rdi = t184;

    // 0x1801d26d0: mov ecx, edi
    rcx = t184;

    // 0x1801d26d2: mov edx, edi
    rdx = t184;

    // 0x1801d26d4: xor edi, 0x910594af
    rdi = t185;

    // 0x1801d26da: add edi, 0xf822e0c0
    rdi = t186;

    // 0x1801d26e4: xor edx, 0x7556151
    rdx = t187;

    // 0x1801d26ea: add edx, edi
    rdx = t187;

    // 0x1801d26ec: add edx, 0x23390800
    rdx = t188;

    // 0x1801d26f2: xor cl, 0x19
    rcx = t189;

    // 0x1801d26f5: add cl, 0xf8
    rcx = t190;

    // 0x1801d26f8: movzx ecx, cl
    rcx = t191;

    // 0x1801d26fb: mov edi, ecx
    rdi = t191;

    // 0x1801d26fd: and edi, 0x1f
    rdi = t192;

    // 0x1801d2700: mov r8, rax
    r8 = v7834;

    // 0x1801d270e: imul r8d, edi
    r8 = t193;

    // 0x1801d2720: mov ebx, edx
    rbx = t188;

    // 0x1801d2722: shl ebx, cl
    rbx = t194;

    // 0x1801d2724: mov ecx, r8d
    rcx = t193;

    // 0x1801d2727: shr edx, cl
    rdx = t195;

    // 0x1801d2737: or edx, ebx
    rdx = t196;

    // 0x1801d2739: add rdx, rcx
    rdx = t197;

    // 0x1801d273c: add rcx, qword ptr [rbp - 0x38]
    rcx = v8112;

    // 0x1801d2740: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5249;

    // 0x1801d2744: imul rdx, rsi
    rdx = t198;

    // 0x1801d2748: add rdi, rdx
    rdi = t199;

    // 0x1801d274b: sub rcx, rdx
    rcx = t200;

    // 0x1801d274e: mov rdx, r14
    rdx = v7749;

    // 0x1801d2751: or r13, r14
    r13 = v6975;

    // 0x1801d2754: mov r14, r10
    r14 = v7809;

    // 0x1801d275a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6286;

    // 0x1801d2761: or r13, r15
    r13 = v8182;

    // 0x1801d2764: imul rcx, r13
    rcx = v8154;

    // 0x1801d2768: add rcx, rdi
    rcx = t201;

    // 0x1801d2784: mov r9, qword ptr [rbp - 0x40]
    r9 = v6190;

    // 0x1801d2796: sub rcx, rax
    rcx = v8235;

    // 0x1801d2799: imul rcx, rdx
    rcx = v8237;

    // 0x1801d279d: mov r10, rdx
    r10 = v8162;

    // 0x1801d27a0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6732;

    // 0x1801d27a7: sub rdx, rax
    rdx = v8251;

    // 0x1801d27ad: mov rdi, rdx
    rdi = v8261;

    // 0x1801d27bd: add rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x1801d27d8: add rcx, rdx
    rcx = v8303;

    // 0x1801d27ed: imul rax, rsi
    rax = t202;

    // 0x1801d27fb: imul rdi, rsi
    rdi = t203;

    // 0x1801d2809: lea rdx, [rdi + rcx]
    rdx = t204;

    // 0x1801d280d: imul rdx, qword ptr [rbp - 0x48]
    rdx = v8344;

    // 0x1801d2812: sub rdi, rdx
    rdi = t205;

    // 0x1801d281f: add r8, rdi
    r8 = t206;

    // 0x1801d2826: sub rdi, r8
    rdi = v8350;

    // 0x1801d2829: add rcx, rdi
    rcx = t207;

    // 0x1801d282c: imul rcx, rbx
    rcx = v8380;

    // 0x1801d2830: sub rdi, rcx
    rdi = t208;

    // 0x1801d283d: add r9, rdi
    r9 = t209;

    // 0x1801d2840: imul r9, r10
    r9 = v8402;

    // 0x1801d2844: sub rdi, r9
    rdi = t210;

    // 0x1801d2851: add r10, rdi
    r10 = t211;

    // 0x1801d2858: sub rdi, r10
    rdi = v8414;

    // 0x1801d2865: add r11, rdi
    r11 = t212;

    // 0x1801d2868: imul r11, r14
    r11 = v8446;

    // 0x1801d286c: add rax, qword ptr [rbp - 0xb8]
    rax = t213;

    // 0x1801d2873: add rax, rdx
    rax = t214;

    // 0x1801d2876: add rax, r8
    rax = v8466;

    // 0x1801d2879: add rax, rcx
    rax = t215;

    // 0x1801d287c: add rax, r9
    rax = t216;

    // 0x1801d287f: add rax, r10
    rax = v8490;

    // 0x1801d2882: add rax, r11
    rax = t217;

    // 0x1801d2885: add rax, qword ptr [rbp - 0x18]
    rax = t218;

    // 0x1801d2893: add rcx, rax
    rcx = t219;

    // 0x1801d289d: pop rbp
    rbp = v2057;

    // 0x1803d1eb4: mov rsp, r12
    rsp = v7550;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7133;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7272;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7406;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7505;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7663;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7696;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7815;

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
    rax = v8200;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v8574;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8572;

    // 0x18000fb89: mov rdx, r8
    rdx = v8564;

    // 0x18000fb8c: imul rdx, rax
    rdx = t220;

    // 0x18000fb90: mov r10, rdx
    r10 = v8680;

    // 0x18000fb93: shr r10, 0x20
    r10 = t221;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8680;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t222;

    // 0x18000fb9e: shr r10, cl
    r10 = t223;

    // 0x18000fba1: xor r10, rdx
    r10 = t224;

    // 0x18000fba4: imul r10, rax
    r10 = t225;

    // 0x18000fba8: xor r10, r8
    r10 = t226;

    // 0x18000fbb5: imul rax, r10
    rax = t227;

    // 0x18000fbc3: xor rcx, rax
    rcx = t228;

    // 0x18000fbd0: imul rax, r10
    rax = t229;

    // 0x18000fbde: xor r8, rax
    r8 = t230;

    // 0x18000fbeb: imul rax, r10
    rax = t231;

    // 0x18000fbf9: xor rsi, rax
    rsi = t232;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8735;

    // 0x18000fc04: mov rax, r10
    rax = v8772;

    // 0x18000fc07: mul r9
    rax = t233;
    rdx = t234;

    // 0x18000fc0a: div r11
    rax = t235;
    rdx = t236;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee7f = t244;
    *(uint8_t*)0x7fff001fee7e = t245;
    *(uint8_t*)0x7fff001fee7d = t246;
    *(uint8_t*)0x7fff001fee7c = t247;
    *(uint8_t*)0x7fff001fee7b = t248;
    *(uint8_t*)0x7fff001fee7a = t249;
    *(uint8_t*)0x7fff001fee79 = t250;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001feebf = t258;
    *(uint8_t*)0x7fff001feebe = t259;
    *(uint8_t*)0x7fff001feebd = t260;
    *(uint8_t*)0x7fff001feebc = t261;
    *(uint8_t*)0x7fff001feebb = t262;
    *(uint8_t*)0x7fff001feeba = t263;
    *(uint8_t*)0x7fff001feeb9 = t264;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t265;
    *(uint8_t*)0x7fff001feec6 = t266;
    *(uint8_t*)0x7fff001feec5 = t267;
    *(uint8_t*)0x7fff001feec4 = t268;
    *(uint8_t*)0x7fff001feec3 = t269;
    *(uint8_t*)0x7fff001feec2 = t270;
    *(uint8_t*)0x7fff001feec1 = t271;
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
    *(uint8_t*)0x7fff001feee7 = t272;
    *(uint8_t*)0x7fff001feee6 = t273;
    *(uint8_t*)0x7fff001feee5 = t274;
    *(uint8_t*)0x7fff001feee4 = t275;
    *(uint8_t*)0x7fff001feee3 = t276;
    *(uint8_t*)0x7fff001feee2 = t277;
    *(uint8_t*)0x7fff001feee1 = t278;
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
    *(uint8_t*)0x7fff001feeff = t279;
    *(uint8_t*)0x7fff001feefe = t280;
    *(uint8_t*)0x7fff001feefd = t281;
    *(uint8_t*)0x7fff001feefc = t282;
    *(uint8_t*)0x7fff001feefb = t283;
    *(uint8_t*)0x7fff001feefa = t284;
    *(uint8_t*)0x7fff001feef9 = t285;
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
    *(uint8_t*)0x7fff001fef0f = t286;
    *(uint8_t*)0x7fff001fef0e = t287;
    *(uint8_t*)0x7fff001fef0d = t288;
    *(uint8_t*)0x7fff001fef0c = t289;
    *(uint8_t*)0x7fff001fef0b = t290;
    *(uint8_t*)0x7fff001fef0a = t291;
    *(uint8_t*)0x7fff001fef09 = t292;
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
    *(uint8_t*)0x7fff001fef37 = t293;
    *(uint8_t*)0x7fff001fef36 = t294;
    *(uint8_t*)0x7fff001fef35 = t295;
    *(uint8_t*)0x7fff001fef34 = t296;
    *(uint8_t*)0x7fff001fef33 = t297;
    *(uint8_t*)0x7fff001fef32 = t298;
    *(uint8_t*)0x7fff001fef31 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef7f = t307;
    *(uint8_t*)0x7fff001fef7e = t308;
    *(uint8_t*)0x7fff001fef7d = t309;
    *(uint8_t*)0x7fff001fef7c = t310;
    *(uint8_t*)0x7fff001fef7b = t311;
    *(uint8_t*)0x7fff001fef7a = t312;
    *(uint8_t*)0x7fff001fef79 = t313;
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
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d0914: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ba77e8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ba77f9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1801d169d: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801d16ac: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xab;
    *(uint8_t*)0x7fff001fed86 = 0x7a;
    *(uint8_t*)0x7fff001fed85 = 0xdd;
    *(uint8_t*)0x7fff001fed84 = 0x89;
    *(uint8_t*)0x7fff001fed83 = 0x58;
    *(uint8_t*)0x7fff001fed82 = 0xf2;
    *(uint8_t*)0x7fff001fed81 = 0x6f;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1801d16b8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1801d16fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1991f77f89c2b386;

    // 0x1801d1703: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x1801d1713: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x58e3ca31ea5f1e56;

    // 0x1801d171a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2906;

    // 0x1801d1723: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t328;
    *(uint8_t*)0x7fff001fed26 = t329;
    *(uint8_t*)0x7fff001fed25 = t330;
    *(uint8_t*)0x7fff001fed24 = t331;
    *(uint8_t*)0x7fff001fed23 = t332;
    *(uint8_t*)0x7fff001fed22 = t333;
    *(uint8_t*)0x7fff001fed21 = t334;
    *(uint64_t*)0x7fff001fed20 = v2919;

    // 0x1801d1734: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x58e3ca31ea5f1e55;

    // 0x1801d173a: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1801d174c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v2961;

    // 0x1801d1753: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1801d1762: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t335;
    *(uint8_t*)0x7fff001fedc6 = t336;
    *(uint8_t*)0x7fff001fedc5 = t337;
    *(uint8_t*)0x7fff001fedc4 = t338;
    *(uint8_t*)0x7fff001fedc3 = t339;
    *(uint8_t*)0x7fff001fedc2 = t340;
    *(uint8_t*)0x7fff001fedc1 = t341;
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x1801d176e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t342;
    *(uint8_t*)0x7fff001fed16 = t343;
    *(uint8_t*)0x7fff001fed15 = t344;
    *(uint8_t*)0x7fff001fed14 = t345;
    *(uint8_t*)0x7fff001fed13 = t346;
    *(uint8_t*)0x7fff001fed12 = t347;
    *(uint8_t*)0x7fff001fed11 = t348;
    *(uint64_t*)0x7fff001fed10 = v3014;

    // 0x1801d177d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t349;
    *(uint8_t*)0x7fff001fed8e = t350;
    *(uint8_t*)0x7fff001fed8d = t351;
    *(uint8_t*)0x7fff001fed8c = t352;
    *(uint8_t*)0x7fff001fed8b = t353;
    *(uint8_t*)0x7fff001fed8a = t354;
    *(uint8_t*)0x7fff001fed89 = t355;
    *(uint64_t*)0x7fff001fed88 = v3027;

    // 0x1801d178c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t356;
    *(uint8_t*)0x7fff001fed0e = t357;
    *(uint8_t*)0x7fff001fed0d = t358;
    *(uint8_t*)0x7fff001fed0c = t359;
    *(uint8_t*)0x7fff001fed0b = t360;
    *(uint8_t*)0x7fff001fed0a = t361;
    *(uint8_t*)0x7fff001fed09 = t362;
    *(uint64_t*)0x7fff001fed08 = v3040;

    // 0x1801d179b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t363;
    *(uint8_t*)0x7fff001fed06 = t364;
    *(uint8_t*)0x7fff001fed05 = t365;
    *(uint8_t*)0x7fff001fed04 = t366;
    *(uint8_t*)0x7fff001fed03 = t367;
    *(uint8_t*)0x7fff001fed02 = t368;
    *(uint8_t*)0x7fff001fed01 = t369;
    *(uint64_t*)0x7fff001fed00 = v3053;

    // 0x1801d17aa: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t370;
    *(uint8_t*)0x7fff001fecfe = t371;
    *(uint8_t*)0x7fff001fecfd = t372;
    *(uint8_t*)0x7fff001fecfc = t373;
    *(uint8_t*)0x7fff001fecfb = t374;
    *(uint8_t*)0x7fff001fecfa = t375;
    *(uint8_t*)0x7fff001fecf9 = t376;
    *(uint64_t*)0x7fff001fecf8 = v3066;

    // 0x1801d17b9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3079;

    // 0x1801d17e2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3109;

    // 0x1801d17ec: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x8e;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0x42;
    *(uint8_t*)0x7fff001fed9b = 0x6b;
    *(uint8_t*)0x7fff001fed9a = 0xa0;
    *(uint8_t*)0x7fff001fed99 = 0xc1;
    *(uint64_t*)0x7fff001fed98 = v3098;

    // 0x1801d1836: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1801d183d: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d18c1: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1801d196b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3619;

    // 0x1801d1987: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3648;

    // 0x1801d1a26: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3744;

    // 0x1801d1a52: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x31;
    *(uint8_t*)0x7fff001fed36 = 0x39;
    *(uint8_t*)0x7fff001fed35 = 0xfb;
    *(uint8_t*)0x7fff001fed34 = 0x6c;
    *(uint8_t*)0x7fff001fed33 = 0x77;
    *(uint8_t*)0x7fff001fed32 = 0xcf;
    *(uint8_t*)0x7fff001fed31 = 0xe;
    *(uint64_t*)0x7fff001fed30 = v3800;

    // 0x1801d1ab0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1ac4: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4003;

    // 0x1801d1b08: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4097;

    // 0x1801d1b47: cmp rsi, rax
    *(bytes<0>*)<sym> = t377;

    // 0x1801d1b4a: adc edi, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1801d1be2: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4334;

    // 0x1801d1bf9: cmp rcx, rax
    *(bytes<0>*)<sym> = v4364;

    // 0x1801d1bfc: adc r11d, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x1801d1c06: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xc7;
    *(uint8_t*)0x7fff001fedce = 0x4e;
    *(uint8_t*)0x7fff001fedcd = 0xc0;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint8_t*)0x7fff001fedcb = 0x2b;
    *(uint8_t*)0x7fff001fedca = 0x29;
    *(uint8_t*)0x7fff001fedc9 = 0x2e;
    *(uint64_t*)0x7fff001fedc8 = v3204;

    // 0x1801d1c28: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1801d1c64: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t380;
    *(uint8_t*)0x7fff001fedf6 = t381;
    *(uint8_t*)0x7fff001fedf5 = t382;
    *(uint8_t*)0x7fff001fedf4 = t383;
    *(uint8_t*)0x7fff001fedf3 = t384;
    *(uint8_t*)0x7fff001fedf2 = t385;
    *(uint8_t*)0x7fff001fedf1 = t386;
    *(uint64_t*)0x7fff001fedf0 = v4541;

    // 0x1801d1c6e: mov dword ptr [rbp - 0x74], esi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x6;
    *(uint32_t*)0x7fff001fedbc = 0x6;

    // 0x1801d1c97: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1ca1: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1cc8: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xca;
    *(uint8_t*)0x7fff001fed2a = 0x1c;
    *(uint8_t*)0x7fff001fed29 = 0x6;
    *(uint64_t*)0x7fff001fed28 = v4556;

    // 0x1801d1ce1: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1ceb: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1cfb: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1d07: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801d1de6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t387;
    *(uint8_t*)0x7fff001fedb6 = t388;
    *(uint8_t*)0x7fff001fedb5 = t389;
    *(uint8_t*)0x7fff001fedb4 = t390;
    *(uint8_t*)0x7fff001fedb3 = t391;
    *(uint8_t*)0x7fff001fedb2 = t392;
    *(uint8_t*)0x7fff001fedb1 = t393;
    *(uint64_t*)0x7fff001fedb0 = v4956;

    // 0x1801d1e5b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x1801d1e66: and ecx, esi
    *(bytes<0>*)<sym> = t395;

    // 0x1801d1e6b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v5249;

    // 0x1801d1efc: and ebx, 0xf26c878
    *(bytes<0>*)<sym> = t403;

    // 0x1801d1f07: cmp rsi, rdi
    *(bytes<0>*)<sym> = t404;

    // 0x1801d1f0d: or ebx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x1801d1f0f: cmp rdi, r9
    *(bytes<0>*)<sym> = t406;

    // 0x1801d1f12: adc r8d, 0
    *(bytes<0>*)<sym> = t407;

    // 0x1801d1f1a: mov dword ptr [rax + r11], r15d
    *(uint32_t*)0x7fff001fedd0 = 0x50e0355e;

    // 0x1801d1f1e: sub r8d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1801d1f21: add r8d, 0x793643c
    *(bytes<0>*)<sym> = t409;

    // 0x1801d1f5a: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fedd7 = t410;
    *(uint8_t*)0x7fff001fedd6 = t411;
    *(uint8_t*)0x7fff001fedd5 = t412;
    *(uint8_t*)0x7fff001fedd4 = t413;
    *(uint8_t*)0x7fff001fedd3 = t414;
    *(uint8_t*)0x7fff001fedd2 = t415;
    *(uint8_t*)0x7fff001fedd1 = t416;
    *(uint64_t*)0x7fff001fedd0 = v5572;

    // 0x1801d209f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0xda;
    *(uint8_t*)0x7fff001fed55 = 0x9b;
    *(uint8_t*)0x7fff001fed54 = 0xad;
    *(uint8_t*)0x7fff001fed53 = 0x1a;
    *(uint8_t*)0x7fff001fed52 = 0x2;
    *(uint8_t*)0x7fff001fed51 = 0x89;
    *(uint64_t*)0x7fff001fed50 = v5926;

    // 0x1801d20c0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc8;
    *(uint8_t*)0x7fff001fed4e = 0xda;
    *(uint8_t*)0x7fff001fed4d = 0xb3;
    *(uint8_t*)0x7fff001fed4c = 0x1b;
    *(uint8_t*)0x7fff001fed4b = 0xf5;
    *(uint8_t*)0x7fff001fed4a = 0x67;
    *(uint8_t*)0x7fff001fed49 = 0x99;
    *(uint64_t*)0x7fff001fed48 = v5966;

    // 0x1801d20d2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe0;

    // 0x1801d20db: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6005;

    // 0x1801d2140: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x93;
    *(uint8_t*)0x7fff001fed5d = 0xef;
    *(uint8_t*)0x7fff001fed5c = 0x1c;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xfc;
    *(uint8_t*)0x7fff001fed59 = 0x7d;
    *(uint64_t*)0x7fff001fed58 = v6126;

    // 0x1801d2178: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6190;

    // 0x1801d2186: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xa5;
    *(uint8_t*)0x7fff001fed46 = 0xc7;
    *(uint8_t*)0x7fff001fed45 = 0xcb;
    *(uint8_t*)0x7fff001fed44 = 0x2d;
    *(uint8_t*)0x7fff001fed43 = 0x75;
    *(uint8_t*)0x7fff001fed42 = 0xaf;
    *(uint8_t*)0x7fff001fed41 = 0x96;
    *(uint64_t*)0x7fff001fed40 = v6219;

    // 0x1801d21b6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6286;

    // 0x1801d2290: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6543;

    // 0x1801d22ae: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5741;

    // 0x1801d22e7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9345ee64324b5df1;

    // 0x1801d2323: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x66;
    *(uint8_t*)0x7fff001fed66 = 0xeb;
    *(uint8_t*)0x7fff001fed65 = 0x86;
    *(uint8_t*)0x7fff001fed64 = 0x69;
    *(uint8_t*)0x7fff001fed63 = 0x97;
    *(uint8_t*)0x7fff001fed62 = 0x40;
    *(uint8_t*)0x7fff001fed61 = 0x31;
    *(uint64_t*)0x7fff001fed60 = v6732;

    // 0x1801d2391: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6714;

    // 0x1801d23b5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v6926;

    // 0x1801d250d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7127;

    // 0x1801d2597: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v7552;

    // 0x1801d259b: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t431;
    *(uint8_t*)0x7fff001fee7e = t432;
    *(uint8_t*)0x7fff001fee7d = t433;
    *(uint8_t*)0x7fff001fee7c = t434;
    *(uint8_t*)0x7fff001fee7b = t435;
    *(uint8_t*)0x7fff001fee7a = t436;
    *(uint8_t*)0x7fff001fee79 = t437;
    *(uint64_t*)0x7fff001fee78 = v7133;

    // 0x1801d25a0: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t438;
    *(uint8_t*)0x7fff001feebe = t439;
    *(uint8_t*)0x7fff001feebd = t440;
    *(uint8_t*)0x7fff001feebc = t441;
    *(uint8_t*)0x7fff001feebb = t442;
    *(uint8_t*)0x7fff001feeba = t443;
    *(uint8_t*)0x7fff001feeb9 = t444;
    *(uint64_t*)0x7fff001feeb8 = v7272;

    // 0x1801d25a5: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t445;
    *(uint8_t*)0x7fff001feec6 = t446;
    *(uint8_t*)0x7fff001feec5 = t447;
    *(uint8_t*)0x7fff001feec4 = t448;
    *(uint8_t*)0x7fff001feec3 = t449;
    *(uint8_t*)0x7fff001feec2 = t450;
    *(uint8_t*)0x7fff001feec1 = t451;
    *(uint64_t*)0x7fff001feec0 = v7406;

    // 0x1801d25ad: mov qword ptr [r12 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t452;
    *(uint8_t*)0x7fff001feefe = t453;
    *(uint8_t*)0x7fff001feefd = t454;
    *(uint8_t*)0x7fff001feefc = t455;
    *(uint8_t*)0x7fff001feefb = t456;
    *(uint8_t*)0x7fff001feefa = t457;
    *(uint8_t*)0x7fff001feef9 = t458;
    *(uint64_t*)0x7fff001feef8 = v7505;

    // 0x1801d25e0: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t459;
    *(uint8_t*)0x7fff001fef0e = t460;
    *(uint8_t*)0x7fff001fef0d = t461;
    *(uint8_t*)0x7fff001fef0c = t462;
    *(uint8_t*)0x7fff001fef0b = t463;
    *(uint8_t*)0x7fff001fef0a = t464;
    *(uint8_t*)0x7fff001fef09 = t465;
    *(uint64_t*)0x7fff001fef08 = v7663;

    // 0x1801d25f9: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t466;
    *(uint8_t*)0x7fff001fef36 = t467;
    *(uint8_t*)0x7fff001fef35 = t468;
    *(uint8_t*)0x7fff001fef34 = t469;
    *(uint8_t*)0x7fff001fef33 = t470;
    *(uint8_t*)0x7fff001fef32 = t471;
    *(uint8_t*)0x7fff001fef31 = t472;
    *(uint64_t*)0x7fff001fef30 = v7696;

    // 0x1801d2656: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t473;
    *(uint8_t*)0x7fff001fef66 = t474;
    *(uint8_t*)0x7fff001fef65 = t475;
    *(uint8_t*)0x7fff001fef64 = t476;
    *(uint8_t*)0x7fff001fef63 = t477;
    *(uint8_t*)0x7fff001fef62 = t478;
    *(uint8_t*)0x7fff001fef61 = t479;
    *(uint64_t*)0x7fff001fef60 = v7815;

    // 0x1801d26c1: xor r8d, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x1801d26c4: imul edx, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x1801d26c8: xor ebx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1801d26cb: imul edi, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1801d26ce: xor edi, edx
    *(bytes<0>*)<sym> = t484;

    // 0x1801d26d4: xor edi, 0x910594af
    *(bytes<0>*)<sym> = t485;

    // 0x1801d26da: add edi, 0xf822e0c0
    *(bytes<0>*)<sym> = t486;

    // 0x1801d26e4: xor edx, 0x7556151
    *(bytes<0>*)<sym> = t487;

    // 0x1801d26ec: add edx, 0x23390800
    *(bytes<0>*)<sym> = t488;

    // 0x1801d26f8: movzx ecx, cl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x1801d26fd: and edi, 0x1f
    *(bytes<0>*)<sym> = t491;

    // 0x1801d270e: imul r8d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1801d2722: shl ebx, cl
    *(bytes<0>*)<sym> = t493;

    // 0x1801d2727: shr edx, cl
    *(bytes<0>*)<sym> = t494;

    // 0x1801d2737: or edx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1801d276b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v8200;

    // 0x1801d27db: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0xf8;
    *(uint8_t*)0x7fff001fefdd = 0xef;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0xf;
    *(uint8_t*)0x7fff001fefda = 0xb5;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint64_t*)0x7fff001fefd8 = v8311;

    // 0x1803d1eb7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1ebc;

    // 0x1803d1ec4: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1ec9;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t503;
    *(uint8_t*)0x7fff001feff6 = t504;
    *(uint8_t*)0x7fff001feff5 = t505;
    *(uint8_t*)0x7fff001feff4 = t506;
    *(uint8_t*)0x7fff001feff3 = t507;
    *(uint8_t*)0x7fff001feff2 = t508;
    *(uint8_t*)0x7fff001feff1 = t509;
    *(uint64_t*)0x7fff001feff0 = v8600;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v8558;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v8592;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t524;
```
