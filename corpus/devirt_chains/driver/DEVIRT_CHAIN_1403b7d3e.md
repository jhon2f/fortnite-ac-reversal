# Devirtualized pseudocode — chain driver_1403b7d3e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b7d3e` |
| seed | `0xa474d50a1c56bd76` |
| insns_emulated | `3309` |
| expected_insns | `1188` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1016` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1096 |
| raw mem_writes | 5589 |
| stmts after lifting | 2651 |
| constant-only writes before fold | 1516 |
| constant-only writes after fold  | 1516 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 870 |
| CSE duplicate RHS avoided | 104 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.56 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1018
```

## CSE common sub-expressions

```
    t1 = -(v3941)
    t2 = zext<?>(v4008)
    t3 = zext<?>(v4011)
    t4 = zext<?>(v4019)
    t5 = zext<?>(v4022)
    t6 = (v4030 >> 0x17)
    t7 = zext<?>(v4041)
    t8 = zext<?>(v4044)
    t9 = zext<?>(v4062)
   t10 = (v4063 << 0x17)
   t11 = (v4073 | v4023)
   t12 = zext<?>(v4087)
   t13 = (v4095 >> 0x2e)
   t14 = zext<?>(v4112)
   t15 = (v4113 << 0x2e)
   t16 = (v4080 & v4139)
   t17 = (v4141 - v3892)
   t18 = (v4148 + v4132)
   t19 = zext<?>(v4978)
   t20 = zext<?>(v5015)
   t21 = zext<?>(v5023)
   t22 = (v4976 >> 0x1b)
   t23 = concat(0x0, (((~(v5047) & ~(v5051)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5062)
   t25 = (v5358 >> 0x1a)
   t26 = (v5396 << 0x1b)
   t27 = (v5406 | v5024)
   t28 = (v5356 >> 0x35)
   t29 = zext<?>(v5458)
   t30 = (v5420 >> 0x36)
   t31 = concat(0x0, ((v5494 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v5498)
   t33 = zext<?>(v5514)
   t34 = concat(0x0, (((~(v5531) & ~(v5535)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v5539)
   t36 = zext<?>(v5602)
   t37 = zext<?>(v5611)
   t38 = (v5628 & v5413)
   t39 = (v5620 << 0x36)
   t40 = (v5630 | v5637)
   t41 = (v5662 - v5644)
   t42 = (v5733 + v5670)
   t43 = zext<?>(v6066)
   t44 = -(v6067)
   t45 = (v6105 + v6113)
   t46 = (v6153 + v3920)
   t47 = (v6376 ^ v6374)
   t48 = (v6378 * v6374)
   t49 = (v6389 >> 0x3c)
   t50 = (v6398 >> 0x20)
   t51 = (v6400 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
   t52 = (v6407 ^ v6385)
   t53 = (v6422 * v6374)
   t54 = (v6435 ^ v6433)
   t55 = (v6437 * v6433)
   t56 = (v6448 >> 0x3c)
   t57 = (v6457 >> 0x20)
   t58 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t59 = (v6466 ^ v6444)
   t60 = (v6473 * v6433)
   t61 = (v6480 ^ v6429)
   t62 = (v6531 ^ v6524)
   t63 = concat(0x0, ((v6545 == 1) ? 0x1 : 0x0))
   t64 = (v6562 ^ v6560)
   t65 = (v6564 * v6560)
   t66 = (v6575 >> 0x3c)
   t67 = (v6584 >> 0x20)
   t68 = (v6586 >> (zext<64>(extract<7:0>(v6577)) & 0x3f))
   t69 = (v6593 ^ v6571)
   t70 = (v6600 * v6560)
   t71 = (v6607 ^ v6429)
   t72 = (v6625 ^ v6618)
   t73 = concat(0x0, ((v6639 == 1) ? 0x1 : 0x0))
   t74 = (v6656 ^ v6654)
   t75 = (v6660 * v6654)
   t76 = (v6671 >> 0x3c)
   t77 = (v6680 >> 0x20)
   t78 = (v6682 >> (zext<64>(extract<7:0>(v6673)) & 0x3f))
   t79 = (v6689 ^ v6667)
   t80 = (v6711 * v6654)
   t81 = (v6718 ^ v6429)
   t82 = (v6729 ^ v6722)
   t83 = concat(0x0, ((v6736 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v6753)
   t85 = (v6770 ^ v6768)
   t86 = (v6772 * v6768)
   t87 = (v6783 >> 0x3c)
   t88 = (v6792 >> 0x20)
   t89 = (v6794 >> (zext<64>(extract<7:0>(v6785)) & 0x3f))
   t90 = (v6801 ^ v6779)
   t91 = (v6808 * v6768)
   t92 = (v6815 ^ v6429)
   t93 = (v6855 + v6847)
   t94 = (v3447 + v3964)
   t95 = (v7085 + v7076)
   t96 = (v7202 * v7204)
   t97 = (v7225 * v7223)
   t98 = (v7227 + v7206)
   t99 = (v7217 * v7200)
  t100 = (v7243 * v7204)
  t101 = (v7221 * v7223)
  t102 = (v7245 + v7275)
  t103 = (v7294 + v7239)
  t104 = (v7249 + v7239)
  t105 = (v7468 - v7472)
  t106 = (v7482 + v7474)
  t107 = (v7506 | v6634)
  t108 = (v7517 - v7515)
  t109 = (v7508 | v6540)
  t110 = concat(extract<63:8>(v7527), ((v7532 == 0) ? 0x1 : 0x0))
  t111 = concat(extract<63:8>(v7527), (((v7532 == 0) ? 0x1 : 0x0) | 0x1))
  t112 = zext<?>(v7544)
  t113 = (v7999 - v7992)
  t114 = (v8009 + v8001)
  t115 = (v8063 + v7992)
  t116 = (v8030 - v8067)
  t117 = (v8094 + v8086)
  t118 = (v8115 - v8117)
  t119 = (v8127 + v8119)
  t120 = (v8156 + v8152)
  t121 = (v8148 - v8158)
  t122 = (v8174 + v8166)
  t123 = (v8231 - v8223)
  t124 = (v8241 + v8233)
  t125 = (v8452 - v8454)
  t126 = (v8464 + v8454)
  t127 = (v8511 - v8501)
  t128 = -(v8501)
  t129 = (v8622 + v8067)
  t130 = (v8152 + v7275)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v3280)
  t216 = extract<55:48>(v3280)
  t217 = extract<47:40>(v3280)
  t218 = extract<39:32>(v3280)
  t219 = extract<31:24>(v3280)
  t220 = extract<23:16>(v3280)
  t221 = extract<15:8>(v3280)
  t222 = extract<63:56>(v3306)
  t223 = extract<55:48>(v3306)
  t224 = extract<47:40>(v3306)
  t225 = extract<39:32>(v3306)
  t226 = extract<31:24>(v3306)
  t227 = extract<23:16>(v3306)
  t228 = extract<15:8>(v3306)
  t229 = extract<63:56>(v3319)
  t230 = extract<55:48>(v3319)
  t231 = extract<47:40>(v3319)
  t232 = extract<39:32>(v3319)
  t233 = extract<31:24>(v3319)
  t234 = extract<23:16>(v3319)
  t235 = extract<15:8>(v3319)
  t236 = extract<63:56>(v3345)
  t237 = extract<55:48>(v3345)
  t238 = extract<47:40>(v3345)
  t239 = extract<39:32>(v3345)
  t240 = extract<31:24>(v3345)
  t241 = extract<23:16>(v3345)
  t242 = extract<15:8>(v3345)
  t243 = extract<63:56>(v3358)
  t244 = extract<55:48>(v3358)
  t245 = extract<47:40>(v3358)
  t246 = extract<39:32>(v3358)
  t247 = extract<31:24>(v3358)
  t248 = extract<23:16>(v3358)
  t249 = extract<15:8>(v3358)
  t250 = extract<63:56>(v3371)
  t251 = extract<55:48>(v3371)
  t252 = extract<47:40>(v3371)
  t253 = extract<39:32>(v3371)
  t254 = extract<31:24>(v3371)
  t255 = extract<23:16>(v3371)
  t256 = extract<15:8>(v3371)
  t257 = extract<63:56>(v3384)
  t258 = extract<55:48>(v3384)
  t259 = extract<47:40>(v3384)
  t260 = extract<39:32>(v3384)
  t261 = extract<31:24>(v3384)
  t262 = extract<23:16>(v3384)
  t263 = extract<15:8>(v3384)
  t264 = extract<63:56>(v3397)
  t265 = extract<55:48>(v3397)
  t266 = extract<47:40>(v3397)
  t267 = extract<39:32>(v3397)
  t268 = extract<31:24>(v3397)
  t269 = extract<23:16>(v3397)
  t270 = extract<15:8>(v3397)
  t271 = extract<63:56>(v3410)
  t272 = extract<55:48>(v3410)
  t273 = extract<47:40>(v3410)
  t274 = extract<39:32>(v3410)
  t275 = extract<31:24>(v3410)
  t276 = extract<23:16>(v3410)
  t277 = extract<15:8>(v3410)
  t278 = extract<63:56>(v3423)
  t279 = extract<55:48>(v3423)
  t280 = extract<47:40>(v3423)
  t281 = extract<39:32>(v3423)
  t282 = extract<31:24>(v3423)
  t283 = extract<23:16>(v3423)
  t284 = extract<15:8>(v3423)
  t285 = extract<63:56>(v3447)
  t286 = extract<55:48>(v3447)
  t287 = extract<47:40>(v3447)
  t288 = extract<39:32>(v3447)
  t289 = extract<31:24>(v3447)
  t290 = extract<23:16>(v3447)
  t291 = extract<15:8>(v3447)
  t292 = extract<63:56>(v3720)
  t293 = extract<55:48>(v3720)
  t294 = extract<47:40>(v3720)
  t295 = extract<39:32>(v3720)
  t296 = extract<31:24>(v3720)
  t297 = extract<23:16>(v3720)
  t298 = extract<15:8>(v3720)
  t299 = extract<63:56>(v3764)
  t300 = extract<55:48>(v3764)
  t301 = extract<47:40>(v3764)
  t302 = extract<39:32>(v3764)
  t303 = extract<31:24>(v3764)
  t304 = extract<23:16>(v3764)
  t305 = extract<15:8>(v3764)
  t306 = extract<63:56>(v3964)
  t307 = extract<55:48>(v3964)
  t308 = extract<47:40>(v3964)
  t309 = extract<39:32>(v3964)
  t310 = extract<31:24>(v3964)
  t311 = extract<23:16>(v3964)
  t312 = extract<15:8>(v3964)
  t313 = extract<63:56>((v3447 + v3964))
  t314 = extract<55:48>((v3447 + v3964))
  t315 = extract<47:40>((v3447 + v3964))
  t316 = extract<39:32>((v3447 + v3964))
  t317 = extract<31:24>((v3447 + v3964))
  t318 = extract<23:16>((v3447 + v3964))
  t319 = extract<15:8>((v3447 + v3964))
  t320 = extract<31:0>(v4006)
  t321 = (v4008 & 0x7fffff)
  t322 = extract<31:0>((0x20 + v4006))
  t323 = (v4019 & 0x7fffff)
  t324 = extract<31:0>(v4034)
  t325 = (v4041 & 0x7fffff)
  t326 = (v4022 - v4011)
  t327 = (extract<31:0>(v4034) + zext<?>(v4056))
  t328 = (v4062 & 0x7fffff)
  t329 = (v4087 - v4044)
  t330 = (extract<31:0>(v4097) + zext<?>(v4106))
  t331 = extract<31:0>(v4976)
  t332 = (v4978 & 0x7ffffff)
  t333 = -(v5015)
  t334 = extract<31:0>(v5053)
  t335 = (extract<31:0>(v5031) + extract<31:0>(v5053))
  t336 = extract<63:56>(v5063)
  t337 = extract<55:48>(v5063)
  t338 = extract<47:40>(v5063)
  t339 = extract<39:32>(v5063)
  t340 = extract<31:24>(v5062)
  t341 = extract<23:16>(v5062)
  t342 = extract<15:8>(v5062)
  t343 = (v5062 & 0x7ffffff)
  t344 = (extract<31:0>(v5496) & extract<31:0>(v5053))
  t345 = -(v5514)
  t346 = (extract<31:0>(v5537) | v5498)
  t347 = extract<31:0>(v5468)
  t348 = (v5602 + v5539)
  t349 = extract<63:56>(v5644)
  t350 = extract<55:48>(v5644)
  t351 = extract<47:40>(v5644)
  t352 = extract<39:32>(v5644)
  t353 = extract<31:24>(v5644)
  t354 = extract<23:16>(v5644)
  t355 = extract<15:8>(v5644)
  t356 = extract<31:0>(v3384)
  t357 = extract<63:56>(v6067)
  t358 = extract<55:48>(v6067)
  t359 = extract<47:40>(v6067)
  t360 = extract<39:32>(v6067)
  t361 = extract<63:56>(v6115)
  t362 = extract<55:48>(v6115)
  t363 = extract<47:40>(v6115)
  t364 = extract<39:32>(v6115)
  t365 = extract<31:24>(v6115)
  t366 = extract<23:16>(v6115)
  t367 = extract<15:8>(v6115)
  t368 = extract<63:56>(v6197)
  t369 = extract<55:48>(v6197)
  t370 = extract<47:40>(v6197)
  t371 = extract<39:32>(v6197)
  t372 = extract<31:24>(v6197)
  t373 = extract<23:16>(v6197)
  t374 = extract<15:8>(v6197)
  t375 = extract<63:56>(v6540)
  t376 = extract<55:48>(v6540)
  t377 = extract<47:40>(v6540)
  t378 = extract<39:32>(v6540)
  t379 = extract<31:24>(v6540)
  t380 = extract<23:16>(v6540)
  t381 = extract<15:8>(v6540)
  t382 = extract<63:56>(v6634)
  t383 = extract<55:48>(v6634)
  t384 = extract<47:40>(v6634)
  t385 = extract<39:32>(v6634)
  t386 = extract<31:24>(v6634)
  t387 = extract<23:16>(v6634)
  t388 = extract<15:8>(v6634)
  t389 = extract<63:56>(v5896)
  t390 = extract<55:48>(v5896)
  t391 = extract<47:40>(v5896)
  t392 = extract<39:32>(v5896)
  t393 = extract<31:24>(v5896)
  t394 = extract<23:16>(v5896)
  t395 = extract<15:8>(v5896)
  t396 = extract<63:56>(v6731)
  t397 = extract<55:48>(v6731)
  t398 = extract<47:40>(v6731)
  t399 = extract<39:32>(v6731)
  t400 = extract<31:24>(v6731)
  t401 = extract<23:16>(v6731)
  t402 = extract<15:8>(v6731)
  t403 = (extract<31:0>(v6751) & extract<31:0>(v6652))
  t404 = extract<63:56>(v6819)
  t405 = extract<55:48>(v6819)
  t406 = extract<47:40>(v6819)
  t407 = extract<39:32>(v6819)
  t408 = extract<31:24>(v6819)
  t409 = extract<23:16>(v6819)
  t410 = extract<15:8>(v6819)
  t411 = extract<63:56>(v7163)
  t412 = extract<55:48>(v7163)
  t413 = extract<47:40>(v7163)
  t414 = extract<39:32>(v7163)
  t415 = extract<31:24>(v7163)
  t416 = extract<23:16>(v7163)
  t417 = extract<15:8>(v7163)
  t418 = (((v7532 == 0) ? 0x1 : 0x0) | 0x1)
  t419 = zext<?>(v7543)
  t420 = extract<63:56>(v7762)
  t421 = extract<55:48>(v7762)
  t422 = extract<47:40>(v7762)
  t423 = extract<39:32>(v7762)
  t424 = extract<31:24>(v7762)
  t425 = extract<23:16>(v7762)
  t426 = extract<15:8>(v7762)
  t427 = extract<63:56>(v7382)
  t428 = extract<55:48>(v7382)
  t429 = extract<47:40>(v7382)
  t430 = extract<39:32>(v7382)
  t431 = extract<31:24>(v7382)
  t432 = extract<23:16>(v7382)
  t433 = extract<15:8>(v7382)
  t434 = extract<63:56>(v7498)
  t435 = extract<55:48>(v7498)
  t436 = extract<47:40>(v7498)
  t437 = extract<39:32>(v7498)
  t438 = extract<31:24>(v7498)
  t439 = extract<23:16>(v7498)
  t440 = extract<15:8>(v7498)
  t441 = extract<63:56>(v7578)
  t442 = extract<55:48>(v7578)
  t443 = extract<47:40>(v7578)
  t444 = extract<39:32>(v7578)
  t445 = extract<31:24>(v7578)
  t446 = extract<23:16>(v7578)
  t447 = extract<15:8>(v7578)
  t448 = extract<63:56>(v8067)
  t449 = extract<55:48>(v8067)
  t450 = extract<47:40>(v8067)
  t451 = extract<39:32>(v8067)
  t452 = extract<31:24>(v8067)
  t453 = extract<23:16>(v8067)
  t454 = extract<15:8>(v8067)
  t455 = extract<63:56>(v8096)
  t456 = extract<55:48>(v8096)
  t457 = extract<47:40>(v8096)
  t458 = extract<39:32>(v8096)
  t459 = extract<31:24>(v8096)
  t460 = extract<23:16>(v8096)
  t461 = extract<15:8>(v8096)
  t462 = extract<63:56>(v8468)
  t463 = extract<55:48>(v8468)
  t464 = extract<47:40>(v8468)
  t465 = extract<39:32>(v8468)
  t466 = extract<31:24>(v8468)
  t467 = extract<23:16>(v8468)
  t468 = extract<15:8>(v8468)
  t469 = extract<63:56>(v8603)
  t470 = extract<55:48>(v8603)
  t471 = extract<47:40>(v8603)
  t472 = extract<39:32>(v8603)
  t473 = extract<31:24>(v8603)
  t474 = extract<23:16>(v8603)
  t475 = extract<15:8>(v8603)
  t476 = extract<63:56>(v8632)
  t477 = extract<55:48>(v8632)
  t478 = extract<47:40>(v8632)
  t479 = extract<39:32>(v8632)
  t480 = extract<31:24>(v8632)
  t481 = extract<23:16>(v8632)
  t482 = extract<15:8>(v8632)
  t483 = extract<63:56>(v8659)
  t484 = extract<55:48>(v8659)
  t485 = extract<47:40>(v8659)
  t486 = extract<39:32>(v8659)
  t487 = extract<31:24>(v8659)
  t488 = extract<23:16>(v8659)
  t489 = extract<15:8>(v8659)
  t490 = extract<63:56>(v8738)
  t491 = extract<55:48>(v8738)
  t492 = extract<47:40>(v8738)
  t493 = extract<39:32>(v8738)
  t494 = extract<7:0>(v8963)
  t495 = (0x2 * extract<7:0>(v8963))
  t496 = (0x3 * extract<7:0>(v8963))
  t497 = (0x4 * extract<7:0>(v8963))
  t498 = (0x5 * extract<7:0>(v8963))
  t499 = (0x6 * extract<7:0>(v8963))
  t500 = (0x7 * extract<7:0>(v8963))
  t501 = (0x8 * extract<7:0>(v8963))
  t502 = (0x9 * extract<7:0>(v8963))
  t503 = (0xa * extract<7:0>(v8963))
  t504 = (0xb * extract<7:0>(v8963))
  t505 = (0xc * extract<7:0>(v8963))
  t506 = (0xd * extract<7:0>(v8963))
  t507 = (0xe * extract<7:0>(v8963))
  t508 = (0xf * extract<7:0>(v8963))
  t509 = (0x10 * extract<7:0>(v8963))
  t510 = (0x11 * extract<7:0>(v8963))
  t511 = (0x12 * extract<7:0>(v8963))
  t512 = (0x13 * extract<7:0>(v8963))
  t513 = (0x14 * extract<7:0>(v8963))
  t514 = (0x15 * extract<7:0>(v8963))
  t515 = (0x16 * extract<7:0>(v8963))
  t516 = (0x17 * extract<7:0>(v8963))
  t517 = (0x18 * extract<7:0>(v8963))
  t518 = (0x19 * extract<7:0>(v8963))
  t519 = (0x1a * extract<7:0>(v8963))
  t520 = (0x1b * extract<7:0>(v8963))
  t521 = (0x1c * extract<7:0>(v8963))
  t522 = (0x1d * extract<7:0>(v8963))
  t523 = (0x1e * extract<7:0>(v8963))
  t524 = (0x1f * extract<7:0>(v8963))
  t525 = (0x20 * extract<7:0>(v8963))
  t526 = (0x21 * extract<7:0>(v8963))
  t527 = (0x22 * extract<7:0>(v8963))
  t528 = (0x23 * extract<7:0>(v8963))
  t529 = (0x24 * extract<7:0>(v8963))
  t530 = (0x25 * extract<7:0>(v8963))
  t531 = (0x26 * extract<7:0>(v8963))
  t532 = (0x27 * extract<7:0>(v8963))
  t533 = (0x28 * extract<7:0>(v8963))
  t534 = (0x29 * extract<7:0>(v8963))
  t535 = (0x2a * extract<7:0>(v8963))
  t536 = (0x2b * extract<7:0>(v8963))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ac896: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424e453b: mov rbp, rsp
    rbp = v2770;

    // 0x1424e4545: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1424e4551: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1424e455d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1424e45a0: mov rax, rcx
    rax = v2792;

    // 0x1424e45b3: mov r8, r13
    r8 = v2805;

    // 0x1424e45b6: xor r8, rdi
    r8 = v2893;

    // 0x1424e45bd: mov rcx, r8
    rcx = v2904;

    // 0x1424e45c4: mov rbx, r8
    rbx = v2904;

    // 0x1424e45ec: mov r9, r13
    r9 = v2805;

    // 0x1424e45ef: xor r9, r8
    r9 = v2954;

    // 0x1424e45f6: mov rcx, r9
    rcx = v2965;

    // 0x1424e45fd: mov rsi, r9
    rsi = v2965;

    // 0x1424e4611: mov r11, r13
    r11 = v2805;

    // 0x1424e4614: xor r11, r10
    r11 = v2994;

    // 0x1424e461b: mov rcx, r11
    rcx = v3005;

    // 0x1424e4622: mov rdi, r11
    rdi = v3005;

    // 0x1424e4644: mov r9, r13
    r9 = v2805;

    // 0x1424e4647: xor r9, r8
    r9 = v3056;

    // 0x1424e464e: mov rcx, r9
    rcx = v3067;

    // 0x1424e4655: mov r10, r9
    r10 = v3067;

    // 0x1424e4666: mov r11, qword ptr [rbp - 0x50]
    r11 = v2851;

    // 0x1424e46d8: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1424e46e3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1424e46f8: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1424e4704: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1424e4713: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1424e4722: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424e4731: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1424e473d: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1424e4749: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1424e4755: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1424e4764: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1424e4773: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1424e4786: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1424e47e6: mov r14, r11
    r14 = v3107;

    // 0x1424e487d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3384;

    // 0x1424e48a6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3397;

    // 0x1424e48ec: mov rdx, rcx
    rdx = v3460;

    // 0x1424e48f3: mov r9, qword ptr [rbp - 0x20]
    r9 = v3182;

    // 0x1424e490b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3332;

    // 0x1424e4912: mov rax, r8
    rax = v3869;

    // 0x1424e491c: mov r12, rdx
    r12 = v3827;

    // 0x1424e493d: mov rsi, r9
    rsi = v3842;

    // 0x1424e4940: mov r13, qword ptr [rbp - 0x60]
    r13 = v3371;

    // 0x1424e495d: sub rcx, r13
    rcx = t1;

    // 0x1424e4975: mov r9, qword ptr [rbp - 0x38]
    r9 = v3423;

    // 0x1424e4979: mov esi, r9d
    rsi = t2;

    // 0x1424e497c: and esi, r11d
    rsi = t3;

    // 0x1424e497f: lea edi, [r9 + 0x20]
    rdi = t4;

    // 0x1424e4983: and edi, r11d
    rdi = t5;

    // 0x1424e4986: mov rcx, r9
    rcx = v4006;

    // 0x1424e4989: mov rdx, r9
    rdx = v4006;

    // 0x1424e498c: shr rcx, 0x17
    rcx = t6;

    // 0x1424e4990: mov ebx, ecx
    rbx = t7;

    // 0x1424e4992: and ebx, r11d
    rbx = t8;

    // 0x1424e499d: adc ecx, 0
    rcx = t9;

    // 0x1424e49a0: mov esi, ecx
    rsi = t9;

    // 0x1424e49a2: shl rcx, 0x17
    rcx = t10;

    // 0x1424e49a6: or rcx, rdi
    rcx = t11;

    // 0x1424e49a9: and esi, r9d
    rsi = t12;

    // 0x1424e49ac: mov rdi, rdx
    rdi = v4032;

    // 0x1424e49af: shr rdi, 0x2e
    rdi = t13;

    // 0x1424e49b5: adc edi, 0
    rdi = t14;

    // 0x1424e49bc: shl rdi, 0x2e
    rdi = t15;

    // 0x1424e49ca: and rcx, rax
    rcx = t16;

    // 0x1424e49cd: sub rcx, r12
    rcx = t17;

    // 0x1424e49d0: add rcx, rdi
    rcx = t18;

    // 0x1424e49f0: mov rsi, rax
    rsi = v4179;

    // 0x1424e49f6: mov r10, rsi
    r10 = v4183;

    // 0x1424e4a06: mov rbx, r13
    rbx = v4168;

    // 0x1424e4a10: mov rcx, rbx
    rcx = v4212;

    // 0x1424e4a17: mov r9, rbx
    r9 = v4212;

    // 0x1424e4a3f: mov r11, r13
    r11 = v4168;

    // 0x1424e4a49: mov rcx, r11
    rcx = v4273;

    // 0x1424e4a50: mov rdx, r11
    rdx = v4273;

    // 0x1424e4a7b: mov r11, r13
    r11 = v4168;

    // 0x1424e4a8c: mov rcx, r11
    rcx = v4351;

    // 0x1424e4a93: mov rbx, r11
    rbx = v4351;

    // 0x1424e4acd: mov r10, r13
    r10 = v4168;

    // 0x1424e4ad7: mov rcx, r10
    rcx = v4445;

    // 0x1424e4ade: mov r11, r10
    r11 = v4445;

    // 0x1424e4b09: mov r10, qword ptr [rbp - 0x10]
    r10 = v3873;

    // 0x1424e4b21: mov rdx, rcx
    rdx = v4506;

    // 0x1424e4b24: add r9, r8
    r9 = v4525;

    // 0x1424e4b58: mov r8, rdx
    r8 = v4537;

    // 0x1424e4b62: add rsi, rdi
    rsi = v4584;

    // 0x1424e4b9c: mov r10, rsi
    r10 = v4684;

    // 0x1424e4bad: mov r13, qword ptr [rbp - 0x40]
    r13 = v2792;

    // 0x1424e4bd6: add r9, rcx
    r9 = v4660;

    // 0x1424e4bea: add r9, rax
    r9 = v4791;

    // 0x1424e4bf6: mov r14, qword ptr [rbp - 0x70]
    r14 = v2805;

    // 0x1424e4bfa: mov r15, r14
    r15 = v4820;

    // 0x1424e4c00: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3293;

    // 0x1424e4c04: mov r9, rcx
    r9 = v4831;

    // 0x1424e4c0a: mov r8, r14
    r8 = v4820;

    // 0x1424e4c0d: mov rdi, r14
    rdi = v4820;

    // 0x1424e4c17: mov r10, rcx
    r10 = v4831;

    // 0x1424e4c1a: mov r11, rcx
    r11 = v4831;

    // 0x1424e4c24: mov rax, r15
    rax = v4824;

    // 0x1424e4c2b: mov rdx, rax
    rdx = v4880;

    // 0x1424e4c35: mov r14, r8
    r14 = v4853;

    // 0x1424e4c3c: mov rax, r14
    rax = v4899;

    // 0x1424e4c43: mov r13, r15
    r13 = v4824;

    // 0x1424e4c4a: mov rcx, r13
    rcx = v4914;

    // 0x1424e4c51: add rcx, rdx
    rcx = v4884;

    // 0x1424e4c54: mov rdx, rcx
    rdx = v4927;

    // 0x1424e4c57: add rcx, rax
    rcx = v4905;

    // 0x1424e4c6b: mov rbx, rcx
    rbx = v4937;

    // 0x1424e4c73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3358;

    // 0x1424e4c77: lea r12d, [rcx + rdx]
    r12 = t19;

    // 0x1424e4c7f: mov esi, r12d
    rsi = t19;

    // 0x1424e4c82: sub r12d, ecx
    r12 = t19;

    // 0x1424e4c8c: and esi, ecx
    rsi = t20;

    // 0x1424e4c8e: and r12d, ecx
    r12 = t21;

    // 0x1424e4c91: shr rdx, 0x1b
    rdx = t22;

    // 0x1424e4c99: seta cl
    rcx = t23;

    // 0x1424e4ca2: add edx, ecx
    rdx = t24;

    // 0x1424e4cb9: mov rax, rdi
    rax = v4844;

    // 0x1424e4cd2: mov r9, r11
    r9 = v4862;

    // 0x1424e4cef: mov r11, rbx
    r11 = v4967;

    // 0x1424e4d0e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4947;

    // 0x1424e4d51: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3358;

    // 0x1424e4d55: mov rax, rsi
    rax = v5356;

    // 0x1424e4d58: shr rax, 0x1a
    rax = t25;

    // 0x1424e4d68: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5063;

    // 0x1424e4d6f: mov eax, r14d
    rax = t24;

    // 0x1424e4d72: sub eax, edx
    rax = t24;

    // 0x1424e4d74: add eax, ecx
    rax = t24;

    // 0x1424e4d76: mov r8d, eax
    r8 = t24;

    // 0x1424e4d79: shl rax, 0x1b
    rax = t26;

    // 0x1424e4d7d: or rax, r12
    rax = t27;

    // 0x1424e4d80: mov rdi, rsi
    rdi = v5356;

    // 0x1424e4d83: shr rsi, 0x35
    rsi = t28;

    // 0x1424e4d87: mov r9, rsi
    r9 = v5422;

    // 0x1424e4d9f: and r8d, r9d
    r8 = t29;

    // 0x1424e4da8: shr rdi, 0x36
    rdi = t30;

    // 0x1424e4db9: sete r9b
    r9 = t31;

    // 0x1424e4dbd: and r9d, dword ptr [rbp - 0xa8]
    r9 = t32;

    // 0x1424e4dc4: add ecx, r14d
    rcx = t24;

    // 0x1424e4dc7: and ecx, r10d
    rcx = t33;

    // 0x1424e4dcf: seta r10b
    r10 = t34;

    // 0x1424e4dd3: or r10d, r9d
    r10 = t35;

    // 0x1424e4df1: add esi, edi
    rsi = t36;

    // 0x1424e4df3: add esi, r10d
    rsi = t37;

    // 0x1424e4df6: sub esi, ecx
    rsi = t37;

    // 0x1424e4e02: and rcx, rax
    rcx = t38;

    // 0x1424e4e05: shl rsi, 0x36
    rsi = t39;

    // 0x1424e4e09: or rcx, rsi
    rcx = t40;

    // 0x1424e4e16: mov r10, qword ptr [rbp - 0x30]
    r10 = v2818;

    // 0x1424e4e24: sub rsi, rcx
    rsi = t41;

    // 0x1424e4e27: mov r11, rcx
    r11 = v5644;

    // 0x1424e4e38: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x1424e4e3c: mov r8, r9
    r8 = v5693;

    // 0x1424e4e3f: xor r8, rdi
    r8 = v5691;

    // 0x1424e4e46: mov rcx, r8
    rcx = v5704;

    // 0x1424e4e4d: mov rdx, r8
    rdx = v5704;

    // 0x1424e4e61: add rax, rsi
    rax = t42;

    // 0x1424e4e75: mov rdi, r9
    rdi = v5693;

    // 0x1424e4e78: mov r14, r9
    r14 = v5693;

    // 0x1424e4e7b: xor rdi, rsi
    rdi = v5754;

    // 0x1424e4e82: mov rcx, rdi
    rcx = v5767;

    // 0x1424e4e89: mov r8, rdi
    r8 = v5767;

    // 0x1424e4ea7: mov rdi, r9
    rdi = v5693;

    // 0x1424e4eaa: xor rdi, rsi
    rdi = v5814;

    // 0x1424e4eb1: mov rcx, rdi
    rcx = v5825;

    // 0x1424e4eb8: mov r9, rdi
    r9 = v5825;

    // 0x1424e4ee6: mov r15, qword ptr [rbp - 0x50]
    r15 = v2851;

    // 0x1424e4eee: add rax, r11
    rax = v5678;

    // 0x1424e4ef1: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4684;

    // 0x1424e4f0e: mov rdi, r14
    rdi = v5758;

    // 0x1424e4f11: xor rdi, rsi
    rdi = v5924;

    // 0x1424e4f18: mov rcx, rdi
    rcx = v5935;

    // 0x1424e4f1f: mov r9, rdi
    r9 = v5935;

    // 0x1424e4f58: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4617;

    // 0x1424e4f5c: mov rcx, qword ptr [rcx + r13]
    rcx = v3920;

    // 0x1424e4f67: mov rcx, rsi
    rcx = v6005;

    // 0x1424e4f6a: mov r11, rsi
    r11 = v6005;

    // 0x1424e4f71: or rcx, rdi
    rcx = v6029;

    // 0x1424e4f74: mov r10, rcx
    r10 = v6046;

    // 0x1424e4f7b: mov edx, dword ptr [rbp - 0x28]
    rdx = t43;

    // 0x1424e4f85: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3842;

    // 0x1424e4f89: mov r9, rsi
    r9 = v6080;

    // 0x1424e4fa5: sub rcx, rdx
    rcx = t44;

    // 0x1424e4fa8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3423;

    // 0x1424e4fac: lea rdx, [rcx + r12]
    rdx = t45;

    // 0x1424e4fb7: mov r9, r10
    r9 = v6053;

    // 0x1424e4fc5: sub rcx, r9
    rcx = v6105;

    // 0x1424e4fc8: mov r10, rcx
    r10 = v6145;

    // 0x1424e4fd5: mov r9, r14
    r9 = v5758;

    // 0x1424e4fd8: xor r9, rdx
    r9 = v6155;

    // 0x1424e4fdf: mov rcx, r9
    rcx = v6166;

    // 0x1424e4fe6: mov rbx, r9
    rbx = v6166;

    // 0x1424e4ff0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4632;

    // 0x1424e4ff7: add r10, qword ptr [rcx + r13]
    r10 = t46;

    // 0x1424e502f: sub rdx, r9
    rdx = v6259;

    // 0x1424e5040: mov r10, r14
    r10 = v5758;

    // 0x1424e5043: xor r10, rdi
    r10 = v6273;

    // 0x1424e504a: mov rcx, r10
    rcx = v6284;

    // 0x1424e5051: mov rsi, r10
    rsi = v6284;

    // 0x1424e506c: add rdx, r9
    rdx = v6255;

    // 0x1424e506f: mov rcx, rsi
    rcx = v6324;

    // 0x1424e5072: sub rcx, rdx
    rcx = v6350;

    // 0x1424e5090: mov r10, r12
    r10 = v6113;

    // 0x1424e5093: xor r10, r9
    r10 = t47;

    // 0x1424e5096: imul r10, r9
    r10 = t48;

    // 0x1424e509a: mov rcx, r10
    rcx = v6385;

    // 0x1424e509d: shr rcx, 0x3c
    rcx = t49;

    // 0x1424e50a1: mov rdi, r10
    rdi = v6385;

    // 0x1424e50a4: shr rdi, 0x20
    rdi = t50;

    // 0x1424e50a8: shr rdi, cl
    rdi = t51;

    // 0x1424e50ab: add r8, rdx
    r8 = v6342;

    // 0x1424e50ae: xor rdi, r10
    rdi = t52;

    // 0x1424e50b1: imul rdi, r9
    rdi = t53;

    // 0x1424e50bf: mov r9, r12
    r9 = v6113;

    // 0x1424e50c2: xor r9, rdx
    r9 = t54;

    // 0x1424e50c5: imul r9, rdx
    r9 = t55;

    // 0x1424e50c9: mov rcx, r9
    rcx = v6444;

    // 0x1424e50cc: shr rcx, 0x3c
    rcx = t56;

    // 0x1424e50d0: mov r11, r9
    r11 = v6444;

    // 0x1424e50d3: shr r11, 0x20
    r11 = t57;

    // 0x1424e50d7: shr r11, cl
    r11 = t58;

    // 0x1424e50da: xor r11, r9
    r11 = t59;

    // 0x1424e50dd: imul r11, rdx
    r11 = t60;

    // 0x1424e50e1: mov rsi, r15
    rsi = v5890;

    // 0x1424e50e6: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x1424e50f7: sub r10, r8
    r10 = v6497;

    // 0x1424e5105: xor r11, rdi
    r11 = t61;

    // 0x1424e5114: xor rcx, r11
    rcx = t62;

    // 0x1424e511e: sete bl
    rbx = t63;

    // 0x1424e512b: mov r9, r12
    r9 = v6113;

    // 0x1424e512e: xor r9, rdx
    r9 = t64;

    // 0x1424e5131: imul r9, rdx
    r9 = t65;

    // 0x1424e5135: mov rcx, r9
    rcx = v6571;

    // 0x1424e5138: shr rcx, 0x3c
    rcx = t66;

    // 0x1424e513c: mov r14, r9
    r14 = v6571;

    // 0x1424e513f: shr r14, 0x20
    r14 = t67;

    // 0x1424e5143: shr r14, cl
    r14 = t68;

    // 0x1424e5146: xor r14, r9
    r14 = t69;

    // 0x1424e5149: imul r14, rdx
    r14 = t70;

    // 0x1424e514f: xor r14, rdi
    r14 = t71;

    // 0x1424e515f: xor rcx, r14
    rcx = t72;

    // 0x1424e5169: sete r11b
    r11 = t73;

    // 0x1424e5177: mov r9, r12
    r9 = v6113;

    // 0x1424e517a: mov r13, r12
    r13 = v6113;

    // 0x1424e517d: xor r9, rdx
    r9 = t74;

    // 0x1424e5180: imul r9, rdx
    r9 = t75;

    // 0x1424e5184: mov rcx, r9
    rcx = v6667;

    // 0x1424e5187: shr rcx, 0x3c
    rcx = t76;

    // 0x1424e518b: mov r14, r9
    r14 = v6667;

    // 0x1424e518e: shr r14, 0x20
    r14 = t77;

    // 0x1424e5192: shr r14, cl
    r14 = t78;

    // 0x1424e519f: mov r12, qword ptr [rbp - 0x78]
    r12 = v4799;

    // 0x1424e51a7: xor r14, r9
    r14 = t79;

    // 0x1424e51aa: imul r14, rdx
    r14 = t80;

    // 0x1424e51ae: xor r14, rdi
    r14 = t81;

    // 0x1424e51bb: xor rax, r14
    rax = t82;

    // 0x1424e51ca: sete al
    rax = t83;

    // 0x1424e51cd: and eax, r11d
    rax = t84;

    // 0x1424e51dc: mov rbx, r13
    rbx = v6658;

    // 0x1424e51df: xor rbx, r11
    rbx = t85;

    // 0x1424e51e2: imul rbx, r11
    rbx = t86;

    // 0x1424e51e6: mov rcx, rbx
    rcx = v6779;

    // 0x1424e51e9: shr rcx, 0x3c
    rcx = t87;

    // 0x1424e51ed: mov rdx, rbx
    rdx = v6779;

    // 0x1424e51f0: shr rdx, 0x20
    rdx = t88;

    // 0x1424e51f4: shr rdx, cl
    rdx = t89;

    // 0x1424e51f7: xor rdx, rbx
    rdx = t90;

    // 0x1424e51fa: imul rdx, r11
    rdx = t91;

    // 0x1424e51fe: xor rdx, rdi
    rdx = t92;

    // 0x1424e5205: add r10, r8
    r10 = v6414;

    // 0x1424e5208: mov rcx, rdx
    rcx = v6819;

    // 0x1424e520b: sub rcx, r10
    rcx = v6845;

    // 0x1424e5218: add r8, rcx
    r8 = t93;

    // 0x1424e521b: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4537;

    // 0x1424e522f: mov r14, qword ptr [rbp - 0x120]
    r14 = v4168;

    // 0x1424e5236: mov rbx, r14
    rbx = v6876;

    // 0x1424e5240: mov rcx, rbx
    rcx = v6887;

    // 0x1424e5247: mov rdx, rbx
    rdx = v6887;

    // 0x1424e5263: mov rsi, rax
    rsi = v6761;

    // 0x1424e5271: add r8, r10
    r8 = v6837;

    // 0x1424e5274: mov rcx, rdx
    rcx = v6927;

    // 0x1424e5277: sub rcx, r8
    rcx = v6970;

    // 0x1424e5287: add r8, qword ptr [rbp - 0xd8]
    r8 = v3267;

    // 0x1424e529f: add rax, r10
    rax = v7000;

    // 0x1424e52b8: add r8, qword ptr [rbp - 0x60]
    r8 = v3371;

    // 0x1424e52bc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6046;

    // 0x1424e52c0: mov r10, rdi
    r10 = v7045;

    // 0x1424e52c3: mov rax, qword ptr [rbp - 8]
    rax = t94;

    // 0x1424e52cb: mov rdx, r15
    rdx = v6488;

    // 0x1424e52d6: mov r11, qword ptr [rbp - 0x18]
    r11 = v6016;

    // 0x1424e52dd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3964;

    // 0x1424e52e4: sub rcx, r10
    rcx = v7083;

    // 0x1424e52e7: add rcx, r11
    rcx = t95;

    // 0x1424e52ea: add r8, r10
    r8 = v7037;

    // 0x1424e52ed: sub rax, r10
    rax = v7049;

    // 0x1424e52f0: mov r12, qword ptr [rbp - 0x48]
    r12 = v6507;

    // 0x1424e52f8: add r8, rcx
    r8 = v7101;

    // 0x1424e52fb: sub rax, rcx
    rax = v7109;

    // 0x1424e52fe: mov r9, r13
    r9 = v6867;

    // 0x1424e5301: or r9, rsi
    r9 = v6945;

    // 0x1424e530f: add rax, r8
    rax = v7123;

    // 0x1424e5316: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3169;

    // 0x1424e5324: mov rax, qword ptr [rbp - 0x140]
    rax = v3240;

    // 0x1424e533c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3280;

    // 0x1424e5343: imul r8, rsi
    r8 = t96;

    // 0x1424e5347: or rax, rdi
    rax = v7193;

    // 0x1424e534a: imul rax, rsi
    rax = v7204;

    // 0x1424e534e: mov rdi, rsi
    rdi = v7204;

    // 0x1424e535b: mov r10, rax
    r10 = v7217;

    // 0x1424e535e: imul r10, r11
    r10 = t97;

    // 0x1424e5362: add r10, r8
    r10 = t98;

    // 0x1424e5365: imul rax, rcx
    rax = t99;

    // 0x1424e536d: imul rcx, rsi
    rcx = t100;

    // 0x1424e5371: imul rdi, r11
    rdi = t101;

    // 0x1424e539a: add rcx, rdx
    rcx = t102;

    // 0x1424e539d: add rcx, rax
    rcx = t103;

    // 0x1424e53a0: add rdi, rax
    rdi = t104;

    // 0x1424e53a7: add r10, rcx
    r10 = v7231;

    // 0x1424e53aa: sub rdi, rcx
    rdi = v7310;

    // 0x1424e53bb: mov rax, r14
    rax = v6876;

    // 0x1424e53c5: mov rcx, r14
    rcx = v7353;

    // 0x1424e53cc: mov rbx, r14
    rbx = v7353;

    // 0x1424e53d6: add rdi, r10
    rdi = v7322;

    // 0x1424e53ea: mov rcx, rax
    rcx = v7399;

    // 0x1424e53f1: mov r15, rax
    r15 = v7399;

    // 0x1424e5427: mov r8, qword ptr [rbp - 0x158]
    r8 = v3306;

    // 0x1424e542e: sub r10, r8
    r10 = t105;

    // 0x1424e543b: add rsi, r10
    rsi = t106;

    // 0x1424e543e: mov rax, r13
    rax = v6867;

    // 0x1424e5445: add rsi, r8
    rsi = v7472;

    // 0x1424e5448: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6731;

    // 0x1424e544f: or rdx, qword ptr [rbp - 0x100]
    rdx = t107;

    // 0x1424e5456: mov r8, qword ptr [rbp - 0x150]
    r8 = v3319;

    // 0x1424e545d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3423;

    // 0x1424e5461: sub rcx, r8
    rcx = t108;

    // 0x1424e5464: or rdx, qword ptr [rbp - 0x108]
    rdx = t109;

    // 0x1424e546b: setne dl
    rdx = t110;

    // 0x1424e546e: or dl, byte ptr [rbp - 0x68]
    rdx = t111;

    // 0x1424e5471: movzx r10d, dl
    r10 = t112;

    // 0x1424e547b: mov r9, r13
    r9 = v6867;

    // 0x1424e5489: add r10, r8
    r10 = v7515;

    // 0x1424e54b1: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x1424e54bb: mov rbx, r8
    rbx = v7616;

    // 0x1424e54c2: mov r13, r11
    r13 = v7597;

    // 0x1424e54e8: mov r12, r8
    r12 = v7616;

    // 0x1424e54fb: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x1424e5502: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7012;

    // 0x1424e5509: mov rcx, qword ptr [rbp - 8]
    rcx = v7163;

    // 0x1424e5520: mov rcx, rax
    rcx = v7747;

    // 0x1424e5564: add rax, r8
    rax = v7616;

    // 0x1424e556e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6016;

    // 0x1424e5572: mov rax, rdx
    rax = v7910;

    // 0x1424e5585: mov rcx, rdx
    rcx = v7910;

    // 0x1424e55a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x1424e55a7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3397;

    // 0x1424e55ae: sub rcx, rax
    rcx = t113;

    // 0x1424e55bb: add rdi, rcx
    rdi = t114;

    // 0x1424e55e8: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6761;

    // 0x1424e55ef: or r14, rsi
    r14 = v8047;

    // 0x1424e55f2: imul rdi, r14
    rdi = v8011;

    // 0x1424e55f6: add rdi, rax
    rdi = t115;

    // 0x1424e55fd: sub r10, rdi
    r10 = t116;

    // 0x1424e560a: add rax, r10
    rax = t117;

    // 0x1424e5611: mov rax, qword ptr [rbp - 0x160]
    rax = v3410;

    // 0x1424e5618: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7255;

    // 0x1424e561f: sub rax, rdx
    rax = t118;

    // 0x1424e562c: add rbx, rax
    rbx = t119;

    // 0x1424e564a: imul rbx, r14
    rbx = v8129;

    // 0x1424e564e: mov rax, rdx
    rax = v8117;

    // 0x1424e5651: add rax, rbx
    rax = t120;

    // 0x1424e5654: sub rcx, rax
    rcx = t121;

    // 0x1424e5661: add r11, rcx
    r11 = t122;

    // 0x1424e5664: mov rax, qword ptr [rbp - 0xd8]
    rax = v3267;

    // 0x1424e566b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6227;

    // 0x1424e5686: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6046;

    // 0x1424e568e: add rdx, r10
    rdx = v8186;

    // 0x1424e5691: mov rax, qword ptr [rbp - 0x78]
    rax = v6819;

    // 0x1424e5695: sub rax, rdx
    rax = t123;

    // 0x1424e56a2: add rdi, rax
    rdi = t124;

    // 0x1424e56ad: mov r15, rsi
    r15 = v8054;

    // 0x1424e56b0: add rdx, rdi
    rdx = v8223;

    // 0x1424e56b3: mov rax, qword ptr [rbp - 0x50]
    rax = v6927;

    // 0x1424e56c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5644;

    // 0x1424e56cb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3842;

    // 0x1424e56f9: add r12, rax
    r12 = v8316;

    // 0x1424e5700: sub rax, r12
    rax = v8306;

    // 0x1424e570d: add r13, rax
    r13 = v8338;

    // 0x1424e5710: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6507;

    // 0x1424e5718: sub rax, r13
    rax = v8330;

    // 0x1424e571b: add r8, rax
    r8 = v8310;

    // 0x1424e5722: sub rax, r8
    rax = v8354;

    // 0x1424e572f: add r15, rax
    r15 = v8382;

    // 0x1424e5732: mov rax, qword ptr [rbp - 0xc8]
    rax = v6867;

    // 0x1424e5739: mov rcx, qword ptr [rbp - 8]
    rcx = v8096;

    // 0x1424e5759: or rax, r14
    rax = v8056;

    // 0x1424e575c: mov r14, qword ptr [rbp - 0x170]
    r14 = v3345;

    // 0x1424e5763: mov r11, qword ptr [rbp - 0x18]
    r11 = v7970;

    // 0x1424e5767: sub r14, r11
    r14 = t125;

    // 0x1424e576a: imul rax, r14
    rax = v8456;

    // 0x1424e576e: add rax, r11
    rax = t126;

    // 0x1424e5771: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x1424e579b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5644;

    // 0x1424e579f: add rcx, rdx
    rcx = v8501;

    // 0x1424e57a2: mov rax, qword ptr [rbp - 0x168]
    rax = v3920;

    // 0x1424e57a9: sub rax, rdx
    rax = t127;

    // 0x1424e57ac: add rax, r14
    rax = v8513;

    // 0x1424e57af: sub r14, rdx
    r14 = t128;

    // 0x1424e57b2: add r14, qword ptr [rbp - 0x70]
    r14 = v8529;

    // 0x1424e57b6: mov rdx, r14
    rdx = v8537;

    // 0x1424e57be: add rcx, rdx
    rcx = v8503;

    // 0x1424e57c1: sub rax, rdx
    rax = v8521;

    // 0x1424e57c4: sub r14, rdx
    r14 = v8537;

    // 0x1424e57cb: mov r11, rdi
    r11 = v8348;

    // 0x1424e57ce: add rcx, rax
    rcx = v8551;

    // 0x1424e57d1: sub r14, rax
    r14 = v8567;

    // 0x1424e57d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7141;

    // 0x1424e57df: add r14, rcx
    r14 = v8581;

    // 0x1424e57f3: add rax, qword ptr [rbp - 0x40]
    rax = t129;

    // 0x1424e57f7: add rax, qword ptr [rbp - 8]
    rax = v8624;

    // 0x1424e5802: add rbx, qword ptr [rbp - 0x60]
    rbx = t130;

    // 0x1424e5806: add rbx, qword ptr [rbp - 0x68]
    rbx = v8651;

    // 0x1424e5823: add rax, qword ptr [rbp - 0xa8]
    rax = v6067;

    // 0x1424e582a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6197;

    // 0x1424e5835: mov r11, qword ptr [rbp - 0x98]
    r11 = v6130;

    // 0x1424e583c: add rax, r11
    rax = v8684;

    // 0x1424e583f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6115;

    // 0x1424e5846: sub rcx, r11
    rcx = v8708;

    // 0x1424e5849: add rax, rdx
    rax = v8700;

    // 0x1424e584c: sub rcx, rdx
    rcx = v8710;

    // 0x1424e5853: add rcx, rax
    rcx = v8718;

    // 0x1424e585d: add r10, qword ptr [rbp - 0x38]
    r10 = v8188;

    // 0x1424e5861: add r10, qword ptr [rbp - 0x30]
    r10 = v8757;

    // 0x1424e5872: add rax, qword ptr [rbp - 0x20]
    rax = v8775;

    // 0x1424e58a4: add rcx, rax
    rcx = v8818;

    // 0x1424e58ae: add rsi, qword ptr [rbp - 0xd0]
    rsi = v3332;

    // 0x1424e58b5: add rsi, r12
    rsi = v8845;

    // 0x1424e58b8: add rsi, r13
    rsi = v8853;

    // 0x1424e58bb: add rsi, r8
    rsi = v8861;

    // 0x1424e58be: add rsi, r15
    rsi = v8869;

    // 0x1424e58d2: mov r12, r9
    r12 = v8476;

    // 0x1424e58dc: pop rbp
    rbp = v2057;

    // 0x1404483fb: mov rsp, r12
    rsp = v8903;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7762;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7382;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7498;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7578;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8468;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8603;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8632;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8659;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8738;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044840b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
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
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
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
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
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

    // 0x1403b7d55: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ac8a7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ac8b8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424e453a: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424e454d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1424e4559: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1424e456f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaebc655c5c14e673;

    // 0x1424e4582: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaebc655c5c14e674;

    // 0x1424e4588: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2851;

    // 0x1424e466e: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2950;

    // 0x1424e468b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5312268edc97237c;

    // 0x1424e4692: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3169;

    // 0x1424e469d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3182;

    // 0x1424e46b3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3211;

    // 0x1424e46cc: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3240;

    // 0x1424e46dc: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0xe6;
    *(uint8_t*)0x7fff001fed5d = 0x42;
    *(uint8_t*)0x7fff001fed5c = 0x51;
    *(uint8_t*)0x7fff001fed5b = 0xc2;
    *(uint8_t*)0x7fff001fed5a = 0x26;
    *(uint8_t*)0x7fff001fed59 = 0x2d;
    *(uint64_t*)0x7fff001fed58 = v3267;

    // 0x1424e46e8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t215;
    *(uint8_t*)0x7fff001fecfe = t216;
    *(uint8_t*)0x7fff001fecfd = t217;
    *(uint8_t*)0x7fff001fecfc = t218;
    *(uint8_t*)0x7fff001fecfb = t219;
    *(uint8_t*)0x7fff001fecfa = t220;
    *(uint8_t*)0x7fff001fecf9 = t221;
    *(uint64_t*)0x7fff001fecf8 = v3280;

    // 0x1424e46f4: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3293;

    // 0x1424e46fd: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t222;
    *(uint8_t*)0x7fff001fecde = t223;
    *(uint8_t*)0x7fff001fecdd = t224;
    *(uint8_t*)0x7fff001fecdc = t225;
    *(uint8_t*)0x7fff001fecdb = t226;
    *(uint8_t*)0x7fff001fecda = t227;
    *(uint8_t*)0x7fff001fecd9 = t228;
    *(uint64_t*)0x7fff001fecd8 = v3306;

    // 0x1424e470c: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t229;
    *(uint8_t*)0x7fff001fece6 = t230;
    *(uint8_t*)0x7fff001fece5 = t231;
    *(uint8_t*)0x7fff001fece4 = t232;
    *(uint8_t*)0x7fff001fece3 = t233;
    *(uint8_t*)0x7fff001fece2 = t234;
    *(uint8_t*)0x7fff001fece1 = t235;
    *(uint64_t*)0x7fff001fece0 = v3319;

    // 0x1424e471b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3332;

    // 0x1424e472a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t236;
    *(uint8_t*)0x7fff001fecc6 = t237;
    *(uint8_t*)0x7fff001fecc5 = t238;
    *(uint8_t*)0x7fff001fecc4 = t239;
    *(uint8_t*)0x7fff001fecc3 = t240;
    *(uint8_t*)0x7fff001fecc2 = t241;
    *(uint8_t*)0x7fff001fecc1 = t242;
    *(uint64_t*)0x7fff001fecc0 = v3345;

    // 0x1424e4739: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t243;
    *(uint8_t*)0x7fff001fee1e = t244;
    *(uint8_t*)0x7fff001fee1d = t245;
    *(uint8_t*)0x7fff001fee1c = t246;
    *(uint8_t*)0x7fff001fee1b = t247;
    *(uint8_t*)0x7fff001fee1a = t248;
    *(uint8_t*)0x7fff001fee19 = t249;
    *(uint64_t*)0x7fff001fee18 = v3358;

    // 0x1424e4745: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t250;
    *(uint8_t*)0x7fff001fedd6 = t251;
    *(uint8_t*)0x7fff001fedd5 = t252;
    *(uint8_t*)0x7fff001fedd4 = t253;
    *(uint8_t*)0x7fff001fedd3 = t254;
    *(uint8_t*)0x7fff001fedd2 = t255;
    *(uint8_t*)0x7fff001fedd1 = t256;
    *(uint64_t*)0x7fff001fedd0 = v3371;

    // 0x1424e4751: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t257;
    *(uint8_t*)0x7fff001fee0e = t258;
    *(uint8_t*)0x7fff001fee0d = t259;
    *(uint8_t*)0x7fff001fee0c = t260;
    *(uint8_t*)0x7fff001fee0b = t261;
    *(uint8_t*)0x7fff001fee0a = t262;
    *(uint8_t*)0x7fff001fee09 = t263;
    *(uint64_t*)0x7fff001fee08 = v3384;

    // 0x1424e475d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t264;
    *(uint8_t*)0x7fff001fed46 = t265;
    *(uint8_t*)0x7fff001fed45 = t266;
    *(uint8_t*)0x7fff001fed44 = t267;
    *(uint8_t*)0x7fff001fed43 = t268;
    *(uint8_t*)0x7fff001fed42 = t269;
    *(uint8_t*)0x7fff001fed41 = t270;
    *(uint64_t*)0x7fff001fed40 = v3397;

    // 0x1424e476c: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t271;
    *(uint8_t*)0x7fff001fecd6 = t272;
    *(uint8_t*)0x7fff001fecd5 = t273;
    *(uint8_t*)0x7fff001fecd4 = t274;
    *(uint8_t*)0x7fff001fecd3 = t275;
    *(uint8_t*)0x7fff001fecd2 = t276;
    *(uint8_t*)0x7fff001fecd1 = t277;
    *(uint64_t*)0x7fff001fecd0 = v3410;

    // 0x1424e477b: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1424e4782: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t278;
    *(uint8_t*)0x7fff001fedfe = t279;
    *(uint8_t*)0x7fff001fedfd = t280;
    *(uint8_t*)0x7fff001fedfc = t281;
    *(uint8_t*)0x7fff001fedfb = t282;
    *(uint8_t*)0x7fff001fedfa = t283;
    *(uint8_t*)0x7fff001fedf9 = t284;
    *(uint64_t*)0x7fff001fedf8 = v3423;

    // 0x1424e478b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t285;
    *(uint8_t*)0x7fff001fee2e = t286;
    *(uint8_t*)0x7fff001fee2d = t287;
    *(uint8_t*)0x7fff001fee2c = t288;
    *(uint8_t*)0x7fff001fee2b = t289;
    *(uint8_t*)0x7fff001fee2a = t290;
    *(uint8_t*)0x7fff001fee29 = t291;
    *(uint64_t*)0x7fff001fee28 = v3447;

    // 0x1424e4796: mov qword ptr [r14 + rcx], rdi
    *(uint8_t*)0x7fff001fed57 = t250;
    *(uint8_t*)0x7fff001fed56 = t251;
    *(uint8_t*)0x7fff001fed55 = t252;
    *(uint8_t*)0x7fff001fed54 = t253;
    *(uint8_t*)0x7fff001fed53 = t254;
    *(uint8_t*)0x7fff001fed52 = t255;
    *(uint8_t*)0x7fff001fed51 = t256;
    *(uint64_t*)0x7fff001fed50 = v3371;

    // 0x1424e47c1: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fed57 = t222;
    *(uint8_t*)0x7fff001fed56 = t223;
    *(uint8_t*)0x7fff001fed55 = t224;
    *(uint8_t*)0x7fff001fed54 = t225;
    *(uint8_t*)0x7fff001fed53 = t226;
    *(uint8_t*)0x7fff001fed52 = t227;
    *(uint8_t*)0x7fff001fed51 = t228;
    *(uint64_t*)0x7fff001fed50 = v3306;

    // 0x1424e47e9: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed57 = t243;
    *(uint8_t*)0x7fff001fed56 = t244;
    *(uint8_t*)0x7fff001fed55 = t245;
    *(uint8_t*)0x7fff001fed54 = t246;
    *(uint8_t*)0x7fff001fed53 = t247;
    *(uint8_t*)0x7fff001fed52 = t248;
    *(uint8_t*)0x7fff001fed51 = t249;
    *(uint64_t*)0x7fff001fed50 = v3358;

    // 0x1424e480e: mov qword ptr [rsi + rcx], r10
    *(uint64_t*)0x7fff001fed50 = v3293;

    // 0x1424e4833: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed57 = t229;
    *(uint8_t*)0x7fff001fed56 = t230;
    *(uint8_t*)0x7fff001fed55 = t231;
    *(uint8_t*)0x7fff001fed54 = t232;
    *(uint8_t*)0x7fff001fed53 = t233;
    *(uint8_t*)0x7fff001fed52 = t234;
    *(uint8_t*)0x7fff001fed51 = t235;
    *(uint64_t*)0x7fff001fed50 = v3319;

    // 0x1424e4858: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fed57 = t271;
    *(uint8_t*)0x7fff001fed56 = t272;
    *(uint8_t*)0x7fff001fed55 = t273;
    *(uint8_t*)0x7fff001fed54 = t274;
    *(uint8_t*)0x7fff001fed53 = t275;
    *(uint8_t*)0x7fff001fed52 = t276;
    *(uint8_t*)0x7fff001fed51 = t277;
    *(uint64_t*)0x7fff001fed50 = v3410;

    // 0x1424e4881: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed57 = t292;
    *(uint8_t*)0x7fff001fed56 = t293;
    *(uint8_t*)0x7fff001fed55 = t294;
    *(uint8_t*)0x7fff001fed54 = t295;
    *(uint8_t*)0x7fff001fed53 = t296;
    *(uint8_t*)0x7fff001fed52 = t297;
    *(uint8_t*)0x7fff001fed51 = t298;
    *(uint64_t*)0x7fff001fed50 = v3720;

    // 0x1424e48ad: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed57 = t299;
    *(uint8_t*)0x7fff001fed56 = t300;
    *(uint8_t*)0x7fff001fed55 = t301;
    *(uint8_t*)0x7fff001fed54 = t302;
    *(uint8_t*)0x7fff001fed53 = t303;
    *(uint8_t*)0x7fff001fed52 = t304;
    *(uint8_t*)0x7fff001fed51 = t305;
    *(uint64_t*)0x7fff001fed50 = v3764;

    // 0x1424e48ef: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed50 = v3788;

    // 0x1424e48fa: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3842;

    // 0x1424e4918: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3873;

    // 0x1424e4936: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x81;
    *(uint8_t*)0x7fff001fecce = 0x4d;
    *(uint8_t*)0x7fff001feccd = 0xdb;
    *(uint8_t*)0x7fff001feccc = 0xeb;
    *(uint8_t*)0x7fff001feccb = 0xa8;
    *(uint8_t*)0x7fff001fecca = 0xbf;
    *(uint8_t*)0x7fff001fecc9 = 0xbe;
    *(uint64_t*)0x7fff001fecc8 = v3920;

    // 0x1424e4948: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3943;

    // 0x1424e4960: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v3964;

    // 0x1424e4967: add qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t313;
    *(uint8_t*)0x7fff001fee2e = t314;
    *(uint8_t*)0x7fff001fee2d = t315;
    *(uint8_t*)0x7fff001fee2c = t316;
    *(uint8_t*)0x7fff001fee2b = t317;
    *(uint8_t*)0x7fff001fee2a = t318;
    *(uint8_t*)0x7fff001fee29 = t319;
    *(uint64_t*)0x7fff001fee28 = t94;

    // 0x1424e4979: mov esi, r9d
    *(bytes<0>*)<sym> = t320;

    // 0x1424e497c: and esi, r11d
    *(bytes<0>*)<sym> = t321;

    // 0x1424e497f: lea edi, [r9 + 0x20]
    *(bytes<0>*)<sym> = t322;

    // 0x1424e4983: and edi, r11d
    *(bytes<0>*)<sym> = t323;

    // 0x1424e4990: mov ebx, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x1424e4992: and ebx, r11d
    *(bytes<0>*)<sym> = t325;

    // 0x1424e499b: cmp edi, esi
    *(bytes<0>*)<sym> = t326;

    // 0x1424e499d: adc ecx, 0
    *(bytes<0>*)<sym> = t327;

    // 0x1424e49a9: and esi, r9d
    *(bytes<0>*)<sym> = t328;

    // 0x1424e49b3: cmp esi, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x1424e49b5: adc edi, 0
    *(bytes<0>*)<sym> = t330;

    // 0x1424e49b8: mov qword ptr [rax + r12], r10
    *(uint8_t*)0x7fff001fed57 = 0x81;
    *(uint8_t*)0x7fff001fed56 = 0x4d;
    *(uint8_t*)0x7fff001fed55 = 0xdb;
    *(uint8_t*)0x7fff001fed54 = 0xeb;
    *(uint8_t*)0x7fff001fed53 = 0xa8;
    *(uint8_t*)0x7fff001fed52 = 0xbf;
    *(uint8_t*)0x7fff001fed51 = 0xbe;
    *(uint64_t*)0x7fff001fed50 = v3920;

    // 0x1424e4a7e: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4168;

    // 0x1424e4aa7: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xab;
    *(uint8_t*)0x7fff001fed0e = 0xea;
    *(uint8_t*)0x7fff001fed0d = 0x68;
    *(uint8_t*)0x7fff001fed0c = 0x23;
    *(uint8_t*)0x7fff001fed0b = 0x79;
    *(uint8_t*)0x7fff001fed0a = 0xbe;
    *(uint8_t*)0x7fff001fed09 = 0x17;
    *(uint64_t*)0x7fff001fed08 = v4309;

    // 0x1424e4afc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x977492350e7b078d;

    // 0x1424e4b5b: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4537;

    // 0x1424e4b69: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4617;

    // 0x1424e4b71: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4632;

    // 0x1424e4b82: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1424e4b95: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xcba951b8bc453f3c;

    // 0x1424e4b9f: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4684;

    // 0x1424e4bed: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4799;

    // 0x1424e4c2e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4880;

    // 0x1424e4c67: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4947;

    // 0x1424e4c77: lea r12d, [rcx + rdx]
    *(bytes<0>*)<sym> = t331;

    // 0x1424e4c8c: and esi, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x1424e4c8e: and r12d, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x1424e4c97: cmp eax, esi
    *(bytes<0>*)<sym> = t333;

    // 0x1424e4c9c: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = t334;

    // 0x1424e4ca2: add edx, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x1424e4ca4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t336;
    *(uint8_t*)0x7fff001fed96 = t337;
    *(uint8_t*)0x7fff001fed95 = t338;
    *(uint8_t*)0x7fff001fed94 = t339;
    *(uint8_t*)0x7fff001fed93 = t340;
    *(uint8_t*)0x7fff001fed92 = t341;
    *(uint8_t*)0x7fff001fed91 = t342;
    *(uint64_t*)0x7fff001fed90 = v5063;

    // 0x1424e4cad: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424e4cb3: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1424e4d12: cmp qword ptr [rbp - 0x88], r10
    *(bytes<0>*)<sym> = v4880;

    // 0x1424e4d33: cmp rbx, r10
    *(bytes<0>*)<sym> = v4967;

    // 0x1424e4d9f: and r8d, r9d
    *(bytes<0>*)<sym> = t343;

    // 0x1424e4db2: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t343;

    // 0x1424e4dbd: and r9d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t344;

    // 0x1424e4dc7: and ecx, r10d
    *(bytes<0>*)<sym> = t343;

    // 0x1424e4dcd: cmp ebx, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x1424e4dd3: or r10d, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x1424e4dd8: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424e4de0: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424e4df1: add esi, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1424e4df3: add esi, r10d
    *(bytes<0>*)<sym> = t348;

    // 0x1424e4e2a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t349;
    *(uint8_t*)0x7fff001fedde = t350;
    *(uint8_t*)0x7fff001feddd = t351;
    *(uint8_t*)0x7fff001feddc = t352;
    *(uint8_t*)0x7fff001feddb = t353;
    *(uint8_t*)0x7fff001fedda = t354;
    *(uint8_t*)0x7fff001fedd9 = t355;
    *(uint64_t*)0x7fff001fedd8 = v5644;

    // 0x1424e4f40: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8f135d4f29854f87;

    // 0x1424e4f60: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6016;

    // 0x1424e4f6d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6005;

    // 0x1424e4f77: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6046;

    // 0x1424e4f7b: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t356;

    // 0x1424e4f7e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t357;
    *(uint8_t*)0x7fff001fed8e = t358;
    *(uint8_t*)0x7fff001fed8d = t359;
    *(uint8_t*)0x7fff001fed8c = t360;
    *(uint8_t*)0x7fff001fed8b = t261;
    *(uint8_t*)0x7fff001fed8a = t262;
    *(uint8_t*)0x7fff001fed89 = t263;
    *(uint64_t*)0x7fff001fed88 = v6067;

    // 0x1424e4f90: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6084;

    // 0x1424e4fb0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t361;
    *(uint8_t*)0x7fff001fed96 = t362;
    *(uint8_t*)0x7fff001fed95 = t363;
    *(uint8_t*)0x7fff001fed94 = t364;
    *(uint8_t*)0x7fff001fed93 = t365;
    *(uint8_t*)0x7fff001fed92 = t366;
    *(uint8_t*)0x7fff001fed91 = t367;
    *(uint64_t*)0x7fff001fed90 = v6115;

    // 0x1424e4fbe: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6130;

    // 0x1424e4ffb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v6197;

    // 0x1424e500d: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xca;
    *(uint8_t*)0x7fff001fed1e = 0xf4;
    *(uint8_t*)0x7fff001fed1d = 0x53;
    *(uint8_t*)0x7fff001fed1c = 0xfb;
    *(uint8_t*)0x7fff001fed1b = 0x9e;
    *(uint8_t*)0x7fff001fed1a = 0xe7;
    *(uint8_t*)0x7fff001fed19 = 0x3a;
    *(uint64_t*)0x7fff001fed18 = v6227;

    // 0x1424e5065: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0xa8;
    *(uint8_t*)0x7fff001fedad = 0x5d;
    *(uint8_t*)0x7fff001fedac = 0xd1;
    *(uint8_t*)0x7fff001fedab = 0x2d;
    *(uint8_t*)0x7fff001fedaa = 0x80;
    *(uint8_t*)0x7fff001feda9 = 0xeb;
    *(uint64_t*)0x7fff001feda8 = v6324;

    // 0x1424e50fd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6507;

    // 0x1424e5117: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t375;
    *(uint8_t*)0x7fff001fed2e = t376;
    *(uint8_t*)0x7fff001fed2d = t377;
    *(uint8_t*)0x7fff001fed2c = t378;
    *(uint8_t*)0x7fff001fed2b = t379;
    *(uint8_t*)0x7fff001fed2a = t380;
    *(uint8_t*)0x7fff001fed29 = t381;
    *(uint64_t*)0x7fff001fed28 = v6540;

    // 0x1424e5162: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t382;
    *(uint8_t*)0x7fff001fed36 = t383;
    *(uint8_t*)0x7fff001fed35 = t384;
    *(uint8_t*)0x7fff001fed34 = t385;
    *(uint8_t*)0x7fff001fed33 = t386;
    *(uint8_t*)0x7fff001fed32 = t387;
    *(uint8_t*)0x7fff001fed31 = t388;
    *(uint64_t*)0x7fff001fed30 = v6634;

    // 0x1424e51a3: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = t389;
    *(uint8_t*)0x7fff001ff00e = t390;
    *(uint8_t*)0x7fff001ff00d = t391;
    *(uint8_t*)0x7fff001ff00c = t392;
    *(uint8_t*)0x7fff001ff00b = t393;
    *(uint8_t*)0x7fff001ff00a = t394;
    *(uint8_t*)0x7fff001ff009 = t395;
    *(uint64_t*)0x7fff001ff008 = v5896;

    // 0x1424e51be: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t396;
    *(uint8_t*)0x7fff001fed3e = t397;
    *(uint8_t*)0x7fff001fed3d = t398;
    *(uint8_t*)0x7fff001fed3c = t399;
    *(uint8_t*)0x7fff001fed3b = t400;
    *(uint8_t*)0x7fff001fed3a = t401;
    *(uint8_t*)0x7fff001fed39 = t402;
    *(uint64_t*)0x7fff001fed38 = v6731;

    // 0x1424e51cd: and eax, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x1424e5201: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t404;
    *(uint8_t*)0x7fff001fedbe = t405;
    *(uint8_t*)0x7fff001fedbd = t406;
    *(uint8_t*)0x7fff001fedbc = t407;
    *(uint8_t*)0x7fff001fedbb = t408;
    *(uint8_t*)0x7fff001fedba = t409;
    *(uint8_t*)0x7fff001fedb9 = t410;
    *(uint64_t*)0x7fff001fedb8 = v6819;

    // 0x1424e525f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x3e;
    *(uint8_t*)0x7fff001fede6 = 0x92;
    *(uint8_t*)0x7fff001fede5 = 0x80;
    *(uint8_t*)0x7fff001fede4 = 0xbe;
    *(uint8_t*)0x7fff001fede3 = 0xf4;
    *(uint8_t*)0x7fff001fede2 = 0xce;
    *(uint8_t*)0x7fff001fede1 = 0xad;
    *(uint64_t*)0x7fff001fede0 = v6927;

    // 0x1424e5266: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6761;

    // 0x1424e52a2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xe0;
    *(uint8_t*)0x7fff001fee0e = 0xec;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0x82;
    *(uint8_t*)0x7fff001fee0b = 0x85;
    *(uint8_t*)0x7fff001fee0a = 0x1a;
    *(uint8_t*)0x7fff001fee09 = 0x86;
    *(uint64_t*)0x7fff001fee08 = v7012;

    // 0x1424e5308: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7141;

    // 0x1424e5312: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t411;
    *(uint8_t*)0x7fff001fee2e = t412;
    *(uint8_t*)0x7fff001fee2d = t413;
    *(uint8_t*)0x7fff001fee2c = t414;
    *(uint8_t*)0x7fff001fee2b = t415;
    *(uint8_t*)0x7fff001fee2a = t416;
    *(uint8_t*)0x7fff001fee29 = t417;
    *(uint64_t*)0x7fff001fee28 = v7163;

    // 0x1424e5382: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x96;
    *(uint8_t*)0x7fff001fed76 = 0xb0;
    *(uint8_t*)0x7fff001fed75 = 0x6a;
    *(uint8_t*)0x7fff001fed74 = 0x4e;
    *(uint8_t*)0x7fff001fed73 = 0x4;
    *(uint8_t*)0x7fff001fed72 = 0xb7;
    *(uint8_t*)0x7fff001fed71 = 0x59;
    *(uint64_t*)0x7fff001fed70 = v7255;

    // 0x1424e5396: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xec;
    *(uint8_t*)0x7fff001fedd6 = 0xc2;
    *(uint8_t*)0x7fff001fedd5 = 0x5a;
    *(uint8_t*)0x7fff001fedd4 = 0x64;
    *(uint8_t*)0x7fff001fedd3 = 0xb3;
    *(uint8_t*)0x7fff001fedd2 = 0x4f;
    *(uint8_t*)0x7fff001fedd1 = 0xe1;
    *(uint64_t*)0x7fff001fedd0 = v7275;

    // 0x1424e5471: movzx r10d, dl
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x1424e547e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6867;

    // 0x1424e54d1: cmp r12d, edx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x1424e54f9: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x200;

    // 0x1424e5506: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe0;
    *(uint8_t*)0x7fff001fee46 = 0xec;
    *(uint8_t*)0x7fff001fee45 = 0xff;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0x85;
    *(uint8_t*)0x7fff001fee42 = 0x1a;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v7749;

    // 0x1424e550d: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
    *(uint64_t*)0x7fff001fee48 = v7762;

    // 0x1424e5511: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t427;
    *(uint8_t*)0x7fff001fee76 = t428;
    *(uint8_t*)0x7fff001fee75 = t429;
    *(uint8_t*)0x7fff001fee74 = t430;
    *(uint8_t*)0x7fff001fee73 = t431;
    *(uint8_t*)0x7fff001fee72 = t432;
    *(uint8_t*)0x7fff001fee71 = t433;
    *(uint64_t*)0x7fff001fee70 = v7382;

    // 0x1424e5515: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t434;
    *(uint8_t*)0x7fff001fee96 = t435;
    *(uint8_t*)0x7fff001fee95 = t436;
    *(uint8_t*)0x7fff001fee94 = t437;
    *(uint8_t*)0x7fff001fee93 = t438;
    *(uint8_t*)0x7fff001fee92 = t439;
    *(uint8_t*)0x7fff001fee91 = t440;
    *(uint64_t*)0x7fff001fee90 = v7498;

    // 0x1424e5519: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t441;
    *(uint8_t*)0x7fff001feece = t442;
    *(uint8_t*)0x7fff001feecd = t443;
    *(uint8_t*)0x7fff001feecc = t444;
    *(uint8_t*)0x7fff001feecb = t445;
    *(uint8_t*)0x7fff001feeca = t446;
    *(uint8_t*)0x7fff001feec9 = t447;
    *(uint64_t*)0x7fff001feec8 = v7578;

    // 0x1424e5529: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x1424e5567: mov qword ptr [rcx + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7891;

    // 0x1424e5592: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0xdb;
    *(uint8_t*)0x7fff001fee1c = 0xeb;
    *(uint8_t*)0x7fff001fee1b = 0xa8;
    *(uint8_t*)0x7fff001fee1a = 0xbf;
    *(uint8_t*)0x7fff001fee19 = 0xbe;
    *(uint64_t*)0x7fff001fee18 = v7970;

    // 0x1424e55f9: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t448;
    *(uint8_t*)0x7fff001fedf6 = t449;
    *(uint8_t*)0x7fff001fedf5 = t450;
    *(uint8_t*)0x7fff001fedf4 = t451;
    *(uint8_t*)0x7fff001fedf3 = t452;
    *(uint8_t*)0x7fff001fedf2 = t453;
    *(uint8_t*)0x7fff001fedf1 = t454;
    *(uint64_t*)0x7fff001fedf0 = v8067;

    // 0x1424e560d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t455;
    *(uint8_t*)0x7fff001fee2e = t456;
    *(uint8_t*)0x7fff001fee2d = t457;
    *(uint8_t*)0x7fff001fee2c = t458;
    *(uint8_t*)0x7fff001fee2b = t459;
    *(uint8_t*)0x7fff001fee2a = t460;
    *(uint8_t*)0x7fff001fee29 = t461;
    *(uint64_t*)0x7fff001fee28 = v8096;

    // 0x1424e5675: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x2f;
    *(uint8_t*)0x7fff001fedfe = 0xda;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0x4d;
    *(uint8_t*)0x7fff001fedfb = 0x61;
    *(uint8_t*)0x7fff001fedfa = 0xd;
    *(uint8_t*)0x7fff001fedf9 = 0x67;
    *(uint64_t*)0x7fff001fedf8 = v8188;

    // 0x1424e56a9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8251;

    // 0x1424e5741: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8396;

    // 0x1424e5749: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8411;

    // 0x1424e5751: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8426;

    // 0x1424e5778: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t462;
    *(uint8_t*)0x7fff001fef2e = t463;
    *(uint8_t*)0x7fff001fef2d = t464;
    *(uint8_t*)0x7fff001fef2c = t465;
    *(uint8_t*)0x7fff001fef2b = t466;
    *(uint8_t*)0x7fff001fef2a = t467;
    *(uint8_t*)0x7fff001fef29 = t468;
    *(uint64_t*)0x7fff001fef28 = v8468;

    // 0x1424e57e2: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t469;
    *(uint8_t*)0x7fff001fef36 = t470;
    *(uint8_t*)0x7fff001fef35 = t471;
    *(uint8_t*)0x7fff001fef34 = t472;
    *(uint8_t*)0x7fff001fef33 = t473;
    *(uint8_t*)0x7fff001fef32 = t474;
    *(uint8_t*)0x7fff001fef31 = t475;
    *(uint64_t*)0x7fff001fef30 = v8603;

    // 0x1424e57fb: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t476;
    *(uint8_t*)0x7fff001fef96 = t477;
    *(uint8_t*)0x7fff001fef95 = t478;
    *(uint8_t*)0x7fff001fef94 = t479;
    *(uint8_t*)0x7fff001fef93 = t480;
    *(uint8_t*)0x7fff001fef92 = t481;
    *(uint8_t*)0x7fff001fef91 = t482;
    *(uint64_t*)0x7fff001fef90 = v8632;

    // 0x1424e580a: mov qword ptr [r9 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
    *(uint64_t*)0x7fff001fef98 = v8659;

    // 0x1424e5856: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
    *(uint64_t*)0x7fff001fefb0 = v8738;

    // 0x1424e5876: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfd;
    *(uint8_t*)0x7fff001fefde = 0x25;
    *(uint8_t*)0x7fff001fefdd = 0x80;
    *(uint8_t*)0x7fff001fefdc = 0x64;
    *(uint8_t*)0x7fff001fefdb = 0x2b;
    *(uint8_t*)0x7fff001fefda = 0xb8;
    *(uint8_t*)0x7fff001fefd9 = 0xc8;
    *(uint64_t*)0x7fff001fefd8 = v8783;

    // 0x1424e58a7: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2e;
    *(uint8_t*)0x7fff001fefe6 = 0x59;
    *(uint8_t*)0x7fff001fefe5 = 0x37;
    *(uint8_t*)0x7fff001fefe4 = 0x6b;
    *(uint8_t*)0x7fff001fefe3 = 0x77;
    *(uint8_t*)0x7fff001fefe2 = 0x1d;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v8826;

    // 0x1404483fe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x140448403;

    // 0x14044840b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x14044840f;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;
```
