# Devirtualized pseudocode — chain driver_14049277e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049277e` |
| seed | `0x136a176b16633f3f` |
| insns_emulated | `4000` |
| expected_insns | `1620` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22676c7969751119` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1563 |
| raw mem_writes | 6149 |
| stmts after lifting | 3260 |
| constant-only writes before fold | 1830 |
| constant-only writes after fold  | 1830 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1139 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.66 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff370
   rcx = 0x190a52d9d45ee249
   rdx = 0x93fe3c40ac019c61
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x22676c796975111b
```

## CSE common sub-expressions

```
    t1 = (v2973 + v2403)
    t2 = zext<?>(v3247)
    t3 = zext<?>(v3252)
    t4 = zext<?>(v3306)
    t5 = zext<?>(v3360)
    t6 = (v3940 * v3169)
    t7 = zext<?>(v3946)
    t8 = zext<?>(v3949)
    t9 = zext<?>(v3957)
   t10 = zext<?>(v3960)
   t11 = (v3986 >> 0x17)
   t12 = zext<?>(v3995)
   t13 = zext<?>(v3998)
   t14 = concat(0x0, (((~(v4022) & ~(v4026)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v4030)
   t16 = (v4033 << 0x17)
   t17 = (v3961 | v4054)
   t18 = zext<?>(v4068)
   t19 = (v4085 >> 0x2e)
   t20 = zext<?>(v4094)
   t21 = concat(0x0, (((~(v4112) & ~(v4116)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v4132 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4136)
   t24 = zext<?>(v4144)
   t25 = zext<?>(v4152)
   t26 = (v4153 << 0x2e)
   t27 = (v4061 & v4168)
   t28 = (v4170 | v4161)
   t29 = (v4208 - v4177)
   t30 = (v4256 - v4177)
   t31 = (v4177 + v4222)
   t32 = (v4263 - v4222)
   t33 = (v4210 - v4222)
   t34 = (v4271 + v4297)
   t35 = (v4287 - v4297)
   t36 = zext<?>(v4455)
   t37 = zext<?>(v4458)
   t38 = concat(0x0, (((~(v4497) & ~(v4501)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4505)
   t40 = zext<?>(v4514)
   t41 = zext<?>(v4523)
   t42 = (v4515 << 0x17)
   t43 = (v4459 | v4531)
   t44 = zext<?>(v4554)
   t45 = concat(0x0, (((~(v4572) & ~(v4576)) == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v4592 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4596)
   t48 = zext<?>(v4604)
   t49 = zext<?>(v4612)
   t50 = (v4613 << 0x2e)
   t51 = (v4538 & v4628)
   t52 = (v4630 | v4621)
   t53 = (v5090 - v4637)
   t54 = (v6867 * v3169)
   t55 = (v6875 ^ v6873)
   t56 = (v6877 * v6873)
   t57 = (v6888 >> 0x3c)
   t58 = (v6897 >> 0x20)
   t59 = (v6899 >> (zext<64>(extract<7:0>(v6890)) & 0x3f))
   t60 = (v6906 ^ v6884)
   t61 = (v6936 * v6873)
   t62 = (v6949 ^ v6947)
   t63 = (v6953 * v6947)
   t64 = (v6964 >> 0x3c)
   t65 = (v6973 >> 0x20)
   t66 = (v6975 >> (zext<64>(extract<7:0>(v6966)) & 0x3f))
   t67 = (v6991 ^ v6989)
   t68 = (v6993 * v6989)
   t69 = (v7004 >> 0x3c)
   t70 = (v7013 >> 0x20)
   t71 = (v7015 >> (zext<64>(extract<7:0>(v7006)) & 0x3f))
   t72 = (v6982 ^ v6960)
   t73 = (v7029 * v6947)
   t74 = (v7022 ^ v7000)
   t75 = (v7040 * v6989)
   t76 = (v7036 ^ v6943)
   t77 = (v7069 + v7051)
   t78 = (v7047 ^ v6943)
   t79 = (v7086 ^ v7079)
   t80 = concat(0x0, ((v7100 == 0) ? 0x1 : 0x0))
   t81 = (v7117 ^ v7115)
   t82 = (v7132 * v7115)
   t83 = (v7143 >> 0x3c)
   t84 = (v7152 >> 0x20)
   t85 = (v7154 >> (zext<64>(extract<7:0>(v7145)) & 0x3f))
   t86 = (v7161 ^ v7139)
   t87 = (v7168 * v7115)
   t88 = (v7175 ^ v6943)
   t89 = (v7186 ^ v7179)
   t90 = concat(0x0, ((v7200 == 0) ? 0x1 : 0x0))
   t91 = (v7119 ^ v7215)
   t92 = (v7217 * v7215)
   t93 = (v7228 >> 0x3c)
   t94 = (v7237 >> 0x20)
   t95 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
   t96 = (v7195 | v7095)
   t97 = (v7246 ^ v7224)
   t98 = (v7260 * v7215)
   t99 = (v7267 ^ v6943)
  t100 = (v7278 ^ v7271)
  t101 = concat(0x0, ((v7292 == 0) ? 0x1 : 0x0))
  t102 = (v7287 | v7253)
  t103 = concat(0x0, ((v7319 == 1) ? 0x1 : 0x0))
  t104 = (v7652 ^ v7648)
  t105 = (v7654 * v7648)
  t106 = (v7665 >> 0x3c)
  t107 = (v7674 >> 0x20)
  t108 = (v7676 >> (zext<64>(extract<7:0>(v7667)) & 0x3f))
  t109 = zext<?>(v7690)
  t110 = (v7683 ^ v7661)
  t111 = (v7709 * v7648)
  t112 = (v7722 ^ v7720)
  t113 = (v7724 * v7720)
  t114 = (v7735 >> 0x3c)
  t115 = (v7744 >> 0x20)
  t116 = (v7746 >> (zext<64>(extract<7:0>(v7737)) & 0x3f))
  t117 = (v7753 ^ v7731)
  t118 = (v7760 * v7720)
  t119 = (v7716 ^ v7767)
  t120 = (v7778 ^ v7771)
  t121 = (v7789 ^ v7787)
  t122 = (v7791 * v7787)
  t123 = (v7802 >> 0x3c)
  t124 = (v7811 >> 0x20)
  t125 = (v7813 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
  t126 = (v7820 ^ v7798)
  t127 = (v7827 * v7787)
  t128 = (v7834 ^ v7767)
  t129 = (v7847 ^ v7845)
  t130 = (v7851 * v7845)
  t131 = (v7862 >> 0x3c)
  t132 = (v7871 >> 0x20)
  t133 = (v7873 >> (zext<64>(extract<7:0>(v7864)) & 0x3f))
  t134 = (v7887 ^ v7838)
  t135 = (v7889 | v7780)
  t136 = (v7880 ^ v7858)
  t137 = (v7903 * v7845)
  t138 = (v7910 ^ v7767)
  t139 = (v7921 ^ v7914)
  t140 = (v7071 * v7691)
  t141 = (v7958 - v7930)
  t142 = (v7923 | v7896)
  t143 = concat(0x0, ((v7984 == 1) ? 0x1 : 0x0))
  t144 = (v7992 ^ v7990)
  t145 = (v7994 * v7990)
  t146 = (v8005 >> 0x3c)
  t147 = (v8014 >> 0x20)
  t148 = (v8016 >> (zext<64>(extract<7:0>(v8007)) & 0x3f))
  t149 = zext<?>(v8030)
  t150 = (v8023 ^ v8001)
  t151 = (v8049 * v7990)
  t152 = (v8056 ^ v7767)
  t153 = (v7968 + v7930)
  t154 = (v8086 - v8078)
  t155 = (v8096 + v8088)
  t156 = (v8098 * v8031)
  t157 = (v8106 + v8078)
  t158 = (v8318 - v8110)
  t159 = (v8530 - v8110)
  t160 = (v8537 - v8341)
  t161 = (v8553 + v8545)
  t162 = (v8669 + v8110)
  t163 = (v8690 - v8671)
  t164 = (v8671 + v3000)
  t165 = (v9023 - v8110)
  t166 = (v9025 - v8341)
  t167 = (v9057 + v9049)
  t168 = (v9080 ^ v9076)
  t169 = (v9082 * v9076)
  t170 = (v9093 >> 0x3c)
  t171 = (v9102 >> 0x20)
  t172 = (v9104 >> (zext<64>(extract<7:0>(v9095)) & 0x3f))
  t173 = (v9111 ^ v9089)
  t174 = (v9141 * v9076)
  t175 = (v9154 ^ v9152)
  t176 = (v9156 * v9152)
  t177 = (v9167 >> 0x3c)
  t178 = (v9176 >> 0x20)
  t179 = (v9178 >> (zext<64>(extract<7:0>(v9169)) & 0x3f))
  t180 = (v9185 ^ v9163)
  t181 = (v9192 * v9152)
  t182 = (v9199 ^ v9148)
  t183 = (v9210 ^ v9203)
  t184 = (v9212 + v9219)
  t185 = (v9229 * v9221)
  t186 = (v9231 - v9235)
  t187 = (v9245 + v9237)
  t188 = (v9247 * v7691)
  t189 = (v9259 | v7940)
  t190 = (v9235 + v9255)
  t191 = (v9364 - v9279)
  t192 = (v9366 * v9261)
  t193 = (v9357 - v9279)
  t194 = (v9378 - v9374)
  t195 = (v9394 - v9279)
  t196 = (v9396 - v9374)
  t197 = (v9255 + v9374)
  t198 = (v9374 + v9279)
  t199 = (v9404 - v9448)
  t200 = (v9412 + v9448)
  t201 = (v9420 + v9448)
  t202 = -(v9482)
  t203 = zext<?>(v9529)
  t204 = extract<63:0>(v3306)
  t205 = -(v9532)
  t206 = extract<63:0>(v9529)
  t207 = -((v9544 + zext<?>(v9538)))
  t208 = concat(extract<63:8>(v9521), 0x1)
  t209 = (v9544 + zext<?>(v9694))
  t210 = (v9756 - v9749)
  t211 = zext<?>(v9805)
  t212 = extract<63:0>(v3360)
  t213 = -(v9808)
  t214 = extract<63:0>(v9805)
  t215 = -((v9820 + zext<?>(v9814)))
  t216 = (v9820 + zext<?>(v9865))
  t217 = (v9903 & 0xffffffffffff0000)
  t218 = (v9912 | v9905)
  t219 = (v9921 - v9914)
  t220 = (v9956 * v9958)
  t221 = (v9990 | v7294)
  t222 = (v9992 | v9261)
  t223 = (v9999 | v7102)
  t224 = (v10013 * v9958)
  t225 = (v10026 * v10024)
  t226 = (v10028 + v9960)
  t227 = (v10040 * v9958)
  t228 = (v10020 * v9954)
  t229 = (v9958 * v10024)
  t230 = (v10046 + v10054)
  t231 = (v10058 + v10054)
  t232 = (v10032 + v10080)
  t233 = (v10070 - v10080)
  t234 = zext<?>(v10263)
  t235 = concat(extract<63:8>(v10264), (extract<7:0>(v9203) ^ 0x78))
  t236 = concat(extract<63:8>(v10264), ((extract<7:0>(v9203) ^ 0x78) + 0xd5))
  t237 = zext<?>(v10311)
  t238 = concat(extract<63:8>(v10312), (extract<7:0>(v9203) ^ 0x9c))
  t239 = concat(extract<63:8>(v10312), ((extract<7:0>(v9203) ^ 0x9c) + 0x35))
  t240 = zext<?>(v10345)
  t241 = concat(extract<63:8>(v10346), (extract<7:0>(v9203) ^ 0x2f))
  t242 = concat(extract<63:8>(v10346), ((extract<7:0>(v9203) ^ 0x2f) + 0x96))
  t243 = (v10379 ^ v9203)
  t244 = zext<?>(v10388)
  t245 = concat(extract<63:8>(v10389), (extract<7:0>(v9203) ^ 0x5))
  t246 = concat(extract<63:8>(v10389), ((extract<7:0>(v9203) ^ 0x5) + 0x1c))
  t247 = (v10452 * v10486)
  t248 = -(v10488)
  t249 = (v10470 - v10488)
  t250 = (v10500 - v10516)
  t251 = (v10508 + v10516)
  t252 = (v10559 - v3374)
  t253 = (v10561 - v9308)
  t254 = (v10579 + v10577)
  t255 = (v10637 * v10381)
  t256 = (v10643 * v10645)
  t257 = (v10651 + v10647)
  t258 = (v10653 + v10639)
  t259 = (v10661 * v10436)
  t260 = (v10673 - v10669)
  t261 = (v10669 + v10645)
  t262 = (v10486 * v10675)
  t263 = (v10683 + v10691)
  t264 = (v10230 - v10695)
  t265 = (v10711 + v10703)
  t266 = (v10675 - v10691)
  t267 = (v10725 - v10721)
  t268 = (v10721 + v10695)
  t269 = (v10753 + v10745)
  t270 = zext<?>(v10782)
  t271 = extract<63:0>(v3247)
  t272 = -(v10785)
  t273 = extract<63:0>(v10782)
  t274 = -((v10797 + zext<?>(v10791)))
  t275 = (v10797 + zext<?>(v10833))
  t276 = zext<?>(v10904)
  t277 = extract<63:0>(v3252)
  t278 = -(v10907)
  t279 = extract<63:0>(v10904)
  t280 = -((v10919 + zext<?>(v10913)))
  t281 = (v10919 + zext<?>(v10953))
  t282 = (v10989 + v7051)
  t283 = (v10991 * v10436)
  t284 = (v11003 - v10999)
  t285 = (v11013 + v11005)
  t286 = (v11015 * v11023)
  t287 = (v11029 - v10999)
  t288 = (v11031 - v11025)
  t289 = (v11049 + v11047)
  t290 = (v10999 + v3000)
  t291 = (v11059 + v11025)
  t292 = (v11075 + v11067)
  t293 = (v11110 * v10436)
  t294 = (v11116 * v10436)
  t295 = (v11122 + v11118)
  t296 = (v11118 - v11132)
  t297 = (v11144 + v11136)
  t298 = (v11146 * v11023)
  t299 = (v11136 - v11154)
  t300 = (v11166 + v11158)
  t301 = (v11158 - v11176)
  t302 = (v11188 + v11180)
  t303 = (v11210 + v11202)
  t304 = (v11232 + v11224)
  t305 = (v11112 + v3117)
  t306 = (v11246 + v11132)
  t307 = (v11254 + v11154)
  t308 = (v11262 + v11176)
  t309 = (v11302 + v11294)
  t310 = (v11304 + v9122)
  t311 = zext<?>(v11350)
  t312 = zext<?>(v11363)
  t313 = zext<?>(v11404)
  t314 = zext<?>(v11409)
  t315 = (v11380 * v11528)
  t316 = (v11534 >> 0x20)
  t317 = (v11543 >> 0x3c)
  t318 = (v11536 >> (zext<64>(extract<7:0>(v11545)) & 0x3f))
  t319 = (v11552 ^ v11530)
  t320 = (v11563 * v11528)
  t321 = (v11570 ^ v11522)
  t322 = (v11526 << 0x2e)
  t323 = (v11581 | v11355)
  t324 = (v11612 * v11574)
  t325 = (v11618 ^ v11522)
  t326 = (v11620 ^ v11614)
  t327 = (v11642 * v11574)
  t328 = (v11648 ^ v11644)
  t329 = zext<?>(v11657)
  t330 = zext<?>(v11662)
  t331 = (v11561 & v11588)
  t332 = (v11588 >> 0x3a)
  t333 = zext<?>(v11684)
  t334 = zext<?>(v11687)
  t335 = (v11627 >> 0x2)
  t336 = (v11559 * v11574)
  t337 = (v11706 - v11702)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2050)
  t346 = extract<55:48>(v2050)
  t347 = extract<47:40>(v2050)
  t348 = extract<39:32>(v2050)
  t349 = extract<31:24>(v2050)
  t350 = extract<23:16>(v2050)
  t351 = extract<15:8>(v2050)
  t352 = extract<63:56>(v2054)
  t353 = extract<55:48>(v2054)
  t354 = extract<47:40>(v2054)
  t355 = extract<39:32>(v2054)
  t356 = extract<31:24>(v2054)
  t357 = extract<23:16>(v2054)
  t358 = extract<15:8>(v2054)
  t359 = extract<63:56>(v2058)
  t360 = extract<55:48>(v2058)
  t361 = extract<47:40>(v2058)
  t362 = extract<39:32>(v2058)
  t363 = extract<31:24>(v2058)
  t364 = extract<23:16>(v2058)
  t365 = extract<15:8>(v2058)
  t366 = extract<63:56>(v2056)
  t367 = extract<55:48>(v2056)
  t368 = extract<47:40>(v2056)
  t369 = extract<39:32>(v2056)
  t370 = extract<31:24>(v2056)
  t371 = extract<23:16>(v2056)
  t372 = extract<15:8>(v2056)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2053)
  t381 = extract<55:48>(v2053)
  t382 = extract<47:40>(v2053)
  t383 = extract<39:32>(v2053)
  t384 = extract<31:24>(v2053)
  t385 = extract<23:16>(v2053)
  t386 = extract<15:8>(v2053)
  t387 = extract<63:56>(v2055)
  t388 = extract<55:48>(v2055)
  t389 = extract<47:40>(v2055)
  t390 = extract<39:32>(v2055)
  t391 = extract<31:24>(v2055)
  t392 = extract<23:16>(v2055)
  t393 = extract<15:8>(v2055)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2403)
  t402 = extract<55:48>(v2403)
  t403 = extract<47:40>(v2403)
  t404 = extract<39:32>(v2403)
  t405 = extract<31:24>(v2403)
  t406 = extract<23:16>(v2403)
  t407 = extract<15:8>(v2403)
  t408 = extract<63:56>(v2059)
  t409 = extract<55:48>(v2059)
  t410 = extract<47:40>(v2059)
  t411 = extract<39:32>(v2059)
  t412 = extract<31:24>(v2059)
  t413 = extract<23:16>(v2059)
  t414 = extract<15:8>(v2059)
  t415 = extract<63:56>(v2049)
  t416 = extract<55:48>(v2049)
  t417 = extract<47:40>(v2049)
  t418 = extract<39:32>(v2049)
  t419 = extract<31:24>(v2049)
  t420 = extract<23:16>(v2049)
  t421 = extract<15:8>(v2049)
  t422 = extract<63:56>(v2981)
  t423 = extract<55:48>(v2981)
  t424 = extract<47:40>(v2981)
  t425 = extract<39:32>(v2981)
  t426 = extract<31:24>(v2981)
  t427 = extract<23:16>(v2981)
  t428 = extract<15:8>(v2981)
  t429 = extract<63:56>(v3013)
  t430 = extract<55:48>(v3013)
  t431 = extract<47:40>(v3013)
  t432 = extract<39:32>(v3013)
  t433 = extract<31:24>(v3013)
  t434 = extract<23:16>(v3013)
  t435 = extract<15:8>(v3013)
  t436 = extract<63:56>(v3052)
  t437 = extract<55:48>(v3052)
  t438 = extract<47:40>(v3052)
  t439 = extract<39:32>(v3052)
  t440 = extract<31:24>(v3052)
  t441 = extract<23:16>(v3052)
  t442 = extract<15:8>(v3052)
  t443 = extract<63:56>(v3065)
  t444 = extract<55:48>(v3065)
  t445 = extract<47:40>(v3065)
  t446 = extract<39:32>(v3065)
  t447 = extract<31:24>(v3065)
  t448 = extract<23:16>(v3065)
  t449 = extract<15:8>(v3065)
  t450 = extract<63:56>(v3104)
  t451 = extract<55:48>(v3104)
  t452 = extract<47:40>(v3104)
  t453 = extract<39:32>(v3104)
  t454 = extract<31:24>(v3104)
  t455 = extract<23:16>(v3104)
  t456 = extract<15:8>(v3104)
  t457 = extract<63:56>(v3130)
  t458 = extract<55:48>(v3130)
  t459 = extract<47:40>(v3130)
  t460 = extract<39:32>(v3130)
  t461 = extract<31:24>(v3130)
  t462 = extract<23:16>(v3130)
  t463 = extract<15:8>(v3130)
  t464 = extract<63:56>(v3156)
  t465 = extract<55:48>(v3156)
  t466 = extract<47:40>(v3156)
  t467 = extract<39:32>(v3156)
  t468 = extract<31:24>(v3156)
  t469 = extract<23:16>(v3156)
  t470 = extract<15:8>(v3156)
  t471 = extract<63:56>(v3169)
  t472 = extract<55:48>(v3169)
  t473 = extract<47:40>(v3169)
  t474 = extract<39:32>(v3169)
  t475 = extract<31:24>(v3169)
  t476 = extract<23:16>(v3169)
  t477 = extract<15:8>(v3169)
  t478 = extract<63:56>(v3208)
  t479 = extract<55:48>(v3208)
  t480 = extract<47:40>(v3208)
  t481 = extract<39:32>(v3208)
  t482 = extract<31:24>(v3208)
  t483 = extract<23:16>(v3208)
  t484 = extract<15:8>(v3208)
  t485 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041, v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t486 = concat(v1087, v1085, v1083, v1081, v1079, v1077, v1075, v1073, v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t487 = concat(v1119, v1117, v1115, v1113, v1111, v1109, v1107, v1105, v1103, v1101, v1099, v1097, v1095, v1093, v1091, v1089)
  t488 = concat(v1151, v1149, v1147, v1145, v1143, v1141, v1139, v1137, v1135, v1133, v1131, v1129, v1127, v1125, v1123, v1121)
  t489 = extract<31:0>(v3942)
  t490 = (v3946 & 0x7ffffc)
  t491 = (v3957 & 0x7fffff)
  t492 = extract<31:0>(v3988)
  t493 = (v3995 & 0x7fffff)
  t494 = extract<31:24>(v3998)
  t495 = extract<23:16>(v3998)
  t496 = extract<15:8>(v3998)
  t497 = -(v3960)
  t498 = extract<31:0>((v4028 + v3988))
  t499 = (v4030 & 0x7fffff)
  t500 = extract<31:0>(v4087)
  t501 = -(v4068)
  t502 = (extract<31:0>(v4134) & extract<31:0>(v4028))
  t503 = (v4136 | extract<31:0>(v4118))
  t504 = (v4144 + v4094)
  t505 = (v4455 & 0x7fffff)
  t506 = (v3949 - v4458)
  t507 = extract<31:0>(v4503)
  t508 = (extract<31:0>(v3988) + v4505)
  t509 = (0x7fffff & v4514)
  t510 = (v3998 - v4523)
  t511 = (v4505 & 0x7fffff)
  t512 = (extract<31:0>(v4594) & extract<31:0>(v4503))
  t513 = (v4596 | extract<31:0>(v4578))
  t514 = (v4604 + v4554)
  t515 = extract<63:56>(v4637)
  t516 = extract<55:48>(v4637)
  t517 = extract<47:40>(v4637)
  t518 = extract<39:32>(v4637)
  t519 = extract<31:24>(v4637)
  t520 = extract<23:16>(v4637)
  t521 = extract<15:8>(v4637)
  t522 = extract<63:56>(v5100)
  t523 = extract<55:48>(v5100)
  t524 = extract<47:40>(v5100)
  t525 = extract<39:32>(v5100)
  t526 = extract<31:24>(v5100)
  t527 = extract<23:16>(v5100)
  t528 = extract<15:8>(v5100)
  t529 = extract<63:56>(v7051)
  t530 = extract<55:48>(v7051)
  t531 = extract<47:40>(v7051)
  t532 = extract<39:32>(v7051)
  t533 = extract<31:24>(v7051)
  t534 = extract<23:16>(v7051)
  t535 = extract<15:8>(v7051)
  t536 = extract<63:56>(v6951)
  t537 = extract<55:48>(v6951)
  t538 = extract<47:40>(v6951)
  t539 = extract<39:32>(v6951)
  t540 = extract<31:24>(v6951)
  t541 = extract<23:16>(v6951)
  t542 = extract<15:8>(v6951)
  t543 = (extract<31:0>(v7323) & 0x1)
  t544 = extract<63:56>(v7691)
  t545 = extract<55:48>(v7691)
  t546 = extract<47:40>(v7691)
  t547 = extract<39:32>(v7691)
  t548 = extract<31:24>(v7690)
  t549 = extract<23:16>(v7690)
  t550 = extract<15:8>(v7690)
  t551 = (extract<31:0>(v7988) & 0x1)
  t552 = extract<63:56>(v8031)
  t553 = extract<55:48>(v8031)
  t554 = extract<47:40>(v8031)
  t555 = extract<39:32>(v8031)
  t556 = extract<31:24>(v8030)
  t557 = extract<23:16>(v8030)
  t558 = extract<15:8>(v8030)
  t559 = extract<63:56>(v8060)
  t560 = extract<55:48>(v8060)
  t561 = extract<47:40>(v8060)
  t562 = extract<39:32>(v8060)
  t563 = extract<31:24>(v8060)
  t564 = extract<23:16>(v8060)
  t565 = extract<15:8>(v8060)
  t566 = extract<63:56>(v9122)
  t567 = extract<55:48>(v9122)
  t568 = extract<47:40>(v9122)
  t569 = extract<39:32>(v9122)
  t570 = extract<31:24>(v9122)
  t571 = extract<23:16>(v9122)
  t572 = extract<15:8>(v9122)
  t573 = extract<63:56>(v9261)
  t574 = extract<55:48>(v9261)
  t575 = extract<47:40>(v9261)
  t576 = extract<39:32>(v9261)
  t577 = extract<31:24>(v9261)
  t578 = extract<23:16>(v9261)
  t579 = extract<15:8>(v9261)
  t580 = concat(extract<31:0>((v3306 >> 0x60)), extract<31:0>((v3306 >> 0x40)), extract<31:0>((v3306 >> 0x60)), extract<31:0>((v3306 >> 0x40)))
  t581 = extract<63:56>(v9610)
  t582 = extract<55:48>(v9610)
  t583 = extract<47:40>(v9610)
  t584 = extract<39:32>(v9610)
  t585 = extract<31:24>(v9610)
  t586 = extract<23:16>(v9610)
  t587 = extract<15:8>(v9610)
  t588 = extract<63:56>(v9521)
  t589 = extract<55:48>(v9521)
  t590 = extract<47:40>(v9521)
  t591 = extract<39:32>(v9521)
  t592 = extract<31:24>(v9521)
  t593 = extract<23:16>(v9521)
  t594 = extract<15:8>(v9521)
  t595 = extract<63:56>(v9700)
  t596 = extract<55:48>(v9700)
  t597 = extract<47:40>(v9700)
  t598 = extract<39:32>(v9700)
  t599 = extract<31:24>(v9700)
  t600 = extract<23:16>(v9700)
  t601 = extract<15:8>(v9700)
  t602 = concat(extract<31:0>((v3360 >> 0x60)), extract<31:0>((v3360 >> 0x40)), extract<31:0>((v3360 >> 0x60)), extract<31:0>((v3360 >> 0x40)))
  t603 = extract<63:56>(v9871)
  t604 = extract<55:48>(v9871)
  t605 = extract<47:40>(v9871)
  t606 = extract<39:32>(v9871)
  t607 = extract<31:24>(v9871)
  t608 = extract<23:16>(v9871)
  t609 = extract<15:8>(v9871)
  t610 = extract<63:56>(v9935)
  t611 = extract<55:48>(v9935)
  t612 = extract<47:40>(v9935)
  t613 = extract<39:32>(v9935)
  t614 = extract<31:24>(v9935)
  t615 = extract<23:16>(v9935)
  t616 = extract<15:8>(v9935)
  t617 = extract<63:56>(v10142)
  t618 = extract<55:48>(v10142)
  t619 = extract<47:40>(v10142)
  t620 = extract<39:32>(v10142)
  t621 = extract<31:24>(v10142)
  t622 = extract<23:16>(v10142)
  t623 = extract<15:8>(v10142)
  t624 = extract<31:0>(v9203)
  t625 = extract<63:56>(v10540)
  t626 = extract<55:48>(v10540)
  t627 = extract<47:40>(v10540)
  t628 = extract<39:32>(v10540)
  t629 = extract<31:24>(v10540)
  t630 = extract<23:16>(v10540)
  t631 = extract<15:8>(v10540)
  t632 = extract<63:56>(v10763)
  t633 = extract<55:48>(v10763)
  t634 = extract<47:40>(v10763)
  t635 = extract<39:32>(v10763)
  t636 = extract<31:24>(v10763)
  t637 = extract<23:16>(v10763)
  t638 = extract<15:8>(v10763)
  t639 = concat(extract<31:0>((v3247 >> 0x60)), extract<31:0>((v3247 >> 0x40)), extract<31:0>((v3247 >> 0x60)), extract<31:0>((v3247 >> 0x40)))
  t640 = extract<63:56>(v10839)
  t641 = extract<55:48>(v10839)
  t642 = extract<47:40>(v10839)
  t643 = extract<39:32>(v10839)
  t644 = extract<31:24>(v10839)
  t645 = extract<23:16>(v10839)
  t646 = extract<15:8>(v10839)
  t647 = concat(extract<31:0>((v3252 >> 0x60)), extract<31:0>((v3252 >> 0x40)), extract<31:0>((v3252 >> 0x60)), extract<31:0>((v3252 >> 0x40)))
  t648 = extract<63:56>(v10959)
  t649 = extract<55:48>(v10959)
  t650 = extract<47:40>(v10959)
  t651 = extract<39:32>(v10959)
  t652 = extract<31:24>(v10959)
  t653 = extract<23:16>(v10959)
  t654 = extract<15:8>(v10959)
  t655 = extract<63:56>(v11091)
  t656 = extract<55:48>(v11091)
  t657 = extract<47:40>(v11091)
  t658 = extract<39:32>(v11091)
  t659 = extract<31:24>(v11091)
  t660 = extract<23:16>(v11091)
  t661 = extract<15:8>(v11091)
  t662 = concat(v9709, v9710, v9711, v9712, v9713, v9714, v9715, v9716, v9720, v9721, v9722, v9723, v9724, v9725, v9726, v9727)
  t663 = concat(v9880, v9881, v9882, v9883, v9884, v9885, v9886, v9887, v9891, v9892, v9893, v9894, v9895, v9896, v9897, v9898)
  t664 = concat(v10848, v10849, v10850, v10851, v10852, v10853, v10854, v10855, v10859, v10860, v10861, v10862, v10863, v10864, v10865, v10866)
  t665 = concat(v10968, v10969, v10970, v10971, v10972, v10973, v10974, v10975, v10979, v10980, v10981, v10982, v10983, v10984, v10985, v10986)
  t666 = extract<63:56>(v11361)
  t667 = extract<55:48>(v11361)
  t668 = extract<47:40>(v11361)
  t669 = extract<39:32>(v11361)
  t670 = extract<31:24>(v11361)
  t671 = extract<23:16>(v11361)
  t672 = extract<15:8>(v11361)
  t673 = extract<63:56>(v11370)
  t674 = extract<55:48>(v11370)
  t675 = extract<47:40>(v11370)
  t676 = extract<39:32>(v11370)
  t677 = extract<31:24>(v11370)
  t678 = extract<23:16>(v11370)
  t679 = extract<15:8>(v11370)
  t680 = extract<63:56>(v11402)
  t681 = extract<55:48>(v11402)
  t682 = extract<47:40>(v11402)
  t683 = extract<39:32>(v11402)
  t684 = extract<31:24>(v11402)
  t685 = extract<23:16>(v11402)
  t686 = extract<15:8>(v11402)
  t687 = extract<63:56>(v11392)
  t688 = extract<55:48>(v11392)
  t689 = extract<47:40>(v11392)
  t690 = extract<39:32>(v11392)
  t691 = extract<31:24>(v11392)
  t692 = extract<23:16>(v11392)
  t693 = extract<15:8>(v11392)
  t694 = (extract<31:0>(v11574) * 0xffffddd3)
  t695 = (v11657 ^ 0xec73)
  t696 = extract<31:0>(v11627)
  t697 = (v11684 & 0x3)
  t698 = extract<63:56>(v11670)
  t699 = extract<55:48>(v11670)
  t700 = extract<47:40>(v11670)
  t701 = extract<39:32>(v11670)
  t702 = extract<31:24>(v11670)
  t703 = extract<23:16>(v11670)
  t704 = extract<15:8>(v11670)
  t705 = extract<63:56>(v11677)
  t706 = extract<55:48>(v11677)
  t707 = extract<47:40>(v11677)
  t708 = extract<39:32>(v11677)
  t709 = extract<31:24>(v11677)
  t710 = extract<23:16>(v11677)
  t711 = extract<15:8>(v11677)
  t712 = extract<7:0>(v11670)
  t713 = (0x2 * extract<7:0>(v11670))
  t714 = (0x3 * extract<7:0>(v11670))
  t715 = (0x4 * extract<7:0>(v11670))
  t716 = (0x5 * extract<7:0>(v11670))
  t717 = (0x6 * extract<7:0>(v11670))
  t718 = (0x7 * extract<7:0>(v11670))
  t719 = (0x8 * extract<7:0>(v11670))
  t720 = (0x9 * extract<7:0>(v11670))
  t721 = (0xa * extract<7:0>(v11670))
  t722 = (0xb * extract<7:0>(v11670))
  t723 = (0xc * extract<7:0>(v11670))
  t724 = (0xd * extract<7:0>(v11670))
  t725 = (0xe * extract<7:0>(v11670))
  t726 = (0xf * extract<7:0>(v11670))
  t727 = (0x10 * extract<7:0>(v11670))
  t728 = (0x11 * extract<7:0>(v11670))
  t729 = (0x12 * extract<7:0>(v11670))
  t730 = (0x13 * extract<7:0>(v11670))
  t731 = (0x14 * extract<7:0>(v11670))
  t732 = (0x15 * extract<7:0>(v11670))
  t733 = (0x16 * extract<7:0>(v11670))
  t734 = (0x17 * extract<7:0>(v11670))
  t735 = (0x18 * extract<7:0>(v11670))
  t736 = (0x19 * extract<7:0>(v11670))
  t737 = (0x1a * extract<7:0>(v11670))
  t738 = (0x1b * extract<7:0>(v11670))
  t739 = (0x1c * extract<7:0>(v11670))
  t740 = (0x1d * extract<7:0>(v11670))
  t741 = (0x1e * extract<7:0>(v11670))
  t742 = (0x1f * extract<7:0>(v11670))
  t743 = (0x20 * extract<7:0>(v11670))
  t744 = (0x21 * extract<7:0>(v11670))
  t745 = (0x22 * extract<7:0>(v11670))
  t746 = (0x23 * extract<7:0>(v11670))
  t747 = (0x24 * extract<7:0>(v11670))
  t748 = (0x25 * extract<7:0>(v11670))
  t749 = (0x26 * extract<7:0>(v11670))
  t750 = (0x27 * extract<7:0>(v11670))
  t751 = (0x28 * extract<7:0>(v11670))
  t752 = (0x29 * extract<7:0>(v11670))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401684e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14164e6ca: mov rbp, rsp
    rbp = v2770;

    // 0x14164e6e0: mov rdx, rax
    rdx = v2794;

    // 0x14164e6e3: mov r14, rax
    r14 = v2794;

    // 0x14164e6e9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14164e739: mov rdi, rsi
    rdi = v2893;

    // 0x14164e74d: mov r8, rdx
    r8 = v2800;

    // 0x14164e774: add rax, r9
    rax = v2943;

    // 0x14164e784: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14164e78c: mov r10, r9
    r10 = v2961;

    // 0x14164e792: add r10, qword ptr [r12 + 0x150]
    r10 = t1;

    // 0x14164e7a1: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x14164e7ac: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14164e7cd: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x14164e7d9: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14164e7fd: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14164e80c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14164e81b: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x14164e82a: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14164e836: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14164e845: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x14164e872: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14164e89f: movdqu xmm1, xmmword ptr [rdi + rcx]
    zmm1 = t2;

    // 0x14164e8ae: movdqu xmm0, xmmword ptr [r10 + rax]
    zmm0 = t3;

    // 0x14164e8c1: mov r10, rdx
    r10 = v2800;

    // 0x14164e8db: add rax, r11
    rax = v3288;

    // 0x14164e8e8: movdqu xmm3, xmmword ptr [r10 + rax]
    zmm3 = t4;

    // 0x14164e8fb: mov r10, rdx
    r10 = v2800;

    // 0x14164e915: add rax, r11
    rax = v3342;

    // 0x14164e922: movdqu xmm2, xmmword ptr [r10 + rax]
    zmm2 = t5;

    // 0x14164e935: mov rax, r14
    rax = v2798;

    // 0x14164e938: mov r14, rbx
    r14 = v2969;

    // 0x14164e93e: mov r11, rax
    r11 = v3376;

    // 0x14164e958: add r10, rbx
    r10 = v3408;

    // 0x14164e978: mov r11, rax
    r11 = v3376;

    // 0x14164e992: add r10, rbx
    r10 = v3478;

    // 0x14164e9b2: mov r11, rax
    r11 = v3376;

    // 0x14164e9cc: add r10, rbx
    r10 = v3548;

    // 0x14164ea3e: add rdi, r8
    rdi = v3709;

    // 0x14164ea8f: mov rsi, rax
    rsi = v3376;

    // 0x14164eaa2: mov rsi, rdx
    rsi = v3820;

    // 0x14164eaa5: imul rsi, r8
    rsi = v3828;

    // 0x14164ead2: imul r8, qword ptr [rbp - 0x18]
    r8 = v3861;

    // 0x14164eae2: add rcx, rdx
    rcx = v3905;

    // 0x14164eb08: imul r8, r15
    r8 = t6;

    // 0x14164eb0c: mov ebx, r8d
    rbx = t7;

    // 0x14164eb0f: and ebx, 0x7ffffc
    rbx = t8;

    // 0x14164eb15: lea edi, [rdx + r8]
    rdi = t9;

    // 0x14164eb19: and edi, ecx
    rdi = t10;

    // 0x14164eb1b: mov r14, rdx
    r14 = v3927;

    // 0x14164eb28: mov rsi, r8
    rsi = v3942;

    // 0x14164eb2b: shr rsi, 0x17
    rsi = t11;

    // 0x14164eb2f: mov r10d, esi
    r10 = t12;

    // 0x14164eb32: and r10d, ecx
    r10 = t13;

    // 0x14164eb3f: seta r10b
    r10 = t14;

    // 0x14164eb43: lea r15d, [r10 + rsi]
    r15 = t15;

    // 0x14164eb47: add r14d, r15d
    r14 = t15;

    // 0x14164eb51: mov r12d, r14d
    r12 = t15;

    // 0x14164eb54: shl r14, 0x17
    r14 = t16;

    // 0x14164eb58: or rdi, r14
    rdi = t17;

    // 0x14164eb5b: and r12d, ecx
    r12 = t18;

    // 0x14164eb5e: mov r14, rdx
    r14 = v3927;

    // 0x14164eb65: mov r9, r8
    r9 = v3942;

    // 0x14164eb68: shr r9, 0x2e
    r9 = t19;

    // 0x14164eb6c: add r14d, r9d
    r14 = t20;

    // 0x14164eb75: seta r13b
    r13 = t21;

    // 0x14164eb83: sete r11b
    r11 = t22;

    // 0x14164eb87: and r11d, r10d
    r11 = t23;

    // 0x14164eb8a: or r11d, r13d
    r11 = t24;

    // 0x14164eb8d: add r11d, r14d
    r11 = t25;

    // 0x14164eb90: shl r11, 0x2e
    r11 = t26;

    // 0x14164eb9e: and rdi, r10
    rdi = t27;

    // 0x14164eba1: or rdi, r11
    rdi = t28;

    // 0x14164ebb1: lea r10, [rdx + r13]
    r10 = v4184;

    // 0x14164ebc9: sub r10, rdi
    r10 = t29;

    // 0x14164ebcc: mov r15, r10
    r15 = v4210;

    // 0x14164ebcf: mov r11, qword ptr [rbp - 0x10]
    r11 = v3788;

    // 0x14164ebd3: imul r15, r11
    r15 = v4218;

    // 0x14164ebe5: or rdx, r14
    rdx = v4201;

    // 0x14164ebe8: sub rdx, rdi
    rdx = t30;

    // 0x14164ebeb: add rdi, r15
    rdi = t31;

    // 0x14164ebee: sub rdx, r15
    rdx = t32;

    // 0x14164ebf1: sub r10, r15
    r10 = t33;

    // 0x14164ebf4: mov r13, qword ptr [rbp - 0x18]
    r13 = v2857;

    // 0x14164ebf8: imul rdx, r13
    rdx = v4279;

    // 0x14164ebfc: add rdi, rdx
    rdi = t34;

    // 0x14164ebff: sub r10, rdx
    r10 = t35;

    // 0x14164ec02: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2827;

    // 0x14164ec18: mov r14, qword ptr [rbp - 0x50]
    r14 = v2808;

    // 0x14164ec2f: mov rax, r10
    rax = v4346;

    // 0x14164ec32: imul rax, r11
    rax = v4354;

    // 0x14164ec60: imul r14, r13
    r14 = v4387;

    // 0x14164ec6e: add rdi, r10
    rdi = v4431;

    // 0x14164ec7f: lea r12d, [rax + r8]
    r12 = t36;

    // 0x14164ec83: and r12d, ecx
    r12 = t37;

    // 0x14164ec86: mov rdi, rax
    rdi = v4453;

    // 0x14164ec89: mov rdx, rax
    rdx = v4453;

    // 0x14164ec9c: seta al
    rax = t38;

    // 0x14164ec9f: add edi, eax
    rdi = t39;

    // 0x14164eca1: add esi, edi
    rsi = t40;

    // 0x14164eca3: and ecx, esi
    rcx = t41;

    // 0x14164eca5: shl rsi, 0x17
    rsi = t42;

    // 0x14164eca9: or r12, rsi
    r12 = t43;

    // 0x14164ecac: mov rsi, rdx
    rsi = v4468;

    // 0x14164ecb3: add esi, r9d
    rsi = t44;

    // 0x14164ecbb: seta bl
    rbx = t45;

    // 0x14164ecc6: sete cl
    rcx = t46;

    // 0x14164ecc9: and ecx, eax
    rcx = t47;

    // 0x14164eccb: or ecx, ebx
    rcx = t48;

    // 0x14164eccd: add ecx, esi
    rcx = t49;

    // 0x14164eccf: shl rcx, 0x2e
    rcx = t50;

    // 0x14164ecdd: and r12, rax
    r12 = t51;

    // 0x14164ece0: or r12, rcx
    r12 = t52;

    // 0x14164ecfb: mov r11, rdi
    r11 = v4657;

    // 0x14164ed17: mov r10, rdi
    r10 = v4657;

    // 0x14164ed1e: mov r14, rdi
    r14 = v4657;

    // 0x14164ed73: mov r13, r15
    r13 = v4323;

    // 0x14164eda2: mov r9, rdi
    r9 = v4657;

    // 0x14164edbb: mov rcx, rdi
    rcx = v4657;

    // 0x14164eddf: sub rdx, r12
    rdx = t53;

    // 0x14164ede2: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5092;

    // 0x14164ee1c: mov rdx, rdi
    rdx = v4657;

    // 0x14164ee1f: mov r8, rdi
    r8 = v4657;

    // 0x14164ee36: mov rsi, rdx
    rsi = v5189;

    // 0x14164ee67: mov rax, qword ptr [rbp - 0x50]
    rax = v2808;

    // 0x14164eeb3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4724;

    // 0x14164ef22: mov rax, qword ptr [rbp - 0x70]
    rax = v3374;

    // 0x14164ef3a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2808;

    // 0x14164ef51: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5683;

    // 0x14164ef86: mov rax, r8
    rax = v5652;

    // 0x14164ef8f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2857;

    // 0x14164ef93: imul rsi, r14
    rsi = v5722;

    // 0x14164efae: mov r8, rax
    r8 = v5800;

    // 0x14164efb1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3143;

    // 0x14164efb5: mov rsi, rdi
    rsi = v5810;

    // 0x14164efc6: mov rax, rsi
    rax = v5814;

    // 0x14164efcc: mov rcx, rax
    rcx = v5825;

    // 0x14164efe1: mov r15, rdi
    r15 = v5810;

    // 0x14164f005: add rax, rcx
    rax = v5830;

    // 0x14164f037: mov rcx, rax
    rcx = v5900;

    // 0x14164f042: mov r8, rax
    r8 = v5900;

    // 0x14164f078: mov r10, rax
    r10 = v5900;

    // 0x14164f0ff: mov r12, r15
    r12 = v5853;

    // 0x14164f105: mov rbx, r12
    rbx = v6293;

    // 0x14164f116: mov rax, r8
    rax = v6318;

    // 0x14164f124: mov rdx, rdi
    rdx = v6331;

    // 0x14164f132: add rdx, r10
    rdx = v6344;

    // 0x14164f135: mov r9, rdx
    r9 = v6348;

    // 0x14164f138: add rdx, rax
    rdx = v6324;

    // 0x14164f13b: imul rcx, r14
    rcx = v6283;

    // 0x14164f1b1: mov r8, rcx
    r8 = v6390;

    // 0x14164f255: mov r8, rdx
    r8 = v6816;

    // 0x14164f262: mov rax, qword ptr [rbp - 0x28]
    rax = v6366;

    // 0x14164f277: imul rax, qword ptr [rbp - 0xb8]
    rax = t54;

    // 0x14164f289: mov r9, rax
    r9 = v6869;

    // 0x14164f28c: xor r9, rdi
    r9 = t55;

    // 0x14164f28f: imul r9, rdi
    r9 = t56;

    // 0x14164f293: mov rcx, r9
    rcx = v6884;

    // 0x14164f296: shr rcx, 0x3c
    rcx = t57;

    // 0x14164f29a: mov rdx, r9
    rdx = v6884;

    // 0x14164f29d: shr rdx, 0x20
    rdx = t58;

    // 0x14164f2a1: shr rdx, cl
    rdx = t59;

    // 0x14164f2a9: add r8, rsi
    r8 = v6865;

    // 0x14164f2b0: xor rdx, r9
    rdx = t60;

    // 0x14164f2b3: imul rdx, rdi
    rdx = t61;

    // 0x14164f2c1: mov rdi, rax
    rdi = v6869;

    // 0x14164f2c4: mov r8, rax
    r8 = v6869;

    // 0x14164f2c7: xor rdi, rsi
    rdi = t62;

    // 0x14164f2ca: imul rdi, rsi
    rdi = t63;

    // 0x14164f2ce: mov rcx, rdi
    rcx = v6960;

    // 0x14164f2d1: shr rcx, 0x3c
    rcx = t64;

    // 0x14164f2d5: mov rax, rdi
    rax = v6960;

    // 0x14164f2d8: shr rax, 0x20
    rax = t65;

    // 0x14164f2dc: shr rax, cl
    rax = t66;

    // 0x14164f2e9: mov r10, r8
    r10 = v6951;

    // 0x14164f2ec: xor r10, r9
    r10 = t67;

    // 0x14164f2ef: imul r10, r9
    r10 = t68;

    // 0x14164f2f3: mov rcx, r10
    rcx = v7000;

    // 0x14164f2f6: shr rcx, 0x3c
    rcx = t69;

    // 0x14164f2fa: mov r11, r10
    r11 = v7000;

    // 0x14164f2fd: shr r11, 0x20
    r11 = t70;

    // 0x14164f301: shr r11, cl
    r11 = t71;

    // 0x14164f304: xor rax, rdi
    rax = t72;

    // 0x14164f307: imul rax, rsi
    rax = t73;

    // 0x14164f30b: xor r11, r10
    r11 = t74;

    // 0x14164f30e: imul r11, r9
    r11 = t75;

    // 0x14164f312: xor rax, rdx
    rax = t76;

    // 0x14164f326: add rsi, rax
    rsi = t77;

    // 0x14164f329: xor r11, rdx
    r11 = t78;

    // 0x14164f338: xor rdi, r11
    rdi = t79;

    // 0x14164f33b: setne al
    rax = t80;

    // 0x14164f34f: mov r10, r8
    r10 = v6951;

    // 0x14164f352: mov rbx, r8
    rbx = v6951;

    // 0x14164f359: xor r10, r9
    r10 = t81;

    // 0x14164f35c: imul r10, r9
    r10 = t82;

    // 0x14164f360: mov rcx, r10
    rcx = v7139;

    // 0x14164f363: shr rcx, 0x3c
    rcx = t83;

    // 0x14164f367: mov r11, r10
    r11 = v7139;

    // 0x14164f36a: shr r11, 0x20
    r11 = t84;

    // 0x14164f36e: shr r11, cl
    r11 = t85;

    // 0x14164f371: xor r11, r10
    r11 = t86;

    // 0x14164f374: imul r11, r9
    r11 = t87;

    // 0x14164f378: xor r11, rdx
    r11 = t88;

    // 0x14164f387: xor r10, r11
    r10 = t89;

    // 0x14164f38a: setne al
    rax = t90;

    // 0x14164f39e: xor rbx, r11
    rbx = t91;

    // 0x14164f3a1: imul rbx, r11
    rbx = t92;

    // 0x14164f3a5: mov rcx, rbx
    rcx = v7224;

    // 0x14164f3a8: shr rcx, 0x3c
    rcx = t93;

    // 0x14164f3ac: mov r14, rbx
    r14 = v7224;

    // 0x14164f3af: shr r14, 0x20
    r14 = t94;

    // 0x14164f3b3: shr r14, cl
    r14 = t95;

    // 0x14164f3b6: or r10, rdi
    r10 = t96;

    // 0x14164f3b9: xor r14, rbx
    r14 = t97;

    // 0x14164f3bc: imul r14, r11
    r14 = t98;

    // 0x14164f3c0: xor r14, rdx
    r14 = t99;

    // 0x14164f3cf: xor rcx, r14
    rcx = t100;

    // 0x14164f3d2: setne al
    rax = t101;

    // 0x14164f3de: or rcx, r10
    rcx = t102;

    // 0x14164f3e1: sete al
    rax = t103;

    // 0x14164f3e4: mov r8, rax
    r8 = v7321;

    // 0x14164f3f1: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4911;

    // 0x14164f3f8: mov r10, r13
    r10 = v7327;

    // 0x14164f3fb: xor r10, rdi
    r10 = v7325;

    // 0x14164f402: mov rcx, r10
    rcx = v7338;

    // 0x14164f409: mov rdx, r10
    rdx = v7338;

    // 0x14164f413: mov rax, qword ptr [rbp - 0x38]
    rax = v4637;

    // 0x14164f417: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5100;

    // 0x14164f432: mov r10, r13
    r10 = v7327;

    // 0x14164f435: xor r10, rdi
    r10 = v7391;

    // 0x14164f43c: mov rcx, r10
    rcx = v7402;

    // 0x14164f443: mov r11, r10
    r11 = v7402;

    // 0x14164f46e: mov rbx, r13
    rbx = v7327;

    // 0x14164f471: xor rbx, r11
    rbx = v7458;

    // 0x14164f478: mov rcx, rbx
    rcx = v7469;

    // 0x14164f47f: mov r10, rbx
    r10 = v7469;

    // 0x14164f49d: mov rbx, r13
    rbx = v7327;

    // 0x14164f4a0: xor rbx, r11
    rbx = v7516;

    // 0x14164f4a7: mov rcx, rbx
    rcx = v7527;

    // 0x14164f4ae: mov r14, rbx
    r14 = v7527;

    // 0x14164f4c8: mov rdi, rax
    rdi = v7565;

    // 0x14164f507: mov rax, qword ptr [rbp - 0xb0]
    rax = v3104;

    // 0x14164f50e: mov r11, rax
    r11 = v7650;

    // 0x14164f511: xor r11, rdi
    r11 = t104;

    // 0x14164f514: imul r11, rdi
    r11 = t105;

    // 0x14164f518: mov rcx, r11
    rcx = v7661;

    // 0x14164f51b: shr rcx, 0x3c
    rcx = t106;

    // 0x14164f51f: mov r10, r11
    r10 = v7661;

    // 0x14164f522: shr r10, 0x20
    r10 = t107;

    // 0x14164f526: shr r10, cl
    r10 = t108;

    // 0x14164f529: and r8d, edx
    r8 = t109;

    // 0x14164f530: xor r10, r11
    r10 = t110;

    // 0x14164f533: imul r10, rdi
    r10 = t111;

    // 0x14164f541: mov r11, rax
    r11 = v7650;

    // 0x14164f544: xor r11, rdi
    r11 = t112;

    // 0x14164f547: imul r11, rdi
    r11 = t113;

    // 0x14164f54b: mov rcx, r11
    rcx = v7731;

    // 0x14164f54e: shr rcx, 0x3c
    rcx = t114;

    // 0x14164f552: mov rdx, r11
    rdx = v7731;

    // 0x14164f555: shr rdx, 0x20
    rdx = t115;

    // 0x14164f559: shr rdx, cl
    rdx = t116;

    // 0x14164f55c: xor rdx, r11
    rdx = t117;

    // 0x14164f55f: imul rdx, rdi
    rdx = t118;

    // 0x14164f563: xor r10, rdx
    r10 = t119;

    // 0x14164f570: xor rdi, r10
    rdi = t120;

    // 0x14164f57d: mov rbx, rax
    rbx = v7650;

    // 0x14164f580: xor rbx, r11
    rbx = t121;

    // 0x14164f583: imul rbx, r11
    rbx = t122;

    // 0x14164f587: mov rcx, rbx
    rcx = v7798;

    // 0x14164f58a: shr rcx, 0x3c
    rcx = t123;

    // 0x14164f58e: mov r10, rbx
    r10 = v7798;

    // 0x14164f591: shr r10, 0x20
    r10 = t124;

    // 0x14164f595: shr r10, cl
    r10 = t125;

    // 0x14164f598: xor r10, rbx
    r10 = t126;

    // 0x14164f59b: imul r10, r11
    r10 = t127;

    // 0x14164f59f: xor r10, rdx
    r10 = t128;

    // 0x14164f5ac: mov rbx, rax
    rbx = v7650;

    // 0x14164f5af: mov r9, rax
    r9 = v7650;

    // 0x14164f5b2: xor rbx, r11
    rbx = t129;

    // 0x14164f5b5: imul rbx, r11
    rbx = t130;

    // 0x14164f5b9: mov rcx, rbx
    rcx = v7858;

    // 0x14164f5bc: shr rcx, 0x3c
    rcx = t131;

    // 0x14164f5c0: mov r14, rbx
    r14 = v7858;

    // 0x14164f5c3: shr r14, 0x20
    r14 = t132;

    // 0x14164f5c7: shr r14, cl
    r14 = t133;

    // 0x14164f5d4: xor rcx, r10
    rcx = t134;

    // 0x14164f5d7: or rcx, rdi
    rcx = t135;

    // 0x14164f5da: xor r14, rbx
    r14 = t136;

    // 0x14164f5dd: imul r14, r11
    r14 = t137;

    // 0x14164f5e1: xor r14, rdx
    r14 = t138;

    // 0x14164f5ee: xor r10, r14
    r10 = t139;

    // 0x14164f5f1: imul rsi, r8
    rsi = t140;

    // 0x14164f5f5: mov r15, qword ptr [rbp - 0x50]
    r15 = v2808;

    // 0x14164f5fc: mov rax, qword ptr [rbp - 0x10]
    rax = v3788;

    // 0x14164f611: sub rdi, rsi
    rdi = t141;

    // 0x14164f614: imul rdi, r8
    rdi = v7960;

    // 0x14164f61b: or r10, rcx
    r10 = t142;

    // 0x14164f61e: sete r8b
    r8 = t143;

    // 0x14164f622: mov rbx, r8
    rbx = v7986;

    // 0x14164f62f: mov r11, r9
    r11 = v7849;

    // 0x14164f632: xor r11, r10
    r11 = t144;

    // 0x14164f635: imul r11, r10
    r11 = t145;

    // 0x14164f639: mov rcx, r11
    rcx = v8001;

    // 0x14164f63c: shr rcx, 0x3c
    rcx = t146;

    // 0x14164f640: mov r8, r11
    r8 = v8001;

    // 0x14164f643: shr r8, 0x20
    r8 = t147;

    // 0x14164f647: shr r8, cl
    r8 = t148;

    // 0x14164f64a: and ebx, eax
    rbx = t149;

    // 0x14164f650: xor r8, r11
    r8 = t150;

    // 0x14164f653: imul r8, r10
    r8 = t151;

    // 0x14164f657: xor r8, rdx
    r8 = t152;

    // 0x14164f661: add rdi, rsi
    rdi = t153;

    // 0x14164f664: mov rcx, r8
    rcx = v8060;

    // 0x14164f667: sub rcx, rdi
    rcx = t154;

    // 0x14164f674: add r8, rcx
    r8 = t155;

    // 0x14164f677: imul r8, rbx
    r8 = t156;

    // 0x14164f67b: add r8, rdi
    r8 = t157;

    // 0x14164f688: mov r9, qword ptr [rbp - 0x40]
    r9 = v3143;

    // 0x14164f68c: mov rdx, r9
    rdx = v8120;

    // 0x14164f68f: xor rdx, r10
    rdx = v8118;

    // 0x14164f696: mov rcx, rdx
    rcx = v8131;

    // 0x14164f69d: mov rdi, rdx
    rdi = v8131;

    // 0x14164f6b4: mov rbx, r9
    rbx = v8120;

    // 0x14164f6b7: xor rbx, r11
    rbx = v8167;

    // 0x14164f6be: mov rcx, rbx
    rcx = v8178;

    // 0x14164f6c5: mov rdx, rbx
    rdx = v8178;

    // 0x14164f6e7: mov r11, r9
    r11 = v8120;

    // 0x14164f6ea: xor r11, r10
    r11 = v8229;

    // 0x14164f6f1: mov rcx, r11
    rcx = v8240;

    // 0x14164f6f8: mov r14, r11
    r14 = v8240;

    // 0x14164f729: mov rbx, r15
    rbx = v7934;

    // 0x14164f72c: mov rax, qword ptr [rbp - 0x18]
    rax = v2857;

    // 0x14164f73d: sub r14, r8
    r14 = t158;

    // 0x14164f748: imul r14, rsi
    r14 = v8320;

    // 0x14164f767: mov r11, r9
    r11 = v8120;

    // 0x14164f76a: xor r11, r10
    r11 = v8372;

    // 0x14164f771: mov rcx, r11
    rcx = v8383;

    // 0x14164f778: mov r15, r11
    r15 = v8383;

    // 0x14164f77f: shr r15, cl
    r15 = v8398;

    // 0x14164f7af: mov r11, r9
    r11 = v8120;

    // 0x14164f7b2: xor r11, r10
    r11 = v8459;

    // 0x14164f7b9: mov rcx, r11
    rcx = v8470;

    // 0x14164f7c0: mov r15, r11
    r15 = v8470;

    // 0x14164f7de: sub r15, r8
    r15 = t159;

    // 0x14164f7e1: sub r15, r14
    r15 = t160;

    // 0x14164f7ee: add rdx, r15
    rdx = t161;

    // 0x14164f7fb: mov r15, r9
    r15 = v8120;

    // 0x14164f7fe: xor r15, rdi
    r15 = v8563;

    // 0x14164f805: mov rcx, r15
    rcx = v8574;

    // 0x14164f80c: mov r11, r15
    r11 = v8574;

    // 0x14164f820: mov r13, r9
    r13 = v8120;

    // 0x14164f823: xor r13, r12
    r13 = v8603;

    // 0x14164f82a: mov rcx, r13
    rcx = v8614;

    // 0x14164f831: mov r10, r13
    r10 = v8614;

    // 0x14164f84d: lea r15, [r14 + rdx]
    r15 = v8341;

    // 0x14164f851: add r15, r8
    r15 = t162;

    // 0x14164f856: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2827;

    // 0x14164f867: sub r13, r15
    r13 = t163;

    // 0x14164f86a: add r15, qword ptr [rbp - 0xc8]
    r15 = t164;

    // 0x14164f87c: add r15, r13
    r15 = v8700;

    // 0x14164f8a2: mov rax, r9
    rax = v8120;

    // 0x14164f8a5: xor rax, r11
    rax = v8770;

    // 0x14164f8ac: mov rcx, rax
    rcx = v8781;

    // 0x14164f8b3: mov r12, rax
    r12 = v8781;

    // 0x14164f8bd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5771;

    // 0x14164f8c1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5885;

    // 0x14164f8c8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6917;

    // 0x14164f8f9: mov r12, r9
    r12 = v8120;

    // 0x14164f8fc: xor r12, rax
    r12 = v8861;

    // 0x14164f903: mov rcx, r12
    rcx = v8872;

    // 0x14164f90a: mov r11, r12
    r11 = v8872;

    // 0x14164f91b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8757;

    // 0x14164f948: xor r9, rax
    r9 = v8956;

    // 0x14164f94f: mov rcx, r9
    rcx = v8965;

    // 0x14164f952: mov rsi, r9
    rsi = v8965;

    // 0x14164f96e: mov rax, r9
    rax = v9005;

    // 0x14164f971: sub rax, r8
    rax = t165;

    // 0x14164f974: sub rax, r14
    rax = t166;

    // 0x14164f977: sub rax, rdx
    rax = v9033;

    // 0x14164f97a: sub rax, r13
    rax = v9041;

    // 0x14164f987: add rsi, rax
    rsi = t167;

    // 0x14164f99b: mov r10, qword ptr [rbp - 0x80]
    r10 = v6951;

    // 0x14164f99f: mov r8, r10
    r8 = v9078;

    // 0x14164f9a2: xor r8, rax
    r8 = t168;

    // 0x14164f9a5: imul r8, rax
    r8 = t169;

    // 0x14164f9a9: mov rcx, r8
    rcx = v9089;

    // 0x14164f9ac: shr rcx, 0x3c
    rcx = t170;

    // 0x14164f9b0: mov rdx, r8
    rdx = v9089;

    // 0x14164f9b3: shr rdx, 0x20
    rdx = t171;

    // 0x14164f9b7: shr rdx, cl
    rdx = t172;

    // 0x14164f9be: add rsi, r15
    rsi = v8725;

    // 0x14164f9c5: xor rdx, r8
    rdx = t173;

    // 0x14164f9c8: imul rdx, rax
    rdx = t174;

    // 0x14164f9d6: mov rsi, r10
    rsi = v9078;

    // 0x14164f9d9: xor rsi, rax
    rsi = t175;

    // 0x14164f9dc: imul rsi, rax
    rsi = t176;

    // 0x14164f9e0: mov rcx, rsi
    rcx = v9163;

    // 0x14164f9e3: shr rcx, 0x3c
    rcx = t177;

    // 0x14164f9e7: mov r13, rsi
    r13 = v9163;

    // 0x14164f9ea: shr r13, 0x20
    r13 = t178;

    // 0x14164f9ee: shr r13, cl
    r13 = t179;

    // 0x14164f9f1: xor r13, rsi
    r13 = t180;

    // 0x14164f9f4: imul r13, rax
    r13 = t181;

    // 0x14164f9f8: xor r13, rdx
    r13 = t182;

    // 0x14164fa05: xor rax, r13
    rax = t183;

    // 0x14164fa08: mov r8, qword ptr [rbp - 0x70]
    r8 = v3374;

    // 0x14164fa0c: add rax, r8
    rax = t184;

    // 0x14164fa19: imul rcx, rax
    rcx = t185;

    // 0x14164fa1d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3013;

    // 0x14164fa21: sub rcx, rsi
    rcx = t186;

    // 0x14164fa2e: add rdx, rcx
    rdx = t187;

    // 0x14164fa31: imul rdx, qword ptr [rbp - 0x28]
    rdx = t188;

    // 0x14164fa36: mov rax, qword ptr [rbp - 0x68]
    rax = v8031;

    // 0x14164fa3a: or rax, qword ptr [rbp - 0x38]
    rax = t189;

    // 0x14164fa42: add rsi, rdx
    rsi = t190;

    // 0x14164fa45: mov r14, qword ptr [rbp - 0x50]
    r14 = v2808;

    // 0x14164fa77: mov r8, r9
    r8 = v9336;

    // 0x14164fa7d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3156;

    // 0x14164fa84: sub rcx, rsi
    rcx = t191;

    // 0x14164fa87: imul rcx, rax
    rcx = t192;

    // 0x14164fa8b: sub r8, rsi
    r8 = t193;

    // 0x14164fa8e: sub r8, rcx
    r8 = t194;

    // 0x14164fa91: mov rax, qword ptr [rbp - 0x98]
    rax = v3065;

    // 0x14164fa98: sub rax, rsi
    rax = t195;

    // 0x14164fa9b: sub rax, rcx
    rax = t196;

    // 0x14164fa9e: add rdx, rcx
    rdx = t197;

    // 0x14164faa1: add rcx, rsi
    rcx = t198;

    // 0x14164faa4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8501;

    // 0x14164faa8: or rsi, qword ptr [rbp - 0x30]
    rsi = v8328;

    // 0x14164fab3: imul r8, rsi
    r8 = v9386;

    // 0x14164fab7: sub rax, r8
    rax = t199;

    // 0x14164faba: add rdx, r8
    rdx = t200;

    // 0x14164fabd: add rcx, r8
    rcx = t201;

    // 0x14164fac0: mov r10, qword ptr [rbp - 0x58]
    r10 = v8708;

    // 0x14164fac8: add rdx, rax
    rdx = v9460;

    // 0x14164facb: add rcx, rax
    rcx = v9468;

    // 0x14164face: neg rdx
    rdx = t202;

    // 0x14164fadc: add rcx, rdx
    rcx = v9490;

    // 0x14164fadf: pshufd xmm4, xmm3, 0xee
    zmm4 = t203;

    // 0x14164fae4: movq r15, xmm3
    r15 = t204;

    // 0x14164fae9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3039;

    // 0x14164faf0: sub rsi, r15
    rsi = t205;

    // 0x14164faf3: movq r12, xmm4
    r12 = t206;

    // 0x14164faf8: mov r8, qword ptr [rbp - 0x158]
    r8 = v3026;

    // 0x14164faff: sbb r8, r12
    r8 = t207;

    // 0x14164fb06: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2827;

    // 0x14164fb11: mov r9, rbx
    r9 = v8912;

    // 0x14164fb1f: mov rax, qword ptr [rbp - 0xe8]
    rax = v8439;

    // 0x14164fb2d: mov rbx, qword ptr [rbp - 0x148]
    rbx = v2673;

    // 0x14164fb34: mov rax, qword ptr [rbp - 0x40]
    rax = v9122;

    // 0x14164fb44: setne cl
    rcx = t208;

    // 0x14164fb4a: or cl, dl
    rcx = t208;

    // 0x14164fb53: or r9, rdi
    r9 = v9663;

    // 0x14164fb56: mov rcx, r8
    rcx = v9548;

    // 0x14164fb5d: mov rax, r9
    rax = v9665;

    // 0x14164fb63: or rdx, rcx
    rdx = v9674;

    // 0x14164fb66: add rax, r15
    rax = v9532;

    // 0x14164fb69: adc rdx, r12
    rdx = t209;

    // 0x14164fb92: mov rax, qword ptr [rbp - 0x160]
    rax = v3052;

    // 0x14164fb99: sub rax, rcx
    rax = t210;

    // 0x14164fb9c: or r11, r10
    r11 = v9476;

    // 0x14164fb9f: mov r10, rdi
    r10 = v9663;

    // 0x14164fba2: or r10, r11
    r10 = v9766;

    // 0x14164fba9: add rax, rcx
    rax = v9749;

    // 0x14164fbb0: pshufd xmm3, xmm2, 0xee
    zmm3 = t211;

    // 0x14164fbb5: movq rcx, xmm2
    rcx = t212;

    // 0x14164fbba: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3091;

    // 0x14164fbc1: sub rdx, rcx
    rdx = t213;

    // 0x14164fbc4: movq rsi, xmm3
    rsi = t214;

    // 0x14164fbc9: mov rax, qword ptr [rbp - 0x170]
    rax = v3078;

    // 0x14164fbd0: sbb rax, rsi
    rax = t215;

    // 0x14164fbdb: mov r15, rax
    r15 = v9843;

    // 0x14164fbde: mov rax, r9
    rax = v9665;

    // 0x14164fbe4: or rdx, r15
    rdx = v9847;

    // 0x14164fbe7: add rax, rcx
    rax = v9808;

    // 0x14164fbea: adc rdx, rsi
    rdx = t216;

    // 0x14164fbf5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3104;

    // 0x14164fbfc: mov rax, rdx
    rax = v9901;

    // 0x14164fbff: and rax, 0xffffffffffff0000
    rax = t217;

    // 0x14164fc0c: or rcx, rax
    rcx = t218;

    // 0x14164fc0f: mov rax, rdx
    rax = v9901;

    // 0x14164fc12: sub rax, rcx
    rax = t219;

    // 0x14164fc19: add rax, rcx
    rax = v9914;

    // 0x14164fc31: mov r15, qword ptr [rbp - 0x180]
    r15 = v3130;

    // 0x14164fc38: imul rcx, r15
    rcx = t220;

    // 0x14164fc49: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7619;

    // 0x14164fc52: mov r8, qword ptr [rbp - 0x110]
    r8 = v7202;

    // 0x14164fc59: or r8, qword ptr [rbp - 0x108]
    r8 = t221;

    // 0x14164fc60: or r8, qword ptr [rbp - 0x20]
    r8 = t222;

    // 0x14164fc64: or r8, qword ptr [rbp - 0x118]
    r8 = t223;

    // 0x14164fc6b: or r8, rsi
    r8 = v10006;

    // 0x14164fc6e: imul r8, r15
    r8 = t224;

    // 0x14164fc7c: mov rdx, r8
    rdx = v10020;

    // 0x14164fc7f: imul rdx, rsi
    rdx = t225;

    // 0x14164fc83: add rdx, rcx
    rdx = t226;

    // 0x14164fc8a: imul rcx, r15
    rcx = t227;

    // 0x14164fc8e: add rcx, qword ptr [rbp - 0x140]
    rcx = v10042;

    // 0x14164fc95: imul r8, rax
    r8 = t228;

    // 0x14164fc99: imul r15, rsi
    r15 = t229;

    // 0x14164fc9d: add rcx, r8
    rcx = t230;

    // 0x14164fca0: add r15, r8
    r15 = t231;

    // 0x14164fca3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9430;

    // 0x14164fcaa: imul rcx, rdi
    rcx = v10062;

    // 0x14164fcae: add rdx, rcx
    rdx = t232;

    // 0x14164fcb1: sub r15, rcx
    r15 = t233;

    // 0x14164fcbd: mov r8, qword ptr [rbp - 0x138]
    r8 = v5189;

    // 0x14164fcc9: mov rcx, r15
    rcx = v10092;

    // 0x14164fcd0: add rcx, rdx
    rcx = v10084;

    // 0x14164fcd3: mov rsi, rcx
    rsi = v10134;

    // 0x14164fd18: mov ecx, r13d
    rcx = t234;

    // 0x14164fd1b: xor cl, 0x78
    rcx = t235;

    // 0x14164fd1e: add cl, 0xd5
    rcx = t236;

    // 0x14164fd2f: mov ecx, r13d
    rcx = t237;

    // 0x14164fd32: xor cl, 0x9c
    rcx = t238;

    // 0x14164fd35: add cl, 0x35
    rcx = t239;

    // 0x14164fd40: mov ecx, r13d
    rcx = t240;

    // 0x14164fd43: xor cl, 0x2f
    rcx = t241;

    // 0x14164fd46: add cl, 0x96
    rcx = t242;

    // 0x14164fd5c: xor r9, r13
    r9 = t243;

    // 0x14164fd5f: mov ecx, r13d
    rcx = t244;

    // 0x14164fd70: xor cl, 5
    rcx = t245;

    // 0x14164fd73: add cl, 0x1c
    rcx = t246;

    // 0x14164fd95: add rax, rcx
    rax = v10418;

    // 0x14164fd98: mov r13, qword ptr [rbp - 0x28]
    r13 = v7691;

    // 0x14164fda0: sub rcx, rax
    rcx = v10418;

    // 0x14164fda3: mov r8, qword ptr [rbp - 0x128]
    r8 = v6249;

    // 0x14164fdaa: add r8, rcx
    r8 = v10450;

    // 0x14164fdad: mov r15, qword ptr [rbp - 0x178]
    r15 = v3927;

    // 0x14164fdb4: add r15, rcx
    r15 = v10442;

    // 0x14164fdb7: add rcx, qword ptr [rbp - 0x130]
    rcx = v6816;

    // 0x14164fdbe: add rax, rsi
    rax = v10393;

    // 0x14164fdc1: mov r14, qword ptr [rbp - 0x20]
    r14 = v9261;

    // 0x14164fdc5: imul r8, r14
    r8 = t247;

    // 0x14164fdc9: sub r15, r8
    r15 = t248;

    // 0x14164fdcc: sub rcx, r8
    rcx = t249;

    // 0x14164fdcf: add rax, r8
    rax = v10488;

    // 0x14164fdd2: imul r15, rdi
    r15 = v10492;

    // 0x14164fdd6: sub rcx, r15
    rcx = t250;

    // 0x14164fdd9: add rax, r15
    rax = t251;

    // 0x14164fde0: add rax, rcx
    rax = v10528;

    // 0x14164fdea: mov rax, qword ptr [rbp - 0xc0]
    rax = v3156;

    // 0x14164fdf1: sub rax, qword ptr [rbp - 0x70]
    rax = t252;

    // 0x14164fdf5: sub rax, qword ptr [rbp - 0x80]
    rax = t253;

    // 0x14164fdf9: mov rcx, rax
    rcx = v10569;

    // 0x14164fe06: add rax, rcx
    rax = t254;

    // 0x14164fe0d: add rax, qword ptr [rbp - 0x60]
    rax = v9336;

    // 0x14164fe18: mov rax, qword ptr [rbp - 0x190]
    rax = v2981;

    // 0x14164fe23: add rax, qword ptr [rbp - 0x188]
    rax = v3606;

    // 0x14164fe3b: imul rax, r9
    rax = t255;

    // 0x14164fe49: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3169;

    // 0x14164fe50: imul rcx, r9
    rcx = t256;

    // 0x14164fe5e: add rsi, rcx
    rsi = t257;

    // 0x14164fe61: add rsi, rax
    rsi = t258;

    // 0x14164fe64: imul rsi, r13
    rsi = t259;

    // 0x14164fe72: sub rax, rsi
    rax = t260;

    // 0x14164fe75: add rsi, r9
    rsi = t261;

    // 0x14164fe78: imul r14, rax
    r14 = t262;

    // 0x14164fe7c: add rsi, r14
    rsi = t263;

    // 0x14164fe7f: sub rdx, rsi
    rdx = t264;

    // 0x14164fe8c: add rcx, rdx
    rcx = t265;

    // 0x14164fe8f: imul rcx, rdi
    rcx = v10713;

    // 0x14164fe93: sub rax, r14
    rax = t266;

    // 0x14164fe96: sub rax, rcx
    rax = t267;

    // 0x14164fe9d: add rcx, rsi
    rcx = t268;

    // 0x14164feaa: add rdx, rcx
    rdx = t269;

    // 0x14164fead: add rdx, rax
    rdx = v10755;

    // 0x14164feb7: pshufd xmm2, xmm1, 0xee
    zmm2 = t270;

    // 0x14164febc: movq rcx, xmm1
    rcx = t271;

    // 0x14164fec1: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3195;

    // 0x14164fec8: sub rdx, rcx
    rdx = t272;

    // 0x14164fecb: movq rsi, xmm2
    rsi = t273;

    // 0x14164fed0: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3182;

    // 0x14164fed7: sbb rax, rsi
    rax = t274;

    // 0x14164feda: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9665;

    // 0x14164fee2: mov r9, rax
    r9 = v10811;

    // 0x14164fee5: mov rax, rdi
    rax = v10809;

    // 0x14164feeb: or rdx, r9
    rdx = v10815;

    // 0x14164feee: add rax, rcx
    rax = v10785;

    // 0x14164fef1: adc rdx, rsi
    rdx = t275;

    // 0x14164ff02: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3208;

    // 0x14164ff09: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4911;

    // 0x14164ff10: sub rax, rcx
    rax = v10869;

    // 0x14164ff17: add rax, rcx
    rax = v10871;

    // 0x14164ff21: pshufd xmm1, xmm0, 0xee
    zmm1 = t276;

    // 0x14164ff26: movq rcx, xmm0
    rcx = t277;

    // 0x14164ff2b: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3234;

    // 0x14164ff32: sub rdx, rcx
    rdx = t278;

    // 0x14164ff35: movq rsi, xmm1
    rsi = t279;

    // 0x14164ff3a: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3221;

    // 0x14164ff41: sbb rax, rsi
    rax = t280;

    // 0x14164ff48: mov r8, rax
    r8 = v10931;

    // 0x14164ff4b: mov rax, rdi
    rax = v10809;

    // 0x14164ff51: or rdx, r8
    rdx = v10935;

    // 0x14164ff54: add rax, rcx
    rax = v10907;

    // 0x14164ff57: adc rdx, rsi
    rdx = t281;

    // 0x14164ff72: add rax, qword ptr [rbp - 0x90]
    rax = t282;

    // 0x14164ff79: imul rax, r13
    rax = t283;

    // 0x14164ff7d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8060;

    // 0x14164ff84: sub rdx, rax
    rdx = t284;

    // 0x14164ff91: add rcx, rdx
    rcx = t285;

    // 0x14164ff94: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8031;

    // 0x14164ff98: imul rcx, rdi
    rcx = t286;

    // 0x14164ff9c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9005;

    // 0x14164ffa0: sub rdx, rax
    rdx = t287;

    // 0x14164ffa3: sub rdx, rcx
    rdx = t288;

    // 0x14164ffa6: mov rsi, rdx
    rsi = v11039;

    // 0x14164ffb3: add rdx, rsi
    rdx = t289;

    // 0x14164ffb6: add rax, qword ptr [rbp - 0xc8]
    rax = t290;

    // 0x14164ffbd: add rax, rcx
    rax = t291;

    // 0x14164ffca: add rcx, rax
    rcx = t292;

    // 0x14164ffcd: mov r11, qword ptr [rbp - 0x88]
    r11 = v9069;

    // 0x14164ffd8: add rcx, rdx
    rcx = v11077;

    // 0x14164ffec: imul rax, r13
    rax = t293;

    // 0x14164fffa: imul rdx, r13
    rdx = t294;

    // 0x141650008: add rcx, rdx
    rcx = t295;

    // 0x14165000b: imul rcx, qword ptr [rbp - 0x38]
    rcx = v11124;

    // 0x141650010: sub rdx, rcx
    rdx = t296;

    // 0x14165001d: add rsi, rdx
    rsi = t297;

    // 0x141650020: imul rsi, rdi
    rsi = t298;

    // 0x141650024: sub rdx, rsi
    rdx = t299;

    // 0x141650031: add rdi, rdx
    rdi = t300;

    // 0x141650034: imul rdi, qword ptr [rbp - 0x30]
    rdi = v11168;

    // 0x141650039: sub rdx, rdi
    rdx = t301;

    // 0x141650046: add r8, rdx
    r8 = t302;

    // 0x14165004e: sub rdx, r8
    rdx = v11180;

    // 0x14165005b: add r9, rdx
    r9 = t303;

    // 0x141650063: sub rdx, r9
    rdx = v11202;

    // 0x141650070: add r10, rdx
    r10 = t304;

    // 0x141650077: add rax, qword ptr [rbp - 0xd0]
    rax = t305;

    // 0x14165007e: add rax, rcx
    rax = t306;

    // 0x141650081: add rax, rsi
    rax = t307;

    // 0x141650084: add rax, rdi
    rax = t308;

    // 0x141650087: add rax, r8
    rax = v11270;

    // 0x14165008a: add rax, r9
    rax = v11278;

    // 0x14165008d: add rax, r10
    rax = v11286;

    // 0x14165009a: add rcx, rax
    rcx = t309;

    // 0x14165009d: add rcx, qword ptr [rbp - 0x40]
    rcx = t310;

    // 0x1416500a1: mov r12, rbx
    r12 = v9608;

    // 0x1416500ab: pop rbp
    rbp = v2057;

    // 0x1403ce784: mov rsp, r12
    rsp = v11320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9521;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = t311;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9786;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = t312;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9935;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10142;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10540;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10593;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10618;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10763;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t313;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10885;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t314;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146888: mov rdi, r9
    rdi = v11380;

    // 0x14014688b: mov ebx, edx
    rbx = 0x0;

    // 0x14014688d: mov rsi, rcx
    rsi = v11348;

    // 0x14014689a: imul r9, rdx
    r9 = t315;

    // 0x14014689e: mov r14, r9
    r14 = v11530;

    // 0x1401468a1: shr r14, 0x20
    r14 = t316;

    // 0x1401468a5: mov rcx, r9
    rcx = v11530;

    // 0x1401468a8: shr rcx, 0x3c
    rcx = t317;

    // 0x1401468ac: shr r14, cl
    r14 = t318;

    // 0x1401468c3: xor r14, r9
    r14 = t319;

    // 0x1401468c6: imul r14, rdx
    r14 = t320;

    // 0x1401468ca: xor r14, rdi
    r14 = t321;

    // 0x1401468cd: shl rsi, 0x2e
    rsi = t322;

    // 0x1401468d1: or rsi, r8
    rsi = t323;

    // 0x1401468e7: imul rdx, r14
    rdx = t324;

    // 0x1401468f5: xor rcx, rdi
    rcx = t325;

    // 0x1401468f8: xor rcx, rdx
    rcx = t326;

    // 0x140146975: imul r8, r14
    r8 = t327;

    // 0x140146983: xor rdx, r8
    rdx = t328;

    // 0x140146986: imul r9d, r14d, 0xffffddd3
    r9 = t329;

    // 0x14014698d: xor r9d, 0xec73
    r9 = t330;

    // 0x140146994: and rax, rsi
    rax = t331;

    // 0x140146997: shr rsi, 0x3a
    rsi = t332;

    // 0x14014699b: mov r8d, ecx
    r8 = t333;

    // 0x14014699e: and r8d, 3
    r8 = t334;

    // 0x1401469a2: shr rcx, 2
    rcx = t335;

    // 0x1401469a6: imul r10, r14
    r10 = t336;

    // 0x1401469b1: sub r11, r10
    r11 = t337;

    // 0x1401469be: call r11
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t338;
    *(uint8_t*)0x7fff001fee4e = t339;
    *(uint8_t*)0x7fff001fee4d = t340;
    *(uint8_t*)0x7fff001fee4c = t341;
    *(uint8_t*)0x7fff001fee4b = t342;
    *(uint8_t*)0x7fff001fee4a = t343;
    *(uint8_t*)0x7fff001fee49 = t344;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t345;
    *(uint8_t*)0x7fff001fee76 = t346;
    *(uint8_t*)0x7fff001fee75 = t347;
    *(uint8_t*)0x7fff001fee74 = t348;
    *(uint8_t*)0x7fff001fee73 = t349;
    *(uint8_t*)0x7fff001fee72 = t350;
    *(uint8_t*)0x7fff001fee71 = t351;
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
    *(uint8_t*)0x7fff001fee97 = t352;
    *(uint8_t*)0x7fff001fee96 = t353;
    *(uint8_t*)0x7fff001fee95 = t354;
    *(uint8_t*)0x7fff001fee94 = t355;
    *(uint8_t*)0x7fff001fee93 = t356;
    *(uint8_t*)0x7fff001fee92 = t357;
    *(uint8_t*)0x7fff001fee91 = t358;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t366;
    *(uint8_t*)0x7fff001fee26 = t367;
    *(uint8_t*)0x7fff001fee25 = t368;
    *(uint8_t*)0x7fff001fee24 = t369;
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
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
    *(uint8_t*)0x7fff001fef2f = t373;
    *(uint8_t*)0x7fff001fef2e = t374;
    *(uint8_t*)0x7fff001fef2d = t375;
    *(uint8_t*)0x7fff001fef2c = t376;
    *(uint8_t*)0x7fff001fef2b = t377;
    *(uint8_t*)0x7fff001fef2a = t378;
    *(uint8_t*)0x7fff001fef29 = t379;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t387;
    *(uint8_t*)0x7fff001fef46 = t388;
    *(uint8_t*)0x7fff001fef45 = t389;
    *(uint8_t*)0x7fff001fef44 = t390;
    *(uint8_t*)0x7fff001fef43 = t391;
    *(uint8_t*)0x7fff001fef42 = t392;
    *(uint8_t*)0x7fff001fef41 = t393;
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
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t401;
    *(uint8_t*)0x7fff001fef96 = t402;
    *(uint8_t*)0x7fff001fef95 = t403;
    *(uint8_t*)0x7fff001fef94 = t404;
    *(uint8_t*)0x7fff001fef93 = t405;
    *(uint8_t*)0x7fff001fef92 = t406;
    *(uint8_t*)0x7fff001fef91 = t407;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140492795: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401684f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016850a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14164e6c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14164e6fd: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf88309e3f2a3b9ea;

    // 0x14164e704: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2827;

    // 0x14164e715: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1290faf83a03a992;

    // 0x14164e71c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x14164e72a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1290faf83a03a991;

    // 0x14164e730: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14164e79a: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t422;
    *(uint8_t*)0x7fff001feca6 = t423;
    *(uint8_t*)0x7fff001feca5 = t424;
    *(uint8_t*)0x7fff001feca4 = t425;
    *(uint8_t*)0x7fff001feca3 = t426;
    *(uint8_t*)0x7fff001feca2 = t427;
    *(uint8_t*)0x7fff001feca1 = t428;
    *(uint64_t*)0x7fff001feca0 = v2981;

    // 0x14164e7a5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xa;
    *(uint8_t*)0x7fff001fed6e = 0xd2;
    *(uint8_t*)0x7fff001fed6d = 0x8f;
    *(uint8_t*)0x7fff001fed6c = 0xdc;
    *(uint8_t*)0x7fff001fed6b = 0xc4;
    *(uint8_t*)0x7fff001fed6a = 0x68;
    *(uint8_t*)0x7fff001fed69 = 0x6b;
    *(uint64_t*)0x7fff001fed68 = v3000;

    // 0x14164e7b1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t429;
    *(uint8_t*)0x7fff001fedd6 = t430;
    *(uint8_t*)0x7fff001fedd5 = t431;
    *(uint8_t*)0x7fff001fedd4 = t432;
    *(uint8_t*)0x7fff001fedd3 = t433;
    *(uint8_t*)0x7fff001fedd2 = t434;
    *(uint8_t*)0x7fff001fedd1 = t435;
    *(uint64_t*)0x7fff001fedd0 = v3013;

    // 0x14164e7ba: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3026;

    // 0x14164e7c6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3039;

    // 0x14164e7d2: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t436;
    *(uint8_t*)0x7fff001fecd6 = t437;
    *(uint8_t*)0x7fff001fecd5 = t438;
    *(uint8_t*)0x7fff001fecd4 = t439;
    *(uint8_t*)0x7fff001fecd3 = t440;
    *(uint8_t*)0x7fff001fecd2 = t441;
    *(uint8_t*)0x7fff001fecd1 = t442;
    *(uint64_t*)0x7fff001fecd0 = v3052;

    // 0x14164e7de: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t443;
    *(uint8_t*)0x7fff001fed9e = t444;
    *(uint8_t*)0x7fff001fed9d = t445;
    *(uint8_t*)0x7fff001fed9c = t446;
    *(uint8_t*)0x7fff001fed9b = t447;
    *(uint8_t*)0x7fff001fed9a = t448;
    *(uint8_t*)0x7fff001fed99 = t449;
    *(uint64_t*)0x7fff001fed98 = v3065;

    // 0x14164e7ea: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3078;

    // 0x14164e7f6: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3091;

    // 0x14164e805: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t450;
    *(uint8_t*)0x7fff001fed86 = t451;
    *(uint8_t*)0x7fff001fed85 = t452;
    *(uint8_t*)0x7fff001fed84 = t453;
    *(uint8_t*)0x7fff001fed83 = t454;
    *(uint8_t*)0x7fff001fed82 = t455;
    *(uint8_t*)0x7fff001fed81 = t456;
    *(uint64_t*)0x7fff001fed80 = v3104;

    // 0x14164e814: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3117;

    // 0x14164e823: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t457;
    *(uint8_t*)0x7fff001fecb6 = t458;
    *(uint8_t*)0x7fff001fecb5 = t459;
    *(uint8_t*)0x7fff001fecb4 = t460;
    *(uint8_t*)0x7fff001fecb3 = t461;
    *(uint8_t*)0x7fff001fecb2 = t462;
    *(uint8_t*)0x7fff001fecb1 = t463;
    *(uint64_t*)0x7fff001fecb0 = v3130;

    // 0x14164e832: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3143;

    // 0x14164e83e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t464;
    *(uint8_t*)0x7fff001fed76 = t465;
    *(uint8_t*)0x7fff001fed75 = t466;
    *(uint8_t*)0x7fff001fed74 = t467;
    *(uint8_t*)0x7fff001fed73 = t468;
    *(uint8_t*)0x7fff001fed72 = t469;
    *(uint8_t*)0x7fff001fed71 = t470;
    *(uint64_t*)0x7fff001fed70 = v3156;

    // 0x14164e84d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t471;
    *(uint8_t*)0x7fff001fed7e = t472;
    *(uint8_t*)0x7fff001fed7d = t473;
    *(uint8_t*)0x7fff001fed7c = t474;
    *(uint8_t*)0x7fff001fed7b = t475;
    *(uint8_t*)0x7fff001fed7a = t476;
    *(uint8_t*)0x7fff001fed79 = t477;
    *(uint64_t*)0x7fff001fed78 = v3169;

    // 0x14164e85c: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3182;

    // 0x14164e86b: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3195;

    // 0x14164e87a: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t478;
    *(uint8_t*)0x7fff001fec8e = t479;
    *(uint8_t*)0x7fff001fec8d = t480;
    *(uint8_t*)0x7fff001fec8c = t481;
    *(uint8_t*)0x7fff001fec8b = t482;
    *(uint8_t*)0x7fff001fec8a = t483;
    *(uint8_t*)0x7fff001fec89 = t484;
    *(uint64_t*)0x7fff001fec88 = v3208;

    // 0x14164e889: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3221;

    // 0x14164e898: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3234;

    // 0x14164e89f: movdqu xmm1, xmmword ptr [rdi + rcx]
    *(bytes<0>*)<sym> = t485;

    // 0x14164e8ae: movdqu xmm0, xmmword ptr [r10 + rax]
    *(bytes<0>*)<sym> = t486;

    // 0x14164e8e8: movdqu xmm3, xmmword ptr [r10 + rax]
    *(bytes<0>*)<sym> = t487;

    // 0x14164e922: movdqu xmm2, xmmword ptr [r10 + rax]
    *(bytes<0>*)<sym> = t488;

    // 0x14164e965: movdqu xmmword ptr [r11 + r10], xmm2
    *(uint8_t*)0x7fff001ff14f = v1151;
    *(uint8_t*)0x7fff001ff14e = v1149;
    *(uint8_t*)0x7fff001ff14d = v1147;
    *(uint8_t*)0x7fff001ff14c = v1145;
    *(uint8_t*)0x7fff001ff14b = v1143;
    *(uint8_t*)0x7fff001ff14a = v1141;
    *(uint8_t*)0x7fff001ff149 = v1139;
    *(uint8_t*)0x7fff001ff148 = v1137;
    *(uint8_t*)0x7fff001ff147 = v1135;
    *(uint8_t*)0x7fff001ff146 = v1133;
    *(uint8_t*)0x7fff001ff145 = v1131;
    *(uint8_t*)0x7fff001ff144 = v1129;
    *(uint8_t*)0x7fff001ff143 = v1127;
    *(uint8_t*)0x7fff001ff142 = v1125;
    *(uint8_t*)0x7fff001ff141 = v1123;
    *(uint128_t*)0x7fff001ff140 = v3360;

    // 0x14164e99f: movdqu xmmword ptr [r11 + r10], xmm3
    *(uint8_t*)0x7fff001ff13f = v1119;
    *(uint8_t*)0x7fff001ff13e = v1117;
    *(uint8_t*)0x7fff001ff13d = v1115;
    *(uint8_t*)0x7fff001ff13c = v1113;
    *(uint8_t*)0x7fff001ff13b = v1111;
    *(uint8_t*)0x7fff001ff13a = v1109;
    *(uint8_t*)0x7fff001ff139 = v1107;
    *(uint8_t*)0x7fff001ff138 = v1105;
    *(uint8_t*)0x7fff001ff137 = v1103;
    *(uint8_t*)0x7fff001ff136 = v1101;
    *(uint8_t*)0x7fff001ff135 = v1099;
    *(uint8_t*)0x7fff001ff134 = v1097;
    *(uint8_t*)0x7fff001ff133 = v1095;
    *(uint8_t*)0x7fff001ff132 = v1093;
    *(uint8_t*)0x7fff001ff131 = v1091;
    *(uint128_t*)0x7fff001ff130 = v3306;

    // 0x14164e9d9: movdqu xmmword ptr [r11 + r10], xmm0
    *(uint8_t*)0x7fff001ff12f = v1087;
    *(uint8_t*)0x7fff001ff12e = v1085;
    *(uint8_t*)0x7fff001ff12d = v1083;
    *(uint8_t*)0x7fff001ff12c = v1081;
    *(uint8_t*)0x7fff001ff12b = v1079;
    *(uint8_t*)0x7fff001ff12a = v1077;
    *(uint8_t*)0x7fff001ff129 = v1075;
    *(uint8_t*)0x7fff001ff128 = v1073;
    *(uint8_t*)0x7fff001ff127 = v1071;
    *(uint8_t*)0x7fff001ff126 = v1069;
    *(uint8_t*)0x7fff001ff125 = v1067;
    *(uint8_t*)0x7fff001ff124 = v1065;
    *(uint8_t*)0x7fff001ff123 = v1063;
    *(uint8_t*)0x7fff001ff122 = v1061;
    *(uint8_t*)0x7fff001ff121 = v1059;
    *(uint128_t*)0x7fff001ff120 = v3252;

    // 0x14164e9ec: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3374;

    // 0x14164e9f3: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf1;
    *(uint64_t*)0x7fff001feca8 = v3606;

    // 0x14164ea01: movdqu xmmword ptr [r9 + r10], xmm1
    *(uint8_t*)0x7fff001ff11f = v1055;
    *(uint8_t*)0x7fff001ff11e = v1053;
    *(uint8_t*)0x7fff001ff11d = v1051;
    *(uint8_t*)0x7fff001ff11c = v1049;
    *(uint8_t*)0x7fff001ff11b = v1047;
    *(uint8_t*)0x7fff001ff11a = v1045;
    *(uint8_t*)0x7fff001ff119 = v1043;
    *(uint8_t*)0x7fff001ff118 = v1041;
    *(uint8_t*)0x7fff001ff117 = v1039;
    *(uint8_t*)0x7fff001ff116 = v1037;
    *(uint8_t*)0x7fff001ff115 = v1035;
    *(uint8_t*)0x7fff001ff114 = v1033;
    *(uint8_t*)0x7fff001ff113 = v1031;
    *(uint8_t*)0x7fff001ff112 = v1029;
    *(uint8_t*)0x7fff001ff111 = v1027;
    *(uint128_t*)0x7fff001ff110 = v3247;

    // 0x14164ea16: mov word ptr [rdi + rcx], bx
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint8_t*)0x600000000400 = 0x0;
    *(uint16_t*)0x600000000400 = 0x0;

    // 0x14164ea52: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0xc6;
    *(uint8_t*)0x7fff001fed96 = 0xf0;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xfe;
    *(uint32_t*)0x7fff001fed94 = 0xc6f0fffe;

    // 0x14164ea72: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2b11d34da1cbb9b0;

    // 0x14164ea75: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x91;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xd2;
    *(uint8_t*)0x7fff001fede4 = 0x10;
    *(uint8_t*)0x7fff001fede3 = 0x39;
    *(uint8_t*)0x7fff001fede2 = 0xe;
    *(uint8_t*)0x7fff001fede1 = 0xbd;
    *(uint64_t*)0x7fff001fede0 = v2808;

    // 0x14164ea7d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3788;

    // 0x14164ea8b: mov word ptr [rdx + rdi], si
    *(uint8_t*)0x60000000043f = 0xff;
    *(uint8_t*)0x60000000043e = 0xfe;
    *(uint16_t*)0x60000000043e = 0xfffe;

    // 0x14164eb0c: mov ebx, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x14164eb0f: and ebx, 0x7ffffc
    *(bytes<0>*)<sym> = t490;

    // 0x14164eb15: lea edi, [rdx + r8]
    *(bytes<0>*)<sym> = t489;

    // 0x14164eb19: and edi, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x14164eb2f: mov r10d, esi
    *(bytes<0>*)<sym> = t492;

    // 0x14164eb32: and r10d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x14164eb35: mov dword ptr [rbp - 0x38], r10d
    *(uint8_t*)0x7fff001fedfb = t494;
    *(uint8_t*)0x7fff001fedfa = t495;
    *(uint8_t*)0x7fff001fedf9 = t496;
    *(uint32_t*)0x7fff001fedf8 = v3998;

    // 0x14164eb3c: cmp r9d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x14164eb43: lea r15d, [r10 + rsi]
    *(bytes<0>*)<sym> = t498;

    // 0x14164eb4a: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14164eb5b: and r12d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x14164eb6c: add r14d, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x14164eb72: cmp r11d, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x14164eb7c: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t499;

    // 0x14164eb87: and r11d, r10d
    *(bytes<0>*)<sym> = t502;

    // 0x14164eb8a: or r11d, r13d
    *(bytes<0>*)<sym> = t503;

    // 0x14164eb8d: add r11d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x14164ebaa: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3927;

    // 0x14164ebdb: cmp r14, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164ec7f: lea r12d, [rax + r8]
    *(bytes<0>*)<sym> = t489;

    // 0x14164ec83: and r12d, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x14164ec8c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4453;

    // 0x14164ec99: cmp ebx, r12d
    *(bytes<0>*)<sym> = t506;

    // 0x14164ec9f: add edi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x14164eca1: add esi, edi
    *(bytes<0>*)<sym> = t508;

    // 0x14164eca3: and ecx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x14164ecb3: add esi, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x14164ecb8: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = t510;

    // 0x14164ecc0: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t511;

    // 0x14164ecc9: and ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x14164eccb: or ecx, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x14164eccd: add ecx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x14164ece3: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t515;
    *(uint8_t*)0x7fff001fedfe = t516;
    *(uint8_t*)0x7fff001fedfd = t517;
    *(uint8_t*)0x7fff001fedfc = t518;
    *(uint8_t*)0x7fff001fedfb = t519;
    *(uint8_t*)0x7fff001fedfa = t520;
    *(uint8_t*)0x7fff001fedf9 = t521;
    *(uint64_t*)0x7fff001fedf8 = v4637;

    // 0x14164ed36: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4733;

    // 0x14164ed58: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4724;

    // 0x14164eda9: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4992;

    // 0x14164ede7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t522;
    *(uint8_t*)0x7fff001fedce = t523;
    *(uint8_t*)0x7fff001fedcd = t524;
    *(uint8_t*)0x7fff001fedcc = t525;
    *(uint8_t*)0x7fff001fedcb = t526;
    *(uint8_t*)0x7fff001fedca = t527;
    *(uint8_t*)0x7fff001fedc9 = t528;
    *(uint64_t*)0x7fff001fedc8 = v5100;

    // 0x14164edfa: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14164ee0f: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14164ee15: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164ee55: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5189;

    // 0x14164ee92: cmp r14w, word ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164eec0: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4911;

    // 0x14164eed6: cmp word ptr [rbp - 0x58], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164eedf: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164eeee: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164eef5: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164ef1e: mov dword ptr [rbp - 0x30], r15d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14164ef9a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5771;

    // 0x14164effe: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5885;

    // 0x14164f053: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f05a: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x163e27b;

    // 0x14164f092: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f0a0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f0b1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ae63a3;

    // 0x14164f13f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6366;

    // 0x14164f17e: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f1ba: cmp r10, r9
    *(bytes<0>*)<sym> = v6344;

    // 0x14164f1c0: cmp rcx, r9
    *(bytes<0>*)<sym> = v6390;

    // 0x14164f1e3: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x47c8ba93;

    // 0x14164f20e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f21b: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f224: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x68e7dcf5;

    // 0x14164f24e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xb4;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0xee;
    *(uint8_t*)0x7fff001fed04 = 0x7a;
    *(uint8_t*)0x7fff001fed03 = 0xc7;
    *(uint8_t*)0x7fff001fed02 = 0xc8;
    *(uint8_t*)0x7fff001fed01 = 0xba;
    *(uint64_t*)0x7fff001fed00 = v6816;

    // 0x14164f258: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0xf;
    *(uint8_t*)0x7fff001fed0e = 0x7b;
    *(uint8_t*)0x7fff001fed0d = 0x5c;
    *(uint8_t*)0x7fff001fed0c = 0xc7;
    *(uint8_t*)0x7fff001fed0b = 0x47;
    *(uint8_t*)0x7fff001fed0a = 0x63;
    *(uint8_t*)0x7fff001fed09 = 0xe2;
    *(uint64_t*)0x7fff001fed08 = v6249;

    // 0x14164f2ac: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6917;

    // 0x14164f315: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t529;
    *(uint8_t*)0x7fff001feda6 = t530;
    *(uint8_t*)0x7fff001feda5 = t531;
    *(uint8_t*)0x7fff001feda4 = t532;
    *(uint8_t*)0x7fff001feda3 = t533;
    *(uint8_t*)0x7fff001feda2 = t534;
    *(uint8_t*)0x7fff001feda1 = t535;
    *(uint64_t*)0x7fff001feda0 = v7051;

    // 0x14164f33e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7102;

    // 0x14164f355: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t536;
    *(uint8_t*)0x7fff001fedb6 = t537;
    *(uint8_t*)0x7fff001fedb5 = t538;
    *(uint8_t*)0x7fff001fedb4 = t539;
    *(uint8_t*)0x7fff001fedb3 = t540;
    *(uint8_t*)0x7fff001fedb2 = t541;
    *(uint8_t*)0x7fff001fedb1 = t542;
    *(uint64_t*)0x7fff001fedb0 = v6951;

    // 0x14164f38d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7202;

    // 0x14164f3d5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7294;

    // 0x14164f41e: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14164f4cb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x1f;
    *(uint8_t*)0x7fff001fed3e = 0xfc;
    *(uint8_t*)0x7fff001fed3d = 0xdf;
    *(uint8_t*)0x7fff001fed3c = 0x6f;
    *(uint8_t*)0x7fff001fed3b = 0xb4;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0x6c;
    *(uint64_t*)0x7fff001fed38 = v7565;

    // 0x14164f4ee: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7619;

    // 0x14164f529: and r8d, edx
    *(bytes<0>*)<sym> = t543;

    // 0x14164f52c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t544;
    *(uint8_t*)0x7fff001fee0e = t545;
    *(uint8_t*)0x7fff001fee0d = t546;
    *(uint8_t*)0x7fff001fee0c = t547;
    *(uint8_t*)0x7fff001fee0b = t548;
    *(uint8_t*)0x7fff001fee0a = t549;
    *(uint8_t*)0x7fff001fee09 = t550;
    *(uint64_t*)0x7fff001fee08 = v7691;

    // 0x14164f603: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7940;

    // 0x14164f64a: and ebx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x14164f64c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t552;
    *(uint8_t*)0x7fff001fedce = t553;
    *(uint8_t*)0x7fff001fedcd = t554;
    *(uint8_t*)0x7fff001fedcc = t555;
    *(uint8_t*)0x7fff001fedcb = t556;
    *(uint8_t*)0x7fff001fedca = t557;
    *(uint8_t*)0x7fff001fedc9 = t558;
    *(uint64_t*)0x7fff001fedc8 = v8031;

    // 0x14164f65a: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t559;
    *(uint8_t*)0x7fff001fed16 = t560;
    *(uint8_t*)0x7fff001fed15 = t561;
    *(uint8_t*)0x7fff001fed14 = t562;
    *(uint8_t*)0x7fff001fed13 = t563;
    *(uint8_t*)0x7fff001fed12 = t564;
    *(uint8_t*)0x7fff001fed11 = t565;
    *(uint64_t*)0x7fff001fed10 = v8060;

    // 0x14164f744: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8328;

    // 0x14164f74f: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x8f;
    *(uint8_t*)0x7fff001fed46 = 0xb5;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xfc;
    *(uint8_t*)0x7fff001fed42 = 0xeb;
    *(uint8_t*)0x7fff001fed41 = 0x78;
    *(uint64_t*)0x7fff001fed40 = v8345;

    // 0x14164f79b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x2a;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0xc3;
    *(uint8_t*)0x7fff001fed4a = 0x2;
    *(uint8_t*)0x7fff001fed49 = 0xeb;
    *(uint64_t*)0x7fff001fed48 = v8439;

    // 0x14164f7d0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8501;

    // 0x14164f874: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8708;

    // 0x14164f88e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b78e082ce6e2ac7;

    // 0x14164f894: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8757;

    // 0x14164f8cc: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x68;
    *(uint64_t*)0x7fff001ff008 = v8814;

    // 0x14164f8e4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x210fff772874f5a1;

    // 0x14164f8eb: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14164f937: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e4888d182318989;

    // 0x14164f96a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x2a;
    *(uint8_t*)0x7fff001fedbe = 0x63;
    *(uint8_t*)0x7fff001fedbd = 0x22;
    *(uint8_t*)0x7fff001fedbc = 0xc;
    *(uint8_t*)0x7fff001fedbb = 0xbd;
    *(uint8_t*)0x7fff001fedba = 0x96;
    *(uint8_t*)0x7fff001fedb9 = 0xab;
    *(uint64_t*)0x7fff001fedb8 = v9005;

    // 0x14164f9c1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t566;
    *(uint8_t*)0x7fff001fedf6 = t567;
    *(uint8_t*)0x7fff001fedf5 = t568;
    *(uint8_t*)0x7fff001fedf4 = t569;
    *(uint8_t*)0x7fff001fedf3 = t570;
    *(uint8_t*)0x7fff001fedf2 = t571;
    *(uint8_t*)0x7fff001fedf1 = t572;
    *(uint64_t*)0x7fff001fedf0 = v9122;

    // 0x14164fa3e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t573;
    *(uint8_t*)0x7fff001fee16 = t574;
    *(uint8_t*)0x7fff001fee15 = t575;
    *(uint8_t*)0x7fff001fee14 = t576;
    *(uint8_t*)0x7fff001fee13 = t577;
    *(uint8_t*)0x7fff001fee12 = t578;
    *(uint8_t*)0x7fff001fee11 = t579;
    *(uint64_t*)0x7fff001fee10 = v9261;

    // 0x14164fa5f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xf3;
    *(uint8_t*)0x7fff001fedb6 = 0x1d;
    *(uint8_t*)0x7fff001fedb5 = 0x29;
    *(uint8_t*)0x7fff001fedb4 = 0x36;
    *(uint8_t*)0x7fff001fedb3 = 0x35;
    *(uint8_t*)0x7fff001fedb2 = 0xbe;
    *(uint8_t*)0x7fff001fedb1 = 0x27;
    *(uint64_t*)0x7fff001fedb0 = v9308;

    // 0x14164fa73: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf3;
    *(uint64_t*)0x7fff001fedd0 = v9336;

    // 0x14164faac: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9430;

    // 0x14164fad5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9069;

    // 0x14164fadf: pshufd xmm4, xmm3, 0xee
    *(bytes<0>*)<sym> = t580;

    // 0x14164fb38: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t581;
    *(uint8_t*)0x7fff001fee46 = t582;
    *(uint8_t*)0x7fff001fee45 = t583;
    *(uint8_t*)0x7fff001fee44 = t584;
    *(uint8_t*)0x7fff001fee43 = t585;
    *(uint8_t*)0x7fff001fee42 = t586;
    *(uint8_t*)0x7fff001fee41 = t587;
    *(uint64_t*)0x7fff001fee40 = v9610;

    // 0x14164fb3b: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t588;
    *(uint8_t*)0x7fff001fee4e = t589;
    *(uint8_t*)0x7fff001fee4d = t590;
    *(uint8_t*)0x7fff001fee4c = t591;
    *(uint8_t*)0x7fff001fee4b = t592;
    *(uint8_t*)0x7fff001fee4a = t593;
    *(uint8_t*)0x7fff001fee49 = t594;
    *(uint64_t*)0x7fff001fee48 = v9521;

    // 0x14164fb6c: mov qword ptr [rbx + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = t595;
    *(uint8_t*)0x7fff001fee5e = t596;
    *(uint8_t*)0x7fff001fee5d = t597;
    *(uint8_t*)0x7fff001fee5c = t598;
    *(uint8_t*)0x7fff001fee5b = t599;
    *(uint8_t*)0x7fff001fee5a = t600;
    *(uint8_t*)0x7fff001fee59 = t601;
    *(uint64_t*)0x7fff001fee58 = v9700;

    // 0x14164fb70: mov qword ptr [rbx + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = v1103;
    *(uint8_t*)0x7fff001fee56 = v1101;
    *(uint8_t*)0x7fff001fee55 = v1099;
    *(uint8_t*)0x7fff001fee54 = v1097;
    *(uint8_t*)0x7fff001fee53 = v1095;
    *(uint8_t*)0x7fff001fee52 = v1093;
    *(uint8_t*)0x7fff001fee51 = v1091;
    *(uint64_t*)0x7fff001fee50 = v9692;

    // 0x14164fbac: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x3f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf3;
    *(uint64_t*)0x7fff001fee70 = v9786;

    // 0x14164fbb0: pshufd xmm3, xmm2, 0xee
    *(bytes<0>*)<sym> = t602;

    // 0x14164fbd3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9665;

    // 0x14164fbed: mov qword ptr [rbx + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = t603;
    *(uint8_t*)0x7fff001feea6 = t604;
    *(uint8_t*)0x7fff001feea5 = t605;
    *(uint8_t*)0x7fff001feea4 = t606;
    *(uint8_t*)0x7fff001feea3 = t607;
    *(uint8_t*)0x7fff001feea2 = t608;
    *(uint8_t*)0x7fff001feea1 = t609;
    *(uint64_t*)0x7fff001feea0 = v9871;

    // 0x14164fbf1: mov qword ptr [rbx + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = v1135;
    *(uint8_t*)0x7fff001fee9e = v1133;
    *(uint8_t*)0x7fff001fee9d = v1131;
    *(uint8_t*)0x7fff001fee9c = v1129;
    *(uint8_t*)0x7fff001fee9b = v1127;
    *(uint8_t*)0x7fff001fee9a = v1125;
    *(uint8_t*)0x7fff001fee99 = v1123;
    *(uint64_t*)0x7fff001fee98 = v9863;

    // 0x14164fc1c: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v9935;

    // 0x14164fc3e: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v7565;

    // 0x14164fcf5: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t617;
    *(uint8_t*)0x7fff001fef2e = t618;
    *(uint8_t*)0x7fff001fef2d = t619;
    *(uint8_t*)0x7fff001fef2c = t620;
    *(uint8_t*)0x7fff001fef2b = t621;
    *(uint8_t*)0x7fff001fef2a = t622;
    *(uint8_t*)0x7fff001fef29 = t623;
    *(uint64_t*)0x7fff001fef28 = v10142;

    // 0x14164fd18: mov ecx, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x14164fd2f: mov ecx, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x14164fd40: mov ecx, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x14164fd5f: mov ecx, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x14164fde3: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t625;
    *(uint8_t*)0x7fff001fef36 = t626;
    *(uint8_t*)0x7fff001fef35 = t627;
    *(uint8_t*)0x7fff001fef34 = t628;
    *(uint8_t*)0x7fff001fef33 = t629;
    *(uint8_t*)0x7fff001fef32 = t630;
    *(uint8_t*)0x7fff001fef31 = t631;
    *(uint64_t*)0x7fff001fef30 = v10540;

    // 0x14164fe11: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf3;
    *(uint64_t*)0x7fff001fef40 = v10593;

    // 0x14164fe2a: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf1;
    *(uint64_t*)0x7fff001fef90 = v10618;

    // 0x14164feb0: mov qword ptr [rbx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t632;
    *(uint8_t*)0x7fff001fef9e = t633;
    *(uint8_t*)0x7fff001fef9d = t634;
    *(uint8_t*)0x7fff001fef9c = t635;
    *(uint8_t*)0x7fff001fef9b = t636;
    *(uint8_t*)0x7fff001fef9a = t637;
    *(uint8_t*)0x7fff001fef99 = t638;
    *(uint64_t*)0x7fff001fef98 = v10763;

    // 0x14164feb7: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t639;

    // 0x14164fef4: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t640;
    *(uint8_t*)0x7fff001fefae = t641;
    *(uint8_t*)0x7fff001fefad = t642;
    *(uint8_t*)0x7fff001fefac = t643;
    *(uint8_t*)0x7fff001fefab = t644;
    *(uint8_t*)0x7fff001fefaa = t645;
    *(uint8_t*)0x7fff001fefa9 = t646;
    *(uint64_t*)0x7fff001fefa8 = v10839;

    // 0x14164fefb: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = v1039;
    *(uint8_t*)0x7fff001fefa6 = v1037;
    *(uint8_t*)0x7fff001fefa5 = v1035;
    *(uint8_t*)0x7fff001fefa4 = v1033;
    *(uint8_t*)0x7fff001fefa3 = v1031;
    *(uint8_t*)0x7fff001fefa2 = v1029;
    *(uint8_t*)0x7fff001fefa1 = v1027;
    *(uint64_t*)0x7fff001fefa0 = v10831;

    // 0x14164ff1a: mov qword ptr [rbx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10885;

    // 0x14164ff21: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t647;

    // 0x14164ff5a: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t648;
    *(uint8_t*)0x7fff001fefc6 = t649;
    *(uint8_t*)0x7fff001fefc5 = t650;
    *(uint8_t*)0x7fff001fefc4 = t651;
    *(uint8_t*)0x7fff001fefc3 = t652;
    *(uint8_t*)0x7fff001fefc2 = t653;
    *(uint8_t*)0x7fff001fefc1 = t654;
    *(uint64_t*)0x7fff001fefc0 = v10959;

    // 0x14164ff61: mov qword ptr [rbx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = v1071;
    *(uint8_t*)0x7fff001fefbe = v1069;
    *(uint8_t*)0x7fff001fefbd = v1067;
    *(uint8_t*)0x7fff001fefbc = v1065;
    *(uint8_t*)0x7fff001fefbb = v1063;
    *(uint8_t*)0x7fff001fefba = v1061;
    *(uint8_t*)0x7fff001fefb9 = v1059;
    *(uint64_t*)0x7fff001fefb8 = v10951;

    // 0x14164ffdb: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v11091;

    // 0x1403ce787: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ce78c;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t662;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    *(bytes<0>*)<sym> = t663;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t664;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t665;

    // 0x1403ce794: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ce798;

    // 0x14014687a: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf3;
    *(uint64_t*)0x7fff001feff0 = v11386;

    // 0x14014687c: push r14
    *(uint8_t*)0x7fff001fefef = t666;
    *(uint8_t*)0x7fff001fefee = t667;
    *(uint8_t*)0x7fff001fefed = t668;
    *(uint8_t*)0x7fff001fefec = t669;
    *(uint8_t*)0x7fff001fefeb = t670;
    *(uint8_t*)0x7fff001fefea = t671;
    *(uint8_t*)0x7fff001fefe9 = t672;
    *(uint64_t*)0x7fff001fefe8 = v11361;

    // 0x14014687e: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v11359;

    // 0x140146880: push rsi
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v11370;

    // 0x140146881: push rdi
    *(uint8_t*)0x7fff001fefd7 = t680;
    *(uint8_t*)0x7fff001fefd6 = t681;
    *(uint8_t*)0x7fff001fefd5 = t682;
    *(uint8_t*)0x7fff001fefd4 = t683;
    *(uint8_t*)0x7fff001fefd3 = t684;
    *(uint8_t*)0x7fff001fefd2 = t685;
    *(uint8_t*)0x7fff001fefd1 = t686;
    *(uint64_t*)0x7fff001fefd0 = v11402;

    // 0x140146882: push rbp
    *(uint8_t*)0x7fff001fefcf = t687;
    *(uint8_t*)0x7fff001fefce = t688;
    *(uint8_t*)0x7fff001fefcd = t689;
    *(uint8_t*)0x7fff001fefcc = t690;
    *(uint8_t*)0x7fff001fefcb = t691;
    *(uint8_t*)0x7fff001fefca = t692;
    *(uint8_t*)0x7fff001fefc9 = t693;
    *(uint64_t*)0x7fff001fefc8 = v11392;

    // 0x140146883: push rbx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf1;
    *(uint64_t*)0x7fff001fefc0 = v11400;

    // 0x1401468d6: mov word ptr [rsi], cx
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint16_t*)0x7fff001ff370 = 0x0;

    // 0x1401468d9: mov word ptr [rsi + 0x3e], cx
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint16_t*)0x7fff001ff3ae = 0x0;

    // 0x1401468fb: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140146986: imul r9d, r14d, 0xffffddd3
    *(bytes<0>*)<sym> = t694;

    // 0x14014698d: xor r9d, 0xec73
    *(bytes<0>*)<sym> = t695;

    // 0x14014699b: mov r8d, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x14014699e: and r8d, 3
    *(bytes<0>*)<sym> = t697;

    // 0x1401469b4: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fefbf = t698;
    *(uint8_t*)0x7fff001fefbe = t699;
    *(uint8_t*)0x7fff001fefbd = t700;
    *(uint8_t*)0x7fff001fefbc = t701;
    *(uint8_t*)0x7fff001fefbb = t702;
    *(uint8_t*)0x7fff001fefba = t703;
    *(uint8_t*)0x7fff001fefb9 = t704;
    *(uint64_t*)0x7fff001fefb8 = v11670;

    // 0x1401469b9: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v11677;

    // 0x1401469be: call r11
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x69;
    *(uint64_t*)0x7fff001fef88 = 0x1401469c1;

    // 0x22676c796974ff65: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t712;
    *(uint8_t*)0x7fff001ff370 = t712;

    // 0x22676c796974ff67: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t713;
    *(uint8_t*)0x7fff001ff370 = t713;

    // 0x22676c796974ff69: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t714;
    *(uint8_t*)0x7fff001ff370 = t714;

    // 0x22676c796974ff6b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t715;
    *(uint8_t*)0x7fff001ff370 = t715;

    // 0x22676c796974ff6d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t716;
    *(uint8_t*)0x7fff001ff370 = t716;

    // 0x22676c796974ff6f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t717;
    *(uint8_t*)0x7fff001ff370 = t717;

    // 0x22676c796974ff71: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t718;
    *(uint8_t*)0x7fff001ff370 = t718;

    // 0x22676c796974ff73: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t719;
    *(uint8_t*)0x7fff001ff370 = t719;

    // 0x22676c796974ff75: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t720;
    *(uint8_t*)0x7fff001ff370 = t720;

    // 0x22676c796974ff77: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t721;
    *(uint8_t*)0x7fff001ff370 = t721;

    // 0x22676c796974ff79: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t722;
    *(uint8_t*)0x7fff001ff370 = t722;

    // 0x22676c796974ff7b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t723;
    *(uint8_t*)0x7fff001ff370 = t723;

    // 0x22676c796974ff7d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t724;
    *(uint8_t*)0x7fff001ff370 = t724;

    // 0x22676c796974ff7f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t725;
    *(uint8_t*)0x7fff001ff370 = t725;

    // 0x22676c796974ff81: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t726;
    *(uint8_t*)0x7fff001ff370 = t726;

    // 0x22676c796974ff83: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t727;
    *(uint8_t*)0x7fff001ff370 = t727;

    // 0x22676c796974ff85: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t728;
    *(uint8_t*)0x7fff001ff370 = t728;

    // 0x22676c796974ff87: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t729;
    *(uint8_t*)0x7fff001ff370 = t729;

    // 0x22676c796974ff89: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t730;
    *(uint8_t*)0x7fff001ff370 = t730;

    // 0x22676c796974ff8b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t731;
    *(uint8_t*)0x7fff001ff370 = t731;

    // 0x22676c796974ff8d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t732;
    *(uint8_t*)0x7fff001ff370 = t732;

    // 0x22676c796974ff8f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t733;
    *(uint8_t*)0x7fff001ff370 = t733;

    // 0x22676c796974ff91: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t734;
    *(uint8_t*)0x7fff001ff370 = t734;

    // 0x22676c796974ff93: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t735;
    *(uint8_t*)0x7fff001ff370 = t735;

    // 0x22676c796974ff95: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t736;
    *(uint8_t*)0x7fff001ff370 = t736;

    // 0x22676c796974ff97: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t737;
    *(uint8_t*)0x7fff001ff370 = t737;

    // 0x22676c796974ff99: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t738;
    *(uint8_t*)0x7fff001ff370 = t738;

    // 0x22676c796974ff9b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t739;
    *(uint8_t*)0x7fff001ff370 = t739;

    // 0x22676c796974ff9d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t740;
    *(uint8_t*)0x7fff001ff370 = t740;

    // 0x22676c796974ff9f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t741;
    *(uint8_t*)0x7fff001ff370 = t741;

    // 0x22676c796974ffa1: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t742;
    *(uint8_t*)0x7fff001ff370 = t742;

    // 0x22676c796974ffa3: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t743;
    *(uint8_t*)0x7fff001ff370 = t743;

    // 0x22676c796974ffa5: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t744;
    *(uint8_t*)0x7fff001ff370 = t744;

    // 0x22676c796974ffa7: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t745;
    *(uint8_t*)0x7fff001ff370 = t745;

    // 0x22676c796974ffa9: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t746;
    *(uint8_t*)0x7fff001ff370 = t746;

    // 0x22676c796974ffab: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t747;
    *(uint8_t*)0x7fff001ff370 = t747;

    // 0x22676c796974ffad: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t748;
    *(uint8_t*)0x7fff001ff370 = t748;

    // 0x22676c796974ffaf: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t749;
    *(uint8_t*)0x7fff001ff370 = t749;

    // 0x22676c796974ffb1: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t750;
    *(uint8_t*)0x7fff001ff370 = t750;

    // 0x22676c796974ffb3: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t751;
    *(uint8_t*)0x7fff001ff370 = t751;

    // 0x22676c796974ffb5: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff370 = t752;
    *(uint8_t*)0x7fff001ff370 = t752;
```
