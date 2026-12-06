# Devirtualized pseudocode — chain bdll_180397ce3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180397ce3` |
| seed | `0xbc70cbd8cd675089` |
| insns_emulated | `2266` |
| expected_insns | `2205` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040c33a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1986 |
| raw mem_writes | 2474 |
| stmts after lifting | 4459 |
| constant-only writes before fold | 2560 |
| constant-only writes after fold  | 2560 |
| byte-stores coalesced | 252 |
| stmts killed by DCE | 1620 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff160
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2792 ^ v3022)
    t2 = (v3026 * v3022)
    t3 = (v3037 >> 0x3c)
    t4 = (v3046 >> 0x20)
    t5 = (v3048 >> (zext<64>(extract<7:0>(v3039)) & 0x3f))
    t6 = (v3064 ^ v3062)
    t7 = (v3066 * v3062)
    t8 = (v3077 >> 0x3c)
    t9 = (v3086 >> 0x20)
   t10 = (v3088 >> (zext<64>(extract<7:0>(v3079)) & 0x3f))
   t11 = (v3055 ^ v3033)
   t12 = (v3102 * v3022)
   t13 = (v3095 ^ v3073)
   t14 = (v3113 * v3062)
   t15 = (v3120 ^ v3109)
   t16 = (v3131 ^ v3124)
   t17 = (v3153 ^ v3140)
   t18 = (v3155 * v3140)
   t19 = (v3166 >> 0x3c)
   t20 = (v3175 >> 0x20)
   t21 = (v3177 >> (zext<64>(extract<7:0>(v3168)) & 0x3f))
   t22 = (v3184 ^ v3162)
   t23 = (v3191 * v3140)
   t24 = (v3198 ^ v3109)
   t25 = (v3220 ^ v3202)
   t26 = (v3231 ^ v3229)
   t27 = (v3233 * v3229)
   t28 = (v3244 >> 0x3c)
   t29 = (v3253 >> 0x20)
   t30 = (v3255 >> (zext<64>(extract<7:0>(v3246)) & 0x3f))
   t31 = (v3222 | v3133)
   t32 = (v3262 ^ v3240)
   t33 = (v3276 * v3229)
   t34 = (v3283 ^ v3109)
   t35 = (v3294 ^ v3287)
   t36 = (v3296 | v3269)
   t37 = concat(0x0, ((v3308 == 1) ? 0x1 : 0x0))
   t38 = (v3357 ^ v3355)
   t39 = (v3359 * v3355)
   t40 = (v3370 >> 0x3c)
   t41 = (v3379 >> 0x20)
   t42 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
   t43 = (v3397 ^ v3395)
   t44 = (v3399 * v3395)
   t45 = (v3410 >> 0x3c)
   t46 = (v3419 >> 0x20)
   t47 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t48 = (v3388 ^ v3366)
   t49 = (v3435 * v3355)
   t50 = (v3428 ^ v3406)
   t51 = (v3446 * v3395)
   t52 = (v3442 ^ v3453)
   t53 = (v3464 ^ v3457)
   t54 = (v3475 ^ v3473)
   t55 = (v3490 * v3473)
   t56 = (v3501 >> 0x3c)
   t57 = (v3510 >> 0x20)
   t58 = (v3512 >> (zext<64>(extract<7:0>(v3503)) & 0x3f))
   t59 = (v3519 ^ v3497)
   t60 = (v3526 * v3473)
   t61 = (v3533 ^ v3453)
   t62 = (v3557 ^ v3550)
   t63 = (v3559 | v3466)
   t64 = concat(0x64d77724b896d6, ((v3587 == 1) ? 0x1 : 0x0))
   t65 = (v3593 ^ v3591)
   t66 = (v3595 * v3591)
   t67 = (v3606 >> 0x3c)
   t68 = (v3615 >> 0x20)
   t69 = (v3617 >> (zext<64>(extract<7:0>(v3608)) & 0x3f))
   t70 = (v3624 ^ v3602)
   t71 = (v3631 * v3591)
   t72 = (v3638 ^ v3537)
   t73 = concat(0x0, ((v3664 == 1) ? 0x1 : 0x0))
   t74 = (v5819 ^ v5972)
   t75 = (v5974 * v5972)
   t76 = (v5985 >> 0x3c)
   t77 = (v5994 >> 0x20)
   t78 = (v5996 >> (zext<64>(extract<7:0>(v5987)) & 0x3f))
   t79 = (v6003 ^ v5981)
   t80 = (v6020 * v5972)
   t81 = (v6027 ^ v3109)
   t82 = (v6084 ^ v6082)
   t83 = (v6086 * v6082)
   t84 = (v6097 >> 0x3c)
   t85 = (v6106 >> 0x20)
   t86 = (v6108 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
   t87 = (v6122 + v6074)
   t88 = (v6115 ^ v6093)
   t89 = (v6156 * v6082)
   t90 = (v6163 ^ v3453)
   t91 = (v6225 + v6217)
   t92 = (v6438 - v6426)
   t93 = (v6378 - v6426)
   t94 = (v6509 * v6511)
   t95 = (v6530 * v6528)
   t96 = (v6532 + v6513)
   t97 = (v6524 * v6507)
   t98 = (v6566 * v6511)
   t99 = (v6568 + v6544)
  t100 = (v6558 + v6572)
  t101 = (v6603 + v6572)
  t102 = (v6627 + v6619)
  t103 = (v6511 * v6528)
  t104 = (v6658 + v6654)
  t105 = (v6572 + v6646)
  t106 = (v6702 + v6726)
  t107 = zext<?>(v7280)
  t108 = -(v7281)
  t109 = -(v7297)
  t110 = (v7321 - v7297)
  t111 = (v7479 + v6167)
  t112 = (v7577 + v7569)
  t113 = zext<?>(v7961)
  t114 = zext<?>(v8292)
  t115 = zext<?>(v8353)
  t116 = zext<?>(v8414)
  t117 = zext<?>(v8445)
  t118 = zext<?>(v8566)
  t119 = concat(v7973, v7974, v7975, v7976, v7977, v7978, v7979, v7980)
  t120 = (v9371 ^ v9369)
  t121 = (v9373 * v9369)
  t122 = (v9384 >> 0x3c)
  t123 = (v9393 >> 0x20)
  t124 = (v9395 >> (zext<64>(extract<7:0>(v9386)) & 0x3f))
  t125 = (v9411 ^ v9409)
  t126 = (v9413 * v9409)
  t127 = (v9424 >> 0x3c)
  t128 = (v9433 >> 0x20)
  t129 = (v9435 >> (zext<64>(extract<7:0>(v9426)) & 0x3f))
  t130 = (v9402 ^ v9380)
  t131 = (v9449 * v9369)
  t132 = (v9442 ^ v9420)
  t133 = (v9460 * v9409)
  t134 = (v9491 * v9367)
  t135 = (v9508 + v9493)
  t136 = (v9456 ^ v9467)
  t137 = concat(0x0, ((v9609 == 1) ? 0x1 : 0x0))
  t138 = (v9626 ^ v9624)
  t139 = (v9628 * v9624)
  t140 = (v9639 >> 0x3c)
  t141 = (v9648 >> 0x20)
  t142 = (v9650 >> (zext<64>(extract<7:0>(v9641)) & 0x3f))
  t143 = (v9657 ^ v9635)
  t144 = (v9664 * v9624)
  t145 = (v9671 ^ v9467)
  t146 = concat(0x0, ((v9708 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v9712)
  t148 = (v9728 ^ v9726)
  t149 = (v9730 * v9726)
  t150 = (v9741 >> 0x3c)
  t151 = (v9750 >> 0x20)
  t152 = (v9752 >> (zext<64>(extract<7:0>(v9743)) & 0x3f))
  t153 = (v9759 ^ v9737)
  t154 = (v9766 * v9726)
  t155 = zext<?>(v9779)
  t156 = (v9773 ^ v9467)
  t157 = concat(0x0, ((v9802 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v9942)
  t159 = (v9950 * v9943)
  t160 = (v9960 - v9952)
  t161 = (v9976 + v9952)
  t162 = (v9984 + v9994)
  t163 = (v10052 >> 0x26)
  t164 = zext<?>(v10061)
  t165 = (v10072 & v10070)
  t166 = (v9925 + v9367)
  t167 = (v10081 & v10070)
  t168 = concat(0x0, (((~(v10099) & ~(v10103)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v10107)
  t170 = (v10108 << 0x26)
  t171 = (v10110 | v10083)
  t172 = (v10124 - v10117)
  t173 = (v10126 * v9956)
  t174 = (v10140 - v10117)
  t175 = (v10117 + v10136)
  t176 = (v10142 - v10136)
  t177 = (v10209 * v10134)
  t178 = (v10230 - v10211)
  t179 = (v10248 + v10211)
  t180 = (v10256 + v10264)
  t181 = (v10325 * v10215)
  t182 = (v10331 - v10327)
  t183 = (v10347 + v10327)
  t184 = (v10357 + v10365)
  t185 = (v10381 + v10383)
  t186 = (v10385 + 0x8)
  t187 = (v10387 & v10395)
  t188 = zext<?>(v10414)
  t189 = (v10415 << 0x26)
  t190 = (v10438 | v10397)
  t191 = (v10473 * v10489)
  t192 = (v10481 - v10491)
  t193 = (v10503 + v10491)
  t194 = (v10511 + v10521)
  t195 = (v10533 - v10452)
  t196 = (v10548 * v10489)
  t197 = (v10573 - v10535)
  t198 = (v10575 - v10556)
  t199 = (v10595 + 0x18)
  t200 = (v10597 & v10605)
  t201 = zext<?>(v10622)
  t202 = (v10623 << 0x26)
  t203 = (v10686 | v10607)
  t204 = (v10828 - v10700)
  t205 = (v10841 * v10134)
  t206 = (v10864 - v10700)
  t207 = (v10866 - v10849)
  t208 = (v11561 + v11563)
  t209 = (v11633 + v11631)
  t210 = (v11763 ^ v11761)
  t211 = (v11765 * v11761)
  t212 = (v11776 >> 0x3c)
  t213 = (v11785 >> 0x20)
  t214 = (v11787 >> (zext<64>(extract<7:0>(v11778)) & 0x3f))
  t215 = (v11794 ^ v11772)
  t216 = (v11811 * v11761)
  t217 = (v11818 ^ v9467)
  t218 = (v11841 - v11833)
  t219 = (v11854 + v11862)
  t220 = (v11864 * v11872)
  t221 = (v11878 + v11822)
  t222 = (v11833 + v11874)
  t223 = (v11890 - v11888)
  t224 = (v11900 + v11892)
  t225 = zext<?>(v11912)
  t226 = zext<?>(v11922)
  t227 = zext<?>(v11936)
  t228 = (v11932 + v11226)
  t229 = zext<?>(v11965)
  t230 = (v11902 * v11966)
  t231 = (v11888 + v11984)
  t232 = (v12007 - v11999)
  t233 = (v12059 + v12009)
  t234 = zext<?>(v12290)
  t235 = zext<?>(v12298)
  t236 = (v12061 * v12299)
  t237 = (v11999 + v12317)
  t238 = (v12342 - v12334)
  t239 = (v12450 - v11874)
  t240 = (v12458 - v11984)
  t241 = (v12466 - v12317)
  t242 = (v12474 - v12365)
  t243 = (v12490 + v12482)
  t244 = (v12334 + v9806)
  t245 = (v12500 + v12365)
  t246 = (v12516 + v12508)
  t247 = (v12614 * v12616)
  t248 = (v12616 - v12648)
  t249 = -(v12694)
  t250 = (v12710 * v12718)
  t251 = (v12632 - v12726)
  t252 = (v12702 - v12720)
  t253 = (v12734 - v12720)
  t254 = (v12678 + v12724)
  t255 = (v12766 - v12724)
  t256 = (v12742 * v12776)
  t257 = (v12758 + v12778)
  t258 = (v12750 - v12778)
  t259 = (v12768 - v12778)
  t260 = (v12790 * v12806)
  t261 = (v12782 + v12808)
  t262 = (v12798 - v12808)
  t263 = (v12837 + v12812)
  t264 = (v12884 + v9493)
  t265 = (v12900 * v12902)
  t266 = (v12904 + v12912)
  t267 = (v12933 - v12912)
  t268 = (v12892 - v12912)
  t269 = (v12912 + v12943)
  t270 = -(v12955)
  t271 = (v12963 * v12718)
  t272 = (v12947 - v12943)
  t273 = (v12943 + v12971)
  t274 = (v12975 - v12971)
  t275 = (v12916 + v12983)
  t276 = (v13007 - v12983)
  t277 = (v12991 * v12776)
  t278 = (v12999 + v13017)
  t279 = (v13009 - v13017)
  t280 = (v13037 | v12841)
  t281 = (v13029 * v13039)
  t282 = (v13046 + v13021)
  t283 = (v13069 - v13071)
  t284 = (v13081 + v13071)
  t285 = (v13091 - v13095)
  t286 = (v13105 + v13097)
  t287 = (v13119 ^ v13115)
  t288 = (v13121 * v13115)
  t289 = (v13132 >> 0x3c)
  t290 = (v13141 >> 0x20)
  t291 = (v13143 >> (zext<64>(extract<7:0>(v13134)) & 0x3f))
  t292 = (v13117 ^ v13157)
  t293 = (v13159 * v13157)
  t294 = (v13170 >> 0x3c)
  t295 = (v13179 >> 0x20)
  t296 = (v13181 >> (zext<64>(extract<7:0>(v13172)) & 0x3f))
  t297 = (v13150 ^ v13128)
  t298 = (v13195 * v13115)
  t299 = (v13188 ^ v13166)
  t300 = (v13206 * v13157)
  t301 = (v13213 ^ v13202)
  t302 = (v13224 ^ v13217)
  t303 = (v13233 + v13226)
  t304 = (v13243 & v13245)
  t305 = (v13235 + v13087)
  t306 = (v13254 & v13245)
  t307 = (v13095 + v13263)
  t308 = (v13235 >> 0x26)
  t309 = zext<?>(v13297)
  t310 = (v13298 << 0x26)
  t311 = (v13306 | v13256)
  t312 = (v13263 + v13081)
  t313 = -(v13320)
  t314 = (v13336 - v13071)
  t315 = (v13338 + v13313)
  t316 = (v13313 * v13348)
  t317 = (v13350 + v13338)
  t318 = (v13392 * v13394)
  t319 = (v13073 + v13376)
  t320 = (v13400 - v13396)
  t321 = (v13408 * v11966)
  t322 = (v13384 - v13396)
  t323 = (v13396 + v13416)
  t324 = (v13420 - v13416)
  t325 = (v13368 + v13428)
  t326 = (v13376 - v13428)
  t327 = (v13436 * v13460)
  t328 = (v13444 + v13462)
  t329 = (v13452 - v13462)
  t330 = (v13484 + v13466)
  t331 = -(v13496)
  t332 = (v13538 + v13496)
  t333 = concat(extract<63:8>(v13606), ((v9802 == 0) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v13606), (((v9802 == 0) ? 0x1 : 0x0) | ((v9708 == 0) ? 0x1 : 0x0)))
  t335 = concat(extract<63:8>(v13606), ((((v9802 == 0) ? 0x1 : 0x0) | ((v9708 == 0) ? 0x1 : 0x0)) | ((v9609 == 0) ? 0x1 : 0x0)))
  t336 = zext<?>(v13668)
  t337 = concat(extract<63:8>(v13669), ((((v9802 == 0) ? 0x1 : 0x0) | ((v9708 == 0) ? 0x1 : 0x0)) | ((v9609 == 0) ? 0x1 : 0x0)))
  t338 = zext<?>(v13703)
  t339 = zext<?>(v13712)
  t340 = zext<?>(v13715)
  t341 = (v13039 | v13716)
  t342 = (v13716 | v13460)
  t343 = (v13730 * v13554)
  t344 = (v13743 - v13737)
  t345 = (v13767 + v13759)
  t346 = -(v13792)
  t347 = (v13794 * v13723)
  t348 = (v13802 + v13792)
  t349 = zext<?>(v13882)
  t350 = concat(extract<63:8>(v13883), (((v9802 == 1) ? 0x1 : 0x0) & v9719))
  t351 = zext<?>(v13893)
  t352 = zext<?>(v13896)
  t353 = zext<?>(v13917)
  t354 = zext<?>(v13925)
  t355 = (v13942 | v13897)
  t356 = zext<?>(v13956)
  t357 = zext<?>(v13964)
  t358 = zext<?>(v13972)
  t359 = (v13949 | v13926)
  t360 = (v13980 | v13973)
  t361 = (v13994 * v13862)
  t362 = extract<127:64>((zext<?>(v13994) * 0x10dc09ee19b6d582))
  t363 = (v14003 * v13996)
  t364 = (v13999 + v14005)
  t365 = (v13998 + v13858)
  t366 = (v14009 + zext<?>(v14019))
  t367 = (v14093 - v14065)
  t368 = (v14103 + v14111)
  t369 = (v14113 * v14129)
  t370 = (v14135 - v14121)
  t371 = (v14137 - v14131)
  t372 = (v14157 + v14155)
  t373 = (v14167 + v14153)
  t374 = (v14183 + v14175)
  t375 = (v14159 * v13460)
  t376 = (v14185 + v14193)
  t377 = (v14260 * v14129)
  t378 = (v14252 - v14262)
  t379 = (v14274 + v14266)
  t380 = (v14276 * v11966)
  t381 = (v14266 - v14284)
  t382 = (v14222 + v14288)
  t383 = (v14298 * v13460)
  t384 = (v14288 - v14306)
  t385 = (v14318 + v14310)
  t386 = (v14340 + v14262)
  t387 = (v14348 + v14296)
  t388 = (v14356 + v14306)
  t389 = (v14364 + v14328)
  t390 = (v14380 + v14372)
  t391 = (v14382 + v12543)
  t392 = zext<?>(v14482)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2247)
  t450 = extract<55:48>(v2247)
  t451 = extract<47:40>(v2247)
  t452 = extract<39:32>(v2247)
  t453 = extract<31:24>(v2247)
  t454 = extract<23:16>(v2247)
  t455 = extract<15:8>(v2247)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<63:56>(v3024)
  t478 = extract<55:48>(v3024)
  t479 = extract<47:40>(v3024)
  t480 = extract<39:32>(v3024)
  t481 = extract<31:24>(v3024)
  t482 = extract<23:16>(v3024)
  t483 = extract<15:8>(v3024)
  t484 = extract<63:56>(v3109)
  t485 = extract<55:48>(v3109)
  t486 = extract<47:40>(v3109)
  t487 = extract<39:32>(v3109)
  t488 = extract<31:24>(v3109)
  t489 = extract<23:16>(v3109)
  t490 = extract<15:8>(v3109)
  t491 = extract<63:56>(v3353)
  t492 = extract<55:48>(v3353)
  t493 = extract<47:40>(v3353)
  t494 = extract<39:32>(v3353)
  t495 = extract<31:24>(v3353)
  t496 = extract<23:16>(v3353)
  t497 = extract<15:8>(v3353)
  t498 = extract<63:56>(v3453)
  t499 = extract<55:48>(v3453)
  t500 = extract<47:40>(v3453)
  t501 = extract<39:32>(v3453)
  t502 = extract<31:24>(v3453)
  t503 = extract<23:16>(v3453)
  t504 = extract<15:8>(v3453)
  t505 = (v3649 - v3656)
  t506 = extract<63:56>(v3786)
  t507 = extract<55:48>(v3786)
  t508 = extract<47:40>(v3786)
  t509 = extract<39:32>(v3786)
  t510 = extract<31:24>(v3786)
  t511 = extract<23:16>(v3786)
  t512 = extract<15:8>(v3786)
  t513 = extract<63:56>(v3814)
  t514 = extract<55:48>(v3814)
  t515 = extract<47:40>(v3814)
  t516 = extract<39:32>(v3814)
  t517 = extract<31:24>(v3814)
  t518 = extract<23:16>(v3814)
  t519 = extract<15:8>(v3814)
  t520 = extract<63:56>(v3840)
  t521 = extract<55:48>(v3840)
  t522 = extract<47:40>(v3840)
  t523 = extract<39:32>(v3840)
  t524 = extract<31:24>(v3840)
  t525 = extract<23:16>(v3840)
  t526 = extract<15:8>(v3840)
  t527 = extract<63:56>(v3853)
  t528 = extract<55:48>(v3853)
  t529 = extract<47:40>(v3853)
  t530 = extract<39:32>(v3853)
  t531 = extract<31:24>(v3853)
  t532 = extract<23:16>(v3853)
  t533 = extract<15:8>(v3853)
  t534 = extract<63:56>(v3866)
  t535 = extract<55:48>(v3866)
  t536 = extract<47:40>(v3866)
  t537 = extract<39:32>(v3866)
  t538 = extract<31:24>(v3866)
  t539 = extract<23:16>(v3866)
  t540 = extract<15:8>(v3866)
  t541 = extract<63:56>(v3879)
  t542 = extract<55:48>(v3879)
  t543 = extract<47:40>(v3879)
  t544 = extract<39:32>(v3879)
  t545 = extract<31:24>(v3879)
  t546 = extract<23:16>(v3879)
  t547 = extract<15:8>(v3879)
  t548 = extract<63:56>(v3905)
  t549 = extract<55:48>(v3905)
  t550 = extract<47:40>(v3905)
  t551 = extract<39:32>(v3905)
  t552 = extract<31:24>(v3905)
  t553 = extract<23:16>(v3905)
  t554 = extract<15:8>(v3905)
  t555 = extract<63:56>(v3957)
  t556 = extract<55:48>(v3957)
  t557 = extract<47:40>(v3957)
  t558 = extract<39:32>(v3957)
  t559 = extract<31:24>(v3957)
  t560 = extract<23:16>(v3957)
  t561 = extract<15:8>(v3957)
  t562 = extract<63:56>(v6167)
  t563 = extract<55:48>(v6167)
  t564 = extract<47:40>(v6167)
  t565 = extract<39:32>(v6167)
  t566 = extract<31:24>(v6167)
  t567 = extract<23:16>(v6167)
  t568 = extract<15:8>(v6167)
  t569 = extract<63:56>(v6352)
  t570 = extract<55:48>(v6352)
  t571 = extract<47:40>(v6352)
  t572 = extract<39:32>(v6352)
  t573 = extract<31:24>(v6352)
  t574 = extract<23:16>(v6352)
  t575 = extract<15:8>(v6352)
  t576 = extract<63:56>(v6486)
  t577 = extract<55:48>(v6486)
  t578 = extract<47:40>(v6486)
  t579 = extract<39:32>(v6486)
  t580 = extract<31:24>(v6486)
  t581 = extract<23:16>(v6486)
  t582 = extract<15:8>(v6486)
  t583 = extract<63:56>(v6764)
  t584 = extract<55:48>(v6764)
  t585 = extract<47:40>(v6764)
  t586 = extract<39:32>(v6764)
  t587 = extract<31:24>(v6764)
  t588 = extract<23:16>(v6764)
  t589 = extract<15:8>(v6764)
  t590 = extract<63:56>(v6828)
  t591 = extract<55:48>(v6828)
  t592 = extract<47:40>(v6828)
  t593 = extract<39:32>(v6828)
  t594 = extract<31:24>(v6828)
  t595 = extract<23:16>(v6828)
  t596 = extract<15:8>(v6828)
  t597 = extract<31:0>(v7278)
  t598 = extract<63:56>(v7391)
  t599 = extract<55:48>(v7391)
  t600 = extract<47:40>(v7391)
  t601 = extract<39:32>(v7391)
  t602 = extract<31:24>(v7278)
  t603 = extract<23:16>(v7278)
  t604 = extract<15:8>(v7278)
  t605 = concat(v7435, v7436, v7437, v7438, v7439, v7440, v7441, v7442, v7400, v7401, v7402, v7403, v7404, v7405, v7406, v7407)
  t606 = concat(v6833, v6834, v6835, v6836, v6837, v6838, v6839, v6840, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t607 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t608 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v6773, v6774, v6775, v6776, v6777, v6778, v6779, v6780)
  t609 = concat(v6495, v6496, v6497, v6498, v6499, v6500, v6501, v6502, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t610 = concat(v6355, v6356, v6357, v6358, v6359, v6360, v6361, v6362, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t611 = extract<63:56>(v7871)
  t612 = extract<55:48>(v7871)
  t613 = extract<47:40>(v7871)
  t614 = extract<39:32>(v7871)
  t615 = extract<31:24>(v7871)
  t616 = extract<23:16>(v7871)
  t617 = extract<15:8>(v7871)
  t618 = extract<63:56>(v9493)
  t619 = extract<55:48>(v9493)
  t620 = extract<47:40>(v9493)
  t621 = extract<39:32>(v9493)
  t622 = extract<31:24>(v9493)
  t623 = extract<23:16>(v9493)
  t624 = extract<15:8>(v9493)
  t625 = extract<63:56>(v9510)
  t626 = extract<55:48>(v9510)
  t627 = extract<47:40>(v9510)
  t628 = extract<39:32>(v9510)
  t629 = extract<31:24>(v9510)
  t630 = extract<23:16>(v9510)
  t631 = extract<15:8>(v9510)
  t632 = (v9587 - v9594)
  t633 = ((v9609 == 1) ? 0x1 : 0x0)
  t634 = extract<31:0>(v9611)
  t635 = ((v9609 == 0) ? 0x1 : 0x0)
  t636 = extract<63:56>(v9467)
  t637 = extract<55:48>(v9467)
  t638 = extract<47:40>(v9467)
  t639 = extract<39:32>(v9467)
  t640 = extract<31:24>(v9467)
  t641 = extract<23:16>(v9467)
  t642 = extract<15:8>(v9467)
  t643 = (v9675 - v9693)
  t644 = extract<31:0>(v9710)
  t645 = ((v9708 == 0) ? 0x1 : 0x0)
  t646 = (v9712 & extract<31:0>(v9611))
  t647 = (v9787 - v9794)
  t648 = extract<63:56>(v9819)
  t649 = extract<55:48>(v9819)
  t650 = extract<47:40>(v9819)
  t651 = extract<39:32>(v9819)
  t652 = extract<31:24>(v9819)
  t653 = extract<23:16>(v9819)
  t654 = extract<15:8>(v9819)
  t655 = extract<63:56>(v9832)
  t656 = extract<55:48>(v9832)
  t657 = extract<47:40>(v9832)
  t658 = extract<39:32>(v9832)
  t659 = extract<31:24>(v9832)
  t660 = extract<23:16>(v9832)
  t661 = extract<15:8>(v9832)
  t662 = extract<63:56>(v9845)
  t663 = extract<55:48>(v9845)
  t664 = extract<47:40>(v9845)
  t665 = extract<39:32>(v9845)
  t666 = extract<31:24>(v9845)
  t667 = extract<23:16>(v9845)
  t668 = extract<15:8>(v9845)
  t669 = extract<63:56>(v9871)
  t670 = extract<55:48>(v9871)
  t671 = extract<47:40>(v9871)
  t672 = extract<39:32>(v9871)
  t673 = extract<31:24>(v9871)
  t674 = extract<23:16>(v9871)
  t675 = extract<15:8>(v9871)
  t676 = ((v9802 == 1) ? 0x1 : 0x0)
  t677 = extract<31:0>(v9929)
  t678 = ((v9802 == 0) ? 0x1 : 0x0)
  t679 = (v9779 & extract<31:0>(v9929))
  t680 = (extract<31:0>(v10054) + 0x2acabe2)
  t681 = (v10074 - v10083)
  t682 = extract<31:0>((v10062 + v10105))
  t683 = extract<63:56>(v10161)
  t684 = extract<55:48>(v10161)
  t685 = extract<47:40>(v10161)
  t686 = extract<39:32>(v10161)
  t687 = extract<31:24>(v10161)
  t688 = extract<23:16>(v10161)
  t689 = extract<15:8>(v10161)
  t690 = extract<63:56>(v10134)
  t691 = extract<55:48>(v10134)
  t692 = extract<47:40>(v10134)
  t693 = extract<39:32>(v10134)
  t694 = extract<31:24>(v9942)
  t695 = extract<23:16>(v9942)
  t696 = extract<15:8>(v9942)
  t697 = (v10397 - 0x8)
  t698 = ((v10061 + extract<31:0>(v10105)) + zext<?>(v10406))
  t699 = extract<63:56>(v10452)
  t700 = extract<55:48>(v10452)
  t701 = extract<47:40>(v10452)
  t702 = extract<39:32>(v10452)
  t703 = extract<31:24>(v10452)
  t704 = extract<23:16>(v10452)
  t705 = extract<15:8>(v10452)
  t706 = extract<63:56>(v10556)
  t707 = extract<55:48>(v10556)
  t708 = extract<47:40>(v10556)
  t709 = extract<39:32>(v10556)
  t710 = extract<31:24>(v10556)
  t711 = extract<23:16>(v10556)
  t712 = extract<15:8>(v10556)
  t713 = (v10607 - 0x18)
  t714 = ((v10061 + extract<31:0>(v10105)) + zext<?>(v10616))
  t715 = extract<63:56>(v10700)
  t716 = extract<55:48>(v10700)
  t717 = extract<47:40>(v10700)
  t718 = extract<39:32>(v10700)
  t719 = extract<31:24>(v10700)
  t720 = extract<23:16>(v10700)
  t721 = extract<15:8>(v10700)
  t722 = extract<63:56>(v10849)
  t723 = extract<55:48>(v10849)
  t724 = extract<47:40>(v10849)
  t725 = extract<39:32>(v10849)
  t726 = extract<31:24>(v10849)
  t727 = extract<23:16>(v10849)
  t728 = extract<15:8>(v10849)
  t729 = extract<63:56>(v10882)
  t730 = extract<55:48>(v10882)
  t731 = extract<47:40>(v10882)
  t732 = extract<39:32>(v10882)
  t733 = extract<31:24>(v10882)
  t734 = extract<23:16>(v10882)
  t735 = extract<15:8>(v10882)
  t736 = extract<63:56>(v11822)
  t737 = extract<55:48>(v11822)
  t738 = extract<47:40>(v11822)
  t739 = extract<39:32>(v11822)
  t740 = extract<31:24>(v11822)
  t741 = extract<23:16>(v11822)
  t742 = extract<15:8>(v11822)
  t743 = (0x1 & v9942)
  t744 = (v11912 & 0x1)
  t745 = (v11922 & 0x1)
  t746 = extract<63:56>(v11944)
  t747 = extract<55:48>(v11944)
  t748 = extract<47:40>(v11944)
  t749 = extract<39:32>(v11944)
  t750 = extract<31:24>(v11944)
  t751 = extract<23:16>(v11944)
  t752 = extract<15:8>(v11944)
  t753 = extract<63:56>(v11966)
  t754 = extract<55:48>(v11966)
  t755 = extract<47:40>(v11966)
  t756 = extract<39:32>(v11966)
  t757 = extract<31:24>(v11965)
  t758 = extract<23:16>(v11965)
  t759 = extract<15:8>(v11965)
  t760 = extract<63:56>(v11984)
  t761 = extract<55:48>(v11984)
  t762 = extract<47:40>(v11984)
  t763 = extract<39:32>(v11984)
  t764 = extract<31:24>(v11984)
  t765 = extract<23:16>(v11984)
  t766 = extract<15:8>(v11984)
  t767 = (v11936 & 0x1)
  t768 = (v12290 & 0x1)
  t769 = extract<63:56>(v12299)
  t770 = extract<55:48>(v12299)
  t771 = extract<47:40>(v12299)
  t772 = extract<39:32>(v12299)
  t773 = extract<31:24>(v12298)
  t774 = extract<23:16>(v12298)
  t775 = extract<15:8>(v12298)
  t776 = extract<63:56>(v12543)
  t777 = extract<55:48>(v12543)
  t778 = extract<47:40>(v12543)
  t779 = extract<39:32>(v12543)
  t780 = extract<31:24>(v12543)
  t781 = extract<23:16>(v12543)
  t782 = extract<15:8>(v12543)
  t783 = extract<63:56>(v12854)
  t784 = extract<55:48>(v12854)
  t785 = extract<47:40>(v12854)
  t786 = extract<39:32>(v12854)
  t787 = extract<31:24>(v12854)
  t788 = extract<23:16>(v12854)
  t789 = extract<15:8>(v12854)
  t790 = extract<63:56>(v13050)
  t791 = extract<55:48>(v13050)
  t792 = extract<47:40>(v13050)
  t793 = extract<39:32>(v13050)
  t794 = extract<31:24>(v13050)
  t795 = extract<23:16>(v13050)
  t796 = extract<15:8>(v13050)
  t797 = (v13256 - v13247)
  t798 = ((extract<31:0>(v13282) + 0x1ff) + zext<?>(v13291))
  t799 = extract<63:56>(v13580)
  t800 = extract<55:48>(v13580)
  t801 = extract<47:40>(v13580)
  t802 = extract<39:32>(v13580)
  t803 = extract<31:24>(v13580)
  t804 = extract<23:16>(v13580)
  t805 = extract<15:8>(v13580)
  t806 = extract<63:56>(v13593)
  t807 = extract<55:48>(v13593)
  t808 = extract<47:40>(v13593)
  t809 = extract<39:32>(v13593)
  t810 = extract<31:24>(v13593)
  t811 = extract<23:16>(v13593)
  t812 = extract<15:8>(v13593)
  t813 = extract<63:56>(v13606)
  t814 = extract<55:48>(v13606)
  t815 = extract<47:40>(v13606)
  t816 = extract<39:32>(v13606)
  t817 = extract<31:24>(v13606)
  t818 = extract<23:16>(v13606)
  t819 = extract<15:8>(v13606)
  t820 = extract<63:56>(v13488)
  t821 = extract<55:48>(v13488)
  t822 = extract<47:40>(v13488)
  t823 = extract<39:32>(v13488)
  t824 = extract<31:24>(v13488)
  t825 = extract<23:16>(v13488)
  t826 = extract<15:8>(v13488)
  t827 = extract<63:56>(v13550)
  t828 = extract<55:48>(v13550)
  t829 = extract<47:40>(v13550)
  t830 = extract<39:32>(v13550)
  t831 = extract<31:24>(v13550)
  t832 = extract<23:16>(v13550)
  t833 = extract<15:8>(v13550)
  t834 = extract<31:0>(v13661)
  t835 = (v9942 | 0x1)
  t836 = ((((v9802 == 0) ? 0x1 : 0x0) | ((v9708 == 0) ? 0x1 : 0x0)) | ((v9609 == 0) ? 0x1 : 0x0))
  t837 = zext<?>(v13711)
  t838 = (v13712 & v13703)
  t839 = extract<63:56>(v13771)
  t840 = extract<55:48>(v13771)
  t841 = extract<47:40>(v13771)
  t842 = extract<39:32>(v13771)
  t843 = extract<31:24>(v13771)
  t844 = extract<23:16>(v13771)
  t845 = extract<15:8>(v13771)
  t846 = extract<63:56>(v13806)
  t847 = extract<55:48>(v13806)
  t848 = extract<47:40>(v13806)
  t849 = extract<39:32>(v13806)
  t850 = extract<31:24>(v13806)
  t851 = extract<23:16>(v13806)
  t852 = extract<15:8>(v13806)
  t853 = (((v9802 == 1) ? 0x1 : 0x0) & v9719)
  t854 = zext<?>(v13892)
  t855 = (v13893 & extract<31:0>(v9611))
  t856 = (0x1 & v13896)
  t857 = (v13917 & 0x1)
  t858 = (v13896 & 0x1)
  t859 = (v13956 & 0x1)
  t860 = (v13964 & 0x1)
  t861 = extract<63:56>(v14017)
  t862 = extract<55:48>(v14017)
  t863 = extract<47:40>(v14017)
  t864 = extract<39:32>(v14017)
  t865 = extract<31:24>(v14017)
  t866 = extract<23:16>(v14017)
  t867 = extract<15:8>(v14017)
  t868 = extract<63:56>(v14025)
  t869 = extract<55:48>(v14025)
  t870 = extract<47:40>(v14025)
  t871 = extract<39:32>(v14025)
  t872 = extract<31:24>(v14025)
  t873 = extract<23:16>(v14025)
  t874 = extract<15:8>(v14025)
  t875 = extract<63:56>(v14197)
  t876 = extract<55:48>(v14197)
  t877 = extract<47:40>(v14197)
  t878 = extract<39:32>(v14197)
  t879 = extract<31:24>(v14197)
  t880 = extract<23:16>(v14197)
  t881 = extract<15:8>(v14197)
  t882 = concat(v14045, v14046, v14047, v14048, v14049, v14050, v14051, v14052, v14034, v14035, v14036, v14037, v14038, v14039, v14040, v14041)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021c847: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18171fed0: mov rbp, rsp
    rbp = v2770;

    // 0x18171feda: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18171fee2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18171fef5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18171ff37: mov rax, rsi
    rax = v2876;

    // 0x18171ff4b: mov rcx, r12
    rcx = v2893;

    // 0x18171ff65: add r15, rsi
    r15 = v2925;

    // 0x18171ffad: mov rdx, r8
    rdx = v3007;

    // 0x18171ffbe: mov rax, r9
    rax = v2792;

    // 0x18171ffc1: xor r9, r8
    r9 = t1;

    // 0x18171ffc4: imul r9, r8
    r9 = t2;

    // 0x18171ffc8: mov rcx, r9
    rcx = v3033;

    // 0x18171ffcb: shr rcx, 0x3c
    rcx = t3;

    // 0x18171ffcf: mov rsi, r9
    rsi = v3033;

    // 0x18171ffd2: shr rsi, 0x20
    rsi = t4;

    // 0x18171ffd6: shr rsi, cl
    rsi = t5;

    // 0x18171ffe3: mov r11, rax
    r11 = v3024;

    // 0x18171ffe6: xor r11, r10
    r11 = t6;

    // 0x18171ffe9: imul r11, r10
    r11 = t7;

    // 0x18171ffed: mov rcx, r11
    rcx = v3073;

    // 0x18171fff0: shr rcx, 0x3c
    rcx = t8;

    // 0x18171fff4: mov rbx, r11
    rbx = v3073;

    // 0x18171fff7: shr rbx, 0x20
    rbx = t9;

    // 0x18171fffb: shr rbx, cl
    rbx = t10;

    // 0x18171fffe: xor rsi, r9
    rsi = t11;

    // 0x181720001: imul rsi, r8
    rsi = t12;

    // 0x181720005: xor rbx, r11
    rbx = t13;

    // 0x181720008: imul rbx, r10
    rbx = t14;

    // 0x18172000c: xor rbx, rsi
    rbx = t15;

    // 0x181720019: xor r8, rbx
    r8 = t16;

    // 0x18172002a: mov r10, rax
    r10 = v3024;

    // 0x18172002d: xor r10, r9
    r10 = t17;

    // 0x181720030: imul r10, r9
    r10 = t18;

    // 0x181720034: mov rcx, r10
    rcx = v3162;

    // 0x181720037: shr rcx, 0x3c
    rcx = t19;

    // 0x18172003b: mov r11, r10
    r11 = v3162;

    // 0x18172003e: shr r11, 0x20
    r11 = t20;

    // 0x181720042: shr r11, cl
    r11 = t21;

    // 0x181720045: xor r11, r10
    r11 = t22;

    // 0x181720048: imul r11, r9
    r11 = t23;

    // 0x18172004c: xor r11, rsi
    r11 = t24;

    // 0x18172005d: xor r9, r11
    r9 = t25;

    // 0x18172006a: mov r11, rax
    r11 = v3024;

    // 0x18172006d: xor r11, r10
    r11 = t26;

    // 0x181720070: imul r11, r10
    r11 = t27;

    // 0x181720074: mov rcx, r11
    rcx = v3240;

    // 0x181720077: shr rcx, 0x3c
    rcx = t28;

    // 0x18172007b: mov rbx, r11
    rbx = v3240;

    // 0x18172007e: shr rbx, 0x20
    rbx = t29;

    // 0x181720082: shr rbx, cl
    rbx = t30;

    // 0x181720085: or r9, r8
    r9 = t31;

    // 0x181720088: xor rbx, r11
    rbx = t32;

    // 0x18172008b: imul rbx, r10
    rbx = t33;

    // 0x18172008f: xor rbx, rsi
    rbx = t34;

    // 0x18172009c: xor rcx, rbx
    rcx = t35;

    // 0x18172009f: or rcx, r9
    rcx = t36;

    // 0x1817200a8: sete r13b
    r13 = t37;

    // 0x1817200c6: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x1817200ca: mov rdx, qword ptr [rax + 0x120]
    rdx = v2058;

    // 0x1817200db: mov r10, rdx
    r10 = v3353;

    // 0x1817200de: xor r10, r9
    r10 = t38;

    // 0x1817200e1: imul r10, r9
    r10 = t39;

    // 0x1817200e5: mov rcx, r10
    rcx = v3366;

    // 0x1817200e8: shr rcx, 0x3c
    rcx = t40;

    // 0x1817200ec: mov r8, r10
    r8 = v3366;

    // 0x1817200ef: shr r8, 0x20
    r8 = t41;

    // 0x1817200f3: shr r8, cl
    r8 = t42;

    // 0x181720100: mov rax, rdx
    rax = v3353;

    // 0x181720103: xor rax, r11
    rax = t43;

    // 0x181720106: imul rax, r11
    rax = t44;

    // 0x18172010a: mov rcx, rax
    rcx = v3406;

    // 0x18172010d: shr rcx, 0x3c
    rcx = t45;

    // 0x181720111: mov rbx, rax
    rbx = v3406;

    // 0x181720114: shr rbx, 0x20
    rbx = t46;

    // 0x181720118: shr rbx, cl
    rbx = t47;

    // 0x18172011b: xor r8, r10
    r8 = t48;

    // 0x18172011e: imul r8, r9
    r8 = t49;

    // 0x181720122: xor rbx, rax
    rbx = t50;

    // 0x181720125: imul rbx, r11
    rbx = t51;

    // 0x181720129: xor r8, rbx
    r8 = t52;

    // 0x181720136: xor r9, r8
    r9 = t53;

    // 0x181720143: mov r10, rdx
    r10 = v3353;

    // 0x181720146: mov rax, rdx
    rax = v3353;

    // 0x181720150: xor r10, r8
    r10 = t54;

    // 0x181720153: imul r10, r8
    r10 = t55;

    // 0x181720157: mov rcx, r10
    rcx = v3497;

    // 0x18172015a: shr rcx, 0x3c
    rcx = t56;

    // 0x18172015e: mov r11, r10
    r11 = v3497;

    // 0x181720161: shr r11, 0x20
    r11 = t57;

    // 0x181720165: shr r11, cl
    r11 = t58;

    // 0x181720168: xor r11, r10
    r11 = t59;

    // 0x18172016b: imul r11, r8
    r11 = t60;

    // 0x18172016f: mov rdx, rbx
    rdx = v3453;

    // 0x181720179: xor r11, rbx
    r11 = t61;

    // 0x181720186: xor rcx, r11
    rcx = t62;

    // 0x181720195: or rcx, r9
    rcx = t63;

    // 0x181720198: sete r8b
    r8 = t64;

    // 0x1817201a6: mov r10, rax
    r10 = v3477;

    // 0x1817201a9: xor r10, r9
    r10 = t65;

    // 0x1817201ac: imul r10, r9
    r10 = t66;

    // 0x1817201b0: mov rcx, r10
    rcx = v3602;

    // 0x1817201b3: shr rcx, 0x3c
    rcx = t67;

    // 0x1817201b7: mov r11, r10
    r11 = v3602;

    // 0x1817201ba: shr r11, 0x20
    r11 = t68;

    // 0x1817201be: shr r11, cl
    r11 = t69;

    // 0x1817201c1: xor r11, r10
    r11 = t70;

    // 0x1817201c4: imul r11, r9
    r11 = t71;

    // 0x1817201cb: xor r11, rdx
    r11 = t72;

    // 0x1817201e0: sete al
    rax = t73;

    // 0x1817201fc: mov rsi, rax
    rsi = v3672;

    // 0x1817201ff: or rsi, rdx
    rsi = v3694;

    // 0x181720213: or rdi, rax
    rdi = v2988;

    // 0x181720216: or rdi, r13
    rdi = v3747;

    // 0x181720219: or rdi, rsi
    rdi = v3754;

    // 0x181720226: imul rcx, rdi
    rcx = v3768;

    // 0x181720237: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x18172023b: imul rax, qword ptr [rdx + 0x38]
    rax = v2050;

    // 0x181720247: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x181720251: mov rax, qword ptr [rdx + 8]
    rax = v2059;

    // 0x18172025c: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x181720267: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x181720272: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x181720280: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x18172028e: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x1817202a4: mov rax, qword ptr [rdx + 0x138]
    rax = v2053;

    // 0x1817202ce: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;

    // 0x1817202dc: mov rax, qword ptr [rdx + 0x178]
    rax = v2057;

    // 0x1817202f4: mov rax, qword ptr [rbp - 0x10]
    rax = v2952;

    // 0x181720309: mov rdx, r12
    rdx = v2893;

    // 0x18172031c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2876;

    // 0x181720327: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2794;

    // 0x181720331: add rcx, rsi
    rcx = v4022;

    // 0x181720350: mov rdx, r12
    rdx = v2893;

    // 0x18172036a: add rcx, rsi
    rcx = v4075;

    // 0x18172038f: mov rdx, r12
    rdx = v2893;

    // 0x1817203a9: add rcx, rsi
    rcx = v4139;

    // 0x1817203ce: mov rdx, r12
    rdx = v2893;

    // 0x1817203e8: add rcx, rsi
    rcx = v4203;

    // 0x18172040d: mov rdx, r12
    rdx = v2893;

    // 0x181720427: add rcx, rsi
    rcx = v4267;

    // 0x18172044c: mov rdx, r12
    rdx = v2893;

    // 0x181720466: add rcx, rsi
    rcx = v4331;

    // 0x1817204a5: mov rcx, r12
    rcx = v2893;

    // 0x1817204ab: sub rcx, rsi
    rcx = v4393;

    // 0x1817204be: add rdx, rsi
    rdx = v4419;

    // 0x1817204c1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3007;

    // 0x1817204c9: add rdx, rdi
    rdx = v4427;

    // 0x1817204fa: mov rcx, r12
    rcx = v2893;

    // 0x181720500: sub rcx, rdi
    rcx = v4491;

    // 0x181720513: add rsi, rdi
    rsi = v4517;

    // 0x18172051a: add rsi, r8
    rsi = v4525;

    // 0x18172054b: mov r8, r15
    r8 = v4014;

    // 0x18172054e: mov rcx, r12
    rcx = v2893;

    // 0x181720554: sub rcx, rdi
    rcx = v4589;

    // 0x181720567: add rax, rdi
    rax = v4615;

    // 0x18172056e: add rax, r9
    rax = v4623;

    // 0x181720582: mov r15, r14
    r15 = v2818;

    // 0x181720595: mov rax, qword ptr [rbp - 0xd8]
    rax = v2846;

    // 0x18172059c: or rax, rbx
    rax = v4683;

    // 0x18172059f: imul rcx, rax
    rcx = v4675;

    // 0x1817205b3: mov r9, r10
    r9 = v4349;

    // 0x1817205b6: mov r11, r10
    r11 = v4349;

    // 0x1817205b9: xor r11, rax
    r11 = v4712;

    // 0x1817205c0: mov rcx, r11
    rcx = v4725;

    // 0x1817205c7: mov r10, r11
    r10 = v4725;

    // 0x1817205db: mov r14, r9
    r14 = v4714;

    // 0x1817205de: mov r12, r9
    r12 = v4714;

    // 0x1817205e1: xor r14, rbx
    r14 = v4754;

    // 0x1817205e8: mov rcx, r14
    rcx = v4767;

    // 0x1817205ef: mov r9, r14
    r9 = v4767;

    // 0x181720621: mov r11, r12
    r11 = v4758;

    // 0x181720624: xor r11, r10
    r11 = v4835;

    // 0x18172062b: mov rcx, r11
    rcx = v4846;

    // 0x181720632: mov rbx, r11
    rbx = v4846;

    // 0x18172065d: mov rbx, r12
    rbx = v4758;

    // 0x181720667: xor rbx, r11
    rbx = v4902;

    // 0x18172066e: mov rcx, rbx
    rcx = v4924;

    // 0x181720675: mov r14, rbx
    r14 = v4924;

    // 0x1817206a8: mov r11, r12
    r11 = v4758;

    // 0x1817206ab: xor r11, r10
    r11 = v4996;

    // 0x1817206b2: mov rcx, r11
    rcx = v5007;

    // 0x1817206b9: mov r14, r11
    r14 = v5007;

    // 0x181720704: mov rdi, rcx
    rdi = v5087;

    // 0x181720711: mov r10, r9
    r10 = v5081;

    // 0x181720714: xor r10, rsi
    r10 = v5096;

    // 0x18172071b: mov rcx, r10
    rcx = v5107;

    // 0x181720722: mov rdx, r10
    rdx = v5107;

    // 0x181720748: mov r10, r9
    r10 = v5081;

    // 0x18172074b: mov rbx, r9
    rbx = v5081;

    // 0x18172074e: xor r10, rsi
    r10 = v5162;

    // 0x181720755: mov rcx, r10
    rcx = v5175;

    // 0x18172075c: mov rax, r10
    rax = v5175;

    // 0x18172076d: mov r11, r15
    r11 = v4663;

    // 0x181720773: mov r15, r8
    r15 = v4585;

    // 0x181720783: sub r14, rdi
    r14 = v5228;

    // 0x181720795: mov r9, rcx
    r9 = v5221;

    // 0x18172079b: mov rdi, rax
    rdi = v5211;

    // 0x1817207bd: mov rax, rbx
    rax = v5166;

    // 0x1817207c7: mov rsi, rbx
    rsi = v5166;

    // 0x1817207ca: xor rsi, rdx
    rsi = v5288;

    // 0x1817207d1: mov rcx, rsi
    rcx = v5312;

    // 0x1817207d8: mov r10, rsi
    r10 = v5312;

    // 0x181720811: xor rax, rdx
    rax = v5398;

    // 0x181720818: mov rcx, rax
    rcx = v5407;

    // 0x18172081f: mov r10, rax
    r10 = v5407;

    // 0x181720854: mov rax, qword ptr [rbp - 0x18]
    rax = v4635;

    // 0x18172088b: mov rax, r11
    rax = v5215;

    // 0x181720895: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4093;

    // 0x18172089c: sub rdx, rsi
    rdx = v5545;

    // 0x1817208b1: mov rcx, rbx
    rcx = v5574;

    // 0x1817208b4: or rcx, r9
    rcx = v5261;

    // 0x1817208c2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5066;

    // 0x1817208c6: mov rdx, rdi
    rdx = v5605;

    // 0x1817208c9: mov r11, qword ptr [rbp - 0x98]
    r11 = v4758;

    // 0x1817208d0: sub rdx, r11
    rdx = v5607;

    // 0x1817208ec: sub r14, rdi
    r14 = v5636;

    // 0x1817208ef: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3007;

    // 0x1817208f9: mov rcx, r12
    rcx = v5657;

    // 0x1817208fc: mov r8, qword ptr [rbp - 0x60]
    r8 = v3314;

    // 0x181720900: or rcx, r8
    rcx = v5661;

    // 0x18172090a: mov r15, qword ptr [rbp - 0x70]
    r15 = v3709;

    // 0x18172090e: or r15, rcx
    r15 = v5663;

    // 0x181720911: mov rax, qword ptr [rbp - 0x50]
    rax = v3879;

    // 0x181720915: sub rax, rsi
    rax = v5690;

    // 0x181720918: sub rax, r10
    rax = v5692;

    // 0x181720923: mov rax, qword ptr [rbp - 0x58]
    rax = v3892;

    // 0x181720927: sub rax, r11
    rax = v5723;

    // 0x18172092a: sub rax, rdx
    rax = v5725;

    // 0x18172093c: or r15, r9
    r15 = v5261;

    // 0x18172093f: or r15, rbx
    r15 = v5574;

    // 0x181720957: mov r10, qword ptr [rbp - 0x118]
    r10 = v5166;

    // 0x181720970: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3024;

    // 0x181720974: mov rax, rcx
    rax = v5817;

    // 0x181720977: sub rcx, r10
    rcx = v5817;

    // 0x18172097e: add rcx, r10
    rcx = v5805;

    // 0x18172098f: xor r10, rdx
    r10 = v5852;

    // 0x181720996: mov rcx, r10
    rcx = v5861;

    // 0x18172099d: mov rsi, r10
    rsi = v5861;

    // 0x1817209ab: add r14, rdi
    r14 = v5605;

    // 0x1817209bd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3801;

    // 0x1817209c4: mov r9, qword ptr [rbp - 0x110]
    r9 = v5136;

    // 0x1817209cb: add rcx, r9
    rcx = v5931;

    // 0x1817209d2: add r9, qword ptr [rbp - 0x10]
    r9 = v5246;

    // 0x1817209d6: mov r10, rsi
    r10 = v5913;

    // 0x1817209d9: sub r10, r9
    r10 = v5962;

    // 0x1817209e6: xor rax, rdx
    rax = t74;

    // 0x1817209e9: imul rax, rdx
    rax = t75;

    // 0x1817209ed: mov rcx, rax
    rcx = v5981;

    // 0x1817209f0: shr rcx, 0x3c
    rcx = t76;

    // 0x1817209f4: mov rdi, rax
    rdi = v5981;

    // 0x1817209f7: shr rdi, 0x20
    rdi = t77;

    // 0x1817209fb: shr rdi, cl
    rdi = t78;

    // 0x181720a0b: xor rdi, rax
    rdi = t79;

    // 0x181720a0e: imul rdi, rdx
    rdi = t80;

    // 0x181720a12: xor rdi, qword ptr [rbp - 0x30]
    rdi = t81;

    // 0x181720a1a: add r9, rsi
    r9 = v6038;

    // 0x181720a27: sub rdx, r9
    rdx = v6050;

    // 0x181720a2e: mov rbx, r12
    rbx = v5657;

    // 0x181720a31: sub rdi, r9
    rdi = v6031;

    // 0x181720a34: sub rdi, rdx
    rdi = v6066;

    // 0x181720a41: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3353;

    // 0x181720a48: xor r10, r12
    r10 = t82;

    // 0x181720a4b: imul r10, r12
    r10 = t83;

    // 0x181720a4f: mov rcx, r10
    rcx = v6093;

    // 0x181720a52: shr rcx, 0x3c
    rcx = t84;

    // 0x181720a56: mov r15, r10
    r15 = v6093;

    // 0x181720a59: shr r15, 0x20
    r15 = t85;

    // 0x181720a5d: shr r15, cl
    r15 = t86;

    // 0x181720a6a: add rcx, rdi
    rcx = t87;

    // 0x181720a7f: sub rax, r9
    rax = v6138;

    // 0x181720a82: sub rax, r8
    rax = v6140;

    // 0x181720a85: xor r15, r10
    r15 = t88;

    // 0x181720a88: imul r15, r12
    r15 = t89;

    // 0x181720a8c: xor r15, qword ptr [rbp - 0x160]
    r15 = t90;

    // 0x181720a97: mov rdi, r15
    rdi = v6167;

    // 0x181720a9a: sub rdi, r9
    rdi = v6185;

    // 0x181720a9d: sub rdi, rdx
    rdi = v6187;

    // 0x181720aa0: sub rdi, rcx
    rdi = v6195;

    // 0x181720aa3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3694;

    // 0x181720aab: sub rdi, rax
    rdi = v6203;

    // 0x181720ab8: add rcx, rdi
    rcx = t91;

    // 0x181720abb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5246;

    // 0x181720abf: add rdi, qword ptr [rbp - 0x20]
    rdi = v5935;

    // 0x181720ac3: add rdi, rsi
    rdi = v6237;

    // 0x181720ac6: add rdi, r8
    rdi = v6245;

    // 0x181720ac9: add rdi, rax
    rdi = v6253;

    // 0x181720acc: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3672;

    // 0x181720ae4: add rdi, rcx
    rdi = v6277;

    // 0x181720aeb: mov rax, qword ptr [rbp - 0x138]
    rax = v3814;

    // 0x181720af2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4221;

    // 0x181720af9: sub rax, rcx
    rax = v6304;

    // 0x181720b04: add rax, rcx
    rax = v6306;

    // 0x181720b07: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x181720b12: mov rax, qword ptr [rbp - 0x148]
    rax = v3786;

    // 0x181720b1d: mov rdi, rcx
    rdi = v6328;

    // 0x181720b20: mov r8, qword ptr [rbp - 0x150]
    r8 = v3729;

    // 0x181720b27: or r8, qword ptr [rbp - 0xd8]
    r8 = v2846;

    // 0x181720b2e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3840;

    // 0x181720b35: add rcx, r13
    rcx = v6376;

    // 0x181720b38: mov r9, r8
    r9 = v6369;

    // 0x181720b42: or r9, rbx
    r9 = v6386;

    // 0x181720b45: mov r15, qword ptr [rbp - 0x60]
    r15 = v3314;

    // 0x181720b49: or r9, r15
    r9 = v6399;

    // 0x181720b4c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5574;

    // 0x181720b50: mov rax, rsi
    rax = v6415;

    // 0x181720b53: or rax, r9
    rax = v6408;

    // 0x181720b56: imul rax, rcx
    rax = v6378;

    // 0x181720b5a: add r11, rax
    r11 = v6426;

    // 0x181720b5d: add r13, qword ptr [rbp - 0xc8]
    r13 = v3957;

    // 0x181720b64: sub r13, rax
    r13 = t92;

    // 0x181720b67: sub rcx, rax
    rcx = t93;

    // 0x181720b6e: add r11, r13
    r11 = v6430;

    // 0x181720b71: sub rcx, r13
    rcx = v6454;

    // 0x181720b78: add rcx, r11
    rcx = v6466;

    // 0x181720b7f: mov r13, rdi
    r13 = v6365;

    // 0x181720b90: mov r10, qword ptr [rbp - 0x158]
    r10 = v3853;

    // 0x181720b97: imul rcx, r10
    rcx = t94;

    // 0x181720b9b: or r8, rsi
    r8 = v6369;

    // 0x181720b9e: imul r8, r10
    r8 = v6511;

    // 0x181720bac: mov rdi, r8
    rdi = v6524;

    // 0x181720baf: imul rdi, r12
    rdi = t95;

    // 0x181720bb3: add rdi, rcx
    rdi = t96;

    // 0x181720bb6: imul r8, rax
    r8 = t97;

    // 0x181720bc4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2794;

    // 0x181720be1: imul rax, r10
    rax = t98;

    // 0x181720be5: add rax, r8
    rax = t99;

    // 0x181720be8: add rdx, rax
    rdx = t100;

    // 0x181720bf9: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5215;

    // 0x181720c03: add rcx, rax
    rcx = t101;

    // 0x181720c06: sub rcx, rdx
    rcx = v6611;

    // 0x181720c13: add rsi, rcx
    rsi = t102;

    // 0x181720c26: imul r10, r12
    r10 = t103;

    // 0x181720c2a: sub r8, rdx
    r8 = v6544;

    // 0x181720c2d: add r8, r10
    r8 = t104;

    // 0x181720c30: add rax, rcx
    rax = t105;

    // 0x181720c33: sub rax, rdx
    rax = v6674;

    // 0x181720c36: add rdx, rdi
    rdx = v6536;

    // 0x181720c3d: sub rax, rsi
    rax = v6682;

    // 0x181720c40: sub r8, rsi
    r8 = v6666;

    // 0x181720c43: add rdx, rsi
    rdx = v6690;

    // 0x181720c50: add rax, r15
    rax = t106;

    // 0x181720c53: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3694;

    // 0x181720c5b: sub r8, rax
    r8 = v6710;

    // 0x181720c5e: add rdx, rax
    rdx = v6718;

    // 0x181720c61: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3672;

    // 0x181720c6c: add rdx, r8
    rdx = v6750;

    // 0x181720c76: mov rax, qword ptr [rbp - 0x78]
    rax = v5833;

    // 0x181720c81: or r9, qword ptr [rbp - 0x70]
    r9 = v6408;

    // 0x181720c85: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5574;

    // 0x181720c89: or r9, rsi
    r9 = v6796;

    // 0x181720c96: imul rax, r9
    rax = v6812;

    // 0x181720ca7: imul rdx, qword ptr [rbp - 0x168]
    rdx = v3866;

    // 0x181720cb6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4093;

    // 0x181720cbd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5590;

    // 0x181720cc4: add rax, rdx
    rax = v6845;

    // 0x181720cc7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5708;

    // 0x181720ccb: add rdx, rax
    rdx = v6847;

    // 0x181720cd5: mov rax, qword ptr [rbp - 0x98]
    rax = v4758;

    // 0x181720cdc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5619;

    // 0x181720ce3: add rax, rdx
    rax = v6878;

    // 0x181720ce6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5741;

    // 0x181720cea: add rdx, rax
    rdx = v6880;

    // 0x181720cf4: mov rax, qword ptr [rbp - 0xc0]
    rax = v3353;

    // 0x181720cfb: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4285;

    // 0x181720d02: sub rax, rdx
    rax = v6909;

    // 0x181720d05: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5774;

    // 0x181720d10: add rax, rdx
    rax = v6911;

    // 0x181720d1a: mov r12, r13
    r12 = v6505;

    // 0x181720d1d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5506;

    // 0x181720d24: sub rdx, r14
    rdx = v6948;

    // 0x181720d2b: mov r10, qword ptr [rbp - 0x170]
    r10 = v3905;

    // 0x181720d32: mov r8, r10
    r8 = v6962;

    // 0x181720d35: sub r8, r14
    r8 = v6964;

    // 0x181720d38: sub rcx, r14
    rcx = v6646;

    // 0x181720d3f: sub r8, rdx
    r8 = v6966;

    // 0x181720d42: sub rcx, rdx
    rcx = v6974;

    // 0x181720d45: mov rdx, r8
    rdx = v6984;

    // 0x181720d48: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5663;

    // 0x181720d53: sub rcx, rdx
    rcx = v6992;

    // 0x181720d59: add rax, rdx
    rax = v7004;

    // 0x181720d5c: sub r8, rdx
    r8 = v6984;

    // 0x181720d63: add rax, rcx
    rax = v7040;

    // 0x181720d66: sub r8, rcx
    r8 = v7032;

    // 0x181720d6d: mov r15, r11
    r15 = v6758;

    // 0x181720d70: add r8, rax
    r8 = v7044;

    // 0x181720d7d: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3931;

    // 0x181720d84: sub rbx, r9
    rbx = v7078;

    // 0x181720d8c: mov r13, qword ptr [rbp - 0x180]
    r13 = v3918;

    // 0x181720d93: sbb r13, r11
    r13 = v7090;

    // 0x181720d96: mov r14, qword ptr [rbp - 0x38]
    r14 = v5215;

    // 0x181720da0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3007;

    // 0x181720db1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2876;

    // 0x181720dcc: mov r14, qword ptr [rbp - 0x60]
    r14 = v3314;

    // 0x181720dd8: mov rcx, r13
    rcx = v7092;

    // 0x181720de2: add rdx, rcx
    rdx = v7204;

    // 0x181720de5: add rax, r9
    rax = v7076;

    // 0x181720e0d: mov r11, qword ptr [rbp - 0x120]
    r11 = v5491;

    // 0x181720e18: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3957;

    // 0x181720e1f: mov ecx, edx
    rcx = t107;

    // 0x181720e21: sub rax, rcx
    rax = t108;

    // 0x181720e24: mov rbx, qword ptr [rbp - 0x108]
    rbx = v5261;

    // 0x181720e2f: add rax, rcx
    rax = v7281;

    // 0x181720e32: mov rcx, r11
    rcx = v7272;

    // 0x181720e35: sub rcx, rax
    rcx = t109;

    // 0x181720e38: mov r13, qword ptr [rbp - 0x18]
    r13 = v5574;

    // 0x181720e40: mov r8, r10
    r8 = v6962;

    // 0x181720e43: sub r8, rax
    r8 = t110;

    // 0x181720e46: sub r8, rcx
    r8 = v7323;

    // 0x181720e4d: mov r9, r8
    r9 = v7339;

    // 0x181720e50: mov r8, qword ptr [rbp - 0x190]
    r8 = v3944;

    // 0x181720e57: sub r8, rax
    r8 = t109;

    // 0x181720e5a: add rax, rcx
    rax = v7297;

    // 0x181720e5d: sub r8, rcx
    r8 = v7347;

    // 0x181720e60: add rax, r9
    rax = v7355;

    // 0x181720e63: sub r8, r9
    r8 = v7363;

    // 0x181720e6b: add r8, rax
    r8 = v7371;

    // 0x181720e76: mov rax, rdx
    rax = v7278;

    // 0x181720e79: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4157;

    // 0x181720e80: sub rax, rcx
    rax = v7410;

    // 0x181720e87: add rax, rcx
    rax = v7412;

    // 0x181720e92: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3801;

    // 0x181720e99: mov r8, r11
    r8 = v7272;

    // 0x181720e9c: sub rsi, r11
    rsi = v7445;

    // 0x181720eb0: add r8, rax
    r8 = v7467;

    // 0x181720eb3: sub rsi, rax
    rsi = v7449;

    // 0x181720ecb: mov rcx, rsi
    rcx = v7479;

    // 0x181720ece: sub rcx, rax
    rcx = v7509;

    // 0x181720ede: add rsi, qword ptr [rbp - 0x30]
    rsi = t111;

    // 0x181720ee2: mov rcx, r8
    rcx = v7471;

    // 0x181720ee5: add rcx, rax
    rcx = v7505;

    // 0x181720ee8: sub rsi, rax
    rsi = v7529;

    // 0x181720eeb: mov r8, qword ptr [rbp - 0x100]
    r8 = v6064;

    // 0x181720ef6: add rcx, rdx
    rcx = v7557;

    // 0x181720ef9: sub rsi, rdx
    rsi = v7547;

    // 0x181720f06: add rax, rsi
    rax = t112;

    // 0x181720f0d: add rax, rcx
    rax = v7561;

    // 0x181720f45: mov r9, qword ptr [rbp - 0x198]
    r9 = v3827;

    // 0x181720f65: mov rsi, rbx
    rsi = v7291;

    // 0x181720f84: add rdx, rsi
    rdx = v7685;

    // 0x181720f8b: sub rsi, rdx
    rsi = v7681;

    // 0x181720f98: add rcx, rsi
    rcx = v7707;

    // 0x181720f9f: sub rsi, rcx
    rsi = v7699;

    // 0x181720fa2: mov r8, rsi
    r8 = v7721;

    // 0x181720faf: add rsi, r8
    rsi = v7731;

    // 0x181720fb6: sub r8, rsi
    r8 = v7729;

    // 0x181720fc3: add rdi, r8
    rdi = v7753;

    // 0x181720fcb: sub r8, rdi
    r8 = v7745;

    // 0x181720fd8: add r8, r10
    r8 = v7775;

    // 0x181720fe6: add rax, r9
    rax = v7642;

    // 0x181720fe9: add rax, rdx
    rax = v7797;

    // 0x181720fec: add rax, rcx
    rax = v7805;

    // 0x181720fef: add rax, rsi
    rax = v7813;

    // 0x181720ff2: add rax, rdi
    rax = v7821;

    // 0x181720ff5: add rax, r8
    rax = v7829;

    // 0x181721010: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7621;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7652;

    // 0x180390c4e: mov rsp, r12
    rsp = v6946;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;

    // 0x180390c85: mov r12, rsp
    r12 = v8679;

    // 0x18113e9a1: mov rbp, rsp
    rbp = v8771;

    // 0x18113e9c9: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v8732;

    // 0x18113ea25: imul rdx, rax
    rdx = v8915;

    // 0x18113ea4a: add rax, r8
    rax = v8871;

    // 0x18113ea57: mov rdi, rax
    rdi = v8958;

    // 0x18113ea5a: mov r8, rax
    r8 = v8958;

    // 0x18113ea5d: xor rdi, rsi
    rdi = v8966;

    // 0x18113ea64: mov rcx, rdi
    rcx = v8979;

    // 0x18113ea6b: mov rax, rdi
    rax = v8979;

    // 0x18113ea89: mov rsi, r8
    rsi = v8970;

    // 0x18113ea8c: mov r9, r8
    r9 = v8970;

    // 0x18113ea8f: xor rsi, rdx
    rsi = v9027;

    // 0x18113ea96: mov rcx, rsi
    rcx = v9040;

    // 0x18113ea9d: mov rdi, rsi
    rdi = v9040;

    // 0x18113eacf: mov r8, rdx
    r8 = v9120;

    // 0x18113eae3: mov rsi, r9
    rsi = v9031;

    // 0x18113eaea: xor rsi, rdx
    rsi = v9135;

    // 0x18113eaf1: mov rcx, rsi
    rcx = v9157;

    // 0x18113eaf8: mov rdi, rsi
    rdi = v9157;

    // 0x18113eb3c: mov rsi, r9
    rsi = v9031;

    // 0x18113eb3f: xor rsi, rdx
    rsi = v9253;

    // 0x18113eb46: mov rcx, rsi
    rcx = v9264;

    // 0x18113eb4d: mov rdi, rsi
    rdi = v9264;

    // 0x18113eb8b: mov r10, qword ptr [r12 + 0x170]
    r10 = t119;

    // 0x18113eb9d: mov rsi, r10
    rsi = v9367;

    // 0x18113eba0: xor rsi, rdx
    rsi = t120;

    // 0x18113eba3: imul rsi, rdx
    rsi = t121;

    // 0x18113eba7: mov rcx, rsi
    rcx = v9380;

    // 0x18113ebaa: shr rcx, 0x3c
    rcx = t122;

    // 0x18113ebae: mov r8, rsi
    r8 = v9380;

    // 0x18113ebb1: shr r8, 0x20
    r8 = t123;

    // 0x18113ebb5: shr r8, cl
    r8 = t124;

    // 0x18113ebc2: mov r11, r10
    r11 = v9367;

    // 0x18113ebc5: xor r11, rdi
    r11 = t125;

    // 0x18113ebc8: imul r11, rdi
    r11 = t126;

    // 0x18113ebcc: mov rcx, r11
    rcx = v9420;

    // 0x18113ebcf: shr rcx, 0x3c
    rcx = t127;

    // 0x18113ebd3: mov rax, r11
    rax = v9420;

    // 0x18113ebd6: shr rax, 0x20
    rax = t128;

    // 0x18113ebda: shr rax, cl
    rax = t129;

    // 0x18113ebdd: xor r8, rsi
    r8 = t130;

    // 0x18113ebe0: imul r8, rdx
    r8 = t131;

    // 0x18113ebe4: xor rax, r11
    rax = t132;

    // 0x18113ebe7: imul rax, rdi
    rax = t133;

    // 0x18113ebfe: imul rdx, r10
    rdx = t134;

    // 0x18113ec09: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6486;

    // 0x18113ec0e: add rcx, rdx
    rcx = t135;

    // 0x18113ec22: mov rcx, rsi
    rcx = v9473;

    // 0x18113ec25: imul rcx, rdx
    rcx = v9529;

    // 0x18113ec4a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8793;

    // 0x18113ec61: xor r8, rax
    r8 = t136;

    // 0x18113ec73: sete bl
    rbx = t137;

    // 0x18113ec8a: mov r11, r10
    r11 = v9367;

    // 0x18113ec8d: xor r11, r8
    r11 = t138;

    // 0x18113ec90: imul r11, r8
    r11 = t139;

    // 0x18113ec94: mov rcx, r11
    rcx = v9635;

    // 0x18113ec97: shr rcx, 0x3c
    rcx = t140;

    // 0x18113ec9b: mov r14, r11
    r14 = v9635;

    // 0x18113ec9e: shr r14, 0x20
    r14 = t141;

    // 0x18113eca2: shr r14, cl
    r14 = t142;

    // 0x18113eca5: xor r14, r11
    r14 = t143;

    // 0x18113eca8: imul r14, r8
    r14 = t144;

    // 0x18113ecac: xor r14, rax
    r14 = t145;

    // 0x18113ecc3: sete r8b
    r8 = t146;

    // 0x18113ecc7: mov r13d, r8d
    r13 = t147;

    // 0x18113ecdf: mov r11, r10
    r11 = v9367;

    // 0x18113ece2: xor r11, r8
    r11 = t148;

    // 0x18113ece5: imul r11, r8
    r11 = t149;

    // 0x18113ece9: mov rcx, r11
    rcx = v9737;

    // 0x18113ecec: shr rcx, 0x3c
    rcx = t150;

    // 0x18113ecf0: mov r14, r11
    r14 = v9737;

    // 0x18113ecf3: shr r14, 0x20
    r14 = t151;

    // 0x18113ecf7: shr r14, cl
    r14 = t152;

    // 0x18113ecfa: xor r14, r11
    r14 = t153;

    // 0x18113ecfd: imul r14, r8
    r14 = t154;

    // 0x18113ed01: mov r8d, r13d
    r8 = t147;

    // 0x18113ed04: and r8d, ebx
    r8 = t155;

    // 0x18113ed07: xor r14, rax
    r14 = t156;

    // 0x18113ed20: mov rcx, qword ptr [r12]
    rcx = v8711;

    // 0x18113ed2b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6352;

    // 0x18113ed37: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6764;

    // 0x18113ed46: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18113ed61: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6828;

    // 0x18113eda7: mov rcx, qword ptr [rcx + r15]
    rcx = v5935;

    // 0x18113edb0: sete al
    rax = t157;

    // 0x18113edbd: and r8d, eax
    r8 = t158;

    // 0x18113edc4: imul rax, r8
    rax = t159;

    // 0x18113edc8: mov r11, r8
    r11 = v9943;

    // 0x18113edcb: mov r8, qword ptr [rbp - 0x18]
    r8 = v8886;

    // 0x18113edd2: sub rdi, rax
    rdi = t160;

    // 0x18113edd8: add rdx, rax
    rdx = t161;

    // 0x18113eddb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8858;

    // 0x18113eddf: imul rdi, rbx
    rdi = v9968;

    // 0x18113ede3: add rdx, rdi
    rdx = t162;

    // 0x18113edf0: mov rax, qword ptr [rax + rdx]
    rax = v5935;

    // 0x18113edff: mov rax, rcx
    rax = v9925;

    // 0x18113ee0a: mov r9, r10
    r9 = v9367;

    // 0x18113ee0d: shr r9, 0x26
    r9 = t163;

    // 0x18113ee11: add r9d, eax
    r9 = t164;

    // 0x18113ee1e: mov rax, r10
    rax = v9367;

    // 0x18113ee21: and rax, rdi
    rax = t165;

    // 0x18113ee24: lea rdx, [rcx + r10]
    rdx = t166;

    // 0x18113ee28: and rdx, rdi
    rdx = t167;

    // 0x18113ee31: seta r14b
    r14 = t168;

    // 0x18113ee35: lea eax, [r9 + r14]
    rax = t169;

    // 0x18113ee39: shl rax, 0x26
    rax = t170;

    // 0x18113ee3d: or rax, rdx
    rax = t171;

    // 0x18113ee47: sub rdx, rax
    rdx = t172;

    // 0x18113ee4a: mov rcx, r11
    rcx = v9956;

    // 0x18113ee4d: imul rdx, r11
    rdx = t173;

    // 0x18113ee58: sub r11, rax
    r11 = t174;

    // 0x18113ee62: add rax, rdx
    rax = t175;

    // 0x18113ee69: sub r11, rdx
    r11 = t176;

    // 0x18113ee76: mov r15, qword ptr [rbp - 0x58]
    r15 = v8819;

    // 0x18113ee8e: imul rdx, rcx
    rdx = t177;

    // 0x18113ee92: mov rdi, rcx
    rdi = v10134;

    // 0x18113ee99: mov rcx, r8
    rcx = v9958;

    // 0x18113ee9f: sub rax, rdx
    rax = t178;

    // 0x18113eea2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8793;

    // 0x18113eeac: add r13, rdx
    r13 = t179;

    // 0x18113eeaf: imul rax, rbx
    rax = v10238;

    // 0x18113eeb3: add r13, rax
    r13 = t180;

    // 0x18113eef5: imul rax, rdi
    rax = t181;

    // 0x18113eefc: sub r8, rax
    r8 = t182;

    // 0x18113ef02: mov rdi, r10
    rdi = v10246;

    // 0x18113ef05: add rdx, rax
    rdx = t183;

    // 0x18113ef08: imul r8, rbx
    r8 = v10339;

    // 0x18113ef0c: add rdx, r8
    rdx = t184;

    // 0x18113ef0f: imul r11, rbx
    r11 = v10180;

    // 0x18113ef13: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9925;

    // 0x18113ef1a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9367;

    // 0x18113ef1e: lea rax, [r10 + rcx]
    rax = t185;

    // 0x18113ef22: add rax, 8
    rax = t186;

    // 0x18113ef30: and rax, r8
    rax = t187;

    // 0x18113ef37: mov r8d, r9d
    r8 = t164;

    // 0x18113ef3a: adc r8d, r14d
    r8 = t188;

    // 0x18113ef3d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10008;

    // 0x18113ef41: mov r12, qword ptr [rbp - 0x28]
    r12 = v10161;

    // 0x18113ef49: shl r8, 0x26
    r8 = t189;

    // 0x18113ef4d: or r8, rax
    r8 = t190;

    // 0x18113ef50: mov rbx, r8
    rbx = v10445;

    // 0x18113ef74: mov r11, qword ptr [rbp - 0x38]
    r11 = v10134;

    // 0x18113ef78: imul rsi, r11
    rsi = t191;

    // 0x18113ef7c: sub rax, rsi
    rax = t192;

    // 0x18113ef82: add r8, rsi
    r8 = t193;

    // 0x18113ef85: mov r15, qword ptr [rbp - 0x30]
    r15 = v8858;

    // 0x18113ef89: imul rax, r15
    rax = v10495;

    // 0x18113ef8d: add r8, rax
    r8 = t194;

    // 0x18113ef97: mov rax, rbx
    rax = v10452;

    // 0x18113ef9e: sub rsi, rbx
    rsi = t195;

    // 0x18113efa1: imul rsi, r11
    rsi = t196;

    // 0x18113efb3: mov r11, rbx
    r11 = v10571;

    // 0x18113efb6: sub r11, rax
    r11 = t197;

    // 0x18113efb9: sub r11, rsi
    r11 = t198;

    // 0x18113efbc: imul r11, r15
    r11 = v10583;

    // 0x18113efc0: lea rsi, [r10 + rcx]
    rsi = t185;

    // 0x18113efc4: add rsi, 0x18
    rsi = t199;

    // 0x18113efd2: and rsi, rax
    rsi = t200;

    // 0x18113efd9: adc r9d, r14d
    r9 = t201;

    // 0x18113efe6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10287;

    // 0x18113effb: mov r10, qword ptr [rbp - 0x10]
    r10 = v9031;

    // 0x18113efff: xor r10, rax
    r10 = v10646;

    // 0x18113f006: mov rcx, r10
    rcx = v10657;

    // 0x18113f00d: mov rdi, r10
    rdi = v10657;

    // 0x18113f017: shl r9, 0x26
    r9 = t202;

    // 0x18113f01b: or r9, rsi
    r9 = t203;

    // 0x18113f01e: mov r14, r9
    r14 = v10693;

    // 0x18113f028: mov r10, rdi
    r10 = v10709;

    // 0x18113f035: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8871;

    // 0x18113f03c: mov rsi, rdi
    rsi = v10717;

    // 0x18113f03f: xor rsi, rax
    rsi = v10715;

    // 0x18113f046: mov rcx, rsi
    rcx = v10728;

    // 0x18113f04d: mov r13, rsi
    r13 = v10728;

    // 0x18113f06c: mov rsi, rdi
    rsi = v10717;

    // 0x18113f06f: mov r9, rdi
    r9 = v10717;

    // 0x18113f072: xor rsi, rax
    rsi = v10775;

    // 0x18113f079: mov rcx, rsi
    rcx = v10788;

    // 0x18113f080: mov rdi, rsi
    rdi = v10788;

    // 0x18113f09c: sub rax, r14
    rax = t204;

    // 0x18113f09f: imul rax, qword ptr [rbp - 0x38]
    rax = t205;

    // 0x18113f0ab: mov rcx, rbx
    rcx = v10571;

    // 0x18113f0ae: sub rcx, r14
    rcx = t206;

    // 0x18113f0b1: sub rcx, rax
    rcx = t207;

    // 0x18113f0b4: imul rcx, r15
    rcx = v10874;

    // 0x18113f0c9: imul r14, qword ptr [rbp - 0x68]
    r14 = v10899;

    // 0x18113f100: mov rsi, r9
    rsi = v10779;

    // 0x18113f103: xor r9, rdi
    r9 = v10952;

    // 0x18113f10a: mov rcx, r9
    rcx = v10963;

    // 0x18113f111: mov rbx, r9
    rbx = v10963;

    // 0x18113f148: mov rdx, rsi
    rdx = v10954;

    // 0x18113f14b: xor rdx, rax
    rdx = v11055;

    // 0x18113f152: mov rcx, rdx
    rcx = v11066;

    // 0x18113f159: mov rdi, rdx
    rdi = v11066;

    // 0x18113f192: mov rdi, rsi
    rdi = v10954;

    // 0x18113f195: xor rdi, rax
    rdi = v11139;

    // 0x18113f19c: mov rcx, rdi
    rcx = v11150;

    // 0x18113f1a3: mov rsi, rdi
    rsi = v11150;

    // 0x18113f1b4: mov rax, qword ptr [rbp - 0x58]
    rax = v8819;

    // 0x18113f1e7: mov r15, qword ptr [rbp - 0x78]
    r15 = v9858;

    // 0x18113f1eb: mov r9, r15
    r9 = v11256;

    // 0x18113f1ee: xor r9, rdi
    r9 = v11254;

    // 0x18113f1f5: mov rcx, r9
    rcx = v11267;

    // 0x18113f1fc: mov rax, r9
    rax = v11267;

    // 0x18113f224: mov r9, r15
    r9 = v11256;

    // 0x18113f227: mov r10, r15
    r10 = v11256;

    // 0x18113f22a: xor r9, rdx
    r9 = v11317;

    // 0x18113f231: mov rcx, r9
    rcx = v11330;

    // 0x18113f238: mov rdi, r9
    rdi = v11330;

    // 0x18113f256: xor r15, rdx
    r15 = v11377;

    // 0x18113f25d: mov rcx, r15
    rcx = v11386;

    // 0x18113f264: mov r9, r15
    r9 = v11386;

    // 0x18113f292: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10939;

    // 0x18113f2ac: imul r13, rdx
    r13 = v11298;

    // 0x18113f2c4: mov rdx, r10
    rdx = v11321;

    // 0x18113f2c7: mov r12, r10
    r12 = v11321;

    // 0x18113f2ca: xor rdx, rax
    rdx = v11519;

    // 0x18113f2d1: mov rcx, rdx
    rcx = v11532;

    // 0x18113f2d8: mov r15, rdx
    r15 = v11532;

    // 0x18113f2e2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10452;

    // 0x18113f2e6: mov r10, qword ptr [rbp - 0x88]
    r10 = v10556;

    // 0x18113f2ed: add rcx, r10
    rcx = t208;

    // 0x18113f31d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10700;

    // 0x18113f321: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10849;

    // 0x18113f328: lea rdx, [r8 + rdx]
    rdx = t209;

    // 0x18113f32f: mov r15, rcx
    r15 = v11637;

    // 0x18113f33c: mov r11, r12
    r11 = v11523;

    // 0x18113f33f: mov r10, r12
    r10 = v11523;

    // 0x18113f342: xor r11, r8
    r11 = v11641;

    // 0x18113f349: mov rcx, r11
    rcx = v11654;

    // 0x18113f350: mov r12, r11
    r12 = v11654;

    // 0x18113f357: shr r12, cl
    r12 = v11669;

    // 0x18113f35a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10882;

    // 0x18113f37d: mov rax, r12
    rax = v11725;

    // 0x18113f38d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v9367;

    // 0x18113f391: xor rdi, rdx
    rdi = t210;

    // 0x18113f394: imul rdi, rdx
    rdi = t211;

    // 0x18113f398: mov rcx, rdi
    rcx = v11772;

    // 0x18113f39b: shr rcx, 0x3c
    rcx = t212;

    // 0x18113f39f: mov r8, rdi
    r8 = v11772;

    // 0x18113f3a2: shr r8, 0x20
    r8 = t213;

    // 0x18113f3a6: shr r8, cl
    r8 = t214;

    // 0x18113f3b6: xor r8, rdi
    r8 = t215;

    // 0x18113f3b9: imul r8, rdx
    r8 = t216;

    // 0x18113f3bd: xor r8, qword ptr [rbp - 0x60]
    r8 = t217;

    // 0x18113f3c5: add r11, r13
    r11 = v11743;

    // 0x18113f3c8: mov r12, r8
    r12 = v11822;

    // 0x18113f3cf: sub r12, r11
    r12 = t218;

    // 0x18113f3dc: add r12, rax
    r12 = t219;

    // 0x18113f3df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10134;

    // 0x18113f3e3: imul r12, rcx
    r12 = t220;

    // 0x18113f3e7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11211;

    // 0x18113f3eb: add rdx, r8
    rdx = t221;

    // 0x18113f3ee: lea r14, [r11 + r12]
    r14 = t222;

    // 0x18113f3f2: mov rax, rdx
    rax = v11880;

    // 0x18113f3f5: sub rax, r14
    rax = t223;

    // 0x18113f402: add rdi, rax
    rdi = t224;

    // 0x18113f405: mov r8, qword ptr [rbp - 0x18]
    r8 = v10939;

    // 0x18113f409: and r8d, ecx
    r8 = t225;

    // 0x18113f40c: mov rax, rcx
    rax = v11872;

    // 0x18113f40f: and r8d, dword ptr [rbp - 0x10]
    r8 = t226;

    // 0x18113f418: and r8d, dword ptr [rbp - 0xbc]
    r8 = t227;

    // 0x18113f41f: add rdx, rsi
    rdx = t228;

    // 0x18113f426: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9473;

    // 0x18113f42a: and ecx, eax
    rcx = t229;

    // 0x18113f430: imul rdi, rcx
    rdi = t230;

    // 0x18113f438: add r14, rdi
    r14 = t231;

    // 0x18113f43b: mov rax, rdx
    rax = v11944;

    // 0x18113f43e: sub rax, r14
    rax = t232;

    // 0x18113f44b: mov r15, r10
    r15 = v11645;

    // 0x18113f44e: mov r9, r10
    r9 = v11645;

    // 0x18113f451: xor r9, rdx
    r9 = v12017;

    // 0x18113f458: mov rcx, r9
    rcx = v12030;

    // 0x18113f45f: mov r13, r9
    r13 = v12030;

    // 0x18113f473: add rdi, rax
    rdi = t233;

    // 0x18113f487: mov r9, r10
    r9 = v11645;

    // 0x18113f48a: xor r9, rdx
    r9 = v12080;

    // 0x18113f491: mov rcx, r9
    rcx = v12091;

    // 0x18113f498: mov rax, r9
    rax = v12091;

    // 0x18113f4b6: mov r9, r10
    r9 = v11645;

    // 0x18113f4b9: xor r9, rdx
    r9 = v12138;

    // 0x18113f4c0: mov rcx, r9
    rcx = v12149;

    // 0x18113f4c7: mov r10, r9
    r10 = v12149;

    // 0x18113f502: mov r9, r15
    r9 = v12019;

    // 0x18113f505: xor r9, rdx
    r9 = v12221;

    // 0x18113f50c: mov rcx, r9
    rcx = v12232;

    // 0x18113f513: mov r10, r9
    r10 = v12232;

    // 0x18113f534: mov rdx, r8
    rdx = v11937;

    // 0x18113f537: and edx, dword ptr [rbp - 0x1c]
    rdx = t234;

    // 0x18113f53a: and edx, dword ptr [rbp - 0x20]
    rdx = t235;

    // 0x18113f541: imul rdi, rdx
    rdi = t236;

    // 0x18113f545: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8858;

    // 0x18113f54b: mov r8, qword ptr [rbp - 0x58]
    r8 = v8819;

    // 0x18113f552: add r14, rdi
    r14 = t237;

    // 0x18113f55f: sub rdx, r14
    rdx = t238;

    // 0x18113f56a: imul rdx, r9
    rdx = v12344;

    // 0x18113f578: mov rbx, r9
    rbx = v12383;

    // 0x18113f585: xor r15, rax
    r15 = v12387;

    // 0x18113f58c: mov rcx, r15
    rcx = v12396;

    // 0x18113f593: mov r9, r15
    r9 = v12396;

    // 0x18113f5ac: sub r9, r12
    r9 = t239;

    // 0x18113f5af: sub r9, qword ptr [rbp - 0x40]
    r9 = t240;

    // 0x18113f5b3: sub r9, rdi
    r9 = t241;

    // 0x18113f5b6: sub r9, rdx
    r9 = t242;

    // 0x18113f5c3: add rax, r9
    rax = t243;

    // 0x18113f5c6: add r14, qword ptr [rbp - 0xe0]
    r14 = t244;

    // 0x18113f5cd: add r14, rdx
    r14 = t245;

    // 0x18113f5da: add rcx, r14
    rcx = t246;

    // 0x18113f5e1: mov r12, rbx
    r12 = v12425;

    // 0x18113f5e8: add rcx, rax
    rcx = v12518;

    // 0x18113f5f9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8871;

    // 0x18113f607: mov r13, r8
    r13 = v12325;

    // 0x18113f616: mov r9, rcx
    r9 = v12564;

    // 0x18113f619: add rax, rdx
    rax = v12566;

    // 0x18113f61c: mov r8, qword ptr [rbp - 0x68]
    r8 = v9473;

    // 0x18113f620: mov rsi, r8
    rsi = v12606;

    // 0x18113f631: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9819;

    // 0x18113f638: imul rdi, r10
    rdi = t247;

    // 0x18113f63c: mov rcx, rdx
    rcx = v12566;

    // 0x18113f63f: sub rcx, rsi
    rcx = v12622;

    // 0x18113f642: add rcx, rdi
    rcx = v12618;

    // 0x18113f645: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11481;

    // 0x18113f649: mov rdi, rbx
    rdi = v12640;

    // 0x18113f64c: imul rdi, rcx
    rdi = v12632;

    // 0x18113f650: add rsi, rdi
    rsi = v12644;

    // 0x18113f653: sub r10, rsi
    r10 = t248;

    // 0x18113f656: add r10, rdx
    r10 = v12656;

    // 0x18113f667: add rdx, rsi
    rdx = v12648;

    // 0x18113f66a: mov r9, r10
    r9 = v12664;

    // 0x18113f66d: mov r14, qword ptr [rbp - 0x28]
    r14 = v11696;

    // 0x18113f675: add rsi, r9
    rsi = v12648;

    // 0x18113f678: sub rax, rsi
    rax = t249;

    // 0x18113f67b: neg rsi
    rsi = t249;

    // 0x18113f67e: mov r15, qword ptr [rbp - 0x38]
    r15 = v10134;

    // 0x18113f682: imul rsi, r15
    rsi = t250;

    // 0x18113f686: lea r11, [r9 + rsi]
    r11 = v12720;

    // 0x18113f68a: add r9, rdi
    r9 = v12644;

    // 0x18113f68d: sub rcx, r9
    rcx = t251;

    // 0x18113f690: sub rax, rsi
    rax = t252;

    // 0x18113f693: sub rcx, rsi
    rcx = t253;

    // 0x18113f696: add rdx, r11
    rdx = t254;

    // 0x18113f699: mov rsi, r10
    rsi = v12664;

    // 0x18113f69c: sub rsi, r11
    rsi = t255;

    // 0x18113f69f: mov r9, qword ptr [rbp - 0x10]
    r9 = v11966;

    // 0x18113f6a3: imul rax, r9
    rax = t256;

    // 0x18113f6a7: add rdx, rax
    rdx = t257;

    // 0x18113f6aa: sub rcx, rax
    rcx = t258;

    // 0x18113f6ad: sub rsi, rax
    rsi = t259;

    // 0x18113f6b0: mov r10, qword ptr [rbp - 0x18]
    r10 = v12299;

    // 0x18113f6b4: imul rcx, r10
    rcx = t260;

    // 0x18113f6b8: add rdx, rcx
    rdx = t261;

    // 0x18113f6bb: sub rsi, rcx
    rsi = t262;

    // 0x18113f6be: mov rax, r12
    rax = v12530;

    // 0x18113f6c1: or rax, qword ptr [rbp - 0x60]
    rax = v12352;

    // 0x18113f6c5: imul rsi, rax
    rsi = v12820;

    // 0x18113f6c9: mov rdi, rax
    rdi = v12830;

    // 0x18113f6d0: add rsi, rdx
    rsi = t263;

    // 0x18113f6f4: add rax, qword ptr [rbp - 0x108]
    rax = t264;

    // 0x18113f705: mov r13, qword ptr [rbp - 0x70]
    r13 = v9367;

    // 0x18113f709: imul rcx, r13
    rcx = t265;

    // 0x18113f70d: mov r12, r8
    r12 = v12606;

    // 0x18113f710: mov rdx, r8
    rdx = v12606;

    // 0x18113f713: imul rdx, rax
    rdx = v12892;

    // 0x18113f717: add rcx, rdx
    rcx = t266;

    // 0x18113f71a: mov rsi, rbx
    rsi = v12640;

    // 0x18113f71d: or rsi, r14
    rsi = v12924;

    // 0x18113f720: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9510;

    // 0x18113f727: sub r8, rdx
    r8 = t267;

    // 0x18113f72a: imul rsi, r8
    rsi = v12935;

    // 0x18113f72e: sub rax, rdx
    rax = t268;

    // 0x18113f731: add rdx, rsi
    rdx = t269;

    // 0x18113f734: neg rdx
    rdx = t270;

    // 0x18113f737: imul rdx, r15
    rdx = t271;

    // 0x18113f73b: sub rax, rsi
    rax = t272;

    // 0x18113f73e: add rsi, rdx
    rsi = t273;

    // 0x18113f741: sub rax, rdx
    rax = t274;

    // 0x18113f744: add rcx, rsi
    rcx = t275;

    // 0x18113f747: mov rdx, r8
    rdx = v12935;

    // 0x18113f74a: sub rdx, rsi
    rdx = t276;

    // 0x18113f74d: imul rax, r9
    rax = t277;

    // 0x18113f751: add rcx, rax
    rcx = t278;

    // 0x18113f754: sub rdx, rax
    rdx = t279;

    // 0x18113f757: mov rbx, r10
    rbx = v12806;

    // 0x18113f75a: or rbx, rdi
    rbx = t280;

    // 0x18113f75d: imul rdx, rbx
    rdx = t281;

    // 0x18113f761: add rdx, rcx
    rdx = t282;

    // 0x18113f76b: mov r15, qword ptr [rbp - 0xb0]
    r15 = v9925;

    // 0x18113f772: mov r11, qword ptr [rbp - 0x100]
    r11 = v9832;

    // 0x18113f779: sub r15, r11
    r15 = t283;

    // 0x18113f77c: imul r12, r15
    r12 = v13073;

    // 0x18113f78a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8793;

    // 0x18113f791: mov rax, r9
    rax = v13087;

    // 0x18113f798: lea r14, [r12 + r11]
    r14 = t284;

    // 0x18113f79c: sub rax, r14
    rax = t285;

    // 0x18113f7a9: add rdi, rax
    rdi = t286;

    // 0x18113f7b6: mov rdx, r13
    rdx = v12902;

    // 0x18113f7b9: mov rsi, r13
    rsi = v12902;

    // 0x18113f7bc: xor rsi, r10
    rsi = t287;

    // 0x18113f7bf: imul rsi, r10
    rsi = t288;

    // 0x18113f7c3: mov rcx, rsi
    rcx = v13128;

    // 0x18113f7c6: shr rcx, 0x3c
    rcx = t289;

    // 0x18113f7ca: mov r13, rsi
    r13 = v13128;

    // 0x18113f7cd: shr r13, 0x20
    r13 = t290;

    // 0x18113f7d1: shr r13, cl
    r13 = t291;

    // 0x18113f7de: xor rdx, r8
    rdx = t292;

    // 0x18113f7e1: imul rdx, r8
    rdx = t293;

    // 0x18113f7e5: mov rcx, rdx
    rcx = v13166;

    // 0x18113f7e8: shr rcx, 0x3c
    rcx = t294;

    // 0x18113f7ec: mov rax, rdx
    rax = v13166;

    // 0x18113f7ef: shr rax, 0x20
    rax = t295;

    // 0x18113f7f3: shr rax, cl
    rax = t296;

    // 0x18113f7f6: xor r13, rsi
    r13 = t297;

    // 0x18113f7f9: imul r13, r10
    r13 = t298;

    // 0x18113f7fd: xor rax, rdx
    rax = t299;

    // 0x18113f800: imul rax, r8
    rax = t300;

    // 0x18113f804: xor rax, r13
    rax = t301;

    // 0x18113f811: xor rdx, rax
    rdx = t302;

    // 0x18113f81e: add rcx, rdx
    rcx = t303;

    // 0x18113f821: mov rax, rcx
    rax = v13235;

    // 0x18113f82e: and rax, r8
    rax = t304;

    // 0x18113f831: lea rdx, [rcx + r9]
    rdx = t305;

    // 0x18113f835: and rdx, r8
    rdx = t306;

    // 0x18113f838: imul rdi, qword ptr [rbp - 0x48]
    rdi = v13107;

    // 0x18113f83d: add r14, rdi
    r14 = t307;

    // 0x18113f844: shr rcx, 0x26
    rcx = t308;

    // 0x18113f84b: adc ecx, r9d
    rcx = t309;

    // 0x18113f84e: shl rcx, 0x26
    rcx = t310;

    // 0x18113f852: or rcx, rdx
    rcx = t311;

    // 0x18113f855: add rdi, r12
    rdi = t312;

    // 0x18113f858: neg rdi
    rdi = t313;

    // 0x18113f85b: mov rax, rdi
    rax = v13328;

    // 0x18113f85e: sub rax, r11
    rax = t314;

    // 0x18113f861: lea rdx, [rax + rcx]
    rdx = t315;

    // 0x18113f86f: imul rcx, rsi
    rcx = t316;

    // 0x18113f873: add rcx, rax
    rcx = t317;

    // 0x18113f876: mov r11, qword ptr [rbp - 0x28]
    r11 = v11696;

    // 0x18113f87e: add r14, rdx
    r14 = v13267;

    // 0x18113f881: sub rdi, rdx
    rdi = v13328;

    // 0x18113f884: sub rcx, rdx
    rcx = v13354;

    // 0x18113f887: mov rax, rdi
    rax = v13376;

    // 0x18113f88a: mov r9, qword ptr [rbp - 0x38]
    r9 = v10134;

    // 0x18113f88e: imul rax, r9
    rax = t318;

    // 0x18113f892: add r15, rdi
    r15 = t319;

    // 0x18113f895: sub r15, rax
    r15 = t320;

    // 0x18113f898: imul r15, qword ptr [rbp - 0x10]
    r15 = t321;

    // 0x18113f89d: sub rcx, rax
    rcx = t322;

    // 0x18113f8a0: add rax, r15
    rax = t323;

    // 0x18113f8a3: sub rcx, r15
    rcx = t324;

    // 0x18113f8a6: add r14, rax
    r14 = t325;

    // 0x18113f8a9: sub rdi, rax
    rdi = t326;

    // 0x18113f8ac: mov r15, qword ptr [rbp - 0x18]
    r15 = v12299;

    // 0x18113f8b0: imul rcx, r15
    rcx = t327;

    // 0x18113f8b4: add r14, rcx
    r14 = t328;

    // 0x18113f8b7: sub rdi, rcx
    rdi = t329;

    // 0x18113f8ba: mov r13, qword ptr [rbp - 0x40]
    r13 = v12830;

    // 0x18113f8be: imul rdi, r13
    rdi = v13474;

    // 0x18113f8c2: add rdi, r14
    rdi = t330;

    // 0x18113f8c5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9845;

    // 0x18113f8cc: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9910;

    // 0x18113f8d3: sub rsi, rdx
    rsi = t331;

    // 0x18113f8d6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8819;

    // 0x18113f8e0: mov r10, qword ptr [rbp - 0x98]
    r10 = v8871;

    // 0x18113f8e7: mov rax, r10
    rax = v13525;

    // 0x18113f8ed: mov rcx, rsi
    rcx = v13500;

    // 0x18113f8f0: imul rcx, r13
    rcx = v13536;

    // 0x18113f8f4: add rcx, rdx
    rcx = t332;

    // 0x18113f8f7: mov rsi, rcx
    rsi = v13542;

    // 0x18113f8fa: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9925;

    // 0x18113f901: sub r8, rax
    r8 = v13552;

    // 0x18113f906: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9338;

    // 0x18113f90d: or rdx, qword ptr [rbp - 0x148]
    rdx = v9224;

    // 0x18113f914: mov r12, qword ptr [rbp - 0x110]
    r12 = v8688;

    // 0x18113f91b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12543;

    // 0x18113f923: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12854;

    // 0x18113f92f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13050;

    // 0x18113f94e: mov dl, byte ptr [rbp - 1]
    rdx = t333;

    // 0x18113f951: or dl, byte ptr [rbp - 2]
    rdx = t334;

    // 0x18113f954: or dl, byte ptr [rbp - 3]
    rdx = t335;

    // 0x18113f95d: or dl, sil
    rdx = t335;

    // 0x18113f960: mov edi, edx
    rdi = t336;

    // 0x18113f965: or edx, r9d
    rdx = t158;

    // 0x18113f968: or esi, edx
    rsi = t158;

    // 0x18113f96a: or dil, cl
    rdi = t337;

    // 0x18113f96d: or esi, ecx
    rsi = t158;

    // 0x18113f96f: mov r14, qword ptr [rbp - 0x48]
    r14 = v11481;

    // 0x18113f973: or esi, r14d
    rsi = t338;

    // 0x18113f976: movzx ecx, dil
    rcx = t339;

    // 0x18113f97a: and ecx, esi
    rcx = t340;

    // 0x18113f97c: or rbx, rcx
    rbx = t341;

    // 0x18113f97f: or rcx, r15
    rcx = t342;

    // 0x18113f982: imul rcx, r8
    rcx = t343;

    // 0x18113f986: mov rdx, qword ptr [rbp - 0x128]
    rdx = v9871;

    // 0x18113f98d: sub rdx, rax
    rdx = v13741;

    // 0x18113f990: sub rdx, rcx
    rdx = t344;

    // 0x18113f993: add rcx, rax
    rcx = v13737;

    // 0x18113f996: imul rdx, r13
    rdx = v13751;

    // 0x18113f99a: add rdx, rcx
    rdx = t345;

    // 0x18113f9a5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8806;

    // 0x18113f9ac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9367;

    // 0x18113f9b0: sub rcx, rdx
    rcx = t346;

    // 0x18113f9b3: imul rcx, rbx
    rcx = t347;

    // 0x18113f9b7: add rcx, rdx
    rcx = t348;

    // 0x18113f9c2: sub r10, rax
    r10 = v13525;

    // 0x18113f9c9: add r10, rax
    r10 = v13529;

    // 0x18113f9de: mov r10, qword ptr [rbp - 0x130]
    r10 = v9897;

    // 0x18113f9ed: mov r9, qword ptr [rbp - 0x138]
    r9 = v9884;

    // 0x18113f9f7: mov eax, dword ptr [rbp - 0xc4]
    rax = t349;

    // 0x18113f9fd: and al, byte ptr [rbp - 0xc8]
    rax = t350;

    // 0x18113fa03: movzx eax, al
    rax = t351;

    // 0x18113fa06: and eax, dword ptr [rbp - 0xcc]
    rax = t352;

    // 0x18113fa19: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9120;

    // 0x18113fa20: and edx, eax
    rdx = t353;

    // 0x18113fa22: and edx, edi
    rdx = t354;

    // 0x18113fa24: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12352;

    // 0x18113fa28: or rdi, r11
    rdi = v13933;

    // 0x18113fa2b: or rdi, qword ptr [rbp - 0x78]
    rdi = v13935;

    // 0x18113fa2f: or rdi, rax
    rdi = t355;

    // 0x18113fa32: and eax, dword ptr [rbp - 0xc0]
    rax = t356;

    // 0x18113fa38: and eax, r8d
    rax = t357;

    // 0x18113fa3b: and eax, dword ptr [rbp - 0x20]
    rax = t358;

    // 0x18113fa3e: or rdi, rdx
    rdi = t359;

    // 0x18113fa41: or rdi, rax
    rdi = t360;

    // 0x18113fa44: mov rax, rdi
    rax = v13987;

    // 0x18113fa47: mov r8, rdi
    r8 = v13987;

    // 0x18113fa4a: mul r10
    rax = t361;
    rdx = t362;

    // 0x18113fa4d: mov rdi, r9
    rdi = v13874;

    // 0x18113fa50: imul rdi, r8
    rdi = t363;

    // 0x18113fa54: add rdx, rdi
    rdx = t364;

    // 0x18113fa57: add rax, rcx
    rax = t365;

    // 0x18113fa5a: adc rdx, rsi
    rdx = t366;

    // 0x18113fa7e: imul rcx, r14
    rcx = v14057;

    // 0x18113fa82: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11725;

    // 0x18113fa9d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11822;

    // 0x18113faa1: sub rdx, rcx
    rdx = t367;

    // 0x18113faa4: sub rdx, rax
    rdx = v14095;

    // 0x18113fab1: add rdx, r8
    rdx = t368;

    // 0x18113fab4: add rax, rcx
    rax = v14065;

    // 0x18113fab7: mov r9, qword ptr [rbp - 0x38]
    r9 = v10134;

    // 0x18113fabb: imul rdx, r9
    rdx = t369;

    // 0x18113fabf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11944;

    // 0x18113fac3: sub rcx, rax
    rcx = t370;

    // 0x18113fac6: sub rcx, rdx
    rcx = t371;

    // 0x18113fac9: mov r8, rdx
    r8 = v14131;

    // 0x18113facc: mov rdx, rcx
    rdx = v14145;

    // 0x18113fad9: add rcx, rdx
    rcx = t372;

    // 0x18113fae3: add rax, r8
    rax = t373;

    // 0x18113faf0: add rdx, rax
    rdx = t374;

    // 0x18113faf3: imul rcx, r15
    rcx = t375;

    // 0x18113faf7: add rdx, rcx
    rdx = t376;

    // 0x18113fb0c: imul rdx, qword ptr [rbp - 0x68]
    rdx = v14216;

    // 0x18113fb1f: imul rax, r14
    rax = v14224;

    // 0x18113fb37: sub rdx, rsi
    rdx = v14230;

    // 0x18113fb3a: mov rdi, rdx
    rdi = v14252;

    // 0x18113fb3d: imul rdi, r9
    rdi = t377;

    // 0x18113fb41: sub rdx, rdi
    rdx = t378;

    // 0x18113fb4e: add r8, rdx
    r8 = t379;

    // 0x18113fb51: imul r8, qword ptr [rbp - 0x10]
    r8 = t380;

    // 0x18113fb56: sub rdx, r8
    rdx = t381;

    // 0x18113fb59: mov r9, r8
    r9 = v14284;

    // 0x18113fb5c: add rcx, rdx
    rcx = t382;

    // 0x18113fb5f: imul rcx, r15
    rcx = t383;

    // 0x18113fb63: sub rdx, rcx
    rdx = t384;

    // 0x18113fb70: add r8, rdx
    r8 = t385;

    // 0x18113fb73: imul r8, r13
    r8 = v14320;

    // 0x18113fb7e: add rax, rsi
    rax = v14332;

    // 0x18113fb81: add rax, rdi
    rax = t386;

    // 0x18113fb84: add rax, r9
    rax = t387;

    // 0x18113fb87: add rax, rcx
    rax = t388;

    // 0x18113fb8a: add rax, r8
    rax = t389;

    // 0x18113fb97: add rcx, rax
    rcx = t390;

    // 0x18113fb9a: add rcx, qword ptr [rbp - 0x30]
    rcx = t391;

    // 0x18113fba5: pop rbp
    rbp = v7871;

    // 0x18040c32a: mov rsp, r12
    rsp = v13578;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13593;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13606;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13488;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13550;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13771;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13806;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = t119;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13837;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t392;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18040c33a: ret
    rsp = 0x7fff001ff160;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t400;
    *(uint8_t*)0x7fff001fee7e = t401;
    *(uint8_t*)0x7fff001fee7d = t402;
    *(uint8_t*)0x7fff001fee7c = t403;
    *(uint8_t*)0x7fff001fee7b = t404;
    *(uint8_t*)0x7fff001fee7a = t405;
    *(uint8_t*)0x7fff001fee79 = t406;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t414;
    *(uint8_t*)0x7fff001feebe = t415;
    *(uint8_t*)0x7fff001feebd = t416;
    *(uint8_t*)0x7fff001feebc = t417;
    *(uint8_t*)0x7fff001feebb = t418;
    *(uint8_t*)0x7fff001feeba = t419;
    *(uint8_t*)0x7fff001feeb9 = t420;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t421;
    *(uint8_t*)0x7fff001feec6 = t422;
    *(uint8_t*)0x7fff001feec5 = t423;
    *(uint8_t*)0x7fff001feec4 = t424;
    *(uint8_t*)0x7fff001feec3 = t425;
    *(uint8_t*)0x7fff001feec2 = t426;
    *(uint8_t*)0x7fff001feec1 = t427;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t428;
    *(uint8_t*)0x7fff001feee6 = t429;
    *(uint8_t*)0x7fff001feee5 = t430;
    *(uint8_t*)0x7fff001feee4 = t431;
    *(uint8_t*)0x7fff001feee3 = t432;
    *(uint8_t*)0x7fff001feee2 = t433;
    *(uint8_t*)0x7fff001feee1 = t434;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t435;
    *(uint8_t*)0x7fff001feefe = t436;
    *(uint8_t*)0x7fff001feefd = t437;
    *(uint8_t*)0x7fff001feefc = t438;
    *(uint8_t*)0x7fff001feefb = t439;
    *(uint8_t*)0x7fff001feefa = t440;
    *(uint8_t*)0x7fff001feef9 = t441;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t442;
    *(uint8_t*)0x7fff001fef0e = t443;
    *(uint8_t*)0x7fff001fef0d = t444;
    *(uint8_t*)0x7fff001fef0c = t445;
    *(uint8_t*)0x7fff001fef0b = t446;
    *(uint8_t*)0x7fff001fef0a = t447;
    *(uint8_t*)0x7fff001fef09 = t448;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t449;
    *(uint8_t*)0x7fff001fef36 = t450;
    *(uint8_t*)0x7fff001fef35 = t451;
    *(uint8_t*)0x7fff001fef34 = t452;
    *(uint8_t*)0x7fff001fef33 = t453;
    *(uint8_t*)0x7fff001fef32 = t454;
    *(uint8_t*)0x7fff001fef31 = t455;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t456;
    *(uint8_t*)0x7fff001fef66 = t457;
    *(uint8_t*)0x7fff001fef65 = t458;
    *(uint8_t*)0x7fff001fef64 = t459;
    *(uint8_t*)0x7fff001fef63 = t460;
    *(uint8_t*)0x7fff001fef62 = t461;
    *(uint8_t*)0x7fff001fef61 = t462;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t463;
    *(uint8_t*)0x7fff001fef7e = t464;
    *(uint8_t*)0x7fff001fef7d = t465;
    *(uint8_t*)0x7fff001fef7c = t466;
    *(uint8_t*)0x7fff001fef7b = t467;
    *(uint8_t*)0x7fff001fef7a = t468;
    *(uint8_t*)0x7fff001fef79 = t469;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t470;
    *(uint8_t*)0x7fff001fefbe = t471;
    *(uint8_t*)0x7fff001fefbd = t472;
    *(uint8_t*)0x7fff001fefbc = t473;
    *(uint8_t*)0x7fff001fefbb = t474;
    *(uint8_t*)0x7fff001fefba = t475;
    *(uint8_t*)0x7fff001fefb9 = t476;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180397cfa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021c858: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021c869: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18171fecf: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18171feea: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x18171fef1: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x18171ff16: cmp r14, rax
    *(bytes<0>*)<sym> = 0x78a223d65dbe52ad;

    // 0x18171ff1d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2846;

    // 0x18171ff30: cmp r14, rax
    *(bytes<0>*)<sym> = 0x78a223d65dbe52ae;

    // 0x18171ff3a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2876;

    // 0x18171ff82: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x18171ff92: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x47023f54bb157663;

    // 0x18171ffa6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x47023f54bb157664;

    // 0x18171ffb0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3007;

    // 0x181720026: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t477;
    *(uint8_t*)0x7fff001fedbe = t478;
    *(uint8_t*)0x7fff001fedbd = t479;
    *(uint8_t*)0x7fff001fedbc = t480;
    *(uint8_t*)0x7fff001fedbb = t481;
    *(uint8_t*)0x7fff001fedba = t482;
    *(uint8_t*)0x7fff001fedb9 = t483;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x18172004f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t484;
    *(uint8_t*)0x7fff001fee06 = t485;
    *(uint8_t*)0x7fff001fee05 = t486;
    *(uint8_t*)0x7fff001fee04 = t487;
    *(uint8_t*)0x7fff001fee03 = t488;
    *(uint8_t*)0x7fff001fee02 = t489;
    *(uint8_t*)0x7fff001fee01 = t490;
    *(uint64_t*)0x7fff001fee00 = v3109;

    // 0x1817200af: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3314;

    // 0x1817200bf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x342c2a676f9ab4fe;

    // 0x181720149: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t491;
    *(uint8_t*)0x7fff001fed76 = t492;
    *(uint8_t*)0x7fff001fed75 = t493;
    *(uint8_t*)0x7fff001fed74 = t494;
    *(uint8_t*)0x7fff001fed73 = t495;
    *(uint8_t*)0x7fff001fed72 = t496;
    *(uint8_t*)0x7fff001fed71 = t497;
    *(uint64_t*)0x7fff001fed70 = v3353;

    // 0x181720172: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t498;
    *(uint8_t*)0x7fff001fecd6 = t499;
    *(uint8_t*)0x7fff001fecd5 = t500;
    *(uint8_t*)0x7fff001fecd4 = t501;
    *(uint8_t*)0x7fff001fecd3 = t502;
    *(uint8_t*)0x7fff001fecd2 = t503;
    *(uint8_t*)0x7fff001fecd1 = t504;
    *(uint64_t*)0x7fff001fecd0 = v3453;

    // 0x18172018c: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1817201d8: cmp r11, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x1817201e9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3672;

    // 0x1817201f8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3694;

    // 0x181720202: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3709;

    // 0x18172020c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3729;

    // 0x181720240: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t506;
    *(uint8_t*)0x7fff001fecee = t507;
    *(uint8_t*)0x7fff001feced = t508;
    *(uint8_t*)0x7fff001fecec = t509;
    *(uint8_t*)0x7fff001feceb = t510;
    *(uint8_t*)0x7fff001fecea = t511;
    *(uint8_t*)0x7fff001fece9 = t512;
    *(uint64_t*)0x7fff001fece8 = v3786;

    // 0x18172024a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xab;
    *(uint8_t*)0x7fff001fed66 = 0x2a;
    *(uint8_t*)0x7fff001fed65 = 0xf8;
    *(uint8_t*)0x7fff001fed64 = 0x81;
    *(uint8_t*)0x7fff001fed63 = 0xa6;
    *(uint8_t*)0x7fff001fed62 = 0xc;
    *(uint8_t*)0x7fff001fed61 = 0x4e;
    *(uint64_t*)0x7fff001fed60 = v3801;

    // 0x181720255: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t513;
    *(uint8_t*)0x7fff001fecfe = t514;
    *(uint8_t*)0x7fff001fecfd = t515;
    *(uint8_t*)0x7fff001fecfc = t516;
    *(uint8_t*)0x7fff001fecfb = t517;
    *(uint8_t*)0x7fff001fecfa = t518;
    *(uint8_t*)0x7fff001fecf9 = t519;
    *(uint64_t*)0x7fff001fecf8 = v3814;

    // 0x181720260: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v3827;

    // 0x18172026b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t520;
    *(uint8_t*)0x7fff001fecf6 = t521;
    *(uint8_t*)0x7fff001fecf5 = t522;
    *(uint8_t*)0x7fff001fecf4 = t523;
    *(uint8_t*)0x7fff001fecf3 = t524;
    *(uint8_t*)0x7fff001fecf2 = t525;
    *(uint8_t*)0x7fff001fecf1 = t526;
    *(uint64_t*)0x7fff001fecf0 = v3840;

    // 0x181720279: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t527;
    *(uint8_t*)0x7fff001fecde = t528;
    *(uint8_t*)0x7fff001fecdd = t529;
    *(uint8_t*)0x7fff001fecdc = t530;
    *(uint8_t*)0x7fff001fecdb = t531;
    *(uint8_t*)0x7fff001fecda = t532;
    *(uint8_t*)0x7fff001fecd9 = t533;
    *(uint64_t*)0x7fff001fecd8 = v3853;

    // 0x181720287: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t534;
    *(uint8_t*)0x7fff001fecce = t535;
    *(uint8_t*)0x7fff001feccd = t536;
    *(uint8_t*)0x7fff001feccc = t537;
    *(uint8_t*)0x7fff001feccb = t538;
    *(uint8_t*)0x7fff001fecca = t539;
    *(uint8_t*)0x7fff001fecc9 = t540;
    *(uint64_t*)0x7fff001fecc8 = v3866;

    // 0x181720295: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t541;
    *(uint8_t*)0x7fff001fede6 = t542;
    *(uint8_t*)0x7fff001fede5 = t543;
    *(uint8_t*)0x7fff001fede4 = t544;
    *(uint8_t*)0x7fff001fede3 = t545;
    *(uint8_t*)0x7fff001fede2 = t546;
    *(uint8_t*)0x7fff001fede1 = t547;
    *(uint64_t*)0x7fff001fede0 = v3879;

    // 0x1817202a0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3892;

    // 0x1817202ab: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t548;
    *(uint8_t*)0x7fff001fecc6 = t549;
    *(uint8_t*)0x7fff001fecc5 = t550;
    *(uint8_t*)0x7fff001fecc4 = t551;
    *(uint8_t*)0x7fff001fecc3 = t552;
    *(uint8_t*)0x7fff001fecc2 = t553;
    *(uint8_t*)0x7fff001fecc1 = t554;
    *(uint64_t*)0x7fff001fecc0 = v3905;

    // 0x1817202b9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3918;

    // 0x1817202c7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3931;

    // 0x1817202d5: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3944;

    // 0x1817202e3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t555;
    *(uint8_t*)0x7fff001fed6e = t556;
    *(uint8_t*)0x7fff001fed6d = t557;
    *(uint8_t*)0x7fff001fed6c = t558;
    *(uint8_t*)0x7fff001fed6b = t559;
    *(uint8_t*)0x7fff001fed6a = t560;
    *(uint8_t*)0x7fff001fed69 = t561;
    *(uint64_t*)0x7fff001fed68 = v3957;

    // 0x1817202f8: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001ff0f8 = v3972;

    // 0x18172037b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4093;

    // 0x1817203ba: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4157;

    // 0x1817203f9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4221;

    // 0x181720438: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4285;

    // 0x181720571: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4635;

    // 0x181720660: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4758;

    // 0x1817206d7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x68a4446758727e72;

    // 0x1817206e8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5066;

    // 0x181720730: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5136;

    // 0x181720791: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5246;

    // 0x1817207a8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8c7e4df004e79d6e;

    // 0x1817207c0: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5166;

    // 0x1817207ec: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5270;

    // 0x1817207fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa80f5530c91196b5;

    // 0x181720804: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x181720847: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8120508eac654ca;

    // 0x18172085c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5491;

    // 0x181720871: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5506;

    // 0x18172087e: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x18172088e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x15;
    *(uint8_t*)0x7fff001fedfe = 0xaa;
    *(uint8_t*)0x7fff001fedfd = 0x78;
    *(uint8_t*)0x7fff001fedfc = 0x7b;
    *(uint8_t*)0x7fff001fedfb = 0x32;
    *(uint8_t*)0x7fff001fedfa = 0xb6;
    *(uint8_t*)0x7fff001fedf9 = 0x6d;
    *(uint64_t*)0x7fff001fedf8 = v5215;

    // 0x1817208bb: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5590;

    // 0x1817208d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5619;

    // 0x181720903: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5663;

    // 0x18172091f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5708;

    // 0x181720931: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5741;

    // 0x181720935: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5261;

    // 0x181720942: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5574;

    // 0x181720946: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5774;

    // 0x181720981: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5833;

    // 0x1817209b9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x2f;
    *(uint8_t*)0x7fff001fee0e = 0x4a;
    *(uint8_t*)0x7fff001fee0d = 0xd2;
    *(uint8_t*)0x7fff001fee0c = 0xcd;
    *(uint8_t*)0x7fff001fee0b = 0xfa;
    *(uint8_t*)0x7fff001fee0a = 0x15;
    *(uint8_t*)0x7fff001fee09 = 0xc9;
    *(uint64_t*)0x7fff001fee08 = v5913;

    // 0x1817209ce: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5935;

    // 0x181720a93: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t562;
    *(uint8_t*)0x7fff001fee06 = t563;
    *(uint8_t*)0x7fff001fee05 = t564;
    *(uint8_t*)0x7fff001fee04 = t565;
    *(uint8_t*)0x7fff001fee03 = t566;
    *(uint8_t*)0x7fff001fee02 = t567;
    *(uint8_t*)0x7fff001fee01 = t568;
    *(uint64_t*)0x7fff001fee00 = v6167;

    // 0x181720ae7: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6285;

    // 0x181720b0b: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v6285;

    // 0x181720b0e: mov qword ptr [rcx + 8], rax
    *(uint64_t*)0x7fff001fee48 = v6320;

    // 0x181720b19: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t569;
    *(uint8_t*)0x7fff001fee7e = t570;
    *(uint8_t*)0x7fff001fee7d = t571;
    *(uint8_t*)0x7fff001fee7c = t572;
    *(uint8_t*)0x7fff001fee7b = t573;
    *(uint8_t*)0x7fff001fee7a = t574;
    *(uint8_t*)0x7fff001fee79 = t575;
    *(uint64_t*)0x7fff001fee78 = v6352;

    // 0x181720b3b: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6064;

    // 0x181720b7b: mov qword ptr [rdi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t576;
    *(uint8_t*)0x7fff001feebe = t577;
    *(uint8_t*)0x7fff001feebd = t578;
    *(uint8_t*)0x7fff001feebc = t579;
    *(uint8_t*)0x7fff001feebb = t580;
    *(uint8_t*)0x7fff001feeba = t581;
    *(uint8_t*)0x7fff001feeb9 = t582;
    *(uint64_t*)0x7fff001feeb8 = v6486;

    // 0x181720c6f: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t583;
    *(uint8_t*)0x7fff001feec6 = t584;
    *(uint8_t*)0x7fff001feec5 = t585;
    *(uint8_t*)0x7fff001feec4 = t586;
    *(uint8_t*)0x7fff001feec3 = t587;
    *(uint8_t*)0x7fff001feec2 = t588;
    *(uint8_t*)0x7fff001feec1 = t589;
    *(uint64_t*)0x7fff001feec0 = v6764;

    // 0x181720c7a: mov qword ptr [r13 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v6783;

    // 0x181720caf: mov qword ptr [r13 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t590;
    *(uint8_t*)0x7fff001fef0e = t591;
    *(uint8_t*)0x7fff001fef0d = t592;
    *(uint8_t*)0x7fff001fef0c = t593;
    *(uint8_t*)0x7fff001fef0b = t594;
    *(uint8_t*)0x7fff001fef0a = t595;
    *(uint8_t*)0x7fff001fef09 = t596;
    *(uint64_t*)0x7fff001fef08 = v6828;

    // 0x181720cce: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6857;

    // 0x181720ced: mov qword ptr [r13 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v6890;

    // 0x181720d13: mov qword ptr [r13 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v6927;

    // 0x181720deb: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7066;

    // 0x181720df3: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v7221;

    // 0x181720dfb: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v7229;

    // 0x181720e1f: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x181720e6e: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t598;
    *(uint8_t*)0x7fff001fefb6 = t599;
    *(uint8_t*)0x7fff001fefb5 = t600;
    *(uint8_t*)0x7fff001fefb4 = t601;
    *(uint8_t*)0x7fff001fefb3 = t602;
    *(uint8_t*)0x7fff001fefb2 = t603;
    *(uint8_t*)0x7fff001fefb1 = t604;
    *(uint64_t*)0x7fff001fefb0 = v7391;

    // 0x181720e8a: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7426;

    // 0x181720f10: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7591;

    // 0x181720f33: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7621;

    // 0x181720f53: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7652;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7875;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t605;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v7435;
    *(uint8_t*)0x7fff001ff116 = v7436;
    *(uint8_t*)0x7fff001ff115 = v7437;
    *(uint8_t*)0x7fff001ff114 = v7438;
    *(uint8_t*)0x7fff001ff113 = v7439;
    *(uint8_t*)0x7fff001ff112 = v7440;
    *(uint8_t*)0x7fff001ff111 = v7441;
    *(uint8_t*)0x7fff001ff10f = v7400;
    *(uint8_t*)0x7fff001ff10e = v7401;
    *(uint8_t*)0x7fff001ff10d = v7402;
    *(uint8_t*)0x7fff001ff10c = v7403;
    *(uint8_t*)0x7fff001ff10b = v7404;
    *(uint8_t*)0x7fff001ff10a = v7405;
    *(uint8_t*)0x7fff001ff109 = v7406;
    *(uint128_t*)0x7fff001ff108 = v7961;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v6833;
    *(uint8_t*)0x7fff001ff066 = v6834;
    *(uint8_t*)0x7fff001ff065 = v6835;
    *(uint8_t*)0x7fff001ff064 = v6836;
    *(uint8_t*)0x7fff001ff063 = v6837;
    *(uint8_t*)0x7fff001ff062 = v6838;
    *(uint8_t*)0x7fff001ff061 = v6839;
    *(uint8_t*)0x7fff001ff05f = v2401;
    *(uint8_t*)0x7fff001ff05e = v2402;
    *(uint8_t*)0x7fff001ff05d = v2403;
    *(uint8_t*)0x7fff001ff05c = v2404;
    *(uint8_t*)0x7fff001ff05b = v2405;
    *(uint8_t*)0x7fff001ff05a = v2406;
    *(uint8_t*)0x7fff001ff059 = v2407;
    *(uint128_t*)0x7fff001ff058 = v8292;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t607;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2365;
    *(uint8_t*)0x7fff001ff046 = v2366;
    *(uint8_t*)0x7fff001ff045 = v2367;
    *(uint8_t*)0x7fff001ff044 = v2368;
    *(uint8_t*)0x7fff001ff043 = v2369;
    *(uint8_t*)0x7fff001ff042 = v2370;
    *(uint8_t*)0x7fff001ff041 = v2371;
    *(uint8_t*)0x7fff001ff040 = v2372;
    *(uint8_t*)0x7fff001ff03f = v2346;
    *(uint8_t*)0x7fff001ff03e = v2347;
    *(uint8_t*)0x7fff001ff03d = v2348;
    *(uint8_t*)0x7fff001ff03c = v2349;
    *(uint8_t*)0x7fff001ff03b = v2350;
    *(uint8_t*)0x7fff001ff03a = v2351;
    *(uint8_t*)0x7fff001ff039 = v2352;
    *(uint128_t*)0x7fff001ff038 = v8353;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t608;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2316;
    *(uint8_t*)0x7fff001ff026 = v2317;
    *(uint8_t*)0x7fff001ff025 = v2318;
    *(uint8_t*)0x7fff001ff024 = v2319;
    *(uint8_t*)0x7fff001ff023 = v2320;
    *(uint8_t*)0x7fff001ff022 = v2321;
    *(uint8_t*)0x7fff001ff021 = v2322;
    *(uint8_t*)0x7fff001ff020 = v2323;
    *(uint8_t*)0x7fff001ff01f = v6773;
    *(uint8_t*)0x7fff001ff01e = v6774;
    *(uint8_t*)0x7fff001ff01d = v6775;
    *(uint8_t*)0x7fff001ff01c = v6776;
    *(uint8_t*)0x7fff001ff01b = v6777;
    *(uint8_t*)0x7fff001ff01a = v6778;
    *(uint8_t*)0x7fff001ff019 = v6779;
    *(uint128_t*)0x7fff001ff018 = v8414;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t609;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v6495;
    *(uint8_t*)0x7fff001ff016 = v6496;
    *(uint8_t*)0x7fff001ff015 = v6497;
    *(uint8_t*)0x7fff001ff014 = v6498;
    *(uint8_t*)0x7fff001ff013 = v6499;
    *(uint8_t*)0x7fff001ff012 = v6500;
    *(uint8_t*)0x7fff001ff011 = v6501;
    *(uint8_t*)0x7fff001ff00f = v2275;
    *(uint8_t*)0x7fff001ff00e = v2276;
    *(uint8_t*)0x7fff001ff00d = v2277;
    *(uint8_t*)0x7fff001ff00c = v2278;
    *(uint8_t*)0x7fff001ff00b = v2279;
    *(uint8_t*)0x7fff001ff00a = v2280;
    *(uint8_t*)0x7fff001ff009 = v2281;
    *(uint128_t*)0x7fff001ff008 = v8445;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x7f;
    *(uint8_t*)0x7fff001fefea = 0xff;
    *(uint8_t*)0x7fff001fefe9 = 0xb6;
    *(uint128_t*)0x7fff001fefe8 = 0x17fffb669;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t610;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v6355;
    *(uint8_t*)0x7fff001fefd6 = v6356;
    *(uint8_t*)0x7fff001fefd5 = v6357;
    *(uint8_t*)0x7fff001fefd4 = v6358;
    *(uint8_t*)0x7fff001fefd3 = v6359;
    *(uint8_t*)0x7fff001fefd2 = v6360;
    *(uint8_t*)0x7fff001fefd1 = v6361;
    *(uint8_t*)0x7fff001fefcf = v2146;
    *(uint8_t*)0x7fff001fefce = v2147;
    *(uint8_t*)0x7fff001fefcd = v2148;
    *(uint8_t*)0x7fff001fefcc = v2149;
    *(uint8_t*)0x7fff001fefcb = v2150;
    *(uint8_t*)0x7fff001fefca = v2151;
    *(uint8_t*)0x7fff001fefc9 = v2152;
    *(uint128_t*)0x7fff001fefc8 = v8566;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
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
    *(uint128_t*)0x7fff001fefa8 = 0x2;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x493fdf5afe74dc37;

    // 0x18010f802: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef98 = v8711;

    // 0x18010f813: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff13f = 0xfd;
    *(uint8_t*)0x7fff001ff13e = 0x2a;
    *(uint8_t*)0x7fff001ff13d = 0x32;
    *(uint8_t*)0x7fff001ff13c = 0x13;
    *(uint8_t*)0x7fff001ff13b = 0xc6;
    *(uint8_t*)0x7fff001ff13a = 0x29;
    *(uint8_t*)0x7fff001ff139 = 0x4b;
    *(uint64_t*)0x7fff001ff138 = v8732;

    // 0x18113e9a0: push rbp
    *(uint8_t*)0x7fff001fef87 = t611;
    *(uint8_t*)0x7fff001fef86 = t612;
    *(uint8_t*)0x7fff001fef85 = t613;
    *(uint8_t*)0x7fff001fef84 = t614;
    *(uint8_t*)0x7fff001fef83 = t615;
    *(uint8_t*)0x7fff001fef82 = t616;
    *(uint8_t*)0x7fff001fef81 = t617;
    *(uint64_t*)0x7fff001fef80 = v7871;

    // 0x18113e9b3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xf0;
    *(uint64_t*)0x7fff001feee0 = v8793;

    // 0x18113e9c2: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8806;

    // 0x18113e9ea: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x10a1130af21a1c84;

    // 0x18113e9ed: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001fef2f = 0xfd;
    *(uint8_t*)0x7fff001fef2e = 0x2a;
    *(uint8_t*)0x7fff001fef2d = 0x32;
    *(uint8_t*)0x7fff001fef2c = 0x13;
    *(uint8_t*)0x7fff001fef2b = 0xc6;
    *(uint8_t*)0x7fff001fef2a = 0x29;
    *(uint8_t*)0x7fff001fef29 = 0x4b;
    *(uint64_t*)0x7fff001fef28 = v8819;

    // 0x18113e9f4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fef50 = v8858;

    // 0x18113ea00: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v8871;

    // 0x18113ea11: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fef68 = v8886;

    // 0x18113eabf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113eac6: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint32_t*)0x7fff001feeb0 = 0x0;

    // 0x18113ead2: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v9120;

    // 0x18113eae6: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fef70 = v9031;

    // 0x18113eb0c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fef30 = v9023;

    // 0x18113eb1f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v9224;

    // 0x18113eb2c: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint32_t*)0x7fff001feeac = 0x1;

    // 0x18113eb67: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint32_t*)0x7fff001fef60 = 0x1;

    // 0x18113eb7c: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v9338;

    // 0x18113eb88: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint32_t*)0x7fff001fef64 = 0x1;

    // 0x18113ebf0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9473;

    // 0x18113ec02: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fee7f = t618;
    *(uint8_t*)0x7fff001fee7e = t619;
    *(uint8_t*)0x7fff001fee7d = t620;
    *(uint8_t*)0x7fff001fee7c = t621;
    *(uint8_t*)0x7fff001fee7b = t622;
    *(uint8_t*)0x7fff001fee7a = t623;
    *(uint8_t*)0x7fff001fee79 = t624;
    *(uint64_t*)0x7fff001fee78 = v9493;

    // 0x18113ec11: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001feecf = t625;
    *(uint8_t*)0x7fff001feece = t626;
    *(uint8_t*)0x7fff001feecd = t627;
    *(uint8_t*)0x7fff001feecc = t628;
    *(uint8_t*)0x7fff001feecb = t629;
    *(uint8_t*)0x7fff001feeca = t630;
    *(uint8_t*)0x7fff001feec9 = t631;
    *(uint64_t*)0x7fff001feec8 = v9510;

    // 0x18113ec2e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fee2f = 0xc5;
    *(uint8_t*)0x7fff001fee2e = 0x4d;
    *(uint8_t*)0x7fff001fee2d = 0x54;
    *(uint8_t*)0x7fff001fee2c = 0xd;
    *(uint8_t*)0x7fff001fee2b = 0x5e;
    *(uint8_t*)0x7fff001fee2a = 0xdc;
    *(uint8_t*)0x7fff001fee29 = 0x14;
    *(uint64_t*)0x7fff001fee28 = v9537;

    // 0x18113ec70: cmp r8, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x18113ec76: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = t633;
    *(uint32_t*)0x7fff001feeb4 = t634;

    // 0x18113ec7c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef7d = t635;
    *(uint8_t*)0x7fff001fef7d = t635;

    // 0x18113ecaf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fef27 = t636;
    *(uint8_t*)0x7fff001fef26 = t637;
    *(uint8_t*)0x7fff001fef25 = t638;
    *(uint8_t*)0x7fff001fef24 = t639;
    *(uint8_t*)0x7fff001fef23 = t640;
    *(uint8_t*)0x7fff001fef22 = t641;
    *(uint8_t*)0x7fff001fef21 = t642;
    *(uint64_t*)0x7fff001fef20 = v9467;

    // 0x18113ecc0: cmp r14, rcx
    *(bytes<0>*)<sym> = t643;

    // 0x18113ecc7: mov r13d, r8d
    *(bytes<0>*)<sym> = t644;

    // 0x18113ecca: mov dword ptr [rbp - 0xc8], r8d
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint32_t*)0x7fff001feeb8 = t644;

    // 0x18113ecd1: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef7e = t645;
    *(uint8_t*)0x7fff001fef7e = t645;

    // 0x18113ed04: and r8d, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x18113ed14: cmp r14, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x18113ed24: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001feea7 = 0x39;
    *(uint8_t*)0x7fff001feea6 = 0x60;
    *(uint8_t*)0x7fff001feea5 = 0x56;
    *(uint8_t*)0x7fff001feea4 = 0x37;
    *(uint8_t*)0x7fff001feea3 = 0xd7;
    *(uint8_t*)0x7fff001feea2 = 0x3a;
    *(uint8_t*)0x7fff001feea1 = 0xcc;
    *(uint64_t*)0x7fff001feea0 = v9806;

    // 0x18113ed30: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001feedf = t648;
    *(uint8_t*)0x7fff001feede = t649;
    *(uint8_t*)0x7fff001feedd = t650;
    *(uint8_t*)0x7fff001feedc = t651;
    *(uint8_t*)0x7fff001feedb = t652;
    *(uint8_t*)0x7fff001feeda = t653;
    *(uint8_t*)0x7fff001feed9 = t654;
    *(uint64_t*)0x7fff001feed8 = v9819;

    // 0x18113ed3f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fee87 = t655;
    *(uint8_t*)0x7fff001fee86 = t656;
    *(uint8_t*)0x7fff001fee85 = t657;
    *(uint8_t*)0x7fff001fee84 = t658;
    *(uint8_t*)0x7fff001fee83 = t659;
    *(uint8_t*)0x7fff001fee82 = t660;
    *(uint8_t*)0x7fff001fee81 = t661;
    *(uint64_t*)0x7fff001fee80 = v9832;

    // 0x18113ed4e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fee67 = t662;
    *(uint8_t*)0x7fff001fee66 = t663;
    *(uint8_t*)0x7fff001fee65 = t664;
    *(uint8_t*)0x7fff001fee64 = t665;
    *(uint8_t*)0x7fff001fee63 = t666;
    *(uint8_t*)0x7fff001fee62 = t667;
    *(uint8_t*)0x7fff001fee61 = t668;
    *(uint64_t*)0x7fff001fee60 = v9845;

    // 0x18113ed5d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fef08 = v9858;

    // 0x18113ed69: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fee5f = t669;
    *(uint8_t*)0x7fff001fee5e = t670;
    *(uint8_t*)0x7fff001fee5d = t671;
    *(uint8_t*)0x7fff001fee5c = t672;
    *(uint8_t*)0x7fff001fee5b = t673;
    *(uint8_t*)0x7fff001fee5a = t674;
    *(uint8_t*)0x7fff001fee59 = t675;
    *(uint64_t*)0x7fff001fee58 = v9871;

    // 0x18113ed78: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9884;

    // 0x18113ed87: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9897;

    // 0x18113ed96: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v9910;

    // 0x18113edb3: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = t676;
    *(uint32_t*)0x7fff001feebc = t677;

    // 0x18113edb9: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef7f = t678;
    *(uint8_t*)0x7fff001fef7f = t678;

    // 0x18113edbd: and r8d, eax
    *(bytes<0>*)<sym> = t679;

    // 0x18113edf4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fef38 = v10008;

    // 0x18113edf8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001feed7 = 0xab;
    *(uint8_t*)0x7fff001feed6 = 0x2a;
    *(uint8_t*)0x7fff001feed5 = 0xf8;
    *(uint8_t*)0x7fff001feed4 = 0x81;
    *(uint8_t*)0x7fff001feed3 = 0xa6;
    *(uint8_t*)0x7fff001feed2 = 0xc;
    *(uint8_t*)0x7fff001feed1 = 0x4e;
    *(uint64_t*)0x7fff001feed0 = v9925;

    // 0x18113ee06: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fef17 = v7973;
    *(uint8_t*)0x7fff001fef16 = v7974;
    *(uint8_t*)0x7fff001fef15 = v7975;
    *(uint8_t*)0x7fff001fef14 = v7976;
    *(uint8_t*)0x7fff001fef13 = v7977;
    *(uint8_t*)0x7fff001fef12 = v7978;
    *(uint8_t*)0x7fff001fef11 = v7979;
    *(uint64_t*)0x7fff001fef10 = v9367;

    // 0x18113ee11: add r9d, eax
    *(bytes<0>*)<sym> = t680;

    // 0x18113ee2e: cmp rax, rdx
    *(bytes<0>*)<sym> = t681;

    // 0x18113ee35: lea eax, [r9 + r14]
    *(bytes<0>*)<sym> = t682;

    // 0x18113ee5b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v8688;

    // 0x18113ee65: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fef5f = t683;
    *(uint8_t*)0x7fff001fef5e = t684;
    *(uint8_t*)0x7fff001fef5d = t685;
    *(uint8_t*)0x7fff001fef5c = t686;
    *(uint8_t*)0x7fff001fef5b = t687;
    *(uint8_t*)0x7fff001fef5a = t688;
    *(uint8_t*)0x7fff001fef59 = t689;
    *(uint64_t*)0x7fff001fef58 = v10161;

    // 0x18113ee95: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fef4f = t690;
    *(uint8_t*)0x7fff001fef4e = t691;
    *(uint8_t*)0x7fff001fef4d = t692;
    *(uint8_t*)0x7fff001fef4c = t693;
    *(uint8_t*)0x7fff001fef4b = t694;
    *(uint8_t*)0x7fff001fef4a = t695;
    *(uint8_t*)0x7fff001fef49 = t696;
    *(uint64_t*)0x7fff001fef48 = v10134;

    // 0x18113eed0: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feef0 = v10287;

    // 0x18113ef33: cmp rax, 8
    *(bytes<0>*)<sym> = t697;

    // 0x18113ef3a: adc r8d, r14d
    *(bytes<0>*)<sym> = t698;

    // 0x18113ef45: mov qword ptr [r11 + r12], rbx
    *(uint64_t*)0x7fff001fee10 = v10423;

    // 0x18113ef9a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fef5f = t699;
    *(uint8_t*)0x7fff001fef5e = t700;
    *(uint8_t*)0x7fff001fef5d = t701;
    *(uint8_t*)0x7fff001fef5c = t702;
    *(uint8_t*)0x7fff001fef5b = t703;
    *(uint8_t*)0x7fff001fef5a = t704;
    *(uint8_t*)0x7fff001fef59 = t705;
    *(uint64_t*)0x7fff001fef58 = v10452;

    // 0x18113efa5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001feeff = t706;
    *(uint8_t*)0x7fff001feefe = t707;
    *(uint8_t*)0x7fff001feefd = t708;
    *(uint8_t*)0x7fff001feefc = t709;
    *(uint8_t*)0x7fff001feefb = t710;
    *(uint8_t*)0x7fff001feefa = t711;
    *(uint8_t*)0x7fff001feef9 = t712;
    *(uint64_t*)0x7fff001feef8 = v10556;

    // 0x18113efd5: cmp rsi, 0x18
    *(bytes<0>*)<sym> = t713;

    // 0x18113efd9: adc r9d, r14d
    *(bytes<0>*)<sym> = t714;

    // 0x18113efed: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fee10 = v10633;

    // 0x18113f098: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fef47 = t715;
    *(uint8_t*)0x7fff001fef46 = t716;
    *(uint8_t*)0x7fff001fef45 = t717;
    *(uint8_t*)0x7fff001fef44 = t718;
    *(uint8_t*)0x7fff001fef43 = t719;
    *(uint8_t*)0x7fff001fef42 = t720;
    *(uint8_t*)0x7fff001fef41 = t721;
    *(uint64_t*)0x7fff001fef40 = v10700;

    // 0x18113f0a4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee8f = t722;
    *(uint8_t*)0x7fff001fee8e = t723;
    *(uint8_t*)0x7fff001fee8d = t724;
    *(uint8_t*)0x7fff001fee8c = t725;
    *(uint8_t*)0x7fff001fee8b = t726;
    *(uint8_t*)0x7fff001fee8a = t727;
    *(uint8_t*)0x7fff001fee89 = t728;
    *(uint64_t*)0x7fff001fee88 = v10849;

    // 0x18113f0b8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fef07 = t729;
    *(uint8_t*)0x7fff001fef06 = t730;
    *(uint8_t*)0x7fff001fef05 = t731;
    *(uint8_t*)0x7fff001fef04 = t732;
    *(uint8_t*)0x7fff001fef03 = t733;
    *(uint8_t*)0x7fff001fef02 = t734;
    *(uint8_t*)0x7fff001fef01 = t735;
    *(uint64_t*)0x7fff001fef00 = v10882;

    // 0x18113f0dd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113f0f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fef68 = v10939;

    // 0x18113f135: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113f13b: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fef70 = 0x1;

    // 0x18113f17a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113f181: mov dword ptr [rbp - 0xbc], r12d
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint32_t*)0x7fff001feec4 = 0x1;

    // 0x18113f1c8: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fef30 = v11211;

    // 0x18113f1d3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feef7 = 0xd9;
    *(uint8_t*)0x7fff001feef6 = 0x29;
    *(uint8_t*)0x7fff001feef5 = 0xb5;
    *(uint8_t*)0x7fff001feef4 = 0xe4;
    *(uint8_t*)0x7fff001feef3 = 0x9f;
    *(uint8_t*)0x7fff001feef2 = 0xae;
    *(uint8_t*)0x7fff001feef1 = 0xab;
    *(uint64_t*)0x7fff001feef0 = v11233;

    // 0x18113f29c: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint32_t*)0x7fff001feec0 = 0x1;

    // 0x18113f2a8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v11481;

    // 0x18113f2f0: movdqu xmmword ptr [r11 + rcx], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0xef23f611e6492a7e;

    // 0x18113f30c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc1684398d241fa6b;

    // 0x18113f35e: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fee17 = 0xef;
    *(uint8_t*)0x7fff001fee16 = 0x23;
    *(uint8_t*)0x7fff001fee15 = 0xf6;
    *(uint8_t*)0x7fff001fee14 = 0x11;
    *(uint8_t*)0x7fff001fee13 = 0xe6;
    *(uint8_t*)0x7fff001fee12 = 0x49;
    *(uint8_t*)0x7fff001fee11 = 0x2a;
    *(uint64_t*)0x7fff001fee10 = v11629;

    // 0x18113f365: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v11696;

    // 0x18113f373: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001feeff = 0xf1;
    *(uint8_t*)0x7fff001feefe = 0x96;
    *(uint8_t*)0x7fff001feefd = 0x7a;
    *(uint8_t*)0x7fff001feefc = 0xe6;
    *(uint8_t*)0x7fff001feefb = 0x1e;
    *(uint8_t*)0x7fff001feefa = 0xc0;
    *(uint8_t*)0x7fff001feef9 = 0xe3;
    *(uint64_t*)0x7fff001feef8 = v11725;

    // 0x18113f3cb: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fef07 = t736;
    *(uint8_t*)0x7fff001fef06 = t737;
    *(uint8_t*)0x7fff001fef05 = t738;
    *(uint8_t*)0x7fff001fef04 = t739;
    *(uint8_t*)0x7fff001fef03 = t740;
    *(uint8_t*)0x7fff001fef02 = t741;
    *(uint8_t*)0x7fff001fef01 = t742;
    *(uint64_t*)0x7fff001fef00 = v11822;

    // 0x18113f409: and r8d, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x18113f40f: and r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t744;

    // 0x18113f418: and r8d, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t745;

    // 0x18113f422: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fef37 = t746;
    *(uint8_t*)0x7fff001fef36 = t747;
    *(uint8_t*)0x7fff001fef35 = t748;
    *(uint8_t*)0x7fff001fef34 = t749;
    *(uint8_t*)0x7fff001fef33 = t750;
    *(uint8_t*)0x7fff001fef32 = t751;
    *(uint8_t*)0x7fff001fef31 = t752;
    *(uint64_t*)0x7fff001fef30 = v11944;

    // 0x18113f42a: and ecx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x18113f42c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef77 = t753;
    *(uint8_t*)0x7fff001fef76 = t754;
    *(uint8_t*)0x7fff001fef75 = t755;
    *(uint8_t*)0x7fff001fef74 = t756;
    *(uint8_t*)0x7fff001fef73 = t757;
    *(uint8_t*)0x7fff001fef72 = t758;
    *(uint8_t*)0x7fff001fef71 = t759;
    *(uint64_t*)0x7fff001fef70 = v11966;

    // 0x18113f434: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fef47 = t760;
    *(uint8_t*)0x7fff001fef46 = t761;
    *(uint8_t*)0x7fff001fef45 = t762;
    *(uint8_t*)0x7fff001fef44 = t763;
    *(uint8_t*)0x7fff001fef43 = t764;
    *(uint8_t*)0x7fff001fef42 = t765;
    *(uint8_t*)0x7fff001fef41 = t766;
    *(uint64_t*)0x7fff001fef40 = v11984;

    // 0x18113f537: and edx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t767;

    // 0x18113f53a: and edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t768;

    // 0x18113f53d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fef6f = t769;
    *(uint8_t*)0x7fff001fef6e = t770;
    *(uint8_t*)0x7fff001fef6d = t771;
    *(uint8_t*)0x7fff001fef6c = t772;
    *(uint8_t*)0x7fff001fef6b = t773;
    *(uint8_t*)0x7fff001fef6a = t774;
    *(uint8_t*)0x7fff001fef69 = t775;
    *(uint64_t*)0x7fff001fef68 = v12299;

    // 0x18113f566: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v12352;

    // 0x18113f5e4: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v12425;

    // 0x18113f5eb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fef57 = t776;
    *(uint8_t*)0x7fff001fef56 = t777;
    *(uint8_t*)0x7fff001fef55 = t778;
    *(uint8_t*)0x7fff001fef54 = t779;
    *(uint8_t*)0x7fff001fef53 = t780;
    *(uint8_t*)0x7fff001fef52 = t781;
    *(uint8_t*)0x7fff001fef51 = t782;
    *(uint64_t*)0x7fff001fef50 = v12543;

    // 0x18113f6cc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v12830;

    // 0x18113f6d3: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001feedf = t783;
    *(uint8_t*)0x7fff001feede = t784;
    *(uint8_t*)0x7fff001feedd = t785;
    *(uint8_t*)0x7fff001feedc = t786;
    *(uint8_t*)0x7fff001feedb = t787;
    *(uint8_t*)0x7fff001feeda = t788;
    *(uint8_t*)0x7fff001feed9 = t789;
    *(uint64_t*)0x7fff001feed8 = v12854;

    // 0x18113f764: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001feecf = t790;
    *(uint8_t*)0x7fff001feece = t791;
    *(uint8_t*)0x7fff001feecd = t792;
    *(uint8_t*)0x7fff001feecc = t793;
    *(uint8_t*)0x7fff001feecb = t794;
    *(uint8_t*)0x7fff001feeca = t795;
    *(uint8_t*)0x7fff001feec9 = t796;
    *(uint64_t*)0x7fff001feec8 = v13050;

    // 0x18113f848: cmp rdx, rax
    *(bytes<0>*)<sym> = t797;

    // 0x18113f84b: adc ecx, r9d
    *(bytes<0>*)<sym> = t798;

    // 0x18113f91f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fef9f = t799;
    *(uint8_t*)0x7fff001fef9e = t800;
    *(uint8_t*)0x7fff001fef9d = t801;
    *(uint8_t*)0x7fff001fef9c = t802;
    *(uint8_t*)0x7fff001fef9b = t803;
    *(uint8_t*)0x7fff001fef9a = t804;
    *(uint8_t*)0x7fff001fef99 = t805;
    *(uint64_t*)0x7fff001fef98 = v13580;

    // 0x18113f92a: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fefd7 = t806;
    *(uint8_t*)0x7fff001fefd6 = t807;
    *(uint8_t*)0x7fff001fefd5 = t808;
    *(uint8_t*)0x7fff001fefd4 = t809;
    *(uint8_t*)0x7fff001fefd3 = t810;
    *(uint8_t*)0x7fff001fefd2 = t811;
    *(uint8_t*)0x7fff001fefd1 = t812;
    *(uint64_t*)0x7fff001fefd0 = v13593;

    // 0x18113f936: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001ff017 = t813;
    *(uint8_t*)0x7fff001ff016 = t814;
    *(uint8_t*)0x7fff001ff015 = t815;
    *(uint8_t*)0x7fff001ff014 = t816;
    *(uint8_t*)0x7fff001ff013 = t817;
    *(uint8_t*)0x7fff001ff012 = t818;
    *(uint8_t*)0x7fff001ff011 = t819;
    *(uint64_t*)0x7fff001ff010 = v13606;

    // 0x18113f93b: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001ff01f = t820;
    *(uint8_t*)0x7fff001ff01e = t821;
    *(uint8_t*)0x7fff001ff01d = t822;
    *(uint8_t*)0x7fff001ff01c = t823;
    *(uint8_t*)0x7fff001ff01b = t824;
    *(uint8_t*)0x7fff001ff01a = t825;
    *(uint8_t*)0x7fff001ff019 = t826;
    *(uint64_t*)0x7fff001ff018 = v13488;

    // 0x18113f943: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001ff03f = t827;
    *(uint8_t*)0x7fff001ff03e = t828;
    *(uint8_t*)0x7fff001ff03d = t829;
    *(uint8_t*)0x7fff001ff03c = t830;
    *(uint8_t*)0x7fff001ff03b = t831;
    *(uint8_t*)0x7fff001ff03a = t832;
    *(uint8_t*)0x7fff001ff039 = t833;
    *(uint64_t*)0x7fff001ff038 = v13550;

    // 0x18113f960: mov edi, edx
    *(bytes<0>*)<sym> = t834;

    // 0x18113f973: or esi, r14d
    *(bytes<0>*)<sym> = t835;

    // 0x18113f976: movzx ecx, dil
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x18113f97a: and ecx, esi
    *(bytes<0>*)<sym> = t838;

    // 0x18113f99d: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001ff067 = t839;
    *(uint8_t*)0x7fff001ff066 = t840;
    *(uint8_t*)0x7fff001ff065 = t841;
    *(uint8_t*)0x7fff001ff064 = t842;
    *(uint8_t*)0x7fff001ff063 = t843;
    *(uint8_t*)0x7fff001ff062 = t844;
    *(uint8_t*)0x7fff001ff061 = t845;
    *(uint64_t*)0x7fff001ff060 = v13771;

    // 0x18113f9ba: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001ff0d7 = t846;
    *(uint8_t*)0x7fff001ff0d6 = t847;
    *(uint8_t*)0x7fff001ff0d5 = t848;
    *(uint8_t*)0x7fff001ff0d4 = t849;
    *(uint8_t*)0x7fff001ff0d3 = t850;
    *(uint8_t*)0x7fff001ff0d2 = t851;
    *(uint8_t*)0x7fff001ff0d1 = t852;
    *(uint64_t*)0x7fff001ff0d0 = v13806;

    // 0x18113f9cc: mov qword ptr [r12 + 0x178], r10
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v13837;

    // 0x18113f9f7: mov eax, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t677;

    // 0x18113fa03: movzx eax, al
    *(bytes<0>*)<sym> = t853;
    *(bytes<0>*)<sym> = t854;

    // 0x18113fa06: and eax, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t855;

    // 0x18113fa20: and edx, eax
    *(bytes<0>*)<sym> = t856;

    // 0x18113fa22: and edx, edi
    *(bytes<0>*)<sym> = t857;

    // 0x18113fa32: and eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t858;

    // 0x18113fa38: and eax, r8d
    *(bytes<0>*)<sym> = t859;

    // 0x18113fa3b: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t860;

    // 0x18113fa5d: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001ff11f = t861;
    *(uint8_t*)0x7fff001ff11e = t862;
    *(uint8_t*)0x7fff001ff11d = t863;
    *(uint8_t*)0x7fff001ff11c = t864;
    *(uint8_t*)0x7fff001ff11b = t865;
    *(uint8_t*)0x7fff001ff11a = t866;
    *(uint8_t*)0x7fff001ff119 = t867;
    *(uint64_t*)0x7fff001ff118 = v14017;

    // 0x18113fa65: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001ff127 = t868;
    *(uint8_t*)0x7fff001ff126 = t869;
    *(uint8_t*)0x7fff001ff125 = t870;
    *(uint8_t*)0x7fff001ff124 = t871;
    *(uint8_t*)0x7fff001ff123 = t872;
    *(uint8_t*)0x7fff001ff122 = t873;
    *(uint8_t*)0x7fff001ff121 = t874;
    *(uint64_t*)0x7fff001ff120 = v14025;

    // 0x18113fafa: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff137 = t875;
    *(uint8_t*)0x7fff001ff136 = t876;
    *(uint8_t*)0x7fff001ff135 = t877;
    *(uint8_t*)0x7fff001ff134 = t878;
    *(uint8_t*)0x7fff001ff133 = t879;
    *(uint8_t*)0x7fff001ff132 = t880;
    *(uint8_t*)0x7fff001ff131 = t881;
    *(uint64_t*)0x7fff001ff130 = v14197;

    // 0x18040c32d: call 0x180390039
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x80;
    *(uint8_t*)0x7fff001fef92 = 0x40;
    *(uint8_t*)0x7fff001fef91 = 0xc3;
    *(uint64_t*)0x7fff001fef90 = 0x18040c332;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t882;
```
