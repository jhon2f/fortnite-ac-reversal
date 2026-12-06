# Devirtualized pseudocode — chain bdll_1803c443d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c443d` |
| seed | `0xb42a1aa693db0faa` |
| insns_emulated | `4000` |
| expected_insns | `1264` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6113` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2242 |
| raw mem_writes | 6186 |
| stmts after lifting | 8428 |
| constant-only writes before fold | 6208 |
| constant-only writes after fold  | 6208 |
| byte-stores coalesced | 352 |
| stmts killed by DCE | 5454 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6115
```

## CSE common sub-expressions

```
    t1 = (v3002 ^ v3000)
    t2 = (v3004 * v3000)
    t3 = (v3034 >> 0x24)
    t4 = (v3045 >> 0x20)
    t5 = zext<?>(v3054)
    t6 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
    t7 = (v3057 ^ v3011)
    t8 = (v3075 ^ v3073)
    t9 = (v3077 * v3073)
   t10 = (v3088 >> 0x24)
   t11 = (v3071 * v3000)
   t12 = (v3103 >> 0x20)
   t13 = zext<?>(v3112)
   t14 = (v3105 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t15 = (v3115 ^ v3084)
   t16 = (v3122 * v3073)
   t17 = (v3129 ^ v3099)
   t18 = (v3144 ^ v3142)
   t19 = (v3159 * v3142)
   t20 = (v3170 >> 0x24)
   t21 = (v3185 ^ v3133)
   t22 = (v3194 >> 0x20)
   t23 = zext<?>(v3203)
   t24 = (v3196 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
   t25 = (v3206 ^ v3166)
   t26 = (v3213 * v3142)
   t27 = (v3220 ^ v3140)
   t28 = (v3242 ^ v3224)
   t29 = (v3244 | v3187)
   t30 = concat(0x0, ((v3263 == 1) ? 0x1 : 0x0))
   t31 = (v3269 ^ v3267)
   t32 = (v3271 * v3267)
   t33 = (v3282 >> 0x24)
   t34 = (v3293 >> 0x20)
   t35 = zext<?>(v3302)
   t36 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
   t37 = (v3305 ^ v3278)
   t38 = (v3312 * v3267)
   t39 = (v3319 ^ v3140)
   t40 = concat(0x0, ((v3345 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3442)
   t42 = (v4942 * v2049)
   t43 = (v4963 * v4961)
   t44 = (v4965 + v2234)
   t45 = zext<?>(v5554)
   t46 = zext<?>(v5557)
   t47 = zext<?>(v5565)
   t48 = zext<?>(v5568)
   t49 = (v5576 >> 0x1f)
   t50 = zext<?>(v5585)
   t51 = zext<?>(v5588)
   t52 = zext<?>(v5604)
   t53 = zext<?>(v5615)
   t54 = (v5605 << 0x1f)
   t55 = (v5623 | v5569)
   t56 = (v5131 >> 0x3e)
   t57 = concat(extract<63:8>(v5637), (extract<7:0>(v5637) + zext<?>(v5646)))
   t58 = (v5675 & v5630)
   t59 = (v5696 + v5677)
   t60 = zext<?>(v5713)
   t61 = (v5714 << 0x3e)
   t62 = (v5704 + v5716)
   t63 = (v5735 - v5731)
   t64 = (v5731 + v5545)
   t65 = (v5767 - v5751)
   t66 = (v5774 - v5761)
   t67 = (v5790 + v5782)
   t68 = (v5751 + v5204)
   t69 = (v5800 + v5761)
   t70 = (v5808 + v5818)
   t71 = concat(extract<63:8>(v5677), 0x0)
   t72 = concat(extract<63:8>(v5677), 0x1)
   t73 = (v5960 ^ v5958)
   t74 = (v5962 * v5958)
   t75 = (v5973 >> 0x24)
   t76 = (v5998 >> 0x20)
   t77 = zext<?>(v6007)
   t78 = (v6000 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
   t79 = (v6010 ^ v5969)
   t80 = (v6028 * v5958)
   t81 = (v6035 ^ v3140)
   t82 = (v6170 + v6039)
   t83 = (v6172 * v6180)
   t84 = (v6186 - v6182)
   t85 = (v6196 + v6182)
   t86 = (v6208 - v6200)
   t87 = (v6218 + v6210)
   t88 = concat(extract<63:8>(v6210), 0xf8)
   t89 = (v6351 - v6232)
   t90 = (v6378 - v6232)
   t91 = (v6380 - v6374)
   t92 = (v6396 + v6388)
   t93 = concat(extract<63:8>(v6388), 0x3c)
   t94 = (v6521 + v6232)
   t95 = (v6531 - v6232)
   t96 = (v6533 - v6374)
   t97 = (v6557 - v6523)
   t98 = (v6549 - v6569)
   t99 = (v6592 + v6584)
  t100 = (v6523 + v4988)
  t101 = (v6602 + v6569)
  t102 = (v6618 + v6610)
  t103 = (v7009 | v6989)
  t104 = (v7036 * v7023)
  t105 = (v7120 * v7122)
  t106 = (v7128 * v7122)
  t107 = (v7134 + v7130)
  t108 = (v7124 + v7162)
  t109 = (v7130 - v7162)
  t110 = (v7205 + v7174)
  t111 = (v7166 + v7332)
  t112 = (v7300 - v7332)
  t113 = (v7302 - v7332)
  t114 = (v7336 + v7362)
  t115 = (v7352 - v7362)
  t116 = (v7394 - v7396)
  t117 = (v7398 * v6180)
  t118 = (v7408 + v7396)
  t119 = concat(extract<63:8>(v7362), 0x1)
  t120 = (v7511 * v7406)
  t121 = -(v7412)
  t122 = (v7566 - v7412)
  t123 = (v7576 * v7578)
  t124 = (v7578 - v7412)
  t125 = (v7580 - v7412)
  t126 = (v7412 + v7562)
  t127 = (v7568 - v7562)
  t128 = (v7599 - v7562)
  t129 = (v7607 - v7562)
  t130 = (v7615 + v7654)
  t131 = (v7625 - v7654)
  t132 = (v7633 - v7654)
  t133 = (v7658 + v7682)
  t134 = (v7674 - v7682)
  t135 = (v7724 * v5092)
  t136 = (v7730 - v7523)
  t137 = -(v7523)
  t138 = (v7756 - v7523)
  t139 = (v7765 - v7523)
  t140 = (v7523 + v7740)
  t141 = (v7748 - v7740)
  t142 = (v7769 - v7740)
  t143 = (v7777 - v7740)
  t144 = (v7785 + v7817)
  t145 = (v7801 - v7817)
  t146 = (v7809 - v7817)
  t147 = (v7821 + v7845)
  t148 = (v7837 - v7845)
  t149 = -(v7890)
  t150 = (v7909 + v7890)
  t151 = (v8359 * v8361)
  t152 = (v8367 * v8375)
  t153 = (v7726 - v8381)
  t154 = (v8361 - v8381)
  t155 = (v8401 - v8397)
  t156 = (v8429 - v8381)
  t157 = (v8425 - v8381)
  t158 = (v8381 + v8397)
  t159 = (v8431 - v8397)
  t160 = (v8439 - v8397)
  t161 = (v8447 + v8421)
  t162 = (v8455 - v8421)
  t163 = (v8463 - v8421)
  t164 = (v8471 + v8497)
  t165 = (v8487 - v8497)
  t166 = (v8517 + v8509)
  t167 = (v8793 - v8791)
  t168 = (v8803 + v8795)
  t169 = (v8827 - v8819)
  t170 = (v8837 + v8829)
  t171 = (v8851 - v8819)
  t172 = (v8871 + v8869)
  t173 = (v8819 + v4988)
  t174 = (v8897 + v8889)
  t175 = (v8930 * v8375)
  t176 = (v8936 + v8932)
  t177 = (v8932 - v8946)
  t178 = (v8958 + v8950)
  t179 = (v8980 + v8972)
  t180 = (v8972 - v8990)
  t181 = (v9002 + v8994)
  t182 = (v9026 + v9016)
  t183 = (v9016 - v9036)
  t184 = (v9048 + v9040)
  t185 = (v8946 + v4969)
  t186 = (v9070 + v8990)
  t187 = (v9086 + v9036)
  t188 = (v9110 + v9102)
  t189 = (v9112 + v6632)
  t190 = (v9316 << 0x34)
  t191 = (v9381 | v9172)
  t192 = (v9463 << 0x14)
  t193 = (v10572 ^ v10570)
  t194 = (v10576 * v10570)
  t195 = (v10604 >> 0x30)
  t196 = (v10615 >> 0x20)
  t197 = zext<?>(v10624)
  t198 = (v10617 >> (zext<64>(extract<7:0>(v10608)) & 0x3f))
  t199 = (v10627 ^ v10583)
  t200 = (v10643 ^ v10641)
  t201 = (v10645 * v10641)
  t202 = (v10656 >> 0x30)
  t203 = (v10634 * v10570)
  t204 = (v10671 >> 0x20)
  t205 = zext<?>(v10680)
  t206 = (v10673 >> (zext<64>(extract<7:0>(v10660)) & 0x3f))
  t207 = (v10683 ^ v10652)
  t208 = (v10690 * v10641)
  t209 = (v10667 ^ v10697)
  t210 = (v10723 ^ v10714)
  t211 = (v10760 ^ v10747)
  t212 = (v10762 * v10747)
  t213 = (v10773 >> 0x30)
  t214 = (v10788 >> 0x20)
  t215 = zext<?>(v10797)
  t216 = (v10790 >> (zext<64>(extract<7:0>(v10781)) & 0x3f))
  t217 = (v10800 ^ v10769)
  t218 = (v10807 * v10747)
  t219 = (v10814 ^ v10721)
  t220 = (v10838 ^ v10836)
  t221 = (v10840 * v10836)
  t222 = (v10851 >> 0x30)
  t223 = (v10862 ^ v10829)
  t224 = (v10882 >> 0x20)
  t225 = zext<?>(v10891)
  t226 = (v10884 >> (zext<64>(extract<7:0>(v10855)) & 0x3f))
  t227 = (v10894 ^ v10847)
  t228 = (v10901 * v10836)
  t229 = (v10908 ^ v10721)
  t230 = (v10919 ^ v10912)
  t231 = concat(0x0, ((v10933 == 1) ? 0x1 : 0x0))
  t232 = (v10952 ^ v10950)
  t233 = (v10956 * v10950)
  t234 = (v10984 >> 0x3c)
  t235 = (v10995 >> 0x20)
  t236 = zext<?>(v11004)
  t237 = (v10997 >> (zext<64>(extract<7:0>(v10988)) & 0x3f))
  t238 = (v11016 ^ v11014)
  t239 = (v11018 * v11014)
  t240 = (v11029 >> 0x3c)
  t241 = (v11007 ^ v10963)
  t242 = (v11047 >> 0x20)
  t243 = zext<?>(v11056)
  t244 = (v11049 >> (zext<64>(extract<7:0>(v11033)) & 0x3f))
  t245 = (v11040 * v10950)
  t246 = (v11059 ^ v11025)
  t247 = (v11070 * v11014)
  t248 = (v11077 ^ v11066)
  t249 = (v11088 ^ v11081)
  t250 = (v11125 ^ v11112)
  t251 = (v11127 * v11112)
  t252 = (v11138 >> 0x3c)
  t253 = (v11153 >> 0x20)
  t254 = zext<?>(v11162)
  t255 = (v11155 >> (zext<64>(extract<7:0>(v11146)) & 0x3f))
  t256 = (v11165 ^ v11134)
  t257 = (v11172 * v11112)
  t258 = (v11179 ^ v11066)
  t259 = (v11201 ^ v11183)
  t260 = concat(0x0, ((v11215 == 1) ? 0x1 : 0x0))
  t261 = (v11239 ^ v11237)
  t262 = (v11241 * v11237)
  t263 = (v11252 >> 0x3c)
  t264 = (v11263 >> 0x20)
  t265 = zext<?>(v11272)
  t266 = (v11265 >> (zext<64>(extract<7:0>(v11256)) & 0x3f))
  t267 = (v11275 ^ v11248)
  t268 = (v11282 * v11237)
  t269 = (v11289 ^ v11066)
  t270 = (v11300 ^ v11293)
  t271 = concat(0x0, ((v11314 == 1) ? 0x1 : 0x0))
  t272 = (v11344 ^ v11342)
  t273 = (v11346 * v11342)
  t274 = (v11374 >> 0x38)
  t275 = (v11385 >> 0x20)
  t276 = zext<?>(v11394)
  t277 = (v11387 >> (zext<64>(extract<7:0>(v11378)) & 0x3f))
  t278 = (v11406 ^ v11404)
  t279 = (v11408 * v11404)
  t280 = (v11419 >> 0x38)
  t281 = (v11397 ^ v11353)
  t282 = (v11437 >> 0x20)
  t283 = zext<?>(v11446)
  t284 = (v11439 >> (zext<64>(extract<7:0>(v11423)) & 0x3f))
  t285 = (v11430 * v11342)
  t286 = (v11449 ^ v11415)
  t287 = (v11460 * v11404)
  t288 = (v11456 ^ v11467)
  t289 = concat(0x5d56b1a65155ca, ((v11486 == 1) ? 0x1 : 0x0))
  t290 = (v11507 ^ v11494)
  t291 = (v11509 * v11494)
  t292 = (v11520 >> 0x38)
  t293 = (v11535 >> 0x20)
  t294 = zext<?>(v11544)
  t295 = (v11537 >> (zext<64>(extract<7:0>(v11528)) & 0x3f))
  t296 = (v11547 ^ v11516)
  t297 = (v11554 * v11494)
  t298 = (v11561 ^ v11467)
  t299 = concat(0x0, ((v11598 == 1) ? 0x1 : 0x0))
  t300 = (v11340 ^ v11609)
  t301 = (v11611 * v11609)
  t302 = (v11622 >> 0x38)
  t303 = (v11633 >> 0x20)
  t304 = zext<?>(v11642)
  t305 = (v11635 >> (zext<64>(extract<7:0>(v11626)) & 0x3f))
  t306 = (v11645 ^ v11618)
  t307 = (v11652 * v11609)
  t308 = (v11659 ^ v11467)
  t309 = concat(0x0, ((v11685 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v11731)
  t311 = concat(extract<63:8>(v11732), (((v11314 == 1) ? 0x1 : 0x0) & ((v11095 == 1) ? 0x1 : 0x0)))
  t312 = concat(extract<63:8>(v11732), 0x0)
  t313 = zext<?>(v11757)
  t314 = concat(extract<63:8>(v11758), (((v11486 == 1) ? 0x1 : 0x0) & ((v11685 == 1) ? 0x1 : 0x0)))
  t315 = concat(extract<63:8>(v11758), 0x0)
  t316 = (v10928 | v10864)
  t317 = concat(0x0, ((v11830 == 0) ? 0x1 : 0x0))
  t318 = concat(0x0, ((v10730 == 0) ? 0x1 : 0x0))
  t319 = concat(0x0, (((v10730 == 0) ? 0x1 : 0x0) | 0x1))
  t320 = concat(0x0, ((((v10730 == 0) ? 0x1 : 0x0) | 0x1) | ((v11830 == 0) ? 0x1 : 0x0)))
  t321 = zext<?>(v11872)
  t322 = zext<?>(v11882)
  t323 = (v11904 * v11897)
  t324 = (v11897 * v11910)
  t325 = extract<127:64>((zext<?>(v11897) * 0x7a3329a69246b464))
  t326 = (v11913 + v11906)
  t327 = (v11912 + v11925)
  t328 = ((v11948 + v11917) + zext<?>(v11929))
  t329 = (v13776 | v10725)
  t330 = concat(extract<63:8>(v13778), ((v13783 == 1) ? 0x1 : 0x0))
  t331 = (v13943 ^ v13941)
  t332 = (v13945 * v13941)
  t333 = (v13956 >> 0x30)
  t334 = (v13997 >> 0x20)
  t335 = zext<?>(v14006)
  t336 = (v13999 >> (zext<64>(extract<7:0>(v13960)) & 0x3f))
  t337 = (v14009 ^ v13952)
  t338 = (v14038 * v13941)
  t339 = (v14045 ^ v10721)
  t340 = (v14072 + v14064)
  t341 = zext<?>(v14094)
  t342 = concat(extract<63:8>(v14095), (((v11215 == 1) ? 0x1 : 0x0) & ((v11095 == 1) ? 0x1 : 0x0)))
  t343 = concat(extract<63:8>(v14095), 0x0)
  t344 = (v14128 ^ v14126)
  t345 = (v14130 * v14126)
  t346 = concat(extract<63:8>(v14095), 0xfc)
  t347 = (v14141 >> 0x3c)
  t348 = (v14161 >> 0x20)
  t349 = zext<?>(v14170)
  t350 = (v14163 >> (zext<64>(extract<7:0>(v14145)) & 0x3f))
  t351 = (v14173 ^ v14137)
  t352 = (v14180 * v14126)
  t353 = (v14187 ^ v11066)
  t354 = (v14243 + v14235)
  t355 = zext<?>(v14253)
  t356 = concat(extract<63:8>(v14254), (((v11598 == 1) ? 0x1 : 0x0) & ((v11486 == 1) ? 0x1 : 0x0)))
  t357 = concat(extract<63:8>(v14254), 0x0)
  t358 = zext<?>(v14281)
  t359 = (v14286 ^ v14284)
  t360 = (v14288 * v14284)
  t361 = concat(extract<63:8>(v14254), 0xf8)
  t362 = (v14299 >> 0x38)
  t363 = (v14321 >> 0x20)
  t364 = zext<?>(v14330)
  t365 = (v14323 >> (zext<64>(extract<7:0>(v14303)) & 0x3f))
  t366 = (v14333 ^ v14295)
  t367 = (v14340 * v14284)
  t368 = (v14347 ^ v11467)
  t369 = (v14433 + v14425)
  t370 = (v14558 - v14556)
  t371 = (v14560 - v14549)
  t372 = (v14578 + v14576)
  t373 = concat(extract<63:8>(v14718), (v11871 & 0x5))
  t374 = zext<?>(v14746)
  t375 = (v14756 * v14749)
  t376 = (v14762 + v14758)
  t377 = (v14813 & v14832)
  t378 = (v14764 * v14832)
  t379 = (v14832 >> 0x27)
  t380 = (v14852 - v14845)
  t381 = (v15078 - v14834)
  t382 = (v15140 | v11090)
  t383 = (v15142 | v11210)
  t384 = concat(0x7fff001ff0, ((v15163 == 0) ? 0x1 : 0x0))
  t385 = concat(0x0, (0x1 | ((v15163 == 0) ? 0x1 : 0x0)))
  t386 = zext<?>(v15310)
  t387 = zext<?>(v15313)
  t388 = (v15132 * v15321)
  t389 = (v15321 * v15120)
  t390 = extract<127:64>((zext<?>(v15321) * 0xfffffffffc01c9b0))
  t391 = (v15333 | v15328)
  t392 = (v15332 + v15113)
  t393 = (v15337 + zext<?>(v15346))
  t394 = (v15382 * v15384)
  t395 = (v15384 - v15390)
  t396 = (v15392 + v15400)
  t397 = (v15428 - v15390)
  t398 = (v15436 + v15400)
  t399 = (v15737 + v14191)
  t400 = zext<?>(v15996)
  t401 = (v16144 << 0x27)
  t402 = (v16164 | v15976)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2050)
  t411 = extract<55:48>(v2050)
  t412 = extract<47:40>(v2050)
  t413 = extract<39:32>(v2050)
  t414 = extract<31:24>(v2050)
  t415 = extract<23:16>(v2050)
  t416 = extract<15:8>(v2050)
  t417 = extract<63:56>(v2056)
  t418 = extract<55:48>(v2056)
  t419 = extract<47:40>(v2056)
  t420 = extract<39:32>(v2056)
  t421 = extract<31:24>(v2056)
  t422 = extract<23:16>(v2056)
  t423 = extract<15:8>(v2056)
  t424 = extract<63:56>(v2048)
  t425 = extract<55:48>(v2048)
  t426 = extract<47:40>(v2048)
  t427 = extract<39:32>(v2048)
  t428 = extract<31:24>(v2048)
  t429 = extract<23:16>(v2048)
  t430 = extract<15:8>(v2048)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<63:56>(v2055)
  t439 = extract<55:48>(v2055)
  t440 = extract<47:40>(v2055)
  t441 = extract<39:32>(v2055)
  t442 = extract<31:24>(v2055)
  t443 = extract<23:16>(v2055)
  t444 = extract<15:8>(v2055)
  t445 = extract<63:56>(v2054)
  t446 = extract<55:48>(v2054)
  t447 = extract<47:40>(v2054)
  t448 = extract<39:32>(v2054)
  t449 = extract<31:24>(v2054)
  t450 = extract<23:16>(v2054)
  t451 = extract<15:8>(v2054)
  t452 = extract<63:56>(v2051)
  t453 = extract<55:48>(v2051)
  t454 = extract<47:40>(v2051)
  t455 = extract<39:32>(v2051)
  t456 = extract<31:24>(v2051)
  t457 = extract<23:16>(v2051)
  t458 = extract<15:8>(v2051)
  t459 = extract<63:56>(v2247)
  t460 = extract<55:48>(v2247)
  t461 = extract<47:40>(v2247)
  t462 = extract<39:32>(v2247)
  t463 = extract<31:24>(v2247)
  t464 = extract<23:16>(v2247)
  t465 = extract<15:8>(v2247)
  t466 = extract<63:56>(v2058)
  t467 = extract<55:48>(v2058)
  t468 = extract<47:40>(v2058)
  t469 = extract<39:32>(v2058)
  t470 = extract<31:24>(v2058)
  t471 = extract<23:16>(v2058)
  t472 = extract<15:8>(v2058)
  t473 = extract<63:56>(v2053)
  t474 = extract<55:48>(v2053)
  t475 = extract<47:40>(v2053)
  t476 = extract<39:32>(v2053)
  t477 = extract<31:24>(v2053)
  t478 = extract<23:16>(v2053)
  t479 = extract<15:8>(v2053)
  t480 = extract<63:56>(v2057)
  t481 = extract<55:48>(v2057)
  t482 = extract<47:40>(v2057)
  t483 = extract<39:32>(v2057)
  t484 = extract<31:24>(v2057)
  t485 = extract<23:16>(v2057)
  t486 = extract<15:8>(v2057)
  t487 = extract<31:0>(v3038)
  t488 = extract<31:0>(v3092)
  t489 = extract<63:56>(v2792)
  t490 = extract<55:48>(v2792)
  t491 = extract<47:40>(v2792)
  t492 = extract<39:32>(v2792)
  t493 = extract<31:24>(v2792)
  t494 = extract<23:16>(v2792)
  t495 = extract<15:8>(v2792)
  t496 = extract<31:0>(v3178)
  t497 = extract<63:56>(v3140)
  t498 = extract<55:48>(v3140)
  t499 = extract<47:40>(v3140)
  t500 = extract<39:32>(v3140)
  t501 = extract<31:24>(v3140)
  t502 = extract<23:16>(v3140)
  t503 = extract<15:8>(v3140)
  t504 = extract<31:0>(v3286)
  t505 = (v3323 - v3330)
  t506 = (extract<31:0>(v3349) & extract<31:0>(v3265))
  t507 = extract<63:56>(v3443)
  t508 = extract<55:48>(v3443)
  t509 = extract<47:40>(v3443)
  t510 = extract<39:32>(v3443)
  t511 = extract<31:24>(v3442)
  t512 = extract<23:16>(v3442)
  t513 = extract<15:8>(v3442)
  t514 = extract<63:56>(v4946)
  t515 = extract<55:48>(v4946)
  t516 = extract<47:40>(v4946)
  t517 = extract<39:32>(v4946)
  t518 = extract<31:24>(v4946)
  t519 = extract<23:16>(v4946)
  t520 = extract<15:8>(v4946)
  t521 = extract<63:56>(v4969)
  t522 = extract<55:48>(v4969)
  t523 = extract<47:40>(v4969)
  t524 = extract<39:32>(v4969)
  t525 = extract<31:24>(v4969)
  t526 = extract<23:16>(v4969)
  t527 = extract<15:8>(v4969)
  t528 = extract<63:56>(v5014)
  t529 = extract<55:48>(v5014)
  t530 = extract<47:40>(v5014)
  t531 = extract<39:32>(v5014)
  t532 = extract<31:24>(v5014)
  t533 = extract<23:16>(v5014)
  t534 = extract<15:8>(v5014)
  t535 = extract<63:56>(v5027)
  t536 = extract<55:48>(v5027)
  t537 = extract<47:40>(v5027)
  t538 = extract<39:32>(v5027)
  t539 = extract<31:24>(v5027)
  t540 = extract<23:16>(v5027)
  t541 = extract<15:8>(v5027)
  t542 = extract<63:56>(v5040)
  t543 = extract<55:48>(v5040)
  t544 = extract<47:40>(v5040)
  t545 = extract<39:32>(v5040)
  t546 = extract<31:24>(v5040)
  t547 = extract<23:16>(v5040)
  t548 = extract<15:8>(v5040)
  t549 = extract<63:56>(v5053)
  t550 = extract<55:48>(v5053)
  t551 = extract<47:40>(v5053)
  t552 = extract<39:32>(v5053)
  t553 = extract<31:24>(v5053)
  t554 = extract<23:16>(v5053)
  t555 = extract<15:8>(v5053)
  t556 = extract<63:56>(v5066)
  t557 = extract<55:48>(v5066)
  t558 = extract<47:40>(v5066)
  t559 = extract<39:32>(v5066)
  t560 = extract<31:24>(v5066)
  t561 = extract<23:16>(v5066)
  t562 = extract<15:8>(v5066)
  t563 = extract<63:56>(v5079)
  t564 = extract<55:48>(v5079)
  t565 = extract<47:40>(v5079)
  t566 = extract<39:32>(v5079)
  t567 = extract<31:24>(v5079)
  t568 = extract<23:16>(v5079)
  t569 = extract<15:8>(v5079)
  t570 = extract<63:56>(v5092)
  t571 = extract<55:48>(v5092)
  t572 = extract<47:40>(v5092)
  t573 = extract<39:32>(v5092)
  t574 = extract<31:24>(v5092)
  t575 = extract<23:16>(v5092)
  t576 = extract<15:8>(v5092)
  t577 = extract<31:0>(v5131)
  t578 = (v5554 & 0x7fffffff)
  t579 = extract<31:0>((0x10 + v5131))
  t580 = (v5565 & 0x7fffffff)
  t581 = extract<31:0>(v5578)
  t582 = (v5585 & 0x7fffffff)
  t583 = (v5568 - v5557)
  t584 = (extract<31:0>(v5578) + zext<?>(v5598))
  t585 = (v5604 & 0x7fffffff)
  t586 = (v5615 - v5588)
  t587 = (extract<7:0>(v5637) + zext<?>(v5646))
  t588 = zext<?>(v5712)
  t589 = extract<31:0>(v5977)
  t590 = extract<63:56>(v6039)
  t591 = extract<55:48>(v6039)
  t592 = extract<47:40>(v6039)
  t593 = extract<39:32>(v6039)
  t594 = extract<31:24>(v6039)
  t595 = extract<23:16>(v6039)
  t596 = extract<15:8>(v6039)
  t597 = extract<63:56>(v6632)
  t598 = extract<55:48>(v6632)
  t599 = extract<47:40>(v6632)
  t600 = extract<39:32>(v6632)
  t601 = extract<31:24>(v6632)
  t602 = extract<23:16>(v6632)
  t603 = extract<15:8>(v6632)
  t604 = extract<63:56>(v7048)
  t605 = extract<55:48>(v7048)
  t606 = extract<47:40>(v7048)
  t607 = extract<39:32>(v7048)
  t608 = extract<31:24>(v7048)
  t609 = extract<23:16>(v7048)
  t610 = extract<15:8>(v7048)
  t611 = extract<63:56>(v7531)
  t612 = extract<55:48>(v7531)
  t613 = extract<47:40>(v7531)
  t614 = extract<39:32>(v7531)
  t615 = extract<31:24>(v7531)
  t616 = extract<23:16>(v7531)
  t617 = extract<15:8>(v7531)
  t618 = extract<63:56>(v7584)
  t619 = extract<55:48>(v7584)
  t620 = extract<47:40>(v7584)
  t621 = extract<39:32>(v7584)
  t622 = extract<31:24>(v7584)
  t623 = extract<23:16>(v7584)
  t624 = extract<15:8>(v7584)
  t625 = extract<63:56>(v8119)
  t626 = extract<55:48>(v8119)
  t627 = extract<47:40>(v8119)
  t628 = extract<39:32>(v8119)
  t629 = extract<31:24>(v8119)
  t630 = extract<23:16>(v8119)
  t631 = extract<15:8>(v8119)
  t632 = extract<63:56>(v8132)
  t633 = extract<55:48>(v8132)
  t634 = extract<47:40>(v8132)
  t635 = extract<39:32>(v8132)
  t636 = extract<31:24>(v8132)
  t637 = extract<23:16>(v8132)
  t638 = extract<15:8>(v8132)
  t639 = extract<63:56>(v7386)
  t640 = extract<55:48>(v7386)
  t641 = extract<47:40>(v7386)
  t642 = extract<39:32>(v7386)
  t643 = extract<31:24>(v7386)
  t644 = extract<23:16>(v7386)
  t645 = extract<15:8>(v7386)
  t646 = extract<63:56>(v7706)
  t647 = extract<55:48>(v7706)
  t648 = extract<47:40>(v7706)
  t649 = extract<39:32>(v7706)
  t650 = extract<31:24>(v7706)
  t651 = extract<23:16>(v7706)
  t652 = extract<15:8>(v7706)
  t653 = extract<63:56>(v7880)
  t654 = extract<55:48>(v7880)
  t655 = extract<47:40>(v7880)
  t656 = extract<39:32>(v7880)
  t657 = extract<31:24>(v7880)
  t658 = extract<23:16>(v7880)
  t659 = extract<15:8>(v7880)
  t660 = extract<63:56>(v8204)
  t661 = extract<55:48>(v8204)
  t662 = extract<47:40>(v8204)
  t663 = extract<39:32>(v8204)
  t664 = extract<31:24>(v8204)
  t665 = extract<23:16>(v8204)
  t666 = extract<15:8>(v8204)
  t667 = extract<63:56>(v7913)
  t668 = extract<55:48>(v7913)
  t669 = extract<47:40>(v7913)
  t670 = extract<39:32>(v7913)
  t671 = extract<31:24>(v7913)
  t672 = extract<23:16>(v7913)
  t673 = extract<15:8>(v7913)
  t674 = extract<63:56>(v8228)
  t675 = extract<55:48>(v8228)
  t676 = extract<47:40>(v8228)
  t677 = extract<39:32>(v8228)
  t678 = extract<31:24>(v8228)
  t679 = extract<23:16>(v8228)
  t680 = extract<15:8>(v8228)
  t681 = extract<63:56>(v8533)
  t682 = extract<55:48>(v8533)
  t683 = extract<47:40>(v8533)
  t684 = extract<39:32>(v8533)
  t685 = extract<31:24>(v8533)
  t686 = extract<23:16>(v8533)
  t687 = extract<15:8>(v8533)
  t688 = extract<63:56>(v8911)
  t689 = extract<55:48>(v8911)
  t690 = extract<47:40>(v8911)
  t691 = extract<39:32>(v8911)
  t692 = extract<31:24>(v8911)
  t693 = extract<23:16>(v8911)
  t694 = extract<15:8>(v8911)
  t695 = extract<63:56>(v9178)
  t696 = extract<55:48>(v9178)
  t697 = extract<47:40>(v9178)
  t698 = extract<39:32>(v9178)
  t699 = extract<31:24>(v9178)
  t700 = extract<23:16>(v9178)
  t701 = extract<15:8>(v9178)
  t702 = extract<63:56>(v9182)
  t703 = extract<55:48>(v9182)
  t704 = extract<47:40>(v9182)
  t705 = extract<39:32>(v9182)
  t706 = extract<31:24>(v9182)
  t707 = extract<23:16>(v9182)
  t708 = extract<15:8>(v9182)
  t709 = extract<63:56>(v9198)
  t710 = extract<55:48>(v9198)
  t711 = extract<47:40>(v9198)
  t712 = extract<39:32>(v9198)
  t713 = extract<31:24>(v9198)
  t714 = extract<23:16>(v9198)
  t715 = extract<15:8>(v9198)
  t716 = extract<63:56>(v9156)
  t717 = extract<55:48>(v9156)
  t718 = extract<47:40>(v9156)
  t719 = extract<39:32>(v9156)
  t720 = extract<31:24>(v9156)
  t721 = extract<23:16>(v9156)
  t722 = extract<15:8>(v9156)
  t723 = extract<63:56>(v9190)
  t724 = extract<55:48>(v9190)
  t725 = extract<47:40>(v9190)
  t726 = extract<39:32>(v9190)
  t727 = extract<31:24>(v9190)
  t728 = extract<23:16>(v9190)
  t729 = extract<15:8>(v9190)
  t730 = (v9314 - v9403)
  t731 = extract<63:56>(v9314)
  t732 = extract<55:48>(v9314)
  t733 = extract<47:40>(v9314)
  t734 = extract<39:32>(v9314)
  t735 = extract<31:24>(v9314)
  t736 = extract<23:16>(v9314)
  t737 = extract<15:8>(v9314)
  t738 = (v9467 - 0xf)
  t739 = extract<63:56>(v9534)
  t740 = extract<55:48>(v9534)
  t741 = extract<47:40>(v9534)
  t742 = extract<39:32>(v9534)
  t743 = extract<31:24>(v9534)
  t744 = extract<23:16>(v9534)
  t745 = extract<15:8>(v9534)
  t746 = extract<63:56>(v9490)
  t747 = extract<55:48>(v9490)
  t748 = extract<47:40>(v9490)
  t749 = extract<39:32>(v9490)
  t750 = extract<31:24>(v9490)
  t751 = extract<23:16>(v9490)
  t752 = extract<15:8>(v9490)
  t753 = extract<63:56>(v9467)
  t754 = extract<55:48>(v9467)
  t755 = extract<47:40>(v9467)
  t756 = extract<39:32>(v9467)
  t757 = extract<31:24>(v9467)
  t758 = extract<23:16>(v9467)
  t759 = extract<15:8>(v9467)
  t760 = extract<63:56>(v9614)
  t761 = extract<55:48>(v9614)
  t762 = extract<47:40>(v9614)
  t763 = extract<39:32>(v9614)
  t764 = extract<31:24>(v9614)
  t765 = extract<23:16>(v9614)
  t766 = extract<15:8>(v9614)
  t767 = extract<63:56>(v9531)
  t768 = extract<55:48>(v9531)
  t769 = extract<47:40>(v9531)
  t770 = extract<39:32>(v9531)
  t771 = extract<31:24>(v9531)
  t772 = extract<23:16>(v9531)
  t773 = extract<15:8>(v9531)
  t774 = extract<63:56>(v9474)
  t775 = extract<55:48>(v9474)
  t776 = extract<47:40>(v9474)
  t777 = extract<39:32>(v9474)
  t778 = extract<31:24>(v9474)
  t779 = extract<23:16>(v9474)
  t780 = extract<15:8>(v9474)
  t781 = extract<63:56>(v9476)
  t782 = extract<55:48>(v9476)
  t783 = extract<47:40>(v9476)
  t784 = extract<39:32>(v9476)
  t785 = extract<31:24>(v9476)
  t786 = extract<23:16>(v9476)
  t787 = extract<15:8>(v9476)
  t788 = extract<63:56>(v9546)
  t789 = extract<55:48>(v9546)
  t790 = extract<47:40>(v9546)
  t791 = extract<39:32>(v9546)
  t792 = extract<31:24>(v9546)
  t793 = extract<23:16>(v9546)
  t794 = extract<15:8>(v9546)
  t795 = extract<63:56>(v9543)
  t796 = extract<55:48>(v9543)
  t797 = extract<47:40>(v9543)
  t798 = extract<39:32>(v9543)
  t799 = extract<31:24>(v9543)
  t800 = extract<23:16>(v9543)
  t801 = extract<15:8>(v9543)
  t802 = extract<63:56>(v9741)
  t803 = extract<55:48>(v9741)
  t804 = extract<47:40>(v9741)
  t805 = extract<39:32>(v9741)
  t806 = extract<31:24>(v9741)
  t807 = extract<23:16>(v9741)
  t808 = extract<15:8>(v9741)
  t809 = extract<63:56>(v9738)
  t810 = extract<55:48>(v9738)
  t811 = extract<47:40>(v9738)
  t812 = extract<39:32>(v9738)
  t813 = extract<31:24>(v9738)
  t814 = extract<23:16>(v9738)
  t815 = extract<15:8>(v9738)
  t816 = extract<63:56>(v9537)
  t817 = extract<55:48>(v9537)
  t818 = extract<47:40>(v9537)
  t819 = extract<39:32>(v9537)
  t820 = extract<31:24>(v9537)
  t821 = extract<23:16>(v9537)
  t822 = extract<15:8>(v9537)
  t823 = extract<63:56>(v9202)
  t824 = extract<55:48>(v9202)
  t825 = extract<47:40>(v9202)
  t826 = extract<39:32>(v9202)
  t827 = extract<31:24>(v9202)
  t828 = extract<23:16>(v9202)
  t829 = extract<15:8>(v9202)
  t830 = extract<63:56>(v9902)
  t831 = extract<55:48>(v9902)
  t832 = extract<47:40>(v9902)
  t833 = extract<39:32>(v9902)
  t834 = extract<31:24>(v9902)
  t835 = extract<23:16>(v9902)
  t836 = extract<15:8>(v9902)
  t837 = extract<63:56>(v9212)
  t838 = extract<55:48>(v9212)
  t839 = extract<47:40>(v9212)
  t840 = extract<39:32>(v9212)
  t841 = extract<31:24>(v9212)
  t842 = extract<23:16>(v9212)
  t843 = extract<15:8>(v9212)
  t844 = extract<31:0>(v10608)
  t845 = extract<31:0>(v10660)
  t846 = extract<63:56>(v10725)
  t847 = extract<55:48>(v10725)
  t848 = extract<47:40>(v10725)
  t849 = extract<39:32>(v10725)
  t850 = extract<31:24>(v10725)
  t851 = extract<23:16>(v10725)
  t852 = extract<15:8>(v10725)
  t853 = extract<63:56>(v10574)
  t854 = extract<55:48>(v10574)
  t855 = extract<47:40>(v10574)
  t856 = extract<39:32>(v10574)
  t857 = extract<31:24>(v10574)
  t858 = extract<23:16>(v10574)
  t859 = extract<15:8>(v10574)
  t860 = extract<31:0>(v10781)
  t861 = extract<63:56>(v10721)
  t862 = extract<55:48>(v10721)
  t863 = extract<47:40>(v10721)
  t864 = extract<39:32>(v10721)
  t865 = extract<31:24>(v10721)
  t866 = extract<23:16>(v10721)
  t867 = extract<15:8>(v10721)
  t868 = extract<63:56>(v10864)
  t869 = extract<55:48>(v10864)
  t870 = extract<47:40>(v10864)
  t871 = extract<39:32>(v10864)
  t872 = extract<31:24>(v10864)
  t873 = extract<23:16>(v10864)
  t874 = extract<15:8>(v10864)
  t875 = extract<31:0>(v10855)
  t876 = extract<31:0>(v10988)
  t877 = extract<31:0>(v11033)
  t878 = extract<63:56>(v11090)
  t879 = extract<55:48>(v11090)
  t880 = extract<47:40>(v11090)
  t881 = extract<39:32>(v11090)
  t882 = extract<31:24>(v11090)
  t883 = extract<23:16>(v11090)
  t884 = extract<15:8>(v11090)
  t885 = extract<63:56>(v10954)
  t886 = extract<55:48>(v10954)
  t887 = extract<47:40>(v10954)
  t888 = extract<39:32>(v10954)
  t889 = extract<31:24>(v10954)
  t890 = extract<23:16>(v10954)
  t891 = extract<15:8>(v10954)
  t892 = extract<31:0>(v11146)
  t893 = extract<63:56>(v11066)
  t894 = extract<55:48>(v11066)
  t895 = extract<47:40>(v11066)
  t896 = extract<39:32>(v11066)
  t897 = extract<31:24>(v11066)
  t898 = extract<23:16>(v11066)
  t899 = extract<15:8>(v11066)
  t900 = extract<63:56>(v11210)
  t901 = extract<55:48>(v11210)
  t902 = extract<47:40>(v11210)
  t903 = extract<39:32>(v11210)
  t904 = extract<31:24>(v11210)
  t905 = extract<23:16>(v11210)
  t906 = extract<15:8>(v11210)
  t907 = ((v11215 == 1) ? 0x1 : 0x0)
  t908 = extract<31:0>(v11228)
  t909 = extract<31:0>(v11256)
  t910 = extract<63:56>(v11309)
  t911 = extract<55:48>(v11309)
  t912 = extract<47:40>(v11309)
  t913 = extract<39:32>(v11309)
  t914 = extract<31:24>(v11309)
  t915 = extract<23:16>(v11309)
  t916 = extract<15:8>(v11309)
  t917 = extract<31:0>(v11378)
  t918 = extract<31:0>(v11423)
  t919 = (v11471 - v11478)
  t920 = ((v11486 == 1) ? 0x1 : 0x0)
  t921 = extract<63:56>(v11340)
  t922 = extract<55:48>(v11340)
  t923 = extract<47:40>(v11340)
  t924 = extract<39:32>(v11340)
  t925 = extract<31:24>(v11340)
  t926 = extract<23:16>(v11340)
  t927 = extract<15:8>(v11340)
  t928 = extract<31:0>(v11528)
  t929 = extract<63:56>(v11467)
  t930 = extract<55:48>(v11467)
  t931 = extract<47:40>(v11467)
  t932 = extract<39:32>(v11467)
  t933 = extract<31:24>(v11467)
  t934 = extract<23:16>(v11467)
  t935 = extract<15:8>(v11467)
  t936 = (v11565 - v11583)
  t937 = ((v11598 == 1) ? 0x1 : 0x0)
  t938 = extract<31:0>(v11600)
  t939 = extract<31:0>(v11626)
  t940 = (v11663 - v11670)
  t941 = extract<31:0>(v11327)
  t942 = extract<31:0>(v11488)
  t943 = ((((v10730 == 0) ? 0x1 : 0x0) | 0x1) | ((v11830 == 0) ? 0x1 : 0x0))
  t944 = zext<?>(v11871)
  t945 = extract<31:24>(v11872)
  t946 = extract<23:16>(v11872)
  t947 = extract<15:8>(v11872)
  t948 = (0x1 & v11872)
  t949 = extract<63:56>(v11927)
  t950 = extract<55:48>(v11927)
  t951 = extract<47:40>(v11927)
  t952 = extract<39:32>(v11927)
  t953 = extract<31:24>(v11927)
  t954 = extract<23:16>(v11927)
  t955 = extract<15:8>(v11927)
  t956 = extract<63:56>(v11950)
  t957 = extract<55:48>(v11950)
  t958 = extract<47:40>(v11950)
  t959 = extract<39:32>(v11950)
  t960 = extract<31:24>(v11950)
  t961 = extract<23:16>(v11950)
  t962 = extract<15:8>(v11950)
  t963 = extract<63:56>(v12013)
  t964 = extract<55:48>(v12013)
  t965 = extract<47:40>(v12013)
  t966 = extract<39:32>(v12013)
  t967 = extract<31:24>(v12013)
  t968 = extract<23:16>(v12013)
  t969 = extract<15:8>(v12013)
  t970 = extract<63:56>(v12039)
  t971 = extract<55:48>(v12039)
  t972 = extract<47:40>(v12039)
  t973 = extract<39:32>(v12039)
  t974 = extract<31:24>(v12039)
  t975 = extract<23:16>(v12039)
  t976 = extract<15:8>(v12039)
  t977 = extract<63:56>(v12052)
  t978 = extract<55:48>(v12052)
  t979 = extract<47:40>(v12052)
  t980 = extract<39:32>(v12052)
  t981 = extract<31:24>(v12052)
  t982 = extract<23:16>(v12052)
  t983 = extract<15:8>(v12052)
  t984 = extract<63:56>(v12080)
  t985 = extract<55:48>(v12080)
  t986 = extract<47:40>(v12080)
  t987 = extract<39:32>(v12080)
  t988 = extract<31:24>(v12080)
  t989 = extract<23:16>(v12080)
  t990 = extract<15:8>(v12080)
  t991 = extract<63:56>(v12121)
  t992 = extract<55:48>(v12121)
  t993 = extract<47:40>(v12121)
  t994 = extract<39:32>(v12121)
  t995 = extract<31:24>(v12121)
  t996 = extract<23:16>(v12121)
  t997 = extract<15:8>(v12121)
  t998 = extract<63:56>(v12134)
  t999 = extract<55:48>(v12134)
  t1000 = extract<47:40>(v12134)
  t1001 = extract<39:32>(v12134)
  t1002 = extract<31:24>(v12134)
  t1003 = extract<23:16>(v12134)
  t1004 = extract<15:8>(v12134)
  t1005 = extract<63:56>(v12597)
  t1006 = extract<55:48>(v12597)
  t1007 = extract<47:40>(v12597)
  t1008 = extract<39:32>(v12597)
  t1009 = extract<31:24>(v12597)
  t1010 = extract<23:16>(v12597)
  t1011 = extract<15:8>(v12597)
  t1012 = extract<63:56>(v12093)
  t1013 = extract<55:48>(v12093)
  t1014 = extract<47:40>(v12093)
  t1015 = extract<39:32>(v12093)
  t1016 = extract<31:24>(v12093)
  t1017 = extract<23:16>(v12093)
  t1018 = extract<15:8>(v12093)
  t1019 = extract<63:56>(v11998)
  t1020 = extract<55:48>(v11998)
  t1021 = extract<47:40>(v11998)
  t1022 = extract<39:32>(v11998)
  t1023 = extract<31:24>(v11998)
  t1024 = extract<23:16>(v11998)
  t1025 = extract<15:8>(v11998)
  t1026 = extract<63:56>(v13651)
  t1027 = extract<55:48>(v13651)
  t1028 = extract<47:40>(v13651)
  t1029 = extract<39:32>(v13651)
  t1030 = extract<31:24>(v13651)
  t1031 = extract<23:16>(v13651)
  t1032 = extract<15:8>(v13651)
  t1033 = extract<63:56>(v13785)
  t1034 = extract<55:48>(v13785)
  t1035 = extract<47:40>(v13785)
  t1036 = extract<39:32>(v13785)
  t1037 = extract<31:24>(v13785)
  t1038 = extract<23:16>(v13785)
  t1039 = extract<15:8>(v13785)
  t1040 = extract<31:0>(v13960)
  t1041 = extract<31:0>(v14145)
  t1042 = extract<63:56>(v14191)
  t1043 = extract<55:48>(v14191)
  t1044 = extract<47:40>(v14191)
  t1045 = extract<39:32>(v14191)
  t1046 = extract<31:24>(v14191)
  t1047 = extract<23:16>(v14191)
  t1048 = extract<15:8>(v14191)
  t1049 = extract<31:0>(v14274)
  t1050 = extract<31:0>(v14303)
  t1051 = (v11871 & 0x5)
  t1052 = zext<?>(v14745)
  t1053 = extract<63:56>(v14866)
  t1054 = extract<55:48>(v14866)
  t1055 = extract<47:40>(v14866)
  t1056 = extract<39:32>(v14866)
  t1057 = extract<31:24>(v14866)
  t1058 = extract<23:16>(v14866)
  t1059 = extract<15:8>(v14866)
  t1060 = extract<63:56>(v14951)
  t1061 = extract<55:48>(v14951)
  t1062 = extract<47:40>(v14951)
  t1063 = extract<39:32>(v14951)
  t1064 = extract<31:24>(v14951)
  t1065 = extract<23:16>(v14951)
  t1066 = extract<15:8>(v14951)
  t1067 = extract<63:56>(v15230)
  t1068 = extract<55:48>(v15230)
  t1069 = extract<47:40>(v15230)
  t1070 = extract<39:32>(v15230)
  t1071 = extract<31:24>(v15230)
  t1072 = extract<23:16>(v15230)
  t1073 = extract<15:8>(v15230)
  t1074 = extract<63:56>(v15243)
  t1075 = extract<55:48>(v15243)
  t1076 = extract<47:40>(v15243)
  t1077 = extract<39:32>(v15243)
  t1078 = extract<31:24>(v15243)
  t1079 = extract<23:16>(v15243)
  t1080 = extract<15:8>(v15243)
  t1081 = extract<63:56>(v15008)
  t1082 = extract<55:48>(v15008)
  t1083 = extract<47:40>(v15008)
  t1084 = extract<39:32>(v15008)
  t1085 = extract<31:24>(v15008)
  t1086 = extract<23:16>(v15008)
  t1087 = extract<15:8>(v15008)
  t1088 = extract<63:56>(v15092)
  t1089 = extract<55:48>(v15092)
  t1090 = extract<47:40>(v15092)
  t1091 = extract<39:32>(v15092)
  t1092 = extract<31:24>(v15092)
  t1093 = extract<23:16>(v15092)
  t1094 = extract<15:8>(v15092)
  t1095 = extract<63:56>(v14841)
  t1096 = extract<55:48>(v14841)
  t1097 = extract<47:40>(v14841)
  t1098 = extract<39:32>(v14841)
  t1099 = extract<31:24>(v14841)
  t1100 = extract<23:16>(v14841)
  t1101 = extract<15:8>(v14841)
  t1102 = (0x1 | ((v15163 == 0) ? 0x1 : 0x0))
  t1103 = zext<?>(v15309)
  t1104 = (v15310 & 0x1)
  t1105 = extract<63:56>(v15352)
  t1106 = extract<55:48>(v15352)
  t1107 = extract<47:40>(v15352)
  t1108 = extract<39:32>(v15352)
  t1109 = extract<31:24>(v15352)
  t1110 = extract<23:16>(v15352)
  t1111 = extract<15:8>(v15352)
  t1112 = extract<63:56>(v15344)
  t1113 = extract<55:48>(v15344)
  t1114 = extract<47:40>(v15344)
  t1115 = extract<39:32>(v15344)
  t1116 = extract<31:24>(v15344)
  t1117 = extract<23:16>(v15344)
  t1118 = extract<15:8>(v15344)
  t1119 = concat(v15361, v15362, v15363, v15364, v15365, v15366, v15367, v15368, v15372, v15373, v15374, v15375, v15376, v15377, v15378, v15379)
  t1120 = extract<63:56>(v15970)
  t1121 = extract<55:48>(v15970)
  t1122 = extract<47:40>(v15970)
  t1123 = extract<39:32>(v15970)
  t1124 = extract<31:24>(v15970)
  t1125 = extract<23:16>(v15970)
  t1126 = extract<15:8>(v15970)
  t1127 = extract<63:56>(v15974)
  t1128 = extract<55:48>(v15974)
  t1129 = extract<47:40>(v15974)
  t1130 = extract<39:32>(v15974)
  t1131 = extract<31:24>(v15974)
  t1132 = extract<23:16>(v15974)
  t1133 = extract<15:8>(v15974)
  t1134 = extract<63:56>(v15990)
  t1135 = extract<55:48>(v15990)
  t1136 = extract<47:40>(v15990)
  t1137 = extract<39:32>(v15990)
  t1138 = extract<31:24>(v15990)
  t1139 = extract<23:16>(v15990)
  t1140 = extract<15:8>(v15990)
  t1141 = extract<63:56>(v15948)
  t1142 = extract<55:48>(v15948)
  t1143 = extract<47:40>(v15948)
  t1144 = extract<39:32>(v15948)
  t1145 = extract<31:24>(v15948)
  t1146 = extract<23:16>(v15948)
  t1147 = extract<15:8>(v15948)
  t1148 = extract<63:56>(v16005)
  t1149 = extract<55:48>(v16005)
  t1150 = extract<47:40>(v16005)
  t1151 = extract<39:32>(v16005)
  t1152 = extract<31:24>(v16005)
  t1153 = extract<23:16>(v16005)
  t1154 = extract<15:8>(v16005)
  t1155 = extract<63:56>(v15982)
  t1156 = extract<55:48>(v15982)
  t1157 = extract<47:40>(v15982)
  t1158 = extract<39:32>(v15982)
  t1159 = extract<31:24>(v15982)
  t1160 = extract<23:16>(v15982)
  t1161 = extract<15:8>(v15982)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811ab7bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805feff3: mov rbp, rsp
    rbp = v2770;

    // 0x1805feffd: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1805ff002: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1805ff00a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1805ff012: mov r15, r12
    r15 = v2673;

    // 0x1805ff072: imul rcx, rsi
    rcx = v2895;

    // 0x1805ff076: mov r12, rsi
    r12 = v2851;

    // 0x1805ff093: mov rdi, rdx
    rdi = v2796;

    // 0x1805ff0b2: mov r9, rdx
    r9 = v2996;

    // 0x1805ff0bf: mov rsi, r8
    rsi = v2792;

    // 0x1805ff0c2: xor rsi, rdx
    rsi = t1;

    // 0x1805ff0c5: imul rsi, rdx
    rsi = t2;

    // 0x1805ff0cc: mov r11, rdi
    r11 = v2956;

    // 0x1805ff0d7: mov rax, rsi
    rax = v3011;

    // 0x1805ff0dd: shr rax, cl
    rax = t3;

    // 0x1805ff0e0: mov rdi, rsi
    rdi = v3011;

    // 0x1805ff0e3: shr rdi, 0x20
    rdi = t4;

    // 0x1805ff0e7: mov ecx, eax
    rcx = t5;

    // 0x1805ff0e9: shr rdi, cl
    rdi = t6;

    // 0x1805ff0ec: xor rdi, rsi
    rdi = t7;

    // 0x1805ff0ef: mov r10, rdi
    r10 = v3064;

    // 0x1805ff0fc: mov rdi, r8
    rdi = v2792;

    // 0x1805ff0ff: xor rdi, rsi
    rdi = t8;

    // 0x1805ff102: imul rdi, rsi
    rdi = t9;

    // 0x1805ff106: mov rax, rdi
    rax = v3084;

    // 0x1805ff10c: shr rax, cl
    rax = t10;

    // 0x1805ff10f: imul r10, rdx
    r10 = t11;

    // 0x1805ff113: mov rdx, rdi
    rdx = v3084;

    // 0x1805ff116: shr rdx, 0x20
    rdx = t12;

    // 0x1805ff11a: mov ecx, eax
    rcx = t13;

    // 0x1805ff11c: shr rdx, cl
    rdx = t14;

    // 0x1805ff11f: xor rdx, rdi
    rdx = t15;

    // 0x1805ff122: imul rdx, rsi
    rdx = t16;

    // 0x1805ff126: xor rdx, r10
    rdx = t17;

    // 0x1805ff129: mov rbx, r10
    rbx = v3099;

    // 0x1805ff136: mov rdi, r8
    rdi = v2792;

    // 0x1805ff139: mov r10, r8
    r10 = v2792;

    // 0x1805ff140: xor rdi, rsi
    rdi = t18;

    // 0x1805ff143: imul rdi, rsi
    rdi = t19;

    // 0x1805ff147: mov rax, rdi
    rax = v3166;

    // 0x1805ff154: shr rax, cl
    rax = t20;

    // 0x1805ff161: xor r8, rdx
    r8 = t21;

    // 0x1805ff164: mov rdx, rdi
    rdx = v3166;

    // 0x1805ff167: shr rdx, 0x20
    rdx = t22;

    // 0x1805ff16b: mov ecx, eax
    rcx = t23;

    // 0x1805ff16d: shr rdx, cl
    rdx = t24;

    // 0x1805ff170: xor rdx, rdi
    rdx = t25;

    // 0x1805ff173: imul rdx, rsi
    rdx = t26;

    // 0x1805ff177: xor rdx, rbx
    rdx = t27;

    // 0x1805ff18b: xor rax, rdx
    rax = t28;

    // 0x1805ff190: or rax, r8
    rax = t29;

    // 0x1805ff193: sete dl
    rdx = t30;

    // 0x1805ff1a0: mov rdi, r10
    rdi = v3146;

    // 0x1805ff1a3: xor rdi, rsi
    rdi = t31;

    // 0x1805ff1a6: imul rdi, rsi
    rdi = t32;

    // 0x1805ff1aa: mov rax, rdi
    rax = v3278;

    // 0x1805ff1b0: shr rax, cl
    rax = t33;

    // 0x1805ff1b3: mov r8, rdi
    r8 = v3278;

    // 0x1805ff1b6: shr r8, 0x20
    r8 = t34;

    // 0x1805ff1ba: mov ecx, eax
    rcx = t35;

    // 0x1805ff1bc: shr r8, cl
    r8 = t36;

    // 0x1805ff1bf: xor r8, rdi
    r8 = t37;

    // 0x1805ff1c2: imul r8, rsi
    r8 = t38;

    // 0x1805ff1c6: xor r8, rbx
    r8 = t39;

    // 0x1805ff1d8: sete cl
    rcx = t40;

    // 0x1805ff1db: mov r14, rcx
    r14 = v3347;

    // 0x1805ff1de: mov rax, qword ptr [r15 + 0x170]
    rax = v2411;

    // 0x1805ff1ef: mov rdi, rax
    rdi = v3351;

    // 0x1805ff1f2: mov r13, rax
    r13 = v3351;

    // 0x1805ff1f5: xor rdi, rsi
    rdi = v3353;

    // 0x1805ff207: mov rax, rdi
    rax = v3366;

    // 0x1805ff210: mov r8, rdi
    r8 = v3366;

    // 0x1805ff226: mov rbx, r13
    rbx = v3357;

    // 0x1805ff229: xor rbx, r10
    rbx = v3416;

    // 0x1805ff230: mov rax, rbx
    rax = v3427;

    // 0x1805ff239: and r14d, edx
    r14 = t41;

    // 0x1805ff243: mov rdx, rbx
    rdx = v3427;

    // 0x1805ff26a: mov r10, rdx
    r10 = v3497;

    // 0x1805ff28c: mov rsi, r13
    rsi = v3357;

    // 0x1805ff28f: xor rsi, rdx
    rsi = v3548;

    // 0x1805ff296: mov rax, rsi
    rax = v3559;

    // 0x1805ff2a6: mov rdi, rsi
    rdi = v3559;

    // 0x1805ff2b2: xor rdi, rsi
    rdi = v3559;

    // 0x1805ff2e6: mov rsi, r13
    rsi = v3357;

    // 0x1805ff2e9: xor rsi, rdx
    rsi = v3655;

    // 0x1805ff2f0: mov rax, rsi
    rax = v3666;

    // 0x1805ff2f9: mov rdi, rsi
    rdi = v3666;

    // 0x1805ff333: mov rsi, r13
    rsi = v3357;

    // 0x1805ff336: xor rsi, rdx
    rsi = v3751;

    // 0x1805ff348: mov rax, rsi
    rax = v3762;

    // 0x1805ff351: mov r8, rsi
    r8 = v3762;

    // 0x1805ff367: mov rdi, r13
    rdi = v3357;

    // 0x1805ff36a: xor rdi, r10
    rdi = v3812;

    // 0x1805ff371: mov rax, rdi
    rax = v3823;

    // 0x1805ff37a: mov rbx, rdi
    rbx = v3823;

    // 0x1805ff397: mov rdi, r11
    rdi = v3017;

    // 0x1805ff3cb: mov rsi, r13
    rsi = v3357;

    // 0x1805ff3ce: xor rsi, rdx
    rsi = v3937;

    // 0x1805ff3d5: mov rax, rsi
    rax = v3948;

    // 0x1805ff3e2: mov r8, rsi
    r8 = v3948;

    // 0x1805ff3ee: xor r8, rsi
    r8 = v3948;

    // 0x1805ff41b: mov rsi, r13
    rsi = v3357;

    // 0x1805ff41e: xor rsi, rdx
    rsi = v4030;

    // 0x1805ff425: mov rax, rsi
    rax = v4041;

    // 0x1805ff42e: mov r8, rsi
    r8 = v4041;

    // 0x1805ff43a: xor r8, rsi
    r8 = v4041;

    // 0x1805ff469: mov r8, r13
    r8 = v3357;

    // 0x1805ff46c: xor r8, rsi
    r8 = v4122;

    // 0x1805ff47e: mov rax, r8
    rax = v4133;

    // 0x1805ff487: mov rdx, r8
    rdx = v4133;

    // 0x1805ff49d: mov r14, r13
    r14 = v3357;

    // 0x1805ff4a0: xor r14, rbx
    r14 = v4183;

    // 0x1805ff4a7: mov rax, r14
    rax = v4194;

    // 0x1805ff4b7: mov rsi, r14
    rsi = v4194;

    // 0x1805ff4cd: mov rbx, rsi
    rbx = v4245;

    // 0x1805ff4fc: mov rsi, r13
    rsi = v3357;

    // 0x1805ff4ff: xor rsi, rdx
    rsi = v4286;

    // 0x1805ff506: mov rax, rsi
    rax = v4308;

    // 0x1805ff513: mov r8, rsi
    r8 = v4308;

    // 0x1805ff54c: mov rsi, r13
    rsi = v3357;

    // 0x1805ff54f: xor rsi, rdx
    rsi = v4390;

    // 0x1805ff556: mov rax, rsi
    rax = v4401;

    // 0x1805ff55f: mov r8, rsi
    r8 = v4401;

    // 0x1805ff587: mov rsi, rcx
    rsi = v4469;

    // 0x1805ff59b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2966;

    // 0x1805ff5b2: mov r11, qword ptr [rbp - 0x58]
    r11 = v3017;

    // 0x1805ff5db: or rsi, qword ptr [rbp - 0x60]
    rsi = v3503;

    // 0x1805ff5ec: imul rbx, rsi
    rbx = v4616;

    // 0x1805ff5fa: mov rax, rsi
    rax = v4609;

    // 0x1805ff5fd: mul rcx
    rax = v4622;

    // 0x1805ff600: mov r14, rax
    r14 = v4626;

    // 0x1805ff603: mov rcx, rdx
    rcx = v4627;

    // 0x1805ff606: add rcx, rbx
    rcx = v4618;

    // 0x1805ff62a: or rax, r8
    rax = v4570;

    // 0x1805ff637: imul r8, rax
    r8 = v4699;

    // 0x1805ff645: mul rdx
    rax = v4705;

    // 0x1805ff648: mov r13, rax
    r13 = v4707;

    // 0x1805ff64b: mov r15, rdx
    r15 = v4708;

    // 0x1805ff64e: add r15, r8
    r15 = v4701;

    // 0x1805ff65b: imul r12, rsi
    r12 = v4724;

    // 0x1805ff669: mov rax, rsi
    rax = v4609;

    // 0x1805ff66c: mul rdx
    rax = v4730;

    // 0x1805ff66f: mov rbx, rax
    rbx = v4734;

    // 0x1805ff672: mov r8, rdx
    r8 = v4735;

    // 0x1805ff675: add r8, r12
    r8 = v4726;

    // 0x1805ff682: imul r12, rsi
    r12 = v4751;

    // 0x1805ff690: mov rax, rsi
    rax = v4609;

    // 0x1805ff693: mul rdx
    rax = v4757;

    // 0x1805ff696: add rdx, r12
    rdx = v4753;

    // 0x1805ff743: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2673;

    // 0x1805ff74a: imul rax, qword ptr [rdi + 0x80]
    rax = t42;

    // 0x1805ff763: mov rax, qword ptr [rbp - 0xc8]
    rax = v3443;

    // 0x1805ff76a: imul rax, rcx
    rax = t43;

    // 0x1805ff76e: add rax, qword ptr [rdi + 0x50]
    rax = t44;

    // 0x1805ff779: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x1805ff78e: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x1805ff799: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x1805ff7a4: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x1805ff7b2: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x1805ff7c0: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x1805ff7ce: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x1805ff7dc: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x1805ff806: mov rcx, qword ptr [rdi + 0x178]
    rcx = v2057;

    // 0x1805ff83e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2928;

    // 0x1805ff855: mov r10, qword ptr [rbp - 0x70]
    r10 = v2866;

    // 0x1805ff859: mov rdx, r10
    rdx = v5176;

    // 0x1805ff86c: mov r13, qword ptr [rbp - 0x20]
    r13 = v2851;

    // 0x1805ff870: imul rsi, r13
    rsi = v5190;

    // 0x1805ff874: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2794;

    // 0x1805ff89e: mov rdx, r10
    rdx = v5176;

    // 0x1805ff8b1: imul rsi, r13
    rsi = v5254;

    // 0x1805ff8db: mov rdx, r10
    rdx = v5176;

    // 0x1805ff8ee: imul rsi, r13
    rsi = v5314;

    // 0x1805ff918: mov rsi, r10
    rsi = v5176;

    // 0x1805ff92b: imul r8, r13
    r8 = v5374;

    // 0x1805ff96a: mov rdx, r10
    rdx = v5176;

    // 0x1805ff97d: imul r8, r13
    r8 = v5455;

    // 0x1805ff9d1: mov r14d, ecx
    r14 = t45;

    // 0x1805ff9d4: and r14d, ebx
    r14 = t46;

    // 0x1805ff9d7: lea r15d, [rcx + 0x10]
    r15 = t47;

    // 0x1805ff9db: and r15d, ebx
    r15 = t48;

    // 0x1805ff9de: mov r8, rcx
    r8 = v5131;

    // 0x1805ff9e1: shr r8, 0x1f
    r8 = t49;

    // 0x1805ff9e5: mov r12d, r8d
    r12 = t50;

    // 0x1805ff9e8: and r12d, ebx
    r12 = t51;

    // 0x1805ff9ee: adc r8d, 0
    r8 = t52;

    // 0x1805ff9f2: mov r14d, r8d
    r14 = t52;

    // 0x1805ff9f5: and r14d, ebx
    r14 = t53;

    // 0x1805ff9f8: shl r8, 0x1f
    r8 = t54;

    // 0x1805ff9fc: or r8, r15
    r8 = t55;

    // 0x1805ff9ff: shr rcx, 0x3e
    rcx = t56;

    // 0x1805ffa10: mov rax, qword ptr [rbx + rsi]
    rax = v5413;

    // 0x1805ffa1b: adc cl, 0
    rcx = t57;

    // 0x1805ffa28: and rbx, r8
    rbx = t58;

    // 0x1805ffa38: mov rsi, r8
    rsi = v5686;

    // 0x1805ffa3e: add rsi, rbx
    rsi = t59;

    // 0x1805ffa41: movzx ecx, cl
    rcx = t60;

    // 0x1805ffa44: shl rcx, 0x3e
    rcx = t61;

    // 0x1805ffa48: add rsi, rcx
    rsi = t62;

    // 0x1805ffa4b: imul rsi, r13
    rsi = v5723;

    // 0x1805ffa52: sub r8, rsi
    r8 = t63;

    // 0x1805ffa55: add rsi, rdx
    rsi = t64;

    // 0x1805ffa58: mov r12, qword ptr [rbp - 0x18]
    r12 = v2966;

    // 0x1805ffa5c: imul r8, r12
    r8 = v5743;

    // 0x1805ffa6d: sub rcx, rsi
    rcx = t65;

    // 0x1805ffa70: sub rcx, r8
    rcx = t66;

    // 0x1805ffa7d: add rdx, rcx
    rdx = t67;

    // 0x1805ffa80: add rsi, rdi
    rsi = t68;

    // 0x1805ffa83: add rsi, r8
    rsi = t69;

    // 0x1805ffa86: mov r15, qword ptr [rbp - 0x118]
    r15 = v2998;

    // 0x1805ffa8d: imul rdx, r15
    rdx = v5792;

    // 0x1805ffa91: add rsi, rdx
    rsi = t70;

    // 0x1805ffac6: mov bl, byte ptr [rbp - 1]
    rbx = t71;

    // 0x1805ffac9: or bl, r12b
    rbx = t72;

    // 0x1805ffacf: imul rsi, rdx
    rsi = v5864;

    // 0x1805ffad9: mov r10, r11
    r10 = v4531;

    // 0x1805ffb1c: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x1805ffb20: xor r11, r8
    r11 = t73;

    // 0x1805ffb23: imul r11, r8
    r11 = t74;

    // 0x1805ffb27: mov rdx, r11
    rdx = v5969;

    // 0x1805ffb30: shr rdx, cl
    rdx = t75;

    // 0x1805ffb40: imul rbx, r15
    rbx = v5986;

    // 0x1805ffb44: mov rax, r11
    rax = v5969;

    // 0x1805ffb47: shr rax, 0x20
    rax = t76;

    // 0x1805ffb4b: mov ecx, edx
    rcx = t77;

    // 0x1805ffb4d: shr rax, cl
    rax = t78;

    // 0x1805ffb54: xor rax, r11
    rax = t79;

    // 0x1805ffb57: imul rax, r8
    rax = t80;

    // 0x1805ffb5b: xor rax, qword ptr [rbp - 0xa0]
    rax = t81;

    // 0x1805ffb7f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3357;

    // 0x1805ffb86: mov r11, rdi
    r11 = v6077;

    // 0x1805ffb89: xor r11, r8
    r11 = v6075;

    // 0x1805ffb90: mov rdx, r11
    rdx = v6088;

    // 0x1805ffb9c: mov r9, qword ptr [rbp - 0x50]
    r9 = v3734;

    // 0x1805ffba7: mov rsi, r11
    rsi = v6088;

    // 0x1805ffbb0: shr rsi, cl
    rsi = v6125;

    // 0x1805ffbd2: add rcx, rax
    rcx = t82;

    // 0x1805ffbd5: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3443;

    // 0x1805ffbdc: imul rcx, r13
    rcx = t83;

    // 0x1805ffbea: sub rdx, rcx
    rdx = t84;

    // 0x1805ffbed: imul rdx, qword ptr [rbp - 0x60]
    rdx = v6188;

    // 0x1805ffbf2: add rdx, rcx
    rdx = t85;

    // 0x1805ffbf5: mov rcx, rsi
    rcx = v6152;

    // 0x1805ffbf8: sub rcx, rdx
    rcx = t86;

    // 0x1805ffc05: add rsi, rcx
    rsi = t87;

    // 0x1805ffc0c: add rsi, rdx
    rsi = v6200;

    // 0x1805ffc2b: mov r11, rdi
    r11 = v6077;

    // 0x1805ffc2e: mov r14, rdi
    r14 = v6077;

    // 0x1805ffc31: xor r11, r8
    r11 = v6265;

    // 0x1805ffc38: mov rdx, r11
    rdx = v6278;

    // 0x1805ffc3b: mov cl, byte ptr [rbp - 0x78]
    rcx = t88;

    // 0x1805ffc44: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4109;

    // 0x1805ffc4e: mov r9, r11
    r9 = v6278;

    // 0x1805ffc76: sub rdi, rsi
    rdi = t89;

    // 0x1805ffc80: imul rdi, rcx
    rdi = v6353;

    // 0x1805ffc84: mov rcx, r9
    rcx = v6333;

    // 0x1805ffc87: sub rcx, rsi
    rcx = t90;

    // 0x1805ffc8a: sub rcx, rdi
    rcx = t91;

    // 0x1805ffc97: add r8, rcx
    r8 = t92;

    // 0x1805ffca8: mov r10, r15
    r10 = v5816;

    // 0x1805ffcb8: xor r14, r11
    r14 = v6426;

    // 0x1805ffcbf: mov rdx, r14
    rdx = v6435;

    // 0x1805ffcc2: mov cl, byte ptr [rbp - 7]
    rcx = t93;

    // 0x1805ffcd2: mov r10, r14
    r10 = v6435;

    // 0x1805ffcde: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4469;

    // 0x1805ffcfe: lea rcx, [rdi + r8]
    rcx = v6374;

    // 0x1805ffd02: add rcx, rsi
    rcx = t94;

    // 0x1805ffd05: mov rdx, r10
    rdx = v6499;

    // 0x1805ffd08: sub rdx, rsi
    rdx = t95;

    // 0x1805ffd0b: sub rdx, rdi
    rdx = t96;

    // 0x1805ffd0e: sub rdx, r8
    rdx = v6541;

    // 0x1805ffd1b: sub rsi, rcx
    rsi = t97;

    // 0x1805ffd22: imul rsi, r15
    rsi = v6559;

    // 0x1805ffd2a: sub rdx, rsi
    rdx = t98;

    // 0x1805ffd37: add rdi, rdx
    rdi = t99;

    // 0x1805ffd3a: add rcx, qword ptr [rbp - 0x110]
    rcx = t100;

    // 0x1805ffd41: add rcx, rsi
    rcx = t101;

    // 0x1805ffd4e: add rax, rcx
    rax = t102;

    // 0x1805ffd55: add rax, rdi
    rax = v6620;

    // 0x1805ffe01: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6361;

    // 0x1805ffe05: mov r11, rbx
    r11 = v6965;

    // 0x1805ffe0b: mov rdx, r11
    rdx = v6969;

    // 0x1805ffe0e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3503;

    // 0x1805ffe12: or rdx, rdi
    rdx = v6976;

    // 0x1805ffe15: mov r10, qword ptr [rbp - 0x50]
    r10 = v6105;

    // 0x1805ffe19: or rdx, r10
    rdx = v6980;

    // 0x1805ffe20: mov rax, r13
    rax = v6180;

    // 0x1805ffe23: or rax, r9
    rax = v7007;

    // 0x1805ffe26: or rax, rdx
    rax = t103;

    // 0x1805ffe29: or rax, r12
    rax = v7016;

    // 0x1805ffe2c: mov r14, r12
    r14 = v6297;

    // 0x1805ffe2f: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x1805ffe33: mov rdx, r8
    rdx = v7032;

    // 0x1805ffe36: sub rdx, rcx
    rdx = v7034;

    // 0x1805ffe39: imul rdx, rax
    rdx = t104;

    // 0x1805ffe3d: add rdx, rcx
    rdx = v7044;

    // 0x1805ffe44: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4923;

    // 0x1805ffe4b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5001;

    // 0x1805ffe56: mov rax, qword ptr [rbp - 0x120]
    rax = v4902;

    // 0x1805ffe64: add rdx, rcx
    rdx = v7071;

    // 0x1805ffe67: add rdx, qword ptr [rbp - 0x128]
    rdx = v5483;

    // 0x1805ffe7c: mov rax, qword ptr [rbp - 0x140]
    rax = v5014;

    // 0x1805ffe83: imul rdx, rax
    rdx = t105;

    // 0x1805ffe91: imul rsi, rax
    rsi = t106;

    // 0x1805ffe95: mov rax, r8
    rax = v7032;

    // 0x1805ffe98: add rax, rsi
    rax = t107;

    // 0x1805ffe9b: or r10, rdi
    r10 = v6978;

    // 0x1805ffea2: imul rax, r10
    rax = v7136;

    // 0x1805ffea6: add rdx, rax
    rdx = t108;

    // 0x1805ffea9: sub rsi, rax
    rsi = t109;

    // 0x1805ffeb6: mov r10, qword ptr [rbp - 0x58]
    r10 = v3017;

    // 0x1805ffebd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2794;

    // 0x1805ffef1: mov rdi, r8
    rdi = v7232;

    // 0x1805fff02: mov rcx, r10
    rcx = v7184;

    // 0x1805fff11: add rax, rsi
    rax = t110;

    // 0x1805fff22: lea rcx, [rsi + rdi]
    rcx = v7174;

    // 0x1805fff26: add r12, rsi
    r12 = v7174;

    // 0x1805fff29: mov rsi, r14
    rsi = v7030;

    // 0x1805fff33: mov r15, r14
    r15 = v7030;

    // 0x1805fff36: or r15, rbx
    r15 = v6965;

    // 0x1805fff39: imul rax, r15
    rax = v7286;

    // 0x1805fff3d: add rdx, rax
    rdx = t111;

    // 0x1805fff40: sub rcx, rax
    rcx = t112;

    // 0x1805fff43: sub r12, rax
    r12 = t113;

    // 0x1805fff46: mov r14, qword ptr [rbp - 0x18]
    r14 = v6567;

    // 0x1805fff4a: imul rcx, r14
    rcx = v7344;

    // 0x1805fff4e: add rdx, rcx
    rdx = t114;

    // 0x1805fff51: sub r12, rcx
    r12 = t115;

    // 0x1805fff58: add r12, rdx
    r12 = v7366;

    // 0x1805fff5b: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5027;

    // 0x1805fff62: mov rax, qword ptr [rbp - 0x150]
    rax = v5654;

    // 0x1805fff69: sub rbx, rax
    rbx = t116;

    // 0x1805fff6c: mov rdx, r13
    rdx = v6180;

    // 0x1805fff6f: imul rbx, r13
    rbx = t117;

    // 0x1805fff73: add rbx, rax
    rbx = t118;

    // 0x1805fff76: mov cl, byte ptr [rbp - 4]
    rcx = t119;

    // 0x1805fff79: or cl, byte ptr [rbp - 3]
    rcx = t119;

    // 0x1805fff87: or r11, r9
    r11 = v6969;

    // 0x1805fff8d: or rax, rsi
    rax = v7310;

    // 0x1805fff90: or rax, r11
    rax = v7452;

    // 0x1805fff9d: imul rcx, rax
    rcx = v7475;

    // 0x1805fffae: mov r13, rsi
    r13 = v7483;

    // 0x1805fffb1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5079;

    // 0x1805fffb8: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5832;

    // 0x1805fffbf: sub rcx, rsi
    rcx = v7493;

    // 0x1805fffc2: imul rcx, rax
    rcx = v7497;

    // 0x1805fffc6: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4946;

    // 0x1805fffcd: sub rdi, rsi
    rdi = v7509;

    // 0x1805fffd0: imul rdi, rdx
    rdi = t120;

    // 0x1805fffd4: add rdi, rsi
    rdi = v7519;

    // 0x1805fffd7: add rcx, rsi
    rcx = v7505;

    // 0x1805fffe1: mov rax, rsi
    rax = v7495;

    // 0x1805fffe4: sub rax, rbx
    rax = t121;

    // 0x1805fffe7: mov r11, qword ptr [rbp - 0x20]
    r11 = v7144;

    // 0x1805fffeb: imul rax, r11
    rax = v7552;

    // 0x1805fffef: mov r10, qword ptr [rbp - 0x160]
    r10 = v5053;

    // 0x1805ffff6: sub r10, rbx
    r10 = t122;

    // 0x180600003: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5040;

    // 0x18060000a: imul rdx, rcx
    rdx = t123;

    // 0x18060000e: imul r13, rcx
    r13 = v7578;

    // 0x180600016: sub rcx, rbx
    rcx = t124;

    // 0x180600019: sub rdx, rbx
    rdx = t125;

    // 0x18060001c: lea rsi, [rbx + rax]
    rsi = t126;

    // 0x180600020: sub r10, rax
    r10 = t127;

    // 0x180600023: sub rcx, rax
    rcx = t128;

    // 0x180600026: sub rdx, rax
    rdx = t129;

    // 0x180600029: mov rbx, r15
    rbx = v7325;

    // 0x180600030: imul r10, r15
    r10 = v7617;

    // 0x180600034: add rsi, r10
    rsi = t130;

    // 0x180600037: sub rcx, r10
    rcx = t131;

    // 0x18060003a: sub rdx, r10
    rdx = t132;

    // 0x18060003d: imul rcx, r14
    rcx = v7666;

    // 0x180600041: add rsi, rcx
    rsi = t133;

    // 0x180600044: sub rdx, rcx
    rdx = t134;

    // 0x18060004b: add rdx, rsi
    rdx = v7686;

    // 0x180600065: imul r15, qword ptr [rbp - 0x100]
    r15 = t135;

    // 0x18060006d: mov rcx, r15
    rcx = v7726;

    // 0x180600070: sub rcx, rdi
    rcx = t136;

    // 0x180600073: imul rcx, r11
    rcx = v7732;

    // 0x180600077: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3357;

    // 0x18060007e: mov rsi, r8
    rsi = v7744;

    // 0x180600081: sub rsi, rdi
    rsi = t137;

    // 0x180600096: sub rax, rdi
    rax = t138;

    // 0x180600099: sub r11, rdi
    r11 = t139;

    // 0x18060009c: add rdi, rcx
    rdi = t140;

    // 0x18060009f: sub rsi, rcx
    rsi = t141;

    // 0x1806000a2: sub rax, rcx
    rax = t142;

    // 0x1806000a5: sub r11, rcx
    r11 = t143;

    // 0x1806000a8: imul rsi, rbx
    rsi = v7793;

    // 0x1806000ac: add rdi, rsi
    rdi = t144;

    // 0x1806000af: sub rax, rsi
    rax = t145;

    // 0x1806000b2: sub r11, rsi
    r11 = t146;

    // 0x1806000b5: imul rax, r14
    rax = v7829;

    // 0x1806000b9: add rdi, rax
    rdi = t147;

    // 0x1806000bc: sub r11, rax
    r11 = t148;

    // 0x1806000ca: add r11, rdi
    r11 = v7849;

    // 0x1806000cd: mov rax, r8
    rax = v7744;

    // 0x1806000d0: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5066;

    // 0x1806000d7: sub rax, rdi
    rax = t149;

    // 0x1806000da: mov rsi, r9
    rsi = v6481;

    // 0x1806000dd: or rsi, r14
    rsi = v7360;

    // 0x1806000e0: imul rsi, rax
    rsi = v7892;

    // 0x1806000e4: add rsi, rdi
    rsi = t150;

    // 0x180600155: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x18060015c: mov rax, qword ptr [rbp - 0x30]
    rax = v6632;

    // 0x180600163: mov rax, qword ptr [rbp - 0x78]
    rax = v7048;

    // 0x18060016b: mov rax, qword ptr [rbp - 0x68]
    rax = v7101;

    // 0x180600173: mov rax, qword ptr [rbp - 0x70]
    rax = v7077;

    // 0x18060018a: mov rax, qword ptr [rbp - 0x48]
    rax = v7584;

    // 0x18060019c: mov rax, qword ptr [rbp - 0xd0]
    rax = v7531;

    // 0x1806001f3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5092;

    // 0x1806001fa: imul rax, rcx
    rax = t151;

    // 0x1806001fe: sub rax, r8
    rax = v8363;

    // 0x180600201: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3443;

    // 0x180600208: imul rax, r9
    rax = t152;

    // 0x18060020c: add rax, r8
    rax = v8377;

    // 0x18060020f: sub r15, rax
    r15 = t153;

    // 0x180600212: imul r15, qword ptr [rbp - 0x20]
    r15 = v8389;

    // 0x180600217: sub rcx, rax
    rcx = t154;

    // 0x18060021a: sub rcx, r15
    rcx = t155;

    // 0x18060021d: imul rcx, qword ptr [rbp - 0x58]
    rcx = v8409;

    // 0x180600222: mov rdx, rcx
    rdx = v8417;

    // 0x180600237: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7232;

    // 0x18060023b: sub rsi, rax
    rsi = t156;

    // 0x18060023e: sub rcx, rax
    rcx = t157;

    // 0x180600241: add rax, r15
    rax = t158;

    // 0x180600244: sub rsi, r15
    rsi = t159;

    // 0x180600247: sub rcx, r15
    rcx = t160;

    // 0x18060024a: add rax, rdx
    rax = t161;

    // 0x18060024d: sub rsi, rdx
    rsi = t162;

    // 0x180600250: sub rcx, rdx
    rcx = t163;

    // 0x180600253: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6567;

    // 0x180600257: imul rsi, rbx
    rsi = v8479;

    // 0x18060025b: add rax, rsi
    rax = t164;

    // 0x18060025e: sub rcx, rsi
    rcx = t165;

    // 0x18060026b: add rdx, rcx
    rdx = t166;

    // 0x18060026e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6481;

    // 0x180600279: add rdx, rax
    rdx = v8501;

    // 0x180600283: mov rax, qword ptr [rbp - 0xf0]
    rax = v4860;

    // 0x18060028a: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5105;

    // 0x180600294: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4881;

    // 0x18060029f: add rdx, rcx
    rdx = v8563;

    // 0x1806002a2: add rdx, qword ptr [rbp - 0x180]
    rdx = v5498;

    // 0x1806002b7: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4839;

    // 0x1806002be: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v5118;

    // 0x1806002c9: mov rax, qword ptr [rbp - 0xf8]
    rax = v4818;

    // 0x1806002d3: add rdx, rcx
    rdx = v8609;

    // 0x1806002d6: add rdx, qword ptr [rbp - 0x188]
    rdx = v5513;

    // 0x1806002f9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3357;

    // 0x180600304: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7030;

    // 0x18060030b: mov r8, qword ptr [rbp - 0x80]
    r8 = v6989;

    // 0x18060030f: or r8, rdi
    r8 = v8670;

    // 0x180600324: add rdx, rcx
    rdx = v8664;

    // 0x180600339: add r8, rcx
    r8 = v8699;

    // 0x180600340: add r8, rdx
    r8 = v8689;

    // 0x18060034a: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4797;

    // 0x180600351: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v5133;

    // 0x18060035c: mov rax, qword ptr [rbp - 0x108]
    rax = v4776;

    // 0x180600366: add rdx, rcx
    rdx = v8742;

    // 0x180600369: add rdx, qword ptr [rbp - 0x190]
    rdx = v5528;

    // 0x18060037e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6039;

    // 0x180600385: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6152;

    // 0x18060038c: sub rdx, rcx
    rdx = t167;

    // 0x180600399: add rax, rdx
    rax = t168;

    // 0x18060039c: mov r8, qword ptr [rbp - 0x50]
    r8 = v6105;

    // 0x1806003a4: add rax, rcx
    rax = v8791;

    // 0x1806003a7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6333;

    // 0x1806003ae: sub rdx, rax
    rdx = t169;

    // 0x1806003bb: add rcx, rdx
    rcx = t170;

    // 0x1806003c2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6499;

    // 0x1806003c9: sub rdx, rax
    rdx = t171;

    // 0x1806003cc: sub rdx, rcx
    rdx = v8853;

    // 0x1806003cf: mov rsi, rdx
    rsi = v8861;

    // 0x1806003dc: add rdx, rsi
    rdx = t172;

    // 0x1806003df: add rax, qword ptr [rbp - 0x110]
    rax = t173;

    // 0x1806003e6: add rax, rcx
    rax = v8881;

    // 0x1806003f3: add rcx, rax
    rcx = t174;

    // 0x1806003fa: add rcx, rdx
    rcx = v8899;

    // 0x18060040e: imul rcx, r9
    rcx = t175;

    // 0x18060041c: add rax, rcx
    rax = t176;

    // 0x18060041f: imul rax, qword ptr [rbp - 0x60]
    rax = v8938;

    // 0x180600424: sub rcx, rax
    rcx = t177;

    // 0x180600431: add rdx, rcx
    rdx = t178;

    // 0x180600438: sub rcx, rdx
    rcx = v8950;

    // 0x180600445: add rsi, rcx
    rsi = t179;

    // 0x180600448: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8982;

    // 0x18060044d: sub rcx, rsi
    rcx = t180;

    // 0x18060045a: add r8, rcx
    r8 = t181;

    // 0x180600461: sub rcx, r8
    rcx = v8994;

    // 0x180600464: mov r9, r8
    r9 = v9012;

    // 0x180600471: add rdi, rcx
    rdi = t182;

    // 0x180600474: imul rdi, rbx
    rdi = v9028;

    // 0x180600478: sub rcx, rdi
    rcx = t183;

    // 0x180600485: add r8, rcx
    r8 = t184;

    // 0x18060048c: add rax, qword ptr [rbp - 0x1c8]
    rax = t185;

    // 0x180600493: add rax, rdx
    rax = v9062;

    // 0x180600496: add rax, rsi
    rax = t186;

    // 0x180600499: add rax, r9
    rax = v9078;

    // 0x18060049c: add rax, rdi
    rax = t187;

    // 0x18060049f: add rax, r8
    rax = v9094;

    // 0x1806004ac: add rcx, rax
    rcx = t188;

    // 0x1806004af: add rcx, qword ptr [rbp - 0x30]
    rcx = t189;

    // 0x1806004b3: mov r12, r10
    r12 = v8117;

    // 0x1806004bd: pop rbp
    rbp = v2057;

    // 0x180402f7c: mov rsp, r12
    rsp = v9128;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8132;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7386;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7706;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7880;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8204;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7913;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8228;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8533;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8719;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v9184;

    // 0x1800117f0: mov rbx, r8
    rbx = v9162;

    // 0x1800117f3: mov rdi, rcx
    rdi = v9170;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v5832;

    // 0x18001181c: mov r15, rax
    r15 = v9320;

    // 0x180011823: mov r8, r15
    r8 = v9330;

    // 0x18001182a: mov rcx, r15
    rcx = v9330;

    // 0x180011848: xor r8, r15
    r8 = v9352;

    // 0x18001184f: xor r8, rax
    r8 = v9370;

    // 0x180011852: shl rbx, 0x34
    rbx = t190;

    // 0x180011856: or rbx, rdx
    rbx = t191;

    // 0x180011871: xor r11, rdx
    r11 = v9401;

    // 0x180011881: xor rcx, r10
    rcx = v9322;

    // 0x18001188f: mov r8, rsi
    r8 = v9314;

    // 0x180011895: shl r8, cl
    r8 = t192;

    // 0x180011898: mov rcx, rbx
    rcx = v9388;

    // 0x18001189b: mov rdx, rdi
    rdx = v9318;

    // 0x180291f30: mov rax, rcx
    rax = v9474;

    // 0x180011976: pop rbx
    rbx = v9190;

    // 0x180011977: pop rdi
    rdi = v9156;

    // 0x180011978: pop rsi
    rsi = v9198;

    // 0x180011979: pop r12
    r12 = v9192;

    // 0x18001197b: pop r14
    r14 = v9182;

    // 0x18001197d: pop r15
    r15 = v9178;

    // 0x180390143: pop rax
    rax = v9490;

    // 0x18039025e: pop rbx
    rbx = v9531;

    // 0x18039025f: pop rax
    rax = v9614;

    // 0x1803901b4: pop rax
    rax = v9741;

    // 0x181668825: mov rax, qword ptr [r12]
    rax = v10168;

    // 0x180c28583: mov rbp, rsp
    rbp = v10282;

    // 0x180c2858d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v9889;

    // 0x180c28595: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v10243;

    // 0x180c285bf: mov rcx, rdx
    rcx = v10319;

    // 0x180c285fc: mov r8, rdx
    r8 = v10412;

    // 0x180c28632: mov rcx, rdx
    rcx = v10474;

    // 0x180c28635: or rcx, r8
    rcx = v10487;

    // 0x180c2863c: imul rax, rcx
    rax = v10361;

    // 0x180c28659: mov rax, qword ptr [r12 + 0xb8]
    rax = v9543;

    // 0x180c28672: mov r9, rax
    r9 = v10555;

    // 0x180c28675: mov r14, rax
    r14 = v10555;

    // 0x180c28678: xor r9, rdi
    r9 = t193;

    // 0x180c2867b: imul r9, rdi
    r9 = t194;

    // 0x180c2868a: mov rax, r9
    rax = v10583;

    // 0x180c2868f: shr rax, cl
    rax = t195;

    // 0x180c28692: mov rdx, r9
    rdx = v10583;

    // 0x180c28695: shr rdx, 0x20
    rdx = t196;

    // 0x180c28699: mov ecx, eax
    rcx = t197;

    // 0x180c2869b: shr rdx, cl
    rdx = t198;

    // 0x180c2869e: xor rdx, r9
    rdx = t199;

    // 0x180c286ab: mov r10, r14
    r10 = v10574;

    // 0x180c286ae: xor r10, r9
    r10 = t200;

    // 0x180c286b1: imul r10, r9
    r10 = t201;

    // 0x180c286b5: mov rax, r10
    rax = v10652;

    // 0x180c286ba: shr rax, cl
    rax = t202;

    // 0x180c286bd: imul rdx, rdi
    rdx = t203;

    // 0x180c286c1: mov rdi, r10
    rdi = v10652;

    // 0x180c286c4: shr rdi, 0x20
    rdi = t204;

    // 0x180c286c8: mov ecx, eax
    rcx = t205;

    // 0x180c286ca: shr rdi, cl
    rdi = t206;

    // 0x180c286cd: xor rdi, r10
    rdi = t207;

    // 0x180c286d0: imul rdi, r9
    rdi = t208;

    // 0x180c286dc: xor rdx, rdi
    rdx = t209;

    // 0x180c286df: mov r13, rdi
    r13 = v10697;

    // 0x180c286ec: xor rax, rdx
    rax = t210;

    // 0x180c2870b: mov r9, r14
    r9 = v10574;

    // 0x180c2870e: xor r9, rdi
    r9 = t211;

    // 0x180c28711: imul r9, rdi
    r9 = t212;

    // 0x180c28715: mov rax, r9
    rax = v10769;

    // 0x180c2871e: shr rax, cl
    rax = t213;

    // 0x180c28721: mov r10, r9
    r10 = v10769;

    // 0x180c28724: shr r10, 0x20
    r10 = t214;

    // 0x180c28728: mov ecx, eax
    rcx = t215;

    // 0x180c2872a: shr r10, cl
    r10 = t216;

    // 0x180c2872d: xor r10, r9
    r10 = t217;

    // 0x180c28730: imul r10, rdi
    r10 = t218;

    // 0x180c2873b: xor r10, r13
    r10 = t219;

    // 0x180c28748: mov r9, r14
    r9 = v10574;

    // 0x180c2874b: xor r9, rdi
    r9 = t220;

    // 0x180c2874e: imul r9, rdi
    r9 = t221;

    // 0x180c28752: mov rax, r9
    rax = v10847;

    // 0x180c28757: shr rax, cl
    rax = t222;

    // 0x180c28764: xor rcx, r10
    rcx = t223;

    // 0x180c2876b: mov r10, r9
    r10 = v10847;

    // 0x180c2876e: shr r10, 0x20
    r10 = t224;

    // 0x180c28772: mov ecx, eax
    rcx = t225;

    // 0x180c28774: shr r10, cl
    r10 = t226;

    // 0x180c28777: xor r10, r9
    r10 = t227;

    // 0x180c2877a: imul r10, rdi
    r10 = t228;

    // 0x180c2877e: xor r10, r13
    r10 = t229;

    // 0x180c2878d: xor r11, r10
    r11 = t230;

    // 0x180c28790: sete al
    rax = t231;

    // 0x180c2879a: mov rax, qword ptr [r12 + 0xf0]
    rax = v9738;

    // 0x180c287ac: mov r10, rax
    r10 = v10948;

    // 0x180c287af: mov rsi, rax
    rsi = v10948;

    // 0x180c287b2: xor r10, r9
    r10 = t232;

    // 0x180c287b5: imul r10, r9
    r10 = t233;

    // 0x180c287c2: mov rax, r10
    rax = v10963;

    // 0x180c287c7: shr rax, cl
    rax = t234;

    // 0x180c287ca: mov rdx, r10
    rdx = v10963;

    // 0x180c287cd: shr rdx, 0x20
    rdx = t235;

    // 0x180c287d1: mov ecx, eax
    rcx = t236;

    // 0x180c287d3: shr rdx, cl
    rdx = t237;

    // 0x180c287e0: mov r13, rsi
    r13 = v10954;

    // 0x180c287e3: xor r13, r14
    r13 = t238;

    // 0x180c287e6: imul r13, r14
    r13 = t239;

    // 0x180c287ea: mov rax, r13
    rax = v11025;

    // 0x180c287ef: shr rax, cl
    rax = t240;

    // 0x180c287f2: xor rdx, r10
    rdx = t241;

    // 0x180c287f5: mov r10, r13
    r10 = v11025;

    // 0x180c287f8: shr r10, 0x20
    r10 = t242;

    // 0x180c287fc: mov ecx, eax
    rcx = t243;

    // 0x180c287fe: shr r10, cl
    r10 = t244;

    // 0x180c28801: imul rdx, r9
    rdx = t245;

    // 0x180c28805: xor r10, r13
    r10 = t246;

    // 0x180c28808: imul r10, r14
    r10 = t247;

    // 0x180c2880c: xor r10, rdx
    r10 = t248;

    // 0x180c28819: xor rax, r10
    rax = t249;

    // 0x180c28838: mov r10, rsi
    r10 = v10954;

    // 0x180c2883b: xor r10, r9
    r10 = t250;

    // 0x180c2883e: imul r10, r9
    r10 = t251;

    // 0x180c28842: mov rax, r10
    rax = v11134;

    // 0x180c2884a: shr rax, cl
    rax = t252;

    // 0x180c2884d: mov r14, r10
    r14 = v11134;

    // 0x180c28850: shr r14, 0x20
    r14 = t253;

    // 0x180c28854: mov ecx, eax
    rcx = t254;

    // 0x180c28856: shr r14, cl
    r14 = t255;

    // 0x180c28859: xor r14, r10
    r14 = t256;

    // 0x180c2885c: imul r14, r9
    r14 = t257;

    // 0x180c28860: xor r14, rdx
    r14 = t258;

    // 0x180c28876: xor rax, r14
    rax = t259;

    // 0x180c28880: sete cl
    rcx = t260;

    // 0x180c28890: mov r10, rsi
    r10 = v10954;

    // 0x180c28893: xor r10, r9
    r10 = t261;

    // 0x180c28896: imul r10, r9
    r10 = t262;

    // 0x180c2889a: mov rax, r10
    rax = v11248;

    // 0x180c2889f: shr rax, cl
    rax = t263;

    // 0x180c288a2: mov r14, r10
    r14 = v11248;

    // 0x180c288a5: shr r14, 0x20
    r14 = t264;

    // 0x180c288a9: mov ecx, eax
    rcx = t265;

    // 0x180c288ab: shr r14, cl
    r14 = t266;

    // 0x180c288ae: xor r14, r10
    r14 = t267;

    // 0x180c288b1: imul r14, r9
    r14 = t268;

    // 0x180c288b5: xor r14, rdx
    r14 = t269;

    // 0x180c288c5: xor rcx, r14
    rcx = t270;

    // 0x180c288cf: sete r8b
    r8 = t271;

    // 0x180c288da: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9476;

    // 0x180c288ec: mov r14, rsi
    r14 = v11340;

    // 0x180c288ef: xor r14, r9
    r14 = t272;

    // 0x180c288f2: imul r14, r9
    r14 = t273;

    // 0x180c288ff: mov rax, r14
    rax = v11353;

    // 0x180c28904: shr rax, cl
    rax = t274;

    // 0x180c28907: mov r10, r14
    r10 = v11353;

    // 0x180c2890a: shr r10, 0x20
    r10 = t275;

    // 0x180c2890e: mov ecx, eax
    rcx = t276;

    // 0x180c28910: shr r10, cl
    r10 = t277;

    // 0x180c2891d: mov rax, rsi
    rax = v11340;

    // 0x180c28920: xor rax, r13
    rax = t278;

    // 0x180c28923: imul rax, r13
    rax = t279;

    // 0x180c28927: mov rdx, rax
    rdx = v11415;

    // 0x180c2892c: shr rdx, cl
    rdx = t280;

    // 0x180c2892f: xor r10, r14
    r10 = t281;

    // 0x180c28932: mov r14, rax
    r14 = v11415;

    // 0x180c28935: shr r14, 0x20
    r14 = t282;

    // 0x180c28939: mov ecx, edx
    rcx = t283;

    // 0x180c2893b: shr r14, cl
    r14 = t284;

    // 0x180c2893e: imul r10, r9
    r10 = t285;

    // 0x180c28942: xor r14, rax
    r14 = t286;

    // 0x180c28945: imul r14, r13
    r14 = t287;

    // 0x180c28949: xor r10, r14
    r10 = t288;

    // 0x180c28959: sete r13b
    r13 = t289;

    // 0x180c28972: mov r9, rsi
    r9 = v11340;

    // 0x180c28975: xor r9, rdx
    r9 = t290;

    // 0x180c28978: imul r9, rdx
    r9 = t291;

    // 0x180c2897c: mov rax, r9
    rax = v11516;

    // 0x180c28984: shr rax, cl
    rax = t292;

    // 0x180c28987: mov r10, r9
    r10 = v11516;

    // 0x180c2898a: shr r10, 0x20
    r10 = t293;

    // 0x180c2898e: mov ecx, eax
    rcx = t294;

    // 0x180c28990: shr r10, cl
    r10 = t295;

    // 0x180c28993: xor r10, r9
    r10 = t296;

    // 0x180c28996: imul r10, rdx
    r10 = t297;

    // 0x180c2899a: xor r10, r14
    r10 = t298;

    // 0x180c289b3: sete dil
    rdi = t299;

    // 0x180c289c7: xor rsi, rdx
    rsi = t300;

    // 0x180c289ca: imul rsi, rdx
    rsi = t301;

    // 0x180c289ce: mov rax, rsi
    rax = v11618;

    // 0x180c289d3: shr rax, cl
    rax = t302;

    // 0x180c289d6: mov r10, rsi
    r10 = v11618;

    // 0x180c289d9: shr r10, 0x20
    r10 = t303;

    // 0x180c289dd: mov ecx, eax
    rcx = t304;

    // 0x180c289df: shr r10, cl
    r10 = t305;

    // 0x180c289e2: xor r10, rsi
    r10 = t306;

    // 0x180c289e5: imul r10, rdx
    r10 = t307;

    // 0x180c289e9: xor r10, r14
    r10 = t308;

    // 0x180c289fb: sete cl
    rcx = t309;

    // 0x180c289fe: mov rsi, rcx
    rsi = v11687;

    // 0x180c28a0e: mov r10, qword ptr [rbp - 0x40]
    r10 = v10557;

    // 0x180c28a18: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10412;

    // 0x180c28a1e: mov eax, r8d
    rax = t310;

    // 0x180c28a21: and al, byte ptr [rbp - 0x70]
    rax = t311;

    // 0x180c28a24: and al, dl
    rax = t312;

    // 0x180c28a2c: mov edx, r13d
    rdx = t313;

    // 0x180c28a2f: and dl, sil
    rdx = t314;

    // 0x180c28a32: and dl, r10b
    rdx = t315;

    // 0x180c28a51: mov r10, qword ptr [rbp - 0xc8]
    r10 = v10474;

    // 0x180c28a5b: or r11, qword ptr [rbp - 0x78]
    r11 = t316;

    // 0x180c28a5f: setne dil
    rdi = t317;

    // 0x180c28a6e: mov cl, byte ptr [rbp - 0x50]
    rcx = t318;

    // 0x180c28a71: or cl, r10b
    rcx = t319;

    // 0x180c28a74: or cl, dil
    rcx = t320;

    // 0x180c28a77: movzx ecx, cl
    rcx = t321;

    // 0x180c28a80: and edx, ecx
    rdx = t322;

    // 0x180c28a84: or eax, edx
    rax = t322;

    // 0x180c28a90: imul rcx, rax
    rcx = t323;

    // 0x180c28a9e: mul rdx
    rax = t324;
    rdx = t325;

    // 0x180c28aa1: add rdx, rcx
    rdx = t326;

    // 0x180c28aae: add rax, rcx
    rax = t327;

    // 0x180c28ab1: mov r8, rax
    r8 = v11927;

    // 0x180c28ac5: adc rax, rdx
    rax = t328;

    // 0x180c28b11: mov rax, qword ptr [r12]
    rax = v10201;

    // 0x180c28b1c: mov rax, qword ptr [r12 + 8]
    rax = v9534;

    // 0x180c28b2d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v9467;

    // 0x180c28b39: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9725;

    // 0x180c28b45: mov rcx, qword ptr [r12 + 0x78]
    rcx = v9474;

    // 0x180c28b51: mov r11, qword ptr [r12 + 0xa0]
    r11 = v9546;

    // 0x180c28b5d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v9506;

    // 0x180c28b6c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9540;

    // 0x180c28b74: mov r14, qword ptr [r12 + 0x120]
    r14 = v9537;

    // 0x180c28b83: mov rdx, qword ptr [r12 + 0x138]
    rdx = v9202;

    // 0x180c28ba9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v9902;

    // 0x180c28bb8: mov rsi, qword ptr [r12 + 0x178]
    rsi = v9212;

    // 0x180c28bf1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10519;

    // 0x180c28c14: mov r9, rsi
    r9 = v12179;

    // 0x180c28c38: or r9, r8
    r9 = v12209;

    // 0x180c28c3b: mov rdi, rsi
    rdi = v12179;

    // 0x180c28c5d: or r8, rdi
    r8 = v12311;

    // 0x180c28c67: mov rdi, r10
    rdi = v12334;

    // 0x180c28c6d: imul rdi, qword ptr [rbp - 0x20]
    rdi = v12338;

    // 0x180c28cb5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10319;

    // 0x180c28cbc: sub rsi, r9
    rsi = v12424;

    // 0x180c28ccc: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10304;

    // 0x180c28cd6: add rdi, r9
    rdi = v12452;

    // 0x180c28cde: add rdi, r8
    rdi = v12460;

    // 0x180c28d29: mov r12, qword ptr [rbp - 0x40]
    r12 = v10557;

    // 0x180c28d56: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10574;

    // 0x180c28f16: mov rdi, r15
    rdi = v10306;

    // 0x180c28f2d: mov rax, r13
    rax = v12482;

    // 0x180c28f30: xor r13, r15
    r13 = v13112;

    // 0x180c28f3f: mov r8, r13
    r8 = v13123;

    // 0x180c28f58: mov rsi, r13
    rsi = v13123;

    // 0x180c28f7f: mov r9, rax
    r9 = v13114;

    // 0x180c28f82: xor r9, rbx
    r9 = v13211;

    // 0x180c28f89: mov r8, r9
    r8 = v13222;

    // 0x180c28fa2: mov r10, r9
    r10 = v13222;

    // 0x180c28fb9: mov r8, rax
    r8 = v13114;

    // 0x180c28fbc: mov r14, rax
    r14 = v13114;

    // 0x180c28fbf: xor r8, r11
    r8 = v13276;

    // 0x180c28fc6: mov rax, r8
    rax = v13289;

    // 0x180c28fd5: mov r13, r8
    r13 = v13289;

    // 0x180c28ff9: mov r9, r14
    r9 = v13280;

    // 0x180c29003: xor r9, rax
    r9 = v13362;

    // 0x180c2900a: mov r8, r9
    r8 = v13384;

    // 0x180c29019: mov r10, r9
    r10 = v13384;

    // 0x180c2904a: mov r8, r12
    r8 = v12549;

    // 0x180c2904d: mov r13, qword ptr [rbp - 0xd8]
    r13 = v12797;

    // 0x180c29058: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12835;

    // 0x180c29060: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v12873;

    // 0x180c2906b: mov r15, qword ptr [rbp - 0xf0]
    r15 = v12911;

    // 0x180c29076: mov r12, qword ptr [rbp - 0xe8]
    r12 = v12949;

    // 0x180c29081: mov r9, qword ptr [rbp - 0x20]
    r9 = v12987;

    // 0x180c2908d: mov r9, qword ptr [rbp - 0x18]
    r9 = v13025;

    // 0x180c29099: mov r9, qword ptr [rbp - 0x10]
    r9 = v13063;

    // 0x180c290a5: mov r9, qword ptr [rbp - 0x38]
    r9 = v13157;

    // 0x180c290b1: mov r9, qword ptr [rbp - 0x30]
    r9 = v13239;

    // 0x180c290bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v13340;

    // 0x180c290e9: xor r14, rax
    r14 = v13627;

    // 0x180c290f0: mov r8, r14
    r8 = v13636;

    // 0x180c290f8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12134;

    // 0x180c29108: mov rdx, r14
    rdx = v13636;

    // 0x180c29112: shr rdx, cl
    rdx = v13668;

    // 0x180c2913f: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10306;

    // 0x180c29149: mov r9, qword ptr [rbp - 0x80]
    r9 = v10444;

    // 0x180c2915e: sub r13, r10
    r13 = v13762;

    // 0x180c29165: mov rax, qword ptr [rbp - 0x78]
    rax = v10864;

    // 0x180c29169: or rax, qword ptr [rbp - 0x170]
    rax = t329;

    // 0x180c29170: mov r14, qword ptr [rbp - 0x138]
    r14 = v10954;

    // 0x180c2918a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13498;

    // 0x180c29193: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13515;

    // 0x180c2919c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13532;

    // 0x180c291a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13549;

    // 0x180c291ae: sete al
    rax = t330;

    // 0x180c291bb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10574;

    // 0x180c291c2: xor rdi, rsi
    rdi = t331;

    // 0x180c291c5: imul rdi, rsi
    rdi = t332;

    // 0x180c291c9: mov rdx, rdi
    rdx = v13952;

    // 0x180c291cf: shr rdx, cl
    rdx = t333;

    // 0x180c291d2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13566;

    // 0x180c291de: mov rax, r9
    rax = v13988;

    // 0x180c291e1: mov r9, rdi
    r9 = v13952;

    // 0x180c291e4: shr r9, 0x20
    r9 = t334;

    // 0x180c291e8: mov ecx, edx
    rcx = t335;

    // 0x180c291ea: shr r9, cl
    r9 = t336;

    // 0x180c291f0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10935;

    // 0x180c29200: xor r9, rdi
    r9 = t337;

    // 0x180c29203: imul r9, rsi
    r9 = t338;

    // 0x180c29207: xor r9, qword ptr [rbp - 0x168]
    r9 = t339;

    // 0x180c2920e: add r13, r10
    r13 = v13734;

    // 0x180c29211: sub r9, r13
    r9 = v14049;

    // 0x180c2921e: add rax, r9
    rax = t340;

    // 0x180c29225: add rax, r13
    rax = v14056;

    // 0x180c29228: mov ecx, dword ptr [rbp - 0x54]
    rcx = t341;

    // 0x180c2922b: and cl, byte ptr [rbp - 0x70]
    rcx = t342;

    // 0x180c2922e: mov r15, r8
    r15 = v13738;

    // 0x180c29234: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10412;

    // 0x180c2923a: and cl, dl
    rcx = t343;

    // 0x180c29249: mov r9, r14
    r9 = v13785;

    // 0x180c2924c: xor r9, rdi
    r9 = t344;

    // 0x180c2924f: imul r9, rdi
    r9 = t345;

    // 0x180c29253: mov rdx, r9
    rdx = v14137;

    // 0x180c29256: mov cl, byte ptr [rbp - 3]
    rcx = t346;

    // 0x180c29259: shr rdx, cl
    rdx = t347;

    // 0x180c2925c: mov r8, qword ptr [rbp - 0x98]
    r8 = v11327;

    // 0x180c29266: mov rsi, r9
    rsi = v14137;

    // 0x180c29269: shr rsi, 0x20
    rsi = t348;

    // 0x180c2926d: mov ecx, edx
    rcx = t349;

    // 0x180c2926f: shr rsi, cl
    rsi = t350;

    // 0x180c29272: xor rsi, r9
    rsi = t351;

    // 0x180c29275: imul rsi, rdi
    rsi = t352;

    // 0x180c29279: xor rsi, qword ptr [rbp - 0x158]
    rsi = t353;

    // 0x180c2928e: sub rdi, rax
    rdi = v14209;

    // 0x180c29299: mov rcx, rsi
    rcx = v14191;

    // 0x180c2929c: sub rcx, rax
    rcx = v14225;

    // 0x180c2929f: sub rcx, rdi
    rcx = v14227;

    // 0x180c292ac: add r9, rcx
    r9 = t354;

    // 0x180c292af: mov ecx, dword ptr [rbp - 0xac]
    rcx = t355;

    // 0x180c292b5: and cl, byte ptr [rbp - 1]
    rcx = t356;

    // 0x180c292bb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10557;

    // 0x180c292c1: and cl, dl
    rcx = t357;

    // 0x180c292c3: mov r11d, ecx
    r11 = t358;

    // 0x180c292d0: mov r10, qword ptr [rbp - 0x90]
    r10 = v11340;

    // 0x180c292d7: xor r10, rsi
    r10 = t359;

    // 0x180c292da: imul r10, rsi
    r10 = t360;

    // 0x180c292de: mov rdx, r10
    rdx = v14295;

    // 0x180c292e1: mov cl, byte ptr [rbp - 2]
    rcx = t361;

    // 0x180c292e4: shr rdx, cl
    rdx = t362;

    // 0x180c292eb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11687;

    // 0x180c292f5: mov r13, r10
    r13 = v14295;

    // 0x180c292f8: shr r13, 0x20
    r13 = t363;

    // 0x180c292fc: mov ecx, edx
    rcx = t364;

    // 0x180c292fe: shr r13, cl
    r13 = t365;

    // 0x180c29301: xor r13, r10
    r13 = t366;

    // 0x180c29304: imul r13, rsi
    r13 = t367;

    // 0x180c29308: xor r13, qword ptr [rbp - 0x148]
    r13 = t368;

    // 0x180c2931e: add rcx, rax
    rcx = v14086;

    // 0x180c29321: sub r13, rax
    r13 = v14351;

    // 0x180c29324: sub r13, rdi
    r13 = v14383;

    // 0x180c29327: sub r13, r9
    r13 = v14391;

    // 0x180c29334: sub rax, rcx
    rax = v14407;

    // 0x180c2933e: mov rsi, rdx
    rsi = v14417;

    // 0x180c29341: sub r13, rax
    r13 = v14399;

    // 0x180c2934e: add rdx, r13
    rdx = t369;

    // 0x180c29351: add rcx, qword ptr [rbp - 0xd0]
    rcx = v11985;

    // 0x180c29358: add rcx, rax
    rcx = v14443;

    // 0x180c2936c: mov r10, r14
    r10 = v14314;

    // 0x180c2936f: add rax, rdx
    rax = v14461;

    // 0x180c29376: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11950;

    // 0x180c2937d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12000;

    // 0x180c29388: mov rax, qword ptr [rbp - 0x110]
    rax = v11927;

    // 0x180c29396: add rdx, rcx
    rdx = v14498;

    // 0x180c29399: add rdx, qword ptr [rbp - 0x118]
    rdx = v12181;

    // 0x180c293b1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10304;

    // 0x180c293b8: mov rcx, qword ptr [rbp - 0x140]
    rcx = v12039;

    // 0x180c293bf: sub rcx, r14
    rcx = t370;

    // 0x180c293c2: sub rcx, rax
    rcx = t371;

    // 0x180c293c5: mov rdx, rcx
    rdx = v14568;

    // 0x180c293d2: add rcx, rdx
    rcx = t372;

    // 0x180c293e5: mov rdi, rdx
    rdi = v14598;

    // 0x180c293e8: or r12, r8
    r12 = v14154;

    // 0x180c293eb: mov rdx, r12
    rdx = v14608;

    // 0x180c293ee: mov r11, r12
    r11 = v14608;

    // 0x180c293f5: or rdx, rsi
    rdx = v14423;

    // 0x180c293f8: mov rbx, rsi
    rbx = v14423;

    // 0x180c293ff: mov r13, rdx
    r13 = v14630;

    // 0x180c29402: mov rsi, rdx
    rsi = v14630;

    // 0x180c29405: or r13, qword ptr [rbp - 0x68]
    r13 = v13744;

    // 0x180c29409: or r13, r10
    r13 = v14473;

    // 0x180c2940c: mov r12, qword ptr [rbp - 0x88]
    r12 = v14020;

    // 0x180c29413: or r13, r12
    r13 = v14668;

    // 0x180c29416: or r13, qword ptr [rbp - 0x60]
    r13 = v13716;

    // 0x180c2941e: add rdi, rcx
    rdi = v14606;

    // 0x180c29425: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10474;

    // 0x180c2942c: mov rax, qword ptr [rbp - 0x198]
    rax = v11785;

    // 0x180c29435: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t321;

    // 0x180c2943b: and cl, al
    rcx = t373;

    // 0x180c2943d: or rsi, r10
    rsi = v14473;

    // 0x180c29444: movzx eax, cl
    rax = t374;

    // 0x180c29447: or rax, rsi
    rax = v14747;

    // 0x180c29454: imul rcx, rax
    rcx = t375;

    // 0x180c29462: add r8, rcx
    r8 = t376;

    // 0x180c2946f: mov rax, r15
    rax = v14104;

    // 0x180c29492: mov rax, qword ptr [rbp - 0x120]
    rax = v12080;

    // 0x180c29499: and r15, rax
    r15 = t377;

    // 0x180c2949c: imul r8, rax
    r8 = t378;

    // 0x180c294a0: shr rax, cl
    rax = t379;

    // 0x180c294a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11340;

    // 0x180c294aa: sub rcx, rax
    rcx = t380;

    // 0x180c294b1: add rcx, rax
    rcx = v14845;

    // 0x180c294bb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12052;

    // 0x180c294bf: mov rdi, qword ptr [rbp - 0x160]
    rdi = v12179;

    // 0x180c294c6: sub rcx, rdi
    rcx = v14885;

    // 0x180c294c9: mov rax, rdx
    rax = v14707;

    // 0x180c294cc: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v11798;

    // 0x180c294d3: or rax, rsi
    rax = v14897;

    // 0x180c294d6: or rax, rbx
    rax = v14901;

    // 0x180c294e0: or rax, r10
    rax = v14908;

    // 0x180c294e3: or rax, r11
    rax = v14926;

    // 0x180c294e6: or rax, r12
    rax = v14933;

    // 0x180c294e9: imul rcx, rax
    rcx = v14889;

    // 0x180c294ed: add rcx, rdi
    rcx = v14947;

    // 0x180c294f4: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v10574;

    // 0x180c294fb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13280;

    // 0x180c29502: sub rbx, rcx
    rbx = v14970;

    // 0x180c29505: imul rbx, rax
    rbx = v14974;

    // 0x180c29509: mov r11, qword ptr [rbp - 0x178]
    r11 = v12013;

    // 0x180c29510: sub r11, rcx
    r11 = v14986;

    // 0x180c29517: add r11, rcx
    r11 = v14972;

    // 0x180c2951a: add rbx, rcx
    rbx = v14982;

    // 0x180c29546: mov rax, qword ptr [rbp - 0x150]
    rax = v12501;

    // 0x180c2954d: or rax, rsi
    rax = v15038;

    // 0x180c29550: or rax, r10
    rax = v15040;

    // 0x180c29553: imul rax, rcx
    rax = v15030;

    // 0x180c29557: mov rcx, rax
    rcx = v15054;

    // 0x180c2956a: mov r10, qword ptr [rbp - 0x180]
    r10 = v12065;

    // 0x180c29571: sub r10, r15
    r10 = t381;

    // 0x180c29578: add r10, r15
    r10 = v14834;

    // 0x180c29585: mov r9, qword ptr [rbp - 0x190]
    r9 = v12108;

    // 0x180c2958f: mov r15, qword ptr [rbp - 0x188]
    r15 = v12147;

    // 0x180c29596: or rcx, r15
    rcx = v15111;

    // 0x180c2959c: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v12095;

    // 0x180c295a3: mov r13, rdi
    r13 = v15128;

    // 0x180c295a9: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v11309;

    // 0x180c295b0: or r14, qword ptr [rbp - 0x1d8]
    r14 = t382;

    // 0x180c295bf: or r14, qword ptr [rbp - 0x1d0]
    r14 = t383;

    // 0x180c295c6: mov r14, qword ptr [rbp - 0x28]
    r14 = v14475;

    // 0x180c295ca: mov r12, qword ptr [rbp - 0x100]
    r12 = v10164;

    // 0x180c295d5: mov r14, qword ptr [rbp - 0x80]
    r14 = v14528;

    // 0x180c295de: mov r14, qword ptr [rbp - 0x10]
    r14 = v14504;

    // 0x180c295ec: mov r11, qword ptr [rbp - 0x78]
    r11 = v14688;

    // 0x180c295f5: mov r11, qword ptr [rbp - 0x90]
    r11 = v14866;

    // 0x180c29604: mov r11, qword ptr [rbp - 0x50]
    r11 = v14951;

    // 0x180c29630: setne al
    rax = t384;

    // 0x180c29633: or dl, al
    rdx = t385;

    // 0x180c29635: movzx eax, dl
    rax = t386;

    // 0x180c29638: and eax, esi
    rax = t387;

    // 0x180c2963a: or eax, dword ptr [rbp - 0xb4]
    rax = t387;

    // 0x180c29640: imul r13, rax
    r13 = t388;

    // 0x180c29644: mul r9
    rax = t389;
    rdx = t390;

    // 0x180c29647: or rdx, r13
    rdx = t391;

    // 0x180c2964a: add rax, rcx
    rax = t392;

    // 0x180c2964d: adc rdx, rdi
    rdx = t393;

    // 0x180c2966a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v12121;

    // 0x180c29671: imul rax, rcx
    rax = t394;

    // 0x180c29675: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14776;

    // 0x180c29679: sub rcx, rsi
    rcx = t395;

    // 0x180c29686: add rcx, rdi
    rcx = t396;

    // 0x180c29693: mov r14, qword ptr [rbp - 0x60]
    r14 = v13716;

    // 0x180c296ad: sub rax, r14
    rax = v15386;

    // 0x180c296b0: sub rax, rsi
    rax = t397;

    // 0x180c296b3: add rax, rdi
    rax = t398;

    // 0x180c296c0: add rdi, r13
    rdi = v15452;

    // 0x180c296c3: mov r9, qword ptr [rbp - 0x68]
    r9 = v13744;

    // 0x180c296cb: sub r13, rdi
    r13 = v15420;

    // 0x180c296d8: add r8, r13
    r8 = v15476;

    // 0x180c296db: mov rsi, qword ptr [rbp - 0x88]
    rsi = v14020;

    // 0x180c296e6: or rsi, r9
    rsi = v15462;

    // 0x180c296ed: sub rcx, r14
    rcx = v15402;

    // 0x180c296f0: sub rcx, rax
    rcx = v15503;

    // 0x180c296f8: add r14, qword ptr [rbp - 0x38]
    r14 = v14813;

    // 0x180c296fc: add r14, rax
    r14 = v15523;

    // 0x180c296ff: add r14, rcx
    r14 = v15531;

    // 0x180c29714: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13583;

    // 0x180c2971f: add rax, rcx
    rax = v15560;

    // 0x180c2972c: add rcx, qword ptr [rbp - 0x1b8]
    rcx = v15582;

    // 0x180c29733: mov rsi, rax
    rsi = v15574;

    // 0x180c29739: mov r9, rsi
    r9 = v15594;

    // 0x180c2973c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v11985;

    // 0x180c29749: mov r11, qword ptr [rbp - 0x30]
    r11 = v14608;

    // 0x180c29751: sub rsi, rcx
    rsi = v15594;

    // 0x180c29764: add rax, rcx
    rax = v15646;

    // 0x180c29774: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14423;

    // 0x180c2977c: add rcx, r9
    rcx = v15664;

    // 0x180c297ab: add rax, qword ptr [rbp - 0x20]
    rax = t399;

    // 0x180c297b7: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v12026;

    // 0x180c297ce: add rcx, rax
    rcx = v15763;

    // 0x180c297d9: sub r13, r8
    r13 = v15468;

    // 0x180c297e6: add rax, r13
    rax = v15798;

    // 0x180c297ed: sub r13, rax
    r13 = v15790;

    // 0x180c297fa: add rcx, r13
    rcx = v15820;

    // 0x180c29801: sub r13, rcx
    r13 = v15812;

    // 0x180c2980e: add rsi, r13
    rsi = v15842;

    // 0x180c29819: add rdx, r9
    rdx = v15751;

    // 0x180c2981c: add rdx, rdi
    rdx = v15856;

    // 0x180c2981f: add rdx, r8
    rdx = v15864;

    // 0x180c29822: add rdx, rax
    rdx = v15872;

    // 0x180c29825: add rdx, rcx
    rdx = v15880;

    // 0x180c29828: add rdx, rsi
    rdx = v15888;

    // 0x180c29843: pop rbp
    rbp = v9212;

    // 0x1803f4ffd: mov rsp, r12
    rsp = v15167;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9534;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15000;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15217;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15230;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9403;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15243;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15008;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15092;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9738;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9540;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14841;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9202;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t400;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15539;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9212;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9492;

    // 0x18012540a: mov rdi, r8
    rdi = v15954;

    // 0x18012540d: mov rsi, rcx
    rsi = v15962;

    // 0x18012541a: mov r10, r8
    r10 = v15954;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v16115;

    // 0x180125428: mov rcx, r10
    rcx = v16115;

    // 0x180125432: mov r8, rdx
    r8 = v15964;

    // 0x180125435: xor rbx, r10
    rbx = v16137;

    // 0x18012543c: xor rbx, rdi
    rbx = v16153;

    // 0x18012543f: shl r8, 0x27
    r8 = t401;

    // 0x180125443: or r8, r9
    r8 = t402;

    // 0x18012545e: xor rcx, rdi
    rcx = v16184;

    // 0x180125461: xor rcx, rax
    rcx = v16186;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v16206;

    // 0x18012547c: mov rdx, rsi
    rdx = v16109;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t410;
    *(uint8_t*)0x7fff001fee7e = t411;
    *(uint8_t*)0x7fff001fee7d = t412;
    *(uint8_t*)0x7fff001fee7c = t413;
    *(uint8_t*)0x7fff001fee7b = t414;
    *(uint8_t*)0x7fff001fee7a = t415;
    *(uint8_t*)0x7fff001fee79 = t416;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t424;
    *(uint8_t*)0x7fff001feebe = t425;
    *(uint8_t*)0x7fff001feebd = t426;
    *(uint8_t*)0x7fff001feebc = t427;
    *(uint8_t*)0x7fff001feebb = t428;
    *(uint8_t*)0x7fff001feeba = t429;
    *(uint8_t*)0x7fff001feeb9 = t430;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t431;
    *(uint8_t*)0x7fff001feec6 = t432;
    *(uint8_t*)0x7fff001feec5 = t433;
    *(uint8_t*)0x7fff001feec4 = t434;
    *(uint8_t*)0x7fff001feec3 = t435;
    *(uint8_t*)0x7fff001feec2 = t436;
    *(uint8_t*)0x7fff001feec1 = t437;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t438;
    *(uint8_t*)0x7fff001feee6 = t439;
    *(uint8_t*)0x7fff001feee5 = t440;
    *(uint8_t*)0x7fff001feee4 = t441;
    *(uint8_t*)0x7fff001feee3 = t442;
    *(uint8_t*)0x7fff001feee2 = t443;
    *(uint8_t*)0x7fff001feee1 = t444;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t445;
    *(uint8_t*)0x7fff001feefe = t446;
    *(uint8_t*)0x7fff001feefd = t447;
    *(uint8_t*)0x7fff001feefc = t448;
    *(uint8_t*)0x7fff001feefb = t449;
    *(uint8_t*)0x7fff001feefa = t450;
    *(uint8_t*)0x7fff001feef9 = t451;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t452;
    *(uint8_t*)0x7fff001fef0e = t453;
    *(uint8_t*)0x7fff001fef0d = t454;
    *(uint8_t*)0x7fff001fef0c = t455;
    *(uint8_t*)0x7fff001fef0b = t456;
    *(uint8_t*)0x7fff001fef0a = t457;
    *(uint8_t*)0x7fff001fef09 = t458;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t459;
    *(uint8_t*)0x7fff001fef36 = t460;
    *(uint8_t*)0x7fff001fef35 = t461;
    *(uint8_t*)0x7fff001fef34 = t462;
    *(uint8_t*)0x7fff001fef33 = t463;
    *(uint8_t*)0x7fff001fef32 = t464;
    *(uint8_t*)0x7fff001fef31 = t465;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t466;
    *(uint8_t*)0x7fff001fef66 = t467;
    *(uint8_t*)0x7fff001fef65 = t468;
    *(uint8_t*)0x7fff001fef64 = t469;
    *(uint8_t*)0x7fff001fef63 = t470;
    *(uint8_t*)0x7fff001fef62 = t471;
    *(uint8_t*)0x7fff001fef61 = t472;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t473;
    *(uint8_t*)0x7fff001fef7e = t474;
    *(uint8_t*)0x7fff001fef7d = t475;
    *(uint8_t*)0x7fff001fef7c = t476;
    *(uint8_t*)0x7fff001fef7b = t477;
    *(uint8_t*)0x7fff001fef7a = t478;
    *(uint8_t*)0x7fff001fef79 = t479;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t480;
    *(uint8_t*)0x7fff001fefbe = t481;
    *(uint8_t*)0x7fff001fefbd = t482;
    *(uint8_t*)0x7fff001fefbc = t483;
    *(uint8_t*)0x7fff001fefbb = t484;
    *(uint8_t*)0x7fff001fefba = t485;
    *(uint8_t*)0x7fff001fefb9 = t486;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c4454: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811ab7cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811ab7dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805feff2: push rbp
    *(uint8_t*)0x7fff001fee37 = t480;
    *(uint8_t*)0x7fff001fee36 = t481;
    *(uint8_t*)0x7fff001fee35 = t482;
    *(uint8_t*)0x7fff001fee34 = t483;
    *(uint8_t*)0x7fff001fee33 = t484;
    *(uint8_t*)0x7fff001fee32 = t485;
    *(uint8_t*)0x7fff001fee31 = t486;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ff015: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1805ff033: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x71e7e34cf899f1af;

    // 0x1805ff046: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x71e7e34cf899f1b0;

    // 0x1805ff054: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x1805ff05e: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2866;

    // 0x1805ff079: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x1805ff083: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2928;

    // 0x1805ff096: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x65b0859bff0dc024;

    // 0x1805ff09c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2966;

    // 0x1805ff0ac: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x663f72c781dcbea;

    // 0x1805ff0e7: mov ecx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1805ff11a: mov ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1805ff13c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1805ff16b: mov ecx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1805ff17a: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t497;
    *(uint8_t*)0x7fff001fed96 = t498;
    *(uint8_t*)0x7fff001fed95 = t499;
    *(uint8_t*)0x7fff001fed94 = t500;
    *(uint8_t*)0x7fff001fed93 = t501;
    *(uint8_t*)0x7fff001fed92 = t502;
    *(uint8_t*)0x7fff001fed91 = t503;
    *(uint64_t*)0x7fff001fed90 = v3140;

    // 0x1805ff1ba: mov ecx, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1805ff1d5: cmp r8, rax
    *(bytes<0>*)<sym> = t505;

    // 0x1805ff239: and r14d, edx
    *(bytes<0>*)<sym> = t506;

    // 0x1805ff23c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t507;
    *(uint8_t*)0x7fff001fed6e = t508;
    *(uint8_t*)0x7fff001fed6d = t509;
    *(uint8_t*)0x7fff001fed6c = t510;
    *(uint8_t*)0x7fff001fed6b = t511;
    *(uint8_t*)0x7fff001fed6a = t512;
    *(uint8_t*)0x7fff001fed69 = t513;
    *(uint64_t*)0x7fff001fed68 = v3443;

    // 0x1805ff263: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3503;

    // 0x1805ff277: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa54932f578647f6e;

    // 0x1805ff2b9: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3528;

    // 0x1805ff2cf: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3753c5d1cd43c1f5;

    // 0x1805ff2d5: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1805ff31b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xec1f52e50f8e3e6d;

    // 0x1805ff321: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3734;

    // 0x1805ff39a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3017;

    // 0x1805ff3b3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdddcb46e6632a08d;

    // 0x1805ff3ba: mov dword ptr [rbp - 0xdc], r12d
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1805ff3f8: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3874;

    // 0x1805ff406: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1708444168ae0ae1;

    // 0x1805ff451: cmp r8, rax
    *(bytes<0>*)<sym> = 0x46d936c8b0a435ac;

    // 0x1805ff458: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4109;

    // 0x1805ff4dc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeb325a45ac9351b4;

    // 0x1805ff4e5: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1805ff4f5: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v3357;

    // 0x1805ff529: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4256;

    // 0x1805ff537: cmp r8, rax
    *(bytes<0>*)<sym> = 0x80a20c225f818d48;

    // 0x1805ff581: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9db15ee2e5b1ae08;

    // 0x1805ff58a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4469;

    // 0x1805ff591: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v2998;

    // 0x1805ff6a6: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4776;

    // 0x1805ff6ba: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v4797;

    // 0x1805ff6ce: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4818;

    // 0x1805ff6e2: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v4839;

    // 0x1805ff6f6: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4860;

    // 0x1805ff70a: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4881;

    // 0x1805ff71e: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v4902;

    // 0x1805ff732: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v4923;

    // 0x1805ff752: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t514;
    *(uint8_t*)0x7fff001fecc6 = t515;
    *(uint8_t*)0x7fff001fecc5 = t516;
    *(uint8_t*)0x7fff001fecc4 = t517;
    *(uint8_t*)0x7fff001fecc3 = t518;
    *(uint8_t*)0x7fff001fecc2 = t519;
    *(uint8_t*)0x7fff001fecc1 = t520;
    *(uint64_t*)0x7fff001fecc0 = v4946;

    // 0x1805ff772: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t521;
    *(uint8_t*)0x7fff001fec6e = t522;
    *(uint8_t*)0x7fff001fec6d = t523;
    *(uint8_t*)0x7fff001fec6c = t524;
    *(uint8_t*)0x7fff001fec6b = t525;
    *(uint8_t*)0x7fff001fec6a = t526;
    *(uint8_t*)0x7fff001fec69 = t527;
    *(uint64_t*)0x7fff001fec68 = v4969;

    // 0x1805ff77c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4988;

    // 0x1805ff787: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v5001;

    // 0x1805ff792: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t528;
    *(uint8_t*)0x7fff001fecf6 = t529;
    *(uint8_t*)0x7fff001fecf5 = t530;
    *(uint8_t*)0x7fff001fecf4 = t531;
    *(uint8_t*)0x7fff001fecf3 = t532;
    *(uint8_t*)0x7fff001fecf2 = t533;
    *(uint8_t*)0x7fff001fecf1 = t534;
    *(uint64_t*)0x7fff001fecf0 = v5014;

    // 0x1805ff79d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t535;
    *(uint8_t*)0x7fff001fecde = t536;
    *(uint8_t*)0x7fff001fecdd = t537;
    *(uint8_t*)0x7fff001fecdc = t538;
    *(uint8_t*)0x7fff001fecdb = t539;
    *(uint8_t*)0x7fff001fecda = t540;
    *(uint8_t*)0x7fff001fecd9 = t541;
    *(uint64_t*)0x7fff001fecd8 = v5027;

    // 0x1805ff7ab: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t542;
    *(uint8_t*)0x7fff001fecce = t543;
    *(uint8_t*)0x7fff001feccd = t544;
    *(uint8_t*)0x7fff001feccc = t545;
    *(uint8_t*)0x7fff001feccb = t546;
    *(uint8_t*)0x7fff001fecca = t547;
    *(uint8_t*)0x7fff001fecc9 = t548;
    *(uint64_t*)0x7fff001fecc8 = v5040;

    // 0x1805ff7b9: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t549;
    *(uint8_t*)0x7fff001fecd6 = t550;
    *(uint8_t*)0x7fff001fecd5 = t551;
    *(uint8_t*)0x7fff001fecd4 = t552;
    *(uint8_t*)0x7fff001fecd3 = t553;
    *(uint8_t*)0x7fff001fecd2 = t554;
    *(uint8_t*)0x7fff001fecd1 = t555;
    *(uint64_t*)0x7fff001fecd0 = v5053;

    // 0x1805ff7c7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t556;
    *(uint8_t*)0x7fff001fecbe = t557;
    *(uint8_t*)0x7fff001fecbd = t558;
    *(uint8_t*)0x7fff001fecbc = t559;
    *(uint8_t*)0x7fff001fecbb = t560;
    *(uint8_t*)0x7fff001fecba = t561;
    *(uint8_t*)0x7fff001fecb9 = t562;
    *(uint64_t*)0x7fff001fecb8 = v5066;

    // 0x1805ff7d5: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t563;
    *(uint8_t*)0x7fff001fed66 = t564;
    *(uint8_t*)0x7fff001fed65 = t565;
    *(uint8_t*)0x7fff001fed64 = t566;
    *(uint8_t*)0x7fff001fed63 = t567;
    *(uint8_t*)0x7fff001fed62 = t568;
    *(uint8_t*)0x7fff001fed61 = t569;
    *(uint64_t*)0x7fff001fed60 = v5079;

    // 0x1805ff7e3: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t570;
    *(uint8_t*)0x7fff001fed36 = t571;
    *(uint8_t*)0x7fff001fed35 = t572;
    *(uint8_t*)0x7fff001fed34 = t573;
    *(uint8_t*)0x7fff001fed33 = t574;
    *(uint8_t*)0x7fff001fed32 = t575;
    *(uint8_t*)0x7fff001fed31 = t576;
    *(uint64_t*)0x7fff001fed30 = v5092;

    // 0x1805ff7f1: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v5105;

    // 0x1805ff7ff: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v5118;

    // 0x1805ff814: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v5133;

    // 0x1805ff8c8: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1805ff905: mov dword ptr [rbp - 0xd4], eax
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1805ff959: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fec60 = v5413;

    // 0x1805ff98b: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v5483;

    // 0x1805ff99a: mov qword ptr [rbp - 0x180], r9
    *(uint64_t*)0x7fff001fecb0 = v5498;

    // 0x1805ff9a9: mov qword ptr [rbp - 0x188], r15
    *(uint64_t*)0x7fff001feca8 = v5513;

    // 0x1805ff9b8: mov qword ptr [rbp - 0x190], r14
    *(uint64_t*)0x7fff001feca0 = v5528;

    // 0x1805ff9d1: mov r14d, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1805ff9d4: and r14d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x1805ff9d7: lea r15d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t579;

    // 0x1805ff9db: and r15d, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x1805ff9e5: mov r12d, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x1805ff9e8: and r12d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x1805ff9eb: cmp r15d, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x1805ff9ee: adc r8d, 0
    *(bytes<0>*)<sym> = t584;

    // 0x1805ff9f5: and r14d, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x1805ffa03: cmp r14d, r12d
    *(bytes<0>*)<sym> = t586;

    // 0x1805ffa14: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v5654;

    // 0x1805ffa41: movzx ecx, cl
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x1805ffaa2: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v5832;

    // 0x1805ffaf5: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fec60 = 0x9bb85b50;

    // 0x1805ffb4b: mov ecx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x1805ffb50: mov qword ptr [rbx + r9], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5832;

    // 0x1805ffb62: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v6039;

    // 0x1805ffba3: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6105;

    // 0x1805ffbc1: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6152;

    // 0x1805ffc65: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6333;

    // 0x1805ffc7c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6361;

    // 0x1805ffcf3: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v6499;

    // 0x1805ffd26: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v6567;

    // 0x1805ffd58: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t597;
    *(uint8_t*)0x7fff001fee06 = t598;
    *(uint8_t*)0x7fff001fee05 = t599;
    *(uint8_t*)0x7fff001fee04 = t600;
    *(uint8_t*)0x7fff001fee03 = t601;
    *(uint8_t*)0x7fff001fee02 = t602;
    *(uint8_t*)0x7fff001fee01 = t603;
    *(uint64_t*)0x7fff001fee00 = v6632;

    // 0x1805ffd8e: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ffd96: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ffdba: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ffdcf: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ffdde: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805ffe1c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6989;

    // 0x1805ffe40: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t604;
    *(uint8_t*)0x7fff001fedbe = t605;
    *(uint8_t*)0x7fff001fedbd = t606;
    *(uint8_t*)0x7fff001fedbc = t607;
    *(uint8_t*)0x7fff001fedbb = t608;
    *(uint8_t*)0x7fff001fedba = t609;
    *(uint8_t*)0x7fff001fedb9 = t610;
    *(uint64_t*)0x7fff001fedb8 = v7048;

    // 0x1805ffe60: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7077;

    // 0x1805ffe6e: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7101;

    // 0x1805ffe9e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7144;

    // 0x1805ffef4: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7232;

    // 0x1805fff2c: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v7030;

    // 0x1805fffda: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t611;
    *(uint8_t*)0x7fff001fed66 = t612;
    *(uint8_t*)0x7fff001fed65 = t613;
    *(uint8_t*)0x7fff001fed64 = t614;
    *(uint8_t*)0x7fff001fed63 = t615;
    *(uint8_t*)0x7fff001fed62 = t616;
    *(uint8_t*)0x7fff001fed61 = t617;
    *(uint64_t*)0x7fff001fed60 = v7531;

    // 0x180600012: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t618;
    *(uint8_t*)0x7fff001fedee = t619;
    *(uint8_t*)0x7fff001feded = t620;
    *(uint8_t*)0x7fff001fedec = t621;
    *(uint8_t*)0x7fff001fedeb = t622;
    *(uint8_t*)0x7fff001fedea = t623;
    *(uint8_t*)0x7fff001fede9 = t624;
    *(uint64_t*)0x7fff001fede8 = v7584;

    // 0x18060002c: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7325;

    // 0x1806000bf: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6481;

    // 0x18060011c: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180600126: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180600147: shr dword ptr [rbp - 0x40], 0x16
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18060014b: shr dword ptr [rbp - 0xc], 0x16
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x180600151: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180600160: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t625;
    *(uint8_t*)0x7fff001fee46 = t626;
    *(uint8_t*)0x7fff001fee45 = t627;
    *(uint8_t*)0x7fff001fee44 = t628;
    *(uint8_t*)0x7fff001fee43 = t629;
    *(uint8_t*)0x7fff001fee42 = t630;
    *(uint8_t*)0x7fff001fee41 = t631;
    *(uint64_t*)0x7fff001fee40 = v8119;

    // 0x180600167: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
    *(uint64_t*)0x7fff001fee48 = v8132;

    // 0x18060016f: mov qword ptr [r10 + 0x20], rax
    *(uint64_t*)0x7fff001fee60 = v8145;

    // 0x180600177: mov qword ptr [r10 + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v8158;

    // 0x18060017b: mov qword ptr [r10 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t639;
    *(uint8_t*)0x7fff001fee7e = t640;
    *(uint8_t*)0x7fff001fee7d = t641;
    *(uint8_t*)0x7fff001fee7c = t642;
    *(uint8_t*)0x7fff001fee7b = t643;
    *(uint8_t*)0x7fff001fee7a = t644;
    *(uint8_t*)0x7fff001fee79 = t645;
    *(uint64_t*)0x7fff001fee78 = v7386;

    // 0x18060017f: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t646;
    *(uint8_t*)0x7fff001feebe = t647;
    *(uint8_t*)0x7fff001feebd = t648;
    *(uint8_t*)0x7fff001feebc = t649;
    *(uint8_t*)0x7fff001feebb = t650;
    *(uint8_t*)0x7fff001feeba = t651;
    *(uint8_t*)0x7fff001feeb9 = t652;
    *(uint64_t*)0x7fff001feeb8 = v7706;

    // 0x180600183: mov qword ptr [r10 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t653;
    *(uint8_t*)0x7fff001feec6 = t654;
    *(uint8_t*)0x7fff001feec5 = t655;
    *(uint8_t*)0x7fff001feec4 = t656;
    *(uint8_t*)0x7fff001feec3 = t657;
    *(uint8_t*)0x7fff001feec2 = t658;
    *(uint8_t*)0x7fff001feec1 = t659;
    *(uint64_t*)0x7fff001feec0 = v7880;

    // 0x18060018e: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t660;
    *(uint8_t*)0x7fff001feee6 = t661;
    *(uint8_t*)0x7fff001feee5 = t662;
    *(uint8_t*)0x7fff001feee4 = t663;
    *(uint8_t*)0x7fff001feee3 = t664;
    *(uint8_t*)0x7fff001feee2 = t665;
    *(uint8_t*)0x7fff001feee1 = t666;
    *(uint64_t*)0x7fff001feee0 = v8204;

    // 0x180600195: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t667;
    *(uint8_t*)0x7fff001fef0e = t668;
    *(uint8_t*)0x7fff001fef0d = t669;
    *(uint8_t*)0x7fff001fef0c = t670;
    *(uint8_t*)0x7fff001fef0b = t671;
    *(uint8_t*)0x7fff001fef0a = t672;
    *(uint8_t*)0x7fff001fef09 = t673;
    *(uint64_t*)0x7fff001fef08 = v7913;

    // 0x1806001a3: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t674;
    *(uint8_t*)0x7fff001fef36 = t675;
    *(uint8_t*)0x7fff001fef35 = t676;
    *(uint8_t*)0x7fff001fef34 = t677;
    *(uint8_t*)0x7fff001fef33 = t678;
    *(uint8_t*)0x7fff001fef32 = t679;
    *(uint8_t*)0x7fff001fef31 = t680;
    *(uint64_t*)0x7fff001fef30 = v8228;

    // 0x1806001af: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806001c1: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18060027c: mov qword ptr [r10 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t681;
    *(uint8_t*)0x7fff001fef66 = t682;
    *(uint8_t*)0x7fff001fef65 = t683;
    *(uint8_t*)0x7fff001fef64 = t684;
    *(uint8_t*)0x7fff001fef63 = t685;
    *(uint8_t*)0x7fff001fef62 = t686;
    *(uint8_t*)0x7fff001fef61 = t687;
    *(uint64_t*)0x7fff001fef60 = v8533;

    // 0x1806002a9: mov qword ptr [r10 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v8556;

    // 0x1806002b0: mov qword ptr [r10 + 0x130], rdx
    *(uint64_t*)0x7fff001fef70 = v8575;

    // 0x1806002dd: mov qword ptr [r10 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v8628;

    // 0x1806002e4: mov qword ptr [r10 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8615;

    // 0x180600343: mov qword ptr [r10 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v8719;

    // 0x180600370: mov qword ptr [r10 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8761;

    // 0x180600377: mov qword ptr [r10 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8748;

    // 0x1806003fd: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t688;
    *(uint8_t*)0x7fff001fefde = t689;
    *(uint8_t*)0x7fff001fefdd = t690;
    *(uint8_t*)0x7fff001fefdc = t691;
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint64_t*)0x7fff001fefd8 = v8911;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t695;
    *(uint8_t*)0x7fff001feff6 = t696;
    *(uint8_t*)0x7fff001feff5 = t697;
    *(uint8_t*)0x7fff001feff4 = t698;
    *(uint8_t*)0x7fff001feff3 = t699;
    *(uint8_t*)0x7fff001feff2 = t700;
    *(uint8_t*)0x7fff001feff1 = t701;
    *(uint64_t*)0x7fff001feff0 = v9178;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t702;
    *(uint8_t*)0x7fff001fefee = t703;
    *(uint8_t*)0x7fff001fefed = t704;
    *(uint8_t*)0x7fff001fefec = t705;
    *(uint8_t*)0x7fff001fefeb = t706;
    *(uint8_t*)0x7fff001fefea = t707;
    *(uint8_t*)0x7fff001fefe9 = t708;
    *(uint64_t*)0x7fff001fefe8 = v9182;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v9192;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t709;
    *(uint8_t*)0x7fff001fefde = t710;
    *(uint8_t*)0x7fff001fefdd = t711;
    *(uint8_t*)0x7fff001fefdc = t712;
    *(uint8_t*)0x7fff001fefdb = t713;
    *(uint8_t*)0x7fff001fefda = t714;
    *(uint8_t*)0x7fff001fefd9 = t715;
    *(uint64_t*)0x7fff001fefd8 = v9198;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t716;
    *(uint8_t*)0x7fff001fefd6 = t717;
    *(uint8_t*)0x7fff001fefd5 = t718;
    *(uint8_t*)0x7fff001fefd4 = t719;
    *(uint8_t*)0x7fff001fefd3 = t720;
    *(uint8_t*)0x7fff001fefd2 = t721;
    *(uint8_t*)0x7fff001fefd1 = t722;
    *(uint64_t*)0x7fff001fefd0 = v9156;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t723;
    *(uint8_t*)0x7fff001fefce = t724;
    *(uint8_t*)0x7fff001fefcd = t725;
    *(uint8_t*)0x7fff001fefcc = t726;
    *(uint8_t*)0x7fff001fefcb = t727;
    *(uint8_t*)0x7fff001fefca = t728;
    *(uint8_t*)0x7fff001fefc9 = t729;
    *(uint64_t*)0x7fff001fefc8 = v9190;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t730;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff187 = t731;
    *(uint8_t*)0x7fff001ff186 = t732;
    *(uint8_t*)0x7fff001ff185 = t733;
    *(uint8_t*)0x7fff001ff184 = t734;
    *(uint8_t*)0x7fff001ff183 = t735;
    *(uint8_t*)0x7fff001ff182 = t736;
    *(uint8_t*)0x7fff001ff181 = t737;
    *(uint64_t*)0x7fff001ff180 = v9314;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff18f = 0xf5;
    *(uint8_t*)0x7fff001ff18e = 0xfc;
    *(uint8_t*)0x7fff001ff18d = 0xf7;
    *(uint8_t*)0x7fff001ff18c = 0x3d;
    *(uint8_t*)0x7fff001ff18b = 0xcf;
    *(uint8_t*)0x7fff001ff18a = 0x12;
    *(uint8_t*)0x7fff001ff189 = 0xff;
    *(uint64_t*)0x7fff001ff188 = v9434;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t738;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint16_t*)0x7fff001ff170 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t739;
    *(uint8_t*)0x7fff001fee4e = t740;
    *(uint8_t*)0x7fff001fee4d = t741;
    *(uint8_t*)0x7fff001fee4c = t742;
    *(uint8_t*)0x7fff001fee4b = t743;
    *(uint8_t*)0x7fff001fee4a = t744;
    *(uint8_t*)0x7fff001fee49 = t745;
    *(uint64_t*)0x7fff001fee48 = v9534;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t746;
    *(uint8_t*)0x7fff001fee36 = t747;
    *(uint8_t*)0x7fff001fee35 = t748;
    *(uint8_t*)0x7fff001fee34 = t749;
    *(uint8_t*)0x7fff001fee33 = t750;
    *(uint8_t*)0x7fff001fee32 = t751;
    *(uint8_t*)0x7fff001fee31 = t752;
    *(uint64_t*)0x7fff001fee30 = v9490;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9600;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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
    *(uint8_t*)0x7fff001fee7f = t753;
    *(uint8_t*)0x7fff001fee7e = t754;
    *(uint8_t*)0x7fff001fee7d = t755;
    *(uint8_t*)0x7fff001fee7c = t756;
    *(uint8_t*)0x7fff001fee7b = t757;
    *(uint8_t*)0x7fff001fee7a = t758;
    *(uint8_t*)0x7fff001fee79 = t759;
    *(uint64_t*)0x7fff001fee78 = v9467;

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
    *(uint8_t*)0x7fff001fee2f = t760;
    *(uint8_t*)0x7fff001fee2e = t761;
    *(uint8_t*)0x7fff001fee2d = t762;
    *(uint8_t*)0x7fff001fee2c = t763;
    *(uint8_t*)0x7fff001fee2b = t764;
    *(uint8_t*)0x7fff001fee2a = t765;
    *(uint8_t*)0x7fff001fee29 = t766;
    *(uint64_t*)0x7fff001fee28 = v9614;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t767;
    *(uint8_t*)0x7fff001fee26 = t768;
    *(uint8_t*)0x7fff001fee25 = t769;
    *(uint8_t*)0x7fff001fee24 = t770;
    *(uint8_t*)0x7fff001fee23 = t771;
    *(uint8_t*)0x7fff001fee22 = t772;
    *(uint8_t*)0x7fff001fee21 = t773;
    *(uint64_t*)0x7fff001fee20 = v9531;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9725;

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
    *(uint8_t*)0x7fff001feebf = t774;
    *(uint8_t*)0x7fff001feebe = t775;
    *(uint8_t*)0x7fff001feebd = t776;
    *(uint8_t*)0x7fff001feebc = t777;
    *(uint8_t*)0x7fff001feebb = t778;
    *(uint8_t*)0x7fff001feeba = t779;
    *(uint8_t*)0x7fff001feeb9 = t780;
    *(uint64_t*)0x7fff001feeb8 = v9474;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t781;
    *(uint8_t*)0x7fff001feec6 = t782;
    *(uint8_t*)0x7fff001feec5 = t783;
    *(uint8_t*)0x7fff001feec4 = t784;
    *(uint8_t*)0x7fff001feec3 = t785;
    *(uint8_t*)0x7fff001feec2 = t786;
    *(uint8_t*)0x7fff001feec1 = t787;
    *(uint64_t*)0x7fff001feec0 = v9476;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v9403;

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
    *(uint8_t*)0x7fff001feee7 = t788;
    *(uint8_t*)0x7fff001feee6 = t789;
    *(uint8_t*)0x7fff001feee5 = t790;
    *(uint8_t*)0x7fff001feee4 = t791;
    *(uint8_t*)0x7fff001feee3 = t792;
    *(uint8_t*)0x7fff001feee2 = t793;
    *(uint8_t*)0x7fff001feee1 = t794;
    *(uint64_t*)0x7fff001feee0 = v9546;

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
    *(uint8_t*)0x7fff001feeff = t795;
    *(uint8_t*)0x7fff001feefe = t796;
    *(uint8_t*)0x7fff001feefd = t797;
    *(uint8_t*)0x7fff001feefc = t798;
    *(uint8_t*)0x7fff001feefb = t799;
    *(uint8_t*)0x7fff001feefa = t800;
    *(uint8_t*)0x7fff001feef9 = t801;
    *(uint64_t*)0x7fff001feef8 = v9543;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t802;
    *(uint8_t*)0x7fff001fee36 = t803;
    *(uint8_t*)0x7fff001fee35 = t804;
    *(uint8_t*)0x7fff001fee34 = t805;
    *(uint8_t*)0x7fff001fee33 = t806;
    *(uint8_t*)0x7fff001fee32 = t807;
    *(uint8_t*)0x7fff001fee31 = t808;
    *(uint64_t*)0x7fff001fee30 = v9741;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v9889;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9506;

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
    *(uint8_t*)0x7fff001fef37 = t809;
    *(uint8_t*)0x7fff001fef36 = t810;
    *(uint8_t*)0x7fff001fef35 = t811;
    *(uint8_t*)0x7fff001fef34 = t812;
    *(uint8_t*)0x7fff001fef33 = t813;
    *(uint8_t*)0x7fff001fef32 = t814;
    *(uint8_t*)0x7fff001fef31 = t815;
    *(uint64_t*)0x7fff001fef30 = v9738;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9540;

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
    *(uint8_t*)0x7fff001fef67 = t816;
    *(uint8_t*)0x7fff001fef66 = t817;
    *(uint8_t*)0x7fff001fef65 = t818;
    *(uint8_t*)0x7fff001fef64 = t819;
    *(uint8_t*)0x7fff001fef63 = t820;
    *(uint8_t*)0x7fff001fef62 = t821;
    *(uint8_t*)0x7fff001fef61 = t822;
    *(uint64_t*)0x7fff001fef60 = v9537;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t823;
    *(uint8_t*)0x7fff001fef7e = t824;
    *(uint8_t*)0x7fff001fef7d = t825;
    *(uint8_t*)0x7fff001fef7c = t826;
    *(uint8_t*)0x7fff001fef7b = t827;
    *(uint8_t*)0x7fff001fef7a = t828;
    *(uint8_t*)0x7fff001fef79 = t829;
    *(uint64_t*)0x7fff001fef78 = v9202;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefb7 = t830;
    *(uint8_t*)0x7fff001fefb6 = t831;
    *(uint8_t*)0x7fff001fefb5 = t832;
    *(uint8_t*)0x7fff001fefb4 = t833;
    *(uint8_t*)0x7fff001fefb3 = t834;
    *(uint8_t*)0x7fff001fefb2 = t835;
    *(uint8_t*)0x7fff001fefb1 = t836;
    *(uint64_t*)0x7fff001fefb0 = v9902;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t837;
    *(uint8_t*)0x7fff001fefbe = t838;
    *(uint8_t*)0x7fff001fefbd = t839;
    *(uint8_t*)0x7fff001fefbc = t840;
    *(uint8_t*)0x7fff001fefbb = t841;
    *(uint8_t*)0x7fff001fefba = t842;
    *(uint8_t*)0x7fff001fefb9 = t843;
    *(uint64_t*)0x7fff001fefb8 = v9212;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9492;

    // 0x180402fa8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10168;

    // 0x181668836: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10201;

    // 0x181668841: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xf4581fce8f1e8031f41a146103fe3650;

    // 0x181668857: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10243;

    // 0x180c28582: push rbp
    *(uint8_t*)0x7fff001fee37 = t837;
    *(uint8_t*)0x7fff001fee36 = t838;
    *(uint8_t*)0x7fff001fee35 = t839;
    *(uint8_t*)0x7fff001fee34 = t840;
    *(uint8_t*)0x7fff001fee33 = t841;
    *(uint8_t*)0x7fff001fee32 = t842;
    *(uint8_t*)0x7fff001fee31 = t843;
    *(uint64_t*)0x7fff001fee30 = v9212;

    // 0x180c285b4: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10319;

    // 0x180c285b8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v10304;

    // 0x180c285de: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xde161a6569dc8397;

    // 0x180c285e4: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x180c285f6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xde161a6569dc8398;

    // 0x180c285ff: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10412;

    // 0x180c2860f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb8b028b9c1c5f16;

    // 0x180c28615: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10444;

    // 0x180c28625: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb8b028b9c1c5f15;

    // 0x180c2862b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10474;

    // 0x180c28638: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10489;

    // 0x180c28646: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10519;

    // 0x180c28656: cmp r15, rax
    *(bytes<0>*)<sym> = 0x444e1b1f669e05a4;

    // 0x180c28664: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10557;

    // 0x180c28699: mov ecx, eax
    *(bytes<0>*)<sym> = t844;

    // 0x180c286c8: mov ecx, eax
    *(bytes<0>*)<sym> = t845;

    // 0x180c286ef: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t846;
    *(uint8_t*)0x7fff001fecc6 = t847;
    *(uint8_t*)0x7fff001fecc5 = t848;
    *(uint8_t*)0x7fff001fecc4 = t849;
    *(uint8_t*)0x7fff001fecc3 = t850;
    *(uint8_t*)0x7fff001fecc2 = t851;
    *(uint8_t*)0x7fff001fecc1 = t852;
    *(uint64_t*)0x7fff001fecc0 = v10725;

    // 0x180c28704: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t853;
    *(uint8_t*)0x7fff001fed8e = t854;
    *(uint8_t*)0x7fff001fed8d = t855;
    *(uint8_t*)0x7fff001fed8c = t856;
    *(uint8_t*)0x7fff001fed8b = t857;
    *(uint8_t*)0x7fff001fed8a = t858;
    *(uint8_t*)0x7fff001fed89 = t859;
    *(uint64_t*)0x7fff001fed88 = v10574;

    // 0x180c28718: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0xf0;

    // 0x180c28728: mov ecx, eax
    *(bytes<0>*)<sym> = t860;

    // 0x180c28734: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t861;
    *(uint8_t*)0x7fff001fecce = t862;
    *(uint8_t*)0x7fff001feccd = t863;
    *(uint8_t*)0x7fff001feccc = t864;
    *(uint8_t*)0x7fff001feccb = t865;
    *(uint8_t*)0x7fff001fecca = t866;
    *(uint8_t*)0x7fff001fecc9 = t867;
    *(uint64_t*)0x7fff001fecc8 = v10721;

    // 0x180c28767: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t868;
    *(uint8_t*)0x7fff001fedbe = t869;
    *(uint8_t*)0x7fff001fedbd = t870;
    *(uint8_t*)0x7fff001fedbc = t871;
    *(uint8_t*)0x7fff001fedbb = t872;
    *(uint8_t*)0x7fff001fedba = t873;
    *(uint8_t*)0x7fff001fedb9 = t874;
    *(uint64_t*)0x7fff001fedb8 = v10864;

    // 0x180c28772: mov ecx, eax
    *(bytes<0>*)<sym> = t875;

    // 0x180c28793: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10935;

    // 0x180c287d1: mov ecx, eax
    *(bytes<0>*)<sym> = t876;

    // 0x180c287fc: mov ecx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x180c2881c: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t878;
    *(uint8_t*)0x7fff001fec5e = t879;
    *(uint8_t*)0x7fff001fec5d = t880;
    *(uint8_t*)0x7fff001fec5c = t881;
    *(uint8_t*)0x7fff001fec5b = t882;
    *(uint8_t*)0x7fff001fec5a = t883;
    *(uint8_t*)0x7fff001fec59 = t884;
    *(uint64_t*)0x7fff001fec58 = v11090;

    // 0x180c28831: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t885;
    *(uint8_t*)0x7fff001fecfe = t886;
    *(uint8_t*)0x7fff001fecfd = t887;
    *(uint8_t*)0x7fff001fecfc = t888;
    *(uint8_t*)0x7fff001fecfb = t889;
    *(uint8_t*)0x7fff001fecfa = t890;
    *(uint8_t*)0x7fff001fecf9 = t891;
    *(uint64_t*)0x7fff001fecf8 = v10954;

    // 0x180c28845: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xfc;

    // 0x180c28854: mov ecx, eax
    *(bytes<0>*)<sym> = t892;

    // 0x180c28863: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t893;
    *(uint8_t*)0x7fff001fecde = t894;
    *(uint8_t*)0x7fff001fecdd = t895;
    *(uint8_t*)0x7fff001fecdc = t896;
    *(uint8_t*)0x7fff001fecdb = t897;
    *(uint8_t*)0x7fff001fecda = t898;
    *(uint8_t*)0x7fff001fecd9 = t899;
    *(uint64_t*)0x7fff001fecd8 = v11066;

    // 0x180c28879: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t900;
    *(uint8_t*)0x7fff001fec66 = t901;
    *(uint8_t*)0x7fff001fec65 = t902;
    *(uint8_t*)0x7fff001fec64 = t903;
    *(uint8_t*)0x7fff001fec63 = t904;
    *(uint8_t*)0x7fff001fec62 = t905;
    *(uint8_t*)0x7fff001fec61 = t906;
    *(uint64_t*)0x7fff001fec60 = v11210;

    // 0x180c28883: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t907;
    *(uint32_t*)0x7fff001feddc = t908;

    // 0x180c288a9: mov ecx, eax
    *(bytes<0>*)<sym> = t909;

    // 0x180c288c8: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t910;
    *(uint8_t*)0x7fff001fec76 = t911;
    *(uint8_t*)0x7fff001fec75 = t912;
    *(uint8_t*)0x7fff001fec74 = t913;
    *(uint8_t*)0x7fff001fec73 = t914;
    *(uint8_t*)0x7fff001fec72 = t915;
    *(uint8_t*)0x7fff001fec71 = t916;
    *(uint64_t*)0x7fff001fec70 = v11309;

    // 0x180c288d3: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v11327;

    // 0x180c2890e: mov ecx, eax
    *(bytes<0>*)<sym> = t917;

    // 0x180c28939: mov ecx, edx
    *(bytes<0>*)<sym> = t918;

    // 0x180c28956: cmp r10, rax
    *(bytes<0>*)<sym> = t919;

    // 0x180c2895d: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t920;
    *(uint8_t*)0x7fff001fee2f = t920;

    // 0x180c2896b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t921;
    *(uint8_t*)0x7fff001feda6 = t922;
    *(uint8_t*)0x7fff001feda5 = t923;
    *(uint8_t*)0x7fff001feda4 = t924;
    *(uint8_t*)0x7fff001feda3 = t925;
    *(uint8_t*)0x7fff001feda2 = t926;
    *(uint8_t*)0x7fff001feda1 = t927;
    *(uint64_t*)0x7fff001feda0 = v11340;

    // 0x180c2897f: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xf8;

    // 0x180c2898e: mov ecx, eax
    *(bytes<0>*)<sym> = t928;

    // 0x180c2899d: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t929;
    *(uint8_t*)0x7fff001fecee = t930;
    *(uint8_t*)0x7fff001feced = t931;
    *(uint8_t*)0x7fff001fecec = t932;
    *(uint8_t*)0x7fff001feceb = t933;
    *(uint8_t*)0x7fff001fecea = t934;
    *(uint8_t*)0x7fff001fece9 = t935;
    *(uint64_t*)0x7fff001fece8 = v11467;

    // 0x180c289b0: cmp r10, rax
    *(bytes<0>*)<sym> = t936;

    // 0x180c289b7: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t937;
    *(uint32_t*)0x7fff001fed84 = t938;

    // 0x180c289dd: mov ecx, eax
    *(bytes<0>*)<sym> = t939;

    // 0x180c289f8: cmp r10, rax
    *(bytes<0>*)<sym> = t940;

    // 0x180c28a01: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v11687;

    // 0x180c28a1e: mov eax, r8d
    *(bytes<0>*)<sym> = t941;

    // 0x180c28a2c: mov edx, r13d
    *(bytes<0>*)<sym> = t942;

    // 0x180c28a40: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11785;

    // 0x180c28a4a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11798;

    // 0x180c28a66: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180c28a77: movzx ecx, cl
    *(bytes<0>*)<sym> = t943;
    *(bytes<0>*)<sym> = t944;

    // 0x180c28a7a: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t945;
    *(uint8_t*)0x7fff001fed82 = t946;
    *(uint8_t*)0x7fff001fed81 = t947;
    *(uint32_t*)0x7fff001fed80 = v11872;

    // 0x180c28a80: and edx, ecx
    *(bytes<0>*)<sym> = t948;

    // 0x180c28ab4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t949;
    *(uint8_t*)0x7fff001fed26 = t950;
    *(uint8_t*)0x7fff001fed25 = t951;
    *(uint8_t*)0x7fff001fed24 = t952;
    *(uint8_t*)0x7fff001fed23 = t953;
    *(uint8_t*)0x7fff001fed22 = t954;
    *(uint8_t*)0x7fff001fed21 = t955;
    *(uint64_t*)0x7fff001fed20 = v11927;

    // 0x180c28ac8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t956;
    *(uint8_t*)0x7fff001fed06 = t957;
    *(uint8_t*)0x7fff001fed05 = t958;
    *(uint8_t*)0x7fff001fed04 = t959;
    *(uint8_t*)0x7fff001fed03 = t960;
    *(uint8_t*)0x7fff001fed02 = t961;
    *(uint8_t*)0x7fff001fed01 = t962;
    *(uint64_t*)0x7fff001fed00 = v11950;

    // 0x180c28b15: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xee;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0x35;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0x8d;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v11985;

    // 0x180c28b26: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12000;

    // 0x180c28b32: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t963;
    *(uint8_t*)0x7fff001fecbe = t964;
    *(uint8_t*)0x7fff001fecbd = t965;
    *(uint8_t*)0x7fff001fecbc = t966;
    *(uint8_t*)0x7fff001fecbb = t967;
    *(uint8_t*)0x7fff001fecba = t968;
    *(uint8_t*)0x7fff001fecb9 = t969;
    *(uint64_t*)0x7fff001fecb8 = v12013;

    // 0x180c28b3e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v12026;

    // 0x180c28b4a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t970;
    *(uint8_t*)0x7fff001fecf6 = t971;
    *(uint8_t*)0x7fff001fecf5 = t972;
    *(uint8_t*)0x7fff001fecf4 = t973;
    *(uint8_t*)0x7fff001fecf3 = t974;
    *(uint8_t*)0x7fff001fecf2 = t975;
    *(uint8_t*)0x7fff001fecf1 = t976;
    *(uint64_t*)0x7fff001fecf0 = v12039;

    // 0x180c28b59: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t977;
    *(uint8_t*)0x7fff001fede6 = t978;
    *(uint8_t*)0x7fff001fede5 = t979;
    *(uint8_t*)0x7fff001fede4 = t980;
    *(uint8_t*)0x7fff001fede3 = t981;
    *(uint8_t*)0x7fff001fede2 = t982;
    *(uint8_t*)0x7fff001fede1 = t983;
    *(uint64_t*)0x7fff001fede0 = v12052;

    // 0x180c28b65: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x80;
    *(uint8_t*)0x7fff001fecb2 = 0x29;
    *(uint8_t*)0x7fff001fecb1 = 0x1f;
    *(uint64_t*)0x7fff001fecb0 = v12065;

    // 0x180c28b7c: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t984;
    *(uint8_t*)0x7fff001fed16 = t985;
    *(uint8_t*)0x7fff001fed15 = t986;
    *(uint8_t*)0x7fff001fed14 = t987;
    *(uint8_t*)0x7fff001fed13 = t988;
    *(uint8_t*)0x7fff001fed12 = t989;
    *(uint8_t*)0x7fff001fed11 = t990;
    *(uint64_t*)0x7fff001fed10 = v12080;

    // 0x180c28b93: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12095;

    // 0x180c28ba2: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v12108;

    // 0x180c28bb1: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t991;
    *(uint8_t*)0x7fff001fec86 = t992;
    *(uint8_t*)0x7fff001fec85 = t993;
    *(uint8_t*)0x7fff001fec84 = t994;
    *(uint8_t*)0x7fff001fec83 = t995;
    *(uint8_t*)0x7fff001fec82 = t996;
    *(uint8_t*)0x7fff001fec81 = t997;
    *(uint64_t*)0x7fff001fec80 = v12121;

    // 0x180c28bc0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t998;
    *(uint8_t*)0x7fff001fedce = t999;
    *(uint8_t*)0x7fff001fedcd = t1000;
    *(uint8_t*)0x7fff001fedcc = t1001;
    *(uint8_t*)0x7fff001fedcb = t1002;
    *(uint8_t*)0x7fff001fedca = t1003;
    *(uint8_t*)0x7fff001fedc9 = t1004;
    *(uint64_t*)0x7fff001fedc8 = v12134;

    // 0x180c28bcc: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x3;
    *(uint8_t*)0x7fff001fecaa = 0xfe;
    *(uint8_t*)0x7fff001feca9 = 0x36;
    *(uint64_t*)0x7fff001feca8 = v12147;

    // 0x180c28be0: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12162;

    // 0x180c28bfd: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12181;

    // 0x180c28c17: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12179;

    // 0x180c28c28: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x40;

    // 0x180c28c42: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c28c99: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v10164;

    // 0x180c28cfb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x444e1b1f669e05a3;

    // 0x180c28d02: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12501;

    // 0x180c28d31: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001fec47 = t977;
    *(uint8_t*)0x7fff001fec46 = t978;
    *(uint8_t*)0x7fff001fec45 = t979;
    *(uint8_t*)0x7fff001fec44 = t980;
    *(uint8_t*)0x7fff001fec43 = t981;
    *(uint8_t*)0x7fff001fec42 = t982;
    *(uint8_t*)0x7fff001fec41 = t983;
    *(uint64_t*)0x7fff001fec40 = v12052;

    // 0x180c28d5d: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001fec47 = t1005;
    *(uint8_t*)0x7fff001fec46 = t1006;
    *(uint8_t*)0x7fff001fec45 = t1007;
    *(uint8_t*)0x7fff001fec44 = t1008;
    *(uint8_t*)0x7fff001fec43 = t1009;
    *(uint8_t*)0x7fff001fec42 = t1010;
    *(uint8_t*)0x7fff001fec41 = t1011;
    *(uint64_t*)0x7fff001fec40 = v12597;

    // 0x180c28d82: mov qword ptr [rdi + r10], rdx
    *(uint8_t*)0x7fff001fec47 = t1012;
    *(uint8_t*)0x7fff001fec46 = t1013;
    *(uint8_t*)0x7fff001fec45 = t1014;
    *(uint8_t*)0x7fff001fec44 = t1015;
    *(uint8_t*)0x7fff001fec43 = t1016;
    *(uint8_t*)0x7fff001fec42 = t1017;
    *(uint8_t*)0x7fff001fec41 = t1018;
    *(uint64_t*)0x7fff001fec40 = v12093;

    // 0x180c28da7: mov qword ptr [rsi + r10], rcx
    *(uint64_t*)0x7fff001fec40 = v12078;

    // 0x180c28dcc: mov qword ptr [rdx + r10], r14
    *(uint8_t*)0x7fff001fec47 = t984;
    *(uint8_t*)0x7fff001fec46 = t985;
    *(uint8_t*)0x7fff001fec45 = t986;
    *(uint8_t*)0x7fff001fec44 = t987;
    *(uint8_t*)0x7fff001fec43 = t988;
    *(uint8_t*)0x7fff001fec42 = t989;
    *(uint8_t*)0x7fff001fec41 = t990;
    *(uint64_t*)0x7fff001fec40 = v12080;

    // 0x180c28df1: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fec47 = t1019;
    *(uint8_t*)0x7fff001fec46 = t1020;
    *(uint8_t*)0x7fff001fec45 = t1021;
    *(uint8_t*)0x7fff001fec44 = t1022;
    *(uint8_t*)0x7fff001fec43 = t1023;
    *(uint8_t*)0x7fff001fec42 = t1024;
    *(uint8_t*)0x7fff001fec41 = t1025;
    *(uint64_t*)0x7fff001fec40 = v11998;

    // 0x180c28e12: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xbb;
    *(uint8_t*)0x7fff001fed5e = 0x14;
    *(uint8_t*)0x7fff001fed5d = 0x85;
    *(uint8_t*)0x7fff001fed5c = 0x72;
    *(uint8_t*)0x7fff001fed5b = 0x8;
    *(uint8_t*)0x7fff001fed5a = 0xad;
    *(uint8_t*)0x7fff001fed59 = 0x35;
    *(uint64_t*)0x7fff001fed58 = v12797;

    // 0x180c28e36: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v12835;

    // 0x180c28e57: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc3;
    *(uint8_t*)0x7fff001fed3e = 0xc;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0xb1;
    *(uint8_t*)0x7fff001fed3b = 0xf7;
    *(uint8_t*)0x7fff001fed3a = 0xa8;
    *(uint8_t*)0x7fff001fed39 = 0xcc;
    *(uint64_t*)0x7fff001fed38 = v12873;

    // 0x180c28e7b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0xc;
    *(uint8_t*)0x7fff001fed45 = 0x85;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0xfb;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x2e;
    *(uint64_t*)0x7fff001fed40 = v12911;

    // 0x180c28e9f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc4;
    *(uint8_t*)0x7fff001fed4e = 0xec;
    *(uint8_t*)0x7fff001fed4d = 0x75;
    *(uint8_t*)0x7fff001fed4c = 0xad;
    *(uint8_t*)0x7fff001fed4b = 0xfa;
    *(uint8_t*)0x7fff001fed4a = 0xb5;
    *(uint8_t*)0x7fff001fed49 = 0x16;
    *(uint64_t*)0x7fff001fed48 = v12949;

    // 0x180c28ec3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12987;

    // 0x180c28ee4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v13025;

    // 0x180c28f05: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13063;

    // 0x180c28f19: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x3b;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0xb0;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x1d;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v10306;

    // 0x180c28f54: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13157;

    // 0x180c28f9e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13239;

    // 0x180c28fe8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v13340;

    // 0x180c28ffc: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13280;

    // 0x180c29089: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v13498;

    // 0x180c29095: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v13515;

    // 0x180c290a1: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v13532;

    // 0x180c290ad: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v13549;

    // 0x180c290b9: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v13566;

    // 0x180c290c4: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x4d;
    *(uint8_t*)0x7fff001fedee = 0xd8;
    *(uint8_t*)0x7fff001feded = 0x71;
    *(uint8_t*)0x7fff001fedec = 0xc0;
    *(uint8_t*)0x7fff001fedeb = 0x5c;
    *(uint8_t*)0x7fff001fedea = 0x8;
    *(uint8_t*)0x7fff001fede9 = 0xcf;
    *(uint64_t*)0x7fff001fede8 = v13583;

    // 0x180c29103: mov qword ptr [r13 + r11], rcx
    *(uint8_t*)0x7fff001fec47 = t1026;
    *(uint8_t*)0x7fff001fec46 = t1027;
    *(uint8_t*)0x7fff001fec45 = t1028;
    *(uint8_t*)0x7fff001fec44 = t1029;
    *(uint8_t*)0x7fff001fec43 = t1030;
    *(uint8_t*)0x7fff001fec42 = t1031;
    *(uint8_t*)0x7fff001fec41 = t1032;
    *(uint64_t*)0x7fff001fec40 = v13651;

    // 0x180c29129: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa5c4a90f46b7e812;

    // 0x180c29137: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13716;

    // 0x180c29150: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13744;

    // 0x180c29177: mov qword ptr [rdi + r11], r14
    *(uint8_t*)0x7fff001fec47 = t1033;
    *(uint8_t*)0x7fff001fec46 = t1034;
    *(uint8_t*)0x7fff001fec45 = t1035;
    *(uint8_t*)0x7fff001fec44 = t1036;
    *(uint8_t*)0x7fff001fec43 = t1037;
    *(uint8_t*)0x7fff001fec42 = t1038;
    *(uint8_t*)0x7fff001fec41 = t1039;
    *(uint64_t*)0x7fff001fec40 = v13785;

    // 0x180c291d6: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x180c291e8: mov ecx, edx
    *(bytes<0>*)<sym> = t1040;

    // 0x180c291f9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14020;

    // 0x180c29228: mov ecx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t908;

    // 0x180c2926d: mov ecx, edx
    *(bytes<0>*)<sym> = t1041;

    // 0x180c29280: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t1042;
    *(uint8_t*)0x7fff001fee16 = t1043;
    *(uint8_t*)0x7fff001fee15 = t1044;
    *(uint8_t*)0x7fff001fee14 = t1045;
    *(uint8_t*)0x7fff001fee13 = t1046;
    *(uint8_t*)0x7fff001fee12 = t1047;
    *(uint8_t*)0x7fff001fee11 = t1048;
    *(uint64_t*)0x7fff001fee10 = v14191;

    // 0x180c292af: mov ecx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t938;

    // 0x180c292c3: mov r11d, ecx
    *(bytes<0>*)<sym> = t1049;

    // 0x180c292fc: mov ecx, edx
    *(bytes<0>*)<sym> = t1050;

    // 0x180c29313: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14154;

    // 0x180c29372: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x48;
    *(uint8_t*)0x7fff001fee0e = 0x59;
    *(uint8_t*)0x7fff001fee0d = 0xee;
    *(uint8_t*)0x7fff001fee0c = 0xa0;
    *(uint8_t*)0x7fff001fee0b = 0x4f;
    *(uint8_t*)0x7fff001fee0a = 0x52;
    *(uint8_t*)0x7fff001fee09 = 0x73;
    *(uint64_t*)0x7fff001fee08 = v14475;

    // 0x180c29392: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14504;

    // 0x180c293a0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14528;

    // 0x180c293f1: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14608;

    // 0x180c293fb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14423;

    // 0x180c29421: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v14688;

    // 0x180c29440: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14727;

    // 0x180c29444: movzx eax, cl
    *(bytes<0>*)<sym> = t1051;
    *(bytes<0>*)<sym> = t1052;

    // 0x180c29475: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0xe;
    *(uint8_t*)0x7fff001fedc5 = 0x5f;
    *(uint8_t*)0x7fff001fedc4 = 0x81;
    *(uint8_t*)0x7fff001fedc3 = 0x1d;
    *(uint8_t*)0x7fff001fedc2 = 0x45;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v14776;

    // 0x180c2948e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x7f;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v14813;

    // 0x180c294b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t1053;
    *(uint8_t*)0x7fff001feda6 = t1054;
    *(uint8_t*)0x7fff001feda5 = t1055;
    *(uint8_t*)0x7fff001feda4 = t1056;
    *(uint8_t*)0x7fff001feda3 = t1057;
    *(uint8_t*)0x7fff001feda2 = t1058;
    *(uint8_t*)0x7fff001feda1 = t1059;
    *(uint64_t*)0x7fff001feda0 = v14866;

    // 0x180c294d9: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14473;

    // 0x180c294f0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1060;
    *(uint8_t*)0x7fff001fede6 = t1061;
    *(uint8_t*)0x7fff001fede5 = t1062;
    *(uint8_t*)0x7fff001fede4 = t1063;
    *(uint8_t*)0x7fff001fede3 = t1064;
    *(uint8_t*)0x7fff001fede2 = t1065;
    *(uint8_t*)0x7fff001fede1 = t1066;
    *(uint64_t*)0x7fff001fede0 = v14951;

    // 0x180c295d1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0xee;
    *(uint8_t*)0x7fff001fee44 = 0xa0;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0x73;
    *(uint64_t*)0x7fff001fee40 = v15165;

    // 0x180c295d9: mov qword ptr [r12 + 0x20], r14
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v15180;

    // 0x180c295e2: mov qword ptr [r12 + 0x18], r14
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v15193;

    // 0x180c295e7: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v15000;

    // 0x180c295f0: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v15217;

    // 0x180c295fc: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t1067;
    *(uint8_t*)0x7fff001feec6 = t1068;
    *(uint8_t*)0x7fff001feec5 = t1069;
    *(uint8_t*)0x7fff001feec4 = t1070;
    *(uint8_t*)0x7fff001feec3 = t1071;
    *(uint8_t*)0x7fff001feec2 = t1072;
    *(uint8_t*)0x7fff001feec1 = t1073;
    *(uint64_t*)0x7fff001feec0 = v15230;

    // 0x180c29608: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t1074;
    *(uint8_t*)0x7fff001feee6 = t1075;
    *(uint8_t*)0x7fff001feee5 = t1076;
    *(uint8_t*)0x7fff001feee4 = t1077;
    *(uint8_t*)0x7fff001feee3 = t1078;
    *(uint8_t*)0x7fff001feee2 = t1079;
    *(uint8_t*)0x7fff001feee1 = t1080;
    *(uint64_t*)0x7fff001feee0 = v15243;

    // 0x180c29610: mov qword ptr [r12 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t1081;
    *(uint8_t*)0x7fff001feefe = t1082;
    *(uint8_t*)0x7fff001feefd = t1083;
    *(uint8_t*)0x7fff001feefc = t1084;
    *(uint8_t*)0x7fff001feefb = t1085;
    *(uint8_t*)0x7fff001feefa = t1086;
    *(uint8_t*)0x7fff001feef9 = t1087;
    *(uint64_t*)0x7fff001feef8 = v15008;

    // 0x180c29618: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15070;

    // 0x180c29620: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t1088;
    *(uint8_t*)0x7fff001fef0e = t1089;
    *(uint8_t*)0x7fff001fef0d = t1090;
    *(uint8_t*)0x7fff001fef0c = t1091;
    *(uint8_t*)0x7fff001fef0b = t1092;
    *(uint8_t*)0x7fff001fef0a = t1093;
    *(uint8_t*)0x7fff001fef09 = t1094;
    *(uint64_t*)0x7fff001fef08 = v15092;

    // 0x180c29628: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t1095;
    *(uint8_t*)0x7fff001fef66 = t1096;
    *(uint8_t*)0x7fff001fef65 = t1097;
    *(uint8_t*)0x7fff001fef64 = t1098;
    *(uint8_t*)0x7fff001fef63 = t1099;
    *(uint8_t*)0x7fff001fef62 = t1100;
    *(uint8_t*)0x7fff001fef61 = t1101;
    *(uint64_t*)0x7fff001fef60 = v14841;

    // 0x180c29635: movzx eax, dl
    *(bytes<0>*)<sym> = t1102;
    *(bytes<0>*)<sym> = t1103;

    // 0x180c29638: and eax, esi
    *(bytes<0>*)<sym> = t1104;

    // 0x180c29650: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t1105;
    *(uint8_t*)0x7fff001fef8e = t1106;
    *(uint8_t*)0x7fff001fef8d = t1107;
    *(uint8_t*)0x7fff001fef8c = t1108;
    *(uint8_t*)0x7fff001fef8b = t1109;
    *(uint8_t*)0x7fff001fef8a = t1110;
    *(uint8_t*)0x7fff001fef89 = t1111;
    *(uint64_t*)0x7fff001fef88 = v15352;

    // 0x180c29658: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t1112;
    *(uint8_t*)0x7fff001fef86 = t1113;
    *(uint8_t*)0x7fff001fef85 = t1114;
    *(uint8_t*)0x7fff001fef84 = t1115;
    *(uint8_t*)0x7fff001fef83 = t1116;
    *(uint8_t*)0x7fff001fef82 = t1117;
    *(uint8_t*)0x7fff001fef81 = t1118;
    *(uint64_t*)0x7fff001fef80 = v15344;

    // 0x180c29702: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v15539;

    // 0x180c2977f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15678;

    // 0x180c29789: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15697;

    // 0x180c29791: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v15697;

    // 0x180c29799: mov qword ptr [r12 + 0x1a8], r15
    *(uint64_t*)0x7fff001fefe8 = v15111;

    // 0x180c297d1: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v15771;

    // 0x1803f5000: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803f5005;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t1119;

    // 0x1803f500d: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1803f5012;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t1120;
    *(uint8_t*)0x7fff001feff6 = t1121;
    *(uint8_t*)0x7fff001feff5 = t1122;
    *(uint8_t*)0x7fff001feff4 = t1123;
    *(uint8_t*)0x7fff001feff3 = t1124;
    *(uint8_t*)0x7fff001feff2 = t1125;
    *(uint8_t*)0x7fff001feff1 = t1126;
    *(uint64_t*)0x7fff001feff0 = v15970;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t1127;
    *(uint8_t*)0x7fff001fefee = t1128;
    *(uint8_t*)0x7fff001fefed = t1129;
    *(uint8_t*)0x7fff001fefec = t1130;
    *(uint8_t*)0x7fff001fefeb = t1131;
    *(uint8_t*)0x7fff001fefea = t1132;
    *(uint8_t*)0x7fff001fefe9 = t1133;
    *(uint64_t*)0x7fff001fefe8 = v15974;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1134;
    *(uint8_t*)0x7fff001fefe6 = t1135;
    *(uint8_t*)0x7fff001fefe5 = t1136;
    *(uint8_t*)0x7fff001fefe4 = t1137;
    *(uint8_t*)0x7fff001fefe3 = t1138;
    *(uint8_t*)0x7fff001fefe2 = t1139;
    *(uint8_t*)0x7fff001fefe1 = t1140;
    *(uint64_t*)0x7fff001fefe0 = v15990;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t1141;
    *(uint8_t*)0x7fff001fefde = t1142;
    *(uint8_t*)0x7fff001fefdd = t1143;
    *(uint8_t*)0x7fff001fefdc = t1144;
    *(uint8_t*)0x7fff001fefdb = t1145;
    *(uint8_t*)0x7fff001fefda = t1146;
    *(uint8_t*)0x7fff001fefd9 = t1147;
    *(uint64_t*)0x7fff001fefd8 = v15948;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t1148;
    *(uint8_t*)0x7fff001fefd6 = t1149;
    *(uint8_t*)0x7fff001fefd5 = t1150;
    *(uint8_t*)0x7fff001fefd4 = t1151;
    *(uint8_t*)0x7fff001fefd3 = t1152;
    *(uint8_t*)0x7fff001fefd2 = t1153;
    *(uint8_t*)0x7fff001fefd1 = t1154;
    *(uint64_t*)0x7fff001fefd0 = v16005;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t1155;
    *(uint8_t*)0x7fff001fefce = t1156;
    *(uint8_t*)0x7fff001fefcd = t1157;
    *(uint8_t*)0x7fff001fefcc = t1158;
    *(uint8_t*)0x7fff001fefcb = t1159;
    *(uint8_t*)0x7fff001fefca = t1160;
    *(uint8_t*)0x7fff001fefc9 = t1161;
    *(uint64_t*)0x7fff001fefc8 = v15982;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a6113: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
