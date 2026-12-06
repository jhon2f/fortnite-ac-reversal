# Devirtualized pseudocode — chain driver_14039f470

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f470` |
| seed | `0xd5f867dcd33ef745` |
| insns_emulated | `4765` |
| expected_insns | `2336` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x127e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2147 |
| raw mem_writes | 6570 |
| stmts after lifting | 4063 |
| constant-only writes before fold | 2344 |
| constant-only writes after fold  | 2344 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1496 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1280
```

## CSE common sub-expressions

```
    t1 = (v2807 * v2805)
    t2 = (v2958 * v2805)
    t3 = (0xffffffffffffff68 + (v2782 + v2960))
    t4 = (v2977 - v2839)
    t5 = (v2993 + v2985)
    t6 = (v3005 + v2809)
    t7 = zext<?>(v3935)
    t8 = zext<?>(v3938)
    t9 = zext<?>(v3957)
   t10 = zext<?>(v3960)
   t11 = zext<?>(v3969)
   t12 = (v3977 >> 0x19)
   t13 = concat(0x0, (((~(v4017) & ~(v4021)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v4027)
   t15 = zext<?>(v4051)
   t16 = zext<?>(v4091)
   t17 = (v4092 << 0x19)
   t18 = (v4113 | v3970)
   t19 = zext<?>(v4127)
   t20 = (v4135 >> 0x32)
   t21 = concat(0x0, (((~(v4155) & ~(v4159)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v4175 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4179)
   t24 = zext<?>(v4187)
   t25 = zext<?>(v4320)
   t26 = concat(extract<63:16>(v4337), ((extract<15:0>(v4137) + extract<15:0>(v4187)) + zext<?>(v4331)))
   t27 = zext<?>(v4357)
   t28 = (v4358 << 0x32)
   t29 = (v4120 & v4367)
   t30 = (v4369 - v4376)
   t31 = (v4378 + v4360)
   t32 = (v4436 * v3114)
   t33 = zext<?>(v4442)
   t34 = zext<?>(v4447)
   t35 = zext<?>(v4462)
   t36 = zext<?>(v4465)
   t37 = (v4473 >> 0x19)
   t38 = zext<?>(v4495)
   t39 = zext<?>(v4509)
   t40 = concat(0x0, ((v4533 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4541)
   t42 = (v4544 << 0x19)
   t43 = (v4466 | v4546)
   t44 = (v4560 >> 0x32)
   t45 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4598)
   t47 = zext<?>(v4606)
   t48 = (v4607 << 0x32)
   t49 = (v4553 & v4367)
   t50 = (v4622 - v4376)
   t51 = (v4629 + v4615)
   t52 = (v4677 << 0x19)
   t53 = (v4686 + v4679)
   t54 = zext<?>(v4692)
   t55 = (v4693 << 0x32)
   t56 = (v4688 & v4367)
   t57 = (v4719 | v4712)
   t58 = (v5187 - v4726)
   t59 = (v5227 - v4726)
   t60 = (v5229 - v5208)
   t61 = (v5208 + v4726)
   t62 = (v5263 * v5261)
   t63 = (v5265 + v4665)
   t64 = (v5265 + v5225)
   t65 = (v5275 - v5271)
   t66 = (v5271 + v4438)
   t67 = zext<?>(v5309)
   t68 = zext<?>(v5318)
   t69 = zext<?>(v5329)
   t70 = concat(0x0, ((v5346 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5354)
   t72 = (v5357 << 0x19)
   t73 = (v5330 | v5359)
   t74 = concat(0x0, ((v5385 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5389)
   t76 = zext<?>(v5397)
   t77 = (v5398 << 0x32)
   t78 = (v5366 & v5413)
   t79 = (v5415 | v5406)
   t80 = (v6112 - v5422)
   t81 = (v6128 - v5422)
   t82 = (v6130 - v6122)
   t83 = zext<?>(v6154)
   t84 = zext<?>(v6165)
   t85 = zext<?>(v6183)
   t86 = (v6184 << 0x19)
   t87 = (v6166 | v6194)
   t88 = zext<?>(v6208)
   t89 = zext<?>(v6228)
   t90 = concat(extract<63:16>(v6229), (extract<15:0>(v6226) + zext<?>(v6220)))
   t91 = zext<?>(v6240)
   t92 = (v6241 << 0x32)
   t93 = (v6201 & v5724)
   t94 = (v6250 | v6243)
   t95 = (v6264 - v6257)
   t96 = (v6278 - v6257)
   t97 = (v6280 - v6274)
   t98 = zext<?>(v6304)
   t99 = zext<?>(v6313)
  t100 = zext<?>(v6322)
  t101 = zext<?>(v6342)
  t102 = (v6343 << 0x19)
  t103 = (v6338 | v6353)
  t104 = zext<?>(v6367)
  t105 = (v6122 + v5422)
  t106 = (v6274 + v6257)
  t107 = concat(extract<63:16>(v4321), ((extract<15:0>(v4137) + extract<15:0>(v4187)) + zext<?>(v6377)))
  t108 = zext<?>(v6400)
  t109 = (v6401 << 0x32)
  t110 = (v6360 & v5724)
  t111 = (v6410 | v6403)
  t112 = (v7116 - v7118)
  t113 = (v7147 - v7118)
  t114 = (v7149 - v7128)
  t115 = zext<?>(v7173)
  t116 = zext<?>(v7178)
  t117 = concat(0x0, ((v7195 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v7205)
  t119 = (v7214 << 0x19)
  t120 = (v7179 | v7216)
  t121 = concat(0x0, ((v7242 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v7246)
  t123 = zext<?>(v7254)
  t124 = (v7255 << 0x32)
  t125 = (v7223 & v6417)
  t126 = (v7270 | v7263)
  t127 = (v7486 - v7277)
  t128 = (v7500 - v7277)
  t129 = (v7502 - v7496)
  t130 = (v7128 + v7655)
  t131 = (v7496 + v7277)
  t132 = zext<?>(v7691)
  t133 = zext<?>(v7694)
  t134 = zext<?>(v7722)
  t135 = concat(0x0, ((v7739 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7749)
  t137 = (v7758 << 0x19)
  t138 = (v7723 | v7760)
  t139 = concat(0x0, ((v7786 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7790)
  t141 = zext<?>(v7798)
  t142 = (v7799 << 0x32)
  t143 = (v7767 & v7814)
  t144 = (v7816 | v7807)
  t145 = (v7830 - v7823)
  t146 = (v8553 + v7823)
  t147 = (v8561 + v8571)
  t148 = (v8612 - v8640)
  t149 = (v8630 + v8640)
  t150 = (v8652 + v8662)
  t151 = zext<?>(v8711)
  t152 = zext<?>(v8722)
  t153 = zext<?>(v8740)
  t154 = (v8741 << 0x19)
  t155 = (v8723 | v8751)
  t156 = zext<?>(v8765)
  t157 = concat(extract<63:16>(v8785), (extract<15:0>(v8785) + zext<?>(v8775)))
  t158 = zext<?>(v8796)
  t159 = (v8797 << 0x32)
  t160 = (v8758 & v8806)
  t161 = (v8808 | v8799)
  t162 = (v8824 - v8815)
  t163 = (v8836 + v8815)
  t164 = (v8844 - v8705)
  t165 = (v8856 + v8852)
  t166 = (v8880 - v8904)
  t167 = (v8896 + v8904)
  t168 = (v8916 + v8924)
  t169 = (v9839 - v9841)
  t170 = (v9851 + v9841)
  t171 = (v10197 >> 0x22)
  t172 = (v10191 & v10222)
  t173 = (v10279 >> 0x23)
  t174 = (v10298 & v10356)
  t175 = (v10331 >> 0x24)
  t176 = zext<?>(v10387)
  t177 = (v10300 & v10356)
  t178 = (v10411 << 0x24)
  t179 = (v10419 | v10396)
  t180 = (v10426 - v10452)
  t181 = (v10468 + v10460)
  t182 = (v10480 + v10488)
  t183 = (v11994 ^ v11990)
  t184 = (v11996 * v11990)
  t185 = (v12007 >> 0x3c)
  t186 = (v12016 >> 0x20)
  t187 = (v12018 >> (zext<64>(extract<7:0>(v12009)) & 0x3f))
  t188 = (v12034 ^ v12032)
  t189 = (v12036 * v12032)
  t190 = (v12047 >> 0x3c)
  t191 = (v12056 >> 0x20)
  t192 = (v12058 >> (zext<64>(extract<7:0>(v12049)) & 0x3f))
  t193 = (v12025 ^ v12003)
  t194 = (v12072 * v11990)
  t195 = (v12065 ^ v12043)
  t196 = (v12083 * v12032)
  t197 = (v12079 ^ v12090)
  t198 = (v12101 ^ v12094)
  t199 = (v12112 ^ v12110)
  t200 = (v12114 * v12110)
  t201 = (v12125 >> 0x3c)
  t202 = (v12134 >> 0x20)
  t203 = (v12136 >> (zext<64>(extract<7:0>(v12127)) & 0x3f))
  t204 = (v12143 ^ v12121)
  t205 = (v12150 * v12110)
  t206 = (v12157 ^ v12090)
  t207 = (v12168 ^ v12161)
  t208 = (v12170 | v12103)
  t209 = concat(extract<63:8>(v12121), ((v12208 == 1) ? 0x1 : 0x0))
  t210 = (v12220 ^ v12218)
  t211 = (v12224 * v12218)
  t212 = (v12235 >> 0x3c)
  t213 = (v12244 >> 0x20)
  t214 = (v12246 >> (zext<64>(extract<7:0>(v12237)) & 0x3f))
  t215 = concat(extract<63:8>(v12121), (((v12208 == 1) ? 0x1 : 0x0) & 0x1))
  t216 = (v12253 ^ v12231)
  t217 = (v12284 * v12218)
  t218 = (v12291 ^ v12090)
  t219 = concat(0x0, ((v12310 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v12317)
  t221 = zext<?>(v12320)
  t222 = (v12330 ^ v12328)
  t223 = (v12332 * v12328)
  t224 = (v12343 >> 0x3c)
  t225 = (v12352 >> 0x20)
  t226 = (v12354 >> (zext<64>(extract<7:0>(v12345)) & 0x3f))
  t227 = (v12361 ^ v12339)
  t228 = (v12368 * v12328)
  t229 = (v12375 ^ v12090)
  t230 = (v12397 - v12399)
  t231 = (v12401 - v11368)
  t232 = (v12425 - v12199)
  t233 = (v12441 + v12433)
  t234 = (v12443 * v12321)
  t235 = (v12497 + v12538)
  t236 = (v12214 - v12633)
  t237 = (v12655 - v12633)
  t238 = (v12321 | v12181)
  t239 = (v12673 * v12681)
  t240 = (v12699 + v12665)
  t241 = (v13134 - v13076)
  t242 = (v13155 - v13144)
  t243 = (v13144 + v13076)
  t244 = (v13361 * v3114)
  t245 = (v13368 * v13395)
  t246 = (v13402 + v4438)
  t247 = (v13420 * v2805)
  t248 = (v13422 - v13426)
  t249 = (v13426 + v13444)
  t250 = (v13456 * v13458)
  t251 = (v13460 - v13448)
  t252 = (v13458 - v13448)
  t253 = -(v13520)
  t254 = (v13528 * v13205)
  t255 = (v13536 + v13512)
  t256 = (v13887 * v13889)
  t257 = (v13891 - v13911)
  t258 = (v13907 + v13929)
  t259 = (v13895 - v13933)
  t260 = (v13970 - v13911)
  t261 = (v13911 + v13929)
  t262 = (v13977 - v13929)
  t263 = (v14041 * v14049)
  t264 = (v14051 + v14033)
  t265 = (v14203 * v14049)
  t266 = (v14245 - v14238)
  t267 = (v14247 + v14255)
  t268 = (v14269 - v14265)
  t269 = (v14271 - v14238)
  t270 = (v14279 + v14255)
  t271 = (v14257 - v14265)
  t272 = (v14265 + v14238)
  t273 = (v14447 | v12321)
  t274 = (v14454 | v14461)
  t275 = (v14295 - v14477)
  t276 = (v14303 + v14477)
  t277 = (v14497 + v14489)
  t278 = (v14481 * v14507)
  t279 = (v14499 + v14509)
  t280 = (v14532 * v14534)
  t281 = (v14534 - v14540)
  t282 = (v14536 - v14540)
  t283 = (v14556 - v14552)
  t284 = (v14552 + v14540)
  t285 = (v14542 - v14552)
  t286 = (v14576 + v14572)
  t287 = (v14578 - v14572)
  t288 = (v14594 * v14507)
  t289 = (v14602 + v14586)
  t290 = (v14646 * v14629)
  t291 = (v14676 & v14680)
  t292 = (v14700 | v14689)
  t293 = (v14725 - v14721)
  t294 = (v14711 - v14721)
  t295 = (v14769 * v14507)
  t296 = (v14777 + v14761)
  t297 = (v14842 - v14816)
  t298 = (v14860 + v14852)
  t299 = (v14862 * v14904)
  t300 = (v14896 + v14906)
  t301 = (v14945 * v14904)
  t302 = (v14997 + v14953)
  t303 = (v15013 + v15005)
  t304 = (v15015 + v12542)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v2805)
  t390 = extract<55:48>(v2805)
  t391 = extract<47:40>(v2805)
  t392 = extract<39:32>(v2805)
  t393 = extract<31:24>(v2805)
  t394 = extract<23:16>(v2805)
  t395 = extract<15:8>(v2805)
  t396 = extract<63:56>(v3075)
  t397 = extract<55:48>(v3075)
  t398 = extract<47:40>(v3075)
  t399 = extract<39:32>(v3075)
  t400 = extract<31:24>(v3075)
  t401 = extract<23:16>(v3075)
  t402 = extract<15:8>(v3075)
  t403 = extract<63:56>(v3088)
  t404 = extract<55:48>(v3088)
  t405 = extract<47:40>(v3088)
  t406 = extract<39:32>(v3088)
  t407 = extract<31:24>(v3088)
  t408 = extract<23:16>(v3088)
  t409 = extract<15:8>(v3088)
  t410 = extract<63:56>(v3114)
  t411 = extract<55:48>(v3114)
  t412 = extract<47:40>(v3114)
  t413 = extract<39:32>(v3114)
  t414 = extract<31:24>(v3114)
  t415 = extract<23:16>(v3114)
  t416 = extract<15:8>(v3114)
  t417 = extract<63:56>(v3127)
  t418 = extract<55:48>(v3127)
  t419 = extract<47:40>(v3127)
  t420 = extract<39:32>(v3127)
  t421 = extract<31:24>(v3127)
  t422 = extract<23:16>(v3127)
  t423 = extract<15:8>(v3127)
  t424 = extract<63:56>(v3166)
  t425 = extract<55:48>(v3166)
  t426 = extract<47:40>(v3166)
  t427 = extract<39:32>(v3166)
  t428 = extract<31:24>(v3166)
  t429 = extract<23:16>(v3166)
  t430 = extract<15:8>(v3166)
  t431 = extract<63:56>(v3179)
  t432 = extract<55:48>(v3179)
  t433 = extract<47:40>(v3179)
  t434 = extract<39:32>(v3179)
  t435 = extract<31:24>(v3179)
  t436 = extract<23:16>(v3179)
  t437 = extract<15:8>(v3179)
  t438 = extract<63:56>(v3192)
  t439 = extract<55:48>(v3192)
  t440 = extract<47:40>(v3192)
  t441 = extract<39:32>(v3192)
  t442 = extract<31:24>(v3192)
  t443 = extract<23:16>(v3192)
  t444 = extract<15:8>(v3192)
  t445 = extract<63:56>(v3205)
  t446 = extract<55:48>(v3205)
  t447 = extract<47:40>(v3205)
  t448 = extract<39:32>(v3205)
  t449 = extract<31:24>(v3205)
  t450 = extract<23:16>(v3205)
  t451 = extract<15:8>(v3205)
  t452 = extract<63:56>(v3218)
  t453 = extract<55:48>(v3218)
  t454 = extract<47:40>(v3218)
  t455 = extract<39:32>(v3218)
  t456 = extract<31:24>(v3218)
  t457 = extract<23:16>(v3218)
  t458 = extract<15:8>(v3218)
  t459 = extract<31:0>(v2809)
  t460 = (v3935 & 0x1ffffff)
  t461 = extract<63:56>(v3939)
  t462 = extract<55:48>(v3939)
  t463 = extract<47:40>(v3939)
  t464 = extract<39:32>(v3939)
  t465 = extract<31:24>(v3938)
  t466 = extract<23:16>(v3938)
  t467 = extract<15:8>(v3938)
  t468 = (v3957 + 0x20)
  t469 = (v3960 & 0x1ffffff)
  t470 = extract<63:56>(v2809)
  t471 = extract<55:48>(v2809)
  t472 = extract<47:40>(v2809)
  t473 = extract<39:32>(v2809)
  t474 = extract<31:24>(v2809)
  t475 = extract<23:16>(v2809)
  t476 = extract<15:8>(v2809)
  t477 = -(v3938)
  t478 = (extract<31:0>(v4025) + extract<31:0>(v4023))
  t479 = extract<63:56>(v4036)
  t480 = extract<55:48>(v4036)
  t481 = extract<47:40>(v4036)
  t482 = extract<39:32>(v4036)
  t483 = extract<31:24>(v4027)
  t484 = extract<23:16>(v4027)
  t485 = extract<15:8>(v4027)
  t486 = (v4027 & 0x1ffffff)
  t487 = extract<31:24>(v4051)
  t488 = extract<23:16>(v4051)
  t489 = extract<15:8>(v4051)
  t490 = (v3969 - v3938)
  t491 = extract<63:56>(v4028)
  t492 = extract<55:48>(v4028)
  t493 = extract<47:40>(v4028)
  t494 = extract<39:32>(v4028)
  t495 = (v4027 + zext<?>(v4070))
  t496 = (v4091 & 0x1ffffff)
  t497 = -(v4051)
  t498 = (extract<31:0>(v4177) & extract<31:0>(v4023))
  t499 = (v4179 | extract<31:0>(v4161))
  t500 = extract<31:0>(v4137)
  t501 = (v4127 - v4051)
  t502 = extract<31:24>(v4187)
  t503 = extract<23:16>(v4187)
  t504 = extract<15:8>(v4187)
  t505 = extract<7:0>(v4187)
  t506 = ((extract<15:0>(v4137) + extract<15:0>(v4187)) + zext<?>(v4331))
  t507 = zext<?>(v4356)
  t508 = extract<31:0>(v4438)
  t509 = (v4442 & 0x1ffffff)
  t510 = extract<31:24>(v4447)
  t511 = extract<23:16>(v4447)
  t512 = extract<15:8>(v4447)
  t513 = extract<31:0>((0x20 + v4438))
  t514 = (v4462 & 0x1ffffff)
  t515 = extract<63:56>(v4438)
  t516 = extract<55:48>(v4438)
  t517 = extract<47:40>(v4438)
  t518 = extract<39:32>(v4438)
  t519 = extract<31:24>(v4438)
  t520 = extract<23:16>(v4438)
  t521 = extract<15:8>(v4438)
  t522 = extract<31:0>(v4488)
  t523 = extract<63:56>(v4488)
  t524 = extract<55:48>(v4488)
  t525 = extract<47:40>(v4488)
  t526 = extract<39:32>(v4488)
  t527 = extract<31:24>(v4488)
  t528 = extract<23:16>(v4488)
  t529 = extract<15:8>(v4488)
  t530 = (v4495 & 0x1ffffff)
  t531 = extract<31:24>(v4509)
  t532 = extract<23:16>(v4509)
  t533 = extract<15:8>(v4509)
  t534 = (v4465 - 0x20)
  t535 = extract<31:0>((v4539 + v4488))
  t536 = extract<63:56>(v4562)
  t537 = extract<55:48>(v4562)
  t538 = extract<47:40>(v4562)
  t539 = extract<39:32>(v4562)
  t540 = extract<31:24>(v4562)
  t541 = extract<23:16>(v4562)
  t542 = extract<15:8>(v4562)
  t543 = (v4541 & 0x1ffffff)
  t544 = (extract<31:0>(v4596) & extract<31:0>(v4539))
  t545 = (v4598 + extract<31:0>(v4569))
  t546 = (v4320 + v4187)
  t547 = extract<63:56>(v4693)
  t548 = extract<55:48>(v4693)
  t549 = extract<47:40>(v4693)
  t550 = extract<39:32>(v4693)
  t551 = extract<31:24>(v4692)
  t552 = extract<23:16>(v4692)
  t553 = extract<15:8>(v4692)
  t554 = extract<63:56>(v4726)
  t555 = extract<55:48>(v4726)
  t556 = extract<47:40>(v4726)
  t557 = extract<39:32>(v4726)
  t558 = extract<31:24>(v4726)
  t559 = extract<23:16>(v4726)
  t560 = extract<15:8>(v4726)
  t561 = extract<31:0>(v5307)
  t562 = (v5309 + 0x8)
  t563 = (v5318 & 0x1ffffff)
  t564 = (v5329 - 0x8)
  t565 = extract<31:0>((v5352 + v4675))
  t566 = (v5354 & 0x1ffffff)
  t567 = (extract<31:0>(v5387) & extract<31:0>(v5352))
  t568 = (v5389 + v4692)
  t569 = (extract<31:0>(v6152) + 0x8)
  t570 = (v6154 & 0x1ffffff)
  t571 = (v6165 - v4447)
  t572 = (extract<31:0>(v6181) + zext<?>(v6175))
  t573 = (v6183 & 0x1ffffff)
  t574 = (v6208 - v4509)
  t575 = extract<31:0>(v6226)
  t576 = (extract<15:0>(v6226) + zext<?>(v6220))
  t577 = zext<?>(v6239)
  t578 = extract<31:0>(v6302)
  t579 = (v6304 + 0x10)
  t580 = (v6313 & 0x1ffffff)
  t581 = (v6322 - v3938)
  t582 = (v4027 + zext<?>(v6332))
  t583 = (v6342 & 0x1ffffff)
  t584 = (v6367 - v4051)
  t585 = ((extract<15:0>(v4137) + extract<15:0>(v4187)) + zext<?>(v6377))
  t586 = zext<?>(v6399)
  t587 = extract<63:56>(v6419)
  t588 = extract<55:48>(v6419)
  t589 = extract<47:40>(v6419)
  t590 = extract<39:32>(v6419)
  t591 = extract<31:24>(v6419)
  t592 = extract<23:16>(v6419)
  t593 = extract<15:8>(v6419)
  t594 = extract<31:0>((0x10 + v7171))
  t595 = (v7173 & 0x1ffffff)
  t596 = (v7178 - 0x10)
  t597 = (extract<31:0>(v7203) + extract<31:0>(v7201))
  t598 = (v7205 & 0x1ffffff)
  t599 = (extract<31:0>(v7244) & extract<31:0>(v7201))
  t600 = (v7246 + extract<31:0>(v4562))
  t601 = extract<31:0>(v7687)
  t602 = (v7691 + 0x18)
  t603 = (v7694 & 0x1ffffff)
  t604 = (v7722 - 0x18)
  t605 = (v4027 + extract<31:0>(v7745))
  t606 = (v7749 & 0x1ffffff)
  t607 = (extract<31:0>(v7788) & extract<31:0>(v7745))
  t608 = (v7790 + v4692)
  t609 = extract<63:56>(v7832)
  t610 = extract<55:48>(v7832)
  t611 = extract<47:40>(v7832)
  t612 = extract<39:32>(v7832)
  t613 = extract<31:24>(v7832)
  t614 = extract<23:16>(v7832)
  t615 = extract<15:8>(v7832)
  t616 = (extract<31:0>(v8709) + 0x18)
  t617 = (v8711 & 0x1ffffff)
  t618 = (v8722 - v4447)
  t619 = (extract<31:0>(v8738) + zext<?>(v8732))
  t620 = (v8740 & 0x1ffffff)
  t621 = (v8765 - v4509)
  t622 = (extract<15:0>(v8785) + zext<?>(v8775))
  t623 = zext<?>(v8795)
  t624 = extract<63:56>(v9855)
  t625 = extract<55:48>(v9855)
  t626 = extract<47:40>(v9855)
  t627 = extract<39:32>(v9855)
  t628 = extract<31:24>(v9855)
  t629 = extract<23:16>(v9855)
  t630 = extract<15:8>(v9855)
  t631 = (extract<31:0>(v10372) + zext<?>(v10381))
  t632 = extract<63:56>(v10426)
  t633 = extract<55:48>(v10426)
  t634 = extract<47:40>(v10426)
  t635 = extract<39:32>(v10426)
  t636 = extract<31:24>(v10426)
  t637 = extract<23:16>(v10426)
  t638 = extract<15:8>(v10426)
  t639 = extract<63:56>(v10492)
  t640 = extract<55:48>(v10492)
  t641 = extract<47:40>(v10492)
  t642 = extract<39:32>(v10492)
  t643 = extract<31:24>(v10492)
  t644 = extract<23:16>(v10492)
  t645 = extract<15:8>(v10492)
  t646 = extract<63:56>(v12264)
  t647 = extract<55:48>(v12264)
  t648 = extract<47:40>(v12264)
  t649 = extract<39:32>(v12264)
  t650 = extract<31:24>(v12264)
  t651 = extract<23:16>(v12264)
  t652 = extract<15:8>(v12264)
  t653 = (v12295 - v12302)
  t654 = (((v12208 == 1) ? 0x1 : 0x0) & 0x1)
  t655 = zext<?>(v12316)
  t656 = (extract<31:0>(v12314) & v12317)
  t657 = extract<63:56>(v12379)
  t658 = extract<55:48>(v12379)
  t659 = extract<47:40>(v12379)
  t660 = extract<39:32>(v12379)
  t661 = extract<31:24>(v12379)
  t662 = extract<23:16>(v12379)
  t663 = extract<15:8>(v12379)
  t664 = extract<63:56>(v12321)
  t665 = extract<55:48>(v12321)
  t666 = extract<47:40>(v12321)
  t667 = extract<39:32>(v12321)
  t668 = extract<31:24>(v12320)
  t669 = extract<23:16>(v12320)
  t670 = extract<15:8>(v12320)
  t671 = extract<63:56>(v12542)
  t672 = extract<55:48>(v12542)
  t673 = extract<47:40>(v12542)
  t674 = extract<39:32>(v12542)
  t675 = extract<31:24>(v12542)
  t676 = extract<23:16>(v12542)
  t677 = extract<15:8>(v12542)
  t678 = extract<63:56>(v12681)
  t679 = extract<55:48>(v12681)
  t680 = extract<47:40>(v12681)
  t681 = extract<39:32>(v12681)
  t682 = extract<31:24>(v12681)
  t683 = extract<23:16>(v12681)
  t684 = extract<15:8>(v12681)
  t685 = extract<63:56>(v12703)
  t686 = extract<55:48>(v12703)
  t687 = extract<47:40>(v12703)
  t688 = extract<39:32>(v12703)
  t689 = extract<31:24>(v12703)
  t690 = extract<23:16>(v12703)
  t691 = extract<15:8>(v12703)
  t692 = extract<63:56>(v13788)
  t693 = extract<55:48>(v13788)
  t694 = extract<47:40>(v13788)
  t695 = extract<39:32>(v13788)
  t696 = extract<31:24>(v13788)
  t697 = extract<23:16>(v13788)
  t698 = extract<15:8>(v13788)
  t699 = extract<63:56>(v13801)
  t700 = extract<55:48>(v13801)
  t701 = extract<47:40>(v13801)
  t702 = extract<39:32>(v13801)
  t703 = extract<31:24>(v13801)
  t704 = extract<23:16>(v13801)
  t705 = extract<15:8>(v13801)
  t706 = extract<63:56>(v13219)
  t707 = extract<55:48>(v13219)
  t708 = extract<47:40>(v13219)
  t709 = extract<39:32>(v13219)
  t710 = extract<31:24>(v13219)
  t711 = extract<23:16>(v13219)
  t712 = extract<15:8>(v13219)
  t713 = extract<63:56>(v13406)
  t714 = extract<55:48>(v13406)
  t715 = extract<47:40>(v13406)
  t716 = extract<39:32>(v13406)
  t717 = extract<31:24>(v13406)
  t718 = extract<23:16>(v13406)
  t719 = extract<15:8>(v13406)
  t720 = extract<63:56>(v13540)
  t721 = extract<55:48>(v13540)
  t722 = extract<47:40>(v13540)
  t723 = extract<39:32>(v13540)
  t724 = extract<31:24>(v13540)
  t725 = extract<23:16>(v13540)
  t726 = extract<15:8>(v13540)
  t727 = extract<63:56>(v14055)
  t728 = extract<55:48>(v14055)
  t729 = extract<47:40>(v14055)
  t730 = extract<39:32>(v14055)
  t731 = extract<31:24>(v14055)
  t732 = extract<23:16>(v14055)
  t733 = extract<15:8>(v14055)
  t734 = extract<63:56>(v14215)
  t735 = extract<55:48>(v14215)
  t736 = extract<47:40>(v14215)
  t737 = extract<39:32>(v14215)
  t738 = extract<31:24>(v14215)
  t739 = extract<23:16>(v14215)
  t740 = extract<15:8>(v14215)
  t741 = extract<63:56>(v14513)
  t742 = extract<55:48>(v14513)
  t743 = extract<47:40>(v14513)
  t744 = extract<39:32>(v14513)
  t745 = extract<31:24>(v14513)
  t746 = extract<23:16>(v14513)
  t747 = extract<15:8>(v14513)
  t748 = extract<63:56>(v14606)
  t749 = extract<55:48>(v14606)
  t750 = extract<47:40>(v14606)
  t751 = extract<39:32>(v14606)
  t752 = extract<31:24>(v14606)
  t753 = extract<23:16>(v14606)
  t754 = extract<15:8>(v14606)
  t755 = extract<63:56>(v14657)
  t756 = extract<55:48>(v14657)
  t757 = extract<47:40>(v14657)
  t758 = extract<39:32>(v14657)
  t759 = extract<31:24>(v14657)
  t760 = extract<23:16>(v14657)
  t761 = extract<15:8>(v14657)
  t762 = extract<63:56>(v14781)
  t763 = extract<55:48>(v14781)
  t764 = extract<47:40>(v14781)
  t765 = extract<39:32>(v14781)
  t766 = extract<31:24>(v14781)
  t767 = extract<23:16>(v14781)
  t768 = extract<15:8>(v14781)
  t769 = extract<63:56>(v14910)
  t770 = extract<55:48>(v14910)
  t771 = extract<47:40>(v14910)
  t772 = extract<39:32>(v14910)
  t773 = extract<31:24>(v14910)
  t774 = extract<23:16>(v14910)
  t775 = extract<15:8>(v14910)
  t776 = extract<7:0>(v15091)
  t777 = (0x2 * extract<7:0>(v15091))
  t778 = (0x3 * extract<7:0>(v15091))
  t779 = (0x4 * extract<7:0>(v15091))
  t780 = (0x5 * extract<7:0>(v15091))
  t781 = (0x6 * extract<7:0>(v15091))
  t782 = (0x7 * extract<7:0>(v15091))
  t783 = (0x8 * extract<7:0>(v15091))
  t784 = (0x9 * extract<7:0>(v15091))
  t785 = (0xa * extract<7:0>(v15091))
  t786 = (0xb * extract<7:0>(v15091))
  t787 = (0xc * extract<7:0>(v15091))
  t788 = (0xd * extract<7:0>(v15091))
  t789 = (0xe * extract<7:0>(v15091))
  t790 = (0xf * extract<7:0>(v15091))
  t791 = (0x10 * extract<7:0>(v15091))
  t792 = (0x11 * extract<7:0>(v15091))
  t793 = (0x12 * extract<7:0>(v15091))
  t794 = (0x13 * extract<7:0>(v15091))
  t795 = (0x14 * extract<7:0>(v15091))
  t796 = (0x15 * extract<7:0>(v15091))
  t797 = (0x16 * extract<7:0>(v15091))
  t798 = (0x17 * extract<7:0>(v15091))
  t799 = (0x18 * extract<7:0>(v15091))
  t800 = (0x19 * extract<7:0>(v15091))
  t801 = (0x1a * extract<7:0>(v15091))
  t802 = (0x1b * extract<7:0>(v15091))
  t803 = (0x1c * extract<7:0>(v15091))
  t804 = (0x1d * extract<7:0>(v15091))
  t805 = (0x1e * extract<7:0>(v15091))
  t806 = (0x1f * extract<7:0>(v15091))
  t807 = (0x20 * extract<7:0>(v15091))
  t808 = (0x21 * extract<7:0>(v15091))
  t809 = (0x22 * extract<7:0>(v15091))
  t810 = (0x23 * extract<7:0>(v15091))
  t811 = (0x24 * extract<7:0>(v15091))
  t812 = (0x25 * extract<7:0>(v15091))
  t813 = (0x26 * extract<7:0>(v15091))
  t814 = (0x27 * extract<7:0>(v15091))
  t815 = (0x28 * extract<7:0>(v15091))
  t816 = (0x29 * extract<7:0>(v15091))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427f8eb6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b70507: mov rbp, rsp
    rbp = v2770;

    // 0x140b70511: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140b70520: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140b70532: imul r10, rsi
    r10 = t1;

    // 0x140b7053d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140b705d4: imul rdx, rsi
    rdx = t2;

    // 0x140b705df: lea rdx, [rbp + rdx - 0x98]
    rdx = t3;

    // 0x140b705e7: sub rdx, r8
    rdx = v2975;

    // 0x140b705ea: sub rdx, rax
    rdx = t4;

    // 0x140b705f7: add rsi, rdx
    rsi = t5;

    // 0x140b70615: imul rsi, rax
    rsi = v2995;

    // 0x140b70619: lea rax, [rdx + r10]
    rax = t6;

    // 0x140b7061d: add rax, r8
    rax = v3041;

    // 0x140b70627: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140b70632: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140b7063e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140b70656: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140b70662: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140b70671: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140b70680: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140b7068f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140b7069e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140b706ad: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140b706bc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140b706cb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140b706e8: mov rdx, rcx
    rdx = v3231;

    // 0x140b706eb: mov r8, rcx
    r8 = v3231;

    // 0x140b706ee: xor rdx, rax
    rdx = v3233;

    // 0x140b706f5: mov rcx, rdx
    rcx = v3246;

    // 0x140b706fc: mov rsi, rdx
    rsi = v3246;

    // 0x140b70709: mov r11, rsi
    r11 = v3275;

    // 0x140b70716: mov rdi, r8
    rdi = v3237;

    // 0x140b70719: xor rdi, rsi
    rdi = v3284;

    // 0x140b70720: mov rcx, rdi
    rcx = v3295;

    // 0x140b70727: mov rdx, rdi
    rdx = v3295;

    // 0x140b7072e: shr rdx, cl
    rdx = v3310;

    // 0x140b70749: mov rsi, r8
    rsi = v3237;

    // 0x140b7074c: xor rsi, rax
    rsi = v3346;

    // 0x140b70753: mov rcx, rsi
    rcx = v3357;

    // 0x140b7075a: mov rdi, rsi
    rdi = v3357;

    // 0x140b70771: mov rdx, rcx
    rdx = v3388;

    // 0x140b707b2: mov rsi, r8
    rsi = v3237;

    // 0x140b707b5: xor rsi, rdx
    rsi = v3473;

    // 0x140b707bc: mov rcx, rsi
    rcx = v3484;

    // 0x140b707c3: mov rdi, rsi
    rdi = v3484;

    // 0x140b70803: mov rdi, r8
    rdi = v3237;

    // 0x140b7080d: mov rsi, r8
    rsi = v3237;

    // 0x140b70810: xor rsi, rax
    rsi = v3573;

    // 0x140b70817: mov rcx, rsi
    rcx = v3597;

    // 0x140b7081e: mov rdx, rsi
    rdx = v3597;

    // 0x140b70835: xor rdi, rsi
    rdi = v3633;

    // 0x140b7083c: mov rcx, rdi
    rcx = v3642;

    // 0x140b70843: mov r8, rdi
    r8 = v3642;

    // 0x140b70874: mov r15, r9
    r15 = v2848;

    // 0x140b7088f: mov rcx, rdi
    rcx = v3733;

    // 0x140b70895: mov r14, rdi
    r14 = v3733;

    // 0x140b708a6: mov r12, rcx
    r12 = v3758;

    // 0x140b708b0: mov rax, rcx
    rax = v3758;

    // 0x140b708bb: mov r13, r14
    r13 = v3774;

    // 0x140b708c2: mov r11, r13
    r11 = v3827;

    // 0x140b708c9: add r11, rax
    r11 = v3810;

    // 0x140b708d0: mov rcx, r12
    rcx = v3848;

    // 0x140b708d7: add rcx, r11
    rcx = v3840;

    // 0x140b708ef: mov rdx, rcx
    rdx = v3861;

    // 0x140b708f5: mov rsi, rdx
    rsi = v3902;

    // 0x140b70905: mov r11, r10
    r11 = v2809;

    // 0x140b70908: lea edx, [r10 + rcx]
    rdx = t7;

    // 0x140b7090c: and edx, eax
    rdx = t8;

    // 0x140b70912: lea r8d, [rcx + r10]
    r8 = t9;

    // 0x140b70916: add r8d, 0x20
    r8 = t10;

    // 0x140b7091a: and r8d, eax
    r8 = t11;

    // 0x140b7091d: mov rcx, r10
    rcx = v2809;

    // 0x140b70927: shr rcx, 0x19
    rcx = t12;

    // 0x140b7092b: mov r10, rcx
    r10 = v3990;

    // 0x140b7092e: mov rcx, rsi
    rcx = v3909;

    // 0x140b70939: seta sil
    rsi = t13;

    // 0x140b7093d: mov rbx, r10
    rbx = v3997;

    // 0x140b70940: add ebx, esi
    rbx = t14;

    // 0x140b70942: lea eax, [rbx + rcx]
    rax = t14;

    // 0x140b7094f: and eax, r10d
    rax = t15;

    // 0x140b70960: mov r10d, ebx
    r10 = t14;

    // 0x140b70963: mov rdx, rbx
    rdx = v4028;

    // 0x140b7096d: adc r10d, ecx
    r10 = t16;

    // 0x140b70977: mov ebx, r10d
    rbx = t16;

    // 0x140b7097a: shl r10, 0x19
    r10 = t17;

    // 0x140b7097e: or r10, r8
    r10 = t18;

    // 0x140b70981: and ebx, eax
    rbx = t19;

    // 0x140b70983: mov r8, r11
    r8 = v3933;

    // 0x140b70986: shr r8, 0x32
    r8 = t20;

    // 0x140b7098c: mov r11d, dword ptr [rbp - 0xb8]
    r11 = t15;

    // 0x140b70996: seta al
    rax = t21;

    // 0x140b709a1: sete cl
    rcx = t22;

    // 0x140b709a4: and ecx, esi
    rcx = t23;

    // 0x140b709a6: or ecx, eax
    rcx = t24;

    // 0x140b709bc: mov rax, qword ptr [rbp - 0x168]
    rax = v2848;

    // 0x140b709e5: mov rax, qword ptr [rbp - 0x28]
    rax = v3882;

    // 0x140b709f8: add r13d, r8d
    r13 = t25;

    // 0x140b709fe: mov eax, r13d
    rax = t25;

    // 0x140b70a01: adc ax, cx
    rax = t26;

    // 0x140b70a04: mov ebx, ecx
    rbx = t24;

    // 0x140b70a09: movzx eax, ax
    rax = t27;

    // 0x140b70a0c: shl rax, 0x32
    rax = t28;

    // 0x140b70a1a: and r10, r15
    r10 = t29;

    // 0x140b70a24: sub r10, rdx
    r10 = t30;

    // 0x140b70a27: add r10, rax
    r10 = t31;

    // 0x140b70a2a: mov r12, qword ptr [rbp - 0x78]
    r12 = v3555;

    // 0x140b70a3c: mov rcx, rax
    rcx = v4402;

    // 0x140b70a3f: sub rcx, r10
    rcx = v4410;

    // 0x140b70a42: add r10, rdx
    r10 = v4376;

    // 0x140b70a45: mov r11, qword ptr [rbp - 0x40]
    r11 = v3024;

    // 0x140b70a49: imul rcx, r11
    rcx = v4412;

    // 0x140b70a5b: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t32;

    // 0x140b70a63: mov ecx, esi
    rcx = t33;

    // 0x140b70a6a: and ecx, edi
    rcx = t34;

    // 0x140b70a6f: lea ecx, [rsi + 0x20]
    rcx = t35;

    // 0x140b70a72: and ecx, edi
    rcx = t36;

    // 0x140b70a74: mov r8, rsi
    r8 = v4438;

    // 0x140b70a77: mov r9, rsi
    r9 = v4438;

    // 0x140b70a7e: shr r8, 0x19
    r8 = t37;

    // 0x140b70a82: mov esi, r8d
    rsi = t38;

    // 0x140b70a89: and esi, edi
    rsi = t39;

    // 0x140b70a93: setb sil
    rsi = t40;

    // 0x140b70a97: lea edi, [rsi + r8]
    rdi = t41;

    // 0x140b70a9b: mov r8, rdi
    r8 = v4542;

    // 0x140b70a9e: shl r8, 0x19
    r8 = t42;

    // 0x140b70aa2: or rcx, r8
    rcx = t43;

    // 0x140b70aa5: mov r8, r9
    r8 = v4475;

    // 0x140b70aa8: shr r8, 0x32
    r8 = t44;

    // 0x140b70aac: mov r9, r8
    r9 = v4562;

    // 0x140b70abc: sete r8b
    r8 = t45;

    // 0x140b70ac0: and r8d, esi
    r8 = t46;

    // 0x140b70ac3: add r8d, r9d
    r8 = t47;

    // 0x140b70ac6: shl r8, 0x32
    r8 = t48;

    // 0x140b70aca: and rcx, r15
    rcx = t49;

    // 0x140b70acd: sub rcx, rdx
    rcx = t50;

    // 0x140b70ad0: add rcx, r8
    rcx = t51;

    // 0x140b70ad7: sub rax, rcx
    rax = v4402;

    // 0x140b70ada: add rcx, rdx
    rcx = v4376;

    // 0x140b70add: mov r12, rdx
    r12 = v4376;

    // 0x140b70ae0: imul rax, r11
    rax = v4649;

    // 0x140b70ae4: mov rdx, r11
    rdx = v4428;

    // 0x140b70aea: mov r10, qword ptr [rbp - 0x20]
    r10 = v4036;

    // 0x140b70aee: mov rcx, r10
    rcx = v4675;

    // 0x140b70af1: shl rcx, 0x19
    rcx = t52;

    // 0x140b70af5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3939;

    // 0x140b70af9: lea r11, [rdi + rcx]
    r11 = t53;

    // 0x140b70afd: mov ecx, r13d
    rcx = t25;

    // 0x140b70b00: add ecx, ebx
    rcx = t54;

    // 0x140b70b06: shl rcx, 0x32
    rcx = t55;

    // 0x140b70b0a: and r11, r15
    r11 = t56;

    // 0x140b70b0d: or r11, rcx
    r11 = t57;

    // 0x140b70b30: add rcx, qword ptr [rbp - 0x158]
    rcx = v3237;

    // 0x140b70b5a: or r14, rcx
    r14 = v4792;

    // 0x140b70b67: mov rsi, r14
    rsi = v4868;

    // 0x140b70b6a: xor rsi, rax
    rsi = v4875;

    // 0x140b70b71: mov rcx, rsi
    rcx = v4886;

    // 0x140b70b78: mov rbx, rsi
    rbx = v4886;

    // 0x140b70b8c: mov r8, r14
    r8 = v4868;

    // 0x140b70b8f: xor r8, rdi
    r8 = v4915;

    // 0x140b70b96: mov rcx, r8
    rcx = v4926;

    // 0x140b70b9d: mov r9, r8
    r9 = v4926;

    // 0x140b70bdd: mov r8, r14
    r8 = v4868;

    // 0x140b70be0: xor r8, rdi
    r8 = v4997;

    // 0x140b70be7: mov rcx, r8
    rcx = v5019;

    // 0x140b70bee: mov rsi, r8
    rsi = v5019;

    // 0x140b70c13: mov r8, r14
    r8 = v4868;

    // 0x140b70c16: xor r8, rdi
    r8 = v5077;

    // 0x140b70c1d: mov rcx, r8
    rcx = v5088;

    // 0x140b70c24: mov r9, r8
    r9 = v5088;

    // 0x140b70c64: mov rax, r12
    rax = v4665;

    // 0x140b70c6e: sub rax, r11
    rax = t58;

    // 0x140b70c71: imul rax, rcx
    rax = v5200;

    // 0x140b70c75: mov rdi, rcx
    rdi = v5185;

    // 0x140b70c86: mov rcx, r9
    rcx = v5225;

    // 0x140b70c89: sub rcx, r11
    rcx = t59;

    // 0x140b70c8c: sub rcx, rax
    rcx = t60;

    // 0x140b70c8f: add rax, r11
    rax = t61;

    // 0x140b70c92: mov r8, rdx
    r8 = v4671;

    // 0x140b70c95: imul rcx, rdx
    rcx = v5237;

    // 0x140b70ca7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3114;

    // 0x140b70cae: imul rcx, rsi
    rcx = t62;

    // 0x140b70cb2: lea rsi, [rcx + r12]
    rsi = t63;

    // 0x140b70cb6: imul rsi, rdi
    rsi = v5269;

    // 0x140b70cba: add rcx, r9
    rcx = t64;

    // 0x140b70cbd: sub rcx, rsi
    rcx = t65;

    // 0x140b70cc0: add rsi, qword ptr [rbp - 0x38]
    rsi = t66;

    // 0x140b70cc4: imul rcx, r8
    rcx = v5283;

    // 0x140b70ccc: mov rax, qword ptr [rbp - 0x48]
    rax = v3861;

    // 0x140b70cd0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2809;

    // 0x140b70cd7: add esi, eax
    rsi = t67;

    // 0x140b70cd9: add esi, 8
    rsi = t68;

    // 0x140b70ce1: and esi, eax
    rsi = t69;

    // 0x140b70ce8: setb dil
    rdi = t70;

    // 0x140b70cec: lea r8d, [rdi + r10]
    r8 = t71;

    // 0x140b70cf0: mov r9, r8
    r9 = v5355;

    // 0x140b70cf3: shl r9, 0x19
    r9 = t72;

    // 0x140b70cf7: or rsi, r9
    rsi = t73;

    // 0x140b70d04: sete r9b
    r9 = t74;

    // 0x140b70d08: and r9d, edi
    r9 = t75;

    // 0x140b70d0b: add r9d, dword ptr [rbp - 0x60]
    r9 = t76;

    // 0x140b70d0f: shl r9, 0x32
    r9 = t77;

    // 0x140b70d1d: and rsi, r12
    rsi = t78;

    // 0x140b70d20: or rsi, r9
    rsi = t79;

    // 0x140b70d3a: mov r11, rdx
    r11 = v5259;

    // 0x140b70d4c: mov r9, rcx
    r9 = v5303;

    // 0x140b70d7d: or rax, r11
    rax = v5557;

    // 0x140b70dd7: mov r15, r12
    r15 = v5413;

    // 0x140b70dda: or rax, r10
    rax = v5710;

    // 0x140b70de7: mov r8, rax
    r8 = v5726;

    // 0x140b70dea: mov rdx, rax
    rdx = v5726;

    // 0x140b70ded: xor r8, rdi
    r8 = v5733;

    // 0x140b70df4: mov rcx, r8
    rcx = v5746;

    // 0x140b70dfb: mov rax, r8
    rax = v5746;

    // 0x140b70e02: shr rax, cl
    rax = v5761;

    // 0x140b70e16: mov r8, rdx
    r8 = v5737;

    // 0x140b70e19: mov r10, rdx
    r10 = v5737;

    // 0x140b70e1c: xor r8, rdi
    r8 = v5786;

    // 0x140b70e23: mov rcx, r8
    rcx = v5799;

    // 0x140b70e2a: mov rdx, r8
    rdx = v5799;

    // 0x140b70e51: mov r9, rdi
    r9 = v5863;

    // 0x140b70e69: mov rdi, r10
    rdi = v5790;

    // 0x140b70e6c: mov r11, r10
    r11 = v5790;

    // 0x140b70e76: xor rdi, rax
    rdi = v5882;

    // 0x140b70e7d: mov rcx, rdi
    rcx = v5906;

    // 0x140b70e84: mov r8, rdi
    r8 = v5906;

    // 0x140b70e95: mov rdi, r9
    rdi = v5865;

    // 0x140b70e98: or rdi, qword ptr [rbp - 0xc8]
    rdi = v5185;

    // 0x140b70ebb: mov r10, rcx
    r10 = v5990;

    // 0x140b70ed3: mov r8, r11
    r8 = v5886;

    // 0x140b70ed6: xor r8, rax
    r8 = v6009;

    // 0x140b70edd: mov rcx, r8
    rcx = v6020;

    // 0x140b70ee4: mov r9, r8
    r9 = v6020;

    // 0x140b70f18: or rax, r10
    rax = v5992;

    // 0x140b70f1b: or rax, rdi
    rax = v5948;

    // 0x140b70f25: mov rcx, r10
    rcx = v6110;

    // 0x140b70f28: sub rcx, rsi
    rcx = t80;

    // 0x140b70f2b: imul rcx, rax
    rcx = v6114;

    // 0x140b70f36: mov rdi, r14
    rdi = v6126;

    // 0x140b70f39: sub rdi, rsi
    rdi = t81;

    // 0x140b70f3c: sub rdi, rcx
    rdi = t82;

    // 0x140b70f3f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3024;

    // 0x140b70f43: imul rdi, rdx
    rdi = v6138;

    // 0x140b70f47: mov r8, qword ptr [rbp - 0x38]
    r8 = v4438;

    // 0x140b70f4b: add r8d, 8
    r8 = t83;

    // 0x140b70f55: and r8d, r11d
    r8 = t84;

    // 0x140b70f5c: mov r9, qword ptr [rbp - 0x28]
    r9 = v4488;

    // 0x140b70f60: adc r9d, 0
    r9 = t85;

    // 0x140b70f64: mov ebx, r9d
    rbx = t85;

    // 0x140b70f67: shl r9, 0x19
    r9 = t86;

    // 0x140b70f6b: or r8, r9
    r8 = t87;

    // 0x140b70f6e: and ebx, r11d
    rbx = t88;

    // 0x140b70f7a: mov r9, qword ptr [rbp - 0x18]
    r9 = v4562;

    // 0x140b70f7e: mov ebx, r9d
    rbx = t89;

    // 0x140b70f81: adc bx, 0
    rbx = t90;

    // 0x140b70f85: movzx r9d, bx
    r9 = t91;

    // 0x140b70f89: shl r9, 0x32
    r9 = t92;

    // 0x140b70f8d: and r8, r15
    r8 = t93;

    // 0x140b70f90: or r8, r9
    r8 = t94;

    // 0x140b70f93: mov r9, r10
    r9 = v6110;

    // 0x140b70f96: sub r9, r8
    r9 = t95;

    // 0x140b70f99: imul r9, rax
    r9 = v6266;

    // 0x140b70f9d: mov r10, r14
    r10 = v6126;

    // 0x140b70fa0: sub r10, r8
    r10 = t96;

    // 0x140b70fa3: sub r10, r9
    r10 = t97;

    // 0x140b70fa6: imul r10, rdx
    r10 = v6288;

    // 0x140b70faa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3861;

    // 0x140b70fae: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2809;

    // 0x140b70fb5: add edx, ebx
    rdx = t98;

    // 0x140b70fb7: add edx, 0x10
    rdx = t99;

    // 0x140b70fba: and edx, r12d
    rdx = t100;

    // 0x140b70fc0: mov r14, rdx
    r14 = v6323;

    // 0x140b70fc3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4028;

    // 0x140b70fca: adc edx, dword ptr [rbp - 0x110]
    rdx = t101;

    // 0x140b70fd0: mov ebx, edx
    rbx = t101;

    // 0x140b70fd2: shl rdx, 0x19
    rdx = t102;

    // 0x140b70fd6: or r14, rdx
    r14 = t103;

    // 0x140b70fd9: and ebx, r12d
    rbx = t104;

    // 0x140b70fe2: lea rcx, [rcx + rsi]
    rcx = t105;

    // 0x140b70fea: lea rsi, [r9 + r8]
    rsi = t106;

    // 0x140b70ff2: adc r13w, word ptr [rbp - 0x7c]
    r13 = t107;

    // 0x140b70ff7: movzx edx, r13w
    rdx = t108;

    // 0x140b70ffb: shl rdx, 0x32
    rdx = t109;

    // 0x140b70fff: and r14, r15
    r14 = t110;

    // 0x140b71002: mov r12, r15
    r12 = v5724;

    // 0x140b71005: or r14, rdx
    r14 = t111;

    // 0x140b71024: mov r10, rcx
    r10 = v6385;

    // 0x140b71036: mov r8, rsi
    r8 = v6389;

    // 0x140b71065: or r13, r10
    r13 = v6565;

    // 0x140b710bb: or r13, rdi
    r13 = v6718;

    // 0x140b710c8: mov rsi, r13
    rsi = v6732;

    // 0x140b710cb: xor rsi, rdx
    rsi = v6739;

    // 0x140b710d2: mov rcx, rsi
    rcx = v6750;

    // 0x140b710d9: mov rdi, rsi
    rdi = v6750;

    // 0x140b710ea: mov r8, rdi
    r8 = v6786;

    // 0x140b710f7: mov rsi, r13
    rsi = v6732;

    // 0x140b710fa: xor rsi, rdx
    rsi = v6792;

    // 0x140b71101: mov rcx, rsi
    rcx = v6803;

    // 0x140b71108: mov rdi, rsi
    rdi = v6803;

    // 0x140b7111c: mov r9, r8
    r9 = v6790;

    // 0x140b71131: mov r8, rdx
    r8 = v6869;

    // 0x140b71149: mov rsi, r13
    rsi = v6732;

    // 0x140b71153: xor rsi, rdx
    rsi = v6888;

    // 0x140b7115a: mov rcx, rsi
    rcx = v6910;

    // 0x140b71161: mov rdi, rsi
    rdi = v6910;

    // 0x140b71168: shr rdi, cl
    rdi = v6925;

    // 0x140b71172: mov r10, r9
    r10 = v6850;

    // 0x140b71191: mov r9, rdx
    r9 = v6987;

    // 0x140b711a9: mov rsi, r13
    rsi = v6732;

    // 0x140b711ac: xor rsi, rdx
    rsi = v7006;

    // 0x140b711b3: mov rcx, rsi
    rcx = v7017;

    // 0x140b711ba: mov rdi, rsi
    rdi = v7017;

    // 0x140b711ee: or r8, rax
    r8 = v6103;

    // 0x140b711f1: mov rax, rcx
    rax = v7076;

    // 0x140b711f4: or rax, r9
    rax = v6989;

    // 0x140b711f7: or r8, rax
    r8 = v7093;

    // 0x140b71201: mov rax, qword ptr [rbp - 0x30]
    rax = v6419;

    // 0x140b71205: sub r15, rax
    r15 = t112;

    // 0x140b71208: imul r15, r8
    r15 = v7120;

    // 0x140b7120c: mov r9, r8
    r9 = v7109;

    // 0x140b7121d: mov r11, r13
    r11 = v7145;

    // 0x140b71220: sub r11, rax
    r11 = t113;

    // 0x140b71223: sub r11, r15
    r11 = t114;

    // 0x140b71226: mov r14, qword ptr [rbp - 0x40]
    r14 = v3024;

    // 0x140b7122a: imul r11, r14
    r11 = v7157;

    // 0x140b7122e: mov rax, qword ptr [rbp - 0x38]
    rax = v4438;

    // 0x140b71232: lea ebx, [rax + 0x10]
    rbx = t115;

    // 0x140b7123a: and ebx, eax
    rbx = t116;

    // 0x140b71241: setb al
    rax = t117;

    // 0x140b71244: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4488;

    // 0x140b71248: add ecx, eax
    rcx = t118;

    // 0x140b7124a: mov rdx, rcx
    rdx = v7206;

    // 0x140b7124d: shl rdx, 0x19
    rdx = t119;

    // 0x140b71251: or rbx, rdx
    rbx = t120;

    // 0x140b7125c: sete dl
    rdx = t121;

    // 0x140b7125f: and edx, eax
    rdx = t122;

    // 0x140b71261: add edx, dword ptr [rbp - 0x18]
    rdx = t123;

    // 0x140b71264: shl rdx, 0x32
    rdx = t124;

    // 0x140b71268: and rbx, r12
    rbx = t125;

    // 0x140b7126b: or rbx, rdx
    rbx = t126;

    // 0x140b71278: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2792;

    // 0x140b7127f: mov rsi, r12
    rsi = v7286;

    // 0x140b71282: xor rsi, rdx
    rsi = v7284;

    // 0x140b71289: mov rcx, rsi
    rcx = v7297;

    // 0x140b71290: mov rax, rsi
    rax = v7297;

    // 0x140b71297: shr rax, cl
    rax = v7312;

    // 0x140b712a4: mov r8, r12
    r8 = v7286;

    // 0x140b712a7: xor r8, rdi
    r8 = v7326;

    // 0x140b712ae: mov rcx, r8
    rcx = v7337;

    // 0x140b712b5: mov r10, r8
    r10 = v7337;

    // 0x140b712d0: mov rdi, r10
    rdi = v7384;

    // 0x140b712ea: mov rdx, r12
    rdx = v7286;

    // 0x140b712ed: xor rdx, rax
    rdx = v7406;

    // 0x140b712f4: mov rcx, rdx
    rcx = v7417;

    // 0x140b712fb: mov rsi, rdx
    rsi = v7417;

    // 0x140b7132a: mov r8, rax
    r8 = v7484;

    // 0x140b7132d: sub r8, rbx
    r8 = t127;

    // 0x140b71330: imul r8, r9
    r8 = v7488;

    // 0x140b71334: mov rdx, r13
    rdx = v7145;

    // 0x140b71337: sub rdx, rbx
    rdx = t128;

    // 0x140b7133a: sub rdx, r8
    rdx = t129;

    // 0x140b7133d: imul rdx, r14
    rdx = v7510;

    // 0x140b71356: mov r9, rax
    r9 = v7484;

    // 0x140b71377: or rcx, r10
    rcx = v7399;

    // 0x140b71388: xor r12, rsi
    r12 = v7589;

    // 0x140b7138f: mov rcx, r12
    rcx = v7598;

    // 0x140b71396: mov r10, r12
    r10 = v7598;

    // 0x140b713b7: mov rax, qword ptr [rbp - 0x30]
    rax = v6419;

    // 0x140b713bb: lea rax, [r15 + rax]
    rax = t130;

    // 0x140b713c3: lea rax, [r8 + rbx]
    rax = t131;

    // 0x140b713da: mov rax, qword ptr [rbp - 0x90]
    rax = v2809;

    // 0x140b713e1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3861;

    // 0x140b713e5: lea r14d, [rdx + rax]
    r14 = t132;

    // 0x140b713e9: add r14d, 0x18
    r14 = t133;

    // 0x140b713f1: imul rax, rcx
    rax = v7703;

    // 0x140b713fe: and r14d, eax
    r14 = t134;

    // 0x140b71407: setb al
    rax = t135;

    // 0x140b7140a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4036;

    // 0x140b7140e: add edx, eax
    rdx = t136;

    // 0x140b71410: mov rcx, rdx
    rcx = v7750;

    // 0x140b71413: shl rcx, 0x19
    rcx = t137;

    // 0x140b71417: or r14, rcx
    r14 = t138;

    // 0x140b71422: sete cl
    rcx = t139;

    // 0x140b71425: and ecx, eax
    rcx = t140;

    // 0x140b71427: add ecx, dword ptr [rbp - 0x60]
    rcx = t141;

    // 0x140b7142a: shl rcx, 0x32
    rcx = t142;

    // 0x140b71438: and r14, rax
    r14 = t143;

    // 0x140b7143b: or r14, rcx
    r14 = t144;

    // 0x140b71445: sub rax, r14
    rax = t145;

    // 0x140b7144f: mov r8, rsi
    r8 = v7659;

    // 0x140b71466: mov r15, r8
    r15 = v7851;

    // 0x140b7147f: mov r10, r11
    r10 = v7663;

    // 0x140b714ab: or rdi, r15
    rdi = v7990;

    // 0x140b71501: or rdi, rcx
    rdi = v8143;

    // 0x140b7150e: mov rdx, rdi
    rdx = v8159;

    // 0x140b71511: mov r8, rdi
    r8 = v8159;

    // 0x140b71514: xor rdx, rax
    rdx = v8166;

    // 0x140b7151b: mov rcx, rdx
    rcx = v8179;

    // 0x140b71522: mov rsi, rdx
    rsi = v8179;

    // 0x140b71533: mov rdi, rsi
    rdi = v8215;

    // 0x140b71540: mov rdx, r8
    rdx = v8170;

    // 0x140b71543: xor rdx, rax
    rdx = v8221;

    // 0x140b7154a: mov rcx, rdx
    rcx = v8232;

    // 0x140b71551: mov rsi, rdx
    rsi = v8232;

    // 0x140b7158e: mov rdx, r8
    rdx = v8170;

    // 0x140b71591: mov r9, r8
    r9 = v8170;

    // 0x140b7159b: xor rdx, rax
    rdx = v8313;

    // 0x140b715a2: mov rcx, rdx
    rcx = v8337;

    // 0x140b715a9: mov rsi, rdx
    rsi = v8337;

    // 0x140b715d6: mov r8, rcx
    r8 = v8412;

    // 0x140b715ee: mov rdx, r9
    rdx = v8317;

    // 0x140b715f1: xor rdx, rax
    rdx = v8431;

    // 0x140b715f8: mov rcx, rdx
    rcx = v8442;

    // 0x140b715ff: mov rsi, rdx
    rsi = v8442;

    // 0x140b71633: or r12, qword ptr [rbp - 0x100]
    r12 = v7109;

    // 0x140b7163a: or rax, r8
    rax = v8414;

    // 0x140b7163d: or r12, rax
    r12 = v8518;

    // 0x140b71640: mov rax, r13
    rax = v7565;

    // 0x140b71643: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3153;

    // 0x140b7164d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7705;

    // 0x140b71654: add rax, r14
    rax = t146;

    // 0x140b71657: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7832;

    // 0x140b7165e: imul rcx, r12
    rcx = v8569;

    // 0x140b71666: add rax, rcx
    rax = t147;

    // 0x140b71679: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7524;

    // 0x140b71686: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2922;

    // 0x140b7168a: imul rax, rbx
    rax = v8586;

    // 0x140b7168e: sub r13, rax
    r13 = t148;

    // 0x140b71691: add r15, rax
    r15 = t149;

    // 0x140b71694: mov r9, qword ptr [rbp - 0x88]
    r9 = v2892;

    // 0x140b7169b: imul r13, r9
    r13 = v8644;

    // 0x140b7169f: add r15, r13
    r15 = t150;

    // 0x140b716bd: mov r13, qword ptr [rbp - 0xf8]
    r13 = v7544;

    // 0x140b716c7: mov r14, qword ptr [rbp - 0x30]
    r14 = v7669;

    // 0x140b716cb: imul r13, r14
    r13 = v8695;

    // 0x140b716cf: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4438;

    // 0x140b716d3: add edx, 0x18
    rdx = t151;

    // 0x140b716dc: and edx, r10d
    rdx = t152;

    // 0x140b716e2: mov r8, qword ptr [rbp - 0x28]
    r8 = v4488;

    // 0x140b716e6: adc r8d, 0
    r8 = t153;

    // 0x140b716ea: mov edi, r8d
    rdi = t153;

    // 0x140b716ed: shl r8, 0x19
    r8 = t154;

    // 0x140b716f1: or rdx, r8
    rdx = t155;

    // 0x140b716f4: and edi, r10d
    rdi = t156;

    // 0x140b71708: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4562;

    // 0x140b7170c: adc di, 0
    rdi = t157;

    // 0x140b71710: movzx edi, di
    rdi = t158;

    // 0x140b71713: shl rdi, 0x32
    rdi = t159;

    // 0x140b71721: and rdx, r8
    rdx = t160;

    // 0x140b71724: or rdx, rdi
    rdx = t161;

    // 0x140b7172e: mov rdi, r15
    rdi = v8822;

    // 0x140b71731: sub rdi, rdx
    rdi = t162;

    // 0x140b71734: mov r8, rsi
    r8 = v8685;

    // 0x140b7173a: add r8, rdx
    r8 = t163;

    // 0x140b7173d: imul rdi, r12
    rdi = v8826;

    // 0x140b71741: sub r8, r13
    r8 = t164;

    // 0x140b71744: add r8, rdi
    r8 = t165;

    // 0x140b71753: imul r8, rbx
    r8 = v8864;

    // 0x140b71757: sub rsi, r8
    rsi = t166;

    // 0x140b7175a: add rax, r8
    rax = t167;

    // 0x140b7175d: imul rsi, r9
    rsi = v8908;

    // 0x140b71761: add rax, rsi
    rax = t168;

    // 0x140b71772: mov rsi, r15
    rsi = v8822;

    // 0x140b7178a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2824;

    // 0x140b71791: mov rax, rsi
    rax = v8942;

    // 0x140b717c2: imul rax, r14
    rax = v9011;

    // 0x140b717e1: mov r12, r10
    r12 = v8783;

    // 0x140b717e4: mov r11, r10
    r11 = v8783;

    // 0x140b717ef: mov rcx, rdx
    rcx = v8938;

    // 0x140b7181f: or r8, rax
    r8 = v9167;

    // 0x140b71888: or r8, r12
    r8 = v9348;

    // 0x140b71895: mov rdx, r8
    rdx = v9355;

    // 0x140b71898: xor rdx, rax
    rdx = v9362;

    // 0x140b7189f: mov rcx, rdx
    rcx = v9373;

    // 0x140b718a6: mov r10, rdx
    r10 = v9373;

    // 0x140b718c1: mov rdx, r8
    rdx = v9355;

    // 0x140b718c4: xor rdx, rax
    rdx = v9413;

    // 0x140b718cb: mov rcx, rdx
    rcx = v9424;

    // 0x140b718d2: mov r11, rdx
    r11 = v9424;

    // 0x140b71901: mov r14, rcx
    r14 = v9508;

    // 0x140b71915: mov rdx, r8
    rdx = v9355;

    // 0x140b71918: xor rdx, rax
    rdx = v9523;

    // 0x140b7191f: mov rcx, rdx
    rcx = v9534;

    // 0x140b71926: mov r11, rdx
    r11 = v9534;

    // 0x140b7194c: mov r12, rcx
    r12 = v9598;

    // 0x140b71964: mov rdx, r8
    rdx = v9355;

    // 0x140b71967: xor rdx, rax
    rdx = v9617;

    // 0x140b7196e: mov rcx, rdx
    rcx = v9628;

    // 0x140b71975: mov r11, rdx
    r11 = v9628;

    // 0x140b719a9: mov rcx, r14
    rcx = v9510;

    // 0x140b719ac: or rcx, qword ptr [rbp - 0x20]
    rcx = v8532;

    // 0x140b719b0: or rax, r12
    rax = v9600;

    // 0x140b719b3: or rcx, rax
    rcx = v9706;

    // 0x140b719b6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9013;

    // 0x140b719d0: imul rbx, rcx
    rbx = v8984;

    // 0x140b719d7: mov r14, qword ptr [rbp - 0x148]
    r14 = v3140;

    // 0x140b719ee: mov r9, qword ptr [rbp - 0x50]
    r9 = v2922;

    // 0x140b719f6: sub r15, rax
    r15 = v9787;

    // 0x140b719fc: add rdi, rax
    rdi = v9809;

    // 0x140b719ff: mov r11, qword ptr [rbp - 0x88]
    r11 = v2892;

    // 0x140b71a06: imul r15, r11
    r15 = v9801;

    // 0x140b71a0d: mov rax, qword ptr [rbp - 0x38]
    rax = v4438;

    // 0x140b71a11: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3101;

    // 0x140b71a18: sub rax, rdx
    rax = t169;

    // 0x140b71a1b: imul rax, r9
    rax = v9843;

    // 0x140b71a1f: add rax, rdx
    rax = t170;

    // 0x140b71a3a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2824;

    // 0x140b71a4e: mov r15, qword ptr [rbp - 0x28]
    r15 = v8942;

    // 0x140b71a59: imul rdx, rcx
    rdx = v9899;

    // 0x140b71a60: imul rax, qword ptr [rbp - 0x40]
    rax = v9913;

    // 0x140b71a7f: mov rbx, rdi
    rbx = v9878;

    // 0x140b71a85: mov rsi, r15
    rsi = v9897;

    // 0x140b71a88: mov rdx, r15
    rdx = v9897;

    // 0x140b71aab: mov r15, rsi
    r15 = v10002;

    // 0x140b71abb: imul rsi, rcx
    rsi = v10014;

    // 0x140b71abf: mov r13, qword ptr [rbp - 0x30]
    r13 = v7669;

    // 0x140b71ac3: imul rdi, r13
    rdi = v9985;

    // 0x140b71af1: sub rcx, rax
    rcx = v10079;

    // 0x140b71b04: add rdi, rax
    rdi = v10105;

    // 0x140b71b07: imul rdx, r11
    rdx = v10097;

    // 0x140b71b3f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2792;

    // 0x140b71b46: mov rax, rdi
    rax = v10180;

    // 0x140b71b4d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3114;

    // 0x140b71b58: mov rbx, rdx
    rbx = v10191;

    // 0x140b71b5b: shr rbx, 0x22
    rbx = t171;

    // 0x140b71b63: add rbx, rax
    rbx = v10193;

    // 0x140b71b66: imul rsi, r9
    rsi = v10172;

    // 0x140b71b74: and rdx, rax
    rdx = t172;

    // 0x140b71b7a: mov r12, rdi
    r12 = v10180;

    // 0x140b71b7d: mov r9, rbx
    r9 = v10210;

    // 0x140b71b8b: add rbx, rax
    rbx = v10249;

    // 0x140b71b91: mov r14, rbx
    r14 = v10261;

    // 0x140b71b94: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3179;

    // 0x140b71b9e: add r14, r14
    r14 = v10281;

    // 0x140b71ba1: lea rax, [rbx + rdi]
    rax = v10279;

    // 0x140b71ba5: mov rdx, rax
    rdx = v10296;

    // 0x140b71ba8: sub rax, r14
    rax = v10296;

    // 0x140b71baf: mov r15, rbx
    r15 = v10261;

    // 0x140b71bb9: mov r9, rdi
    r9 = v10279;

    // 0x140b71bbc: shr rdi, 0x23
    rdi = t173;

    // 0x140b71bc0: mov r14, rbx
    r14 = v10261;

    // 0x140b71bd6: and rdx, rdi
    rdx = t174;

    // 0x140b71bd9: shr r9, 0x24
    r9 = t175;

    // 0x140b71be0: adc r15d, r9d
    r15 = t176;

    // 0x140b71be3: and rax, rdi
    rax = t177;

    // 0x140b71be9: sbb r15d, ebx
    r15 = t176;

    // 0x140b71bec: shl r15, 0x24
    r15 = t178;

    // 0x140b71bf0: or r15, rax
    r15 = t179;

    // 0x140b71c04: sub r15, rcx
    r15 = t180;

    // 0x140b71c11: add rdx, r15
    rdx = t181;

    // 0x140b71c21: imul rdx, r11
    rdx = v10470;

    // 0x140b71c25: add rax, rdx
    rax = t182;

    // 0x140b71c39: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8938;

    // 0x140b71c3d: mov r9, rdx
    r9 = v10513;

    // 0x140b71c40: xor r9, rax
    r9 = v10511;

    // 0x140b71c47: mov rcx, r9
    rcx = v10524;

    // 0x140b71c4e: mov rsi, r9
    rsi = v10524;

    // 0x140b71c62: mov r14, rdx
    r14 = v10513;

    // 0x140b71c65: mov rdi, rdx
    rdi = v10513;

    // 0x140b71c68: xor r14, rbx
    r14 = v10553;

    // 0x140b71c6f: mov rcx, r14
    rcx = v10566;

    // 0x140b71c76: mov rdx, r14
    rdx = v10566;

    // 0x140b71ca8: mov r9, rdi
    r9 = v10557;

    // 0x140b71cab: xor r9, rsi
    r9 = v10634;

    // 0x140b71cb2: mov rcx, r9
    rcx = v10645;

    // 0x140b71cb9: mov rbx, r9
    rbx = v10645;

    // 0x140b71ce4: mov rbx, rdi
    rbx = v10557;

    // 0x140b71ce7: xor rbx, rsi
    rbx = v10701;

    // 0x140b71cee: mov rcx, rbx
    rcx = v10712;

    // 0x140b71cf5: mov r14, rbx
    r14 = v10712;

    // 0x140b71d29: mov rbx, rdi
    rbx = v10557;

    // 0x140b71d2c: xor rbx, r9
    rbx = v10784;

    // 0x140b71d33: mov rcx, rbx
    rcx = v10795;

    // 0x140b71d3a: mov r14, rbx
    r14 = v10795;

    // 0x140b71d65: mov rdi, rcx
    rdi = v10856;

    // 0x140b71d76: mov rsi, r12
    rsi = v10238;

    // 0x140b71d79: xor rsi, rdx
    rsi = v10876;

    // 0x140b71d80: mov rcx, rsi
    rcx = v10887;

    // 0x140b71d87: mov r9, rsi
    r9 = v10887;

    // 0x140b71daa: mov rcx, r9
    rcx = v10927;

    // 0x140b71dad: sub rcx, rax
    rcx = v10949;

    // 0x140b71dc7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v7851;

    // 0x140b71dce: mov rbx, rdx
    rbx = v10971;

    // 0x140b71dd1: xor rbx, r9
    rbx = v10969;

    // 0x140b71dd8: mov rcx, rbx
    rcx = v10982;

    // 0x140b71ddf: mov rsi, rbx
    rsi = v10982;

    // 0x140b71df3: mov r15, rdx
    r15 = v10971;

    // 0x140b71df6: xor r15, r14
    r15 = v11011;

    // 0x140b71dfd: mov rcx, r15
    rcx = v11022;

    // 0x140b71e04: mov r12, r15
    r12 = v11022;

    // 0x140b71e36: mov r14, rdx
    r14 = v10971;

    // 0x140b71e39: xor r14, r9
    r14 = v11089;

    // 0x140b71e40: mov rcx, r14
    rcx = v11100;

    // 0x140b71e47: mov r15, r14
    r15 = v11100;

    // 0x140b71e75: xor rdx, rbx
    rdx = v11163;

    // 0x140b71e7c: mov rcx, rdx
    rcx = v11172;

    // 0x140b71e83: mov r14, rdx
    r14 = v11172;

    // 0x140b71ea4: imul rdi, r13
    rdi = v10961;

    // 0x140b71eb7: add rdi, rax
    rdi = v11228;

    // 0x140b71ec4: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3237;

    // 0x140b71ecb: xor rsi, rax
    rsi = v11260;

    // 0x140b71ed2: mov rcx, rsi
    rcx = v11271;

    // 0x140b71ed9: mov r9, rsi
    r9 = v11271;

    // 0x140b71f10: imul r15, rdx
    r15 = v11360;

    // 0x140b71f14: mov rax, r9
    rax = v11311;

    // 0x140b71f27: xor r8, r9
    r8 = v11390;

    // 0x140b71f2e: mov rcx, r8
    rcx = v11399;

    // 0x140b71f35: mov r12, r8
    r12 = v11399;

    // 0x140b71f60: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8170;

    // 0x140b71f67: xor rax, r8
    rax = v11456;

    // 0x140b71f6e: mov rcx, rax
    rcx = v11467;

    // 0x140b71f75: mov r10, rax
    r10 = v11467;

    // 0x140b71f8c: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v5790;

    // 0x140b71f93: xor rdx, rax
    rdx = v11503;

    // 0x140b71f9a: mov rcx, rdx
    rcx = v11514;

    // 0x140b71fa1: mov r14, rdx
    r14 = v11514;

    // 0x140b71fb8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4868;

    // 0x140b71fbf: xor rdx, rbx
    rdx = v11550;

    // 0x140b71fc6: mov rcx, rdx
    rcx = v11561;

    // 0x140b71fcd: mov r9, rdx
    r9 = v11561;

    // 0x140b71ff0: mov r11, qword ptr [rbp - 0x58]
    r11 = v2824;

    // 0x140b7200e: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v6732;

    // 0x140b72015: xor rdx, r13
    rdx = v11644;

    // 0x140b7201c: mov rcx, rdx
    rcx = v11655;

    // 0x140b72023: mov rbx, rdx
    rbx = v11655;

    // 0x140b72067: mov rax, qword ptr [rbp - 0x78]
    rax = v3555;

    // 0x140b7206b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2922;

    // 0x140b72080: lea rcx, [r15 + rsi]
    rcx = v11368;

    // 0x140b7208b: mov rax, qword ptr [rbp - 0x20]
    rax = v11252;

    // 0x140b720a3: mov rax, rdx
    rax = v11763;

    // 0x140b720d8: mov rax, qword ptr [rbp - 0x18]
    rax = v9495;

    // 0x140b720e6: add rcx, rdi
    rcx = v11813;

    // 0x140b72100: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3205;

    // 0x140b72107: mov rbx, rdx
    rbx = v11992;

    // 0x140b7210a: xor rbx, r9
    rbx = t183;

    // 0x140b7210d: imul rbx, r9
    rbx = t184;

    // 0x140b72111: mov rcx, rbx
    rcx = v12003;

    // 0x140b72114: shr rcx, 0x3c
    rcx = t185;

    // 0x140b72118: mov r8, rbx
    r8 = v12003;

    // 0x140b7211b: shr r8, 0x20
    r8 = t186;

    // 0x140b7211f: shr r8, cl
    r8 = t187;

    // 0x140b7212c: mov r13, rdx
    r13 = v11992;

    // 0x140b7212f: xor r13, r12
    r13 = t188;

    // 0x140b72132: imul r13, r12
    r13 = t189;

    // 0x140b72136: mov rcx, r13
    rcx = v12043;

    // 0x140b72139: shr rcx, 0x3c
    rcx = t190;

    // 0x140b7213d: mov rax, r13
    rax = v12043;

    // 0x140b72140: shr rax, 0x20
    rax = t191;

    // 0x140b72144: shr rax, cl
    rax = t192;

    // 0x140b72147: xor r8, rbx
    r8 = t193;

    // 0x140b7214a: imul r8, r9
    r8 = t194;

    // 0x140b7214e: xor rax, r13
    rax = t195;

    // 0x140b72151: imul rax, r12
    rax = t196;

    // 0x140b72155: xor r8, rax
    r8 = t197;

    // 0x140b72162: xor r9, r8
    r9 = t198;

    // 0x140b7216f: mov rbx, rdx
    rbx = v11992;

    // 0x140b72172: xor rbx, r8
    rbx = t199;

    // 0x140b72175: imul rbx, r8
    rbx = t200;

    // 0x140b72179: mov rcx, rbx
    rcx = v12121;

    // 0x140b7217c: shr rcx, 0x3c
    rcx = t201;

    // 0x140b72180: mov r12, rbx
    r12 = v12121;

    // 0x140b72183: shr r12, 0x20
    r12 = t202;

    // 0x140b72187: shr r12, cl
    r12 = t203;

    // 0x140b7218a: xor r12, rbx
    r12 = t204;

    // 0x140b7218d: imul r12, r8
    r12 = t205;

    // 0x140b72191: xor r12, rax
    r12 = t206;

    // 0x140b7219e: xor rcx, r12
    rcx = t207;

    // 0x140b721a1: mov r13, qword ptr [rbp - 0x88]
    r13 = v2892;

    // 0x140b721b2: imul r14, rsi
    r14 = v11982;

    // 0x140b721b6: or rcx, r9
    rcx = t208;

    // 0x140b721c3: mov rsi, qword ptr [rbp - 0x190]
    rsi = v9941;

    // 0x140b721ca: mov r11, qword ptr [rcx + rsi]
    r11 = v9855;

    // 0x140b721ce: sete bl
    rbx = t209;

    // 0x140b721db: mov r9, rdx
    r9 = v11992;

    // 0x140b721de: mov rsi, rdx
    rsi = v11992;

    // 0x140b721e1: xor r9, r8
    r9 = t210;

    // 0x140b721e4: imul r9, r8
    r9 = t211;

    // 0x140b721e8: mov rcx, r9
    rcx = v12231;

    // 0x140b721eb: shr rcx, 0x3c
    rcx = t212;

    // 0x140b721ef: mov r12, r9
    r12 = v12231;

    // 0x140b721f2: shr r12, 0x20
    r12 = t213;

    // 0x140b721f6: shr r12, cl
    r12 = t214;

    // 0x140b72203: mov rdx, qword ptr [rbp - 0x188]
    rdx = v10125;

    // 0x140b7220a: mov r10, qword ptr [rbp - 0x180]
    r10 = v10492;

    // 0x140b72215: and bl, r13b
    rbx = t215;

    // 0x140b72218: xor r12, r9
    r12 = t216;

    // 0x140b7221b: imul r12, r8
    r12 = t217;

    // 0x140b7221f: xor r12, rax
    r12 = t218;

    // 0x140b72234: sete dl
    rdx = t219;

    // 0x140b72237: movzx ecx, bl
    rcx = t220;

    // 0x140b7223a: and edx, ecx
    rdx = t221;

    // 0x140b72246: mov r9, rsi
    r9 = v12222;

    // 0x140b72249: xor r9, r8
    r9 = t222;

    // 0x140b7224c: imul r9, r8
    r9 = t223;

    // 0x140b72250: mov rcx, r9
    rcx = v12339;

    // 0x140b72253: shr rcx, 0x3c
    rcx = t224;

    // 0x140b72257: mov rsi, r9
    rsi = v12339;

    // 0x140b7225a: shr rsi, 0x20
    rsi = t225;

    // 0x140b7225e: shr rsi, cl
    rsi = t226;

    // 0x140b72261: xor rsi, r9
    rsi = t227;

    // 0x140b72264: imul rsi, r8
    rsi = t228;

    // 0x140b72268: xor rsi, rax
    rsi = t229;

    // 0x140b72272: mov rax, rsi
    rax = v12379;

    // 0x140b72275: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11252;

    // 0x140b72279: sub rax, rcx
    rax = t230;

    // 0x140b7227c: sub rax, r15
    rax = t231;

    // 0x140b7227f: sub rax, qword ptr [rbp - 0x118]
    rax = v12409;

    // 0x140b72286: sub rax, rdi
    rax = v12417;

    // 0x140b72289: sub rax, r14
    rax = t232;

    // 0x140b72296: add rsi, rax
    rsi = t233;

    // 0x140b72299: mov rax, rcx
    rax = v12399;

    // 0x140b722aa: add rax, rdi
    rax = v12461;

    // 0x140b722b0: mov rcx, rax
    rcx = v12477;

    // 0x140b722c0: mov rdi, rax
    rdi = v12489;

    // 0x140b722c3: mov r14, qword ptr [rbp - 0x58]
    r14 = v2824;

    // 0x140b722d0: mov rax, qword ptr [rbp - 0x70]
    rax = v8783;

    // 0x140b722db: imul rsi, rdx
    rsi = t234;

    // 0x140b722df: add rdi, rsi
    rdi = t235;

    // 0x140b722e9: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3075;

    // 0x140b722f0: sub rcx, rax
    rcx = v12561;

    // 0x140b722f3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10856;

    // 0x140b722f7: or rdi, qword ptr [rbp - 0x30]
    rdi = v7669;

    // 0x140b722ff: mov r12, qword ptr [rbp - 0x40]
    r12 = v11329;

    // 0x140b72303: or r12, qword ptr [rbp - 0x78]
    r12 = v12591;

    // 0x140b72311: imul rcx, r12
    rcx = v12563;

    // 0x140b7231c: add rcx, rax
    rcx = v12618;

    // 0x140b7231f: sub r11, rcx
    r11 = t236;

    // 0x140b72327: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3101;

    // 0x140b7232e: mov rax, rbx
    rax = v12653;

    // 0x140b72331: sub rax, rcx
    rax = t237;

    // 0x140b72334: add rcx, r11
    rcx = v12633;

    // 0x140b72337: sub rax, r11
    rax = v12657;

    // 0x140b7233a: or rdx, qword ptr [rbp - 0x60]
    rdx = t238;

    // 0x140b72342: imul rax, rdx
    rax = t239;

    // 0x140b72346: add rax, rcx
    rax = t240;

    // 0x140b72375: mov rcx, rbx
    rcx = v12653;

    // 0x140b7237c: mov rax, rbx
    rax = v12653;

    // 0x140b723bf: mov rsi, rbx
    rsi = v12653;

    // 0x140b72449: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3005;

    // 0x140b7245e: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3088;

    // 0x140b72465: sub rsi, r9
    rsi = t241;

    // 0x140b72468: imul r12, rsi
    r12 = v13136;

    // 0x140b72472: sub rcx, r12
    rcx = t242;

    // 0x140b72475: mov rdx, rsi
    rdx = v13136;

    // 0x140b7247b: lea rax, [r12 + r9]
    rax = t243;

    // 0x140b7247f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11950;

    // 0x140b72487: add rax, rcx
    rax = v13181;

    // 0x140b7248a: sub rdx, rcx
    rdx = v13173;

    // 0x140b7248d: mov r8, qword ptr [rbp - 0x50]
    r8 = v12681;

    // 0x140b72495: add rdx, rax
    rdx = v13189;

    // 0x140b72498: mov r12, rdx
    r12 = v13211;

    // 0x140b7249b: mov rax, qword ptr [rbp - 0x208]
    rax = v3533;

    // 0x140b724be: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5185;

    // 0x140b724c7: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v5863;

    // 0x140b724d1: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v6079;

    // 0x140b724e1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6869;

    // 0x140b724eb: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7076;

    // 0x140b724fb: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v8296;

    // 0x140b72505: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v8501;

    // 0x140b72515: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9508;

    // 0x140b7251f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9687;

    // 0x140b7253c: imul r13, qword ptr [rbp - 0xd8]
    r13 = t244;

    // 0x140b7254d: or rax, r8
    rax = v13205;

    // 0x140b72550: imul r13, rax
    r13 = t245;

    // 0x140b72554: add r13, qword ptr [rbp - 0x38]
    r13 = t246;

    // 0x140b72574: imul rax, qword ptr [rbp - 0x170]
    rax = t247;

    // 0x140b7257c: mov rsi, qword ptr [rbp - 0x228]
    rsi = v3127;

    // 0x140b72583: sub rax, rsi
    rax = t248;

    // 0x140b72586: add rcx, rax
    rcx = v13428;

    // 0x140b72589: imul rcx, qword ptr [rbp - 0x40]
    rcx = v13436;

    // 0x140b7258e: add rsi, rcx
    rsi = t249;

    // 0x140b7259b: mov rax, qword ptr [rbp - 0x200]
    rax = v4726;

    // 0x140b725a2: imul rdx, rax
    rdx = t250;

    // 0x140b725a6: sub rdx, rsi
    rdx = t251;

    // 0x140b725ae: sub rax, rsi
    rax = t252;

    // 0x140b725b1: add rsi, rdx
    rsi = v13448;

    // 0x140b725b4: sub rax, rdx
    rax = v13476;

    // 0x140b725b7: add rdx, rcx
    rdx = v13444;

    // 0x140b725be: add rsi, rax
    rsi = v13484;

    // 0x140b725c1: add rdx, rax
    rdx = v13500;

    // 0x140b725c4: neg rdx
    rdx = t253;

    // 0x140b725c7: imul rdx, r8
    rdx = t254;

    // 0x140b725cb: add rdx, rsi
    rdx = t255;

    // 0x140b725ce: mov r9, qword ptr [rbp - 0x70]
    r9 = v8783;

    // 0x140b725d8: mov rsi, r9
    rsi = v13548;

    // 0x140b72622: or r9, rcx
    r9 = v13664;

    // 0x140b72656: mov rbx, qword ptr [rbp - 0x238]
    rbx = v2673;

    // 0x140b7265d: mov r8, qword ptr [rbp - 0x88]
    r8 = v12542;

    // 0x140b72667: mov r8, qword ptr [rbp - 0xa8]
    r8 = v12703;

    // 0x140b7269a: or r9, rcx
    r9 = v13873;

    // 0x140b726a7: mov rax, qword ptr [rbp - 0x240]
    rax = v3166;

    // 0x140b726ae: imul rdx, rax
    rdx = t256;

    // 0x140b726b2: sub rax, r9
    rax = v13889;

    // 0x140b726b5: mov rcx, rax
    rcx = v13895;

    // 0x140b726b8: mov r15, qword ptr [rbp - 0x20]
    r15 = v12573;

    // 0x140b726bc: imul rcx, r15
    rcx = v13903;

    // 0x140b726c0: add r9, rcx
    r9 = v13907;

    // 0x140b726c3: sub rdx, r9
    rdx = t257;

    // 0x140b726c6: mov r12, qword ptr [rbp - 0x40]
    r12 = v11329;

    // 0x140b726ca: imul rdx, r12
    rdx = v13919;

    // 0x140b726ce: add rcx, rdx
    rcx = t258;

    // 0x140b726d1: sub rax, rcx
    rax = t259;

    // 0x140b726d4: mov r8, qword ptr [rbp - 0x58]
    r8 = v2824;

    // 0x140b726e1: mov rsi, qword ptr [rbp - 0x150]
    rsi = v13115;

    // 0x140b726eb: sub rsi, r9
    rsi = t260;

    // 0x140b726ee: lea rcx, [r9 + rdx]
    rcx = t261;

    // 0x140b726f2: sub rsi, rdx
    rsi = t262;

    // 0x140b726f5: mov rdx, rax
    rdx = v13941;

    // 0x140b726f8: mov r9, qword ptr [rbp - 0x78]
    r9 = v11765;

    // 0x140b72700: add rcx, rdx
    rcx = v13985;

    // 0x140b72703: sub rsi, rdx
    rsi = v13987;

    // 0x140b72706: sub rax, rdx
    rax = v13941;

    // 0x140b72709: mov r10, qword ptr [rbp - 0x18]
    r10 = v11950;

    // 0x140b72711: add rcx, rsi
    rcx = v14003;

    // 0x140b72714: sub rax, rsi
    rax = v14019;

    // 0x140b72717: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12681;

    // 0x140b7271b: imul rax, rsi
    rax = t263;

    // 0x140b7271f: add rax, rcx
    rax = t264;

    // 0x140b72730: mov rax, qword ptr [rbp - 0x168]
    rax = v2848;

    // 0x140b7273a: add rax, qword ptr [rbp - 0x158]
    rax = v3237;

    // 0x140b72741: mov rcx, rax
    rcx = v14085;

    // 0x140b72752: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x140b72759: sub rax, rdx
    rax = v14097;

    // 0x140b7276e: sub rcx, rax
    rcx = v14117;

    // 0x140b72771: sub r11, rdx
    r11 = v13105;

    // 0x140b72774: sub r11, rax
    r11 = v14129;

    // 0x140b72777: add rax, rdx
    rax = v14101;

    // 0x140b7277e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10426;

    // 0x140b72785: sub rdx, rax
    rdx = v14157;

    // 0x140b72788: add rax, rcx
    rax = v14153;

    // 0x140b7278b: sub r11, rcx
    r11 = v14137;

    // 0x140b7278e: sub rdx, rcx
    rdx = v14159;

    // 0x140b72795: add rax, r11
    rax = v14191;

    // 0x140b72798: sub rdx, r11
    rdx = v14183;

    // 0x140b7279b: imul rdx, rsi
    rdx = t265;

    // 0x140b7279f: add rdx, rax
    rdx = v14211;

    // 0x140b727a9: mov rdx, rbx
    rdx = v13786;

    // 0x140b727b9: mov rbx, qword ptr [rbp - 0x170]
    rbx = v2805;

    // 0x140b727c0: sub rbx, rax
    rbx = t266;

    // 0x140b727cd: add rbx, rcx
    rbx = t267;

    // 0x140b727d0: imul r15, rbx
    r15 = v14257;

    // 0x140b727d4: mov r8, qword ptr [rbp - 0x90]
    r8 = v2809;

    // 0x140b727db: sub r8, r15
    r8 = t268;

    // 0x140b727de: sub r8, rax
    r8 = t269;

    // 0x140b727e1: add r8, rcx
    r8 = t270;

    // 0x140b727e4: sub rbx, r15
    rbx = t271;

    // 0x140b727e7: add r15, rax
    r15 = t272;

    // 0x140b727f4: mov r14, qword ptr [rbp - 0x28]
    r14 = v10856;

    // 0x140b72806: add rax, r11
    rax = v14319;

    // 0x140b72809: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7669;

    // 0x140b7280d: imul rax, rdi
    rax = v14321;

    // 0x140b72825: imul rax, r12
    rax = v14356;

    // 0x140b72844: sub r11, r13
    r11 = v14379;

    // 0x140b72858: sub r11, r12
    r11 = v14401;

    // 0x140b72868: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12181;

    // 0x140b7286c: imul r9, rsi
    r9 = v14433;

    // 0x140b72870: or rsi, rdi
    rsi = v14441;

    // 0x140b72873: or rsi, qword ptr [rbp - 0x68]
    rsi = t273;

    // 0x140b72877: mov rdi, qword ptr [rbp - 0x140]
    rdi = v12593;

    // 0x140b7287e: or rsi, rdi
    rsi = t274;

    // 0x140b72881: or rdi, r10
    rdi = v14461;

    // 0x140b72884: imul r8, rdi
    r8 = v14287;

    // 0x140b72888: sub rbx, r8
    rbx = t275;

    // 0x140b7288b: add r15, r8
    r15 = t276;

    // 0x140b72898: add r8, r15
    r8 = t277;

    // 0x140b7289b: mov r15, qword ptr [rbp - 0x50]
    r15 = v12681;

    // 0x140b7289f: imul rbx, r15
    rbx = t278;

    // 0x140b728a3: add r8, rbx
    r8 = t279;

    // 0x140b728b7: mov rbx, qword ptr [rbp - 0x248]
    rbx = v3192;

    // 0x140b728be: imul r8, rbx
    r8 = t280;

    // 0x140b728c2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13076;

    // 0x140b728c9: sub rbx, rcx
    rbx = t281;

    // 0x140b728cc: mov rax, qword ptr [rbp - 0x20]
    rax = v12573;

    // 0x140b728d0: imul rax, rbx
    rax = v14542;

    // 0x140b728d4: sub r8, rcx
    r8 = t282;

    // 0x140b728d7: sub r8, rax
    r8 = t283;

    // 0x140b728da: imul r8, rdi
    r8 = v14564;

    // 0x140b728de: lea rdi, [rax + rcx]
    rdi = t284;

    // 0x140b728e2: sub rbx, rax
    rbx = t285;

    // 0x140b728e5: add rdi, r8
    rdi = t286;

    // 0x140b728e8: sub rbx, r8
    rbx = t287;

    // 0x140b728eb: imul rbx, r15
    rbx = t288;

    // 0x140b728ef: add rbx, rdi
    rbx = t289;

    // 0x140b728f9: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3205;

    // 0x140b72900: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x140b72907: sub rdi, rax
    rdi = v14625;

    // 0x140b7290a: mov rbx, r14
    rbx = v14313;

    // 0x140b7290d: or rsi, r14
    rsi = v14463;

    // 0x140b72910: or rsi, r10
    rsi = v14639;

    // 0x140b72913: imul rsi, rdi
    rsi = t290;

    // 0x140b72917: add rsi, rax
    rsi = v14653;

    // 0x140b72921: mov rdi, qword ptr [rbp - 0x250]
    rdi = v3218;

    // 0x140b72928: mov rsi, rdi
    rsi = v14676;

    // 0x140b72932: and rdi, rax
    rdi = t291;

    // 0x140b72935: mov r8, rdi
    r8 = v14682;

    // 0x140b72938: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2824;

    // 0x140b72944: or rdi, r8
    rdi = t292;

    // 0x140b72947: mov r8, qword ptr [rbp - 0x48]
    r8 = v8938;

    // 0x140b7294b: sub rsi, r8
    rsi = v14678;

    // 0x140b7294e: mov r14, qword ptr [rbp - 0x120]
    r14 = v12611;

    // 0x140b72955: imul r14, rsi
    r14 = v14711;

    // 0x140b72959: sub rdi, r8
    rdi = v14702;

    // 0x140b7295c: sub rdi, r14
    rdi = t293;

    // 0x140b72963: add r8, r14
    r8 = v14721;

    // 0x140b72966: sub rsi, r14
    rsi = t294;

    // 0x140b72969: add r8, rdi
    r8 = v14745;

    // 0x140b7296c: sub rsi, rdi
    rsi = v14753;

    // 0x140b7296f: imul rsi, r15
    rsi = t295;

    // 0x140b72973: add rsi, r8
    rsi = t296;

    // 0x140b72987: mov r14, qword ptr [rbp - 0x128]
    r14 = v10927;

    // 0x140b72991: imul rsi, qword ptr [rbp - 0x40]
    rsi = v14804;

    // 0x140b7299a: mov r10, qword ptr [rbp - 0x138]
    r10 = v11311;

    // 0x140b729b6: mov r10, qword ptr [rbp - 0x130]
    r10 = v12379;

    // 0x140b729bd: sub r10, rdi
    r10 = t297;

    // 0x140b729c0: sub r10, r8
    r10 = v14844;

    // 0x140b729cd: add rdi, r10
    rdi = t298;

    // 0x140b729da: add r14, r8
    r14 = v14878;

    // 0x140b729ea: mov r8, qword ptr [rbp - 0x68]
    r8 = v12321;

    // 0x140b729ee: imul rdi, r8
    rdi = t299;

    // 0x140b729f2: add rsi, rdi
    rsi = t300;

    // 0x140b72a1a: imul rdi, r8
    rdi = t301;

    // 0x140b72a1e: add rsi, qword ptr [rbp - 0xe0]
    rsi = v3153;

    // 0x140b72a30: add rsi, r13
    rsi = v14973;

    // 0x140b72a33: add rsi, r12
    rsi = v14981;

    // 0x140b72a39: add rsi, rdi
    rsi = t302;

    // 0x140b72a46: add rax, rsi
    rax = t303;

    // 0x140b72a49: add rax, qword ptr [rbp - 0x88]
    rax = t304;

    // 0x140b72a50: mov r12, rdx
    r12 = v14234;

    // 0x140b72a5a: pop rbp
    rbp = v2057;

    // 0x140454c29: mov rsp, r12
    rsp = v15031;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13801;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13219;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13406;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13540;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14055;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14215;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14513;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14606;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14657;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14781;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140454c39: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x14039f487: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427f8ec7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427f8ed8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b70506: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b70519: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140b70536: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t389;
    *(uint8_t*)0x7fff001fecc6 = t390;
    *(uint8_t*)0x7fff001fecc5 = t391;
    *(uint8_t*)0x7fff001fecc4 = t392;
    *(uint8_t*)0x7fff001fecc3 = t393;
    *(uint8_t*)0x7fff001fecc2 = t394;
    *(uint8_t*)0x7fff001fecc1 = t395;
    *(uint64_t*)0x7fff001fecc0 = v2805;

    // 0x140b70545: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xd4;
    *(uint8_t*)0x7fff001fedde = 0xc;
    *(uint8_t*)0x7fff001feddd = 0xef;
    *(uint8_t*)0x7fff001feddc = 0x54;
    *(uint8_t*)0x7fff001feddb = 0x2d;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0xa1;
    *(uint64_t*)0x7fff001fedd8 = v2824;

    // 0x140b7058e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x258d627f3d7e7160;

    // 0x140b70595: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2892;

    // 0x140b705a9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x99d5c72e51c63e92;

    // 0x140b705b0: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2922;

    // 0x140b705be: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x99d5c72e51c63e91;

    // 0x140b705c4: mov byte ptr [rbp - 9], cl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x140b705d8: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2871;

    // 0x140b70607: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3005;

    // 0x140b70611: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3024;

    // 0x140b70620: mov qword ptr [rbp - 0x238], r12
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xee;
    *(uint64_t*)0x7fff001febf8 = v2673;

    // 0x140b7062b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x4d;
    *(uint8_t*)0x7fff001fecbe = 0x5b;
    *(uint8_t*)0x7fff001fecbd = 0x21;
    *(uint8_t*)0x7fff001fecbc = 0xad;
    *(uint8_t*)0x7fff001fecbb = 0xe5;
    *(uint8_t*)0x7fff001fecba = 0xc8;
    *(uint8_t*)0x7fff001fecb9 = 0x2d;
    *(uint64_t*)0x7fff001fecb8 = v3062;

    // 0x140b70637: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t396;
    *(uint8_t*)0x7fff001fecf6 = t397;
    *(uint8_t*)0x7fff001fecf5 = t398;
    *(uint8_t*)0x7fff001fecf4 = t399;
    *(uint8_t*)0x7fff001fecf3 = t400;
    *(uint8_t*)0x7fff001fecf2 = t401;
    *(uint8_t*)0x7fff001fecf1 = t402;
    *(uint64_t*)0x7fff001fecf0 = v3075;

    // 0x140b70643: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t403;
    *(uint8_t*)0x7fff001fec16 = t404;
    *(uint8_t*)0x7fff001fec15 = t405;
    *(uint8_t*)0x7fff001fec14 = t406;
    *(uint8_t*)0x7fff001fec13 = t407;
    *(uint8_t*)0x7fff001fec12 = t408;
    *(uint8_t*)0x7fff001fec11 = t409;
    *(uint64_t*)0x7fff001fec10 = v3088;

    // 0x140b7064f: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3101;

    // 0x140b7065b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t410;
    *(uint8_t*)0x7fff001fed5e = t411;
    *(uint8_t*)0x7fff001fed5d = t412;
    *(uint8_t*)0x7fff001fed5c = t413;
    *(uint8_t*)0x7fff001fed5b = t414;
    *(uint8_t*)0x7fff001fed5a = t415;
    *(uint8_t*)0x7fff001fed59 = t416;
    *(uint64_t*)0x7fff001fed58 = v3114;

    // 0x140b7066a: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t417;
    *(uint8_t*)0x7fff001fec0e = t418;
    *(uint8_t*)0x7fff001fec0d = t419;
    *(uint8_t*)0x7fff001fec0c = t420;
    *(uint8_t*)0x7fff001fec0b = t421;
    *(uint8_t*)0x7fff001fec0a = t422;
    *(uint8_t*)0x7fff001fec09 = t423;
    *(uint64_t*)0x7fff001fec08 = v3127;

    // 0x140b70679: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3140;

    // 0x140b70688: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3153;

    // 0x140b70697: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t424;
    *(uint8_t*)0x7fff001febf6 = t425;
    *(uint8_t*)0x7fff001febf5 = t426;
    *(uint8_t*)0x7fff001febf4 = t427;
    *(uint8_t*)0x7fff001febf3 = t428;
    *(uint8_t*)0x7fff001febf2 = t429;
    *(uint8_t*)0x7fff001febf1 = t430;
    *(uint64_t*)0x7fff001febf0 = v3166;

    // 0x140b706a6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t431;
    *(uint8_t*)0x7fff001fed0e = t432;
    *(uint8_t*)0x7fff001fed0d = t433;
    *(uint8_t*)0x7fff001fed0c = t434;
    *(uint8_t*)0x7fff001fed0b = t435;
    *(uint8_t*)0x7fff001fed0a = t436;
    *(uint8_t*)0x7fff001fed09 = t437;
    *(uint64_t*)0x7fff001fed08 = v3179;

    // 0x140b706b5: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t438;
    *(uint8_t*)0x7fff001febee = t439;
    *(uint8_t*)0x7fff001febed = t440;
    *(uint8_t*)0x7fff001febec = t441;
    *(uint8_t*)0x7fff001febeb = t442;
    *(uint8_t*)0x7fff001febea = t443;
    *(uint8_t*)0x7fff001febe9 = t444;
    *(uint64_t*)0x7fff001febe8 = v3192;

    // 0x140b706c4: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t445;
    *(uint8_t*)0x7fff001fecd6 = t446;
    *(uint8_t*)0x7fff001fecd5 = t447;
    *(uint8_t*)0x7fff001fecd4 = t448;
    *(uint8_t*)0x7fff001fecd3 = t449;
    *(uint8_t*)0x7fff001fecd2 = t450;
    *(uint8_t*)0x7fff001fecd1 = t451;
    *(uint64_t*)0x7fff001fecd0 = v3205;

    // 0x140b706d3: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t452;
    *(uint8_t*)0x7fff001febe6 = t453;
    *(uint8_t*)0x7fff001febe5 = t454;
    *(uint8_t*)0x7fff001febe4 = t455;
    *(uint8_t*)0x7fff001febe3 = t456;
    *(uint8_t*)0x7fff001febe2 = t457;
    *(uint8_t*)0x7fff001febe1 = t458;
    *(uint64_t*)0x7fff001febe0 = v3218;

    // 0x140b70774: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0xc0;
    *(uint8_t*)0x7fff001fec26 = 0xd2;
    *(uint8_t*)0x7fff001fec25 = 0x4b;
    *(uint8_t*)0x7fff001fec24 = 0x48;
    *(uint8_t*)0x7fff001fec23 = 0x22;
    *(uint8_t*)0x7fff001fec22 = 0x39;
    *(uint8_t*)0x7fff001fec21 = 0x30;
    *(uint64_t*)0x7fff001fec20 = v3388;

    // 0x140b70785: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v3324;

    // 0x140b70799: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0xad;
    *(uint8_t*)0x7fff001fec1e = 0x3f;
    *(uint8_t*)0x7fff001fec1d = 0x4a;
    *(uint8_t*)0x7fff001fec1c = 0xd6;
    *(uint8_t*)0x7fff001fec1b = 0x83;
    *(uint8_t*)0x7fff001fec1a = 0xf9;
    *(uint8_t*)0x7fff001fec19 = 0x2d;
    *(uint64_t*)0x7fff001fec18 = v3439;

    // 0x140b707e4: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0xdb;
    *(uint8_t*)0x7fff001fec2e = 0x7d;
    *(uint8_t*)0x7fff001fec2d = 0xe;
    *(uint8_t*)0x7fff001fec2c = 0x5;
    *(uint8_t*)0x7fff001fec2b = 0xe;
    *(uint8_t*)0x7fff001fec2a = 0x62;
    *(uint8_t*)0x7fff001fec29 = 0x35;
    *(uint64_t*)0x7fff001fec28 = v3533;

    // 0x140b707f5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3555;

    // 0x140b70806: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3237;

    // 0x140b7086d: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2848;

    // 0x140b7088c: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0xffffffff;

    // 0x140b708a9: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3758;

    // 0x140b708b7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3810;

    // 0x140b708da: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3861;

    // 0x140b708eb: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3882;

    // 0x140b708f8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3902;

    // 0x140b70908: lea edx, [r10 + rcx]
    *(bytes<0>*)<sym> = t459;

    // 0x140b7090c: and edx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x140b7090e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v3939;

    // 0x140b70912: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t459;

    // 0x140b70916: add r8d, 0x20
    *(bytes<0>*)<sym> = t468;

    // 0x140b7091a: and r8d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x140b70920: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t470;
    *(uint8_t*)0x7fff001feda6 = t471;
    *(uint8_t*)0x7fff001feda5 = t472;
    *(uint8_t*)0x7fff001feda4 = t473;
    *(uint8_t*)0x7fff001feda3 = t474;
    *(uint8_t*)0x7fff001feda2 = t475;
    *(uint8_t*)0x7fff001feda1 = t476;
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x140b70937: cmp ebx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x140b70940: add ebx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x140b70945: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v4036;

    // 0x140b7094f: and eax, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x140b70952: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t487;
    *(uint8_t*)0x7fff001fed7a = t488;
    *(uint8_t*)0x7fff001fed79 = t489;
    *(uint32_t*)0x7fff001fed78 = v4051;

    // 0x140b7095d: cmp r8d, edx
    *(bytes<0>*)<sym> = t490;

    // 0x140b70966: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t491;
    *(uint8_t*)0x7fff001fed2e = t492;
    *(uint8_t*)0x7fff001fed2d = t493;
    *(uint8_t*)0x7fff001fed2c = t494;
    *(uint8_t*)0x7fff001fed2b = t483;
    *(uint8_t*)0x7fff001fed2a = t484;
    *(uint8_t*)0x7fff001fed29 = t485;
    *(uint64_t*)0x7fff001fed28 = v4028;

    // 0x140b7096d: adc r10d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x140b70970: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4001;

    // 0x140b70981: and ebx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x140b70993: cmp ecx, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x140b7099b: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t486;

    // 0x140b709a4: and ecx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x140b709a6: or ecx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x140b709e9: cmp qword ptr [rbp - 0x38], rax
    *(bytes<0>*)<sym> = v3810;

    // 0x140b709f1: cmp qword ptr [rbp - 0x70], rax
    *(bytes<0>*)<sym> = v3902;

    // 0x140b709f8: add r13d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x140b709fb: cmp ebx, r11d
    *(bytes<0>*)<sym> = t501;

    // 0x140b70a06: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = t502;
    *(uint8_t*)0x7fff001fedb6 = t503;
    *(uint8_t*)0x7fff001fedb5 = t504;
    *(uint8_t*)0x7fff001fedb4 = t505;
    *(uint32_t*)0x7fff001fedb4 = v4187;

    // 0x140b70a09: movzx eax, ax
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x140b70a63: mov ecx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x140b70a6a: and ecx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x140b70a6c: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t510;
    *(uint8_t*)0x7fff001fedca = t511;
    *(uint8_t*)0x7fff001fedc9 = t512;
    *(uint32_t*)0x7fff001fedc8 = v4447;

    // 0x140b70a6f: lea ecx, [rsi + 0x20]
    *(bytes<0>*)<sym> = t513;

    // 0x140b70a72: and ecx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x140b70a7a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t515;
    *(uint8_t*)0x7fff001fedfe = t516;
    *(uint8_t*)0x7fff001fedfd = t517;
    *(uint8_t*)0x7fff001fedfc = t518;
    *(uint8_t*)0x7fff001fedfb = t519;
    *(uint8_t*)0x7fff001fedfa = t520;
    *(uint8_t*)0x7fff001fedf9 = t521;
    *(uint64_t*)0x7fff001fedf8 = v4438;

    // 0x140b70a82: mov esi, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x140b70a85: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t523;
    *(uint8_t*)0x7fff001fee0e = t524;
    *(uint8_t*)0x7fff001fee0d = t525;
    *(uint8_t*)0x7fff001fee0c = t526;
    *(uint8_t*)0x7fff001fee0b = t527;
    *(uint8_t*)0x7fff001fee0a = t528;
    *(uint8_t*)0x7fff001fee09 = t529;
    *(uint64_t*)0x7fff001fee08 = v4488;

    // 0x140b70a89: and esi, edi
    *(bytes<0>*)<sym> = t530;

    // 0x140b70a8b: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = t531;
    *(uint8_t*)0x7fff001fedc2 = t532;
    *(uint8_t*)0x7fff001fedc1 = t533;
    *(uint32_t*)0x7fff001fedc0 = v4509;

    // 0x140b70a90: cmp ecx, 0x20
    *(bytes<0>*)<sym> = t534;

    // 0x140b70a97: lea edi, [rsi + r8]
    *(bytes<0>*)<sym> = t535;

    // 0x140b70aaf: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t536;
    *(uint8_t*)0x7fff001fee1e = t537;
    *(uint8_t*)0x7fff001fee1d = t538;
    *(uint8_t*)0x7fff001fee1c = t539;
    *(uint8_t*)0x7fff001fee1b = t540;
    *(uint8_t*)0x7fff001fee1a = t541;
    *(uint8_t*)0x7fff001fee19 = t542;
    *(uint64_t*)0x7fff001fee18 = v4562;

    // 0x140b70ab6: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t543;

    // 0x140b70ac0: and r8d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x140b70ac3: add r8d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x140b70b00: add ecx, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x140b70b02: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint8_t*)0x7fff001fedd3 = t551;
    *(uint8_t*)0x7fff001fedd2 = t552;
    *(uint8_t*)0x7fff001fedd1 = t553;
    *(uint64_t*)0x7fff001fedd0 = v4693;

    // 0x140b70b3e: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140b70b45: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70bd6: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4868;

    // 0x140b70c02: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v4962;

    // 0x140b70c55: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5153;

    // 0x140b70c67: mov qword ptr [rbp - 0x200], r11
    *(uint8_t*)0x7fff001fec37 = t554;
    *(uint8_t*)0x7fff001fec36 = t555;
    *(uint8_t*)0x7fff001fec35 = t556;
    *(uint8_t*)0x7fff001fec34 = t557;
    *(uint8_t*)0x7fff001fec33 = t558;
    *(uint8_t*)0x7fff001fec32 = t559;
    *(uint8_t*)0x7fff001fec31 = t560;
    *(uint64_t*)0x7fff001fec30 = v4726;

    // 0x140b70c78: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5185;

    // 0x140b70cd7: add esi, eax
    *(bytes<0>*)<sym> = t561;

    // 0x140b70cd9: add esi, 8
    *(bytes<0>*)<sym> = t562;

    // 0x140b70ce1: and esi, eax
    *(bytes<0>*)<sym> = t563;

    // 0x140b70ce5: cmp esi, 8
    *(bytes<0>*)<sym> = t564;

    // 0x140b70cec: lea r8d, [rdi + r10]
    *(bytes<0>*)<sym> = t565;

    // 0x140b70cfd: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t566;

    // 0x140b70d08: and r9d, edi
    *(bytes<0>*)<sym> = t567;

    // 0x140b70d0b: add r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t568;

    // 0x140b70d55: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70d5f: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70d94: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70dac: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70db6: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70e4a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70e54: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5863;

    // 0x140b70e6f: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5790;

    // 0x140b70ea2: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x43;
    *(uint8_t*)0x7fff001fec56 = 0x3b;
    *(uint8_t*)0x7fff001fec55 = 0xe2;
    *(uint8_t*)0x7fff001fec54 = 0x6c;
    *(uint8_t*)0x7fff001fec53 = 0x6c;
    *(uint8_t*)0x7fff001fec52 = 0xb0;
    *(uint8_t*)0x7fff001fec51 = 0x27;
    *(uint64_t*)0x7fff001fec50 = v5835;

    // 0x140b70eb5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70ebe: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5990;

    // 0x140b70ec5: sete byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x140b70f02: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b70f0d: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6079;

    // 0x140b70f14: sete byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x140b70f4b: add r8d, 8
    *(bytes<0>*)<sym> = t569;

    // 0x140b70f55: and r8d, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x140b70f58: cmp r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t571;

    // 0x140b70f60: adc r9d, 0
    *(bytes<0>*)<sym> = t572;

    // 0x140b70f6e: and ebx, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x140b70f77: cmp ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t574;

    // 0x140b70f7e: mov ebx, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x140b70f85: movzx r9d, bx
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x140b70fb5: add edx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x140b70fb7: add edx, 0x10
    *(bytes<0>*)<sym> = t579;

    // 0x140b70fba: and edx, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x140b70fbd: cmp edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t581;

    // 0x140b70fca: adc edx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t582;

    // 0x140b70fd9: and ebx, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x140b70fdc: cmp ebx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t584;

    // 0x140b70ff7: movzx edx, r13w
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x140b71008: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t587;
    *(uint8_t*)0x7fff001fee06 = t588;
    *(uint8_t*)0x7fff001fee05 = t589;
    *(uint8_t*)0x7fff001fee04 = t590;
    *(uint8_t*)0x7fff001fee03 = t591;
    *(uint8_t*)0x7fff001fee02 = t592;
    *(uint8_t*)0x7fff001fee01 = t593;
    *(uint64_t*)0x7fff001fee00 = v6419;

    // 0x140b7103f: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71048: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7107c: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71094: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7109d: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7112b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71134: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6869;

    // 0x140b7113b: sete byte ptr [rbp - 0x7c]
    *(uint8_t*)0x7fff001fedb4 = 0x1;

    // 0x140b7114c: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6732;

    // 0x140b71175: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0xe3;
    *(uint8_t*)0x7fff001fec86 = 0x1c;
    *(uint8_t*)0x7fff001fec85 = 0x36;
    *(uint8_t*)0x7fff001fec84 = 0x81;
    *(uint8_t*)0x7fff001fec83 = 0x4;
    *(uint8_t*)0x7fff001fec82 = 0x9c;
    *(uint8_t*)0x7fff001fec81 = 0xb2;
    *(uint64_t*)0x7fff001fec80 = v6850;

    // 0x140b7118b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71194: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6987;

    // 0x140b7119b: sete byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140b711d8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b711e3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7076;

    // 0x140b711ea: sete byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140b7120f: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v7109;

    // 0x140b71232: lea ebx, [rax + 0x10]
    *(bytes<0>*)<sym> = t594;

    // 0x140b7123a: and ebx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x140b7123e: cmp ebx, 0x10
    *(bytes<0>*)<sym> = t596;

    // 0x140b71248: add ecx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x140b71256: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t598;

    // 0x140b7125f: and edx, eax
    *(bytes<0>*)<sym> = t599;

    // 0x140b71261: add edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t600;

    // 0x140b7130f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x20;
    *(uint8_t*)0x7fff001fed4e = 0x8b;
    *(uint8_t*)0x7fff001fed4d = 0xbf;
    *(uint8_t*)0x7fff001fed4c = 0x51;
    *(uint8_t*)0x7fff001fed4b = 0xd3;
    *(uint8_t*)0x7fff001fed4a = 0xc3;
    *(uint8_t*)0x7fff001fed49 = 0x29;
    *(uint64_t*)0x7fff001fed48 = v7395;

    // 0x140b7134f: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7524;

    // 0x140b71360: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v7544;

    // 0x140b713b4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b713d6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7669;

    // 0x140b713e5: lea r14d, [rdx + rax]
    *(bytes<0>*)<sym> = t601;

    // 0x140b713e9: add r14d, 0x18
    *(bytes<0>*)<sym> = t602;

    // 0x140b713f5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7705;

    // 0x140b713fe: and r14d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x140b71403: cmp r14d, 0x18
    *(bytes<0>*)<sym> = t604;

    // 0x140b7140e: add edx, eax
    *(bytes<0>*)<sym> = t605;

    // 0x140b7141c: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t606;

    // 0x140b71425: and ecx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x140b71427: add ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t608;

    // 0x140b71448: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t609;
    *(uint8_t*)0x7fff001fed46 = t610;
    *(uint8_t*)0x7fff001fed45 = t611;
    *(uint8_t*)0x7fff001fed44 = t612;
    *(uint8_t*)0x7fff001fed43 = t613;
    *(uint8_t*)0x7fff001fed42 = t614;
    *(uint8_t*)0x7fff001fed41 = t615;
    *(uint64_t*)0x7fff001fed40 = v7832;

    // 0x140b71469: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7851;

    // 0x140b71489: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71494: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b714be: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b714c5: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b714d6: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71572: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71579: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8296;

    // 0x140b71594: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8170;

    // 0x140b715bd: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x2;
    *(uint8_t*)0x7fff001fec8e = 0xa4;
    *(uint8_t*)0x7fff001fec8d = 0xa0;
    *(uint8_t*)0x7fff001fec8c = 0x54;
    *(uint8_t*)0x7fff001fec8b = 0x69;
    *(uint8_t*)0x7fff001fec8a = 0xec;
    *(uint8_t*)0x7fff001fec89 = 0x13;
    *(uint64_t*)0x7fff001fec88 = v8219;

    // 0x140b715d0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b715d9: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8412;

    // 0x140b715e0: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140b7161d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71628: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8501;

    // 0x140b7162f: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140b71662: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v8532;

    // 0x140b716d3: add edx, 0x18
    *(bytes<0>*)<sym> = t616;

    // 0x140b716dc: and edx, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x140b716df: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t618;

    // 0x140b716e6: adc r8d, 0
    *(bytes<0>*)<sym> = t619;

    // 0x140b716f4: and edi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x140b716f7: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t621;

    // 0x140b71710: movzx edi, di
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x140b7177c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8942;

    // 0x140b717c6: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9013;

    // 0x140b717e7: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8783;

    // 0x140b717f2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8938;

    // 0x140b717fd: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71807: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71839: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71850: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7185f: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b718f4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b718fa: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9495;

    // 0x140b71904: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9508;

    // 0x140b71946: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7194f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9598;

    // 0x140b71993: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7199e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9687;

    // 0x140b719a5: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b71a2c: mov qword ptr [rdx + rdi], rax
    *(uint8_t*)0x7fff001fed9f = t624;
    *(uint8_t*)0x7fff001fed9e = t625;
    *(uint8_t*)0x7fff001fed9d = t626;
    *(uint8_t*)0x7fff001fed9c = t627;
    *(uint8_t*)0x7fff001fed9b = t628;
    *(uint8_t*)0x7fff001fed9a = t629;
    *(uint8_t*)0x7fff001fed99 = t630;
    *(uint64_t*)0x7fff001fed98 = v9855;

    // 0x140b71a6e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x73;
    *(uint8_t*)0x7fff001feca6 = 0xe7;
    *(uint8_t*)0x7fff001feca5 = 0xba;
    *(uint8_t*)0x7fff001feca4 = 0x99;
    *(uint8_t*)0x7fff001feca3 = 0x10;
    *(uint8_t*)0x7fff001feca2 = 0x54;
    *(uint8_t*)0x7fff001feca1 = 0x61;
    *(uint64_t*)0x7fff001feca0 = v9941;

    // 0x140b71b0e: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xf;
    *(uint8_t*)0x7fff001fecae = 0xf9;
    *(uint8_t*)0x7fff001fecad = 0x73;
    *(uint8_t*)0x7fff001fecac = 0xfe;
    *(uint8_t*)0x7fff001fecab = 0x3e;
    *(uint8_t*)0x7fff001fecaa = 0x3c;
    *(uint8_t*)0x7fff001feca9 = 0x9a;
    *(uint64_t*)0x7fff001feca8 = v10125;

    // 0x140b71bdd: cmp rdx, r14
    *(bytes<0>*)<sym> = v10365;

    // 0x140b71be0: adc r15d, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x140b71be6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b71bf3: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t632;
    *(uint8_t*)0x7fff001fed96 = t633;
    *(uint8_t*)0x7fff001fed95 = t634;
    *(uint8_t*)0x7fff001fed94 = t635;
    *(uint8_t*)0x7fff001fed93 = t636;
    *(uint8_t*)0x7fff001fed92 = t637;
    *(uint8_t*)0x7fff001fed91 = t638;
    *(uint64_t*)0x7fff001fed90 = v10426;

    // 0x140b71c28: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t639;
    *(uint8_t*)0x7fff001fecb6 = t640;
    *(uint8_t*)0x7fff001fecb5 = t641;
    *(uint8_t*)0x7fff001fecb4 = t642;
    *(uint8_t*)0x7fff001fecb3 = t643;
    *(uint8_t*)0x7fff001fecb2 = t644;
    *(uint8_t*)0x7fff001fecb1 = t645;
    *(uint64_t*)0x7fff001fecb0 = v10492;

    // 0x140b71d58: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5ddde36e11a65a21;

    // 0x140b71d68: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10856;

    // 0x140b71d9f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xb3;
    *(uint8_t*)0x7fff001fed0e = 0x96;
    *(uint8_t*)0x7fff001fed0d = 0x16;
    *(uint8_t*)0x7fff001fed0c = 0xe2;
    *(uint8_t*)0x7fff001fed0b = 0x2b;
    *(uint8_t*)0x7fff001fed0a = 0xc3;
    *(uint8_t*)0x7fff001fed09 = 0xe8;
    *(uint64_t*)0x7fff001fed08 = v10927;

    // 0x140b71ef1: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x33;
    *(uint8_t*)0x7fff001fecfe = 0xad;
    *(uint8_t*)0x7fff001fecfd = 0xdd;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0xa5;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0x78;
    *(uint64_t*)0x7fff001fecf8 = v11311;

    // 0x140b71efb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11329;

    // 0x140b71f09: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11252;

    // 0x140b72071: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11765;

    // 0x140b72079: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11783;

    // 0x140b72084: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11798;

    // 0x140b72098: cmp qword ptr [rbp - 0x120], 0
    *(bytes<0>*)<sym> = v5153;

    // 0x140b720de: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11950;

    // 0x140b721ae: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12181;

    // 0x140b72211: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = t646;
    *(uint8_t*)0x7fff001ff00e = t647;
    *(uint8_t*)0x7fff001ff00d = t648;
    *(uint8_t*)0x7fff001ff00c = t649;
    *(uint8_t*)0x7fff001ff00b = t650;
    *(uint8_t*)0x7fff001ff00a = t651;
    *(uint8_t*)0x7fff001ff009 = t652;
    *(uint64_t*)0x7fff001ff008 = v12264;

    // 0x140b7222c: cmp r12, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x140b72237: movzx ecx, bl
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x140b7223a: and edx, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x140b7226b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t657;
    *(uint8_t*)0x7fff001fed06 = t658;
    *(uint8_t*)0x7fff001fed05 = t659;
    *(uint8_t*)0x7fff001fed04 = t660;
    *(uint8_t*)0x7fff001fed03 = t661;
    *(uint8_t*)0x7fff001fed02 = t662;
    *(uint8_t*)0x7fff001fed01 = t663;
    *(uint64_t*)0x7fff001fed00 = v12379;

    // 0x140b722d7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t664;
    *(uint8_t*)0x7fff001fedce = t665;
    *(uint8_t*)0x7fff001fedcd = t666;
    *(uint8_t*)0x7fff001fedcc = t667;
    *(uint8_t*)0x7fff001fedcb = t668;
    *(uint8_t*)0x7fff001fedca = t669;
    *(uint8_t*)0x7fff001fedc9 = t670;
    *(uint64_t*)0x7fff001fedc8 = v12321;

    // 0x140b722e2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t671;
    *(uint8_t*)0x7fff001fedae = t672;
    *(uint8_t*)0x7fff001fedad = t673;
    *(uint8_t*)0x7fff001fedac = t674;
    *(uint8_t*)0x7fff001fedab = t675;
    *(uint8_t*)0x7fff001fedaa = t676;
    *(uint8_t*)0x7fff001feda9 = t677;
    *(uint64_t*)0x7fff001feda8 = v12542;

    // 0x140b722fb: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12573;

    // 0x140b72307: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12593;

    // 0x140b72315: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12611;

    // 0x140b7233e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t678;
    *(uint8_t*)0x7fff001fede6 = t679;
    *(uint8_t*)0x7fff001fede5 = t680;
    *(uint8_t*)0x7fff001fede4 = t681;
    *(uint8_t*)0x7fff001fede3 = t682;
    *(uint8_t*)0x7fff001fede2 = t683;
    *(uint8_t*)0x7fff001fede1 = t684;
    *(uint64_t*)0x7fff001fede0 = v12681;

    // 0x140b72349: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t685;
    *(uint8_t*)0x7fff001fed8e = t686;
    *(uint8_t*)0x7fff001fed8d = t687;
    *(uint8_t*)0x7fff001fed8c = t688;
    *(uint8_t*)0x7fff001fed8b = t689;
    *(uint8_t*)0x7fff001fed8a = t690;
    *(uint8_t*)0x7fff001fed89 = t691;
    *(uint64_t*)0x7fff001fed88 = v12703;

    // 0x140b7238b: cmp edi, edx
    *(bytes<0>*)<sym> = 0x400;

    // 0x140b72394: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x140b723d3: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x140b723e2: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x180000;

    // 0x140b723f2: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b72400: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b72428: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xcb;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0x6b;
    *(uint8_t*)0x7fff001fed74 = 0x3e;
    *(uint8_t*)0x7fff001fed73 = 0x75;
    *(uint8_t*)0x7fff001fed72 = 0x2c;
    *(uint8_t*)0x7fff001fed71 = 0xa9;
    *(uint64_t*)0x7fff001fed70 = v13076;

    // 0x140b72457: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xc1;
    *(uint8_t*)0x7fff001fece6 = 0x47;
    *(uint8_t*)0x7fff001fece5 = 0xd0;
    *(uint8_t*)0x7fff001fece4 = 0xfd;
    *(uint8_t*)0x7fff001fece3 = 0xb8;
    *(uint8_t*)0x7fff001fece2 = 0x10;
    *(uint8_t*)0x7fff001fece1 = 0x72;
    *(uint64_t*)0x7fff001fece0 = v13115;

    // 0x140b725f4: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b725fd: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x140b72627: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b72634: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b72644: test r15d, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x140b72653: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140b72664: mov qword ptr [rbx], r8
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v13788;

    // 0x140b7266e: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v13801;

    // 0x140b72672: mov qword ptr [rbx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t706;
    *(uint8_t*)0x7fff001fee76 = t707;
    *(uint8_t*)0x7fff001fee75 = t708;
    *(uint8_t*)0x7fff001fee74 = t709;
    *(uint8_t*)0x7fff001fee73 = t710;
    *(uint8_t*)0x7fff001fee72 = t711;
    *(uint8_t*)0x7fff001fee71 = t712;
    *(uint64_t*)0x7fff001fee70 = v13219;

    // 0x140b72676: mov qword ptr [rbx + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t713;
    *(uint8_t*)0x7fff001fee96 = t714;
    *(uint8_t*)0x7fff001fee95 = t715;
    *(uint8_t*)0x7fff001fee94 = t716;
    *(uint8_t*)0x7fff001fee93 = t717;
    *(uint8_t*)0x7fff001fee92 = t718;
    *(uint8_t*)0x7fff001fee91 = t719;
    *(uint64_t*)0x7fff001fee90 = v13406;

    // 0x140b7267e: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t720;
    *(uint8_t*)0x7fff001feece = t721;
    *(uint8_t*)0x7fff001feecd = t722;
    *(uint8_t*)0x7fff001feecc = t723;
    *(uint8_t*)0x7fff001feecb = t724;
    *(uint8_t*)0x7fff001feeca = t725;
    *(uint8_t*)0x7fff001feec9 = t726;
    *(uint64_t*)0x7fff001feec8 = v13540;

    // 0x140b72722: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t727;
    *(uint8_t*)0x7fff001fef2e = t728;
    *(uint8_t*)0x7fff001fef2d = t729;
    *(uint8_t*)0x7fff001fef2c = t730;
    *(uint8_t*)0x7fff001fef2b = t731;
    *(uint8_t*)0x7fff001fef2a = t732;
    *(uint8_t*)0x7fff001fef29 = t733;
    *(uint64_t*)0x7fff001fef28 = v14055;

    // 0x140b727a2: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t734;
    *(uint8_t*)0x7fff001fef36 = t735;
    *(uint8_t*)0x7fff001fef35 = t736;
    *(uint8_t*)0x7fff001fef34 = t737;
    *(uint8_t*)0x7fff001fef33 = t738;
    *(uint8_t*)0x7fff001fef32 = t739;
    *(uint8_t*)0x7fff001fef31 = t740;
    *(uint64_t*)0x7fff001fef30 = v14215;

    // 0x140b72811: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xf9;
    *(uint8_t*)0x7fff001fedfe = 0x60;
    *(uint8_t*)0x7fff001fedfd = 0xbf;
    *(uint8_t*)0x7fff001fedfc = 0xd7;
    *(uint8_t*)0x7fff001fedfb = 0xdd;
    *(uint8_t*)0x7fff001fedfa = 0xc5;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v14331;

    // 0x140b72829: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x14;
    *(uint8_t*)0x7fff001feda6 = 0xdc;
    *(uint8_t*)0x7fff001feda5 = 0xae;
    *(uint8_t*)0x7fff001feda4 = 0x16;
    *(uint8_t*)0x7fff001feda3 = 0x74;
    *(uint8_t*)0x7fff001feda2 = 0x66;
    *(uint8_t*)0x7fff001feda1 = 0xfb;
    *(uint64_t*)0x7fff001feda0 = v14364;

    // 0x140b728a6: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t741;
    *(uint8_t*)0x7fff001fef3e = t742;
    *(uint8_t*)0x7fff001fef3d = t743;
    *(uint8_t*)0x7fff001fef3c = t744;
    *(uint8_t*)0x7fff001fef3b = t745;
    *(uint8_t*)0x7fff001fef3a = t746;
    *(uint8_t*)0x7fff001fef39 = t747;
    *(uint64_t*)0x7fff001fef38 = v14513;

    // 0x140b728f2: mov qword ptr [rdx + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t748;
    *(uint8_t*)0x7fff001fef96 = t749;
    *(uint8_t*)0x7fff001fef95 = t750;
    *(uint8_t*)0x7fff001fef94 = t751;
    *(uint8_t*)0x7fff001fef93 = t752;
    *(uint8_t*)0x7fff001fef92 = t753;
    *(uint8_t*)0x7fff001fef91 = t754;
    *(uint64_t*)0x7fff001fef90 = v14606;

    // 0x140b7291a: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t755;
    *(uint8_t*)0x7fff001fef9e = t756;
    *(uint8_t*)0x7fff001fef9d = t757;
    *(uint8_t*)0x7fff001fef9c = t758;
    *(uint8_t*)0x7fff001fef9b = t759;
    *(uint8_t*)0x7fff001fef9a = t760;
    *(uint8_t*)0x7fff001fef99 = t761;
    *(uint64_t*)0x7fff001fef98 = v14657;

    // 0x140b72976: mov qword ptr [rdx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t762;
    *(uint8_t*)0x7fff001fefb6 = t763;
    *(uint8_t*)0x7fff001fefb5 = t764;
    *(uint8_t*)0x7fff001fefb4 = t765;
    *(uint8_t*)0x7fff001fefb3 = t766;
    *(uint8_t*)0x7fff001fefb2 = t767;
    *(uint8_t*)0x7fff001fefb1 = t768;
    *(uint64_t*)0x7fff001fefb0 = v14781;

    // 0x140b729f5: mov qword ptr [rdx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v14910;

    // 0x140454c2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x140454c31;

    // 0x140454c39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x140454c3d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;
```
