# Devirtualized pseudocode — chain driver_1403d99c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d99c0` |
| seed | `0x3682f47b6b0a08e2` |
| insns_emulated | `2169` |
| expected_insns | `1094` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1943 |
| raw mem_writes | 2190 |
| stmts after lifting | 4133 |
| constant-only writes before fold | 2369 |
| constant-only writes after fold  | 2369 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 1738 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4073 ^ v3390)
    t2 = concat(extract<63:8>(v5687), 0x0)
    t3 = (v6547 ^ v3390)
    t4 = (v6573 * v6575)
    t5 = (v6577 - v6566)
    t6 = (v6627 * v6575)
    t7 = (v6575 - v6595)
    t8 = (v6629 - v6595)
    t9 = (v6645 - v6641)
   t10 = (v6667 - v6595)
   t11 = (v6669 - v6641)
   t12 = (v6595 + v6685)
   t13 = (v6633 - v6685)
   t14 = (v6794 * v6796)
   t15 = (v6842 * v6840)
   t16 = (v6844 + v6798)
   t17 = (v6856 * v6796)
   t18 = (v6868 + v6858)
   t19 = (v6836 * v6792)
   t20 = (v6887 + v6875)
   t21 = (v6862 * v6840)
   t22 = (v6889 + v6883)
   t23 = (v6897 + v6883)
   t24 = (v6990 & 0xffffffffffff0000)
   t25 = (v6999 | v6992)
   t26 = (v6988 - v7001)
   t27 = concat(extract<63:8>(v7008), 0x0)
   t28 = concat(extract<63:8>(v7008), 0x1)
   t29 = (v7115 + v7001)
   t30 = (v8957 ^ v8955)
   t31 = (v8959 * v8955)
   t32 = (v8970 >> 0x3c)
   t33 = (v8979 >> 0x20)
   t34 = (v8981 >> (zext<64>(extract<7:0>(v8972)) & 0x3f))
   t35 = (v8988 ^ v8966)
   t36 = (v9004 ^ v9002)
   t37 = (v9006 * v9002)
   t38 = (v9017 >> 0x3c)
   t39 = (v9026 >> 0x20)
   t40 = (v9028 >> (zext<64>(extract<7:0>(v9019)) & 0x3f))
   t41 = (v8995 * v8955)
   t42 = (v9035 ^ v9013)
   t43 = (v9046 * v9002)
   t44 = (v9042 ^ v9053)
   t45 = (v9066 ^ v9064)
   t46 = (v9079 * v9064)
   t47 = (v9090 >> 0x3c)
   t48 = (v9099 >> 0x20)
   t49 = (v9101 >> (zext<64>(extract<7:0>(v9092)) & 0x3f))
   t50 = (v9115 ^ v9057)
   t51 = (v9108 ^ v9086)
   t52 = (v9124 * v9064)
   t53 = (v9131 ^ v9053)
   t54 = (v9153 ^ v9146)
   t55 = (v9155 | v9117)
   t56 = concat(extract<63:8>(v9086), ((v9191 == 1) ? 0x1 : 0x0))
   t57 = (v8953 ^ v9195)
   t58 = (v9197 * v9195)
   t59 = (v9208 >> 0x3c)
   t60 = (v9217 >> 0x20)
   t61 = (v9219 >> (zext<64>(extract<7:0>(v9210)) & 0x3f))
   t62 = (v9226 ^ v9204)
   t63 = (v9233 * v9195)
   t64 = concat(extract<63:8>(v9086), (((v9191 == 1) ? 0x1 : 0x0) & 0x1))
   t65 = (v9240 ^ v9053)
   t66 = concat(0x0, ((v9273 == 1) ? 0x1 : 0x0))
   t67 = (v9281 ^ v9279)
   t68 = (v9283 * v9279)
   t69 = (v9294 >> 0x3c)
   t70 = (v9303 >> 0x20)
   t71 = (v9305 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
   t72 = zext<?>(v9320)
   t73 = zext<?>(v9323)
   t74 = (v9312 ^ v9290)
   t75 = (v9342 * v9279)
   t76 = (v9355 ^ v9353)
   t77 = (v9357 * v9353)
   t78 = (v9368 >> 0x3c)
   t79 = (v9377 >> 0x20)
   t80 = (v9379 >> (zext<64>(extract<7:0>(v9370)) & 0x3f))
   t81 = (v9386 ^ v9364)
   t82 = (v9393 * v9353)
   t83 = (v9400 ^ v9349)
   t84 = concat(0x7fff001fee, ((v9432 == 1) ? 0x1 : 0x0))
   t85 = (v9442 ^ v9440)
   t86 = (v9455 * v9440)
   t87 = (v9466 >> 0x3c)
   t88 = (v9475 >> 0x20)
   t89 = (v9477 >> (zext<64>(extract<7:0>(v9468)) & 0x3f))
   t90 = (v9484 ^ v9462)
   t91 = (v9491 * v9440)
   t92 = (v9498 ^ v9349)
   t93 = concat(extract<63:8>(v9349), ((v9528 == 1) ? 0x1 : 0x0))
   t94 = (v9277 ^ v9536)
   t95 = (v9538 * v9536)
   t96 = (v9549 >> 0x3c)
   t97 = (v9558 >> 0x20)
   t98 = (v9560 >> (zext<64>(extract<7:0>(v9551)) & 0x3f))
   t99 = (v9567 ^ v9545)
  t100 = (v9574 * v9536)
  t101 = (v9581 ^ v9422)
  t102 = concat(extract<63:8>(v9551), ((v9600 == 1) ? 0x1 : 0x0))
  t103 = concat(extract<63:8>(v9349), (((v9528 == 1) ? 0x1 : 0x0) & ((v9432 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v9349), ((((v9528 == 1) ? 0x1 : 0x0) & ((v9432 == 1) ? 0x1 : 0x0)) & ((v9600 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v9644)
  t106 = zext<?>(v9647)
  t107 = (v9324 | v9666)
  t108 = (v9710 | v9679)
  t109 = (v9717 | v9648)
  t110 = (v9731 * v9724)
  t111 = (v9737 + v9733)
  t112 = (v10141 >> 0x25)
  t113 = (v10162 & v10220)
  t114 = (v10195 >> 0x26)
  t115 = zext<?>(v10251)
  t116 = (v10164 & v10220)
  t117 = (v10275 << 0x26)
  t118 = (v10283 | v10260)
  t119 = (v10310 - v10308)
  t120 = (v10320 + v10312)
  t121 = (v10339 - v10347)
  t122 = (v10359 + v10351)
  t123 = (v10347 + v10308)
  t124 = (v10377 + v10369)
  t125 = (v10400 * v10387)
  t126 = (v10408 ^ v10406)
  t127 = (v10410 * v10406)
  t128 = (v10421 >> 0x3c)
  t129 = (v10430 >> 0x20)
  t130 = (v10432 >> (zext<64>(extract<7:0>(v10423)) & 0x3f))
  t131 = (v10379 + v10446)
  t132 = (v10439 ^ v10417)
  t133 = (v10458 * v10406)
  t134 = (v10471 ^ v10469)
  t135 = (v10473 * v10469)
  t136 = (v10484 >> 0x3c)
  t137 = (v10493 >> 0x20)
  t138 = (v10495 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
  t139 = (v10502 ^ v10480)
  t140 = (v10509 * v10469)
  t141 = (v10465 ^ v10516)
  t142 = (v10529 ^ v10527)
  t143 = (v10531 * v10527)
  t144 = (v10542 >> 0x3c)
  t145 = (v10551 >> 0x20)
  t146 = (v10553 >> (zext<64>(extract<7:0>(v10544)) & 0x3f))
  t147 = (v10567 + v10520)
  t148 = (v10560 ^ v10538)
  t149 = (v10577 * v10527)
  t150 = (v10584 ^ v10516)
  t151 = (v10597 ^ v10595)
  t152 = (v10610 * v10595)
  t153 = (v10621 >> 0x3c)
  t154 = (v10630 >> 0x20)
  t155 = (v10632 >> (zext<64>(extract<7:0>(v10623)) & 0x3f))
  t156 = (v10646 ^ v10588)
  t157 = (v10639 ^ v10617)
  t158 = (v10655 * v10595)
  t159 = (v10662 ^ v10516)
  t160 = (v10673 ^ v10666)
  t161 = (v10675 | v10648)
  t162 = concat(0x0, ((v10694 == 1) ? 0x1 : 0x0))
  t163 = (v10402 ^ v10868)
  t164 = (v10870 * v10868)
  t165 = (v10881 >> 0x3c)
  t166 = (v10890 >> 0x20)
  t167 = (v10892 >> (zext<64>(extract<7:0>(v10883)) & 0x3f))
  t168 = (v10899 ^ v10877)
  t169 = (v10919 * v10868)
  t170 = (v10926 ^ v10516)
  t171 = concat(0x0, ((v10945 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v10951)
  t173 = (v10569 * v10952)
  t174 = (v10996 - v10968)
  t175 = (v11006 + v10968)
  t176 = (v11118 - v11110)
  t177 = (v11128 + v11120)
  t178 = (v11140 ^ v11138)
  t179 = (v11142 * v11138)
  t180 = (v11153 >> 0x3c)
  t181 = (v11162 >> 0x20)
  t182 = (v11164 >> (zext<64>(extract<7:0>(v11155)) & 0x3f))
  t183 = (v11171 ^ v11149)
  t184 = (v11190 * v11138)
  t185 = (v11197 ^ v9053)
  t186 = (v11219 - v11182)
  t187 = (v11233 - v11182)
  t188 = (v11235 - v11229)
  t189 = (v11253 ^ v11251)
  t190 = (v11255 * v11251)
  t191 = (v11266 >> 0x3c)
  t192 = (v11275 >> 0x20)
  t193 = (v11277 >> (zext<64>(extract<7:0>(v11268)) & 0x3f))
  t194 = (v11291 + v11243)
  t195 = (v11284 ^ v11262)
  t196 = (v11301 * v11251)
  t197 = (v11308 ^ v9349)
  t198 = (v11293 * v9324)
  t199 = (v11229 + v11319)
  t200 = (v11323 + v11182)
  t201 = (v11333 - v11182)
  t202 = (v11335 - v11229)
  t203 = (v11343 - v11319)
  t204 = (v11359 - v11325)
  t205 = (v11351 - v11369)
  t206 = (v11381 + v11373)
  t207 = (v11325 + v10696)
  t208 = (v11391 + v11369)
  t209 = (v11383 * v11407)
  t210 = (v11399 + v11413)
  t211 = (v11415 + v11409)
  t212 = (v11459 >> 0x8)
  t213 = (v11468 * v10709)
  t214 = (v11470 - v11461)
  t215 = (v11474 * v10952)
  t216 = (v11482 + v11461)
  t217 = (v11507 - v11497)
  t218 = (v11522 + v11514)
  t219 = (v10709 - v11497)
  t220 = (v11574 ^ v10387)
  t221 = (v11583 - v11497)
  t222 = (v11604 * v11576)
  t223 = (v11606 - v11497)
  t224 = (v11497 + v11562)
  t225 = (v11566 - v11562)
  t226 = (v11596 - v11562)
  t227 = (v11610 - v11562)
  t228 = (v11626 * v9679)
  t229 = (v11618 + v11650)
  t230 = (v11634 - v11650)
  t231 = (v11642 - v11650)
  t232 = (v11654 + v11680)
  t233 = (v11670 - v11680)
  t234 = (v11692 * v11407)
  t235 = (v11700 + v11684)
  t236 = (v11736 * v11738)
  t237 = (v11740 - v11744)
  t238 = (v11746 * v10952)
  t239 = (v11754 + v11744)
  t240 = (v11766 * v11738)
  t241 = (v11772 * v11738)
  t242 = (v11738 - v11758)
  t243 = (v11768 - v11758)
  t244 = (v11790 - v11786)
  t245 = (v11774 - v11758)
  t246 = (v11810 - v11786)
  t247 = (v11778 - v11826)
  t248 = (v11758 + v11826)
  t249 = (v11854 | v9324)
  t250 = (v11836 * v11861)
  t251 = (v11828 - v11868)
  t252 = (v11844 + v11868)
  t253 = (v11872 * v11407)
  t254 = (v11880 + v11890)
  t255 = (v11915 * v11917)
  t256 = (v11861 | v11555)
  t257 = (v11930 * v11917)
  t258 = (v11936 * v11932)
  t259 = (v11938 + v11919)
  t260 = (v11932 * v11913)
  t261 = (v11954 * v11917)
  t262 = (v11950 + v11956)
  t263 = (v11960 * v11888)
  t264 = (v11968 + v11942)
  t265 = (v11991 | v11993)
  t266 = (v10849 + v11993)
  t267 = (v12002 - v11995)
  t268 = (v12016 & v12014)
  t269 = (v12004 & v12014)
  t270 = (v10849 >> 0x28)
  t271 = (v12039 >> 0x28)
  t272 = zext<?>(v12048)
  t273 = zext<?>(v12051)
  t274 = zext<?>(v12067)
  t275 = (v12006 & v12014)
  t276 = zext<?>(v12091)
  t277 = (v12092 << 0x28)
  t278 = (v12100 | v12076)
  t279 = (v12116 | v11888)
  t280 = (v12120 | v11923)
  t281 = (v11993 - v12107)
  t282 = (v12134 * v12127)
  t283 = (v12142 + v12107)
  t284 = (v12165 - v12107)
  t285 = (v12167 * v12127)
  t286 = (v12175 + v12107)
  t287 = (v12198 * v12200)
  t288 = (v12202 - v12228)
  t289 = (v12220 - v12216)
  t290 = -(v12264)
  t291 = (v12280 * v12288)
  t292 = (v12248 + v12290)
  t293 = (v12272 - v12290)
  t294 = (v12310 | v12312)
  t295 = (v12302 * v12314)
  t296 = (v12321 + v12294)
  t297 = (v12357 - v12359)
  t298 = (v12361 * v12114)
  t299 = (v12369 + v12359)
  t300 = (v11555 | v12288)
  t301 = (v12388 - v12373)
  t302 = (v12390 * v12381)
  t303 = (v12406 * v12408)
  t304 = (v12408 - v12398)
  t305 = (v12410 - v12398)
  t306 = (v12398 + v12404)
  t307 = (v12414 - v12404)
  t308 = (v12422 - v12404)
  t309 = (v12430 + v12454)
  t310 = (v12446 - v12454)
  t311 = (v12466 * v12118)
  t312 = (v12474 + v12458)
  t313 = concat(extract<63:8>(v12478), ((v9600 == 1) ? 0x1 : 0x0))
  t314 = concat(extract<63:8>(v12478), (((v9600 == 1) ? 0x1 : 0x0) & ((v9528 == 1) ? 0x1 : 0x0)))
  t315 = concat(extract<63:8>(v12478), ((((v9600 == 1) ? 0x1 : 0x0) & ((v9528 == 1) ? 0x1 : 0x0)) & ((v9432 == 1) ? 0x1 : 0x0)))
  t316 = zext<?>(v12514)
  t317 = zext<?>(v12519)
  t318 = zext<?>(v12527)
  t319 = (v12620 - v12622)
  t320 = (v12114 * v12624)
  t321 = (v12622 + v12632)
  t322 = (v12646 * v12648)
  t323 = (v12648 - v12644)
  t324 = (v12632 + v12664)
  t325 = (v12624 - v12668)
  t326 = (v12650 - v12644)
  t327 = (v12684 - v12664)
  t328 = (v12706 * v12288)
  t329 = (v12718 - v12644)
  t330 = (v12720 - v12664)
  t331 = (v12736 - v12714)
  t332 = (v12744 * v12314)
  t333 = (v12664 + v12644)
  t334 = (v12764 + v12714)
  t335 = (v12772 + v12752)
  t336 = (v11312 - v12895)
  t337 = (v12909 * v12288)
  t338 = (v12917 - v12925)
  t339 = (v12937 + v12929)
  t340 = (v12925 + v12897)
  t341 = (v12955 + v12947)
  t342 = (v12939 * v12965)
  t343 = (v12957 + v12967)
  t344 = (v12990 + v11201)
  t345 = (v12992 * v9324)
  t346 = (v13018 + v13000)
  t347 = (v13045 * v13047)
  t348 = (v13053 * v13047)
  t349 = (v13059 + v13055)
  t350 = (v13055 - v13069)
  t351 = (v13081 + v13073)
  t352 = (v13103 + v13095)
  t353 = (v13105 * v12288)
  t354 = (v13095 - v13113)
  t355 = (v13125 + v13117)
  t356 = (v13117 - v13135)
  t357 = (v13139 + v13147)
  t358 = (v13149 + 0x94e6e)
  t359 = (v13157 * v12965)
  t360 = (v13049 + v13004)
  t361 = (v13169 + v13069)
  t362 = (v13185 + v13113)
  t363 = (v13193 + v13135)
  t364 = (v13201 + v13165)
  t365 = (v13217 + v13209)
  t366 = (v13219 + v11423)
  t367 = (v13411 * v13409)
  t368 = (v13417 >> 0x20)
  t369 = (v13426 >> 0x3c)
  t370 = (v13435 >> (zext<64>(extract<7:0>(v13428)) & 0x3f))
  t371 = (v13437 ^ v13413)
  t372 = (v13452 * v13409)
  t373 = (v13459 ^ v13407)
  t374 = (v13419 >> (zext<64>(extract<7:0>(v13428)) & 0x3f))
  t375 = (v13470 ^ v13413)
  t376 = (v13477 * v13409)
  t377 = (v13484 ^ v13407)
  t378 = (v13495 * v13488)
  t379 = (v13501 ^ v13497)
  t380 = (v13527 * v13463)
  t381 = -(v13529)
  t382 = (v13560 * v13488)
  t383 = (v13566 ^ v13562)
  t384 = (v13575 * v13463)
  t385 = -(v13577)
  t386 = (v13503 + v13317)
  t387 = (v13612 * v13488)
  t388 = (v13618 ^ v13614)
  t389 = concat(extract<63:8>(v13627), 0x0)
  t390 = concat(extract<63:8>(v13627), 0x8)
  t391 = extract<63:56>(v2048)
  t392 = extract<55:48>(v2048)
  t393 = extract<47:40>(v2048)
  t394 = extract<39:32>(v2048)
  t395 = extract<31:24>(v2048)
  t396 = extract<23:16>(v2048)
  t397 = extract<15:8>(v2048)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2054)
  t406 = extract<55:48>(v2054)
  t407 = extract<47:40>(v2054)
  t408 = extract<39:32>(v2054)
  t409 = extract<31:24>(v2054)
  t410 = extract<23:16>(v2054)
  t411 = extract<15:8>(v2054)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2056)
  t420 = extract<55:48>(v2056)
  t421 = extract<47:40>(v2056)
  t422 = extract<39:32>(v2056)
  t423 = extract<31:24>(v2056)
  t424 = extract<23:16>(v2056)
  t425 = extract<15:8>(v2056)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2053)
  t434 = extract<55:48>(v2053)
  t435 = extract<47:40>(v2053)
  t436 = extract<39:32>(v2053)
  t437 = extract<31:24>(v2053)
  t438 = extract<23:16>(v2053)
  t439 = extract<15:8>(v2053)
  t440 = extract<63:56>(v2055)
  t441 = extract<55:48>(v2055)
  t442 = extract<47:40>(v2055)
  t443 = extract<39:32>(v2055)
  t444 = extract<31:24>(v2055)
  t445 = extract<23:16>(v2055)
  t446 = extract<15:8>(v2055)
  t447 = extract<63:56>(v2057)
  t448 = extract<55:48>(v2057)
  t449 = extract<47:40>(v2057)
  t450 = extract<39:32>(v2057)
  t451 = extract<31:24>(v2057)
  t452 = extract<23:16>(v2057)
  t453 = extract<15:8>(v2057)
  t454 = extract<63:56>(v2403)
  t455 = extract<55:48>(v2403)
  t456 = extract<47:40>(v2403)
  t457 = extract<39:32>(v2403)
  t458 = extract<31:24>(v2403)
  t459 = extract<23:16>(v2403)
  t460 = extract<15:8>(v2403)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2049)
  t469 = extract<55:48>(v2049)
  t470 = extract<47:40>(v2049)
  t471 = extract<39:32>(v2049)
  t472 = extract<31:24>(v2049)
  t473 = extract<23:16>(v2049)
  t474 = extract<15:8>(v2049)
  t475 = extract<63:56>(v3312)
  t476 = extract<55:48>(v3312)
  t477 = extract<47:40>(v3312)
  t478 = extract<39:32>(v3312)
  t479 = extract<31:24>(v3312)
  t480 = extract<23:16>(v3312)
  t481 = extract<15:8>(v3312)
  t482 = extract<63:56>(v3325)
  t483 = extract<55:48>(v3325)
  t484 = extract<47:40>(v3325)
  t485 = extract<39:32>(v3325)
  t486 = extract<31:24>(v3325)
  t487 = extract<23:16>(v3325)
  t488 = extract<15:8>(v3325)
  t489 = extract<63:56>(v3351)
  t490 = extract<55:48>(v3351)
  t491 = extract<47:40>(v3351)
  t492 = extract<39:32>(v3351)
  t493 = extract<31:24>(v3351)
  t494 = extract<23:16>(v3351)
  t495 = extract<15:8>(v3351)
  t496 = extract<63:56>(v3377)
  t497 = extract<55:48>(v3377)
  t498 = extract<47:40>(v3377)
  t499 = extract<39:32>(v3377)
  t500 = extract<31:24>(v3377)
  t501 = extract<23:16>(v3377)
  t502 = extract<15:8>(v3377)
  t503 = extract<63:56>(v3390)
  t504 = extract<55:48>(v3390)
  t505 = extract<47:40>(v3390)
  t506 = extract<39:32>(v3390)
  t507 = extract<31:24>(v3390)
  t508 = extract<23:16>(v3390)
  t509 = extract<15:8>(v3390)
  t510 = extract<63:56>(v3429)
  t511 = extract<55:48>(v3429)
  t512 = extract<47:40>(v3429)
  t513 = extract<39:32>(v3429)
  t514 = extract<31:24>(v3429)
  t515 = extract<23:16>(v3429)
  t516 = extract<15:8>(v3429)
  t517 = extract<63:56>(v4287)
  t518 = extract<55:48>(v4287)
  t519 = extract<47:40>(v4287)
  t520 = extract<39:32>(v4287)
  t521 = extract<31:24>(v4287)
  t522 = extract<23:16>(v4287)
  t523 = extract<15:8>(v4287)
  t524 = extract<63:56>(v5687)
  t525 = extract<55:48>(v5687)
  t526 = extract<47:40>(v5687)
  t527 = extract<39:32>(v5687)
  t528 = extract<31:24>(v5687)
  t529 = extract<23:16>(v5687)
  t530 = extract<15:8>(v5687)
  t531 = extract<63:56>(v6743)
  t532 = extract<55:48>(v6743)
  t533 = extract<47:40>(v6743)
  t534 = extract<39:32>(v6743)
  t535 = extract<31:24>(v6743)
  t536 = extract<23:16>(v6743)
  t537 = extract<15:8>(v6743)
  t538 = extract<63:56>(v6949)
  t539 = extract<55:48>(v6949)
  t540 = extract<47:40>(v6949)
  t541 = extract<39:32>(v6949)
  t542 = extract<31:24>(v6949)
  t543 = extract<23:16>(v6949)
  t544 = extract<15:8>(v6949)
  t545 = extract<63:56>(v6967)
  t546 = extract<55:48>(v6967)
  t547 = extract<47:40>(v6967)
  t548 = extract<39:32>(v6967)
  t549 = extract<31:24>(v6967)
  t550 = extract<23:16>(v6967)
  t551 = extract<15:8>(v6967)
  t552 = extract<63:56>(v7119)
  t553 = extract<55:48>(v7119)
  t554 = extract<47:40>(v7119)
  t555 = extract<39:32>(v7119)
  t556 = extract<31:24>(v7119)
  t557 = extract<23:16>(v7119)
  t558 = extract<15:8>(v7119)
  t559 = extract<63:56>(v7342)
  t560 = extract<55:48>(v7342)
  t561 = extract<47:40>(v7342)
  t562 = extract<39:32>(v7342)
  t563 = extract<31:24>(v7342)
  t564 = extract<23:16>(v7342)
  t565 = extract<15:8>(v7342)
  t566 = extract<63:56>(v7733)
  t567 = extract<55:48>(v7733)
  t568 = extract<47:40>(v7733)
  t569 = extract<39:32>(v7733)
  t570 = extract<31:24>(v7733)
  t571 = extract<23:16>(v7733)
  t572 = extract<15:8>(v7733)
  t573 = extract<63:56>(v7903)
  t574 = extract<55:48>(v7903)
  t575 = extract<47:40>(v7903)
  t576 = extract<39:32>(v7903)
  t577 = extract<31:24>(v7903)
  t578 = extract<23:16>(v7903)
  t579 = extract<15:8>(v7903)
  t580 = extract<63:56>(v8344)
  t581 = extract<55:48>(v8344)
  t582 = extract<47:40>(v8344)
  t583 = extract<39:32>(v8344)
  t584 = extract<31:24>(v8344)
  t585 = extract<23:16>(v8344)
  t586 = extract<15:8>(v8344)
  t587 = extract<63:56>(v8953)
  t588 = extract<55:48>(v8953)
  t589 = extract<47:40>(v8953)
  t590 = extract<39:32>(v8953)
  t591 = extract<31:24>(v8953)
  t592 = extract<23:16>(v8953)
  t593 = extract<15:8>(v8953)
  t594 = extract<63:56>(v9053)
  t595 = extract<55:48>(v9053)
  t596 = extract<47:40>(v9053)
  t597 = extract<39:32>(v9053)
  t598 = extract<31:24>(v9053)
  t599 = extract<23:16>(v9053)
  t600 = extract<15:8>(v9053)
  t601 = (v9251 - v9258)
  t602 = (((v9191 == 1) ? 0x1 : 0x0) & 0x1)
  t603 = zext<?>(v9319)
  t604 = (extract<31:0>(v9275) & v9320)
  t605 = extract<63:56>(v9324)
  t606 = extract<55:48>(v9324)
  t607 = extract<47:40>(v9324)
  t608 = extract<39:32>(v9324)
  t609 = extract<31:24>(v9323)
  t610 = extract<23:16>(v9323)
  t611 = extract<15:8>(v9323)
  t612 = (v9415 - v9424)
  t613 = ((v9432 == 1) ? 0x1 : 0x0)
  t614 = extract<63:56>(v9277)
  t615 = extract<55:48>(v9277)
  t616 = extract<47:40>(v9277)
  t617 = extract<39:32>(v9277)
  t618 = extract<31:24>(v9277)
  t619 = extract<23:16>(v9277)
  t620 = extract<15:8>(v9277)
  t621 = extract<63:56>(v9349)
  t622 = extract<55:48>(v9349)
  t623 = extract<47:40>(v9349)
  t624 = extract<39:32>(v9349)
  t625 = extract<31:24>(v9349)
  t626 = extract<23:16>(v9349)
  t627 = extract<15:8>(v9349)
  t628 = (v9502 - v9520)
  t629 = ((v9528 == 1) ? 0x1 : 0x0)
  t630 = (v9585 - v9592)
  t631 = ((v9600 == 1) ? 0x1 : 0x0)
  t632 = ((((v9528 == 1) ? 0x1 : 0x0) & ((v9432 == 1) ? 0x1 : 0x0)) & ((v9600 == 1) ? 0x1 : 0x0))
  t633 = zext<?>(v9643)
  t634 = (v9644 & 0x1)
  t635 = extract<63:56>(v9648)
  t636 = extract<55:48>(v9648)
  t637 = extract<47:40>(v9648)
  t638 = extract<39:32>(v9648)
  t639 = extract<31:24>(v9647)
  t640 = extract<23:16>(v9647)
  t641 = extract<15:8>(v9647)
  t642 = extract<63:56>(v9679)
  t643 = extract<55:48>(v9679)
  t644 = extract<47:40>(v9679)
  t645 = extract<39:32>(v9679)
  t646 = extract<31:24>(v9679)
  t647 = extract<23:16>(v9679)
  t648 = extract<15:8>(v9679)
  t649 = (extract<31:0>(v10236) + zext<?>(v10245))
  t650 = extract<63:56>(v10290)
  t651 = extract<55:48>(v10290)
  t652 = extract<47:40>(v10290)
  t653 = extract<39:32>(v10290)
  t654 = extract<31:24>(v10290)
  t655 = extract<23:16>(v10290)
  t656 = extract<15:8>(v10290)
  t657 = extract<63:56>(v10387)
  t658 = extract<55:48>(v10387)
  t659 = extract<47:40>(v10387)
  t660 = extract<39:32>(v10387)
  t661 = extract<31:24>(v10387)
  t662 = extract<23:16>(v10387)
  t663 = extract<15:8>(v10387)
  t664 = extract<63:56>(v10402)
  t665 = extract<55:48>(v10402)
  t666 = extract<47:40>(v10402)
  t667 = extract<39:32>(v10402)
  t668 = extract<31:24>(v10402)
  t669 = extract<23:16>(v10402)
  t670 = extract<15:8>(v10402)
  t671 = extract<63:56>(v10711)
  t672 = extract<55:48>(v10711)
  t673 = extract<47:40>(v10711)
  t674 = extract<39:32>(v10711)
  t675 = extract<31:24>(v10711)
  t676 = extract<23:16>(v10711)
  t677 = extract<15:8>(v10711)
  t678 = extract<63:56>(v10737)
  t679 = extract<55:48>(v10737)
  t680 = extract<47:40>(v10737)
  t681 = extract<39:32>(v10737)
  t682 = extract<31:24>(v10737)
  t683 = extract<23:16>(v10737)
  t684 = extract<15:8>(v10737)
  t685 = extract<63:56>(v10750)
  t686 = extract<55:48>(v10750)
  t687 = extract<47:40>(v10750)
  t688 = extract<39:32>(v10750)
  t689 = extract<31:24>(v10750)
  t690 = extract<23:16>(v10750)
  t691 = extract<15:8>(v10750)
  t692 = extract<63:56>(v10763)
  t693 = extract<55:48>(v10763)
  t694 = extract<47:40>(v10763)
  t695 = extract<39:32>(v10763)
  t696 = extract<31:24>(v10763)
  t697 = extract<23:16>(v10763)
  t698 = extract<15:8>(v10763)
  t699 = extract<63:56>(v10832)
  t700 = extract<55:48>(v10832)
  t701 = extract<47:40>(v10832)
  t702 = extract<39:32>(v10832)
  t703 = extract<31:24>(v10832)
  t704 = extract<23:16>(v10832)
  t705 = extract<15:8>(v10832)
  t706 = extract<63:56>(v10853)
  t707 = extract<55:48>(v10853)
  t708 = extract<47:40>(v10853)
  t709 = extract<39:32>(v10853)
  t710 = extract<31:24>(v10853)
  t711 = extract<23:16>(v10853)
  t712 = extract<15:8>(v10853)
  t713 = extract<63:56>(v10450)
  t714 = extract<55:48>(v10450)
  t715 = extract<47:40>(v10450)
  t716 = extract<39:32>(v10450)
  t717 = extract<31:24>(v10450)
  t718 = extract<23:16>(v10450)
  t719 = extract<15:8>(v10450)
  t720 = (v10930 - v10937)
  t721 = (extract<31:0>(v10949) & extract<31:0>(v10866))
  t722 = extract<63:56>(v11201)
  t723 = extract<55:48>(v11201)
  t724 = extract<47:40>(v11201)
  t725 = extract<39:32>(v11201)
  t726 = extract<31:24>(v11201)
  t727 = extract<23:16>(v11201)
  t728 = extract<15:8>(v11201)
  t729 = extract<63:56>(v11423)
  t730 = extract<55:48>(v11423)
  t731 = extract<47:40>(v11423)
  t732 = extract<39:32>(v11423)
  t733 = extract<31:24>(v11423)
  t734 = extract<23:16>(v11423)
  t735 = extract<15:8>(v11423)
  t736 = extract<63:56>(v10952)
  t737 = extract<55:48>(v10952)
  t738 = extract<47:40>(v10952)
  t739 = extract<39:32>(v10952)
  t740 = extract<31:24>(v10951)
  t741 = extract<23:16>(v10951)
  t742 = extract<15:8>(v10951)
  t743 = extract<63:56>(v11576)
  t744 = extract<55:48>(v11576)
  t745 = extract<47:40>(v11576)
  t746 = extract<39:32>(v11576)
  t747 = extract<31:24>(v11576)
  t748 = extract<23:16>(v11576)
  t749 = extract<15:8>(v11576)
  t750 = extract<63:56>(v11712)
  t751 = extract<55:48>(v11712)
  t752 = extract<47:40>(v11712)
  t753 = extract<39:32>(v11712)
  t754 = extract<31:24>(v11712)
  t755 = extract<23:16>(v11712)
  t756 = extract<15:8>(v11712)
  t757 = extract<63:56>(v11704)
  t758 = extract<55:48>(v11704)
  t759 = extract<47:40>(v11704)
  t760 = extract<39:32>(v11704)
  t761 = extract<31:24>(v11704)
  t762 = extract<23:16>(v11704)
  t763 = extract<15:8>(v11704)
  t764 = extract<63:56>(v11894)
  t765 = extract<55:48>(v11894)
  t766 = extract<47:40>(v11894)
  t767 = extract<39:32>(v11894)
  t768 = extract<31:24>(v11894)
  t769 = extract<23:16>(v11894)
  t770 = extract<15:8>(v11894)
  t771 = extract<63:56>(v11972)
  t772 = extract<55:48>(v11972)
  t773 = extract<47:40>(v11972)
  t774 = extract<39:32>(v11972)
  t775 = extract<31:24>(v11972)
  t776 = extract<23:16>(v11972)
  t777 = extract<15:8>(v11972)
  t778 = extract<31:0>(v12032)
  t779 = (v12048 | extract<31:0>(v12041))
  t780 = (v12025 - v12018)
  t781 = ((extract<31:0>(v12032) + extract<31:0>(v12041)) + zext<?>(v12061))
  t782 = (v12025 - v12076)
  t783 = (v12067 - (v12051 + zext<?>(v12085)))
  t784 = extract<63:56>(v12146)
  t785 = extract<55:48>(v12146)
  t786 = extract<47:40>(v12146)
  t787 = extract<39:32>(v12146)
  t788 = extract<31:24>(v12146)
  t789 = extract<23:16>(v12146)
  t790 = extract<15:8>(v12146)
  t791 = extract<63:56>(v12179)
  t792 = extract<55:48>(v12179)
  t793 = extract<47:40>(v12179)
  t794 = extract<39:32>(v12179)
  t795 = extract<31:24>(v12179)
  t796 = extract<23:16>(v12179)
  t797 = extract<15:8>(v12179)
  t798 = extract<63:56>(v12325)
  t799 = extract<55:48>(v12325)
  t800 = extract<47:40>(v12325)
  t801 = extract<39:32>(v12325)
  t802 = extract<31:24>(v12325)
  t803 = extract<23:16>(v12325)
  t804 = extract<15:8>(v12325)
  t805 = extract<63:56>(v12478)
  t806 = extract<55:48>(v12478)
  t807 = extract<47:40>(v12478)
  t808 = extract<39:32>(v12478)
  t809 = extract<31:24>(v12478)
  t810 = extract<23:16>(v12478)
  t811 = extract<15:8>(v12478)
  t812 = ((((v9600 == 1) ? 0x1 : 0x0) & ((v9528 == 1) ? 0x1 : 0x0)) & ((v9432 == 1) ? 0x1 : 0x0))
  t813 = zext<?>(v12513)
  t814 = (v12514 | 0x6641d927)
  t815 = (v12519 & 0x1)
  t816 = extract<63:56>(v12780)
  t817 = extract<55:48>(v12780)
  t818 = extract<47:40>(v12780)
  t819 = extract<39:32>(v12780)
  t820 = extract<31:24>(v12780)
  t821 = extract<23:16>(v12780)
  t822 = extract<15:8>(v12780)
  t823 = extract<63:56>(v12971)
  t824 = extract<55:48>(v12971)
  t825 = extract<47:40>(v12971)
  t826 = extract<39:32>(v12971)
  t827 = extract<31:24>(v12971)
  t828 = extract<23:16>(v12971)
  t829 = extract<15:8>(v12971)
  t830 = extract<63:56>(v13026)
  t831 = extract<55:48>(v13026)
  t832 = extract<47:40>(v13026)
  t833 = extract<39:32>(v13026)
  t834 = extract<31:24>(v13026)
  t835 = extract<23:16>(v13026)
  t836 = extract<15:8>(v13026)
  t837 = extract<63:56>(v13297)
  t838 = extract<55:48>(v13297)
  t839 = extract<47:40>(v13297)
  t840 = extract<39:32>(v13297)
  t841 = extract<31:24>(v13297)
  t842 = extract<23:16>(v13297)
  t843 = extract<15:8>(v13297)
  t844 = extract<63:56>(v13273)
  t845 = extract<55:48>(v13273)
  t846 = extract<47:40>(v13273)
  t847 = extract<39:32>(v13273)
  t848 = extract<31:24>(v13273)
  t849 = extract<23:16>(v13273)
  t850 = extract<15:8>(v13273)
  t851 = extract<63:56>(v13281)
  t852 = extract<55:48>(v13281)
  t853 = extract<47:40>(v13281)
  t854 = extract<39:32>(v13281)
  t855 = extract<31:24>(v13281)
  t856 = extract<23:16>(v13281)
  t857 = extract<15:8>(v13281)
  t858 = extract<63:56>(v13313)
  t859 = extract<55:48>(v13313)
  t860 = extract<47:40>(v13313)
  t861 = extract<39:32>(v13313)
  t862 = extract<31:24>(v13313)
  t863 = extract<23:16>(v13313)
  t864 = extract<15:8>(v13313)
  t865 = extract<63:56>(v13311)
  t866 = extract<55:48>(v13311)
  t867 = extract<47:40>(v13311)
  t868 = extract<39:32>(v13311)
  t869 = extract<31:24>(v13311)
  t870 = extract<23:16>(v13311)
  t871 = extract<15:8>(v13311)
  t872 = extract<63:56>(-(v13568))
  t873 = extract<55:48>(-(v13568))
  t874 = extract<47:40>(-(v13568))
  t875 = extract<39:32>(-(v13568))
  t876 = extract<31:24>(-(v13568))
  t877 = extract<23:16>(-(v13568))
  t878 = extract<15:8>(-(v13568))
  t879 = -(v13568)
  t880 = (v13627 - 0x40)
  t881 = (v13627 - 0x320)
  t882 = extract<63:56>(v13608)
  t883 = extract<55:48>(v13608)
  t884 = extract<47:40>(v13608)
  t885 = extract<39:32>(v13608)
  t886 = extract<31:24>(v13608)
  t887 = extract<23:16>(v13608)
  t888 = extract<15:8>(v13608)
  t889 = extract<63:56>(v13627)
  t890 = extract<55:48>(v13627)
  t891 = extract<47:40>(v13627)
  t892 = extract<39:32>(v13627)
  t893 = extract<31:24>(v13627)
  t894 = extract<23:16>(v13627)
  t895 = extract<15:8>(v13627)
  t896 = extract<63:56>(v13635)
  t897 = extract<55:48>(v13635)
  t898 = extract<47:40>(v13635)
  t899 = extract<39:32>(v13635)
  t900 = extract<31:24>(v13635)
  t901 = extract<23:16>(v13635)
  t902 = extract<15:8>(v13635)
  t903 = extract<63:56>(v13656)
  t904 = extract<55:48>(v13656)
  t905 = extract<47:40>(v13656)
  t906 = extract<39:32>(v13656)
  t907 = extract<31:24>(v13656)
  t908 = extract<23:16>(v13656)
  t909 = extract<15:8>(v13656)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ad98b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417b45cd: mov rbp, rsp
    rbp = v2770;

    // 0x1417b45d7: mov r15, r12
    r15 = v2673;

    // 0x1417b45da: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1417b45e6: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1417b4616: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x1417b463b: mov r8, rcx
    r8 = v2857;

    // 0x1417b464a: mov r9, rax
    r9 = v2884;

    // 0x1417b464d: mov r11, rax
    r11 = v2884;

    // 0x1417b4650: xor r9, rdi
    r9 = v2886;

    // 0x1417b4657: mov rcx, r9
    rcx = v2899;

    // 0x1417b465e: mov rsi, r9
    rsi = v2899;

    // 0x1417b4686: mov rdi, r11
    rdi = v2890;

    // 0x1417b4689: xor rdi, rdx
    rdi = v2949;

    // 0x1417b4690: mov rcx, rdi
    rcx = v2960;

    // 0x1417b4697: mov r9, rdi
    r9 = v2960;

    // 0x1417b46ab: mov r14, r9
    r14 = v2996;

    // 0x1417b46b8: mov rdi, r11
    rdi = v2890;

    // 0x1417b46bb: mov r13, r11
    r13 = v2890;

    // 0x1417b46c2: xor rdi, rdx
    rdi = v3009;

    // 0x1417b46c9: mov rcx, rdi
    rcx = v3033;

    // 0x1417b46d0: mov r9, rdi
    r9 = v3033;

    // 0x1417b46d7: shr r9, cl
    r9 = v3048;

    // 0x1417b470c: mov rdi, rbx
    rdi = v2855;

    // 0x1417b4712: mov rbx, rdx
    rbx = v3109;

    // 0x1417b4717: or rsi, rcx
    rsi = v3064;

    // 0x1417b4737: mov rsi, r13
    rsi = v3013;

    // 0x1417b473a: xor rsi, rdx
    rsi = v3159;

    // 0x1417b4741: mov rcx, rsi
    rcx = v3170;

    // 0x1417b4748: mov r9, rsi
    r9 = v3170;

    // 0x1417b4781: imul rax, r11
    rax = v2930;

    // 0x1417b479c: mov rdx, qword ptr [r15]
    rdx = v2710;

    // 0x1417b47a6: mov rdx, qword ptr [r15 + 8]
    rdx = v2048;

    // 0x1417b47b1: mov rdx, qword ptr [r15 + 0x30]
    rdx = v2050;

    // 0x1417b47c4: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x1417b47cf: mov rdx, qword ptr [r15 + 0xc0]
    rdx = v2390;

    // 0x1417b47dd: mov rdx, qword ptr [r15 + 0xe8]
    rdx = v2051;

    // 0x1417b47eb: mov rdx, qword ptr [r15 + 0x150]
    rdx = v2403;

    // 0x1417b4812: mov rdx, qword ptr [r15 + 0x170]
    rdx = v2049;

    // 0x1417b4861: imul rax, r11
    rax = v3496;

    // 0x1417b489c: imul rcx, r11
    rcx = v3561;

    // 0x1417b48e6: mov rsi, rbx
    rsi = v3121;

    // 0x1417b4910: imul rax, r11
    rax = v3693;

    // 0x1417b493c: mov r15, r12
    r15 = v2807;

    // 0x1417b4942: mov r13, rdx
    r13 = v3758;

    // 0x1417b4969: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2794;

    // 0x1417b4993: imul rdx, r11
    rdx = v3792;

    // 0x1417b499a: sub rax, r9
    rax = v3851;

    // 0x1417b49a3: add rcx, r9
    rcx = v3875;

    // 0x1417b49aa: add rcx, rax
    rcx = v3883;

    // 0x1417b4a22: imul r13, r11
    r13 = v3926;

    // 0x1417b4a29: imul rdx, r11
    rdx = v3964;

    // 0x1417b4a34: imul r12, r11
    r12 = v4048;

    // 0x1417b4a5f: mov rdi, r9
    rdi = v3905;

    // 0x1417b4a62: xor rdi, r8
    rdi = v4081;

    // 0x1417b4a69: mov rcx, rdi
    rcx = v4092;

    // 0x1417b4a70: mov rax, rdi
    rax = v4092;

    // 0x1417b4a87: mov r15, r9
    r15 = v3905;

    // 0x1417b4a8a: xor r15, rdi
    r15 = v4128;

    // 0x1417b4a91: mov rcx, r15
    rcx = v4139;

    // 0x1417b4a98: mov r11, r15
    r11 = v4139;

    // 0x1417b4ab5: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x1417b4ad3: mov r14, r8
    r14 = v4198;

    // 0x1417b4ae1: mov r12, r10
    r12 = v2840;

    // 0x1417b4ae4: xor rbx, qword ptr [rbp - 0x38]
    rbx = t1;

    // 0x1417b4af9: mov r10, qword ptr [rbp - 0x28]
    r10 = v3756;

    // 0x1417b4b00: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3828;

    // 0x1417b4b14: mov r15, rcx
    r15 = v4328;

    // 0x1417b4b1a: mov r13, r11
    r13 = v4179;

    // 0x1417b4b47: mov rax, r9
    rax = v3905;

    // 0x1417b4b4a: xor rax, rdi
    rax = v4376;

    // 0x1417b4b51: mov rcx, rax
    rcx = v4398;

    // 0x1417b4b58: mov r11, rax
    r11 = v4398;

    // 0x1417b4b87: or rcx, rdx
    rcx = v4356;

    // 0x1417b4b97: mov rdi, r9
    rdi = v3905;

    // 0x1417b4b9a: xor rdi, rdx
    rdi = v4490;

    // 0x1417b4ba1: mov rcx, rdi
    rcx = v4501;

    // 0x1417b4ba8: mov r11, rdi
    r11 = v4501;

    // 0x1417b4be3: mov rax, rcx
    rax = v4582;

    // 0x1417b4be6: imul rax, r15
    rax = v4336;

    // 0x1417b4c19: imul rdx, qword ptr [rbp - 0x48]
    rdx = v4649;

    // 0x1417b4c1e: mov rcx, r15
    rcx = v4336;

    // 0x1417b4c21: sub rcx, rsi
    rcx = v4665;

    // 0x1417b4c30: add r8, rsi
    r8 = v4699;

    // 0x1417b4c3b: add r8, rcx
    r8 = v4707;

    // 0x1417b4c80: mov r9, rcx
    r9 = v4795;

    // 0x1417b4c8d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2842;

    // 0x1417b4c91: mov rsi, rdi
    rsi = v4807;

    // 0x1417b4c94: xor rsi, rax
    rsi = v4805;

    // 0x1417b4c9b: mov rcx, rsi
    rcx = v4818;

    // 0x1417b4ca2: mov r8, rsi
    r8 = v4818;

    // 0x1417b4cb0: add r9, rdx
    r9 = v4803;

    // 0x1417b4cc1: mov r9, r8
    r9 = v4877;

    // 0x1417b4cce: mov r8, rdi
    r8 = v4807;

    // 0x1417b4cd1: xor r8, rax
    r8 = v4883;

    // 0x1417b4cd8: mov rcx, r8
    rcx = v4894;

    // 0x1417b4cdf: mov rdx, r8
    rdx = v4894;

    // 0x1417b4cf3: mov r11, rdi
    r11 = v4807;

    // 0x1417b4cf6: xor r11, rsi
    r11 = v4923;

    // 0x1417b4cfd: mov rcx, r11
    rcx = v4934;

    // 0x1417b4d04: mov r15, r11
    r15 = v4934;

    // 0x1417b4d59: mov r11, rdi
    r11 = v4807;

    // 0x1417b4d5c: xor r11, r8
    r11 = v5049;

    // 0x1417b4d63: mov rcx, r11
    rcx = v5060;

    // 0x1417b4d6a: mov r15, r11
    r15 = v5060;

    // 0x1417b4dad: mov r8, rdi
    r8 = v4807;

    // 0x1417b4db0: xor r8, rsi
    r8 = v5152;

    // 0x1417b4db7: mov rcx, r8
    rcx = v5163;

    // 0x1417b4dbe: mov r15, r8
    r15 = v5163;

    // 0x1417b4dfb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3905;

    // 0x1417b4e02: xor rsi, rdx
    rsi = v5249;

    // 0x1417b4e09: mov rcx, rsi
    rcx = v5260;

    // 0x1417b4e10: mov r8, rsi
    r8 = v5260;

    // 0x1417b4e17: shr r8, cl
    r8 = v5275;

    // 0x1417b4e36: mov rcx, r8
    rcx = v5318;

    // 0x1417b4e39: sub rcx, rax
    rcx = v5340;

    // 0x1417b4e49: imul r13, qword ptr [rbp - 0x30]
    r13 = v5352;

    // 0x1417b4e4e: add r13, rax
    r13 = v5360;

    // 0x1417b4e5b: mov r9, qword ptr [rbp - 0x80]
    r9 = v3338;

    // 0x1417b4e5f: mov rdx, r9
    rdx = v5374;

    // 0x1417b4e69: mov rcx, rdx
    rcx = v5385;

    // 0x1417b4e70: mov r8, rdx
    r8 = v5385;

    // 0x1417b4e87: mov rsi, r9
    rsi = v5374;

    // 0x1417b4e91: mov rcx, rsi
    rcx = v5432;

    // 0x1417b4e98: mov r12, rsi
    r12 = v5432;

    // 0x1417b4ead: mov rdi, r10
    rdi = v4307;

    // 0x1417b4eb2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3758;

    // 0x1417b4ef2: mov rsi, r9
    rsi = v5374;

    // 0x1417b4efc: mov rcx, rsi
    rcx = v5548;

    // 0x1417b4f03: mov r8, rsi
    r8 = v5548;

    // 0x1417b4f18: mov r11, qword ptr [rbp - 0x78]
    r11 = v4183;

    // 0x1417b4f49: mov rsi, r9
    rsi = v5374;

    // 0x1417b4f53: mov rcx, rsi
    rcx = v5639;

    // 0x1417b4f5a: mov r8, rsi
    r8 = v5639;

    // 0x1417b4f64: mov rcx, rbx
    rcx = v5579;

    // 0x1417b4f6b: mov r14, qword ptr [rbp - 0x70]
    r14 = v4236;

    // 0x1417b4f73: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4270;

    // 0x1417b4f7a: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4287;

    // 0x1417b4f9c: sete r14b
    r14 = t2;

    // 0x1417b4fae: mov r8, r9
    r8 = v5374;

    // 0x1417b4fb8: mov rcx, r8
    rcx = v5745;

    // 0x1417b4fbf: mov rsi, r8
    rsi = v5745;

    // 0x1417b4fd6: sub rsi, r15
    rsi = v5792;

    // 0x1417b5004: add rax, r13
    rax = v5364;

    // 0x1417b501e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2890;

    // 0x1417b5022: xor rdx, rax
    rdx = v5889;

    // 0x1417b5029: mov rcx, rdx
    rcx = v5900;

    // 0x1417b5030: mov rsi, rdx
    rsi = v5900;

    // 0x1417b5048: mov r14, qword ptr [rbp - 0x40]
    r14 = v4285;

    // 0x1417b5060: sub rsi, r15
    rsi = v5975;

    // 0x1417b5063: sub rsi, rbx
    rsi = v5983;

    // 0x1417b5066: sub rsi, r11
    rsi = v5991;

    // 0x1417b5080: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3905;

    // 0x1417b5087: mov rax, r10
    rax = v6019;

    // 0x1417b508a: xor rax, r12
    rax = v6017;

    // 0x1417b5091: mov rcx, rax
    rcx = v6030;

    // 0x1417b5098: mov r8, rax
    r8 = v6030;

    // 0x1417b50ac: mov rsi, r10
    rsi = v6019;

    // 0x1417b50af: xor rsi, rdi
    rsi = v6059;

    // 0x1417b50b6: mov rcx, rsi
    rcx = v6070;

    // 0x1417b50bd: mov rdx, rsi
    rdx = v6070;

    // 0x1417b50d5: mov rax, qword ptr [rbp - 0x48]
    rax = v3248;

    // 0x1417b5105: mov rsi, r10
    rsi = v6019;

    // 0x1417b5108: xor rsi, rax
    rsi = v6171;

    // 0x1417b510f: mov rcx, rsi
    rcx = v6182;

    // 0x1417b5116: mov rdi, rsi
    rdi = v6182;

    // 0x1417b512a: mov r8, qword ptr [rbp - 0x68]
    r8 = v4730;

    // 0x1417b512e: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4851;

    // 0x1417b5161: mov rsi, r10
    rsi = v6019;

    // 0x1417b5164: xor rsi, rax
    rsi = v6265;

    // 0x1417b516b: mov rcx, rsi
    rcx = v6276;

    // 0x1417b5172: mov r12, rsi
    r12 = v6276;

    // 0x1417b51a6: xor r10, rax
    r10 = v6349;

    // 0x1417b51ad: mov rcx, r10
    rcx = v6358;

    // 0x1417b51b4: mov r8, r10
    r8 = v6358;

    // 0x1417b51cb: sub r8, r15
    r8 = v6405;

    // 0x1417b51ce: sub r8, rbx
    r8 = v6413;

    // 0x1417b51d1: sub r8, r11
    r8 = v6421;

    // 0x1417b51d4: sub r8, r9
    r8 = v6429;

    // 0x1417b51e4: mov r12, r14
    r12 = v6169;

    // 0x1417b51f5: add r13, qword ptr [rbp - 0x80]
    r13 = v6471;

    // 0x1417b51f9: add r13, r11
    r13 = v6479;

    // 0x1417b51fc: add r13, r9
    r13 = v6487;

    // 0x1417b5210: add rcx, rax
    rcx = v6505;

    // 0x1417b5239: xor rcx, qword ptr [rbp - 0x38]
    rcx = t3;

    // 0x1417b5247: mov r10, qword ptr [rbp - 0x90]
    r10 = v3312;

    // 0x1417b524e: imul rsi, r10
    rsi = t4;

    // 0x1417b5252: sub rsi, rcx
    rsi = t5;

    // 0x1417b5255: mov rax, qword ptr [rbp - 0x10]
    rax = v5289;

    // 0x1417b525d: add rsi, rcx
    rsi = v6566;

    // 0x1417b5260: mov r14, qword ptr [rbp - 0x30]
    r14 = v4582;

    // 0x1417b5264: mov rcx, r14
    rcx = v6603;

    // 0x1417b5267: mov rax, qword ptr [rbp - 0x50]
    rax = v5482;

    // 0x1417b526b: or rcx, rax
    rcx = v6605;

    // 0x1417b526e: mov rdx, rcx
    rdx = v6609;

    // 0x1417b5271: mov r11, qword ptr [rbp - 0x18]
    r11 = v5836;

    // 0x1417b5275: or rdx, r11
    rdx = v6616;

    // 0x1417b5282: imul rdi, r10
    rdi = t6;

    // 0x1417b5286: sub r10, rsi
    r10 = t7;

    // 0x1417b5289: imul rdx, r10
    rdx = v6633;

    // 0x1417b528d: sub rdi, rsi
    rdi = t8;

    // 0x1417b5290: sub rdi, rdx
    rdi = t9;

    // 0x1417b5293: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5958;

    // 0x1417b529b: mov r8, qword ptr [rbp - 0x108]
    r8 = v3994;

    // 0x1417b52a2: sub r8, rsi
    r8 = t10;

    // 0x1417b52a5: sub r8, rdx
    r8 = t11;

    // 0x1417b52a8: add rdx, rdi
    rdx = v6641;

    // 0x1417b52ab: sub r8, rdi
    r8 = v6677;

    // 0x1417b52ae: add rsi, rdx
    rsi = t12;

    // 0x1417b52b1: sub r10, rdx
    r10 = t13;

    // 0x1417b52b4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6123;

    // 0x1417b52bc: add rsi, r8
    rsi = v6701;

    // 0x1417b52bf: sub r10, r8
    r10 = v6709;

    // 0x1417b52c6: add r10, rsi
    r10 = v6723;

    // 0x1417b52c9: or rbx, rax
    rbx = v6607;

    // 0x1417b52d3: mov rax, qword ptr [rbp - 0xf0]
    rax = v5234;

    // 0x1417b52da: or rax, rbx
    rax = v6769;

    // 0x1417b52e4: or rax, qword ptr [rbp - 0x100]
    rax = v6778;

    // 0x1417b52f9: mov r13, qword ptr [rbp - 0x140]
    r13 = v3325;

    // 0x1417b5300: imul rbx, r13
    rbx = t14;

    // 0x1417b5304: or rax, r11
    rax = v6785;

    // 0x1417b530a: mov r11, rax
    r11 = v6809;

    // 0x1417b530d: mov rsi, rdx
    rsi = v6717;

    // 0x1417b5310: mov rdi, rdx
    rdi = v6717;

    // 0x1417b5313: or rdi, r12
    rdi = v6464;

    // 0x1417b5316: or rdi, rax
    rdi = v6809;

    // 0x1417b5319: imul r11, r13
    r11 = v6796;

    // 0x1417b5327: mov r14, r11
    r14 = v6836;

    // 0x1417b532a: imul r14, rdx
    r14 = t15;

    // 0x1417b532e: add r14, rbx
    r14 = t16;

    // 0x1417b5335: imul rbx, r13
    rbx = t17;

    // 0x1417b5339: mov rax, r13
    rax = v6796;

    // 0x1417b5346: mov r13, qword ptr [rbp - 0x28]
    r13 = v3756;

    // 0x1417b534d: add r15, rbx
    r15 = t18;

    // 0x1417b5350: imul r11, r8
    r11 = t19;

    // 0x1417b535e: add r8, r15
    r8 = t20;

    // 0x1417b5361: imul rax, rdx
    rax = t21;

    // 0x1417b5365: add r8, r11
    r8 = t22;

    // 0x1417b5368: add rax, r11
    rax = t23;

    // 0x1417b536f: add r14, r8
    r14 = v6848;

    // 0x1417b5372: sub rax, r8
    rax = v6909;

    // 0x1417b5379: add rax, r14
    rax = v6921;

    // 0x1417b537c: mov r15, rax
    r15 = v6941;

    // 0x1417b5389: imul rdx, rdi
    rdx = v6951;

    // 0x1417b539a: imul r8, qword ptr [rbp - 0x148]
    r8 = v3351;

    // 0x1417b53b1: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3377;

    // 0x1417b53b8: mov r11, rbx
    r11 = v6988;

    // 0x1417b53bb: and r11, 0xffffffffffff0000
    r11 = t24;

    // 0x1417b53c5: or rdx, r11
    rdx = t25;

    // 0x1417b53c8: sub rbx, rdx
    rbx = t26;

    // 0x1417b53cb: mov r14, rbx
    r14 = v7008;

    // 0x1417b53ce: mov r11, qword ptr [rbp - 0x158]
    r11 = v3219;

    // 0x1417b53d5: or r11, qword ptr [rbp - 0x160]
    r11 = v3130;

    // 0x1417b53dc: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2792;

    // 0x1417b53e3: mov rax, qword ptr [rbp - 0x58]
    rax = v6517;

    // 0x1417b53f6: setne bl
    rbx = t27;

    // 0x1417b53f9: or bl, byte ptr [rbp - 0x98]
    rbx = t28;

    // 0x1417b540a: or r8, r12
    r8 = v7084;

    // 0x1417b5411: imul r8, r14
    r8 = v7016;

    // 0x1417b5415: add r8, rdx
    r8 = t29;

    // 0x1417b5429: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2842;

    // 0x1417b5441: mov rax, qword ptr [rbp - 0x10]
    rax = v5289;

    // 0x1417b5445: or rax, qword ptr [rbp - 0x18]
    rax = v5836;

    // 0x1417b544d: or rcx, rax
    rcx = v6609;

    // 0x1417b5450: imul rcx, rdx
    rcx = v7156;

    // 0x1417b545d: mov r10, qword ptr [rbp - 0x118]
    r10 = v4200;

    // 0x1417b546c: sub r10, r8
    r10 = v7221;

    // 0x1417b547c: sub rdx, r8
    rdx = v7156;

    // 0x1417b5489: add rcx, r8
    rcx = v7229;

    // 0x1417b5490: sub rdx, r9
    rdx = v7259;

    // 0x1417b5493: add rcx, r9
    rcx = v7283;

    // 0x1417b549a: add rcx, rdx
    rcx = v7303;

    // 0x1417b54ae: imul rax, rdi
    rax = v7326;

    // 0x1417b54bf: imul rcx, qword ptr [rbp - 0x38]
    rcx = v3390;

    // 0x1417b54d2: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3416;

    // 0x1417b54d9: mov rcx, r10
    rcx = v7359;

    // 0x1417b54ea: mov rax, r10
    rax = v7359;

    // 0x1417b54f0: mov r13, rax
    r13 = v7371;

    // 0x1417b54f3: add rdx, rcx
    rdx = v7363;

    // 0x1417b54f6: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3403;

    // 0x1417b5501: add r14, rdx
    r14 = v7378;

    // 0x1417b5504: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4285;

    // 0x1417b550a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3758;

    // 0x1417b5516: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4461;

    // 0x1417b551d: or rcx, rax
    rcx = v7413;

    // 0x1417b5520: mov rax, qword ptr [rbp - 0x130]
    rax = v4363;

    // 0x1417b5527: or rax, qword ptr [rbp - 0x120]
    rax = v4565;

    // 0x1417b552e: or rax, rcx
    rax = v7422;

    // 0x1417b553f: or rcx, rax
    rcx = v7438;

    // 0x1417b5546: mov r8, rcx
    r8 = v7470;

    // 0x1417b554d: mov rax, rcx
    rax = v7470;

    // 0x1417b5553: mov rbx, rax
    rbx = v7496;

    // 0x1417b5556: mov r11, rdx
    r11 = v7497;

    // 0x1417b5559: add r11, r8
    r11 = v7490;

    // 0x1417b5566: mov r15, rax
    r15 = v7496;

    // 0x1417b557a: mov r9, rax
    r9 = v7523;

    // 0x1417b557d: mov r8, rdx
    r8 = v7524;

    // 0x1417b5580: add r8, r15
    r8 = v7517;

    // 0x1417b5583: mov rax, r11
    rax = v7505;

    // 0x1417b558a: add r8, rax
    r8 = v7542;

    // 0x1417b558d: add r9, r13
    r9 = v7376;

    // 0x1417b5593: mov r14, rdi
    r14 = v7400;

    // 0x1417b55a7: mov rdi, r10
    rdi = v7359;

    // 0x1417b55aa: mov rax, r10
    rax = v7359;

    // 0x1417b55b0: mov r10, rax
    r10 = v7585;

    // 0x1417b55c2: add rdx, r12
    rdx = v7610;

    // 0x1417b55c9: add r13, rdx
    r13 = v7614;

    // 0x1417b55da: mov rax, rbx
    rax = v7501;

    // 0x1417b55e0: mov r15, rax
    r15 = v7642;

    // 0x1417b55e3: mov r14, rdx
    r14 = v7643;

    // 0x1417b55f4: add r14, rax
    r14 = v7653;

    // 0x1417b55f7: add r14, r11
    r14 = v7636;

    // 0x1417b55fa: add r10, qword ptr [rbp - 0x170]
    r10 = v3596;

    // 0x1417b5601: adc r13, qword ptr [rbp - 0x178]
    r13 = v3617;

    // 0x1417b5608: add r10, r15
    r10 = v7673;

    // 0x1417b560b: adc r13, r14
    r13 = v7681;

    // 0x1417b560e: mov r11, qword ptr [rbp - 0x40]
    r11 = v7592;

    // 0x1417b561a: add r9, r10
    r9 = v7711;

    // 0x1417b5620: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2792;

    // 0x1417b5627: mov rax, qword ptr [rbp - 0x38]
    rax = v7342;

    // 0x1417b5632: mov rax, qword ptr [rbp - 0xc0]
    rax = v3416;

    // 0x1417b563c: add rdx, r12
    rdx = v7610;

    // 0x1417b5643: add rsi, rdx
    rsi = v7753;

    // 0x1417b5646: add rax, r15
    rax = v7647;

    // 0x1417b564c: sub rax, r10
    rax = v7773;

    // 0x1417b564f: sbb rsi, r13
    rsi = v7781;

    // 0x1417b5652: mov r10, qword ptr [rbp - 0x68]
    r10 = v6464;

    // 0x1417b565e: add rax, r9
    rax = v7715;

    // 0x1417b5664: mov r12, rdi
    r12 = v7731;

    // 0x1417b5675: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6751;

    // 0x1417b567f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4582;

    // 0x1417b568b: mov rax, qword ptr [rbp - 0x180]
    rax = v3429;

    // 0x1417b5692: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3905;

    // 0x1417b5699: sub rax, rdx
    rax = v7880;

    // 0x1417b569f: imul rsi, rax
    rsi = v7884;

    // 0x1417b56a3: add rsi, rdx
    rsi = v7899;

    // 0x1417b56ae: mov rax, r11
    rax = v7705;

    // 0x1417b56b1: or rax, r10
    rax = v7805;

    // 0x1417b56b4: or rax, qword ptr [rbp - 0x28]
    rax = v7470;

    // 0x1417b56d3: add rdx, rcx
    rdx = v7940;

    // 0x1417b56e0: add rax, rcx
    rax = v7959;

    // 0x1417b56ed: adc rcx, rdx
    rcx = v7969;

    // 0x1417b56f0: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3455;

    // 0x1417b56fb: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3442;

    // 0x1417b5709: add rdx, rsi
    rdx = v7987;

    // 0x1417b570c: add rdx, rcx
    rdx = v7981;

    // 0x1417b571f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4985;

    // 0x1417b5726: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5318;

    // 0x1417b573d: mov rsi, rdi
    rsi = v7864;

    // 0x1417b5740: imul rax, rdi
    rax = v8048;

    // 0x1417b5754: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5482;

    // 0x1417b575c: add rcx, rax
    rcx = v8062;

    // 0x1417b5780: mov r8, qword ptr [rbp - 0x20]
    r8 = v5958;

    // 0x1417b5788: add rdx, rax
    rdx = v8114;

    // 0x1417b5793: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5289;

    // 0x1417b5797: or rcx, rsi
    rcx = v8056;

    // 0x1417b57a4: imul rax, rcx
    rax = v8156;

    // 0x1417b57b2: imul rdx, rcx
    rdx = v8162;

    // 0x1417b57c7: sub rdx, rcx
    rdx = v8164;

    // 0x1417b57dc: sub rdx, rsi
    rdx = v8182;

    // 0x1417b57f0: sub rdx, rdi
    rdx = v8204;

    // 0x1417b5805: sub rdx, r8
    rdx = v8226;

    // 0x1417b5820: add rax, rcx
    rax = v8270;

    // 0x1417b5823: add rax, rsi
    rax = v8278;

    // 0x1417b5826: add rax, rdi
    rax = v8286;

    // 0x1417b5829: add rax, r8
    rax = v8294;

    // 0x1417b582c: add rax, r9
    rax = v8302;

    // 0x1417b5847: pop rbp
    rbp = v2057;

    // 0x142368f83: mov rbp, rsp
    rbp = v8349;

    // 0x142368f8d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142368f95: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7307;

    // 0x142368f9d: mov rax, qword ptr [r12 + 0x198]
    rax = v8128;

    // 0x142368fa5: mov rdi, r12
    rdi = v7831;

    // 0x142368fdd: mov r10, rdx
    r10 = v8435;

    // 0x142368ff6: mov rdx, rsi
    rdx = v8381;

    // 0x142369009: imul rsi, r10
    rsi = v8494;

    // 0x142369023: mov rsi, rax
    rsi = v8375;

    // 0x142369053: mov r11, r8
    r11 = v8373;

    // 0x142369056: xor r11, r9
    r11 = v8595;

    // 0x14236905d: mov rcx, r11
    rcx = v8606;

    // 0x142369064: mov r10, r11
    r10 = v8606;

    // 0x14236907b: mov rbx, r8
    rbx = v8373;

    // 0x14236907e: mov rdx, r8
    rdx = v8373;

    // 0x142369081: xor rbx, r11
    rbx = v8642;

    // 0x142369088: mov rcx, rbx
    rcx = v8655;

    // 0x14236908f: mov rax, rbx
    rax = v8655;

    // 0x1423690cd: mov r11, rdx
    r11 = v8646;

    // 0x1423690d4: xor r11, r10
    r11 = v8746;

    // 0x1423690db: mov rcx, r11
    rcx = v8768;

    // 0x1423690e2: mov rbx, r11
    rbx = v8768;

    // 0x14236911c: mov rbx, rdx
    rbx = v8646;

    // 0x14236911f: xor rbx, r11
    rbx = v8855;

    // 0x142369126: mov rcx, rbx
    rcx = v8866;

    // 0x14236912d: mov r14, rbx
    r14 = v8866;

    // 0x142369163: mov rax, qword ptr [r12 + 0x170]
    rax = v7903;

    // 0x142369175: mov r15, rax
    r15 = v8953;

    // 0x142369178: xor r15, r14
    r15 = t30;

    // 0x14236917b: imul r15, r14
    r15 = t31;

    // 0x14236917f: mov rcx, r15
    rcx = v8966;

    // 0x142369182: shr rcx, 0x3c
    rcx = t32;

    // 0x142369186: mov rbx, r15
    rbx = v8966;

    // 0x142369189: shr rbx, 0x20
    rbx = t33;

    // 0x14236918d: shr rbx, cl
    rbx = t34;

    // 0x142369190: xor rbx, r15
    rbx = t35;

    // 0x14236919d: mov r13, rax
    r13 = v8953;

    // 0x1423691a0: xor r13, r15
    r13 = t36;

    // 0x1423691a3: imul r13, r15
    r13 = t37;

    // 0x1423691a7: mov rcx, r13
    rcx = v9013;

    // 0x1423691aa: shr rcx, 0x3c
    rcx = t38;

    // 0x1423691ae: mov rdx, r13
    rdx = v9013;

    // 0x1423691b1: shr rdx, 0x20
    rdx = t39;

    // 0x1423691b5: shr rdx, cl
    rdx = t40;

    // 0x1423691b8: imul rbx, r14
    rbx = t41;

    // 0x1423691bc: xor rdx, r13
    rdx = t42;

    // 0x1423691bf: imul rdx, r15
    rdx = t43;

    // 0x1423691c3: xor rbx, rdx
    rbx = t44;

    // 0x1423691d0: mov r15, rax
    r15 = v8953;

    // 0x1423691da: xor r15, r14
    r15 = t45;

    // 0x1423691dd: imul r15, r14
    r15 = t46;

    // 0x1423691e1: mov rcx, r15
    rcx = v9086;

    // 0x1423691e4: shr rcx, 0x3c
    rcx = t47;

    // 0x1423691e8: mov r13, r15
    r13 = v9086;

    // 0x1423691eb: shr r13, 0x20
    r13 = t48;

    // 0x1423691ef: shr r13, cl
    r13 = t49;

    // 0x1423691fc: xor rcx, rbx
    rcx = t50;

    // 0x1423691ff: xor r13, r15
    r13 = t51;

    // 0x142369202: imul r13, r14
    r13 = t52;

    // 0x14236920d: xor r13, rdx
    r13 = t53;

    // 0x14236921a: xor r14, r13
    r14 = t54;

    // 0x14236921d: mov rbx, rsi
    rbx = v8542;

    // 0x142369227: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8552;

    // 0x14236922e: or r14, rcx
    r14 = t55;

    // 0x142369231: sete r15b
    r15 = t56;

    // 0x14236923f: xor rax, r14
    rax = t57;

    // 0x142369242: imul rax, r14
    rax = t58;

    // 0x142369246: mov rcx, rax
    rcx = v9204;

    // 0x142369249: shr rcx, 0x3c
    rcx = t59;

    // 0x14236924d: mov r13, rax
    r13 = v9204;

    // 0x142369250: shr r13, 0x20
    r13 = t60;

    // 0x142369254: shr r13, cl
    r13 = t61;

    // 0x142369257: xor r13, rax
    r13 = t62;

    // 0x14236925a: imul r13, r14
    r13 = t63;

    // 0x14236925e: and r15b, sil
    r15 = t64;

    // 0x142369261: xor r13, rdx
    r13 = t65;

    // 0x142369274: sete r8b
    r8 = t66;

    // 0x142369278: mov rdx, qword ptr [rdi + 0x50]
    rdx = v6967;

    // 0x142369286: mov r14, rdx
    r14 = v9277;

    // 0x142369289: xor r14, rax
    r14 = t67;

    // 0x14236928c: imul r14, rax
    r14 = t68;

    // 0x142369290: mov rcx, r14
    rcx = v9290;

    // 0x142369293: shr rcx, 0x3c
    rcx = t69;

    // 0x142369297: mov rsi, r14
    rsi = v9290;

    // 0x14236929a: shr rsi, 0x20
    rsi = t70;

    // 0x14236929e: shr rsi, cl
    rsi = t71;

    // 0x1423692a1: movzx ecx, r15b
    rcx = t72;

    // 0x1423692a5: and r8d, ecx
    r8 = t73;

    // 0x1423692ac: xor rsi, r14
    rsi = t74;

    // 0x1423692af: imul rsi, rax
    rsi = t75;

    // 0x1423692bd: mov r14, rdx
    r14 = v9277;

    // 0x1423692c0: xor r14, rax
    r14 = t76;

    // 0x1423692c3: imul r14, rax
    r14 = t77;

    // 0x1423692c7: mov rcx, r14
    rcx = v9364;

    // 0x1423692ca: shr rcx, 0x3c
    rcx = t78;

    // 0x1423692ce: mov r13, r14
    r13 = v9364;

    // 0x1423692d1: shr r13, 0x20
    r13 = t79;

    // 0x1423692d5: shr r13, cl
    r13 = t80;

    // 0x1423692d8: xor r13, r14
    r13 = t81;

    // 0x1423692db: imul r13, rax
    r13 = t82;

    // 0x1423692df: mov r10, qword ptr [rbp - 0x90]
    r10 = v8582;

    // 0x1423692ec: xor r13, rsi
    r13 = t83;

    // 0x1423692ef: mov rbx, rsi
    rbx = v9349;

    // 0x1423692ff: sete dil
    rdi = t84;

    // 0x142369311: mov r14, rdx
    r14 = v9277;

    // 0x142369318: xor r14, rax
    r14 = t85;

    // 0x14236931b: imul r14, rax
    r14 = t86;

    // 0x14236931f: mov rcx, r14
    rcx = v9462;

    // 0x142369322: shr rcx, 0x3c
    rcx = t87;

    // 0x142369326: mov r13, r14
    r13 = v9462;

    // 0x142369329: shr r13, 0x20
    r13 = t88;

    // 0x14236932d: shr r13, cl
    r13 = t89;

    // 0x142369330: xor r13, r14
    r13 = t90;

    // 0x142369333: imul r13, rax
    r13 = t91;

    // 0x142369337: xor r13, rsi
    r13 = t92;

    // 0x14236934e: sete sil
    rsi = t93;

    // 0x142369360: xor rdx, rax
    rdx = t94;

    // 0x142369363: imul rdx, rax
    rdx = t95;

    // 0x142369367: mov rcx, rdx
    rcx = v9545;

    // 0x14236936a: shr rcx, 0x3c
    rcx = t96;

    // 0x14236936e: mov r13, rdx
    r13 = v9545;

    // 0x142369371: shr r13, 0x20
    r13 = t97;

    // 0x142369375: shr r13, cl
    r13 = t98;

    // 0x142369378: xor r13, rdx
    r13 = t99;

    // 0x14236937b: imul r13, rax
    r13 = t100;

    // 0x14236937f: xor r13, rbx
    r13 = t101;

    // 0x14236938f: sete cl
    rcx = t102;

    // 0x142369395: or r9, qword ptr [rbp - 0x48]
    r9 = v8853;

    // 0x14236939c: or r11, qword ptr [rbp - 0x20]
    r11 = v9615;

    // 0x1423693a0: and sil, dil
    rsi = t103;

    // 0x1423693a3: and sil, cl
    rsi = t104;

    // 0x1423693a6: movzx eax, sil
    rax = t105;

    // 0x1423693aa: and eax, r10d
    rax = t106;

    // 0x1423693bf: or r8, rcx
    r8 = t107;

    // 0x1423693d1: or r11, r8
    r11 = t108;

    // 0x1423693d4: or r11, rax
    r11 = t109;

    // 0x1423693e1: imul rax, r11
    rax = t110;

    // 0x1423693ef: add rcx, rax
    rcx = t111;

    // 0x1423693f2: mov r14, rcx
    r14 = v9739;

    // 0x1423693ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v8542;

    // 0x142369406: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7831;

    // 0x14236940d: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14236941f: mov rax, rcx
    rax = v9766;

    // 0x142369422: mov rdi, rcx
    rdi = v9766;

    // 0x142369435: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8435;

    // 0x142369439: imul rcx, rsi
    rcx = v9788;

    // 0x142369464: imul rax, rsi
    rax = v9848;

    // 0x14236949f: imul rdi, rsi
    rdi = v9915;

    // 0x1423694a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8463;

    // 0x1423694ba: imul rax, qword ptr [rbp - 0x18]
    rax = v9947;

    // 0x1423694e6: imul r8, r10
    r8 = v9986;

    // 0x1423694ea: mov r13, r10
    r13 = v9404;

    // 0x1423694ed: mov r10, qword ptr [rbp - 0x70]
    r10 = v8646;

    // 0x1423694f1: mov rsi, r10
    rsi = v10016;

    // 0x142369502: mov rax, rsi
    rax = v10020;

    // 0x142369508: mov rcx, rax
    rcx = v10031;

    // 0x142369520: mov rdx, r10
    rdx = v10016;

    // 0x142369559: add rax, rcx
    rax = v10036;

    // 0x14236955e: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142369566: mov rbx, rax
    rbx = v10125;

    // 0x14236956c: add rbx, rbx
    rbx = v10145;

    // 0x14236956f: lea rcx, [rax + r8]
    rcx = v10141;

    // 0x142369573: mov r10, rcx
    r10 = v10160;

    // 0x142369576: sub rcx, rbx
    rcx = v10160;

    // 0x14236957c: mov rbx, rax
    rbx = v10125;

    // 0x142369585: mov rdx, r8
    rdx = v10141;

    // 0x142369588: shr r8, 0x25
    r8 = t112;

    // 0x14236958c: mov r14, rax
    r14 = v10125;

    // 0x1423695a3: and r10, r8
    r10 = t113;

    // 0x1423695a6: shr rdx, 0x26
    rdx = t114;

    // 0x1423695ad: adc ebx, edx
    rbx = t115;

    // 0x1423695af: and rcx, r8
    rcx = t116;

    // 0x1423695b5: sbb ebx, eax
    rbx = t115;

    // 0x1423695b7: shl rbx, 0x26
    rbx = t117;

    // 0x1423695bb: or rbx, rcx
    rbx = t118;

    // 0x1423695c9: mov rcx, rbx
    rcx = v10290;

    // 0x1423695cc: sub rcx, rax
    rcx = t119;

    // 0x1423695d9: add r8, rcx
    r8 = t120;

    // 0x1423695ec: imul r8, qword ptr [rbp - 0x10]
    r8 = v10322;

    // 0x1423695f1: sub rcx, r8
    rcx = t121;

    // 0x1423695fe: add rdx, rcx
    rdx = t122;

    // 0x142369601: add r8, rax
    r8 = t123;

    // 0x14236960e: add r15, r8
    r15 = t124;

    // 0x142369611: mov rax, qword ptr [r12 + 0x150]
    rax = v7733;

    // 0x142369627: imul r10, rax
    r10 = t125;

    // 0x142369635: mov r8, r10
    r8 = v10402;

    // 0x142369638: xor r8, rsi
    r8 = t126;

    // 0x14236963b: imul r8, rsi
    r8 = t127;

    // 0x14236963f: mov rcx, r8
    rcx = v10417;

    // 0x142369642: shr rcx, 0x3c
    rcx = t128;

    // 0x142369646: mov rax, r8
    rax = v10417;

    // 0x142369649: shr rax, 0x20
    rax = t129;

    // 0x14236964d: shr rax, cl
    rax = t130;

    // 0x142369650: imul rdx, r13
    rdx = v10361;

    // 0x142369654: add r15, rdx
    r15 = t131;

    // 0x142369657: xor rax, r8
    rax = t132;

    // 0x14236965a: imul rax, rsi
    rax = t133;

    // 0x142369668: mov rsi, r10
    rsi = v10402;

    // 0x14236966b: xor rsi, rdx
    rsi = t134;

    // 0x14236966e: imul rsi, rdx
    rsi = t135;

    // 0x142369672: mov rcx, rsi
    rcx = v10480;

    // 0x142369675: shr rcx, 0x3c
    rcx = t136;

    // 0x142369679: mov r13, rsi
    r13 = v10480;

    // 0x14236967c: shr r13, 0x20
    r13 = t137;

    // 0x142369680: shr r13, cl
    r13 = t138;

    // 0x142369683: xor r13, rsi
    r13 = t139;

    // 0x142369686: imul r13, rdx
    r13 = t140;

    // 0x14236968a: xor rax, r13
    rax = t141;

    // 0x142369697: mov r14, r10
    r14 = v10402;

    // 0x14236969a: xor r14, r8
    r14 = t142;

    // 0x14236969d: imul r14, r8
    r14 = t143;

    // 0x1423696a1: mov rcx, r14
    rcx = v10538;

    // 0x1423696a4: shr rcx, 0x3c
    rcx = t144;

    // 0x1423696a8: mov rsi, r14
    rsi = v10538;

    // 0x1423696ab: shr rsi, 0x20
    rsi = t145;

    // 0x1423696af: shr rsi, cl
    rsi = t146;

    // 0x1423696bc: add rdx, rax
    rdx = t147;

    // 0x1423696bf: xor rsi, r14
    rsi = t148;

    // 0x1423696c2: imul rsi, r8
    rsi = t149;

    // 0x1423696c6: xor rsi, r13
    rsi = t150;

    // 0x1423696d3: mov r8, r10
    r8 = v10402;

    // 0x1423696dd: xor r8, rax
    r8 = t151;

    // 0x1423696e0: imul r8, rax
    r8 = t152;

    // 0x1423696e4: mov rcx, r8
    rcx = v10617;

    // 0x1423696e7: shr rcx, 0x3c
    rcx = t153;

    // 0x1423696eb: mov r14, r8
    r14 = v10617;

    // 0x1423696ee: shr r14, 0x20
    r14 = t154;

    // 0x1423696f2: shr r14, cl
    r14 = t155;

    // 0x1423696ff: xor rcx, rsi
    rcx = t156;

    // 0x142369702: xor r14, r8
    r14 = t157;

    // 0x142369705: imul r14, rax
    r14 = t158;

    // 0x142369709: xor r14, r13
    r14 = t159;

    // 0x142369716: xor rsi, r14
    rsi = t160;

    // 0x14236971b: or rsi, rcx
    rsi = t161;

    // 0x14236971e: mov rcx, qword ptr [r12]
    rcx = v7029;

    // 0x142369726: mov r8, qword ptr [r12 + 8]
    r8 = v6743;

    // 0x14236972b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6949;

    // 0x142369743: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142369752: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7119;

    // 0x142369761: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142369770: mov rcx, qword ptr [r12 + 0x160]
    rcx = v7815;

    // 0x14236977f: mov rcx, qword ptr [r12 + 0x168]
    rcx = v7823;

    // 0x14236978e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v7991;

    // 0x14236979d: mov rcx, qword ptr [r12 + 0x180]
    rcx = v8004;

    // 0x1423697b6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8514;

    // 0x1423697ba: mov rcx, qword ptr [rcx + rsi]
    rcx = v3325;

    // 0x1423697cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9810;

    // 0x1423697d3: mov rbx, qword ptr [rcx + rsi]
    rbx = v3325;

    // 0x1423697e1: mov rcx, qword ptr [rcx + r9]
    rcx = v3325;

    // 0x1423697ec: sete al
    rax = t162;

    // 0x1423697f9: xor r10, r9
    r10 = t163;

    // 0x1423697fc: imul r10, r9
    r10 = t164;

    // 0x142369800: mov rcx, r10
    rcx = v10877;

    // 0x142369803: shr rcx, 0x3c
    rcx = t165;

    // 0x142369807: mov r11, r10
    r11 = v10877;

    // 0x14236980a: shr r11, 0x20
    r11 = t166;

    // 0x14236980e: shr r11, cl
    r11 = t167;

    // 0x14236981f: xor r11, r10
    r11 = t168;

    // 0x142369822: imul r11, r9
    r11 = t169;

    // 0x142369826: xor r11, r13
    r11 = t170;

    // 0x14236983c: sete r14b
    r14 = t171;

    // 0x142369840: and r14d, eax
    r14 = t172;

    // 0x142369843: mov rax, qword ptr [rbp - 0x50]
    rax = v8835;

    // 0x14236984b: imul rdx, r14
    rdx = t173;

    // 0x14236984f: mov r15, qword ptr [rbp - 0x68]
    r15 = v8542;

    // 0x142369856: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8435;

    // 0x14236986a: sub r9, rdx
    r9 = t174;

    // 0x14236986d: imul r9, rcx
    r9 = v10998;

    // 0x142369882: mov rsi, rax
    rsi = v11021;

    // 0x142369893: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8646;

    // 0x142369897: xor rdi, rax
    rdi = v11041;

    // 0x14236989e: mov rcx, rdi
    rcx = v11052;

    // 0x1423698a5: mov r10, rdi
    r10 = v11052;

    // 0x1423698be: add r9, rdx
    r9 = t175;

    // 0x1423698c1: mov rax, r10
    rax = v11092;

    // 0x1423698c4: sub rax, r9
    rax = t176;

    // 0x1423698d1: add rdi, rax
    rdi = t177;

    // 0x1423698de: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8953;

    // 0x1423698e5: xor rdx, rax
    rdx = t178;

    // 0x1423698e8: imul rdx, rax
    rdx = t179;

    // 0x1423698ec: mov rcx, rdx
    rcx = v11149;

    // 0x1423698ef: shr rcx, 0x3c
    rcx = t180;

    // 0x1423698f3: mov r10, rdx
    r10 = v11149;

    // 0x1423698f6: shr r10, 0x20
    r10 = t181;

    // 0x1423698fa: shr r10, cl
    r10 = t182;

    // 0x142369901: add rdi, r9
    rdi = v11110;

    // 0x142369904: xor r10, rdx
    r10 = t183;

    // 0x142369907: imul r10, rax
    r10 = t184;

    // 0x14236990b: xor r10, qword ptr [rbp - 0x108]
    r10 = t185;

    // 0x142369920: sub rax, rdi
    rax = t186;

    // 0x142369923: imul rax, qword ptr [rbp - 0x98]
    rax = v11221;

    // 0x14236992b: mov rdx, r10
    rdx = v11201;

    // 0x14236992e: sub rdx, rdi
    rdx = t187;

    // 0x142369931: sub rdx, rax
    rdx = t188;

    // 0x14236993e: mov r11, qword ptr [rbp - 0x78]
    r11 = v9277;

    // 0x142369942: xor r11, r10
    r11 = t189;

    // 0x142369945: imul r11, r10
    r11 = t190;

    // 0x142369949: mov rcx, r11
    rcx = v11262;

    // 0x14236994c: shr rcx, 0x3c
    rcx = t191;

    // 0x142369950: mov r13, r11
    r13 = v11262;

    // 0x142369953: shr r13, 0x20
    r13 = t192;

    // 0x142369957: shr r13, cl
    r13 = t193;

    // 0x142369964: add rcx, rdx
    rcx = t194;

    // 0x142369967: xor r13, r11
    r13 = t195;

    // 0x14236996a: imul r13, r10
    r13 = t196;

    // 0x14236996e: xor r13, qword ptr [rbp - 0xe8]
    r13 = t197;

    // 0x142369975: imul rcx, qword ptr [rbp - 0x80]
    rcx = t198;

    // 0x14236997a: lea rsi, [rax + rcx]
    rsi = t199;

    // 0x14236997e: add rsi, rdi
    rsi = t200;

    // 0x142369981: mov rdx, r13
    rdx = v11312;

    // 0x142369984: sub rdx, rdi
    rdx = t201;

    // 0x142369987: sub rdx, rax
    rdx = t202;

    // 0x14236998a: sub rdx, rcx
    rdx = t203;

    // 0x142369997: sub rax, rsi
    rax = t204;

    // 0x14236999a: imul rax, qword ptr [rbp - 0x20]
    rax = v11361;

    // 0x14236999f: sub rdx, rax
    rdx = t205;

    // 0x1423699ac: add rcx, rdx
    rcx = t206;

    // 0x1423699af: add rsi, qword ptr [rbp - 0x40]
    rsi = t207;

    // 0x1423699b3: add rsi, rax
    rsi = t208;

    // 0x1423699b6: mov r9, qword ptr [rbp - 0x88]
    r9 = v9648;

    // 0x1423699bd: imul rcx, r9
    rcx = t209;

    // 0x1423699cb: add rsi, rax
    rsi = t210;

    // 0x1423699ce: add rsi, rcx
    rsi = t211;

    // 0x1423699de: mov rdx, rbx
    rdx = v10849;

    // 0x1423699e1: shr rdx, cl
    rdx = t212;

    // 0x1423699ee: imul rax, r8
    rax = t213;

    // 0x1423699f2: sub rax, rdx
    rax = t214;

    // 0x1423699f5: imul rax, r14
    rax = t215;

    // 0x1423699fd: add rax, rdx
    rax = t216;

    // 0x142369a0d: sub rcx, rax
    rcx = t217;

    // 0x142369a1a: add rdx, rcx
    rdx = t218;

    // 0x142369a37: mov r15, qword ptr [rbp - 0x10]
    r15 = v11021;

    // 0x142369a3b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10978;

    // 0x142369a3f: or r15, rsi
    r15 = v11553;

    // 0x142369a42: imul rdx, r15
    rdx = v11524;

    // 0x142369a46: sub r8, rax
    r8 = t219;

    // 0x142369a49: mov rcx, rdi
    rcx = v11543;

    // 0x142369a4c: xor rcx, qword ptr [rbp - 0x38]
    rcx = t220;

    // 0x142369a50: mov r10, rcx
    r10 = v11576;

    // 0x142369a57: sub r10, rax
    r10 = t221;

    // 0x142369a64: imul r11, rcx
    r11 = t222;

    // 0x142369a68: sub r11, rax
    r11 = t223;

    // 0x142369a6b: add rax, rdx
    rax = t224;

    // 0x142369a6e: sub r8, rdx
    r8 = t225;

    // 0x142369a71: sub r10, rdx
    r10 = t226;

    // 0x142369a74: sub r11, rdx
    r11 = t227;

    // 0x142369a77: imul r8, qword ptr [rbp - 0x48]
    r8 = t228;

    // 0x142369a7c: add rax, r8
    rax = t229;

    // 0x142369a7f: sub r10, r8
    r10 = t230;

    // 0x142369a82: sub r11, r8
    r11 = t231;

    // 0x142369a85: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9697;

    // 0x142369a89: imul r10, rcx
    r10 = v11662;

    // 0x142369a8d: add rax, r10
    rax = t232;

    // 0x142369a90: sub r11, r10
    r11 = t233;

    // 0x142369a93: imul r11, r9
    r11 = t234;

    // 0x142369a97: add r11, rax
    r11 = t235;

    // 0x142369a9a: mov rax, qword ptr [rbp - 0x30]
    rax = v11423;

    // 0x142369ab1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10711;

    // 0x142369ab8: imul rdx, r10
    rdx = t236;

    // 0x142369abc: mov rax, qword ptr [rbp - 0xb0]
    rax = v10763;

    // 0x142369ac3: sub rdx, rax
    rdx = t237;

    // 0x142369ac6: imul rdx, r14
    rdx = t238;

    // 0x142369aca: add rdx, rax
    rdx = t239;

    // 0x142369ad7: imul rax, r10
    rax = t240;

    // 0x142369ae5: imul r8, r10
    r8 = t241;

    // 0x142369ae9: sub r10, rdx
    r10 = t242;

    // 0x142369aec: imul rsi, r10
    rsi = v11778;

    // 0x142369af0: sub rax, rdx
    rax = t243;

    // 0x142369af3: sub rax, rsi
    rax = t244;

    // 0x142369afb: sub r8, rdx
    r8 = t245;

    // 0x142369afe: sub r8, rsi
    r8 = t246;

    // 0x142369b01: lea r11, [rsi + rax]
    r11 = v11786;

    // 0x142369b05: sub r8, rax
    r8 = v11818;

    // 0x142369b08: sub r10, r11
    r10 = t247;

    // 0x142369b0b: add rdx, r11
    rdx = t248;

    // 0x142369b0e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9666;

    // 0x142369b15: or rsi, rcx
    rsi = v11852;

    // 0x142369b18: or rsi, qword ptr [rbp - 0x80]
    rsi = t249;

    // 0x142369b1c: imul r10, rsi
    r10 = t250;

    // 0x142369b20: sub r8, r10
    r8 = t251;

    // 0x142369b23: add rdx, r10
    rdx = t252;

    // 0x142369b26: mov r14, r9
    r14 = v11407;

    // 0x142369b29: imul r8, r9
    r8 = t253;

    // 0x142369b2d: add rdx, r8
    rdx = t254;

    // 0x142369b43: mov r9, qword ptr [rbp - 0x78]
    r9 = v9277;

    // 0x142369b47: imul rdx, r9
    rdx = t255;

    // 0x142369b4b: or rsi, r15
    rsi = t256;

    // 0x142369b4e: mov r8, rsi
    r8 = v11923;

    // 0x142369b51: imul r8, r9
    r8 = t257;

    // 0x142369b5f: imul r10, r8
    r10 = t258;

    // 0x142369b63: add r10, rdx
    r10 = t259;

    // 0x142369b66: imul r8, rax
    r8 = t260;

    // 0x142369b74: imul rax, r9
    rax = t261;

    // 0x142369b78: add r8, rax
    r8 = t262;

    // 0x142369b7b: imul r8, r14
    r8 = t263;

    // 0x142369b7f: add r8, r10
    r8 = t264;

    // 0x142369b87: mov rax, rbx
    rax = v10849;

    // 0x142369b8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10737;

    // 0x142369b91: or rax, rcx
    rax = t265;

    // 0x142369b94: lea rdx, [rbx + rcx]
    rdx = t266;

    // 0x142369b98: mov r8, rdx
    r8 = v12002;

    // 0x142369b9b: sub rdx, rax
    rdx = t267;

    // 0x142369ba8: mov r10, rbx
    r10 = v10849;

    // 0x142369bab: and r10, r9
    r10 = t268;

    // 0x142369bae: and r8, r9
    r8 = t269;

    // 0x142369bb1: shr rbx, 0x28
    rbx = t270;

    // 0x142369bb5: mov r11, rcx
    r11 = v11993;

    // 0x142369bb8: shr r11, 0x28
    r11 = t271;

    // 0x142369bbc: mov eax, ebx
    rax = t272;

    // 0x142369bbe: or eax, r11d
    rax = t273;

    // 0x142369bc4: adc ebx, r11d
    rbx = t274;

    // 0x142369bc7: and rdx, r9
    rdx = t275;

    // 0x142369bcd: sbb ebx, eax
    rbx = t276;

    // 0x142369bcf: shl rbx, 0x28
    rbx = t277;

    // 0x142369bd3: or rbx, rdx
    rbx = t278;

    // 0x142369bd6: mov r8, qword ptr [rbp - 0x28]
    r8 = v10952;

    // 0x142369bda: mov rax, r8
    rax = v12114;

    // 0x142369bdd: mov r9, r14
    r9 = v11888;

    // 0x142369be0: or rax, r14
    rax = t279;

    // 0x142369be3: or rax, rsi
    rax = t280;

    // 0x142369be6: sub rcx, rbx
    rcx = t281;

    // 0x142369be9: imul rcx, rax
    rcx = t282;

    // 0x142369bed: add rcx, rbx
    rcx = t283;

    // 0x142369bf8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10750;

    // 0x142369bff: sub rcx, rbx
    rcx = t284;

    // 0x142369c02: imul rcx, rax
    rcx = t285;

    // 0x142369c06: add rcx, rbx
    rcx = t286;

    // 0x142369c1b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10290;

    // 0x142369c22: imul rax, rcx
    rax = t287;

    // 0x142369c26: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8646;

    // 0x142369c2a: sub rcx, rdx
    rcx = v12200;

    // 0x142369c2d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v12208;

    // 0x142369c32: sub rdi, rdx
    rdi = v11543;

    // 0x142369c35: add rdx, rcx
    rdx = v12216;

    // 0x142369c38: sub rax, rdx
    rax = t288;

    // 0x142369c40: add rdx, rax
    rdx = v12228;

    // 0x142369c43: sub rdi, rcx
    rdi = t289;

    // 0x142369c46: add rcx, rax
    rcx = v12216;

    // 0x142369c49: sub rdi, rax
    rdi = v12256;

    // 0x142369c4c: neg rcx
    rcx = t290;

    // 0x142369c4f: mov r14, qword ptr [rbp - 0x48]
    r14 = v9679;

    // 0x142369c53: imul rcx, r14
    rcx = t291;

    // 0x142369c57: add rdx, rcx
    rdx = t292;

    // 0x142369c5a: sub rdi, rcx
    rdi = t293;

    // 0x142369c5d: mov r11, r9
    r11 = v12118;

    // 0x142369c60: mov r10, qword ptr [rbp - 0x20]
    r10 = v9697;

    // 0x142369c64: or r11, r10
    r11 = t294;

    // 0x142369c67: imul rdi, r11
    rdi = t295;

    // 0x142369c6b: add rdi, rdx
    rdi = t296;

    // 0x142369c76: mov rax, qword ptr [rbp - 0x130]
    rax = v10101;

    // 0x142369c85: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10402;

    // 0x142369c8c: mov rax, qword ptr [rbp - 0xd8]
    rax = v10832;

    // 0x142369c93: sub rcx, rax
    rcx = t297;

    // 0x142369c96: imul rcx, r8
    rcx = t298;

    // 0x142369c9a: add rcx, rax
    rcx = t299;

    // 0x142369c9d: or r15, r14
    r15 = t300;

    // 0x142369ca0: mov rax, qword ptr [rbp - 0x38]
    rax = v10387;

    // 0x142369ca4: sub rax, rcx
    rax = t301;

    // 0x142369ca7: mov rdx, rcx
    rdx = v12373;

    // 0x142369caa: imul rax, r15
    rax = t302;

    // 0x142369cae: mov rsi, rax
    rsi = v12400;

    // 0x142369cbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11576;

    // 0x142369cbf: imul rax, rcx
    rax = t303;

    // 0x142369cc3: sub rcx, rdx
    rcx = t304;

    // 0x142369cc6: sub rax, rdx
    rax = t305;

    // 0x142369cc9: add rdx, rsi
    rdx = t306;

    // 0x142369ccc: sub rcx, rsi
    rcx = t307;

    // 0x142369ccf: sub rax, rsi
    rax = t308;

    // 0x142369cd2: imul rcx, r10
    rcx = v12438;

    // 0x142369cd6: add rdx, rcx
    rdx = t309;

    // 0x142369cd9: sub rax, rcx
    rax = t310;

    // 0x142369cdc: imul rax, r9
    rax = t311;

    // 0x142369ce0: add rax, rdx
    rax = t312;

    // 0x142369ceb: mov al, byte ptr [rbp - 1]
    rax = t313;

    // 0x142369cee: and al, byte ptr [rbp - 2]
    rax = t314;

    // 0x142369cf1: and al, byte ptr [rbp - 3]
    rax = t315;

    // 0x142369cf4: movzx ecx, al
    rcx = t316;

    // 0x142369cf7: mov r9, qword ptr [rbp - 0x68]
    r9 = v8542;

    // 0x142369cfb: or ecx, r9d
    rcx = t317;

    // 0x142369cfe: and ecx, dword ptr [rbp - 0x90]
    rcx = t318;

    // 0x142369d04: mov r15, qword ptr [rbp - 0xe0]
    r15 = v10776;

    // 0x142369d0b: mov rax, r15
    rax = v12535;

    // 0x142369d2d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10789;

    // 0x142369d3c: add rdi, rdx
    rdi = v12552;

    // 0x142369d3f: add rdi, rsi
    rdi = v12545;

    // 0x142369d42: add rax, r15
    rax = v12535;

    // 0x142369d58: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8953;

    // 0x142369d5f: mov rax, qword ptr [rbp - 0xf8]
    rax = v10853;

    // 0x142369d66: sub rsi, rax
    rsi = t319;

    // 0x142369d69: imul r8, rsi
    r8 = t320;

    // 0x142369d6d: add rax, r8
    rax = t321;

    // 0x142369d70: mov rbx, rax
    rbx = v12636;

    // 0x142369d7d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9277;

    // 0x142369d81: imul rax, rdi
    rax = t322;

    // 0x142369d85: sub rdi, rbx
    rdi = t323;

    // 0x142369d88: mov r15, qword ptr [rbp - 0x18]
    r15 = v10978;

    // 0x142369d8c: imul rdi, r15
    rdi = v12654;

    // 0x142369d90: add r8, rdi
    r8 = t324;

    // 0x142369d93: sub rsi, r8
    rsi = t325;

    // 0x142369d96: sub rax, rbx
    rax = t326;

    // 0x142369d99: sub rax, rdi
    rax = t327;

    // 0x142369d9c: mov r10, qword ptr [rbp - 0x10]
    r10 = v11021;

    // 0x142369da4: sub rsi, rax
    rsi = v12676;

    // 0x142369da7: imul rsi, r14
    rsi = t328;

    // 0x142369dab: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10724;

    // 0x142369db2: sub rdx, rbx
    rdx = t329;

    // 0x142369db5: sub rdx, rdi
    rdx = t330;

    // 0x142369db8: sub rdx, rax
    rdx = v12728;

    // 0x142369dbb: sub rdx, rsi
    rdx = t331;

    // 0x142369dbe: imul rdx, r11
    rdx = t332;

    // 0x142369dc2: add rdi, rbx
    rdi = t333;

    // 0x142369dc5: add rdi, rax
    rdi = v12756;

    // 0x142369dc8: add rdi, rsi
    rdi = t334;

    // 0x142369dcb: add rdi, rdx
    rdi = t335;

    // 0x142369dce: mov rbx, qword ptr [rbp - 0x118]
    rbx = v10802;

    // 0x142369dd5: mov rax, rbx
    rax = v12788;

    // 0x142369df7: mov r11, qword ptr [rbp - 0x120]
    r11 = v10815;

    // 0x142369e06: add r8, rdx
    r8 = v12805;

    // 0x142369e09: add r8, rsi
    r8 = v12798;

    // 0x142369e0c: add rax, rbx
    rax = v12788;

    // 0x142369e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10696;

    // 0x142369e3b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11092;

    // 0x142369e53: sub r13, rdi
    r13 = t336;

    // 0x142369e56: imul rdx, r14
    rdx = t337;

    // 0x142369e5a: sub r13, rdx
    r13 = t338;

    // 0x142369e67: add rax, r13
    rax = t339;

    // 0x142369e6a: add rdx, rcx
    rdx = t340;

    // 0x142369e77: add rcx, rdx
    rcx = t341;

    // 0x142369e7a: mov r11, qword ptr [rbp - 0x88]
    r11 = v9648;

    // 0x142369e81: imul rax, r11
    rax = t342;

    // 0x142369e85: add rcx, rax
    rcx = t343;

    // 0x142369e9a: add rax, qword ptr [rbp - 0x58]
    rax = t344;

    // 0x142369e9e: imul rax, qword ptr [rbp - 0x80]
    rax = t345;

    // 0x142369ea3: mov r9, qword ptr [rbp - 0x138]
    r9 = v9762;

    // 0x142369eaa: mov rdx, rsi
    rdx = v12893;

    // 0x142369ebd: add rcx, rax
    rcx = t346;

    // 0x142369ed2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10952;

    // 0x142369ed6: imul rax, rcx
    rax = t347;

    // 0x142369ee4: imul rdx, rcx
    rdx = t348;

    // 0x142369ef2: add rcx, rdx
    rcx = t349;

    // 0x142369ef5: imul rcx, r15
    rcx = v13061;

    // 0x142369ef9: sub rdx, rcx
    rdx = t350;

    // 0x142369f06: add rsi, rdx
    rsi = t351;

    // 0x142369f0d: sub rdx, rsi
    rdx = v13073;

    // 0x142369f1a: add rdi, rdx
    rdi = t352;

    // 0x142369f1d: imul rdi, r14
    rdi = t353;

    // 0x142369f21: sub rdx, rdi
    rdx = t354;

    // 0x142369f2e: add r8, rdx
    r8 = t355;

    // 0x142369f31: imul r8, qword ptr [rbp - 0x20]
    r8 = v13127;

    // 0x142369f36: sub rdx, r8
    rdx = t356;

    // 0x142369f43: add rdx, r10
    rdx = t357;

    // 0x142369f46: add rdx, 0x94e6e
    rdx = t358;

    // 0x142369f4d: imul rdx, r11
    rdx = t359;

    // 0x142369f51: add rax, r9
    rax = t360;

    // 0x142369f54: add rax, rcx
    rax = t361;

    // 0x142369f57: add rax, rsi
    rax = v13177;

    // 0x142369f5a: add rax, rdi
    rax = t362;

    // 0x142369f5d: add rax, r8
    rax = t363;

    // 0x142369f60: add rax, rdx
    rax = t364;

    // 0x142369f6d: add rcx, rax
    rcx = t365;

    // 0x142369f70: add rcx, qword ptr [rbp - 0x30]
    rcx = t366;

    // 0x142369f7b: pop rbp
    rbp = v8344;

    // 0x140427822: mov rsp, r12
    rsp = v9760;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11704;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11894;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11972;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12146;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12179;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12325;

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
    r10 = v12344;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12478;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12780;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v13261;

    // 0x1401b0df3: mov r8, rcx
    r8 = v13261;

    // 0x1401b0df6: imul r8, rax
    r8 = t367;

    // 0x1401b0dfa: mov r14, r8
    r14 = v13413;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t368;

    // 0x1401b0e01: mov rcx, r8
    rcx = v13413;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t369;

    // 0x1401b0e08: mov r15, r14
    r15 = v13419;

    // 0x1401b0e0b: shr r15, cl
    r15 = t370;

    // 0x1401b0e17: xor r15, r8
    r15 = t371;

    // 0x1401b0e1a: imul r15, rax
    r15 = t372;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t373;

    // 0x1401b0e21: shr r14, cl
    r14 = t374;

    // 0x1401b0e24: xor r14, r8
    r14 = t375;

    // 0x1401b0e27: imul r14, rax
    r14 = t376;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t377;

    // 0x1401b0e38: imul rcx, r14
    rcx = t378;

    // 0x1401b0e46: xor rax, rcx
    rax = t379;

    // 0x1401b0e51: sub r8, rcx
    r8 = v13512;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t380;

    // 0x1401b0e69: neg rcx
    rcx = t381;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t382;

    // 0x1401b0e89: xor r8, rcx
    r8 = t383;

    // 0x1401b0e96: imul rcx, r15
    rcx = t384;

    // 0x1401b0ea1: neg rcx
    rcx = t385;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t386;

    // 0x1401b0eba: imul rcx, r14
    rcx = t387;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t388;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v13620;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v13608;

    // 0x14027c200: mov rax, rcx
    rax = v13635;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t389;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t390;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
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
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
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
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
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
    *(uint8_t*)0x7fff001feecf = t412;
    *(uint8_t*)0x7fff001feece = t413;
    *(uint8_t*)0x7fff001feecd = t414;
    *(uint8_t*)0x7fff001feecc = t415;
    *(uint8_t*)0x7fff001feecb = t416;
    *(uint8_t*)0x7fff001feeca = t417;
    *(uint8_t*)0x7fff001feec9 = t418;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t426;
    *(uint8_t*)0x7fff001fef2e = t427;
    *(uint8_t*)0x7fff001fef2d = t428;
    *(uint8_t*)0x7fff001fef2c = t429;
    *(uint8_t*)0x7fff001fef2b = t430;
    *(uint8_t*)0x7fff001fef2a = t431;
    *(uint8_t*)0x7fff001fef29 = t432;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t433;
    *(uint8_t*)0x7fff001fef3e = t434;
    *(uint8_t*)0x7fff001fef3d = t435;
    *(uint8_t*)0x7fff001fef3c = t436;
    *(uint8_t*)0x7fff001fef3b = t437;
    *(uint8_t*)0x7fff001fef3a = t438;
    *(uint8_t*)0x7fff001fef39 = t439;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t440;
    *(uint8_t*)0x7fff001fef46 = t441;
    *(uint8_t*)0x7fff001fef45 = t442;
    *(uint8_t*)0x7fff001fef44 = t443;
    *(uint8_t*)0x7fff001fef43 = t444;
    *(uint8_t*)0x7fff001fef42 = t445;
    *(uint8_t*)0x7fff001fef41 = t446;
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
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t454;
    *(uint8_t*)0x7fff001fef96 = t455;
    *(uint8_t*)0x7fff001fef95 = t456;
    *(uint8_t*)0x7fff001fef94 = t457;
    *(uint8_t*)0x7fff001fef93 = t458;
    *(uint8_t*)0x7fff001fef92 = t459;
    *(uint8_t*)0x7fff001fef91 = t460;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d99d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ad99c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ad9ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417b45cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417b45e2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1417b45f8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc8f8f69c7c0a083f;

    // 0x1417b460f: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc8f8f69c7c0a0840;

    // 0x1417b461d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2842;

    // 0x1417b46be: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2890;

    // 0x1417b46f1: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3007;

    // 0x1417b471a: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3130;

    // 0x1417b4727: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1417b4769: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3219;

    // 0x1417b4778: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x1417b4795: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1417b479f: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3299;

    // 0x1417b47aa: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t475;
    *(uint8_t*)0x7fff001feda6 = t476;
    *(uint8_t*)0x7fff001feda5 = t477;
    *(uint8_t*)0x7fff001feda4 = t478;
    *(uint8_t*)0x7fff001feda3 = t479;
    *(uint8_t*)0x7fff001feda2 = t480;
    *(uint8_t*)0x7fff001feda1 = t481;
    *(uint64_t*)0x7fff001feda0 = v3312;

    // 0x1417b47b5: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t482;
    *(uint8_t*)0x7fff001fecf6 = t483;
    *(uint8_t*)0x7fff001fecf5 = t484;
    *(uint8_t*)0x7fff001fecf4 = t485;
    *(uint8_t*)0x7fff001fecf3 = t486;
    *(uint8_t*)0x7fff001fecf2 = t487;
    *(uint8_t*)0x7fff001fecf1 = t488;
    *(uint64_t*)0x7fff001fecf0 = v3325;

    // 0x1417b47c0: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3338;

    // 0x1417b47c8: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t489;
    *(uint8_t*)0x7fff001fecee = t490;
    *(uint8_t*)0x7fff001feced = t491;
    *(uint8_t*)0x7fff001fecec = t492;
    *(uint8_t*)0x7fff001feceb = t493;
    *(uint8_t*)0x7fff001fecea = t494;
    *(uint8_t*)0x7fff001fece9 = t495;
    *(uint64_t*)0x7fff001fece8 = v3351;

    // 0x1417b47d6: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3364;

    // 0x1417b47e4: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t496;
    *(uint8_t*)0x7fff001fece6 = t497;
    *(uint8_t*)0x7fff001fece5 = t498;
    *(uint8_t*)0x7fff001fece4 = t499;
    *(uint8_t*)0x7fff001fece3 = t500;
    *(uint8_t*)0x7fff001fece2 = t501;
    *(uint8_t*)0x7fff001fece1 = t502;
    *(uint64_t*)0x7fff001fece0 = v3377;

    // 0x1417b47f2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t503;
    *(uint8_t*)0x7fff001fedfe = t504;
    *(uint8_t*)0x7fff001fedfd = t505;
    *(uint8_t*)0x7fff001fedfc = t506;
    *(uint8_t*)0x7fff001fedfb = t507;
    *(uint8_t*)0x7fff001fedfa = t508;
    *(uint8_t*)0x7fff001fedf9 = t509;
    *(uint64_t*)0x7fff001fedf8 = v3390;

    // 0x1417b47fd: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3403;

    // 0x1417b480b: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3416;

    // 0x1417b4819: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t510;
    *(uint8_t*)0x7fff001fecb6 = t511;
    *(uint8_t*)0x7fff001fecb5 = t512;
    *(uint8_t*)0x7fff001fecb4 = t513;
    *(uint8_t*)0x7fff001fecb3 = t514;
    *(uint8_t*)0x7fff001fecb2 = t515;
    *(uint8_t*)0x7fff001fecb1 = t516;
    *(uint64_t*)0x7fff001fecb0 = v3429;

    // 0x1417b4827: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3442;

    // 0x1417b4835: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3455;

    // 0x1417b485a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3483;

    // 0x1417b487b: mov word ptr [rax + rbx], cx
    *(uint16_t*)0x7fff001fec80 = 0xf8b6;

    // 0x1417b48c1: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xc0;
    *(uint8_t*)0x7fff001fecc6 = 0x63;
    *(uint8_t*)0x7fff001fecc5 = 0xa6;
    *(uint8_t*)0x7fff001fecc4 = 0xea;
    *(uint8_t*)0x7fff001fecc3 = 0x1e;
    *(uint8_t*)0x7fff001fecc2 = 0x41;
    *(uint8_t*)0x7fff001fecc1 = 0xf4;
    *(uint64_t*)0x7fff001fecc0 = v3596;

    // 0x1417b48d1: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v3617;

    // 0x1417b4908: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3674;

    // 0x1417b491b: movdqu xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffc063a6ea1e41f4b6;

    // 0x1417b4939: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf45ec1d1adb9fa94;

    // 0x1417b4945: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3758;

    // 0x1417b498f: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3828;

    // 0x1417b49e8: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2882;

    // 0x1417b4a03: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3756;

    // 0x1417b4a17: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3994;

    // 0x1417b4a1e: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3248;

    // 0x1417b4ab1: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4183;

    // 0x1417b4abc: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v4200;

    // 0x1417b4acb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4236;

    // 0x1417b4ada: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v4270;

    // 0x1417b4ae8: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t517;
    *(uint8_t*)0x7fff001fed5e = t518;
    *(uint8_t*)0x7fff001fed5d = t519;
    *(uint8_t*)0x7fff001fed5c = t520;
    *(uint8_t*)0x7fff001fed5b = t521;
    *(uint8_t*)0x7fff001fed5a = t522;
    *(uint8_t*)0x7fff001fed59 = t523;
    *(uint64_t*)0x7fff001fed58 = v4287;

    // 0x1417b4b2f: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4363;

    // 0x1417b4b40: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3905;

    // 0x1417b4b7e: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4461;

    // 0x1417b4bc8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417b4bce: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4565;

    // 0x1417b4bdf: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4582;

    // 0x1417b4c33: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4285;

    // 0x1417b4c3e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4730;

    // 0x1417b4cb3: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v4851;

    // 0x1417b4d1f: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v4985;

    // 0x1417b4d48: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5036;

    // 0x1417b4d92: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5123;

    // 0x1417b4de0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8bced9f8e7874033;

    // 0x1417b4de6: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5234;

    // 0x1417b4e1d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5289;

    // 0x1417b4e2b: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5318;

    // 0x1417b4ebb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5482;

    // 0x1417b4edd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5b32986d59c18504;

    // 0x1417b4f1c: mov qword ptr [r11 + rbx], rcx
    *(uint64_t*)0x7fff001fec80 = v5577;

    // 0x1417b4f34: cmp r8, rax
    *(bytes<0>*)<sym> = 0x87656a21dc1ba46b;

    // 0x1417b4f6f: mov qword ptr [r14 + rcx], rbx
    *(uint64_t*)0x7fff001fec80 = v5670;

    // 0x1417b4f81: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001fec87 = t524;
    *(uint8_t*)0x7fff001fec86 = t525;
    *(uint8_t*)0x7fff001fec85 = t526;
    *(uint8_t*)0x7fff001fec84 = t527;
    *(uint8_t*)0x7fff001fec83 = t528;
    *(uint8_t*)0x7fff001fec82 = t529;
    *(uint8_t*)0x7fff001fec81 = t530;
    *(uint64_t*)0x7fff001fec80 = v5687;

    // 0x1417b4f99: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7627884418adfcbc;

    // 0x1417b4ff4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5836;

    // 0x1417b5000: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5858;

    // 0x1417b5055: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5958;

    // 0x1417b50dc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6123;

    // 0x1417b50f4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb063afe469f04a5d;

    // 0x1417b5135: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x1b;
    *(uint8_t*)0x7fff001fec91 = 0xd;
    *(uint64_t*)0x7fff001fec90 = v6215;

    // 0x1417b5150: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9d8e795f618e5330;

    // 0x1417b5192: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd5c4ad37f9a76729;

    // 0x1417b5213: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6517;

    // 0x1417b5232: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6547;

    // 0x1417b52cc: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v6751;

    // 0x1417b53e7: mov qword ptr [r11], rax
    *(uint64_t*)0x7fff001fee40 = v7029;

    // 0x1417b53ea: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v6743;

    // 0x1417b53ee: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t538;
    *(uint8_t*)0x7fff001fee76 = t539;
    *(uint8_t*)0x7fff001fee75 = t540;
    *(uint8_t*)0x7fff001fee74 = t541;
    *(uint8_t*)0x7fff001fee73 = t542;
    *(uint8_t*)0x7fff001fee72 = t543;
    *(uint8_t*)0x7fff001fee71 = t544;
    *(uint64_t*)0x7fff001fee70 = v6949;

    // 0x1417b53f2: mov qword ptr [r11 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
    *(uint64_t*)0x7fff001fee90 = v6967;

    // 0x1417b5403: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v7084;

    // 0x1417b540d: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v6464;

    // 0x1417b5418: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t552;
    *(uint8_t*)0x7fff001fef2e = t553;
    *(uint8_t*)0x7fff001fef2d = t554;
    *(uint8_t*)0x7fff001fef2c = t555;
    *(uint8_t*)0x7fff001fef2b = t556;
    *(uint8_t*)0x7fff001fef2a = t557;
    *(uint8_t*)0x7fff001fef29 = t558;
    *(uint64_t*)0x7fff001fef28 = v7119;

    // 0x1417b5449: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7166;

    // 0x1417b549d: mov qword ptr [r11 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7307;

    // 0x1417b54c4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t559;
    *(uint8_t*)0x7fff001fedfe = t560;
    *(uint8_t*)0x7fff001fedfd = t561;
    *(uint8_t*)0x7fff001fedfc = t562;
    *(uint8_t*)0x7fff001fedfb = t563;
    *(uint8_t*)0x7fff001fedfa = t564;
    *(uint8_t*)0x7fff001fedf9 = t565;
    *(uint64_t*)0x7fff001fedf8 = v7342;

    // 0x1417b5542: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7470;

    // 0x1417b55ba: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v7592;

    // 0x1417b562b: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t566;
    *(uint8_t*)0x7fff001fef96 = t567;
    *(uint8_t*)0x7fff001fef95 = t568;
    *(uint8_t*)0x7fff001fef94 = t569;
    *(uint8_t*)0x7fff001fef93 = t570;
    *(uint8_t*)0x7fff001fef92 = t571;
    *(uint8_t*)0x7fff001fef91 = t572;
    *(uint64_t*)0x7fff001fef90 = v7733;

    // 0x1417b5667: mov qword ptr [rdi + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v7823;

    // 0x1417b566e: mov qword ptr [rdi + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7815;

    // 0x1417b56a6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
    *(uint64_t*)0x7fff001fefb0 = v7903;

    // 0x1417b570f: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8004;

    // 0x1417b5717: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7991;

    // 0x1417b578b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8128;

    // 0x142368f82: push rbp
    *(uint8_t*)0x7fff001fee37 = t580;
    *(uint8_t*)0x7fff001fee36 = t581;
    *(uint8_t*)0x7fff001fee35 = t582;
    *(uint8_t*)0x7fff001fee34 = t583;
    *(uint8_t*)0x7fff001fee33 = t584;
    *(uint8_t*)0x7fff001fee32 = t585;
    *(uint8_t*)0x7fff001fee31 = t586;
    *(uint64_t*)0x7fff001fee30 = v8344;

    // 0x142368fc1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4afe7969cec20cdd;

    // 0x142368fc7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8405;

    // 0x142368fd7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4afe7969cec20cde;

    // 0x142368fe0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8435;

    // 0x142368feb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8371;

    // 0x142368ff2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8463;

    // 0x142369013: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8514;

    // 0x142369026: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x43ba31a36fd7bf26;

    // 0x14236902c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8552;

    // 0x14236903c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1d910d51c58d09ae;

    // 0x142369042: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8582;

    // 0x1423690b7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8715;

    // 0x1423690bf: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8733;

    // 0x1423690d0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8646;

    // 0x1423690f6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8695;

    // 0x14236910a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8835;

    // 0x142369151: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2f;
    *(uint8_t*)0x7fff001fed0e = 0xf8;
    *(uint8_t*)0x7fff001fed0d = 0xe7;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0xd9;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v8922;

    // 0x14236915c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7831;

    // 0x1423691d3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t587;
    *(uint8_t*)0x7fff001fed96 = t588;
    *(uint8_t*)0x7fff001fed95 = t589;
    *(uint8_t*)0x7fff001fed94 = t590;
    *(uint8_t*)0x7fff001fed93 = t591;
    *(uint8_t*)0x7fff001fed92 = t592;
    *(uint8_t*)0x7fff001fed91 = t593;
    *(uint64_t*)0x7fff001fed90 = v8953;

    // 0x142369206: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t594;
    *(uint8_t*)0x7fff001fed2e = t595;
    *(uint8_t*)0x7fff001fed2d = t596;
    *(uint8_t*)0x7fff001fed2c = t597;
    *(uint8_t*)0x7fff001fed2b = t598;
    *(uint8_t*)0x7fff001fed2a = t599;
    *(uint8_t*)0x7fff001fed29 = t600;
    *(uint64_t*)0x7fff001fed28 = v9053;

    // 0x142369220: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xed;
    *(uint8_t*)0x7fff001fedce = 0xc9;
    *(uint8_t*)0x7fff001fedcd = 0x2;
    *(uint8_t*)0x7fff001fedcc = 0x8;
    *(uint8_t*)0x7fff001fedcb = 0x66;
    *(uint8_t*)0x7fff001fedca = 0x41;
    *(uint8_t*)0x7fff001fedc9 = 0xd9;
    *(uint64_t*)0x7fff001fedc8 = v8542;

    // 0x142369271: cmp r13, rax
    *(bytes<0>*)<sym> = t601;

    // 0x1423692a1: movzx ecx, r15b
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1423692a5: and r8d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x1423692a8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t605;
    *(uint8_t*)0x7fff001fedb6 = t606;
    *(uint8_t*)0x7fff001fedb5 = t607;
    *(uint8_t*)0x7fff001fedb4 = t608;
    *(uint8_t*)0x7fff001fedb3 = t609;
    *(uint8_t*)0x7fff001fedb2 = t610;
    *(uint8_t*)0x7fff001fedb1 = t611;
    *(uint64_t*)0x7fff001fedb0 = v9324;

    // 0x1423692fc: cmp r13, rax
    *(bytes<0>*)<sym> = t612;

    // 0x142369303: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t613;
    *(uint8_t*)0x7fff001fee2d = t613;

    // 0x142369314: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t614;
    *(uint8_t*)0x7fff001fedbe = t615;
    *(uint8_t*)0x7fff001fedbd = t616;
    *(uint8_t*)0x7fff001fedbc = t617;
    *(uint8_t*)0x7fff001fedbb = t618;
    *(uint8_t*)0x7fff001fedba = t619;
    *(uint8_t*)0x7fff001fedb9 = t620;
    *(uint64_t*)0x7fff001fedb8 = v9277;

    // 0x14236933a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t621;
    *(uint8_t*)0x7fff001fed4e = t622;
    *(uint8_t*)0x7fff001fed4d = t623;
    *(uint8_t*)0x7fff001fed4c = t624;
    *(uint8_t*)0x7fff001fed4b = t625;
    *(uint8_t*)0x7fff001fed4a = t626;
    *(uint8_t*)0x7fff001fed49 = t627;
    *(uint64_t*)0x7fff001fed48 = v9349;

    // 0x14236934b: cmp r13, rax
    *(bytes<0>*)<sym> = t628;

    // 0x142369352: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2e = t629;

    // 0x14236938c: cmp r13, rax
    *(bytes<0>*)<sym> = t630;

    // 0x142369392: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t631;
    *(uint8_t*)0x7fff001fee2f = t631;

    // 0x1423693a6: movzx eax, sil
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x1423693aa: and eax, r10d
    *(bytes<0>*)<sym> = t634;

    // 0x1423693ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t635;
    *(uint8_t*)0x7fff001fedae = t636;
    *(uint8_t*)0x7fff001fedad = t637;
    *(uint8_t*)0x7fff001fedac = t638;
    *(uint8_t*)0x7fff001fedab = t639;
    *(uint8_t*)0x7fff001fedaa = t640;
    *(uint8_t*)0x7fff001feda9 = t641;
    *(uint64_t*)0x7fff001feda8 = v9648;

    // 0x1423693b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9666;

    // 0x1423693c2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t642;
    *(uint8_t*)0x7fff001fedee = t643;
    *(uint8_t*)0x7fff001feded = t644;
    *(uint8_t*)0x7fff001fedec = t645;
    *(uint8_t*)0x7fff001fedeb = t646;
    *(uint8_t*)0x7fff001fedea = t647;
    *(uint8_t*)0x7fff001fede9 = t648;
    *(uint64_t*)0x7fff001fede8 = v9679;

    // 0x1423693ca: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9697;

    // 0x142369443: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9810;

    // 0x14236946b: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v9762;

    // 0x142369545: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10101;

    // 0x1423695aa: cmp r10, r14
    *(bytes<0>*)<sym> = v10229;

    // 0x1423695ad: adc ebx, edx
    *(bytes<0>*)<sym> = t649;

    // 0x1423695b2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423695be: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t650;
    *(uint8_t*)0x7fff001fed36 = t651;
    *(uint8_t*)0x7fff001fed35 = t652;
    *(uint8_t*)0x7fff001fed34 = t653;
    *(uint8_t*)0x7fff001fed33 = t654;
    *(uint8_t*)0x7fff001fed32 = t655;
    *(uint8_t*)0x7fff001fed31 = t656;
    *(uint64_t*)0x7fff001fed30 = v10290;

    // 0x142369619: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t657;
    *(uint8_t*)0x7fff001fedfe = t658;
    *(uint8_t*)0x7fff001fedfd = t659;
    *(uint8_t*)0x7fff001fedfc = t660;
    *(uint8_t*)0x7fff001fedfb = t661;
    *(uint8_t*)0x7fff001fedfa = t662;
    *(uint8_t*)0x7fff001fedf9 = t663;
    *(uint64_t*)0x7fff001fedf8 = v10387;

    // 0x1423696d6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t664;
    *(uint8_t*)0x7fff001fed66 = t665;
    *(uint8_t*)0x7fff001fed65 = t666;
    *(uint8_t*)0x7fff001fed64 = t667;
    *(uint8_t*)0x7fff001fed63 = t668;
    *(uint8_t*)0x7fff001fed62 = t669;
    *(uint8_t*)0x7fff001fed61 = t670;
    *(uint64_t*)0x7fff001fed60 = v10402;

    // 0x142369722: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0x12;
    *(uint8_t*)0x7fff001fedf4 = 0xe;
    *(uint8_t*)0x7fff001fedf3 = 0x8c;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xb9;
    *(uint64_t*)0x7fff001fedf0 = v10696;

    // 0x142369730: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t671;
    *(uint8_t*)0x7fff001fed7e = t672;
    *(uint8_t*)0x7fff001fed7d = t673;
    *(uint8_t*)0x7fff001fed7c = t674;
    *(uint8_t*)0x7fff001fed7b = t675;
    *(uint8_t*)0x7fff001fed7a = t676;
    *(uint8_t*)0x7fff001fed79 = t677;
    *(uint64_t*)0x7fff001fed78 = v10711;

    // 0x14236973c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v10724;

    // 0x14236974b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t678;
    *(uint8_t*)0x7fff001fed76 = t679;
    *(uint8_t*)0x7fff001fed75 = t680;
    *(uint8_t*)0x7fff001fed74 = t681;
    *(uint8_t*)0x7fff001fed73 = t682;
    *(uint8_t*)0x7fff001fed72 = t683;
    *(uint8_t*)0x7fff001fed71 = t684;
    *(uint64_t*)0x7fff001fed70 = v10737;

    // 0x14236975a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t685;
    *(uint8_t*)0x7fff001fed6e = t686;
    *(uint8_t*)0x7fff001fed6d = t687;
    *(uint8_t*)0x7fff001fed6c = t688;
    *(uint8_t*)0x7fff001fed6b = t689;
    *(uint8_t*)0x7fff001fed6a = t690;
    *(uint8_t*)0x7fff001fed69 = t691;
    *(uint64_t*)0x7fff001fed68 = v10750;

    // 0x142369769: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t692;
    *(uint8_t*)0x7fff001fed86 = t693;
    *(uint8_t*)0x7fff001fed85 = t694;
    *(uint8_t*)0x7fff001fed84 = t695;
    *(uint8_t*)0x7fff001fed83 = t696;
    *(uint8_t*)0x7fff001fed82 = t697;
    *(uint8_t*)0x7fff001fed81 = t698;
    *(uint64_t*)0x7fff001fed80 = v10763;

    // 0x142369778: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10776;

    // 0x142369787: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10789;

    // 0x142369796: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10802;

    // 0x1423697a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10815;

    // 0x1423697be: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t699;
    *(uint8_t*)0x7fff001fed5e = t700;
    *(uint8_t*)0x7fff001fed5d = t701;
    *(uint8_t*)0x7fff001fed5c = t702;
    *(uint8_t*)0x7fff001fed5b = t703;
    *(uint8_t*)0x7fff001fed5a = t704;
    *(uint8_t*)0x7fff001fed59 = t705;
    *(uint64_t*)0x7fff001fed58 = v10832;

    // 0x1423697e5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t706;
    *(uint8_t*)0x7fff001fed3e = t707;
    *(uint8_t*)0x7fff001fed3d = t708;
    *(uint8_t*)0x7fff001fed3c = t709;
    *(uint8_t*)0x7fff001fed3b = t710;
    *(uint8_t*)0x7fff001fed3a = t711;
    *(uint8_t*)0x7fff001fed39 = t712;
    *(uint64_t*)0x7fff001fed38 = v10853;

    // 0x14236981b: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = t713;
    *(uint8_t*)0x7fff001ff00e = t714;
    *(uint8_t*)0x7fff001ff00d = t715;
    *(uint8_t*)0x7fff001ff00c = t716;
    *(uint8_t*)0x7fff001ff00b = t717;
    *(uint8_t*)0x7fff001ff00a = t718;
    *(uint8_t*)0x7fff001ff009 = t719;
    *(uint64_t*)0x7fff001ff008 = v10450;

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
    *(uint64_t*)0x7fff001fee18 = v10978;

    // 0x142369885: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11021;

    // 0x1423698ba: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x4;
    *(uint8_t*)0x7fff001fedd6 = 0x4f;
    *(uint8_t*)0x7fff001fedd5 = 0xae;
    *(uint8_t*)0x7fff001fedd4 = 0x1d;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v11092;

    // 0x142369912: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t722;
    *(uint8_t*)0x7fff001fedde = t723;
    *(uint8_t*)0x7fff001feddd = t724;
    *(uint8_t*)0x7fff001feddc = t725;
    *(uint8_t*)0x7fff001feddb = t726;
    *(uint8_t*)0x7fff001fedda = t727;
    *(uint8_t*)0x7fff001fedd9 = t728;
    *(uint64_t*)0x7fff001fedd8 = v11201;

    // 0x1423699d1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t729;
    *(uint8_t*)0x7fff001fee06 = t730;
    *(uint8_t*)0x7fff001fee05 = t731;
    *(uint8_t*)0x7fff001fee04 = t732;
    *(uint8_t*)0x7fff001fee03 = t733;
    *(uint8_t*)0x7fff001fee02 = t734;
    *(uint8_t*)0x7fff001fee01 = t735;
    *(uint64_t*)0x7fff001fee00 = v11423;

    // 0x1423699f9: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t736;
    *(uint8_t*)0x7fff001fee0e = t737;
    *(uint8_t*)0x7fff001fee0d = t738;
    *(uint8_t*)0x7fff001fee0c = t739;
    *(uint8_t*)0x7fff001fee0b = t740;
    *(uint8_t*)0x7fff001fee0a = t741;
    *(uint8_t*)0x7fff001fee09 = t742;
    *(uint64_t*)0x7fff001fee08 = v10952;

    // 0x142369a53: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t743;
    *(uint8_t*)0x7fff001fede6 = t744;
    *(uint8_t*)0x7fff001fede5 = t745;
    *(uint8_t*)0x7fff001fede4 = t746;
    *(uint8_t*)0x7fff001fede3 = t747;
    *(uint8_t*)0x7fff001fede2 = t748;
    *(uint8_t*)0x7fff001fede1 = t749;
    *(uint64_t*)0x7fff001fede0 = v11576;

    // 0x142369a9e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t750;
    *(uint8_t*)0x7fff001fee46 = t751;
    *(uint8_t*)0x7fff001fee45 = t752;
    *(uint8_t*)0x7fff001fee44 = t753;
    *(uint8_t*)0x7fff001fee43 = t754;
    *(uint8_t*)0x7fff001fee42 = t755;
    *(uint8_t*)0x7fff001fee41 = t756;
    *(uint64_t*)0x7fff001fee40 = v11712;

    // 0x142369aa2: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t757;
    *(uint8_t*)0x7fff001fee4e = t758;
    *(uint8_t*)0x7fff001fee4d = t759;
    *(uint8_t*)0x7fff001fee4c = t760;
    *(uint8_t*)0x7fff001fee4b = t761;
    *(uint8_t*)0x7fff001fee4a = t762;
    *(uint8_t*)0x7fff001fee49 = t763;
    *(uint64_t*)0x7fff001fee48 = v11704;

    // 0x142369b30: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t764;
    *(uint8_t*)0x7fff001fee76 = t765;
    *(uint8_t*)0x7fff001fee75 = t766;
    *(uint8_t*)0x7fff001fee74 = t767;
    *(uint8_t*)0x7fff001fee73 = t768;
    *(uint8_t*)0x7fff001fee72 = t769;
    *(uint8_t*)0x7fff001fee71 = t770;
    *(uint64_t*)0x7fff001fee70 = v11894;

    // 0x142369b82: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t771;
    *(uint8_t*)0x7fff001fee96 = t772;
    *(uint8_t*)0x7fff001fee95 = t773;
    *(uint8_t*)0x7fff001fee94 = t774;
    *(uint8_t*)0x7fff001fee93 = t775;
    *(uint8_t*)0x7fff001fee92 = t776;
    *(uint8_t*)0x7fff001fee91 = t777;
    *(uint64_t*)0x7fff001fee90 = v11972;

    // 0x142369bbc: mov eax, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x142369bbe: or eax, r11d
    *(bytes<0>*)<sym> = t779;

    // 0x142369bc1: cmp r8, r10
    *(bytes<0>*)<sym> = t780;

    // 0x142369bc4: adc ebx, r11d
    *(bytes<0>*)<sym> = t781;

    // 0x142369bca: cmp r8, rdx
    *(bytes<0>*)<sym> = t782;

    // 0x142369bcd: sbb ebx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x142369bf0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t784;
    *(uint8_t*)0x7fff001feece = t785;
    *(uint8_t*)0x7fff001feecd = t786;
    *(uint8_t*)0x7fff001feecc = t787;
    *(uint8_t*)0x7fff001feecb = t788;
    *(uint8_t*)0x7fff001feeca = t789;
    *(uint8_t*)0x7fff001feec9 = t790;
    *(uint64_t*)0x7fff001feec8 = v12146;

    // 0x142369c09: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t791;
    *(uint8_t*)0x7fff001fef2e = t792;
    *(uint8_t*)0x7fff001fef2d = t793;
    *(uint8_t*)0x7fff001fef2c = t794;
    *(uint8_t*)0x7fff001fef2b = t795;
    *(uint8_t*)0x7fff001fef2a = t796;
    *(uint8_t*)0x7fff001fef29 = t797;
    *(uint64_t*)0x7fff001fef28 = v12179;

    // 0x142369c6e: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t798;
    *(uint8_t*)0x7fff001fef36 = t799;
    *(uint8_t*)0x7fff001fef35 = t800;
    *(uint8_t*)0x7fff001fef34 = t801;
    *(uint8_t*)0x7fff001fef33 = t802;
    *(uint8_t*)0x7fff001fef32 = t803;
    *(uint8_t*)0x7fff001fef31 = t804;
    *(uint64_t*)0x7fff001fef30 = v12325;

    // 0x142369c7d: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v12344;

    // 0x142369ce3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t805;
    *(uint8_t*)0x7fff001fef96 = t806;
    *(uint8_t*)0x7fff001fef95 = t807;
    *(uint8_t*)0x7fff001fef94 = t808;
    *(uint8_t*)0x7fff001fef93 = t809;
    *(uint8_t*)0x7fff001fef92 = t810;
    *(uint8_t*)0x7fff001fef91 = t811;
    *(uint64_t*)0x7fff001fef90 = v12478;

    // 0x142369cf4: movzx ecx, al
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x142369cfb: or ecx, r9d
    *(bytes<0>*)<sym> = t814;

    // 0x142369cfe: and ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t815;

    // 0x142369d48: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v12590;

    // 0x142369d50: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12582;

    // 0x142369e12: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v12780;

    // 0x142369e1a: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12843;

    // 0x142369e22: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12835;

    // 0x142369e88: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t823;
    *(uint8_t*)0x7fff001fefde = t824;
    *(uint8_t*)0x7fff001fefdd = t825;
    *(uint8_t*)0x7fff001fefdc = t826;
    *(uint8_t*)0x7fff001fefdb = t827;
    *(uint8_t*)0x7fff001fefda = t828;
    *(uint8_t*)0x7fff001fefd9 = t829;
    *(uint64_t*)0x7fff001fefd8 = v12971;

    // 0x142369ec0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t830;
    *(uint8_t*)0x7fff001fefe6 = t831;
    *(uint8_t*)0x7fff001fefe5 = t832;
    *(uint8_t*)0x7fff001fefe4 = t833;
    *(uint8_t*)0x7fff001fefe3 = t834;
    *(uint8_t*)0x7fff001fefe2 = t835;
    *(uint8_t*)0x7fff001fefe1 = t836;
    *(uint64_t*)0x7fff001fefe0 = v13026;

    // 0x140427825: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x14042782a;

    // 0x140427832: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x140427836;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t837;
    *(uint8_t*)0x7fff001feff6 = t838;
    *(uint8_t*)0x7fff001feff5 = t839;
    *(uint8_t*)0x7fff001feff4 = t840;
    *(uint8_t*)0x7fff001feff3 = t841;
    *(uint8_t*)0x7fff001feff2 = t842;
    *(uint8_t*)0x7fff001feff1 = t843;
    *(uint64_t*)0x7fff001feff0 = v13297;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t844;
    *(uint8_t*)0x7fff001fefee = t845;
    *(uint8_t*)0x7fff001fefed = t846;
    *(uint8_t*)0x7fff001fefec = t847;
    *(uint8_t*)0x7fff001fefeb = t848;
    *(uint8_t*)0x7fff001fefea = t849;
    *(uint8_t*)0x7fff001fefe9 = t850;
    *(uint64_t*)0x7fff001fefe8 = v13273;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe6 = t852;
    *(uint8_t*)0x7fff001fefe5 = t853;
    *(uint8_t*)0x7fff001fefe4 = t854;
    *(uint8_t*)0x7fff001fefe3 = t855;
    *(uint8_t*)0x7fff001fefe2 = t856;
    *(uint8_t*)0x7fff001fefe1 = t857;
    *(uint64_t*)0x7fff001fefe0 = v13281;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t858;
    *(uint8_t*)0x7fff001fefde = t859;
    *(uint8_t*)0x7fff001fefdd = t860;
    *(uint8_t*)0x7fff001fefdc = t861;
    *(uint8_t*)0x7fff001fefdb = t862;
    *(uint8_t*)0x7fff001fefda = t863;
    *(uint8_t*)0x7fff001fefd9 = t864;
    *(uint64_t*)0x7fff001fefd8 = v13313;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t865;
    *(uint8_t*)0x7fff001fefd6 = t866;
    *(uint8_t*)0x7fff001fefd5 = t867;
    *(uint8_t*)0x7fff001fefd4 = t868;
    *(uint8_t*)0x7fff001fefd3 = t869;
    *(uint8_t*)0x7fff001fefd2 = t870;
    *(uint8_t*)0x7fff001fefd1 = t871;
    *(uint64_t*)0x7fff001fefd0 = v13311;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v13317;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x9758bcdf0c06009e = 0x0;
    *(uint8_t*)0x9758bcdf0c06009d = 0x0;
    *(uint8_t*)0x9758bcdf0c06009c = 0x0;
    *(uint8_t*)0x9758bcdf0c06009b = 0x0;
    *(uint8_t*)0x9758bcdf0c06009a = 0x0;
    *(uint8_t*)0x9758bcdf0c060099 = 0x0;
    *(uint8_t*)0x9758bcdf0c060098 = 0x0;
    *(uint64_t*)0x9758bcdf0c060097 = v13519;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0x812a14666aac55ee = t872;
    *(uint8_t*)0x812a14666aac55ed = t873;
    *(uint8_t*)0x812a14666aac55ec = t874;
    *(uint8_t*)0x812a14666aac55eb = t875;
    *(uint8_t*)0x812a14666aac55ea = t876;
    *(uint8_t*)0x812a14666aac55e9 = t877;
    *(uint8_t*)0x812a14666aac55e8 = t878;
    *(uint64_t*)0x812a14666aac55e7 = t879;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t880;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t881;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t882;
    *(uint8_t*)0x7fff001fefa6 = t883;
    *(uint8_t*)0x7fff001fefa5 = t884;
    *(uint8_t*)0x7fff001fefa4 = t885;
    *(uint8_t*)0x7fff001fefa3 = t886;
    *(uint8_t*)0x7fff001fefa2 = t887;
    *(uint8_t*)0x7fff001fefa1 = t888;
    *(uint64_t*)0x7fff001fefa0 = v13608;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v13660;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t889;
    *(uint8_t*)0x7fff001fef8e = t890;
    *(uint8_t*)0x7fff001fef8d = t891;
    *(uint8_t*)0x7fff001fef8c = t892;
    *(uint8_t*)0x7fff001fef8b = t893;
    *(uint8_t*)0x7fff001fef8a = t894;
    *(uint8_t*)0x7fff001fef89 = t895;
    *(uint64_t*)0x7fff001fef88 = v13627;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13662;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t896;
    *(uint8_t*)0x7fff001fef7e = t897;
    *(uint8_t*)0x7fff001fef7d = t898;
    *(uint8_t*)0x7fff001fef7c = t899;
    *(uint8_t*)0x7fff001fef7b = t900;
    *(uint8_t*)0x7fff001fef7a = t901;
    *(uint8_t*)0x7fff001fef79 = t902;
    *(uint64_t*)0x7fff001fef78 = v13635;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t903;
    *(uint8_t*)0x7fff001fef76 = t904;
    *(uint8_t*)0x7fff001fef75 = t905;
    *(uint8_t*)0x7fff001fef74 = t906;
    *(uint8_t*)0x7fff001fef73 = t907;
    *(uint8_t*)0x7fff001fef72 = t908;
    *(uint8_t*)0x7fff001fef71 = t909;
    *(uint64_t*)0x7fff001fef70 = v13656;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13610;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
