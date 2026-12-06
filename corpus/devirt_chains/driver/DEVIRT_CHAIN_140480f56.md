# Devirtualized pseudocode — chain driver_140480f56

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140480f56` |
| seed | `0x6bb83f9e6c2ef889` |
| insns_emulated | `4000` |
| expected_insns | `12638` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1419a9e51` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3547 |
| raw mem_writes | 3138 |
| stmts after lifting | 6685 |
| constant-only writes before fold | 4214 |
| constant-only writes after fold  | 4214 |
| byte-stores coalesced | 313 |
| stmts killed by DCE | 3404 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0xbc947cd5e83a1b5e
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec40
   rip = 0x1419a9e54
```

## CSE common sub-expressions

```
    t1 = (v6070 * v3021)
    t2 = (v6078 + v6018)
    t3 = (v6246 & v6154)
    t4 = (v6306 + 0x40)
    t5 = (v6304 & v6261)
    t6 = (v6314 & v6261)
    t7 = (v6343 >> 0x2a)
    t8 = concat(0x0, (((~(v6372) & ~(v6376)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v6388)
   t10 = (v6612 << 0x2a)
   t11 = (v6620 | v6336)
   t12 = (v6813 - v6627)
   t13 = (v6856 & v6852)
   t14 = concat(0x0, (((~(v6874) & ~(v6878)) == 1) ? 0x1 : 0x0))
   t15 = (v6884 + 0x44)
   t16 = (v6886 & v6852)
   t17 = zext<?>(v6920)
   t18 = (v7171 << 0x2a)
   t19 = (v7179 + v6894)
   t20 = (v7382 - v7186)
   t21 = (v7425 & v7396)
   t22 = (v7434 + 0x48)
   t23 = (v7442 & v7396)
   t24 = concat(0x0, (((~(v7484) & ~(v7488)) == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v7500)
   t26 = (v7777 << 0x2a)
   t27 = (v7785 + v7450)
   t28 = (v7800 - v7792)
   t29 = (v9241 ^ v9237)
   t30 = (v9243 * v9237)
   t31 = (v9254 >> 0x3c)
   t32 = (v9263 >> 0x20)
   t33 = (v9265 >> (zext<64>(extract<7:0>(v9256)) & 0x3f))
   t34 = (v9281 ^ v9279)
   t35 = (v9283 * v9279)
   t36 = (v9294 >> 0x3c)
   t37 = (v9303 >> 0x20)
   t38 = (v9305 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
   t39 = (v9272 ^ v9250)
   t40 = (v9319 * v9237)
   t41 = (v9312 ^ v9290)
   t42 = (v9330 * v9279)
   t43 = (v9337 ^ v9326)
   t44 = concat(extract<63:8>(v9290), ((v9356 == 0) ? 0x1 : 0x0))
   t45 = (v9366 ^ v9364)
   t46 = (v9368 * v9364)
   t47 = (v9379 >> 0x3c)
   t48 = (v9388 >> 0x20)
   t49 = (v9390 >> (zext<64>(extract<7:0>(v9381)) & 0x3f))
   t50 = (v9397 ^ v9375)
   t51 = (v9404 * v9364)
   t52 = (v9411 ^ v9326)
   t53 = concat(extract<63:8>(v9341), ((v9430 == 0) ? 0x1 : 0x0))
   t54 = (v9239 ^ v9438)
   t55 = (v9440 * v9438)
   t56 = (v9451 >> 0x3c)
   t57 = (v9460 >> 0x20)
   t58 = (v9462 >> (zext<64>(extract<7:0>(v9453)) & 0x3f))
   t59 = (v9469 ^ v9447)
   t60 = (v9476 * v9438)
   t61 = (v9483 ^ v9326)
   t62 = zext<?>(v9494)
   t63 = concat(extract<63:8>(v9495), (((v9430 == 0) ? 0x1 : 0x0) | ((v9356 == 0) ? 0x1 : 0x0)))
   t64 = concat(extract<63:8>(v9290), ((v9512 == 0) ? 0x1 : 0x0))
   t65 = concat(extract<63:8>(v9495), ((((v9430 == 0) ? 0x1 : 0x0) | ((v9356 == 0) ? 0x1 : 0x0)) | ((v9512 == 0) ? 0x1 : 0x0)))
   t66 = concat(extract<63:8>(v9495), 0x0)
   t67 = (v10658 * v10660)
   t68 = (v10697 * v10695)
   t69 = (v10699 + v10662)
   t70 = (v10691 * v10656)
   t71 = (v10717 * v3216)
   t72 = (v10723 | v10725)
   t73 = (v10725 + v10719)
   t74 = (v10734 - v10727)
   t75 = (v10763 & v10765)
   t76 = (v10785 & v10744)
   t77 = (v10794 << 0x15)
   t78 = (v10796 - v10787)
   t79 = (v10787 * 0x1ffffb)
   t80 = (v10826 << 0x15)
   t81 = (v10767 >> 0x15)
   t82 = (v10835 * 0x1ffffb)
   t83 = (v10846 << 0x15)
   t84 = (v10848 + v10811)
   t85 = (v10855 + v10828)
   t86 = (v10873 * v10875)
   t87 = (v10877 + v10713)
   t88 = (v10914 * v10875)
   t89 = (v10949 & v10940)
   t90 = (v10742 & v10940)
   t91 = (v10863 & v10940)
   t92 = (v10865 + v10936)
   t93 = (v10994 & v10940)
   t94 = (v10936 + v10865)
   t95 = (v11003 + 0x4c)
   t96 = (v11005 & v10940)
   t97 = concat(0x0, (((~(v11049) & ~(v11053)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v11065)
   t99 = zext<?>(v11074)
  t100 = zext<?>(v11077)
  t101 = zext<?>(v11085)
  t102 = (v11094 >> 0x15)
  t103 = (v10842 >> 0x15)
  t104 = (v10719 >> 0x2a)
  t105 = zext<?>(v11127)
  t106 = zext<?>(v11157)
  t107 = zext<?>(v11168)
  t108 = zext<?>(v11178)
  t109 = zext<?>(v11188)
  t110 = zext<?>(v11197)
  t111 = zext<?>(v11206)
  t112 = zext<?>(v11215)
  t113 = zext<?>(v11224)
  t114 = (v10865 & v11229)
  t115 = zext<?>(v11238)
  t116 = zext<?>(v11256)
  t117 = zext<?>(v11273)
  t118 = zext<?>(v11282)
  t119 = zext<?>(v11285)
  t120 = zext<?>(v11294)
  t121 = zext<?>(v11303)
  t122 = (v11304 << 0x2a)
  t123 = (v11312 + v11013)
  t124 = (v11327 * v11319)
  t125 = (v11329 + v10921)
  t126 = (v11358 * v11360)
  t127 = (v11333 + v11341)
  t128 = (v11362 + v11341)
  t129 = (v11577 + v2993)
  t130 = (v11638 + v11571)
  t131 = (v12219 * v12221)
  t132 = (v12211 & v12223)
  t133 = (v12234 * v12227)
  t134 = (v12242 + v12236)
  t135 = (v12280 + v12272)
  t136 = (v12347 - v12345)
  t137 = (v12639 * v12221)
  t138 = (v12680 * v12221)
  t139 = (v12221 * v12660)
  t140 = (v12740 * v12742)
  t141 = (v12772 * v12742)
  t142 = (v12742 * v12752)
  t143 = concat(0x24314387ac68cd, ((v9512 == 0) ? 0x1 : 0x0))
  t144 = concat(0x24314387ac68cd, (((v9512 == 0) ? 0x1 : 0x0) | ((v9356 == 0) ? 0x1 : 0x0)))
  t145 = concat(0x24314387ac68cd, ((((v9512 == 0) ? 0x1 : 0x0) | ((v9356 == 0) ? 0x1 : 0x0)) | ((v9430 == 0) ? 0x1 : 0x0)))
  t146 = (v13328 * v13330)
  t147 = (v13366 * v13330)
  t148 = (v13372 * v13330)
  t149 = (v13378 * v13330)
  t150 = (v17145 * v14096)
  t151 = (v17153 + v17093)
  t152 = (v17321 & v17229)
  t153 = (v17381 + 0x40)
  t154 = (v17379 & v17336)
  t155 = (v17389 & v17336)
  t156 = (v17418 >> 0x2a)
  t157 = concat(0x0, (((~(v17447) & ~(v17451)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v17463)
  t159 = (v17687 << 0x2a)
  t160 = (v17695 | v17411)
  t161 = (v17888 - v17702)
  t162 = (v17931 & v17927)
  t163 = concat(0x0, (((~(v17949) & ~(v17953)) == 1) ? 0x1 : 0x0))
  t164 = (v17959 + 0x44)
  t165 = (v17961 & v17927)
  t166 = zext<?>(v17995)
  t167 = (v18246 << 0x2a)
  t168 = (v18254 + v17969)
  t169 = (v18457 - v18261)
  t170 = (v18500 & v18471)
  t171 = (v18509 + 0x48)
  t172 = (v18517 & v18471)
  t173 = concat(0x0, (((~(v18559) & ~(v18563)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v18575)
  t175 = (v18852 << 0x2a)
  t176 = (v18860 + v18525)
  t177 = (v18875 - v18867)
  t178 = (v20316 ^ v20312)
  t179 = (v20318 * v20312)
  t180 = (v20329 >> 0x3c)
  t181 = (v20338 >> 0x20)
  t182 = (v20340 >> (zext<64>(extract<7:0>(v20331)) & 0x3f))
  t183 = (v20356 ^ v20354)
  t184 = (v20358 * v20354)
  t185 = (v20369 >> 0x3c)
  t186 = (v20378 >> 0x20)
  t187 = (v20380 >> (zext<64>(extract<7:0>(v20371)) & 0x3f))
  t188 = (v20347 ^ v20325)
  t189 = (v20394 * v20312)
  t190 = (v20387 ^ v20365)
  t191 = (v20405 * v20354)
  t192 = (v20412 ^ v20401)
  t193 = concat(extract<63:8>(v20365), ((v20431 == 0) ? 0x1 : 0x0))
  t194 = (v20441 ^ v20439)
  t195 = (v20443 * v20439)
  t196 = (v20454 >> 0x3c)
  t197 = (v20463 >> 0x20)
  t198 = (v20465 >> (zext<64>(extract<7:0>(v20456)) & 0x3f))
  t199 = (v20472 ^ v20450)
  t200 = (v20479 * v20439)
  t201 = (v20486 ^ v20401)
  t202 = concat(extract<63:8>(v20416), ((v20505 == 0) ? 0x1 : 0x0))
  t203 = (v20314 ^ v20513)
  t204 = (v20515 * v20513)
  t205 = (v20526 >> 0x3c)
  t206 = (v20535 >> 0x20)
  t207 = (v20537 >> (zext<64>(extract<7:0>(v20528)) & 0x3f))
  t208 = (v20544 ^ v20522)
  t209 = (v20551 * v20513)
  t210 = (v20558 ^ v20401)
  t211 = zext<?>(v20569)
  t212 = concat(extract<63:8>(v20570), (((v20505 == 0) ? 0x1 : 0x0) | ((v20431 == 0) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v20365), ((v20587 == 0) ? 0x1 : 0x0))
  t214 = concat(extract<63:8>(v20570), ((((v20505 == 0) ? 0x1 : 0x0) | ((v20431 == 0) ? 0x1 : 0x0)) | ((v20587 == 0) ? 0x1 : 0x0)))
  t215 = concat(extract<63:8>(v20570), (((((v20505 == 0) ? 0x1 : 0x0) | ((v20431 == 0) ? 0x1 : 0x0)) | ((v20587 == 0) ? 0x1 : 0x0)) & 0x1))
  t216 = concat(extract<63:8>(v20570), ((((((v20505 == 0) ? 0x1 : 0x0) | ((v20431 == 0) ? 0x1 : 0x0)) | ((v20587 == 0) ? 0x1 : 0x0)) & 0x1) & v20153))
  t217 = concat(extract<63:8>(v20570), (((((((v20505 == 0) ? 0x1 : 0x0) | ((v20431 == 0) ? 0x1 : 0x0)) | ((v20587 == 0) ? 0x1 : 0x0)) & 0x1) & v20153) & 0x1))
  t218 = zext<?>(v20719)
  t219 = zext<?>(v20722)
  t220 = (v20682 * v20723)
  t221 = (v20741 + v20662)
  t222 = (v20870 - v20745)
  t223 = (v21320 - v20745)
  t224 = (v21322 - v20893)
  t225 = (v21342 + v20745)
  t226 = (v21363 - v21344)
  t227 = (v21344 + v13880)
  t228 = (v21626 - v20745)
  t229 = (v21633 - v20893)
  t230 = (v21665 + v21657)
  t231 = (v21736 * v21738)
  t232 = (v21775 * v21773)
  t233 = (v21777 + v21740)
  t234 = (v21769 * v21734)
  t235 = (v21795 * v14291)
  t236 = (v21801 | v21803)
  t237 = (v21803 + v21797)
  t238 = (v21812 - v21805)
  t239 = (v21841 & v21843)
  t240 = (v21863 & v21822)
  t241 = (v21872 << 0x15)
  t242 = (v21874 - v21865)
  t243 = (v21865 * 0x1ffffb)
  t244 = (v21904 << 0x15)
  t245 = (v21845 >> 0x15)
  t246 = (v21913 * 0x1ffffb)
  t247 = (v21924 << 0x15)
  t248 = (v21926 + v21889)
  t249 = (v21933 + v21906)
  t250 = (v21951 * v21953)
  t251 = (v21955 + v21791)
  t252 = (v21959 * v20723)
  t253 = (v21789 + v21967)
  t254 = (v21992 * v21953)
  t255 = (v22027 & v22018)
  t256 = (v21820 & v22018)
  t257 = (v21941 & v22018)
  t258 = (v21943 + v22014)
  t259 = (v22072 & v22018)
  t260 = (v22014 + v21943)
  t261 = (v22081 + 0x4c)
  t262 = (v22083 & v22018)
  t263 = concat(0x0, (((~(v22127) & ~(v22131)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v22143)
  t265 = zext<?>(v22152)
  t266 = zext<?>(v22155)
  t267 = zext<?>(v22163)
  t268 = (v22172 >> 0x15)
  t269 = (v21920 >> 0x15)
  t270 = (v21797 >> 0x2a)
  t271 = zext<?>(v22205)
  t272 = zext<?>(v22235)
  t273 = zext<?>(v22246)
  t274 = zext<?>(v22256)
  t275 = zext<?>(v22266)
  t276 = zext<?>(v22275)
  t277 = zext<?>(v22284)
  t278 = zext<?>(v22293)
  t279 = zext<?>(v22302)
  t280 = (v21943 & v22307)
  t281 = zext<?>(v22316)
  t282 = zext<?>(v22334)
  t283 = zext<?>(v22351)
  t284 = zext<?>(v22360)
  t285 = zext<?>(v22363)
  t286 = zext<?>(v22372)
  t287 = zext<?>(v22381)
  t288 = (v22382 << 0x2a)
  t289 = (v22390 + v22091)
  t290 = (v22405 * v22397)
  t291 = (v22407 + v21999)
  t292 = (v21791 - v21967)
  t293 = (v22436 * v22438)
  t294 = (v22411 + v22419)
  t295 = (v22440 + v22419)
  t296 = (v22466 + v22462)
  t297 = (v22452 - v22462)
  t298 = (v22960 * v20723)
  t299 = (v22958 + v22968)
  t300 = (v22968 + v22874)
  t301 = -(v22980)
  t302 = (v23014 + v22972)
  t303 = (v23297 * v23299)
  t304 = (v23289 & v23301)
  t305 = (v23312 * v23305)
  t306 = (v23320 + v23314)
  t307 = (v23336 * v23344)
  t308 = (v23328 - v23346)
  t309 = (v23358 + v23350)
  t310 = (v23370 + v23346)
  t311 = -(v23374)
  t312 = (v23425 - v23423)
  t313 = (v23512 | v23344)
  t314 = (v23629 | v23476)
  t315 = (v23717 * v23299)
  t316 = (v23723 | v23492)
  t317 = (v23732 * v23299)
  t318 = (v23740 * v23738)
  t319 = (v23742 + v23719)
  t320 = (v23734 * v23715)
  t321 = (v23758 * v23299)
  t322 = (v23299 * v23738)
  t323 = (v23760 + v23754)
  t324 = (v23764 + v23754)
  t325 = (v23746 + v23784)
  t326 = (v23776 - v23784)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2818)
  t412 = extract<55:48>(v2818)
  t413 = extract<47:40>(v2818)
  t414 = extract<39:32>(v2818)
  t415 = extract<31:24>(v2818)
  t416 = extract<23:16>(v2818)
  t417 = extract<15:8>(v2818)
  t418 = extract<63:56>(v2993)
  t419 = extract<55:48>(v2993)
  t420 = extract<47:40>(v2993)
  t421 = extract<39:32>(v2993)
  t422 = extract<31:24>(v2993)
  t423 = extract<23:16>(v2993)
  t424 = extract<15:8>(v2993)
  t425 = extract<63:56>(v3021)
  t426 = extract<55:48>(v3021)
  t427 = extract<47:40>(v3021)
  t428 = extract<39:32>(v3021)
  t429 = extract<31:24>(v3021)
  t430 = extract<23:16>(v3021)
  t431 = extract<15:8>(v3021)
  t432 = extract<63:56>(v3034)
  t433 = extract<55:48>(v3034)
  t434 = extract<47:40>(v3034)
  t435 = extract<39:32>(v3034)
  t436 = extract<31:24>(v3034)
  t437 = extract<23:16>(v3034)
  t438 = extract<15:8>(v3034)
  t439 = extract<63:56>(v3112)
  t440 = extract<55:48>(v3112)
  t441 = extract<47:40>(v3112)
  t442 = extract<39:32>(v3112)
  t443 = extract<31:24>(v3112)
  t444 = extract<23:16>(v3112)
  t445 = extract<15:8>(v3112)
  t446 = extract<63:56>(v3138)
  t447 = extract<55:48>(v3138)
  t448 = extract<47:40>(v3138)
  t449 = extract<39:32>(v3138)
  t450 = extract<31:24>(v3138)
  t451 = extract<23:16>(v3138)
  t452 = extract<15:8>(v3138)
  t453 = extract<63:56>(v3151)
  t454 = extract<55:48>(v3151)
  t455 = extract<47:40>(v3151)
  t456 = extract<39:32>(v3151)
  t457 = extract<31:24>(v3151)
  t458 = extract<23:16>(v3151)
  t459 = extract<15:8>(v3151)
  t460 = extract<63:56>(v3177)
  t461 = extract<55:48>(v3177)
  t462 = extract<47:40>(v3177)
  t463 = extract<39:32>(v3177)
  t464 = extract<31:24>(v3177)
  t465 = extract<23:16>(v3177)
  t466 = extract<15:8>(v3177)
  t467 = extract<63:56>(v3203)
  t468 = extract<55:48>(v3203)
  t469 = extract<47:40>(v3203)
  t470 = extract<39:32>(v3203)
  t471 = extract<31:24>(v3203)
  t472 = extract<23:16>(v3203)
  t473 = extract<15:8>(v3203)
  t474 = extract<63:56>(v3216)
  t475 = extract<55:48>(v3216)
  t476 = extract<47:40>(v3216)
  t477 = extract<39:32>(v3216)
  t478 = extract<31:24>(v3216)
  t479 = extract<23:16>(v3216)
  t480 = extract<15:8>(v3216)
  t481 = extract<63:56>(v3255)
  t482 = extract<55:48>(v3255)
  t483 = extract<47:40>(v3255)
  t484 = extract<39:32>(v3255)
  t485 = extract<31:24>(v3255)
  t486 = extract<23:16>(v3255)
  t487 = extract<15:8>(v3255)
  t488 = extract<63:56>(v3680)
  t489 = extract<55:48>(v3680)
  t490 = extract<47:40>(v3680)
  t491 = extract<39:32>(v3680)
  t492 = extract<31:24>(v3680)
  t493 = extract<23:16>(v3680)
  t494 = extract<15:8>(v3680)
  t495 = extract<63:56>(v3808)
  t496 = extract<55:48>(v3808)
  t497 = extract<47:40>(v3808)
  t498 = extract<39:32>(v3808)
  t499 = extract<31:24>(v3808)
  t500 = extract<23:16>(v3808)
  t501 = extract<15:8>(v3808)
  t502 = extract<63:56>(v3934)
  t503 = extract<55:48>(v3934)
  t504 = extract<47:40>(v3934)
  t505 = extract<39:32>(v3934)
  t506 = extract<31:24>(v3934)
  t507 = extract<23:16>(v3934)
  t508 = extract<15:8>(v3934)
  t509 = extract<63:56>(v3998)
  t510 = extract<55:48>(v3998)
  t511 = extract<47:40>(v3998)
  t512 = extract<39:32>(v3998)
  t513 = extract<31:24>(v3998)
  t514 = extract<23:16>(v3998)
  t515 = extract<15:8>(v3998)
  t516 = extract<63:56>(v6238)
  t517 = extract<55:48>(v6238)
  t518 = extract<47:40>(v6238)
  t519 = extract<39:32>(v6238)
  t520 = extract<31:24>(v6238)
  t521 = extract<23:16>(v6238)
  t522 = extract<15:8>(v6238)
  t523 = extract<63:56>(v6263)
  t524 = extract<55:48>(v6263)
  t525 = extract<47:40>(v6263)
  t526 = extract<39:32>(v6263)
  t527 = extract<31:24>(v6263)
  t528 = extract<23:16>(v6263)
  t529 = extract<15:8>(v6263)
  t530 = extract<63:56>(v6345)
  t531 = extract<55:48>(v6345)
  t532 = extract<47:40>(v6345)
  t533 = extract<39:32>(v6345)
  t534 = extract<31:24>(v6345)
  t535 = extract<23:16>(v6345)
  t536 = extract<15:8>(v6345)
  t537 = -(v6329)
  t538 = (v6336 - v6329)
  t539 = ((extract<31:0>(v6378) + extract<31:0>(v6345)) + zext<?>(v6382))
  t540 = extract<63:56>(v6823)
  t541 = extract<55:48>(v6823)
  t542 = extract<47:40>(v6823)
  t543 = extract<39:32>(v6823)
  t544 = extract<31:24>(v6823)
  t545 = extract<23:16>(v6823)
  t546 = extract<15:8>(v6823)
  t547 = (v6263 - v6858)
  t548 = extract<63:56>(v6894)
  t549 = extract<55:48>(v6894)
  t550 = extract<47:40>(v6894)
  t551 = extract<39:32>(v6894)
  t552 = extract<31:24>(v6894)
  t553 = extract<23:16>(v6894)
  t554 = extract<15:8>(v6894)
  t555 = (v6894 - 0x44)
  t556 = ((extract<31:0>(v6882) + extract<31:0>(v6345)) + zext<?>(v6914))
  t557 = extract<63:56>(v7450)
  t558 = extract<55:48>(v7450)
  t559 = extract<47:40>(v7450)
  t560 = extract<39:32>(v7450)
  t561 = extract<31:24>(v7450)
  t562 = extract<23:16>(v7450)
  t563 = extract<15:8>(v7450)
  t564 = -(v7427)
  t565 = (v7450 - v7427)
  t566 = ((extract<31:0>(v7490) + extract<31:0>(v6345)) + zext<?>(v7494))
  t567 = (v9341 - v9348)
  t568 = ((v9356 == 0) ? 0x1 : 0x0)
  t569 = (v9415 - v9422)
  t570 = ((v9430 == 0) ? 0x1 : 0x0)
  t571 = extract<31:0>(v9432)
  t572 = (v9487 - v9504)
  t573 = ((v9512 == 0) ? 0x1 : 0x0)
  t574 = extract<63:56>(v10744)
  t575 = extract<55:48>(v10744)
  t576 = extract<47:40>(v10744)
  t577 = extract<39:32>(v10744)
  t578 = extract<31:24>(v10744)
  t579 = extract<23:16>(v10744)
  t580 = extract<15:8>(v10744)
  t581 = extract<63:56>(v10767)
  t582 = extract<55:48>(v10767)
  t583 = extract<47:40>(v10767)
  t584 = extract<39:32>(v10767)
  t585 = extract<31:24>(v10767)
  t586 = extract<23:16>(v10767)
  t587 = extract<15:8>(v10767)
  t588 = extract<63:56>(v10811)
  t589 = extract<55:48>(v10811)
  t590 = extract<47:40>(v10811)
  t591 = extract<39:32>(v10811)
  t592 = extract<31:24>(v10811)
  t593 = extract<23:16>(v10811)
  t594 = extract<15:8>(v10811)
  t595 = extract<63:56>(v10893)
  t596 = extract<55:48>(v10893)
  t597 = extract<47:40>(v10893)
  t598 = extract<39:32>(v10893)
  t599 = extract<31:24>(v10893)
  t600 = extract<23:16>(v10893)
  t601 = extract<15:8>(v10893)
  t602 = extract<63:56>(v10921)
  t603 = extract<55:48>(v10921)
  t604 = extract<47:40>(v10921)
  t605 = extract<39:32>(v10921)
  t606 = extract<31:24>(v10921)
  t607 = extract<23:16>(v10921)
  t608 = extract<15:8>(v10921)
  t609 = extract<63:56>(v10958)
  t610 = extract<55:48>(v10958)
  t611 = extract<47:40>(v10958)
  t612 = extract<39:32>(v10958)
  t613 = extract<31:24>(v10958)
  t614 = extract<23:16>(v10958)
  t615 = extract<15:8>(v10958)
  t616 = extract<63:56>(v10976)
  t617 = extract<55:48>(v10976)
  t618 = extract<47:40>(v10976)
  t619 = extract<39:32>(v10976)
  t620 = extract<31:24>(v10976)
  t621 = extract<23:16>(v10976)
  t622 = extract<15:8>(v10976)
  t623 = extract<63:56>(v11013)
  t624 = extract<55:48>(v11013)
  t625 = extract<47:40>(v11013)
  t626 = extract<39:32>(v11013)
  t627 = extract<31:24>(v11013)
  t628 = extract<23:16>(v11013)
  t629 = extract<15:8>(v11013)
  t630 = (v10942 - v10996)
  t631 = (v11013 - v10996)
  t632 = ((extract<31:0>(v11055) + 0x1f) + zext<?>(v11059))
  t633 = extract<31:0>(v10835)
  t634 = (v11074 << 0x15)
  t635 = (v11077 - extract<31:0>(v10835))
  t636 = (v11117 - v10951)
  t637 = (extract<31:0>(v11110) + zext<?>(v11121))
  t638 = (v11117 - v10767)
  t639 = (v11127 - zext<?>(v11151))
  t640 = (0x1fffff & v11157)
  t641 = (0x200000 & v11157)
  t642 = (extract<31:0>(v11186) + v11085)
  t643 = (v11188 - v11157)
  t644 = (extract<31:0>(v10803) + v11085)
  t645 = (extract<31:0>(v11096) + v11206)
  t646 = (v11168 * 0x1ffffb)
  t647 = (v11197 << 0x15)
  t648 = (v11246 - v10811)
  t649 = ((extract<31:0>(v11103) + v11215) + zext<?>(v11250))
  t650 = (v11231 - v11246)
  t651 = ((v11256 + v11224) + zext<?>(v11267))
  t652 = extract<31:0>((v11179 + (v11179 * 0x4)))
  t653 = (v11273 - v11282)
  t654 = (v11285 + v11238)
  t655 = (v11294 + v11065)
  t656 = extract<63:56>(v11442)
  t657 = extract<55:48>(v11442)
  t658 = extract<47:40>(v11442)
  t659 = extract<39:32>(v11442)
  t660 = extract<31:24>(v11442)
  t661 = extract<23:16>(v11442)
  t662 = extract<15:8>(v11442)
  t663 = extract<63:56>(v11642)
  t664 = extract<55:48>(v11642)
  t665 = extract<47:40>(v11642)
  t666 = extract<39:32>(v11642)
  t667 = extract<31:24>(v11642)
  t668 = extract<23:16>(v11642)
  t669 = extract<15:8>(v11642)
  t670 = extract<63:56>(v12095)
  t671 = extract<55:48>(v12095)
  t672 = extract<47:40>(v12095)
  t673 = extract<39:32>(v12095)
  t674 = extract<31:24>(v12095)
  t675 = extract<23:16>(v12095)
  t676 = extract<15:8>(v12095)
  t677 = extract<63:56>(v12363)
  t678 = extract<55:48>(v12363)
  t679 = extract<47:40>(v12363)
  t680 = extract<39:32>(v12363)
  t681 = extract<31:24>(v12363)
  t682 = extract<23:16>(v12363)
  t683 = extract<15:8>(v12363)
  t684 = extract<63:56>(v12822)
  t685 = extract<55:48>(v12822)
  t686 = extract<47:40>(v12822)
  t687 = extract<39:32>(v12822)
  t688 = extract<31:24>(v12822)
  t689 = extract<23:16>(v12822)
  t690 = extract<15:8>(v12822)
  t691 = extract<63:56>(v12730)
  t692 = extract<55:48>(v12730)
  t693 = extract<47:40>(v12730)
  t694 = extract<39:32>(v12730)
  t695 = extract<31:24>(v12730)
  t696 = extract<23:16>(v12730)
  t697 = extract<15:8>(v12730)
  t698 = extract<63:56>(v13273)
  t699 = extract<55:48>(v13273)
  t700 = extract<47:40>(v13273)
  t701 = extract<39:32>(v13273)
  t702 = extract<31:24>(v13273)
  t703 = extract<23:16>(v13273)
  t704 = extract<15:8>(v13273)
  t705 = extract<63:56>(v13488)
  t706 = extract<55:48>(v13488)
  t707 = extract<47:40>(v13488)
  t708 = extract<39:32>(v13488)
  t709 = extract<31:24>(v13488)
  t710 = extract<23:16>(v13488)
  t711 = extract<15:8>(v13488)
  t712 = extract<63:56>(v13853)
  t713 = extract<55:48>(v13853)
  t714 = extract<47:40>(v13853)
  t715 = extract<39:32>(v13853)
  t716 = extract<31:24>(v13853)
  t717 = extract<23:16>(v13853)
  t718 = extract<15:8>(v13853)
  t719 = extract<63:56>(v13893)
  t720 = extract<55:48>(v13893)
  t721 = extract<47:40>(v13893)
  t722 = extract<39:32>(v13893)
  t723 = extract<31:24>(v13893)
  t724 = extract<23:16>(v13893)
  t725 = extract<15:8>(v13893)
  t726 = extract<63:56>(v14068)
  t727 = extract<55:48>(v14068)
  t728 = extract<47:40>(v14068)
  t729 = extract<39:32>(v14068)
  t730 = extract<31:24>(v14068)
  t731 = extract<23:16>(v14068)
  t732 = extract<15:8>(v14068)
  t733 = extract<63:56>(v14096)
  t734 = extract<55:48>(v14096)
  t735 = extract<47:40>(v14096)
  t736 = extract<39:32>(v14096)
  t737 = extract<31:24>(v14096)
  t738 = extract<23:16>(v14096)
  t739 = extract<15:8>(v14096)
  t740 = extract<63:56>(v14109)
  t741 = extract<55:48>(v14109)
  t742 = extract<47:40>(v14109)
  t743 = extract<39:32>(v14109)
  t744 = extract<31:24>(v14109)
  t745 = extract<23:16>(v14109)
  t746 = extract<15:8>(v14109)
  t747 = extract<63:56>(v14187)
  t748 = extract<55:48>(v14187)
  t749 = extract<47:40>(v14187)
  t750 = extract<39:32>(v14187)
  t751 = extract<31:24>(v14187)
  t752 = extract<23:16>(v14187)
  t753 = extract<15:8>(v14187)
  t754 = extract<63:56>(v14213)
  t755 = extract<55:48>(v14213)
  t756 = extract<47:40>(v14213)
  t757 = extract<39:32>(v14213)
  t758 = extract<31:24>(v14213)
  t759 = extract<23:16>(v14213)
  t760 = extract<15:8>(v14213)
  t761 = extract<63:56>(v14226)
  t762 = extract<55:48>(v14226)
  t763 = extract<47:40>(v14226)
  t764 = extract<39:32>(v14226)
  t765 = extract<31:24>(v14226)
  t766 = extract<23:16>(v14226)
  t767 = extract<15:8>(v14226)
  t768 = extract<63:56>(v14252)
  t769 = extract<55:48>(v14252)
  t770 = extract<47:40>(v14252)
  t771 = extract<39:32>(v14252)
  t772 = extract<31:24>(v14252)
  t773 = extract<23:16>(v14252)
  t774 = extract<15:8>(v14252)
  t775 = extract<63:56>(v14278)
  t776 = extract<55:48>(v14278)
  t777 = extract<47:40>(v14278)
  t778 = extract<39:32>(v14278)
  t779 = extract<31:24>(v14278)
  t780 = extract<23:16>(v14278)
  t781 = extract<15:8>(v14278)
  t782 = extract<63:56>(v14291)
  t783 = extract<55:48>(v14291)
  t784 = extract<47:40>(v14291)
  t785 = extract<39:32>(v14291)
  t786 = extract<31:24>(v14291)
  t787 = extract<23:16>(v14291)
  t788 = extract<15:8>(v14291)
  t789 = extract<63:56>(v14330)
  t790 = extract<55:48>(v14330)
  t791 = extract<47:40>(v14330)
  t792 = extract<39:32>(v14330)
  t793 = extract<31:24>(v14330)
  t794 = extract<23:16>(v14330)
  t795 = extract<15:8>(v14330)
  t796 = extract<63:56>(v14755)
  t797 = extract<55:48>(v14755)
  t798 = extract<47:40>(v14755)
  t799 = extract<39:32>(v14755)
  t800 = extract<31:24>(v14755)
  t801 = extract<23:16>(v14755)
  t802 = extract<15:8>(v14755)
  t803 = extract<63:56>(v14883)
  t804 = extract<55:48>(v14883)
  t805 = extract<47:40>(v14883)
  t806 = extract<39:32>(v14883)
  t807 = extract<31:24>(v14883)
  t808 = extract<23:16>(v14883)
  t809 = extract<15:8>(v14883)
  t810 = extract<63:56>(v15009)
  t811 = extract<55:48>(v15009)
  t812 = extract<47:40>(v15009)
  t813 = extract<39:32>(v15009)
  t814 = extract<31:24>(v15009)
  t815 = extract<23:16>(v15009)
  t816 = extract<15:8>(v15009)
  t817 = extract<63:56>(v15073)
  t818 = extract<55:48>(v15073)
  t819 = extract<47:40>(v15073)
  t820 = extract<39:32>(v15073)
  t821 = extract<31:24>(v15073)
  t822 = extract<23:16>(v15073)
  t823 = extract<15:8>(v15073)
  t824 = extract<63:56>(v17313)
  t825 = extract<55:48>(v17313)
  t826 = extract<47:40>(v17313)
  t827 = extract<39:32>(v17313)
  t828 = extract<31:24>(v17313)
  t829 = extract<23:16>(v17313)
  t830 = extract<15:8>(v17313)
  t831 = extract<63:56>(v17338)
  t832 = extract<55:48>(v17338)
  t833 = extract<47:40>(v17338)
  t834 = extract<39:32>(v17338)
  t835 = extract<31:24>(v17338)
  t836 = extract<23:16>(v17338)
  t837 = extract<15:8>(v17338)
  t838 = extract<63:56>(v17420)
  t839 = extract<55:48>(v17420)
  t840 = extract<47:40>(v17420)
  t841 = extract<39:32>(v17420)
  t842 = extract<31:24>(v17420)
  t843 = extract<23:16>(v17420)
  t844 = extract<15:8>(v17420)
  t845 = -(v17404)
  t846 = (v17411 - v17404)
  t847 = ((extract<31:0>(v17453) + extract<31:0>(v17420)) + zext<?>(v17457))
  t848 = (v17338 - v17933)
  t849 = extract<63:56>(v17969)
  t850 = extract<55:48>(v17969)
  t851 = extract<47:40>(v17969)
  t852 = extract<39:32>(v17969)
  t853 = extract<31:24>(v17969)
  t854 = extract<23:16>(v17969)
  t855 = extract<15:8>(v17969)
  t856 = (v17969 - 0x44)
  t857 = ((extract<31:0>(v17957) + extract<31:0>(v17420)) + zext<?>(v17989))
  t858 = extract<63:56>(v18525)
  t859 = extract<55:48>(v18525)
  t860 = extract<47:40>(v18525)
  t861 = extract<39:32>(v18525)
  t862 = extract<31:24>(v18525)
  t863 = extract<23:16>(v18525)
  t864 = extract<15:8>(v18525)
  t865 = -(v18502)
  t866 = (v18525 - v18502)
  t867 = ((extract<31:0>(v18565) + extract<31:0>(v17420)) + zext<?>(v18569))
  t868 = (v20416 - v20423)
  t869 = ((v20431 == 0) ? 0x1 : 0x0)
  t870 = (v20490 - v20497)
  t871 = ((v20505 == 0) ? 0x1 : 0x0)
  t872 = extract<31:0>(v20507)
  t873 = (v20562 - v20579)
  t874 = ((v20587 == 0) ? 0x1 : 0x0)
  t875 = (((((((v20505 == 0) ? 0x1 : 0x0) | ((v20431 == 0) ? 0x1 : 0x0)) | ((v20587 == 0) ? 0x1 : 0x0)) & 0x1) & v20153) & 0x1)
  t876 = zext<?>(v20718)
  t877 = (v20719 & 0x1)
  t878 = extract<63:56>(v20723)
  t879 = extract<55:48>(v20723)
  t880 = extract<47:40>(v20723)
  t881 = extract<39:32>(v20723)
  t882 = extract<31:24>(v20722)
  t883 = extract<23:16>(v20722)
  t884 = extract<15:8>(v20722)
  t885 = extract<63:56>(v21715)
  t886 = extract<55:48>(v21715)
  t887 = extract<47:40>(v21715)
  t888 = extract<39:32>(v21715)
  t889 = extract<31:24>(v21715)
  t890 = extract<23:16>(v21715)
  t891 = extract<15:8>(v21715)
  t892 = extract<63:56>(v21822)
  t893 = extract<55:48>(v21822)
  t894 = extract<47:40>(v21822)
  t895 = extract<39:32>(v21822)
  t896 = extract<31:24>(v21822)
  t897 = extract<23:16>(v21822)
  t898 = extract<15:8>(v21822)
  t899 = extract<63:56>(v21845)
  t900 = extract<55:48>(v21845)
  t901 = extract<47:40>(v21845)
  t902 = extract<39:32>(v21845)
  t903 = extract<31:24>(v21845)
  t904 = extract<23:16>(v21845)
  t905 = extract<15:8>(v21845)
  t906 = extract<63:56>(v21889)
  t907 = extract<55:48>(v21889)
  t908 = extract<47:40>(v21889)
  t909 = extract<39:32>(v21889)
  t910 = extract<31:24>(v21889)
  t911 = extract<23:16>(v21889)
  t912 = extract<15:8>(v21889)
  t913 = extract<63:56>(v21971)
  t914 = extract<55:48>(v21971)
  t915 = extract<47:40>(v21971)
  t916 = extract<39:32>(v21971)
  t917 = extract<31:24>(v21971)
  t918 = extract<23:16>(v21971)
  t919 = extract<15:8>(v21971)
  t920 = extract<63:56>(v21999)
  t921 = extract<55:48>(v21999)
  t922 = extract<47:40>(v21999)
  t923 = extract<39:32>(v21999)
  t924 = extract<31:24>(v21999)
  t925 = extract<23:16>(v21999)
  t926 = extract<15:8>(v21999)
  t927 = extract<63:56>(v22036)
  t928 = extract<55:48>(v22036)
  t929 = extract<47:40>(v22036)
  t930 = extract<39:32>(v22036)
  t931 = extract<31:24>(v22036)
  t932 = extract<23:16>(v22036)
  t933 = extract<15:8>(v22036)
  t934 = extract<63:56>(v22054)
  t935 = extract<55:48>(v22054)
  t936 = extract<47:40>(v22054)
  t937 = extract<39:32>(v22054)
  t938 = extract<31:24>(v22054)
  t939 = extract<23:16>(v22054)
  t940 = extract<15:8>(v22054)
  t941 = extract<63:56>(v22091)
  t942 = extract<55:48>(v22091)
  t943 = extract<47:40>(v22091)
  t944 = extract<39:32>(v22091)
  t945 = extract<31:24>(v22091)
  t946 = extract<23:16>(v22091)
  t947 = extract<15:8>(v22091)
  t948 = (v22020 - v22074)
  t949 = (v22091 - v22074)
  t950 = ((extract<31:0>(v22133) + 0x1f) + zext<?>(v22137))
  t951 = extract<31:0>(v21913)
  t952 = (v22152 << 0x15)
  t953 = (v22155 - extract<31:0>(v21913))
  t954 = (v22195 - v22029)
  t955 = (extract<31:0>(v22188) + zext<?>(v22199))
  t956 = (v22195 - v21845)
  t957 = (v22205 - zext<?>(v22229))
  t958 = (0x1fffff & v22235)
  t959 = (0x200000 & v22235)
  t960 = (extract<31:0>(v22264) + v22163)
  t961 = (v22266 - v22235)
  t962 = (extract<31:0>(v21881) + v22163)
  t963 = (extract<31:0>(v22174) + v22284)
  t964 = (v22246 * 0x1ffffb)
  t965 = (v22275 << 0x15)
  t966 = (v22324 - v21889)
  t967 = ((extract<31:0>(v22181) + v22293) + zext<?>(v22328))
  t968 = (v22309 - v22324)
  t969 = ((v22334 + v22302) + zext<?>(v22345))
  t970 = extract<31:0>((v22257 + (v22257 * 0x4)))
  t971 = (v22351 - v22360)
  t972 = (v22363 + v22316)
  t973 = (v22372 + v22143)
  t974 = extract<63:56>(v22584)
  t975 = extract<55:48>(v22584)
  t976 = extract<47:40>(v22584)
  t977 = extract<39:32>(v22584)
  t978 = extract<31:24>(v22584)
  t979 = extract<23:16>(v22584)
  t980 = extract<15:8>(v22584)
  t981 = extract<63:56>(v22520)
  t982 = extract<55:48>(v22520)
  t983 = extract<47:40>(v22520)
  t984 = extract<39:32>(v22520)
  t985 = extract<31:24>(v22520)
  t986 = extract<23:16>(v22520)
  t987 = extract<15:8>(v22520)
  t988 = extract<63:56>(v23018)
  t989 = extract<55:48>(v23018)
  t990 = extract<47:40>(v23018)
  t991 = extract<39:32>(v23018)
  t992 = extract<31:24>(v23018)
  t993 = extract<23:16>(v23018)
  t994 = extract<15:8>(v23018)
  t995 = extract<63:56>(v23404)
  t996 = extract<55:48>(v23404)
  t997 = extract<47:40>(v23404)
  t998 = extract<39:32>(v23404)
  t999 = extract<31:24>(v23404)
  t1000 = extract<23:16>(v23404)
  t1001 = extract<15:8>(v23404)
  t1002 = extract<63:56>(v23441)
  t1003 = extract<55:48>(v23441)
  t1004 = extract<47:40>(v23441)
  t1005 = extract<39:32>(v23441)
  t1006 = extract<31:24>(v23441)
  t1007 = extract<23:16>(v23441)
  t1008 = extract<15:8>(v23441)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14169e568: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419a7e93: mov rbp, rsp
    rbp = v2783;

    // 0x1419a7e9d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419a7ea8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1419a7eb4: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1419a7ebc: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1419a7f09: mov rsi, rcx
    rsi = v2899;

    // 0x1419a7f1d: mov rax, r13
    rax = v2916;

    // 0x1419a7f30: or rsi, rdx
    rsi = v2901;

    // 0x1419a7f3e: imul rcx, rsi
    rcx = v2936;

    // 0x1419a7f48: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419a7f69: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1419a7f72: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1419a7f99: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1419a7fc3: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1419a7fd2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419a7fe1: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1419a7fed: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1419a800b: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1419a8026: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1419a8035: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1419a8062: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1419a8071: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x1419a809f: mov rcx, rbx
    rcx = v2833;

    // 0x1419a80cd: mov r14, r13
    r14 = v2916;

    // 0x1419a80e0: mov r14, r11
    r14 = v3361;

    // 0x1419a80f7: sub r15, r14
    r15 = v3384;

    // 0x1419a810e: sub r11, r14
    r11 = v3361;

    // 0x1419a8114: add r9, r14
    r9 = v3429;

    // 0x1419a811b: sub r11, r12
    r11 = v3421;

    // 0x1419a811e: add r9, r12
    r9 = v3437;

    // 0x1419a8125: add r9, r11
    r9 = v3457;

    // 0x1419a814a: mov r9, r13
    r9 = v2916;

    // 0x1419a8160: mov r15, r8
    r15 = v2880;

    // 0x1419a8167: imul r14, r9
    r14 = v3513;

    // 0x1419a818c: mov rbx, r13
    rbx = v2916;

    // 0x1419a819f: imul r14, r9
    r14 = v3586;

    // 0x1419a81a6: mov r12, rdi
    r12 = v2831;

    // 0x1419a81c7: mov rbx, r13
    rbx = v2916;

    // 0x1419a81da: imul r14, r9
    r14 = v3650;

    // 0x1419a81ee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3138;

    // 0x1419a8203: mov r11, r13
    r11 = v2916;

    // 0x1419a8216: imul rbx, r9
    rbx = v3714;

    // 0x1419a822a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3008;

    // 0x1419a8242: mov r11, r13
    r11 = v2916;

    // 0x1419a8255: imul rbx, r9
    rbx = v3778;

    // 0x1419a8269: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3034;

    // 0x1419a827e: mov r10, r13
    r10 = v2916;

    // 0x1419a8291: imul r11, r9
    r11 = v3842;

    // 0x1419a82b6: mov r10, r13
    r10 = v2916;

    // 0x1419a82c9: imul r11, r9
    r11 = v3904;

    // 0x1419a82dd: mov rax, qword ptr [rbp - 8]
    rax = v3177;

    // 0x1419a82f2: mov r8, r13
    r8 = v2916;

    // 0x1419a8305: imul r10, r9
    r10 = v3968;

    // 0x1419a8319: mov rax, qword ptr [rbp - 0x158]
    rax = v3203;

    // 0x1419a8331: mov r8, r13
    r8 = v2916;

    // 0x1419a8344: imul r10, r9
    r10 = v4032;

    // 0x1419a836a: mov r8, r13
    r8 = v2916;

    // 0x1419a837d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2944;

    // 0x1419a8381: imul r10, rdx
    r10 = v4102;

    // 0x1419a83aa: mov r10, r13
    r10 = v2916;

    // 0x1419a83ad: mov r8, r13
    r8 = v2916;

    // 0x1419a83d1: imul r11, rdx
    r11 = v4170;

    // 0x1419a83d5: mov r13, r12
    r13 = v3606;

    // 0x1419a83ed: mov r8, r10
    r8 = v4156;

    // 0x1419a8400: imul r11, rdx
    r11 = v4235;

    // 0x1419a841a: mov rdx, r12
    rdx = v3606;

    // 0x1419a845a: mov rdx, rcx
    rdx = v3298;

    // 0x1419a8475: mov r11, r8
    r11 = v4355;

    // 0x1419a8478: sub r11, r14
    r11 = v4363;

    // 0x1419a847b: mov rcx, r15
    rcx = v3528;

    // 0x1419a8489: add r11, r14
    r11 = v4317;

    // 0x1419a8491: lea r14, [r11 + rbp]
    r14 = v2795;

    // 0x1419a849f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2861;

    // 0x1419a84af: mov rax, qword ptr [rbp - 0x70]
    rax = v3099;

    // 0x1419a84b3: sub r15, rax
    r15 = v4424;

    // 0x1419a84bb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3086;

    // 0x1419a84c2: sbb r12, rsi
    r12 = v4436;

    // 0x1419a84cd: add r15, rax
    r15 = v4426;

    // 0x1419a84f1: mov rsi, rdx
    rsi = v4330;

    // 0x1419a84f7: mov rdx, r10
    rdx = v4156;

    // 0x1419a8538: imul r11, r9
    r11 = v4520;

    // 0x1419a856b: imul r14, r9
    r14 = v4620;

    // 0x1419a8591: mov rdx, r10
    rdx = v4156;

    // 0x1419a85a4: imul r11, r9
    r11 = v4685;

    // 0x1419a85e6: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4755;

    // 0x1419a8625: sub r8, rdx
    r8 = v4355;

    // 0x1419a8630: add r8, rdx
    r8 = v4817;

    // 0x1419a8638: lea rcx, [r8 + rbp]
    rcx = v2795;

    // 0x1419a8664: mov rax, qword ptr [rbp - 0x130]
    rax = v3060;

    // 0x1419a866b: mov r9, rax
    r9 = v4898;

    // 0x1419a8676: mov r8, rbx
    r8 = v4909;

    // 0x1419a8679: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3047;

    // 0x1419a867d: add r8, rsi
    r8 = v4911;

    // 0x1419a8685: mov rdx, r14
    rdx = v4923;

    // 0x1419a868b: mov r11, rdx
    r11 = v4927;

    // 0x1419a8694: mov r15, r14
    r15 = v4923;

    // 0x1419a869a: mov r13, rax
    r13 = v4898;

    // 0x1419a869d: mov r12, r15
    r12 = v4953;

    // 0x1419a86a5: add rbx, rbx
    rbx = v4944;

    // 0x1419a86a8: mov rcx, r8
    rcx = v4915;

    // 0x1419a86ab: sub rcx, rbx
    rcx = v4979;

    // 0x1419a86ae: sbb rdx, r12
    rdx = v4927;

    // 0x1419a86c0: mov rax, r11
    rax = v4937;

    // 0x1419a86c3: sbb rax, r9
    rax = v5026;

    // 0x1419a86d6: sbb r11, rdx
    r11 = v4937;

    // 0x1419a86d9: mov rdi, r13
    rdi = v5036;

    // 0x1419a86dc: sbb rdi, r15
    rdi = v5078;

    // 0x1419a86e3: or rdi, rdx
    rdi = v5044;

    // 0x1419a870d: mov r13, qword ptr [rbp - 0x90]
    r13 = v3528;

    // 0x1419a871c: add r8, r10
    r8 = v4889;

    // 0x1419a871f: adc rdi, rdx
    rdi = v5121;

    // 0x1419a874e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4499;

    // 0x1419a8755: mov rsi, qword ptr [rbp - 8]
    rsi = v4271;

    // 0x1419a8772: sub rsi, rcx
    rsi = v5248;

    // 0x1419a8779: add rsi, rcx
    rsi = v5256;

    // 0x1419a877c: lea rax, [rsi + rbp]
    rax = v2795;

    // 0x1419a87a4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4134;

    // 0x1419a87d7: mov r8, rdx
    r8 = v5344;

    // 0x1419a88ad: mov r10, qword ptr [rbp - 0x38]
    r10 = v4134;

    // 0x1419a891e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4499;

    // 0x1419a8947: add rdi, rax
    rdi = v5911;

    // 0x1419a8967: mov r14, qword ptr [rbp - 0x90]
    r14 = v3528;

    // 0x1419a8972: mov rax, qword ptr [rbp - 0x20]
    rax = v4156;

    // 0x1419a8979: sub rax, rcx
    rax = v5992;

    // 0x1419a8989: mov r11, qword ptr [rbp - 0x50]
    r11 = v4203;

    // 0x1419a8990: add rdi, rcx
    rdi = v6020;

    // 0x1419a899b: add rdi, rdx
    rdi = v6028;

    // 0x1419a89bf: imul rdx, qword ptr [rbp - 0x30]
    rdx = t1;

    // 0x1419a89e0: mov rcx, r12
    rcx = v6084;

    // 0x1419a89e3: or rcx, rax
    rcx = v6088;

    // 0x1419a89e6: lea rsi, [r12 + rax]
    rsi = v6088;

    // 0x1419a89ea: mov rax, rsi
    rax = v6099;

    // 0x1419a89f5: mov rcx, rsi
    rcx = v6103;

    // 0x1419a89fb: mov r13, rcx
    r13 = v6115;

    // 0x1419a8a02: sub r13, rcx
    r13 = v6124;

    // 0x1419a8a1d: mov r9, rsi
    r9 = v6103;

    // 0x1419a8a35: mov r10, rdi
    r10 = v6183;

    // 0x1419a8a3c: mov rcx, r13
    rcx = v6131;

    // 0x1419a8a43: add r10, r8
    r10 = v6139;

    // 0x1419a8a46: mov r8, r10
    r8 = v6205;

    // 0x1419a8a49: add r10, rcx
    r10 = v6198;

    // 0x1419a8a57: add rdx, r11
    rdx = t2;

    // 0x1419a8a5a: mov r14, rdx
    r14 = v6238;

    // 0x1419a8a5d: mov r11, rdx
    r11 = v6238;

    // 0x1419a8a64: mov rcx, rbx
    rcx = v6154;

    // 0x1419a8a67: and r14, rbx
    r14 = t3;

    // 0x1419a8a71: mov r14, r12
    r14 = v6084;

    // 0x1419a8a7d: lea rbx, [r10 + rdx]
    rbx = v6238;

    // 0x1419a8a81: add rdx, r10
    rdx = v6238;

    // 0x1419a8a84: add rdx, 0x40
    rdx = t4;

    // 0x1419a8a8b: and rbx, rcx
    rbx = t5;

    // 0x1419a8a8e: and rdx, rcx
    rdx = t6;

    // 0x1419a8a91: mov r15, r11
    r15 = v6248;

    // 0x1419a8a94: shr r15, 0x2a
    r15 = t7;

    // 0x1419a8aa1: seta cl
    rcx = t8;

    // 0x1419a8aa7: adc ecx, r15d
    rcx = t9;

    // 0x1419a8ab3: mov r9, r13
    r9 = v6131;

    // 0x1419a8b29: add r15d, ecx
    r15 = t9;

    // 0x1419a8b2c: shl r15, 0x2a
    r15 = t10;

    // 0x1419a8b30: or r15, rdx
    r15 = t11;

    // 0x1419a8b41: mov rax, qword ptr [rbp - 0x20]
    rax = v4156;

    // 0x1419a8b55: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2944;

    // 0x1419a8b59: imul rcx, rsi
    rcx = v6655;

    // 0x1419a8b6b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3479;

    // 0x1419a8b72: mov rax, rcx
    rax = v6696;

    // 0x1419a8b7f: or rax, rdx
    rax = v6700;

    // 0x1419a8b82: lea r13, [rcx + rdx]
    r13 = v6700;

    // 0x1419a8b86: mov r10, r13
    r10 = v6709;

    // 0x1419a8b8c: mov r9, r13
    r9 = v6713;

    // 0x1419a8b9c: mov rax, r13
    rax = v6713;

    // 0x1419a8ba7: mov rcx, rax
    rcx = v6736;

    // 0x1419a8bae: sub rcx, rax
    rcx = v6745;

    // 0x1419a8bb8: mov rax, rcx
    rax = v6752;

    // 0x1419a8bbf: mov rdx, r9
    rdx = v6725;

    // 0x1419a8bcd: mov r8, r11
    r8 = v6782;

    // 0x1419a8bd4: add r8, r14
    r8 = v6760;

    // 0x1419a8bd7: mov rbx, r8
    rbx = v6795;

    // 0x1419a8bda: add r8, rax
    r8 = v6766;

    // 0x1419a8be4: sub rax, r15
    rax = t12;

    // 0x1419a8be7: imul rax, rsi
    rax = v6815;

    // 0x1419a8bf8: mov r12, rdi
    r12 = v6723;

    // 0x1419a8bfb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6238;

    // 0x1419a8bff: lea rax, [r8 + rdi]
    rax = v6854;

    // 0x1419a8c03: and rax, r12
    rax = t13;

    // 0x1419a8c14: seta sil
    rsi = t14;

    // 0x1419a8c18: lea rax, [r8 + rdi]
    rax = v6854;

    // 0x1419a8c1c: add rax, 0x44
    rax = t15;

    // 0x1419a8c20: and rax, r12
    rax = t16;

    // 0x1419a8c2b: adc esi, dword ptr [rbp - 0x30]
    rsi = t17;

    // 0x1419a8c3e: mov rdx, rcx
    rdx = v6752;

    // 0x1419a8c51: mov r14, qword ptr [rbp - 0x70]
    r14 = v4845;

    // 0x1419a8c55: mov r12, qword ptr [rbp - 0x60]
    r12 = v4872;

    // 0x1419a8c6b: mov r14, qword ptr [rbp - 0x118]
    r14 = v3479;

    // 0x1419a8cc7: add edi, esi
    rdi = t17;

    // 0x1419a8cc9: shl rdi, 0x2a
    rdi = t18;

    // 0x1419a8ccd: add rdi, qword ptr [rbp - 0x80]
    rdi = t19;

    // 0x1419a8cdf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4156;

    // 0x1419a8cf3: mov r10, qword ptr [rbp - 0x18]
    r10 = v2944;

    // 0x1419a8cf7: imul rax, r10
    rax = v7215;

    // 0x1419a8d06: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3283;

    // 0x1419a8d0d: mov rax, r11
    rax = v7256;

    // 0x1419a8d10: or rax, r12
    rax = v7024;

    // 0x1419a8d13: lea r8, [r11 + r12]
    r8 = v7024;

    // 0x1419a8d17: mov rdx, r8
    rdx = v7267;

    // 0x1419a8d1d: mov rax, r8
    rax = v7271;

    // 0x1419a8d2d: mov rcx, r8
    rcx = v7271;

    // 0x1419a8d38: mov rbx, rcx
    rbx = v7294;

    // 0x1419a8d3f: sub rbx, rcx
    rbx = v7303;

    // 0x1419a8d4d: mov rcx, rbx
    rcx = v7310;

    // 0x1419a8d54: mov r9, rax
    r9 = v7283;

    // 0x1419a8d62: mov rsi, r14
    rsi = v7351;

    // 0x1419a8d69: add rsi, r13
    rsi = v7318;

    // 0x1419a8d6c: mov r13, rsi
    r13 = v7364;

    // 0x1419a8d6f: add rsi, rcx
    rsi = v7335;

    // 0x1419a8d79: sub rcx, rdi
    rcx = t20;

    // 0x1419a8d7c: imul rcx, r10
    rcx = v7384;

    // 0x1419a8d80: mov r10, r12
    r10 = v7281;

    // 0x1419a8d8d: mov r13, qword ptr [rbp - 0x28]
    r13 = v6238;

    // 0x1419a8d91: lea r12, [rsi + r13]
    r12 = v7423;

    // 0x1419a8d95: and r12, r10
    r12 = t21;

    // 0x1419a8d98: add r13, rsi
    r13 = v7423;

    // 0x1419a8d9b: add r13, 0x48
    r13 = t22;

    // 0x1419a8d9f: and r13, r10
    r13 = t23;

    // 0x1419a8daf: seta r10b
    r10 = t24;

    // 0x1419a8db6: adc r10d, dword ptr [rbp - 0x30]
    r10 = t25;

    // 0x1419a8dc4: mov r9, rbx
    r9 = v7310;

    // 0x1419a8de7: mov rax, qword ptr [rbp - 0x40]
    rax = v5326;

    // 0x1419a8deb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6223;

    // 0x1419a8e25: mov r12, qword ptr [rbp - 0x58]
    r12 = v7405;

    // 0x1419a8e30: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5282;

    // 0x1419a8e34: mov r9, qword ptr [rbp - 8]
    r9 = v5309;

    // 0x1419a8e49: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6040;

    // 0x1419a8e58: mov rax, qword ptr [rbp - 0xf0]
    rax = v6823;

    // 0x1419a8e74: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6677;

    // 0x1419a8e9c: add r14d, r10d
    r14 = t25;

    // 0x1419a8e9f: shl r14, 0x2a
    r14 = t26;

    // 0x1419a8ea3: add r14, qword ptr [rbp - 0x20]
    r14 = t27;

    // 0x1419a8eae: sub rax, r14
    rax = t28;

    // 0x1419a8eb1: imul rax, qword ptr [rbp - 0x18]
    rax = v7802;

    // 0x1419a8ec0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7237;

    // 0x1419a8ed5: mov r9, rcx
    r9 = v7820;

    // 0x1419a8eff: mov r13, r9
    r13 = v7833;

    // 0x1419a8f5f: mov rax, qword ptr [rbp - 0x20]
    rax = v7824;

    // 0x1419a8fd2: mov rax, qword ptr [rbp - 8]
    rax = v7833;

    // 0x1419a8fe1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7824;

    // 0x1419a9057: mov rax, qword ptr [rbp - 0x148]
    rax = v3125;

    // 0x1419a905e: mov rsi, rax
    rsi = v8505;

    // 0x1419a9061: xor rsi, rdx
    rsi = v8503;

    // 0x1419a9068: mov rcx, rsi
    rcx = v8516;

    // 0x1419a906f: mov r9, rsi
    r9 = v8516;

    // 0x1419a9083: mov r8, rax
    r8 = v8505;

    // 0x1419a9086: mov r10, rax
    r10 = v8505;

    // 0x1419a9089: xor r8, rdi
    r8 = v8545;

    // 0x1419a9090: mov rcx, r8
    rcx = v8558;

    // 0x1419a9097: mov rax, r8
    rax = v8558;

    // 0x1419a90b9: mov rdi, r10
    rdi = v8549;

    // 0x1419a90bc: xor rdi, rsi
    rdi = v8609;

    // 0x1419a90c3: mov rcx, rdi
    rcx = v8620;

    // 0x1419a90ca: mov rdx, rdi
    rdx = v8620;

    // 0x1419a90e8: mov rdi, r10
    rdi = v8549;

    // 0x1419a90eb: xor rdi, rsi
    rdi = v8667;

    // 0x1419a90f2: mov rcx, rdi
    rcx = v8678;

    // 0x1419a90f9: mov r8, rdi
    r8 = v8678;

    // 0x1419a9154: mov r8, r10
    r8 = v8549;

    // 0x1419a9157: xor r8, rdi
    r8 = v8798;

    // 0x1419a915e: mov rcx, r8
    rcx = v8809;

    // 0x1419a9165: mov r9, r8
    r9 = v8809;

    // 0x1419a9197: mov r11, rax
    r11 = v8880;

    // 0x1419a91a8: mov r15, qword ptr [rbp - 0x40]
    r15 = v7693;

    // 0x1419a91ac: mov rdx, r15
    rdx = v8902;

    // 0x1419a91af: xor rdx, rax
    rdx = v8900;

    // 0x1419a91b6: mov rcx, rdx
    rcx = v8913;

    // 0x1419a91bd: mov rdi, rdx
    rdi = v8913;

    // 0x1419a91d1: mov r9, r15
    r9 = v8902;

    // 0x1419a91d4: xor r9, r8
    r9 = v8942;

    // 0x1419a91db: mov rcx, r9
    rcx = v8953;

    // 0x1419a91e2: mov r10, r9
    r10 = v8953;

    // 0x1419a91fe: mov rax, qword ptr [rbp - 0x48]
    rax = v4499;

    // 0x1419a9202: mov r12, qword ptr [rbp - 0x78]
    r12 = v3336;

    // 0x1419a9217: sub r8, rbx
    r8 = v9030;

    // 0x1419a9241: mov rdx, r15
    rdx = v8902;

    // 0x1419a9244: xor rdx, rax
    rdx = v9081;

    // 0x1419a924b: mov rcx, rdx
    rcx = v9092;

    // 0x1419a9252: mov r9, rdx
    r9 = v9092;

    // 0x1419a9284: mov rdx, r15
    rdx = v8902;

    // 0x1419a9287: xor rdx, rax
    rdx = v9153;

    // 0x1419a928e: mov rcx, rdx
    rcx = v9164;

    // 0x1419a9295: mov r9, rdx
    r9 = v9164;

    // 0x1419a92ce: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3112;

    // 0x1419a92d5: mov r9, rdx
    r9 = v9239;

    // 0x1419a92d8: xor r9, rsi
    r9 = t29;

    // 0x1419a92db: imul r9, rsi
    r9 = t30;

    // 0x1419a92df: mov rcx, r9
    rcx = v9250;

    // 0x1419a92e2: shr rcx, 0x3c
    rcx = t31;

    // 0x1419a92e6: mov rax, r9
    rax = v9250;

    // 0x1419a92e9: shr rax, 0x20
    rax = t32;

    // 0x1419a92ed: shr rax, cl
    rax = t33;

    // 0x1419a92fa: mov r11, rdx
    r11 = v9239;

    // 0x1419a92fd: xor r11, r10
    r11 = t34;

    // 0x1419a9300: imul r11, r10
    r11 = t35;

    // 0x1419a9304: mov rcx, r11
    rcx = v9290;

    // 0x1419a9307: shr rcx, 0x3c
    rcx = t36;

    // 0x1419a930b: mov r14, r11
    r14 = v9290;

    // 0x1419a930e: shr r14, 0x20
    r14 = t37;

    // 0x1419a9312: shr r14, cl
    r14 = t38;

    // 0x1419a9315: xor rax, r9
    rax = t39;

    // 0x1419a9318: imul rax, rsi
    rax = t40;

    // 0x1419a931c: xor r14, r11
    r14 = t41;

    // 0x1419a931f: imul r14, r10
    r14 = t42;

    // 0x1419a9323: xor r14, rax
    r14 = t43;

    // 0x1419a9333: setne r11b
    r11 = t44;

    // 0x1419a9345: mov r9, rdx
    r9 = v9239;

    // 0x1419a9348: xor r9, rsi
    r9 = t45;

    // 0x1419a934b: imul r9, rsi
    r9 = t46;

    // 0x1419a934f: mov rcx, r9
    rcx = v9375;

    // 0x1419a9352: shr rcx, 0x3c
    rcx = t47;

    // 0x1419a9356: mov r10, r9
    r10 = v9375;

    // 0x1419a9359: shr r10, 0x20
    r10 = t48;

    // 0x1419a935d: shr r10, cl
    r10 = t49;

    // 0x1419a9360: xor r10, r9
    r10 = t50;

    // 0x1419a9363: imul r10, rsi
    r10 = t51;

    // 0x1419a9367: xor r10, rax
    r10 = t52;

    // 0x1419a9377: setne r14b
    r14 = t53;

    // 0x1419a9389: xor rdx, rsi
    rdx = t54;

    // 0x1419a938c: imul rdx, rsi
    rdx = t55;

    // 0x1419a9390: mov rcx, rdx
    rcx = v9447;

    // 0x1419a9393: shr rcx, 0x3c
    rcx = t56;

    // 0x1419a9397: mov r10, rdx
    r10 = v9447;

    // 0x1419a939a: shr r10, 0x20
    r10 = t57;

    // 0x1419a939e: shr r10, cl
    r10 = t58;

    // 0x1419a93a1: xor r10, rdx
    r10 = t59;

    // 0x1419a93a4: imul r10, rsi
    r10 = t60;

    // 0x1419a93a8: xor r10, rax
    r10 = t61;

    // 0x1419a93ab: mov eax, r14d
    rax = t62;

    // 0x1419a93ae: or al, r11b
    rax = t63;

    // 0x1419a93be: setne r11b
    r11 = t64;

    // 0x1419a93d0: xor r15, rdx
    r15 = v9520;

    // 0x1419a93d7: mov rcx, r15
    rcx = v9529;

    // 0x1419a93de: mov r10, r15
    r10 = v9529;

    // 0x1419a93e5: shr r10, cl
    r10 = v9544;

    // 0x1419a93f9: add r8, rbx
    r8 = v9004;

    // 0x1419a93fc: mov rcx, r10
    rcx = v9569;

    // 0x1419a93ff: sub rcx, r8
    rcx = v9595;

    // 0x1419a940f: or al, r11b
    rax = t65;

    // 0x1419a9412: and al, r12b
    rax = t66;

    // 0x1419a9415: and al, byte ptr [rbp - 0x28]
    rax = t66;

    // 0x1419a9418: and al, byte ptr [rbp - 0xa0]
    rax = t66;

    // 0x1419a942c: add rsi, r8
    rsi = v9587;

    // 0x1419a9439: mov r14, qword ptr [rbp - 0x38]
    r14 = v4134;

    // 0x1419a943d: mov rdx, r14
    rdx = v9677;

    // 0x1419a9440: xor rdx, rax
    rdx = v9675;

    // 0x1419a9447: mov rcx, rdx
    rcx = v9688;

    // 0x1419a944e: mov r9, rdx
    r9 = v9688;

    // 0x1419a9462: mov r8, r14
    r8 = v9677;

    // 0x1419a9465: xor r8, rdi
    r8 = v9717;

    // 0x1419a946c: mov rcx, r8
    rcx = v9728;

    // 0x1419a9473: mov r10, r8
    r10 = v9728;

    // 0x1419a948b: mov r12, qword ptr [rbp - 0x48]
    r12 = v4499;

    // 0x1419a9492: mov r11, qword ptr [rbp - 0x90]
    r11 = v3528;

    // 0x1419a94a6: sub rdi, rsi
    rdi = v9792;

    // 0x1419a94db: mov rdx, r14
    rdx = v9677;

    // 0x1419a94de: xor rdx, rax
    rdx = v9854;

    // 0x1419a94e5: mov rcx, rdx
    rcx = v9865;

    // 0x1419a94ec: mov r8, rdx
    r8 = v9865;

    // 0x1419a9529: mov r8, r14
    r8 = v9677;

    // 0x1419a952c: xor r8, rdx
    r8 = v9949;

    // 0x1419a9533: mov rcx, r8
    rcx = v9960;

    // 0x1419a953a: mov r10, r8
    r10 = v9960;

    // 0x1419a956d: mov r11, rcx
    r11 = v10030;

    // 0x1419a957a: mov r10, r14
    r10 = v9677;

    // 0x1419a957d: xor r10, r8
    r10 = v10039;

    // 0x1419a9584: mov rcx, r10
    rcx = v10050;

    // 0x1419a958b: mov rdx, r10
    rdx = v10050;

    // 0x1419a95b0: mov r15, qword ptr [rbp - 0x88]
    r15 = v3008;

    // 0x1419a95b7: mov r8, r15
    r8 = v10117;

    // 0x1419a95c1: mov rcx, r8
    rcx = v10128;

    // 0x1419a95c8: mov r10, r8
    r10 = v10128;

    // 0x1419a95df: mov r9, rcx
    r9 = v10159;

    // 0x1419a95fa: mov rdx, r15
    rdx = v10117;

    // 0x1419a9604: mov rcx, rdx
    rcx = v10202;

    // 0x1419a960b: mov r8, rdx
    r8 = v10202;

    // 0x1419a961c: mov rax, r9
    rax = v10167;

    // 0x1419a961f: sub rax, rsi
    rax = v10242;

    // 0x1419a9622: sub rax, rdi
    rax = v10244;

    // 0x1419a962d: add r13, rsi
    r13 = v9667;

    // 0x1419a9630: mov r14, qword ptr [rbp - 0x98]
    r14 = v2861;

    // 0x1419a9647: sub r9, r13
    r9 = v10285;

    // 0x1419a964a: add r13, qword ptr [rbp - 0x168]
    r13 = v2805;

    // 0x1419a965f: add r13, r9
    r13 = v10295;

    // 0x1419a9680: mov r8, r15
    r8 = v10117;

    // 0x1419a968a: mov rcx, r8
    rcx = v10360;

    // 0x1419a9691: mov r11, r8
    r11 = v10360;

    // 0x1419a96c4: mov r8, r15
    r8 = v10117;

    // 0x1419a96ce: mov rcx, r8
    rcx = v10434;

    // 0x1419a96d5: mov r11, r8
    r11 = v10434;

    // 0x1419a9706: mov r11, r15
    r11 = v10117;

    // 0x1419a9710: mov rcx, r11
    rcx = v10508;

    // 0x1419a9717: mov r8, r11
    r8 = v10508;

    // 0x1419a972b: sub r8, rsi
    r8 = v10548;

    // 0x1419a972e: sub r8, rdi
    r8 = v10555;

    // 0x1419a9731: sub r8, rax
    r8 = v10563;

    // 0x1419a9734: sub r8, r9
    r8 = v10571;

    // 0x1419a975a: add rcx, r13
    rcx = v10320;

    // 0x1419a9772: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2818;

    // 0x1419a9779: imul rcx, rsi
    rcx = t67;

    // 0x1419a977f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8858;

    // 0x1419a9790: or rbx, qword ptr [rbp - 8]
    rbx = v10682;

    // 0x1419a9794: imul rbx, rsi
    rbx = v10660;

    // 0x1419a97a2: mov rdx, rbx
    rdx = v10691;

    // 0x1419a97a5: imul rdx, rdi
    rdx = t68;

    // 0x1419a97a9: add rdx, rcx
    rdx = t69;

    // 0x1419a97ac: mov r15, rdx
    r15 = v10703;

    // 0x1419a97af: imul rbx, rax
    rbx = t70;

    // 0x1419a97bd: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t71;

    // 0x1419a97c5: mov rcx, rdi
    rcx = v10719;

    // 0x1419a97d2: or rcx, rax
    rcx = t72;

    // 0x1419a97d5: add rax, rdi
    rax = t73;

    // 0x1419a97d8: mov r12, rax
    r12 = v10734;

    // 0x1419a97db: sub rax, rcx
    rax = t74;

    // 0x1419a97e5: mov r9, rax
    r9 = v10744;

    // 0x1419a97f2: and r9, r14
    r9 = t75;

    // 0x1419a9801: and rcx, rax
    rcx = t76;

    // 0x1419a9804: mov r11, rcx
    r11 = v10787;

    // 0x1419a9807: shl r11, 0x15
    r11 = t77;

    // 0x1419a980b: sub r11, rcx
    r11 = t78;

    // 0x1419a980e: imul rax, rcx, 0x1ffffb
    rax = t79;

    // 0x1419a981c: mov rdx, r11
    rdx = v10803;

    // 0x1419a981f: shl rdx, 0x15
    rdx = t80;

    // 0x1419a9823: shr r9, 0x15
    r9 = t81;

    // 0x1419a9827: imul r10, r9, 0x1ffffb
    r10 = t82;

    // 0x1419a982e: mov rsi, r10
    rsi = v10842;

    // 0x1419a9831: shl rsi, 0x15
    rsi = t83;

    // 0x1419a9835: add rsi, rax
    rsi = t84;

    // 0x1419a9838: mov rcx, rsi
    rcx = v10855;

    // 0x1419a983b: add rsi, rdx
    rsi = t85;

    // 0x1419a9848: mov rax, qword ptr [rbp - 0x120]
    rax = v2818;

    // 0x1419a984f: imul r13, rax
    r13 = t86;

    // 0x1419a9853: add r13, rbx
    r13 = t87;

    // 0x1419a985b: add r15, r13
    r15 = v10711;

    // 0x1419a9872: imul rdx, rax
    rdx = t88;

    // 0x1419a987d: mov r15, qword ptr [rbp - 0x50]
    r15 = v4203;

    // 0x1419a9881: mov r8, r15
    r8 = v10936;

    // 0x1419a9884: mov rdx, r14
    rdx = v10765;

    // 0x1419a988a: mov r14, rdi
    r14 = v10719;

    // 0x1419a988d: and r14, rdx
    r14 = t89;

    // 0x1419a9890: and r12, rdx
    r12 = t90;

    // 0x1419a989a: and rcx, rdx
    rcx = t91;

    // 0x1419a98a4: lea rcx, [rsi + r15]
    rcx = t92;

    // 0x1419a98a8: and rcx, rdx
    rcx = t93;

    // 0x1419a98ab: lea rax, [r15 + rsi]
    rax = t94;

    // 0x1419a98af: add rax, 0x4c
    rax = t95;

    // 0x1419a98b3: and rax, rdx
    rax = t96;

    // 0x1419a98bd: mov rdx, r15
    rdx = v10936;

    // 0x1419a98ca: seta r15b
    r15 = t97;

    // 0x1419a98d1: adc r15d, edx
    r15 = t98;

    // 0x1419a98d4: mov edx, r9d
    rdx = t99;

    // 0x1419a98d7: shl edx, 0x15
    rdx = t100;

    // 0x1419a98da: sub edx, r9d
    rdx = t101;

    // 0x1419a98dd: mov r12, r11
    r12 = v10803;

    // 0x1419a98e0: shr r12, 0x15
    r12 = t102;

    // 0x1419a98e4: shr r10, 0x15
    r10 = t103;

    // 0x1419a98e8: shr rdi, 0x2a
    rdi = t104;

    // 0x1419a98ec: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10958;

    // 0x1419a98f6: adc edi, 0
    rdi = t105;

    // 0x1419a98f9: mov rax, qword ptr [rbp - 0x70]
    rax = v7237;

    // 0x1419a9916: sbb edi, 0
    rdi = t106;

    // 0x1419a991e: and eax, edi
    rax = t107;

    // 0x1419a9926: and r8d, edi
    r8 = t108;

    // 0x1419a9929: mov rcx, qword ptr [rbp - 0x190]
    rcx = v10744;

    // 0x1419a9930: add ecx, edx
    rcx = t109;

    // 0x1419a9932: sub ecx, edi
    rcx = t110;

    // 0x1419a9934: add r11d, edx
    r11 = t111;

    // 0x1419a9937: add r12d, r11d
    r12 = t112;

    // 0x1419a993a: imul eax, eax, 0x1ffffb
    rax = t113;

    // 0x1419a994a: and rsi, r9
    rsi = t114;

    // 0x1419a994d: shl ecx, 0x15
    rcx = t115;

    // 0x1419a9950: mov rdx, qword ptr [rbp - 0x180]
    rdx = v10976;

    // 0x1419a995e: adc r10d, r12d
    r10 = t116;

    // 0x1419a9964: adc r10d, eax
    r10 = t117;

    // 0x1419a9967: lea eax, [r8 + r8*4]
    rax = t118;

    // 0x1419a996b: sub r10d, eax
    r10 = t119;

    // 0x1419a996e: add r10d, ecx
    r10 = t120;

    // 0x1419a9971: add r10d, r15d
    r10 = t121;

    // 0x1419a9974: shl r10, 0x2a
    r10 = t122;

    // 0x1419a9978: add r10, qword ptr [rbp - 0x188]
    r10 = t123;

    // 0x1419a9989: imul rax, r10
    rax = t124;

    // 0x1419a998d: add rax, qword ptr [rbp - 0xd8]
    rax = t125;

    // 0x1419a9994: sub rbx, r13
    rbx = v10713;

    // 0x1419a9997: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10615;

    // 0x1419a999b: or rdx, qword ptr [rbp - 0x1a0]
    rdx = v10303;

    // 0x1419a99a2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2818;

    // 0x1419a99b3: imul rcx, rsi
    rcx = t126;

    // 0x1419a99b7: add rax, rbx
    rax = t127;

    // 0x1419a99ba: add rcx, rbx
    rcx = t128;

    // 0x1419a99bd: mov r15, qword ptr [rbp - 0x30]
    r15 = v9802;

    // 0x1419a99c5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10893;

    // 0x1419a99cc: add rsi, rax
    rsi = v11388;

    // 0x1419a99cf: sub rcx, rax
    rcx = v11374;

    // 0x1419a99d2: mov r12, qword ptr [rbp - 0x58]
    r12 = v10079;

    // 0x1419a99d6: mov rax, r12
    rax = v11406;

    // 0x1419a99d9: or rax, rdx
    rax = v11351;

    // 0x1419a99e0: mov r11, rdx
    r11 = v11351;

    // 0x1419a99e7: add rcx, rsi
    rcx = v11390;

    // 0x1419a99ea: mov rsi, rcx
    rsi = v11434;

    // 0x1419a99ed: mov r14, qword ptr [rbp - 0x40]
    r14 = v7693;

    // 0x1419a99f4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7708;

    // 0x1419a99fb: add rax, rdx
    rax = v11448;

    // 0x1419a9a00: mov rdi, rdx
    rdi = v11448;

    // 0x1419a9a06: mov r10, r14
    r10 = v11444;

    // 0x1419a9a09: add rcx, rcx
    rcx = v11462;

    // 0x1419a9a0c: mov rdx, rax
    rdx = v11450;

    // 0x1419a9a0f: sub rdx, rcx
    rdx = v11479;

    // 0x1419a9a17: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2673;

    // 0x1419a9a1e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10637;

    // 0x1419a9a3c: or rdx, rcx
    rdx = v11555;

    // 0x1419a9a5b: add r9, qword ptr [rbp - 0x1b0]
    r9 = t129;

    // 0x1419a9a62: mov r13, qword ptr [rbp - 0x48]
    r13 = v4499;

    // 0x1419a9a71: or rax, qword ptr [rbp - 0x1b8]
    rax = v2899;

    // 0x1419a9a78: or rax, r11
    rax = v11604;

    // 0x1419a9a7b: mov r14, r11
    r14 = v11428;

    // 0x1419a9a82: or rax, r12
    rax = v11611;

    // 0x1419a9a85: imul r9, rax
    r9 = v11581;

    // 0x1419a9a89: add r9, rcx
    r9 = t130;

    // 0x1419a9a96: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4203;

    // 0x1419a9aa8: mov r11, r10
    r11 = v11469;

    // 0x1419a9aab: xor r10, r8
    r10 = v11658;

    // 0x1419a9ab2: mov rcx, r10
    rcx = v11669;

    // 0x1419a9ab9: mov rdi, r10
    rdi = v11669;

    // 0x1419a9ae1: mov r10, r11
    r10 = v11660;

    // 0x1419a9ae4: xor r10, r8
    r10 = v11719;

    // 0x1419a9aeb: mov rcx, r10
    rcx = v11730;

    // 0x1419a9af2: mov rdx, r10
    rdx = v11730;

    // 0x1419a9b2f: mov r11, rbx
    r11 = v11652;

    // 0x1419a9b32: mov rdi, rbx
    rdi = v11652;

    // 0x1419a9b3e: mov r10, r11
    r10 = v11802;

    // 0x1419a9b64: lea r8, [rsi + r11]
    r8 = v11802;

    // 0x1419a9b70: add r8, rdi
    r8 = v11880;

    // 0x1419a9b73: add rdi, rsi
    rdi = v11796;

    // 0x1419a9b76: mov rsi, r14
    rsi = v11618;

    // 0x1419a9b79: or rsi, r15
    rsi = v11382;

    // 0x1419a9b7c: mov r14, r12
    r14 = v11406;

    // 0x1419a9b7f: or rsi, r12
    rsi = v11406;

    // 0x1419a9b89: add rdi, r8
    rdi = v11894;

    // 0x1419a9b8c: mov rbx, qword ptr [rbp - 0x100]
    rbx = v7738;

    // 0x1419a9b95: mov r8, qword ptr [rbp - 0x108]
    r8 = v7725;

    // 0x1419a9ba2: mov r15, rbx
    r15 = v11948;

    // 0x1419a9ba8: mov rbx, r8
    rbx = v11961;

    // 0x1419a9bb7: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1419a9bd1: mov r8, r12
    r8 = v12006;

    // 0x1419a9be5: or rbx, rsi
    rbx = v12057;

    // 0x1419a9c04: add rdi, qword ptr [rbp - 0x150]
    rdi = v3112;

    // 0x1419a9c0b: imul rdi, rax
    rdi = v12083;

    // 0x1419a9c0f: add rdi, rsi
    rdi = v12091;

    // 0x1419a9c34: mov rax, rsi
    rax = v12125;

    // 0x1419a9c92: mov r13, qword ptr [rbp - 0x158]
    r13 = v3203;

    // 0x1419a9c99: imul rsi, r13
    rsi = t131;

    // 0x1419a9c9d: and rdi, rsi
    rdi = t132;

    // 0x1419a9caa: imul rsi, rdi
    rsi = t133;

    // 0x1419a9cae: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3125;

    // 0x1419a9cb5: sub rcx, rdi
    rcx = v12196;

    // 0x1419a9cb8: add rcx, rsi
    rcx = t134;

    // 0x1419a9cbb: sub rax, rdi
    rax = v12190;

    // 0x1419a9cbe: mov r11, qword ptr [rbp - 0x20]
    r11 = v9645;

    // 0x1419a9cc6: sub rcx, rax
    rcx = v12250;

    // 0x1419a9cd3: add rsi, rcx
    rsi = t135;

    // 0x1419a9cd6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9802;

    // 0x1419a9cde: add rsi, rax
    rsi = v12268;

    // 0x1419a9ce1: add rdi, rsi
    rdi = v12296;

    // 0x1419a9ce7: mov r12, qword ptr [rbp - 0x18]
    r12 = v11410;

    // 0x1419a9cef: add rsi, rdi
    rsi = v12304;

    // 0x1419a9cf9: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3151;

    // 0x1419a9d00: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3268;

    // 0x1419a9d07: sub rcx, rax
    rcx = t136;

    // 0x1419a9d0a: mov r9, qword ptr [rbp - 0x38]
    r9 = v11428;

    // 0x1419a9d12: add rcx, rax
    rcx = v12345;

    // 0x1419a9d1c: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3164;

    // 0x1419a9d23: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7693;

    // 0x1419a9d27: sub rax, rsi
    rax = v12382;

    // 0x1419a9d2a: mov r8, qword ptr [rbp - 0x68]
    r8 = v8880;

    // 0x1419a9d2e: mov rcx, r8
    rcx = v12394;

    // 0x1419a9d31: mov r10, qword ptr [rbp - 8]
    r10 = v9012;

    // 0x1419a9d35: or rcx, r10
    rcx = v12398;

    // 0x1419a9d38: or r9, rcx
    r9 = v12400;

    // 0x1419a9d3b: mov r15, rcx
    r15 = v12400;

    // 0x1419a9d42: or r9, rbx
    r9 = v12290;

    // 0x1419a9d45: or r9, r14
    r9 = v11919;

    // 0x1419a9d48: or r9, r11
    r9 = v12266;

    // 0x1419a9d4f: add r9, rsi
    r9 = v12384;

    // 0x1419a9d5c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3479;

    // 0x1419a9d7f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3190;

    // 0x1419a9d8a: add rdi, rsi
    rdi = v12470;

    // 0x1419a9d91: add rax, rdi
    rax = v12490;

    // 0x1419a9d94: sub rsi, rdi
    rsi = v12470;

    // 0x1419a9d97: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6478;

    // 0x1419a9da2: add rdi, qword ptr [rbp - 0xa8]
    rdi = v6158;

    // 0x1419a9da9: mov r8, rdi
    r8 = v12519;

    // 0x1419a9dba: add rcx, rsi
    rcx = v12502;

    // 0x1419a9dbd: add rdi, rsi
    rdi = v12502;

    // 0x1419a9dc0: mov rsi, r11
    rsi = v12266;

    // 0x1419a9dc3: mov r14, r11
    r14 = v12266;

    // 0x1419a9dc6: or rsi, r10
    rsi = v12398;

    // 0x1419a9dcd: add rax, rsi
    rax = v12562;

    // 0x1419a9dd0: sub rdi, rsi
    rdi = v12543;

    // 0x1419a9dd3: sub rcx, rsi
    rcx = v12535;

    // 0x1419a9dd6: mov rsi, rcx
    rsi = v12582;

    // 0x1419a9dd9: mov r11, rbx
    r11 = v12290;

    // 0x1419a9de0: add rax, rdi
    rax = v12594;

    // 0x1419a9de3: sub rsi, rdi
    rsi = v12590;

    // 0x1419a9dea: add rsi, rax
    rsi = v12598;

    // 0x1419a9e02: imul r8, r13
    r8 = t137;

    // 0x1419a9e06: mov rax, r14
    rax = v12553;

    // 0x1419a9e09: or rax, r15
    rax = v12414;

    // 0x1419a9e0c: mov r10, rax
    r10 = v12647;

    // 0x1419a9e1d: mov rsi, r10
    rsi = v12656;

    // 0x1419a9e24: add rsi, r8
    rsi = v12641;

    // 0x1419a9e35: imul rdi, r13
    rdi = t138;

    // 0x1419a9e39: imul r13, rbx
    r13 = t139;

    // 0x1419a9e3d: add rdi, r10
    rdi = v12682;

    // 0x1419a9e40: add r13, r10
    r13 = v12686;

    // 0x1419a9e47: add rsi, rdi
    rsi = v12668;

    // 0x1419a9e4a: sub r13, rdi
    r13 = v12698;

    // 0x1419a9e51: add r13, rsi
    r13 = v12710;

    // 0x1419a9e62: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3216;

    // 0x1419a9e69: imul r8, rbx
    r8 = t140;

    // 0x1419a9e7b: mov rsi, rax
    rsi = v12748;

    // 0x1419a9e82: add rsi, r8
    rsi = v12744;

    // 0x1419a9e93: imul rdi, rbx
    rdi = t141;

    // 0x1419a9e97: imul rbx, r10
    rbx = t142;

    // 0x1419a9e9b: add rdi, rax
    rdi = v12774;

    // 0x1419a9e9e: add rbx, rax
    rbx = v12778;

    // 0x1419a9ea5: add rsi, rdi
    rsi = v12760;

    // 0x1419a9ea8: sub rbx, rdi
    rbx = v12790;

    // 0x1419a9eaf: add rbx, rsi
    rbx = v12802;

    // 0x1419a9ef1: mov r15, qword ptr [rbp - 0x1d8]
    r15 = v3242;

    // 0x1419a9ef8: sub rax, r15
    rax = v12858;

    // 0x1419a9efb: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v3229;

    // 0x1419a9f02: sbb rdi, rbx
    rdi = v12873;

    // 0x1419a9f1f: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1419a9f2e: mov al, byte ptr [rbp - 0xb]
    rax = t143;

    // 0x1419a9f31: or al, byte ptr [rbp - 0xc]
    rax = t144;

    // 0x1419a9f34: or al, byte ptr [rbp - 0xd]
    rax = t145;

    // 0x1419a9f4d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9068;

    // 0x1419a9f5b: mov rsi, r8
    rsi = v12990;

    // 0x1419a9f5e: add rsi, r15
    rsi = v12881;

    // 0x1419a9f61: mov rdi, r10
    rdi = v12986;

    // 0x1419a9f71: mov r14, qword ptr [rbp - 0x130]
    r14 = v5095;

    // 0x1419a9f86: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4981;

    // 0x1419a9f97: add rdx, r14
    rdx = v13035;

    // 0x1419a9f9a: mov r11, qword ptr [rbp - 0x90]
    r11 = v3528;

    // 0x1419a9fa4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4499;

    // 0x1419a9fab: sub rax, r15
    rax = v13030;

    // 0x1419a9fae: sbb rdx, rbx
    rdx = v13043;

    // 0x1419a9fb3: mov r9, r8
    r9 = v12990;

    // 0x1419a9fb9: sbb rbx, r10
    rbx = v13080;

    // 0x1419a9fbc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v12618;

    // 0x1419a9fcb: sub rax, r8
    rax = v13064;

    // 0x1419a9fce: sbb rdx, r10
    rdx = v13072;

    // 0x1419a9fe1: add rsi, rax
    rsi = v13149;

    // 0x1419aa01e: sub r9, rax
    r9 = v13089;

    // 0x1419aa021: sbb rbx, rdx
    rbx = v13097;

    // 0x1419aa02c: add r9, rsi
    r9 = v13153;

    // 0x1419aa032: mov rax, qword ptr [rbp - 0xb0]
    rax = v12822;

    // 0x1419aa05b: mov rbx, qword ptr [rbp - 0x168]
    rbx = v2805;

    // 0x1419aa073: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v3255;

    // 0x1419aa07a: imul rdx, r10
    rdx = t146;

    // 0x1419aa07e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8880;

    // 0x1419aa098: add rdi, rdx
    rdi = v13332;

    // 0x1419aa0b3: imul rsi, r10
    rsi = t147;

    // 0x1419aa0c1: imul r8, r10
    r8 = t148;

    // 0x1419aa0cf: imul r9, r10
    r9 = t149;

    // 0x1419aa0d3: add rsi, rdx
    rsi = v13368;

    // 0x1419aa0d6: mov r10, rsi
    r10 = v13384;

    // 0x1419aa0d9: mov rcx, qword ptr [rbp - 8]
    rcx = v9012;

    // 0x1419aa0e1: sub rdx, r10
    rdx = v13362;

    // 0x1419aa0e4: add r8, rdx
    r8 = v13374;

    // 0x1419aa0e7: add r9, rdx
    r9 = v13380;

    // 0x1419aa0ea: mov r11, qword ptr [rbp - 0x20]
    r11 = v9645;

    // 0x1419aa0f2: add r10, r8
    r10 = v13426;

    // 0x1419aa0f5: sub r9, r8
    r9 = v13416;

    // 0x1419aa0f8: add rdi, r10
    rdi = v13352;

    // 0x1419aa0fb: sub rsi, r10
    rsi = v13384;

    // 0x1419aa0fe: mov r14, qword ptr [rbp - 0x30]
    r14 = v9802;

    // 0x1419aa106: add rdi, r9
    rdi = v13446;

    // 0x1419aa109: sub rsi, r9
    rsi = v13454;

    // 0x1419aa111: add rsi, rdi
    rsi = v13468;

    // 0x1419aa126: mov rsi, rbx
    rsi = v13310;

    // 0x1419aa12c: sub rsi, rax
    rsi = v13509;

    // 0x1419aa140: mov r8, rsi
    r8 = v13519;

    // 0x1419aa143: sub r8, rdi
    r8 = v13541;

    // 0x1419aa15e: sub rsi, rdi
    rsi = v13519;

    // 0x1419aa161: sub rsi, r9
    rsi = v13573;

    // 0x1419aa171: add rdi, rax
    rdi = v13338;

    // 0x1419aa174: add rdi, r9
    rdi = v13569;

    // 0x1419aa17b: add rdi, r8
    rdi = v13615;

    // 0x1419aa188: add rax, rdi
    rax = v13627;

    // 0x1419aa18e: mov r8, qword ptr [rbp - 0x58]
    r8 = v10079;

    // 0x1419aa196: add rax, rdi
    rax = v13629;

    // 0x1419aa1a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v10159;

    // 0x1419aa1ac: add rdx, rax
    rdx = v13511;

    // 0x1419aa1c8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12400;

    // 0x1419aa1da: add rax, rsi
    rax = v13711;

    // 0x1419aa1ef: sub rsi, rax
    rsi = v13707;

    // 0x1419aa1f2: add rdx, rsi
    rdx = v13725;

    // 0x1419aa1f9: sub rsi, rdx
    rsi = v13731;

    // 0x1419aa200: sub rsi, r8
    rsi = v13751;

    // 0x1419aa203: mov rdi, rsi
    rdi = v13763;

    // 0x1419aa210: add rsi, rdi
    rsi = v13773;

    // 0x1419aa218: add rcx, qword ptr [rbp - 0x160]
    rcx = v3073;

    // 0x1419aa21f: add rcx, rax
    rcx = v13787;

    // 0x1419aa222: add rcx, rdx
    rcx = v13795;

    // 0x1419aa225: add rcx, r8
    rcx = v13803;

    // 0x1419aa228: add rcx, rsi
    rcx = v13811;

    // 0x1419aa246: pop rbp
    rbp = v2057;

    // 0x1419a7e93: mov rbp, rsp
    rbp = v13858;

    // 0x1419a7e96: sub rsp, 0x1f0
    rsp = 0x7fff001fec40;

    // 0x1419a7e9d: mov rax, qword ptr [r12]
    rax = v11506;

    // 0x1419a7ea8: mov rax, qword ptr [r12 + 8]
    rax = v11442;

    // 0x1419a7eb4: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v11940;

    // 0x1419a7ebc: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v13676;

    // 0x1419a7f09: mov rsi, rcx
    rsi = v13974;

    // 0x1419a7f1d: mov rax, r13
    rax = v13991;

    // 0x1419a7f30: or rsi, rdx
    rsi = v13936;

    // 0x1419a7f45: add r9, rcx
    r9 = v14052;

    // 0x1419a7f48: mov rax, qword ptr [r12 + 0x30]
    rax = v11642;

    // 0x1419a7f69: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1419a7f72: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1419a7f99: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1419a7fc3: mov rax, qword ptr [r12 + 0xe8]
    rax = v12095;

    // 0x1419a7fd2: mov rax, qword ptr [r12 + 0xf0]
    rax = v12326;

    // 0x1419a7fe1: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1419a7fed: mov rsi, qword ptr [r12 + 0x100]
    rsi = v12363;

    // 0x1419a7ffc: mov rax, qword ptr [r12 + 0x108]
    rax = v12452;

    // 0x1419a800b: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1419a8017: mov rax, qword ptr [r12 + 0x128]
    rax = v13105;

    // 0x1419a8026: mov rax, qword ptr [r12 + 0x150]
    rax = v12730;

    // 0x1419a8035: mov rax, qword ptr [r12 + 0x158]
    rax = v13273;

    // 0x1419a8044: mov r11, qword ptr [r12 + 0x168]
    r11 = v13265;

    // 0x1419a8053: mov r11, qword ptr [r12 + 0x160]
    r11 = v13257;

    // 0x1419a8062: mov r11, qword ptr [r12 + 0x170]
    r11 = v13488;

    // 0x1419a8071: mov r11, qword ptr [r12 + 0x198]
    r11 = v13651;

    // 0x1419a809f: mov rcx, rbx
    rcx = v13908;

    // 0x1419a80cd: mov r14, r13
    r14 = v13991;

    // 0x1419a80e0: mov r14, r11
    r14 = v14436;

    // 0x1419a80e3: imul r14, r15
    r14 = v14444;

    // 0x1419a8117: imul r12, r8
    r12 = v14488;

    // 0x1419a8125: add r9, r11
    r9 = v14532;

    // 0x1419a814a: mov r9, r13
    r9 = v13991;

    // 0x1419a8160: mov r15, r8
    r15 = v13955;

    // 0x1419a8167: imul r14, r9
    r14 = v14588;

    // 0x1419a818c: mov rbx, r13
    rbx = v13991;

    // 0x1419a819f: imul r14, r9
    r14 = v14661;

    // 0x1419a81a6: mov r12, rdi
    r12 = v13906;

    // 0x1419a81c7: mov rbx, r13
    rbx = v13991;

    // 0x1419a81da: imul r14, r9
    r14 = v14725;

    // 0x1419a81ee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14213;

    // 0x1419a8203: mov r11, r13
    r11 = v13991;

    // 0x1419a8216: imul rbx, r9
    rbx = v14789;

    // 0x1419a822a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14083;

    // 0x1419a8242: mov r11, r13
    r11 = v13991;

    // 0x1419a8255: imul rbx, r9
    rbx = v14853;

    // 0x1419a8269: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14109;

    // 0x1419a827e: mov r10, r13
    r10 = v13991;

    // 0x1419a8291: imul r11, r9
    r11 = v14917;

    // 0x1419a82b6: mov r10, r13
    r10 = v13991;

    // 0x1419a82c9: imul r11, r9
    r11 = v14979;

    // 0x1419a82dd: mov rax, qword ptr [rbp - 8]
    rax = v14252;

    // 0x1419a82f2: mov r8, r13
    r8 = v13991;

    // 0x1419a8305: imul r10, r9
    r10 = v15043;

    // 0x1419a8319: mov rax, qword ptr [rbp - 0x158]
    rax = v14278;

    // 0x1419a8331: mov r8, r13
    r8 = v13991;

    // 0x1419a8344: imul r10, r9
    r10 = v15107;

    // 0x1419a836a: mov r8, r13
    r8 = v13991;

    // 0x1419a837d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14019;

    // 0x1419a8388: add rdi, r10
    rdi = v15191;

    // 0x1419a83aa: mov r10, r13
    r10 = v13991;

    // 0x1419a83ad: mov r8, r13
    r8 = v13991;

    // 0x1419a83d5: mov r13, r12
    r13 = v14681;

    // 0x1419a83ed: mov r8, r10
    r8 = v15231;

    // 0x1419a8407: add rdi, r11
    rdi = v15322;

    // 0x1419a841a: mov rdx, r12
    rdx = v14681;

    // 0x1419a8448: imul r14, qword ptr [rbp - 0x78]
    r14 = v15384;

    // 0x1419a845a: mov rdx, rcx
    rdx = v14373;

    // 0x1419a8475: mov r11, r8
    r11 = v15430;

    // 0x1419a847b: mov rcx, r15
    rcx = v14603;

    // 0x1419a8485: imul r11, r15
    r11 = v15440;

    // 0x1419a849f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v13936;

    // 0x1419a84af: mov rax, qword ptr [rbp - 0x70]
    rax = v14174;

    // 0x1419a84b3: sub r15, rax
    r15 = v15499;

    // 0x1419a84bb: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v14161;

    // 0x1419a84c2: sbb r12, rsi
    r12 = v15511;

    // 0x1419a84cd: add r15, rax
    r15 = v15501;

    // 0x1419a84f1: mov rsi, rdx
    rsi = v15405;

    // 0x1419a84f7: mov rdx, r10
    rdx = v15231;

    // 0x1419a8538: imul r11, r9
    r11 = v15595;

    // 0x1419a856b: imul r14, r9
    r14 = v15695;

    // 0x1419a8591: mov rdx, r10
    rdx = v15231;

    // 0x1419a85a4: imul r11, r9
    r11 = v15760;

    // 0x1419a85eb: add rdx, qword ptr [rbp - 0x68]
    rdx = v15407;

    // 0x1419a8620: imul rdx, qword ptr [rbp - 0x78]
    rdx = v15884;

    // 0x1419a8628: imul r8, qword ptr [rbp - 0x90]
    r8 = v15896;

    // 0x1419a8664: mov rax, qword ptr [rbp - 0x130]
    rax = v14135;

    // 0x1419a866b: mov r9, rax
    r9 = v15973;

    // 0x1419a8676: mov r8, rbx
    r8 = v15984;

    // 0x1419a8679: mov rsi, qword ptr [rbp - 0x40]
    rsi = v14122;

    // 0x1419a867d: add r8, rsi
    r8 = v15988;

    // 0x1419a8685: mov rdx, r14
    rdx = v15998;

    // 0x1419a868b: mov r11, rdx
    r11 = v16002;

    // 0x1419a8694: mov r15, r14
    r15 = v15998;

    // 0x1419a869a: mov r13, rax
    r13 = v15973;

    // 0x1419a869d: mov r12, r15
    r12 = v16028;

    // 0x1419a86a5: add rbx, rbx
    rbx = v16019;

    // 0x1419a86a8: mov rcx, r8
    rcx = v15990;

    // 0x1419a86ab: sub rcx, rbx
    rcx = v16054;

    // 0x1419a86ae: sbb rdx, r12
    rdx = v16002;

    // 0x1419a86c0: mov rax, r11
    rax = v16012;

    // 0x1419a86c3: sbb rax, r9
    rax = v16101;

    // 0x1419a86d6: sbb r11, rdx
    r11 = v16012;

    // 0x1419a86d9: mov rdi, r13
    rdi = v16111;

    // 0x1419a86dc: sbb rdi, r15
    rdi = v16153;

    // 0x1419a86e3: or rdi, rdx
    rdi = v16119;

    // 0x1419a870d: mov r13, qword ptr [rbp - 0x90]
    r13 = v14603;

    // 0x1419a8718: imul r8, r13
    r8 = v16208;

    // 0x1419a871f: adc rdi, rdx
    rdi = v16196;

    // 0x1419a874e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15574;

    // 0x1419a8755: mov rsi, qword ptr [rbp - 8]
    rsi = v15346;

    // 0x1419a876d: imul rcx, qword ptr [rbp - 0x78]
    rcx = v16315;

    // 0x1419a8775: imul rsi, r13
    rsi = v16335;

    // 0x1419a87a4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15209;

    // 0x1419a87d7: mov r8, rdx
    r8 = v16419;

    // 0x1419a88ad: mov r10, qword ptr [rbp - 0x38]
    r10 = v15209;

    // 0x1419a891e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15574;

    // 0x1419a8942: imul rdi, qword ptr [rbp - 0x78]
    rdi = v17012;

    // 0x1419a8967: mov r14, qword ptr [rbp - 0x90]
    r14 = v14603;

    // 0x1419a896e: imul rcx, r14
    rcx = v17051;

    // 0x1419a8972: mov rax, qword ptr [rbp - 0x20]
    rax = v15231;

    // 0x1419a8989: mov r11, qword ptr [rbp - 0x50]
    r11 = v15278;

    // 0x1419a899b: add rdi, rdx
    rdi = v17103;

    // 0x1419a89bf: imul rdx, qword ptr [rbp - 0x30]
    rdx = t150;

    // 0x1419a89e0: mov rcx, r12
    rcx = v17159;

    // 0x1419a89e3: or rcx, rax
    rcx = v17163;

    // 0x1419a89e6: lea rsi, [r12 + rax]
    rsi = v17163;

    // 0x1419a89ea: mov rax, rsi
    rax = v17174;

    // 0x1419a89f5: mov rcx, rsi
    rcx = v17178;

    // 0x1419a89fb: mov r13, rcx
    r13 = v17190;

    // 0x1419a8a02: sub r13, rcx
    r13 = v17199;

    // 0x1419a8a1d: mov r9, rsi
    r9 = v17178;

    // 0x1419a8a35: mov r10, rdi
    r10 = v17258;

    // 0x1419a8a3c: mov rcx, r13
    rcx = v17206;

    // 0x1419a8a43: add r10, r8
    r10 = v17214;

    // 0x1419a8a46: mov r8, r10
    r8 = v17280;

    // 0x1419a8a49: add r10, rcx
    r10 = v17273;

    // 0x1419a8a57: add rdx, r11
    rdx = t151;

    // 0x1419a8a5a: mov r14, rdx
    r14 = v17313;

    // 0x1419a8a5d: mov r11, rdx
    r11 = v17313;

    // 0x1419a8a64: mov rcx, rbx
    rcx = v17229;

    // 0x1419a8a67: and r14, rbx
    r14 = t152;

    // 0x1419a8a71: mov r14, r12
    r14 = v17159;

    // 0x1419a8a7d: lea rbx, [r10 + rdx]
    rbx = v17313;

    // 0x1419a8a81: add rdx, r10
    rdx = v17313;

    // 0x1419a8a84: add rdx, 0x40
    rdx = t153;

    // 0x1419a8a8b: and rbx, rcx
    rbx = t154;

    // 0x1419a8a8e: and rdx, rcx
    rdx = t155;

    // 0x1419a8a91: mov r15, r11
    r15 = v17323;

    // 0x1419a8a94: shr r15, 0x2a
    r15 = t156;

    // 0x1419a8aa1: seta cl
    rcx = t157;

    // 0x1419a8aa7: adc ecx, r15d
    rcx = t158;

    // 0x1419a8ab3: mov r9, r13
    r9 = v17206;

    // 0x1419a8b29: add r15d, ecx
    r15 = t158;

    // 0x1419a8b2c: shl r15, 0x2a
    r15 = t159;

    // 0x1419a8b30: or r15, rdx
    r15 = t160;

    // 0x1419a8b41: mov rax, qword ptr [rbp - 0x20]
    rax = v15231;

    // 0x1419a8b55: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14019;

    // 0x1419a8b61: add rdx, rcx
    rdx = v17744;

    // 0x1419a8b6b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14554;

    // 0x1419a8b72: mov rax, rcx
    rax = v17771;

    // 0x1419a8b7f: or rax, rdx
    rax = v17775;

    // 0x1419a8b82: lea r13, [rcx + rdx]
    r13 = v17775;

    // 0x1419a8b86: mov r10, r13
    r10 = v17784;

    // 0x1419a8b8c: mov r9, r13
    r9 = v17788;

    // 0x1419a8b9c: mov rax, r13
    rax = v17788;

    // 0x1419a8ba7: mov rcx, rax
    rcx = v17811;

    // 0x1419a8bae: sub rcx, rax
    rcx = v17820;

    // 0x1419a8bb8: mov rax, rcx
    rax = v17827;

    // 0x1419a8bbf: mov rdx, r9
    rdx = v17800;

    // 0x1419a8bcd: mov r8, r11
    r8 = v17857;

    // 0x1419a8bd4: add r8, r14
    r8 = v17835;

    // 0x1419a8bd7: mov rbx, r8
    rbx = v17870;

    // 0x1419a8bda: add r8, rax
    r8 = v17841;

    // 0x1419a8be4: sub rax, r15
    rax = t161;

    // 0x1419a8bf8: mov r12, rdi
    r12 = v17798;

    // 0x1419a8bfb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17313;

    // 0x1419a8bff: lea rax, [r8 + rdi]
    rax = v17929;

    // 0x1419a8c03: and rax, r12
    rax = t162;

    // 0x1419a8c0f: movsd xmm0, qword ptr [rbp - 0x80]
    zmm0 = 0x0;

    // 0x1419a8c14: seta sil
    rsi = t163;

    // 0x1419a8c18: lea rax, [r8 + rdi]
    rax = v17929;

    // 0x1419a8c1c: add rax, 0x44
    rax = t164;

    // 0x1419a8c20: and rax, r12
    rax = t165;

    // 0x1419a8c2b: adc esi, dword ptr [rbp - 0x30]
    rsi = t166;

    // 0x1419a8c3e: mov rdx, rcx
    rdx = v17827;

    // 0x1419a8c4a: movlhps xmm1, xmm0
    zmm1 = 0x0;

    // 0x1419a8c51: mov r14, qword ptr [rbp - 0x70]
    r14 = v15920;

    // 0x1419a8c55: mov r12, qword ptr [rbp - 0x60]
    r12 = v15947;

    // 0x1419a8c6b: mov r14, qword ptr [rbp - 0x118]
    r14 = v14554;

    // 0x1419a8cc7: add edi, esi
    rdi = t166;

    // 0x1419a8cc9: shl rdi, 0x2a
    rdi = t167;

    // 0x1419a8ccd: add rdi, qword ptr [rbp - 0x80]
    rdi = t168;

    // 0x1419a8cdf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15231;

    // 0x1419a8cf3: mov r10, qword ptr [rbp - 0x18]
    r10 = v14019;

    // 0x1419a8cff: add rcx, rax
    rcx = v18304;

    // 0x1419a8d06: mov r11, qword ptr [rbp - 0xa0]
    r11 = v14358;

    // 0x1419a8d0d: mov rax, r11
    rax = v18331;

    // 0x1419a8d10: or rax, r12
    rax = v18099;

    // 0x1419a8d13: lea r8, [r11 + r12]
    r8 = v18099;

    // 0x1419a8d17: mov rdx, r8
    rdx = v18342;

    // 0x1419a8d1d: mov rax, r8
    rax = v18346;

    // 0x1419a8d2d: mov rcx, r8
    rcx = v18346;

    // 0x1419a8d38: mov rbx, rcx
    rbx = v18369;

    // 0x1419a8d3f: sub rbx, rcx
    rbx = v18378;

    // 0x1419a8d4d: mov rcx, rbx
    rcx = v18385;

    // 0x1419a8d54: mov r9, rax
    r9 = v18358;

    // 0x1419a8d62: mov rsi, r14
    rsi = v18426;

    // 0x1419a8d69: add rsi, r13
    rsi = v18393;

    // 0x1419a8d6c: mov r13, rsi
    r13 = v18439;

    // 0x1419a8d6f: add rsi, rcx
    rsi = v18410;

    // 0x1419a8d79: sub rcx, rdi
    rcx = t169;

    // 0x1419a8d80: mov r10, r12
    r10 = v18356;

    // 0x1419a8d8d: mov r13, qword ptr [rbp - 0x28]
    r13 = v17313;

    // 0x1419a8d91: lea r12, [rsi + r13]
    r12 = v18498;

    // 0x1419a8d95: and r12, r10
    r12 = t170;

    // 0x1419a8d98: add r13, rsi
    r13 = v18498;

    // 0x1419a8d9b: add r13, 0x48
    r13 = t171;

    // 0x1419a8d9f: and r13, r10
    r13 = t172;

    // 0x1419a8daf: seta r10b
    r10 = t173;

    // 0x1419a8db6: adc r10d, dword ptr [rbp - 0x30]
    r10 = t174;

    // 0x1419a8dc4: mov r9, rbx
    r9 = v18385;

    // 0x1419a8de7: mov rax, qword ptr [rbp - 0x40]
    rax = v16401;

    // 0x1419a8deb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v17298;

    // 0x1419a8e25: mov r12, qword ptr [rbp - 0x58]
    r12 = v18480;

    // 0x1419a8e30: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16357;

    // 0x1419a8e34: mov r9, qword ptr [rbp - 8]
    r9 = v16384;

    // 0x1419a8e49: mov rdx, qword ptr [rbp - 0x108]
    rdx = v17115;

    // 0x1419a8e58: mov rax, qword ptr [rbp - 0xf0]
    rax = v17898;

    // 0x1419a8e74: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v17752;

    // 0x1419a8e9c: add r14d, r10d
    r14 = t174;

    // 0x1419a8e9f: shl r14, 0x2a
    r14 = t175;

    // 0x1419a8ea3: add r14, qword ptr [rbp - 0x20]
    r14 = t176;

    // 0x1419a8eae: sub rax, r14
    rax = t177;

    // 0x1419a8ec0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v18312;

    // 0x1419a8ed5: mov r9, rcx
    r9 = v18895;

    // 0x1419a8eff: mov r13, r9
    r13 = v18908;

    // 0x1419a8f5f: mov rax, qword ptr [rbp - 0x20]
    rax = v18899;

    // 0x1419a8fd2: mov rax, qword ptr [rbp - 8]
    rax = v18908;

    // 0x1419a8fe1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v18899;

    // 0x1419a9057: mov rax, qword ptr [rbp - 0x148]
    rax = v14200;

    // 0x1419a905e: mov rsi, rax
    rsi = v19580;

    // 0x1419a9061: xor rsi, rdx
    rsi = v19578;

    // 0x1419a9068: mov rcx, rsi
    rcx = v19591;

    // 0x1419a906f: mov r9, rsi
    r9 = v19591;

    // 0x1419a9083: mov r8, rax
    r8 = v19580;

    // 0x1419a9086: mov r10, rax
    r10 = v19580;

    // 0x1419a9089: xor r8, rdi
    r8 = v19620;

    // 0x1419a9090: mov rcx, r8
    rcx = v19633;

    // 0x1419a9097: mov rax, r8
    rax = v19633;

    // 0x1419a90b9: mov rdi, r10
    rdi = v19624;

    // 0x1419a90bc: xor rdi, rsi
    rdi = v19684;

    // 0x1419a90c3: mov rcx, rdi
    rcx = v19695;

    // 0x1419a90ca: mov rdx, rdi
    rdx = v19695;

    // 0x1419a90e8: mov rdi, r10
    rdi = v19624;

    // 0x1419a90eb: xor rdi, rsi
    rdi = v19742;

    // 0x1419a90f2: mov rcx, rdi
    rcx = v19753;

    // 0x1419a90f9: mov r8, rdi
    r8 = v19753;

    // 0x1419a9154: mov r8, r10
    r8 = v19624;

    // 0x1419a9157: xor r8, rdi
    r8 = v19873;

    // 0x1419a915e: mov rcx, r8
    rcx = v19884;

    // 0x1419a9165: mov r9, r8
    r9 = v19884;

    // 0x1419a9197: mov r11, rax
    r11 = v19955;

    // 0x1419a91a8: mov r15, qword ptr [rbp - 0x40]
    r15 = v18768;

    // 0x1419a91ac: mov rdx, r15
    rdx = v19977;

    // 0x1419a91af: xor rdx, rax
    rdx = v19975;

    // 0x1419a91b6: mov rcx, rdx
    rcx = v19988;

    // 0x1419a91bd: mov rdi, rdx
    rdi = v19988;

    // 0x1419a91d1: mov r9, r15
    r9 = v19977;

    // 0x1419a91d4: xor r9, r8
    r9 = v20017;

    // 0x1419a91db: mov rcx, r9
    rcx = v20028;

    // 0x1419a91e2: mov r10, r9
    r10 = v20028;

    // 0x1419a91fe: mov rax, qword ptr [rbp - 0x48]
    rax = v15574;

    // 0x1419a9202: mov r12, qword ptr [rbp - 0x78]
    r12 = v14411;

    // 0x1419a9217: sub r8, rbx
    r8 = v20105;

    // 0x1419a921a: imul r8, rax
    r8 = v20107;

    // 0x1419a9241: mov rdx, r15
    rdx = v19977;

    // 0x1419a9244: xor rdx, rax
    rdx = v20156;

    // 0x1419a924b: mov rcx, rdx
    rcx = v20167;

    // 0x1419a9252: mov r9, rdx
    r9 = v20167;

    // 0x1419a9284: mov rdx, r15
    rdx = v19977;

    // 0x1419a9287: xor rdx, rax
    rdx = v20228;

    // 0x1419a928e: mov rcx, rdx
    rcx = v20239;

    // 0x1419a9295: mov r9, rdx
    r9 = v20239;

    // 0x1419a92ce: mov rdx, qword ptr [rbp - 0x150]
    rdx = v14187;

    // 0x1419a92d5: mov r9, rdx
    r9 = v20314;

    // 0x1419a92d8: xor r9, rsi
    r9 = t178;

    // 0x1419a92db: imul r9, rsi
    r9 = t179;

    // 0x1419a92df: mov rcx, r9
    rcx = v20325;

    // 0x1419a92e2: shr rcx, 0x3c
    rcx = t180;

    // 0x1419a92e6: mov rax, r9
    rax = v20325;

    // 0x1419a92e9: shr rax, 0x20
    rax = t181;

    // 0x1419a92ed: shr rax, cl
    rax = t182;

    // 0x1419a92fa: mov r11, rdx
    r11 = v20314;

    // 0x1419a92fd: xor r11, r10
    r11 = t183;

    // 0x1419a9300: imul r11, r10
    r11 = t184;

    // 0x1419a9304: mov rcx, r11
    rcx = v20365;

    // 0x1419a9307: shr rcx, 0x3c
    rcx = t185;

    // 0x1419a930b: mov r14, r11
    r14 = v20365;

    // 0x1419a930e: shr r14, 0x20
    r14 = t186;

    // 0x1419a9312: shr r14, cl
    r14 = t187;

    // 0x1419a9315: xor rax, r9
    rax = t188;

    // 0x1419a9318: imul rax, rsi
    rax = t189;

    // 0x1419a931c: xor r14, r11
    r14 = t190;

    // 0x1419a931f: imul r14, r10
    r14 = t191;

    // 0x1419a9323: xor r14, rax
    r14 = t192;

    // 0x1419a9333: setne r11b
    r11 = t193;

    // 0x1419a9345: mov r9, rdx
    r9 = v20314;

    // 0x1419a9348: xor r9, rsi
    r9 = t194;

    // 0x1419a934b: imul r9, rsi
    r9 = t195;

    // 0x1419a934f: mov rcx, r9
    rcx = v20450;

    // 0x1419a9352: shr rcx, 0x3c
    rcx = t196;

    // 0x1419a9356: mov r10, r9
    r10 = v20450;

    // 0x1419a9359: shr r10, 0x20
    r10 = t197;

    // 0x1419a935d: shr r10, cl
    r10 = t198;

    // 0x1419a9360: xor r10, r9
    r10 = t199;

    // 0x1419a9363: imul r10, rsi
    r10 = t200;

    // 0x1419a9367: xor r10, rax
    r10 = t201;

    // 0x1419a9377: setne r14b
    r14 = t202;

    // 0x1419a9389: xor rdx, rsi
    rdx = t203;

    // 0x1419a938c: imul rdx, rsi
    rdx = t204;

    // 0x1419a9390: mov rcx, rdx
    rcx = v20522;

    // 0x1419a9393: shr rcx, 0x3c
    rcx = t205;

    // 0x1419a9397: mov r10, rdx
    r10 = v20522;

    // 0x1419a939a: shr r10, 0x20
    r10 = t206;

    // 0x1419a939e: shr r10, cl
    r10 = t207;

    // 0x1419a93a1: xor r10, rdx
    r10 = t208;

    // 0x1419a93a4: imul r10, rsi
    r10 = t209;

    // 0x1419a93a8: xor r10, rax
    r10 = t210;

    // 0x1419a93ab: mov eax, r14d
    rax = t211;

    // 0x1419a93ae: or al, r11b
    rax = t212;

    // 0x1419a93be: setne r11b
    r11 = t213;

    // 0x1419a93d0: xor r15, rdx
    r15 = v20595;

    // 0x1419a93d7: mov rcx, r15
    rcx = v20604;

    // 0x1419a93de: mov r10, r15
    r10 = v20604;

    // 0x1419a93e5: shr r10, cl
    r10 = v20619;

    // 0x1419a93f9: add r8, rbx
    r8 = v20115;

    // 0x1419a93fc: mov rcx, r10
    rcx = v20644;

    // 0x1419a940f: or al, r11b
    rax = t214;

    // 0x1419a9412: and al, r12b
    rax = t215;

    // 0x1419a9415: and al, byte ptr [rbp - 0x28]
    rax = t216;

    // 0x1419a9418: and al, byte ptr [rbp - 0xa0]
    rax = t217;

    // 0x1419a941e: movzx eax, al
    rax = t218;

    // 0x1419a9421: and eax, r13d
    rax = t219;

    // 0x1419a9428: imul rsi, rax
    rsi = t220;

    // 0x1419a942c: add rsi, r8
    rsi = t221;

    // 0x1419a9439: mov r14, qword ptr [rbp - 0x38]
    r14 = v15209;

    // 0x1419a943d: mov rdx, r14
    rdx = v20755;

    // 0x1419a9440: xor rdx, rax
    rdx = v20753;

    // 0x1419a9447: mov rcx, rdx
    rcx = v20766;

    // 0x1419a944e: mov r9, rdx
    r9 = v20766;

    // 0x1419a9462: mov r8, r14
    r8 = v20755;

    // 0x1419a9465: xor r8, rdi
    r8 = v20795;

    // 0x1419a946c: mov rcx, r8
    rcx = v20806;

    // 0x1419a9473: mov r10, r8
    r10 = v20806;

    // 0x1419a948b: mov r12, qword ptr [rbp - 0x48]
    r12 = v15574;

    // 0x1419a9492: mov r11, qword ptr [rbp - 0x90]
    r11 = v14603;

    // 0x1419a94a6: sub rdi, rsi
    rdi = t222;

    // 0x1419a94b0: imul rdi, rax
    rdi = v20872;

    // 0x1419a94db: mov rdx, r14
    rdx = v20755;

    // 0x1419a94de: xor rdx, rax
    rdx = v20932;

    // 0x1419a94e5: mov rcx, rdx
    rcx = v20943;

    // 0x1419a94ec: mov r8, rdx
    r8 = v20943;

    // 0x1419a9529: mov r8, r14
    r8 = v20755;

    // 0x1419a952c: xor r8, rdx
    r8 = v21027;

    // 0x1419a9533: mov rcx, r8
    rcx = v21038;

    // 0x1419a953a: mov r10, r8
    r10 = v21038;

    // 0x1419a956d: mov r11, rcx
    r11 = v21108;

    // 0x1419a957a: mov r10, r14
    r10 = v20755;

    // 0x1419a957d: xor r10, r8
    r10 = v21117;

    // 0x1419a9584: mov rcx, r10
    rcx = v21128;

    // 0x1419a958b: mov rdx, r10
    rdx = v21128;

    // 0x1419a95b0: mov r15, qword ptr [rbp - 0x88]
    r15 = v14083;

    // 0x1419a95b7: mov r8, r15
    r8 = v21195;

    // 0x1419a95c1: mov rcx, r8
    rcx = v21206;

    // 0x1419a95c8: mov r10, r8
    r10 = v21206;

    // 0x1419a95df: mov r9, rcx
    r9 = v21237;

    // 0x1419a95fa: mov rdx, r15
    rdx = v21195;

    // 0x1419a9604: mov rcx, rdx
    rcx = v21280;

    // 0x1419a960b: mov r8, rdx
    r8 = v21280;

    // 0x1419a961c: mov rax, r9
    rax = v21245;

    // 0x1419a961f: sub rax, rsi
    rax = t223;

    // 0x1419a9622: sub rax, rdi
    rax = t224;

    // 0x1419a9629: lea r13, [rdi + rax]
    r13 = v20893;

    // 0x1419a962d: add r13, rsi
    r13 = t225;

    // 0x1419a9630: mov r14, qword ptr [rbp - 0x98]
    r14 = v13936;

    // 0x1419a9647: sub r9, r13
    r9 = t226;

    // 0x1419a964a: add r13, qword ptr [rbp - 0x168]
    r13 = t227;

    // 0x1419a965f: add r13, r9
    r13 = v21373;

    // 0x1419a9680: mov r8, r15
    r8 = v21195;

    // 0x1419a968a: mov rcx, r8
    rcx = v21438;

    // 0x1419a9691: mov r11, r8
    r11 = v21438;

    // 0x1419a96c4: mov r8, r15
    r8 = v21195;

    // 0x1419a96ce: mov rcx, r8
    rcx = v21512;

    // 0x1419a96d5: mov r11, r8
    r11 = v21512;

    // 0x1419a9706: mov r11, r15
    r11 = v21195;

    // 0x1419a9710: mov rcx, r11
    rcx = v21586;

    // 0x1419a9717: mov r8, r11
    r8 = v21586;

    // 0x1419a972b: sub r8, rsi
    r8 = t228;

    // 0x1419a972e: sub r8, rdi
    r8 = t229;

    // 0x1419a9731: sub r8, rax
    r8 = v21641;

    // 0x1419a9734: sub r8, r9
    r8 = v21649;

    // 0x1419a9741: add rcx, r8
    rcx = t230;

    // 0x1419a975a: add rcx, r13
    rcx = v21398;

    // 0x1419a9772: mov rsi, qword ptr [rbp - 0x120]
    rsi = v13893;

    // 0x1419a9779: imul rcx, rsi
    rcx = t231;

    // 0x1419a977f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v19933;

    // 0x1419a9790: or rbx, qword ptr [rbp - 8]
    rbx = v21760;

    // 0x1419a9794: imul rbx, rsi
    rbx = v21738;

    // 0x1419a97a2: mov rdx, rbx
    rdx = v21769;

    // 0x1419a97a5: imul rdx, rdi
    rdx = t232;

    // 0x1419a97a9: add rdx, rcx
    rdx = t233;

    // 0x1419a97ac: mov r15, rdx
    r15 = v21781;

    // 0x1419a97af: imul rbx, rax
    rbx = t234;

    // 0x1419a97bd: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t235;

    // 0x1419a97c5: mov rcx, rdi
    rcx = v21797;

    // 0x1419a97d2: or rcx, rax
    rcx = t236;

    // 0x1419a97d5: add rax, rdi
    rax = t237;

    // 0x1419a97d8: mov r12, rax
    r12 = v21812;

    // 0x1419a97db: sub rax, rcx
    rax = t238;

    // 0x1419a97e5: mov r9, rax
    r9 = v21822;

    // 0x1419a97f2: and r9, r14
    r9 = t239;

    // 0x1419a9801: and rcx, rax
    rcx = t240;

    // 0x1419a9804: mov r11, rcx
    r11 = v21865;

    // 0x1419a9807: shl r11, 0x15
    r11 = t241;

    // 0x1419a980b: sub r11, rcx
    r11 = t242;

    // 0x1419a980e: imul rax, rcx, 0x1ffffb
    rax = t243;

    // 0x1419a981c: mov rdx, r11
    rdx = v21881;

    // 0x1419a981f: shl rdx, 0x15
    rdx = t244;

    // 0x1419a9823: shr r9, 0x15
    r9 = t245;

    // 0x1419a9827: imul r10, r9, 0x1ffffb
    r10 = t246;

    // 0x1419a982e: mov rsi, r10
    rsi = v21920;

    // 0x1419a9831: shl rsi, 0x15
    rsi = t247;

    // 0x1419a9835: add rsi, rax
    rsi = t248;

    // 0x1419a9838: mov rcx, rsi
    rcx = v21933;

    // 0x1419a983b: add rsi, rdx
    rsi = t249;

    // 0x1419a9848: mov rax, qword ptr [rbp - 0x120]
    rax = v13893;

    // 0x1419a984f: imul r13, rax
    r13 = t250;

    // 0x1419a9853: add r13, rbx
    r13 = t251;

    // 0x1419a9856: imul r13, qword ptr [rbp - 0x20]
    r13 = t252;

    // 0x1419a985b: add r15, r13
    r15 = t253;

    // 0x1419a9872: imul rdx, rax
    rdx = t254;

    // 0x1419a987d: mov r15, qword ptr [rbp - 0x50]
    r15 = v15278;

    // 0x1419a9881: mov r8, r15
    r8 = v22014;

    // 0x1419a9884: mov rdx, r14
    rdx = v21843;

    // 0x1419a988a: mov r14, rdi
    r14 = v21797;

    // 0x1419a988d: and r14, rdx
    r14 = t255;

    // 0x1419a9890: and r12, rdx
    r12 = t256;

    // 0x1419a989a: and rcx, rdx
    rcx = t257;

    // 0x1419a98a4: lea rcx, [rsi + r15]
    rcx = t258;

    // 0x1419a98a8: and rcx, rdx
    rcx = t259;

    // 0x1419a98ab: lea rax, [r15 + rsi]
    rax = t260;

    // 0x1419a98af: add rax, 0x4c
    rax = t261;

    // 0x1419a98b3: and rax, rdx
    rax = t262;

    // 0x1419a98bd: mov rdx, r15
    rdx = v22014;

    // 0x1419a98ca: seta r15b
    r15 = t263;

    // 0x1419a98d1: adc r15d, edx
    r15 = t264;

    // 0x1419a98d4: mov edx, r9d
    rdx = t265;

    // 0x1419a98d7: shl edx, 0x15
    rdx = t266;

    // 0x1419a98da: sub edx, r9d
    rdx = t267;

    // 0x1419a98dd: mov r12, r11
    r12 = v21881;

    // 0x1419a98e0: shr r12, 0x15
    r12 = t268;

    // 0x1419a98e4: shr r10, 0x15
    r10 = t269;

    // 0x1419a98e8: shr rdi, 0x2a
    rdi = t270;

    // 0x1419a98ec: mov rcx, qword ptr [rbp - 0x170]
    rcx = v22036;

    // 0x1419a98f6: adc edi, 0
    rdi = t271;

    // 0x1419a98f9: mov rax, qword ptr [rbp - 0x70]
    rax = v18312;

    // 0x1419a9916: sbb edi, 0
    rdi = t272;

    // 0x1419a991e: and eax, edi
    rax = t273;

    // 0x1419a9926: and r8d, edi
    r8 = t274;

    // 0x1419a9929: mov rcx, qword ptr [rbp - 0x190]
    rcx = v21822;

    // 0x1419a9930: add ecx, edx
    rcx = t275;

    // 0x1419a9932: sub ecx, edi
    rcx = t276;

    // 0x1419a9934: add r11d, edx
    r11 = t277;

    // 0x1419a9937: add r12d, r11d
    r12 = t278;

    // 0x1419a993a: imul eax, eax, 0x1ffffb
    rax = t279;

    // 0x1419a994a: and rsi, r9
    rsi = t280;

    // 0x1419a994d: shl ecx, 0x15
    rcx = t281;

    // 0x1419a9950: mov rdx, qword ptr [rbp - 0x180]
    rdx = v22054;

    // 0x1419a995e: adc r10d, r12d
    r10 = t282;

    // 0x1419a9964: adc r10d, eax
    r10 = t283;

    // 0x1419a9967: lea eax, [r8 + r8*4]
    rax = t284;

    // 0x1419a996b: sub r10d, eax
    r10 = t285;

    // 0x1419a996e: add r10d, ecx
    r10 = t286;

    // 0x1419a9971: add r10d, r15d
    r10 = t287;

    // 0x1419a9974: shl r10, 0x2a
    r10 = t288;

    // 0x1419a9978: add r10, qword ptr [rbp - 0x188]
    r10 = t289;

    // 0x1419a9989: imul rax, r10
    rax = t290;

    // 0x1419a998d: add rax, qword ptr [rbp - 0xd8]
    rax = t291;

    // 0x1419a9994: sub rbx, r13
    rbx = t292;

    // 0x1419a9997: mov rdx, qword ptr [rbp - 0x38]
    rdx = v21693;

    // 0x1419a999b: or rdx, qword ptr [rbp - 0x1a0]
    rdx = v21381;

    // 0x1419a99a2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v13893;

    // 0x1419a99b3: imul rcx, rsi
    rcx = t293;

    // 0x1419a99b7: add rax, rbx
    rax = t294;

    // 0x1419a99ba: add rcx, rbx
    rcx = t295;

    // 0x1419a99bd: mov r15, qword ptr [rbp - 0x30]
    r15 = v20880;

    // 0x1419a99c1: imul rax, r15
    rax = v22444;

    // 0x1419a99c5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v21971;

    // 0x1419a99cc: add rsi, rax
    rsi = t296;

    // 0x1419a99cf: sub rcx, rax
    rcx = t297;

    // 0x1419a99d2: mov r12, qword ptr [rbp - 0x58]
    r12 = v21157;

    // 0x1419a99d6: mov rax, r12
    rax = v22484;

    // 0x1419a99d9: or rax, rdx
    rax = v22429;

    // 0x1419a99e0: mov r11, rdx
    r11 = v22429;

    // 0x1419a99e7: add rcx, rsi
    rcx = v22468;

    // 0x1419a99ea: mov rsi, rcx
    rsi = v22512;

    // 0x1419a99ed: mov r14, qword ptr [rbp - 0x40]
    r14 = v18768;

    // 0x1419a99f4: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v18783;

    // 0x1419a99fb: add rax, rdx
    rax = v22526;

    // 0x1419a9a00: mov rdi, rdx
    rdi = v22526;

    // 0x1419a9a06: mov r10, r14
    r10 = v22522;

    // 0x1419a9a09: add rcx, rcx
    rcx = v22540;

    // 0x1419a9a0c: mov rdx, rax
    rdx = v22528;

    // 0x1419a9a0f: sub rdx, rcx
    rdx = v22557;

    // 0x1419a9a17: mov rbx, qword ptr [rbp - 0x128]
    rbx = v12921;

    // 0x1419a9a1e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v21715;

    // 0x1419a9a3c: or rdx, rcx
    rdx = v22626;

    // 0x1419a9a5b: add r9, qword ptr [rbp - 0x1b0]
    r9 = v14068;

    // 0x1419a9a62: mov r13, qword ptr [rbp - 0x48]
    r13 = v15574;

    // 0x1419a9a71: or rax, qword ptr [rbp - 0x1b8]
    rax = v13974;

    // 0x1419a9a78: or rax, r11
    rax = v22506;

    // 0x1419a9a7b: mov r14, r11
    r14 = v22506;

    // 0x1419a9a82: or rax, r12
    rax = v22484;

    // 0x1419a9a89: add r9, rcx
    r9 = v22649;

    // 0x1419a9a96: mov rbx, qword ptr [rbp - 0x50]
    rbx = v15278;

    // 0x1419a9aa8: mov r11, r10
    r11 = v22547;

    // 0x1419a9aab: xor r10, r8
    r10 = v22736;

    // 0x1419a9ab2: mov rcx, r10
    rcx = v22747;

    // 0x1419a9ab9: mov rdi, r10
    rdi = v22747;

    // 0x1419a9ae1: mov r10, r11
    r10 = v22738;

    // 0x1419a9ae4: xor r10, r8
    r10 = v22797;

    // 0x1419a9aeb: mov rcx, r10
    rcx = v22808;

    // 0x1419a9af2: mov rdx, r10
    rdx = v22808;

    // 0x1419a9b03: xor rdx, rdi
    rdx = 0xbc947cd5e83a1b5e;

    // 0x1419a9b20: imul rsi, qword ptr [rbp - 8]
    rsi = v22778;

    // 0x1419a9b2f: mov r11, rbx
    r11 = v22730;

    // 0x1419a9b32: mov rdi, rbx
    rdi = v22730;

    // 0x1419a9b3e: mov r10, r11
    r10 = v22880;

    // 0x1419a9b6b: imul rdi, qword ptr [rbp - 0x20]
    rdi = t298;

    // 0x1419a9b70: add r8, rdi
    r8 = t299;

    // 0x1419a9b73: add rdi, rsi
    rdi = t300;

    // 0x1419a9b76: mov rsi, r14
    rsi = v22696;

    // 0x1419a9b79: or rsi, r15
    rsi = v22460;

    // 0x1419a9b7c: mov r14, r12
    r14 = v22484;

    // 0x1419a9b7f: or rsi, r12
    rsi = v22990;

    // 0x1419a9b82: neg rdi
    rdi = t301;

    // 0x1419a9b85: imul rdi, rsi
    rdi = v23006;

    // 0x1419a9b89: add rdi, r8
    rdi = t302;

    // 0x1419a9b8c: mov rbx, qword ptr [rbp - 0x100]
    rbx = v18813;

    // 0x1419a9b95: mov r8, qword ptr [rbp - 0x108]
    r8 = v18800;

    // 0x1419a9b9f: add r8, rbx
    r8 = v23026;

    // 0x1419a9ba2: mov r15, rbx
    r15 = v23026;

    // 0x1419a9ba5: add rsi, rsi
    rsi = v23032;

    // 0x1419a9ba8: mov rbx, r8
    rbx = v23039;

    // 0x1419a9bab: sub rbx, rsi
    rbx = v23057;

    // 0x1419a9bb7: mov r12, qword ptr [rbp - 0x128]
    r12 = v12921;

    // 0x1419a9bd1: mov r8, r12
    r8 = v23084;

    // 0x1419a9be5: or rbx, rsi
    rbx = v23135;

    // 0x1419a9c04: add rdi, qword ptr [rbp - 0x150]
    rdi = v14187;

    // 0x1419a9c0f: add rdi, rsi
    rdi = v23151;

    // 0x1419a9c34: mov rax, rsi
    rax = v23203;

    // 0x1419a9c92: mov r13, qword ptr [rbp - 0x158]
    r13 = v14278;

    // 0x1419a9c99: imul rsi, r13
    rsi = t303;

    // 0x1419a9c9d: and rdi, rsi
    rdi = t304;

    // 0x1419a9caa: imul rsi, rdi
    rsi = t305;

    // 0x1419a9cae: mov rdi, qword ptr [rbp - 0x148]
    rdi = v14200;

    // 0x1419a9cb5: sub rcx, rdi
    rcx = v23274;

    // 0x1419a9cb8: add rcx, rsi
    rcx = t306;

    // 0x1419a9cbb: sub rax, rdi
    rax = v23268;

    // 0x1419a9cbe: mov r11, qword ptr [rbp - 0x20]
    r11 = v20723;

    // 0x1419a9cc2: imul rax, r11
    rax = t307;

    // 0x1419a9cc6: sub rcx, rax
    rcx = t308;

    // 0x1419a9cd3: add rsi, rcx
    rsi = t309;

    // 0x1419a9cd6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v20880;

    // 0x1419a9cda: imul rsi, rbx
    rsi = v23360;

    // 0x1419a9cde: add rsi, rax
    rsi = t310;

    // 0x1419a9ce1: add rdi, rsi
    rdi = v23374;

    // 0x1419a9ce4: neg rsi
    rsi = t311;

    // 0x1419a9ce7: mov r12, qword ptr [rbp - 0x18]
    r12 = v22488;

    // 0x1419a9cef: add rsi, rdi
    rsi = v23382;

    // 0x1419a9cf9: mov rax, qword ptr [rbp - 0x1c0]
    rax = v14226;

    // 0x1419a9d00: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v14343;

    // 0x1419a9d07: sub rcx, rax
    rcx = t312;

    // 0x1419a9d0a: mov r9, qword ptr [rbp - 0x38]
    r9 = v22506;

    // 0x1419a9d12: add rcx, rax
    rcx = v23423;

    // 0x1419a9d1c: mov rax, qword ptr [rbp - 0x1d0]
    rax = v14239;

    // 0x1419a9d23: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18768;

    // 0x1419a9d27: sub rax, rsi
    rax = v23460;

    // 0x1419a9d2a: mov r8, qword ptr [rbp - 0x68]
    r8 = v19955;

    // 0x1419a9d2e: mov rcx, r8
    rcx = v23472;

    // 0x1419a9d31: mov r10, qword ptr [rbp - 8]
    r10 = v20087;

    // 0x1419a9d35: or rcx, r10
    rcx = v23476;

    // 0x1419a9d38: or r9, rcx
    r9 = v23478;

    // 0x1419a9d3b: mov r15, rcx
    r15 = v23478;

    // 0x1419a9d45: or r9, r14
    r9 = v23505;

    // 0x1419a9d48: or r9, r11
    r9 = t313;

    // 0x1419a9d4f: add r9, rsi
    r9 = v23462;

    // 0x1419a9d5c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14554;

    // 0x1419a9d7f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14265;

    // 0x1419a9d8a: add rdi, rsi
    rdi = v23548;

    // 0x1419a9d91: add rax, rdi
    rax = v23568;

    // 0x1419a9d94: sub rsi, rdi
    rsi = v23548;

    // 0x1419a9d97: mov rdi, qword ptr [rbp - 0x110]
    rdi = v17553;

    // 0x1419a9da2: add rdi, qword ptr [rbp - 0xa8]
    rdi = v17233;

    // 0x1419a9da9: mov r8, rdi
    r8 = v23597;

    // 0x1419a9dba: add rcx, rsi
    rcx = v23580;

    // 0x1419a9dbd: add rdi, rsi
    rdi = v23580;

    // 0x1419a9dc0: mov rsi, r11
    rsi = v23344;

    // 0x1419a9dc3: mov r14, r11
    r14 = v23344;

    // 0x1419a9dc6: or rsi, r10
    rsi = t314;

    // 0x1419a9dcd: add rax, rsi
    rax = v23640;

    // 0x1419a9dd0: sub rdi, rsi
    rdi = v23621;

    // 0x1419a9dd3: sub rcx, rsi
    rcx = v23613;

    // 0x1419a9dd6: mov rsi, rcx
    rsi = v23660;

    // 0x1419a9dd9: mov r11, rbx
    r11 = v23368;

    // 0x1419a9de0: add rax, rdi
    rax = v23672;

    // 0x1419a9de3: sub rsi, rdi
    rsi = v23668;

    // 0x1419a9dea: add rsi, rax
    rsi = v23676;

    // 0x1419a9e02: imul r8, r13
    r8 = t315;

    // 0x1419a9e06: mov rax, r14
    rax = v23631;

    // 0x1419a9e09: or rax, r15
    rax = t316;

    // 0x1419a9e0c: mov r10, rax
    r10 = v23725;

    // 0x1419a9e0f: imul r10, r13
    r10 = t317;

    // 0x1419a9e13: movabs rbx, 0x2d1a4dcae93c166a
    rbx = 0x2d1a4dcae93c166a;

    // 0x1419a9e1d: mov rsi, r10
    rsi = v23734;

    // 0x1419a9e20: imul rsi, rbx
    rsi = t318;

    // 0x1419a9e24: add rsi, r8
    rsi = t319;

    // 0x1419a9e27: imul r10, rdi
    r10 = t320;

    // 0x1419a9e35: imul rdi, r13
    rdi = t321;

    // 0x1419a9e39: imul r13, rbx
    r13 = t322;

    // 0x1419a9e3d: add rdi, r10
    rdi = t323;

    // 0x1419a9e40: add r13, r10
    r13 = t324;

    // 0x1419a9e43: imul rdi, r11
    rdi = v23768;

    // 0x1419a9e47: add rsi, rdi
    rsi = t325;

    // 0x1419a9e4a: sub r13, rdi
    r13 = t326;

    // 0x1419a9e51: add r13, rsi
    r13 = v23788;

    // 0x140480f5e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140480f63;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x140480f6d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14169e579: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14169e587: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14169e59c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1419a7e92: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419a7ea1: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v2805;

    // 0x1419a7ead: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t411;
    *(uint8_t*)0x7fff001fed16 = t412;
    *(uint8_t*)0x7fff001fed15 = t413;
    *(uint8_t*)0x7fff001fed14 = t414;
    *(uint8_t*)0x7fff001fed13 = t415;
    *(uint8_t*)0x7fff001fed12 = t416;
    *(uint8_t*)0x7fff001fed11 = t417;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x1419a7edd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x69f4b460958152e6;

    // 0x1419a7ef0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb655e101e89d9db0;

    // 0x1419a7f03: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb655e101e89d9daf;

    // 0x1419a7f0c: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v2899;

    // 0x1419a7f33: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x1419a7f37: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2861;

    // 0x1419a7f4d: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t418;
    *(uint8_t*)0x7fff001fec86 = t419;
    *(uint8_t*)0x7fff001fec85 = t420;
    *(uint8_t*)0x7fff001fec84 = t421;
    *(uint8_t*)0x7fff001fec83 = t422;
    *(uint8_t*)0x7fff001fec82 = t423;
    *(uint8_t*)0x7fff001fec81 = t424;
    *(uint64_t*)0x7fff001fec80 = v2993;

    // 0x1419a7f62: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3008;

    // 0x1419a7f6e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t425;
    *(uint8_t*)0x7fff001fee06 = t426;
    *(uint8_t*)0x7fff001fee05 = t427;
    *(uint8_t*)0x7fff001fee04 = t428;
    *(uint8_t*)0x7fff001fee03 = t429;
    *(uint8_t*)0x7fff001fee02 = t430;
    *(uint8_t*)0x7fff001fee01 = t431;
    *(uint64_t*)0x7fff001fee00 = v3021;

    // 0x1419a7f7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t432;
    *(uint8_t*)0x7fff001fedfe = t433;
    *(uint8_t*)0x7fff001fedfd = t434;
    *(uint8_t*)0x7fff001fedfc = t435;
    *(uint8_t*)0x7fff001fedfb = t436;
    *(uint8_t*)0x7fff001fedfa = t437;
    *(uint8_t*)0x7fff001fedf9 = t438;
    *(uint64_t*)0x7fff001fedf8 = v3034;

    // 0x1419a7f86: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3047;

    // 0x1419a7f92: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3060;

    // 0x1419a7fa1: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3073;

    // 0x1419a7fb0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3086;

    // 0x1419a7fbf: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3099;

    // 0x1419a7fcb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t439;
    *(uint8_t*)0x7fff001fece6 = t440;
    *(uint8_t*)0x7fff001fece5 = t441;
    *(uint8_t*)0x7fff001fece4 = t442;
    *(uint8_t*)0x7fff001fece3 = t443;
    *(uint8_t*)0x7fff001fece2 = t444;
    *(uint8_t*)0x7fff001fece1 = t445;
    *(uint64_t*)0x7fff001fece0 = v3112;

    // 0x1419a7fda: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3125;

    // 0x1419a7fe9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t446;
    *(uint8_t*)0x7fff001fee0e = t447;
    *(uint8_t*)0x7fff001fee0d = t448;
    *(uint8_t*)0x7fff001fee0c = t449;
    *(uint8_t*)0x7fff001fee0b = t450;
    *(uint8_t*)0x7fff001fee0a = t451;
    *(uint8_t*)0x7fff001fee09 = t452;
    *(uint64_t*)0x7fff001fee08 = v3138;

    // 0x1419a7ff5: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t453;
    *(uint8_t*)0x7fff001fec76 = t454;
    *(uint8_t*)0x7fff001fec75 = t455;
    *(uint8_t*)0x7fff001fec74 = t456;
    *(uint8_t*)0x7fff001fec73 = t457;
    *(uint8_t*)0x7fff001fec72 = t458;
    *(uint8_t*)0x7fff001fec71 = t459;
    *(uint64_t*)0x7fff001fec70 = v3151;

    // 0x1419a8004: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v3164;

    // 0x1419a8013: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t460;
    *(uint8_t*)0x7fff001fee2e = t461;
    *(uint8_t*)0x7fff001fee2d = t462;
    *(uint8_t*)0x7fff001fee2c = t463;
    *(uint8_t*)0x7fff001fee2b = t464;
    *(uint8_t*)0x7fff001fee2a = t465;
    *(uint8_t*)0x7fff001fee29 = t466;
    *(uint64_t*)0x7fff001fee28 = v3177;

    // 0x1419a801f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3190;

    // 0x1419a802e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t467;
    *(uint8_t*)0x7fff001fecde = t468;
    *(uint8_t*)0x7fff001fecdd = t469;
    *(uint8_t*)0x7fff001fecdc = t470;
    *(uint8_t*)0x7fff001fecdb = t471;
    *(uint8_t*)0x7fff001fecda = t472;
    *(uint8_t*)0x7fff001fecd9 = t473;
    *(uint64_t*)0x7fff001fecd8 = v3203;

    // 0x1419a803d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t474;
    *(uint8_t*)0x7fff001fed86 = t475;
    *(uint8_t*)0x7fff001fed85 = t476;
    *(uint8_t*)0x7fff001fed84 = t477;
    *(uint8_t*)0x7fff001fed83 = t478;
    *(uint8_t*)0x7fff001fed82 = t479;
    *(uint8_t*)0x7fff001fed81 = t480;
    *(uint64_t*)0x7fff001fed80 = v3216;

    // 0x1419a804c: mov qword ptr [rbp - 0x1e0], r11
    *(uint64_t*)0x7fff001fec50 = v3229;

    // 0x1419a805b: mov qword ptr [rbp - 0x1d8], r11
    *(uint64_t*)0x7fff001fec58 = v3242;

    // 0x1419a806a: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t481;
    *(uint8_t*)0x7fff001fec4e = t482;
    *(uint8_t*)0x7fff001fec4d = t483;
    *(uint8_t*)0x7fff001fec4c = t484;
    *(uint8_t*)0x7fff001fec4b = t485;
    *(uint8_t*)0x7fff001fec4a = t486;
    *(uint8_t*)0x7fff001fec49 = t487;
    *(uint64_t*)0x7fff001fec48 = v3255;

    // 0x1419a8079: mov qword ptr [rbp - 0x1c8], r11
    *(uint64_t*)0x7fff001fec68 = v3268;

    // 0x1419a808e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3283;

    // 0x1419a80af: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xe98da598a3114fed;

    // 0x1419a80c2: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xe98da598a3114fee;

    // 0x1419a80c9: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3336;

    // 0x1419a80fa: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1419a8136: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v3479;

    // 0x1419a817b: mov qword ptr [rbx + r11], rsi
    *(uint8_t*)0x7fff001fed67 = t453;
    *(uint8_t*)0x7fff001fed66 = t454;
    *(uint8_t*)0x7fff001fed65 = t455;
    *(uint8_t*)0x7fff001fed64 = t456;
    *(uint8_t*)0x7fff001fed63 = t457;
    *(uint8_t*)0x7fff001fed62 = t458;
    *(uint8_t*)0x7fff001fed61 = t459;
    *(uint64_t*)0x7fff001fed60 = v3151;

    // 0x1419a81b6: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001fed67 = t425;
    *(uint8_t*)0x7fff001fed66 = t426;
    *(uint8_t*)0x7fff001fed65 = t427;
    *(uint8_t*)0x7fff001fed64 = t428;
    *(uint8_t*)0x7fff001fed63 = t429;
    *(uint8_t*)0x7fff001fed62 = t430;
    *(uint8_t*)0x7fff001fed61 = t431;
    *(uint64_t*)0x7fff001fed60 = v3021;

    // 0x1419a81f2: mov qword ptr [rbx + r11], rdx
    *(uint8_t*)0x7fff001fed67 = t488;
    *(uint8_t*)0x7fff001fed66 = t489;
    *(uint8_t*)0x7fff001fed65 = t490;
    *(uint8_t*)0x7fff001fed64 = t491;
    *(uint8_t*)0x7fff001fed63 = t492;
    *(uint8_t*)0x7fff001fed62 = t493;
    *(uint8_t*)0x7fff001fed61 = t494;
    *(uint64_t*)0x7fff001fed60 = v3680;

    // 0x1419a8231: mov qword ptr [r11 + r8], rdx
    *(uint64_t*)0x7fff001fed60 = v3744;

    // 0x1419a826d: mov qword ptr [r11 + r8], rdx
    *(uint8_t*)0x7fff001fed67 = t495;
    *(uint8_t*)0x7fff001fed66 = t496;
    *(uint8_t*)0x7fff001fed65 = t497;
    *(uint8_t*)0x7fff001fed64 = t498;
    *(uint8_t*)0x7fff001fed63 = t499;
    *(uint8_t*)0x7fff001fed62 = t500;
    *(uint8_t*)0x7fff001fed61 = t501;
    *(uint64_t*)0x7fff001fed60 = v3808;

    // 0x1419a82a5: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed67 = t474;
    *(uint8_t*)0x7fff001fed66 = t475;
    *(uint8_t*)0x7fff001fed65 = t476;
    *(uint8_t*)0x7fff001fed64 = t477;
    *(uint8_t*)0x7fff001fed63 = t478;
    *(uint8_t*)0x7fff001fed62 = t479;
    *(uint8_t*)0x7fff001fed61 = t480;
    *(uint64_t*)0x7fff001fed60 = v3216;

    // 0x1419a82e1: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed67 = t502;
    *(uint8_t*)0x7fff001fed66 = t503;
    *(uint8_t*)0x7fff001fed65 = t504;
    *(uint8_t*)0x7fff001fed64 = t505;
    *(uint8_t*)0x7fff001fed63 = t506;
    *(uint8_t*)0x7fff001fed62 = t507;
    *(uint8_t*)0x7fff001fed61 = t508;
    *(uint64_t*)0x7fff001fed60 = v3934;

    // 0x1419a8320: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed67 = t509;
    *(uint8_t*)0x7fff001fed66 = t510;
    *(uint8_t*)0x7fff001fed65 = t511;
    *(uint8_t*)0x7fff001fed64 = t512;
    *(uint8_t*)0x7fff001fed63 = t513;
    *(uint8_t*)0x7fff001fed62 = t514;
    *(uint8_t*)0x7fff001fed61 = t515;
    *(uint64_t*)0x7fff001fed60 = v3998;

    // 0x1419a8399: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4134;

    // 0x1419a83cd: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4180;

    // 0x1419a8427: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4271;

    // 0x1419a8461: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4332;

    // 0x1419a847e: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3528;

    // 0x1419a8514: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4203;

    // 0x1419a853c: mov qword ptr [r11 + rdx], r14
    *(uint64_t*)0x7fff001fed60 = v4568;

    // 0x1419a857c: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001fed60 = v4549;

    // 0x1419a858d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4156;

    // 0x1419a85d2: mov qword ptr [rdx + rcx], r9
    *(uint64_t*)0x7fff001fed60 = v4724;

    // 0x1419a8608: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4499;

    // 0x1419a8643: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4845;

    // 0x1419a864e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4872;

    // 0x1419a86bd: cmp r8, rsi
    *(bytes<0>*)<sym> = v4915;

    // 0x1419a86cc: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v4981;

    // 0x1419a86d3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a86e6: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5095;

    // 0x1419a872f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5177;

    // 0x1419a8740: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5198;

    // 0x1419a8786: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5282;

    // 0x1419a8795: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5309;

    // 0x1419a87a0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5326;

    // 0x1419a87e7: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a87ee: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8833: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a883d: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8853: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8863: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a88b8: cmp cx, 0x79
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a88c6: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a88e7: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a899e: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v6040;

    // 0x1419a8a0c: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v6139;

    // 0x1419a8a23: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v6158;

    // 0x1419a8a50: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v6223;

    // 0x1419a8a60: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t516;
    *(uint8_t*)0x7fff001fee0e = t517;
    *(uint8_t*)0x7fff001fee0d = t518;
    *(uint8_t*)0x7fff001fee0c = t519;
    *(uint8_t*)0x7fff001fee0b = t520;
    *(uint8_t*)0x7fff001fee0a = t521;
    *(uint8_t*)0x7fff001fee09 = t522;
    *(uint64_t*)0x7fff001fee08 = v6238;

    // 0x1419a8a6a: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t523;
    *(uint8_t*)0x7fff001fed4e = t524;
    *(uint8_t*)0x7fff001fed4d = t525;
    *(uint8_t*)0x7fff001fed4c = t526;
    *(uint8_t*)0x7fff001fed4b = t527;
    *(uint8_t*)0x7fff001fed4a = t528;
    *(uint8_t*)0x7fff001fed49 = t529;
    *(uint64_t*)0x7fff001fed48 = v6263;

    // 0x1419a8a98: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t530;
    *(uint8_t*)0x7fff001fee06 = t531;
    *(uint8_t*)0x7fff001fee05 = t532;
    *(uint8_t*)0x7fff001fee04 = t533;
    *(uint8_t*)0x7fff001fee03 = t534;
    *(uint8_t*)0x7fff001fee02 = t535;
    *(uint8_t*)0x7fff001fee01 = t536;
    *(uint64_t*)0x7fff001fee00 = v6345;

    // 0x1419a8a9e: cmp r10, rbx
    *(bytes<0>*)<sym> = t537;

    // 0x1419a8aa4: cmp rdx, rbx
    *(bytes<0>*)<sym> = t538;

    // 0x1419a8aa7: adc ecx, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x1419a8ac1: cmp qword ptr [rbp - 0x110], r8
    *(bytes<0>*)<sym> = v6139;

    // 0x1419a8ad0: cmp rax, r14
    *(bytes<0>*)<sym> = v6290;

    // 0x1419a8ad7: cmp rax, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v6290;

    // 0x1419a8af2: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v6478;

    // 0x1419a8b16: cmp r10, r8
    *(bytes<0>*)<sym> = v6322;

    // 0x1419a8b64: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6677;

    // 0x1419a8beb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t540;
    *(uint8_t*)0x7fff001fed46 = t541;
    *(uint8_t*)0x7fff001fed45 = t542;
    *(uint8_t*)0x7fff001fed44 = t543;
    *(uint8_t*)0x7fff001fed43 = t544;
    *(uint8_t*)0x7fff001fed42 = t545;
    *(uint8_t*)0x7fff001fed41 = t546;
    *(uint64_t*)0x7fff001fed40 = v6823;

    // 0x1419a8c08: cmp qword ptr [rbp - 0xe8], rax
    *(bytes<0>*)<sym> = t547;

    // 0x1419a8c23: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t548;
    *(uint8_t*)0x7fff001fedb6 = t549;
    *(uint8_t*)0x7fff001fedb5 = t550;
    *(uint8_t*)0x7fff001fedb4 = t551;
    *(uint8_t*)0x7fff001fedb3 = t552;
    *(uint8_t*)0x7fff001fedb2 = t553;
    *(uint8_t*)0x7fff001fedb1 = t554;
    *(uint64_t*)0x7fff001fedb0 = v6894;

    // 0x1419a8c27: cmp rax, 0x44
    *(bytes<0>*)<sym> = t555;

    // 0x1419a8c2b: adc esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t556;

    // 0x1419a8c47: cmp r14, rbx
    *(bytes<0>*)<sym> = v6760;

    // 0x1419a8c80: cmp r10, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8c87: cmp r10, r9
    *(bytes<0>*)<sym> = v6838;

    // 0x1419a8cb7: cmp r8, rbx
    *(bytes<0>*)<sym> = v7008;

    // 0x1419a8d02: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7237;

    // 0x1419a8d49: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v7318;

    // 0x1419a8d89: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v7405;

    // 0x1419a8da2: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t557;
    *(uint8_t*)0x7fff001fee16 = t558;
    *(uint8_t*)0x7fff001fee15 = t559;
    *(uint8_t*)0x7fff001fee14 = t560;
    *(uint8_t*)0x7fff001fee13 = t561;
    *(uint8_t*)0x7fff001fee12 = t562;
    *(uint8_t*)0x7fff001fee11 = t563;
    *(uint64_t*)0x7fff001fee10 = v7450;

    // 0x1419a8dac: cmp rsi, r12
    *(bytes<0>*)<sym> = t564;

    // 0x1419a8db3: cmp r13, r12
    *(bytes<0>*)<sym> = t565;

    // 0x1419a8db6: adc r10d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t566;

    // 0x1419a8ddd: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8de4: cmp rdx, rax
    *(bytes<0>*)<sym> = v7398;

    // 0x1419a8e29: cmp r12, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v7652;

    // 0x1419a8e3c: cmp rsi, r12
    *(bytes<0>*)<sym> = v7468;

    // 0x1419a8e54: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7693;

    // 0x1419a8e63: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v7708;

    // 0x1419a8e7e: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7725;

    // 0x1419a8e88: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v7738;

    // 0x1419a8eda: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7824;

    // 0x1419a8f02: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7833;

    // 0x1419a8f19: cmp di, si
    *(bytes<0>*)<sym> = 0xffac;

    // 0x1419a8f22: cmp ax, si
    *(bytes<0>*)<sym> = 0xff58;

    // 0x1419a8f54: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v8046;

    // 0x1419a8f6c: cmp bx, r12w
    *(bytes<0>*)<sym> = 0xfee9;

    // 0x1419a8f79: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x117;

    // 0x1419a8f8f: cmp dx, r12w
    *(bytes<0>*)<sym> = 0xfdd2;

    // 0x1419a8f9e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x1d2;

    // 0x1419a8fd9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8285;

    // 0x1419a8fe8: cmp r14w, dx
    *(bytes<0>*)<sym> = 0xe3;

    // 0x1419a8ffa: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x31d;

    // 0x1419a900a: cmp r15w, dx
    *(bytes<0>*)<sym> = 0xfdc6;

    // 0x1419a901c: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x1c6;

    // 0x1419a912a: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v8743;

    // 0x1419a9140: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v8778;

    // 0x1419a9186: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v8858;

    // 0x1419a919a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8880;

    // 0x1419a9209: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9012;

    // 0x1419a922d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a9233: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9068;

    // 0x1419a9270: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a92b6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a9330: cmp r14, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x1419a9337: mov byte ptr [rbp - 0xc], r11b
    *(uint8_t*)0x7fff001fee24 = t568;
    *(uint8_t*)0x7fff001fee24 = t568;

    // 0x1419a9374: cmp r10, rcx
    *(bytes<0>*)<sym> = t569;

    // 0x1419a937b: mov byte ptr [rbp - 0xd], r14b
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee23 = t570;

    // 0x1419a93ab: mov eax, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x1419a93bb: cmp r10, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x1419a93c2: mov byte ptr [rbp - 0xb], r11b
    *(uint8_t*)0x7fff001fee25 = t573;
    *(uint8_t*)0x7fff001fee25 = t573;

    // 0x1419a93f2: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v9569;

    // 0x1419a9424: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9645;

    // 0x1419a94ac: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9802;

    // 0x1419a94c3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9b03b568107b0339;

    // 0x1419a9511: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xee3b4a8ed37a05f7;

    // 0x1419a9558: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe38138cd94a15ca5;

    // 0x1419a9598: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v10079;

    // 0x1419a95e2: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10159;

    // 0x1419a9654: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v10303;

    // 0x1419a966f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1f857e5f016fde1;

    // 0x1419a96af: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bf34aa39c4b2381;

    // 0x1419a96f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x24488fd22b0fd661;

    // 0x1419a9752: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10615;

    // 0x1419a975d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10637;

    // 0x1419a97de: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t574;
    *(uint8_t*)0x7fff001feca6 = t575;
    *(uint8_t*)0x7fff001feca5 = t576;
    *(uint8_t*)0x7fff001feca4 = t577;
    *(uint8_t*)0x7fff001feca3 = t578;
    *(uint8_t*)0x7fff001feca2 = t579;
    *(uint8_t*)0x7fff001feca1 = t580;
    *(uint64_t*)0x7fff001feca0 = v10744;

    // 0x1419a97f5: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t581;
    *(uint8_t*)0x7fff001fecbe = t582;
    *(uint8_t*)0x7fff001fecbd = t583;
    *(uint8_t*)0x7fff001fecbc = t584;
    *(uint8_t*)0x7fff001fecbb = t585;
    *(uint8_t*)0x7fff001fecba = t586;
    *(uint8_t*)0x7fff001fecb9 = t587;
    *(uint64_t*)0x7fff001fecb8 = v10767;

    // 0x1419a9815: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t588;
    *(uint8_t*)0x7fff001fec9e = t589;
    *(uint8_t*)0x7fff001fec9d = t590;
    *(uint8_t*)0x7fff001fec9c = t591;
    *(uint8_t*)0x7fff001fec9b = t592;
    *(uint8_t*)0x7fff001fec9a = t593;
    *(uint8_t*)0x7fff001fec99 = t594;
    *(uint64_t*)0x7fff001fec98 = v10811;

    // 0x1419a985e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t595;
    *(uint8_t*)0x7fff001fed56 = t596;
    *(uint8_t*)0x7fff001fed55 = t597;
    *(uint8_t*)0x7fff001fed54 = t598;
    *(uint8_t*)0x7fff001fed53 = t599;
    *(uint8_t*)0x7fff001fed52 = t600;
    *(uint8_t*)0x7fff001fed51 = t601;
    *(uint64_t*)0x7fff001fed50 = v10893;

    // 0x1419a9876: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t602;
    *(uint8_t*)0x7fff001fed5e = t603;
    *(uint8_t*)0x7fff001fed5d = t604;
    *(uint8_t*)0x7fff001fed5c = t605;
    *(uint8_t*)0x7fff001fed5b = t606;
    *(uint8_t*)0x7fff001fed5a = t607;
    *(uint8_t*)0x7fff001fed59 = t608;
    *(uint64_t*)0x7fff001fed58 = v10921;

    // 0x1419a9893: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t609;
    *(uint8_t*)0x7fff001fecc6 = t610;
    *(uint8_t*)0x7fff001fecc5 = t611;
    *(uint8_t*)0x7fff001fecc4 = t612;
    *(uint8_t*)0x7fff001fecc3 = t613;
    *(uint8_t*)0x7fff001fecc2 = t614;
    *(uint8_t*)0x7fff001fecc1 = t615;
    *(uint64_t*)0x7fff001fecc0 = v10958;

    // 0x1419a989d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t616;
    *(uint8_t*)0x7fff001fecb6 = t617;
    *(uint8_t*)0x7fff001fecb5 = t618;
    *(uint8_t*)0x7fff001fecb4 = t619;
    *(uint8_t*)0x7fff001fecb3 = t620;
    *(uint8_t*)0x7fff001fecb2 = t621;
    *(uint8_t*)0x7fff001fecb1 = t622;
    *(uint64_t*)0x7fff001fecb0 = v10976;

    // 0x1419a98b6: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t623;
    *(uint8_t*)0x7fff001fecae = t624;
    *(uint8_t*)0x7fff001fecad = t625;
    *(uint8_t*)0x7fff001fecac = t626;
    *(uint8_t*)0x7fff001fecab = t627;
    *(uint8_t*)0x7fff001fecaa = t628;
    *(uint8_t*)0x7fff001feca9 = t629;
    *(uint64_t*)0x7fff001feca8 = v11013;

    // 0x1419a98c7: cmp r8, rcx
    *(bytes<0>*)<sym> = t630;

    // 0x1419a98ce: cmp rax, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x1419a98d1: adc r15d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x1419a98d4: mov edx, r9d
    *(bytes<0>*)<sym> = t633;

    // 0x1419a98d7: shl edx, 0x15
    *(bytes<0>*)<sym> = t634;

    // 0x1419a98da: sub edx, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x1419a98f3: cmp rcx, r14
    *(bytes<0>*)<sym> = t636;

    // 0x1419a98f6: adc edi, 0
    *(bytes<0>*)<sym> = t637;

    // 0x1419a990b: mov dword ptr [r8 + rax], r9d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1419a990f: cmp rcx, qword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t638;

    // 0x1419a9916: sbb edi, 0
    *(bytes<0>*)<sym> = t639;

    // 0x1419a991e: and eax, edi
    *(bytes<0>*)<sym> = t640;

    // 0x1419a9926: and r8d, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1419a9930: add ecx, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1419a9932: sub ecx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x1419a9934: add r11d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x1419a9937: add r12d, r11d
    *(bytes<0>*)<sym> = t645;

    // 0x1419a993a: imul eax, eax, 0x1ffffb
    *(bytes<0>*)<sym> = t646;

    // 0x1419a994d: shl ecx, 0x15
    *(bytes<0>*)<sym> = t647;

    // 0x1419a9957: cmp rdx, qword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t648;

    // 0x1419a995e: adc r10d, r12d
    *(bytes<0>*)<sym> = t649;

    // 0x1419a9961: cmp rsi, rdx
    *(bytes<0>*)<sym> = t650;

    // 0x1419a9964: adc r10d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x1419a9967: lea eax, [r8 + r8*4]
    *(bytes<0>*)<sym> = t652;

    // 0x1419a996b: sub r10d, eax
    *(bytes<0>*)<sym> = t653;

    // 0x1419a996e: add r10d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1419a9971: add r10d, r15d
    *(bytes<0>*)<sym> = t655;

    // 0x1419a99dc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11410;

    // 0x1419a9a14: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a9a25: mov qword ptr [rbx], rdi
    *(uint64_t*)0x7fff001fee40 = v11506;

    // 0x1419a9a2b: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t656;
    *(uint8_t*)0x7fff001fee4e = t657;
    *(uint8_t*)0x7fff001fee4d = t658;
    *(uint8_t*)0x7fff001fee4c = t659;
    *(uint8_t*)0x7fff001fee4b = t660;
    *(uint8_t*)0x7fff001fee4a = t661;
    *(uint8_t*)0x7fff001fee49 = t662;
    *(uint64_t*)0x7fff001fee48 = v11442;

    // 0x1419a9a2f: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a9a7e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11428;

    // 0x1419a9b49: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe38;

    // 0x1419a9bb0: cmp r15, r8
    *(bytes<0>*)<sym> = 0xffffffffce2ba3ac;

    // 0x1419a9bbe: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t663;
    *(uint8_t*)0x7fff001fee76 = t664;
    *(uint8_t*)0x7fff001fee75 = t665;
    *(uint8_t*)0x7fff001fee74 = t666;
    *(uint8_t*)0x7fff001fee73 = t667;
    *(uint8_t*)0x7fff001fee72 = t668;
    *(uint8_t*)0x7fff001fee71 = t669;
    *(uint64_t*)0x7fff001fee70 = v11642;

    // 0x1419a9bc3: cmp r8, rbx
    *(bytes<0>*)<sym> = v11961;

    // 0x1419a9bc9: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v11940;

    // 0x1419a9c12: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t670;
    *(uint8_t*)0x7fff001fef2e = t671;
    *(uint8_t*)0x7fff001fef2d = t672;
    *(uint8_t*)0x7fff001fef2c = t673;
    *(uint8_t*)0x7fff001fef2b = t674;
    *(uint8_t*)0x7fff001fef2a = t675;
    *(uint8_t*)0x7fff001fef29 = t676;
    *(uint64_t*)0x7fff001fef28 = v12095;

    // 0x1419a9c45: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1419a9cf2: mov qword ptr [r8 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v12326;

    // 0x1419a9d15: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t677;
    *(uint8_t*)0x7fff001fef46 = t678;
    *(uint8_t*)0x7fff001fef45 = t679;
    *(uint8_t*)0x7fff001fef44 = t680;
    *(uint8_t*)0x7fff001fef43 = t681;
    *(uint8_t*)0x7fff001fef42 = t682;
    *(uint8_t*)0x7fff001fef41 = t683;
    *(uint64_t*)0x7fff001fef40 = v12363;

    // 0x1419a9d3e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12400;

    // 0x1419a9ded: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v12618;

    // 0x1419a9eb2: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t684;
    *(uint8_t*)0x7fff001fed86 = t685;
    *(uint8_t*)0x7fff001fed85 = t686;
    *(uint8_t*)0x7fff001fed84 = t687;
    *(uint8_t*)0x7fff001fed83 = t688;
    *(uint8_t*)0x7fff001fed82 = t689;
    *(uint8_t*)0x7fff001fed81 = t690;
    *(uint64_t*)0x7fff001fed80 = v12822;

    // 0x1419a9f26: mov qword ptr [r12 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12452;

    // 0x1419a9fc3: mov qword ptr [r12 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13105;

    // 0x1419a9fd1: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t691;
    *(uint8_t*)0x7fff001fef96 = t692;
    *(uint8_t*)0x7fff001fef95 = t693;
    *(uint8_t*)0x7fff001fef94 = t694;
    *(uint8_t*)0x7fff001fef93 = t695;
    *(uint8_t*)0x7fff001fef92 = t696;
    *(uint8_t*)0x7fff001fef91 = t697;
    *(uint64_t*)0x7fff001fef90 = v12730;

    // 0x1419aa039: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t698;
    *(uint8_t*)0x7fff001fef9e = t699;
    *(uint8_t*)0x7fff001fef9d = t700;
    *(uint8_t*)0x7fff001fef9c = t701;
    *(uint8_t*)0x7fff001fef9b = t702;
    *(uint8_t*)0x7fff001fef9a = t703;
    *(uint8_t*)0x7fff001fef99 = t704;
    *(uint64_t*)0x7fff001fef98 = v13273;

    // 0x1419aa041: mov qword ptr [r12 + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v13265;

    // 0x1419aa049: mov qword ptr [r12 + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13257;

    // 0x1419aa114: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v13488;

    // 0x1419aa199: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x7e;
    *(uint8_t*)0x7fff001fefde = 0x6f;
    *(uint8_t*)0x7fff001fefdd = 0x94;
    *(uint8_t*)0x7fff001fefdc = 0x11;
    *(uint8_t*)0x7fff001fefdb = 0x15;
    *(uint8_t*)0x7fff001fefda = 0xf3;
    *(uint8_t*)0x7fff001fefd9 = 0x2b;
    *(uint64_t*)0x7fff001fefd8 = v13651;

    // 0x1419aa1af: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x91;
    *(uint8_t*)0x7fff001fefe6 = 0xa9;
    *(uint8_t*)0x7fff001fefe5 = 0xb2;
    *(uint8_t*)0x7fff001fefe4 = 0x1b;
    *(uint8_t*)0x7fff001fefe3 = 0x6d;
    *(uint8_t*)0x7fff001fefe2 = 0xd7;
    *(uint8_t*)0x7fff001fefe1 = 0x77;
    *(uint64_t*)0x7fff001fefe0 = v13676;

    // 0x1419a7e92: push rbp
    *(uint8_t*)0x7fff001fee37 = t712;
    *(uint8_t*)0x7fff001fee36 = t713;
    *(uint8_t*)0x7fff001fee35 = t714;
    *(uint8_t*)0x7fff001fee34 = t715;
    *(uint8_t*)0x7fff001fee33 = t716;
    *(uint8_t*)0x7fff001fee32 = t717;
    *(uint8_t*)0x7fff001fee31 = t718;
    *(uint64_t*)0x7fff001fee30 = v13853;

    // 0x1419a7ea1: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xe5;
    *(uint8_t*)0x7fff001fecce = 0x6a;
    *(uint8_t*)0x7fff001feccd = 0xa4;
    *(uint8_t*)0x7fff001feccc = 0xc0;
    *(uint8_t*)0x7fff001feccb = 0x8c;
    *(uint8_t*)0x7fff001fecca = 0x57;
    *(uint8_t*)0x7fff001fecc9 = 0xd;
    *(uint64_t*)0x7fff001fecc8 = v13880;

    // 0x1419a7ead: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t719;
    *(uint8_t*)0x7fff001fed16 = t720;
    *(uint8_t*)0x7fff001fed15 = t721;
    *(uint8_t*)0x7fff001fed14 = t722;
    *(uint8_t*)0x7fff001fed13 = t723;
    *(uint8_t*)0x7fff001fed12 = t724;
    *(uint8_t*)0x7fff001fed11 = t725;
    *(uint64_t*)0x7fff001fed10 = v13893;

    // 0x1419a7edd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb4239782ca4a9fe2;

    // 0x1419a7ef0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x84c4241d66eaac;

    // 0x1419a7f03: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x84c4241d66eaab;

    // 0x1419a7f0c: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13974;

    // 0x1419a7f33: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v14019;

    // 0x1419a7f37: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13936;

    // 0x1419a7f4d: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t726;
    *(uint8_t*)0x7fff001fec86 = t727;
    *(uint8_t*)0x7fff001fec85 = t728;
    *(uint8_t*)0x7fff001fec84 = t729;
    *(uint8_t*)0x7fff001fec83 = t730;
    *(uint8_t*)0x7fff001fec82 = t731;
    *(uint8_t*)0x7fff001fec81 = t732;
    *(uint64_t*)0x7fff001fec80 = v14068;

    // 0x1419a7f62: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v14083;

    // 0x1419a7f6e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t733;
    *(uint8_t*)0x7fff001fee06 = t734;
    *(uint8_t*)0x7fff001fee05 = t735;
    *(uint8_t*)0x7fff001fee04 = t736;
    *(uint8_t*)0x7fff001fee03 = t737;
    *(uint8_t*)0x7fff001fee02 = t738;
    *(uint8_t*)0x7fff001fee01 = t739;
    *(uint64_t*)0x7fff001fee00 = v14096;

    // 0x1419a7f7a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t740;
    *(uint8_t*)0x7fff001fedfe = t741;
    *(uint8_t*)0x7fff001fedfd = t742;
    *(uint8_t*)0x7fff001fedfc = t743;
    *(uint8_t*)0x7fff001fedfb = t744;
    *(uint8_t*)0x7fff001fedfa = t745;
    *(uint8_t*)0x7fff001fedf9 = t746;
    *(uint64_t*)0x7fff001fedf8 = v14109;

    // 0x1419a7f86: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14122;

    // 0x1419a7f92: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v14135;

    // 0x1419a7fa1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v14148;

    // 0x1419a7fb0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v14161;

    // 0x1419a7fbf: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14174;

    // 0x1419a7fcb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t747;
    *(uint8_t*)0x7fff001fece6 = t748;
    *(uint8_t*)0x7fff001fece5 = t749;
    *(uint8_t*)0x7fff001fece4 = t750;
    *(uint8_t*)0x7fff001fece3 = t751;
    *(uint8_t*)0x7fff001fece2 = t752;
    *(uint8_t*)0x7fff001fece1 = t753;
    *(uint64_t*)0x7fff001fece0 = v14187;

    // 0x1419a7fda: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14200;

    // 0x1419a7fe9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t754;
    *(uint8_t*)0x7fff001fee0e = t755;
    *(uint8_t*)0x7fff001fee0d = t756;
    *(uint8_t*)0x7fff001fee0c = t757;
    *(uint8_t*)0x7fff001fee0b = t758;
    *(uint8_t*)0x7fff001fee0a = t759;
    *(uint8_t*)0x7fff001fee09 = t760;
    *(uint64_t*)0x7fff001fee08 = v14213;

    // 0x1419a7ff5: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t761;
    *(uint8_t*)0x7fff001fec76 = t762;
    *(uint8_t*)0x7fff001fec75 = t763;
    *(uint8_t*)0x7fff001fec74 = t764;
    *(uint8_t*)0x7fff001fec73 = t765;
    *(uint8_t*)0x7fff001fec72 = t766;
    *(uint8_t*)0x7fff001fec71 = t767;
    *(uint64_t*)0x7fff001fec70 = v14226;

    // 0x1419a8004: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v14239;

    // 0x1419a8013: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t768;
    *(uint8_t*)0x7fff001fee2e = t769;
    *(uint8_t*)0x7fff001fee2d = t770;
    *(uint8_t*)0x7fff001fee2c = t771;
    *(uint8_t*)0x7fff001fee2b = t772;
    *(uint8_t*)0x7fff001fee2a = t773;
    *(uint8_t*)0x7fff001fee29 = t774;
    *(uint64_t*)0x7fff001fee28 = v14252;

    // 0x1419a801f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v14265;

    // 0x1419a802e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t775;
    *(uint8_t*)0x7fff001fecde = t776;
    *(uint8_t*)0x7fff001fecdd = t777;
    *(uint8_t*)0x7fff001fecdc = t778;
    *(uint8_t*)0x7fff001fecdb = t779;
    *(uint8_t*)0x7fff001fecda = t780;
    *(uint8_t*)0x7fff001fecd9 = t781;
    *(uint64_t*)0x7fff001fecd8 = v14278;

    // 0x1419a803d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t782;
    *(uint8_t*)0x7fff001fed86 = t783;
    *(uint8_t*)0x7fff001fed85 = t784;
    *(uint8_t*)0x7fff001fed84 = t785;
    *(uint8_t*)0x7fff001fed83 = t786;
    *(uint8_t*)0x7fff001fed82 = t787;
    *(uint8_t*)0x7fff001fed81 = t788;
    *(uint64_t*)0x7fff001fed80 = v14291;

    // 0x1419a804c: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14304;

    // 0x1419a805b: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14317;

    // 0x1419a806a: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t789;
    *(uint8_t*)0x7fff001fec4e = t790;
    *(uint8_t*)0x7fff001fec4d = t791;
    *(uint8_t*)0x7fff001fec4c = t792;
    *(uint8_t*)0x7fff001fec4b = t793;
    *(uint8_t*)0x7fff001fec4a = t794;
    *(uint8_t*)0x7fff001fec49 = t795;
    *(uint64_t*)0x7fff001fec48 = v14330;

    // 0x1419a8079: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x7e;
    *(uint8_t*)0x7fff001fec6e = 0x6f;
    *(uint8_t*)0x7fff001fec6d = 0x94;
    *(uint8_t*)0x7fff001fec6c = 0x11;
    *(uint8_t*)0x7fff001fec6b = 0x15;
    *(uint8_t*)0x7fff001fec6a = 0xf3;
    *(uint8_t*)0x7fff001fec69 = 0x2b;
    *(uint64_t*)0x7fff001fec68 = v14343;

    // 0x1419a808e: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14358;

    // 0x1419a80af: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x33bc88bad7da9ce9;

    // 0x1419a80c2: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x33bc88bad7da9cea;

    // 0x1419a80c9: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14411;

    // 0x1419a80fa: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v12921;

    // 0x1419a8136: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14554;

    // 0x1419a817b: mov qword ptr [rbx + r11], rsi
    *(uint8_t*)0x7fff001fed67 = t761;
    *(uint8_t*)0x7fff001fed66 = t762;
    *(uint8_t*)0x7fff001fed65 = t763;
    *(uint8_t*)0x7fff001fed64 = t764;
    *(uint8_t*)0x7fff001fed63 = t765;
    *(uint8_t*)0x7fff001fed62 = t766;
    *(uint8_t*)0x7fff001fed61 = t767;
    *(uint64_t*)0x7fff001fed60 = v14226;

    // 0x1419a81b6: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001fed67 = t733;
    *(uint8_t*)0x7fff001fed66 = t734;
    *(uint8_t*)0x7fff001fed65 = t735;
    *(uint8_t*)0x7fff001fed64 = t736;
    *(uint8_t*)0x7fff001fed63 = t737;
    *(uint8_t*)0x7fff001fed62 = t738;
    *(uint8_t*)0x7fff001fed61 = t739;
    *(uint64_t*)0x7fff001fed60 = v14096;

    // 0x1419a81f2: mov qword ptr [rbx + r11], rdx
    *(uint8_t*)0x7fff001fed67 = t796;
    *(uint8_t*)0x7fff001fed66 = t797;
    *(uint8_t*)0x7fff001fed65 = t798;
    *(uint8_t*)0x7fff001fed64 = t799;
    *(uint8_t*)0x7fff001fed63 = t800;
    *(uint8_t*)0x7fff001fed62 = t801;
    *(uint8_t*)0x7fff001fed61 = t802;
    *(uint64_t*)0x7fff001fed60 = v14755;

    // 0x1419a8231: mov qword ptr [r11 + r8], rdx
    *(uint64_t*)0x7fff001fed60 = v14819;

    // 0x1419a826d: mov qword ptr [r11 + r8], rdx
    *(uint8_t*)0x7fff001fed67 = t803;
    *(uint8_t*)0x7fff001fed66 = t804;
    *(uint8_t*)0x7fff001fed65 = t805;
    *(uint8_t*)0x7fff001fed64 = t806;
    *(uint8_t*)0x7fff001fed63 = t807;
    *(uint8_t*)0x7fff001fed62 = t808;
    *(uint8_t*)0x7fff001fed61 = t809;
    *(uint64_t*)0x7fff001fed60 = v14883;

    // 0x1419a82a5: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed67 = t782;
    *(uint8_t*)0x7fff001fed66 = t783;
    *(uint8_t*)0x7fff001fed65 = t784;
    *(uint8_t*)0x7fff001fed64 = t785;
    *(uint8_t*)0x7fff001fed63 = t786;
    *(uint8_t*)0x7fff001fed62 = t787;
    *(uint8_t*)0x7fff001fed61 = t788;
    *(uint64_t*)0x7fff001fed60 = v14291;

    // 0x1419a82e1: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed67 = t810;
    *(uint8_t*)0x7fff001fed66 = t811;
    *(uint8_t*)0x7fff001fed65 = t812;
    *(uint8_t*)0x7fff001fed64 = t813;
    *(uint8_t*)0x7fff001fed63 = t814;
    *(uint8_t*)0x7fff001fed62 = t815;
    *(uint8_t*)0x7fff001fed61 = t816;
    *(uint64_t*)0x7fff001fed60 = v15009;

    // 0x1419a8320: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fed67 = t817;
    *(uint8_t*)0x7fff001fed66 = t818;
    *(uint8_t*)0x7fff001fed65 = t819;
    *(uint8_t*)0x7fff001fed64 = t820;
    *(uint8_t*)0x7fff001fed63 = t821;
    *(uint8_t*)0x7fff001fed62 = t822;
    *(uint8_t*)0x7fff001fed61 = t823;
    *(uint64_t*)0x7fff001fed60 = v15073;

    // 0x1419a8358: movups xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1419a8399: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v15209;

    // 0x1419a83cd: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v15255;

    // 0x1419a8427: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v15346;

    // 0x1419a8461: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v15407;

    // 0x1419a847e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14603;

    // 0x1419a8514: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v15278;

    // 0x1419a853c: mov qword ptr [r11 + rdx], r14
    *(uint64_t*)0x7fff001fed60 = v15643;

    // 0x1419a857c: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001fed60 = v15624;

    // 0x1419a858d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v15231;

    // 0x1419a85d2: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed67 = 0x70;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x3b;
    *(uint8_t*)0x7fff001fed64 = 0xbc;
    *(uint8_t*)0x7fff001fed63 = 0xf6;
    *(uint8_t*)0x7fff001fed62 = 0x5a;
    *(uint8_t*)0x7fff001fed61 = 0x59;
    *(uint64_t*)0x7fff001fed60 = v15799;

    // 0x1419a8608: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x91;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0xb2;
    *(uint8_t*)0x7fff001fedec = 0x1b;
    *(uint8_t*)0x7fff001fedeb = 0x6d;
    *(uint8_t*)0x7fff001fedea = 0xd7;
    *(uint8_t*)0x7fff001fede9 = 0x77;
    *(uint64_t*)0x7fff001fede8 = v15574;

    // 0x1419a8643: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v15920;

    // 0x1419a864e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v15947;

    // 0x1419a86bd: cmp r8, rsi
    *(bytes<0>*)<sym> = v15990;

    // 0x1419a86cc: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v16056;

    // 0x1419a86d3: cmp r8, rcx
    *(bytes<0>*)<sym> = v15990;

    // 0x1419a86e6: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16170;

    // 0x1419a872f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16252;

    // 0x1419a8740: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v16273;

    // 0x1419a8786: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v16357;

    // 0x1419a8795: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v16384;

    // 0x1419a87a0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16401;

    // 0x1419a87e7: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a87ee: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8833: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a883d: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8853: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8863: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a88b8: cmp cx, 0x79
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a88c6: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a88e7: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a899e: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v17115;

    // 0x1419a8a0c: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v17214;

    // 0x1419a8a23: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17233;

    // 0x1419a8a50: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v17298;

    // 0x1419a8a60: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t824;
    *(uint8_t*)0x7fff001fee0e = t825;
    *(uint8_t*)0x7fff001fee0d = t826;
    *(uint8_t*)0x7fff001fee0c = t827;
    *(uint8_t*)0x7fff001fee0b = t828;
    *(uint8_t*)0x7fff001fee0a = t829;
    *(uint8_t*)0x7fff001fee09 = t830;
    *(uint64_t*)0x7fff001fee08 = v17313;

    // 0x1419a8a6a: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t831;
    *(uint8_t*)0x7fff001fed4e = t832;
    *(uint8_t*)0x7fff001fed4d = t833;
    *(uint8_t*)0x7fff001fed4c = t834;
    *(uint8_t*)0x7fff001fed4b = t835;
    *(uint8_t*)0x7fff001fed4a = t836;
    *(uint8_t*)0x7fff001fed49 = t837;
    *(uint64_t*)0x7fff001fed48 = v17338;

    // 0x1419a8a98: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t838;
    *(uint8_t*)0x7fff001fee06 = t839;
    *(uint8_t*)0x7fff001fee05 = t840;
    *(uint8_t*)0x7fff001fee04 = t841;
    *(uint8_t*)0x7fff001fee03 = t842;
    *(uint8_t*)0x7fff001fee02 = t843;
    *(uint8_t*)0x7fff001fee01 = t844;
    *(uint64_t*)0x7fff001fee00 = v17420;

    // 0x1419a8a9e: cmp r10, rbx
    *(bytes<0>*)<sym> = t845;

    // 0x1419a8aa4: cmp rdx, rbx
    *(bytes<0>*)<sym> = t846;

    // 0x1419a8aa7: adc ecx, r15d
    *(bytes<0>*)<sym> = t847;

    // 0x1419a8ac1: cmp qword ptr [rbp - 0x110], r8
    *(bytes<0>*)<sym> = v17214;

    // 0x1419a8ad0: cmp rax, r14
    *(bytes<0>*)<sym> = v17365;

    // 0x1419a8ad7: cmp rax, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v17365;

    // 0x1419a8af2: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17553;

    // 0x1419a8b16: cmp r10, r8
    *(bytes<0>*)<sym> = v17397;

    // 0x1419a8b64: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v17752;

    // 0x1419a8beb: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v17898;

    // 0x1419a8c08: cmp qword ptr [rbp - 0xe8], rax
    *(bytes<0>*)<sym> = t848;

    // 0x1419a8c23: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t849;
    *(uint8_t*)0x7fff001fedb6 = t850;
    *(uint8_t*)0x7fff001fedb5 = t851;
    *(uint8_t*)0x7fff001fedb4 = t852;
    *(uint8_t*)0x7fff001fedb3 = t853;
    *(uint8_t*)0x7fff001fedb2 = t854;
    *(uint8_t*)0x7fff001fedb1 = t855;
    *(uint64_t*)0x7fff001fedb0 = v17969;

    // 0x1419a8c27: cmp rax, 0x44
    *(bytes<0>*)<sym> = t856;

    // 0x1419a8c2b: adc esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t857;

    // 0x1419a8c47: cmp r14, rbx
    *(bytes<0>*)<sym> = v17835;

    // 0x1419a8c59: movups xmmword ptr [r12 + r14], xmm1
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1419a8c80: cmp r10, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8c87: cmp r10, r9
    *(bytes<0>*)<sym> = v17913;

    // 0x1419a8cb7: cmp r8, rbx
    *(bytes<0>*)<sym> = v18083;

    // 0x1419a8d02: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xde;
    *(uint8_t*)0x7fff001fedc6 = 0xfa;
    *(uint8_t*)0x7fff001fedc5 = 0x80;
    *(uint8_t*)0x7fff001fedc4 = 0x62;
    *(uint8_t*)0x7fff001fedc3 = 0xe7;
    *(uint8_t*)0x7fff001fedc2 = 0x19;
    *(uint8_t*)0x7fff001fedc1 = 0xbb;
    *(uint64_t*)0x7fff001fedc0 = v18312;

    // 0x1419a8d49: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18393;

    // 0x1419a8d89: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v18480;

    // 0x1419a8da2: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t858;
    *(uint8_t*)0x7fff001fee16 = t859;
    *(uint8_t*)0x7fff001fee15 = t860;
    *(uint8_t*)0x7fff001fee14 = t861;
    *(uint8_t*)0x7fff001fee13 = t862;
    *(uint8_t*)0x7fff001fee12 = t863;
    *(uint8_t*)0x7fff001fee11 = t864;
    *(uint64_t*)0x7fff001fee10 = v18525;

    // 0x1419a8dac: cmp rsi, r12
    *(bytes<0>*)<sym> = t865;

    // 0x1419a8db3: cmp r13, r12
    *(bytes<0>*)<sym> = t866;

    // 0x1419a8db6: adc r10d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t867;

    // 0x1419a8ddd: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8de4: cmp rdx, rax
    *(bytes<0>*)<sym> = v18473;

    // 0x1419a8e29: cmp r12, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v18727;

    // 0x1419a8e38: mov dword ptr [r9 + rdx], eax
    *(uint8_t*)0x7fff001ff053 = 0x87;
    *(uint8_t*)0x7fff001ff052 = 0x97;
    *(uint8_t*)0x7fff001ff051 = 0xaf;
    *(uint8_t*)0x7fff001ff050 = 0x2f;
    *(uint32_t*)0x7fff001ff050 = 0x8797af2f;

    // 0x1419a8e3c: cmp rsi, r12
    *(bytes<0>*)<sym> = v18543;

    // 0x1419a8e54: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18768;

    // 0x1419a8e63: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18783;

    // 0x1419a8e7e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18800;

    // 0x1419a8e88: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18813;

    // 0x1419a8eda: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v18899;

    // 0x1419a8f02: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v18908;

    // 0x1419a8f19: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8f22: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8f54: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v19121;

    // 0x1419a8f66: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1419a8f6c: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8f79: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8f8f: cmp dx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8f9e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8fd9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v19360;

    // 0x1419a8fe8: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a8ffa: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a900a: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a901c: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a904a: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1419a912a: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x6e;
    *(uint8_t*)0x7fff001fedb6 = 0xfc;
    *(uint8_t*)0x7fff001fedb5 = 0x17;
    *(uint8_t*)0x7fff001fedb4 = 0xf5;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x7d;
    *(uint8_t*)0x7fff001fedb1 = 0xe8;
    *(uint64_t*)0x7fff001fedb0 = v19818;

    // 0x1419a9140: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v19853;

    // 0x1419a9186: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v19933;

    // 0x1419a919a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19955;

    // 0x1419a9209: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20087;

    // 0x1419a922d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a9233: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20143;

    // 0x1419a9270: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a92b6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419a92bd: mov dword ptr [rbp - 0x140], r13d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x1;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x1419a9330: cmp r14, rcx
    *(bytes<0>*)<sym> = t868;

    // 0x1419a9337: mov byte ptr [rbp - 0xc], r11b
    *(uint8_t*)0x7fff001fee24 = t869;
    *(uint8_t*)0x7fff001fee24 = t869;

    // 0x1419a9374: cmp r10, rcx
    *(bytes<0>*)<sym> = t870;

    // 0x1419a937b: mov byte ptr [rbp - 0xd], r14b
    *(uint8_t*)0x7fff001fee23 = t871;
    *(uint8_t*)0x7fff001fee23 = t871;

    // 0x1419a93ab: mov eax, r14d
    *(bytes<0>*)<sym> = t872;

    // 0x1419a93bb: cmp r10, rcx
    *(bytes<0>*)<sym> = t873;

    // 0x1419a93c2: mov byte ptr [rbp - 0xb], r11b
    *(uint8_t*)0x7fff001fee25 = t874;
    *(uint8_t*)0x7fff001fee25 = t874;

    // 0x1419a93f2: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x77;
    *(uint8_t*)0x7fff001fed3e = 0x8e;
    *(uint8_t*)0x7fff001fed3d = 0x4e;
    *(uint8_t*)0x7fff001fed3c = 0x96;
    *(uint8_t*)0x7fff001fed3b = 0x6d;
    *(uint8_t*)0x7fff001fed3a = 0x60;
    *(uint8_t*)0x7fff001fed39 = 0x8a;
    *(uint64_t*)0x7fff001fed38 = v20644;

    // 0x1419a941e: movzx eax, al
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x1419a9421: and eax, r13d
    *(bytes<0>*)<sym> = t877;

    // 0x1419a9424: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t878;
    *(uint8_t*)0x7fff001fee16 = t879;
    *(uint8_t*)0x7fff001fee15 = t880;
    *(uint8_t*)0x7fff001fee14 = t881;
    *(uint8_t*)0x7fff001fee13 = t882;
    *(uint8_t*)0x7fff001fee12 = t883;
    *(uint8_t*)0x7fff001fee11 = t884;
    *(uint64_t*)0x7fff001fee10 = v20723;

    // 0x1419a94ac: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20880;

    // 0x1419a94c3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9b03b568107b0339;

    // 0x1419a94cb: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1419a9511: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xee3b4a8ed37a05f7;

    // 0x1419a9519: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1419a9558: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe38138cd94a15ca5;

    // 0x1419a9563: mov dword ptr [rbp - 0x134], edx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1419a9598: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21157;

    // 0x1419a95e2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x79;
    *(uint8_t*)0x7fff001fed4e = 0x46;
    *(uint8_t*)0x7fff001fed4d = 0x3f;
    *(uint8_t*)0x7fff001fed4c = 0xfd;
    *(uint8_t*)0x7fff001fed4b = 0x65;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0x16;
    *(uint64_t*)0x7fff001fed48 = v21237;

    // 0x1419a9654: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v21381;

    // 0x1419a966f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc1f857e5f016fde1;

    // 0x1419a96af: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bf34aa39c4b2381;

    // 0x1419a96b6: mov byte ptr [rbp - 0xa], r12b
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1419a96f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x24488fd22b0fd661;

    // 0x1419a96f9: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x1419a9752: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v21693;

    // 0x1419a975d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t885;
    *(uint8_t*)0x7fff001fedae = t886;
    *(uint8_t*)0x7fff001fedad = t887;
    *(uint8_t*)0x7fff001fedac = t888;
    *(uint8_t*)0x7fff001fedab = t889;
    *(uint8_t*)0x7fff001fedaa = t890;
    *(uint8_t*)0x7fff001feda9 = t891;
    *(uint64_t*)0x7fff001feda8 = v21715;

    // 0x1419a97de: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t892;
    *(uint8_t*)0x7fff001feca6 = t893;
    *(uint8_t*)0x7fff001feca5 = t894;
    *(uint8_t*)0x7fff001feca4 = t895;
    *(uint8_t*)0x7fff001feca3 = t896;
    *(uint8_t*)0x7fff001feca2 = t897;
    *(uint8_t*)0x7fff001feca1 = t898;
    *(uint64_t*)0x7fff001feca0 = v21822;

    // 0x1419a97f5: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t899;
    *(uint8_t*)0x7fff001fecbe = t900;
    *(uint8_t*)0x7fff001fecbd = t901;
    *(uint8_t*)0x7fff001fecbc = t902;
    *(uint8_t*)0x7fff001fecbb = t903;
    *(uint8_t*)0x7fff001fecba = t904;
    *(uint8_t*)0x7fff001fecb9 = t905;
    *(uint64_t*)0x7fff001fecb8 = v21845;

    // 0x1419a9815: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t906;
    *(uint8_t*)0x7fff001fec9e = t907;
    *(uint8_t*)0x7fff001fec9d = t908;
    *(uint8_t*)0x7fff001fec9c = t909;
    *(uint8_t*)0x7fff001fec9b = t910;
    *(uint8_t*)0x7fff001fec9a = t911;
    *(uint8_t*)0x7fff001fec99 = t912;
    *(uint64_t*)0x7fff001fec98 = v21889;

    // 0x1419a985e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t913;
    *(uint8_t*)0x7fff001fed56 = t914;
    *(uint8_t*)0x7fff001fed55 = t915;
    *(uint8_t*)0x7fff001fed54 = t916;
    *(uint8_t*)0x7fff001fed53 = t917;
    *(uint8_t*)0x7fff001fed52 = t918;
    *(uint8_t*)0x7fff001fed51 = t919;
    *(uint64_t*)0x7fff001fed50 = v21971;

    // 0x1419a9876: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t920;
    *(uint8_t*)0x7fff001fed5e = t921;
    *(uint8_t*)0x7fff001fed5d = t922;
    *(uint8_t*)0x7fff001fed5c = t923;
    *(uint8_t*)0x7fff001fed5b = t924;
    *(uint8_t*)0x7fff001fed5a = t925;
    *(uint8_t*)0x7fff001fed59 = t926;
    *(uint64_t*)0x7fff001fed58 = v21999;

    // 0x1419a9893: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t927;
    *(uint8_t*)0x7fff001fecc6 = t928;
    *(uint8_t*)0x7fff001fecc5 = t929;
    *(uint8_t*)0x7fff001fecc4 = t930;
    *(uint8_t*)0x7fff001fecc3 = t931;
    *(uint8_t*)0x7fff001fecc2 = t932;
    *(uint8_t*)0x7fff001fecc1 = t933;
    *(uint64_t*)0x7fff001fecc0 = v22036;

    // 0x1419a989d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t934;
    *(uint8_t*)0x7fff001fecb6 = t935;
    *(uint8_t*)0x7fff001fecb5 = t936;
    *(uint8_t*)0x7fff001fecb4 = t937;
    *(uint8_t*)0x7fff001fecb3 = t938;
    *(uint8_t*)0x7fff001fecb2 = t939;
    *(uint8_t*)0x7fff001fecb1 = t940;
    *(uint64_t*)0x7fff001fecb0 = v22054;

    // 0x1419a98b6: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t941;
    *(uint8_t*)0x7fff001fecae = t942;
    *(uint8_t*)0x7fff001fecad = t943;
    *(uint8_t*)0x7fff001fecac = t944;
    *(uint8_t*)0x7fff001fecab = t945;
    *(uint8_t*)0x7fff001fecaa = t946;
    *(uint8_t*)0x7fff001feca9 = t947;
    *(uint64_t*)0x7fff001feca8 = v22091;

    // 0x1419a98c7: cmp r8, rcx
    *(bytes<0>*)<sym> = t948;

    // 0x1419a98ce: cmp rax, rcx
    *(bytes<0>*)<sym> = t949;

    // 0x1419a98d1: adc r15d, edx
    *(bytes<0>*)<sym> = t950;

    // 0x1419a98d4: mov edx, r9d
    *(bytes<0>*)<sym> = t951;

    // 0x1419a98d7: shl edx, 0x15
    *(bytes<0>*)<sym> = t952;

    // 0x1419a98da: sub edx, r9d
    *(bytes<0>*)<sym> = t953;

    // 0x1419a98f3: cmp rcx, r14
    *(bytes<0>*)<sym> = t954;

    // 0x1419a98f6: adc edi, 0
    *(bytes<0>*)<sym> = t955;

    // 0x1419a990b: mov dword ptr [r8 + rax], r9d
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint32_t*)0x7fff001ff03c = 0x0;

    // 0x1419a990f: cmp rcx, qword ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t956;

    // 0x1419a9916: sbb edi, 0
    *(bytes<0>*)<sym> = t957;

    // 0x1419a991e: and eax, edi
    *(bytes<0>*)<sym> = t958;

    // 0x1419a9926: and r8d, edi
    *(bytes<0>*)<sym> = t959;

    // 0x1419a9930: add ecx, edx
    *(bytes<0>*)<sym> = t960;

    // 0x1419a9932: sub ecx, edi
    *(bytes<0>*)<sym> = t961;

    // 0x1419a9934: add r11d, edx
    *(bytes<0>*)<sym> = t962;

    // 0x1419a9937: add r12d, r11d
    *(bytes<0>*)<sym> = t963;

    // 0x1419a993a: imul eax, eax, 0x1ffffb
    *(bytes<0>*)<sym> = t964;

    // 0x1419a994d: shl ecx, 0x15
    *(bytes<0>*)<sym> = t965;

    // 0x1419a9957: cmp rdx, qword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t966;

    // 0x1419a995e: adc r10d, r12d
    *(bytes<0>*)<sym> = t967;

    // 0x1419a9961: cmp rsi, rdx
    *(bytes<0>*)<sym> = t968;

    // 0x1419a9964: adc r10d, eax
    *(bytes<0>*)<sym> = t969;

    // 0x1419a9967: lea eax, [r8 + r8*4]
    *(bytes<0>*)<sym> = t970;

    // 0x1419a996b: sub r10d, eax
    *(bytes<0>*)<sym> = t971;

    // 0x1419a996e: add r10d, ecx
    *(bytes<0>*)<sym> = t972;

    // 0x1419a9971: add r10d, r15d
    *(bytes<0>*)<sym> = t973;

    // 0x1419a99dc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22488;

    // 0x1419a9a14: cmp rdi, rax
    *(bytes<0>*)<sym> = v22538;

    // 0x1419a9a25: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t974;
    *(uint8_t*)0x7fff001fee46 = t975;
    *(uint8_t*)0x7fff001fee45 = t976;
    *(uint8_t*)0x7fff001fee44 = t977;
    *(uint8_t*)0x7fff001fee43 = t978;
    *(uint8_t*)0x7fff001fee42 = t979;
    *(uint8_t*)0x7fff001fee41 = t980;
    *(uint64_t*)0x7fff001fee40 = v22584;

    // 0x1419a9a2b: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t981;
    *(uint8_t*)0x7fff001fee4e = t982;
    *(uint8_t*)0x7fff001fee4d = t983;
    *(uint8_t*)0x7fff001fee4c = t984;
    *(uint8_t*)0x7fff001fee4b = t985;
    *(uint8_t*)0x7fff001fee4a = t986;
    *(uint8_t*)0x7fff001fee49 = t987;
    *(uint64_t*)0x7fff001fee48 = v22520;

    // 0x1419a9a2f: cmp rax, rdx
    *(bytes<0>*)<sym> = v22528;

    // 0x1419a9a7e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22506;

    // 0x1419a9b49: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe38;

    // 0x1419a9bb0: cmp r15, r8
    *(bytes<0>*)<sym> = v23047;

    // 0x1419a9bbe: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v22720;

    // 0x1419a9bc3: cmp r8, rbx
    *(bytes<0>*)<sym> = v23039;

    // 0x1419a9bc9: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t988;
    *(uint8_t*)0x7fff001feeee = t989;
    *(uint8_t*)0x7fff001feeed = t990;
    *(uint8_t*)0x7fff001feeec = t991;
    *(uint8_t*)0x7fff001feeeb = t992;
    *(uint8_t*)0x7fff001feeea = t993;
    *(uint8_t*)0x7fff001feee9 = t994;
    *(uint64_t*)0x7fff001feee8 = v23018;

    // 0x1419a9c12: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v23173;

    // 0x1419a9c45: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1419a9cf2: mov qword ptr [r8 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t995;
    *(uint8_t*)0x7fff001fef36 = t996;
    *(uint8_t*)0x7fff001fef35 = t997;
    *(uint8_t*)0x7fff001fef34 = t998;
    *(uint8_t*)0x7fff001fef33 = t999;
    *(uint8_t*)0x7fff001fef32 = t1000;
    *(uint8_t*)0x7fff001fef31 = t1001;
    *(uint64_t*)0x7fff001fef30 = v23404;

    // 0x1419a9d15: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1002;
    *(uint8_t*)0x7fff001fef46 = t1003;
    *(uint8_t*)0x7fff001fef45 = t1004;
    *(uint8_t*)0x7fff001fef44 = t1005;
    *(uint8_t*)0x7fff001fef43 = t1006;
    *(uint8_t*)0x7fff001fef42 = t1007;
    *(uint8_t*)0x7fff001fef41 = t1008;
    *(uint64_t*)0x7fff001fef40 = v23441;

    // 0x1419a9d3e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23478;

    // 0x1419a9ded: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v23696;
```
