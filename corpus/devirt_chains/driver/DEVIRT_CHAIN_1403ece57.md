# Devirtualized pseudocode — chain driver_1403ece57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ece57` |
| seed | `0xfc746d62fb0f8435` |
| insns_emulated | `4000` |
| expected_insns | `2082` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25448` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1970 |
| raw mem_writes | 5575 |
| stmts after lifting | 3987 |
| constant-only writes before fold | 2190 |
| constant-only writes after fold  | 2190 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1560 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2544a
```

## CSE common sub-expressions

```
    t1 = (v3019 * v3017)
    t2 = (v3036 & v3025)
    t3 = (v3021 >> 0x29)
    t4 = zext<?>(v3080)
    t5 = (v3081 << 0x29)
    t6 = (v3089 | v3038)
    t7 = (v3105 ^ v3103)
    t8 = (v3107 * v3103)
    t9 = (v3118 >> 0x3c)
   t10 = (v3127 >> 0x20)
   t11 = (v3129 >> (zext<64>(extract<7:0>(v3120)) & 0x3f))
   t12 = (v3136 ^ v3114)
   t13 = (v3143 * v3103)
   t14 = (v3156 ^ v3154)
   t15 = (v3158 * v3154)
   t16 = (v3169 >> 0x3c)
   t17 = (v3178 >> 0x20)
   t18 = (v3180 >> (zext<64>(extract<7:0>(v3171)) & 0x3f))
   t19 = (v3187 ^ v3165)
   t20 = (v3194 * v3154)
   t21 = (v3201 ^ v3150)
   t22 = (v3214 ^ v3212)
   t23 = (v3216 * v3212)
   t24 = (v3227 >> 0x3c)
   t25 = (v3247 >> 0x20)
   t26 = (v3249 >> (zext<64>(extract<7:0>(v3229)) & 0x3f))
   t27 = (v3263 ^ v3205)
   t28 = (v3256 ^ v3223)
   t29 = (v3272 * v3212)
   t30 = (v3279 ^ v3150)
   t31 = (v3290 ^ v3283)
   t32 = (v3292 | v3265)
   t33 = concat(0x0, ((v3311 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3315)
   t35 = (v3096 ^ v3325)
   t36 = (v3327 * v3325)
   t37 = (v3338 >> 0x3c)
   t38 = (v3347 >> 0x20)
   t39 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
   t40 = (v3356 ^ v3334)
   t41 = (v3363 * v3325)
   t42 = (v3370 ^ v3150)
   t43 = concat(0x0, ((v3396 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3400)
   t45 = (v3433 ^ v3017)
   t46 = zext<?>(v3461)
   t47 = (v2927 * v3441)
   t48 = (v3473 & v3475)
   t49 = (v3484 & v3475)
   t50 = (v3469 >> 0x29)
   t51 = zext<?>(v3508)
   t52 = (v3509 << 0x29)
   t53 = (v3517 | v3486)
   t54 = (v3533 ^ v3531)
   t55 = (v3535 * v3531)
   t56 = (v3546 >> 0x3c)
   t57 = (v3555 >> 0x20)
   t58 = (v3557 >> (zext<64>(extract<7:0>(v3548)) & 0x3f))
   t59 = (v3564 ^ v3542)
   t60 = (v3580 ^ v3578)
   t61 = (v3582 * v3578)
   t62 = (v3593 >> 0x3c)
   t63 = (v3602 >> 0x20)
   t64 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t65 = (v3571 * v3531)
   t66 = (v3611 ^ v3589)
   t67 = (v3622 * v3578)
   t68 = (v3629 ^ v3618)
   t69 = concat(0x0, ((v3648 == 1) ? 0x1 : 0x0))
   t70 = (v3658 ^ v3656)
   t71 = (v3660 * v3656)
   t72 = (v3671 >> 0x3c)
   t73 = (v3680 >> 0x20)
   t74 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t75 = (v3689 ^ v3667)
   t76 = (v3696 * v3656)
   t77 = (v3703 ^ v3618)
   t78 = concat(extract<63:8>(v3707), ((v3722 == 1) ? 0x1 : 0x0))
   t79 = (v3524 ^ v3730)
   t80 = (v3732 * v3730)
   t81 = (v3743 >> 0x3c)
   t82 = (v3752 >> 0x20)
   t83 = (v3754 >> (zext<64>(extract<7:0>(v3745)) & 0x3f))
   t84 = (v3761 ^ v3739)
   t85 = (v3768 * v3730)
   t86 = (v3775 ^ v3618)
   t87 = zext<?>(v3786)
   t88 = concat(extract<63:8>(v3787), (((v3722 == 1) ? 0x1 : 0x0) & ((v3648 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, ((v3804 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v3818)
   t91 = zext<?>(v3821)
   t92 = zext<?>(v3829)
   t93 = (v3889 * v3837)
   t94 = (v3881 + v3891)
   t95 = (v5485 * v5316)
   t96 = (v5503 + v5511)
   t97 = (v5601 - v5583)
   t98 = (v5614 + v5667)
   t99 = (v5705 + v5686)
  t100 = (v5462 * v2403)
  t101 = (v5842 * v3830)
  t102 = (v5876 + v5850)
  t103 = (v6176 - v6145)
  t104 = (v6186 + v6252)
  t105 = (v6722 * v6718)
  t106 = (v6710 + v6724)
  t107 = (v6740 * v6720)
  t108 = (v6747 - v6736)
  t109 = (v6771 * v6720)
  t110 = (v6777 * v6779)
  t111 = (v6781 + v6763)
  t112 = (v6773 - v6763)
  t113 = (v6724 - v6763)
  t114 = (v6785 + v6811)
  t115 = (v6801 - v6811)
  t116 = zext<?>(v6889)
  t117 = concat(extract<63:8>(v6890), (((v3804 == 1) ? 0x1 : 0x0) & ((v3648 == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v6890), ((((v3804 == 1) ? 0x1 : 0x0) & ((v3648 == 1) ? 0x1 : 0x0)) & ((v3722 == 1) ? 0x1 : 0x0)))
  t119 = zext<?>(v6906)
  t120 = (v6911 & v6909)
  t121 = zext<?>(v6921)
  t122 = (v6913 | v6922)
  t123 = (v6779 * v6935)
  t124 = (v6946 * v6935)
  t125 = (v6942 + v6881)
  t126 = (v6948 + v6881)
  t127 = (v7004 * v7006)
  t128 = (v7012 * v7006)
  t129 = (v7008 + v7018)
  t130 = (v7028 + v7018)
  t131 = (v7014 + v7018)
  t132 = (v7020 - v7046)
  t133 = (v7056 - v7046)
  t134 = (v7038 - v7046)
  t135 = (v7058 - v7084)
  t136 = (v7030 - v7084)
  t137 = (v7066 - v7084)
  t138 = (v7076 + v7084)
  t139 = (v7170 + v7162)
  t140 = (v7203 - v7196)
  t141 = (v7255 + v7205)
  t142 = (v7257 - v7383)
  t143 = (v7511 - v6256)
  t144 = (v7501 & v7551)
  t145 = (v7490 >> 0x29)
  t146 = zext<?>(v7583)
  t147 = zext<?>(v7599)
  t148 = zext<?>(v7623)
  t149 = (v7624 << 0x29)
  t150 = (v7655 * v7657)
  t151 = (v7657 - v7639)
  t152 = (v7659 - v7639)
  t153 = (v7693 - v7689)
  t154 = (v7713 + v7639)
  t155 = zext<?>(v7793)
  t156 = concat(extract<63:8>(v7794), (((v3396 == 1) ? 0x1 : 0x0) & v3322))
  t157 = zext<?>(v7803)
  t158 = concat(extract<63:8>(v7804), ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920))
  t159 = concat(extract<63:8>(v7806), (v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)))
  t160 = zext<?>(v7823)
  t161 = concat(extract<63:8>(v7824), ((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)))
  t162 = concat(extract<63:8>(v7804), (((~(v7836) & ~(v7840)) == 1) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v7824), (((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)) & 0x7))
  t164 = zext<?>(v7859)
  t165 = concat(extract<63:8>(v7860), ((((~(v7836) & ~(v7840)) == 1) ? 0x1 : 0x0) - zext<?>(v7853)))
  t166 = zext<?>(v7870)
  t167 = concat(extract<63:8>(v7871), (extract<7:0>((v7862 * 0x8)) | (((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)) & 0x7)))
  t168 = concat(extract<63:8>(v7721), (((~(v7882) & ~(v7886)) == 1) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v7871), ((extract<7:0>((v7862 * 0x8)) | (((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)) & 0x7)) & 0x3f))
  t170 = concat(extract<63:8>(v7721), ((((~(v7882) & ~(v7886)) == 1) ? 0x1 : 0x0) << 0x6))
  t171 = concat(extract<63:8>(v7871), (((extract<7:0>((v7862 * 0x8)) | (((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)) & 0x7)) & 0x3f) - ((((~(v7882) & ~(v7886)) == 1) ? 0x1 : 0x0) << 0x6)))
  t172 = zext<?>(v7985)
  t173 = (v7729 * v7988)
  t174 = (v8023 * v7988)
  t175 = (v8101 - v8094)
  t176 = (v8111 + v8103)
  t177 = (v8136 + v8130)
  t178 = (v8196 * v8198)
  t179 = (v8271 * v6053)
  t180 = (v8277 + v8279)
  t181 = (v8273 + v8279)
  t182 = (v8297 - v8299)
  t183 = (v8289 - v8299)
  t184 = (v8317 + v8299)
  t185 = (v8381 + v8373)
  t186 = (v9322 ^ v9320)
  t187 = (v9324 * v9320)
  t188 = (v9335 >> 0x3c)
  t189 = (v9344 >> 0x20)
  t190 = (v9346 >> (zext<64>(extract<7:0>(v9337)) & 0x3f))
  t191 = (v9353 ^ v9331)
  t192 = (v9369 ^ v9367)
  t193 = (v9371 * v9367)
  t194 = (v9382 >> 0x3c)
  t195 = (v9391 >> 0x20)
  t196 = (v9393 >> (zext<64>(extract<7:0>(v9384)) & 0x3f))
  t197 = (v9360 * v9320)
  t198 = (v9400 ^ v9378)
  t199 = (v9411 * v9367)
  t200 = (v9407 ^ v9418)
  t201 = (v9431 ^ v9429)
  t202 = (v9444 * v9429)
  t203 = (v9455 >> 0x3c)
  t204 = (v9464 >> 0x20)
  t205 = (v9466 >> (zext<64>(extract<7:0>(v9457)) & 0x3f))
  t206 = (v9480 ^ v9422)
  t207 = (v9473 ^ v9451)
  t208 = (v9489 * v9429)
  t209 = (v9496 ^ v9418)
  t210 = (v9518 ^ v9511)
  t211 = (v9520 | v9482)
  t212 = concat(extract<63:8>(v9451), ((v9556 == 1) ? 0x1 : 0x0))
  t213 = (v9318 ^ v9560)
  t214 = (v9562 * v9560)
  t215 = (v9573 >> 0x3c)
  t216 = (v9582 >> 0x20)
  t217 = (v9584 >> (zext<64>(extract<7:0>(v9575)) & 0x3f))
  t218 = (v9591 ^ v9569)
  t219 = (v9598 * v9560)
  t220 = concat(extract<63:8>(v9451), 0x0)
  t221 = (v9605 ^ v9418)
  t222 = concat(0x0, ((v9638 == 1) ? 0x1 : 0x0))
  t223 = (v10500 >> 0x25)
  t224 = (v10521 & v10579)
  t225 = (v10554 >> 0x26)
  t226 = zext<?>(v10610)
  t227 = (v10523 & v10579)
  t228 = (v10634 << 0x26)
  t229 = (v10642 | v10619)
  t230 = (v10669 - v10667)
  t231 = (v10679 + v10671)
  t232 = (v10759 * v10746)
  t233 = (v10767 ^ v10765)
  t234 = (v10769 * v10765)
  t235 = (v10780 >> 0x3c)
  t236 = (v10789 >> 0x20)
  t237 = (v10791 >> (zext<64>(extract<7:0>(v10782)) & 0x3f))
  t238 = (v10798 ^ v10776)
  t239 = (v10817 * v10765)
  t240 = (v10830 ^ v10828)
  t241 = (v10832 * v10828)
  t242 = (v10843 >> 0x3c)
  t243 = (v10852 >> 0x20)
  t244 = (v10854 >> (zext<64>(extract<7:0>(v10845)) & 0x3f))
  t245 = (v10861 ^ v10839)
  t246 = (v10868 * v10828)
  t247 = (v10824 ^ v10875)
  t248 = (v10888 ^ v10886)
  t249 = (v10890 * v10886)
  t250 = (v10901 >> 0x3c)
  t251 = (v10910 >> 0x20)
  t252 = (v10912 >> (zext<64>(extract<7:0>(v10903)) & 0x3f))
  t253 = (v10926 + v10879)
  t254 = (v10919 ^ v10897)
  t255 = (v10936 * v10886)
  t256 = (v10943 ^ v10875)
  t257 = (v10956 ^ v10954)
  t258 = (v10969 * v10954)
  t259 = (v10980 >> 0x3c)
  t260 = (v10989 >> 0x20)
  t261 = (v10991 >> (zext<64>(extract<7:0>(v10982)) & 0x3f))
  t262 = (v11005 ^ v10947)
  t263 = (v10998 ^ v10976)
  t264 = (v11014 * v10954)
  t265 = (v11021 ^ v10875)
  t266 = (v11032 ^ v11025)
  t267 = (v11034 | v11007)
  t268 = concat(0x0, ((v11053 == 1) ? 0x1 : 0x0))
  t269 = (v10761 ^ v11227)
  t270 = (v11229 * v11227)
  t271 = (v11240 >> 0x3c)
  t272 = (v11249 >> 0x20)
  t273 = (v11251 >> (zext<64>(extract<7:0>(v11242)) & 0x3f))
  t274 = (v11258 ^ v11236)
  t275 = (v11278 * v11227)
  t276 = (v11285 ^ v10875)
  t277 = concat(0x0, ((v11304 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v11310)
  t279 = (v10928 * v11311)
  t280 = (v11355 - v11327)
  t281 = (v11477 - v11469)
  t282 = (v11487 + v11479)
  t283 = (v11499 ^ v11497)
  t284 = (v11501 * v11497)
  t285 = (v11512 >> 0x3c)
  t286 = (v11521 >> 0x20)
  t287 = (v11523 >> (zext<64>(extract<7:0>(v11514)) & 0x3f))
  t288 = (v11530 ^ v11508)
  t289 = (v11549 * v11497)
  t290 = (v11556 ^ v9418)
  t291 = (v11578 - v11541)
  t292 = (v11592 - v11541)
  t293 = (v11650 + v11602)
  t294 = (v11692 - v11541)
  t295 = (v11718 - v11684)
  t296 = (v11740 + v11732)
  t297 = (v11684 + v11055)
  t298 = (v11758 + v11772)
  t299 = (v11827 * v11068)
  t300 = (v11833 * v11311)
  t301 = (v11866 - v11856)
  t302 = (v11881 + v11873)
  t303 = (v11068 - v11856)
  t304 = (v11933 ^ v10746)
  t305 = (v11942 - v11856)
  t306 = (v11963 * v11935)
  t307 = (v11965 - v11856)
  t308 = (v12095 * v12097)
  t309 = (v12099 - v12103)
  t310 = (v12105 * v11311)
  t311 = (v12113 + v12103)
  t312 = (v12125 * v12097)
  t313 = (v12131 * v12097)
  t314 = (v12097 - v12117)
  t315 = (v12127 - v12117)
  t316 = (v12133 - v12117)
  t317 = (v12363 & v12373)
  t318 = (v12398 >> 0x28)
  t319 = zext<?>(v12409)
  t320 = zext<?>(v12425)
  t321 = zext<?>(v12449)
  t322 = (v12450 << 0x28)
  t323 = (v12352 - v12465)
  t324 = (v12492 * v12485)
  t325 = (v12500 + v12465)
  t326 = (v12523 - v12465)
  t327 = (v12525 * v12485)
  t328 = (v12533 + v12465)
  t329 = (v12556 * v12558)
  t330 = (v12719 * v12472)
  t331 = (v12746 - v12731)
  t332 = (v12764 * v12766)
  t333 = (v12766 - v12756)
  t334 = (v12768 - v12756)
  t335 = concat(extract<63:8>(v12836), 0x0)
  t336 = (v12472 * v12978)
  t337 = (v13002 - v12998)
  t338 = (v12978 - v13022)
  t339 = (v13004 - v12998)
  t340 = (v13072 - v12998)
  t341 = (v13344 + v11560)
  t342 = (v13399 * v13401)
  t343 = (v13407 * v13401)
  t344 = (v13413 + v13409)
  t345 = (v13435 + v13427)
  t346 = (v13457 + v13449)
  t347 = (v13479 + v13471)
  t348 = (v13493 + v13501)
  t349 = (v13503 + 0x94e6e)
  t350 = (v13403 + v13358)
  t351 = (v13571 + v13563)
  t352 = (v13573 + v11782)
  t353 = (v13755 * v13753)
  t354 = (v13761 >> 0x20)
  t355 = (v13770 >> 0x3c)
  t356 = (v13763 >> (zext<64>(extract<7:0>(v13772)) & 0x3f))
  t357 = (v13779 ^ v13757)
  t358 = (v13788 * v13753)
  t359 = (v13795 ^ v13749)
  t360 = (v13751 << 0x30)
  t361 = (v13806 | v13645)
  t362 = (v13820 * v13799)
  t363 = -(v13822)
  t364 = (v13838 * v13799)
  t365 = (v13844 ^ v13749)
  t366 = (v13846 ^ v13840)
  t367 = (v13860 * v13799)
  t368 = (v13866 - v13862)
  t369 = extract<63:56>(v2048)
  t370 = extract<55:48>(v2048)
  t371 = extract<47:40>(v2048)
  t372 = extract<39:32>(v2048)
  t373 = extract<31:24>(v2048)
  t374 = extract<23:16>(v2048)
  t375 = extract<15:8>(v2048)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2051)
  t405 = extract<55:48>(v2051)
  t406 = extract<47:40>(v2051)
  t407 = extract<39:32>(v2051)
  t408 = extract<31:24>(v2051)
  t409 = extract<23:16>(v2051)
  t410 = extract<15:8>(v2051)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2057)
  t426 = extract<55:48>(v2057)
  t427 = extract<47:40>(v2057)
  t428 = extract<39:32>(v2057)
  t429 = extract<31:24>(v2057)
  t430 = extract<23:16>(v2057)
  t431 = extract<15:8>(v2057)
  t432 = extract<63:56>(v2403)
  t433 = extract<55:48>(v2403)
  t434 = extract<47:40>(v2403)
  t435 = extract<39:32>(v2403)
  t436 = extract<31:24>(v2403)
  t437 = extract<23:16>(v2403)
  t438 = extract<15:8>(v2403)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = (extract<31:0>(v3045) + zext<?>(v3074))
  t454 = extract<31:0>(v3313)
  t455 = ((v3311 == 1) ? 0x1 : 0x0)
  t456 = (v3374 - v3381)
  t457 = extract<31:0>(v3398)
  t458 = extract<63:56>(v3441)
  t459 = extract<55:48>(v3441)
  t460 = extract<47:40>(v3441)
  t461 = extract<39:32>(v3441)
  t462 = extract<31:24>(v3441)
  t463 = extract<23:16>(v3441)
  t464 = extract<15:8>(v3441)
  t465 = (v3315 & v3400)
  t466 = extract<31:0>(v3493)
  t467 = (v3633 - v3640)
  t468 = ((v3648 == 1) ? 0x1 : 0x0)
  t469 = (v3707 - v3714)
  t470 = ((v3722 == 1) ? 0x1 : 0x0)
  t471 = extract<31:0>(v3724)
  t472 = (v3779 - v3796)
  t473 = ((v3804 == 1) ? 0x1 : 0x0)
  t474 = extract<31:0>(v3808)
  t475 = (((v3722 == 1) ? 0x1 : 0x0) & ((v3648 == 1) ? 0x1 : 0x0))
  t476 = zext<?>(v3817)
  t477 = (v3818 & extract<31:0>(v3808))
  t478 = (v3821 | v3461)
  t479 = extract<63:56>(v3830)
  t480 = extract<55:48>(v3830)
  t481 = extract<47:40>(v3830)
  t482 = extract<39:32>(v3830)
  t483 = extract<31:24>(v3829)
  t484 = extract<23:16>(v3829)
  t485 = extract<15:8>(v3829)
  t486 = extract<63:56>(v5601)
  t487 = extract<55:48>(v5601)
  t488 = extract<47:40>(v5601)
  t489 = extract<39:32>(v5601)
  t490 = extract<31:24>(v5601)
  t491 = extract<23:16>(v5601)
  t492 = extract<15:8>(v5601)
  t493 = extract<63:56>(v5614)
  t494 = extract<55:48>(v5614)
  t495 = extract<47:40>(v5614)
  t496 = extract<39:32>(v5614)
  t497 = extract<31:24>(v5614)
  t498 = extract<23:16>(v5614)
  t499 = extract<15:8>(v5614)
  t500 = extract<63:56>(v5707)
  t501 = extract<55:48>(v5707)
  t502 = extract<47:40>(v5707)
  t503 = extract<39:32>(v5707)
  t504 = extract<31:24>(v5707)
  t505 = extract<23:16>(v5707)
  t506 = extract<15:8>(v5707)
  t507 = extract<63:56>(v5726)
  t508 = extract<55:48>(v5726)
  t509 = extract<47:40>(v5726)
  t510 = extract<39:32>(v5726)
  t511 = extract<31:24>(v5726)
  t512 = extract<23:16>(v5726)
  t513 = extract<15:8>(v5726)
  t514 = extract<63:56>(v5962)
  t515 = extract<55:48>(v5962)
  t516 = extract<47:40>(v5962)
  t517 = extract<39:32>(v5962)
  t518 = extract<31:24>(v5962)
  t519 = extract<23:16>(v5962)
  t520 = extract<15:8>(v5962)
  t521 = extract<63:56>(v5975)
  t522 = extract<55:48>(v5975)
  t523 = extract<47:40>(v5975)
  t524 = extract<39:32>(v5975)
  t525 = extract<31:24>(v5975)
  t526 = extract<23:16>(v5975)
  t527 = extract<15:8>(v5975)
  t528 = extract<63:56>(v5988)
  t529 = extract<55:48>(v5988)
  t530 = extract<47:40>(v5988)
  t531 = extract<39:32>(v5988)
  t532 = extract<31:24>(v5988)
  t533 = extract<23:16>(v5988)
  t534 = extract<15:8>(v5988)
  t535 = extract<63:56>(v6001)
  t536 = extract<55:48>(v6001)
  t537 = extract<47:40>(v6001)
  t538 = extract<39:32>(v6001)
  t539 = extract<31:24>(v6001)
  t540 = extract<23:16>(v6001)
  t541 = extract<15:8>(v6001)
  t542 = extract<63:56>(v6027)
  t543 = extract<55:48>(v6027)
  t544 = extract<47:40>(v6027)
  t545 = extract<39:32>(v6027)
  t546 = extract<31:24>(v6027)
  t547 = extract<23:16>(v6027)
  t548 = extract<15:8>(v6027)
  t549 = extract<63:56>(v6053)
  t550 = extract<55:48>(v6053)
  t551 = extract<47:40>(v6053)
  t552 = extract<39:32>(v6053)
  t553 = extract<31:24>(v6053)
  t554 = extract<23:16>(v6053)
  t555 = extract<15:8>(v6053)
  t556 = extract<63:56>(v6178)
  t557 = extract<55:48>(v6178)
  t558 = extract<47:40>(v6178)
  t559 = extract<39:32>(v6178)
  t560 = extract<31:24>(v6178)
  t561 = extract<23:16>(v6178)
  t562 = extract<15:8>(v6178)
  t563 = extract<63:56>(v6256)
  t564 = extract<55:48>(v6256)
  t565 = extract<47:40>(v6256)
  t566 = extract<39:32>(v6256)
  t567 = extract<31:24>(v6256)
  t568 = extract<23:16>(v6256)
  t569 = extract<15:8>(v6256)
  t570 = extract<31:0>(v6899)
  t571 = ((((v3804 == 1) ? 0x1 : 0x0) & ((v3648 == 1) ? 0x1 : 0x0)) & ((v3722 == 1) ? 0x1 : 0x0))
  t572 = zext<?>(v6920)
  t573 = extract<63:56>(v6922)
  t574 = extract<55:48>(v6922)
  t575 = extract<47:40>(v6922)
  t576 = extract<39:32>(v6922)
  t577 = extract<31:24>(v6921)
  t578 = extract<23:16>(v6921)
  t579 = extract<15:8>(v6921)
  t580 = extract<63:56>(v7513)
  t581 = extract<55:48>(v7513)
  t582 = extract<47:40>(v7513)
  t583 = extract<39:32>(v7513)
  t584 = extract<31:24>(v7513)
  t585 = extract<23:16>(v7513)
  t586 = extract<15:8>(v7513)
  t587 = extract<31:0>(v7574)
  t588 = (extract<31:0>(v7574) + zext<?>(v7593))
  t589 = (v7599 - (v7583 + zext<?>(v7617)))
  t590 = extract<31:0>(v7796)
  t591 = extract<31:0>(v7815)
  t592 = ((((v3396 == 1) ? 0x1 : 0x0) & v3322) - (v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)))
  t593 = ((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - (((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)) & 0x7))
  t594 = extract<31:0>(v7842)
  t595 = extract<31:0>((v7862 * 0x8))
  t596 = (((((~(v7836) & ~(v7840)) == 1) ? 0x1 : 0x0) - zext<?>(v7853)) - (((~(v7836) & ~(v7840)) == 1) ? 0x1 : 0x0))
  t597 = extract<63:56>(v6996)
  t598 = extract<55:48>(v6996)
  t599 = extract<47:40>(v6996)
  t600 = extract<39:32>(v6996)
  t601 = extract<31:24>(v6996)
  t602 = extract<23:16>(v6996)
  t603 = extract<15:8>(v6996)
  t604 = extract<63:56>(v7184)
  t605 = extract<55:48>(v7184)
  t606 = extract<47:40>(v7184)
  t607 = extract<39:32>(v7184)
  t608 = extract<31:24>(v7184)
  t609 = extract<23:16>(v7184)
  t610 = extract<15:8>(v7184)
  t611 = extract<63:56>(v7721)
  t612 = extract<55:48>(v7721)
  t613 = extract<47:40>(v7721)
  t614 = extract<39:32>(v7721)
  t615 = extract<31:24>(v7721)
  t616 = extract<23:16>(v7721)
  t617 = extract<15:8>(v7721)
  t618 = (((extract<7:0>((v7862 * 0x8)) | (((v6920 + (((v3396 == 1) ? 0x1 : 0x0) & v3322)) - ((((v3396 == 1) ? 0x1 : 0x0) & v3322) & v6920)) & 0x7)) & 0x3f) - ((((~(v7882) & ~(v7886)) == 1) ? 0x1 : 0x0) << 0x6))
  t619 = zext<?>(v7984)
  t620 = extract<63:56>(v8144)
  t621 = extract<55:48>(v8144)
  t622 = extract<47:40>(v8144)
  t623 = extract<39:32>(v8144)
  t624 = extract<31:24>(v8144)
  t625 = extract<23:16>(v8144)
  t626 = extract<15:8>(v8144)
  t627 = extract<63:56>(v8208)
  t628 = extract<55:48>(v8208)
  t629 = extract<47:40>(v8208)
  t630 = extract<39:32>(v8208)
  t631 = extract<31:24>(v8208)
  t632 = extract<23:16>(v8208)
  t633 = extract<15:8>(v8208)
  t634 = extract<63:56>(v8258)
  t635 = extract<55:48>(v8258)
  t636 = extract<47:40>(v8258)
  t637 = extract<39:32>(v8258)
  t638 = extract<31:24>(v8258)
  t639 = extract<23:16>(v8258)
  t640 = extract<15:8>(v8258)
  t641 = extract<63:56>(v8395)
  t642 = extract<55:48>(v8395)
  t643 = extract<47:40>(v8395)
  t644 = extract<39:32>(v8395)
  t645 = extract<31:24>(v8395)
  t646 = extract<23:16>(v8395)
  t647 = extract<15:8>(v8395)
  t648 = extract<63:56>(v8709)
  t649 = extract<55:48>(v8709)
  t650 = extract<47:40>(v8709)
  t651 = extract<39:32>(v8709)
  t652 = extract<31:24>(v8709)
  t653 = extract<23:16>(v8709)
  t654 = extract<15:8>(v8709)
  t655 = extract<63:56>(v9318)
  t656 = extract<55:48>(v9318)
  t657 = extract<47:40>(v9318)
  t658 = extract<39:32>(v9318)
  t659 = extract<31:24>(v9318)
  t660 = extract<23:16>(v9318)
  t661 = extract<15:8>(v9318)
  t662 = extract<63:56>(v9418)
  t663 = extract<55:48>(v9418)
  t664 = extract<47:40>(v9418)
  t665 = extract<39:32>(v9418)
  t666 = extract<31:24>(v9418)
  t667 = extract<23:16>(v9418)
  t668 = extract<15:8>(v9418)
  t669 = (v9616 - v9623)
  t670 = (extract<31:0>(v10595) + zext<?>(v10604))
  t671 = extract<63:56>(v10649)
  t672 = extract<55:48>(v10649)
  t673 = extract<47:40>(v10649)
  t674 = extract<39:32>(v10649)
  t675 = extract<31:24>(v10649)
  t676 = extract<23:16>(v10649)
  t677 = extract<15:8>(v10649)
  t678 = extract<63:56>(v10746)
  t679 = extract<55:48>(v10746)
  t680 = extract<47:40>(v10746)
  t681 = extract<39:32>(v10746)
  t682 = extract<31:24>(v10746)
  t683 = extract<23:16>(v10746)
  t684 = extract<15:8>(v10746)
  t685 = extract<63:56>(v10761)
  t686 = extract<55:48>(v10761)
  t687 = extract<47:40>(v10761)
  t688 = extract<39:32>(v10761)
  t689 = extract<31:24>(v10761)
  t690 = extract<23:16>(v10761)
  t691 = extract<15:8>(v10761)
  t692 = extract<63:56>(v11070)
  t693 = extract<55:48>(v11070)
  t694 = extract<47:40>(v11070)
  t695 = extract<39:32>(v11070)
  t696 = extract<31:24>(v11070)
  t697 = extract<23:16>(v11070)
  t698 = extract<15:8>(v11070)
  t699 = extract<63:56>(v11096)
  t700 = extract<55:48>(v11096)
  t701 = extract<47:40>(v11096)
  t702 = extract<39:32>(v11096)
  t703 = extract<31:24>(v11096)
  t704 = extract<23:16>(v11096)
  t705 = extract<15:8>(v11096)
  t706 = extract<63:56>(v11109)
  t707 = extract<55:48>(v11109)
  t708 = extract<47:40>(v11109)
  t709 = extract<39:32>(v11109)
  t710 = extract<31:24>(v11109)
  t711 = extract<23:16>(v11109)
  t712 = extract<15:8>(v11109)
  t713 = extract<63:56>(v11122)
  t714 = extract<55:48>(v11122)
  t715 = extract<47:40>(v11122)
  t716 = extract<39:32>(v11122)
  t717 = extract<31:24>(v11122)
  t718 = extract<23:16>(v11122)
  t719 = extract<15:8>(v11122)
  t720 = (v11289 - v11296)
  t721 = (extract<31:0>(v11308) & extract<31:0>(v11225))
  t722 = extract<63:56>(v11560)
  t723 = extract<55:48>(v11560)
  t724 = extract<47:40>(v11560)
  t725 = extract<39:32>(v11560)
  t726 = extract<31:24>(v11560)
  t727 = extract<23:16>(v11560)
  t728 = extract<15:8>(v11560)
  t729 = extract<63:56>(v11782)
  t730 = extract<55:48>(v11782)
  t731 = extract<47:40>(v11782)
  t732 = extract<39:32>(v11782)
  t733 = extract<31:24>(v11782)
  t734 = extract<23:16>(v11782)
  t735 = extract<15:8>(v11782)
  t736 = extract<63:56>(v11311)
  t737 = extract<55:48>(v11311)
  t738 = extract<47:40>(v11311)
  t739 = extract<39:32>(v11311)
  t740 = extract<31:24>(v11310)
  t741 = extract<23:16>(v11310)
  t742 = extract<15:8>(v11310)
  t743 = extract<63:56>(v11935)
  t744 = extract<55:48>(v11935)
  t745 = extract<47:40>(v11935)
  t746 = extract<39:32>(v11935)
  t747 = extract<31:24>(v11935)
  t748 = extract<23:16>(v11935)
  t749 = extract<15:8>(v11935)
  t750 = extract<63:56>(v12071)
  t751 = extract<55:48>(v12071)
  t752 = extract<47:40>(v12071)
  t753 = extract<39:32>(v12071)
  t754 = extract<31:24>(v12071)
  t755 = extract<23:16>(v12071)
  t756 = extract<15:8>(v12071)
  t757 = extract<63:56>(v12063)
  t758 = extract<55:48>(v12063)
  t759 = extract<47:40>(v12063)
  t760 = extract<39:32>(v12063)
  t761 = extract<31:24>(v12063)
  t762 = extract<23:16>(v12063)
  t763 = extract<15:8>(v12063)
  t764 = extract<63:56>(v12253)
  t765 = extract<55:48>(v12253)
  t766 = extract<47:40>(v12253)
  t767 = extract<39:32>(v12253)
  t768 = extract<31:24>(v12253)
  t769 = extract<23:16>(v12253)
  t770 = extract<15:8>(v12253)
  t771 = extract<31:0>(v12400)
  t772 = (extract<31:0>(v12400) + zext<?>(v12419))
  t773 = (v12425 - (v12409 + zext<?>(v12443)))
  t774 = extract<63:56>(v12504)
  t775 = extract<55:48>(v12504)
  t776 = extract<47:40>(v12504)
  t777 = extract<39:32>(v12504)
  t778 = extract<31:24>(v12504)
  t779 = extract<23:16>(v12504)
  t780 = extract<15:8>(v12504)
  t781 = extract<63:56>(v12537)
  t782 = extract<55:48>(v12537)
  t783 = extract<47:40>(v12537)
  t784 = extract<39:32>(v12537)
  t785 = extract<31:24>(v12537)
  t786 = extract<23:16>(v12537)
  t787 = extract<15:8>(v12537)
  t788 = extract<63:56>(v12836)
  t789 = extract<55:48>(v12836)
  t790 = extract<47:40>(v12836)
  t791 = extract<39:32>(v12836)
  t792 = extract<31:24>(v12836)
  t793 = extract<23:16>(v12836)
  t794 = extract<15:8>(v12836)
  t795 = extract<63:56>(v13134)
  t796 = extract<55:48>(v13134)
  t797 = extract<47:40>(v13134)
  t798 = extract<39:32>(v13134)
  t799 = extract<31:24>(v13134)
  t800 = extract<23:16>(v13134)
  t801 = extract<15:8>(v13134)
  t802 = extract<63:56>(v13635)
  t803 = extract<55:48>(v13635)
  t804 = extract<47:40>(v13635)
  t805 = extract<39:32>(v13635)
  t806 = extract<31:24>(v13635)
  t807 = extract<23:16>(v13635)
  t808 = extract<15:8>(v13635)
  t809 = extract<63:56>(v13667)
  t810 = extract<55:48>(v13667)
  t811 = extract<47:40>(v13667)
  t812 = extract<39:32>(v13667)
  t813 = extract<31:24>(v13667)
  t814 = extract<23:16>(v13667)
  t815 = extract<15:8>(v13667)
  t816 = extract<63:56>(v13665)
  t817 = extract<55:48>(v13665)
  t818 = extract<47:40>(v13665)
  t819 = extract<39:32>(v13665)
  t820 = extract<31:24>(v13665)
  t821 = extract<23:16>(v13665)
  t822 = extract<15:8>(v13665)
  t823 = extract<7:0>(v13813)
  t824 = (0x2 * extract<7:0>(v13813))
  t825 = (0x3 * extract<7:0>(v13813))
  t826 = (0x4 * extract<7:0>(v13813))
  t827 = (0x5 * extract<7:0>(v13813))
  t828 = (0x6 * extract<7:0>(v13813))
  t829 = (0x7 * extract<7:0>(v13813))
  t830 = (0x8 * extract<7:0>(v13813))
  t831 = (0x9 * extract<7:0>(v13813))
  t832 = (0xa * extract<7:0>(v13813))
  t833 = (0xb * extract<7:0>(v13813))
  t834 = (0xc * extract<7:0>(v13813))
  t835 = (0xd * extract<7:0>(v13813))
  t836 = (0xe * extract<7:0>(v13813))
  t837 = (0xf * extract<7:0>(v13813))
  t838 = (0x10 * extract<7:0>(v13813))
  t839 = (0x11 * extract<7:0>(v13813))
  t840 = (0x12 * extract<7:0>(v13813))
  t841 = (0x13 * extract<7:0>(v13813))
  t842 = (0x14 * extract<7:0>(v13813))
  t843 = (0x15 * extract<7:0>(v13813))
  t844 = (0x16 * extract<7:0>(v13813))
  t845 = (0x17 * extract<7:0>(v13813))
  t846 = (0x18 * extract<7:0>(v13813))
  t847 = (0x19 * extract<7:0>(v13813))
  t848 = (0x1a * extract<7:0>(v13813))
  t849 = (0x1b * extract<7:0>(v13813))
  t850 = (0x1c * extract<7:0>(v13813))
  t851 = (0x1d * extract<7:0>(v13813))
  t852 = (0x1e * extract<7:0>(v13813))
  t853 = (0x1f * extract<7:0>(v13813))
  t854 = (0x20 * extract<7:0>(v13813))
  t855 = (0x21 * extract<7:0>(v13813))
  t856 = (0x22 * extract<7:0>(v13813))
  t857 = (0x23 * extract<7:0>(v13813))
  t858 = (0x24 * extract<7:0>(v13813))
  t859 = (0x25 * extract<7:0>(v13813))
  t860 = (0x26 * extract<7:0>(v13813))
  t861 = (0x27 * extract<7:0>(v13813))
  t862 = (0x28 * extract<7:0>(v13813))
  t863 = (0x29 * extract<7:0>(v13813))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009ba85: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14111add8: mov rbp, rsp
    rbp = v2770;

    // 0x14111ade2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14111adf1: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14111adf9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14111ae44: mov rcx, rdx
    rcx = v2864;

    // 0x14111ae68: mov rax, rdi
    rax = v2807;

    // 0x14111ae89: mov rdi, r8
    rdi = v2805;

    // 0x14111ae9b: mov rdi, r13
    rdi = v2957;

    // 0x14111aeb5: add r8, rcx
    r8 = v2966;

    // 0x14111aeb8: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x14111aec0: mov r11, rdx
    r11 = v2927;

    // 0x14111aec3: imul r11, r9
    r11 = t1;

    // 0x14111aed1: mov rcx, r8
    rcx = v3009;

    // 0x14111aed7: lea r10, [r11 + r8]
    r10 = v3021;

    // 0x14111aedb: and r10, rdi
    r10 = t2;

    // 0x14111aede: shr r11, 0x29
    r11 = t3;

    // 0x14111aee2: mov rdi, r8
    rdi = v3009;

    // 0x14111aef3: adc r11d, edi
    r11 = t4;

    // 0x14111aef6: shl r11, 0x29
    r11 = t5;

    // 0x14111aefa: or r11, r10
    r11 = t6;

    // 0x14111af07: mov r14, r11
    r14 = v3096;

    // 0x14111af0a: xor r14, rbx
    r14 = t7;

    // 0x14111af0d: imul r14, rbx
    r14 = t8;

    // 0x14111af11: mov rcx, r14
    rcx = v3114;

    // 0x14111af14: shr rcx, 0x3c
    rcx = t9;

    // 0x14111af18: mov r10, r14
    r10 = v3114;

    // 0x14111af1b: shr r10, 0x20
    r10 = t10;

    // 0x14111af1f: shr r10, cl
    r10 = t11;

    // 0x14111af22: xor r10, r14
    r10 = t12;

    // 0x14111af25: imul r10, rbx
    r10 = t13;

    // 0x14111af33: mov r15, r11
    r15 = v3096;

    // 0x14111af36: xor r15, r14
    r15 = t14;

    // 0x14111af39: imul r15, r14
    r15 = t15;

    // 0x14111af3d: mov rcx, r15
    rcx = v3165;

    // 0x14111af40: shr rcx, 0x3c
    rcx = t16;

    // 0x14111af44: mov rbx, r15
    rbx = v3165;

    // 0x14111af47: shr rbx, 0x20
    rbx = t17;

    // 0x14111af4b: shr rbx, cl
    rbx = t18;

    // 0x14111af4e: xor rbx, r15
    rbx = t19;

    // 0x14111af51: imul rbx, r14
    rbx = t20;

    // 0x14111af55: xor rbx, r10
    rbx = t21;

    // 0x14111af62: mov r15, r11
    r15 = v3096;

    // 0x14111af65: xor r15, r14
    r15 = t22;

    // 0x14111af68: imul r15, r14
    r15 = t23;

    // 0x14111af6c: mov rcx, r15
    rcx = v3223;

    // 0x14111af6f: shr rcx, 0x3c
    rcx = t24;

    // 0x14111af7a: mov r12, r15
    r12 = v3223;

    // 0x14111af7d: shr r12, 0x20
    r12 = t25;

    // 0x14111af81: shr r12, cl
    r12 = t26;

    // 0x14111af8e: xor rcx, rbx
    rcx = t27;

    // 0x14111af91: xor r12, r15
    r12 = t28;

    // 0x14111af94: imul r12, r14
    r12 = t29;

    // 0x14111af98: xor r12, r10
    r12 = t30;

    // 0x14111afa5: xor rbx, r12
    rbx = t31;

    // 0x14111afab: or rbx, rcx
    rbx = t32;

    // 0x14111afae: sete r14b
    r14 = t33;

    // 0x14111afb2: mov r15d, r14d
    r15 = t34;

    // 0x14111afc6: xor r11, rbx
    r11 = t35;

    // 0x14111afc9: imul r11, rbx
    r11 = t36;

    // 0x14111afcd: mov rcx, r11
    rcx = v3334;

    // 0x14111afd0: shr rcx, 0x3c
    rcx = t37;

    // 0x14111afd4: mov r14, r11
    r14 = v3334;

    // 0x14111afd7: shr r14, 0x20
    r14 = t38;

    // 0x14111afdb: shr r14, cl
    r14 = t39;

    // 0x14111afde: xor r14, r11
    r14 = t40;

    // 0x14111afe1: imul r14, rbx
    r14 = t41;

    // 0x14111afe5: xor r14, r10
    r14 = t42;

    // 0x14111aff7: sete bl
    rbx = t43;

    // 0x14111affa: mov r10d, ebx
    r10 = t44;

    // 0x14111b00d: mov r12, rax
    r12 = v2923;

    // 0x14111b01d: mov rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x14111b02a: xor r11, r9
    r11 = t45;

    // 0x14111b034: mov ebx, r15d
    rbx = t34;

    // 0x14111b037: and ebx, r10d
    rbx = t46;

    // 0x14111b03a: imul rdx, r11
    rdx = t47;

    // 0x14111b03e: mov rcx, rdx
    rcx = v3469;

    // 0x14111b04b: and rcx, r10
    rcx = t48;

    // 0x14111b04e: lea r9, [rdx + r8]
    r9 = v3469;

    // 0x14111b052: and r9, r10
    r9 = t49;

    // 0x14111b055: shr rdx, 0x29
    rdx = t50;

    // 0x14111b05c: adc edx, edi
    rdx = t51;

    // 0x14111b05e: shl rdx, 0x29
    rdx = t52;

    // 0x14111b062: or rdx, r9
    rdx = t53;

    // 0x14111b06f: mov r10, rdx
    r10 = v3524;

    // 0x14111b072: xor r10, r9
    r10 = t54;

    // 0x14111b075: imul r10, r9
    r10 = t55;

    // 0x14111b079: mov rcx, r10
    rcx = v3542;

    // 0x14111b07c: shr rcx, 0x3c
    rcx = t56;

    // 0x14111b080: mov rdi, r10
    rdi = v3542;

    // 0x14111b083: shr rdi, 0x20
    rdi = t57;

    // 0x14111b087: shr rdi, cl
    rdi = t58;

    // 0x14111b08a: xor rdi, r10
    rdi = t59;

    // 0x14111b097: mov r11, rdx
    r11 = v3524;

    // 0x14111b09a: xor r11, r10
    r11 = t60;

    // 0x14111b09d: imul r11, r10
    r11 = t61;

    // 0x14111b0a1: mov rcx, r11
    rcx = v3589;

    // 0x14111b0a4: shr rcx, 0x3c
    rcx = t62;

    // 0x14111b0a8: mov r14, r11
    r14 = v3589;

    // 0x14111b0ab: shr r14, 0x20
    r14 = t63;

    // 0x14111b0af: shr r14, cl
    r14 = t64;

    // 0x14111b0b2: imul rdi, r9
    rdi = t65;

    // 0x14111b0b6: xor r14, r11
    r14 = t66;

    // 0x14111b0b9: imul r14, r10
    r14 = t67;

    // 0x14111b0bd: xor r14, rdi
    r14 = t68;

    // 0x14111b0cd: sete r8b
    r8 = t69;

    // 0x14111b0df: mov r10, rdx
    r10 = v3524;

    // 0x14111b0e2: xor r10, r9
    r10 = t70;

    // 0x14111b0e5: imul r10, r9
    r10 = t71;

    // 0x14111b0e9: mov rcx, r10
    rcx = v3667;

    // 0x14111b0ec: shr rcx, 0x3c
    rcx = t72;

    // 0x14111b0f0: mov r11, r10
    r11 = v3667;

    // 0x14111b0f3: shr r11, 0x20
    r11 = t73;

    // 0x14111b0f7: shr r11, cl
    r11 = t74;

    // 0x14111b0fa: xor r11, r10
    r11 = t75;

    // 0x14111b0fd: imul r11, r9
    r11 = t76;

    // 0x14111b101: xor r11, rdi
    r11 = t77;

    // 0x14111b111: sete r11b
    r11 = t78;

    // 0x14111b123: xor rdx, r9
    rdx = t79;

    // 0x14111b126: imul rdx, r9
    rdx = t80;

    // 0x14111b12a: mov rcx, rdx
    rcx = v3739;

    // 0x14111b12d: shr rcx, 0x3c
    rcx = t81;

    // 0x14111b131: mov r10, rdx
    r10 = v3739;

    // 0x14111b134: shr r10, 0x20
    r10 = t82;

    // 0x14111b138: shr r10, cl
    r10 = t83;

    // 0x14111b13b: xor r10, rdx
    r10 = t84;

    // 0x14111b13e: imul r10, r9
    r10 = t85;

    // 0x14111b142: xor r10, rdi
    r10 = t86;

    // 0x14111b145: mov ecx, r11d
    rcx = t87;

    // 0x14111b148: and cl, r8b
    rcx = t88;

    // 0x14111b15d: sete dl
    rdx = t89;

    // 0x14111b166: movzx ecx, cl
    rcx = t90;

    // 0x14111b169: and ecx, edx
    rcx = t91;

    // 0x14111b16b: or ecx, ebx
    rcx = t92;

    // 0x14111b16d: mov rdx, rcx
    rdx = v3830;

    // 0x14111b192: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2895;

    // 0x14111b196: imul rcx, rdx
    rcx = t93;

    // 0x14111b19a: add rax, rcx
    rax = t94;

    // 0x14111b1b2: mov r14, r12
    r14 = v3412;

    // 0x14111b1d8: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2805;

    // 0x14111b1ed: mov r9, rax
    r9 = v3982;

    // 0x14111b1f0: xor r9, rdi
    r9 = v3984;

    // 0x14111b1f7: mov rcx, r9
    rcx = v3995;

    // 0x14111b1fe: mov rsi, r9
    rsi = v3995;

    // 0x14111b215: mov r10, rax
    r10 = v3982;

    // 0x14111b218: xor r10, r9
    r10 = v4031;

    // 0x14111b21f: mov rcx, r10
    rcx = v4042;

    // 0x14111b226: mov rdx, r10
    rdx = v4042;

    // 0x14111b262: mov rdi, rax
    rdi = v3982;

    // 0x14111b265: xor rdi, rsi
    rdi = v4122;

    // 0x14111b26c: mov rcx, rdi
    rcx = v4144;

    // 0x14111b273: mov r9, rdi
    r9 = v4144;

    // 0x14111b2b0: mov rdi, rax
    rdi = v3982;

    // 0x14111b2b3: xor rdi, rsi
    rdi = v4242;

    // 0x14111b2ba: mov rcx, rdi
    rcx = v4253;

    // 0x14111b2c1: mov r9, rdi
    r9 = v4253;

    // 0x14111b2fc: mov rdi, r13
    rdi = v2957;

    // 0x14111b306: mov rcx, rdi
    rcx = v4350;

    // 0x14111b30d: mov r9, rdi
    r9 = v4350;

    // 0x14111b328: mov r10, r13
    r10 = v2957;

    // 0x14111b332: mov rcx, r10
    rcx = v4401;

    // 0x14111b339: mov rdi, r10
    rdi = v4401;

    // 0x14111b364: mov r8, r13
    r8 = v2957;

    // 0x14111b36e: mov rcx, r8
    rcx = v4469;

    // 0x14111b375: mov rsi, r8
    rsi = v4469;

    // 0x14111b393: mov rax, r13
    rax = v2957;

    // 0x14111b39d: mov rcx, rax
    rcx = v4527;

    // 0x14111b3a4: mov r8, rax
    r8 = v4527;

    // 0x14111b3ab: shr r8, cl
    r8 = v4542;

    // 0x14111b3ec: mov rcx, r13
    rcx = v4617;

    // 0x14111b3f3: mov r8, r13
    r8 = v4617;

    // 0x14111b422: mov rsi, rax
    rsi = v4685;

    // 0x14111b433: mov rax, r11
    rax = v3980;

    // 0x14111b436: xor rax, r9
    rax = v4702;

    // 0x14111b43d: mov rcx, rax
    rcx = v4713;

    // 0x14111b444: mov r8, rax
    r8 = v4713;

    // 0x14111b45b: mov r10, r11
    r10 = v3980;

    // 0x14111b45e: xor r10, rax
    r10 = v4749;

    // 0x14111b465: mov rcx, r10
    rcx = v4760;

    // 0x14111b46c: mov rdi, r10
    rdi = v4760;

    // 0x14111b48e: mov r9, r11
    r9 = v3980;

    // 0x14111b491: xor r9, rax
    r9 = v4811;

    // 0x14111b498: mov rcx, r9
    rcx = v4822;

    // 0x14111b49f: mov r10, r9
    r10 = v4822;

    // 0x14111b4e1: mov r9, r11
    r9 = v3980;

    // 0x14111b4e4: xor r9, rax
    r9 = v4905;

    // 0x14111b4eb: mov rcx, r9
    rcx = v4916;

    // 0x14111b4f2: mov r10, r9
    r10 = v4916;

    // 0x14111b513: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14111b51a: mov rcx, qword ptr [rcx]
    rcx = v2710;

    // 0x14111b51d: add rcx, rsi
    rcx = v4974;

    // 0x14111b544: mov r8, r11
    r8 = v3980;

    // 0x14111b547: xor r8, rax
    r8 = v5024;

    // 0x14111b54e: mov rcx, r8
    rcx = v5035;

    // 0x14111b555: mov r10, r8
    r10 = v5035;

    // 0x14111b570: mov r8, r11
    r8 = v3980;

    // 0x14111b573: xor r8, rax
    r8 = v5075;

    // 0x14111b57a: mov rcx, r8
    rcx = v5086;

    // 0x14111b581: mov r9, r8
    r9 = v5086;

    // 0x14111b5ac: mov r13, r11
    r13 = v3980;

    // 0x14111b5af: xor r13, rax
    r13 = v5142;

    // 0x14111b5b6: mov rcx, r13
    rcx = v5153;

    // 0x14111b5bd: mov r10, r13
    r10 = v5153;

    // 0x14111b5db: mov rax, r11
    rax = v3980;

    // 0x14111b5de: xor rax, rdx
    rax = v5200;

    // 0x14111b5e5: mov rcx, rax
    rcx = v5211;

    // 0x14111b5ec: mov r13, rax
    r13 = v5211;

    // 0x14111b61d: mov rax, qword ptr [rbp - 0x20]
    rax = v3967;

    // 0x14111b62b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2840;

    // 0x14111b632: mov r10, r14
    r10 = v3927;

    // 0x14111b638: mov r13, qword ptr [rbp - 0x28]
    r13 = v3830;

    // 0x14111b63c: mov edi, r13d
    rdi = t92;

    // 0x14111b642: mov r8, rdi
    r8 = v5320;

    // 0x14111b652: mov r14, qword ptr [rbp - 0x88]
    r14 = v3937;

    // 0x14111b659: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4229;

    // 0x14111b65d: or rcx, r14
    rcx = v5356;

    // 0x14111b660: or r12, rcx
    r12 = v5360;

    // 0x14111b663: or rbx, r12
    rbx = v5367;

    // 0x14111b66d: mov rcx, r8
    rcx = v5327;

    // 0x14111b670: or rcx, rdi
    rcx = v5381;

    // 0x14111b684: or rbx, rax
    rbx = v5419;

    // 0x14111b687: or rbx, rcx
    rbx = v5401;

    // 0x14111b6a2: add rcx, rax
    rcx = v5452;

    // 0x14111b6a5: mov rdx, rcx
    rdx = v5454;

    // 0x14111b6b5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2864;

    // 0x14111b6da: imul rcx, r13
    rcx = t95;

    // 0x14111b6de: add r8, rcx
    r8 = t96;

    // 0x14111b6ee: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14111b6f5: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x14111b70a: mov rax, rcx
    rax = v5538;

    // 0x14111b70d: mov rdi, rcx
    rdi = v5538;

    // 0x14111b737: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x14111b742: sub rcx, r14
    rcx = t97;

    // 0x14111b755: or rax, r15
    rax = v5285;

    // 0x14111b766: lea r14, [rcx + r15]
    r14 = t98;

    // 0x14111b775: sub r15, r14
    r15 = v5667;

    // 0x14111b77f: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x14111b786: add rax, r15
    rax = t99;

    // 0x14111b790: imul rdx, qword ptr [r13 + 0x150]
    rdx = t100;

    // 0x14111b7a5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4211;

    // 0x14111b7a9: or rcx, qword ptr [rbp - 0x78]
    rcx = v4102;

    // 0x14111b7b0: mov r14, qword ptr [rbp - 0x10]
    r14 = v4324;

    // 0x14111b7d5: imul r12, r14
    r12 = v5571;

    // 0x14111b7f9: imul rax, qword ptr [rbp - 0x28]
    rax = t101;

    // 0x14111b801: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5815;

    // 0x14111b816: add rbx, rax
    rbx = t102;

    // 0x14111b85f: add r15, r12
    r15 = v5946;

    // 0x14111b862: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x14111b86d: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x14111b878: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x14111b886: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x14111b89f: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x14111b8b5: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x14111b8ca: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3903;

    // 0x14111b8f2: mov rax, qword ptr [rbp - 0x10]
    rax = v5765;

    // 0x14111b8f6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3967;

    // 0x14111b911: mov r11, r10
    r11 = v5307;

    // 0x14111b91b: mov rcx, rdx
    rcx = v6053;

    // 0x14111b91e: sub rcx, r8
    rcx = t103;

    // 0x14111b921: mov r10, rcx
    r10 = v6178;

    // 0x14111b92b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5649;

    // 0x14111b92f: or rcx, rax
    rcx = v6125;

    // 0x14111b932: mov rdx, rcx
    rdx = v6201;

    // 0x14111b93f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2805;

    // 0x14111b946: mov rbx, r14
    rbx = v6212;

    // 0x14111b949: xor rbx, r8
    rbx = v6210;

    // 0x14111b950: mov rcx, rbx
    rcx = v6223;

    // 0x14111b957: mov r12, rbx
    r12 = v6223;

    // 0x14111b96b: lea rcx, [r10 + rax]
    rcx = t104;

    // 0x14111b96f: imul rdx, rcx
    rdx = v6254;

    // 0x14111b992: mov r10, rsi
    r10 = v6123;

    // 0x14111b998: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4685;

    // 0x14111b99c: mov rcx, rdx
    rcx = v6308;

    // 0x14111b9b0: sub r12, rdx
    r12 = v6331;

    // 0x14111b9b3: imul r12, r10
    r12 = v6333;

    // 0x14111b9bb: mov rax, rcx
    rax = v6312;

    // 0x14111b9cb: mov r8, qword ptr [rbp - 0x48]
    r8 = v3982;

    // 0x14111b9cf: xor r8, rsi
    r8 = v6366;

    // 0x14111b9d6: mov rcx, r8
    rcx = v6377;

    // 0x14111b9dd: mov r11, r8
    r11 = v6377;

    // 0x14111b9f5: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5285;

    // 0x14111ba00: add rbx, r12
    rbx = v6341;

    // 0x14111ba03: sub r11, rdx
    r11 = v6425;

    // 0x14111ba24: xor r14, rax
    r14 = v6483;

    // 0x14111ba2b: mov rcx, r14
    rcx = v6492;

    // 0x14111ba32: mov r15, r14
    r15 = v6492;

    // 0x14111ba46: mov r14, qword ptr [rbp - 0x10]
    r14 = v6125;

    // 0x14111ba4a: imul r12, r14
    r12 = v6475;

    // 0x14111ba4e: sub r15, rdx
    r15 = v6532;

    // 0x14111ba51: lea rax, [rbx + rdx]
    rax = v6438;

    // 0x14111ba65: mov r11, qword ptr [rbp - 0x98]
    r11 = v5419;

    // 0x14111ba70: add rax, rcx
    rax = v6555;

    // 0x14111ba7b: mov rsi, r15
    rsi = v6545;

    // 0x14111ba84: sub rsi, rcx
    rsi = v6609;

    // 0x14111ba87: sub rsi, rax
    rsi = v6617;

    // 0x14111baa1: add rbx, rcx
    rbx = v6651;

    // 0x14111baa4: add rbx, rax
    rbx = v6659;

    // 0x14111bab9: add rax, r9
    rax = v6677;

    // 0x14111bad7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5962;

    // 0x14111bade: mov r9, rdx
    r9 = v6720;

    // 0x14111bae1: imul r9, rcx
    r9 = t105;

    // 0x14111bae5: add rax, r9
    rax = t106;

    // 0x14111bae8: imul rax, r10
    rax = v6728;

    // 0x14111baef: imul rcx, rdx
    rcx = t107;

    // 0x14111baf3: sub rcx, rax
    rcx = t108;

    // 0x14111bafa: add rcx, rax
    rcx = v6736;

    // 0x14111bb07: imul rsi, rdx
    rsi = t109;

    // 0x14111bb0b: mov rax, rdx
    rax = v6720;

    // 0x14111bb18: imul rax, r12
    rax = t110;

    // 0x14111bb1c: add rax, rcx
    rax = t111;

    // 0x14111bb1f: sub rsi, rcx
    rsi = t112;

    // 0x14111bb22: sub r9, rcx
    r9 = t113;

    // 0x14111bb25: mov rdi, r14
    rdi = v6539;

    // 0x14111bb28: imul rsi, r14
    rsi = v6793;

    // 0x14111bb2c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5307;

    // 0x14111bb3b: mov rdx, r13
    rdx = v6070;

    // 0x14111bb41: add rax, rsi
    rax = t114;

    // 0x14111bb44: sub r9, rsi
    r9 = t115;

    // 0x14111bb47: add rdx, r9
    rdx = v6851;

    // 0x14111bb4e: mov r8, r11
    r8 = v6573;

    // 0x14111bb51: add rax, rdx
    rax = v6843;

    // 0x14111bb54: sub r9, rdx
    r9 = v6851;

    // 0x14111bb57: mov ecx, dword ptr [rbp - 0xbc]
    rcx = t116;

    // 0x14111bb5d: and cl, byte ptr [rbp - 2]
    rcx = t117;

    // 0x14111bb60: and cl, byte ptr [rbp - 3]
    rcx = t118;

    // 0x14111bb63: mov edx, ecx
    rdx = t119;

    // 0x14111bb6c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3441;

    // 0x14111bb73: and rcx, rsi
    rcx = t120;

    // 0x14111bb76: movzx edx, dl
    rdx = t121;

    // 0x14111bb80: or rcx, rdx
    rcx = t122;

    // 0x14111bb83: imul r12, rcx
    r12 = t123;

    // 0x14111bb91: imul r14, rcx
    r14 = t124;

    // 0x14111bb95: add r12, r9
    r12 = t125;

    // 0x14111bb98: add r14, r9
    r14 = t126;

    // 0x14111bb9b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5320;

    // 0x14111bba3: add rax, r12
    rax = v6873;

    // 0x14111bba6: sub r14, r12
    r14 = v6960;

    // 0x14111bba9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5381;

    // 0x14111bbb1: add r14, rax
    r14 = v6974;

    // 0x14111bbbe: mov r9, qword ptr [rbp - 0x108]
    r9 = v5601;

    // 0x14111bbc5: imul rax, r9
    rax = t127;

    // 0x14111bbd3: imul rcx, r9
    rcx = t128;

    // 0x14111bbd7: mov r9, qword ptr [rbp - 0x110]
    r9 = v5686;

    // 0x14111bbde: add rax, r9
    rax = t129;

    // 0x14111bbe1: mov r12, qword ptr [rbp - 0x118]
    r12 = v5614;

    // 0x14111bbe8: add r12, r9
    r12 = t130;

    // 0x14111bbeb: add rcx, r9
    rcx = t131;

    // 0x14111bbee: mov r10, qword ptr [rbp - 0x128]
    r10 = v5583;

    // 0x14111bbf5: sub rax, r10
    rax = t132;

    // 0x14111bbf8: mov r11, qword ptr [rbp - 0x120]
    r11 = v5707;

    // 0x14111bbff: sub r11, r10
    r11 = t133;

    // 0x14111bc02: sub rcx, r10
    rcx = t134;

    // 0x14111bc05: mov r9, qword ptr [rbp - 0x130]
    r9 = v5671;

    // 0x14111bc0c: add r9, r10
    r9 = v7046;

    // 0x14111bc0f: imul rax, rdi
    rax = v7048;

    // 0x14111bc13: sub r11, rax
    r11 = t135;

    // 0x14111bc16: sub r12, rax
    r12 = t136;

    // 0x14111bc19: sub rcx, rax
    rcx = t137;

    // 0x14111bc1c: add r9, rax
    r9 = t138;

    // 0x14111bc23: mov rax, r12
    rax = v7096;

    // 0x14111bc26: sub rax, r11
    rax = v7124;

    // 0x14111bc29: sub rcx, r11
    rcx = v7104;

    // 0x14111bc2c: add r9, r11
    r9 = v7112;

    // 0x14111bc33: sub rcx, rax
    rcx = v7134;

    // 0x14111bc36: add r9, rax
    r9 = v7142;

    // 0x14111bc43: add r12, r9
    r12 = t139;

    // 0x14111bc4a: add r12, rcx
    r12 = v7172;

    // 0x14111bc57: mov r8, rbx
    r8 = v6815;

    // 0x14111bc5d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5975;

    // 0x14111bc64: sub rdx, r9
    rdx = t140;

    // 0x14111bc71: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3982;

    // 0x14111bc75: mov r11, rsi
    r11 = v7215;

    // 0x14111bc78: xor r11, rdi
    r11 = v7213;

    // 0x14111bc7f: mov rcx, r11
    rcx = v7226;

    // 0x14111bc86: mov rax, r11
    rax = v7226;

    // 0x14111bc9a: add r10, rdx
    r10 = t141;

    // 0x14111bcae: xor rsi, rdx
    rsi = v7276;

    // 0x14111bcb5: mov rcx, rsi
    rcx = v7285;

    // 0x14111bcbc: mov r11, rsi
    r11 = v7285;

    // 0x14111bceb: mov rax, qword ptr [rbp - 0x40]
    rax = v5649;

    // 0x14111bcf3: add r9, rax
    r9 = v7196;

    // 0x14111bcf6: mov rsi, rax
    rsi = v7349;

    // 0x14111bd09: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6125;

    // 0x14111bd0d: imul rax, rbx
    rax = v7373;

    // 0x14111bd31: sub r10, rax
    r10 = t142;

    // 0x14111bd34: sub r10, rsi
    r10 = v7422;

    // 0x14111bd42: sub r10, rdx
    r10 = v7430;

    // 0x14111bd45: add rax, rdx
    rax = v7438;

    // 0x14111bd5d: add rsi, r10
    rsi = v7468;

    // 0x14111bd60: mov rdx, r13
    rdx = v6070;

    // 0x14111bd63: mov r10, qword ptr [rbp - 0x38]
    r10 = v6027;

    // 0x14111bd67: or rdx, r10
    rdx = v7490;

    // 0x14111bd6a: lea rax, [r10 + r13]
    rax = v7490;

    // 0x14111bd6e: mov r9, rax
    r9 = v7499;

    // 0x14111bd7e: sub rcx, qword ptr [rbp - 0x28]
    rcx = t143;

    // 0x14111bd8a: mov rdx, r13
    rdx = v6070;

    // 0x14111bd9a: and r9, rcx
    r9 = t144;

    // 0x14111bda1: shr r10, 0x29
    r10 = t145;

    // 0x14111bda8: or r11d, r10d
    r11 = t146;

    // 0x14111bdae: adc r13d, r10d
    r13 = t147;

    // 0x14111bdb7: sbb r13d, r11d
    r13 = t148;

    // 0x14111bdba: shl r13, 0x29
    r13 = t149;

    // 0x14111bdbe: or r13, rax
    r13 = v7632;

    // 0x14111bdd1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5988;

    // 0x14111bdd8: imul rcx, rdx
    rcx = t150;

    // 0x14111bddc: sub rdx, r13
    rdx = t151;

    // 0x14111bde7: mov r10, qword ptr [rbp - 0x50]
    r10 = v5320;

    // 0x14111bdeb: or r10, r9
    r10 = v7673;

    // 0x14111bdee: imul r10, rdx
    r10 = v7663;

    // 0x14111bdf2: sub rcx, r13
    rcx = t152;

    // 0x14111bdf5: sub rcx, r10
    rcx = t153;

    // 0x14111bdfd: add rcx, r10
    rcx = v7689;

    // 0x14111be00: add rcx, r13
    rcx = t154;

    // 0x14111be0d: mov rax, qword ptr [rbp - 0xa0]
    rax = v2805;

    // 0x14111be14: mov rdi, rax
    rdi = v7731;

    // 0x14111be1b: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5285;

    // 0x14111be22: or r11, qword ptr [rbp - 0x20]
    r11 = v6301;

    // 0x14111be26: or r11, rbx
    r11 = v7741;

    // 0x14111be3f: add r10, rdi
    r10 = v7735;

    // 0x14111be4e: add r13, rax
    r13 = v7775;

    // 0x14111be51: mov eax, dword ptr [rbp - 0xc0]
    rax = t155;

    // 0x14111be57: and al, byte ptr [rbp - 0xc4]
    rax = t156;

    // 0x14111be5d: mov edi, eax
    rdi = t157;

    // 0x14111be5f: mov r8, qword ptr [rbp - 0x90]
    r8 = v6922;

    // 0x14111be66: and dil, r8b
    rdi = t158;

    // 0x14111be69: add r8b, al
    r8 = t159;

    // 0x14111be6c: mov r11d, r8d
    r11 = t160;

    // 0x14111be6f: sub r11b, dil
    r11 = t161;

    // 0x14111be75: seta dil
    rdi = t162;

    // 0x14111be79: and r11b, 7
    r11 = t163;

    // 0x14111be80: mov ebx, edi
    rbx = t164;

    // 0x14111be82: sbb bl, 0
    rbx = t165;

    // 0x14111be85: lea eax, [rbx*8]
    rax = t166;

    // 0x14111be8c: or al, r11b
    rax = t167;

    // 0x14111be92: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x14111be99: mov r11, qword ptr [rbp - 0x58]
    r11 = v6689;

    // 0x14111beb3: mov r12, rdi
    r12 = v7888;

    // 0x14111beb6: seta cl
    rcx = t168;

    // 0x14111beb9: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3009;

    // 0x14111beca: and al, 0x3f
    rax = t169;

    // 0x14111becc: shl cl, 6
    rcx = t170;

    // 0x14111becf: sub al, cl
    rax = t171;

    // 0x14111bed1: movzx eax, al
    rax = t172;

    // 0x14111bed4: or rax, rsi
    rax = v7986;

    // 0x14111bed7: lea rcx, [rax + r13]
    rcx = v7988;

    // 0x14111bedb: mov r8, qword ptr [rbp - 0x98]
    r8 = v5419;

    // 0x14111bee6: add r10, rcx
    r10 = v7999;

    // 0x14111bee9: sub r13, rcx
    r13 = v7785;

    // 0x14111beec: imul rdx, rax
    rdx = t173;

    // 0x14111befa: imul rcx, rax
    rcx = t174;

    // 0x14111befe: add rdx, r13
    rdx = v8019;

    // 0x14111bf01: add rcx, r13
    rcx = v8025;

    // 0x14111bf04: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5320;

    // 0x14111bf0c: add r10, rdx
    r10 = v8047;

    // 0x14111bf0f: sub rcx, rdx
    rcx = v8037;

    // 0x14111bf12: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5381;

    // 0x14111bf1a: add rcx, r10
    rcx = v8051;

    // 0x14111bf36: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6001;

    // 0x14111bf3d: sub rsi, rax
    rsi = t175;

    // 0x14111bf4a: add rcx, rsi
    rcx = t176;

    // 0x14111bf4d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5401;

    // 0x14111bf54: or rsi, r9
    rsi = v7673;

    // 0x14111bf57: imul rsi, rcx
    rsi = v8113;

    // 0x14111bf68: add rcx, rsi
    rcx = t177;

    // 0x14111bf7d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6014;

    // 0x14111bf85: mov r9, rdx
    r9 = v8067;

    // 0x14111bf8c: add rax, rcx
    rax = v8165;

    // 0x14111bfa1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6027;

    // 0x14111bfa5: imul rax, rcx
    rax = t178;

    // 0x14111bfad: add rax, rcx
    rax = v8198;

    // 0x14111bfc2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6040;

    // 0x14111bfce: add rax, rcx
    rax = v8229;

    // 0x14111bfd9: mov rax, qword ptr [rbp - 0x88]
    rax = v5726;

    // 0x14111bff2: imul rax, qword ptr [rbp - 0x140]
    rax = t179;

    // 0x14111bffa: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6178;

    // 0x14111c001: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7513;

    // 0x14111c005: add rsi, rcx
    rsi = t180;

    // 0x14111c008: add rax, rcx
    rax = t181;

    // 0x14111c00b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7513;

    // 0x14111c00f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6145;

    // 0x14111c013: sub rcx, rdi
    rcx = t182;

    // 0x14111c016: sub rax, rdi
    rax = t183;

    // 0x14111c019: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6256;

    // 0x14111c01d: add rdx, rdi
    rdx = t184;

    // 0x14111c020: mov rdi, r8
    rdi = v7997;

    // 0x14111c027: sub rsi, rcx
    rsi = v8281;

    // 0x14111c02a: sub rax, rcx
    rax = v8309;

    // 0x14111c02d: add rdx, rcx
    rdx = v8319;

    // 0x14111c030: mov r8, rbx
    r8 = v8045;

    // 0x14111c033: mov rcx, rsi
    rcx = v8333;

    // 0x14111c03a: sub rax, rcx
    rax = v8341;

    // 0x14111c03d: add rdx, rcx
    rdx = v8349;

    // 0x14111c04a: add rcx, rdx
    rcx = t185;

    // 0x14111c051: add rcx, rax
    rcx = v8383;

    // 0x14111c06a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6125;

    // 0x14111c06e: imul rax, rsi
    rax = v8416;

    // 0x14111c072: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6312;

    // 0x14111c080: sub r15, rcx
    r15 = v8444;

    // 0x14111c083: mov rdx, rcx
    rdx = v8440;

    // 0x14111c09a: add rax, rdx
    rax = v8472;

    // 0x14111c0ae: add rdx, rcx
    rdx = v8490;

    // 0x14111c0c3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6301;

    // 0x14111c0c7: imul rax, rcx
    rax = v8521;

    // 0x14111c0dc: imul r10, rcx
    r10 = v8531;

    // 0x14111c0f5: sub r10, rcx
    r10 = v8539;

    // 0x14111c105: imul rdx, rsi
    rdx = v8567;

    // 0x14111c11d: sub r10, rsi
    r10 = v8579;

    // 0x14111c124: sub r10, r8
    r10 = v8601;

    // 0x14111c13f: add rax, rcx
    rax = v8635;

    // 0x14111c145: add rax, rsi
    rax = v8651;

    // 0x14111c148: add rax, r8
    rax = v8659;

    // 0x14111c14b: add rax, rdi
    rax = v8667;

    // 0x14111c165: pop rbp
    rbp = v2057;

    // 0x142368f83: mov rbp, rsp
    rbp = v8714;

    // 0x142368f8d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142368f95: mov r8, qword ptr [r12 + 0xf0]
    r8 = v8073;

    // 0x142368f9d: mov rax, qword ptr [r12 + 0x198]
    rax = v8502;

    // 0x142368fa5: mov rdi, r12
    rdi = v7947;

    // 0x142368fdd: mov r10, rdx
    r10 = v8800;

    // 0x142368ff6: mov rdx, rsi
    rdx = v8746;

    // 0x142369010: add rdx, rsi
    rdx = v8871;

    // 0x142369023: mov rsi, rax
    rsi = v8740;

    // 0x142369053: mov r11, r8
    r11 = v8738;

    // 0x142369056: xor r11, r9
    r11 = v8960;

    // 0x14236905d: mov rcx, r11
    rcx = v8971;

    // 0x142369064: mov r10, r11
    r10 = v8971;

    // 0x14236907b: mov rbx, r8
    rbx = v8738;

    // 0x14236907e: mov rdx, r8
    rdx = v8738;

    // 0x142369081: xor rbx, r11
    rbx = v9007;

    // 0x142369088: mov rcx, rbx
    rcx = v9020;

    // 0x14236908f: mov rax, rbx
    rax = v9020;

    // 0x1423690cd: mov r11, rdx
    r11 = v9011;

    // 0x1423690d4: xor r11, r10
    r11 = v9111;

    // 0x1423690db: mov rcx, r11
    rcx = v9133;

    // 0x1423690e2: mov rbx, r11
    rbx = v9133;

    // 0x14236911c: mov rbx, rdx
    rbx = v9011;

    // 0x14236911f: xor rbx, r11
    rbx = v9220;

    // 0x142369126: mov rcx, rbx
    rcx = v9231;

    // 0x14236912d: mov r14, rbx
    r14 = v9231;

    // 0x142369163: mov rax, qword ptr [r12 + 0x170]
    rax = v8395;

    // 0x142369175: mov r15, rax
    r15 = v9318;

    // 0x142369178: xor r15, r14
    r15 = t186;

    // 0x14236917b: imul r15, r14
    r15 = t187;

    // 0x14236917f: mov rcx, r15
    rcx = v9331;

    // 0x142369182: shr rcx, 0x3c
    rcx = t188;

    // 0x142369186: mov rbx, r15
    rbx = v9331;

    // 0x142369189: shr rbx, 0x20
    rbx = t189;

    // 0x14236918d: shr rbx, cl
    rbx = t190;

    // 0x142369190: xor rbx, r15
    rbx = t191;

    // 0x14236919d: mov r13, rax
    r13 = v9318;

    // 0x1423691a0: xor r13, r15
    r13 = t192;

    // 0x1423691a3: imul r13, r15
    r13 = t193;

    // 0x1423691a7: mov rcx, r13
    rcx = v9378;

    // 0x1423691aa: shr rcx, 0x3c
    rcx = t194;

    // 0x1423691ae: mov rdx, r13
    rdx = v9378;

    // 0x1423691b1: shr rdx, 0x20
    rdx = t195;

    // 0x1423691b5: shr rdx, cl
    rdx = t196;

    // 0x1423691b8: imul rbx, r14
    rbx = t197;

    // 0x1423691bc: xor rdx, r13
    rdx = t198;

    // 0x1423691bf: imul rdx, r15
    rdx = t199;

    // 0x1423691c3: xor rbx, rdx
    rbx = t200;

    // 0x1423691d0: mov r15, rax
    r15 = v9318;

    // 0x1423691da: xor r15, r14
    r15 = t201;

    // 0x1423691dd: imul r15, r14
    r15 = t202;

    // 0x1423691e1: mov rcx, r15
    rcx = v9451;

    // 0x1423691e4: shr rcx, 0x3c
    rcx = t203;

    // 0x1423691e8: mov r13, r15
    r13 = v9451;

    // 0x1423691eb: shr r13, 0x20
    r13 = t204;

    // 0x1423691ef: shr r13, cl
    r13 = t205;

    // 0x1423691fc: xor rcx, rbx
    rcx = t206;

    // 0x1423691ff: xor r13, r15
    r13 = t207;

    // 0x142369202: imul r13, r14
    r13 = t208;

    // 0x14236920d: xor r13, rdx
    r13 = t209;

    // 0x14236921a: xor r14, r13
    r14 = t210;

    // 0x14236921d: mov rbx, rsi
    rbx = v8907;

    // 0x142369227: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8917;

    // 0x14236922e: or r14, rcx
    r14 = t211;

    // 0x142369231: sete r15b
    r15 = t212;

    // 0x14236923f: xor rax, r14
    rax = t213;

    // 0x142369242: imul rax, r14
    rax = t214;

    // 0x142369246: mov rcx, rax
    rcx = v9569;

    // 0x142369249: shr rcx, 0x3c
    rcx = t215;

    // 0x14236924d: mov r13, rax
    r13 = v9569;

    // 0x142369250: shr r13, 0x20
    r13 = t216;

    // 0x142369254: shr r13, cl
    r13 = t217;

    // 0x142369257: xor r13, rax
    r13 = t218;

    // 0x14236925a: imul r13, r14
    r13 = t219;

    // 0x14236925e: and r15b, sil
    r15 = t220;

    // 0x142369261: xor r13, rdx
    r13 = t221;

    // 0x142369274: sete r8b
    r8 = t222;

    // 0x142369278: mov rdx, qword ptr [rdi + 0x50]
    rdx = v7480;

    // 0x142369286: mov r14, rdx
    r14 = v9642;

    // 0x142369290: mov rcx, r14
    rcx = v9655;

    // 0x142369297: mov rsi, r14
    rsi = v9655;

    // 0x1423692bd: mov r14, rdx
    r14 = v9642;

    // 0x1423692c7: mov rcx, r14
    rcx = v9726;

    // 0x1423692ce: mov r13, r14
    r13 = v9726;

    // 0x1423692df: mov r10, qword ptr [rbp - 0x90]
    r10 = v8947;

    // 0x1423692ef: mov rbx, rsi
    rbx = v9711;

    // 0x142369311: mov r14, rdx
    r14 = v9642;

    // 0x14236931f: mov rcx, r14
    rcx = v9824;

    // 0x142369326: mov r13, r14
    r13 = v9824;

    // 0x142369367: mov rcx, rdx
    rcx = v9907;

    // 0x14236936e: mov r13, rdx
    r13 = v9907;

    // 0x142369395: or r9, qword ptr [rbp - 0x48]
    r9 = v9218;

    // 0x14236939c: or r11, qword ptr [rbp - 0x20]
    r11 = v9977;

    // 0x1423693bf: or r8, rcx
    r8 = v10025;

    // 0x1423693ce: or r11, rcx
    r11 = v9984;

    // 0x1423693d1: or r11, r8
    r11 = v10069;

    // 0x1423693d4: or r11, rax
    r11 = v10076;

    // 0x1423693e1: imul rax, r11
    rax = v10090;

    // 0x1423693f2: mov r14, rcx
    r14 = v10098;

    // 0x1423693ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v8907;

    // 0x142369406: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7947;

    // 0x14236940d: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14236941f: mov rax, rcx
    rax = v10125;

    // 0x142369422: mov rdi, rcx
    rdi = v10125;

    // 0x142369435: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8800;

    // 0x142369440: add r9, rcx
    r9 = v10161;

    // 0x142369472: add r9, rax
    r9 = v10219;

    // 0x1423694a3: add rdi, rax
    rdi = v10248;

    // 0x1423694a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8828;

    // 0x1423694cf: sub rcx, rax
    rcx = v10327;

    // 0x1423694e3: add rdi, rax
    rdi = v10353;

    // 0x1423694ea: mov r13, r10
    r13 = v9766;

    // 0x1423694ed: mov r10, qword ptr [rbp - 0x70]
    r10 = v9011;

    // 0x1423694f1: mov rsi, r10
    rsi = v10375;

    // 0x142369502: mov rax, rsi
    rax = v10379;

    // 0x142369508: mov rcx, rax
    rcx = v10390;

    // 0x14236950b: add rdi, r8
    rdi = v10361;

    // 0x142369520: mov rdx, r10
    rdx = v10375;

    // 0x142369559: add rax, rcx
    rax = v10395;

    // 0x14236955e: mov r8, qword ptr [r12 + 0x100]
    r8 = v8144;

    // 0x142369566: mov rbx, rax
    rbx = v10484;

    // 0x14236956c: add rbx, rbx
    rbx = v10504;

    // 0x14236956f: lea rcx, [rax + r8]
    rcx = v10500;

    // 0x142369573: mov r10, rcx
    r10 = v10519;

    // 0x142369576: sub rcx, rbx
    rcx = v10519;

    // 0x14236957c: mov rbx, rax
    rbx = v10484;

    // 0x142369585: mov rdx, r8
    rdx = v10500;

    // 0x142369588: shr r8, 0x25
    r8 = t223;

    // 0x14236958c: mov r14, rax
    r14 = v10484;

    // 0x1423695a3: and r10, r8
    r10 = t224;

    // 0x1423695a6: shr rdx, 0x26
    rdx = t225;

    // 0x1423695ad: adc ebx, edx
    rbx = t226;

    // 0x1423695af: and rcx, r8
    rcx = t227;

    // 0x1423695b5: sbb ebx, eax
    rbx = t226;

    // 0x1423695b7: shl rbx, 0x26
    rbx = t228;

    // 0x1423695bb: or rbx, rcx
    rbx = t229;

    // 0x1423695c9: mov rcx, rbx
    rcx = v10649;

    // 0x1423695cc: sub rcx, rax
    rcx = t230;

    // 0x1423695d9: add r8, rcx
    r8 = t231;

    // 0x1423695f1: sub rcx, r8
    rcx = v10698;

    // 0x142369601: add r8, rax
    r8 = v10667;

    // 0x142369611: mov rax, qword ptr [r12 + 0x150]
    rax = v8258;

    // 0x142369627: imul r10, rax
    r10 = t232;

    // 0x142369635: mov r8, r10
    r8 = v10761;

    // 0x142369638: xor r8, rsi
    r8 = t233;

    // 0x14236963b: imul r8, rsi
    r8 = t234;

    // 0x14236963f: mov rcx, r8
    rcx = v10776;

    // 0x142369642: shr rcx, 0x3c
    rcx = t235;

    // 0x142369646: mov rax, r8
    rax = v10776;

    // 0x142369649: shr rax, 0x20
    rax = t236;

    // 0x14236964d: shr rax, cl
    rax = t237;

    // 0x142369654: add r15, rdx
    r15 = v10738;

    // 0x142369657: xor rax, r8
    rax = t238;

    // 0x14236965a: imul rax, rsi
    rax = t239;

    // 0x142369668: mov rsi, r10
    rsi = v10761;

    // 0x14236966b: xor rsi, rdx
    rsi = t240;

    // 0x14236966e: imul rsi, rdx
    rsi = t241;

    // 0x142369672: mov rcx, rsi
    rcx = v10839;

    // 0x142369675: shr rcx, 0x3c
    rcx = t242;

    // 0x142369679: mov r13, rsi
    r13 = v10839;

    // 0x14236967c: shr r13, 0x20
    r13 = t243;

    // 0x142369680: shr r13, cl
    r13 = t244;

    // 0x142369683: xor r13, rsi
    r13 = t245;

    // 0x142369686: imul r13, rdx
    r13 = t246;

    // 0x14236968a: xor rax, r13
    rax = t247;

    // 0x142369697: mov r14, r10
    r14 = v10761;

    // 0x14236969a: xor r14, r8
    r14 = t248;

    // 0x14236969d: imul r14, r8
    r14 = t249;

    // 0x1423696a1: mov rcx, r14
    rcx = v10897;

    // 0x1423696a4: shr rcx, 0x3c
    rcx = t250;

    // 0x1423696a8: mov rsi, r14
    rsi = v10897;

    // 0x1423696ab: shr rsi, 0x20
    rsi = t251;

    // 0x1423696af: shr rsi, cl
    rsi = t252;

    // 0x1423696bc: add rdx, rax
    rdx = t253;

    // 0x1423696bf: xor rsi, r14
    rsi = t254;

    // 0x1423696c2: imul rsi, r8
    rsi = t255;

    // 0x1423696c6: xor rsi, r13
    rsi = t256;

    // 0x1423696d3: mov r8, r10
    r8 = v10761;

    // 0x1423696dd: xor r8, rax
    r8 = t257;

    // 0x1423696e0: imul r8, rax
    r8 = t258;

    // 0x1423696e4: mov rcx, r8
    rcx = v10976;

    // 0x1423696e7: shr rcx, 0x3c
    rcx = t259;

    // 0x1423696eb: mov r14, r8
    r14 = v10976;

    // 0x1423696ee: shr r14, 0x20
    r14 = t260;

    // 0x1423696f2: shr r14, cl
    r14 = t261;

    // 0x1423696ff: xor rcx, rsi
    rcx = t262;

    // 0x142369702: xor r14, r8
    r14 = t263;

    // 0x142369705: imul r14, rax
    r14 = t264;

    // 0x142369709: xor r14, r13
    r14 = t265;

    // 0x142369716: xor rsi, r14
    rsi = t266;

    // 0x14236971b: or rsi, rcx
    rsi = t267;

    // 0x14236971e: mov rcx, qword ptr [r12]
    rcx = v7890;

    // 0x142369726: mov r8, qword ptr [r12 + 8]
    r8 = v6996;

    // 0x14236972b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7184;

    // 0x142369743: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142369752: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7721;

    // 0x142369761: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423697b6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8879;

    // 0x1423697cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10169;

    // 0x1423697ec: sete al
    rax = t268;

    // 0x1423697f9: xor r10, r9
    r10 = t269;

    // 0x1423697fc: imul r10, r9
    r10 = t270;

    // 0x142369800: mov rcx, r10
    rcx = v11236;

    // 0x142369803: shr rcx, 0x3c
    rcx = t271;

    // 0x142369807: mov r11, r10
    r11 = v11236;

    // 0x14236980a: shr r11, 0x20
    r11 = t272;

    // 0x14236980e: shr r11, cl
    r11 = t273;

    // 0x14236981f: xor r11, r10
    r11 = t274;

    // 0x142369822: imul r11, r9
    r11 = t275;

    // 0x142369826: xor r11, r13
    r11 = t276;

    // 0x14236983c: sete r14b
    r14 = t277;

    // 0x142369840: and r14d, eax
    r14 = t278;

    // 0x142369843: mov rax, qword ptr [rbp - 0x50]
    rax = v9200;

    // 0x14236984b: imul rdx, r14
    rdx = t279;

    // 0x14236984f: mov r15, qword ptr [rbp - 0x68]
    r15 = v8907;

    // 0x142369856: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8800;

    // 0x14236986a: sub r9, rdx
    r9 = t280;

    // 0x142369882: mov rsi, rax
    rsi = v11380;

    // 0x142369893: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9011;

    // 0x142369897: xor rdi, rax
    rdi = v11400;

    // 0x14236989e: mov rcx, rdi
    rcx = v11411;

    // 0x1423698a5: mov r10, rdi
    r10 = v11411;

    // 0x1423698be: add r9, rdx
    r9 = v11327;

    // 0x1423698c1: mov rax, r10
    rax = v11451;

    // 0x1423698c4: sub rax, r9
    rax = t281;

    // 0x1423698d1: add rdi, rax
    rdi = t282;

    // 0x1423698de: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9318;

    // 0x1423698e5: xor rdx, rax
    rdx = t283;

    // 0x1423698e8: imul rdx, rax
    rdx = t284;

    // 0x1423698ec: mov rcx, rdx
    rcx = v11508;

    // 0x1423698ef: shr rcx, 0x3c
    rcx = t285;

    // 0x1423698f3: mov r10, rdx
    r10 = v11508;

    // 0x1423698f6: shr r10, 0x20
    r10 = t286;

    // 0x1423698fa: shr r10, cl
    r10 = t287;

    // 0x142369901: add rdi, r9
    rdi = v11469;

    // 0x142369904: xor r10, rdx
    r10 = t288;

    // 0x142369907: imul r10, rax
    r10 = t289;

    // 0x14236990b: xor r10, qword ptr [rbp - 0x108]
    r10 = t290;

    // 0x142369920: sub rax, rdi
    rax = t291;

    // 0x14236992b: mov rdx, r10
    rdx = v11560;

    // 0x14236992e: sub rdx, rdi
    rdx = t292;

    // 0x142369931: sub rdx, rax
    rdx = v11594;

    // 0x14236993e: mov r11, qword ptr [rbp - 0x78]
    r11 = v9642;

    // 0x142369949: mov rcx, r11
    rcx = v11621;

    // 0x142369950: mov r13, r11
    r13 = v11621;

    // 0x142369964: add rcx, rdx
    rcx = t293;

    // 0x14236997e: add rsi, rdi
    rsi = v11541;

    // 0x142369981: mov rdx, r13
    rdx = v11671;

    // 0x142369984: sub rdx, rdi
    rdx = t294;

    // 0x142369987: sub rdx, rax
    rdx = v11694;

    // 0x14236998a: sub rdx, rcx
    rdx = v11702;

    // 0x142369997: sub rax, rsi
    rax = t295;

    // 0x14236999f: sub rdx, rax
    rdx = v11710;

    // 0x1423699ac: add rcx, rdx
    rcx = t296;

    // 0x1423699af: add rsi, qword ptr [rbp - 0x40]
    rsi = t297;

    // 0x1423699b3: add rsi, rax
    rsi = v11750;

    // 0x1423699b6: mov r9, qword ptr [rbp - 0x88]
    r9 = v10007;

    // 0x1423699cb: add rsi, rax
    rsi = t298;

    // 0x1423699ce: add rsi, rcx
    rsi = v11774;

    // 0x1423699de: mov rdx, rbx
    rdx = v11208;

    // 0x1423699ee: imul rax, r8
    rax = t299;

    // 0x1423699f2: sub rax, rdx
    rax = v11829;

    // 0x1423699f5: imul rax, r14
    rax = t300;

    // 0x1423699fd: add rax, rdx
    rax = v11841;

    // 0x142369a0d: sub rcx, rax
    rcx = t301;

    // 0x142369a1a: add rdx, rcx
    rdx = t302;

    // 0x142369a37: mov r15, qword ptr [rbp - 0x10]
    r15 = v11380;

    // 0x142369a3b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11337;

    // 0x142369a3f: or r15, rsi
    r15 = v11912;

    // 0x142369a46: sub r8, rax
    r8 = t303;

    // 0x142369a49: mov rcx, rdi
    rcx = v11902;

    // 0x142369a4c: xor rcx, qword ptr [rbp - 0x38]
    rcx = t304;

    // 0x142369a50: mov r10, rcx
    r10 = v11935;

    // 0x142369a57: sub r10, rax
    r10 = t305;

    // 0x142369a64: imul r11, rcx
    r11 = t306;

    // 0x142369a68: sub r11, rax
    r11 = t307;

    // 0x142369a6b: add rax, rdx
    rax = v11856;

    // 0x142369a6e: sub r8, rdx
    r8 = v11925;

    // 0x142369a71: sub r10, rdx
    r10 = v11955;

    // 0x142369a74: sub r11, rdx
    r11 = v11969;

    // 0x142369a7c: add rax, r8
    rax = v11977;

    // 0x142369a7f: sub r10, r8
    r10 = v11993;

    // 0x142369a82: sub r11, r8
    r11 = v12001;

    // 0x142369a85: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10056;

    // 0x142369a8d: add rax, r10
    rax = v12013;

    // 0x142369a90: sub r11, r10
    r11 = v12029;

    // 0x142369a97: add r11, rax
    r11 = v12043;

    // 0x142369a9a: mov rax, qword ptr [rbp - 0x30]
    rax = v11782;

    // 0x142369ab1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v11070;

    // 0x142369ab8: imul rdx, r10
    rdx = t308;

    // 0x142369abc: mov rax, qword ptr [rbp - 0xb0]
    rax = v11122;

    // 0x142369ac3: sub rdx, rax
    rdx = t309;

    // 0x142369ac6: imul rdx, r14
    rdx = t310;

    // 0x142369aca: add rdx, rax
    rdx = t311;

    // 0x142369ad7: imul rax, r10
    rax = t312;

    // 0x142369ae5: imul r8, r10
    r8 = t313;

    // 0x142369ae9: sub r10, rdx
    r10 = t314;

    // 0x142369af0: sub rax, rdx
    rax = t315;

    // 0x142369af3: sub rax, rsi
    rax = v12149;

    // 0x142369afb: sub r8, rdx
    r8 = t316;

    // 0x142369afe: sub r8, rsi
    r8 = v12169;

    // 0x142369b05: sub r8, rax
    r8 = v12177;

    // 0x142369b08: sub r10, r11
    r10 = v12137;

    // 0x142369b0b: add rdx, r11
    rdx = v12117;

    // 0x142369b0e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10025;

    // 0x142369b15: or rsi, rcx
    rsi = v12037;

    // 0x142369b18: or rsi, qword ptr [rbp - 0x80]
    rsi = v9686;

    // 0x142369b20: sub r8, r10
    r8 = v12187;

    // 0x142369b23: add rdx, r10
    rdx = v12203;

    // 0x142369b26: mov r14, r9
    r14 = v11766;

    // 0x142369b2d: add rdx, r8
    rdx = v12239;

    // 0x142369b43: mov r9, qword ptr [rbp - 0x78]
    r9 = v9642;

    // 0x142369b4b: or rsi, r15
    rsi = v11914;

    // 0x142369b4e: mov r8, rsi
    r8 = v12282;

    // 0x142369b63: add r10, rdx
    r10 = v12278;

    // 0x142369b78: add r8, rax
    r8 = v12315;

    // 0x142369b7f: add r8, r10
    r8 = v12301;

    // 0x142369b87: mov rax, rbx
    rax = v11208;

    // 0x142369b8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v11096;

    // 0x142369b91: or rax, rcx
    rax = v12352;

    // 0x142369b94: lea rdx, [rbx + rcx]
    rdx = v12352;

    // 0x142369b98: mov r8, rdx
    r8 = v12361;

    // 0x142369ba8: mov r10, rbx
    r10 = v11208;

    // 0x142369bae: and r8, r9
    r8 = t317;

    // 0x142369bb5: mov r11, rcx
    r11 = v12352;

    // 0x142369bb8: shr r11, 0x28
    r11 = t318;

    // 0x142369bbe: or eax, r11d
    rax = t319;

    // 0x142369bc4: adc ebx, r11d
    rbx = t320;

    // 0x142369bcd: sbb ebx, eax
    rbx = t321;

    // 0x142369bcf: shl rbx, 0x28
    rbx = t322;

    // 0x142369bd3: or rbx, rdx
    rbx = v12458;

    // 0x142369bd6: mov r8, qword ptr [rbp - 0x28]
    r8 = v11311;

    // 0x142369bda: mov rax, r8
    rax = v12472;

    // 0x142369bdd: mov r9, r14
    r9 = v12247;

    // 0x142369be0: or rax, r14
    rax = v12474;

    // 0x142369be3: or rax, rsi
    rax = v12478;

    // 0x142369be6: sub rcx, rbx
    rcx = t323;

    // 0x142369be9: imul rcx, rax
    rcx = t324;

    // 0x142369bed: add rcx, rbx
    rcx = t325;

    // 0x142369bf8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11109;

    // 0x142369bff: sub rcx, rbx
    rcx = t326;

    // 0x142369c02: imul rcx, rax
    rcx = t327;

    // 0x142369c06: add rcx, rbx
    rcx = t328;

    // 0x142369c1b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10649;

    // 0x142369c22: imul rax, rcx
    rax = t329;

    // 0x142369c26: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9011;

    // 0x142369c2a: sub rcx, rdx
    rcx = v12558;

    // 0x142369c32: sub rdi, rdx
    rdi = v11902;

    // 0x142369c35: add rdx, rcx
    rdx = v12574;

    // 0x142369c38: sub rax, rdx
    rax = v12560;

    // 0x142369c40: add rdx, rax
    rdx = v12602;

    // 0x142369c43: sub rdi, rcx
    rdi = v12578;

    // 0x142369c46: add rcx, rax
    rcx = v12602;

    // 0x142369c49: sub rdi, rax
    rdi = v12614;

    // 0x142369c4f: mov r14, qword ptr [rbp - 0x48]
    r14 = v10038;

    // 0x142369c57: add rdx, rcx
    rdx = v12648;

    // 0x142369c5a: sub rdi, rcx
    rdi = v12630;

    // 0x142369c5d: mov r11, r9
    r11 = v12476;

    // 0x142369c60: mov r10, qword ptr [rbp - 0x20]
    r10 = v10056;

    // 0x142369c64: or r11, r10
    r11 = v12670;

    // 0x142369c6b: add rdi, rdx
    rdi = v12652;

    // 0x142369c76: mov rax, qword ptr [rbp - 0x130]
    rax = v10460;

    // 0x142369c85: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10761;

    // 0x142369c8c: mov rax, qword ptr [rbp - 0xd8]
    rax = v11191;

    // 0x142369c93: sub rcx, rax
    rcx = v12715;

    // 0x142369c96: imul rcx, r8
    rcx = t330;

    // 0x142369c9a: add rcx, rax
    rcx = v12727;

    // 0x142369c9d: or r15, r14
    r15 = v12646;

    // 0x142369ca0: mov rax, qword ptr [rbp - 0x38]
    rax = v10746;

    // 0x142369ca4: sub rax, rcx
    rax = t331;

    // 0x142369ca7: mov rdx, rcx
    rdx = v12731;

    // 0x142369cae: mov rsi, rax
    rsi = v12758;

    // 0x142369cbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11935;

    // 0x142369cbf: imul rax, rcx
    rax = t332;

    // 0x142369cc3: sub rcx, rdx
    rcx = t333;

    // 0x142369cc6: sub rax, rdx
    rax = t334;

    // 0x142369cc9: add rdx, rsi
    rdx = v12756;

    // 0x142369ccc: sub rcx, rsi
    rcx = v12772;

    // 0x142369ccf: sub rax, rsi
    rax = v12780;

    // 0x142369cd6: add rdx, rcx
    rdx = v12788;

    // 0x142369cd9: sub rax, rcx
    rax = v12804;

    // 0x142369ce0: add rax, rdx
    rax = v12816;

    // 0x142369ceb: mov al, byte ptr [rbp - 1]
    rax = t335;

    // 0x142369cee: and al, byte ptr [rbp - 2]
    rax = t335;

    // 0x142369cf1: and al, byte ptr [rbp - 3]
    rax = t335;

    // 0x142369cf7: mov r9, qword ptr [rbp - 0x68]
    r9 = v8907;

    // 0x142369d04: mov r15, qword ptr [rbp - 0xe0]
    r15 = v11135;

    // 0x142369d0b: mov rax, r15
    rax = v12889;

    // 0x142369d2d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11148;

    // 0x142369d3c: add rdi, rdx
    rdi = v12906;

    // 0x142369d3f: add rdi, rsi
    rdi = v12899;

    // 0x142369d42: add rax, r15
    rax = v12889;

    // 0x142369d58: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9318;

    // 0x142369d5f: mov rax, qword ptr [rbp - 0xf8]
    rax = v11212;

    // 0x142369d66: sub rsi, rax
    rsi = v12974;

    // 0x142369d69: imul r8, rsi
    r8 = t336;

    // 0x142369d6d: add rax, r8
    rax = v12986;

    // 0x142369d70: mov rbx, rax
    rbx = v12990;

    // 0x142369d7d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9642;

    // 0x142369d85: sub rdi, rbx
    rdi = t337;

    // 0x142369d88: mov r15, qword ptr [rbp - 0x18]
    r15 = v11337;

    // 0x142369d90: add r8, rdi
    r8 = v12986;

    // 0x142369d93: sub rsi, r8
    rsi = t338;

    // 0x142369d96: sub rax, rbx
    rax = t339;

    // 0x142369d99: sub rax, rdi
    rax = v13038;

    // 0x142369d9c: mov r10, qword ptr [rbp - 0x10]
    r10 = v11380;

    // 0x142369da4: sub rsi, rax
    rsi = v13030;

    // 0x142369dab: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11083;

    // 0x142369db2: sub rdx, rbx
    rdx = t340;

    // 0x142369db5: sub rdx, rdi
    rdx = v13074;

    // 0x142369db8: sub rdx, rax
    rdx = v13082;

    // 0x142369dbb: sub rdx, rsi
    rdx = v13090;

    // 0x142369dc2: add rdi, rbx
    rdi = v12998;

    // 0x142369dc5: add rdi, rax
    rdi = v13110;

    // 0x142369dc8: add rdi, rsi
    rdi = v13118;

    // 0x142369dcb: add rdi, rdx
    rdi = v13126;

    // 0x142369dce: mov rbx, qword ptr [rbp - 0x118]
    rbx = v11161;

    // 0x142369dd5: mov rax, rbx
    rax = v13142;

    // 0x142369df7: mov r11, qword ptr [rbp - 0x120]
    r11 = v11174;

    // 0x142369e06: add r8, rdx
    r8 = v13159;

    // 0x142369e09: add r8, rsi
    r8 = v13152;

    // 0x142369e0c: add rax, rbx
    rax = v13142;

    // 0x142369e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11055;

    // 0x142369e3b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11451;

    // 0x142369e5a: sub r13, rdx
    r13 = v13271;

    // 0x142369e6a: add rdx, rcx
    rdx = v13251;

    // 0x142369e7a: mov r11, qword ptr [rbp - 0x88]
    r11 = v10007;

    // 0x142369e85: add rcx, rax
    rcx = v13311;

    // 0x142369e9a: add rax, qword ptr [rbp - 0x58]
    rax = t341;

    // 0x142369ea3: mov r9, qword ptr [rbp - 0x138]
    r9 = v10121;

    // 0x142369eaa: mov rdx, rsi
    rdx = v13247;

    // 0x142369ebd: add rcx, rax
    rcx = v13372;

    // 0x142369ed2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11311;

    // 0x142369ed6: imul rax, rcx
    rax = t342;

    // 0x142369ee4: imul rdx, rcx
    rdx = t343;

    // 0x142369ef2: add rcx, rdx
    rcx = t344;

    // 0x142369ef9: sub rdx, rcx
    rdx = v13409;

    // 0x142369f06: add rsi, rdx
    rsi = t345;

    // 0x142369f0d: sub rdx, rsi
    rdx = v13427;

    // 0x142369f1a: add rdi, rdx
    rdi = t346;

    // 0x142369f21: sub rdx, rdi
    rdx = v13449;

    // 0x142369f2e: add r8, rdx
    r8 = t347;

    // 0x142369f36: sub rdx, r8
    rdx = v13471;

    // 0x142369f43: add rdx, r10
    rdx = t348;

    // 0x142369f46: add rdx, 0x94e6e
    rdx = t349;

    // 0x142369f51: add rax, r9
    rax = t350;

    // 0x142369f54: add rax, rcx
    rax = v13523;

    // 0x142369f57: add rax, rsi
    rax = v13531;

    // 0x142369f5a: add rax, rdi
    rax = v13539;

    // 0x142369f5d: add rax, r8
    rax = v13547;

    // 0x142369f60: add rax, rdx
    rax = v13555;

    // 0x142369f6d: add rcx, rax
    rcx = t351;

    // 0x142369f70: add rcx, qword ptr [rbp - 0x30]
    rcx = t352;

    // 0x142369f7b: pop rbp
    rbp = v8709;

    // 0x1403cec44: mov rsp, r12
    rsp = v10119;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12063;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12253;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12331;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12504;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12537;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12683;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8144;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8177;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8208;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12702;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12836;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13134;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13621;

    // 0x14014ff7b: mov rax, rcx
    rax = v13615;

    // 0x14014ff88: mov r10, rsi
    r10 = v13749;

    // 0x14014ff8b: imul r10, r8
    r10 = t353;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13757;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t354;

    // 0x14014ff96: mov rcx, r10
    rcx = v13757;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t355;

    // 0x14014ff9d: shr rbx, cl
    rbx = t356;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13671;

    // 0x14014ffa3: xor rbx, r10
    rbx = t357;

    // 0x14014ffa6: imul rbx, r8
    rbx = t358;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t359;

    // 0x14014ffad: shl rax, 0x30
    rax = t360;

    // 0x14014ffb1: or rax, r9
    rax = t361;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t362;

    // 0x14014ffc9: neg rcx
    rcx = t363;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t364;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t365;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t366;

    // 0x14014fff8: imul rdx, rbx
    rdx = t367;

    // 0x140150003: sub r9, rdx
    r9 = t368;

    // 0x140150006: mov rdx, rax
    rdx = v13813;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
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
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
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
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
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
    *(uint8_t*)0x7fff001feecf = t390;
    *(uint8_t*)0x7fff001feece = t391;
    *(uint8_t*)0x7fff001feecd = t392;
    *(uint8_t*)0x7fff001feecc = t393;
    *(uint8_t*)0x7fff001feecb = t394;
    *(uint8_t*)0x7fff001feeca = t395;
    *(uint8_t*)0x7fff001feec9 = t396;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t411;
    *(uint8_t*)0x7fff001fef3e = t412;
    *(uint8_t*)0x7fff001fef3d = t413;
    *(uint8_t*)0x7fff001fef3c = t414;
    *(uint8_t*)0x7fff001fef3b = t415;
    *(uint8_t*)0x7fff001fef3a = t416;
    *(uint8_t*)0x7fff001fef39 = t417;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403ece6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009ba96: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009baa7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14111add7: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14111adea: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14111ae0b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd70273f67d08bec3;

    // 0x14111ae0e: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14111ae1e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd70273f67d08bec4;

    // 0x14111ae25: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2840;

    // 0x14111ae40: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2864;

    // 0x14111ae57: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x14111ae82: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14111aee5: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3009;

    // 0x14111aef0: cmp r10, rcx
    *(bytes<0>*)<sym> = v3038;

    // 0x14111aef3: adc r11d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x14111af73: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14111afb2: mov r15d, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x14111afb5: mov dword ptr [rbp - 0xc4], r14d
    *(uint8_t*)0x7fff001fed6c = t455;
    *(uint32_t*)0x7fff001fed6c = t454;

    // 0x14111aff4: cmp r14, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x14111affa: mov r10d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x14111affd: mov dword ptr [rbp - 0xc0], ebx
    *(uint32_t*)0x7fff001fed70 = t457;

    // 0x14111b02d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t458;
    *(uint8_t*)0x7fff001feda6 = t459;
    *(uint8_t*)0x7fff001feda5 = t460;
    *(uint8_t*)0x7fff001feda4 = t461;
    *(uint8_t*)0x7fff001feda3 = t462;
    *(uint8_t*)0x7fff001feda2 = t463;
    *(uint8_t*)0x7fff001feda1 = t464;
    *(uint64_t*)0x7fff001feda0 = v3441;

    // 0x14111b037: and ebx, r10d
    *(bytes<0>*)<sym> = t465;

    // 0x14111b059: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14111b05c: adc edx, edi
    *(bytes<0>*)<sym> = t466;

    // 0x14111b0ca: cmp r14, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x14111b0d1: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t468;
    *(uint8_t*)0x7fff001fee2e = t468;

    // 0x14111b10e: cmp r11, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x14111b115: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t470;
    *(uint8_t*)0x7fff001fee2d = t470;

    // 0x14111b145: mov ecx, r11d
    *(bytes<0>*)<sym> = t471;

    // 0x14111b155: cmp r10, rdx
    *(bytes<0>*)<sym> = t472;

    // 0x14111b160: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint32_t*)0x7fff001fed74 = t474;

    // 0x14111b166: movzx ecx, cl
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x14111b169: and ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x14111b16b: or ecx, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x14111b170: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t479;
    *(uint8_t*)0x7fff001fee0e = t480;
    *(uint8_t*)0x7fff001fee0d = t481;
    *(uint8_t*)0x7fff001fee0c = t482;
    *(uint8_t*)0x7fff001fee0b = t483;
    *(uint8_t*)0x7fff001fee0a = t484;
    *(uint8_t*)0x7fff001fee09 = t485;
    *(uint64_t*)0x7fff001fee08 = v3830;

    // 0x14111b17e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3852;

    // 0x14111b1a2: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3903;

    // 0x14111b1b5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x62f1d221cba95c3;

    // 0x14111b1bb: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3937;

    // 0x14111b1ce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x62f1d221cba95c4;

    // 0x14111b1d4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3967;

    // 0x14111b24d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4102;

    // 0x14111b25e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3982;

    // 0x14111b287: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4082;

    // 0x14111b29a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4211;

    // 0x14111b2a2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4229;

    // 0x14111b2e4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14111b2ea: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4324;

    // 0x14111b411: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7f3d81e89f88128;

    // 0x14111b425: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4685;

    // 0x14111b4c0: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4800;

    // 0x14111b520: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4976;

    // 0x14111b624: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v5285;

    // 0x14111b645: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5320;

    // 0x14111b669: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5381;

    // 0x14111b673: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5401;

    // 0x14111b67d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5419;

    // 0x14111b706: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5534;

    // 0x14111b730: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v5583;

    // 0x14111b73b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t486;
    *(uint8_t*)0x7fff001fed2e = t487;
    *(uint8_t*)0x7fff001fed2d = t488;
    *(uint8_t*)0x7fff001fed2c = t489;
    *(uint8_t*)0x7fff001fed2b = t490;
    *(uint8_t*)0x7fff001fed2a = t491;
    *(uint8_t*)0x7fff001fed29 = t492;
    *(uint64_t*)0x7fff001fed28 = v5601;

    // 0x14111b745: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t493;
    *(uint8_t*)0x7fff001fed1e = t494;
    *(uint8_t*)0x7fff001fed1d = t495;
    *(uint8_t*)0x7fff001fed1c = t496;
    *(uint8_t*)0x7fff001fed1b = t497;
    *(uint8_t*)0x7fff001fed1a = t498;
    *(uint8_t*)0x7fff001fed19 = t499;
    *(uint64_t*)0x7fff001fed18 = v5614;

    // 0x14111b758: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5649;

    // 0x14111b76e: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v5671;

    // 0x14111b778: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v5686;

    // 0x14111b789: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t500;
    *(uint8_t*)0x7fff001fed16 = t501;
    *(uint8_t*)0x7fff001fed15 = t502;
    *(uint8_t*)0x7fff001fed14 = t503;
    *(uint8_t*)0x7fff001fed13 = t504;
    *(uint8_t*)0x7fff001fed12 = t505;
    *(uint8_t*)0x7fff001fed11 = t506;
    *(uint64_t*)0x7fff001fed10 = v5707;

    // 0x14111b798: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t507;
    *(uint8_t*)0x7fff001fedae = t508;
    *(uint8_t*)0x7fff001fedad = t509;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint8_t*)0x7fff001fedab = t511;
    *(uint8_t*)0x7fff001fedaa = t512;
    *(uint8_t*)0x7fff001feda9 = t513;
    *(uint64_t*)0x7fff001feda8 = v5726;

    // 0x14111b7b7: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5765;

    // 0x14111b866: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t514;
    *(uint8_t*)0x7fff001fed3e = t515;
    *(uint8_t*)0x7fff001fed3d = t516;
    *(uint8_t*)0x7fff001fed3c = t517;
    *(uint8_t*)0x7fff001fed3b = t518;
    *(uint8_t*)0x7fff001fed3a = t519;
    *(uint8_t*)0x7fff001fed39 = t520;
    *(uint64_t*)0x7fff001fed38 = v5962;

    // 0x14111b871: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t521;
    *(uint8_t*)0x7fff001fed36 = t522;
    *(uint8_t*)0x7fff001fed35 = t523;
    *(uint8_t*)0x7fff001fed34 = t524;
    *(uint8_t*)0x7fff001fed33 = t525;
    *(uint8_t*)0x7fff001fed32 = t526;
    *(uint8_t*)0x7fff001fed31 = t527;
    *(uint64_t*)0x7fff001fed30 = v5975;

    // 0x14111b87f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t528;
    *(uint8_t*)0x7fff001fecee = t529;
    *(uint8_t*)0x7fff001feced = t530;
    *(uint8_t*)0x7fff001fecec = t531;
    *(uint8_t*)0x7fff001feceb = t532;
    *(uint8_t*)0x7fff001fecea = t533;
    *(uint8_t*)0x7fff001fece9 = t534;
    *(uint64_t*)0x7fff001fece8 = v5988;

    // 0x14111b88d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t535;
    *(uint8_t*)0x7fff001fece6 = t536;
    *(uint8_t*)0x7fff001fece5 = t537;
    *(uint8_t*)0x7fff001fece4 = t538;
    *(uint8_t*)0x7fff001fece3 = t539;
    *(uint8_t*)0x7fff001fece2 = t540;
    *(uint8_t*)0x7fff001fece1 = t541;
    *(uint64_t*)0x7fff001fece0 = v6001;

    // 0x14111b89b: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6014;

    // 0x14111b8a6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t542;
    *(uint8_t*)0x7fff001fedfe = t543;
    *(uint8_t*)0x7fff001fedfd = t544;
    *(uint8_t*)0x7fff001fedfc = t545;
    *(uint8_t*)0x7fff001fedfb = t546;
    *(uint8_t*)0x7fff001fedfa = t547;
    *(uint8_t*)0x7fff001fedf9 = t548;
    *(uint64_t*)0x7fff001fedf8 = v6027;

    // 0x14111b8b1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6040;

    // 0x14111b8bc: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t549;
    *(uint8_t*)0x7fff001fecf6 = t550;
    *(uint8_t*)0x7fff001fecf5 = t551;
    *(uint8_t*)0x7fff001fecf4 = t552;
    *(uint8_t*)0x7fff001fecf3 = t553;
    *(uint8_t*)0x7fff001fecf2 = t554;
    *(uint8_t*)0x7fff001fecf1 = t555;
    *(uint64_t*)0x7fff001fecf0 = v6053;

    // 0x14111b8d9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6080;

    // 0x14111b8dd: mov qword ptr [rbx + rcx], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x27;
    *(uint8_t*)0x7fff001fecd1 = 0xc2;
    *(uint64_t*)0x7fff001fecd0 = v5954;

    // 0x14111b8fc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6125;

    // 0x14111b90d: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6145;

    // 0x14111b914: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v5307;

    // 0x14111b924: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t556;
    *(uint8_t*)0x7fff001fecfe = t557;
    *(uint8_t*)0x7fff001fecfd = t558;
    *(uint8_t*)0x7fff001fecfc = t559;
    *(uint8_t*)0x7fff001fecfb = t560;
    *(uint8_t*)0x7fff001fecfa = t561;
    *(uint8_t*)0x7fff001fecf9 = t562;
    *(uint64_t*)0x7fff001fecf8 = v6178;

    // 0x14111b973: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t563;
    *(uint8_t*)0x7fff001fee0e = t564;
    *(uint8_t*)0x7fff001fee0d = t565;
    *(uint8_t*)0x7fff001fee0c = t566;
    *(uint8_t*)0x7fff001fee0b = t567;
    *(uint8_t*)0x7fff001fee0a = t568;
    *(uint8_t*)0x7fff001fee09 = t569;
    *(uint64_t*)0x7fff001fee08 = v6256;

    // 0x14111b9a2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6312;

    // 0x14111b9b7: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6301;

    // 0x14111ba06: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v6446;

    // 0x14111babc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6689;

    // 0x14111bb57: mov ecx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t474;

    // 0x14111bb63: mov edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x14111bb76: movzx edx, dl
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x14111bb79: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t573;
    *(uint8_t*)0x7fff001feda6 = t574;
    *(uint8_t*)0x7fff001feda5 = t575;
    *(uint8_t*)0x7fff001feda4 = t576;
    *(uint8_t*)0x7fff001feda3 = t577;
    *(uint8_t*)0x7fff001feda2 = t578;
    *(uint8_t*)0x7fff001feda1 = t579;
    *(uint64_t*)0x7fff001feda0 = v6922;

    // 0x14111bd82: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t580;
    *(uint8_t*)0x7fff001fedee = t581;
    *(uint8_t*)0x7fff001feded = t582;
    *(uint8_t*)0x7fff001fedec = t583;
    *(uint8_t*)0x7fff001fedeb = t584;
    *(uint8_t*)0x7fff001fedea = t585;
    *(uint8_t*)0x7fff001fede9 = t586;
    *(uint64_t*)0x7fff001fede8 = v7513;

    // 0x14111bd86: add qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t580;
    *(uint8_t*)0x7fff001fee06 = t581;
    *(uint8_t*)0x7fff001fee05 = t582;
    *(uint8_t*)0x7fff001fee04 = t583;
    *(uint8_t*)0x7fff001fee03 = t584;
    *(uint8_t*)0x7fff001fee02 = t585;
    *(uint8_t*)0x7fff001fee01 = t586;
    *(uint64_t*)0x7fff001fee00 = v7513;

    // 0x14111bda8: or r11d, r10d
    *(bytes<0>*)<sym> = t587;

    // 0x14111bdab: cmp r9, rdx
    *(bytes<0>*)<sym> = v7560;

    // 0x14111bdae: adc r13d, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x14111bdb4: cmp r9, rax
    *(bytes<0>*)<sym> = v7560;

    // 0x14111bdb7: sbb r13d, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x14111be51: mov eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t457;

    // 0x14111be5d: mov edi, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14111be6c: mov r11d, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x14111be72: cmp al, r8b
    *(bytes<0>*)<sym> = t592;

    // 0x14111be7d: cmp r8b, r11b
    *(bytes<0>*)<sym> = t593;

    // 0x14111be80: mov ebx, edi
    *(bytes<0>*)<sym> = t594;

    // 0x14111be85: lea eax, [rbx*8]
    *(bytes<0>*)<sym> = t595;

    // 0x14111be8f: cmp bl, dil
    *(bytes<0>*)<sym> = t596;

    // 0x14111be9d: mov qword ptr [rdi], r11
    *(uint64_t*)0x7fff001fee40 = v7890;

    // 0x14111bea0: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v6996;

    // 0x14111bea4: mov qword ptr [rdi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t604;
    *(uint8_t*)0x7fff001fee76 = t605;
    *(uint8_t*)0x7fff001fee75 = t606;
    *(uint8_t*)0x7fff001fee74 = t607;
    *(uint8_t*)0x7fff001fee73 = t608;
    *(uint8_t*)0x7fff001fee72 = t609;
    *(uint8_t*)0x7fff001fee71 = t610;
    *(uint64_t*)0x7fff001fee70 = v7184;

    // 0x14111bea8: mov qword ptr [rdi + 0x50], rsi
    *(uint64_t*)0x7fff001fee90 = v7480;

    // 0x14111beac: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t611;
    *(uint8_t*)0x7fff001fef2e = t612;
    *(uint8_t*)0x7fff001fef2d = t613;
    *(uint8_t*)0x7fff001fef2c = t614;
    *(uint8_t*)0x7fff001fef2b = t615;
    *(uint8_t*)0x7fff001fef2a = t616;
    *(uint8_t*)0x7fff001fef29 = t617;
    *(uint64_t*)0x7fff001fef28 = v7721;

    // 0x14111bed1: movzx eax, al
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x14111bf1d: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8073;

    // 0x14111bf6b: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t620;
    *(uint8_t*)0x7fff001fef46 = t621;
    *(uint8_t*)0x7fff001fef45 = t622;
    *(uint8_t*)0x7fff001fef44 = t623;
    *(uint8_t*)0x7fff001fef43 = t624;
    *(uint8_t*)0x7fff001fef42 = t625;
    *(uint8_t*)0x7fff001fef41 = t626;
    *(uint64_t*)0x7fff001fef40 = v8144;

    // 0x14111bf8f: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8177;

    // 0x14111bfb0: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t627;
    *(uint8_t*)0x7fff001fef66 = t628;
    *(uint8_t*)0x7fff001fef65 = t629;
    *(uint8_t*)0x7fff001fef64 = t630;
    *(uint8_t*)0x7fff001fef63 = t631;
    *(uint8_t*)0x7fff001fef62 = t632;
    *(uint8_t*)0x7fff001fef61 = t633;
    *(uint64_t*)0x7fff001fef60 = v8208;

    // 0x14111bfd1: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v8239;

    // 0x14111bfe0: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t634;
    *(uint8_t*)0x7fff001fef96 = t635;
    *(uint8_t*)0x7fff001fef95 = t636;
    *(uint8_t*)0x7fff001fef94 = t637;
    *(uint8_t*)0x7fff001fef93 = t638;
    *(uint8_t*)0x7fff001fef92 = t639;
    *(uint8_t*)0x7fff001fef91 = t640;
    *(uint64_t*)0x7fff001fef90 = v8258;

    // 0x14111c054: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t641;
    *(uint8_t*)0x7fff001fefb6 = t642;
    *(uint8_t*)0x7fff001fefb5 = t643;
    *(uint8_t*)0x7fff001fefb4 = t644;
    *(uint8_t*)0x7fff001fefb3 = t645;
    *(uint8_t*)0x7fff001fefb2 = t646;
    *(uint8_t*)0x7fff001fefb1 = t647;
    *(uint64_t*)0x7fff001fefb0 = v8395;

    // 0x14111c0b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8502;

    // 0x142368f82: push rbp
    *(uint8_t*)0x7fff001fee37 = t648;
    *(uint8_t*)0x7fff001fee36 = t649;
    *(uint8_t*)0x7fff001fee35 = t650;
    *(uint8_t*)0x7fff001fee34 = t651;
    *(uint8_t*)0x7fff001fee33 = t652;
    *(uint8_t*)0x7fff001fee32 = t653;
    *(uint8_t*)0x7fff001fee31 = t654;
    *(uint64_t*)0x7fff001fee30 = v8709;

    // 0x142368fc1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfd81b0bd4948d435;

    // 0x142368fc7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8770;

    // 0x142368fd7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfd81b0bd4948d436;

    // 0x142368fe0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8800;

    // 0x142368feb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8736;

    // 0x142368ff2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8828;

    // 0x142369013: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8879;

    // 0x142369026: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf63d68f6ea5e867e;

    // 0x14236902c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8917;

    // 0x14236903c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd01444a54013d106;

    // 0x142369042: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8947;

    // 0x1423690b7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9080;

    // 0x1423690bf: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v9098;

    // 0x1423690d0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9011;

    // 0x1423690f6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9060;

    // 0x14236910a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9200;

    // 0x142369151: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2f;
    *(uint8_t*)0x7fff001fed0e = 0xf8;
    *(uint8_t*)0x7fff001fed0d = 0xe7;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0xd9;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v9287;

    // 0x14236915c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7947;

    // 0x1423691d3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t655;
    *(uint8_t*)0x7fff001fed96 = t656;
    *(uint8_t*)0x7fff001fed95 = t657;
    *(uint8_t*)0x7fff001fed94 = t658;
    *(uint8_t*)0x7fff001fed93 = t659;
    *(uint8_t*)0x7fff001fed92 = t660;
    *(uint8_t*)0x7fff001fed91 = t661;
    *(uint64_t*)0x7fff001fed90 = v9318;

    // 0x142369206: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t662;
    *(uint8_t*)0x7fff001fed2e = t663;
    *(uint8_t*)0x7fff001fed2d = t664;
    *(uint8_t*)0x7fff001fed2c = t665;
    *(uint8_t*)0x7fff001fed2b = t666;
    *(uint8_t*)0x7fff001fed2a = t667;
    *(uint8_t*)0x7fff001fed29 = t668;
    *(uint64_t*)0x7fff001fed28 = v9418;

    // 0x142369220: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xa0;
    *(uint8_t*)0x7fff001fedce = 0x4c;
    *(uint8_t*)0x7fff001fedcd = 0x39;
    *(uint8_t*)0x7fff001fedcc = 0x5b;
    *(uint8_t*)0x7fff001fedcb = 0xe0;
    *(uint8_t*)0x7fff001fedca = 0xc8;
    *(uint8_t*)0x7fff001fedc9 = 0xa0;
    *(uint64_t*)0x7fff001fedc8 = v8907;

    // 0x142369271: cmp r13, rax
    *(bytes<0>*)<sym> = t669;

    // 0x1423692a8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9686;

    // 0x1423692fc: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd93acf6cb91e11c3;

    // 0x142369303: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142369314: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0x64;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0x6b;
    *(uint8_t*)0x7fff001fedbb = 0x37;
    *(uint8_t*)0x7fff001fedba = 0xd1;
    *(uint8_t*)0x7fff001fedb9 = 0x14;
    *(uint64_t*)0x7fff001fedb8 = v9642;

    // 0x14236933a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x6;
    *(uint8_t*)0x7fff001fed4e = 0xb5;
    *(uint8_t*)0x7fff001fed4d = 0xd7;
    *(uint8_t*)0x7fff001fed4c = 0xa4;
    *(uint8_t*)0x7fff001fed4b = 0xdf;
    *(uint8_t*)0x7fff001fed4a = 0x89;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v9711;

    // 0x14236934b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa9629378867e6571;

    // 0x142369352: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14236938c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3c474e4b278a3b64;

    // 0x142369392: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423693ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10007;

    // 0x1423693b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10025;

    // 0x1423693c2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10038;

    // 0x1423693ca: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10056;

    // 0x142369443: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v10169;

    // 0x14236946b: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v10121;

    // 0x142369545: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10460;

    // 0x1423695aa: cmp r10, r14
    *(bytes<0>*)<sym> = v10588;

    // 0x1423695ad: adc ebx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x1423695b2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423695be: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t671;
    *(uint8_t*)0x7fff001fed36 = t672;
    *(uint8_t*)0x7fff001fed35 = t673;
    *(uint8_t*)0x7fff001fed34 = t674;
    *(uint8_t*)0x7fff001fed33 = t675;
    *(uint8_t*)0x7fff001fed32 = t676;
    *(uint8_t*)0x7fff001fed31 = t677;
    *(uint64_t*)0x7fff001fed30 = v10649;

    // 0x142369619: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t678;
    *(uint8_t*)0x7fff001fedfe = t679;
    *(uint8_t*)0x7fff001fedfd = t680;
    *(uint8_t*)0x7fff001fedfc = t681;
    *(uint8_t*)0x7fff001fedfb = t682;
    *(uint8_t*)0x7fff001fedfa = t683;
    *(uint8_t*)0x7fff001fedf9 = t684;
    *(uint64_t*)0x7fff001fedf8 = v10746;

    // 0x1423696d6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t685;
    *(uint8_t*)0x7fff001fed66 = t686;
    *(uint8_t*)0x7fff001fed65 = t687;
    *(uint8_t*)0x7fff001fed64 = t688;
    *(uint8_t*)0x7fff001fed63 = t689;
    *(uint8_t*)0x7fff001fed62 = t690;
    *(uint8_t*)0x7fff001fed61 = t691;
    *(uint64_t*)0x7fff001fed60 = v10761;

    // 0x142369722: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0x12;
    *(uint8_t*)0x7fff001fedf4 = 0xe;
    *(uint8_t*)0x7fff001fedf3 = 0x8c;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xb9;
    *(uint64_t*)0x7fff001fedf0 = v11055;

    // 0x142369730: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t692;
    *(uint8_t*)0x7fff001fed7e = t693;
    *(uint8_t*)0x7fff001fed7d = t694;
    *(uint8_t*)0x7fff001fed7c = t695;
    *(uint8_t*)0x7fff001fed7b = t696;
    *(uint8_t*)0x7fff001fed7a = t697;
    *(uint8_t*)0x7fff001fed79 = t698;
    *(uint64_t*)0x7fff001fed78 = v11070;

    // 0x14236973c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v11083;

    // 0x14236974b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t699;
    *(uint8_t*)0x7fff001fed76 = t700;
    *(uint8_t*)0x7fff001fed75 = t701;
    *(uint8_t*)0x7fff001fed74 = t702;
    *(uint8_t*)0x7fff001fed73 = t703;
    *(uint8_t*)0x7fff001fed72 = t704;
    *(uint8_t*)0x7fff001fed71 = t705;
    *(uint64_t*)0x7fff001fed70 = v11096;

    // 0x14236975a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t706;
    *(uint8_t*)0x7fff001fed6e = t707;
    *(uint8_t*)0x7fff001fed6d = t708;
    *(uint8_t*)0x7fff001fed6c = t709;
    *(uint8_t*)0x7fff001fed6b = t710;
    *(uint8_t*)0x7fff001fed6a = t711;
    *(uint8_t*)0x7fff001fed69 = t712;
    *(uint64_t*)0x7fff001fed68 = v11109;

    // 0x142369769: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t713;
    *(uint8_t*)0x7fff001fed86 = t714;
    *(uint8_t*)0x7fff001fed85 = t715;
    *(uint8_t*)0x7fff001fed84 = t716;
    *(uint8_t*)0x7fff001fed83 = t717;
    *(uint8_t*)0x7fff001fed82 = t718;
    *(uint8_t*)0x7fff001fed81 = t719;
    *(uint64_t*)0x7fff001fed80 = v11122;

    // 0x142369778: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11135;

    // 0x142369787: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11148;

    // 0x142369796: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11161;

    // 0x1423697a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11174;

    // 0x1423697be: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11191;

    // 0x1423697e5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11212;

    // 0x14236981b: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10809;

    // 0x142369833: cmp r11, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x142369840: and r14d, eax
    *(bytes<0>*)<sym> = t721;

    // 0x14236985c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11337;

    // 0x142369885: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11380;

    // 0x1423698ba: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x4;
    *(uint8_t*)0x7fff001fedd6 = 0x4f;
    *(uint8_t*)0x7fff001fedd5 = 0xae;
    *(uint8_t*)0x7fff001fedd4 = 0x1d;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v11451;

    // 0x142369912: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t722;
    *(uint8_t*)0x7fff001fedde = t723;
    *(uint8_t*)0x7fff001feddd = t724;
    *(uint8_t*)0x7fff001feddc = t725;
    *(uint8_t*)0x7fff001feddb = t726;
    *(uint8_t*)0x7fff001fedda = t727;
    *(uint8_t*)0x7fff001fedd9 = t728;
    *(uint64_t*)0x7fff001fedd8 = v11560;

    // 0x1423699d1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t729;
    *(uint8_t*)0x7fff001fee06 = t730;
    *(uint8_t*)0x7fff001fee05 = t731;
    *(uint8_t*)0x7fff001fee04 = t732;
    *(uint8_t*)0x7fff001fee03 = t733;
    *(uint8_t*)0x7fff001fee02 = t734;
    *(uint8_t*)0x7fff001fee01 = t735;
    *(uint64_t*)0x7fff001fee00 = v11782;

    // 0x1423699f9: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v11311;

    // 0x142369a53: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t743;
    *(uint8_t*)0x7fff001fede6 = t744;
    *(uint8_t*)0x7fff001fede5 = t745;
    *(uint8_t*)0x7fff001fede4 = t746;
    *(uint8_t*)0x7fff001fede3 = t747;
    *(uint8_t*)0x7fff001fede2 = t748;
    *(uint8_t*)0x7fff001fede1 = t749;
    *(uint64_t*)0x7fff001fede0 = v11935;

    // 0x142369a9e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t750;
    *(uint8_t*)0x7fff001fee46 = t751;
    *(uint8_t*)0x7fff001fee45 = t752;
    *(uint8_t*)0x7fff001fee44 = t753;
    *(uint8_t*)0x7fff001fee43 = t754;
    *(uint8_t*)0x7fff001fee42 = t755;
    *(uint8_t*)0x7fff001fee41 = t756;
    *(uint64_t*)0x7fff001fee40 = v12071;

    // 0x142369aa2: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t757;
    *(uint8_t*)0x7fff001fee4e = t758;
    *(uint8_t*)0x7fff001fee4d = t759;
    *(uint8_t*)0x7fff001fee4c = t760;
    *(uint8_t*)0x7fff001fee4b = t761;
    *(uint8_t*)0x7fff001fee4a = t762;
    *(uint8_t*)0x7fff001fee49 = t763;
    *(uint64_t*)0x7fff001fee48 = v12063;

    // 0x142369b30: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t764;
    *(uint8_t*)0x7fff001fee76 = t765;
    *(uint8_t*)0x7fff001fee75 = t766;
    *(uint8_t*)0x7fff001fee74 = t767;
    *(uint8_t*)0x7fff001fee73 = t768;
    *(uint8_t*)0x7fff001fee72 = t769;
    *(uint8_t*)0x7fff001fee71 = t770;
    *(uint64_t*)0x7fff001fee70 = v12253;

    // 0x142369b82: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = 0x55;
    *(uint8_t*)0x7fff001fee96 = 0x36;
    *(uint8_t*)0x7fff001fee95 = 0x4e;
    *(uint8_t*)0x7fff001fee94 = 0x53;
    *(uint8_t*)0x7fff001fee93 = 0x23;
    *(uint8_t*)0x7fff001fee92 = 0xe6;
    *(uint8_t*)0x7fff001fee91 = 0xc6;
    *(uint64_t*)0x7fff001fee90 = v12331;

    // 0x142369bbe: or eax, r11d
    *(bytes<0>*)<sym> = t771;

    // 0x142369bc1: cmp r8, r10
    *(bytes<0>*)<sym> = v12384;

    // 0x142369bc4: adc ebx, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x142369bca: cmp r8, rdx
    *(bytes<0>*)<sym> = v12384;

    // 0x142369bcd: sbb ebx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x142369bf0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t774;
    *(uint8_t*)0x7fff001feece = t775;
    *(uint8_t*)0x7fff001feecd = t776;
    *(uint8_t*)0x7fff001feecc = t777;
    *(uint8_t*)0x7fff001feecb = t778;
    *(uint8_t*)0x7fff001feeca = t779;
    *(uint8_t*)0x7fff001feec9 = t780;
    *(uint64_t*)0x7fff001feec8 = v12504;

    // 0x142369c09: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t781;
    *(uint8_t*)0x7fff001fef2e = t782;
    *(uint8_t*)0x7fff001fef2d = t783;
    *(uint8_t*)0x7fff001fef2c = t784;
    *(uint8_t*)0x7fff001fef2b = t785;
    *(uint8_t*)0x7fff001fef2a = t786;
    *(uint8_t*)0x7fff001fef29 = t787;
    *(uint64_t*)0x7fff001fef28 = v12537;

    // 0x142369c6e: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12683;

    // 0x142369c7d: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12702;

    // 0x142369ce3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t788;
    *(uint8_t*)0x7fff001fef96 = t789;
    *(uint8_t*)0x7fff001fef95 = t790;
    *(uint8_t*)0x7fff001fef94 = t791;
    *(uint8_t*)0x7fff001fef93 = t792;
    *(uint8_t*)0x7fff001fef92 = t793;
    *(uint8_t*)0x7fff001fef91 = t794;
    *(uint64_t*)0x7fff001fef90 = v12836;

    // 0x142369d48: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v12944;

    // 0x142369d50: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12936;

    // 0x142369e12: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t795;
    *(uint8_t*)0x7fff001fefb6 = t796;
    *(uint8_t*)0x7fff001fefb5 = t797;
    *(uint8_t*)0x7fff001fefb4 = t798;
    *(uint8_t*)0x7fff001fefb3 = t799;
    *(uint8_t*)0x7fff001fefb2 = t800;
    *(uint8_t*)0x7fff001fefb1 = t801;
    *(uint64_t*)0x7fff001fefb0 = v13134;

    // 0x142369e1a: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v13197;

    // 0x142369e22: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v13189;

    // 0x142369e88: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13325;

    // 0x142369ec0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13380;

    // 0x1403cec47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x1403cec4c;

    // 0x1403cec54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x1403cec58;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x55;
    *(uint8_t*)0x7fff001feff6 = 0x36;
    *(uint8_t*)0x7fff001feff5 = 0x4e;
    *(uint8_t*)0x7fff001feff4 = 0x53;
    *(uint8_t*)0x7fff001feff3 = 0x23;
    *(uint8_t*)0x7fff001feff2 = 0xe6;
    *(uint8_t*)0x7fff001feff1 = 0xc6;
    *(uint64_t*)0x7fff001feff0 = v13627;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t802;
    *(uint8_t*)0x7fff001fefee = t803;
    *(uint8_t*)0x7fff001fefed = t804;
    *(uint8_t*)0x7fff001fefec = t805;
    *(uint8_t*)0x7fff001fefeb = t806;
    *(uint8_t*)0x7fff001fefea = t807;
    *(uint8_t*)0x7fff001fefe9 = t808;
    *(uint64_t*)0x7fff001fefe8 = v13635;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t809;
    *(uint8_t*)0x7fff001fefe6 = t810;
    *(uint8_t*)0x7fff001fefe5 = t811;
    *(uint8_t*)0x7fff001fefe4 = t812;
    *(uint8_t*)0x7fff001fefe3 = t813;
    *(uint8_t*)0x7fff001fefe2 = t814;
    *(uint8_t*)0x7fff001fefe1 = t815;
    *(uint64_t*)0x7fff001fefe0 = v13667;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t816;
    *(uint8_t*)0x7fff001fefde = t817;
    *(uint8_t*)0x7fff001fefdd = t818;
    *(uint8_t*)0x7fff001fefdc = t819;
    *(uint8_t*)0x7fff001fefdb = t820;
    *(uint8_t*)0x7fff001fefda = t821;
    *(uint8_t*)0x7fff001fefd9 = t822;
    *(uint64_t*)0x7fff001fefd8 = v13665;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;
```
