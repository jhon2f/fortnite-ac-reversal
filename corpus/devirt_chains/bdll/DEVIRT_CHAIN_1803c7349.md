# Devirtualized pseudocode — chain bdll_1803c7349

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c7349` |
| seed | `0x8ebf8a898d0d6abd` |
| insns_emulated | `1799` |
| expected_insns | `1705` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1581 |
| raw mem_writes | 1919 |
| stmts after lifting | 3500 |
| constant-only writes before fold | 1840 |
| constant-only writes after fold  | 1840 |
| byte-stores coalesced | 200 |
| stmts killed by DCE | 1198 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = (v2818 - v2816)
    t2 = (v2983 ^ v2981)
    t3 = (v2985 * v2981)
    t4 = (v2996 >> 0x3c)
    t5 = (v3005 >> 0x20)
    t6 = (v3007 >> (zext<64>(extract<7:0>(v2998)) & 0x3f))
    t7 = (v3014 ^ v2992)
    t8 = (v2816 ^ v3028)
    t9 = (v3032 * v3028)
   t10 = (v3043 >> 0x3c)
   t11 = (v3052 >> 0x20)
   t12 = (v3054 >> (zext<64>(extract<7:0>(v3045)) & 0x3f))
   t13 = (v3021 * v2981)
   t14 = (v3061 ^ v3039)
   t15 = (v3072 * v3028)
   t16 = (v3085 ^ v3083)
   t17 = (v3098 * v3083)
   t18 = (v3109 >> 0x3c)
   t19 = (v3118 >> 0x20)
   t20 = (v3120 >> (zext<64>(extract<7:0>(v3111)) & 0x3f))
   t21 = (v3127 ^ v3105)
   t22 = (v3030 ^ v3141)
   t23 = (v3143 * v3141)
   t24 = (v3154 >> 0x3c)
   t25 = (v3163 >> 0x20)
   t26 = (v3165 >> (zext<64>(extract<7:0>(v3156)) & 0x3f))
   t27 = (v3134 * v3083)
   t28 = (v3172 ^ v3150)
   t29 = (v3183 * v3141)
   t30 = (v3079 ^ v3068)
   t31 = (v3179 ^ v3068)
   t32 = (v3190 ^ v3068)
   t33 = (v3226 ^ v3219)
   t34 = (v3239 ^ v3212)
   t35 = (v3252 ^ v3205)
   t36 = (v3269 ^ v3267)
   t37 = (v3271 * v3267)
   t38 = (v3282 >> 0x3c)
   t39 = (v3291 >> 0x20)
   t40 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
   t41 = (v3309 ^ v3307)
   t42 = (v3311 * v3307)
   t43 = (v3322 >> 0x3c)
   t44 = (v3331 >> 0x20)
   t45 = (v3333 >> (zext<64>(extract<7:0>(v3324)) & 0x3f))
   t46 = (v3300 ^ v3278)
   t47 = (v3347 * v3267)
   t48 = (v3340 ^ v3318)
   t49 = (v3358 * v3307)
   t50 = (v3365 ^ v3354)
   t51 = (v3376 ^ v3369)
   t52 = (v3387 ^ v3385)
   t53 = (v3400 * v3385)
   t54 = (v3411 >> 0x3c)
   t55 = (v3420 >> 0x20)
   t56 = (v3422 >> (zext<64>(extract<7:0>(v3413)) & 0x3f))
   t57 = (v3429 ^ v3407)
   t58 = (v3436 * v3385)
   t59 = (v3443 ^ v3354)
   t60 = (v3465 ^ v3458)
   t61 = (v3467 | v3378)
   t62 = concat(extract<63:8>(v3378), ((v3499 == 1) ? 0x1 : 0x0))
   t63 = (v3265 ^ v3503)
   t64 = (v3505 * v3503)
   t65 = (v3516 >> 0x3c)
   t66 = (v3525 >> 0x20)
   t67 = (v3527 >> (zext<64>(extract<7:0>(v3518)) & 0x3f))
   t68 = (v3534 ^ v3512)
   t69 = (v3541 * v3503)
   t70 = concat(extract<63:8>(v3378), 0x0)
   t71 = (v3548 ^ v3354)
   t72 = concat(0x0, ((v3574 == 1) ? 0x1 : 0x0))
   t73 = (v3254 | v3241)
   t74 = (v3600 | v3228)
   t75 = concat(extract<63:8>(v3512), ((v3658 == 0) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v3512), (((v3658 == 0) ? 0x1 : 0x0) | 0x1))
   t77 = concat(extract<63:8>(v3512), ((((v3658 == 0) ? 0x1 : 0x0) | 0x1) & 0x93))
   t78 = zext<?>(v3677)
   t79 = (v3687 * v3680)
   t80 = (v3693 + v3689)
   t81 = (v3703 * v3680)
   t82 = (v3695 * v2048)
   t83 = (v3726 + v3705)
   t84 = (v3728 * v2049)
   t85 = (v3953 & v3949)
   t86 = (0x10 + v3951)
   t87 = (v3962 & v3949)
   t88 = (v3989 >> 0x23)
   t89 = zext<?>(v4006)
   t90 = (v4007 << 0x23)
   t91 = (v4015 | v3964)
   t92 = (v4022 - v3907)
   t93 = (v4029 - v3985)
   t94 = (v5246 ^ v5242)
   t95 = (v5248 * v5242)
   t96 = (v5259 >> 0x3c)
   t97 = (v5268 >> 0x20)
   t98 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
   t99 = (v5286 ^ v5284)
  t100 = (v5288 * v5284)
  t101 = (v5299 >> 0x3c)
  t102 = (v5308 >> 0x20)
  t103 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
  t104 = (v5277 ^ v5255)
  t105 = (v5324 * v5242)
  t106 = (v5317 ^ v5295)
  t107 = (v5335 * v5284)
  t108 = (v5331 ^ v5342)
  t109 = (v5353 + v5346)
  t110 = (v5376 ^ v5374)
  t111 = (v5378 * v5374)
  t112 = (v5389 >> 0x3c)
  t113 = (v5398 >> 0x20)
  t114 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t115 = (v5407 ^ v5385)
  t116 = (v5414 * v5374)
  t117 = (v5421 ^ v5342)
  t118 = (v5432 ^ v5425)
  t119 = (v5443 ^ v5441)
  t120 = (v5445 * v5441)
  t121 = (v5456 >> 0x3c)
  t122 = (v5465 >> 0x20)
  t123 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
  t124 = (v5474 ^ v5452)
  t125 = (v5481 * v5441)
  t126 = (v5488 ^ v5342)
  t127 = (v5499 ^ v5492)
  t128 = (v5501 | v5434)
  t129 = concat(0x0, ((v5543 == 1) ? 0x1 : 0x0))
  t130 = (v5553 ^ v5551)
  t131 = (v5557 * v5551)
  t132 = (v5568 >> 0x3c)
  t133 = (v5577 >> 0x20)
  t134 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
  t135 = (v5586 ^ v5564)
  t136 = (v5778 * v5551)
  t137 = (v5785 ^ v5342)
  t138 = concat(0x0, ((v5811 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5947)
  t140 = (v5948 * v5355)
  t141 = (v6085 - v5995)
  t142 = (v6087 + 0x57625)
  t143 = (v5995 + v6384)
  t144 = (v5995 + v6103)
  t145 = (v6377 - v6399)
  t146 = (v6417 ^ v6415)
  t147 = (v6419 * v6415)
  t148 = (v6430 >> 0x3c)
  t149 = (v6439 >> 0x20)
  t150 = (v6441 >> (zext<64>(extract<7:0>(v6432)) & 0x3f))
  t151 = (v6455 + v6407)
  t152 = (v6448 ^ v6426)
  t153 = (v6465 * v6415)
  t154 = (v6472 ^ v3068)
  t155 = (v6537 - v6529)
  t156 = (v6564 - v6529)
  t157 = (v6582 + v6574)
  t158 = concat(0x9b67d0, ((v3246 == 1) ? 0x1 : 0x0))
  t159 = concat(0x9b67d0, (((v3246 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0)))
  t160 = concat(0x9b67d0, ((((v3246 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0)) & ((v3233 == 1) ? 0x1 : 0x0)))
  t161 = (v6610 ^ v6608)
  t162 = (v6612 * v6608)
  t163 = (v6623 >> 0x3c)
  t164 = (v6632 >> 0x20)
  t165 = (v6634 >> (zext<64>(extract<7:0>(v6625)) & 0x3f))
  t166 = zext<?>(v6649)
  t167 = (v6667 - v6529)
  t168 = (v6641 ^ v6619)
  t169 = (v6685 * v6608)
  t170 = (v6692 ^ v3354)
  t171 = (v6696 - v6529)
  t172 = (v6741 + v6733)
  t173 = (v6103 + v6386)
  t174 = (v6775 + v6789)
  t175 = (v6820 - v6822)
  t176 = (v6897 - v6881)
  t177 = (v6899 - v6893)
  t178 = (v6928 + v6822)
  t179 = (v6992 - v6990)
  t180 = (v7182 - v7184)
  t181 = (v7194 + v7184)
  t182 = (v7252 - v7254)
  t183 = (v7264 + v7254)
  t184 = (v7287 - v7289)
  t185 = (v7299 + v7289)
  t186 = (v7322 - v7324)
  t187 = (v7334 + v7324)
  t188 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v3246 == 1) ? 0x1 : 0x0) & ((v3233 == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, ((((v3246 == 1) ? 0x1 : 0x0) & ((v3233 == 1) ? 0x1 : 0x0)) & ((v3259 == 1) ? 0x1 : 0x0)))
  t191 = zext<?>(v7692)
  t192 = (v8023 + v6476)
  t193 = (v8063 + v8061)
  t194 = (v8118 + v6386)
  t195 = (v8259 + v6799)
  t196 = (v8435 & v8433)
  t197 = (v8444 & v8433)
  t198 = (v8323 >> 0x26)
  t199 = zext<?>(v8490)
  t200 = (v8491 << 0x26)
  t201 = (v8499 | v8457)
  t202 = (v8540 ^ v8536)
  t203 = (v8542 * v8536)
  t204 = (v8553 >> 0x3c)
  t205 = (v8562 >> 0x20)
  t206 = (v8564 >> (zext<64>(extract<7:0>(v8555)) & 0x3f))
  t207 = (v8571 ^ v8549)
  t208 = (v8578 * v8536)
  t209 = (v8591 ^ v8589)
  t210 = (v8595 * v8589)
  t211 = (v8606 >> 0x3c)
  t212 = (v8615 >> 0x20)
  t213 = (v8617 >> (zext<64>(extract<7:0>(v8608)) & 0x3f))
  t214 = (v8624 ^ v8602)
  t215 = (v8631 * v8589)
  t216 = (v8638 ^ v8585)
  t217 = (v8649 ^ v8642)
  t218 = (v8671 ^ v8669)
  t219 = (v8686 * v8669)
  t220 = (v8697 >> 0x3c)
  t221 = (v8706 >> 0x20)
  t222 = (v8708 >> (zext<64>(extract<7:0>(v8699)) & 0x3f))
  t223 = (v8715 ^ v8693)
  t224 = (v8722 * v8669)
  t225 = (v8729 ^ v8585)
  t226 = (v8755 ^ v8753)
  t227 = (v8757 * v8753)
  t228 = (v8768 >> 0x3c)
  t229 = (v8777 >> 0x20)
  t230 = (v8779 >> (zext<64>(extract<7:0>(v8770)) & 0x3f))
  t231 = (v8793 ^ v8746)
  t232 = (v8786 ^ v8764)
  t233 = (v8813 * v8753)
  t234 = (v8820 ^ v8733)
  t235 = (v8871 ^ v8824)
  t236 = concat(extract<63:8>(v8673), 0x0)
  t237 = (v9271 + v9252)
  t238 = (v9307 | v8873)
  t239 = (v9309 | v8795)
  t240 = concat(extract<63:8>(v9316), ((v9321 == 0) ? 0x1 : 0x0))
  t241 = concat(extract<63:8>(v9316), (((v9321 == 0) ? 0x1 : 0x0) & 0x92))
  t242 = zext<?>(v9340)
  t243 = (v9350 * v9343)
  t244 = (v9356 + v9352)
  t245 = (v9902 ^ v9898)
  t246 = (v9904 * v9898)
  t247 = (v9915 >> 0x3c)
  t248 = (v9924 >> 0x20)
  t249 = (v9926 >> (zext<64>(extract<7:0>(v9917)) & 0x3f))
  t250 = (v9942 ^ v9940)
  t251 = (v9944 * v9940)
  t252 = (v9955 >> 0x3c)
  t253 = (v9964 >> 0x20)
  t254 = (v9966 >> (zext<64>(extract<7:0>(v9957)) & 0x3f))
  t255 = (v9933 ^ v9911)
  t256 = (v9980 * v9898)
  t257 = (v9973 ^ v9951)
  t258 = (v9991 * v9940)
  t259 = (v9998 ^ v9987)
  t260 = (v10009 + v10002)
  t261 = (v10021 ^ v10019)
  t262 = (v10023 * v10019)
  t263 = (v10034 >> 0x3c)
  t264 = (v10043 >> 0x20)
  t265 = (v10045 >> (zext<64>(extract<7:0>(v10036)) & 0x3f))
  t266 = (v10052 ^ v10030)
  t267 = (v10059 * v10019)
  t268 = (v10066 ^ v9987)
  t269 = (v10077 ^ v10070)
  t270 = (v10088 ^ v10086)
  t271 = (v10101 * v10086)
  t272 = (v10112 >> 0x3c)
  t273 = (v10121 >> 0x20)
  t274 = (v10123 >> (zext<64>(extract<7:0>(v10114)) & 0x3f))
  t275 = (v10130 ^ v10108)
  t276 = (v10137 * v10086)
  t277 = (v10144 ^ v9987)
  t278 = (v10155 ^ v10148)
  t279 = (v10157 | v10079)
  t280 = concat(0x0, ((v10176 == 1) ? 0x1 : 0x0))
  t281 = (v10182 ^ v10180)
  t282 = (v10184 * v10180)
  t283 = (v10195 >> 0x3c)
  t284 = (v10204 >> 0x20)
  t285 = (v10206 >> (zext<64>(extract<7:0>(v10197)) & 0x3f))
  t286 = (v10213 ^ v10191)
  t287 = (v10220 * v10180)
  t288 = (v10227 ^ v9987)
  t289 = concat(0x0, ((v10253 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v10257)
  t291 = (v10258 * v10011)
  t292 = (v10269 | v8651)
  t293 = (v10302 - v10265)
  t294 = (v10304 + 0x2e29e)
  t295 = (v10271 | v8873)
  t296 = concat(0x0, ((v10338 == 1) ? 0x1 : 0x0))
  t297 = (v10384 ^ v10382)
  t298 = (v10386 * v10382)
  t299 = (v10397 >> 0x3c)
  t300 = (v10406 >> 0x20)
  t301 = (v10408 >> (zext<64>(extract<7:0>(v10399)) & 0x3f))
  t302 = zext<?>(v10424)
  t303 = (v10415 ^ v10393)
  t304 = (v10443 * v10382)
  t305 = (v10450 ^ v8585)
  t306 = (v10320 + v10265)
  t307 = (v10480 - v10472)
  t308 = (v10530 + v10482)
  t309 = (v10532 * v10425)
  t310 = (v10472 + v10540)
  t311 = (v10546 - v10544)
  t312 = (v10571 - v10472)
  t313 = (v10599 - v10540)
  t314 = (v10623 + v10615)
  t315 = (v10544 + v9616)
  t316 = (v10649 + v10641)
  t317 = (v10688 - v10684)
  t318 = (v10717 - v10721)
  t319 = (v10723 + v10710)
  t320 = (v10739 + v10731)
  t321 = (v10763 - v10765)
  t322 = (v10775 + v10765)
  t323 = (v10789 - v10781)
  t324 = (v10791 * v10799)
  t325 = (v10807 - v10781)
  t326 = (v10781 + v10801)
  t327 = (v10830 - v10801)
  t328 = (v10854 + v10846)
  t329 = (v10928 * v10946)
  t330 = (v10690 * v10799)
  t331 = (v10822 - v10976)
  t332 = (v10988 + v10980)
  t333 = (v10698 + v10976)
  t334 = (v11006 + v10998)
  t335 = (v11067 - v11069)
  t336 = (v10946 | v10779)
  t337 = (v11126 * v11111)
  t338 = (v11119 * v11158)
  t339 = -(v11189)
  t340 = (v11199 | v10779)
  t341 = (v11201 * v11191)
  t342 = zext<?>(v11266)
  t343 = (v11267 ^ v11225)
  t344 = (v11271 - v11189)
  t345 = (v11278 - v11208)
  t346 = (v11298 + v11189)
  t347 = (v11372 + v11370)
  t348 = (v11244 - v11374)
  t349 = (v11392 + v11382)
  t350 = (v11402 + v11390)
  t351 = (v11370 + v11443)
  t352 = (v11453 + v11445)
  t353 = (v11496 * v10799)
  t354 = (v11490 - v11504)
  t355 = (v11516 + v11508)
  t356 = (v11530 + v11504)
  t357 = (v11554 + v11546)
  t358 = (v11556 + v10663)
  t359 = (v11720 * v11718)
  t360 = (v11726 >> 0x20)
  t361 = (v11735 >> 0x3c)
  t362 = (v11728 >> (zext<64>(extract<7:0>(v11737)) & 0x3f))
  t363 = (v11744 ^ v11722)
  t364 = (v11751 * v11718)
  t365 = (v11758 ^ v11606)
  t366 = (v11769 * v11762)
  t367 = (v11775 ^ v11771)
  t368 = (v11784 * v11762)
  t369 = (v11790 ^ v11786)
  t370 = (v11799 * v11762)
  t371 = (v11805 ^ v11801)
  t372 = (v11824 * v11716)
  t373 = extract<127:64>((zext<?>(v11824) * zext<?>(v11716)))
  t374 = extract<63:0>(bvudiv(concat(v11827, v11826), zext<?>(v11714)))
  t375 = extract<63:0>(bvurem(concat(v11827, v11826), zext<?>(v11714)))
  t376 = extract<63:56>(v2059)
  t377 = extract<55:48>(v2059)
  t378 = extract<47:40>(v2059)
  t379 = extract<39:32>(v2059)
  t380 = extract<31:24>(v2059)
  t381 = extract<23:16>(v2059)
  t382 = extract<15:8>(v2059)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2054)
  t419 = extract<55:48>(v2054)
  t420 = extract<47:40>(v2054)
  t421 = extract<39:32>(v2054)
  t422 = extract<31:24>(v2054)
  t423 = extract<23:16>(v2054)
  t424 = extract<15:8>(v2054)
  t425 = extract<63:56>(v2051)
  t426 = extract<55:48>(v2051)
  t427 = extract<47:40>(v2051)
  t428 = extract<39:32>(v2051)
  t429 = extract<31:24>(v2051)
  t430 = extract<23:16>(v2051)
  t431 = extract<15:8>(v2051)
  t432 = extract<63:56>(v2247)
  t433 = extract<55:48>(v2247)
  t434 = extract<47:40>(v2247)
  t435 = extract<39:32>(v2247)
  t436 = extract<31:24>(v2247)
  t437 = extract<23:16>(v2247)
  t438 = extract<15:8>(v2247)
  t439 = extract<63:56>(v2058)
  t440 = extract<55:48>(v2058)
  t441 = extract<47:40>(v2058)
  t442 = extract<39:32>(v2058)
  t443 = extract<31:24>(v2058)
  t444 = extract<23:16>(v2058)
  t445 = extract<15:8>(v2058)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = extract<63:56>(v2910)
  t461 = extract<55:48>(v2910)
  t462 = extract<47:40>(v2910)
  t463 = extract<39:32>(v2910)
  t464 = extract<31:24>(v2910)
  t465 = extract<23:16>(v2910)
  t466 = extract<15:8>(v2910)
  t467 = extract<63:56>(v3030)
  t468 = extract<55:48>(v3030)
  t469 = extract<47:40>(v3030)
  t470 = extract<39:32>(v3030)
  t471 = extract<31:24>(v3030)
  t472 = extract<23:16>(v3030)
  t473 = extract<15:8>(v3030)
  t474 = extract<63:56>(v3068)
  t475 = extract<55:48>(v3068)
  t476 = extract<47:40>(v3068)
  t477 = extract<39:32>(v3068)
  t478 = extract<31:24>(v3068)
  t479 = extract<23:16>(v3068)
  t480 = extract<15:8>(v3068)
  t481 = ((v3233 == 1) ? 0x1 : 0x0)
  t482 = ((v3246 == 1) ? 0x1 : 0x0)
  t483 = ((v3259 == 1) ? 0x1 : 0x0)
  t484 = extract<63:56>(v3265)
  t485 = extract<55:48>(v3265)
  t486 = extract<47:40>(v3265)
  t487 = extract<39:32>(v3265)
  t488 = extract<31:24>(v3265)
  t489 = extract<23:16>(v3265)
  t490 = extract<15:8>(v3265)
  t491 = extract<63:56>(v3354)
  t492 = extract<55:48>(v3354)
  t493 = extract<47:40>(v3354)
  t494 = extract<39:32>(v3354)
  t495 = extract<31:24>(v3354)
  t496 = extract<23:16>(v3354)
  t497 = extract<15:8>(v3354)
  t498 = (v3559 - v3566)
  t499 = ((((v3658 == 0) ? 0x1 : 0x0) | 0x1) & 0x93)
  t500 = zext<?>(v3676)
  t501 = extract<63:56>(v3711)
  t502 = extract<55:48>(v3711)
  t503 = extract<47:40>(v3711)
  t504 = extract<39:32>(v3711)
  t505 = extract<31:24>(v3711)
  t506 = extract<23:16>(v3711)
  t507 = extract<15:8>(v3711)
  t508 = extract<63:56>(v3736)
  t509 = extract<55:48>(v3736)
  t510 = extract<47:40>(v3736)
  t511 = extract<39:32>(v3736)
  t512 = extract<31:24>(v3736)
  t513 = extract<23:16>(v3736)
  t514 = extract<15:8>(v3736)
  t515 = (v3964 - v3955)
  t516 = (extract<31:0>(v3991) + zext<?>(v4000))
  t517 = extract<63:56>(v5355)
  t518 = extract<55:48>(v5355)
  t519 = extract<47:40>(v5355)
  t520 = extract<39:32>(v5355)
  t521 = extract<31:24>(v5355)
  t522 = extract<23:16>(v5355)
  t523 = extract<15:8>(v5355)
  t524 = extract<63:56>(v5623)
  t525 = extract<55:48>(v5623)
  t526 = extract<47:40>(v5623)
  t527 = extract<39:32>(v5623)
  t528 = extract<31:24>(v5623)
  t529 = extract<23:16>(v5623)
  t530 = extract<15:8>(v5623)
  t531 = extract<63:56>(v5636)
  t532 = extract<55:48>(v5636)
  t533 = extract<47:40>(v5636)
  t534 = extract<39:32>(v5636)
  t535 = extract<31:24>(v5636)
  t536 = extract<23:16>(v5636)
  t537 = extract<15:8>(v5636)
  t538 = extract<63:56>(v5649)
  t539 = extract<55:48>(v5649)
  t540 = extract<47:40>(v5649)
  t541 = extract<39:32>(v5649)
  t542 = extract<31:24>(v5649)
  t543 = extract<23:16>(v5649)
  t544 = extract<15:8>(v5649)
  t545 = extract<63:56>(v5675)
  t546 = extract<55:48>(v5675)
  t547 = extract<47:40>(v5675)
  t548 = extract<39:32>(v5675)
  t549 = extract<31:24>(v5675)
  t550 = extract<23:16>(v5675)
  t551 = extract<15:8>(v5675)
  t552 = extract<63:56>(v5688)
  t553 = extract<55:48>(v5688)
  t554 = extract<47:40>(v5688)
  t555 = extract<39:32>(v5688)
  t556 = extract<31:24>(v5688)
  t557 = extract<23:16>(v5688)
  t558 = extract<15:8>(v5688)
  t559 = (v5789 - v5796)
  t560 = (extract<31:0>(v5945) & extract<31:0>(v5549))
  t561 = extract<63:56>(v6386)
  t562 = extract<55:48>(v6386)
  t563 = extract<47:40>(v6386)
  t564 = extract<39:32>(v6386)
  t565 = extract<31:24>(v6386)
  t566 = extract<23:16>(v6386)
  t567 = extract<15:8>(v6386)
  t568 = extract<63:56>(v6476)
  t569 = extract<55:48>(v6476)
  t570 = extract<47:40>(v6476)
  t571 = extract<39:32>(v6476)
  t572 = extract<31:24>(v6476)
  t573 = extract<23:16>(v6476)
  t574 = extract<15:8>(v6476)
  t575 = ((((v3246 == 1) ? 0x1 : 0x0) & ((v3259 == 1) ? 0x1 : 0x0)) & ((v3233 == 1) ? 0x1 : 0x0))
  t576 = zext<?>(v6648)
  t577 = extract<63:56>(v6799)
  t578 = extract<55:48>(v6799)
  t579 = extract<47:40>(v6799)
  t580 = extract<39:32>(v6799)
  t581 = extract<31:24>(v6799)
  t582 = extract<23:16>(v6799)
  t583 = extract<15:8>(v6799)
  t584 = extract<63:56>(v6807)
  t585 = extract<55:48>(v6807)
  t586 = extract<47:40>(v6807)
  t587 = extract<39:32>(v6807)
  t588 = extract<31:24>(v6807)
  t589 = extract<23:16>(v6807)
  t590 = extract<15:8>(v6807)
  t591 = extract<63:56>(v6932)
  t592 = extract<55:48>(v6932)
  t593 = extract<47:40>(v6932)
  t594 = extract<39:32>(v6932)
  t595 = extract<31:24>(v6932)
  t596 = extract<23:16>(v6932)
  t597 = extract<15:8>(v6932)
  t598 = extract<63:56>(v6964)
  t599 = extract<55:48>(v6964)
  t600 = extract<47:40>(v6964)
  t601 = extract<39:32>(v6964)
  t602 = extract<31:24>(v6964)
  t603 = extract<23:16>(v6964)
  t604 = extract<15:8>(v6964)
  t605 = extract<63:56>(v6977)
  t606 = extract<55:48>(v6977)
  t607 = extract<47:40>(v6977)
  t608 = extract<39:32>(v6977)
  t609 = extract<31:24>(v6977)
  t610 = extract<23:16>(v6977)
  t611 = extract<15:8>(v6977)
  t612 = extract<63:56>(v7008)
  t613 = extract<55:48>(v7008)
  t614 = extract<47:40>(v7008)
  t615 = extract<39:32>(v7008)
  t616 = extract<31:24>(v7008)
  t617 = extract<23:16>(v7008)
  t618 = extract<15:8>(v7008)
  t619 = extract<63:56>(v7198)
  t620 = extract<55:48>(v7198)
  t621 = extract<47:40>(v7198)
  t622 = extract<39:32>(v7198)
  t623 = extract<31:24>(v7198)
  t624 = extract<23:16>(v7198)
  t625 = extract<15:8>(v7198)
  t626 = extract<63:56>(v7268)
  t627 = extract<55:48>(v7268)
  t628 = extract<47:40>(v7268)
  t629 = extract<39:32>(v7268)
  t630 = extract<31:24>(v7268)
  t631 = extract<23:16>(v7268)
  t632 = extract<15:8>(v7268)
  t633 = extract<63:56>(v7303)
  t634 = extract<55:48>(v7303)
  t635 = extract<47:40>(v7303)
  t636 = extract<39:32>(v7303)
  t637 = extract<31:24>(v7303)
  t638 = extract<23:16>(v7303)
  t639 = extract<15:8>(v7303)
  t640 = extract<63:56>(v7338)
  t641 = extract<55:48>(v7338)
  t642 = extract<47:40>(v7338)
  t643 = extract<39:32>(v7338)
  t644 = extract<31:24>(v7338)
  t645 = extract<23:16>(v7338)
  t646 = extract<15:8>(v7338)
  t647 = extract<63:56>(v7638)
  t648 = extract<55:48>(v7638)
  t649 = extract<47:40>(v7638)
  t650 = extract<39:32>(v7638)
  t651 = extract<31:24>(v7638)
  t652 = extract<23:16>(v7638)
  t653 = extract<15:8>(v7638)
  t654 = ((((v3246 == 1) ? 0x1 : 0x0) & ((v3233 == 1) ? 0x1 : 0x0)) & ((v3259 == 1) ? 0x1 : 0x0))
  t655 = zext<?>(v7691)
  t656 = extract<63:56>(v7853)
  t657 = extract<55:48>(v7853)
  t658 = extract<47:40>(v7853)
  t659 = extract<39:32>(v7853)
  t660 = extract<31:24>(v7853)
  t661 = extract<23:16>(v7853)
  t662 = extract<15:8>(v7853)
  t663 = extract<63:56>(v7882)
  t664 = extract<55:48>(v7882)
  t665 = extract<47:40>(v7882)
  t666 = extract<39:32>(v7882)
  t667 = extract<31:24>(v7882)
  t668 = extract<23:16>(v7882)
  t669 = extract<15:8>(v7882)
  t670 = extract<63:56>(v8126)
  t671 = extract<55:48>(v8126)
  t672 = extract<47:40>(v8126)
  t673 = extract<39:32>(v8126)
  t674 = extract<31:24>(v8126)
  t675 = extract<23:16>(v8126)
  t676 = extract<15:8>(v8126)
  t677 = extract<63:56>(v8283)
  t678 = extract<55:48>(v8283)
  t679 = extract<47:40>(v8283)
  t680 = extract<39:32>(v8283)
  t681 = extract<31:24>(v8283)
  t682 = extract<23:16>(v8283)
  t683 = extract<15:8>(v8283)
  t684 = extract<63:56>(v8323)
  t685 = extract<55:48>(v8323)
  t686 = extract<47:40>(v8323)
  t687 = extract<39:32>(v8323)
  t688 = extract<31:24>(v8323)
  t689 = extract<23:16>(v8323)
  t690 = extract<15:8>(v8323)
  t691 = extract<31:0>(v8473)
  t692 = extract<63:56>(v8506)
  t693 = extract<55:48>(v8506)
  t694 = extract<47:40>(v8506)
  t695 = extract<39:32>(v8506)
  t696 = extract<31:24>(v8506)
  t697 = extract<23:16>(v8506)
  t698 = extract<15:8>(v8506)
  t699 = extract<63:56>(v8651)
  t700 = extract<55:48>(v8651)
  t701 = extract<47:40>(v8651)
  t702 = extract<39:32>(v8651)
  t703 = extract<31:24>(v8651)
  t704 = extract<23:16>(v8651)
  t705 = extract<15:8>(v8651)
  t706 = extract<63:56>(v8593)
  t707 = extract<55:48>(v8593)
  t708 = extract<47:40>(v8593)
  t709 = extract<39:32>(v8593)
  t710 = extract<31:24>(v8593)
  t711 = extract<23:16>(v8593)
  t712 = extract<15:8>(v8593)
  t713 = extract<63:56>(v8585)
  t714 = extract<55:48>(v8585)
  t715 = extract<47:40>(v8585)
  t716 = extract<39:32>(v8585)
  t717 = extract<31:24>(v8585)
  t718 = extract<23:16>(v8585)
  t719 = extract<15:8>(v8585)
  t720 = extract<63:56>(v8795)
  t721 = extract<55:48>(v8795)
  t722 = extract<47:40>(v8795)
  t723 = extract<39:32>(v8795)
  t724 = extract<31:24>(v8795)
  t725 = extract<23:16>(v8795)
  t726 = extract<15:8>(v8795)
  t727 = extract<63:56>(v8873)
  t728 = extract<55:48>(v8873)
  t729 = extract<47:40>(v8873)
  t730 = extract<39:32>(v8873)
  t731 = extract<31:24>(v8873)
  t732 = extract<23:16>(v8873)
  t733 = extract<15:8>(v8873)
  t734 = extract<63:56>(v9273)
  t735 = extract<55:48>(v9273)
  t736 = extract<47:40>(v9273)
  t737 = extract<39:32>(v9273)
  t738 = extract<31:24>(v9273)
  t739 = extract<23:16>(v9273)
  t740 = extract<15:8>(v9273)
  t741 = (((v9321 == 0) ? 0x1 : 0x0) & 0x92)
  t742 = zext<?>(v9339)
  t743 = extract<63:56>(v9616)
  t744 = extract<55:48>(v9616)
  t745 = extract<47:40>(v9616)
  t746 = extract<39:32>(v9616)
  t747 = extract<31:24>(v9616)
  t748 = extract<23:16>(v9616)
  t749 = extract<15:8>(v9616)
  t750 = extract<63:56>(v9629)
  t751 = extract<55:48>(v9629)
  t752 = extract<47:40>(v9629)
  t753 = extract<39:32>(v9629)
  t754 = extract<31:24>(v9629)
  t755 = extract<23:16>(v9629)
  t756 = extract<15:8>(v9629)
  t757 = extract<63:56>(v9642)
  t758 = extract<55:48>(v9642)
  t759 = extract<47:40>(v9642)
  t760 = extract<39:32>(v9642)
  t761 = extract<31:24>(v9642)
  t762 = extract<23:16>(v9642)
  t763 = extract<15:8>(v9642)
  t764 = extract<63:56>(v9655)
  t765 = extract<55:48>(v9655)
  t766 = extract<47:40>(v9655)
  t767 = extract<39:32>(v9655)
  t768 = extract<31:24>(v9655)
  t769 = extract<23:16>(v9655)
  t770 = extract<15:8>(v9655)
  t771 = extract<63:56>(v9668)
  t772 = extract<55:48>(v9668)
  t773 = extract<47:40>(v9668)
  t774 = extract<39:32>(v9668)
  t775 = extract<31:24>(v9668)
  t776 = extract<23:16>(v9668)
  t777 = extract<15:8>(v9668)
  t778 = extract<63:56>(v9681)
  t779 = extract<55:48>(v9681)
  t780 = extract<47:40>(v9681)
  t781 = extract<39:32>(v9681)
  t782 = extract<31:24>(v9681)
  t783 = extract<23:16>(v9681)
  t784 = extract<15:8>(v9681)
  t785 = extract<63:56>(v9711)
  t786 = extract<55:48>(v9711)
  t787 = extract<47:40>(v9711)
  t788 = extract<39:32>(v9711)
  t789 = extract<31:24>(v9711)
  t790 = extract<23:16>(v9711)
  t791 = extract<15:8>(v9711)
  t792 = extract<63:56>(v9900)
  t793 = extract<55:48>(v9900)
  t794 = extract<47:40>(v9900)
  t795 = extract<39:32>(v9900)
  t796 = extract<31:24>(v9900)
  t797 = extract<23:16>(v9900)
  t798 = extract<15:8>(v9900)
  t799 = (v10231 - v10238)
  t800 = (extract<31:0>(v10255) & extract<31:0>(v10178))
  t801 = (extract<31:0>(v10422) & 0x1)
  t802 = extract<63:56>(v10425)
  t803 = extract<55:48>(v10425)
  t804 = extract<47:40>(v10425)
  t805 = extract<39:32>(v10425)
  t806 = extract<31:24>(v10424)
  t807 = extract<23:16>(v10424)
  t808 = extract<15:8>(v10424)
  t809 = extract<63:56>(v10454)
  t810 = extract<55:48>(v10454)
  t811 = extract<47:40>(v10454)
  t812 = extract<39:32>(v10454)
  t813 = extract<31:24>(v10454)
  t814 = extract<23:16>(v10454)
  t815 = extract<15:8>(v10454)
  t816 = extract<63:56>(v10663)
  t817 = extract<55:48>(v10663)
  t818 = extract<47:40>(v10663)
  t819 = extract<39:32>(v10663)
  t820 = extract<31:24>(v10663)
  t821 = extract<23:16>(v10663)
  t822 = extract<15:8>(v10663)
  t823 = extract<63:56>(v10868)
  t824 = extract<55:48>(v10868)
  t825 = extract<47:40>(v10868)
  t826 = extract<39:32>(v10868)
  t827 = extract<31:24>(v10868)
  t828 = extract<23:16>(v10868)
  t829 = extract<15:8>(v10868)
  t830 = extract<63:56>(v10957)
  t831 = extract<55:48>(v10957)
  t832 = extract<47:40>(v10957)
  t833 = extract<39:32>(v10957)
  t834 = extract<31:24>(v10957)
  t835 = extract<23:16>(v10957)
  t836 = extract<15:8>(v10957)
  t837 = extract<63:56>(v11020)
  t838 = extract<55:48>(v11020)
  t839 = extract<47:40>(v11020)
  t840 = extract<39:32>(v11020)
  t841 = extract<31:24>(v11020)
  t842 = extract<23:16>(v11020)
  t843 = extract<15:8>(v11020)
  t844 = extract<63:56>(v10755)
  t845 = extract<55:48>(v10755)
  t846 = extract<47:40>(v10755)
  t847 = extract<39:32>(v10755)
  t848 = extract<31:24>(v10755)
  t849 = extract<23:16>(v10755)
  t850 = extract<15:8>(v10755)
  t851 = extract<63:56>(v11083)
  t852 = extract<55:48>(v11083)
  t853 = extract<47:40>(v11083)
  t854 = extract<39:32>(v11083)
  t855 = extract<31:24>(v11083)
  t856 = extract<23:16>(v11083)
  t857 = extract<15:8>(v11083)
  t858 = extract<63:56>(v11137)
  t859 = extract<55:48>(v11137)
  t860 = extract<47:40>(v11137)
  t861 = extract<39:32>(v11137)
  t862 = extract<31:24>(v11137)
  t863 = extract<23:16>(v11137)
  t864 = extract<15:8>(v11137)
  t865 = extract<63:56>(v11170)
  t866 = extract<55:48>(v11170)
  t867 = extract<47:40>(v11170)
  t868 = extract<39:32>(v11170)
  t869 = extract<31:24>(v11170)
  t870 = extract<23:16>(v11170)
  t871 = extract<15:8>(v11170)
  t872 = (0xfaf60abd * extract<31:0>(v9900))
  t873 = extract<63:56>(v11306)
  t874 = extract<55:48>(v11306)
  t875 = extract<47:40>(v11306)
  t876 = extract<39:32>(v11306)
  t877 = extract<31:24>(v11306)
  t878 = extract<23:16>(v11306)
  t879 = extract<15:8>(v11306)
  t880 = extract<63:56>(v11418)
  t881 = extract<55:48>(v11418)
  t882 = extract<47:40>(v11418)
  t883 = extract<39:32>(v11418)
  t884 = extract<31:24>(v11418)
  t885 = extract<23:16>(v11418)
  t886 = extract<15:8>(v11418)
  t887 = extract<63:56>(v11463)
  t888 = extract<55:48>(v11463)
  t889 = extract<47:40>(v11463)
  t890 = extract<39:32>(v11463)
  t891 = extract<31:24>(v11463)
  t892 = extract<23:16>(v11463)
  t893 = extract<15:8>(v11463)
  t894 = extract<63:56>(v11642)
  t895 = extract<55:48>(v11642)
  t896 = extract<47:40>(v11642)
  t897 = extract<39:32>(v11642)
  t898 = extract<31:24>(v11642)
  t899 = extract<23:16>(v11642)
  t900 = extract<15:8>(v11642)
  t901 = extract<63:56>(v11600)
  t902 = extract<55:48>(v11600)
  t903 = extract<47:40>(v11600)
  t904 = extract<39:32>(v11600)
  t905 = extract<31:24>(v11600)
  t906 = extract<23:16>(v11600)
  t907 = extract<15:8>(v11600)
  t908 = extract<63:56>(v11634)
  t909 = extract<55:48>(v11634)
  t910 = extract<47:40>(v11634)
  t911 = extract<39:32>(v11634)
  t912 = extract<31:24>(v11634)
  t913 = extract<23:16>(v11634)
  t914 = extract<15:8>(v11634)
  t915 = (v11792 & v11777)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a99455: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180475daf: mov rbp, rsp
    rbp = v2783;

    // 0x180475dbd: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x180475dc9: sub rcx, rdi
    rcx = t1;

    // 0x180475dcc: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180475dd4: mov r11, r12
    r11 = v2673;

    // 0x180475de9: mov rsi, rdx
    rsi = v2849;

    // 0x180475e18: mov r14, rsi
    r14 = v2851;

    // 0x180475e1e: imul rax, rcx
    rax = v2820;

    // 0x180475e5e: mov rsi, rdi
    rsi = v2816;

    // 0x180475e61: xor rsi, rdx
    rsi = t2;

    // 0x180475e64: imul rsi, rdx
    rsi = t3;

    // 0x180475e68: mov rcx, rsi
    rcx = v2992;

    // 0x180475e6b: shr rcx, 0x3c
    rcx = t4;

    // 0x180475e6f: mov rax, rsi
    rax = v2992;

    // 0x180475e72: shr rax, 0x20
    rax = t5;

    // 0x180475e76: shr rax, cl
    rax = t6;

    // 0x180475e79: xor rax, rsi
    rax = t7;

    // 0x180475e86: mov r9, rdi
    r9 = v2816;

    // 0x180475e89: xor rdi, rsi
    rdi = t8;

    // 0x180475e8c: imul rdi, rsi
    rdi = t9;

    // 0x180475e90: mov rcx, rdi
    rcx = v3039;

    // 0x180475e93: shr rcx, 0x3c
    rcx = t10;

    // 0x180475e97: mov r8, rdi
    r8 = v3039;

    // 0x180475e9a: shr r8, 0x20
    r8 = t11;

    // 0x180475e9e: shr r8, cl
    r8 = t12;

    // 0x180475ea1: imul rax, rdx
    rax = t13;

    // 0x180475ea5: xor r8, rdi
    r8 = t14;

    // 0x180475ea8: imul r8, rsi
    r8 = t15;

    // 0x180475eb6: mov rdi, r9
    rdi = v3030;

    // 0x180475ebd: xor rdi, rdx
    rdi = t16;

    // 0x180475ec0: imul rdi, rdx
    rdi = t17;

    // 0x180475ec4: mov rcx, rdi
    rcx = v3105;

    // 0x180475ec7: shr rcx, 0x3c
    rcx = t18;

    // 0x180475ecb: mov rsi, rdi
    rsi = v3105;

    // 0x180475ece: shr rsi, 0x20
    rsi = t19;

    // 0x180475ed2: shr rsi, cl
    rsi = t20;

    // 0x180475ed5: xor rsi, rdi
    rsi = t21;

    // 0x180475ee2: xor r9, rdi
    r9 = t22;

    // 0x180475ee5: imul r9, rdi
    r9 = t23;

    // 0x180475ee9: mov rcx, r9
    rcx = v3150;

    // 0x180475eec: shr rcx, 0x3c
    rcx = t24;

    // 0x180475ef0: mov r10, r9
    r10 = v3150;

    // 0x180475ef3: shr r10, 0x20
    r10 = t25;

    // 0x180475ef7: shr r10, cl
    r10 = t26;

    // 0x180475efa: imul rsi, rdx
    rsi = t27;

    // 0x180475efe: xor r10, r9
    r10 = t28;

    // 0x180475f01: imul r10, rdi
    r10 = t29;

    // 0x180475f09: xor r8, rax
    r8 = t30;

    // 0x180475f0c: xor rsi, rax
    rsi = t31;

    // 0x180475f0f: xor r10, rax
    r10 = t32;

    // 0x180475f1c: xor r12, r10
    r12 = t33;

    // 0x180475f2d: xor rdi, rsi
    rdi = t34;

    // 0x180475f3e: xor rsi, r8
    rsi = t35;

    // 0x180475f45: mov rdx, qword ptr [r11 + 0x138]
    rdx = v2053;

    // 0x180475f56: mov r9, rdx
    r9 = v3265;

    // 0x180475f59: xor r9, r8
    r9 = t36;

    // 0x180475f5c: imul r9, r8
    r9 = t37;

    // 0x180475f60: mov rcx, r9
    rcx = v3278;

    // 0x180475f63: shr rcx, 0x3c
    rcx = t38;

    // 0x180475f67: mov rax, r9
    rax = v3278;

    // 0x180475f6a: shr rax, 0x20
    rax = t39;

    // 0x180475f6e: shr rax, cl
    rax = t40;

    // 0x180475f7b: mov r11, rdx
    r11 = v3265;

    // 0x180475f7e: xor r11, r10
    r11 = t41;

    // 0x180475f81: imul r11, r10
    r11 = t42;

    // 0x180475f85: mov rcx, r11
    rcx = v3318;

    // 0x180475f88: shr rcx, 0x3c
    rcx = t43;

    // 0x180475f8c: mov rbx, r11
    rbx = v3318;

    // 0x180475f8f: shr rbx, 0x20
    rbx = t44;

    // 0x180475f93: shr rbx, cl
    rbx = t45;

    // 0x180475f96: xor rax, r9
    rax = t46;

    // 0x180475f99: imul rax, r8
    rax = t47;

    // 0x180475f9d: xor rbx, r11
    rbx = t48;

    // 0x180475fa0: imul rbx, r10
    rbx = t49;

    // 0x180475fa4: xor rbx, rax
    rbx = t50;

    // 0x180475fb1: xor r8, rbx
    r8 = t51;

    // 0x180475fbe: mov r10, rdx
    r10 = v3265;

    // 0x180475fc5: xor r10, r9
    r10 = t52;

    // 0x180475fc8: imul r10, r9
    r10 = t53;

    // 0x180475fcc: mov rcx, r10
    rcx = v3407;

    // 0x180475fcf: shr rcx, 0x3c
    rcx = t54;

    // 0x180475fd3: mov r11, r10
    r11 = v3407;

    // 0x180475fd6: shr r11, 0x20
    r11 = t55;

    // 0x180475fda: shr r11, cl
    r11 = t56;

    // 0x180475fdd: xor r11, r10
    r11 = t57;

    // 0x180475fe0: imul r11, r9
    r11 = t58;

    // 0x180475feb: xor r11, rax
    r11 = t59;

    // 0x180475ff8: xor rcx, r11
    rcx = t60;

    // 0x180476005: or rcx, r8
    rcx = t61;

    // 0x180476008: sete r8b
    r8 = t62;

    // 0x180476016: xor rdx, r9
    rdx = t63;

    // 0x180476019: imul rdx, r9
    rdx = t64;

    // 0x18047601d: mov rcx, rdx
    rcx = v3512;

    // 0x180476020: shr rcx, 0x3c
    rcx = t65;

    // 0x180476024: mov r11, rdx
    r11 = v3512;

    // 0x180476027: shr r11, 0x20
    r11 = t66;

    // 0x18047602b: shr r11, cl
    r11 = t67;

    // 0x18047602e: xor r11, rdx
    r11 = t68;

    // 0x180476031: imul r11, r9
    r11 = t69;

    // 0x180476035: and r8b, r14b
    r8 = t70;

    // 0x180476038: xor r11, rax
    r11 = t71;

    // 0x18047604e: sete r10b
    r10 = t72;

    // 0x180476060: or rsi, rdi
    rsi = t73;

    // 0x180476072: mov rdi, r10
    rdi = v3582;

    // 0x180476075: or rdi, rax
    rdi = v3611;

    // 0x180476084: or rsi, r12
    rsi = t74;

    // 0x180476087: setne dl
    rdx = t75;

    // 0x18047608a: or dl, al
    rdx = t76;

    // 0x18047608c: and dl, cl
    rdx = t77;

    // 0x18047608e: movzx eax, dl
    rax = t78;

    // 0x180476091: or rax, rdi
    rax = v3678;

    // 0x18047609e: imul rcx, rax
    rcx = t79;

    // 0x1804760ac: add rdx, rcx
    rdx = t80;

    // 0x1804760b9: imul rcx, rax
    rcx = t81;

    // 0x1804760bd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x1804760c1: imul rdx, qword ptr [rsi + 0x78]
    rdx = t82;

    // 0x1804760d7: add rax, rcx
    rax = t83;

    // 0x1804760da: imul rax, qword ptr [rsi + 0x80]
    rax = t84;

    // 0x1804760e9: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2398;

    // 0x18047611c: mov r12, rdx
    r12 = v3768;

    // 0x18047611f: mov rdi, rdx
    rdi = v3768;

    // 0x180476145: mov r14, rdi
    r14 = v3794;

    // 0x180476148: mov rbx, rdi
    rbx = v3794;

    // 0x180476190: mov r10, rsi
    r10 = v3945;

    // 0x18047619d: mov r13, qword ptr [rbp - 0x18]
    r13 = v3030;

    // 0x1804761a1: mov rsi, r13
    rsi = v3951;

    // 0x1804761a4: and rsi, rax
    rsi = t85;

    // 0x1804761a7: lea rdi, [r13 + 0x10]
    rdi = t86;

    // 0x1804761ab: and rdi, rax
    rdi = t87;

    // 0x1804761b8: mov rax, r8
    rax = v3973;

    // 0x1804761bb: mov r11, r8
    r11 = v3973;

    // 0x1804761be: imul rax, r10
    rax = v3981;

    // 0x1804761c2: mov r8, r13
    r8 = v3951;

    // 0x1804761c5: shr r8, 0x23
    r8 = t88;

    // 0x1804761cc: adc r8d, 0
    r8 = t89;

    // 0x1804761d0: shl r8, 0x23
    r8 = t90;

    // 0x1804761d4: or r8, rdi
    r8 = t91;

    // 0x1804761d7: sub r8, rdx
    r8 = t92;

    // 0x1804761dd: sub r8, rax
    r8 = t93;

    // 0x1804761e3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2870;

    // 0x1804761eb: add rdx, r8
    rdx = v4037;

    // 0x1804761f2: sub r11, r8
    r11 = v4053;

    // 0x180476234: add rdx, rsi
    rdx = v4143;

    // 0x180476292: mov rax, r8
    rax = v4293;

    // 0x180476298: imul rax, r10
    rax = v4297;

    // 0x1804762d9: mov rax, r8
    rax = v4293;

    // 0x1804762df: imul rax, r10
    rax = v4422;

    // 0x180476300: mov r11, rax
    r11 = v4473;

    // 0x18047632a: mov rax, r8
    rax = v4293;

    // 0x180476330: imul rax, r10
    rax = v4556;

    // 0x180476351: mov r11, rax
    r11 = v4607;

    // 0x18047637b: mov rax, r8
    rax = v4293;

    // 0x180476381: imul rax, r10
    rax = v4690;

    // 0x18047639f: mov r15, rax
    r15 = v4741;

    // 0x1804763c2: mov rax, r8
    rax = v4293;

    // 0x1804763c8: imul rax, r10
    rax = v4813;

    // 0x1804763e6: mov r11, rax
    r11 = v4864;

    // 0x180476409: mov rax, r8
    rax = v4293;

    // 0x180476416: imul rax, r10
    rax = v4936;

    // 0x18047641e: mov rsi, rbx
    rsi = v3864;

    // 0x180476457: mov rax, r8
    rax = v4293;

    // 0x18047645d: imul rax, r10
    rax = v5074;

    // 0x1804764a9: mov r9, r8
    r9 = v4293;

    // 0x1804764ca: add r13, rax
    r13 = v5191;

    // 0x1804764d7: mov r8, qword ptr [rbp - 0x18]
    r8 = v3030;

    // 0x1804764db: mov rdx, r8
    rdx = v5244;

    // 0x1804764de: xor rdx, r10
    rdx = t94;

    // 0x1804764e1: imul rdx, r10
    rdx = t95;

    // 0x1804764e5: mov rcx, rdx
    rcx = v5255;

    // 0x1804764e8: shr rcx, 0x3c
    rcx = t96;

    // 0x1804764ec: mov rax, rdx
    rax = v5255;

    // 0x1804764ef: shr rax, 0x20
    rax = t97;

    // 0x1804764f3: shr rax, cl
    rax = t98;

    // 0x180476500: mov r14, r8
    r14 = v5244;

    // 0x180476503: xor r14, rdi
    r14 = t99;

    // 0x180476506: imul r14, rdi
    r14 = t100;

    // 0x18047650a: mov rcx, r14
    rcx = v5295;

    // 0x18047650d: shr rcx, 0x3c
    rcx = t101;

    // 0x180476511: mov rsi, r14
    rsi = v5295;

    // 0x180476514: shr rsi, 0x20
    rsi = t102;

    // 0x180476518: shr rsi, cl
    rsi = t103;

    // 0x18047651b: xor rax, rdx
    rax = t104;

    // 0x18047651e: imul rax, r10
    rax = t105;

    // 0x180476522: xor rsi, r14
    rsi = t106;

    // 0x180476525: imul rsi, rdi
    rsi = t107;

    // 0x180476529: xor rax, rsi
    rax = t108;

    // 0x180476536: add rcx, rax
    rcx = t109;

    // 0x18047654a: mov rdx, r8
    rdx = v5244;

    // 0x18047654d: xor rdx, rax
    rdx = t110;

    // 0x180476550: imul rdx, rax
    rdx = t111;

    // 0x180476554: mov rcx, rdx
    rcx = v5385;

    // 0x180476557: shr rcx, 0x3c
    rcx = t112;

    // 0x18047655b: mov rdi, rdx
    rdi = v5385;

    // 0x18047655e: shr rdi, 0x20
    rdi = t113;

    // 0x180476562: shr rdi, cl
    rdi = t114;

    // 0x180476565: xor rdi, rdx
    rdi = t115;

    // 0x180476568: imul rdi, rax
    rdi = t116;

    // 0x18047656c: xor rdi, rsi
    rdi = t117;

    // 0x180476579: xor rdx, rdi
    rdx = t118;

    // 0x180476586: mov rdi, r8
    rdi = v5244;

    // 0x180476589: xor rdi, rax
    rdi = t119;

    // 0x18047658c: imul rdi, rax
    rdi = t120;

    // 0x180476590: mov rcx, rdi
    rcx = v5452;

    // 0x180476593: shr rcx, 0x3c
    rcx = t121;

    // 0x180476597: mov r10, rdi
    r10 = v5452;

    // 0x18047659a: shr r10, 0x20
    r10 = t122;

    // 0x18047659e: shr r10, cl
    r10 = t123;

    // 0x1804765a1: xor r10, rdi
    r10 = t124;

    // 0x1804765a4: imul r10, rax
    r10 = t125;

    // 0x1804765a8: xor r10, rsi
    r10 = t126;

    // 0x1804765b5: xor rcx, r10
    rcx = t127;

    // 0x1804765bb: imul r9, qword ptr [rbp - 0xd0]
    r9 = v5508;

    // 0x1804765cd: or rcx, rdx
    rcx = t128;

    // 0x1804765e0: sete r9b
    r9 = t129;

    // 0x1804765ee: mov rdi, r8
    rdi = v5244;

    // 0x1804765f1: mov rax, r8
    rax = v5244;

    // 0x1804765f4: xor rdi, rdx
    rdi = t130;

    // 0x1804765f7: imul rdi, rdx
    rdi = t131;

    // 0x1804765fb: mov rcx, rdi
    rcx = v5564;

    // 0x1804765fe: shr rcx, 0x3c
    rcx = t132;

    // 0x180476602: mov r10, rdi
    r10 = v5564;

    // 0x180476605: shr r10, 0x20
    r10 = t133;

    // 0x180476609: shr r10, cl
    r10 = t134;

    // 0x18047660f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x180476613: mov r14, qword ptr [rcx]
    r14 = v2710;

    // 0x18047661d: mov r14, qword ptr [rcx + 0x50]
    r14 = v2234;

    // 0x180476628: mov r8, qword ptr [rcx + 0xa0]
    r8 = v2055;

    // 0x180476636: mov r8, qword ptr [rcx + 0xb8]
    r8 = v2054;

    // 0x180476644: mov r8, qword ptr [rcx + 0xf0]
    r8 = v2247;

    // 0x180476660: mov r8, qword ptr [rcx + 0x120]
    r8 = v2058;

    // 0x18047666b: mov r8, qword ptr [rcx + 0x178]
    r8 = v2057;

    // 0x180476692: mov r8, qword ptr [rcx + 0x198]
    r8 = v2729;

    // 0x1804766a0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2910;

    // 0x1804766a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4067;

    // 0x1804766ac: mov r8, qword ptr [rbp - 0x30]
    r8 = v4155;

    // 0x1804766b0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4174;

    // 0x1804766bb: xor r10, rdi
    r10 = t135;

    // 0x1804766be: imul r10, rdx
    r10 = t136;

    // 0x1804766c2: xor r10, rsi
    r10 = t137;

    // 0x1804766d4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4275;

    // 0x1804766db: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4305;

    // 0x1804766e2: mov rcx, qword ptr [rsi + rcx]
    rcx = v5763;

    // 0x1804766ed: mov rax, qword ptr [rbp - 0xa8]
    rax = v4402;

    // 0x1804766f4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4430;

    // 0x1804766fb: mov rcx, qword ptr [rcx + rax]
    rcx = v5763;

    // 0x180476706: mov rax, qword ptr [rbp - 0x98]
    rax = v4536;

    // 0x18047670d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4564;

    // 0x180476714: mov rax, qword ptr [rcx + rax]
    rax = v5763;

    // 0x18047671f: mov rax, qword ptr [rbp - 0x88]
    rax = v4670;

    // 0x180476726: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4698;

    // 0x18047672a: mov rcx, qword ptr [rcx + rax]
    rcx = v5763;

    // 0x180476735: mov rax, qword ptr [rbp - 0x78]
    rax = v4821;

    // 0x180476739: mov rcx, qword ptr [rax + r15]
    rcx = v5763;

    // 0x180476744: mov rax, qword ptr [rbp - 0x70]
    rax = v4955;

    // 0x180476748: mov rcx, qword ptr [rax + r11]
    rcx = v5763;

    // 0x180476753: mov rax, qword ptr [rbp - 0x128]
    rax = v5082;

    // 0x18047675a: mov rax, qword ptr [rax + rbx]
    rax = v5763;

    // 0x180476762: mov rax, qword ptr [rbp - 0x118]
    rax = v5516;

    // 0x180476769: mov rcx, qword ptr [rax + r12]
    rcx = v5763;

    // 0x180476782: sete dl
    rdx = t138;

    // 0x180476785: and edx, r9d
    rdx = t139;

    // 0x180476792: mov r8, rsi
    r8 = v5943;

    // 0x180476795: xor r8, rdi
    r8 = v5955;

    // 0x18047679c: mov rcx, r8
    rcx = v5966;

    // 0x1804767a3: mov rax, r8
    rax = v5966;

    // 0x1804767ad: imul rdx, qword ptr [rbp - 0x120]
    rdx = t140;

    // 0x1804767c6: mov r9, rsi
    r9 = v5943;

    // 0x1804767c9: xor r9, rdi
    r9 = v6010;

    // 0x1804767d0: mov rcx, r9
    rcx = v6021;

    // 0x1804767d7: mov r8, r9
    r8 = v6021;

    // 0x1804767e8: mov r14, qword ptr [rbp - 0x50]
    r14 = v2828;

    // 0x1804767ef: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3947;

    // 0x180476807: sub r13, rdx
    r13 = t141;

    // 0x18047680a: add r13, 0x57625
    r13 = t142;

    // 0x180476811: imul r13, rcx
    r13 = v6095;

    // 0x180476838: mov rdi, rsi
    rdi = v5943;

    // 0x18047683b: xor rdi, rax
    rdi = v6130;

    // 0x180476842: mov rcx, rdi
    rcx = v6141;

    // 0x180476849: mov r9, rdi
    r9 = v6141;

    // 0x18047686f: mov rdi, rcx
    rdi = v6205;

    // 0x180476883: mov r9, rsi
    r9 = v5943;

    // 0x180476886: xor r9, rax
    r9 = v6220;

    // 0x18047688d: mov rcx, r9
    rcx = v6231;

    // 0x180476894: mov r10, r9
    r10 = v6231;

    // 0x1804768d0: mov r15, rsi
    r15 = v5943;

    // 0x1804768d3: xor r15, r11
    r15 = v6320;

    // 0x1804768da: mov rcx, r15
    rcx = v6331;

    // 0x1804768e1: mov r10, r15
    r10 = v6331;

    // 0x180476903: mov rax, qword ptr [rbp - 0xf0]
    rax = v5597;

    // 0x18047690a: lea rbx, [rdx + rax]
    rbx = t143;

    // 0x180476912: add rdx, r13
    rdx = t144;

    // 0x180476915: sub r10, rdx
    r10 = t145;

    // 0x180476922: mov r8, qword ptr [rbp - 0x18]
    r8 = v3030;

    // 0x180476926: xor r8, rsi
    r8 = t146;

    // 0x180476929: imul r8, rsi
    r8 = t147;

    // 0x18047692d: mov rcx, r8
    rcx = v6426;

    // 0x180476930: shr rcx, 0x3c
    rcx = t148;

    // 0x180476934: mov r11, r8
    r11 = v6426;

    // 0x180476937: shr r11, 0x20
    r11 = t149;

    // 0x18047693b: shr r11, cl
    r11 = t150;

    // 0x180476948: add rax, r10
    rax = t151;

    // 0x18047694b: xor r11, r8
    r11 = t152;

    // 0x18047694e: imul r11, rsi
    r11 = t153;

    // 0x180476952: xor r11, qword ptr [rbp - 0x40]
    r11 = t154;

    // 0x18047696f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2870;

    // 0x180476976: add rdx, rax
    rdx = v6399;

    // 0x180476983: sub rsi, rdx
    rsi = t155;

    // 0x180476991: mov rcx, r11
    rcx = v6476;

    // 0x180476994: sub rcx, rdx
    rcx = t156;

    // 0x180476997: sub rcx, rsi
    rcx = v6566;

    // 0x1804769a4: add r8, rcx
    r8 = t157;

    // 0x1804769a7: mov r9b, byte ptr [rbp - 2]
    r9 = t158;

    // 0x1804769ab: and r9b, byte ptr [rbp - 1]
    r9 = t159;

    // 0x1804769af: and r9b, byte ptr [rbp - 3]
    r9 = t160;

    // 0x1804769bd: mov r11, qword ptr [rbp - 0x68]
    r11 = v3265;

    // 0x1804769c1: xor r11, r10
    r11 = t161;

    // 0x1804769c4: imul r11, r10
    r11 = t162;

    // 0x1804769c8: mov rcx, r11
    rcx = v6619;

    // 0x1804769cb: shr rcx, 0x3c
    rcx = t163;

    // 0x1804769cf: mov r14, r11
    r14 = v6619;

    // 0x1804769d2: shr r14, 0x20
    r14 = t164;

    // 0x1804769d6: shr r14, cl
    r14 = t165;

    // 0x1804769d9: movzx ecx, r9b
    rcx = t166;

    // 0x1804769e3: mov rdi, rcx
    rdi = v6652;

    // 0x1804769f4: sub r15, rdx
    r15 = t167;

    // 0x1804769f7: sub r15, rcx
    r15 = v6669;

    // 0x1804769fa: xor r14, r11
    r14 = t168;

    // 0x1804769fd: imul r14, r10
    r14 = t169;

    // 0x180476a01: xor r14, qword ptr [rbp - 0xc8]
    r14 = t170;

    // 0x180476a08: sub r14, rdx
    r14 = t171;

    // 0x180476a0b: sub r14, rsi
    r14 = v6703;

    // 0x180476a0e: sub r14, r8
    r14 = v6711;

    // 0x180476a11: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3611;

    // 0x180476a1c: sub r14, r15
    r14 = v6719;

    // 0x180476a29: add rdx, r14
    rdx = t172;

    // 0x180476a2c: add r13, rbx
    r13 = t173;

    // 0x180476a2f: add r13, rax
    r13 = v6751;

    // 0x180476a32: add r13, rcx
    r13 = v6759;

    // 0x180476a35: add r13, r15
    r13 = v6767;

    // 0x180476a38: mov rax, qword ptr [rbp - 0xf8]
    rax = v3582;

    // 0x180476a4d: add r13, rcx
    r13 = t174;

    // 0x180476a50: add r13, rdx
    r13 = v6791;

    // 0x180476a53: mov r9, r13
    r9 = v6799;

    // 0x180476a5d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3030;

    // 0x180476a61: mov r8, qword ptr [rbp - 0x130]
    r8 = v5851;

    // 0x180476a68: sub rdx, r8
    rdx = t175;

    // 0x180476a6b: mov rcx, rsi
    rcx = v6727;

    // 0x180476a6e: mov r11, qword ptr [rbp - 0x30]
    r11 = v6547;

    // 0x180476a72: or rcx, r11
    rcx = v6834;

    // 0x180476a75: mov r14, rdi
    r14 = v6663;

    // 0x180476a7c: or rcx, rdi
    rcx = v6663;

    // 0x180476a7f: or rcx, rax
    rcx = v6783;

    // 0x180476a82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6496;

    // 0x180476a86: or rcx, rbx
    rcx = v6870;

    // 0x180476a89: mov rax, rcx
    rax = v6872;

    // 0x180476a8c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5913;

    // 0x180476a93: mov r10, qword ptr [rbp - 0x38]
    r10 = v6067;

    // 0x180476a97: imul r12, r10
    r12 = v6883;

    // 0x180476a9b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5636;

    // 0x180476aa2: sub rsi, rdi
    rsi = t176;

    // 0x180476aa5: sub rsi, r12
    rsi = t177;

    // 0x180476aac: or rax, r10
    rax = v6891;

    // 0x180476aaf: mov rcx, rdx
    rcx = v6824;

    // 0x180476ab2: imul rcx, rax
    rcx = v6926;

    // 0x180476ab6: add rcx, r8
    rcx = t178;

    // 0x180476ab9: mov r13, qword ptr [rbp - 0x28]
    r13 = v2673;

    // 0x180476ac5: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3711;

    // 0x180476ad0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3736;

    // 0x180476ade: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5623;

    // 0x180476ae5: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5727;

    // 0x180476aec: sub rdx, rcx
    rdx = t179;

    // 0x180476aef: mov r9, qword ptr [rbp - 0x100]
    r9 = v3626;

    // 0x180476afa: add rdx, rcx
    rdx = v6990;

    // 0x180476b04: add rsi, r12
    rsi = v6893;

    // 0x180476b11: mov rdx, rbx
    rdx = v6870;

    // 0x180476b14: or rdx, r10
    rdx = v6891;

    // 0x180476b17: mov rbx, r10
    rbx = v6891;

    // 0x180476b1a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3751;

    // 0x180476b21: imul rdx, r10
    rdx = v7065;

    // 0x180476b2f: mov rcx, rdx
    rcx = v7067;

    // 0x180476b63: mov rdx, r10
    rdx = v7111;

    // 0x180476b66: or r14, r11
    r14 = v6834;

    // 0x180476b71: add rcx, r8
    rcx = v7079;

    // 0x180476b74: sub rdx, r8
    rdx = v7119;

    // 0x180476b7b: add rdx, rcx
    rdx = v7143;

    // 0x180476b85: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5649;

    // 0x180476b8c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5817;

    // 0x180476b93: sub rcx, rdx
    rcx = t180;

    // 0x180476b96: imul rcx, rax
    rcx = v7186;

    // 0x180476b9a: add rcx, rdx
    rcx = t181;

    // 0x180476ba4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5662;

    // 0x180476bab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5883;

    // 0x180476bb5: imul rcx, rax
    rcx = v7221;

    // 0x180476bc3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5675;

    // 0x180476bc7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5868;

    // 0x180476bce: sub rcx, rdx
    rcx = t182;

    // 0x180476bd1: imul rcx, rax
    rcx = v7256;

    // 0x180476bd5: add rcx, rdx
    rcx = t183;

    // 0x180476bdc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3265;

    // 0x180476be0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5898;

    // 0x180476be7: sub rcx, rdx
    rcx = t184;

    // 0x180476bea: imul rcx, rax
    rcx = v7291;

    // 0x180476bee: add rcx, rdx
    rcx = t185;

    // 0x180476bf5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5688;

    // 0x180476bf9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5834;

    // 0x180476c00: sub rcx, rdx
    rcx = t186;

    // 0x180476c03: imul rcx, rax
    rcx = v7326;

    // 0x180476c07: add rcx, rdx
    rcx = t187;

    // 0x180476c18: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5714;

    // 0x180476c1f: mov rsi, r13
    rsi = v7359;

    // 0x180476c30: mov rax, r13
    rax = v7359;

    // 0x180476c36: mov r8, rax
    r8 = v7371;

    // 0x180476c39: add rdx, rsi
    rdx = v7363;

    // 0x180476c3c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5701;

    // 0x180476c47: add rcx, rdx
    rcx = v7378;

    // 0x180476c5c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6205;

    // 0x180476c67: mov r11, rdi
    r11 = v7427;

    // 0x180476c78: mov rax, rdi
    rax = v7436;

    // 0x180476c7e: mov r15, rax
    r15 = v7444;

    // 0x180476c8b: mov rax, rdi
    rax = v7436;

    // 0x180476c92: add rdx, rax
    rdx = v7455;

    // 0x180476c99: mov rbx, r11
    rbx = v7467;

    // 0x180476ca0: add rbx, rdx
    rbx = v7459;

    // 0x180476ca3: mov r10, qword ptr [rbp - 0x50]
    r10 = v2828;

    // 0x180476ca7: mov rax, qword ptr [rbp - 0x60]
    rax = v2906;

    // 0x180476cb2: add r15, r8
    r15 = v7376;

    // 0x180476cc2: mov rax, r13
    rax = v7359;

    // 0x180476cc8: mov rsi, rax
    rsi = v7527;

    // 0x180476ccf: add rdx, r12
    rdx = v7534;

    // 0x180476cd6: add rcx, rdx
    rcx = v7538;

    // 0x180476ce7: mov rax, rdi
    rax = v7436;

    // 0x180476ced: mov r14, rax
    r14 = v7566;

    // 0x180476cf0: add rdx, r9
    rdx = v7558;

    // 0x180476cf7: add r11, rdx
    r11 = v7573;

    // 0x180476cfd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2870;

    // 0x180476d03: add rsi, qword ptr [rbp - 0x110]
    rsi = v2943;

    // 0x180476d0a: adc rcx, qword ptr [rbp - 0x108]
    rcx = v2962;

    // 0x180476d11: add rsi, r14
    rsi = v7604;

    // 0x180476d14: adc rcx, r11
    rcx = v7612;

    // 0x180476d17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x180476d1b: mov r8, qword ptr [rbp - 0x20]
    r8 = v7268;

    // 0x180476d2e: add r15, rsi
    r15 = v7655;

    // 0x180476d34: mov al, byte ptr [rbp - 2]
    rax = t188;

    // 0x180476d37: and al, byte ptr [rbp - 3]
    rax = t189;

    // 0x180476d3a: and al, byte ptr [rbp - 1]
    rax = t190;

    // 0x180476d3d: movzx r10d, al
    r10 = t191;

    // 0x180476d5c: mov rax, r13
    rax = v7359;

    // 0x180476d62: mov r9, rax
    r9 = v7712;

    // 0x180476d65: add rdx, rdi
    rdx = v7704;

    // 0x180476d68: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5701;

    // 0x180476d73: add r8, rdx
    r8 = v7719;

    // 0x180476d76: sub r14, rsi
    r14 = v7571;

    // 0x180476d79: sbb r11, rcx
    r11 = v7585;

    // 0x180476d7c: add r9, r14
    r9 = v7741;

    // 0x180476d8a: add r15, r9
    r15 = v7777;

    // 0x180476d90: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7489;

    // 0x180476d9a: mov rax, qword ptr [rbp - 0xd8]
    rax = v5714;

    // 0x180476dae: add rdx, r12
    rdx = v7534;

    // 0x180476db5: add r13, rdx
    r13 = v7815;

    // 0x180476db8: add rax, r14
    rax = v7741;

    // 0x180476dbe: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x180476dc2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7303;

    // 0x180476dce: sub rax, r9
    rax = v7835;

    // 0x180476dd1: sbb r13, r8
    r13 = v7843;

    // 0x180476dd4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7338;

    // 0x180476de8: add rax, r15
    rax = v7781;

    // 0x180476dfe: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5597;

    // 0x180476e05: mov rax, rdx
    rax = v7941;

    // 0x180476e08: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5928;

    // 0x180476e1f: mov r8, qword ptr [rbp - 0x38]
    r8 = v6067;

    // 0x180476e23: imul rcx, r8
    rcx = v7957;

    // 0x180476e37: mov r9, qword ptr [rbp - 0x18]
    r9 = v7121;

    // 0x180476e3f: add rax, rcx
    rax = v7971;

    // 0x180476e6d: add rdx, qword ptr [rbp - 0x88]
    rdx = t192;

    // 0x180476e74: sub rdx, rcx
    rdx = v8045;

    // 0x180476e77: mov rsi, rdx
    rsi = v8053;

    // 0x180476e84: add rdx, rsi
    rdx = t193;

    // 0x180476e8c: add rcx, rax
    rcx = v8016;

    // 0x180476e9c: add rax, rdx
    rax = v8087;

    // 0x180476eb1: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5610;

    // 0x180476ebb: add rax, qword ptr [rbp - 0x78]
    rax = t194;

    // 0x180476ed1: imul rax, r8
    rax = v8145;

    // 0x180476edf: imul rsi, r8
    rsi = v8151;

    // 0x180476ef5: sub rsi, rcx
    rsi = v8153;

    // 0x180476f10: sub rsi, rdx
    rsi = v8171;

    // 0x180476f13: mov r8, rsi
    r8 = v8201;

    // 0x180476f2e: add rax, rcx
    rax = v8225;

    // 0x180476f31: add rax, rdx
    rax = v8233;

    // 0x180476f34: add rax, rsi
    rax = v8241;

    // 0x180476f44: add rcx, qword ptr [rbp - 0xc8]
    rcx = t195;

    // 0x180476f52: pop rbp
    rbp = v2057;

    // 0x1811ad714: mov rbp, rsp
    rbp = v8288;

    // 0x1811ad71e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v7163;

    // 0x1811ad72d: mov rdi, qword ptr [r12 + 0x138]
    rdi = v7853;

    // 0x1811ad735: mov r9, qword ptr [r12 + 0x198]
    r9 = v7995;

    // 0x1811ad773: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1811ad792: imul rdx, r10
    rdx = v8402;

    // 0x1811ad7a7: mov rcx, rdi
    rcx = v8323;

    // 0x1811ad7aa: and rcx, rax
    rcx = t196;

    // 0x1811ad7ad: lea rsi, [r11 + rdi]
    rsi = v8323;

    // 0x1811ad7b8: and rsi, rax
    rsi = t197;

    // 0x1811ad7bb: mov rax, r11
    rax = v8380;

    // 0x1811ad7c2: shr rdi, 0x26
    rdi = t198;

    // 0x1811ad7c9: mov rcx, qword ptr [r12 + 8]
    rcx = v6932;

    // 0x1811ad7ce: adc edi, eax
    rdi = t199;

    // 0x1811ad7d0: shl rdi, 0x26
    rdi = t200;

    // 0x1811ad7d4: or rdi, rsi
    rdi = t201;

    // 0x1811ad7f6: mov rdi, rcx
    rdi = v8488;

    // 0x1811ad7f9: mov rsi, rcx
    rsi = v8488;

    // 0x1811ad7fc: xor rsi, rax
    rsi = t202;

    // 0x1811ad7ff: imul rsi, rax
    rsi = t203;

    // 0x1811ad803: mov rcx, rsi
    rcx = v8549;

    // 0x1811ad806: shr rcx, 0x3c
    rcx = t204;

    // 0x1811ad80a: mov r8, rsi
    r8 = v8549;

    // 0x1811ad80d: shr r8, 0x20
    r8 = t205;

    // 0x1811ad811: shr r8, cl
    r8 = t206;

    // 0x1811ad814: xor r8, rsi
    r8 = t207;

    // 0x1811ad817: imul r8, rax
    r8 = t208;

    // 0x1811ad825: mov rsi, rdi
    rsi = v8538;

    // 0x1811ad828: mov r10, rdi
    r10 = v8538;

    // 0x1811ad82b: xor rsi, rax
    rsi = t209;

    // 0x1811ad82e: imul rsi, rax
    rsi = t210;

    // 0x1811ad832: mov rcx, rsi
    rcx = v8602;

    // 0x1811ad835: shr rcx, 0x3c
    rcx = t211;

    // 0x1811ad839: mov rdi, rsi
    rdi = v8602;

    // 0x1811ad83c: shr rdi, 0x20
    rdi = t212;

    // 0x1811ad840: shr rdi, cl
    rdi = t213;

    // 0x1811ad843: xor rdi, rsi
    rdi = t214;

    // 0x1811ad846: imul rdi, rax
    rdi = t215;

    // 0x1811ad84a: xor rdi, r8
    rdi = t216;

    // 0x1811ad857: xor rax, rdi
    rax = t217;

    // 0x1811ad868: mov rdi, r10
    rdi = v8593;

    // 0x1811ad86b: mov rbx, r10
    rbx = v8593;

    // 0x1811ad872: xor rdi, rax
    rdi = t218;

    // 0x1811ad875: imul rdi, rax
    rdi = t219;

    // 0x1811ad879: mov rcx, rdi
    rcx = v8693;

    // 0x1811ad87c: shr rcx, 0x3c
    rcx = t220;

    // 0x1811ad880: mov rsi, rdi
    rsi = v8693;

    // 0x1811ad883: shr rsi, 0x20
    rsi = t221;

    // 0x1811ad887: shr rsi, cl
    rsi = t222;

    // 0x1811ad88a: xor rsi, rdi
    rsi = t223;

    // 0x1811ad88d: imul rsi, rax
    rsi = t224;

    // 0x1811ad891: mov r10, r8
    r10 = v8585;

    // 0x1811ad898: xor rsi, r8
    rsi = t225;

    // 0x1811ad8a5: mov r8, rbx
    r8 = v8673;

    // 0x1811ad8a8: xor r8, rdi
    r8 = t226;

    // 0x1811ad8ab: imul r8, rdi
    r8 = t227;

    // 0x1811ad8af: mov rcx, r8
    rcx = v8764;

    // 0x1811ad8b2: shr rcx, 0x3c
    rcx = t228;

    // 0x1811ad8b6: mov rax, r8
    rax = v8764;

    // 0x1811ad8b9: shr rax, 0x20
    rax = t229;

    // 0x1811ad8bd: shr rax, cl
    rax = t230;

    // 0x1811ad8ca: xor r13, rsi
    r13 = t231;

    // 0x1811ad8d1: xor rax, r8
    rax = t232;

    // 0x1811ad8d4: imul rax, rdi
    rax = t233;

    // 0x1811ad8d8: xor rax, r10
    rax = t234;

    // 0x1811ad8e5: mov rdi, r11
    rdi = v8380;

    // 0x1811ad8e8: xor rdi, rsi
    rdi = v8831;

    // 0x1811ad8ef: mov rcx, rdi
    rcx = v8842;

    // 0x1811ad8f6: mov r8, rdi
    r8 = v8842;

    // 0x1811ad90a: xor r15, rax
    r15 = t235;

    // 0x1811ad922: mov rdi, r11
    rdi = v8380;

    // 0x1811ad925: xor rdi, rsi
    rdi = v8902;

    // 0x1811ad92c: mov rcx, rdi
    rcx = v8913;

    // 0x1811ad933: mov rax, rdi
    rax = v8913;

    // 0x1811ad947: mov r10, r8
    r10 = v8898;

    // 0x1811ad954: mov rdi, r11
    rdi = v8380;

    // 0x1811ad95b: xor rdi, rsi
    rdi = v8962;

    // 0x1811ad962: mov rcx, rdi
    rcx = v8984;

    // 0x1811ad969: mov r8, rdi
    r8 = v8984;

    // 0x1811ad9ae: sete bl
    rbx = t236;

    // 0x1811ad9bb: xor r11, rsi
    r11 = v9098;

    // 0x1811ad9c2: mov rcx, r11
    rcx = v9107;

    // 0x1811ad9c9: mov r8, r11
    r8 = v9107;

    // 0x1811ad9da: and bl, r14b
    rbx = t236;

    // 0x1811ada09: mov rax, rsi
    rax = v9177;

    // 0x1811ada0c: or rax, rcx
    rax = v9195;

    // 0x1811ada0f: mov rcx, rax
    rcx = v9210;

    // 0x1811ada41: mov rax, qword ptr [r12 + 0x80]
    rax = v6977;

    // 0x1811ada49: add rax, rsi
    rax = t237;

    // 0x1811ada60: mov rax, qword ptr [rbp - 0x10]
    rax = v8651;

    // 0x1811ada64: or rax, r15
    rax = t238;

    // 0x1811ada67: or rax, r13
    rax = t239;

    // 0x1811ada6a: setne al
    rax = t240;

    // 0x1811ada6d: or al, dl
    rax = t240;

    // 0x1811ada6f: and al, r11b
    rax = t241;

    // 0x1811ada72: movzx eax, al
    rax = t242;

    // 0x1811ada75: or rax, rcx
    rax = v9341;

    // 0x1811ada82: imul rcx, rax
    rcx = t243;

    // 0x1811ada90: add rax, rcx
    rax = t244;

    // 0x1811adaa3: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1811adabb: mov rcx, rdi
    rcx = v9381;

    // 0x1811adadd: mov r9, rdi
    r9 = v9381;

    // 0x1811adb04: or r15, r8
    r15 = v9500;

    // 0x1811adb49: mov rdx, qword ptr [r12]
    rdx = v6807;

    // 0x1811adb51: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1811adb5d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v6964;

    // 0x1811adb69: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v7008;

    // 0x1811adb78: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1811adb87: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7198;

    // 0x1811adb96: mov r10, qword ptr [r12 + 0x178]
    r10 = v7882;

    // 0x1811adbb7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8506;

    // 0x1811adbbb: mov r11, qword ptr [rbp - 0x28]
    r11 = v8414;

    // 0x1811adbd7: or r14, rax
    r14 = v9737;

    // 0x1811adbe8: mov r11, rdx
    r11 = v9762;

    // 0x1811adbfb: mov rax, rcx
    rax = v9795;

    // 0x1811adc26: or rsi, rax
    rsi = v9852;

    // 0x1811adc29: mov rax, rdx
    rax = v9762;

    // 0x1811adc41: mov rdi, r10
    rdi = v9694;

    // 0x1811adc44: mov r9, r10
    r9 = v9694;

    // 0x1811adc47: xor r9, r8
    r9 = t245;

    // 0x1811adc4a: imul r9, r8
    r9 = t246;

    // 0x1811adc4e: mov rcx, r9
    rcx = v9911;

    // 0x1811adc51: shr rcx, 0x3c
    rcx = t247;

    // 0x1811adc55: mov rdx, r9
    rdx = v9911;

    // 0x1811adc58: shr rdx, 0x20
    rdx = t248;

    // 0x1811adc5c: shr rdx, cl
    rdx = t249;

    // 0x1811adc69: mov rax, rdi
    rax = v9900;

    // 0x1811adc6c: xor rax, r10
    rax = t250;

    // 0x1811adc6f: imul rax, r10
    rax = t251;

    // 0x1811adc73: mov rcx, rax
    rcx = v9951;

    // 0x1811adc76: shr rcx, 0x3c
    rcx = t252;

    // 0x1811adc7a: mov rbx, rax
    rbx = v9951;

    // 0x1811adc7d: shr rbx, 0x20
    rbx = t253;

    // 0x1811adc81: shr rbx, cl
    rbx = t254;

    // 0x1811adc84: xor rdx, r9
    rdx = t255;

    // 0x1811adc87: imul rdx, r8
    rdx = t256;

    // 0x1811adc8b: xor rbx, rax
    rbx = t257;

    // 0x1811adc8e: imul rbx, r10
    rbx = t258;

    // 0x1811adc92: xor rbx, rdx
    rbx = t259;

    // 0x1811adc9f: add r9, rbx
    r9 = t260;

    // 0x1811adcac: mov r8, rdi
    r8 = v9900;

    // 0x1811adcaf: xor r8, rax
    r8 = t261;

    // 0x1811adcb2: imul r8, rax
    r8 = t262;

    // 0x1811adcb6: mov rcx, r8
    rcx = v10030;

    // 0x1811adcb9: shr rcx, 0x3c
    rcx = t263;

    // 0x1811adcbd: mov r10, r8
    r10 = v10030;

    // 0x1811adcc0: shr r10, 0x20
    r10 = t264;

    // 0x1811adcc4: shr r10, cl
    r10 = t265;

    // 0x1811adcc7: xor r10, r8
    r10 = t266;

    // 0x1811adcca: imul r10, rax
    r10 = t267;

    // 0x1811adcce: xor r10, rdx
    r10 = t268;

    // 0x1811adcdb: xor rax, r10
    rax = t269;

    // 0x1811adce8: mov r10, rdi
    r10 = v9900;

    // 0x1811adcf2: xor r10, r8
    r10 = t270;

    // 0x1811adcf5: imul r10, r8
    r10 = t271;

    // 0x1811adcf9: mov rcx, r10
    rcx = v10108;

    // 0x1811adcfc: shr rcx, 0x3c
    rcx = t272;

    // 0x1811add00: mov rbx, r10
    rbx = v10108;

    // 0x1811add03: shr rbx, 0x20
    rbx = t273;

    // 0x1811add07: shr rbx, cl
    rbx = t274;

    // 0x1811add0a: xor rbx, r10
    rbx = t275;

    // 0x1811add0d: imul rbx, r8
    rbx = t276;

    // 0x1811add11: xor rbx, rdx
    rbx = t277;

    // 0x1811add1e: xor rcx, rbx
    rcx = t278;

    // 0x1811add23: or rcx, rax
    rcx = t279;

    // 0x1811add26: sete bl
    rbx = t280;

    // 0x1811add33: mov r8, rdi
    r8 = v9900;

    // 0x1811add36: xor r8, rax
    r8 = t281;

    // 0x1811add39: imul r8, rax
    r8 = t282;

    // 0x1811add3d: mov rcx, r8
    rcx = v10191;

    // 0x1811add40: shr rcx, 0x3c
    rcx = t283;

    // 0x1811add44: mov r10, r8
    r10 = v10191;

    // 0x1811add47: shr r10, 0x20
    r10 = t284;

    // 0x1811add4b: shr r10, cl
    r10 = t285;

    // 0x1811add4e: xor r10, r8
    r10 = t286;

    // 0x1811add51: imul r10, rax
    r10 = t287;

    // 0x1811add55: xor r10, rdx
    r10 = t288;

    // 0x1811add67: sete al
    rax = t289;

    // 0x1811add6a: and eax, ebx
    rax = t290;

    // 0x1811add6c: imul rax, r9
    rax = t291;

    // 0x1811add70: mov r8, qword ptr [rbp - 0x80]
    r8 = v8795;

    // 0x1811add74: or r8, qword ptr [rbp - 0x10]
    r8 = t292;

    // 0x1811add7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8325;

    // 0x1811add82: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8367;

    // 0x1811add92: sub r9, rax
    r9 = t293;

    // 0x1811add95: add r9, 0x2e29e
    r9 = t294;

    // 0x1811add9c: imul r9, rdx
    r9 = v10312;

    // 0x1811adda0: mov rbx, rdx
    rbx = v10295;

    // 0x1811adda5: or r8, qword ptr [rbp - 0x20]
    r8 = t295;

    // 0x1811addba: sete dl
    rdx = t296;

    // 0x1811addbd: mov r8, rdx
    r8 = v10366;

    // 0x1811addc0: mov r10, qword ptr [rbp - 0x88]
    r10 = v9252;

    // 0x1811addc7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9883;

    // 0x1811addcb: add r10, qword ptr [rcx + rsi]
    r10 = v10370;

    // 0x1811addd9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8593;

    // 0x1811adddd: xor rsi, rdx
    rsi = t297;

    // 0x1811adde0: imul rsi, rdx
    rsi = t298;

    // 0x1811adde4: mov rcx, rsi
    rcx = v10393;

    // 0x1811adde7: shr rcx, 0x3c
    rcx = t299;

    // 0x1811addeb: mov r14, rsi
    r14 = v10393;

    // 0x1811addee: shr r14, 0x20
    r14 = t300;

    // 0x1811addf2: shr r14, cl
    r14 = t301;

    // 0x1811addf5: mov r11, r8
    r11 = v10368;

    // 0x1811addf8: and r11d, edi
    r11 = t302;

    // 0x1811addff: xor r14, rsi
    r14 = t303;

    // 0x1811ade02: imul r14, rdx
    r14 = t304;

    // 0x1811ade06: xor r14, qword ptr [rbp - 0x38]
    r14 = t305;

    // 0x1811ade0e: add r9, rax
    r9 = t306;

    // 0x1811ade11: mov rax, r14
    rax = v10454;

    // 0x1811ade14: sub rax, r9
    rax = t307;

    // 0x1811ade21: mov r8, qword ptr [rbp - 0x60]
    r8 = v8380;

    // 0x1811ade25: xor r8, rdi
    r8 = v10490;

    // 0x1811ade2c: mov rcx, r8
    rcx = v10501;

    // 0x1811ade33: mov rdx, r8
    rdx = v10501;

    // 0x1811ade47: add rsi, rax
    rsi = t308;

    // 0x1811ade4a: imul rsi, r11
    rsi = t309;

    // 0x1811ade4e: lea rax, [r9 + rsi]
    rax = t310;

    // 0x1811ade5c: sub rcx, rax
    rcx = t311;

    // 0x1811ade83: sub rdx, r9
    rdx = t312;

    // 0x1811ade86: sub rdx, rsi
    rdx = t313;

    // 0x1811ade89: sub rdx, rcx
    rdx = v10607;

    // 0x1811ade96: add rsi, rdx
    rsi = t314;

    // 0x1811ade99: add rax, qword ptr [rbp - 0x18]
    rax = t315;

    // 0x1811ade9d: add rax, rcx
    rax = v10633;

    // 0x1811adeaa: add r12, rax
    r12 = t316;

    // 0x1811adeb2: add r12, rsi
    r12 = v10651;

    // 0x1811adeb9: mov r8, r10
    r8 = v10374;

    // 0x1811adebc: imul r8, rbx
    r8 = v10682;

    // 0x1811adec0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9273;

    // 0x1811adec7: sub r15, r8
    r15 = t317;

    // 0x1811adedb: mov r10, qword ptr [rbp - 0x50]
    r10 = v8325;

    // 0x1811adee2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8310;

    // 0x1811adee9: mov rdx, rsi
    rdx = v10717;

    // 0x1811adeec: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9655;

    // 0x1811adef3: sub rsi, rdi
    rsi = t318;

    // 0x1811adef6: add rsi, rax
    rsi = t319;

    // 0x1811adf03: add rax, rsi
    rax = t320;

    // 0x1811adf06: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9210;

    // 0x1811adf11: add rax, rdi
    rax = v10721;

    // 0x1811adf14: mov rsi, rdi
    rsi = v10721;

    // 0x1811adf17: mov r13, qword ptr [rbp - 0xf8]
    r13 = v8323;

    // 0x1811adf1e: sub rsi, r13
    rsi = t321;

    // 0x1811adf21: imul rsi, rbx
    rsi = v10767;

    // 0x1811adf25: mov r14, rbx
    r14 = v10324;

    // 0x1811adf28: add rsi, r13
    rsi = t322;

    // 0x1811adf2b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9629;

    // 0x1811adf32: sub r9, rsi
    r9 = t323;

    // 0x1811adf35: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10425;

    // 0x1811adf39: imul r9, rbx
    r9 = t324;

    // 0x1811adf50: sub rdi, rsi
    rdi = t325;

    // 0x1811adf53: add rsi, r9
    rsi = t326;

    // 0x1811adf56: sub rdi, r9
    rdi = t327;

    // 0x1811adf63: add r9, rdi
    r9 = t328;

    // 0x1811adf6a: add r9, rsi
    r9 = v10838;

    // 0x1811adf6d: mov r11, qword ptr [rbp - 0x28]
    r11 = v7851;

    // 0x1811adf78: mov r9, qword ptr [rbp - 0x60]
    r9 = v8380;

    // 0x1811adf7c: mov r10, qword ptr [rbp - 0x20]
    r10 = v10340;

    // 0x1811adf80: sub r10, r9
    r10 = v10902;

    // 0x1811adf87: mov r12, r14
    r12 = v10779;

    // 0x1811adf8a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9642;

    // 0x1811adf91: sub rdi, r9
    rdi = v10918;

    // 0x1811adf94: sub rdi, r10
    rdi = v10920;

    // 0x1811adf97: add r10, r9
    r10 = v10900;

    // 0x1811adf9a: mov rsi, rcx
    rsi = v10749;

    // 0x1811adf9d: or rsi, rbx
    rsi = v10799;

    // 0x1811adfa0: imul rdi, rsi
    rdi = t329;

    // 0x1811adfa4: add rdi, r10
    rdi = v10953;

    // 0x1811adfab: imul r15, rbx
    r15 = t330;

    // 0x1811adfaf: sub rdx, r15
    rdx = t331;

    // 0x1811adfbc: add rdi, rdx
    rdi = t332;

    // 0x1811adfbf: add r8, r15
    r8 = t333;

    // 0x1811adfcc: add rdx, r8
    rdx = t334;

    // 0x1811adfd3: add rdx, rdi
    rdx = v11008;

    // 0x1811adfe4: mov rax, qword ptr [rbp - 0xf0]
    rax = v9366;

    // 0x1811adff2: mov r10, r11
    r10 = v10876;

    // 0x1811adff5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9681;

    // 0x1811adffc: mov rax, rdx
    rax = v11065;

    // 0x1811adfff: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9668;

    // 0x1811ae006: sub rax, rdi
    rax = t335;

    // 0x1811ae00d: add rax, rdi
    rax = v11069;

    // 0x1811ae01e: sub rdx, r9
    rdx = v11065;

    // 0x1811ae021: or rax, rsi
    rax = v10946;

    // 0x1811ae024: or rsi, r14
    rsi = t336;

    // 0x1811ae027: imul rsi, rdx
    rsi = t337;

    // 0x1811ae02b: add rsi, r9
    rsi = v11133;

    // 0x1811ae035: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10353;

    // 0x1811ae039: sub r13, rdx
    r13 = v10765;

    // 0x1811ae03c: imul rax, r13
    rax = t338;

    // 0x1811ae040: add rax, rdx
    rax = v11166;

    // 0x1811ae04a: mov r11, qword ptr [rbp - 0x58]
    r11 = v8506;

    // 0x1811ae04e: sub r9, r11
    r9 = t339;

    // 0x1811ae051: mov rax, rbx
    rax = v10799;

    // 0x1811ae054: or rax, r14
    rax = t340;

    // 0x1811ae057: imul rax, r9
    rax = t341;

    // 0x1811ae065: mov r9, qword ptr [rbp - 0x50]
    r9 = v8325;

    // 0x1811ae0a1: imul r9d, dword ptr [rbp - 0x98]
    r9 = t342;

    // 0x1811ae0a9: xor r9, rsi
    r9 = t343;

    // 0x1811ae0ac: sub r9, r11
    r9 = t344;

    // 0x1811ae0af: sub r9, rax
    r9 = t345;

    // 0x1811ae0b6: add r9, rax
    r9 = v11208;

    // 0x1811ae0b9: add r9, r11
    r9 = t346;

    // 0x1811ae0c3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v9696;

    // 0x1811ae0ca: sub rdx, r8
    rdx = v11235;

    // 0x1811ae0da: mov rsi, rcx
    rsi = v10749;

    // 0x1811ae0e1: add rax, r8
    rax = v11325;

    // 0x1811ae0eb: mov r8, qword ptr [rbp - 0x18]
    r8 = v9616;

    // 0x1811ae0ef: mov rax, qword ptr [rbp - 0x40]
    rax = v10454;

    // 0x1811ae0f3: add rax, r8
    rax = t347;

    // 0x1811ae0f6: sub rdi, rax
    rdi = t348;

    // 0x1811ae0f9: mov rcx, rax
    rcx = v11374;

    // 0x1811ae106: add rax, rdi
    rax = t349;

    // 0x1811ae113: add rdx, rcx
    rdx = t350;

    // 0x1811ae11a: mov rdi, rsi
    rdi = v11345;

    // 0x1811ae11d: add rdx, rax
    rdx = v11404;

    // 0x1811ae127: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10580;

    // 0x1811ae130: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9381;

    // 0x1811ae137: add r8, rcx
    r8 = t351;

    // 0x1811ae144: add rax, r8
    rax = t352;

    // 0x1811ae147: add rax, rdx
    rax = v11455;

    // 0x1811ae15b: imul rax, r14
    rax = v11482;

    // 0x1811ae169: imul r12, rdx
    r12 = v11488;

    // 0x1811ae17a: imul rdx, rbx
    rdx = t353;

    // 0x1811ae17e: sub r12, rdx
    r12 = t354;

    // 0x1811ae18b: add rsi, r12
    rsi = t355;

    // 0x1811ae195: add rax, rdx
    rax = t356;

    // 0x1811ae198: add rax, rsi
    rax = v11538;

    // 0x1811ae1a5: add rdx, rax
    rdx = t357;

    // 0x1811ae1a8: add rdx, qword ptr [rbp - 0x30]
    rdx = t358;

    // 0x1811ae1ac: mov r12, r10
    r12 = v11063;

    // 0x1811ae1b6: pop rbp
    rbp = v8283;

    // 0x1803f55d2: mov rsp, r12
    rsp = v11572;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6932;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10868;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10957;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11020;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10755;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11050;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11083;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11137;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7233;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7638;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11170;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11306;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7882;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11351;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v11616;

    // 0x18000fb7c: mov r9, rcx
    r9 = v11614;

    // 0x18000fb89: mov rdx, r8
    rdx = v11606;

    // 0x18000fb8c: imul rdx, rax
    rdx = t359;

    // 0x18000fb90: mov r10, rdx
    r10 = v11722;

    // 0x18000fb93: shr r10, 0x20
    r10 = t360;

    // 0x18000fb97: mov rcx, rdx
    rcx = v11722;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t361;

    // 0x18000fb9e: shr r10, cl
    r10 = t362;

    // 0x18000fba1: xor r10, rdx
    r10 = t363;

    // 0x18000fba4: imul r10, rax
    r10 = t364;

    // 0x18000fba8: xor r10, r8
    r10 = t365;

    // 0x18000fbb5: imul rax, r10
    rax = t366;

    // 0x18000fbc3: xor rcx, rax
    rcx = t367;

    // 0x18000fbd0: imul rax, r10
    rax = t368;

    // 0x18000fbde: xor r8, rax
    r8 = t369;

    // 0x18000fbeb: imul rax, r10
    rax = t370;

    // 0x18000fbf9: xor rsi, rax
    rsi = t371;

    // 0x18000fbfc: mov r10, rcx
    r10 = v11777;

    // 0x18000fc04: mov rax, r10
    rax = v11814;

    // 0x18000fc07: mul r9
    rax = t372;
    rdx = t373;

    // 0x18000fc0a: div r11
    rax = t374;
    rdx = t375;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee7f = t383;
    *(uint8_t*)0x7fff001fee7e = t384;
    *(uint8_t*)0x7fff001fee7d = t385;
    *(uint8_t*)0x7fff001fee7c = t386;
    *(uint8_t*)0x7fff001fee7b = t387;
    *(uint8_t*)0x7fff001fee7a = t388;
    *(uint8_t*)0x7fff001fee79 = t389;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001feebf = t397;
    *(uint8_t*)0x7fff001feebe = t398;
    *(uint8_t*)0x7fff001feebd = t399;
    *(uint8_t*)0x7fff001feebc = t400;
    *(uint8_t*)0x7fff001feebb = t401;
    *(uint8_t*)0x7fff001feeba = t402;
    *(uint8_t*)0x7fff001feeb9 = t403;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t404;
    *(uint8_t*)0x7fff001feec6 = t405;
    *(uint8_t*)0x7fff001feec5 = t406;
    *(uint8_t*)0x7fff001feec4 = t407;
    *(uint8_t*)0x7fff001feec3 = t408;
    *(uint8_t*)0x7fff001feec2 = t409;
    *(uint8_t*)0x7fff001feec1 = t410;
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
    *(uint8_t*)0x7fff001feee7 = t411;
    *(uint8_t*)0x7fff001feee6 = t412;
    *(uint8_t*)0x7fff001feee5 = t413;
    *(uint8_t*)0x7fff001feee4 = t414;
    *(uint8_t*)0x7fff001feee3 = t415;
    *(uint8_t*)0x7fff001feee2 = t416;
    *(uint8_t*)0x7fff001feee1 = t417;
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
    *(uint8_t*)0x7fff001feeff = t418;
    *(uint8_t*)0x7fff001feefe = t419;
    *(uint8_t*)0x7fff001feefd = t420;
    *(uint8_t*)0x7fff001feefc = t421;
    *(uint8_t*)0x7fff001feefb = t422;
    *(uint8_t*)0x7fff001feefa = t423;
    *(uint8_t*)0x7fff001feef9 = t424;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t425;
    *(uint8_t*)0x7fff001fef0e = t426;
    *(uint8_t*)0x7fff001fef0d = t427;
    *(uint8_t*)0x7fff001fef0c = t428;
    *(uint8_t*)0x7fff001fef0b = t429;
    *(uint8_t*)0x7fff001fef0a = t430;
    *(uint8_t*)0x7fff001fef09 = t431;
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
    *(uint8_t*)0x7fff001fef37 = t432;
    *(uint8_t*)0x7fff001fef36 = t433;
    *(uint8_t*)0x7fff001fef35 = t434;
    *(uint8_t*)0x7fff001fef34 = t435;
    *(uint8_t*)0x7fff001fef33 = t436;
    *(uint8_t*)0x7fff001fef32 = t437;
    *(uint8_t*)0x7fff001fef31 = t438;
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
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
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
    *(uint8_t*)0x7fff001fef7f = t446;
    *(uint8_t*)0x7fff001fef7e = t447;
    *(uint8_t*)0x7fff001fef7d = t448;
    *(uint8_t*)0x7fff001fef7c = t449;
    *(uint8_t*)0x7fff001fef7b = t450;
    *(uint8_t*)0x7fff001fef7a = t451;
    *(uint8_t*)0x7fff001fef79 = t452;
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
    *(uint8_t*)0x7fff001fefbf = t453;
    *(uint8_t*)0x7fff001fefbe = t454;
    *(uint8_t*)0x7fff001fefbd = t455;
    *(uint8_t*)0x7fff001fefbc = t456;
    *(uint8_t*)0x7fff001fefbb = t457;
    *(uint8_t*)0x7fff001fefba = t458;
    *(uint8_t*)0x7fff001fefb9 = t459;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c7360: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a99466: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a99474: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180a99489: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180475dae: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180475db9: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x180475de3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc49fe002a8884736;

    // 0x180475df8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3c660b7d38a07cc;

    // 0x180475dfe: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2870;

    // 0x180475e0c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3c660b7d38a07cb;

    // 0x180475e22: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t460;
    *(uint8_t*)0x7fff001fedee = t461;
    *(uint8_t*)0x7fff001feded = t462;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint8_t*)0x7fff001fedeb = t464;
    *(uint8_t*)0x7fff001fedea = t465;
    *(uint8_t*)0x7fff001fede9 = t466;
    *(uint64_t*)0x7fff001fede8 = v2910;

    // 0x180475e42: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xc6;
    *(uint8_t*)0x7fff001fed26 = 0x83;
    *(uint8_t*)0x7fff001fed25 = 0x4d;
    *(uint8_t*)0x7fff001fed24 = 0x8e;
    *(uint8_t*)0x7fff001fed23 = 0xf;
    *(uint8_t*)0x7fff001fed22 = 0xf7;
    *(uint8_t*)0x7fff001fed21 = 0xf4;
    *(uint64_t*)0x7fff001fed20 = v2943;

    // 0x180475e4d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v2962;

    // 0x180475eb9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t467;
    *(uint8_t*)0x7fff001fee1e = t468;
    *(uint8_t*)0x7fff001fee1d = t469;
    *(uint8_t*)0x7fff001fee1c = t470;
    *(uint8_t*)0x7fff001fee1b = t471;
    *(uint8_t*)0x7fff001fee1a = t472;
    *(uint8_t*)0x7fff001fee19 = t473;
    *(uint64_t*)0x7fff001fee18 = v3030;

    // 0x180475f05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v3068;

    // 0x180475f1f: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t481;
    *(uint8_t*)0x7fff001fee2d = t481;

    // 0x180475f30: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t482;
    *(uint8_t*)0x7fff001fee2e = t482;

    // 0x180475f41: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t483;
    *(uint8_t*)0x7fff001fee2f = t483;

    // 0x180475fc1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v3265;

    // 0x180475fe4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t491;
    *(uint8_t*)0x7fff001fed6e = t492;
    *(uint8_t*)0x7fff001fed6d = t493;
    *(uint8_t*)0x7fff001fed6c = t494;
    *(uint8_t*)0x7fff001fed6b = t495;
    *(uint8_t*)0x7fff001fed6a = t496;
    *(uint8_t*)0x7fff001fed69 = t497;
    *(uint64_t*)0x7fff001fed68 = v3354;

    // 0x180475ffb: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x180476045: cmp r11, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x180476059: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v3582;

    // 0x18047606b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3611;

    // 0x180476078: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3626;

    // 0x18047608e: movzx eax, dl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x1804760c6: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t501;
    *(uint8_t*)0x7fff001fecae = t502;
    *(uint8_t*)0x7fff001fecad = t503;
    *(uint8_t*)0x7fff001fecac = t504;
    *(uint8_t*)0x7fff001fecab = t505;
    *(uint8_t*)0x7fff001fecaa = t506;
    *(uint8_t*)0x7fff001feca9 = t507;
    *(uint64_t*)0x7fff001feca8 = v3711;

    // 0x1804760e2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t508;
    *(uint8_t*)0x7fff001fecb6 = t509;
    *(uint8_t*)0x7fff001fecb5 = t510;
    *(uint8_t*)0x7fff001fecb4 = t511;
    *(uint8_t*)0x7fff001fecb3 = t512;
    *(uint8_t*)0x7fff001fecb2 = t513;
    *(uint8_t*)0x7fff001fecb1 = t514;
    *(uint64_t*)0x7fff001fecb0 = v3736;

    // 0x1804760f0: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3751;

    // 0x18047612e: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x72e6d;

    // 0x180476131: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x80;

    // 0x18047614f: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476176: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2db9f618edf23cad;

    // 0x180476189: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2db9f618edf23cae;

    // 0x1804761c9: cmp rdi, rsi
    *(bytes<0>*)<sym> = t515;

    // 0x1804761cc: adc r8d, 0
    *(bytes<0>*)<sym> = t516;

    // 0x1804761ee: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4067;

    // 0x1804761ff: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2828;

    // 0x180476237: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4155;

    // 0x180476240: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4174;

    // 0x18047624f: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x88;

    // 0x180476267: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476284: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4275;

    // 0x18047629c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4305;

    // 0x1804762ab: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x90;

    // 0x1804762bf: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804762d2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4402;

    // 0x1804762e3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4430;

    // 0x1804762f6: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x18047630c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x180476323: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4536;

    // 0x180476334: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4564;

    // 0x180476347: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x18047635d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x180476374: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4670;

    // 0x180476385: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4698;

    // 0x180476395: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x1804763ab: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x1804763cc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4821;

    // 0x1804763dc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x1804763f2: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x18047640f: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v3947;

    // 0x18047641a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4955;

    // 0x180476421: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0xe1;
    *(uint8_t*)0x7fff001fecce = 0x94;
    *(uint8_t*)0x7fff001feccd = 0x91;
    *(uint8_t*)0x7fff001feccc = 0xcb;
    *(uint8_t*)0x7fff001feccb = 0x9b;
    *(uint8_t*)0x7fff001fecca = 0x67;
    *(uint8_t*)0x7fff001fecc9 = 0xd0;
    *(uint64_t*)0x7fff001fecc8 = v3864;

    // 0x180476430: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xb8;

    // 0x180476444: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476461: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1e;
    *(uint8_t*)0x7fff001fed0e = 0x6b;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0x33;
    *(uint8_t*)0x7fff001fed0b = 0x64;
    *(uint8_t*)0x7fff001fed0a = 0xb8;
    *(uint8_t*)0x7fff001fed09 = 0x1b;
    *(uint64_t*)0x7fff001fed08 = v5082;

    // 0x180476470: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xc0;

    // 0x180476483: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476539: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t517;
    *(uint8_t*)0x7fff001fed16 = t518;
    *(uint8_t*)0x7fff001fed15 = t519;
    *(uint8_t*)0x7fff001fed14 = t520;
    *(uint8_t*)0x7fff001fed13 = t521;
    *(uint8_t*)0x7fff001fed12 = t522;
    *(uint8_t*)0x7fff001fed11 = t523;
    *(uint64_t*)0x7fff001fed10 = v5355;

    // 0x1804765c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x1e;
    *(uint8_t*)0x7fff001fed1e = 0x6b;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x64;
    *(uint8_t*)0x7fff001fed1a = 0xb8;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v5516;

    // 0x180476616: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v5597;

    // 0x180476621: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v5610;

    // 0x18047662f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t524;
    *(uint8_t*)0x7fff001fecee = t525;
    *(uint8_t*)0x7fff001feced = t526;
    *(uint8_t*)0x7fff001fecec = t527;
    *(uint8_t*)0x7fff001feceb = t528;
    *(uint8_t*)0x7fff001fecea = t529;
    *(uint8_t*)0x7fff001fece9 = t530;
    *(uint64_t*)0x7fff001fece8 = v5623;

    // 0x18047663d: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t531;
    *(uint8_t*)0x7fff001fecfe = t532;
    *(uint8_t*)0x7fff001fecfd = t533;
    *(uint8_t*)0x7fff001fecfc = t534;
    *(uint8_t*)0x7fff001fecfb = t535;
    *(uint8_t*)0x7fff001fecfa = t536;
    *(uint8_t*)0x7fff001fecf9 = t537;
    *(uint64_t*)0x7fff001fecf8 = v5636;

    // 0x18047664b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t538;
    *(uint8_t*)0x7fff001fecde = t539;
    *(uint8_t*)0x7fff001fecdd = t540;
    *(uint8_t*)0x7fff001fecdc = t541;
    *(uint8_t*)0x7fff001fecdb = t542;
    *(uint8_t*)0x7fff001fecda = t543;
    *(uint8_t*)0x7fff001fecd9 = t544;
    *(uint64_t*)0x7fff001fecd8 = v5649;

    // 0x180476659: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v5662;

    // 0x180476667: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v5675;

    // 0x180476672: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t552;
    *(uint8_t*)0x7fff001fee26 = t553;
    *(uint8_t*)0x7fff001fee25 = t554;
    *(uint8_t*)0x7fff001fee24 = t555;
    *(uint8_t*)0x7fff001fee23 = t556;
    *(uint8_t*)0x7fff001fee22 = t557;
    *(uint8_t*)0x7fff001fee21 = t558;
    *(uint64_t*)0x7fff001fee20 = v5688;

    // 0x18047667d: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v5701;

    // 0x18047668b: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v5714;

    // 0x180476699: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x2e;
    *(uint8_t*)0x7fff001fecf6 = 0x7e;
    *(uint8_t*)0x7fff001fecf5 = 0x2;
    *(uint8_t*)0x7fff001fecf4 = 0xd6;
    *(uint8_t*)0x7fff001fecf3 = 0x44;
    *(uint8_t*)0x7fff001fecf2 = 0xf1;
    *(uint8_t*)0x7fff001fecf1 = 0x5d;
    *(uint64_t*)0x7fff001fecf0 = v5727;

    // 0x1804766a4: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint8_t*)0x7fff001fec98 = 0xff;
    *(uint128_t*)0x7fff001fec90 = 0xffffffffffffffffc6834d8e0ff7f4de;

    // 0x1804766b7: mov qword ptr [r14 + rcx], r8
    *(uint8_t*)0x7fff001fec97 = 0xb2;
    *(uint8_t*)0x7fff001fec96 = 0xa4;
    *(uint8_t*)0x7fff001fec95 = 0xb2;
    *(uint8_t*)0x7fff001fec94 = 0x42;
    *(uint8_t*)0x7fff001fec93 = 0x49;
    *(uint8_t*)0x7fff001fec92 = 0x82;
    *(uint8_t*)0x7fff001fec91 = 0xd7;
    *(uint64_t*)0x7fff001fec90 = v5763;

    // 0x1804766d1: cmp r10, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x1804766e6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xb2;
    *(uint8_t*)0x7fff001fece6 = 0xa4;
    *(uint8_t*)0x7fff001fece5 = 0xb2;
    *(uint8_t*)0x7fff001fece4 = 0x42;
    *(uint8_t*)0x7fff001fece3 = 0x49;
    *(uint8_t*)0x7fff001fece2 = 0x82;
    *(uint8_t*)0x7fff001fece1 = 0xd7;
    *(uint64_t*)0x7fff001fece0 = v5817;

    // 0x1804766ff: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5834;

    // 0x180476718: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xb2;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0xb2;
    *(uint8_t*)0x7fff001fed04 = 0x42;
    *(uint8_t*)0x7fff001fed03 = 0x49;
    *(uint8_t*)0x7fff001fed02 = 0x82;
    *(uint8_t*)0x7fff001fed01 = 0xd7;
    *(uint64_t*)0x7fff001fed00 = v5851;

    // 0x18047672e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5868;

    // 0x18047673d: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5883;

    // 0x18047674c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5898;

    // 0x18047675e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5913;

    // 0x18047676d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5928;

    // 0x180476785: and edx, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x1804767f9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6067;

    // 0x180476822: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xecc7b1a15c4b626b;

    // 0x180476869: cmp r9, rax
    *(bytes<0>*)<sym> = 0x16c811010b73d43a;

    // 0x180476872: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6205;

    // 0x1804768bd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe6189c292c2cb5dd;

    // 0x1804768c3: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18047690e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t561;
    *(uint8_t*)0x7fff001fedbe = t562;
    *(uint8_t*)0x7fff001fedbd = t563;
    *(uint8_t*)0x7fff001fedbc = t564;
    *(uint8_t*)0x7fff001fedbb = t565;
    *(uint8_t*)0x7fff001fedba = t566;
    *(uint8_t*)0x7fff001fedb9 = t567;
    *(uint64_t*)0x7fff001fedb8 = v6386;

    // 0x180476956: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t568;
    *(uint8_t*)0x7fff001fedae = t569;
    *(uint8_t*)0x7fff001fedad = t570;
    *(uint8_t*)0x7fff001fedac = t571;
    *(uint8_t*)0x7fff001fedab = t572;
    *(uint8_t*)0x7fff001fedaa = t573;
    *(uint8_t*)0x7fff001feda9 = t574;
    *(uint64_t*)0x7fff001feda8 = v6476;

    // 0x180476964: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6496;

    // 0x180476989: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6547;

    // 0x1804769d9: movzx ecx, r9b
    *(bytes<0>*)<sym> = t575;
    *(bytes<0>*)<sym> = t576;

    // 0x180476a56: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t577;
    *(uint8_t*)0x7fff001fed6e = t578;
    *(uint8_t*)0x7fff001fed6d = t579;
    *(uint8_t*)0x7fff001fed6c = t580;
    *(uint8_t*)0x7fff001fed6b = t581;
    *(uint8_t*)0x7fff001fed6a = t582;
    *(uint8_t*)0x7fff001fed69 = t583;
    *(uint64_t*)0x7fff001fed68 = v6799;

    // 0x180476a78: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v6663;

    // 0x180476abd: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v6807;

    // 0x180476ac1: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v6932;

    // 0x180476acc: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t598;
    *(uint8_t*)0x7fff001feebe = t599;
    *(uint8_t*)0x7fff001feebd = t600;
    *(uint8_t*)0x7fff001feebc = t601;
    *(uint8_t*)0x7fff001feebb = t602;
    *(uint8_t*)0x7fff001feeba = t603;
    *(uint8_t*)0x7fff001feeb9 = t604;
    *(uint64_t*)0x7fff001feeb8 = v6964;

    // 0x180476ad7: mov qword ptr [r13 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t605;
    *(uint8_t*)0x7fff001feec6 = t606;
    *(uint8_t*)0x7fff001feec5 = t607;
    *(uint8_t*)0x7fff001feec4 = t608;
    *(uint8_t*)0x7fff001feec3 = t609;
    *(uint8_t*)0x7fff001feec2 = t610;
    *(uint8_t*)0x7fff001feec1 = t611;
    *(uint64_t*)0x7fff001feec0 = v6977;

    // 0x180476afd: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t612;
    *(uint8_t*)0x7fff001feee6 = t613;
    *(uint8_t*)0x7fff001feee5 = t614;
    *(uint8_t*)0x7fff001feee4 = t615;
    *(uint8_t*)0x7fff001feee3 = t616;
    *(uint8_t*)0x7fff001feee2 = t617;
    *(uint8_t*)0x7fff001feee1 = t618;
    *(uint64_t*)0x7fff001feee0 = v7008;

    // 0x180476b0a: mov qword ptr [r13 + 0xb8], rsi
    *(uint64_t*)0x7fff001feef8 = v7035;

    // 0x180476b69: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7121;

    // 0x180476b7e: mov qword ptr [r13 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7163;

    // 0x180476b9d: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t619;
    *(uint8_t*)0x7fff001fef36 = t620;
    *(uint8_t*)0x7fff001fef35 = t621;
    *(uint8_t*)0x7fff001fef34 = t622;
    *(uint8_t*)0x7fff001fef33 = t623;
    *(uint8_t*)0x7fff001fef32 = t624;
    *(uint8_t*)0x7fff001fef31 = t625;
    *(uint64_t*)0x7fff001fef30 = v7198;

    // 0x180476bbc: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7233;

    // 0x180476bd8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t626;
    *(uint8_t*)0x7fff001fee16 = t627;
    *(uint8_t*)0x7fff001fee15 = t628;
    *(uint8_t*)0x7fff001fee14 = t629;
    *(uint8_t*)0x7fff001fee13 = t630;
    *(uint8_t*)0x7fff001fee12 = t631;
    *(uint8_t*)0x7fff001fee11 = t632;
    *(uint64_t*)0x7fff001fee10 = v7268;

    // 0x180476bf1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t633;
    *(uint8_t*)0x7fff001fedce = t634;
    *(uint8_t*)0x7fff001fedcd = t635;
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint8_t*)0x7fff001fedcb = t637;
    *(uint8_t*)0x7fff001fedca = t638;
    *(uint8_t*)0x7fff001fedc9 = t639;
    *(uint64_t*)0x7fff001fedc8 = v7303;

    // 0x180476c0a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t640;
    *(uint8_t*)0x7fff001fee26 = t641;
    *(uint8_t*)0x7fff001fee25 = t642;
    *(uint8_t*)0x7fff001fee24 = t643;
    *(uint8_t*)0x7fff001fee23 = t644;
    *(uint8_t*)0x7fff001fee22 = t645;
    *(uint8_t*)0x7fff001fee21 = t646;
    *(uint64_t*)0x7fff001fee20 = v7338;

    // 0x180476cae: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7489;

    // 0x180476d1f: mov qword ptr [rdi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t647;
    *(uint8_t*)0x7fff001fef66 = t648;
    *(uint8_t*)0x7fff001fef65 = t649;
    *(uint8_t*)0x7fff001fef64 = t650;
    *(uint8_t*)0x7fff001fef63 = t651;
    *(uint8_t*)0x7fff001fef62 = t652;
    *(uint8_t*)0x7fff001fef61 = t653;
    *(uint64_t*)0x7fff001fef60 = v7638;

    // 0x180476d3d: movzx r10d, al
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x180476dc6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t656;
    *(uint8_t*)0x7fff001fef7e = t657;
    *(uint8_t*)0x7fff001fef7d = t658;
    *(uint8_t*)0x7fff001fef7c = t659;
    *(uint8_t*)0x7fff001fef7b = t660;
    *(uint8_t*)0x7fff001fef7a = t661;
    *(uint8_t*)0x7fff001fef79 = t662;
    *(uint64_t*)0x7fff001fef78 = v7853;

    // 0x180476dd8: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t663;
    *(uint8_t*)0x7fff001fefbe = t664;
    *(uint8_t*)0x7fff001fefbd = t665;
    *(uint8_t*)0x7fff001fefbc = t666;
    *(uint8_t*)0x7fff001fefbb = t667;
    *(uint8_t*)0x7fff001fefba = t668;
    *(uint8_t*)0x7fff001fefb9 = t669;
    *(uint64_t*)0x7fff001fefb8 = v7882;

    // 0x180476dee: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7903;

    // 0x180476df6: mov qword ptr [r12 + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7911;

    // 0x180476e42: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7995;

    // 0x180476e9f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8095;

    // 0x180476ebf: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v8126;

    // 0x1811ad713: push rbp
    *(uint8_t*)0x7fff001fee37 = t677;
    *(uint8_t*)0x7fff001fee36 = t678;
    *(uint8_t*)0x7fff001fee35 = t679;
    *(uint8_t*)0x7fff001fee34 = t680;
    *(uint8_t*)0x7fff001fee33 = t681;
    *(uint8_t*)0x7fff001fee32 = t682;
    *(uint8_t*)0x7fff001fee31 = t683;
    *(uint64_t*)0x7fff001fee30 = v8283;

    // 0x1811ad726: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v8310;

    // 0x1811ad754: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3c04ea9c856db9d5;

    // 0x1811ad768: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3c04ea9c856db9d6;

    // 0x1811ad76f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v8367;

    // 0x1811ad799: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8414;

    // 0x1811ad7b1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t684;
    *(uint8_t*)0x7fff001fed3e = t685;
    *(uint8_t*)0x7fff001fed3d = t686;
    *(uint8_t*)0x7fff001fed3c = t687;
    *(uint8_t*)0x7fff001fed3b = t688;
    *(uint8_t*)0x7fff001fed3a = t689;
    *(uint8_t*)0x7fff001fed39 = t690;
    *(uint64_t*)0x7fff001fed38 = v8323;

    // 0x1811ad7c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ad7ce: adc edi, eax
    *(bytes<0>*)<sym> = t691;

    // 0x1811ad7d7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t692;
    *(uint8_t*)0x7fff001fedde = t693;
    *(uint8_t*)0x7fff001feddd = t694;
    *(uint8_t*)0x7fff001feddc = t695;
    *(uint8_t*)0x7fff001feddb = t696;
    *(uint8_t*)0x7fff001fedda = t697;
    *(uint8_t*)0x7fff001fedd9 = t698;
    *(uint64_t*)0x7fff001fedd8 = v8506;

    // 0x1811ad7e5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd1bdc4d24bf35db0;

    // 0x1811ad85a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t699;
    *(uint8_t*)0x7fff001fee26 = t700;
    *(uint8_t*)0x7fff001fee25 = t701;
    *(uint8_t*)0x7fff001fee24 = t702;
    *(uint8_t*)0x7fff001fee23 = t703;
    *(uint8_t*)0x7fff001fee22 = t704;
    *(uint8_t*)0x7fff001fee21 = t705;
    *(uint64_t*)0x7fff001fee20 = v8651;

    // 0x1811ad86e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t706;
    *(uint8_t*)0x7fff001fedee = t707;
    *(uint8_t*)0x7fff001feded = t708;
    *(uint8_t*)0x7fff001fedec = t709;
    *(uint8_t*)0x7fff001fedeb = t710;
    *(uint8_t*)0x7fff001fedea = t711;
    *(uint8_t*)0x7fff001fede9 = t712;
    *(uint64_t*)0x7fff001fede8 = v8593;

    // 0x1811ad894: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t713;
    *(uint8_t*)0x7fff001fedfe = t714;
    *(uint8_t*)0x7fff001fedfd = t715;
    *(uint8_t*)0x7fff001fedfc = t716;
    *(uint8_t*)0x7fff001fedfb = t717;
    *(uint8_t*)0x7fff001fedfa = t718;
    *(uint8_t*)0x7fff001fedf9 = t719;
    *(uint64_t*)0x7fff001fedf8 = v8585;

    // 0x1811ad8cd: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t720;
    *(uint8_t*)0x7fff001fedb6 = t721;
    *(uint8_t*)0x7fff001fedb5 = t722;
    *(uint8_t*)0x7fff001fedb4 = t723;
    *(uint8_t*)0x7fff001fedb3 = t724;
    *(uint8_t*)0x7fff001fedb2 = t725;
    *(uint8_t*)0x7fff001fedb1 = t726;
    *(uint64_t*)0x7fff001fedb0 = v8795;

    // 0x1811ad90d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t727;
    *(uint8_t*)0x7fff001fee16 = t728;
    *(uint8_t*)0x7fff001fee15 = t729;
    *(uint8_t*)0x7fff001fee14 = t730;
    *(uint8_t*)0x7fff001fee13 = t731;
    *(uint8_t*)0x7fff001fee12 = t732;
    *(uint8_t*)0x7fff001fee11 = t733;
    *(uint64_t*)0x7fff001fee10 = v8873;

    // 0x1811ad957: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8380;

    // 0x1811ad98a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v8960;

    // 0x1811ad9a4: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x7a;
    *(uint8_t*)0x7fff001fede6 = 0x6e;
    *(uint8_t*)0x7fff001fede5 = 0x7;
    *(uint8_t*)0x7fff001fede4 = 0x6d;
    *(uint8_t*)0x7fff001fede3 = 0x7a;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint64_t*)0x7fff001fede0 = v8325;

    // 0x1811ad9ea: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6f9be42f8c8b14a;

    // 0x1811ad9fb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9177;

    // 0x1811ada02: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9195;

    // 0x1811ada12: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9210;

    // 0x1811ada26: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xea;
    *(uint8_t*)0x7fff001fed4e = 0x48;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0xa2;
    *(uint8_t*)0x7fff001fed4a = 0xef;
    *(uint8_t*)0x7fff001fed49 = 0x9c;
    *(uint64_t*)0x7fff001fed48 = v9232;

    // 0x1811ada3a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xb3;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0x71;
    *(uint8_t*)0x7fff001fedac = 0x12;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xad;
    *(uint8_t*)0x7fff001feda9 = 0x5;
    *(uint64_t*)0x7fff001feda8 = v9252;

    // 0x1811ada4c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t734;
    *(uint8_t*)0x7fff001fed56 = t735;
    *(uint8_t*)0x7fff001fed55 = t736;
    *(uint8_t*)0x7fff001fed54 = t737;
    *(uint8_t*)0x7fff001fed53 = t738;
    *(uint8_t*)0x7fff001fed52 = t739;
    *(uint8_t*)0x7fff001fed51 = t740;
    *(uint64_t*)0x7fff001fed50 = v9273;

    // 0x1811ada5c: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x1811ada72: movzx eax, al
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x1811ada9c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9366;

    // 0x1811adac6: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfe325117;

    // 0x1811adae4: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811adb20: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v9381;

    // 0x1811adb2a: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xfe32511f;

    // 0x1811adb3f: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811adb4d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t743;
    *(uint8_t*)0x7fff001fee1e = t744;
    *(uint8_t*)0x7fff001fee1d = t745;
    *(uint8_t*)0x7fff001fee1c = t746;
    *(uint8_t*)0x7fff001fee1b = t747;
    *(uint8_t*)0x7fff001fee1a = t748;
    *(uint8_t*)0x7fff001fee19 = t749;
    *(uint64_t*)0x7fff001fee18 = v9616;

    // 0x1811adb56: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t750;
    *(uint8_t*)0x7fff001fed8e = t751;
    *(uint8_t*)0x7fff001fed8d = t752;
    *(uint8_t*)0x7fff001fed8c = t753;
    *(uint8_t*)0x7fff001fed8b = t754;
    *(uint8_t*)0x7fff001fed8a = t755;
    *(uint8_t*)0x7fff001fed89 = t756;
    *(uint64_t*)0x7fff001fed88 = v9629;

    // 0x1811adb62: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t757;
    *(uint8_t*)0x7fff001fed86 = t758;
    *(uint8_t*)0x7fff001fed85 = t759;
    *(uint8_t*)0x7fff001fed84 = t760;
    *(uint8_t*)0x7fff001fed83 = t761;
    *(uint8_t*)0x7fff001fed82 = t762;
    *(uint8_t*)0x7fff001fed81 = t763;
    *(uint64_t*)0x7fff001fed80 = v9642;

    // 0x1811adb71: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t764;
    *(uint8_t*)0x7fff001fed96 = t765;
    *(uint8_t*)0x7fff001fed95 = t766;
    *(uint8_t*)0x7fff001fed94 = t767;
    *(uint8_t*)0x7fff001fed93 = t768;
    *(uint8_t*)0x7fff001fed92 = t769;
    *(uint8_t*)0x7fff001fed91 = t770;
    *(uint64_t*)0x7fff001fed90 = v9655;

    // 0x1811adb80: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t771;
    *(uint8_t*)0x7fff001fed76 = t772;
    *(uint8_t*)0x7fff001fed75 = t773;
    *(uint8_t*)0x7fff001fed74 = t774;
    *(uint8_t*)0x7fff001fed73 = t775;
    *(uint8_t*)0x7fff001fed72 = t776;
    *(uint8_t*)0x7fff001fed71 = t777;
    *(uint64_t*)0x7fff001fed70 = v9668;

    // 0x1811adb8f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t778;
    *(uint8_t*)0x7fff001fed7e = t779;
    *(uint8_t*)0x7fff001fed7d = t780;
    *(uint8_t*)0x7fff001fed7c = t781;
    *(uint8_t*)0x7fff001fed7b = t782;
    *(uint8_t*)0x7fff001fed7a = t783;
    *(uint8_t*)0x7fff001fed79 = t784;
    *(uint64_t*)0x7fff001fed78 = v9681;

    // 0x1811adba6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9696;

    // 0x1811adbbf: mov qword ptr [rsi + r11], rdx
    *(uint8_t*)0x7fff001fedc7 = t785;
    *(uint8_t*)0x7fff001fedc6 = t786;
    *(uint8_t*)0x7fff001fedc5 = t787;
    *(uint8_t*)0x7fff001fedc4 = t788;
    *(uint8_t*)0x7fff001fedc3 = t789;
    *(uint8_t*)0x7fff001fedc2 = t790;
    *(uint8_t*)0x7fff001fedc1 = t791;
    *(uint64_t*)0x7fff001fedc0 = v9711;

    // 0x1811adbf4: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x1811adc07: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1811adc33: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9883;

    // 0x1811adceb: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t792;
    *(uint8_t*)0x7fff001fed9e = t793;
    *(uint8_t*)0x7fff001fed9d = t794;
    *(uint8_t*)0x7fff001fed9c = t795;
    *(uint8_t*)0x7fff001fed9b = t796;
    *(uint8_t*)0x7fff001fed9a = t797;
    *(uint8_t*)0x7fff001fed99 = t798;
    *(uint64_t*)0x7fff001fed98 = v9900;

    // 0x1811add64: cmp r10, rcx
    *(bytes<0>*)<sym> = t799;

    // 0x1811add6a: and eax, ebx
    *(bytes<0>*)<sym> = t800;

    // 0x1811add78: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v7851;

    // 0x1811addae: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10340;

    // 0x1811addb6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10353;

    // 0x1811addf8: and r11d, edi
    *(bytes<0>*)<sym> = t801;

    // 0x1811addfb: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t802;
    *(uint8_t*)0x7fff001fedee = t803;
    *(uint8_t*)0x7fff001feded = t804;
    *(uint8_t*)0x7fff001fedec = t805;
    *(uint8_t*)0x7fff001fedeb = t806;
    *(uint8_t*)0x7fff001fedea = t807;
    *(uint8_t*)0x7fff001fede9 = t808;
    *(uint64_t*)0x7fff001fede8 = v10425;

    // 0x1811ade0a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t809;
    *(uint8_t*)0x7fff001fedf6 = t810;
    *(uint8_t*)0x7fff001fedf5 = t811;
    *(uint8_t*)0x7fff001fedf4 = t812;
    *(uint8_t*)0x7fff001fedf3 = t813;
    *(uint8_t*)0x7fff001fedf2 = t814;
    *(uint8_t*)0x7fff001fedf1 = t815;
    *(uint64_t*)0x7fff001fedf0 = v10454;

    // 0x1811ade7f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x51;
    *(uint8_t*)0x7fff001fedfe = 0x71;
    *(uint8_t*)0x7fff001fedfd = 0xa4;
    *(uint8_t*)0x7fff001fedfc = 0x1b;
    *(uint8_t*)0x7fff001fedfb = 0xc;
    *(uint8_t*)0x7fff001fedfa = 0xa1;
    *(uint8_t*)0x7fff001fedf9 = 0xcd;
    *(uint64_t*)0x7fff001fedf8 = v10580;

    // 0x1811adeb5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t816;
    *(uint8_t*)0x7fff001fee06 = t817;
    *(uint8_t*)0x7fff001fee05 = t818;
    *(uint8_t*)0x7fff001fee04 = t819;
    *(uint8_t*)0x7fff001fee03 = t820;
    *(uint8_t*)0x7fff001fee02 = t821;
    *(uint8_t*)0x7fff001fee01 = t822;
    *(uint64_t*)0x7fff001fee00 = v10663;

    // 0x1811adf71: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t816;
    *(uint8_t*)0x7fff001fee46 = t817;
    *(uint8_t*)0x7fff001fee45 = t818;
    *(uint8_t*)0x7fff001fee44 = t819;
    *(uint8_t*)0x7fff001fee43 = t820;
    *(uint8_t*)0x7fff001fee42 = t821;
    *(uint8_t*)0x7fff001fee41 = t822;
    *(uint64_t*)0x7fff001fee40 = v10663;

    // 0x1811adf74: mov qword ptr [r11 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t823;
    *(uint8_t*)0x7fff001fee7e = t824;
    *(uint8_t*)0x7fff001fee7d = t825;
    *(uint8_t*)0x7fff001fee7c = t826;
    *(uint8_t*)0x7fff001fee7b = t827;
    *(uint8_t*)0x7fff001fee7a = t828;
    *(uint8_t*)0x7fff001fee79 = t829;
    *(uint64_t*)0x7fff001fee78 = v10868;

    // 0x1811adfa7: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t830;
    *(uint8_t*)0x7fff001feebe = t831;
    *(uint8_t*)0x7fff001feebd = t832;
    *(uint8_t*)0x7fff001feebc = t833;
    *(uint8_t*)0x7fff001feebb = t834;
    *(uint8_t*)0x7fff001feeba = t835;
    *(uint8_t*)0x7fff001feeb9 = t836;
    *(uint64_t*)0x7fff001feeb8 = v10957;

    // 0x1811adfd6: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t837;
    *(uint8_t*)0x7fff001feec6 = t838;
    *(uint8_t*)0x7fff001feec5 = t839;
    *(uint8_t*)0x7fff001feec4 = t840;
    *(uint8_t*)0x7fff001feec3 = t841;
    *(uint8_t*)0x7fff001feec2 = t842;
    *(uint8_t*)0x7fff001feec1 = t843;
    *(uint64_t*)0x7fff001feec0 = v11020;

    // 0x1811adfdd: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t844;
    *(uint8_t*)0x7fff001feee6 = t845;
    *(uint8_t*)0x7fff001feee5 = t846;
    *(uint8_t*)0x7fff001feee4 = t847;
    *(uint8_t*)0x7fff001feee3 = t848;
    *(uint8_t*)0x7fff001feee2 = t849;
    *(uint8_t*)0x7fff001feee1 = t850;
    *(uint64_t*)0x7fff001feee0 = v10755;

    // 0x1811adfeb: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v11050;

    // 0x1811ae010: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t851;
    *(uint8_t*)0x7fff001fef0e = t852;
    *(uint8_t*)0x7fff001fef0d = t853;
    *(uint8_t*)0x7fff001fef0c = t854;
    *(uint8_t*)0x7fff001fef0b = t855;
    *(uint8_t*)0x7fff001fef0a = t856;
    *(uint8_t*)0x7fff001fef09 = t857;
    *(uint64_t*)0x7fff001fef08 = v11083;

    // 0x1811ae02e: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t858;
    *(uint8_t*)0x7fff001fef36 = t859;
    *(uint8_t*)0x7fff001fef35 = t860;
    *(uint8_t*)0x7fff001fef34 = t861;
    *(uint8_t*)0x7fff001fef33 = t862;
    *(uint8_t*)0x7fff001fef32 = t863;
    *(uint8_t*)0x7fff001fef31 = t864;
    *(uint64_t*)0x7fff001fef30 = v11137;

    // 0x1811ae043: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t865;
    *(uint8_t*)0x7fff001fef7e = t866;
    *(uint8_t*)0x7fff001fef7d = t867;
    *(uint8_t*)0x7fff001fef7c = t868;
    *(uint8_t*)0x7fff001fef7b = t869;
    *(uint8_t*)0x7fff001fef7a = t870;
    *(uint8_t*)0x7fff001fef79 = t871;
    *(uint64_t*)0x7fff001fef78 = v11170;

    // 0x1811ae0a1: imul r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t872;

    // 0x1811ae0bc: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t873;
    *(uint8_t*)0x7fff001fefb6 = t874;
    *(uint8_t*)0x7fff001fefb5 = t875;
    *(uint8_t*)0x7fff001fefb4 = t876;
    *(uint8_t*)0x7fff001fefb3 = t877;
    *(uint8_t*)0x7fff001fefb2 = t878;
    *(uint8_t*)0x7fff001fefb1 = t879;
    *(uint64_t*)0x7fff001fefb0 = v11306;

    // 0x1811ae0e4: mov qword ptr [r10 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11351;

    // 0x1811ae120: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t880;
    *(uint8_t*)0x7fff001fefde = t881;
    *(uint8_t*)0x7fff001fefdd = t882;
    *(uint8_t*)0x7fff001fefdc = t883;
    *(uint8_t*)0x7fff001fefdb = t884;
    *(uint8_t*)0x7fff001fefda = t885;
    *(uint8_t*)0x7fff001fefd9 = t886;
    *(uint64_t*)0x7fff001fefd8 = v11418;

    // 0x1811ae14a: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t887;
    *(uint8_t*)0x7fff001fefe6 = t888;
    *(uint8_t*)0x7fff001fefe5 = t889;
    *(uint8_t*)0x7fff001fefe4 = t890;
    *(uint8_t*)0x7fff001fefe3 = t891;
    *(uint8_t*)0x7fff001fefe2 = t892;
    *(uint8_t*)0x7fff001fefe1 = t893;
    *(uint64_t*)0x7fff001fefe0 = v11463;

    // 0x1803f55d5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1803f55da;

    // 0x1803f55e2: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1803f55e7;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t894;
    *(uint8_t*)0x7fff001feff6 = t895;
    *(uint8_t*)0x7fff001feff5 = t896;
    *(uint8_t*)0x7fff001feff4 = t897;
    *(uint8_t*)0x7fff001feff3 = t898;
    *(uint8_t*)0x7fff001feff2 = t899;
    *(uint8_t*)0x7fff001feff1 = t900;
    *(uint64_t*)0x7fff001feff0 = v11642;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t901;
    *(uint8_t*)0x7fff001fefee = t902;
    *(uint8_t*)0x7fff001fefed = t903;
    *(uint8_t*)0x7fff001fefec = t904;
    *(uint8_t*)0x7fff001fefeb = t905;
    *(uint8_t*)0x7fff001fefea = t906;
    *(uint8_t*)0x7fff001fefe9 = t907;
    *(uint64_t*)0x7fff001fefe8 = v11600;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t908;
    *(uint8_t*)0x7fff001fefe6 = t909;
    *(uint8_t*)0x7fff001fefe5 = t910;
    *(uint8_t*)0x7fff001fefe4 = t911;
    *(uint8_t*)0x7fff001fefe3 = t912;
    *(uint8_t*)0x7fff001fefe2 = t913;
    *(uint8_t*)0x7fff001fefe1 = t914;
    *(uint64_t*)0x7fff001fefe0 = v11634;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t915;
```
