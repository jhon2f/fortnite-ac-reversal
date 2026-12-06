# Devirtualized pseudocode — chain driver_1403bd7ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd7ee` |
| seed | `0x290ddcefd52b00c5` |
| insns_emulated | `3574` |
| expected_insns | `1092` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf0538f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1041 |
| raw mem_writes | 6156 |
| stmts after lifting | 2495 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 741 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf0538f2
```

## CSE common sub-expressions

```
    t1 = (v3998 + v3065)
    t2 = (v4052 - v4014)
    t3 = (v4068 + v4014)
    t4 = (v4076 + v4084)
    t5 = zext<?>(v4171)
    t6 = zext<?>(v4174)
    t7 = (v4175 + v4175)
    t8 = (v4190 + v4169)
    t9 = (v4192 - v4182)
   t10 = (v4212 & v4210)
   t11 = (v4200 & v4210)
   t12 = (v4228 >> 0x21)
   t13 = (v4237 >> 0x20)
   t14 = zext<?>(v4246)
   t15 = zext<?>(v4262)
   t16 = (v4202 & v4210)
   t17 = zext<?>(v4286)
   t18 = zext<?>(v4299)
   t19 = (v4300 << 0x21)
   t20 = (v4308 | v4271)
   t21 = (v5546 ^ v5542)
   t22 = (v5548 * v5542)
   t23 = (v5559 >> 0x3c)
   t24 = (v5568 >> 0x20)
   t25 = (v5570 >> (zext<64>(extract<7:0>(v5561)) & 0x3f))
   t26 = (v5577 ^ v5555)
   t27 = (v5596 * v5542)
   t28 = (v5609 ^ v5607)
   t29 = (v5611 * v5607)
   t30 = (v5622 >> 0x3c)
   t31 = (v5631 >> 0x20)
   t32 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t33 = (v5640 ^ v5618)
   t34 = (v5647 * v5607)
   t35 = (v5654 ^ v5603)
   t36 = (v5756 ^ v5754)
   t37 = (v5758 * v5754)
   t38 = (v5769 >> 0x3c)
   t39 = (v5778 >> 0x20)
   t40 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
   t41 = (v5787 ^ v5765)
   t42 = (v5794 * v5754)
   t43 = (v5801 ^ v5603)
   t44 = concat(0xf19d8f2e2908d6, ((v5820 == 1) ? 0x1 : 0x0))
   t45 = (v5830 ^ v5828)
   t46 = (v5832 * v5828)
   t47 = (v5843 >> 0x3c)
   t48 = (v5852 >> 0x20)
   t49 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t50 = (v5861 ^ v5839)
   t51 = (v5868 * v5828)
   t52 = (v5875 ^ v5603)
   t53 = concat(0x0, ((v5894 == 1) ? 0x1 : 0x0))
   t54 = (v5904 ^ v5902)
   t55 = (v5906 * v5902)
   t56 = (v5917 >> 0x3c)
   t57 = (v5926 >> 0x20)
   t58 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
   t59 = (v5935 ^ v5913)
   t60 = (v5959 * v5902)
   t61 = (v5966 ^ v5603)
   t62 = (v5970 - v5690)
   t63 = (v5977 - v5720)
   t64 = (v6035 + v5985)
   t65 = zext<?>(v6264)
   t66 = concat(extract<63:8>(v6265), (((v5820 == 1) ? 0x1 : 0x0) & ((v5748 == 1) ? 0x1 : 0x0)))
   t67 = concat(extract<63:8>(v6265), ((((v5820 == 1) ? 0x1 : 0x0) & ((v5748 == 1) ? 0x1 : 0x0)) & ((v5894 == 1) ? 0x1 : 0x0)))
   t68 = zext<?>(v6282)
   t69 = zext<?>(v6285)
   t70 = (v6037 * v6286)
   t71 = (v6319 + v6304)
   t72 = (v6321 + v6323)
   t73 = (v6333 - v6325)
   t74 = (v6470 - v6304)
   t75 = (v6478 - v6356)
   t76 = (v6494 + v6486)
   t77 = (v6325 + v2805)
   t78 = (v6504 + v6356)
   t79 = (v6520 + v6512)
   t80 = (v6590 - v6581)
   t81 = (v6592 - v6671)
   t82 = (v6687 * v6588)
   t83 = (v6693 - v6608)
   t84 = (v6689 - v6608)
   t85 = (v6695 - v6667)
   t86 = (v6703 - v6667)
   t87 = (v6737 | v6739)
   t88 = (v6679 * v6741)
   t89 = (v6711 + v6759)
   t90 = (v6719 - v6759)
   t91 = (v6727 - v6759)
   t92 = (v6763 + v6789)
   t93 = (v6779 - v6789)
   t94 = (v6849 - v6851)
   t95 = (v6871 - v6851)
   t96 = (v6896 + v6888)
   t97 = (v6914 + v6924)
   t98 = (v6906 - v6924)
   t99 = (v6962 | v6944)
  t100 = (v6936 * v6969)
  t101 = (v6987 + v6928)
  t102 = (v7019 | v6955)
  t103 = (v7046 - v7044)
  t104 = (v7048 * v7058)
  t105 = (v7078 + v7044)
  t106 = (v7103 - v7105)
  t107 = -(v7105)
  t108 = (v7125 | v7127)
  t109 = (v7136 * v7107)
  t110 = (v7143 + v7105)
  t111 = (v7117 - v7143)
  t112 = (v7107 - v7143)
  t113 = (v7147 + v7169)
  t114 = (v7165 - v7169)
  t115 = (v7319 - v7312)
  t116 = (v7384 - v7392)
  t117 = (v7404 * v6969)
  t118 = (v7412 + v7396)
  t119 = (v7445 * v7058)
  t120 = (v7453 + v3662)
  t121 = (v7476 - v3846)
  t122 = (v7478 + v7486)
  t123 = (v7507 - v7503)
  t124 = (v7509 * v7127)
  t125 = (v7488 - v7503)
  t126 = (v7534 - v7517)
  t127 = (v7503 + v3890)
  t128 = (v7554 + v7517)
  t129 = (v7562 + v7550)
  t130 = (v7600 - v7591)
  t131 = (v7610 + v7602)
  t132 = (v7612 * v7058)
  t133 = (v7626 + v7620)
  t134 = (v7653 * v7655)
  t135 = (v7655 - v7661)
  t136 = (v7663 * v7026)
  t137 = (v7657 - v7661)
  t138 = (v7661 + v7671)
  t139 = (v7675 - v7671)
  t140 = concat(extract<63:8>(v7703), ((v5820 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v7703), (((v5820 == 1) ? 0x1 : 0x0) & ((v5894 == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v7703), ((((v5820 == 1) ? 0x1 : 0x0) & ((v5894 == 1) ? 0x1 : 0x0)) & ((v5748 == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v7764)
  t144 = zext<?>(v7790)
  t145 = zext<?>(v7795)
  t146 = zext<?>(v7887)
  t147 = (v7909 * v7902)
  t148 = (v7902 * v7717)
  t149 = extract<127:64>((zext<?>(v7902) * 0x94904d9557deeebc))
  t150 = (v7916 + v7911)
  t151 = (v7915 + v7713)
  t152 = (v7920 + zext<?>(v7930))
  t153 = (v7044 - v7987)
  t154 = (v7989 - v8045)
  t155 = (v8081 * v8083)
  t156 = (v8071 + v8085)
  t157 = (v8073 - v8085)
  t158 = (v8053 - v8085)
  t159 = (v8089 + v8113)
  t160 = (v8105 - v8113)
  t161 = (v8259 * v8083)
  t162 = (v8249 - v8267)
  t163 = (v8279 + v8271)
  t164 = (v8271 - v8289)
  t165 = (v8293 + v8241)
  t166 = (v8329 + v8267)
  t167 = (v8337 + v8289)
  t168 = (v8361 + v8353)
  t169 = (v8363 + v6541)
  t170 = zext<?>(v8459)
  t171 = (v8520 * v8518)
  t172 = (v8526 >> 0x20)
  t173 = (v8535 >> 0x3c)
  t174 = (v8528 >> (zext<64>(extract<7:0>(v8537)) & 0x3f))
  t175 = (v8544 ^ v8522)
  t176 = (v8551 * v8518)
  t177 = (v8558 ^ v8462)
  t178 = concat(extract<63:8>(v8455), 0x0)
  t179 = (v8573 * v8562)
  t180 = (v8579 ^ v8462)
  t181 = (v8581 ^ v8575)
  t182 = (v8595 * v8562)
  t183 = (v8601 - v8597)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2055)
  t234 = extract<55:48>(v2055)
  t235 = extract<47:40>(v2055)
  t236 = extract<39:32>(v2055)
  t237 = extract<31:24>(v2055)
  t238 = extract<23:16>(v2055)
  t239 = extract<15:8>(v2055)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2403)
  t248 = extract<55:48>(v2403)
  t249 = extract<47:40>(v2403)
  t250 = extract<39:32>(v2403)
  t251 = extract<31:24>(v2403)
  t252 = extract<23:16>(v2403)
  t253 = extract<15:8>(v2403)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2818)
  t269 = extract<55:48>(v2818)
  t270 = extract<47:40>(v2818)
  t271 = extract<39:32>(v2818)
  t272 = extract<31:24>(v2818)
  t273 = extract<23:16>(v2818)
  t274 = extract<15:8>(v2818)
  t275 = extract<63:56>(v2974)
  t276 = extract<55:48>(v2974)
  t277 = extract<47:40>(v2974)
  t278 = extract<39:32>(v2974)
  t279 = extract<31:24>(v2974)
  t280 = extract<23:16>(v2974)
  t281 = extract<15:8>(v2974)
  t282 = extract<63:56>(v3000)
  t283 = extract<55:48>(v3000)
  t284 = extract<47:40>(v3000)
  t285 = extract<39:32>(v3000)
  t286 = extract<31:24>(v3000)
  t287 = extract<23:16>(v3000)
  t288 = extract<15:8>(v3000)
  t289 = extract<63:56>(v3013)
  t290 = extract<55:48>(v3013)
  t291 = extract<47:40>(v3013)
  t292 = extract<39:32>(v3013)
  t293 = extract<31:24>(v3013)
  t294 = extract<23:16>(v3013)
  t295 = extract<15:8>(v3013)
  t296 = extract<63:56>(v3039)
  t297 = extract<55:48>(v3039)
  t298 = extract<47:40>(v3039)
  t299 = extract<39:32>(v3039)
  t300 = extract<31:24>(v3039)
  t301 = extract<23:16>(v3039)
  t302 = extract<15:8>(v3039)
  t303 = extract<63:56>(v3065)
  t304 = extract<55:48>(v3065)
  t305 = extract<47:40>(v3065)
  t306 = extract<39:32>(v3065)
  t307 = extract<31:24>(v3065)
  t308 = extract<23:16>(v3065)
  t309 = extract<15:8>(v3065)
  t310 = extract<63:56>(v3078)
  t311 = extract<55:48>(v3078)
  t312 = extract<47:40>(v3078)
  t313 = extract<39:32>(v3078)
  t314 = extract<31:24>(v3078)
  t315 = extract<23:16>(v3078)
  t316 = extract<15:8>(v3078)
  t317 = extract<63:56>(v3091)
  t318 = extract<55:48>(v3091)
  t319 = extract<47:40>(v3091)
  t320 = extract<39:32>(v3091)
  t321 = extract<31:24>(v3091)
  t322 = extract<23:16>(v3091)
  t323 = extract<15:8>(v3091)
  t324 = extract<63:56>(v3104)
  t325 = extract<55:48>(v3104)
  t326 = extract<47:40>(v3104)
  t327 = extract<39:32>(v3104)
  t328 = extract<31:24>(v3104)
  t329 = extract<23:16>(v3104)
  t330 = extract<15:8>(v3104)
  t331 = extract<63:56>(v3117)
  t332 = extract<55:48>(v3117)
  t333 = extract<47:40>(v3117)
  t334 = extract<39:32>(v3117)
  t335 = extract<31:24>(v3117)
  t336 = extract<23:16>(v3117)
  t337 = extract<15:8>(v3117)
  t338 = extract<63:56>(v3156)
  t339 = extract<55:48>(v3156)
  t340 = extract<47:40>(v3156)
  t341 = extract<39:32>(v3156)
  t342 = extract<31:24>(v3156)
  t343 = extract<23:16>(v3156)
  t344 = extract<15:8>(v3156)
  t345 = extract<63:56>(v3543)
  t346 = extract<55:48>(v3543)
  t347 = extract<47:40>(v3543)
  t348 = extract<39:32>(v3543)
  t349 = extract<31:24>(v3543)
  t350 = extract<23:16>(v3543)
  t351 = extract<15:8>(v3543)
  t352 = extract<63:56>(v3607)
  t353 = extract<55:48>(v3607)
  t354 = extract<47:40>(v3607)
  t355 = extract<39:32>(v3607)
  t356 = extract<31:24>(v3607)
  t357 = extract<23:16>(v3607)
  t358 = extract<15:8>(v3607)
  t359 = extract<31:0>(v4169)
  t360 = (v4171 & 0xc024c3bc)
  t361 = (extract<31:0>(v4239) & 0x5ccd2497)
  t362 = (v4221 - v4214)
  t363 = (extract<31:0>(v4230) + zext<?>(v4256))
  t364 = (v4221 - v4271)
  t365 = (v4262 - (v4246 + zext<?>(v4280)))
  t366 = (v4286 + 0x2e66924b)
  t367 = extract<63:56>(v4315)
  t368 = extract<55:48>(v4315)
  t369 = extract<47:40>(v4315)
  t370 = extract<39:32>(v4315)
  t371 = extract<31:24>(v4315)
  t372 = extract<23:16>(v4315)
  t373 = extract<15:8>(v4315)
  t374 = (v5733 - v5740)
  t375 = ((v5748 == 1) ? 0x1 : 0x0)
  t376 = (v5805 - v5812)
  t377 = ((v5820 == 1) ? 0x1 : 0x0)
  t378 = (v5879 - v5886)
  t379 = ((v5894 == 1) ? 0x1 : 0x0)
  t380 = extract<63:56>(v5944)
  t381 = extract<55:48>(v5944)
  t382 = extract<47:40>(v5944)
  t383 = extract<39:32>(v5944)
  t384 = extract<31:24>(v5944)
  t385 = extract<23:16>(v5944)
  t386 = extract<15:8>(v5944)
  t387 = extract<31:0>(v5822)
  t388 = ((((v5820 == 1) ? 0x1 : 0x0) & ((v5748 == 1) ? 0x1 : 0x0)) & ((v5894 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v6281)
  t390 = (v6282 & 0x1)
  t391 = extract<63:56>(v6286)
  t392 = extract<55:48>(v6286)
  t393 = extract<47:40>(v6286)
  t394 = extract<39:32>(v6286)
  t395 = extract<31:24>(v6285)
  t396 = extract<23:16>(v6285)
  t397 = extract<15:8>(v6285)
  t398 = extract<63:56>(v6541)
  t399 = extract<55:48>(v6541)
  t400 = extract<47:40>(v6541)
  t401 = extract<39:32>(v6541)
  t402 = extract<31:24>(v6541)
  t403 = extract<23:16>(v6541)
  t404 = extract<15:8>(v6541)
  t405 = extract<63:56>(v6741)
  t406 = extract<55:48>(v6741)
  t407 = extract<47:40>(v6741)
  t408 = extract<39:32>(v6741)
  t409 = extract<31:24>(v6741)
  t410 = extract<23:16>(v6741)
  t411 = extract<15:8>(v6741)
  t412 = extract<63:56>(v6825)
  t413 = extract<55:48>(v6825)
  t414 = extract<47:40>(v6825)
  t415 = extract<39:32>(v6825)
  t416 = extract<31:24>(v6825)
  t417 = extract<23:16>(v6825)
  t418 = extract<15:8>(v6825)
  t419 = extract<63:56>(v6815)
  t420 = extract<55:48>(v6815)
  t421 = extract<47:40>(v6815)
  t422 = extract<39:32>(v6815)
  t423 = extract<31:24>(v6815)
  t424 = extract<23:16>(v6815)
  t425 = extract<15:8>(v6815)
  t426 = extract<63:56>(v6969)
  t427 = extract<55:48>(v6969)
  t428 = extract<47:40>(v6969)
  t429 = extract<39:32>(v6969)
  t430 = extract<31:24>(v6969)
  t431 = extract<23:16>(v6969)
  t432 = extract<15:8>(v6969)
  t433 = extract<63:56>(v6991)
  t434 = extract<55:48>(v6991)
  t435 = extract<47:40>(v6991)
  t436 = extract<39:32>(v6991)
  t437 = extract<31:24>(v6991)
  t438 = extract<23:16>(v6991)
  t439 = extract<15:8>(v6991)
  t440 = extract<63:56>(v7026)
  t441 = extract<55:48>(v7026)
  t442 = extract<47:40>(v7026)
  t443 = extract<39:32>(v7026)
  t444 = extract<31:24>(v7026)
  t445 = extract<23:16>(v7026)
  t446 = extract<15:8>(v7026)
  t447 = extract<63:56>(v7082)
  t448 = extract<55:48>(v7082)
  t449 = extract<47:40>(v7082)
  t450 = extract<39:32>(v7082)
  t451 = extract<31:24>(v7082)
  t452 = extract<23:16>(v7082)
  t453 = extract<15:8>(v7082)
  t454 = extract<63:56>(v7193)
  t455 = extract<55:48>(v7193)
  t456 = extract<47:40>(v7193)
  t457 = extract<39:32>(v7193)
  t458 = extract<31:24>(v7193)
  t459 = extract<23:16>(v7193)
  t460 = extract<15:8>(v7193)
  t461 = extract<63:56>(v7416)
  t462 = extract<55:48>(v7416)
  t463 = extract<47:40>(v7416)
  t464 = extract<39:32>(v7416)
  t465 = extract<31:24>(v7416)
  t466 = extract<23:16>(v7416)
  t467 = extract<15:8>(v7416)
  t468 = extract<63:56>(v7457)
  t469 = extract<55:48>(v7457)
  t470 = extract<47:40>(v7457)
  t471 = extract<39:32>(v7457)
  t472 = extract<31:24>(v7457)
  t473 = extract<23:16>(v7457)
  t474 = extract<15:8>(v7457)
  t475 = extract<63:56>(v7570)
  t476 = extract<55:48>(v7570)
  t477 = extract<47:40>(v7570)
  t478 = extract<39:32>(v7570)
  t479 = extract<31:24>(v7570)
  t480 = extract<23:16>(v7570)
  t481 = extract<15:8>(v7570)
  t482 = extract<63:56>(v7634)
  t483 = extract<55:48>(v7634)
  t484 = extract<47:40>(v7634)
  t485 = extract<39:32>(v7634)
  t486 = extract<31:24>(v7634)
  t487 = extract<23:16>(v7634)
  t488 = extract<15:8>(v7634)
  t489 = extract<63:56>(v7703)
  t490 = extract<55:48>(v7703)
  t491 = extract<47:40>(v7703)
  t492 = extract<39:32>(v7703)
  t493 = extract<31:24>(v7703)
  t494 = extract<23:16>(v7703)
  t495 = extract<15:8>(v7703)
  t496 = extract<31:0>(v7757)
  t497 = ((((v5820 == 1) ? 0x1 : 0x0) & ((v5894 == 1) ? 0x1 : 0x0)) & ((v5748 == 1) ? 0x1 : 0x0))
  t498 = zext<?>(v7789)
  t499 = (v7790 & 0x1)
  t500 = (0x1 | v7795)
  t501 = extract<63:56>(v7928)
  t502 = extract<55:48>(v7928)
  t503 = extract<47:40>(v7928)
  t504 = extract<39:32>(v7928)
  t505 = extract<31:24>(v7928)
  t506 = extract<23:16>(v7928)
  t507 = extract<15:8>(v7928)
  t508 = extract<63:56>(v7936)
  t509 = extract<55:48>(v7936)
  t510 = extract<47:40>(v7936)
  t511 = extract<39:32>(v7936)
  t512 = extract<31:24>(v7936)
  t513 = extract<23:16>(v7936)
  t514 = extract<15:8>(v7936)
  t515 = extract<63:56>(v8137)
  t516 = extract<55:48>(v8137)
  t517 = extract<47:40>(v8137)
  t518 = extract<39:32>(v8137)
  t519 = extract<31:24>(v8137)
  t520 = extract<23:16>(v8137)
  t521 = extract<15:8>(v8137)
  t522 = concat(v7958, v7959, v7960, v7961, v7962, v7963, v7964, v7965, v7947, v7948, v7949, v7950, v7951, v7952, v7953, v7954)
  t523 = extract<63:56>(v8425)
  t524 = extract<55:48>(v8425)
  t525 = extract<47:40>(v8425)
  t526 = extract<39:32>(v8425)
  t527 = extract<31:24>(v8425)
  t528 = extract<23:16>(v8425)
  t529 = extract<15:8>(v8425)
  t530 = extract<63:56>(v8455)
  t531 = extract<55:48>(v8455)
  t532 = extract<47:40>(v8455)
  t533 = extract<39:32>(v8455)
  t534 = extract<31:24>(v8455)
  t535 = extract<23:16>(v8455)
  t536 = extract<15:8>(v8455)
  t537 = extract<7:0>(v8597)
  t538 = (0x2 * extract<7:0>(v8597))
  t539 = (0x3 * extract<7:0>(v8597))
  t540 = (0x4 * extract<7:0>(v8597))
  t541 = (0x5 * extract<7:0>(v8597))
  t542 = (0x6 * extract<7:0>(v8597))
  t543 = (0x7 * extract<7:0>(v8597))
  t544 = (0x8 * extract<7:0>(v8597))
  t545 = (0x9 * extract<7:0>(v8597))
  t546 = (0xa * extract<7:0>(v8597))
  t547 = (0xb * extract<7:0>(v8597))
  t548 = (0xc * extract<7:0>(v8597))
  t549 = (0xd * extract<7:0>(v8597))
  t550 = (0xe * extract<7:0>(v8597))
  t551 = (0xf * extract<7:0>(v8597))
  t552 = (0x10 * extract<7:0>(v8597))
  t553 = (0x11 * extract<7:0>(v8597))
  t554 = (0x12 * extract<7:0>(v8597))
  t555 = (0x13 * extract<7:0>(v8597))
  t556 = (0x14 * extract<7:0>(v8597))
  t557 = (0x15 * extract<7:0>(v8597))
  t558 = (0x16 * extract<7:0>(v8597))
  t559 = (0x17 * extract<7:0>(v8597))
  t560 = (0x18 * extract<7:0>(v8597))
  t561 = (0x19 * extract<7:0>(v8597))
  t562 = (0x1a * extract<7:0>(v8597))
  t563 = (0x1b * extract<7:0>(v8597))
  t564 = (0x1c * extract<7:0>(v8597))
  t565 = (0x1d * extract<7:0>(v8597))
  t566 = (0x1e * extract<7:0>(v8597))
  t567 = (0x1f * extract<7:0>(v8597))
  t568 = (0x20 * extract<7:0>(v8597))
  t569 = (0x21 * extract<7:0>(v8597))
  t570 = (0x22 * extract<7:0>(v8597))
  t571 = (0x23 * extract<7:0>(v8597))
  t572 = (0x24 * extract<7:0>(v8597))
  t573 = (0x25 * extract<7:0>(v8597))
  t574 = (0x26 * extract<7:0>(v8597))
  t575 = (0x27 * extract<7:0>(v8597))
  t576 = (0x28 * extract<7:0>(v8597))
  t577 = (0x29 * extract<7:0>(v8597))
  t578 = (0x2a * extract<7:0>(v8597))
  t579 = (0x2b * extract<7:0>(v8597))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410940a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410c482d: mov rbp, rsp
    rbp = v2783;

    // 0x1410c4837: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410c4842: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410c484b: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1410c4872: mov r13, rcx
    r13 = v2859;

    // 0x1410c4875: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1410c4887: mov rdx, rcx
    rdx = v2867;

    // 0x1410c489a: imul rsi, r13
    rsi = v2887;

    // 0x1410c48c2: mov rdx, r15
    rdx = v2937;

    // 0x1410c48d7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410c48ef: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1410c48fb: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1410c490a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1410c4919: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1410c4928: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1410c4934: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1410c4940: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1410c494f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1410c495b: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1410c496a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1410c4997: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1410c49c1: mov r9, rcx
    r9 = v2867;

    // 0x1410c49d4: imul r10, r13
    r10 = v3203;

    // 0x1410c49f9: mov r9, rcx
    r9 = v2867;

    // 0x1410c4a0c: imul r10, r13
    r10 = v3265;

    // 0x1410c4a31: mov r9, rcx
    r9 = v2867;

    // 0x1410c4a44: imul r10, r13
    r10 = v3327;

    // 0x1410c4a69: mov r9, rcx
    r9 = v2867;

    // 0x1410c4a7c: imul r10, r13
    r10 = v3389;

    // 0x1410c4aa1: mov r9, rcx
    r9 = v2867;

    // 0x1410c4ab4: imul r10, r13
    r10 = v3451;

    // 0x1410c4ad9: mov r9, rcx
    r9 = v2867;

    // 0x1410c4aec: imul r10, r13
    r10 = v3513;

    // 0x1410c4b00: mov rax, qword ptr [rbp - 0x20]
    rax = v3091;

    // 0x1410c4b15: mov r8, rcx
    r8 = v2867;

    // 0x1410c4b28: imul r9, r13
    r9 = v3577;

    // 0x1410c4b3c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3104;

    // 0x1410c4b61: mov rdx, rax
    rdx = v3631;

    // 0x1410c4b99: imul rdi, r13
    rdi = v3689;

    // 0x1410c4bb5: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3026;

    // 0x1410c4bc6: mov r8, r10
    r8 = v3730;

    // 0x1410c4bd9: imul r9, r13
    r9 = v3750;

    // 0x1410c4bfe: mov r8, r10
    r8 = v3730;

    // 0x1410c4c11: imul r9, r13
    r9 = v3812;

    // 0x1410c4c2b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2917;

    // 0x1410c4c3d: imul r15, r13
    r15 = v3865;

    // 0x1410c4c68: mov rsi, r10
    rsi = v3730;

    // 0x1410c4c7b: imul r8, r13
    r8 = v3949;

    // 0x1410c4c9f: mov r9, r8
    r9 = v3988;

    // 0x1410c4ca5: add r9, qword ptr [rbp - 0x28]
    r9 = t1;

    // 0x1410c4ca9: imul r9, r13
    r9 = v4006;

    // 0x1410c4cd7: sub r8, r9
    r8 = t2;

    // 0x1410c4cdd: add rsi, r9
    rsi = t3;

    // 0x1410c4ce0: imul r8, rax
    r8 = v4060;

    // 0x1410c4ce4: mov rdx, rax
    rdx = v4035;

    // 0x1410c4ce7: add rsi, r8
    rsi = t4;

    // 0x1410c4d07: imul rdi, r13
    rdi = v4117;

    // 0x1410c4d0b: mov rcx, r13
    rcx = v2861;

    // 0x1410c4d1f: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1410c4d23: mov edi, r10d
    rdi = t5;

    // 0x1410c4d26: and edi, 0xc024c3bc
    rdi = t6;

    // 0x1410c4d2c: add rdi, rdi
    rdi = t7;

    // 0x1410c4d39: add rax, r10
    rax = t8;

    // 0x1410c4d3c: mov r8, rax
    r8 = v4192;

    // 0x1410c4d3f: sub rax, rdi
    rax = t9;

    // 0x1410c4d4c: mov rdi, r10
    rdi = v4169;

    // 0x1410c4d4f: and rdi, r13
    rdi = t10;

    // 0x1410c4d52: and r8, r13
    r8 = t11;

    // 0x1410c4d55: mov r15, r10
    r15 = v4169;

    // 0x1410c4d58: shr r15, 0x21
    r15 = t12;

    // 0x1410c4d5c: mov r9, r10
    r9 = v4169;

    // 0x1410c4d5f: shr r9, 0x20
    r9 = t13;

    // 0x1410c4d63: and r9d, 0x5ccd2497
    r9 = t14;

    // 0x1410c4d6d: adc r15d, 0
    r15 = t15;

    // 0x1410c4d71: and rax, r13
    rax = t16;

    // 0x1410c4d77: sbb r15d, r9d
    r15 = t17;

    // 0x1410c4d88: add r15d, 0x2e66924b
    r15 = t18;

    // 0x1410c4d8f: shl r15, 0x21
    r15 = t19;

    // 0x1410c4d93: or r15, rax
    r15 = t20;

    // 0x1410c4dcb: mov r8, rcx
    r8 = v4129;

    // 0x1410c4dce: imul rdi, rcx
    rdi = v4372;

    // 0x1410c4dd5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2867;

    // 0x1410c4ddc: mov r9, rdi
    r9 = v4386;

    // 0x1410c4dec: imul rax, rdx
    rax = v4408;

    // 0x1410c4df0: mov r12, rdx
    r12 = v4088;

    // 0x1410c4e06: mov rdi, rsi
    rdi = v4439;

    // 0x1410c4e2d: mov rcx, r9
    rcx = v4404;

    // 0x1410c4e36: imul rsi, rdi
    rsi = v4481;

    // 0x1410c4e3a: mov rdx, rdi
    rdx = v4441;

    // 0x1410c4e5c: mov rsi, r13
    rsi = v4297;

    // 0x1410c4e7f: imul rdi, r8
    rdi = v4566;

    // 0x1410c4e83: mov r11, r8
    r11 = v4380;

    // 0x1410c4ea6: imul rax, rdx
    rax = v4607;

    // 0x1410c4ebb: mov rsi, r13
    rsi = v4297;

    // 0x1410c4ec5: mov rcx, rsi
    rcx = v4667;

    // 0x1410c4ecc: mov rdi, rsi
    rdi = v4667;

    // 0x1410c4ee3: mov r9, r13
    r9 = v4297;

    // 0x1410c4eed: mov rcx, r9
    rcx = v4714;

    // 0x1410c4ef4: mov rsi, r9
    rsi = v4714;

    // 0x1410c4f16: mov r9, r13
    r9 = v4297;

    // 0x1410c4f20: mov rcx, r9
    rcx = v4776;

    // 0x1410c4f27: mov r10, r9
    r10 = v4776;

    // 0x1410c4f67: mov r8, r13
    r8 = v4297;

    // 0x1410c4f71: mov rcx, r8
    rcx = v4860;

    // 0x1410c4f78: mov r9, r8
    r9 = v4860;

    // 0x1410c4faf: mov r8, r13
    r8 = v4297;

    // 0x1410c4fb9: mov rcx, r8
    rcx = v4946;

    // 0x1410c4fc0: mov r9, r8
    r9 = v4946;

    // 0x1410c4ffd: mov r14, r13
    r14 = v4297;

    // 0x1410c5000: mov rdi, r13
    rdi = v4297;

    // 0x1410c500a: mov rcx, rdi
    rcx = v5043;

    // 0x1410c5011: mov r8, rdi
    r8 = v5043;

    // 0x1410c5028: mov r10, r13
    r10 = v4297;

    // 0x1410c5032: mov rcx, r10
    rcx = v5090;

    // 0x1410c5039: mov rdi, r10
    rdi = v5090;

    // 0x1410c505c: mov r13, qword ptr [rbp - 0x48]
    r13 = v2831;

    // 0x1410c507e: sub rsi, rax
    rsi = v5191;

    // 0x1410c5081: imul rsi, rcx
    rsi = v5193;

    // 0x1410c50a7: mov r9, r14
    r9 = v5032;

    // 0x1410c50b1: mov rcx, r9
    rcx = v5249;

    // 0x1410c50b8: mov r10, r9
    r10 = v5249;

    // 0x1410c50eb: mov r9, r14
    r9 = v5032;

    // 0x1410c50fc: mov rcx, r9
    rcx = v5334;

    // 0x1410c5103: mov r10, r9
    r10 = v5334;

    // 0x1410c5142: mov r9, r14
    r9 = v5032;

    // 0x1410c514c: mov rcx, r9
    rcx = v5434;

    // 0x1410c5153: mov r10, r9
    r10 = v5434;

    // 0x1410c516e: add rsi, rax
    rsi = v5201;

    // 0x1410c5171: mov rax, r10
    rax = v5474;

    // 0x1410c518a: mov rdx, rax
    rdx = v5522;

    // 0x1410c519b: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1410c519f: mov r8, r10
    r8 = v5544;

    // 0x1410c51a2: xor r8, rdi
    r8 = t21;

    // 0x1410c51a5: imul r8, rdi
    r8 = t22;

    // 0x1410c51a9: mov rcx, r8
    rcx = v5555;

    // 0x1410c51ac: shr rcx, 0x3c
    rcx = t23;

    // 0x1410c51b0: mov rax, r8
    rax = v5555;

    // 0x1410c51b3: shr rax, 0x20
    rax = t24;

    // 0x1410c51b7: shr rax, cl
    rax = t25;

    // 0x1410c51be: add r9, rsi
    r9 = v5492;

    // 0x1410c51c1: xor rax, r8
    rax = t26;

    // 0x1410c51c4: imul rax, rdi
    rax = t27;

    // 0x1410c51d2: mov rdi, r10
    rdi = v5544;

    // 0x1410c51d5: xor rdi, rsi
    rdi = t28;

    // 0x1410c51d8: imul rdi, rsi
    rdi = t29;

    // 0x1410c51dc: mov rcx, rdi
    rcx = v5618;

    // 0x1410c51df: shr rcx, 0x3c
    rcx = t30;

    // 0x1410c51e3: mov r8, rdi
    r8 = v5618;

    // 0x1410c51e6: shr r8, 0x20
    r8 = t31;

    // 0x1410c51ea: shr r8, cl
    r8 = t32;

    // 0x1410c51ed: xor r8, rdi
    r8 = t33;

    // 0x1410c51f0: imul r8, rsi
    r8 = t34;

    // 0x1410c51f4: mov r15, r12
    r15 = v4420;

    // 0x1410c5211: mov r11, r9
    r11 = v5588;

    // 0x1410c521f: imul rdx, rcx
    rdx = v5682;

    // 0x1410c5223: mov r9, rdx
    r9 = v5716;

    // 0x1410c522a: xor r8, rax
    r8 = t35;

    // 0x1410c5248: mov rdi, r10
    rdi = v5544;

    // 0x1410c524b: xor rdi, rsi
    rdi = t36;

    // 0x1410c524e: imul rdi, rsi
    rdi = t37;

    // 0x1410c5252: mov rcx, rdi
    rcx = v5765;

    // 0x1410c5255: shr rcx, 0x3c
    rcx = t38;

    // 0x1410c5259: mov r8, rdi
    r8 = v5765;

    // 0x1410c525c: shr r8, 0x20
    r8 = t39;

    // 0x1410c5260: shr r8, cl
    r8 = t40;

    // 0x1410c5263: xor r8, rdi
    r8 = t41;

    // 0x1410c5266: imul r8, rsi
    r8 = t42;

    // 0x1410c526a: xor r8, rax
    r8 = t43;

    // 0x1410c527a: sete r13b
    r13 = t44;

    // 0x1410c528c: mov rdi, r10
    rdi = v5544;

    // 0x1410c528f: xor rdi, rsi
    rdi = t45;

    // 0x1410c5292: imul rdi, rsi
    rdi = t46;

    // 0x1410c5296: mov rcx, rdi
    rcx = v5839;

    // 0x1410c5299: shr rcx, 0x3c
    rcx = t47;

    // 0x1410c529d: mov r8, rdi
    r8 = v5839;

    // 0x1410c52a0: shr r8, 0x20
    r8 = t48;

    // 0x1410c52a4: shr r8, cl
    r8 = t49;

    // 0x1410c52a7: xor r8, rdi
    r8 = t50;

    // 0x1410c52aa: imul r8, rsi
    r8 = t51;

    // 0x1410c52ae: xor r8, rax
    r8 = t52;

    // 0x1410c52be: sete bl
    rbx = t53;

    // 0x1410c52ce: mov r8, r10
    r8 = v5544;

    // 0x1410c52d1: xor r8, rsi
    r8 = t54;

    // 0x1410c52d4: imul r8, rsi
    r8 = t55;

    // 0x1410c52d8: mov rcx, r8
    rcx = v5913;

    // 0x1410c52db: shr rcx, 0x3c
    rcx = t56;

    // 0x1410c52df: mov rdi, r8
    rdi = v5913;

    // 0x1410c52e2: shr rdi, 0x20
    rdi = t57;

    // 0x1410c52e6: shr rdi, cl
    rdi = t58;

    // 0x1410c52f3: mov r10, qword ptr [rbp - 0x28]
    r10 = v4315;

    // 0x1410c52f7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4150;

    // 0x1410c52ff: xor rdi, r8
    rdi = t59;

    // 0x1410c5302: imul rdi, rsi
    rdi = t60;

    // 0x1410c5306: xor rdi, rax
    rdi = t61;

    // 0x1410c5309: sub rdi, r11
    rdi = t62;

    // 0x1410c530c: sub rdi, r9
    rdi = t63;

    // 0x1410c5319: mov r12, qword ptr [rbp - 0x68]
    r12 = v3052;

    // 0x1410c531d: mov rdx, r12
    rdx = v5995;

    // 0x1410c5320: xor rdx, rax
    rdx = v5993;

    // 0x1410c5327: mov rcx, rdx
    rcx = v6006;

    // 0x1410c532e: mov rsi, rdx
    rsi = v6006;

    // 0x1410c5342: add r14, rdi
    r14 = t64;

    // 0x1410c5356: mov rdx, r12
    rdx = v5995;

    // 0x1410c5359: xor rdx, rax
    rdx = v6056;

    // 0x1410c5360: mov rcx, rdx
    rcx = v6067;

    // 0x1410c5367: mov rdi, rdx
    rdi = v6067;

    // 0x1410c5392: mov r10, r12
    r10 = v5995;

    // 0x1410c5395: xor r10, rdi
    r10 = v6123;

    // 0x1410c539c: mov rcx, r10
    rcx = v6134;

    // 0x1410c53a3: mov rdx, r10
    rdx = v6134;

    // 0x1410c53c1: mov r10, r12
    r10 = v5995;

    // 0x1410c53c4: xor r10, rdi
    r10 = v6181;

    // 0x1410c53cb: mov rcx, r10
    rcx = v6192;

    // 0x1410c53d2: mov r11, r10
    r11 = v6192;

    // 0x1410c5403: mov eax, r13d
    rax = t65;

    // 0x1410c5406: and al, byte ptr [rbp - 1]
    rax = t66;

    // 0x1410c5409: and al, bl
    rax = t67;

    // 0x1410c540b: movzx eax, al
    rax = t68;

    // 0x1410c540e: and eax, r15d
    rax = t69;

    // 0x1410c5415: imul r14, rax
    r14 = t70;

    // 0x1410c5419: mov r9, qword ptr [rbp - 0x98]
    r9 = v4441;

    // 0x1410c5427: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5716;

    // 0x1410c542b: lea rdx, [rbx + r14]
    rdx = t71;

    // 0x1410c542f: mov r8, qword ptr [rbp - 0x30]
    r8 = v5588;

    // 0x1410c5433: add rdx, r8
    rdx = t72;

    // 0x1410c5440: sub rdi, rdx
    rdi = t73;

    // 0x1410c544e: imul rdi, rax
    rdi = v6335;

    // 0x1410c5466: mov r10, r12
    r10 = v5995;

    // 0x1410c5469: xor r10, r13
    r10 = v6376;

    // 0x1410c5470: mov rcx, r10
    rcx = v6387;

    // 0x1410c5477: mov rax, r10
    rax = v6387;

    // 0x1410c548b: mov r12, qword ptr [rbp - 0x40]
    r12 = v4637;

    // 0x1410c548f: mov r15, qword ptr [rbp - 0x38]
    r15 = v4524;

    // 0x1410c54ae: sub rax, r14
    rax = t74;

    // 0x1410c54b1: sub rax, rdi
    rax = t75;

    // 0x1410c54be: add rsi, rax
    rsi = t76;

    // 0x1410c54c1: add rdx, qword ptr [rbp - 0xd0]
    rdx = t77;

    // 0x1410c54c8: add rdx, rdi
    rdx = t78;

    // 0x1410c54d5: add rax, rdx
    rax = t79;

    // 0x1410c54df: add rax, rsi
    rax = v6522;

    // 0x1410c54e6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2831;

    // 0x1410c54f2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4039;

    // 0x1410c54fc: mov r9, qword ptr [rbp - 0x50]
    r9 = v2818;

    // 0x1410c5500: mov rax, r9
    rax = v6588;

    // 0x1410c5503: sub rax, rdx
    rax = t80;

    // 0x1410c5506: mov r10, qword ptr [rbp - 0x20]
    r10 = v5136;

    // 0x1410c550a: mov rsi, r10
    rsi = v6600;

    // 0x1410c5511: add rdx, rsi
    rdx = v6581;

    // 0x1410c5531: mov r12, qword ptr [rbp - 0x18]
    r12 = v5522;

    // 0x1410c5535: mov rdi, r12
    rdi = v6643;

    // 0x1410c5538: mov r13, qword ptr [rbp - 0x90]
    r13 = v5173;

    // 0x1410c553f: or rdi, r13
    rdi = v6647;

    // 0x1410c5546: imul rcx, rdi
    rcx = v6635;

    // 0x1410c554a: add rsi, rcx
    rsi = v6667;

    // 0x1410c554d: sub rax, rsi
    rax = t81;

    // 0x1410c555a: imul rsi, r9
    rsi = t82;

    // 0x1410c555e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3117;

    // 0x1410c5565: sub r8, rdx
    r8 = t83;

    // 0x1410c5568: sub rsi, rdx
    rsi = t84;

    // 0x1410c556e: sub r8, rcx
    r8 = t85;

    // 0x1410c5571: sub rsi, rcx
    rsi = t86;

    // 0x1410c5574: mov r14, qword ptr [rbp - 0x10]
    r14 = v6286;

    // 0x1410c5578: mov rcx, r14
    rcx = v6735;

    // 0x1410c557b: mov r15, qword ptr [rbp - 0x60]
    r15 = v5703;

    // 0x1410c557f: or rcx, r15
    rcx = t87;

    // 0x1410c5586: imul rax, rcx
    rax = t88;

    // 0x1410c558a: add rdx, rax
    rdx = t89;

    // 0x1410c558d: sub r8, rax
    r8 = t90;

    // 0x1410c5590: sub rsi, rax
    rsi = t91;

    // 0x1410c5593: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6343;

    // 0x1410c559a: imul r8, rdi
    r8 = v6771;

    // 0x1410c559e: add rdx, r8
    rdx = t92;

    // 0x1410c55a1: sub rsi, r8
    rsi = t93;

    // 0x1410c55a4: mov r9, r11
    r9 = v6530;

    // 0x1410c55ab: add rsi, rdx
    rsi = v6793;

    // 0x1410c55ae: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x1410c55b5: mov rax, qword ptr [rbp - 0x40]
    rax = v6541;

    // 0x1410c55c0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2974;

    // 0x1410c55c7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4315;

    // 0x1410c55cb: sub rcx, rsi
    rcx = t94;

    // 0x1410c55ce: mov r8, r10
    r8 = v6600;

    // 0x1410c55d1: mov rax, r10
    rax = v6600;

    // 0x1410c55e5: sub rdx, rsi
    rdx = t95;

    // 0x1410c55e8: mov r10, rsi
    r10 = v6851;

    // 0x1410c55eb: sub rdx, rax
    rdx = v6878;

    // 0x1410c55f8: add rsi, rdx
    rsi = t96;

    // 0x1410c55fb: sub rcx, rax
    rcx = v6853;

    // 0x1410c55fe: add rax, r10
    rax = v6886;

    // 0x1410c5601: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6649;

    // 0x1410c5605: imul rsi, rbx
    rsi = v6898;

    // 0x1410c5609: add rax, rsi
    rax = t97;

    // 0x1410c560c: sub rcx, rsi
    rcx = t98;

    // 0x1410c560f: or r15, rdi
    r15 = v6739;

    // 0x1410c5612: mov rdx, r12
    rdx = v6643;

    // 0x1410c5615: mov rsi, r14
    rsi = v6735;

    // 0x1410c5618: or rdx, r14
    rdx = v6735;

    // 0x1410c561b: or rsi, r11
    rsi = v6953;

    // 0x1410c561e: or rsi, r15
    rsi = t99;

    // 0x1410c5625: imul rcx, rsi
    rcx = t100;

    // 0x1410c5629: add rcx, rax
    rcx = t101;

    // 0x1410c562c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x1410c5637: or r8, r13
    r8 = v6647;

    // 0x1410c563a: or r15, r8
    r15 = v6944;

    // 0x1410c563d: or r15, rdx
    r15 = t102;

    // 0x1410c5644: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3156;

    // 0x1410c564b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3000;

    // 0x1410c5652: sub rdx, rcx
    rdx = t103;

    // 0x1410c5655: mov r11, r15
    r11 = v7026;

    // 0x1410c5658: or r11, r9
    r11 = v7056;

    // 0x1410c565b: mov rdi, r9
    rdi = v6809;

    // 0x1410c5662: imul rdx, r11
    rdx = t104;

    // 0x1410c5666: add rdx, rcx
    rdx = t105;

    // 0x1410c566d: mov r13, rax
    r13 = v6999;

    // 0x1410c5670: mov r10, qword ptr [rbp - 0x100]
    r10 = v3013;

    // 0x1410c5677: mov rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x1410c567b: sub r10, rax
    r10 = t106;

    // 0x1410c5681: sub rdx, rax
    rdx = t107;

    // 0x1410c5684: mov rsi, r8
    rsi = v7012;

    // 0x1410c5687: mov r15, qword ptr [rbp - 0x30]
    r15 = v6741;

    // 0x1410c568b: or rsi, r15
    rsi = t108;

    // 0x1410c568e: or rsi, r12
    rsi = v7129;

    // 0x1410c5691: imul rsi, r10
    rsi = t109;

    // 0x1410c5695: lea r9, [rsi + rax]
    r9 = t110;

    // 0x1410c5699: sub rdx, rsi
    rdx = t111;

    // 0x1410c569c: sub r10, rsi
    r10 = t112;

    // 0x1410c569f: mov rsi, r10
    rsi = v7157;

    // 0x1410c56a2: mov r14, qword ptr [rbp - 0x88]
    r14 = v6343;

    // 0x1410c56a9: imul rdx, r14
    rdx = v7149;

    // 0x1410c56ad: add r9, rdx
    r9 = t113;

    // 0x1410c56b0: sub rsi, rdx
    rsi = t114;

    // 0x1410c56b7: add rsi, r9
    rsi = v7173;

    // 0x1410c56c1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4039;

    // 0x1410c56c8: mov rsi, rdx
    rsi = v7212;

    // 0x1410c56df: mov rdi, rdx
    rdi = v7212;

    // 0x1410c56f9: mov rsi, rdi
    rsi = v7236;

    // 0x1410c570f: mov r9, qword ptr [rbp - 0x138]
    r9 = v3039;

    // 0x1410c5716: sub r9, rdx
    r9 = t115;

    // 0x1410c5719: mov rsi, r9
    rsi = v7321;

    // 0x1410c571c: mov r12, r9
    r12 = v7321;

    // 0x1410c572e: mov rax, qword ptr [rbp - 0x48]
    rax = v2831;

    // 0x1410c5738: sub r9, rsi
    r9 = v7348;

    // 0x1410c5748: add rdx, rsi
    rdx = v7312;

    // 0x1410c574b: mov r9, r12
    r9 = v7331;

    // 0x1410c574e: sub r9, rsi
    r9 = v7382;

    // 0x1410c5751: imul r10, rbx
    r10 = v7366;

    // 0x1410c5758: sub r9, r10
    r9 = t116;

    // 0x1410c575b: imul r9, qword ptr [rbp - 0x10]
    r9 = t117;

    // 0x1410c5760: add r9, rdx
    r9 = t118;

    // 0x1410c576a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3631;

    // 0x1410c5778: add rdx, qword ptr [rbp - 0x68]
    rdx = v7437;

    // 0x1410c577c: imul rdx, r11
    rdx = t119;

    // 0x1410c5780: add rdx, qword ptr [rbp - 0x110]
    rdx = t120;

    // 0x1410c578e: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3078;

    // 0x1410c5795: sub rdi, qword ptr [rbp - 0x70]
    rdi = t121;

    // 0x1410c57a3: add rdi, rdx
    rdi = t122;

    // 0x1410c57a6: or r8, qword ptr [rbp - 0x18]
    r8 = v7012;

    // 0x1410c57aa: imul r8, rdi
    r8 = v7488;

    // 0x1410c57ae: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2955;

    // 0x1410c57b5: sub rsi, r8
    rsi = t123;

    // 0x1410c57b8: imul rsi, r15
    rsi = t124;

    // 0x1410c57bc: mov r15, qword ptr [rbp - 0x58]
    r15 = v6809;

    // 0x1410c57c0: mov rdx, r15
    rdx = v7521;

    // 0x1410c57c3: mov rbx, r14
    rbx = v7167;

    // 0x1410c57c6: or rdx, r14
    rdx = v7167;

    // 0x1410c57c9: sub rdi, r8
    rdi = t125;

    // 0x1410c57cc: sub rdi, rsi
    rdi = t126;

    // 0x1410c57cf: imul rdi, rdx
    rdi = v7542;

    // 0x1410c57d3: add r8, qword ptr [rbp - 0x108]
    r8 = t127;

    // 0x1410c57da: add r8, rsi
    r8 = t128;

    // 0x1410c57dd: add r8, rdi
    r8 = t129;

    // 0x1410c57f4: mov r14, rax
    r14 = v7339;

    // 0x1410c57f7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3104;

    // 0x1410c57fe: sub rdi, rdx
    rdi = t130;

    // 0x1410c580b: add rsi, rdi
    rsi = t131;

    // 0x1410c580e: imul rsi, r11
    rsi = t132;

    // 0x1410c581f: add rax, rsi
    rax = t133;

    // 0x1410c5833: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3117;

    // 0x1410c583a: imul rax, rdx
    rax = t134;

    // 0x1410c583e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4315;

    // 0x1410c5842: sub rdx, rsi
    rdx = t135;

    // 0x1410c5845: imul rdx, qword ptr [rbp - 0x60]
    rdx = t136;

    // 0x1410c584a: sub rax, rsi
    rax = t137;

    // 0x1410c584d: add rsi, rdx
    rsi = t138;

    // 0x1410c5850: sub rax, rdx
    rax = t139;

    // 0x1410c5857: add rax, rsi
    rax = v7683;

    // 0x1410c5864: mov r9, qword ptr [rbp - 0x150]
    r9 = v3143;

    // 0x1410c5873: mov r10, qword ptr [rbp - 0x158]
    r10 = v3130;

    // 0x1410c5884: mov al, byte ptr [rbp - 3]
    rax = t140;

    // 0x1410c5887: and al, byte ptr [rbp - 2]
    rax = t141;

    // 0x1410c588a: and al, byte ptr [rbp - 1]
    rax = t142;

    // 0x1410c588d: mov r8d, eax
    r8 = t143;

    // 0x1410c5890: mov rdx, r14
    rdx = v7598;

    // 0x1410c5898: mov r12, qword ptr [rbp - 0x98]
    r12 = v4441;

    // 0x1410c58a2: mov r11, r14
    r11 = v7598;

    // 0x1410c58a5: movzx edx, r8b
    rdx = t144;

    // 0x1410c58a9: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4420;

    // 0x1410c58b0: and edx, r8d
    rdx = t145;

    // 0x1410c58b9: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4595;

    // 0x1410c58f2: or eax, edx
    rax = t146;

    // 0x1410c58f4: or eax, r14d
    rax = t146;

    // 0x1410c58f7: or eax, r12d
    rax = t146;

    // 0x1410c58fa: mov r8, r10
    r8 = v7729;

    // 0x1410c58fd: imul r8, rax
    r8 = t147;

    // 0x1410c5901: mul r9
    rax = t148;
    rdx = t149;

    // 0x1410c5904: add rdx, r8
    rdx = t150;

    // 0x1410c5907: add rax, rsi
    rax = t151;

    // 0x1410c590a: adc rdx, rdi
    rdx = t152;

    // 0x1410c590d: mov r12, r13
    r12 = v7101;

    // 0x1410c5938: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5032;

    // 0x1410c593f: sub rcx, r9
    rcx = t153;

    // 0x1410c594c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5136;

    // 0x1410c5966: add r9, rdi
    r9 = v7987;

    // 0x1410c5969: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2863;

    // 0x1410c5976: imul rsi, qword ptr [rbp - 0x38]
    rsi = v8033;

    // 0x1410c597b: add rdi, rsi
    rdi = v8041;

    // 0x1410c597e: sub rcx, rdi
    rcx = t154;

    // 0x1410c5981: mov r8, qword ptr [rbp - 0x160]
    r8 = v2987;

    // 0x1410c5992: mov rsi, rcx
    rsi = v8053;

    // 0x1410c5995: mov r11, qword ptr [rbp - 0x30]
    r11 = v6741;

    // 0x1410c5999: imul rsi, r11
    rsi = t155;

    // 0x1410c599d: add rdi, rsi
    rdi = t156;

    // 0x1410c59a0: sub r8, rsi
    r8 = t157;

    // 0x1410c59a3: sub rcx, rsi
    rcx = t158;

    // 0x1410c59a6: imul r8, rbx
    r8 = v8097;

    // 0x1410c59aa: add rdi, r8
    rdi = t159;

    // 0x1410c59ad: sub rcx, r8
    rcx = t160;

    // 0x1410c59b4: add rcx, rdi
    rcx = v8117;

    // 0x1410c59be: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5474;

    // 0x1410c59c5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6444;

    // 0x1410c59f4: add rdi, rsi
    rdi = v8188;

    // 0x1410c5a08: add rsi, rdx
    rsi = v8219;

    // 0x1410c5a0b: imul rsi, qword ptr [rbp - 0x90]
    rsi = v8221;

    // 0x1410c5a29: sub rdx, r8
    rdx = v8233;

    // 0x1410c5a39: imul r9, r11
    r9 = t161;

    // 0x1410c5a3d: sub rdx, r9
    rdx = t162;

    // 0x1410c5a4a: add rcx, rdx
    rcx = t163;

    // 0x1410c5a4d: imul rcx, rbx
    rcx = v8281;

    // 0x1410c5a51: sub rdx, rcx
    rdx = t164;

    // 0x1410c5a54: add rdx, rdi
    rdx = t165;

    // 0x1410c5a5b: add rax, qword ptr [rbp - 0xc0]
    rax = v3026;

    // 0x1410c5a65: add rax, r8
    rax = v8321;

    // 0x1410c5a68: add rax, r9
    rax = t166;

    // 0x1410c5a6b: add rax, rcx
    rax = t167;

    // 0x1410c5a6e: add rax, rdx
    rax = v8345;

    // 0x1410c5a7b: add rcx, rax
    rcx = t168;

    // 0x1410c5a7e: add rcx, qword ptr [rbp - 0x40]
    rcx = t169;

    // 0x1410c5a89: pop rbp
    rbp = v2057;

    // 0x1403f76af: mov rsp, r12
    rsp = v7944;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6815;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6991;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7082;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7193;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7416;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7457;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7570;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7634;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7703;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t170;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8137;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v8405;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v8462;

    // 0x14000fc5a: imul r9, r8
    r9 = t171;

    // 0x14000fc5e: mov r10, r9
    r10 = v8522;

    // 0x14000fc61: shr r10, 0x20
    r10 = t172;

    // 0x14000fc65: mov rcx, r9
    rcx = v8522;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t173;

    // 0x14000fc6c: shr r10, cl
    r10 = t174;

    // 0x14000fc6f: xor r10, r9
    r10 = t175;

    // 0x14000fc72: imul r10, r8
    r10 = t176;

    // 0x14000fc76: xor r10, rdx
    r10 = t177;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t178;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t179;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t180;

    // 0x14000fca0: xor rcx, rax
    rcx = t181;

    // 0x14000fcad: imul rax, r10
    rax = t182;

    // 0x14000fcb8: sub rdx, rax
    rdx = t183;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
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
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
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
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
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
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t226;
    *(uint8_t*)0x7fff001fef3e = t227;
    *(uint8_t*)0x7fff001fef3d = t228;
    *(uint8_t*)0x7fff001fef3c = t229;
    *(uint8_t*)0x7fff001fef3b = t230;
    *(uint8_t*)0x7fff001fef3a = t231;
    *(uint8_t*)0x7fff001fef39 = t232;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t233;
    *(uint8_t*)0x7fff001fef46 = t234;
    *(uint8_t*)0x7fff001fef45 = t235;
    *(uint8_t*)0x7fff001fef44 = t236;
    *(uint8_t*)0x7fff001fef43 = t237;
    *(uint8_t*)0x7fff001fef42 = t238;
    *(uint8_t*)0x7fff001fef41 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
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

    // 0x1403bd805: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410940b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410940c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1410940da: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf1;
    *(uint8_t*)0x7fff001fefe6 = 0x9d;
    *(uint8_t*)0x7fff001fefe5 = 0x8f;
    *(uint8_t*)0x7fff001fefe4 = 0x2e;
    *(uint8_t*)0x7fff001fefe3 = 0x29;
    *(uint8_t*)0x7fff001fefe2 = 0x8;
    *(uint8_t*)0x7fff001fefe1 = 0xd6;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410c482c: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410c483b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x97;
    *(uint8_t*)0x7fff001fed66 = 0x7;
    *(uint8_t*)0x7fff001fed65 = 0x6e;
    *(uint8_t*)0x7fff001fed64 = 0xae;
    *(uint8_t*)0x7fff001fed63 = 0xc3;
    *(uint8_t*)0x7fff001fed62 = 0xd4;
    *(uint8_t*)0x7fff001fed61 = 0x80;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1410c4847: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t268;
    *(uint8_t*)0x7fff001fede6 = t269;
    *(uint8_t*)0x7fff001fede5 = t270;
    *(uint8_t*)0x7fff001fede4 = t271;
    *(uint8_t*)0x7fff001fede3 = t272;
    *(uint8_t*)0x7fff001fede2 = t273;
    *(uint8_t*)0x7fff001fede1 = t274;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1410c486c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7fb5d93a5fefdc7c;

    // 0x1410c48b1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2917;

    // 0x1410c48d0: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xbc;
    *(uint8_t*)0x7fff001fecee = 0xe6;
    *(uint8_t*)0x7fff001feced = 0x9d;
    *(uint8_t*)0x7fff001fecec = 0x8a;
    *(uint8_t*)0x7fff001feceb = 0xa7;
    *(uint8_t*)0x7fff001fecea = 0x32;
    *(uint8_t*)0x7fff001fece9 = 0x71;
    *(uint64_t*)0x7fff001fece8 = v2955;

    // 0x1410c48dc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t275;
    *(uint8_t*)0x7fff001fed1e = t276;
    *(uint8_t*)0x7fff001fed1d = t277;
    *(uint8_t*)0x7fff001fed1c = t278;
    *(uint8_t*)0x7fff001fed1b = t279;
    *(uint8_t*)0x7fff001fed1a = t280;
    *(uint8_t*)0x7fff001fed19 = t281;
    *(uint64_t*)0x7fff001fed18 = v2974;

    // 0x1410c48e8: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v2987;

    // 0x1410c48f4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t282;
    *(uint8_t*)0x7fff001fed0e = t283;
    *(uint8_t*)0x7fff001fed0d = t284;
    *(uint8_t*)0x7fff001fed0c = t285;
    *(uint8_t*)0x7fff001fed0b = t286;
    *(uint8_t*)0x7fff001fed0a = t287;
    *(uint8_t*)0x7fff001fed09 = t288;
    *(uint64_t*)0x7fff001fed08 = v3000;

    // 0x1410c4903: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t289;
    *(uint8_t*)0x7fff001fed36 = t290;
    *(uint8_t*)0x7fff001fed35 = t291;
    *(uint8_t*)0x7fff001fed34 = t292;
    *(uint8_t*)0x7fff001fed33 = t293;
    *(uint8_t*)0x7fff001fed32 = t294;
    *(uint8_t*)0x7fff001fed31 = t295;
    *(uint64_t*)0x7fff001fed30 = v3013;

    // 0x1410c4912: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3026;

    // 0x1410c4921: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t296;
    *(uint8_t*)0x7fff001fecfe = t297;
    *(uint8_t*)0x7fff001fecfd = t298;
    *(uint8_t*)0x7fff001fecfc = t299;
    *(uint8_t*)0x7fff001fecfb = t300;
    *(uint8_t*)0x7fff001fecfa = t301;
    *(uint8_t*)0x7fff001fecf9 = t302;
    *(uint64_t*)0x7fff001fecf8 = v3039;

    // 0x1410c4930: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3052;

    // 0x1410c493c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t303;
    *(uint8_t*)0x7fff001fee0e = t304;
    *(uint8_t*)0x7fff001fee0d = t305;
    *(uint8_t*)0x7fff001fee0c = t306;
    *(uint8_t*)0x7fff001fee0b = t307;
    *(uint8_t*)0x7fff001fee0a = t308;
    *(uint8_t*)0x7fff001fee09 = t309;
    *(uint64_t*)0x7fff001fee08 = v3065;

    // 0x1410c4948: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t310;
    *(uint8_t*)0x7fff001fecf6 = t311;
    *(uint8_t*)0x7fff001fecf5 = t312;
    *(uint8_t*)0x7fff001fecf4 = t313;
    *(uint8_t*)0x7fff001fecf3 = t314;
    *(uint8_t*)0x7fff001fecf2 = t315;
    *(uint8_t*)0x7fff001fecf1 = t316;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x1410c4957: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint64_t*)0x7fff001fee10 = v3091;

    // 0x1410c4963: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t324;
    *(uint8_t*)0x7fff001fed7e = t325;
    *(uint8_t*)0x7fff001fed7d = t326;
    *(uint8_t*)0x7fff001fed7c = t327;
    *(uint8_t*)0x7fff001fed7b = t328;
    *(uint8_t*)0x7fff001fed7a = t329;
    *(uint8_t*)0x7fff001fed79 = t330;
    *(uint64_t*)0x7fff001fed78 = v3104;

    // 0x1410c4972: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t331;
    *(uint8_t*)0x7fff001fed6e = t332;
    *(uint8_t*)0x7fff001fed6d = t333;
    *(uint8_t*)0x7fff001fed6c = t334;
    *(uint8_t*)0x7fff001fed6b = t335;
    *(uint8_t*)0x7fff001fed6a = t336;
    *(uint8_t*)0x7fff001fed69 = t337;
    *(uint64_t*)0x7fff001fed68 = v3117;

    // 0x1410c4981: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3130;

    // 0x1410c4990: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3143;

    // 0x1410c499f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t338;
    *(uint8_t*)0x7fff001fed06 = t339;
    *(uint8_t*)0x7fff001fed05 = t340;
    *(uint8_t*)0x7fff001fed04 = t341;
    *(uint8_t*)0x7fff001fed03 = t342;
    *(uint8_t*)0x7fff001fed02 = t343;
    *(uint8_t*)0x7fff001fed01 = t344;
    *(uint64_t*)0x7fff001fed00 = v3156;

    // 0x1410c49b0: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x7fff001fecc7 = t310;
    *(uint8_t*)0x7fff001fecc6 = t311;
    *(uint8_t*)0x7fff001fecc5 = t312;
    *(uint8_t*)0x7fff001fecc4 = t313;
    *(uint8_t*)0x7fff001fecc3 = t314;
    *(uint8_t*)0x7fff001fecc2 = t315;
    *(uint8_t*)0x7fff001fecc1 = t316;
    *(uint64_t*)0x7fff001fecc0 = v3078;

    // 0x1410c49e8: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fecc7 = t282;
    *(uint8_t*)0x7fff001fecc6 = t283;
    *(uint8_t*)0x7fff001fecc5 = t284;
    *(uint8_t*)0x7fff001fecc4 = t285;
    *(uint8_t*)0x7fff001fecc3 = t286;
    *(uint8_t*)0x7fff001fecc2 = t287;
    *(uint8_t*)0x7fff001fecc1 = t288;
    *(uint64_t*)0x7fff001fecc0 = v3000;

    // 0x1410c4a20: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001fecc7 = t303;
    *(uint8_t*)0x7fff001fecc6 = t304;
    *(uint8_t*)0x7fff001fecc5 = t305;
    *(uint8_t*)0x7fff001fecc4 = t306;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v3065;

    // 0x1410c4a58: mov qword ptr [r9 + r8], rdi
    *(uint64_t*)0x7fff001fecc0 = v2987;

    // 0x1410c4a90: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001fecc7 = t289;
    *(uint8_t*)0x7fff001fecc6 = t290;
    *(uint8_t*)0x7fff001fecc5 = t291;
    *(uint8_t*)0x7fff001fecc4 = t292;
    *(uint8_t*)0x7fff001fecc3 = t293;
    *(uint8_t*)0x7fff001fecc2 = t294;
    *(uint8_t*)0x7fff001fecc1 = t295;
    *(uint64_t*)0x7fff001fecc0 = v3013;

    // 0x1410c4ac8: mov qword ptr [r9 + r8], rdx
    *(uint8_t*)0x7fff001fecc7 = t331;
    *(uint8_t*)0x7fff001fecc6 = t332;
    *(uint8_t*)0x7fff001fecc5 = t333;
    *(uint8_t*)0x7fff001fecc4 = t334;
    *(uint8_t*)0x7fff001fecc3 = t335;
    *(uint8_t*)0x7fff001fecc2 = t336;
    *(uint8_t*)0x7fff001fecc1 = t337;
    *(uint64_t*)0x7fff001fecc0 = v3117;

    // 0x1410c4b04: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fecc7 = t345;
    *(uint8_t*)0x7fff001fecc6 = t346;
    *(uint8_t*)0x7fff001fecc5 = t347;
    *(uint8_t*)0x7fff001fecc4 = t348;
    *(uint8_t*)0x7fff001fecc3 = t349;
    *(uint8_t*)0x7fff001fecc2 = t350;
    *(uint8_t*)0x7fff001fecc1 = t351;
    *(uint64_t*)0x7fff001fecc0 = v3543;

    // 0x1410c4b43: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecc7 = t352;
    *(uint8_t*)0x7fff001fecc6 = t353;
    *(uint8_t*)0x7fff001fecc5 = t354;
    *(uint8_t*)0x7fff001fecc4 = t355;
    *(uint8_t*)0x7fff001fecc3 = t356;
    *(uint8_t*)0x7fff001fecc2 = t357;
    *(uint8_t*)0x7fff001fecc1 = t358;
    *(uint64_t*)0x7fff001fecc0 = v3607;

    // 0x1410c4b64: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x94;
    *(uint8_t*)0x7fff001fed16 = 0x90;
    *(uint8_t*)0x7fff001fed15 = 0xcd;
    *(uint8_t*)0x7fff001fed14 = 0x94;
    *(uint8_t*)0x7fff001fed13 = 0x57;
    *(uint8_t*)0x7fff001fed12 = 0xfe;
    *(uint8_t*)0x7fff001fed11 = 0xde;
    *(uint64_t*)0x7fff001fed10 = v3631;

    // 0x1410c4b9d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x6b;
    *(uint8_t*)0x7fff001fed26 = 0x6f;
    *(uint8_t*)0x7fff001fed25 = 0xb2;
    *(uint8_t*)0x7fff001fed24 = 0x6a;
    *(uint8_t*)0x7fff001fed23 = 0xa8;
    *(uint8_t*)0x7fff001fed22 = 0x21;
    *(uint8_t*)0x7fff001fed21 = 0x11;
    *(uint64_t*)0x7fff001fed20 = v3662;

    // 0x1410c4ba4: mov qword ptr [rdi + rax], r8
    *(uint64_t*)0x7fff001fecc0 = v3681;

    // 0x1410c4bed: mov qword ptr [r8 + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v3662;

    // 0x1410c4c32: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x93;
    *(uint8_t*)0x7fff001fedc6 = 0x8e;
    *(uint8_t*)0x7fff001fedc5 = 0xad;
    *(uint8_t*)0x7fff001fedc4 = 0x8f;
    *(uint8_t*)0x7fff001fedc3 = 0x2d;
    *(uint8_t*)0x7fff001fedc2 = 0xf;
    *(uint8_t*)0x7fff001fedc1 = 0x11;
    *(uint64_t*)0x7fff001fedc0 = v3846;

    // 0x1410c4c39: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1410c4c4e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x8c;
    *(uint8_t*)0x7fff001fed2e = 0x6e;
    *(uint8_t*)0x7fff001fed2d = 0xb2;
    *(uint8_t*)0x7fff001fed2c = 0x8a;
    *(uint8_t*)0x7fff001fed2b = 0xe8;
    *(uint8_t*)0x7fff001fed2a = 0x22;
    *(uint8_t*)0x7fff001fed29 = 0x51;
    *(uint64_t*)0x7fff001fed28 = v3890;

    // 0x1410c4c55: movdqu xmmword ptr [r15 + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x6b6fb26aa8211144;

    // 0x1410c4cb9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x391f479af466febc;

    // 0x1410c4ccd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x6b;
    *(uint8_t*)0x7fff001fed8e = 0x6f;
    *(uint8_t*)0x7fff001fed8d = 0xb2;
    *(uint8_t*)0x7fff001fed8c = 0x6a;
    *(uint8_t*)0x7fff001fed8b = 0xa8;
    *(uint8_t*)0x7fff001fed8a = 0x21;
    *(uint8_t*)0x7fff001fed89 = 0x11;
    *(uint64_t*)0x7fff001fed88 = v4039;

    // 0x1410c4d11: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2863;

    // 0x1410c4d1b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4150;

    // 0x1410c4d23: mov edi, r10d
    *(bytes<0>*)<sym> = t359;

    // 0x1410c4d26: and edi, 0xc024c3bc
    *(bytes<0>*)<sym> = t360;

    // 0x1410c4d63: and r9d, 0x5ccd2497
    *(bytes<0>*)<sym> = t361;

    // 0x1410c4d6a: cmp r8, rdi
    *(bytes<0>*)<sym> = t362;

    // 0x1410c4d6d: adc r15d, 0
    *(bytes<0>*)<sym> = t363;

    // 0x1410c4d74: cmp r8, rax
    *(bytes<0>*)<sym> = t364;

    // 0x1410c4d77: sbb r15d, r9d
    *(bytes<0>*)<sym> = t365;

    // 0x1410c4d88: add r15d, 0x2e66924b
    *(bytes<0>*)<sym> = t366;

    // 0x1410c4d96: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v4315;

    // 0x1410c4db7: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1410c4dff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5639ac9c25ed9de;

    // 0x1410c4e16: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xf1;
    *(uint8_t*)0x7fff001fedee = 0x9d;
    *(uint8_t*)0x7fff001feded = 0x8f;
    *(uint8_t*)0x7fff001fedec = 0x2e;
    *(uint8_t*)0x7fff001fedeb = 0x29;
    *(uint8_t*)0x7fff001fedea = 0x8;
    *(uint8_t*)0x7fff001fede9 = 0xd6;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x1410c4e3d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4441;

    // 0x1410c4e47: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4524;

    // 0x1410c4ead: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4637;

    // 0x1410c4f52: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdca4a6b3e36a0eaf;

    // 0x1410c4f59: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1410c4f98: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3a641ce62393e7d6;

    // 0x1410c4fa2: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1410c4fe6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb89e186ee5b73983;

    // 0x1410c4ff0: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1410c5054: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5136;

    // 0x1410c5063: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4595;

    // 0x1410c506d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x1410c5094: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x91a4e8f89b265a76;

    // 0x1410c509a: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1410c50d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf181c89e0e0f4e7c;

    // 0x1410c50dd: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1410c50ee: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x6b;
    *(uint8_t*)0x7fff001fed46 = 0x6f;
    *(uint8_t*)0x7fff001fed45 = 0xb2;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0xa8;
    *(uint8_t*)0x7fff001fed42 = 0x21;
    *(uint8_t*)0x7fff001fed41 = 0x11;
    *(uint64_t*)0x7fff001fed40 = v5032;

    // 0x1410c512a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6dad1f10cc496ac6;

    // 0x1410c5134: mov dword ptr [rbp - 0x74], r8d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1410c5167: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x80;
    *(uint8_t*)0x7fff001fed3e = 0x9c;
    *(uint8_t*)0x7fff001fed3d = 0xae;
    *(uint8_t*)0x7fff001fed3c = 0x60;
    *(uint8_t*)0x7fff001fed3b = 0x64;
    *(uint8_t*)0x7fff001fed3a = 0xb;
    *(uint8_t*)0x7fff001fed39 = 0xef;
    *(uint64_t*)0x7fff001fed38 = v5474;

    // 0x1410c518d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5522;

    // 0x1410c51f7: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4420;

    // 0x1410c5214: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5588;

    // 0x1410c521b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5703;

    // 0x1410c5226: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5716;

    // 0x1410c5237: cmp r8, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1410c523a: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t375;
    *(uint8_t*)0x7fff001fee2f = t375;

    // 0x1410c5277: cmp r8, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x1410c527e: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t377;
    *(uint8_t*)0x7fff001fee2d = t377;

    // 0x1410c52bb: cmp r8, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x1410c52c1: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t379;
    *(uint8_t*)0x7fff001fee2e = t379;

    // 0x1410c52fb: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001fecc7 = t380;
    *(uint8_t*)0x7fff001fecc6 = t381;
    *(uint8_t*)0x7fff001fecc5 = t382;
    *(uint8_t*)0x7fff001fecc4 = t383;
    *(uint8_t*)0x7fff001fecc3 = t384;
    *(uint8_t*)0x7fff001fecc2 = t385;
    *(uint8_t*)0x7fff001fecc1 = t386;
    *(uint64_t*)0x7fff001fecc0 = v5944;

    // 0x1410c5403: mov eax, r13d
    *(bytes<0>*)<sym> = t387;

    // 0x1410c540b: movzx eax, al
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x1410c540e: and eax, r15d
    *(bytes<0>*)<sym> = t390;

    // 0x1410c5411: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v6286;

    // 0x1410c5447: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6343;

    // 0x1410c5493: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6418;

    // 0x1410c54a1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xdf;
    *(uint8_t*)0x7fff001fed56 = 0x49;
    *(uint8_t*)0x7fff001fed55 = 0xf8;
    *(uint8_t*)0x7fff001fed54 = 0xa3;
    *(uint8_t*)0x7fff001fed53 = 0xd7;
    *(uint8_t*)0x7fff001fed52 = 0x78;
    *(uint8_t*)0x7fff001fed51 = 0x55;
    *(uint64_t*)0x7fff001fed50 = v6444;

    // 0x1410c54e2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t398;
    *(uint8_t*)0x7fff001fedf6 = t399;
    *(uint8_t*)0x7fff001fedf5 = t400;
    *(uint8_t*)0x7fff001fedf4 = t401;
    *(uint8_t*)0x7fff001fedf3 = t402;
    *(uint8_t*)0x7fff001fedf2 = t403;
    *(uint8_t*)0x7fff001fedf1 = t404;
    *(uint64_t*)0x7fff001fedf0 = v6541;

    // 0x1410c5542: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6649;

    // 0x1410c5582: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v6741;

    // 0x1410c55b9: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t412;
    *(uint8_t*)0x7fff001fee46 = t413;
    *(uint8_t*)0x7fff001fee45 = t414;
    *(uint8_t*)0x7fff001fee44 = t415;
    *(uint8_t*)0x7fff001fee43 = t416;
    *(uint8_t*)0x7fff001fee42 = t417;
    *(uint8_t*)0x7fff001fee41 = t418;
    *(uint64_t*)0x7fff001fee40 = v6825;

    // 0x1410c55bc: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t419;
    *(uint8_t*)0x7fff001fee4e = t420;
    *(uint8_t*)0x7fff001fee4d = t421;
    *(uint8_t*)0x7fff001fee4c = t422;
    *(uint8_t*)0x7fff001fee4b = t423;
    *(uint8_t*)0x7fff001fee4a = t424;
    *(uint8_t*)0x7fff001fee49 = t425;
    *(uint64_t*)0x7fff001fee48 = v6815;

    // 0x1410c5621: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v6969;

    // 0x1410c5633: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v6991;

    // 0x1410c5640: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v7026;

    // 0x1410c565e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6809;

    // 0x1410c5669: mov qword ptr [rax + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
    *(uint64_t*)0x7fff001fee90 = v7082;

    // 0x1410c56ba: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v7193;

    // 0x1410c56f1: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfffffffea8211144;

    // 0x1410c56ff: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410c5763: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v7416;

    // 0x1410c5787: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t468;
    *(uint8_t*)0x7fff001fef36 = t469;
    *(uint8_t*)0x7fff001fef35 = t470;
    *(uint8_t*)0x7fff001fef34 = t471;
    *(uint8_t*)0x7fff001fef33 = t472;
    *(uint8_t*)0x7fff001fef32 = t473;
    *(uint8_t*)0x7fff001fef31 = t474;
    *(uint64_t*)0x7fff001fef30 = v7457;

    // 0x1410c57e0: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t475;
    *(uint8_t*)0x7fff001fef46 = t476;
    *(uint8_t*)0x7fff001fef45 = t477;
    *(uint8_t*)0x7fff001fef44 = t478;
    *(uint8_t*)0x7fff001fef43 = t479;
    *(uint8_t*)0x7fff001fef42 = t480;
    *(uint8_t*)0x7fff001fef41 = t481;
    *(uint64_t*)0x7fff001fef40 = v7570;

    // 0x1410c5822: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t482;
    *(uint8_t*)0x7fff001fef96 = t483;
    *(uint8_t*)0x7fff001fef95 = t484;
    *(uint8_t*)0x7fff001fef94 = t485;
    *(uint8_t*)0x7fff001fef93 = t486;
    *(uint8_t*)0x7fff001fef92 = t487;
    *(uint8_t*)0x7fff001fef91 = t488;
    *(uint64_t*)0x7fff001fef90 = v7634;

    // 0x1410c587d: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t489;
    *(uint8_t*)0x7fff001fef9e = t490;
    *(uint8_t*)0x7fff001fef9d = t491;
    *(uint8_t*)0x7fff001fef9c = t492;
    *(uint8_t*)0x7fff001fef9b = t493;
    *(uint8_t*)0x7fff001fef9a = t494;
    *(uint8_t*)0x7fff001fef99 = t495;
    *(uint64_t*)0x7fff001fef98 = v7703;

    // 0x1410c588d: mov r8d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1410c58a5: movzx edx, r8b
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x1410c58b0: and edx, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1410c58f2: or eax, edx
    *(bytes<0>*)<sym> = t500;

    // 0x1410c5910: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t501;
    *(uint8_t*)0x7fff001fefa6 = t502;
    *(uint8_t*)0x7fff001fefa5 = t503;
    *(uint8_t*)0x7fff001fefa4 = t504;
    *(uint8_t*)0x7fff001fefa3 = t505;
    *(uint8_t*)0x7fff001fefa2 = t506;
    *(uint8_t*)0x7fff001fefa1 = t507;
    *(uint64_t*)0x7fff001fefa0 = v7928;

    // 0x1410c5917: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t508;
    *(uint8_t*)0x7fff001fefae = t509;
    *(uint8_t*)0x7fff001fefad = t510;
    *(uint8_t*)0x7fff001fefac = t511;
    *(uint8_t*)0x7fff001fefab = t512;
    *(uint8_t*)0x7fff001fefaa = t513;
    *(uint8_t*)0x7fff001fefa9 = t514;
    *(uint64_t*)0x7fff001fefa8 = v7936;

    // 0x1410c59b7: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
    *(uint64_t*)0x7fff001fefb0 = v8137;

    // 0x1410c59f7: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0x3b;
    *(uint8_t*)0x7fff001fefdd = 0xd0;
    *(uint8_t*)0x7fff001fefdc = 0xaa;
    *(uint8_t*)0x7fff001fefdb = 0x6a;
    *(uint8_t*)0x7fff001fefda = 0xd6;
    *(uint8_t*)0x7fff001fefd9 = 0x4d;
    *(uint64_t*)0x7fff001fefd8 = v8200;

    // 0x1403f76b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1403f76b7;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t522;

    // 0x1403f76bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1403f76c3;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t523;
    *(uint8_t*)0x7fff001feff6 = t524;
    *(uint8_t*)0x7fff001feff5 = t525;
    *(uint8_t*)0x7fff001feff4 = t526;
    *(uint8_t*)0x7fff001feff3 = t527;
    *(uint8_t*)0x7fff001feff2 = t528;
    *(uint8_t*)0x7fff001feff1 = t529;
    *(uint64_t*)0x7fff001feff0 = v8425;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t530;
    *(uint8_t*)0x7fff001fefee = t531;
    *(uint8_t*)0x7fff001fefed = t532;
    *(uint8_t*)0x7fff001fefec = t533;
    *(uint8_t*)0x7fff001fefeb = t534;
    *(uint8_t*)0x7fff001fefea = t535;
    *(uint8_t*)0x7fff001fefe9 = t536;
    *(uint64_t*)0x7fff001fefe8 = v8455;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf05263e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t537;
    *(uint8_t*)0xe076a2a09d959d27 = t537;

    // 0xd36bd25bbf052640: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t538;
    *(uint8_t*)0xe076a2a09d959d27 = t538;

    // 0xd36bd25bbf052642: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t539;
    *(uint8_t*)0xe076a2a09d959d27 = t539;

    // 0xd36bd25bbf052644: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t540;
    *(uint8_t*)0xe076a2a09d959d27 = t540;

    // 0xd36bd25bbf052646: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t541;
    *(uint8_t*)0xe076a2a09d959d27 = t541;

    // 0xd36bd25bbf052648: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t542;
    *(uint8_t*)0xe076a2a09d959d27 = t542;

    // 0xd36bd25bbf05264a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t543;
    *(uint8_t*)0xe076a2a09d959d27 = t543;

    // 0xd36bd25bbf05264c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t544;
    *(uint8_t*)0xe076a2a09d959d27 = t544;

    // 0xd36bd25bbf05264e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t545;
    *(uint8_t*)0xe076a2a09d959d27 = t545;

    // 0xd36bd25bbf052650: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t546;
    *(uint8_t*)0xe076a2a09d959d27 = t546;

    // 0xd36bd25bbf052652: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t547;
    *(uint8_t*)0xe076a2a09d959d27 = t547;

    // 0xd36bd25bbf052654: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t548;
    *(uint8_t*)0xe076a2a09d959d27 = t548;

    // 0xd36bd25bbf052656: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t549;
    *(uint8_t*)0xe076a2a09d959d27 = t549;

    // 0xd36bd25bbf052658: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t550;
    *(uint8_t*)0xe076a2a09d959d27 = t550;

    // 0xd36bd25bbf05265a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t551;
    *(uint8_t*)0xe076a2a09d959d27 = t551;

    // 0xd36bd25bbf05265c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t552;
    *(uint8_t*)0xe076a2a09d959d27 = t552;

    // 0xd36bd25bbf05265e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t553;
    *(uint8_t*)0xe076a2a09d959d27 = t553;

    // 0xd36bd25bbf052660: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t554;
    *(uint8_t*)0xe076a2a09d959d27 = t554;

    // 0xd36bd25bbf052662: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t555;
    *(uint8_t*)0xe076a2a09d959d27 = t555;

    // 0xd36bd25bbf052664: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t556;
    *(uint8_t*)0xe076a2a09d959d27 = t556;

    // 0xd36bd25bbf052666: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t557;
    *(uint8_t*)0xe076a2a09d959d27 = t557;

    // 0xd36bd25bbf052668: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t558;
    *(uint8_t*)0xe076a2a09d959d27 = t558;

    // 0xd36bd25bbf05266a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t559;
    *(uint8_t*)0xe076a2a09d959d27 = t559;

    // 0xd36bd25bbf05266c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t560;
    *(uint8_t*)0xe076a2a09d959d27 = t560;

    // 0xd36bd25bbf05266e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t561;
    *(uint8_t*)0xe076a2a09d959d27 = t561;

    // 0xd36bd25bbf052670: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t562;
    *(uint8_t*)0xe076a2a09d959d27 = t562;

    // 0xd36bd25bbf052672: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t563;
    *(uint8_t*)0xe076a2a09d959d27 = t563;

    // 0xd36bd25bbf052674: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t564;
    *(uint8_t*)0xe076a2a09d959d27 = t564;

    // 0xd36bd25bbf052676: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t565;
    *(uint8_t*)0xe076a2a09d959d27 = t565;

    // 0xd36bd25bbf052678: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t566;
    *(uint8_t*)0xe076a2a09d959d27 = t566;

    // 0xd36bd25bbf05267a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t567;
    *(uint8_t*)0xe076a2a09d959d27 = t567;

    // 0xd36bd25bbf05267c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t568;
    *(uint8_t*)0xe076a2a09d959d27 = t568;

    // 0xd36bd25bbf05267e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t569;
    *(uint8_t*)0xe076a2a09d959d27 = t569;

    // 0xd36bd25bbf052680: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t570;
    *(uint8_t*)0xe076a2a09d959d27 = t570;

    // 0xd36bd25bbf052682: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t571;
    *(uint8_t*)0xe076a2a09d959d27 = t571;

    // 0xd36bd25bbf052684: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t572;
    *(uint8_t*)0xe076a2a09d959d27 = t572;

    // 0xd36bd25bbf052686: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t573;
    *(uint8_t*)0xe076a2a09d959d27 = t573;

    // 0xd36bd25bbf052688: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t574;
    *(uint8_t*)0xe076a2a09d959d27 = t574;

    // 0xd36bd25bbf05268a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t575;
    *(uint8_t*)0xe076a2a09d959d27 = t575;

    // 0xd36bd25bbf05268c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t576;
    *(uint8_t*)0xe076a2a09d959d27 = t576;

    // 0xd36bd25bbf05268e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t577;
    *(uint8_t*)0xe076a2a09d959d27 = t577;

    // 0xd36bd25bbf052690: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t578;
    *(uint8_t*)0xe076a2a09d959d27 = t578;

    // 0xd36bd25bbf052692: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t579;
    *(uint8_t*)0xe076a2a09d959d27 = t579;
```
