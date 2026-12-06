# Devirtualized pseudocode — chain bdll_1803e4501

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4501` |
| seed | `0xd0ef636f1abfe496` |
| insns_emulated | `4000` |
| expected_insns | `1237` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18167e6c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3501 |
| raw mem_writes | 4614 |
| stmts after lifting | 8115 |
| constant-only writes before fold | 5466 |
| constant-only writes after fold  | 5466 |
| byte-stores coalesced | 468 |
| stmts killed by DCE | 4573 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xa33bb352ae366ea3
   rcx = 0x2
   rdx = 0x74ff199cfea3d00b
   r12 = 0x0
   r13 = 0x28fa516c0d00fdc4
   rsp = 0x7fff001fecd8
   rip = 0x18167e6cb
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2869)
    t2 = zext<?>(v2872)
    t3 = zext<?>(v2880)
    t4 = zext<?>(v2883)
    t5 = (v2891 >> 0x1e)
    t6 = zext<?>(v2902)
    t7 = zext<?>(v2905)
    t8 = zext<?>(v2921)
    t9 = zext<?>(v2924)
   t10 = zext<?>(v2935)
   t11 = (v2925 << 0x1e)
   t12 = (v2884 | v2945)
   t13 = (v2959 >> 0x3c)
   t14 = zext<?>(v2976)
   t15 = concat(extract<63:8>(v2977), (extract<7:0>(v2961) + zext<?>(v2970)))
   t16 = zext<?>(v2988)
   t17 = (v2989 << 0x3c)
   t18 = (v2952 & v2998)
   t19 = (v3000 - v3007)
   t20 = (v3009 + v2991)
   t21 = zext<?>(v3042)
   t22 = zext<?>(v3045)
   t23 = zext<?>(v3061)
   t24 = zext<?>(v3064)
   t25 = (v3065 << 0x1e)
   t26 = (v3046 | v3075)
   t27 = zext<?>(v3089)
   t28 = zext<?>(v3105)
   t29 = concat(extract<63:8>(v3106), (extract<7:0>(v2961) + zext<?>(v3099)))
   t30 = zext<?>(v3117)
   t31 = (v3118 << 0x3c)
   t32 = (v3082 & v2998)
   t33 = (v3127 - v3007)
   t34 = (v3134 + v3120)
   t35 = zext<?>(v3178)
   t36 = zext<?>(v3181)
   t37 = zext<?>(v3197)
   t38 = (v3198 << 0x1e)
   t39 = (v3182 | v3208)
   t40 = zext<?>(v3222)
   t41 = concat(extract<63:8>(v2961), (extract<7:0>(v2961) + zext<?>(v3232)))
   t42 = zext<?>(v3284)
   t43 = (v3285 << 0x3c)
   t44 = (v3215 & v2998)
   t45 = (v3294 - v3007)
   t46 = (v3301 + v3287)
   t47 = zext<?>(v3474)
   t48 = zext<?>(v3477)
   t49 = zext<?>(v3485)
   t50 = zext<?>(v3495)
   t51 = zext<?>(v3498)
   t52 = zext<?>(v3506)
   t53 = zext<?>(v3513)
   t54 = (v3543 >> 0x1e)
   t55 = zext<?>(v3552)
   t56 = zext<?>(v3560)
   t57 = zext<?>(v3568)
   t58 = zext<?>(v3576)
   t59 = zext<?>(v3590)
   t60 = zext<?>(v3598)
   t61 = concat(0x0, (((~(v3615) & ~(v3619)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, (((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v3640)
   t64 = zext<?>(v3643)
   t65 = zext<?>(v3646)
   t66 = zext<?>(v3663)
   t67 = (v3664 << 0x1e)
   t68 = (v3514 | v3674)
   t69 = zext<?>(v3690)
   t70 = zext<?>(v3705)
   t71 = concat(0x3fffff, ((v3719 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v3723)
   t73 = zext<?>(v3732)
   t74 = concat(0x0, ((((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v3750)
   t76 = concat(extract<63:8>(v3706), (((~(v3762) & ~(v3766)) == 1) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v3706), ((((~(v3762) & ~(v3766)) == 1) ? 0x1 : 0x0) | ((((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0))))
   t78 = (v3472 >> 0x3c)
   t79 = zext<?>(v3784)
   t80 = zext<?>(v3792)
   t81 = concat(0x0, (((~(v3809) & ~(v3813)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v3817)
   t83 = zext<?>(v3820)
   t84 = concat(0x0, (((~(v3838) & ~(v3842)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v3846)
   t86 = concat(extract<63:8>(v3847), extract<7:0>(v3846))
   t87 = (v3681 & v3863)
   t88 = concat(extract<63:8>(v3847), (extract<7:0>(v3846) + ((((~(v3762) & ~(v3766)) == 1) ? 0x1 : 0x0) | ((((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0)))))
   t89 = zext<?>(v3881)
   t90 = (v3882 << 0x3c)
   t91 = (v3865 - v3931)
   t92 = (v3933 + v3884)
   t93 = (v4481 - v3931)
   t94 = -(v7322)
   t95 = (v7318 + v7324)
   t96 = (v7340 + v7322)
   t97 = (v7365 - v7363)
   t98 = (v7414 + v7363)
   t99 = (v7462 * v7464)
  t100 = (v7483 * v7477)
  t101 = (v7485 + v7466)
  t102 = (v7464 * v7481)
  t103 = (v7477 * v7460)
  t104 = (v7509 + v7501)
  t105 = (v7521 + v7489)
  t106 = (v7576 - v7574)
  t107 = (v7586 + v7574)
  t108 = concat(extract<63:8>(v7578), 0xc2)
  t109 = concat(extract<63:8>(v7578), 0x39)
  t110 = (v7684 + v2893)
  t111 = (v7686 + v7698)
  t112 = zext<?>(v7820)
  t113 = (v7705 >> 0x8)
  t114 = (v7823 - v7785)
  t115 = (v7840 + v7785)
  t116 = -(v7895)
  t117 = (v7905 - v7844)
  t118 = (v7919 + v7769)
  t119 = concat(extract<63:8>(v7821), (extract<7:0>(v7705) - 0x89))
  t120 = concat(extract<63:16>(v7821), zext<16>((extract<7:0>(v7705) - 0x89)))
  t121 = zext<?>(v7967)
  t122 = concat(extract<63:8>(v7968), ((extract<7:0>(v7705) - 0x89) + 0x89))
  t123 = concat(extract<63:8>(v7963), 0x38)
  t124 = concat(extract<63:8>(v7963), (0x38 - ((extract<7:0>(v7705) - 0x89) + 0x89)))
  t125 = concat(extract<63:16>(v7821), 0x0)
  t126 = zext<?>(v7992)
  t127 = concat(extract<63:8>(v7993), ((extract<7:0>(v7705) - 0x89) + 0x89))
  t128 = concat(extract<63:8>(v7988), 0xc2)
  t129 = concat(extract<63:8>(v7988), (0xc2 - ((extract<7:0>(v7705) - 0x89) + 0x89)))
  t130 = concat(extract<63:8>(v8020), ((extract<7:0>(v7705) - 0x89) + 0x89))
  t131 = (v8038 >> 0x30)
  t132 = (v7947 >> 0x20)
  t133 = concat(extract<63:8>(v7993), 0x68)
  t134 = concat(extract<63:8>(v7993), 0xf0)
  t135 = -(v9031)
  t136 = (v9095 + 0x8)
  t137 = (0xfffffffffffffff8 + (v9121 + v9097))
  t138 = concat(extract<63:8>(v9355), 0x0)
  t139 = (v10938 ^ v10936)
  t140 = (v10940 * v10936)
  t141 = (v10951 >> 0x3c)
  t142 = (v10960 >> 0x20)
  t143 = (v10962 >> (zext<64>(extract<7:0>(v10953)) & 0x3f))
  t144 = (v10969 ^ v10947)
  t145 = (v10984 * v10936)
  t146 = (v10997 ^ v10995)
  t147 = (v10999 * v10995)
  t148 = (v11010 >> 0x3c)
  t149 = (v11019 >> 0x20)
  t150 = (v11021 >> (zext<64>(extract<7:0>(v11012)) & 0x3f))
  t151 = (v11028 ^ v11006)
  t152 = (v11035 * v10995)
  t153 = (v10991 ^ v11042)
  t154 = (v11053 ^ v11046)
  t155 = (v11064 ^ v11062)
  t156 = (v11066 * v11062)
  t157 = (v11077 >> 0x3c)
  t158 = (v11086 >> 0x20)
  t159 = (v11088 >> (zext<64>(extract<7:0>(v11079)) & 0x3f))
  t160 = (v11095 ^ v11073)
  t161 = (v11102 * v11062)
  t162 = (v11109 ^ v11042)
  t163 = (v11120 ^ v11113)
  t164 = (v11122 | v11055)
  t165 = concat(extract<63:8>(v11113), ((v11168 == 1) ? 0x1 : 0x0))
  t166 = (v11185 ^ v11183)
  t167 = (v11187 * v11183)
  t168 = (v11198 >> 0x3c)
  t169 = (v11207 >> 0x20)
  t170 = (v11209 >> (zext<64>(extract<7:0>(v11200)) & 0x3f))
  t171 = (v11216 ^ v11194)
  t172 = (v11223 * v11183)
  t173 = concat(0x0, (0x1 & ((v11168 == 1) ? 0x1 : 0x0)))
  t174 = (v11230 ^ v11042)
  t175 = (v11248 ^ v11241)
  t176 = concat(0x0, ((v11255 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v11273)
  t178 = zext<?>(v11276)
  t179 = (v11297 ^ v11295)
  t180 = (v11299 * v11295)
  t181 = (v11310 >> 0x3c)
  t182 = (v11319 >> 0x20)
  t183 = (v11321 >> (zext<64>(extract<7:0>(v11312)) & 0x3f))
  t184 = (v11328 ^ v11306)
  t185 = (v11335 * v11295)
  t186 = (v11342 ^ v11042)
  t187 = (v11353 - v11159)
  t188 = (v11369 + v11361)
  t189 = (v11371 * v11277)
  t190 = (v11159 + v11379)
  t191 = (v11442 - v11429)
  t192 = (v11462 ^ v11460)
  t193 = (v11464 * v11460)
  t194 = (v11475 >> 0x3c)
  t195 = (v11484 >> 0x20)
  t196 = (v11486 >> (zext<64>(extract<7:0>(v11477)) & 0x3f))
  t197 = (v11493 ^ v11471)
  t198 = (v11509 ^ v11507)
  t199 = (v11511 * v11507)
  t200 = (v11522 >> 0x3c)
  t201 = (v11531 >> 0x20)
  t202 = (v11533 >> (zext<64>(extract<7:0>(v11524)) & 0x3f))
  t203 = (v11500 * v11460)
  t204 = (v11540 ^ v11518)
  t205 = (v11551 * v11507)
  t206 = (v11547 ^ v11558)
  t207 = (v11595 ^ v11588)
  t208 = concat(0x0, ((v11609 == 1) ? 0x1 : 0x0))
  t209 = (v11637 ^ v11635)
  t210 = (v11639 * v11635)
  t211 = (v11650 >> 0x3c)
  t212 = (v11659 >> 0x20)
  t213 = (v11661 >> (zext<64>(extract<7:0>(v11652)) & 0x3f))
  t214 = (v11668 ^ v11646)
  t215 = (v11675 * v11635)
  t216 = (v11682 ^ v11558)
  t217 = (v11693 ^ v11686)
  t218 = concat(0x0, ((v11707 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v11722)
  t220 = (v11734 ^ v11732)
  t221 = (v11736 * v11732)
  t222 = (v11747 >> 0x3c)
  t223 = (v11756 >> 0x20)
  t224 = (v11758 >> (zext<64>(extract<7:0>(v11749)) & 0x3f))
  t225 = (v11765 ^ v11743)
  t226 = (v11772 * v11732)
  t227 = zext<?>(v11783)
  t228 = concat(extract<63:8>(v11784), (((v11609 == 1) ? 0x1 : 0x0) & ((v11707 == 1) ? 0x1 : 0x0)))
  t229 = concat(extract<63:8>(v11784), 0x0)
  t230 = (v11779 ^ v11558)
  t231 = (v11814 ^ v11807)
  t232 = concat(0x0, ((v11828 == 1) ? 0x1 : 0x0))
  t233 = (v10934 ^ v11850)
  t234 = (v11852 * v11850)
  t235 = (v11863 >> 0x3c)
  t236 = (v11872 >> 0x20)
  t237 = (v11874 >> (zext<64>(extract<7:0>(v11865)) & 0x3f))
  t238 = (v11881 ^ v11859)
  t239 = (v11888 * v11850)
  t240 = (v11895 ^ v11558)
  t241 = (v11919 - v11159)
  t242 = (v11927 - v11379)
  t243 = (v11951 + v11943)
  t244 = (v12402 - v11379)
  t245 = (v12434 + v12426)
  t246 = (v12459 + v11429)
  t247 = (v12491 + v12483)
  t248 = (v12550 - v12552)
  t249 = (v12573 | v11163)
  t250 = concat(0x0, ((v12580 == 0) ? 0x1 : 0x0))
  t251 = concat(0x0, (((v12580 == 0) ? 0x1 : 0x0) & 0x56))
  t252 = zext<?>(v12745)
  t253 = (v12556 * v12748)
  t254 = (v12755 + v12552)
  t255 = (v12782 & v12780)
  t256 = (v12704 + v12778)
  t257 = (v12804 & v12780)
  t258 = (v12813 >> 0x25)
  t259 = zext<?>(v12848)
  t260 = (v12849 << 0x25)
  t261 = (v12857 | v12806)
  t262 = (v12907 - v12864)
  t263 = (v12864 + v12917)
  t264 = (v12929 | v11131)
  t265 = (v12938 - v12921)
  t266 = (v12940 * v12931)
  t267 = (v12952 - v12921)
  t268 = (v12921 + v12948)
  t269 = (v12954 - v12948)
  t270 = (v12948 + v12917)
  t271 = (v12909 - v12978)
  t272 = -(v13028)
  t273 = (v13030 * v12748)
  t274 = (v13038 + v13028)
  t275 = (v13057 & 0xffffffffffffff00)
  t276 = (v13059 | v13066)
  t277 = (v12552 - v13068)
  t278 = (v13083 * v13075)
  t279 = (v13090 + v13068)
  t280 = (v13111 + v12778)
  t281 = (v13113 + v13104)
  t282 = zext<?>(v13148)
  t283 = concat(extract<63:8>(v13151), 0x0)
  t284 = zext<?>(v13160)
  t285 = (v12778 + v13140)
  t286 = (v13219 & v13211)
  t287 = concat(extract<63:8>(v13211), (extract<7:0>(v13211) - extract<7:0>(v13121)))
  t288 = concat(extract<63:16>(v13211), 0x0)
  t289 = zext<?>(v13240)
  t290 = concat(extract<63:8>(v13241), extract<7:0>(v13121))
  t291 = concat(0x0, (0xc2 - extract<7:0>(v13121)))
  t292 = zext<?>(v13292)
  t293 = concat(extract<63:16>(v13293), 0x0)
  t294 = zext<?>(v13299)
  t295 = concat(0x0, (0x77 - extract<7:0>(v13121)))
  t296 = zext<?>(v13318)
  t297 = concat(extract<63:16>(v13319), 0x0)
  t298 = zext<?>(v13388)
  t299 = concat(extract<63:16>(v13389), 0x0)
  t300 = concat(extract<63:8>(v13391), extract<7:0>(v13121))
  t301 = (v13121 >> 0x8)
  t302 = (v13410 >> 0x8)
  t303 = zext<?>(v13495)
  t304 = (v13496 << 0x1d)
  t305 = (v13412 - v13403)
  t306 = (v13511 + v13504)
  t307 = zext<?>(v13552)
  t308 = zext<?>(v13560)
  t309 = (v13602 - v13533)
  t310 = (v13620 - v13533)
  t311 = (v13695 >> 0x30)
  t312 = (v13683 >> 0x20)
  t313 = concat(extract<63:8>(v13436), 0x68)
  t314 = concat(extract<63:8>(v13436), 0xe)
  t315 = zext<?>(v13795)
  t316 = concat(extract<63:16>(v13796), 0x0)
  t317 = zext<?>(v13802)
  t318 = (v13919 | v11702)
  t319 = zext<?>(v13984)
  t320 = concat(extract<63:16>(v13985), 0x0)
  t321 = concat(extract<63:8>(v13987), 0x5a)
  t322 = (v13921 | v11604)
  t323 = concat(0x0, ((v14043 == 0) ? 0x1 : 0x0))
  t324 = concat(0x0, (((v14043 == 0) ? 0x1 : 0x0) | 0x1))
  t325 = concat(0x0, (zext<16>((((v14043 == 0) ? 0x1 : 0x0) | 0x1)) * 0xbb))
  t326 = concat(extract<63:8>(v14070), (extract<7:0>((zext<16>((((v14043 == 0) ? 0x1 : 0x0) | 0x1)) * 0xbb)) + 0x42))
  t327 = (v14217 + v11899)
  t328 = zext<?>(v14240)
  t329 = concat(extract<63:8>(v14241), (extract<7:0>(v14225) - 0x32))
  t330 = concat(extract<63:16>(v14241), 0x0)
  t331 = zext<?>(v14270)
  t332 = concat(0x0, extract<7:0>(v14270))
  t333 = (v14305 >> 0x8)
  t334 = (v14314 >> 0x38)
  t335 = (v14225 >> 0x28)
  t336 = (v14400 * v11277)
  t337 = (v14390 - v14408)
  t338 = (v14420 + v14412)
  t339 = (v14442 + v14434)
  t340 = (v14456 + v14360)
  t341 = (v14492 + v14408)
  t342 = (v14532 + v14524)
  t343 = (v14534 + v12527)
  t344 = (v14768 * v14766)
  t345 = (v14774 >> 0x20)
  t346 = (v14783 >> 0x3c)
  t347 = (v14776 >> (zext<64>(extract<7:0>(v14785)) & 0x3f))
  t348 = (v14792 ^ v14770)
  t349 = (v14803 * v14766)
  t350 = (v14810 ^ v14762)
  t351 = (v14814 * v14799)
  t352 = (v14845 ^ v14801)
  t353 = (v15694 * v15686)
  t354 = (v15723 - v15662)
  t355 = (v15725 - v15696)
  t356 = (v15741 - v15668)
  t357 = (v15751 + v15743)
  t358 = (v15696 + v15662)
  t359 = (v15668 + v15774)
  t360 = (v15916 - v15677)
  t361 = (v15926 + v15918)
  t362 = (v15686 + v15774)
  t363 = (v15733 - v15963)
  t364 = (v15978 + v15970)
  t365 = (v15963 + v15774)
  t366 = (v16032 - v15897)
  t367 = (v16042 - v16025)
  t368 = (v16052 + v16044)
  t369 = (v16025 + v15897)
  t370 = (v16034 - v16110)
  t371 = (v16136 + v16128)
  t372 = (v16110 + v15897)
  t373 = (v18699 - v18701)
  t374 = (v18703 - v18692)
  t375 = (v18719 + v18711)
  t376 = (v18692 + v18701)
  t377 = (v18771 + v18763)
  t378 = (v21545 - v21353)
  t379 = (v21763 - v21353)
  t380 = (v21368 + v21765)
  t381 = (v21359 + v21353)
  t382 = (v21765 - v21990)
  t383 = (v22005 + v21997)
  t384 = (v21990 + v21353)
  t385 = (v22286 * v21949)
  t386 = (v21353 - v22061)
  t387 = (v22358 + v22351)
  t388 = (v22374 + v22366)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2050)
  t397 = extract<55:48>(v2050)
  t398 = extract<47:40>(v2050)
  t399 = extract<39:32>(v2050)
  t400 = extract<31:24>(v2050)
  t401 = extract<23:16>(v2050)
  t402 = extract<15:8>(v2050)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2048)
  t411 = extract<55:48>(v2048)
  t412 = extract<47:40>(v2048)
  t413 = extract<39:32>(v2048)
  t414 = extract<31:24>(v2048)
  t415 = extract<23:16>(v2048)
  t416 = extract<15:8>(v2048)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2054)
  t432 = extract<55:48>(v2054)
  t433 = extract<47:40>(v2054)
  t434 = extract<39:32>(v2054)
  t435 = extract<31:24>(v2054)
  t436 = extract<23:16>(v2054)
  t437 = extract<15:8>(v2054)
  t438 = extract<63:56>(v2051)
  t439 = extract<55:48>(v2051)
  t440 = extract<47:40>(v2051)
  t441 = extract<39:32>(v2051)
  t442 = extract<31:24>(v2051)
  t443 = extract<23:16>(v2051)
  t444 = extract<15:8>(v2051)
  t445 = extract<63:56>(v2247)
  t446 = extract<55:48>(v2247)
  t447 = extract<47:40>(v2247)
  t448 = extract<39:32>(v2247)
  t449 = extract<31:24>(v2247)
  t450 = extract<23:16>(v2247)
  t451 = extract<15:8>(v2247)
  t452 = extract<63:56>(v2058)
  t453 = extract<55:48>(v2058)
  t454 = extract<47:40>(v2058)
  t455 = extract<39:32>(v2058)
  t456 = extract<31:24>(v2058)
  t457 = extract<23:16>(v2058)
  t458 = extract<15:8>(v2058)
  t459 = extract<63:56>(v2053)
  t460 = extract<55:48>(v2053)
  t461 = extract<47:40>(v2053)
  t462 = extract<39:32>(v2053)
  t463 = extract<31:24>(v2053)
  t464 = extract<23:16>(v2053)
  t465 = extract<15:8>(v2053)
  t466 = extract<63:56>(v2057)
  t467 = extract<55:48>(v2057)
  t468 = extract<47:40>(v2057)
  t469 = extract<39:32>(v2057)
  t470 = extract<31:24>(v2057)
  t471 = extract<23:16>(v2057)
  t472 = extract<15:8>(v2057)
  t473 = extract<31:0>(v2831)
  t474 = (v2869 & 0x3fffffff)
  t475 = extract<31:0>((0x238 + v2831))
  t476 = (v2880 & 0x3fffffff)
  t477 = extract<31:0>(v2895)
  t478 = (v2902 & 0x3fffffff)
  t479 = (v2883 - v2872)
  t480 = (v2921 + zext<?>(v2915))
  t481 = (v2924 & 0x3fffffff)
  t482 = (v2935 - v2905)
  t483 = extract<31:0>(v2961)
  t484 = (extract<7:0>(v2961) + zext<?>(v2970))
  t485 = zext<?>(v2987)
  t486 = extract<63:56>(v2893)
  t487 = extract<55:48>(v2893)
  t488 = extract<47:40>(v2893)
  t489 = extract<39:32>(v2893)
  t490 = extract<31:24>(v2893)
  t491 = extract<23:16>(v2893)
  t492 = extract<15:8>(v2893)
  t493 = extract<31:0>((0x220 + v2893))
  t494 = (v3042 & 0x3fffffff)
  t495 = (v3045 - v2872)
  t496 = (v3061 + zext<?>(v3055))
  t497 = (v3064 & 0x3fffffff)
  t498 = (v3089 - v2905)
  t499 = (extract<7:0>(v2961) + zext<?>(v3099))
  t500 = zext<?>(v3116)
  t501 = extract<63:56>(v3150)
  t502 = extract<55:48>(v3150)
  t503 = extract<47:40>(v3150)
  t504 = extract<39:32>(v3150)
  t505 = extract<31:24>(v3150)
  t506 = extract<23:16>(v3150)
  t507 = extract<15:8>(v3150)
  t508 = extract<31:0>((0xc8 + v2893))
  t509 = (v3178 & 0x3fffffff)
  t510 = (v3181 - v2872)
  t511 = (extract<31:0>(v2895) + zext<?>(v3191))
  t512 = (v3197 & 0x3fffffff)
  t513 = (v3222 - v2905)
  t514 = extract<63:56>(v3262)
  t515 = extract<55:48>(v3262)
  t516 = extract<47:40>(v3262)
  t517 = extract<39:32>(v3262)
  t518 = extract<31:24>(v3262)
  t519 = extract<23:16>(v3262)
  t520 = extract<15:8>(v3262)
  t521 = (extract<7:0>(v2961) + zext<?>(v3232))
  t522 = zext<?>(v3283)
  t523 = extract<63:56>(v3356)
  t524 = extract<55:48>(v3356)
  t525 = extract<47:40>(v3356)
  t526 = extract<39:32>(v3356)
  t527 = extract<31:24>(v3356)
  t528 = extract<23:16>(v3356)
  t529 = extract<15:8>(v3356)
  t530 = extract<63:56>(v3369)
  t531 = extract<55:48>(v3369)
  t532 = extract<47:40>(v3369)
  t533 = extract<39:32>(v3369)
  t534 = extract<31:24>(v3369)
  t535 = extract<23:16>(v3369)
  t536 = extract<15:8>(v3369)
  t537 = extract<63:56>(v3382)
  t538 = extract<55:48>(v3382)
  t539 = extract<47:40>(v3382)
  t540 = extract<39:32>(v3382)
  t541 = extract<31:24>(v3382)
  t542 = extract<23:16>(v3382)
  t543 = extract<15:8>(v3382)
  t544 = extract<31:0>(v3472)
  t545 = (v3474 & 0x7fff)
  t546 = (v3477 << 0x3)
  t547 = (v3495 & 0x7ff8000)
  t548 = extract<31:0>((v3486 + (v3499 * 0x8)))
  t549 = (v3506 & 0x3fffffff)
  t550 = (0x7fff & extract<31:0>(v3545))
  t551 = (v3552 << 0x3)
  t552 = (0x7ff8000 & extract<31:0>(v3545))
  t553 = extract<63:56>(v3395)
  t554 = extract<55:48>(v3395)
  t555 = extract<47:40>(v3395)
  t556 = extract<39:32>(v3395)
  t557 = extract<31:24>(v3395)
  t558 = extract<23:16>(v3395)
  t559 = extract<15:8>(v3395)
  t560 = (v3576 >> 0x1b)
  t561 = (v3590 & 0x7)
  t562 = (v3485 - v3506)
  t563 = (v3506 - v3513)
  t564 = extract<31:0>((v3561 + (v3569 * 0x8)))
  t565 = extract<31:0>((v3641 + v3599))
  t566 = (v3643 + extract<31:0>(v3621))
  t567 = (v3646 + extract<31:0>(v3638))
  t568 = (v3663 & 0x3fffffff)
  t569 = extract<31:0>(v3638)
  t570 = (v3705 & 0x3fffffff)
  t571 = (v3598 + v3640)
  t572 = (v3723 + extract<31:0>(v3621))
  t573 = (v3732 & 0x3fffffff)
  t574 = (v3750 - v3690)
  t575 = (extract<31:0>(v3545) >> 0x1b)
  t576 = (v3784 & 0x7)
  t577 = (v3560 - v3640)
  t578 = extract<31:0>((v3793 + (v3777 * 0x8)))
  t579 = (extract<31:0>(v3815) + v3817)
  t580 = (v3640 - v3750)
  t581 = (extract<31:0>(v3844) + v3820)
  t582 = (extract<7:0>(v3846) + ((((~(v3762) & ~(v3766)) == 1) ? 0x1 : 0x0) | ((((~(v3632) & ~(v3636)) == 1) ? 0x1 : 0x0) & ((v3719 == 1) ? 0x1 : 0x0))))
  t583 = zext<?>(v3880)
  t584 = extract<63:56>(v4170)
  t585 = extract<55:48>(v4170)
  t586 = extract<47:40>(v4170)
  t587 = extract<39:32>(v4170)
  t588 = extract<31:24>(v4170)
  t589 = extract<23:16>(v4170)
  t590 = extract<15:8>(v4170)
  t591 = extract<63:56>(v4473)
  t592 = extract<55:48>(v4473)
  t593 = extract<47:40>(v4473)
  t594 = extract<39:32>(v4473)
  t595 = extract<31:24>(v4473)
  t596 = extract<23:16>(v4473)
  t597 = extract<15:8>(v4473)
  t598 = extract<63:56>(v4742)
  t599 = extract<55:48>(v4742)
  t600 = extract<47:40>(v4742)
  t601 = extract<39:32>(v4742)
  t602 = extract<31:24>(v4742)
  t603 = extract<23:16>(v4742)
  t604 = extract<15:8>(v4742)
  t605 = extract<63:56>(v7113)
  t606 = extract<55:48>(v7113)
  t607 = extract<47:40>(v7113)
  t608 = extract<39:32>(v7113)
  t609 = extract<31:24>(v7113)
  t610 = extract<23:16>(v7113)
  t611 = extract<15:8>(v7113)
  t612 = extract<63:56>(v7344)
  t613 = extract<55:48>(v7344)
  t614 = extract<47:40>(v7344)
  t615 = extract<39:32>(v7344)
  t616 = extract<31:24>(v7344)
  t617 = extract<23:16>(v7344)
  t618 = extract<15:8>(v7344)
  t619 = extract<63:56>(v7418)
  t620 = extract<55:48>(v7418)
  t621 = extract<47:40>(v7418)
  t622 = extract<39:32>(v7418)
  t623 = extract<31:24>(v7418)
  t624 = extract<23:16>(v7418)
  t625 = extract<15:8>(v7418)
  t626 = extract<63:56>(v7525)
  t627 = extract<55:48>(v7525)
  t628 = extract<47:40>(v7525)
  t629 = extract<39:32>(v7525)
  t630 = extract<31:24>(v7525)
  t631 = extract<23:16>(v7525)
  t632 = extract<15:8>(v7525)
  t633 = extract<63:56>(v7590)
  t634 = extract<55:48>(v7590)
  t635 = extract<47:40>(v7590)
  t636 = extract<39:32>(v7590)
  t637 = extract<31:24>(v7590)
  t638 = extract<23:16>(v7590)
  t639 = extract<15:8>(v7590)
  t640 = extract<63:56>(v7625)
  t641 = extract<55:48>(v7625)
  t642 = extract<47:40>(v7625)
  t643 = extract<39:32>(v7625)
  t644 = extract<31:24>(v7625)
  t645 = extract<23:16>(v7625)
  t646 = extract<15:8>(v7625)
  t647 = extract<31:0>(v7705)
  t648 = extract<31:0>(v7963)
  t649 = extract<31:0>(v7988)
  t650 = extract<7:0>(v8040)
  t651 = extract<31:24>(v7947)
  t652 = extract<23:16>(v7947)
  t653 = extract<15:8>(v7947)
  t654 = extract<7:0>(v7947)
  t655 = extract<31:0>(v7947)
  t656 = extract<15:8>(v8058)
  t657 = extract<7:0>(v8058)
  t658 = extract<15:0>(v8058)
  t659 = (v9095 & 0x7)
  t660 = extract<63:56>(v9017)
  t661 = extract<55:48>(v9017)
  t662 = extract<47:40>(v9017)
  t663 = extract<39:32>(v9017)
  t664 = extract<31:24>(v9017)
  t665 = extract<23:16>(v9017)
  t666 = extract<15:8>(v9017)
  t667 = extract<63:56>(v9164)
  t668 = extract<55:48>(v9164)
  t669 = extract<47:40>(v9164)
  t670 = extract<39:32>(v9164)
  t671 = extract<31:24>(v9164)
  t672 = extract<23:16>(v9164)
  t673 = extract<15:8>(v9164)
  t674 = extract<63:56>(v9231)
  t675 = extract<55:48>(v9231)
  t676 = extract<47:40>(v9231)
  t677 = extract<39:32>(v9231)
  t678 = extract<31:24>(v9231)
  t679 = extract<23:16>(v9231)
  t680 = extract<15:8>(v9231)
  t681 = extract<63:56>(v9051)
  t682 = extract<55:48>(v9051)
  t683 = extract<47:40>(v9051)
  t684 = extract<39:32>(v9051)
  t685 = extract<31:24>(v9051)
  t686 = extract<23:16>(v9051)
  t687 = extract<15:8>(v9051)
  t688 = extract<63:56>(v9097)
  t689 = extract<55:48>(v9097)
  t690 = extract<47:40>(v9097)
  t691 = extract<39:32>(v9097)
  t692 = extract<31:24>(v9097)
  t693 = extract<23:16>(v9097)
  t694 = extract<15:8>(v9097)
  t695 = extract<63:56>(v9039)
  t696 = extract<55:48>(v9039)
  t697 = extract<47:40>(v9039)
  t698 = extract<39:32>(v9039)
  t699 = extract<31:24>(v9039)
  t700 = extract<23:16>(v9039)
  t701 = extract<15:8>(v9039)
  t702 = extract<63:56>(v9043)
  t703 = extract<55:48>(v9043)
  t704 = extract<47:40>(v9043)
  t705 = extract<39:32>(v9043)
  t706 = extract<31:24>(v9043)
  t707 = extract<23:16>(v9043)
  t708 = extract<15:8>(v9043)
  t709 = extract<63:56>(v9358)
  t710 = extract<55:48>(v9358)
  t711 = extract<47:40>(v9358)
  t712 = extract<39:32>(v9358)
  t713 = extract<31:24>(v9358)
  t714 = extract<23:16>(v9358)
  t715 = extract<15:8>(v9358)
  t716 = extract<63:56>(v9355)
  t717 = extract<55:48>(v9355)
  t718 = extract<47:40>(v9355)
  t719 = extract<39:32>(v9355)
  t720 = extract<31:24>(v9355)
  t721 = extract<23:16>(v9355)
  t722 = extract<15:8>(v9355)
  t723 = extract<63:56>(v9059)
  t724 = extract<55:48>(v9059)
  t725 = extract<47:40>(v9059)
  t726 = extract<39:32>(v9059)
  t727 = extract<31:24>(v9059)
  t728 = extract<23:16>(v9059)
  t729 = extract<15:8>(v9059)
  t730 = extract<63:56>(v9063)
  t731 = extract<55:48>(v9063)
  t732 = extract<47:40>(v9063)
  t733 = extract<39:32>(v9063)
  t734 = extract<31:24>(v9063)
  t735 = extract<23:16>(v9063)
  t736 = extract<15:8>(v9063)
  t737 = extract<63:56>(v9519)
  t738 = extract<55:48>(v9519)
  t739 = extract<47:40>(v9519)
  t740 = extract<39:32>(v9519)
  t741 = extract<31:24>(v9519)
  t742 = extract<23:16>(v9519)
  t743 = extract<15:8>(v9519)
  t744 = extract<63:56>(v9073)
  t745 = extract<55:48>(v9073)
  t746 = extract<47:40>(v9073)
  t747 = extract<39:32>(v9073)
  t748 = extract<31:24>(v9073)
  t749 = extract<23:16>(v9073)
  t750 = extract<15:8>(v9073)
  t751 = extract<63:56>(v11163)
  t752 = extract<55:48>(v11163)
  t753 = extract<47:40>(v11163)
  t754 = extract<39:32>(v11163)
  t755 = extract<31:24>(v11163)
  t756 = extract<23:16>(v11163)
  t757 = extract<15:8>(v11163)
  t758 = extract<63:56>(v11250)
  t759 = extract<55:48>(v11250)
  t760 = extract<47:40>(v11250)
  t761 = extract<39:32>(v11250)
  t762 = extract<31:24>(v11250)
  t763 = extract<23:16>(v11250)
  t764 = extract<15:8>(v11250)
  t765 = (0x1 & ((v11168 == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v11272)
  t767 = (extract<31:0>(v11270) & v11273)
  t768 = extract<63:56>(v11277)
  t769 = extract<55:48>(v11277)
  t770 = extract<47:40>(v11277)
  t771 = extract<39:32>(v11277)
  t772 = extract<31:24>(v11276)
  t773 = extract<23:16>(v11276)
  t774 = extract<15:8>(v11276)
  t775 = extract<63:56>(v11429)
  t776 = extract<55:48>(v11429)
  t777 = extract<47:40>(v11429)
  t778 = extract<39:32>(v11429)
  t779 = extract<31:24>(v11429)
  t780 = extract<23:16>(v11429)
  t781 = extract<15:8>(v11429)
  t782 = extract<63:56>(v11604)
  t783 = extract<55:48>(v11604)
  t784 = extract<47:40>(v11604)
  t785 = extract<39:32>(v11604)
  t786 = extract<31:24>(v11604)
  t787 = extract<23:16>(v11604)
  t788 = extract<15:8>(v11604)
  t789 = extract<63:56>(v11702)
  t790 = extract<55:48>(v11702)
  t791 = extract<47:40>(v11702)
  t792 = extract<39:32>(v11702)
  t793 = extract<31:24>(v11702)
  t794 = extract<23:16>(v11702)
  t795 = extract<15:8>(v11702)
  t796 = extract<31:0>(v11720)
  t797 = ((v11707 == 1) ? 0x1 : 0x0)
  t798 = extract<31:0>(v11622)
  t799 = extract<63:56>(v11823)
  t800 = extract<55:48>(v11823)
  t801 = extract<47:40>(v11823)
  t802 = extract<39:32>(v11823)
  t803 = extract<31:24>(v11823)
  t804 = extract<23:16>(v11823)
  t805 = extract<15:8>(v11823)
  t806 = ((v11828 == 1) ? 0x1 : 0x0)
  t807 = extract<31:0>(v11841)
  t808 = extract<63:56>(v11899)
  t809 = extract<55:48>(v11899)
  t810 = extract<47:40>(v11899)
  t811 = extract<39:32>(v11899)
  t812 = extract<31:24>(v11899)
  t813 = extract<23:16>(v11899)
  t814 = extract<15:8>(v11899)
  t815 = extract<63:56>(v12527)
  t816 = extract<55:48>(v12527)
  t817 = extract<47:40>(v12527)
  t818 = extract<39:32>(v12527)
  t819 = extract<31:24>(v12527)
  t820 = extract<23:16>(v12527)
  t821 = extract<15:8>(v12527)
  t822 = (((v12580 == 0) ? 0x1 : 0x0) & 0x56)
  t823 = zext<?>(v12744)
  t824 = extract<63:56>(v12759)
  t825 = extract<55:48>(v12759)
  t826 = extract<47:40>(v12759)
  t827 = extract<39:32>(v12759)
  t828 = extract<31:24>(v12759)
  t829 = extract<23:16>(v12759)
  t830 = extract<15:8>(v12759)
  t831 = extract<63:56>(v12784)
  t832 = extract<55:48>(v12784)
  t833 = extract<47:40>(v12784)
  t834 = extract<39:32>(v12784)
  t835 = extract<31:24>(v12784)
  t836 = extract<23:16>(v12784)
  t837 = extract<15:8>(v12784)
  t838 = extract<63:56>(v12815)
  t839 = extract<55:48>(v12815)
  t840 = extract<47:40>(v12815)
  t841 = extract<39:32>(v12815)
  t842 = extract<31:24>(v12815)
  t843 = extract<23:16>(v12815)
  t844 = extract<15:8>(v12815)
  t845 = (v12806 - v12791)
  t846 = ((0x361351a + extract<31:0>(v12815)) + zext<?>(v12842))
  t847 = extract<31:0>(v13153)
  t848 = extract<31:0>(v13236)
  t849 = extract<31:0>(v13284)
  t850 = extract<31:0>(v13295)
  t851 = extract<31:0>(v13310)
  t852 = extract<31:0>(v13380)
  t853 = (v13221 - v12784)
  t854 = extract<63:56>(v13436)
  t855 = extract<55:48>(v13436)
  t856 = extract<47:40>(v13436)
  t857 = extract<39:32>(v13436)
  t858 = extract<31:24>(v13436)
  t859 = extract<23:16>(v13436)
  t860 = extract<15:8>(v13436)
  t861 = extract<63:56>(v13449)
  t862 = extract<55:48>(v13449)
  t863 = extract<47:40>(v13449)
  t864 = extract<39:32>(v13449)
  t865 = extract<31:24>(v13449)
  t866 = extract<23:16>(v13449)
  t867 = extract<15:8>(v13449)
  t868 = extract<63:56>(v13018)
  t869 = extract<55:48>(v13018)
  t870 = extract<47:40>(v13018)
  t871 = extract<39:32>(v13018)
  t872 = extract<31:24>(v13018)
  t873 = extract<23:16>(v13018)
  t874 = extract<15:8>(v13018)
  t875 = extract<63:56>(v13042)
  t876 = extract<55:48>(v13042)
  t877 = extract<47:40>(v13042)
  t878 = extract<39:32>(v13042)
  t879 = extract<31:24>(v13042)
  t880 = extract<23:16>(v13042)
  t881 = extract<15:8>(v13042)
  t882 = extract<63:56>(v13094)
  t883 = extract<55:48>(v13094)
  t884 = extract<47:40>(v13094)
  t885 = extract<39:32>(v13094)
  t886 = extract<31:24>(v13094)
  t887 = extract<23:16>(v13094)
  t888 = extract<15:8>(v13094)
  t889 = ((0x35f2709 + extract<31:0>(v12815)) + zext<?>(v13428))
  t890 = (extract<31:0>(v13550) & extract<31:0>(v11841))
  t891 = extract<7:0>(v13697)
  t892 = extract<31:24>(v13683)
  t893 = extract<23:16>(v13683)
  t894 = extract<15:8>(v13683)
  t895 = extract<7:0>(v13683)
  t896 = extract<31:0>(v13683)
  t897 = extract<15:8>(v13715)
  t898 = extract<7:0>(v13715)
  t899 = extract<15:0>(v13715)
  t900 = extract<31:0>(v13787)
  t901 = extract<31:0>(v13798)
  t902 = extract<31:0>(v13976)
  t903 = extract<31:0>(v14225)
  t904 = (0x32 + extract<31:0>(v14251))
  t905 = extract<7:0>(v14316)
  t906 = extract<15:8>(v14327)
  t907 = extract<7:0>(v14327)
  t908 = extract<15:0>(v14327)
  t909 = extract<31:24>(v14307)
  t910 = extract<23:16>(v14307)
  t911 = extract<15:8>(v14307)
  t912 = extract<7:0>(v14307)
  t913 = extract<31:0>(v14307)
  t914 = extract<63:56>(v14600)
  t915 = extract<55:48>(v14600)
  t916 = extract<47:40>(v14600)
  t917 = extract<39:32>(v14600)
  t918 = extract<31:24>(v14600)
  t919 = extract<23:16>(v14600)
  t920 = extract<15:8>(v14600)
  t921 = extract<63:56>(v14604)
  t922 = extract<55:48>(v14604)
  t923 = extract<47:40>(v14604)
  t924 = extract<39:32>(v14604)
  t925 = extract<31:24>(v14604)
  t926 = extract<23:16>(v14604)
  t927 = extract<63:56>(v14624)
  t928 = extract<55:48>(v14624)
  t929 = extract<47:40>(v14624)
  t930 = extract<39:32>(v14624)
  t931 = extract<31:24>(v14624)
  t932 = extract<23:16>(v14624)
  t933 = extract<15:8>(v14624)
  t934 = extract<63:56>(v14620)
  t935 = extract<55:48>(v14620)
  t936 = extract<47:40>(v14620)
  t937 = extract<39:32>(v14620)
  t938 = extract<31:24>(v14620)
  t939 = extract<23:16>(v14620)
  t940 = extract<15:8>(v14620)
  t941 = extract<63:56>(v14578)
  t942 = extract<55:48>(v14578)
  t943 = extract<47:40>(v14578)
  t944 = extract<39:32>(v14578)
  t945 = extract<31:24>(v14578)
  t946 = extract<23:16>(v14578)
  t947 = extract<15:8>(v14578)
  t948 = extract<63:56>(v14634)
  t949 = extract<55:48>(v14634)
  t950 = extract<47:40>(v14634)
  t951 = extract<39:32>(v14634)
  t952 = extract<31:24>(v14634)
  t953 = extract<23:16>(v14634)
  t954 = extract<15:8>(v14634)
  t955 = extract<63:56>(v14612)
  t956 = extract<55:48>(v14612)
  t957 = extract<47:40>(v14612)
  t958 = extract<39:32>(v14612)
  t959 = extract<31:24>(v14612)
  t960 = extract<23:16>(v14612)
  t961 = extract<15:8>(v14612)
  t962 = extract<63:56>(v14760)
  t963 = extract<55:48>(v14760)
  t964 = extract<47:40>(v14760)
  t965 = extract<39:32>(v14760)
  t966 = extract<31:24>(v14760)
  t967 = extract<23:16>(v14760)
  t968 = extract<15:8>(v14760)
  t969 = -(v14849)
  t970 = extract<63:56>(v14884)
  t971 = extract<55:48>(v14884)
  t972 = extract<47:40>(v14884)
  t973 = extract<39:32>(v14884)
  t974 = extract<31:24>(v14884)
  t975 = extract<23:16>(v14884)
  t976 = extract<15:8>(v14884)
  t977 = extract<63:56>(v14770)
  t978 = extract<55:48>(v14770)
  t979 = extract<47:40>(v14770)
  t980 = extract<39:32>(v14770)
  t981 = extract<31:24>(v14770)
  t982 = extract<23:16>(v14770)
  t983 = extract<15:8>(v14770)
  t984 = extract<63:56>(v14878)
  t985 = extract<55:48>(v14878)
  t986 = extract<47:40>(v14878)
  t987 = extract<39:32>(v14878)
  t988 = extract<31:24>(v14878)
  t989 = extract<23:16>(v14878)
  t990 = extract<15:8>(v14878)
  t991 = extract<63:56>(v14785)
  t992 = extract<55:48>(v14785)
  t993 = extract<47:40>(v14785)
  t994 = extract<39:32>(v14785)
  t995 = extract<31:24>(v14785)
  t996 = extract<23:16>(v14785)
  t997 = extract<15:8>(v14785)
  t998 = extract<63:56>(v14899)
  t999 = extract<55:48>(v14899)
  t1000 = extract<47:40>(v14899)
  t1001 = extract<39:32>(v14899)
  t1002 = extract<31:24>(v14899)
  t1003 = extract<23:16>(v14899)
  t1004 = extract<15:8>(v14899)
  t1005 = extract<63:56>(v14896)
  t1006 = extract<55:48>(v14896)
  t1007 = extract<47:40>(v14896)
  t1008 = extract<39:32>(v14896)
  t1009 = extract<31:24>(v14896)
  t1010 = extract<23:16>(v14896)
  t1011 = extract<15:8>(v14896)
  t1012 = extract<63:56>(v15091)
  t1013 = extract<55:48>(v15091)
  t1014 = extract<47:40>(v15091)
  t1015 = extract<39:32>(v15091)
  t1016 = extract<31:24>(v15091)
  t1017 = extract<23:16>(v15091)
  t1018 = extract<15:8>(v15091)
  t1019 = extract<63:56>(v14887)
  t1020 = extract<55:48>(v14887)
  t1021 = extract<47:40>(v14887)
  t1022 = extract<39:32>(v14887)
  t1023 = extract<31:24>(v14887)
  t1024 = extract<23:16>(v14887)
  t1025 = extract<15:8>(v14887)
  t1026 = extract<63:56>(v14893)
  t1027 = extract<55:48>(v14893)
  t1028 = extract<47:40>(v14893)
  t1029 = extract<39:32>(v14893)
  t1030 = extract<31:24>(v14893)
  t1031 = extract<23:16>(v14893)
  t1032 = extract<15:8>(v14893)
  t1033 = extract<63:56>(v14881)
  t1034 = extract<55:48>(v14881)
  t1035 = extract<47:40>(v14881)
  t1036 = extract<39:32>(v14881)
  t1037 = extract<31:24>(v14881)
  t1038 = extract<23:16>(v14881)
  t1039 = extract<15:8>(v14881)
  t1040 = extract<63:56>(v15761)
  t1041 = extract<55:48>(v15761)
  t1042 = extract<47:40>(v15761)
  t1043 = extract<39:32>(v15761)
  t1044 = extract<31:24>(v15761)
  t1045 = extract<23:16>(v15761)
  t1046 = extract<15:8>(v15761)
  t1047 = extract<63:56>(v15843)
  t1048 = extract<55:48>(v15843)
  t1049 = extract<47:40>(v15843)
  t1050 = extract<39:32>(v15843)
  t1051 = extract<31:24>(v15843)
  t1052 = extract<23:16>(v15843)
  t1053 = extract<15:8>(v15843)
  t1054 = extract<63:56>(v15869)
  t1055 = extract<55:48>(v15869)
  t1056 = extract<47:40>(v15869)
  t1057 = extract<39:32>(v15869)
  t1058 = extract<31:24>(v15869)
  t1059 = extract<23:16>(v15869)
  t1060 = extract<15:8>(v15869)
  t1061 = extract<63:56>(v15897)
  t1062 = extract<55:48>(v15897)
  t1063 = extract<47:40>(v15897)
  t1064 = extract<39:32>(v15897)
  t1065 = extract<31:24>(v15897)
  t1066 = extract<23:16>(v15897)
  t1067 = extract<15:8>(v15897)
  t1068 = extract<63:56>(v18792)
  t1069 = extract<55:48>(v18792)
  t1070 = extract<47:40>(v18792)
  t1071 = extract<39:32>(v18792)
  t1072 = extract<31:24>(v18792)
  t1073 = extract<23:16>(v18792)
  t1074 = extract<15:8>(v18792)
  t1075 = extract<63:56>(v20261)
  t1076 = extract<55:48>(v20261)
  t1077 = extract<47:40>(v20261)
  t1078 = extract<39:32>(v20261)
  t1079 = extract<31:24>(v20261)
  t1080 = extract<23:16>(v20261)
  t1081 = extract<63:56>(v20281)
  t1082 = extract<55:48>(v20281)
  t1083 = extract<47:40>(v20281)
  t1084 = extract<39:32>(v20281)
  t1085 = extract<31:24>(v20281)
  t1086 = extract<23:16>(v20281)
  t1087 = extract<15:8>(v20281)
  t1088 = extract<63:56>(v20277)
  t1089 = extract<55:48>(v20277)
  t1090 = extract<47:40>(v20277)
  t1091 = extract<39:32>(v20277)
  t1092 = extract<31:24>(v20277)
  t1093 = extract<23:16>(v20277)
  t1094 = extract<15:8>(v20277)
  t1095 = extract<63:56>(v20235)
  t1096 = extract<55:48>(v20235)
  t1097 = extract<47:40>(v20235)
  t1098 = extract<39:32>(v20235)
  t1099 = extract<31:24>(v20235)
  t1100 = extract<23:16>(v20235)
  t1101 = extract<15:8>(v20235)
  t1102 = extract<63:56>(v20291)
  t1103 = extract<55:48>(v20291)
  t1104 = extract<47:40>(v20291)
  t1105 = extract<39:32>(v20291)
  t1106 = extract<31:24>(v20291)
  t1107 = extract<23:16>(v20291)
  t1108 = extract<15:8>(v20291)
  t1109 = extract<63:56>(v20269)
  t1110 = extract<55:48>(v20269)
  t1111 = extract<47:40>(v20269)
  t1112 = extract<39:32>(v20269)
  t1113 = extract<31:24>(v20269)
  t1114 = extract<23:16>(v20269)
  t1115 = extract<15:8>(v20269)
  t1116 = extract<63:56>(v20241)
  t1117 = extract<55:48>(v20241)
  t1118 = extract<47:40>(v20241)
  t1119 = extract<39:32>(v20241)
  t1120 = extract<31:24>(v20241)
  t1121 = extract<23:16>(v20241)
  t1122 = extract<15:8>(v20241)
  t1123 = extract<63:56>(v20549)
  t1124 = extract<55:48>(v20549)
  t1125 = extract<47:40>(v20549)
  t1126 = extract<39:32>(v20549)
  t1127 = extract<31:24>(v20549)
  t1128 = extract<23:16>(v20549)
  t1129 = extract<15:8>(v20549)
  t1130 = extract<63:56>(v20543)
  t1131 = extract<55:48>(v20543)
  t1132 = extract<47:40>(v20543)
  t1133 = extract<39:32>(v20543)
  t1134 = extract<31:24>(v20543)
  t1135 = extract<23:16>(v20543)
  t1136 = extract<15:8>(v20543)
  t1137 = extract<63:56>(v20561)
  t1138 = extract<55:48>(v20561)
  t1139 = extract<47:40>(v20561)
  t1140 = extract<39:32>(v20561)
  t1141 = extract<31:24>(v20561)
  t1142 = extract<23:16>(v20561)
  t1143 = extract<15:8>(v20561)
  t1144 = extract<63:56>(v20756)
  t1145 = extract<55:48>(v20756)
  t1146 = extract<47:40>(v20756)
  t1147 = extract<39:32>(v20756)
  t1148 = extract<31:24>(v20756)
  t1149 = extract<23:16>(v20756)
  t1150 = extract<15:8>(v20756)
  t1151 = extract<63:56>(v20552)
  t1152 = extract<55:48>(v20552)
  t1153 = extract<47:40>(v20552)
  t1154 = extract<39:32>(v20552)
  t1155 = extract<31:24>(v20552)
  t1156 = extract<23:16>(v20552)
  t1157 = extract<15:8>(v20552)
  t1158 = extract<63:56>(v20558)
  t1159 = extract<55:48>(v20558)
  t1160 = extract<47:40>(v20558)
  t1161 = extract<39:32>(v20558)
  t1162 = extract<31:24>(v20558)
  t1163 = extract<23:16>(v20558)
  t1164 = extract<15:8>(v20558)
  t1165 = extract<63:56>(v20546)
  t1166 = extract<55:48>(v20546)
  t1167 = extract<47:40>(v20546)
  t1168 = extract<39:32>(v20546)
  t1169 = extract<31:24>(v20546)
  t1170 = extract<23:16>(v20546)
  t1171 = extract<15:8>(v20546)
  t1172 = extract<63:56>(v21882)
  t1173 = extract<55:48>(v21882)
  t1174 = extract<47:40>(v21882)
  t1175 = extract<39:32>(v21882)
  t1176 = extract<31:24>(v21882)
  t1177 = extract<23:16>(v21882)
  t1178 = extract<15:8>(v21882)
  t1179 = extract<63:56>(v21949)
  t1180 = extract<55:48>(v21949)
  t1181 = extract<47:40>(v21949)
  t1182 = extract<39:32>(v21949)
  t1183 = extract<31:24>(v21949)
  t1184 = extract<23:16>(v21949)
  t1185 = extract<15:8>(v21949)
  t1186 = extract<63:56>(v22292)
  t1187 = extract<55:48>(v22292)
  t1188 = extract<47:40>(v22292)
  t1189 = extract<39:32>(v22292)
  t1190 = extract<31:24>(v22292)
  t1191 = extract<23:16>(v22292)
  t1192 = extract<15:8>(v22292)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18006f48f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815e55ba: mov rbp, rsp
    rbp = v2809;

    // 0x1815e55c4: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1815e55cc: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x1815e55ea: mov r10, rdx
    r10 = v2863;

    // 0x1815e55f3: mov ebx, ecx
    rbx = t1;

    // 0x1815e55f5: and ebx, r8d
    rbx = t2;

    // 0x1815e55f8: lea edx, [rcx + 0x238]
    rdx = t3;

    // 0x1815e55fe: and edx, r8d
    rdx = t4;

    // 0x1815e5601: mov rsi, rcx
    rsi = v2831;

    // 0x1815e5604: mov rax, rcx
    rax = v2831;

    // 0x1815e5607: shr rsi, 0x1e
    rsi = t5;

    // 0x1815e560b: mov edi, esi
    rdi = t6;

    // 0x1815e560d: and edi, r8d
    rdi = t7;

    // 0x1815e5612: mov ecx, esi
    rcx = t8;

    // 0x1815e5614: adc ecx, 0
    rcx = t9;

    // 0x1815e5617: mov r9d, ecx
    r9 = t9;

    // 0x1815e561a: and r9d, r8d
    r9 = t10;

    // 0x1815e5623: shl rcx, 0x1e
    rcx = t11;

    // 0x1815e5627: or rdx, rcx
    rdx = t12;

    // 0x1815e562a: mov r8, rax
    r8 = v2893;

    // 0x1815e562d: shr r8, 0x3c
    r8 = t13;

    // 0x1815e5634: mov ecx, r8d
    rcx = t14;

    // 0x1815e5637: adc cl, 0
    rcx = t15;

    // 0x1815e563a: movzx r9d, cl
    r9 = t16;

    // 0x1815e563e: shl r9, 0x3c
    r9 = t17;

    // 0x1815e564c: and rdx, r13
    rdx = t18;

    // 0x1815e5653: sub rdx, r11
    rdx = t19;

    // 0x1815e5656: add rdx, r9
    rdx = t20;

    // 0x1815e5659: mov rcx, r10
    rcx = v2865;

    // 0x1815e565c: imul rdx, r10
    rdx = v3017;

    // 0x1815e5667: lea r15d, [rax + 0x220]
    r15 = t21;

    // 0x1815e566e: and r15d, r14d
    r15 = t22;

    // 0x1815e5674: mov r9d, esi
    r9 = t23;

    // 0x1815e5677: adc r9d, 0
    r9 = t24;

    // 0x1815e567b: mov r10d, r9d
    r10 = t24;

    // 0x1815e567e: shl r9, 0x1e
    r9 = t25;

    // 0x1815e5682: or r15, r9
    r15 = t26;

    // 0x1815e5685: and r10d, r14d
    r10 = t27;

    // 0x1815e568b: mov r9d, r8d
    r9 = t28;

    // 0x1815e568e: adc r9b, 0
    r9 = t29;

    // 0x1815e5692: movzx r9d, r9b
    r9 = t30;

    // 0x1815e5696: shl r9, 0x3c
    r9 = t31;

    // 0x1815e569a: and r15, r13
    r15 = t32;

    // 0x1815e569d: sub r15, r11
    r15 = t33;

    // 0x1815e56a0: add r15, r9
    r15 = t34;

    // 0x1815e56a3: imul r15, rcx
    r15 = v3142;

    // 0x1815e56ab: mov r10, rcx
    r10 = v3025;

    // 0x1815e56b2: lea r9d, [rax + 0xc8]
    r9 = t35;

    // 0x1815e56b9: and r9d, r14d
    r9 = t36;

    // 0x1815e56bf: adc esi, 0
    rsi = t37;

    // 0x1815e56c2: mov ebx, esi
    rbx = t37;

    // 0x1815e56c4: shl rsi, 0x1e
    rsi = t38;

    // 0x1815e56c8: or r9, rsi
    r9 = t39;

    // 0x1815e56cb: and ebx, r14d
    rbx = t40;

    // 0x1815e56d7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1815e56e2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1815e56eb: adc r8b, 0
    r8 = t41;

    // 0x1815e56ef: movzx esi, r8b
    rsi = t42;

    // 0x1815e56f3: shl rsi, 0x3c
    rsi = t43;

    // 0x1815e56f7: and r9, r13
    r9 = t44;

    // 0x1815e56fa: sub r9, r11
    r9 = t45;

    // 0x1815e56fd: add r9, rsi
    r9 = t46;

    // 0x1815e5700: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1815e5724: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1815e5730: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1815e573f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1815e574e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1815e5756: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1815e5765: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1815e5774: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x1815e5783: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x1815e5796: imul r9, r10
    r9 = v3309;

    // 0x1815e57ab: mov r12, rcx
    r12 = v3395;

    // 0x1815e57ae: mov ebx, r12d
    rbx = t47;

    // 0x1815e57b1: and ebx, edi
    rbx = t48;

    // 0x1815e57b3: shl ebx, 3
    rbx = t49;

    // 0x1815e57bc: mov r8d, r12d
    r8 = t50;

    // 0x1815e57bf: and r8d, r10d
    r8 = t51;

    // 0x1815e57c2: lea eax, [rbx + r8*8]
    rax = t52;

    // 0x1815e57c6: lea edx, [rax + r9]
    rdx = t52;

    // 0x1815e57cf: and edx, esi
    rdx = t53;

    // 0x1815e57d1: mov r11, r9
    r11 = v3468;

    // 0x1815e57d4: mov rsi, r9
    rsi = v3468;

    // 0x1815e57e2: mov r8, rcx
    r8 = v3395;

    // 0x1815e57e5: shr r8, 0x1e
    r8 = t54;

    // 0x1815e57e9: and edi, r8d
    rdi = t55;

    // 0x1815e57ec: shl edi, 3
    rdi = t56;

    // 0x1815e57ef: and r10d, r8d
    r10 = t57;

    // 0x1815e57f2: mov r9d, r12d
    r9 = t58;

    // 0x1815e57fc: shr r9d, 0x1b
    r9 = t59;

    // 0x1815e5800: and r9d, 7
    r9 = t60;

    // 0x1815e5809: seta r13b
    r13 = t61;

    // 0x1815e5812: seta r15b
    r15 = t62;

    // 0x1815e5816: lea r10d, [rdi + r10*8]
    r10 = t63;

    // 0x1815e581a: lea eax, [r10 + r9]
    rax = t64;

    // 0x1815e581e: add eax, r13d
    rax = t65;

    // 0x1815e5821: add eax, r11d
    rax = t65;

    // 0x1815e5824: add eax, r15d
    rax = t66;

    // 0x1815e5827: mov ecx, eax
    rcx = t66;

    // 0x1815e5829: shl rax, 0x1e
    rax = t67;

    // 0x1815e582d: or rdx, rax
    rdx = t68;

    // 0x1815e5835: and ecx, eax
    rcx = t69;

    // 0x1815e583b: add r11d, r15d
    r11 = t70;

    // 0x1815e5845: sete al
    rax = t71;

    // 0x1815e5848: add r9d, r10d
    r9 = t72;

    // 0x1815e584b: add r9d, r13d
    r9 = t73;

    // 0x1815e584e: and r15b, al
    r15 = t74;

    // 0x1815e5856: and r9d, eax
    r9 = t75;

    // 0x1815e5862: seta r11b
    r11 = t76;

    // 0x1815e5866: or r11b, r15b
    r11 = t77;

    // 0x1815e5869: shr r12, 0x3c
    r12 = t78;

    // 0x1815e586d: shr r8d, 0x1b
    r8 = t79;

    // 0x1815e5871: and r8d, 7
    r8 = t80;

    // 0x1815e587a: seta cl
    rcx = t81;

    // 0x1815e587d: lea eax, [r8 + r12*8]
    rax = t82;

    // 0x1815e5881: add ecx, eax
    rcx = t83;

    // 0x1815e5888: seta al
    rax = t84;

    // 0x1815e588b: add eax, ecx
    rax = t85;

    // 0x1815e588d: add al, sil
    rax = t86;

    // 0x1815e589a: and rdx, rcx
    rdx = t87;

    // 0x1815e589d: add al, r11b
    rax = t88;

    // 0x1815e58a0: movzx eax, al
    rax = t89;

    // 0x1815e58a3: shl rax, 0x3c
    rax = t90;

    // 0x1815e58b1: mov r9, r14
    r9 = v3449;

    // 0x1815e58b4: xor r9, rdi
    r9 = v3891;

    // 0x1815e58bb: mov rcx, r9
    rcx = v3902;

    // 0x1815e58c2: mov r8, r9
    r8 = v3902;

    // 0x1815e58d0: sub rdx, r11
    rdx = t91;

    // 0x1815e58d3: add rdx, rax
    rdx = t92;

    // 0x1815e58e7: mov r9, r14
    r9 = v3449;

    // 0x1815e58ea: xor r9, rax
    r9 = v3960;

    // 0x1815e58f1: mov rcx, r9
    rcx = v3971;

    // 0x1815e58f8: mov rdi, r9
    rdi = v3971;

    // 0x1815e5916: mov r9, r14
    r9 = v3449;

    // 0x1815e5919: xor r9, rax
    r9 = v4018;

    // 0x1815e5920: mov rcx, r9
    rcx = v4029;

    // 0x1815e5927: mov r10, r9
    r10 = v4029;

    // 0x1815e5962: mov r9, r14
    r9 = v3449;

    // 0x1815e5965: xor r9, rax
    r9 = v4101;

    // 0x1815e596c: mov rcx, r9
    rcx = v4112;

    // 0x1815e5973: mov r10, r9
    r10 = v4112;

    // 0x1815e5994: mov r15, qword ptr [rbp - 0x10]
    r15 = v3025;

    // 0x1815e5998: imul rdx, r15
    rdx = v3941;

    // 0x1815e59a0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3262;

    // 0x1815e59a4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3455;

    // 0x1815e59a8: sub rdx, rsi
    rdx = v4185;

    // 0x1815e59b1: mov rdi, r14
    rdi = v3449;

    // 0x1815e59b8: mov r8, r14
    r8 = v3449;

    // 0x1815e5a2a: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x1815e5a47: imul rdx, rax
    rdx = v4189;

    // 0x1815e5a4b: add rdx, rsi
    rdx = v4469;

    // 0x1815e5a4e: mov r10, rdx
    r10 = v4473;

    // 0x1815e5a62: mov r9, qword ptr [rbp - 0x90]
    r9 = v3410;

    // 0x1815e5a69: mov rsi, r9
    rsi = v4496;

    // 0x1815e5a73: mov rcx, rsi
    rcx = v4507;

    // 0x1815e5a7a: mov rax, rsi
    rax = v4507;

    // 0x1815e5a8e: mov r8, r9
    r8 = v4496;

    // 0x1815e5a91: mov rbx, r9
    rbx = v4496;

    // 0x1815e5a9b: mov rcx, r8
    rcx = v4549;

    // 0x1815e5aa2: mov r9, r8
    r9 = v4549;

    // 0x1815e5ac4: mov rdi, rbx
    rdi = v4540;

    // 0x1815e5ace: mov rcx, rdi
    rcx = v4611;

    // 0x1815e5ad5: mov rdx, rdi
    rdx = v4611;

    // 0x1815e5af3: mov rdi, rbx
    rdi = v4540;

    // 0x1815e5afd: mov rcx, rdi
    rcx = v4669;

    // 0x1815e5b04: mov r8, rdi
    r8 = v4669;

    // 0x1815e5b32: sub r10, r11
    r10 = t93;

    // 0x1815e5b35: imul r10, r15
    r10 = v4734;

    // 0x1815e5b6a: mov r8, rbx
    r8 = v4540;

    // 0x1815e5b74: mov rcx, r8
    rcx = v4812;

    // 0x1815e5b7b: mov r9, r8
    r9 = v4812;

    // 0x1815e5ba6: mov r11, rax
    r11 = v4873;

    // 0x1815e5bba: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3436;

    // 0x1815e5bc1: mov rax, r10
    rax = v4895;

    // 0x1815e5bcb: mov rcx, rax
    rcx = v4906;

    // 0x1815e5bd2: mov rsi, rax
    rsi = v4906;

    // 0x1815e5be9: mov r9, r10
    r9 = v4895;

    // 0x1815e5bf3: mov rcx, r9
    rcx = v4953;

    // 0x1815e5bfa: mov rax, r9
    rax = v4953;

    // 0x1815e5c35: mov rdi, r10
    rdi = v4895;

    // 0x1815e5c3f: mov rcx, rdi
    rcx = v5035;

    // 0x1815e5c46: mov r8, rdi
    r8 = v5035;

    // 0x1815e5c6d: mov r9, rsi
    r9 = v5099;

    // 0x1815e5c7e: mov rdi, r10
    rdi = v4895;

    // 0x1815e5c88: mov rcx, rdi
    rcx = v5125;

    // 0x1815e5c8f: mov r8, rdi
    r8 = v5125;

    // 0x1815e5ccc: mov rdi, r10
    rdi = v4895;

    // 0x1815e5cd6: mov rcx, rdi
    rcx = v5220;

    // 0x1815e5cdd: mov r8, rdi
    r8 = v5220;

    // 0x1815e5cf8: mov rax, r8
    rax = v5260;

    // 0x1815e5cfb: sub rax, rdx
    rax = v5278;

    // 0x1815e5d45: mov rdi, r13
    rdi = v4420;

    // 0x1815e5d4f: add r11, rdx
    r11 = v4997;

    // 0x1815e5d52: mov rax, qword ptr [rbp - 0xc8]
    rax = v3423;

    // 0x1815e5d68: mov r8, r10
    r8 = v5385;

    // 0x1815e5d72: mov rcx, r8
    rcx = v5403;

    // 0x1815e5d79: mov rdx, r8
    rdx = v5403;

    // 0x1815e5d8d: mov rbx, r10
    rbx = v5385;

    // 0x1815e5d97: mov rcx, rbx
    rcx = v5443;

    // 0x1815e5d9e: mov rax, rbx
    rax = v5443;

    // 0x1815e5dc9: sub rsi, r11
    rsi = v5514;

    // 0x1815e5dcc: imul rsi, rcx
    rsi = v5516;

    // 0x1815e5dd0: mov r12, rsi
    r12 = v5524;

    // 0x1815e5df3: mov rdi, rsi
    rdi = v5574;

    // 0x1815e5e07: mov rsi, r10
    rsi = v5385;

    // 0x1815e5e11: mov rcx, rsi
    rcx = v5600;

    // 0x1815e5e18: mov r8, rsi
    r8 = v5600;

    // 0x1815e5e57: mov rsi, r10
    rsi = v5385;

    // 0x1815e5e61: mov rcx, rsi
    rcx = v5706;

    // 0x1815e5e68: mov r8, rsi
    r8 = v5706;

    // 0x1815e5eb9: mov r8, r10
    r8 = v5385;

    // 0x1815e5ec3: mov rcx, r8
    rcx = v5837;

    // 0x1815e5eca: mov rdi, r8
    rdi = v5837;

    // 0x1815e5ee5: mov rax, rdi
    rax = v5877;

    // 0x1815e5ee8: sub rax, r11
    rax = v5895;

    // 0x1815e5efb: mov r13, rcx
    r13 = v5915;

    // 0x1815e5f08: mov rax, r10
    rax = v5385;

    // 0x1815e5f12: mov rcx, rax
    rcx = v5936;

    // 0x1815e5f19: mov rsi, rax
    rsi = v5936;

    // 0x1815e5f30: mov r14, r10
    r14 = v5385;

    // 0x1815e5f3a: mov rcx, r14
    rcx = v5983;

    // 0x1815e5f41: mov rax, r14
    rax = v5983;

    // 0x1815e5f48: shr rax, cl
    rax = v5998;

    // 0x1815e5f7b: mov rdi, rdx
    rdi = v6082;

    // 0x1815e5f8f: mov rsi, r10
    rsi = v5385;

    // 0x1815e5f99: mov rcx, rsi
    rcx = v6108;

    // 0x1815e5fa0: mov r8, rsi
    r8 = v6108;

    // 0x1815e5fd5: mov rsi, r10
    rsi = v5385;

    // 0x1815e5fdf: mov rcx, rsi
    rcx = v6194;

    // 0x1815e5fe6: mov r8, rsi
    r8 = v6194;

    // 0x1815e602d: mov rcx, r10
    rcx = v6298;

    // 0x1815e6034: mov rdi, r10
    rdi = v6298;

    // 0x1815e604f: mov rax, rdi
    rax = v6338;

    // 0x1815e6052: sub rax, r11
    rax = v6356;

    // 0x1815e6066: sub rax, r13
    rax = v6377;

    // 0x1815e6086: lea rax, [r12 + r13]
    rax = v5528;

    // 0x1815e6091: add rax, r11
    rax = v6438;

    // 0x1815e6094: add rax, r15
    rax = v6451;

    // 0x1815e60ae: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3468;

    // 0x1815e60b5: mov rsi, rdx
    rsi = v6479;

    // 0x1815e60b8: xor rsi, rax
    rsi = v6477;

    // 0x1815e60bf: mov rcx, rsi
    rcx = v6490;

    // 0x1815e60c6: mov rdi, rsi
    rdi = v6490;

    // 0x1815e60dd: mov r10, rdx
    r10 = v6479;

    // 0x1815e60e0: xor r10, rsi
    r10 = v6526;

    // 0x1815e60e7: mov rcx, r10
    rcx = v6537;

    // 0x1815e60ee: mov r14, r10
    r14 = v6537;

    // 0x1815e6103: mov rax, qword ptr [rbp - 0x28]
    rax = v2833;

    // 0x1815e6109: mov r9, qword ptr [rbp - 0x10]
    r9 = v3025;

    // 0x1815e611a: imul r12, rax
    r12 = v6469;

    // 0x1815e613f: mov rsi, rdx
    rsi = v6479;

    // 0x1815e6142: xor rsi, rax
    rsi = v6637;

    // 0x1815e6149: mov rcx, rsi
    rcx = v6648;

    // 0x1815e6150: mov r14, rsi
    r14 = v6648;

    // 0x1815e6181: mov rsi, rdx
    rsi = v6479;

    // 0x1815e6184: xor rsi, r10
    rsi = v6711;

    // 0x1815e618b: mov rcx, rsi
    rcx = v6722;

    // 0x1815e6192: mov r14, rsi
    r14 = v6722;

    // 0x1815e61a0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4170;

    // 0x1815e61a8: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4742;

    // 0x1815e61ba: mov r10, r13
    r10 = v6635;

    // 0x1815e61e5: xor rdx, r8
    rdx = v6825;

    // 0x1815e61ec: mov rcx, rdx
    rcx = v6834;

    // 0x1815e61f3: mov rax, rdx
    rax = v6834;

    // 0x1815e61fd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3150;

    // 0x1815e6213: sub rax, r11
    rax = v6880;

    // 0x1815e621d: sub rax, qword ptr [rbp - 0xe0]
    rax = v6895;

    // 0x1815e6224: sub rax, r15
    rax = v6903;

    // 0x1815e6237: add r11, qword ptr [rbp - 0xb0]
    r11 = v3249;

    // 0x1815e6245: add r11, r15
    r11 = v6945;

    // 0x1815e6261: mov rdi, rdx
    rdi = v6981;

    // 0x1815e6268: add rax, rcx
    rax = v6971;

    // 0x1815e626b: mov r9, rax
    r9 = v7005;

    // 0x1815e6272: or rdi, qword ptr [rbp - 0x98]
    rdi = v6594;

    // 0x1815e6279: mov r8, rdi
    r8 = v7026;

    // 0x1815e627c: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5339;

    // 0x1815e6283: or r8, r12
    r8 = v7033;

    // 0x1815e6286: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5802;

    // 0x1815e628d: mov rax, r13
    rax = v7044;

    // 0x1815e6290: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5671;

    // 0x1815e6297: mov r11, qword ptr [rbp - 0x78]
    r11 = v5561;

    // 0x1815e629e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6416;

    // 0x1815e62a5: or rax, rdx
    rax = v7059;

    // 0x1815e62b5: imul rcx, rax
    rcx = v7082;

    // 0x1815e62c6: mov r15, qword ptr [rbp - 0x110]
    r15 = v2673;

    // 0x1815e62d0: mov r9, qword ptr [rbp - 0x18]
    r9 = v3262;

    // 0x1815e62d4: imul rax, r9
    rax = v7111;

    // 0x1815e62e0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3025;

    // 0x1815e62ea: or rcx, r12
    rcx = v7144;

    // 0x1815e62ed: or rcx, r13
    rcx = v7151;

    // 0x1815e62f0: mov rax, r11
    rax = v7057;

    // 0x1815e62fd: mov rsi, r10
    rsi = v6781;

    // 0x1815e6302: or rax, rdx
    rax = v7174;

    // 0x1815e6305: mov rbx, rdx
    rbx = v7066;

    // 0x1815e6308: or rax, rsi
    rax = v7192;

    // 0x1815e6315: imul rsi, rax
    rsi = v7208;

    // 0x1815e6323: mul rcx
    rax = v7214;

    // 0x1815e6326: mov rcx, rax
    rcx = v7216;

    // 0x1815e6329: add rdx, rsi
    rdx = v7210;

    // 0x1815e6346: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3343;

    // 0x1815e6351: mov rax, rcx
    rax = v7233;

    // 0x1815e6357: mov r10, qword ptr [rbp - 0x158]
    r10 = v3330;

    // 0x1815e6362: add rdx, r10
    rdx = v7266;

    // 0x1815e6365: add rdx, rsi
    rdx = v7253;

    // 0x1815e6370: mov rax, r9
    rax = v7111;

    // 0x1815e6373: sub rax, r14
    rax = v7308;

    // 0x1815e6376: imul rax, qword ptr [rbp - 0x130]
    rax = v7310;

    // 0x1815e637e: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3356;

    // 0x1815e6385: sub r14, rcx
    r14 = t94;

    // 0x1815e6388: add rax, r14
    rax = t95;

    // 0x1815e638b: imul rax, rdi
    rax = v7332;

    // 0x1815e638f: add rax, rcx
    rax = t96;

    // 0x1815e6396: mov r9, qword ptr [rbp - 0x90]
    r9 = v3410;

    // 0x1815e639d: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3369;

    // 0x1815e63a4: sub rcx, r9
    rcx = t97;

    // 0x1815e63a7: mov rax, qword ptr [rbp - 0x40]
    rax = v5496;

    // 0x1815e63ab: or rax, qword ptr [rbp - 0xc0]
    rax = v7375;

    // 0x1815e63b2: or rax, qword ptr [rbp - 0xb8]
    rax = v7377;

    // 0x1815e63b9: mov r11, qword ptr [rbp - 0x80]
    r11 = v6036;

    // 0x1815e63bd: or rax, r11
    rax = v7384;

    // 0x1815e63c0: or rax, rbx
    rax = v7393;

    // 0x1815e63c6: imul rax, rcx
    rax = v7367;

    // 0x1815e63ca: add rax, r9
    rax = t98;

    // 0x1815e63d4: mov r14, r12
    r14 = v7035;

    // 0x1815e63d7: or r14, r13
    r14 = v7044;

    // 0x1815e63de: or r14, qword ptr [rbp - 0x78]
    r14 = v7446;

    // 0x1815e63f0: mov r10, qword ptr [rbp - 0x170]
    r10 = v3382;

    // 0x1815e63f7: imul rcx, r10
    rcx = t99;

    // 0x1815e63fb: or r14, rbx
    r14 = v7453;

    // 0x1815e63fe: imul r14, r10
    r14 = v7464;

    // 0x1815e6410: imul rsi, r14
    rsi = t100;

    // 0x1815e6414: add rsi, rcx
    rsi = t101;

    // 0x1815e6417: imul r10, rdx
    r10 = t102;

    // 0x1815e641b: add r10, qword ptr [rbp - 0xa0]
    r10 = v7497;

    // 0x1815e6422: imul r14, rax
    r14 = t103;

    // 0x1815e6426: add r14, r10
    r14 = t104;

    // 0x1815e6429: imul r14, rdi
    r14 = v7513;

    // 0x1815e642d: add r14, rsi
    r14 = t105;

    // 0x1815e643e: or rax, r11
    rax = v7391;

    // 0x1815e6441: or rax, rbx
    rax = v7199;

    // 0x1815e6444: or rax, r8
    rax = v7037;

    // 0x1815e644a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3395;

    // 0x1815e6451: sub rdx, rcx
    rdx = t106;

    // 0x1815e6454: imul rax, rdx
    rax = v7578;

    // 0x1815e6458: add rax, rcx
    rax = t107;

    // 0x1815e6462: mov rax, qword ptr [rbp - 0x180]
    rax = v3397;

    // 0x1815e6469: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4473;

    // 0x1815e6470: sub rcx, rax
    rcx = v7611;

    // 0x1815e6473: imul rcx, rdi
    rcx = v7613;

    // 0x1815e6477: add rcx, rax
    rcx = v7621;

    // 0x1815e6488: mov dl, 0xc2
    rdx = t108;

    // 0x1815e648a: sub dl, r9b
    rdx = t109;

    // 0x1815e648f: mov r14, qword ptr [rbp - 0x20]
    r14 = v5099;

    // 0x1815e64a7: add rdi, qword ptr [rbp - 0x188]
    rdi = t110;

    // 0x1815e64b8: mov r11, qword ptr [rbp - 0x28]
    r11 = v2833;

    // 0x1815e64bf: add rdi, rax
    rdi = t111;

    // 0x1815e64d5: mov rcx, r14
    rcx = v7665;

    // 0x1815e64de: mov rax, r9
    rax = v7363;

    // 0x1815e64f1: mov rsi, r8
    rsi = v7769;

    // 0x1815e64fb: add rsi, rax
    rsi = v7762;

    // 0x1815e64fe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5574;

    // 0x1815e6514: mov eax, edi
    rax = t112;

    // 0x1815e6516: shr rdi, 8
    rdi = t113;

    // 0x1815e651a: sub rdi, rsi
    rdi = t114;

    // 0x1815e651d: mov r12, qword ptr [rbp - 0x40]
    r12 = v5496;

    // 0x1815e6521: imul rdi, r12
    rdi = v7830;

    // 0x1815e6525: add rdi, rsi
    rdi = t115;

    // 0x1815e653b: mov r13, qword ptr [rbp - 0x100]
    r13 = v6082;

    // 0x1815e6549: mov r11, rdi
    r11 = v7844;

    // 0x1815e654c: neg r11
    r11 = t116;

    // 0x1815e6559: sub r10, rdi
    r10 = t117;

    // 0x1815e6560: sub r11, r10
    r11 = v7897;

    // 0x1815e6563: add r11, r8
    r11 = t118;

    // 0x1815e6566: add r10, rdi
    r10 = v7844;

    // 0x1815e656d: add r10, r11
    r10 = v7935;

    // 0x1815e6570: sub al, bl
    rax = t119;

    // 0x1815e6572: mul sil
    rax = t120;

    // 0x1815e6575: mov edi, eax
    rdi = t121;

    // 0x1815e6577: add dil, bl
    rdi = t122;

    // 0x1815e657a: mov al, 0x38
    rax = t123;

    // 0x1815e657c: sub al, dil
    rax = t124;

    // 0x1815e657f: mul dl
    rax = t125;

    // 0x1815e6581: mov ebx, eax
    rbx = t126;

    // 0x1815e6587: add bl, dil
    rbx = t127;

    // 0x1815e658a: mov al, 0xc2
    rax = t128;

    // 0x1815e658c: sub al, bl
    rax = t129;

    // 0x1815e658e: mul r9b
    rax = t125;

    // 0x1815e6591: add al, bl
    rax = t130;

    // 0x1815e6593: mov r11, r15
    r11 = v7098;

    // 0x1815e659d: mov rax, r10
    rax = v7947;

    // 0x1815e65a0: shr rax, 0x30
    rax = t131;

    // 0x1815e65b2: shr r10, 0x20
    r10 = t132;

    // 0x1815e65be: mov bl, 0x68
    rbx = t133;

    // 0x1815e65c0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3423;

    // 0x1815e65c7: sub bl, r10b
    rbx = t134;

    // 0x1815e65d5: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3249;

    // 0x1815e65dc: mov rax, qword ptr [rbp - 0xd0]
    rax = v3317;

    // 0x1815e6611: mov r8, rax
    r8 = v8147;

    // 0x1815e6617: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7734;

    // 0x1815e661f: add r8, r10
    r8 = v8140;

    // 0x1815e6629: imul rdi, r12
    rdi = v8180;

    // 0x1815e6630: mov r10, rdi
    r10 = v8192;

    // 0x1815e6647: sub r10, r8
    r10 = v8202;

    // 0x1815e664d: add r8, rdi
    r8 = v8192;

    // 0x1815e6654: add r8, r10
    r8 = v8240;

    // 0x1815e6674: mov r12, r11
    r12 = v8032;

    // 0x1815e667e: mov rax, r8
    rax = v8252;

    // 0x1815e66a1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3436;

    // 0x1815e66d7: mov rsi, r10
    rsi = v8356;

    // 0x1815e66de: mov rax, rdi
    rax = v8410;

    // 0x1815e66e8: add rax, rsi
    rax = v8420;

    // 0x1815e6710: mov r14, rcx
    r14 = v7813;

    // 0x1815e6713: mov r10, rsi
    r10 = v8459;

    // 0x1815e6719: add rax, r11
    rax = v8441;

    // 0x1815e671c: sub r10, r11
    r10 = v8485;

    // 0x1815e6723: add r10, rax
    r10 = v8493;

    // 0x1815e673c: mov rax, r10
    rax = v8513;

    // 0x1815e67ce: add rdi, r8
    rdi = v8721;

    // 0x1815e67d1: mov rax, rdi
    rax = v8747;

    // 0x1815e67ff: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4873;

    // 0x1815e6822: lea rdx, [rsi + rcx]
    rdx = v8801;

    // 0x1815e682e: sub rsi, rdx
    rsi = v8797;

    // 0x1815e683b: add rdi, rsi
    rdi = v8817;

    // 0x1815e683e: imul rdi, qword ptr [rbp - 0x40]
    rdi = v8819;

    // 0x1815e6858: sub rsi, r8
    rsi = v8831;

    // 0x1815e6866: sub rsi, rcx
    rsi = v8853;

    // 0x1815e6876: imul r9, qword ptr [rbp - 0x98]
    r9 = v8883;

    // 0x1815e6893: add rax, qword ptr [rbp - 0xd0]
    rax = v3317;

    // 0x1815e689a: add rax, rdx
    rax = v8917;

    // 0x1815e68a0: add rax, r8
    rax = v8933;

    // 0x1815e68a3: add rax, rcx
    rax = v8941;

    // 0x1815e68a9: add rax, r10
    rax = v8957;

    // 0x1815e68c4: pop rbp
    rbp = v2057;

    // 0x1803a2a62: mov rsp, r12
    rsp = v8316;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7113;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7344;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7418;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7525;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7590;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7625;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180292970: mov rax, rcx
    rax = v9031;

    // 0x180292973: neg rcx
    rcx = t135;

    // 0x1802929a1: mov rdx, qword ptr [rax]
    rdx = v6755;

    // 0x1802929a4: mov r9, r8
    r9 = v9113;

    // 0x1802929a7: add rax, 8
    rax = t136;

    // 0x1802929ab: add r9, rdx
    r9 = v9119;

    // 0x1802929b4: and rdx, r11
    rdx = v9139;

    // 0x1802929b9: mov rdx, qword ptr [rax - 8]
    rdx = v6755;

    // 0x180292a12: lea rax, [rax + rcx - 8]
    rax = t137;

    // 0x180390143: pop rax
    rax = v9164;

    // 0x18039025e: pop rbx
    rbx = v9051;

    // 0x18039025f: pop rax
    rax = v9231;

    // 0x1803901b4: pop rax
    rax = v9358;

    // 0x180aa37e8: mov rax, qword ptr [r12]
    rax = v9785;

    // 0x1815e6aae: mov rax, qword ptr [r12 + 0x198]
    rax = v9837;

    // 0x1815e6acb: mov rsi, rax
    rsi = v9950;

    // 0x1815e6ace: mov rdi, rax
    rdi = v9950;

    // 0x1815e6ad8: mov rcx, rsi
    rcx = v9965;

    // 0x1815e6adf: mov rax, rsi
    rax = v9965;

    // 0x1815e6ae9: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v9850;

    // 0x1815e6b02: mov rsi, rdi
    rsi = v9956;

    // 0x1815e6b05: mov r8, rdi
    r8 = v9956;

    // 0x1815e6b0f: mov rcx, rsi
    rcx = v10020;

    // 0x1815e6b16: mov rdi, rsi
    rdi = v10020;

    // 0x1815e6b2a: mov r10, rdi
    r10 = v10060;

    // 0x1815e6b49: mov rdi, r8
    rdi = v10011;

    // 0x1815e6b4c: mov r11, r8
    r11 = v10011;

    // 0x1815e6b56: mov rcx, rdi
    rcx = v10095;

    // 0x1815e6b5d: mov r8, rdi
    r8 = v10095;

    // 0x1815e6b8e: mov r10, rcx
    r10 = v10177;

    // 0x1815e6ba0: mov rdi, r11
    rdi = v10086;

    // 0x1815e6bb2: mov rcx, rdi
    rcx = v10214;

    // 0x1815e6bb9: mov r8, rdi
    r8 = v10214;

    // 0x1815e6be2: sete bl
    rbx = t138;

    // 0x1815e6bf3: mov rdi, r11
    rdi = v10086;

    // 0x1815e6bfd: mov rcx, rdi
    rcx = v10298;

    // 0x1815e6c04: mov r8, rdi
    r8 = v10298;

    // 0x1815e6c0b: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v9863;

    // 0x1815e6c1b: and bl, r10b
    rbx = t138;

    // 0x1815e6c49: mov rax, r11
    rax = v10320;

    // 0x1815e6c4c: mov r11, r9
    r11 = v9994;

    // 0x1815e6c66: mov rsi, rax
    rsi = v10418;

    // 0x1815e6c70: mov rcx, rsi
    rcx = v10436;

    // 0x1815e6c77: mov rdi, rsi
    rdi = v10436;

    // 0x1815e6c8e: mov r10, rax
    r10 = v10418;

    // 0x1815e6c98: mov rcx, r10
    rcx = v10483;

    // 0x1815e6c9f: mov rsi, r10
    rsi = v10483;

    // 0x1815e6cf5: mov r8, rax
    r8 = v10418;

    // 0x1815e6cff: mov rcx, r8
    rcx = v10603;

    // 0x1815e6d06: mov r9, r8
    r9 = v10603;

    // 0x1815e6d2d: mov r10, rdi
    r10 = v10667;

    // 0x1815e6d42: mov r8, rax
    r8 = v10418;

    // 0x1815e6d4c: mov rcx, r8
    rcx = v10693;

    // 0x1815e6d53: mov r9, r8
    r9 = v10693;

    // 0x1815e6d98: mov rcx, rax
    rcx = v10786;

    // 0x1815e6d9f: mov r8, rax
    r8 = v10786;

    // 0x1815e6dbb: mov rcx, r8
    rcx = v10826;

    // 0x1815e6dbe: sub rcx, rdx
    rcx = v10844;

    // 0x1815e6de2: mov rbp, qword ptr [r12 + 0x1b0]
    rbp = v9878;

    // 0x1815e6e10: mov r9, qword ptr [r12 + 0x120]
    r9 = v9059;

    // 0x1815e6e22: mov r11, r9
    r11 = v10934;

    // 0x1815e6e25: xor r11, rdi
    r11 = t139;

    // 0x1815e6e28: imul r11, rdi
    r11 = t140;

    // 0x1815e6e2c: mov rcx, r11
    rcx = v10947;

    // 0x1815e6e2f: shr rcx, 0x3c
    rcx = t141;

    // 0x1815e6e33: mov rsi, r11
    rsi = v10947;

    // 0x1815e6e36: shr rsi, 0x20
    rsi = t142;

    // 0x1815e6e3a: shr rsi, cl
    rsi = t143;

    // 0x1815e6e3d: add r8, rdx
    r8 = v10547;

    // 0x1815e6e40: xor rsi, r11
    rsi = t144;

    // 0x1815e6e43: imul rsi, rdi
    rsi = t145;

    // 0x1815e6e51: mov r11, r9
    r11 = v10934;

    // 0x1815e6e54: xor r11, rdi
    r11 = t146;

    // 0x1815e6e57: imul r11, rdi
    r11 = t147;

    // 0x1815e6e5b: mov rcx, r11
    rcx = v11006;

    // 0x1815e6e5e: shr rcx, 0x3c
    rcx = t148;

    // 0x1815e6e62: mov rdx, r11
    rdx = v11006;

    // 0x1815e6e65: shr rdx, 0x20
    rdx = t149;

    // 0x1815e6e69: shr rdx, cl
    rdx = t150;

    // 0x1815e6e6c: xor rdx, r11
    rdx = t151;

    // 0x1815e6e6f: imul rdx, rdi
    rdx = t152;

    // 0x1815e6e73: xor rsi, rdx
    rsi = t153;

    // 0x1815e6e80: xor r11, rsi
    r11 = t154;

    // 0x1815e6e8d: mov rdi, r9
    rdi = v10934;

    // 0x1815e6e90: xor rdi, rsi
    rdi = t155;

    // 0x1815e6e93: imul rdi, rsi
    rdi = t156;

    // 0x1815e6e97: mov rcx, rdi
    rcx = v11073;

    // 0x1815e6e9a: shr rcx, 0x3c
    rcx = t157;

    // 0x1815e6e9e: mov rbx, rdi
    rbx = v11073;

    // 0x1815e6ea1: shr rbx, 0x20
    rbx = t158;

    // 0x1815e6ea5: shr rbx, cl
    rbx = t159;

    // 0x1815e6ea8: xor rbx, rdi
    rbx = t160;

    // 0x1815e6eab: imul rbx, rsi
    rbx = t161;

    // 0x1815e6eaf: xor rbx, rdx
    rbx = t162;

    // 0x1815e6ebc: xor rcx, rbx
    rcx = t163;

    // 0x1815e6ed6: sub r15, r8
    r15 = v11149;

    // 0x1815e6ed9: imul r15, rax
    r15 = v11151;

    // 0x1815e6edd: or rcx, r11
    rcx = t164;

    // 0x1815e6ee5: sete bl
    rbx = t165;

    // 0x1815e6ef2: mov r14, r9
    r14 = v10934;

    // 0x1815e6ef5: xor r14, r11
    r14 = t166;

    // 0x1815e6ef8: imul r14, r11
    r14 = t167;

    // 0x1815e6efc: mov rcx, r14
    rcx = v11194;

    // 0x1815e6eff: shr rcx, 0x3c
    rcx = t168;

    // 0x1815e6f03: mov r13, r14
    r13 = v11194;

    // 0x1815e6f06: shr r13, 0x20
    r13 = t169;

    // 0x1815e6f0a: shr r13, cl
    r13 = t170;

    // 0x1815e6f0d: xor r13, r14
    r13 = t171;

    // 0x1815e6f10: imul r13, r11
    r13 = t172;

    // 0x1815e6f14: and r10b, bl
    r10 = t173;

    // 0x1815e6f17: xor r13, rdx
    r13 = t174;

    // 0x1815e6f24: xor rax, r13
    rax = t175;

    // 0x1815e6f31: sete al
    rax = t176;

    // 0x1815e6f34: movzx ecx, r10b
    rcx = t177;

    // 0x1815e6f38: and eax, ecx
    rax = t178;

    // 0x1815e6f4c: mov r11, r9
    r11 = v10934;

    // 0x1815e6f4f: xor r11, r10
    r11 = t179;

    // 0x1815e6f52: imul r11, r10
    r11 = t180;

    // 0x1815e6f56: mov rcx, r11
    rcx = v11306;

    // 0x1815e6f59: shr rcx, 0x3c
    rcx = t181;

    // 0x1815e6f5d: mov r14, r11
    r14 = v11306;

    // 0x1815e6f60: shr r14, 0x20
    r14 = t182;

    // 0x1815e6f64: shr r14, cl
    r14 = t183;

    // 0x1815e6f67: xor r14, r11
    r14 = t184;

    // 0x1815e6f6a: imul r14, r10
    r14 = t185;

    // 0x1815e6f6e: xor r14, rdx
    r14 = t186;

    // 0x1815e6f71: sub r14, r8
    r14 = v11346;

    // 0x1815e6f74: sub r14, r15
    r14 = t187;

    // 0x1815e6f81: add r13, r14
    r13 = t188;

    // 0x1815e6f84: imul r13, rax
    r13 = t189;

    // 0x1815e6faa: mov rsi, rbp
    rsi = v10899;

    // 0x1815e6fb6: lea rax, [r15 + r13]
    rax = t190;

    // 0x1815e6fc9: sub rbx, rax
    rbx = t191;

    // 0x1815e6fcc: sub rbx, r8
    rbx = v11444;

    // 0x1815e6fd9: mov r10, r9
    r10 = v10934;

    // 0x1815e6fdc: xor r10, r14
    r10 = t192;

    // 0x1815e6fdf: imul r10, r14
    r10 = t193;

    // 0x1815e6fe3: mov rcx, r10
    rcx = v11471;

    // 0x1815e6fe6: shr rcx, 0x3c
    rcx = t194;

    // 0x1815e6fea: mov r11, r10
    r11 = v11471;

    // 0x1815e6fed: shr r11, 0x20
    r11 = t195;

    // 0x1815e6ff1: shr r11, cl
    r11 = t196;

    // 0x1815e6ff4: xor r11, r10
    r11 = t197;

    // 0x1815e7001: mov r10, r9
    r10 = v10934;

    // 0x1815e7004: xor r10, rbp
    r10 = t198;

    // 0x1815e7007: imul r10, rbp
    r10 = t199;

    // 0x1815e700b: mov rcx, r10
    rcx = v11518;

    // 0x1815e700e: shr rcx, 0x3c
    rcx = t200;

    // 0x1815e7012: mov rax, r10
    rax = v11518;

    // 0x1815e7015: shr rax, 0x20
    rax = t201;

    // 0x1815e7019: shr rax, cl
    rax = t202;

    // 0x1815e701c: imul r11, r14
    r11 = t203;

    // 0x1815e7020: xor rax, r10
    rax = t204;

    // 0x1815e7023: imul rax, rbp
    rax = t205;

    // 0x1815e7038: xor r11, rax
    r11 = t206;

    // 0x1815e7047: xor rcx, r11
    rcx = t207;

    // 0x1815e7052: sete sil
    rsi = t208;

    // 0x1815e7068: mov r11, r9
    r11 = v10934;

    // 0x1815e706b: xor r11, r10
    r11 = t209;

    // 0x1815e706e: imul r11, r10
    r11 = t210;

    // 0x1815e7072: mov rcx, r11
    rcx = v11646;

    // 0x1815e7075: shr rcx, 0x3c
    rcx = t211;

    // 0x1815e7079: mov r14, r11
    r14 = v11646;

    // 0x1815e707c: shr r14, 0x20
    r14 = t212;

    // 0x1815e7080: shr r14, cl
    r14 = t213;

    // 0x1815e7083: xor r14, r11
    r14 = t214;

    // 0x1815e7086: imul r14, r10
    r14 = t215;

    // 0x1815e708a: xor r14, rax
    r14 = t216;

    // 0x1815e709a: xor rcx, r14
    rcx = t217;

    // 0x1815e70a5: sete r10b
    r10 = t218;

    // 0x1815e70a9: mov ebp, r10d
    rbp = t219;

    // 0x1815e70bb: mov r11, r9
    r11 = v10934;

    // 0x1815e70be: xor r11, r10
    r11 = t220;

    // 0x1815e70c1: imul r11, r10
    r11 = t221;

    // 0x1815e70c5: mov rcx, r11
    rcx = v11743;

    // 0x1815e70c8: shr rcx, 0x3c
    rcx = t222;

    // 0x1815e70cc: mov r14, r11
    r14 = v11743;

    // 0x1815e70cf: shr r14, 0x20
    r14 = t223;

    // 0x1815e70d3: shr r14, cl
    r14 = t224;

    // 0x1815e70d6: xor r14, r11
    r14 = t225;

    // 0x1815e70d9: imul r14, r10
    r14 = t226;

    // 0x1815e70dd: mov r11d, esi
    r11 = t227;

    // 0x1815e70e0: and r11b, bpl
    r11 = t228;

    // 0x1815e70e3: and r11b, r12b
    r11 = t229;

    // 0x1815e70eb: xor r14, rax
    r14 = t230;

    // 0x1815e70fa: xor rcx, r14
    rcx = t231;

    // 0x1815e7105: sete dil
    rdi = t232;

    // 0x1815e7117: xor r9, r10
    r9 = t233;

    // 0x1815e711a: imul r9, r10
    r9 = t234;

    // 0x1815e711e: mov rcx, r9
    rcx = v11859;

    // 0x1815e7121: shr rcx, 0x3c
    rcx = t235;

    // 0x1815e7125: mov rdx, r9
    rdx = v11859;

    // 0x1815e7128: shr rdx, 0x20
    rdx = t236;

    // 0x1815e712c: shr rdx, cl
    rdx = t237;

    // 0x1815e712f: xor rdx, r9
    rdx = t238;

    // 0x1815e7132: imul rdx, r10
    rdx = t239;

    // 0x1815e7136: xor rdx, rax
    rdx = t240;

    // 0x1815e7141: mov rax, rdx
    rax = v11899;

    // 0x1815e7144: sub rax, r8
    rax = v11917;

    // 0x1815e7147: sub rax, r15
    rax = t241;

    // 0x1815e714a: sub rax, r13
    rax = t242;

    // 0x1815e714d: sub rax, rbx
    rax = v11935;

    // 0x1815e715a: add r9, rax
    r9 = t243;

    // 0x1815e7167: mov rsi, qword ptr [rsp + 0x70]
    rsi = v10320;

    // 0x1815e716c: mov r10, rsi
    r10 = v11963;

    // 0x1815e7176: mov rcx, r10
    rcx = v11974;

    // 0x1815e717d: mov r14, r10
    r14 = v11974;

    // 0x1815e7194: mov r10, rsi
    r10 = v11963;

    // 0x1815e719e: mov rcx, r10
    rcx = v12021;

    // 0x1815e71a5: mov rax, r10
    rax = v12021;

    // 0x1815e71c8: mov rbp, rcx
    rbp = v12074;

    // 0x1815e71e8: mov rdi, rdx
    rdi = v12122;

    // 0x1815e71fa: mov r10, rsi
    r10 = v11963;

    // 0x1815e7204: mov rcx, r10
    rcx = v12148;

    // 0x1815e720b: mov r11, r10
    r11 = v12148;

    // 0x1815e723f: mov r10, rsi
    r10 = v11963;

    // 0x1815e7249: mov rcx, r10
    rcx = v12232;

    // 0x1815e7250: mov r14, r10
    r14 = v12232;

    // 0x1815e728f: mov r10, rsi
    r10 = v11963;

    // 0x1815e7299: mov rcx, r10
    rcx = v12334;

    // 0x1815e72a0: mov rsi, r10
    rsi = v12334;

    // 0x1815e72bc: mov rax, rsi
    rax = v12374;

    // 0x1815e72bf: sub rax, r8
    rax = v12392;

    // 0x1815e72c5: sub rax, r13
    rax = t244;

    // 0x1815e72c8: sub rax, rbx
    rax = v12410;

    // 0x1815e72cb: sub rax, r9
    rax = v12418;

    // 0x1815e72d8: add rcx, rax
    rcx = t245;

    // 0x1815e72db: mov rsi, qword ptr [rsp + 0x60]
    rsi = v9781;

    // 0x1815e72e0: mov rax, qword ptr [rsi]
    rax = v9818;

    // 0x1815e72eb: add r8, rax
    r8 = v12446;

    // 0x1815e72ee: add r8, qword ptr [rsp + 0x20]
    r8 = t246;

    // 0x1815e72f3: add r8, rbx
    r8 = v12467;

    // 0x1815e72f6: add r8, r9
    r8 = v12475;

    // 0x1815e7303: add rax, r8
    rax = t247;

    // 0x1815e7310: mov r14, rdx
    r14 = v12503;

    // 0x1815e731b: add rax, rcx
    rax = v12493;

    // 0x1815e7323: mov rax, qword ptr [rsp + 0x18]
    rax = v10899;

    // 0x1815e732a: mov r15, qword ptr [rsi + 0x38]
    r15 = v9113;

    // 0x1815e732e: mov r12, qword ptr [rsi + 0x170]
    r12 = v9519;

    // 0x1815e7335: mov r13, rsi
    r13 = v12444;

    // 0x1815e7338: sub r15, r12
    r15 = t248;

    // 0x1815e7341: mov rcx, qword ptr [rsp + 0x28]
    rcx = v11250;

    // 0x1815e7346: or rcx, qword ptr [rsp + 0x30]
    rcx = t249;

    // 0x1815e734b: setne bl
    rbx = t250;

    // 0x1815e7358: mov r10, qword ptr [rsp + 0x80]
    r10 = v10086;

    // 0x1815e7360: mov rdi, r10
    rdi = v12586;

    // 0x1815e736a: mov rcx, rdi
    rcx = v12597;

    // 0x1815e7371: mov r8, rdi
    r8 = v12597;

    // 0x1815e738f: mov rcx, r10
    rcx = v12642;

    // 0x1815e7396: mov rdi, r10
    rdi = v12642;

    // 0x1815e73c8: or bl, dl
    rbx = t250;

    // 0x1815e73ca: and bl, al
    rbx = t251;

    // 0x1815e73cc: or r14, rbp
    r14 = v12085;

    // 0x1815e73cf: mov rdx, r14
    rdx = v12726;

    // 0x1815e73d2: mov rcx, qword ptr [rsp + 0x68]
    rcx = v11571;

    // 0x1815e73d7: or rdx, rcx
    rdx = v12735;

    // 0x1815e73da: movzx ebx, bl
    rbx = t252;

    // 0x1815e73dd: or rbx, rdx
    rbx = v12746;

    // 0x1815e73e0: imul r15, rbx
    r15 = t253;

    // 0x1815e73e4: add r15, r12
    r15 = t254;

    // 0x1815e73ec: mov rax, qword ptr [r13 + 0x178]
    rax = v9073;

    // 0x1815e73fd: mov rsi, rax
    rsi = v12778;

    // 0x1815e7400: and rsi, r8
    rsi = t255;

    // 0x1815e7403: mov r9, rsi
    r9 = v12784;

    // 0x1815e740b: lea rsi, [r10 + rax]
    rsi = t256;

    // 0x1815e740f: and rsi, r8
    rsi = t257;

    // 0x1815e7412: mov r8, rax
    r8 = v12778;

    // 0x1815e7415: shr r8, 0x25
    r8 = t258;

    // 0x1815e7425: adc r10d, r8d
    r10 = t259;

    // 0x1815e7428: shl r10, 0x25
    r10 = t260;

    // 0x1815e742c: or r10, rsi
    r10 = t261;

    // 0x1815e742f: mov rsi, qword ptr [rsp + 0xd0]
    rsi = v10374;

    // 0x1815e744d: mov rsi, qword ptr [rsp + 0x78]
    rsi = v10866;

    // 0x1815e7452: or rbp, rsi
    rbp = v12894;

    // 0x1815e7455: mov r9, r13
    r9 = v12554;

    // 0x1815e7458: mov r13, qword ptr [r13 + 0x78]
    r13 = v9097;

    // 0x1815e745c: sub r13, r10
    r13 = t262;

    // 0x1815e745f: imul rbp, r13
    rbp = v12909;

    // 0x1815e7463: add r10, rbp
    r10 = t263;

    // 0x1815e7466: mov r11, qword ptr [rsp + 0x88]
    r11 = v11277;

    // 0x1815e746e: or r11, qword ptr [rsp + 0x90]
    r11 = t264;

    // 0x1815e7476: mov r8, qword ptr [r9 + 8]
    r8 = v9017;

    // 0x1815e747a: sub r8, r10
    r8 = t265;

    // 0x1815e747d: imul r8, r11
    r8 = t266;

    // 0x1815e7481: mov r15, qword ptr [rsp + 0x98]
    r15 = v9937;

    // 0x1815e7489: sub r15, r10
    r15 = t267;

    // 0x1815e748c: add r10, r8
    r10 = t268;

    // 0x1815e748f: sub r15, r8
    r15 = t269;

    // 0x1815e7492: add r8, rbp
    r8 = t270;

    // 0x1815e7495: sub r13, r8
    r13 = t271;

    // 0x1815e749c: add r10, r15
    r10 = v12962;

    // 0x1815e749f: sub r13, r15
    r13 = v12986;

    // 0x1815e74a6: add r13, r10
    r13 = v12998;

    // 0x1815e74a9: mov r10, qword ptr [r9 + 0x80]
    r10 = v9154;

    // 0x1815e74b0: mov r8, qword ptr [r9 + 0xb8]
    r8 = v9043;

    // 0x1815e74b7: sub r10, r8
    r10 = t272;

    // 0x1815e74ba: imul r10, rbx
    r10 = t273;

    // 0x1815e74be: add r10, r8
    r10 = t274;

    // 0x1815e74c1: or r11, rdx
    r11 = v12931;

    // 0x1815e74c4: mov rcx, r12
    rcx = v12552;

    // 0x1815e74c7: and rcx, 0xffffffffffffff00
    rcx = t275;

    // 0x1815e74ce: mov r14, qword ptr [rsp + 0x80]
    r14 = v10086;

    // 0x1815e74d6: or rcx, r14
    rcx = t276;

    // 0x1815e74d9: sub r12, rcx
    r12 = t277;

    // 0x1815e74dc: or r11, rsi
    r11 = v13050;

    // 0x1815e74df: imul r11, r12
    r11 = t278;

    // 0x1815e74e3: add r11, rcx
    r11 = t279;

    // 0x1815e74ff: add rsi, rax
    rsi = t280;

    // 0x1815e7502: add rsi, rcx
    rsi = t281;

    // 0x1815e751f: mov edi, dword ptr [rsp + 0x14]
    rdi = t282;

    // 0x1815e7523: mov ebx, edi
    rbx = t282;

    // 0x1815e7525: and bl, byte ptr [rsp + 0x4c]
    rbx = t283;

    // 0x1815e7529: mov r15d, ebx
    r15 = t284;

    // 0x1815e753f: mov r8, qword ptr [rsp + 0x40]
    r8 = v10177;

    // 0x1815e7553: add rax, rdx
    rax = t285;

    // 0x1815e7560: and r9, rax
    r9 = t286;

    // 0x1815e7563: sub al, sil
    rax = t287;

    // 0x1815e7566: mul cl
    rax = t288;

    // 0x1815e7568: mov ebx, eax
    rbx = t289;

    // 0x1815e7576: add bl, sil
    rbx = t290;

    // 0x1815e757b: mov rbp, qword ptr [rsp + 0x100]
    rbp = v10667;

    // 0x1815e758d: sub cl, bl
    rcx = t291;

    // 0x1815e758f: mov eax, ecx
    rax = t292;

    // 0x1815e7591: mul dil
    rax = t293;

    // 0x1815e7594: mov r8d, eax
    r8 = t294;

    // 0x1815e7597: sub r14b, bl
    r14 = t295;

    // 0x1815e759a: sub r14b, al
    r14 = t295;

    // 0x1815e759d: mov eax, r14d
    rax = t296;

    // 0x1815e75a0: mul r15b
    rax = t297;

    // 0x1815e75a3: mov r14, qword ptr [rsp + 0x60]
    r14 = v9781;

    // 0x1815e75c5: add bl, r8b
    rbx = t290;

    // 0x1815e75c8: sub cl, r8b
    rcx = t291;

    // 0x1815e75cb: add bl, al
    rbx = t290;

    // 0x1815e75cd: sub cl, al
    rcx = t291;

    // 0x1815e75cf: mov eax, ecx
    rax = t298;

    // 0x1815e75d1: mul dil
    rax = t299;

    // 0x1815e75d4: add al, bl
    rax = t300;

    // 0x1815e75d6: shr rsi, 8
    rsi = t301;

    // 0x1815e75da: mov r8, r9
    r8 = v13221;

    // 0x1815e75dd: shr r8, 8
    r8 = t302;

    // 0x1815e75ea: mov r12, qword ptr [r14 + 0x50]
    r12 = v9342;

    // 0x1815e75ee: mov rbx, qword ptr [rsp + 0x20]
    rbx = v12527;

    // 0x1815e75f6: mov rcx, qword ptr [rsp + 0x38]
    rcx = v12759;

    // 0x1815e7611: adc edx, dword ptr [rsp + 0x30]
    rdx = t303;

    // 0x1815e7615: shl rdx, 0x1d
    rdx = t304;

    // 0x1815e7619: sub r8, rsi
    r8 = t305;

    // 0x1815e761c: add r8, rdx
    r8 = t306;

    // 0x1815e761f: mov r13, qword ptr [rsp + 0x40]
    r13 = v13193;

    // 0x1815e7628: add r8, rsi
    r8 = v13403;

    // 0x1815e7632: mov r10, qword ptr [rsp + 0xa8]
    r10 = v11622;

    // 0x1815e763a: and r10d, dword ptr [rsp + 0x14]
    r10 = t307;

    // 0x1815e763f: mov edx, dword ptr [rsp + 0x54]
    rdx = t308;

    // 0x1815e7650: mov r11, qword ptr [rsp + 0x58]
    r11 = v12122;

    // 0x1815e7667: sub rcx, r8
    rcx = t309;

    // 0x1815e766a: mov rdx, rcx
    rdx = v13604;

    // 0x1815e7671: mov rsi, qword ptr [rsp + 0x98]
    rsi = v9937;

    // 0x1815e767d: sub rsi, r8
    rsi = t310;

    // 0x1815e7680: add r8, rdx
    r8 = v13533;

    // 0x1815e7683: sub rsi, rdx
    rsi = v13627;

    // 0x1815e7686: sub rcx, rdx
    rcx = v13604;

    // 0x1815e768d: add r8, rsi
    r8 = v13635;

    // 0x1815e7690: sub rcx, rsi
    rcx = v13651;

    // 0x1815e7697: add rcx, r8
    rcx = v13663;

    // 0x1815e76a1: mov rax, rcx
    rax = v13683;

    // 0x1815e76a4: shr rax, 0x30
    rax = t311;

    // 0x1815e76b6: shr rcx, 0x20
    rcx = t312;

    // 0x1815e76c2: mov r9, qword ptr [rsp + 0xa0]
    r9 = v12446;

    // 0x1815e7700: mov bl, 0x68
    rbx = t313;

    // 0x1815e7702: sub bl, cl
    rbx = t314;

    // 0x1815e7704: mov eax, ebx
    rax = t315;

    // 0x1815e7706: mul byte ptr [rsp + 4]
    rax = t316;

    // 0x1815e770a: mov esi, eax
    rsi = t317;

    // 0x1815e771b: add rdx, r8
    rdx = v13805;

    // 0x1815e772f: mov rax, qword ptr [rsp + 0x110]
    rax = v10551;

    // 0x1815e773a: add rdx, rbp
    rdx = v13831;

    // 0x1815e773d: sub rax, rbp
    rax = v13855;

    // 0x1815e7740: sub r8, rbp
    r8 = v13841;

    // 0x1815e7747: add rdx, rax
    rdx = v13863;

    // 0x1815e774a: sub r8, rax
    r8 = v13879;

    // 0x1815e7751: add r8, rdx
    r8 = v13891;

    // 0x1815e7754: mov rdx, qword ptr [rsp + 0xc8]
    rdx = v11823;

    // 0x1815e775c: or rdx, qword ptr [rsp + 0xd8]
    rdx = t318;

    // 0x1815e7764: mov rax, qword ptr [rsp + 0x118]
    rax = v9994;

    // 0x1815e777c: sub bl, sil
    rbx = t314;

    // 0x1815e7781: sub bl, al
    rbx = t314;

    // 0x1815e7783: mov eax, ebx
    rax = t319;

    // 0x1815e7785: mul dil
    rax = t320;

    // 0x1815e7788: add al, cl
    rax = t321;

    // 0x1815e7798: mov rax, r8
    rax = v13911;

    // 0x1815e77a5: mov rsi, qword ptr [rsp + 0x70]
    rsi = v10320;

    // 0x1815e77ad: or rdx, qword ptr [rsp + 0xf8]
    rdx = t322;

    // 0x1815e77c4: setne al
    rax = t323;

    // 0x1815e77c7: or al, byte ptr [rsp + 3]
    rax = t324;

    // 0x1815e77cb: or al, dil
    rax = t324;

    // 0x1815e77ce: mul cl
    rax = t325;

    // 0x1815e77e5: mov rcx, rsi
    rcx = v14028;

    // 0x1815e77e8: add al, cl
    rax = t326;

    // 0x1815e77f5: mov r8, rcx
    r8 = v14117;

    // 0x1815e780d: mov rsi, rcx
    rsi = v14133;

    // 0x1815e7813: sub rsi, r8
    rsi = v14143;

    // 0x1815e781a: add r8, rdx
    r8 = v14084;

    // 0x1815e781d: add rsi, r8
    rsi = v14163;

    // 0x1815e7827: mov rax, rsi
    rax = v14171;

    // 0x1815e7855: add rsi, qword ptr [rsp + 0xe8]
    rsi = t327;

    // 0x1815e7861: mov eax, esi
    rax = t328;

    // 0x1815e7863: sub al, dl
    rax = t329;

    // 0x1815e7865: mul r13b
    rax = t330;

    // 0x1815e786e: add edx, eax
    rdx = t331;

    // 0x1815e7877: add al, dl
    rax = t332;

    // 0x1815e7880: mov rax, rsi
    rax = v14225;

    // 0x1815e7883: shr rax, 8
    rax = t333;

    // 0x1815e7887: mov rcx, rsi
    rcx = v14225;

    // 0x1815e788a: shr rcx, 0x38
    rcx = t334;

    // 0x1815e7895: shr rsi, 0x28
    rsi = t335;

    // 0x1815e78b2: mov rdx, qword ptr [rsp + 0x128]
    rdx = v10529;

    // 0x1815e78d6: lea rdx, [rcx + r8]
    rdx = v14360;

    // 0x1815e78e0: sub rcx, rdx
    rcx = v14356;

    // 0x1815e78ed: add rsi, rcx
    rsi = v14376;

    // 0x1815e78f0: imul rsi, qword ptr [rsp + 0x90]
    rsi = v14378;

    // 0x1815e7909: imul r9, qword ptr [rsp + 0x88]
    r9 = t336;

    // 0x1815e7912: sub rcx, r9
    rcx = t337;

    // 0x1815e791f: add r10, rcx
    r10 = t338;

    // 0x1815e7928: sub rcx, r10
    rcx = v14412;

    // 0x1815e7935: add r11, rcx
    r11 = t339;

    // 0x1815e7941: sub rcx, r11
    rcx = v14434;

    // 0x1815e7944: add rcx, r8
    rcx = t340;

    // 0x1815e7950: add rax, r12
    rax = v13434;

    // 0x1815e7953: add rax, rdx
    rax = v14476;

    // 0x1815e7959: add rax, r9
    rax = t341;

    // 0x1815e795c: add rax, r10
    rax = v14500;

    // 0x1815e795f: add rax, r11
    rax = v14508;

    // 0x1815e7962: add rax, rcx
    rax = v14516;

    // 0x1815e796f: add rcx, rax
    rcx = t342;

    // 0x1815e7972: add rcx, qword ptr [rsp + 0x20]
    rcx = t343;

    // 0x1815e7977: mov r12, r14
    r12 = v13325;

    // 0x1815e7981: pop rbp
    rbp = v9073;

    // 0x1803aa2cc: mov rsp, r12
    rsp = v14550;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9017;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13449;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13018;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13042;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9115;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9039;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9043;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9129;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9355;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9053;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9059;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9063;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13094;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9073;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9077;

    // 0x180005490: mov rdi, r8
    rdi = v14584;

    // 0x180005493: mov rbx, rdx
    rbx = v14594;

    // 0x180005496: mov rsi, rcx
    rsi = v14592;

    // 0x1800054a3: mov r8, rbx
    r8 = v14762;

    // 0x1800054a6: imul r8, rdx
    r8 = t344;

    // 0x1800054aa: mov r13, r8
    r13 = v14770;

    // 0x1800054ad: shr r13, 0x20
    r13 = t345;

    // 0x1800054b1: mov rcx, r8
    rcx = v14770;

    // 0x1800054b4: shr rcx, 0x3c
    rcx = t346;

    // 0x1800054b8: shr r13, cl
    r13 = t347;

    // 0x1800054cf: xor r13, r8
    r13 = t348;

    // 0x1800054d2: imul r13, rdx
    r13 = t349;

    // 0x1800054d6: xor r13, rbx
    r13 = t350;

    // 0x1800054dd: mov r14, rdi
    r14 = v14760;

    // 0x1800054e0: sub r14, r15
    r14 = v14823;

    // 0x180005694: imul r13, rbp
    r13 = t351;

    // 0x180005698: xor r13, rax
    r13 = t352;

    // 0x1800056fe: pop rbx
    rbx = v14612;

    // 0x1800056ff: pop rbp
    rbp = v14634;

    // 0x180005700: pop rdi
    rdi = v14578;

    // 0x180005701: pop rsi
    rsi = v14620;

    // 0x180005702: pop r12
    r12 = v14614;

    // 0x180005704: pop r13
    r13 = v14624;

    // 0x180005706: pop r14
    r14 = v14604;

    // 0x180005708: pop r15
    r15 = v14600;

    // 0x180390143: pop rax
    rax = v14801;

    // 0x18039025e: pop rbx
    rbx = v14878;

    // 0x18039025f: pop rax
    rax = v14967;

    // 0x1803901b4: pop rax
    rax = v15094;

    // 0x18022a914: mov rax, qword ptr [r12]
    rax = v15521;

    // 0x181142aad: mov rbp, rsp
    rbp = v15627;

    // 0x181142ab7: mov rax, qword ptr [r12]
    rax = v15554;

    // 0x181142abf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v15091;

    // 0x181142ac7: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v15588;

    // 0x181142af6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v14887;

    // 0x181142afe: imul rdx, rsi
    rdx = t353;

    // 0x181142b16: mov r15, r8
    r15 = v15717;

    // 0x181142b20: mov r8, rax
    r8 = v15721;

    // 0x181142b23: sub r8, rcx
    r8 = t354;

    // 0x181142b26: sub r8, rdx
    r8 = t355;

    // 0x181142b29: mov r10, r8
    r10 = v15733;

    // 0x181142b2c: sub r10, r9
    r10 = t356;

    // 0x181142b39: add r11, r10
    r11 = t357;

    // 0x181142b3c: mov r10, qword ptr [r12 + 0x38]
    r10 = v14770;

    // 0x181142b48: add rdx, rcx
    rdx = t358;

    // 0x181142b4b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v15078;

    // 0x181142b5b: add r9, rdx
    r9 = t359;

    // 0x181142b5e: add r9, r11
    r9 = v15799;

    // 0x181142b7a: mov r10, qword ptr [r12 + 0x78]
    r10 = v14785;

    // 0x181142b86: mov r10, qword ptr [r12 + 0x80]
    r10 = v14766;

    // 0x181142b95: mov r10, qword ptr [r12 + 0xa0]
    r10 = v14899;

    // 0x181142ba4: mov r10, qword ptr [r12 + 0xc8]
    r10 = v14606;

    // 0x181142bb0: mov rbx, qword ptr [r12 + 0x170]
    rbx = v15255;

    // 0x181142bb8: mov r13, qword ptr [r12 + 0x178]
    r13 = v14881;

    // 0x181142bc0: mov r11, qword ptr [r12 + 0x198]
    r11 = v15573;

    // 0x181142bdd: mov r9, r8
    r9 = v15733;

    // 0x181142be0: sub r9, rdi
    r9 = t360;

    // 0x181142bed: add rdi, r9
    rdi = t361;

    // 0x181142bf4: add rsi, rdx
    rsi = t362;

    // 0x181142c0e: sub r8, rsi
    r8 = t363;

    // 0x181142c1b: add rdi, r8
    rdi = t364;

    // 0x181142c1e: add rsi, rdx
    rsi = t365;

    // 0x181142c25: add rsi, rdi
    rsi = v15988;

    // 0x181142c49: mov rsi, rax
    rsi = v15721;

    // 0x181142c4c: sub rsi, r13
    rsi = t366;

    // 0x181142c4f: mov rdi, rsi
    rdi = v16034;

    // 0x181142c52: sub rdi, rdx
    rdi = t367;

    // 0x181142c5f: add r8, rdi
    r8 = t368;

    // 0x181142c66: add rdx, r13
    rdx = t369;

    // 0x181142c70: add rdx, r8
    rdx = v16066;

    // 0x181142c99: sub rsi, rdx
    rsi = t370;

    // 0x181142ca6: add rdi, rsi
    rdi = t371;

    // 0x181142cad: add rdx, r13
    rdx = t372;

    // 0x181142cb0: add rdx, rdi
    rdx = v16150;

    // 0x181142cd5: add rdx, rcx
    rdx = v15835;

    // 0x181142ce6: mov rsi, r9
    rsi = v16168;

    // 0x181142ce9: xor rsi, rdx
    rsi = v16211;

    // 0x181142cf0: mov rcx, rsi
    rcx = v16222;

    // 0x181142cf7: mov rax, rsi
    rax = v16222;

    // 0x181142d0b: mov r8, r9
    r8 = v16168;

    // 0x181142d0e: mov r10, r9
    r10 = v16168;

    // 0x181142d11: xor r8, rdi
    r8 = v16251;

    // 0x181142d18: mov rcx, r8
    rcx = v16264;

    // 0x181142d1f: mov r9, r8
    r9 = v16264;

    // 0x181142d26: shr r9, cl
    r9 = v16279;

    // 0x181142d51: mov rdi, r10
    rdi = v16255;

    // 0x181142d54: xor rdi, rsi
    rdi = v16332;

    // 0x181142d5b: mov rcx, rdi
    rcx = v16343;

    // 0x181142d62: mov r8, rdi
    r8 = v16343;

    // 0x181142d8d: mov r8, r10
    r8 = v16255;

    // 0x181142d97: xor r8, rsi
    r8 = v16399;

    // 0x181142d9e: mov rcx, r8
    rcx = v16421;

    // 0x181142da5: mov r9, r8
    r9 = v16421;

    // 0x181142dd9: mov r8, r10
    r8 = v16255;

    // 0x181142ddc: xor r8, rdi
    r8 = v16493;

    // 0x181142de3: mov rcx, r8
    rcx = v16504;

    // 0x181142dea: mov r9, r8
    r9 = v16504;

    // 0x181142e10: mov r9, rcx
    r9 = v16568;

    // 0x181142e1d: mov r8, rbx
    r8 = v15895;

    // 0x181142e27: mov rcx, r8
    rcx = v16583;

    // 0x181142e2e: mov rdi, r8
    rdi = v16583;

    // 0x181142e35: shr rdi, cl
    rdi = v16598;

    // 0x181142e53: mov r8, rbx
    r8 = v15895;

    // 0x181142e5d: mov rcx, r8
    rcx = v16652;

    // 0x181142e64: mov rsi, r8
    rsi = v16652;

    // 0x181142e90: sub rax, rdx
    rax = v16716;

    // 0x181142eae: mov r10, r8
    r10 = v16754;

    // 0x181142ec2: mov r8, rbx
    r8 = v15895;

    // 0x181142ecc: mov rcx, r8
    rcx = v16780;

    // 0x181142ed3: mov r9, r8
    r9 = v16780;

    // 0x181142f0a: mov r8, rbx
    r8 = v15895;

    // 0x181142f1b: mov rcx, r8
    rcx = v16877;

    // 0x181142f22: mov r9, r8
    r9 = v16877;

    // 0x181142f29: shr r9, cl
    r9 = v16892;

    // 0x181142f6f: mov rcx, rbx
    rcx = v16986;

    // 0x181142f76: mov r10, rbx
    r10 = v16986;

    // 0x181142f91: add rax, rdx
    rax = v16692;

    // 0x181142f94: mov rcx, r10
    rcx = v17026;

    // 0x181142f97: sub rcx, rax
    rcx = v17052;

    // 0x181142fb1: mov r8, r11
    r8 = v15899;

    // 0x181142fbb: mov rcx, r8
    rcx = v17083;

    // 0x181142fc2: mov rdx, r8
    rdx = v17083;

    // 0x181142fd9: mov r10, r11
    r10 = v15899;

    // 0x181142fdc: mov r13, r11
    r13 = v15899;

    // 0x181142fe6: mov rcx, r10
    rcx = v17132;

    // 0x181142fed: mov r11, r10
    r11 = v17132;

    // 0x18114302d: mov r10, rsi
    r10 = v17231;

    // 0x181143041: mov rdi, r13
    rdi = v17123;

    // 0x18114304b: mov rcx, rdi
    rcx = v17257;

    // 0x181143052: mov r8, rdi
    r8 = v17257;

    // 0x181143088: mov rdi, r13
    rdi = v17123;

    // 0x181143092: mov rcx, rdi
    rcx = v17343;

    // 0x181143099: mov r8, rdi
    r8 = v17343;

    // 0x1811430d8: mov r8, r13
    r8 = v17123;

    // 0x1811430e2: mov rcx, r8
    rcx = v17445;

    // 0x1811430e9: mov r10, r8
    r10 = v17445;

    // 0x181143104: add r9, rax
    r9 = v17044;

    // 0x181143107: mov rax, r10
    rax = v17485;

    // 0x18114310a: sub rax, r9
    rax = v17511;

    // 0x18114310d: mov rdi, r9
    rdi = v17503;

    // 0x18114313a: mov r14, qword ptr [rbp - 0x38]
    r14 = v15664;

    // 0x181143150: mov rsi, r13
    rsi = v17123;

    // 0x18114315a: mov rcx, rsi
    rcx = v17598;

    // 0x181143161: mov r8, rsi
    r8 = v17598;

    // 0x181143175: mov r11, r13
    r11 = v17123;

    // 0x18114317f: mov rcx, r11
    rcx = v17638;

    // 0x181143186: mov rax, r11
    rax = v17638;

    // 0x1811431a3: add r9, r12
    r9 = v17560;

    // 0x1811431aa: mov rsi, rdi
    rsi = v17521;

    // 0x1811431be: sub rdx, r9
    rdx = v17730;

    // 0x1811431fb: mov r10, r13
    r10 = v17123;

    // 0x181143205: mov rcx, r10
    rcx = v17814;

    // 0x18114320c: mov r11, r10
    r11 = v17814;

    // 0x181143234: mov r15, r8
    r15 = v17878;

    // 0x181143245: mov r10, r13
    r10 = v17123;

    // 0x181143256: mov rcx, r10
    rcx = v17915;

    // 0x18114325d: mov r11, r10
    r11 = v17915;

    // 0x1811432a0: mov r11, r13
    r11 = v17123;

    // 0x1811432aa: mov rcx, r11
    rcx = v18024;

    // 0x1811432b1: mov rbx, r11
    rbx = v18024;

    // 0x1811432cc: mov rcx, rbx
    rcx = v18064;

    // 0x1811432cf: sub rcx, rsi
    rcx = v18082;

    // 0x1811432d2: sub rcx, r12
    rcx = v18084;

    // 0x1811432d5: sub rcx, rdx
    rcx = v18092;

    // 0x1811432ef: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v15895;

    // 0x1811432f6: mov r11, rbx
    r11 = v18120;

    // 0x181143300: mov rcx, r11
    rcx = v18131;

    // 0x181143307: mov r10, r11
    r10 = v18131;

    // 0x18114331e: mov r11, rbx
    r11 = v18120;

    // 0x181143328: mov rcx, r11
    rcx = v18178;

    // 0x18114332f: mov r13, r11
    r13 = v18178;

    // 0x181143353: mov r12, rcx
    r12 = v18233;

    // 0x181143374: mov rdi, r8
    rdi = v18281;

    // 0x181143385: mov r10, rbx
    r10 = v18120;

    // 0x18114338f: mov rcx, r10
    rcx = v18307;

    // 0x181143396: mov r11, r10
    r11 = v18307;

    // 0x1811433c9: mov r10, rbx
    r10 = v18120;

    // 0x1811433d3: mov rcx, r10
    rcx = v18391;

    // 0x1811433da: mov r11, r10
    r11 = v18391;

    // 0x181143414: mov r11, rbx
    r11 = v18120;

    // 0x18114341e: mov rcx, r11
    rcx = v18484;

    // 0x181143425: mov rax, r11
    rax = v18484;

    // 0x181143439: mov r14, qword ptr [rbp - 0xd0]
    r14 = v16255;

    // 0x181143440: mov r15, qword ptr [rbp - 0x18]
    r15 = v16192;

    // 0x181143459: mov rcx, rax
    rcx = v18541;

    // 0x18114345c: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v18559;

    // 0x181143463: sub rcx, qword ptr [rbp - 0x10]
    rcx = v18561;

    // 0x181143467: mov rax, qword ptr [rbp - 0xa0]
    rax = v17753;

    // 0x18114346e: sub rcx, rax
    rcx = v18569;

    // 0x181143471: sub rcx, rdx
    rcx = v18579;

    // 0x181143481: add r9, qword ptr [rbp - 0x40]
    r9 = v15649;

    // 0x181143485: add r9, rax
    r9 = v18605;

    // 0x181143488: add r9, rdx
    r9 = v18613;

    // 0x1811434a7: mov r10, rcx
    r10 = v18643;

    // 0x1811434ae: add rax, rdi
    rax = v18631;

    // 0x1811434b1: mov r9, rax
    r9 = v18669;

    // 0x1811434c6: mov rax, qword ptr [rbp - 0x118]
    rax = v15761;

    // 0x1811434cd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15897;

    // 0x1811434d4: sub rax, r8
    rax = t373;

    // 0x1811434d7: sub rax, rcx
    rax = t374;

    // 0x1811434e4: add rsi, rax
    rsi = t375;

    // 0x1811434e7: mov r11, qword ptr [rbp - 0x78]
    r11 = v17740;

    // 0x1811434eb: mov rdi, r11
    rdi = v18729;

    // 0x1811434ee: or rdi, qword ptr [rbp - 0x90]
    rdi = v16698;

    // 0x1811434f5: or rdi, r10
    rdi = v18656;

    // 0x1811434f8: mov rax, qword ptr [rbp - 0x88]
    rax = v17185;

    // 0x1811434ff: or rax, qword ptr [rbp - 0x80]
    rax = v17542;

    // 0x181143503: or rax, rdi
    rax = v18740;

    // 0x181143506: add rcx, r8
    rcx = t376;

    // 0x181143513: add rdi, rcx
    rdi = t377;

    // 0x181143516: or rax, r12
    rax = v18244;

    // 0x18114351d: add rdi, rsi
    rdi = v18773;

    // 0x181143520: mov r12, qword ptr [rbp - 0x70]
    r12 = v15517;

    // 0x181143537: mov r8, qword ptr [rbp - 0x100]
    r8 = v16095;

    // 0x18114353e: mov rsi, r8
    rsi = v18826;

    // 0x181143544: mov rdi, qword ptr [rbp - 0x110]
    rdi = v16010;

    // 0x18114354b: add rdi, r8
    rdi = v18826;

    // 0x181143560: or r8, rdi
    r8 = v18847;

    // 0x181143563: mov rsi, qword ptr [rbp - 0x130]
    rsi = v15843;

    // 0x18114356a: sub rsi, r8
    rsi = v18891;

    // 0x181143571: add rsi, r8
    rsi = v18884;

    // 0x18114357e: mov r8, qword ptr [rbp - 0x128]
    r8 = v15903;

    // 0x181143585: mov rdi, r8
    rdi = v18926;

    // 0x181143588: or rdi, rsi
    rdi = v18924;

    // 0x18114358b: add rsi, r8
    rsi = v18924;

    // 0x18114358e: mov r10, r8
    r10 = v18926;

    // 0x181143591: mov r8, rsi
    r8 = v18937;

    // 0x181143597: mov rdi, rsi
    rdi = v18937;

    // 0x1811435b6: or r8, r9
    r8 = v19006;

    // 0x1811435b9: mov rcx, qword ptr [rbp - 0x140]
    rcx = v15856;

    // 0x1811435c0: sub rcx, r8
    rcx = v19020;

    // 0x1811435c7: add rcx, r8
    rcx = v19013;

    // 0x1811435d2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v15869;

    // 0x1811435d9: sub rcx, r10
    rcx = v19053;

    // 0x1811435e0: add rcx, r10
    rcx = v18945;

    // 0x1811435eb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15882;

    // 0x1811435ef: mov rsi, qword ptr [rbp - 0x138]
    rsi = v15948;

    // 0x1811435f6: sub rcx, rsi
    rcx = v19086;

    // 0x1811435fd: add rcx, rsi
    rcx = v19088;

    // 0x181143608: mov rsi, rbx
    rsi = v18120;

    // 0x18114360b: sub rsi, r14
    rsi = v19121;

    // 0x181143612: add rsi, r14
    rsi = v18515;

    // 0x18114361d: mov r9, qword ptr [rbp - 0xf0]
    r9 = v16754;

    // 0x18114363b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17878;

    // 0x18114364f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v18281;

    // 0x181143663: mov r15, qword ptr [rbp - 0xc8]
    r15 = v17123;

    // 0x18114366d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15782;

    // 0x181143674: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15649;

    // 0x1811436dd: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15719;

    // 0x1811436e9: mov rdx, r9
    rdx = v19158;

    // 0x1811436f3: mov r10, qword ptr [rbp - 0xe8]
    r10 = v17231;

    // 0x181143710: lea rcx, [r8 + rdx]
    rcx = v19476;

    // 0x181143714: mov r9, rdx
    r9 = v19498;

    // 0x18114372b: mov rcx, rdx
    rcx = v19508;

    // 0x181143732: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15664;

    // 0x18114373b: sub rdi, rcx
    rdi = v19523;

    // 0x181143747: mov rsi, qword ptr [rbp - 0x30]
    rsi = v19191;

    // 0x18114374d: add r9, rcx
    r9 = v19533;

    // 0x181143750: sub rdx, rcx
    rdx = v19508;

    // 0x181143758: mov rax, qword ptr [rbp - 0x28]
    rax = v19222;

    // 0x18114375e: add r8, r9
    r8 = v19476;

    // 0x181143761: sub r15, r9
    r15 = v19490;

    // 0x181143764: add r8, rdi
    r8 = v19612;

    // 0x181143767: sub rdx, rdi
    rdx = v19586;

    // 0x18114376a: sub r15, rdi
    r15 = v19620;

    // 0x181143771: mov rdi, rsi
    rdi = v19571;

    // 0x181143774: add r8, rdx
    r8 = v19628;

    // 0x181143777: sub r15, rdx
    r15 = v19644;

    // 0x18114377e: mov r9, rax
    r9 = v19605;

    // 0x181143781: add r15, r8
    r15 = v19658;

    // 0x181143784: mov rbx, qword ptr [rbp - 0x70]
    rbx = v15517;

    // 0x18114378f: mov rax, r15
    rax = v19680;

    // 0x1811437f3: or r10, rdi
    r10 = v19656;

    // 0x181143812: sub rsi, r10
    rsi = v19860;

    // 0x181143819: add rsi, r10
    rsi = v19849;

    // 0x18114381c: add rsi, rdx
    rsi = v19832;

    // 0x181143825: mov rax, rsi
    rax = v19888;

    // 0x181143843: mov rcx, qword ptr [rbp - 0x108]
    rcx = v17485;

    // 0x18114384a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v18064;

    // 0x181143868: mov r10, qword ptr [rbp - 0xc0]
    r10 = v18233;

    // 0x181143877: mov rdx, rcx
    rdx = v19964;

    // 0x181143887: add rcx, rax
    rcx = v19976;

    // 0x18114389b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v16612;

    // 0x1811438be: add rcx, rdx
    rcx = v20017;

    // 0x1811438c9: sub rdx, rcx
    rdx = v20013;

    // 0x1811438d6: add rsi, rdx
    rsi = v20039;

    // 0x1811438e1: sub rdx, rsi
    rdx = v20031;

    // 0x1811438ee: lea r8, [rdx + rdi]
    r8 = v20061;

    // 0x1811438f7: sub rdx, r8
    rdx = v20053;

    // 0x181143904: add r9, rdx
    r9 = v20077;

    // 0x18114390c: sub rdx, r9
    rdx = v20069;

    // 0x18114390f: add rdi, rdx
    rdi = v20061;

    // 0x181143916: sub rdx, rdi
    rdx = v20091;

    // 0x181143923: add r10, rdx
    r10 = v20119;

    // 0x18114392b: add rax, qword ptr [rbp - 0x98]
    rax = v15782;

    // 0x181143932: add rax, rcx
    rax = v20133;

    // 0x181143935: add rax, rsi
    rax = v20141;

    // 0x181143938: add rax, r8
    rax = v20149;

    // 0x18114393b: add rax, r9
    rax = v20157;

    // 0x18114393e: add rax, rdi
    rax = v20165;

    // 0x181143941: add rax, r10
    rax = v20173;

    // 0x181143955: mov r12, rbx
    r12 = v19688;

    // 0x18114395f: pop rbp
    rbp = v14881;

    // 0x18040131e: mov rsp, r12
    rsp = v20207;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14884;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18792;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18905;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19034;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14596;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v19067;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14896;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19102;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15091;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14890;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14887;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14893;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19135;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14881;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14638;

    // 0x18020664a: mov r11, qword ptr [rsp + 0x120]
    r11 = v18515;

    // 0x18020665c: mov rdi, r11
    rdi = v20466;

    // 0x180206663: mov rax, rdi
    rax = v20472;

    // 0x18020666a: mov rcx, rdi
    rcx = v20472;

    // 0x180206671: mov r10, rax
    r10 = v20478;

    // 0x18020686b: movaps xmm6, xmmword ptr [rsp + 0x90]
    zmm6 = 0x0;

    // 0x180206873: movaps xmm7, xmmword ptr [rsp + 0xa0]
    zmm7 = 0x0;

    // 0x180206882: pop rbx
    rbx = v20269;

    // 0x180206883: pop rbp
    rbp = v20291;

    // 0x180206884: pop rdi
    rdi = v20235;

    // 0x180206885: pop rsi
    rsi = v20277;

    // 0x180206886: pop r12
    r12 = v20271;

    // 0x180206888: pop r13
    r13 = v20281;

    // 0x18020688a: pop r14
    r14 = v20261;

    // 0x18020688c: pop r15
    r15 = v20257;

    // 0x180390143: pop rax
    rax = v20529;

    // 0x18039025e: pop rbx
    rbx = v20543;

    // 0x18039025f: pop rax
    rax = v20632;

    // 0x1803901b4: pop rax
    rax = v20759;

    // 0x18112ef60: mov rax, qword ptr [r12]
    rax = v21186;

    // 0x18167dda2: mov rbp, rsp
    rbp = v21318;

    // 0x18167dda5: sub rsp, 0x158
    rsp = 0x7fff001fecd8;

    // 0x18167ddac: mov rcx, qword ptr [r12 + 0x170]
    rcx = v20920;

    // 0x18167ddbb: mov rax, qword ptr [r12 + 0x178]
    rax = v20546;

    // 0x18167ddc3: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v21279;

    // 0x18167ddf2: mov r8, rdi
    r8 = v21376;

    // 0x18167ddfc: mov rcx, r8
    rcx = v21389;

    // 0x18167de03: mov r9, r8
    r9 = v21389;

    // 0x18167de1a: mov rbx, rdi
    rbx = v21376;

    // 0x18167de24: mov rcx, rbx
    rcx = v21436;

    // 0x18167de2b: mov r8, rbx
    r8 = v21436;

    // 0x18167de5a: mov r9, rdi
    r9 = v21376;

    // 0x18167de64: mov rcx, r9
    rcx = v21507;

    // 0x18167de6b: mov rbx, r9
    rbx = v21507;

    // 0x18167de83: sub r9, rax
    r9 = t378;

    // 0x18167deb3: mov rcx, rdi
    rcx = v21600;

    // 0x18167deba: mov r11, rdi
    r11 = v21600;

    // 0x18167df23: mov r10, r14
    r10 = v21355;

    // 0x18167df38: mov rdi, r11
    rdi = v21761;

    // 0x18167df3b: sub rdi, rax
    rdi = t379;

    // 0x18167df3e: add rdx, rdi
    rdx = t380;

    // 0x18167df41: sub rdx, rcx
    rdx = v21773;

    // 0x18167df44: add rsi, rax
    rsi = t381;

    // 0x18167df47: add rsi, rcx
    rsi = v21789;

    // 0x18167df57: add rsi, rdx
    rsi = v21797;

    // 0x18167df70: mov rdx, qword ptr [r12]
    rdx = v21219;

    // 0x18167df7b: mov rdx, qword ptr [r12 + 0x10]
    rdx = v20618;

    // 0x18167df84: mov rdx, qword ptr [r12 + 0x38]
    rdx = v20241;

    // 0x18167df8d: mov r9, qword ptr [r12 + 0x50]
    r9 = v20743;

    // 0x18167df99: mov rdx, qword ptr [r12 + 0x78]
    rdx = v20487;

    // 0x18167dfa5: mov rdx, qword ptr [r12 + 0x80]
    rdx = v20251;

    // 0x18167dfbc: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v20555;

    // 0x18167dfcb: mov rbx, qword ptr [r12 + 0x120]
    rbx = v20552;

    // 0x18167dfd7: mov rdx, qword ptr [r12 + 0x198]
    rdx = v21238;

    // 0x18167dfe6: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v21251;

    // 0x18167dfee: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v21264;

    // 0x18167e011: sub rdi, rcx
    rdi = t382;

    // 0x18167e01e: add rsi, rdi
    rsi = t383;

    // 0x18167e025: add rcx, rax
    rcx = t384;

    // 0x18167e028: add rcx, rsi
    rcx = v22019;

    // 0x18167e04d: mov rcx, r9
    rcx = v21895;

    // 0x18167e0b6: mov r12, rdi
    r12 = v22175;

    // 0x18167e0bc: mov rdi, r11
    rdi = v22188;

    // 0x18167e0bf: sub rdi, rsi
    rdi = v22196;

    // 0x18167e0c2: add rsi, r9
    rsi = v22061;

    // 0x18167e0c9: mov rsi, qword ptr [rdi + rsi]
    rsi = v16612;

    // 0x18167e0f5: mov rdi, r11
    rdi = v22188;

    // 0x18167e0f8: sub rdi, rsi
    rdi = v22262;

    // 0x18167e0fb: add rsi, r9
    rsi = v22061;

    // 0x18167e110: imul r15, rbx
    r15 = t385;

    // 0x18167e114: add r15, qword ptr [rdi + rsi]
    r15 = v22288;

    // 0x18167e14d: sub rax, r9
    rax = t386;

    // 0x18167e150: add rax, rcx
    rax = t387;

    // 0x18167e15d: add rcx, rax
    rcx = t388;

    // 0x18167e168: mov rax, r11
    rax = v22188;

    // 0x18167e16b: sub rax, rdi
    rax = v22399;

    // 0x18167e16e: add rdi, r9
    rdi = v22061;

    // 0x18167e179: add r9, rcx
    r9 = v22061;

    // 0x18167e180: sub r11, rcx
    r11 = v22188;

    // 0x18167e195: mov rdi, rdx
    rdi = v21977;

    // 0x18167e19f: mov rcx, rdi
    rcx = v22485;

    // 0x18167e1a6: mov rsi, rdi
    rsi = v22485;

    // 0x18167e1c9: mov rdi, rdx
    rdi = v21977;

    // 0x18167e1d3: mov rcx, rdi
    rcx = v22551;

    // 0x18167e1da: mov r8, rdi
    r8 = v22551;

    // 0x18167e1e7: mov r10, r8
    r10 = v22580;

    // 0x18167e1f4: mov rbx, rdx
    rbx = v21977;

    // 0x18167e1fe: mov rcx, rbx
    rcx = v22600;

    // 0x18167e205: mov rdi, rbx
    rdi = v22600;

    // 0x18167e227: mov r8, rdx
    r8 = v21977;

    // 0x18167e231: mov rcx, r8
    rcx = v22662;

    // 0x18167e238: mov rbx, r8
    rbx = v22662;

    // 0x18167e29f: mov rcx, rdx
    rcx = v22789;

    // 0x18167e2a6: mov r8, rdx
    r8 = v22789;

    // 0x18167e2d9: mov r10, qword ptr [rbp - 0xb0]
    r10 = v22037;

    // 0x18167e2e0: mov rdi, r10
    rdi = v22864;

    // 0x18167e2e3: xor rdi, rsi
    rdi = v22862;

    // 0x18167e2ea: mov rcx, rdi
    rcx = v22875;

    // 0x18167e2f1: mov rdx, rdi
    rdx = v22875;

    // 0x18167e305: mov rbx, r10
    rbx = v22864;

    // 0x18167e308: mov r9, r10
    r9 = v22864;

    // 0x18167e30b: xor rbx, r8
    rbx = v22904;

    // 0x18167e312: mov rcx, rbx
    rcx = v22917;

    // 0x18167e319: mov r13, rbx
    r13 = v22917;

    // 0x18167e34b: sub rsi, r11
    rsi = v22992;

    // 0x18167e34e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21746;

    // 0x18167e35d: imul rsi, rcx
    rsi = v22994;

    // 0x18167e37e: mov r8, r9
    r8 = v22908;

    // 0x18167e381: xor r8, rdi
    r8 = v23047;

    // 0x18167e388: mov rcx, r8
    rcx = v23058;

    // 0x18167e38f: mov r13, r8
    r13 = v23058;

    // 0x18167e3bd: mov r8, r9
    r8 = v22908;

    // 0x18167e3c0: mov r12, r9
    r12 = v22908;

    // 0x18167e3c3: xor r8, rdi
    r8 = v23117;

    // 0x18167e3ca: mov rcx, r8
    rcx = v23130;

    // 0x18167e3d1: mov r13, r8
    r13 = v23130;

    // 0x18167e414: mov r8, r12
    r8 = v23121;

    // 0x18167e417: xor r8, rdi
    r8 = v23227;

    // 0x18167e41e: mov rcx, r8
    rcx = v23238;

    // 0x18167e425: mov r10, r8
    r10 = v23238;

    // 0x18167e440: add rsi, r11
    rsi = v23024;

    // 0x18167e443: mov rax, r10
    rax = v23278;

    // 0x18167e467: add rdi, rsi
    rdi = v23296;

    // 0x18167e46a: mov rax, qword ptr [rbp - 0x38]
    rax = v22186;

    // 0x18167e482: imul r9, rax
    r9 = 0x0;

    // 0x18167e493: sub r10, r9
    r10 = v23392;

    // 0x18167e4a0: mov rax, r14
    rax = v21975;

    // 0x18167e4aa: mov rcx, rax
    rcx = v23419;

    // 0x18167e4b1: mov rbx, rax
    rbx = v23419;

    // 0x18167e4c8: mov rax, r14
    rax = v21975;

    // 0x18167e4d2: mov rcx, rax
    rcx = v23466;

    // 0x18167e4d9: mov rdx, rax
    rdx = v23466;

    // 0x18167e4ee: mov rax, qword ptr [rbp - 0x18]
    rax = v21746;

    // 0x18167e4f2: mov r12d, dword ptr [rbp - 0x3c]
    r12 = 0x0;

    // 0x18167e503: imul r10, rax
    r10 = 0x0;

    // 0x18167e51c: mov r11, rcx
    r11 = v23562;

    // 0x18167e52d: mov rsi, r14
    rsi = v21975;

    // 0x18167e537: mov rcx, rsi
    rcx = v23588;

    // 0x18167e53e: mov rbx, rsi
    rbx = v23588;

    // 0x18167e576: mov rsi, r14
    rsi = v21975;

    // 0x18167e580: mov rcx, rsi
    rcx = v23674;

    // 0x18167e587: mov r13, rsi
    r13 = v23674;

    // 0x18167e5cf: mov rcx, r14
    rcx = v23774;

    // 0x18167e5d6: mov rsi, r14
    rsi = v23774;

    // 0x18167e5f1: mov rax, rsi
    rax = v23814;

    // 0x18167e5f7: sub rax, r9
    rax = v23834;

    // 0x18167e5fa: sub rax, r10
    rax = v23842;

    // 0x18167e614: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v21962;

    // 0x18167e61b: mov rax, rdx
    rax = v23870;

    // 0x18167e625: mov rcx, rax
    rcx = v23881;

    // 0x18167e62c: mov r13, rax
    r13 = v23881;

    // 0x18167e643: mov rax, rdx
    rax = v23870;

    // 0x18167e646: mov r14, rdx
    r14 = v23870;

    // 0x18167e650: mov rcx, rax
    rcx = v23930;

    // 0x18167e657: mov rdx, rax
    rdx = v23930;

    // 0x18167e668: imul rdx, rsi
    rdx = 0x74ff199cfea3d00b;

    // 0x18167e67f: imul r11, rax
    r11 = 0x0;

    // 0x18167e683: xor r13, rdx
    r13 = 0x28fa516c0d00fdc4;

    // 0x18167e698: mov ebx, ecx
    rbx = 0x0;

    // 0x18167e6a0: movabs rax, 0xa33bb352ae366ea3
    rax = 0xa33bb352ae366ea3;

    // 0x18167e6aa: mov r15, r14
    r15 = v23921;

    // 0x18167e6ad: mov rsi, r14
    rsi = v23921;

    // 0x18167e6b3: imul rsi, rax
    rsi = 0x288f2cfeab53f40d;

    // 0x18167e6b7: mov rcx, rsi
    rcx = v24053;

    // 0x18167e6ba: shr rcx, 0x3c
    rcx = 0x2;

    // 0x18167e6be: mov r8, rsi
    r8 = v24053;

    // 0x18167e6c8: xor r8, rsi
    r8 = 0x288f2cfea1703f32;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t396;
    *(uint8_t*)0x7fff001fee7e = t397;
    *(uint8_t*)0x7fff001fee7d = t398;
    *(uint8_t*)0x7fff001fee7c = t399;
    *(uint8_t*)0x7fff001fee7b = t400;
    *(uint8_t*)0x7fff001fee7a = t401;
    *(uint8_t*)0x7fff001fee79 = t402;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t410;
    *(uint8_t*)0x7fff001feebe = t411;
    *(uint8_t*)0x7fff001feebd = t412;
    *(uint8_t*)0x7fff001feebc = t413;
    *(uint8_t*)0x7fff001feebb = t414;
    *(uint8_t*)0x7fff001feeba = t415;
    *(uint8_t*)0x7fff001feeb9 = t416;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t417;
    *(uint8_t*)0x7fff001feec6 = t418;
    *(uint8_t*)0x7fff001feec5 = t419;
    *(uint8_t*)0x7fff001feec4 = t420;
    *(uint8_t*)0x7fff001feec3 = t421;
    *(uint8_t*)0x7fff001feec2 = t422;
    *(uint8_t*)0x7fff001feec1 = t423;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t424;
    *(uint8_t*)0x7fff001feee6 = t425;
    *(uint8_t*)0x7fff001feee5 = t426;
    *(uint8_t*)0x7fff001feee4 = t427;
    *(uint8_t*)0x7fff001feee3 = t428;
    *(uint8_t*)0x7fff001feee2 = t429;
    *(uint8_t*)0x7fff001feee1 = t430;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t431;
    *(uint8_t*)0x7fff001feefe = t432;
    *(uint8_t*)0x7fff001feefd = t433;
    *(uint8_t*)0x7fff001feefc = t434;
    *(uint8_t*)0x7fff001feefb = t435;
    *(uint8_t*)0x7fff001feefa = t436;
    *(uint8_t*)0x7fff001feef9 = t437;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t438;
    *(uint8_t*)0x7fff001fef0e = t439;
    *(uint8_t*)0x7fff001fef0d = t440;
    *(uint8_t*)0x7fff001fef0c = t441;
    *(uint8_t*)0x7fff001fef0b = t442;
    *(uint8_t*)0x7fff001fef0a = t443;
    *(uint8_t*)0x7fff001fef09 = t444;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t445;
    *(uint8_t*)0x7fff001fef36 = t446;
    *(uint8_t*)0x7fff001fef35 = t447;
    *(uint8_t*)0x7fff001fef34 = t448;
    *(uint8_t*)0x7fff001fef33 = t449;
    *(uint8_t*)0x7fff001fef32 = t450;
    *(uint8_t*)0x7fff001fef31 = t451;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t459;
    *(uint8_t*)0x7fff001fef7e = t460;
    *(uint8_t*)0x7fff001fef7d = t461;
    *(uint8_t*)0x7fff001fef7c = t462;
    *(uint8_t*)0x7fff001fef7b = t463;
    *(uint8_t*)0x7fff001fef7a = t464;
    *(uint8_t*)0x7fff001fef79 = t465;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t466;
    *(uint8_t*)0x7fff001fefbe = t467;
    *(uint8_t*)0x7fff001fefbd = t468;
    *(uint8_t*)0x7fff001fefbc = t469;
    *(uint8_t*)0x7fff001fefbb = t470;
    *(uint8_t*)0x7fff001fefba = t471;
    *(uint8_t*)0x7fff001fefb9 = t472;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e4518: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18006f4a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18006f4ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18006f4c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18006f4d2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18006f4e7: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1815e55b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t466;
    *(uint8_t*)0x7fff001fee36 = t467;
    *(uint8_t*)0x7fff001fee35 = t468;
    *(uint8_t*)0x7fff001fee34 = t469;
    *(uint8_t*)0x7fff001fee33 = t470;
    *(uint8_t*)0x7fff001fee32 = t471;
    *(uint8_t*)0x7fff001fee31 = t472;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815e55d4: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1815e55e4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2b88e399562694c;

    // 0x1815e55f3: mov ebx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1815e55f5: and ebx, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x1815e55f8: lea edx, [rcx + 0x238]
    *(bytes<0>*)<sym> = t475;

    // 0x1815e55fe: and edx, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x1815e560b: mov edi, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1815e560d: and edi, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x1815e5610: cmp edx, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1815e5612: mov ecx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1815e5614: adc ecx, 0
    *(bytes<0>*)<sym> = t480;

    // 0x1815e561a: and r9d, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x1815e5631: cmp r9d, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1815e5634: mov ecx, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x1815e563a: movzx r9d, cl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x1815e5660: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t486;
    *(uint8_t*)0x7fff001fecae = t487;
    *(uint8_t*)0x7fff001fecad = t488;
    *(uint8_t*)0x7fff001fecac = t489;
    *(uint8_t*)0x7fff001fecab = t490;
    *(uint8_t*)0x7fff001fecaa = t491;
    *(uint8_t*)0x7fff001feca9 = t492;
    *(uint64_t*)0x7fff001feca8 = v2893;

    // 0x1815e5667: lea r15d, [rax + 0x220]
    *(bytes<0>*)<sym> = t493;

    // 0x1815e566e: and r15d, r14d
    *(bytes<0>*)<sym> = t494;

    // 0x1815e5671: cmp r15d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1815e5674: mov r9d, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1815e5677: adc r9d, 0
    *(bytes<0>*)<sym> = t496;

    // 0x1815e5685: and r10d, r14d
    *(bytes<0>*)<sym> = t497;

    // 0x1815e5688: cmp r10d, edi
    *(bytes<0>*)<sym> = t498;

    // 0x1815e568b: mov r9d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x1815e5692: movzx r9d, r9b
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x1815e56a7: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v3150;

    // 0x1815e56ae: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3025;

    // 0x1815e56b2: lea r9d, [rax + 0xc8]
    *(bytes<0>*)<sym> = t508;

    // 0x1815e56b9: and r9d, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x1815e56bc: cmp r9d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x1815e56bf: adc esi, 0
    *(bytes<0>*)<sym> = t511;

    // 0x1815e56cb: and ebx, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x1815e56ce: cmp ebx, edi
    *(bytes<0>*)<sym> = t513;

    // 0x1815e56d0: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1815e56db: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3249;

    // 0x1815e56e7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t514;
    *(uint8_t*)0x7fff001fee1e = t515;
    *(uint8_t*)0x7fff001fee1d = t516;
    *(uint8_t*)0x7fff001fee1c = t517;
    *(uint8_t*)0x7fff001fee1b = t518;
    *(uint8_t*)0x7fff001fee1a = t519;
    *(uint8_t*)0x7fff001fee19 = t520;
    *(uint64_t*)0x7fff001fee18 = v3262;

    // 0x1815e56ef: movzx esi, r8b
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x1815e5705: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3317;

    // 0x1815e5711: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3330;

    // 0x1815e571d: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3343;

    // 0x1815e5729: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t523;
    *(uint8_t*)0x7fff001fecd6 = t524;
    *(uint8_t*)0x7fff001fecd5 = t525;
    *(uint8_t*)0x7fff001fecd4 = t526;
    *(uint8_t*)0x7fff001fecd3 = t527;
    *(uint8_t*)0x7fff001fecd2 = t528;
    *(uint8_t*)0x7fff001fecd1 = t529;
    *(uint64_t*)0x7fff001fecd0 = v3356;

    // 0x1815e5738: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t530;
    *(uint8_t*)0x7fff001fecce = t531;
    *(uint8_t*)0x7fff001feccd = t532;
    *(uint8_t*)0x7fff001feccc = t533;
    *(uint8_t*)0x7fff001feccb = t534;
    *(uint8_t*)0x7fff001fecca = t535;
    *(uint8_t*)0x7fff001fecc9 = t536;
    *(uint64_t*)0x7fff001fecc8 = v3369;

    // 0x1815e5747: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t537;
    *(uint8_t*)0x7fff001fecc6 = t538;
    *(uint8_t*)0x7fff001fecc5 = t539;
    *(uint8_t*)0x7fff001fecc4 = t540;
    *(uint8_t*)0x7fff001fecc3 = t541;
    *(uint8_t*)0x7fff001fecc2 = t542;
    *(uint8_t*)0x7fff001fecc1 = t543;
    *(uint64_t*)0x7fff001fecc0 = v3382;

    // 0x1815e575e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3397;

    // 0x1815e576d: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3410;

    // 0x1815e577c: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3423;

    // 0x1815e578b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3436;

    // 0x1815e579e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3455;

    // 0x1815e57ae: mov ebx, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x1815e57b1: and ebx, edi
    *(bytes<0>*)<sym> = t545;

    // 0x1815e57b3: shl ebx, 3
    *(bytes<0>*)<sym> = t546;

    // 0x1815e57bc: mov r8d, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x1815e57bf: and r8d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x1815e57c2: lea eax, [rbx + r8*8]
    *(bytes<0>*)<sym> = t548;

    // 0x1815e57cf: and edx, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1815e57d7: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3468;

    // 0x1815e57e9: and edi, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x1815e57ec: shl edi, 3
    *(bytes<0>*)<sym> = t551;

    // 0x1815e57ef: and r10d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x1815e57f2: mov r9d, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x1815e57f5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t553;
    *(uint8_t*)0x7fff001fece6 = t554;
    *(uint8_t*)0x7fff001fece5 = t555;
    *(uint8_t*)0x7fff001fece4 = t556;
    *(uint8_t*)0x7fff001fece3 = t557;
    *(uint8_t*)0x7fff001fece2 = t558;
    *(uint8_t*)0x7fff001fece1 = t559;
    *(uint64_t*)0x7fff001fece0 = v3395;

    // 0x1815e57fc: shr r9d, 0x1b
    *(bytes<0>*)<sym> = t560;

    // 0x1815e5800: and r9d, 7
    *(bytes<0>*)<sym> = t561;

    // 0x1815e5807: cmp ebx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1815e5810: cmp eax, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1815e5816: lea r10d, [rdi + r10*8]
    *(bytes<0>*)<sym> = t564;

    // 0x1815e581a: lea eax, [r10 + r9]
    *(bytes<0>*)<sym> = t565;

    // 0x1815e581e: add eax, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x1815e5824: add eax, r15d
    *(bytes<0>*)<sym> = t567;

    // 0x1815e5835: and ecx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1815e583b: add r11d, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x1815e583e: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t570;

    // 0x1815e5848: add r9d, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x1815e584b: add r9d, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x1815e5856: and r9d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1815e585f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1815e586d: shr r8d, 0x1b
    *(bytes<0>*)<sym> = t575;

    // 0x1815e5871: and r8d, 7
    *(bytes<0>*)<sym> = t576;

    // 0x1815e5877: cmp edi, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x1815e587d: lea eax, [r8 + r12*8]
    *(bytes<0>*)<sym> = t578;

    // 0x1815e5881: add ecx, eax
    *(bytes<0>*)<sym> = t579;

    // 0x1815e5885: cmp r10d, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x1815e588b: add eax, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1815e58a0: movzx eax, al
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x1815e599c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t584;
    *(uint8_t*)0x7fff001fee06 = t585;
    *(uint8_t*)0x7fff001fee05 = t586;
    *(uint8_t*)0x7fff001fee04 = t587;
    *(uint8_t*)0x7fff001fee03 = t588;
    *(uint8_t*)0x7fff001fee02 = t589;
    *(uint8_t*)0x7fff001fee01 = t590;
    *(uint64_t*)0x7fff001fee00 = v4170;

    // 0x1815e59c6: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815e59d6: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815e59f5: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815e5a02: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815e5a40: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4456;

    // 0x1815e5a51: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t591;
    *(uint8_t*)0x7fff001fed0e = t592;
    *(uint8_t*)0x7fff001fed0d = t593;
    *(uint8_t*)0x7fff001fed0c = t594;
    *(uint8_t*)0x7fff001fed0b = t595;
    *(uint8_t*)0x7fff001fed0a = t596;
    *(uint8_t*)0x7fff001fed09 = t597;
    *(uint64_t*)0x7fff001fed08 = v4473;

    // 0x1815e5b39: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t598;
    *(uint8_t*)0x7fff001fed2e = t599;
    *(uint8_t*)0x7fff001fed2d = t600;
    *(uint8_t*)0x7fff001fed2c = t601;
    *(uint8_t*)0x7fff001fed2b = t602;
    *(uint8_t*)0x7fff001fed2a = t603;
    *(uint8_t*)0x7fff001fed29 = t604;
    *(uint64_t*)0x7fff001fed28 = v4742;

    // 0x1815e5b43: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x9f;
    *(uint8_t*)0x7fff001fecbd = 0xcb;
    *(uint8_t*)0x7fff001fecbc = 0xd9;
    *(uint8_t*)0x7fff001fecbb = 0x9e;
    *(uint8_t*)0x7fff001fecba = 0x73;
    *(uint8_t*)0x7fff001fecb9 = 0x12;
    *(uint64_t*)0x7fff001fecb8 = v4757;

    // 0x1815e5b99: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf04182965c34edea;

    // 0x1815e5ba9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4873;

    // 0x1815e5c20: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x997ba7ecc1818985;

    // 0x1815e5c66: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f684dec737642f7;

    // 0x1815e5c70: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5099;

    // 0x1815e5cb5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x53805295fb8e8c25;

    // 0x1815e5cf1: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v5260;

    // 0x1815e5d11: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5300;

    // 0x1815e5d28: cmp r13, rax
    *(bytes<0>*)<sym> = 0x44d500685be0bd39;

    // 0x1815e5d2f: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5339;

    // 0x1815e5d42: cmp r13, rax
    *(bytes<0>*)<sym> = 0x44d500685be0bd3a;

    // 0x1815e5dbb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5496;

    // 0x1815e5de4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x51f217dee78fc142;

    // 0x1815e5deb: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5561;

    // 0x1815e5df6: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v5574;

    // 0x1815e5e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb1597637dca1f5c4;

    // 0x1815e5e41: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5671;

    // 0x1815e5e98: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x939b73cb2d5eb134;

    // 0x1815e5e9f: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v5802;

    // 0x1815e5ede: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v5877;

    // 0x1815e5f5e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6036;

    // 0x1815e5f75: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb3fa2f527794e1b3;

    // 0x1815e5f7e: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v6082;

    // 0x1815e5fc0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x46277abfa701b17c;

    // 0x1815e6010: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe782b7f8bfaa6689;

    // 0x1815e6048: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v6338;

    // 0x1815e6055: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v5528;

    // 0x1815e605f: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v6054;

    // 0x1815e607b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6416;

    // 0x1815e608a: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v6438;

    // 0x1815e6113: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6594;

    // 0x1815e612e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x566897d85ad529a1;

    // 0x1815e616e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfa1fbf5988ca566;

    // 0x1815e61af: mov qword ptr [rbx + r8], rcx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v6755;

    // 0x1815e61d4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfab89c3956e8f5ab;

    // 0x1815e6264: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6981;

    // 0x1815e626e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7005;

    // 0x1815e62cd: mov qword ptr [r15], r9
    *(uint64_t*)0x7fff001fee40 = v7013;

    // 0x1815e62d8: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v7113;

    // 0x1815e6368: mov qword ptr [r15 + 0x70], rdx
    *(uint64_t*)0x7fff001feeb0 = v7278;

    // 0x1815e636c: mov qword ptr [r15 + 0x68], rax
    *(uint64_t*)0x7fff001feea8 = v7259;

    // 0x1815e6392: mov qword ptr [r15 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t612;
    *(uint8_t*)0x7fff001feebe = t613;
    *(uint8_t*)0x7fff001feebd = t614;
    *(uint8_t*)0x7fff001feebc = t615;
    *(uint8_t*)0x7fff001feebb = t616;
    *(uint8_t*)0x7fff001feeba = t617;
    *(uint8_t*)0x7fff001feeb9 = t618;
    *(uint64_t*)0x7fff001feeb8 = v7344;

    // 0x1815e63cd: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t619;
    *(uint8_t*)0x7fff001feec6 = t620;
    *(uint8_t*)0x7fff001feec5 = t621;
    *(uint8_t*)0x7fff001feec4 = t622;
    *(uint8_t*)0x7fff001feec3 = t623;
    *(uint8_t*)0x7fff001feec2 = t624;
    *(uint8_t*)0x7fff001feec1 = t625;
    *(uint64_t*)0x7fff001feec0 = v7418;

    // 0x1815e6430: mov qword ptr [r15 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t626;
    *(uint8_t*)0x7fff001fef36 = t627;
    *(uint8_t*)0x7fff001fef35 = t628;
    *(uint8_t*)0x7fff001fef34 = t629;
    *(uint8_t*)0x7fff001fef33 = t630;
    *(uint8_t*)0x7fff001fef32 = t631;
    *(uint8_t*)0x7fff001fef31 = t632;
    *(uint64_t*)0x7fff001fef30 = v7525;

    // 0x1815e645b: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t633;
    *(uint8_t*)0x7fff001fef66 = t634;
    *(uint8_t*)0x7fff001fef65 = t635;
    *(uint8_t*)0x7fff001fef64 = t636;
    *(uint8_t*)0x7fff001fef63 = t637;
    *(uint8_t*)0x7fff001fef62 = t638;
    *(uint8_t*)0x7fff001fef61 = t639;
    *(uint64_t*)0x7fff001fef60 = v7590;

    // 0x1815e647a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t640;
    *(uint8_t*)0x7fff001fefb6 = t641;
    *(uint8_t*)0x7fff001fefb5 = t642;
    *(uint8_t*)0x7fff001fefb4 = t643;
    *(uint8_t*)0x7fff001fefb3 = t644;
    *(uint8_t*)0x7fff001fefb2 = t645;
    *(uint8_t*)0x7fff001fefb1 = t646;
    *(uint64_t*)0x7fff001fefb0 = v7625;

    // 0x1815e64da: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7734;

    // 0x1815e6514: mov eax, edi
    *(bytes<0>*)<sym> = t647;

    // 0x1815e6575: mov edi, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1815e6581: mov ebx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1815e65a4: mov byte ptr [r15 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefdf = t650;

    // 0x1815e65ab: mov dword ptr [r15 + 0x199], r10d
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint32_t*)0x7fff001fefd9 = t655;

    // 0x1815e65b6: mov word ptr [r15 + 0x19d], r10w
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint16_t*)0x7fff001fefdd = t658;

    // 0x180292976: test rax, 7
    *(bytes<0>*)<sym> = t659;

    // 0x1802929bd: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t660;
    *(uint8_t*)0x7fff001fee4e = t661;
    *(uint8_t*)0x7fff001fee4d = t662;
    *(uint8_t*)0x7fff001fee4c = t663;
    *(uint8_t*)0x7fff001fee4b = t664;
    *(uint8_t*)0x7fff001fee4a = t665;
    *(uint8_t*)0x7fff001fee49 = t666;
    *(uint64_t*)0x7fff001fee48 = v9017;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t667;
    *(uint8_t*)0x7fff001fee36 = t668;
    *(uint8_t*)0x7fff001fee35 = t669;
    *(uint8_t*)0x7fff001fee34 = t670;
    *(uint8_t*)0x7fff001fee33 = t671;
    *(uint8_t*)0x7fff001fee32 = t672;
    *(uint8_t*)0x7fff001fee31 = t673;
    *(uint64_t*)0x7fff001fee30 = v9164;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v9217;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v9113;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t674;
    *(uint8_t*)0x7fff001fee2e = t675;
    *(uint8_t*)0x7fff001fee2d = t676;
    *(uint8_t*)0x7fff001fee2c = t677;
    *(uint8_t*)0x7fff001fee2b = t678;
    *(uint8_t*)0x7fff001fee2a = t679;
    *(uint8_t*)0x7fff001fee29 = t680;
    *(uint64_t*)0x7fff001fee28 = v9231;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t681;
    *(uint8_t*)0x7fff001fee26 = t682;
    *(uint8_t*)0x7fff001fee25 = t683;
    *(uint8_t*)0x7fff001fee24 = t684;
    *(uint8_t*)0x7fff001fee23 = t685;
    *(uint8_t*)0x7fff001fee22 = t686;
    *(uint8_t*)0x7fff001fee21 = t687;
    *(uint64_t*)0x7fff001fee20 = v9051;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v9342;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t688;
    *(uint8_t*)0x7fff001feebe = t689;
    *(uint8_t*)0x7fff001feebd = t690;
    *(uint8_t*)0x7fff001feebc = t691;
    *(uint8_t*)0x7fff001feebb = t692;
    *(uint8_t*)0x7fff001feeba = t693;
    *(uint8_t*)0x7fff001feeb9 = t694;
    *(uint64_t*)0x7fff001feeb8 = v9097;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v9154;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v9115;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t695;
    *(uint8_t*)0x7fff001feee6 = t696;
    *(uint8_t*)0x7fff001feee5 = t697;
    *(uint8_t*)0x7fff001feee4 = t698;
    *(uint8_t*)0x7fff001feee3 = t699;
    *(uint8_t*)0x7fff001feee2 = t700;
    *(uint8_t*)0x7fff001feee1 = t701;
    *(uint64_t*)0x7fff001feee0 = v9039;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t702;
    *(uint8_t*)0x7fff001feefe = t703;
    *(uint8_t*)0x7fff001feefd = t704;
    *(uint8_t*)0x7fff001feefc = t705;
    *(uint8_t*)0x7fff001feefb = t706;
    *(uint8_t*)0x7fff001feefa = t707;
    *(uint8_t*)0x7fff001feef9 = t708;
    *(uint64_t*)0x7fff001feef8 = v9043;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v9358;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v9506;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9129;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t716;
    *(uint8_t*)0x7fff001fef36 = t717;
    *(uint8_t*)0x7fff001fef35 = t718;
    *(uint8_t*)0x7fff001fef34 = t719;
    *(uint8_t*)0x7fff001fef33 = t720;
    *(uint8_t*)0x7fff001fef32 = t721;
    *(uint8_t*)0x7fff001fef31 = t722;
    *(uint64_t*)0x7fff001fef30 = v9355;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v9053;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t723;
    *(uint8_t*)0x7fff001fef66 = t724;
    *(uint8_t*)0x7fff001fef65 = t725;
    *(uint8_t*)0x7fff001fef64 = t726;
    *(uint8_t*)0x7fff001fef63 = t727;
    *(uint8_t*)0x7fff001fef62 = t728;
    *(uint8_t*)0x7fff001fef61 = t729;
    *(uint64_t*)0x7fff001fef60 = v9059;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t730;
    *(uint8_t*)0x7fff001fef7e = t731;
    *(uint8_t*)0x7fff001fef7d = t732;
    *(uint8_t*)0x7fff001fef7c = t733;
    *(uint8_t*)0x7fff001fef7b = t734;
    *(uint8_t*)0x7fff001fef7a = t735;
    *(uint8_t*)0x7fff001fef79 = t736;
    *(uint64_t*)0x7fff001fef78 = v9063;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t737;
    *(uint8_t*)0x7fff001fefb6 = t738;
    *(uint8_t*)0x7fff001fefb5 = t739;
    *(uint8_t*)0x7fff001fefb4 = t740;
    *(uint8_t*)0x7fff001fefb3 = t741;
    *(uint8_t*)0x7fff001fefb2 = t742;
    *(uint8_t*)0x7fff001fefb1 = t743;
    *(uint64_t*)0x7fff001fefb0 = v9519;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t744;
    *(uint8_t*)0x7fff001fefbe = t745;
    *(uint8_t*)0x7fff001fefbd = t746;
    *(uint8_t*)0x7fff001fefbc = t747;
    *(uint8_t*)0x7fff001fefbb = t748;
    *(uint8_t*)0x7fff001fefba = t749;
    *(uint8_t*)0x7fff001fefb9 = t750;
    *(uint64_t*)0x7fff001fefb8 = v9073;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9077;

    // 0x1803a2a8e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9785;

    // 0x180aa37f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9818;

    // 0x180aa3807: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9837;

    // 0x180aa3819: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9850;

    // 0x180aa382b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9863;

    // 0x180aa3840: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9878;

    // 0x1815e6aa6: push rbp
    *(uint8_t*)0x7fff001fee37 = t744;
    *(uint8_t*)0x7fff001fee36 = t745;
    *(uint8_t*)0x7fff001fee35 = t746;
    *(uint8_t*)0x7fff001fee34 = t747;
    *(uint8_t*)0x7fff001fee33 = t748;
    *(uint8_t*)0x7fff001fee32 = t749;
    *(uint8_t*)0x7fff001fee31 = t750;
    *(uint64_t*)0x7fff001fee30 = v9073;

    // 0x1815e6ab6: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v9937;

    // 0x1815e6b2d: mov qword ptr [rsp + 0x120], rdi
    *(uint64_t*)0x7fff001fee20 = v10060;

    // 0x1815e6b83: mov qword ptr [rsp + 0xf0], rsi
    *(uint64_t*)0x7fff001fedf0 = v10159;

    // 0x1815e6b91: mov qword ptr [rsp + 0x40], rcx
    *(uint64_t*)0x7fff001fed40 = v10177;

    // 0x1815e6ba3: mov qword ptr [rsp + 0x80], r11
    *(uint64_t*)0x7fff001fed80 = v10086;

    // 0x1815e6bda: mov qword ptr [rsp + 0xe0], rcx
    *(uint64_t*)0x7fff001fede0 = v10263;

    // 0x1815e6c13: mov qword ptr [rsp + 0x70], r11
    *(uint64_t*)0x7fff001fed70 = v10320;

    // 0x1815e6c37: mov qword ptr [rsp + 0xd0], rcx
    *(uint64_t*)0x7fff001fedd0 = v10374;

    // 0x1815e6c45: mov dword ptr [rsp + 4], eax
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1815e6c4f: mov qword ptr [rsp + 0x118], r9
    *(uint64_t*)0x7fff001fee18 = v9994;

    // 0x1815e6cba: mov qword ptr [rsp + 0x128], rcx
    *(uint64_t*)0x7fff001fee28 = v10529;

    // 0x1815e6cca: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fee10 = v10551;

    // 0x1815e6cdf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf9b0f92ae1ebc0a1;

    // 0x1815e6d26: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xde7fca8e2359f2d7;

    // 0x1815e6d30: mov qword ptr [rsp + 0x100], rdi
    *(uint64_t*)0x7fff001fee00 = v10667;

    // 0x1815e6d79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1e7901b4cf7dea88;

    // 0x1815e6db3: mov qword ptr [rsp + 0x108], r8
    *(uint64_t*)0x7fff001fee08 = v10826;

    // 0x1815e6dd4: mov qword ptr [rsp + 0x78], rax
    *(uint64_t*)0x7fff001fed78 = v10866;

    // 0x1815e6ddd: mov qword ptr [rsp + 0x60], r12
    *(uint64_t*)0x7fff001fed60 = v9781;

    // 0x1815e6df4: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x30e02205f3dbf06b;

    // 0x1815e6e09: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x30e02205f3dbf06c;

    // 0x1815e6ec4: mov qword ptr [rsp + 0x90], rax
    *(uint64_t*)0x7fff001fed90 = v11131;

    // 0x1815e6ee0: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fed37 = t751;
    *(uint8_t*)0x7fff001fed36 = t752;
    *(uint8_t*)0x7fff001fed35 = t753;
    *(uint8_t*)0x7fff001fed34 = t754;
    *(uint8_t*)0x7fff001fed33 = t755;
    *(uint8_t*)0x7fff001fed32 = t756;
    *(uint8_t*)0x7fff001fed31 = t757;
    *(uint64_t*)0x7fff001fed30 = v11163;

    // 0x1815e6f27: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed2f = t758;
    *(uint8_t*)0x7fff001fed2e = t759;
    *(uint8_t*)0x7fff001fed2d = t760;
    *(uint8_t*)0x7fff001fed2c = t761;
    *(uint8_t*)0x7fff001fed2b = t762;
    *(uint8_t*)0x7fff001fed2a = t763;
    *(uint8_t*)0x7fff001fed29 = t764;
    *(uint64_t*)0x7fff001fed28 = v11250;

    // 0x1815e6f34: movzx ecx, r10b
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x1815e6f38: and eax, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x1815e6f3a: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fed8f = t768;
    *(uint8_t*)0x7fff001fed8e = t769;
    *(uint8_t*)0x7fff001fed8d = t770;
    *(uint8_t*)0x7fff001fed8c = t771;
    *(uint8_t*)0x7fff001fed8b = t772;
    *(uint8_t*)0x7fff001fed8a = t773;
    *(uint8_t*)0x7fff001fed89 = t774;
    *(uint64_t*)0x7fff001fed88 = v11277;

    // 0x1815e6f92: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xe7ac10831f37513d;

    // 0x1815e6fa7: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xe7ac10831f37513e;

    // 0x1815e6fad: mov qword ptr [rsp + 0x18], rbp
    *(uint64_t*)0x7fff001fed18 = v10899;

    // 0x1815e6fba: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed27 = t775;
    *(uint8_t*)0x7fff001fed26 = t776;
    *(uint8_t*)0x7fff001fed25 = t777;
    *(uint8_t*)0x7fff001fed24 = t778;
    *(uint8_t*)0x7fff001fed23 = t779;
    *(uint8_t*)0x7fff001fed22 = t780;
    *(uint8_t*)0x7fff001fed21 = t781;
    *(uint64_t*)0x7fff001fed20 = v11429;

    // 0x1815e702f: mov qword ptr [rsp + 0x68], rcx
    *(uint64_t*)0x7fff001fed68 = v11571;

    // 0x1815e704a: mov qword ptr [rsp + 0xf8], rcx
    *(uint8_t*)0x7fff001fedff = t782;
    *(uint8_t*)0x7fff001fedfe = t783;
    *(uint8_t*)0x7fff001fedfd = t784;
    *(uint8_t*)0x7fff001fedfc = t785;
    *(uint8_t*)0x7fff001fedfb = t786;
    *(uint8_t*)0x7fff001fedfa = t787;
    *(uint8_t*)0x7fff001fedf9 = t788;
    *(uint64_t*)0x7fff001fedf8 = v11604;

    // 0x1815e7056: mov qword ptr [rsp + 0xa8], rsi
    *(uint64_t*)0x7fff001feda8 = v11622;

    // 0x1815e709d: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001feddf = t789;
    *(uint8_t*)0x7fff001fedde = t790;
    *(uint8_t*)0x7fff001feddd = t791;
    *(uint8_t*)0x7fff001feddc = t792;
    *(uint8_t*)0x7fff001feddb = t793;
    *(uint8_t*)0x7fff001fedda = t794;
    *(uint8_t*)0x7fff001fedd9 = t795;
    *(uint64_t*)0x7fff001fedd8 = v11702;

    // 0x1815e70a9: mov ebp, r10d
    *(bytes<0>*)<sym> = t796;

    // 0x1815e70ac: mov dword ptr [rsp + 0x54], r10d
    *(uint8_t*)0x7fff001fed54 = t797;
    *(uint32_t*)0x7fff001fed54 = t796;

    // 0x1815e70dd: mov r11d, esi
    *(bytes<0>*)<sym> = t798;

    // 0x1815e70e6: mov dword ptr [rsp + 0x50], r12d
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1815e70fd: mov qword ptr [rsp + 0xc8], rcx
    *(uint8_t*)0x7fff001fedcf = t799;
    *(uint8_t*)0x7fff001fedce = t800;
    *(uint8_t*)0x7fff001fedcd = t801;
    *(uint8_t*)0x7fff001fedcc = t802;
    *(uint8_t*)0x7fff001fedcb = t803;
    *(uint8_t*)0x7fff001fedca = t804;
    *(uint8_t*)0x7fff001fedc9 = t805;
    *(uint64_t*)0x7fff001fedc8 = v11823;

    // 0x1815e7109: mov dword ptr [rsp + 0x14], edi
    *(uint8_t*)0x7fff001fed14 = t806;
    *(uint32_t*)0x7fff001fed14 = t807;

    // 0x1815e7139: mov qword ptr [rsp + 0xe8], rdx
    *(uint8_t*)0x7fff001fedef = t808;
    *(uint8_t*)0x7fff001fedee = t809;
    *(uint8_t*)0x7fff001feded = t810;
    *(uint8_t*)0x7fff001fedec = t811;
    *(uint8_t*)0x7fff001fedeb = t812;
    *(uint8_t*)0x7fff001fedea = t813;
    *(uint8_t*)0x7fff001fede9 = t814;
    *(uint64_t*)0x7fff001fede8 = v11899;

    // 0x1815e71be: mov dword ptr [rsp + 0x4c], ecx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x1815e71cb: mov qword ptr [rsp + 0xb8], rcx
    *(uint64_t*)0x7fff001fedb8 = v12074;

    // 0x1815e71e2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x71e4e09795fb8afc;

    // 0x1815e71eb: mov qword ptr [rsp + 0x58], rdx
    *(uint64_t*)0x7fff001fed58 = v12122;

    // 0x1815e722b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd32b1bc05e733d5a;

    // 0x1815e7231: mov dword ptr [rsp + 0xc], edx
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1815e7279: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x861d41b0868b973a;

    // 0x1815e7281: mov dword ptr [rsp + 0x10], edx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1815e72b4: mov qword ptr [rsp + 0xb0], rsi
    *(uint64_t*)0x7fff001fedb0 = v12374;

    // 0x1815e72e3: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feda0 = v12446;

    // 0x1815e7313: mov qword ptr [rsp + 0xc0], rdx
    *(uint64_t*)0x7fff001fedc0 = v12503;

    // 0x1815e731e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed27 = t815;
    *(uint8_t*)0x7fff001fed26 = t816;
    *(uint8_t*)0x7fff001fed25 = t817;
    *(uint8_t*)0x7fff001fed24 = t818;
    *(uint8_t*)0x7fff001fed23 = t819;
    *(uint8_t*)0x7fff001fed22 = t820;
    *(uint8_t*)0x7fff001fed21 = t821;
    *(uint64_t*)0x7fff001fed20 = v12527;

    // 0x1815e73da: movzx ebx, bl
    *(bytes<0>*)<sym> = t822;
    *(bytes<0>*)<sym> = t823;

    // 0x1815e73e7: mov qword ptr [rsp + 0x38], r15
    *(uint8_t*)0x7fff001fed3f = t824;
    *(uint8_t*)0x7fff001fed3e = t825;
    *(uint8_t*)0x7fff001fed3d = t826;
    *(uint8_t*)0x7fff001fed3c = t827;
    *(uint8_t*)0x7fff001fed3b = t828;
    *(uint8_t*)0x7fff001fed3a = t829;
    *(uint8_t*)0x7fff001fed39 = t830;
    *(uint64_t*)0x7fff001fed38 = v12759;

    // 0x1815e7406: mov qword ptr [rsp + 0x28], rsi
    *(uint8_t*)0x7fff001fed2f = t831;
    *(uint8_t*)0x7fff001fed2e = t832;
    *(uint8_t*)0x7fff001fed2d = t833;
    *(uint8_t*)0x7fff001fed2c = t834;
    *(uint8_t*)0x7fff001fed2b = t835;
    *(uint8_t*)0x7fff001fed2a = t836;
    *(uint8_t*)0x7fff001fed29 = t837;
    *(uint64_t*)0x7fff001fed28 = v12784;

    // 0x1815e7419: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed37 = t838;
    *(uint8_t*)0x7fff001fed36 = t839;
    *(uint8_t*)0x7fff001fed35 = t840;
    *(uint8_t*)0x7fff001fed34 = t841;
    *(uint8_t*)0x7fff001fed33 = t842;
    *(uint8_t*)0x7fff001fed32 = t843;
    *(uint8_t*)0x7fff001fed31 = t844;
    *(uint64_t*)0x7fff001fed30 = v12815;

    // 0x1815e7422: cmp rsi, r9
    *(bytes<0>*)<sym> = t845;

    // 0x1815e7425: adc r10d, r8d
    *(bytes<0>*)<sym> = t846;

    // 0x1815e751f: mov edi, dword ptr [rsp + 0x14]
    *(bytes<0>*)<sym> = t807;

    // 0x1815e7529: mov r15d, ebx
    *(bytes<0>*)<sym> = t847;

    // 0x1815e754e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fed40 = v13193;

    // 0x1815e7568: mov ebx, eax
    *(bytes<0>*)<sym> = t848;

    // 0x1815e7572: mov dword ptr [rsp + 8], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1815e758f: mov eax, ecx
    *(bytes<0>*)<sym> = t849;

    // 0x1815e7594: mov r8d, eax
    *(bytes<0>*)<sym> = t850;

    // 0x1815e759d: mov eax, r14d
    *(bytes<0>*)<sym> = t851;

    // 0x1815e75cf: mov eax, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x1815e75e5: cmp r9, qword ptr [rsp + 0x28]
    *(bytes<0>*)<sym> = t853;

    // 0x1815e75f3: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = t854;
    *(uint8_t*)0x7fff001fee46 = t855;
    *(uint8_t*)0x7fff001fee45 = t856;
    *(uint8_t*)0x7fff001fee44 = t857;
    *(uint8_t*)0x7fff001fee43 = t858;
    *(uint8_t*)0x7fff001fee42 = t859;
    *(uint8_t*)0x7fff001fee41 = t860;
    *(uint64_t*)0x7fff001fee40 = v13436;

    // 0x1815e75fb: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t861;
    *(uint8_t*)0x7fff001fee7e = t862;
    *(uint8_t*)0x7fff001fee7d = t863;
    *(uint8_t*)0x7fff001fee7c = t864;
    *(uint8_t*)0x7fff001fee7b = t865;
    *(uint8_t*)0x7fff001fee7a = t866;
    *(uint8_t*)0x7fff001fee79 = t867;
    *(uint64_t*)0x7fff001fee78 = v13449;

    // 0x1815e75ff: mov qword ptr [r14 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t868;
    *(uint8_t*)0x7fff001feebe = t869;
    *(uint8_t*)0x7fff001feebd = t870;
    *(uint8_t*)0x7fff001feebc = t871;
    *(uint8_t*)0x7fff001feebb = t872;
    *(uint8_t*)0x7fff001feeba = t873;
    *(uint8_t*)0x7fff001feeb9 = t874;
    *(uint64_t*)0x7fff001feeb8 = v13018;

    // 0x1815e7603: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t875;
    *(uint8_t*)0x7fff001feec6 = t876;
    *(uint8_t*)0x7fff001feec5 = t877;
    *(uint8_t*)0x7fff001feec4 = t878;
    *(uint8_t*)0x7fff001feec3 = t879;
    *(uint8_t*)0x7fff001feec2 = t880;
    *(uint8_t*)0x7fff001feec1 = t881;
    *(uint64_t*)0x7fff001feec0 = v13042;

    // 0x1815e760a: mov qword ptr [r14 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t882;
    *(uint8_t*)0x7fff001fefb6 = t883;
    *(uint8_t*)0x7fff001fefb5 = t884;
    *(uint8_t*)0x7fff001fefb4 = t885;
    *(uint8_t*)0x7fff001fefb3 = t886;
    *(uint8_t*)0x7fff001fefb2 = t887;
    *(uint8_t*)0x7fff001fefb1 = t888;
    *(uint64_t*)0x7fff001fefb0 = v13094;

    // 0x1815e7611: adc edx, dword ptr [rsp + 0x30]
    *(bytes<0>*)<sym> = t889;

    // 0x1815e763a: and r10d, dword ptr [rsp + 0x14]
    *(bytes<0>*)<sym> = t890;

    // 0x1815e763f: mov edx, dword ptr [rsp + 0x54]
    *(bytes<0>*)<sym> = t796;

    // 0x1815e76a8: mov byte ptr [r14 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefdf = t891;

    // 0x1815e76af: mov dword ptr [r14 + 0x199], ecx
    *(uint8_t*)0x7fff001fefdc = t892;
    *(uint8_t*)0x7fff001fefdb = t893;
    *(uint8_t*)0x7fff001fefda = t894;
    *(uint8_t*)0x7fff001fefd9 = t895;
    *(uint32_t*)0x7fff001fefd9 = t896;

    // 0x1815e76ba: mov word ptr [r14 + 0x19d], cx
    *(uint8_t*)0x7fff001fefde = t897;
    *(uint8_t*)0x7fff001fefdd = t898;
    *(uint16_t*)0x7fff001fefdd = t899;

    // 0x1815e7704: mov eax, ebx
    *(bytes<0>*)<sym> = t900;

    // 0x1815e770a: mov esi, eax
    *(bytes<0>*)<sym> = t901;

    // 0x1815e7783: mov eax, ebx
    *(bytes<0>*)<sym> = t902;

    // 0x1815e7835: mov dword ptr [r14 + 0x1a9], esi
    *(uint32_t*)0x7fff001fefe9 = 0x3eec9d90;

    // 0x1815e7840: mov word ptr [r14 + 0x1ad], si
    *(uint16_t*)0x7fff001fefed = 0x7820;

    // 0x1815e7861: mov eax, esi
    *(bytes<0>*)<sym> = t903;

    // 0x1815e786e: add edx, eax
    *(bytes<0>*)<sym> = t904;

    // 0x1815e788e: mov byte ptr [r14 + 0x1b7], cl
    *(uint8_t*)0x7fff001feff7 = t905;
    *(uint8_t*)0x7fff001feff7 = t905;

    // 0x1815e7899: mov word ptr [r14 + 0x1b5], si
    *(uint8_t*)0x7fff001feff6 = t906;
    *(uint8_t*)0x7fff001feff5 = t907;
    *(uint16_t*)0x7fff001feff5 = t908;

    // 0x1815e78a1: mov dword ptr [r14 + 0x1b1], eax
    *(uint8_t*)0x7fff001feff4 = t909;
    *(uint8_t*)0x7fff001feff3 = t910;
    *(uint8_t*)0x7fff001feff2 = t911;
    *(uint8_t*)0x7fff001feff1 = t912;
    *(uint32_t*)0x7fff001feff1 = t913;

    // 0x180005480: push r15
    *(uint8_t*)0x7fff001feff7 = t914;
    *(uint8_t*)0x7fff001feff6 = t915;
    *(uint8_t*)0x7fff001feff5 = t916;
    *(uint8_t*)0x7fff001feff4 = t917;
    *(uint8_t*)0x7fff001feff3 = t918;
    *(uint8_t*)0x7fff001feff2 = t919;
    *(uint8_t*)0x7fff001feff1 = t920;
    *(uint64_t*)0x7fff001feff0 = v14600;

    // 0x180005482: push r14
    *(uint8_t*)0x7fff001fefef = t921;
    *(uint8_t*)0x7fff001fefee = t922;
    *(uint8_t*)0x7fff001fefed = t923;
    *(uint8_t*)0x7fff001fefec = t924;
    *(uint8_t*)0x7fff001fefeb = t925;
    *(uint8_t*)0x7fff001fefea = t926;
    *(uint64_t*)0x7fff001fefe8 = v14604;

    // 0x180005484: push r13
    *(uint8_t*)0x7fff001fefe7 = t927;
    *(uint8_t*)0x7fff001fefe6 = t928;
    *(uint8_t*)0x7fff001fefe5 = t929;
    *(uint8_t*)0x7fff001fefe4 = t930;
    *(uint8_t*)0x7fff001fefe3 = t931;
    *(uint8_t*)0x7fff001fefe2 = t932;
    *(uint8_t*)0x7fff001fefe1 = t933;
    *(uint64_t*)0x7fff001fefe0 = v14624;

    // 0x180005486: push r12
    *(uint64_t*)0x7fff001fefd8 = v14614;

    // 0x180005488: push rsi
    *(uint8_t*)0x7fff001fefd7 = t934;
    *(uint8_t*)0x7fff001fefd6 = t935;
    *(uint8_t*)0x7fff001fefd5 = t936;
    *(uint8_t*)0x7fff001fefd4 = t937;
    *(uint8_t*)0x7fff001fefd3 = t938;
    *(uint8_t*)0x7fff001fefd2 = t939;
    *(uint8_t*)0x7fff001fefd1 = t940;
    *(uint64_t*)0x7fff001fefd0 = v14620;

    // 0x180005489: push rdi
    *(uint8_t*)0x7fff001fefcf = t941;
    *(uint8_t*)0x7fff001fefce = t942;
    *(uint8_t*)0x7fff001fefcd = t943;
    *(uint8_t*)0x7fff001fefcc = t944;
    *(uint8_t*)0x7fff001fefcb = t945;
    *(uint8_t*)0x7fff001fefca = t946;
    *(uint8_t*)0x7fff001fefc9 = t947;
    *(uint64_t*)0x7fff001fefc8 = v14578;

    // 0x18000548a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t948;
    *(uint8_t*)0x7fff001fefc6 = t949;
    *(uint8_t*)0x7fff001fefc5 = t950;
    *(uint8_t*)0x7fff001fefc4 = t951;
    *(uint8_t*)0x7fff001fefc3 = t952;
    *(uint8_t*)0x7fff001fefc2 = t953;
    *(uint8_t*)0x7fff001fefc1 = t954;
    *(uint64_t*)0x7fff001fefc0 = v14634;

    // 0x18000548b: push rbx
    *(uint8_t*)0x7fff001fefbf = t955;
    *(uint8_t*)0x7fff001fefbe = t956;
    *(uint8_t*)0x7fff001fefbd = t957;
    *(uint8_t*)0x7fff001fefbc = t958;
    *(uint8_t*)0x7fff001fefbb = t959;
    *(uint8_t*)0x7fff001fefba = t960;
    *(uint8_t*)0x7fff001fefb9 = t961;
    *(uint64_t*)0x7fff001fefb8 = v14612;

    // 0x180005690: mov qword ptr [rsi + 0x10], rdi
    *(uint8_t*)0x17 = t962;
    *(uint8_t*)0x16 = t963;
    *(uint8_t*)0x15 = t964;
    *(uint8_t*)0x14 = t965;
    *(uint8_t*)0x13 = t966;
    *(uint8_t*)0x12 = t967;
    *(uint8_t*)0x11 = t968;
    *(uint64_t*)0x10 = v14760;

    // 0x18000569b: cmp qword ptr [rsi + 0x18], r13
    *(bytes<0>*)<sym> = t969;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t970;
    *(uint8_t*)0x7fff001fee4e = t971;
    *(uint8_t*)0x7fff001fee4d = t972;
    *(uint8_t*)0x7fff001fee4c = t973;
    *(uint8_t*)0x7fff001fee4b = t974;
    *(uint8_t*)0x7fff001fee4a = t975;
    *(uint8_t*)0x7fff001fee49 = t976;
    *(uint64_t*)0x7fff001fee48 = v14884;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v14801;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v14953;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t977;
    *(uint8_t*)0x7fff001fee7e = t978;
    *(uint8_t*)0x7fff001fee7d = t979;
    *(uint8_t*)0x7fff001fee7c = t980;
    *(uint8_t*)0x7fff001fee7b = t981;
    *(uint8_t*)0x7fff001fee7a = t982;
    *(uint8_t*)0x7fff001fee79 = t983;
    *(uint64_t*)0x7fff001fee78 = v14770;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v14967;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t984;
    *(uint8_t*)0x7fff001fee26 = t985;
    *(uint8_t*)0x7fff001fee25 = t986;
    *(uint8_t*)0x7fff001fee24 = t987;
    *(uint8_t*)0x7fff001fee23 = t988;
    *(uint8_t*)0x7fff001fee22 = t989;
    *(uint8_t*)0x7fff001fee21 = t990;
    *(uint64_t*)0x7fff001fee20 = v14878;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v15078;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t991;
    *(uint8_t*)0x7fff001feebe = t992;
    *(uint8_t*)0x7fff001feebd = t993;
    *(uint8_t*)0x7fff001feebc = t994;
    *(uint8_t*)0x7fff001feebb = t995;
    *(uint8_t*)0x7fff001feeba = t996;
    *(uint8_t*)0x7fff001feeb9 = t997;
    *(uint64_t*)0x7fff001feeb8 = v14785;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v14766;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v14596;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t998;
    *(uint8_t*)0x7fff001feee6 = t999;
    *(uint8_t*)0x7fff001feee5 = t1000;
    *(uint8_t*)0x7fff001feee4 = t1001;
    *(uint8_t*)0x7fff001feee3 = t1002;
    *(uint8_t*)0x7fff001feee2 = t1003;
    *(uint8_t*)0x7fff001feee1 = t1004;
    *(uint64_t*)0x7fff001feee0 = v14899;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t1005;
    *(uint8_t*)0x7fff001feefe = t1006;
    *(uint8_t*)0x7fff001feefd = t1007;
    *(uint8_t*)0x7fff001feefc = t1008;
    *(uint8_t*)0x7fff001feefb = t1009;
    *(uint8_t*)0x7fff001feefa = t1010;
    *(uint8_t*)0x7fff001feef9 = t1011;
    *(uint64_t*)0x7fff001feef8 = v14896;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15094;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v15242;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v14606;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t1012;
    *(uint8_t*)0x7fff001fef36 = t1013;
    *(uint8_t*)0x7fff001fef35 = t1014;
    *(uint8_t*)0x7fff001fef34 = t1015;
    *(uint8_t*)0x7fff001fef33 = t1016;
    *(uint8_t*)0x7fff001fef32 = t1017;
    *(uint8_t*)0x7fff001fef31 = t1018;
    *(uint64_t*)0x7fff001fef30 = v15091;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v14890;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1019;
    *(uint8_t*)0x7fff001fef66 = t1020;
    *(uint8_t*)0x7fff001fef65 = t1021;
    *(uint8_t*)0x7fff001fef64 = t1022;
    *(uint8_t*)0x7fff001fef63 = t1023;
    *(uint8_t*)0x7fff001fef62 = t1024;
    *(uint8_t*)0x7fff001fef61 = t1025;
    *(uint64_t*)0x7fff001fef60 = v14887;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1026;
    *(uint8_t*)0x7fff001fef7e = t1027;
    *(uint8_t*)0x7fff001fef7d = t1028;
    *(uint8_t*)0x7fff001fef7c = t1029;
    *(uint8_t*)0x7fff001fef7b = t1030;
    *(uint8_t*)0x7fff001fef7a = t1031;
    *(uint8_t*)0x7fff001fef79 = t1032;
    *(uint64_t*)0x7fff001fef78 = v14893;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v15255;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1033;
    *(uint8_t*)0x7fff001fefbe = t1034;
    *(uint8_t*)0x7fff001fefbd = t1035;
    *(uint8_t*)0x7fff001fefbc = t1036;
    *(uint8_t*)0x7fff001fefbb = t1037;
    *(uint8_t*)0x7fff001fefba = t1038;
    *(uint8_t*)0x7fff001fefb9 = t1039;
    *(uint64_t*)0x7fff001fefb8 = v14881;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v14638;

    // 0x1803aa2f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15521;

    // 0x18022a925: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15554;

    // 0x18022a933: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15573;

    // 0x18022a948: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15588;

    // 0x181142aac: push rbp
    *(uint8_t*)0x7fff001fee37 = t1033;
    *(uint8_t*)0x7fff001fee36 = t1034;
    *(uint8_t*)0x7fff001fee35 = t1035;
    *(uint8_t*)0x7fff001fee34 = t1036;
    *(uint8_t*)0x7fff001fee33 = t1037;
    *(uint8_t*)0x7fff001fee32 = t1038;
    *(uint8_t*)0x7fff001fee31 = t1039;
    *(uint64_t*)0x7fff001fee30 = v14881;

    // 0x181142abb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf3 = 0x5;
    *(uint8_t*)0x7fff001fedf2 = 0x7f;
    *(uint8_t*)0x7fff001fedf1 = 0x19;
    *(uint64_t*)0x7fff001fedf0 = v15649;

    // 0x181142b0f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd9356e1e223e36b2;

    // 0x181142b41: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t1040;
    *(uint8_t*)0x7fff001fed1e = t1041;
    *(uint8_t*)0x7fff001fed1d = t1042;
    *(uint8_t*)0x7fff001fed1c = t1043;
    *(uint8_t*)0x7fff001fed1b = t1044;
    *(uint8_t*)0x7fff001fed1a = t1045;
    *(uint8_t*)0x7fff001fed19 = t1046;
    *(uint64_t*)0x7fff001fed18 = v15761;

    // 0x181142b50: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v15782;

    // 0x181142b6e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v15517;

    // 0x181142b7f: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t1047;
    *(uint8_t*)0x7fff001fed06 = t1048;
    *(uint8_t*)0x7fff001fed05 = t1049;
    *(uint8_t*)0x7fff001fed04 = t1050;
    *(uint8_t*)0x7fff001fed03 = t1051;
    *(uint8_t*)0x7fff001fed02 = t1052;
    *(uint8_t*)0x7fff001fed01 = t1053;
    *(uint64_t*)0x7fff001fed00 = v15843;

    // 0x181142b8e: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v15856;

    // 0x181142b9d: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t1054;
    *(uint8_t*)0x7fff001fecee = t1055;
    *(uint8_t*)0x7fff001feced = t1056;
    *(uint8_t*)0x7fff001fecec = t1057;
    *(uint8_t*)0x7fff001feceb = t1058;
    *(uint8_t*)0x7fff001fecea = t1059;
    *(uint8_t*)0x7fff001fece9 = t1060;
    *(uint64_t*)0x7fff001fece8 = v15869;

    // 0x181142bac: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee13 = 0xfe;
    *(uint8_t*)0x7fff001fee12 = 0xfe;
    *(uint8_t*)0x7fff001fee11 = 0xfe;
    *(uint64_t*)0x7fff001fee10 = v15882;

    // 0x181142bd6: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v15903;

    // 0x181142bfa: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v15948;

    // 0x181142c35: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v16010;

    // 0x181142c69: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t1061;
    *(uint8_t*)0x7fff001fed3e = t1062;
    *(uint8_t*)0x7fff001fed3d = t1063;
    *(uint8_t*)0x7fff001fed3c = t1064;
    *(uint8_t*)0x7fff001fed3b = t1065;
    *(uint8_t*)0x7fff001fed3a = t1066;
    *(uint8_t*)0x7fff001fed39 = t1067;
    *(uint64_t*)0x7fff001fed38 = v15897;

    // 0x181142c81: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v16095;

    // 0x181142c95: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v15664;

    // 0x181142cd8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v16192;

    // 0x181142d90: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v16255;

    // 0x181142e0a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x86fe6c22c11a7ac5;

    // 0x181142e3b: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16612;

    // 0x181142e7f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16698;

    // 0x181142ea7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcd14eeb511ee716d;

    // 0x181142eb1: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v16754;

    // 0x181142ef3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3972b7e983dc872c;

    // 0x181142efd: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181142f0d: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v15895;

    // 0x181142f39: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v15719;

    // 0x181142f53: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x72545546e0fd23d0;

    // 0x181142f5a: mov dword ptr [rbp - 0x5c], r14d
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x181142f8a: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v17026;

    // 0x181143006: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18114300c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v17185;

    // 0x181143026: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x208254782e7231cf;

    // 0x181143030: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17231;

    // 0x181143072: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x242eeabc8df8bc5;

    // 0x18114307b: mov dword ptr [rbp - 0x64], esi
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1811430c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x26175b74fd78fbd;

    // 0x1811430cb: mov dword ptr [rbp - 4], edi
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1811430fd: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v17485;

    // 0x181143121: mov dword ptr [rbp - 0x54], eax
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x181143126: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v17542;

    // 0x18114313e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8b063d7d0a923fc0;

    // 0x1811431a6: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v17560;

    // 0x1811431ad: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v17521;

    // 0x1811431c4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v17740;

    // 0x1811431cc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v17753;

    // 0x1811431e3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9ee4c15ed9f810e8;

    // 0x1811431ed: mov dword ptr [rbp - 0x58], r10d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18114322d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1a91b76c90fa3d84;

    // 0x181143237: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v17878;

    // 0x181143248: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v17123;

    // 0x18114327a: mov dword ptr [rbp - 0x4c], ebx
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18114328c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7370fa9b5386aad;

    // 0x181143293: mov dword ptr [rbp - 0x44], edi
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1811432c5: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v18064;

    // 0x181143348: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181143356: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v18233;

    // 0x18114336d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc35f86ea33b45504;

    // 0x181143377: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v18281;

    // 0x1811433b6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x815edbd6fd92128b;

    // 0x1811433bc: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x181143403: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa1c21c23bbc177db;

    // 0x181143444: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v18515;

    // 0x181143452: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v18541;

    // 0x1811434aa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18643;

    // 0x1811434b4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18669;

    // 0x181143524: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v18677;

    // 0x181143528: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t1068;
    *(uint8_t*)0x7fff001fee7e = t1069;
    *(uint8_t*)0x7fff001fee7d = t1070;
    *(uint8_t*)0x7fff001fee7c = t1071;
    *(uint8_t*)0x7fff001fee7b = t1072;
    *(uint8_t*)0x7fff001fee7a = t1073;
    *(uint8_t*)0x7fff001fee79 = t1074;
    *(uint64_t*)0x7fff001fee78 = v18792;

    // 0x181143555: cmp rdi, rsi
    *(bytes<0>*)<sym> = v18847;

    // 0x181143574: mov qword ptr [r12 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v18905;

    // 0x1811435a1: cmp edi, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811435a8: cmp rsi, r8
    *(bytes<0>*)<sym> = v18937;

    // 0x1811435ca: mov qword ptr [r12 + 0x80], rcx
    *(uint64_t*)0x7fff001feec0 = v19034;

    // 0x1811435e3: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001feee0 = v19067;

    // 0x181143600: mov qword ptr [r12 + 0xc8], rcx
    *(uint64_t*)0x7fff001fef08 = v19102;

    // 0x181143615: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v19135;

    // 0x181143644: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v19191;

    // 0x181143659: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19222;

    // 0x18114379c: mov dword ptr [rbx + 0x199], r15d
    *(uint32_t*)0x7fff001fefd9 = 0x1803e09;

    // 0x1811437a7: mov word ptr [rbx + 0x19d], r15w
    *(uint16_t*)0x7fff001fefdd = 0x0;

    // 0x181143832: mov dword ptr [rbx + 0x1a1], esi
    *(uint32_t*)0x7fff001fefe1 = 0xd09cabc8;

    // 0x18114383c: mov word ptr [rbx + 0x1a5], si
    *(uint16_t*)0x7fff001fefe5 = 0x1d53;

    // 0x18114388a: mov qword ptr [rbx + 0x1a9], rcx
    *(uint64_t*)0x7fff001fefe9 = v19984;

    // 0x18040132e: call 0x180206620
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x180401333;

    // 0x180206620: push r15
    *(uint64_t*)0x7fff001feff0 = v20257;

    // 0x180206622: push r14
    *(uint8_t*)0x7fff001fefef = t1075;
    *(uint8_t*)0x7fff001fefee = t1076;
    *(uint8_t*)0x7fff001fefed = t1077;
    *(uint8_t*)0x7fff001fefec = t1078;
    *(uint8_t*)0x7fff001fefeb = t1079;
    *(uint8_t*)0x7fff001fefea = t1080;
    *(uint64_t*)0x7fff001fefe8 = v20261;

    // 0x180206624: push r13
    *(uint8_t*)0x7fff001fefe7 = t1081;
    *(uint8_t*)0x7fff001fefe6 = t1082;
    *(uint8_t*)0x7fff001fefe5 = t1083;
    *(uint8_t*)0x7fff001fefe4 = t1084;
    *(uint8_t*)0x7fff001fefe3 = t1085;
    *(uint8_t*)0x7fff001fefe2 = t1086;
    *(uint8_t*)0x7fff001fefe1 = t1087;
    *(uint64_t*)0x7fff001fefe0 = v20281;

    // 0x180206626: push r12
    *(uint64_t*)0x7fff001fefd8 = v20271;

    // 0x180206628: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1088;
    *(uint8_t*)0x7fff001fefd6 = t1089;
    *(uint8_t*)0x7fff001fefd5 = t1090;
    *(uint8_t*)0x7fff001fefd4 = t1091;
    *(uint8_t*)0x7fff001fefd3 = t1092;
    *(uint8_t*)0x7fff001fefd2 = t1093;
    *(uint8_t*)0x7fff001fefd1 = t1094;
    *(uint64_t*)0x7fff001fefd0 = v20277;

    // 0x180206629: push rdi
    *(uint8_t*)0x7fff001fefcf = t1095;
    *(uint8_t*)0x7fff001fefce = t1096;
    *(uint8_t*)0x7fff001fefcd = t1097;
    *(uint8_t*)0x7fff001fefcc = t1098;
    *(uint8_t*)0x7fff001fefcb = t1099;
    *(uint8_t*)0x7fff001fefca = t1100;
    *(uint8_t*)0x7fff001fefc9 = t1101;
    *(uint64_t*)0x7fff001fefc8 = v20235;

    // 0x18020662a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1102;
    *(uint8_t*)0x7fff001fefc6 = t1103;
    *(uint8_t*)0x7fff001fefc5 = t1104;
    *(uint8_t*)0x7fff001fefc4 = t1105;
    *(uint8_t*)0x7fff001fefc3 = t1106;
    *(uint8_t*)0x7fff001fefc2 = t1107;
    *(uint8_t*)0x7fff001fefc1 = t1108;
    *(uint64_t*)0x7fff001fefc0 = v20291;

    // 0x18020662b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1109;
    *(uint8_t*)0x7fff001fefbe = t1110;
    *(uint8_t*)0x7fff001fefbd = t1111;
    *(uint8_t*)0x7fff001fefbc = t1112;
    *(uint8_t*)0x7fff001fefbb = t1113;
    *(uint8_t*)0x7fff001fefba = t1114;
    *(uint8_t*)0x7fff001fefb9 = t1115;
    *(uint64_t*)0x7fff001fefb8 = v20269;

    // 0x180206645: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001fef58 = v20249;

    // 0x180206677: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef47 = t1116;
    *(uint8_t*)0x7fff001fef46 = t1117;
    *(uint8_t*)0x7fff001fef45 = t1118;
    *(uint8_t*)0x7fff001fef44 = t1119;
    *(uint8_t*)0x7fff001fef43 = t1120;
    *(uint8_t*)0x7fff001fef42 = t1121;
    *(uint8_t*)0x7fff001fef41 = t1122;
    *(uint64_t*)0x7fff001fef40 = v20241;

    // 0x180206683: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040133b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x180401340;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1123;
    *(uint8_t*)0x7fff001fee4e = t1124;
    *(uint8_t*)0x7fff001fee4d = t1125;
    *(uint8_t*)0x7fff001fee4c = t1126;
    *(uint8_t*)0x7fff001fee4b = t1127;
    *(uint8_t*)0x7fff001fee4a = t1128;
    *(uint8_t*)0x7fff001fee49 = t1129;
    *(uint64_t*)0x7fff001fee48 = v20549;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v20529;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20618;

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
    *(uint8_t*)0x7fff001fee7f = t1116;
    *(uint8_t*)0x7fff001fee7e = t1117;
    *(uint8_t*)0x7fff001fee7d = t1118;
    *(uint8_t*)0x7fff001fee7c = t1119;
    *(uint8_t*)0x7fff001fee7b = t1120;
    *(uint8_t*)0x7fff001fee7a = t1121;
    *(uint8_t*)0x7fff001fee79 = t1122;
    *(uint64_t*)0x7fff001fee78 = v20241;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20632;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1130;
    *(uint8_t*)0x7fff001fee26 = t1131;
    *(uint8_t*)0x7fff001fee25 = t1132;
    *(uint8_t*)0x7fff001fee24 = t1133;
    *(uint8_t*)0x7fff001fee23 = t1134;
    *(uint8_t*)0x7fff001fee22 = t1135;
    *(uint8_t*)0x7fff001fee21 = t1136;
    *(uint64_t*)0x7fff001fee20 = v20543;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v20743;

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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v20487;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v20251;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20466;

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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v20564;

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
    *(uint8_t*)0x7fff001feeff = t1137;
    *(uint8_t*)0x7fff001feefe = t1138;
    *(uint8_t*)0x7fff001feefd = t1139;
    *(uint8_t*)0x7fff001feefc = t1140;
    *(uint8_t*)0x7fff001feefb = t1141;
    *(uint8_t*)0x7fff001feefa = t1142;
    *(uint8_t*)0x7fff001feef9 = t1143;
    *(uint64_t*)0x7fff001feef8 = v20561;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v20759;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v20907;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v20263;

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
    *(uint8_t*)0x7fff001fef37 = t1144;
    *(uint8_t*)0x7fff001fef36 = t1145;
    *(uint8_t*)0x7fff001fef35 = t1146;
    *(uint8_t*)0x7fff001fef34 = t1147;
    *(uint8_t*)0x7fff001fef33 = t1148;
    *(uint8_t*)0x7fff001fef32 = t1149;
    *(uint8_t*)0x7fff001fef31 = t1150;
    *(uint64_t*)0x7fff001fef30 = v20756;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v20555;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1151;
    *(uint8_t*)0x7fff001fef66 = t1152;
    *(uint8_t*)0x7fff001fef65 = t1153;
    *(uint8_t*)0x7fff001fef64 = t1154;
    *(uint8_t*)0x7fff001fef63 = t1155;
    *(uint8_t*)0x7fff001fef62 = t1156;
    *(uint8_t*)0x7fff001fef61 = t1157;
    *(uint64_t*)0x7fff001fef60 = v20552;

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
    *(uint8_t*)0x7fff001fef7f = t1158;
    *(uint8_t*)0x7fff001fef7e = t1159;
    *(uint8_t*)0x7fff001fef7d = t1160;
    *(uint8_t*)0x7fff001fef7c = t1161;
    *(uint8_t*)0x7fff001fef7b = t1162;
    *(uint8_t*)0x7fff001fef7a = t1163;
    *(uint8_t*)0x7fff001fef79 = t1164;
    *(uint64_t*)0x7fff001fef78 = v20558;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20920;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1165;
    *(uint8_t*)0x7fff001fefbe = t1166;
    *(uint8_t*)0x7fff001fefbd = t1167;
    *(uint8_t*)0x7fff001fefbc = t1168;
    *(uint8_t*)0x7fff001fefbb = t1169;
    *(uint8_t*)0x7fff001fefba = t1170;
    *(uint8_t*)0x7fff001fefb9 = t1171;
    *(uint64_t*)0x7fff001fefb8 = v20546;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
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
    *(uint64_t*)0x7fff001fefd0 = v20496;

    // 0x18040134a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21186;

    // 0x18112ef71: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x74;
    *(uint8_t*)0x7fff001fee46 = 0x61;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0xab;
    *(uint8_t*)0x7fff001fee43 = 0x2c;
    *(uint8_t*)0x7fff001fee42 = 0x38;
    *(uint8_t*)0x7fff001fee41 = 0xde;
    *(uint64_t*)0x7fff001fee40 = v21219;

    // 0x18112ef7f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x79;
    *(uint8_t*)0x7fff001fefde = 0x58;
    *(uint8_t*)0x7fff001fefdd = 0x59;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint8_t*)0x7fff001fefdb = 0x21;
    *(uint8_t*)0x7fff001fefda = 0x8e;
    *(uint8_t*)0x7fff001fefd9 = 0xc3;
    *(uint64_t*)0x7fff001fefd8 = v21238;

    // 0x18112ef91: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc0;
    *(uint8_t*)0x7fff001fefe6 = 0x93;
    *(uint8_t*)0x7fff001fefe5 = 0x5a;
    *(uint8_t*)0x7fff001fefe4 = 0x18;
    *(uint8_t*)0x7fff001fefe3 = 0x43;
    *(uint8_t*)0x7fff001fefe2 = 0x1c;
    *(uint8_t*)0x7fff001fefe1 = 0xf7;
    *(uint64_t*)0x7fff001fefe0 = v21251;

    // 0x18112efa3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xce;
    *(uint8_t*)0x7fff001fefee = 0xe8;
    *(uint8_t*)0x7fff001fefed = 0xc;
    *(uint8_t*)0x7fff001fefec = 0x63;
    *(uint8_t*)0x7fff001fefeb = 0x9d;
    *(uint8_t*)0x7fff001fefea = 0xc1;
    *(uint64_t*)0x7fff001fefe8 = v21264;

    // 0x18112efb8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x6c;
    *(uint8_t*)0x7fff001feff6 = 0x36;
    *(uint8_t*)0x7fff001feff5 = 0x1;
    *(uint8_t*)0x7fff001feff4 = 0xd2;
    *(uint8_t*)0x7fff001feff3 = 0xa2;
    *(uint8_t*)0x7fff001feff2 = 0x34;
    *(uint8_t*)0x7fff001feff1 = 0x2;
    *(uint64_t*)0x7fff001feff0 = v21279;

    // 0x18167dda1: push rbp
    *(uint8_t*)0x7fff001fee37 = t1165;
    *(uint8_t*)0x7fff001fee36 = t1166;
    *(uint8_t*)0x7fff001fee35 = t1167;
    *(uint8_t*)0x7fff001fee34 = t1168;
    *(uint8_t*)0x7fff001fee33 = t1169;
    *(uint8_t*)0x7fff001fee32 = t1170;
    *(uint8_t*)0x7fff001fee31 = t1171;
    *(uint64_t*)0x7fff001fee30 = v20546;

    // 0x18167ddb4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21340;

    // 0x18167deda: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x80a5ebce00dd8a60;

    // 0x18167def2: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xd97a39e0c18c4968;

    // 0x18167def8: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x18167df08: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x86d6979d126450c;

    // 0x18167df0f: mov dword ptr [rbp - 8], r8d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x18167df20: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x86d6979d126450b;

    // 0x18167df2a: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21748;

    // 0x18167df69: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v21182;

    // 0x18167df74: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x74;
    *(uint8_t*)0x7fff001fed5e = 0x61;
    *(uint8_t*)0x7fff001fed5d = 0x7a;
    *(uint8_t*)0x7fff001fed5c = 0xab;
    *(uint8_t*)0x7fff001fed5b = 0x2c;
    *(uint8_t*)0x7fff001fed5a = 0x38;
    *(uint8_t*)0x7fff001fed59 = 0xde;
    *(uint64_t*)0x7fff001fed58 = v21856;

    // 0x18167df80: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21869;

    // 0x18167df89: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1172;
    *(uint8_t*)0x7fff001fee06 = t1173;
    *(uint8_t*)0x7fff001fee05 = t1174;
    *(uint8_t*)0x7fff001fee04 = t1175;
    *(uint8_t*)0x7fff001fee03 = t1176;
    *(uint8_t*)0x7fff001fee02 = t1177;
    *(uint8_t*)0x7fff001fee01 = t1178;
    *(uint64_t*)0x7fff001fee00 = v21882;

    // 0x18167df92: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v21895;

    // 0x18167df9e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21908;

    // 0x18167dfad: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21921;

    // 0x18167dfc4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v21936;

    // 0x18167dfd3: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t1179;
    *(uint8_t*)0x7fff001fedee = t1180;
    *(uint8_t*)0x7fff001feded = t1181;
    *(uint8_t*)0x7fff001fedec = t1182;
    *(uint8_t*)0x7fff001fedeb = t1183;
    *(uint8_t*)0x7fff001fedea = t1184;
    *(uint8_t*)0x7fff001fede9 = t1185;
    *(uint64_t*)0x7fff001fede8 = v21949;

    // 0x18167dfdf: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x79;
    *(uint8_t*)0x7fff001fed7e = 0x58;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0xea;
    *(uint8_t*)0x7fff001fed7b = 0x21;
    *(uint8_t*)0x7fff001fed7a = 0x8e;
    *(uint8_t*)0x7fff001fed79 = 0xc3;
    *(uint64_t*)0x7fff001fed78 = v21962;

    // 0x18167e000: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x243 = 0x0;
    *(uint8_t*)0x242 = 0x0;
    *(uint8_t*)0x241 = 0x0;
    *(uint8_t*)0x240 = 0x0;
    *(uint32_t*)0x240 = 0x0;

    // 0x18167e039: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22037;

    // 0x18167e091: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v22130;

    // 0x18167e09c: mov dword ptr [rbp - 0xa4], r15d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18167e0a9: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18167e0cd: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22218;

    // 0x18167e118: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t1186;
    *(uint8_t*)0x7fff001fed1e = t1187;
    *(uint8_t*)0x7fff001fed1d = t1188;
    *(uint8_t*)0x7fff001fed1c = t1189;
    *(uint8_t*)0x7fff001fed1b = t1190;
    *(uint8_t*)0x7fff001fed1a = t1191;
    *(uint8_t*)0x7fff001fed19 = t1192;
    *(uint64_t*)0x7fff001fed18 = v22292;

    // 0x18167e129: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0x36;
    *(uint8_t*)0x7fff001fee1d = 0x1;
    *(uint8_t*)0x7fff001fee1c = 0xd2;
    *(uint8_t*)0x7fff001fee1b = 0xa2;
    *(uint8_t*)0x7fff001fee1a = 0x34;
    *(uint8_t*)0x7fff001fee19 = 0x2;
    *(uint64_t*)0x7fff001fee18 = v21746;

    // 0x18167e160: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v22186;

    // 0x18167e171: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xec;
    *(uint64_t*)0x7fff001fede0 = v22409;

    // 0x18167e17c: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xec;
    *(uint64_t*)0x7fff001fedc8 = v22432;

    // 0x18167e187: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22459;

    // 0x18167e1b4: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22514;

    // 0x18167e269: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x2c;
    *(uint8_t*)0x7fff001fecee = 0xca;
    *(uint8_t*)0x7fff001feced = 0xf4;
    *(uint8_t*)0x7fff001fecec = 0xf7;
    *(uint8_t*)0x7fff001feceb = 0xf0;
    *(uint8_t*)0x7fff001fecea = 0xd0;
    *(uint8_t*)0x7fff001fece9 = 0x74;
    *(uint64_t*)0x7fff001fece8 = v22727;

    // 0x18167e288: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18167e2c6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x34abcc53e545de18;

    // 0x18167e2cc: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x18167e336: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22970;

    // 0x18167e359: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23006;

    // 0x18167e36e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf7f5581cf849ac86;

    // 0x18167e3ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaf5c030b0403693b;

    // 0x18167e3e4: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18167e3fe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x10d1a01cf7449f74;

    // 0x18167e407: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x18167e439: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xc1;
    *(uint8_t*)0x7fff001fecfe = 0x4b;
    *(uint8_t*)0x7fff001fecfd = 0x75;
    *(uint8_t*)0x7fff001fecfc = 0x55;
    *(uint8_t*)0x7fff001fecfb = 0xcb;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0x94;
    *(uint64_t*)0x7fff001fecf8 = v23278;

    // 0x18167e45c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23326;

    // 0x18167e471: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23358;

    // 0x18167e4fc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v23521;

    // 0x18167e516: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb19a2746ba82d74a;

    // 0x18167e51f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23562;

    // 0x18167e55e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x46ba85d0a5b6f5a;

    // 0x18167e566: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x18167e5af: cmp r13, rax
    *(bytes<0>*)<sym> = 0xcd0ac5e4f8407e0a;

    // 0x18167e5b8: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18167e5ea: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x42;
    *(uint8_t*)0x7fff001fed0e = 0x3c;
    *(uint8_t*)0x7fff001fed0d = 0xcd;
    *(uint8_t*)0x7fff001fed0c = 0xa7;
    *(uint8_t*)0x7fff001fed0b = 0xd5;
    *(uint8_t*)0x7fff001fed0a = 0x3c;
    *(uint8_t*)0x7fff001fed09 = 0x9e;
    *(uint64_t*)0x7fff001fed08 = v23814;

    // 0x18167e66f: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x18167e678: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23983;

    // 0x18167e692: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdc411c0de55a884;

    // 0x18167e69a: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;
```
