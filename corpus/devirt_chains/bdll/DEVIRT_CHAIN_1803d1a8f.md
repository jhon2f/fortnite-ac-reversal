# Devirtualized pseudocode — chain bdll_1803d1a8f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1a8f` |
| seed | `0x8963a9cddcaeaaff` |
| insns_emulated | `3762` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4d712a53f882d7e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1006 |
| raw mem_writes | 6586 |
| stmts after lifting | 2462 |
| constant-only writes before fold | 1453 |
| constant-only writes after fold  | 1453 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 828 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x633c59ed4d84aa4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x4d712a53f882d7e2
```

## CSE common sub-expressions

```
    t1 = (v2848 & v2846)
    t2 = (0x1c + v2831)
    t3 = (v2857 & v2846)
    t4 = (v2831 >> 0x23)
    t5 = zext<?>(v2892)
    t6 = (v2893 << 0x23)
    t7 = (v2903 | v2859)
    t8 = (v3158 - v2917)
    t9 = (v3735 ^ v3733)
   t10 = (v3737 * v3733)
   t11 = (v3748 >> 0x3c)
   t12 = (v3757 >> 0x20)
   t13 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t14 = (v3775 ^ v3773)
   t15 = (v3777 * v3773)
   t16 = (v3788 >> 0x3c)
   t17 = (v3797 >> 0x20)
   t18 = (v3799 >> (zext<64>(extract<7:0>(v3790)) & 0x3f))
   t19 = (v3766 ^ v3744)
   t20 = (v3813 * v3733)
   t21 = (v3806 ^ v3784)
   t22 = (v3824 * v3773)
   t23 = (v3820 ^ v3831)
   t24 = (v3842 ^ v3835)
   t25 = (v3866 ^ v3851)
   t26 = (v3868 * v3851)
   t27 = (v3879 >> 0x3c)
   t28 = (v3888 >> 0x20)
   t29 = (v3890 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t30 = (v3897 ^ v3875)
   t31 = (v3904 * v3851)
   t32 = (v3911 ^ v3831)
   t33 = (v3935 ^ v3915)
   t34 = (v3937 | v3844)
   t35 = concat(0x54624d92dada4d, ((v3958 == 1) ? 0x1 : 0x0))
   t36 = (v3964 ^ v3962)
   t37 = (v3966 * v3962)
   t38 = (v3977 >> 0x3c)
   t39 = (v3986 >> 0x20)
   t40 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t41 = (v3995 ^ v3973)
   t42 = (v4002 * v3962)
   t43 = (v4009 ^ v3922)
   t44 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t45 = (v5049 + 0x20)
   t46 = (v5051 & v5059)
   t47 = zext<?>(v5078)
   t48 = (v5079 << 0x23)
   t49 = (v5087 | v5061)
   t50 = (v5112 - v5094)
   t51 = (v5953 ^ v5949)
   t52 = (v5955 * v5949)
   t53 = (v5966 >> 0x3c)
   t54 = (v5975 >> 0x20)
   t55 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
   t56 = (v5984 ^ v5962)
   t57 = (v6000 ^ v5998)
   t58 = (v6002 * v5998)
   t59 = (v6013 >> 0x3c)
   t60 = (v6022 >> 0x20)
   t61 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
   t62 = (v5991 * v5949)
   t63 = (v6031 ^ v6009)
   t64 = (v6042 * v5998)
   t65 = (v6057 ^ v6055)
   t66 = (v6061 * v6055)
   t67 = (v6072 >> 0x3c)
   t68 = (v6081 >> 0x20)
   t69 = (v6083 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
   t70 = (v6090 ^ v6068)
   t71 = (v6097 * v6055)
   t72 = (v6104 ^ v6038)
   t73 = (v6115 ^ v6108)
   t74 = (v6126 ^ v6124)
   t75 = (v6128 * v6124)
   t76 = (v6139 >> 0x3c)
   t77 = (v6148 >> 0x20)
   t78 = (v6150 >> (zext<64>(extract<7:0>(v6141)) & 0x3f))
   t79 = (v6157 ^ v6135)
   t80 = (v6164 * v6124)
   t81 = (v6171 ^ v6038)
   t82 = (v6182 ^ v6175)
   t83 = (v6053 ^ v6038)
   t84 = (v6209 + v6191)
   t85 = (v6184 | v6117)
   t86 = concat(0x0, ((v6231 == 1) ? 0x1 : 0x0))
   t87 = (v6237 ^ v6235)
   t88 = (v6239 * v6235)
   t89 = (v6250 >> 0x3c)
   t90 = (v6259 >> 0x20)
   t91 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
   t92 = (v6268 ^ v6246)
   t93 = (v6275 * v6235)
   t94 = (v6282 ^ v6038)
   t95 = concat(0x0, ((v6301 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6307)
   t97 = (v6211 * v6315)
   t98 = (v6403 - v6399)
   t99 = (v6413 + v6399)
  t100 = (v6386 - v6417)
  t101 = (v6433 + v6425)
  t102 = (v6482 - v6484)
  t103 = (v6562 - v6447)
  t104 = (v6555 - v6447)
  t105 = (v6625 + v6617)
  t106 = (v6646 ^ v6673)
  t107 = (v6665 ^ v6673)
  t108 = (v6673 ^ v6689)
  t109 = (v6691 * v6689)
  t110 = (v6702 >> 0x3c)
  t111 = (v6711 >> 0x20)
  t112 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
  t113 = (v6720 ^ v6698)
  t114 = (v6727 * v6689)
  t115 = (v6734 ^ v3831)
  t116 = (v6738 - v6447)
  t117 = (v6785 - v6753)
  t118 = (v6809 + v6801)
  t119 = (v6753 + v6580)
  t120 = (v6835 + v6827)
  t121 = (v6890 - v6675)
  t122 = (v6900 * v6902)
  t123 = (v6682 - v6675)
  t124 = (v6675 + v6904)
  t125 = (v6908 - v6904)
  t126 = (v6892 - v6904)
  t127 = (v6916 + v6942)
  t128 = (v6932 - v6942)
  t129 = (v6998 * v7000)
  t130 = zext<?>(v7006)
  t131 = (v7002 - v7007)
  t132 = (v7009 * v6902)
  t133 = (v7017 + v7007)
  t134 = (v7031 - v7023)
  t135 = (v7041 + v7023)
  t136 = (v7055 * v7053)
  t137 = (v7057 - v7045)
  t138 = (v7061 - v7045)
  t139 = (v7000 - v7045)
  t140 = (v7216 - v7214)
  t141 = (v7226 + v7218)
  t142 = (v7269 - v7242)
  t143 = (v7198 - v7242)
  t144 = (v7296 - v7306)
  t145 = (v7322 + v7314)
  t146 = (v7387 * v7021)
  t147 = (v7393 + v7389)
  t148 = (v7389 - v7403)
  t149 = (v7435 + v7427)
  t150 = (v7485 + v7477)
  t151 = (v7294 - v7690)
  t152 = (v7725 - v7723)
  t153 = (v7735 | v7737)
  t154 = (v7739 * v7727)
  t155 = (v7746 + v7723)
  t156 = (v7242 + v4201)
  t157 = (v8003 + v7995)
  t158 = (v8045 * v7737)
  t159 = (v8061 + v8053)
  t160 = (v8047 + v7815)
  t161 = (v8075 + v7403)
  t162 = (v8115 + v8107)
  t163 = (v8117 + v6851)
  t164 = (v8311 * v8309)
  t165 = (v8317 >> 0x20)
  t166 = (v8326 >> 0x3c)
  t167 = (v8319 >> (zext<64>(extract<7:0>(v8328)) & 0x3f))
  t168 = (v8335 ^ v8313)
  t169 = (v8344 * v8309)
  t170 = (v8351 ^ v8307)
  t171 = (v8362 * v8355)
  t172 = -(v8364)
  t173 = (v8380 * v8355)
  t174 = -(v8382)
  t175 = (v8398 * v8355)
  t176 = -(v8400)
  t177 = (v8416 * v8355)
  t178 = (v8422 ^ v8307)
  t179 = (v8424 ^ v8418)
  t180 = (v8438 * v8355)
  t181 = (v8444 - v8440)
  t182 = extract<63:56>(v2059)
  t183 = extract<55:48>(v2059)
  t184 = extract<47:40>(v2059)
  t185 = extract<39:32>(v2059)
  t186 = extract<31:24>(v2059)
  t187 = extract<23:16>(v2059)
  t188 = extract<15:8>(v2059)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2056)
  t197 = extract<55:48>(v2056)
  t198 = extract<47:40>(v2056)
  t199 = extract<39:32>(v2056)
  t200 = extract<31:24>(v2056)
  t201 = extract<23:16>(v2056)
  t202 = extract<15:8>(v2056)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2049)
  t211 = extract<55:48>(v2049)
  t212 = extract<47:40>(v2049)
  t213 = extract<39:32>(v2049)
  t214 = extract<31:24>(v2049)
  t215 = extract<23:16>(v2049)
  t216 = extract<15:8>(v2049)
  t217 = extract<63:56>(v2055)
  t218 = extract<55:48>(v2055)
  t219 = extract<47:40>(v2055)
  t220 = extract<39:32>(v2055)
  t221 = extract<31:24>(v2055)
  t222 = extract<23:16>(v2055)
  t223 = extract<15:8>(v2055)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2247)
  t239 = extract<55:48>(v2247)
  t240 = extract<47:40>(v2247)
  t241 = extract<39:32>(v2247)
  t242 = extract<31:24>(v2247)
  t243 = extract<23:16>(v2247)
  t244 = extract<15:8>(v2247)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2831)
  t267 = extract<55:48>(v2831)
  t268 = extract<47:40>(v2831)
  t269 = extract<39:32>(v2831)
  t270 = extract<31:24>(v2831)
  t271 = extract<23:16>(v2831)
  t272 = extract<15:8>(v2831)
  t273 = extract<63:56>(v2866)
  t274 = extract<55:48>(v2866)
  t275 = extract<47:40>(v2866)
  t276 = extract<39:32>(v2866)
  t277 = extract<31:24>(v2866)
  t278 = extract<23:16>(v2866)
  t279 = extract<15:8>(v2866)
  t280 = (v2859 - v2850)
  t281 = (extract<31:0>(v2866) + zext<?>(v2886))
  t282 = extract<63:56>(v2910)
  t283 = extract<55:48>(v2910)
  t284 = extract<47:40>(v2910)
  t285 = extract<39:32>(v2910)
  t286 = extract<31:24>(v2910)
  t287 = extract<23:16>(v2910)
  t288 = extract<15:8>(v2910)
  t289 = extract<63:56>(v3170)
  t290 = extract<55:48>(v3170)
  t291 = extract<47:40>(v3170)
  t292 = extract<39:32>(v3170)
  t293 = extract<31:24>(v3170)
  t294 = extract<23:16>(v3170)
  t295 = extract<15:8>(v3170)
  t296 = extract<63:56>(v3731)
  t297 = extract<55:48>(v3731)
  t298 = extract<47:40>(v3731)
  t299 = extract<39:32>(v3731)
  t300 = extract<31:24>(v3731)
  t301 = extract<23:16>(v3731)
  t302 = extract<15:8>(v3731)
  t303 = extract<63:56>(v3831)
  t304 = extract<55:48>(v3831)
  t305 = extract<47:40>(v3831)
  t306 = extract<39:32>(v3831)
  t307 = extract<31:24>(v3831)
  t308 = extract<23:16>(v3831)
  t309 = extract<15:8>(v3831)
  t310 = (v4020 - v4027)
  t311 = extract<63:56>(v4186)
  t312 = extract<55:48>(v4186)
  t313 = extract<47:40>(v4186)
  t314 = extract<39:32>(v4186)
  t315 = extract<31:24>(v4186)
  t316 = extract<23:16>(v4186)
  t317 = extract<15:8>(v4186)
  t318 = extract<63:56>(v4227)
  t319 = extract<55:48>(v4227)
  t320 = extract<47:40>(v4227)
  t321 = extract<39:32>(v4227)
  t322 = extract<31:24>(v4227)
  t323 = extract<23:16>(v4227)
  t324 = extract<15:8>(v4227)
  t325 = extract<63:56>(v4240)
  t326 = extract<55:48>(v4240)
  t327 = extract<47:40>(v4240)
  t328 = extract<39:32>(v4240)
  t329 = extract<31:24>(v4240)
  t330 = extract<23:16>(v4240)
  t331 = extract<15:8>(v4240)
  t332 = extract<63:56>(v4266)
  t333 = extract<55:48>(v4266)
  t334 = extract<47:40>(v4266)
  t335 = extract<39:32>(v4266)
  t336 = extract<31:24>(v4266)
  t337 = extract<23:16>(v4266)
  t338 = extract<15:8>(v4266)
  t339 = extract<63:56>(v4279)
  t340 = extract<55:48>(v4279)
  t341 = extract<47:40>(v4279)
  t342 = extract<39:32>(v4279)
  t343 = extract<31:24>(v4279)
  t344 = extract<23:16>(v4279)
  t345 = extract<15:8>(v4279)
  t346 = extract<63:56>(v4292)
  t347 = extract<55:48>(v4292)
  t348 = extract<47:40>(v4292)
  t349 = extract<39:32>(v4292)
  t350 = extract<31:24>(v4292)
  t351 = extract<23:16>(v4292)
  t352 = extract<15:8>(v4292)
  t353 = (v5061 - 0x20)
  t354 = (extract<31:0>(v5076) + zext<?>(v5070))
  t355 = extract<63:56>(v5094)
  t356 = extract<55:48>(v5094)
  t357 = extract<47:40>(v5094)
  t358 = extract<39:32>(v5094)
  t359 = extract<31:24>(v5094)
  t360 = extract<23:16>(v5094)
  t361 = extract<15:8>(v5094)
  t362 = extract<63:56>(v5122)
  t363 = extract<55:48>(v5122)
  t364 = extract<47:40>(v5122)
  t365 = extract<39:32>(v5122)
  t366 = extract<31:24>(v5122)
  t367 = extract<23:16>(v5122)
  t368 = extract<15:8>(v5122)
  t369 = extract<63:56>(v6191)
  t370 = extract<55:48>(v6191)
  t371 = extract<47:40>(v6191)
  t372 = extract<39:32>(v6191)
  t373 = extract<31:24>(v6191)
  t374 = extract<23:16>(v6191)
  t375 = extract<15:8>(v6191)
  t376 = (v6286 - v6293)
  t377 = (extract<31:0>(v6305) & extract<31:0>(v6233))
  t378 = extract<63:56>(v6308)
  t379 = extract<55:48>(v6308)
  t380 = extract<47:40>(v6308)
  t381 = extract<39:32>(v6308)
  t382 = extract<31:24>(v6307)
  t383 = extract<23:16>(v6307)
  t384 = extract<15:8>(v6307)
  t385 = extract<63:56>(v6851)
  t386 = extract<55:48>(v6851)
  t387 = extract<47:40>(v6851)
  t388 = extract<39:32>(v6851)
  t389 = extract<31:24>(v6851)
  t390 = extract<23:16>(v6851)
  t391 = extract<15:8>(v6851)
  t392 = extract<63:56>(v6859)
  t393 = extract<55:48>(v6859)
  t394 = extract<47:40>(v6859)
  t395 = extract<39:32>(v6859)
  t396 = extract<31:24>(v6859)
  t397 = extract<23:16>(v6859)
  t398 = extract<15:8>(v6859)
  t399 = extract<63:56>(v6966)
  t400 = extract<55:48>(v6966)
  t401 = extract<47:40>(v6966)
  t402 = extract<39:32>(v6966)
  t403 = extract<31:24>(v6966)
  t404 = extract<23:16>(v6966)
  t405 = extract<15:8>(v6966)
  t406 = extract<31:0>(v4292)
  t407 = extract<63:56>(v7137)
  t408 = extract<55:48>(v7137)
  t409 = extract<47:40>(v7137)
  t410 = extract<39:32>(v7137)
  t411 = extract<31:24>(v7137)
  t412 = extract<23:16>(v7137)
  t413 = extract<15:8>(v7137)
  t414 = extract<63:56>(v7403)
  t415 = extract<55:48>(v7403)
  t416 = extract<47:40>(v7403)
  t417 = extract<39:32>(v7403)
  t418 = extract<31:24>(v7403)
  t419 = extract<23:16>(v7403)
  t420 = extract<15:8>(v7403)
  t421 = extract<63:56>(v7521)
  t422 = extract<55:48>(v7521)
  t423 = extract<47:40>(v7521)
  t424 = extract<39:32>(v7521)
  t425 = extract<31:24>(v7521)
  t426 = extract<23:16>(v7521)
  t427 = extract<15:8>(v7521)
  t428 = extract<63:56>(v7704)
  t429 = extract<55:48>(v7704)
  t430 = extract<47:40>(v7704)
  t431 = extract<39:32>(v7704)
  t432 = extract<31:24>(v7704)
  t433 = extract<23:16>(v7704)
  t434 = extract<15:8>(v7704)
  t435 = extract<63:56>(v7750)
  t436 = extract<55:48>(v7750)
  t437 = extract<47:40>(v7750)
  t438 = extract<39:32>(v7750)
  t439 = extract<31:24>(v7750)
  t440 = extract<23:16>(v7750)
  t441 = extract<15:8>(v7750)
  t442 = extract<63:56>(v7769)
  t443 = extract<55:48>(v7769)
  t444 = extract<47:40>(v7769)
  t445 = extract<39:32>(v7769)
  t446 = extract<31:24>(v7769)
  t447 = extract<23:16>(v7769)
  t448 = extract<15:8>(v7769)
  t449 = extract<63:56>(v8013)
  t450 = extract<55:48>(v8013)
  t451 = extract<47:40>(v8013)
  t452 = extract<39:32>(v8013)
  t453 = extract<31:24>(v8013)
  t454 = extract<23:16>(v8013)
  t455 = extract<15:8>(v8013)
  t456 = extract<63:56>(v8183)
  t457 = extract<55:48>(v8183)
  t458 = extract<47:40>(v8183)
  t459 = extract<39:32>(v8183)
  t460 = extract<31:24>(v8183)
  t461 = extract<23:16>(v8183)
  t462 = extract<15:8>(v8183)
  t463 = extract<63:56>(v8187)
  t464 = extract<55:48>(v8187)
  t465 = extract<47:40>(v8187)
  t466 = extract<39:32>(v8187)
  t467 = extract<31:24>(v8187)
  t468 = extract<23:16>(v8187)
  t469 = extract<15:8>(v8187)
  t470 = extract<63:56>(v8203)
  t471 = extract<55:48>(v8203)
  t472 = extract<47:40>(v8203)
  t473 = extract<39:32>(v8203)
  t474 = extract<31:24>(v8203)
  t475 = extract<23:16>(v8203)
  t476 = extract<15:8>(v8203)
  t477 = extract<63:56>(v8161)
  t478 = extract<55:48>(v8161)
  t479 = extract<47:40>(v8161)
  t480 = extract<39:32>(v8161)
  t481 = extract<31:24>(v8161)
  t482 = extract<23:16>(v8161)
  t483 = extract<15:8>(v8161)
  t484 = extract<63:56>(v8195)
  t485 = extract<55:48>(v8195)
  t486 = extract<47:40>(v8195)
  t487 = extract<39:32>(v8195)
  t488 = extract<31:24>(v8195)
  t489 = extract<23:16>(v8195)
  t490 = extract<15:8>(v8195)
  t491 = extract<7:0>(v8440)
  t492 = (0x2 * extract<7:0>(v8440))
  t493 = (0x3 * extract<7:0>(v8440))
  t494 = (0x4 * extract<7:0>(v8440))
  t495 = (0x5 * extract<7:0>(v8440))
  t496 = (0x6 * extract<7:0>(v8440))
  t497 = (0x7 * extract<7:0>(v8440))
  t498 = (0x8 * extract<7:0>(v8440))
  t499 = (0x9 * extract<7:0>(v8440))
  t500 = (0xa * extract<7:0>(v8440))
  t501 = (0xb * extract<7:0>(v8440))
  t502 = (0xc * extract<7:0>(v8440))
  t503 = (0xd * extract<7:0>(v8440))
  t504 = (0xe * extract<7:0>(v8440))
  t505 = (0xf * extract<7:0>(v8440))
  t506 = (0x10 * extract<7:0>(v8440))
  t507 = (0x11 * extract<7:0>(v8440))
  t508 = (0x12 * extract<7:0>(v8440))
  t509 = (0x13 * extract<7:0>(v8440))
  t510 = (0x14 * extract<7:0>(v8440))
  t511 = (0x15 * extract<7:0>(v8440))
  t512 = (0x16 * extract<7:0>(v8440))
  t513 = (0x17 * extract<7:0>(v8440))
  t514 = (0x18 * extract<7:0>(v8440))
  t515 = (0x19 * extract<7:0>(v8440))
  t516 = (0x1a * extract<7:0>(v8440))
  t517 = (0x1b * extract<7:0>(v8440))
  t518 = (0x1c * extract<7:0>(v8440))
  t519 = (0x1d * extract<7:0>(v8440))
  t520 = (0x1e * extract<7:0>(v8440))
  t521 = (0x1f * extract<7:0>(v8440))
  t522 = (0x20 * extract<7:0>(v8440))
  t523 = (0x21 * extract<7:0>(v8440))
  t524 = (0x22 * extract<7:0>(v8440))
  t525 = (0x23 * extract<7:0>(v8440))
  t526 = (0x24 * extract<7:0>(v8440))
  t527 = (0x25 * extract<7:0>(v8440))
  t528 = (0x26 * extract<7:0>(v8440))
  t529 = (0x27 * extract<7:0>(v8440))
  t530 = (0x28 * extract<7:0>(v8440))
  t531 = (0x29 * extract<7:0>(v8440))
  t532 = (0x2a * extract<7:0>(v8440))
  t533 = (0x2b * extract<7:0>(v8440))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fc4544: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18150fabc: mov rbp, rsp
    rbp = v2809;

    // 0x18150fac6: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18150fad2: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18150fae4: mov rax, rdx
    rax = v2831;

    // 0x18150fae7: and rax, rsi
    rax = t1;

    // 0x18150faea: lea rcx, [rdx + 0x1c]
    rcx = t2;

    // 0x18150faee: and rcx, rsi
    rcx = t3;

    // 0x18150faf1: shr rdx, 0x23
    rdx = t4;

    // 0x18150fafc: adc edx, 0
    rdx = t5;

    // 0x18150faff: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x18150fb07: shl rdx, 0x23
    rdx = t6;

    // 0x18150fb0b: or rdx, rcx
    rdx = t7;

    // 0x18150fb0e: mov r14, rdx
    r14 = v2910;

    // 0x18150fb31: mov rdx, r10
    rdx = v2844;

    // 0x18150fb34: xor rdx, rax
    rdx = v2949;

    // 0x18150fb3b: mov rcx, rdx
    rcx = v2960;

    // 0x18150fb42: mov r11, rdx
    r11 = v2960;

    // 0x18150fb56: mov rdi, r10
    rdi = v2844;

    // 0x18150fb59: xor rdi, rsi
    rdi = v2989;

    // 0x18150fb60: mov rcx, rdi
    rcx = v3000;

    // 0x18150fb67: mov r8, rdi
    r8 = v3000;

    // 0x18150fb9d: mov rsi, r10
    rsi = v2844;

    // 0x18150fba0: xor rsi, rdx
    rsi = v3067;

    // 0x18150fba7: mov rcx, rsi
    rcx = v3089;

    // 0x18150fbae: mov rdi, rsi
    rdi = v3089;

    // 0x18150fbb5: shr rdi, cl
    rdi = v3104;

    // 0x18150fbdd: mov rdx, rsi
    rdx = v3125;

    // 0x18150fbe0: sub rdx, r14
    rdx = t8;

    // 0x18150fbe3: mov rsi, rbx
    rsi = v2947;

    // 0x18150fbe6: imul rdx, rbx
    rdx = v3160;

    // 0x18150fc0d: mov rbx, r9
    rbx = v2901;

    // 0x18150fc16: mov r8, rsi
    r8 = v3168;

    // 0x18150fc2d: mov rsi, r10
    rsi = v2844;

    // 0x18150fc30: xor rsi, rdx
    rsi = v3257;

    // 0x18150fc37: mov rcx, rsi
    rcx = v3268;

    // 0x18150fc3e: mov rdi, rsi
    rdi = v3268;

    // 0x18150fc71: mov r15, rdx
    r15 = v3340;

    // 0x18150fc88: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x18150fc9a: mov rdi, rax
    rdi = v3372;

    // 0x18150fc9d: mov r10, rax
    r10 = v3372;

    // 0x18150fca7: mov rcx, rdi
    rcx = v3387;

    // 0x18150fcae: mov rax, rdi
    rax = v3387;

    // 0x18150fcc2: mov r9, r10
    r9 = v3378;

    // 0x18150fcc5: mov r11, r10
    r11 = v3378;

    // 0x18150fccf: mov rcx, r9
    rcx = v3429;

    // 0x18150fcd6: mov r10, r9
    r10 = v3429;

    // 0x18150fd0f: mov rdi, r11
    rdi = v3420;

    // 0x18150fd19: mov rcx, rdi
    rcx = v3518;

    // 0x18150fd20: mov r8, rdi
    r8 = v3518;

    // 0x18150fd48: mov r9, rbx
    r9 = v3215;

    // 0x18150fd61: mov rdi, r11
    rdi = v3420;

    // 0x18150fd6b: mov rcx, rdi
    rcx = v3616;

    // 0x18150fd72: mov r8, rdi
    r8 = v3616;

    // 0x18150fda2: mov r13, rdx
    r13 = v3686;

    // 0x18150fdb9: mov rdx, r9
    rdx = v3585;

    // 0x18150fdc7: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18150fdd9: mov r8, rax
    r8 = v3731;

    // 0x18150fddc: xor r8, rdi
    r8 = t9;

    // 0x18150fddf: imul r8, rdi
    r8 = t10;

    // 0x18150fde3: mov rcx, r8
    rcx = v3744;

    // 0x18150fde6: shr rcx, 0x3c
    rcx = t11;

    // 0x18150fdea: mov rsi, r8
    rsi = v3744;

    // 0x18150fded: shr rsi, 0x20
    rsi = t12;

    // 0x18150fdf1: shr rsi, cl
    rsi = t13;

    // 0x18150fdfe: mov r10, rax
    r10 = v3731;

    // 0x18150fe01: xor r10, r9
    r10 = t14;

    // 0x18150fe04: imul r10, r9
    r10 = t15;

    // 0x18150fe08: mov rcx, r10
    rcx = v3784;

    // 0x18150fe0b: shr rcx, 0x3c
    rcx = t16;

    // 0x18150fe0f: mov rbx, r10
    rbx = v3784;

    // 0x18150fe12: shr rbx, 0x20
    rbx = t17;

    // 0x18150fe16: shr rbx, cl
    rbx = t18;

    // 0x18150fe19: xor rsi, r8
    rsi = t19;

    // 0x18150fe1c: imul rsi, rdi
    rsi = t20;

    // 0x18150fe20: xor rbx, r10
    rbx = t21;

    // 0x18150fe23: imul rbx, r9
    rbx = t22;

    // 0x18150fe27: xor rsi, rbx
    rsi = t23;

    // 0x18150fe34: xor rdi, rsi
    rdi = t24;

    // 0x18150fe41: mov r10, rax
    r10 = v3731;

    // 0x18150fe4b: mov r8, rax
    r8 = v3731;

    // 0x18150fe4e: xor r8, rsi
    r8 = t25;

    // 0x18150fe51: imul r8, rsi
    r8 = t26;

    // 0x18150fe55: mov rcx, r8
    rcx = v3875;

    // 0x18150fe58: shr rcx, 0x3c
    rcx = t27;

    // 0x18150fe5c: mov r9, r8
    r9 = v3875;

    // 0x18150fe5f: shr r9, 0x20
    r9 = t28;

    // 0x18150fe63: shr r9, cl
    r9 = t29;

    // 0x18150fe66: xor r9, r8
    r9 = t30;

    // 0x18150fe69: imul r9, rsi
    r9 = t31;

    // 0x18150fe6d: xor r9, rbx
    r9 = t32;

    // 0x18150fe70: mov rax, rbx
    rax = v3831;

    // 0x18150fe84: xor rcx, r9
    rcx = t33;

    // 0x18150fe8c: or rcx, rdi
    rcx = t34;

    // 0x18150fe8f: sete sil
    rsi = t35;

    // 0x18150fe9d: mov r8, r10
    r8 = v3853;

    // 0x18150fea0: xor r8, rdi
    r8 = t36;

    // 0x18150fea3: imul r8, rdi
    r8 = t37;

    // 0x18150fea7: mov rcx, r8
    rcx = v3973;

    // 0x18150feaa: shr rcx, 0x3c
    rcx = t38;

    // 0x18150feae: mov r9, r8
    r9 = v3973;

    // 0x18150feb1: shr r9, 0x20
    r9 = t39;

    // 0x18150feb5: shr r9, cl
    r9 = t40;

    // 0x18150feb8: xor r9, r8
    r9 = t41;

    // 0x18150febb: imul r9, rdi
    r9 = t42;

    // 0x18150fec2: xor r9, rax
    r9 = t43;

    // 0x18150fed7: sete al
    rax = t44;

    // 0x18150fee4: or r15, rax
    r15 = v4043;

    // 0x18150ff03: mov rdx, rax
    rdx = v4079;

    // 0x18150ff06: or rdx, rcx
    rdx = v4092;

    // 0x18150ff10: mov rcx, rdx
    rcx = v4107;

    // 0x18150ff13: or rcx, qword ptr [rbp - 0x60]
    rcx = v3217;

    // 0x18150ff17: or rcx, r13
    rcx = v4127;

    // 0x18150ff1a: or rcx, r15
    rcx = v4134;

    // 0x18150ff2e: imul rax, rcx
    rax = v4159;

    // 0x18150ff46: imul rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18150ff56: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18150ff61: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18150ff6d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18150ff79: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18150ff94: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18150ffa3: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18150ffaf: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18150ffd9: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18150fff4: mov rax, qword ptr [rbp - 0x10]
    rax = v2910;

    // 0x18150fff8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3170;

    // 0x181510011: mov rsi, rcx
    rsi = v4361;

    // 0x181510032: mov r11, rsi
    r11 = v4378;

    // 0x18151011c: mov rax, qword ptr [rbp - 8]
    rax = v4378;

    // 0x18151012b: mov r13, qword ptr [rbp - 0x68]
    r13 = v4369;

    // 0x181510197: mov rax, qword ptr [rbp - 0x10]
    rax = v2910;

    // 0x18151019b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3170;

    // 0x1815101a2: mov rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x1815101a9: add rax, 0x20
    rax = t45;

    // 0x1815101b7: and rax, rcx
    rax = t46;

    // 0x1815101be: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2866;

    // 0x1815101c2: adc ecx, 0
    rcx = t47;

    // 0x1815101c5: shl rcx, 0x23
    rcx = t48;

    // 0x1815101c9: or rcx, rax
    rcx = t49;

    // 0x1815101d7: sub rax, rcx
    rax = t50;

    // 0x1815101da: imul rax, qword ptr [rbp - 0x28]
    rax = v5114;

    // 0x1815101e8: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4318;

    // 0x1815101f6: mov r10, rcx
    r10 = v5137;

    // 0x1815101fb: mov r11, rdx
    r11 = v5143;

    // 0x18151021f: mov r14, r10
    r14 = v5152;

    // 0x181510233: mov r12, r11
    r12 = v5156;

    // 0x1815102f4: mov rax, qword ptr [rbp - 8]
    rax = v5152;

    // 0x181510303: mov rax, qword ptr [rbp - 0x10]
    rax = v5156;

    // 0x18151036d: mov rax, qword ptr [rbp - 0x70]
    rax = v5122;

    // 0x181510371: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5094;

    // 0x181510383: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3585;

    // 0x18151039b: mov rcx, rsi
    rcx = v5853;

    // 0x1815103ae: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3168;

    // 0x1815103b2: imul rdx, rdi
    rdx = v5867;

    // 0x1815103cb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3194;

    // 0x1815103e2: imul rax, rdi
    rax = v5916;

    // 0x181510401: mov r8, qword ptr [rbp - 0x80]
    r8 = v4292;

    // 0x181510405: mov rsi, r8
    rsi = v5951;

    // 0x181510408: xor rsi, rdx
    rsi = t51;

    // 0x18151040b: imul rsi, rdx
    rsi = t52;

    // 0x18151040f: mov rcx, rsi
    rcx = v5962;

    // 0x181510412: shr rcx, 0x3c
    rcx = t53;

    // 0x181510416: mov rax, rsi
    rax = v5962;

    // 0x181510419: shr rax, 0x20
    rax = t54;

    // 0x18151041d: shr rax, cl
    rax = t55;

    // 0x181510420: xor rax, rsi
    rax = t56;

    // 0x18151042d: mov rdi, r8
    rdi = v5951;

    // 0x181510430: xor rdi, rsi
    rdi = t57;

    // 0x181510433: imul rdi, rsi
    rdi = t58;

    // 0x181510437: mov rcx, rdi
    rcx = v6009;

    // 0x18151043a: shr rcx, 0x3c
    rcx = t59;

    // 0x18151043e: mov r9, rdi
    r9 = v6009;

    // 0x181510441: shr r9, 0x20
    r9 = t60;

    // 0x181510445: shr r9, cl
    r9 = t61;

    // 0x181510448: imul rax, rdx
    rax = t62;

    // 0x18151044c: xor r9, rdi
    r9 = t63;

    // 0x18151044f: imul r9, rsi
    r9 = t64;

    // 0x181510453: mov r10, r9
    r10 = v6049;

    // 0x181510460: mov rsi, r8
    rsi = v5951;

    // 0x181510463: mov r9, r8
    r9 = v5951;

    // 0x181510466: xor rsi, rdx
    rsi = t65;

    // 0x181510469: imul rsi, rdx
    rsi = t66;

    // 0x18151046d: mov rcx, rsi
    rcx = v6068;

    // 0x181510470: shr rcx, 0x3c
    rcx = t67;

    // 0x181510474: mov r8, rsi
    r8 = v6068;

    // 0x181510477: shr r8, 0x20
    r8 = t68;

    // 0x18151047b: shr r8, cl
    r8 = t69;

    // 0x18151047e: xor r8, rsi
    r8 = t70;

    // 0x181510481: imul r8, rdx
    r8 = t71;

    // 0x181510485: xor r8, rax
    r8 = t72;

    // 0x181510492: xor rdi, r8
    rdi = t73;

    // 0x18151049f: mov rsi, r9
    rsi = v6059;

    // 0x1815104a2: xor rsi, rdx
    rsi = t74;

    // 0x1815104a5: imul rsi, rdx
    rsi = t75;

    // 0x1815104a9: mov rcx, rsi
    rcx = v6135;

    // 0x1815104ac: shr rcx, 0x3c
    rcx = t76;

    // 0x1815104b0: mov r8, rsi
    r8 = v6135;

    // 0x1815104b3: shr r8, 0x20
    r8 = t77;

    // 0x1815104b7: shr r8, cl
    r8 = t78;

    // 0x1815104ba: xor r8, rsi
    r8 = t79;

    // 0x1815104bd: imul r8, rdx
    r8 = t80;

    // 0x1815104c1: xor r8, rax
    r8 = t81;

    // 0x1815104ce: xor rcx, r8
    rcx = t82;

    // 0x1815104d1: xor r10, rax
    r10 = t83;

    // 0x1815104e2: add rdx, r10
    rdx = t84;

    // 0x1815104e7: or rcx, rdi
    rcx = t85;

    // 0x1815104ea: sete sil
    rsi = t86;

    // 0x1815104f8: mov r8, r9
    r8 = v6059;

    // 0x1815104fb: xor r8, rdi
    r8 = t87;

    // 0x1815104fe: imul r8, rdi
    r8 = t88;

    // 0x181510502: mov rcx, r8
    rcx = v6246;

    // 0x181510505: shr rcx, 0x3c
    rcx = t89;

    // 0x181510509: mov r9, r8
    r9 = v6246;

    // 0x18151050c: shr r9, 0x20
    r9 = t90;

    // 0x181510510: shr r9, cl
    r9 = t91;

    // 0x181510513: xor r9, r8
    r9 = t92;

    // 0x181510516: imul r9, rdi
    r9 = t93;

    // 0x18151051a: xor r9, rax
    r9 = t94;

    // 0x18151052f: sete al
    rax = t95;

    // 0x181510532: and eax, esi
    rax = t96;

    // 0x181510534: mov r8, rax
    r8 = v6308;

    // 0x181510545: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2844;

    // 0x181510549: xor rdi, rax
    rdi = v6328;

    // 0x181510550: mov rcx, rdi
    rcx = v6339;

    // 0x181510557: mov rsi, rdi
    rsi = v6339;

    // 0x18151056f: mov rcx, rsi
    rcx = v6379;

    // 0x181510576: imul rdx, r8
    rdx = t97;

    // 0x181510584: sub rax, rdx
    rax = t98;

    // 0x181510587: imul rax, qword ptr [rbp - 0x60]
    rax = v6405;

    // 0x18151058c: add rax, rdx
    rax = t99;

    // 0x18151058f: sub rcx, rax
    rcx = t100;

    // 0x18151059c: add rdi, rcx
    rdi = t101;

    // 0x1815105a4: add rdi, rax
    rdi = v6417;

    // 0x1815105a7: mov rax, qword ptr [rbp - 0x38]
    rax = v4344;

    // 0x1815105b5: mov r11, qword ptr [rbp - 0x50]
    r11 = v4240;

    // 0x1815105b9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3420;

    // 0x1815105c0: sub r11, rdx
    r11 = t102;

    // 0x1815105c7: add r11, rdx
    r11 = v6484;

    // 0x1815105db: mov rcx, rdx
    rcx = v6515;

    // 0x1815105e2: mov rax, rdx
    rax = v6515;

    // 0x181510604: sub r9, rdi
    r9 = t103;

    // 0x181510607: mov r14, qword ptr [rbp - 0x88]
    r14 = v4079;

    // 0x18151061c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4201;

    // 0x18151062d: sub rax, rdi
    rax = t104;

    // 0x181510630: sub rax, r9
    rax = v6609;

    // 0x18151063d: add r8, rax
    r8 = t105;

    // 0x181510674: mov r10, qword ptr [rbp - 0x120]
    r10 = v3731;

    // 0x18151067b: xor rdx, r10
    rdx = t106;

    // 0x18151067e: xor rax, r10
    rax = t107;

    // 0x18151068b: xor r10, rbx
    r10 = t108;

    // 0x18151068e: imul r10, rbx
    r10 = t109;

    // 0x181510692: mov rcx, r10
    rcx = v6698;

    // 0x181510695: shr rcx, 0x3c
    rcx = t110;

    // 0x181510699: mov r15, r10
    r15 = v6698;

    // 0x18151069c: shr r15, 0x20
    r15 = t111;

    // 0x1815106a0: shr r15, cl
    r15 = t112;

    // 0x1815106a3: xor r15, r10
    r15 = t113;

    // 0x1815106a6: imul r15, rbx
    r15 = t114;

    // 0x1815106aa: xor r15, qword ptr [rbp - 0x110]
    r15 = t115;

    // 0x1815106b1: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3686;

    // 0x1815106c0: add rcx, rdi
    rcx = v6447;

    // 0x1815106c3: sub r15, rdi
    r15 = t116;

    // 0x1815106c6: sub r15, r9
    r15 = v6761;

    // 0x1815106c9: sub r15, r8
    r15 = v6769;

    // 0x1815106d6: sub rdi, rcx
    rdi = t117;

    // 0x1815106d9: mov r10, qword ptr [rbp - 0x100]
    r10 = v4092;

    // 0x1815106e4: sub r15, rdi
    r15 = v6777;

    // 0x1815106f1: add r8, r15
    r8 = t118;

    // 0x1815106f4: add rcx, rsi
    rcx = t119;

    // 0x1815106f7: add rcx, rdi
    rcx = v6819;

    // 0x181510704: add rsi, rcx
    rsi = t120;

    // 0x181510707: mov r9, qword ptr [rbp - 0x40]
    r9 = v4043;

    // 0x18151070f: add rsi, r8
    rsi = v6837;

    // 0x181510712: mov r15, rsi
    r15 = v6851;

    // 0x181510719: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4107;

    // 0x181510720: or rcx, rbx
    rcx = v6745;

    // 0x181510723: or rcx, qword ptr [rbp - 0x108]
    rcx = v4061;

    // 0x18151072a: mov rsi, rcx
    rsi = v6881;

    // 0x18151072d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4227;

    // 0x181510734: sub r8, rdx
    r8 = t121;

    // 0x181510737: mov rcx, r8
    rcx = v6892;

    // 0x18151073a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6308;

    // 0x18151073e: imul rcx, rbx
    rcx = t122;

    // 0x181510742: sub rax, rdx
    rax = t123;

    // 0x181510745: add rdx, rcx
    rdx = t124;

    // 0x181510748: sub rax, rcx
    rax = t125;

    // 0x18151074b: sub r8, rcx
    r8 = t126;

    // 0x18151074e: mov r12, qword ptr [rbp - 0x60]
    r12 = v3217;

    // 0x181510752: imul rax, r12
    rax = v6924;

    // 0x181510756: add rdx, rax
    rdx = t127;

    // 0x181510759: sub r8, rax
    r8 = t128;

    // 0x181510760: add r8, rdx
    r8 = v6946;

    // 0x181510763: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x18151077b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4240;

    // 0x18151077f: imul rax, rsi
    rax = t129;

    // 0x181510783: mov ecx, dword ptr [rbp - 0x80]
    rcx = t130;

    // 0x181510786: sub rax, rcx
    rax = t131;

    // 0x181510789: imul rax, rbx
    rax = t132;

    // 0x18151078d: mov rdx, rbx
    rdx = v6902;

    // 0x181510790: add rax, rcx
    rax = t133;

    // 0x181510793: mov r8, qword ptr [rbp - 0x78]
    r8 = v4279;

    // 0x181510797: sub r8, rax
    r8 = t134;

    // 0x18151079a: imul r8, r12
    r8 = v7033;

    // 0x18151079e: add r8, rax
    r8 = t135;

    // 0x1815107ab: mov rcx, rsi
    rcx = v7000;

    // 0x1815107ae: imul rcx, rax
    rcx = t136;

    // 0x1815107b6: or r9, r10
    r9 = v6795;

    // 0x1815107bd: sub rcx, r8
    rcx = t137;

    // 0x1815107c0: mov r10, qword ptr [rbp - 0x58]
    r10 = v3340;

    // 0x1815107c8: sub r11, r8
    r11 = t138;

    // 0x1815107cb: sub rsi, r8
    rsi = t139;

    // 0x1815107ce: lea rax, [r8 + rcx]
    rax = v7045;

    // 0x1815107d2: sub r11, rcx
    r11 = v7097;

    // 0x1815107d5: sub rsi, rcx
    rsi = v7105;

    // 0x1815107d8: mov r13, r14
    r13 = v6572;

    // 0x1815107df: add rax, r11
    rax = v7113;

    // 0x1815107e6: sub rsi, r11
    rsi = v7123;

    // 0x1815107f3: mov rax, qword ptr [rbp - 0x48]
    rax = v2844;

    // 0x1815107fb: mov rcx, qword ptr [rbp - 8]
    rcx = v5891;

    // 0x1815107ff: sub rdi, rcx
    rdi = v7168;

    // 0x181510806: add rdi, rcx
    rdi = v7172;

    // 0x181510809: mov rbx, rax
    rbx = v7166;

    // 0x18151080c: mov r14, rax
    r14 = v7166;

    // 0x18151080f: mov r11, qword ptr [rbp - 0x128]
    r11 = v4331;

    // 0x18151081e: mov r9, rax
    r9 = v7208;

    // 0x181510821: mov rax, qword ptr [rbp - 0x10]
    rax = v6191;

    // 0x181510825: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6379;

    // 0x181510829: sub rcx, rax
    rcx = t140;

    // 0x181510836: add r8, rcx
    r8 = t141;

    // 0x18151083d: mov rcx, r10
    rcx = v7091;

    // 0x181510840: add r8, rax
    r8 = v7214;

    // 0x181510843: add r9, r11
    r9 = v7198;

    // 0x181510854: sub r10, r8
    r10 = t142;

    // 0x18151085f: mov r9, r11
    r9 = v7198;

    // 0x181510862: sub r11, r8
    r11 = t143;

    // 0x181510865: mov rax, qword ptr [rbp - 0x90]
    rax = v4201;

    // 0x18151086c: add rax, r10
    rax = v7304;

    // 0x18151086f: sub r11, rax
    r11 = t144;

    // 0x18151087c: add rax, r11
    rax = t145;

    // 0x18151087f: mov r11, rax
    r11 = v7324;

    // 0x181510882: sub rbx, rdi
    rbx = v7194;

    // 0x181510885: mov rax, rbx
    rax = v7334;

    // 0x18151089e: sub r14, rdi
    r14 = v7361;

    // 0x1815108a1: sub r14, rax
    r14 = v7365;

    // 0x1815108a4: mov rax, rcx
    rax = v7240;

    // 0x1815108b5: imul r15, rdx
    r15 = t146;

    // 0x1815108c3: add rdx, r15
    rdx = t147;

    // 0x1815108c6: imul rdx, r12
    rdx = v7395;

    // 0x1815108ce: mov r12, rcx
    r12 = v7240;

    // 0x1815108d1: or rax, r13
    rax = v7131;

    // 0x1815108d4: sub r15, rdx
    r15 = t148;

    // 0x1815108e1: add rdx, r15
    rdx = t149;

    // 0x1815108ec: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3686;

    // 0x1815108fb: sub r15, rdx
    r15 = v7427;

    // 0x181510908: add rax, r15
    rax = t150;

    // 0x181510913: or r10, qword ptr [rbp - 0x40]
    r10 = v7065;

    // 0x18151091b: add rsi, qword ptr [rbp - 0x78]
    rsi = v7137;

    // 0x18151091f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x18151092d: or rcx, qword ptr [rbp - 0x60]
    rcx = v3217;

    // 0x18151093f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4253;

    // 0x181510958: mov rax, rcx
    rax = v7559;

    // 0x18151095f: add rax, rdx
    rax = v7555;

    // 0x18151097a: add rdx, r13
    rdx = v7581;

    // 0x181510998: mov rdx, rsi
    rdx = v7553;

    // 0x1815109a9: add r13, rcx
    r13 = v7615;

    // 0x1815109ac: add rdx, rcx
    rdx = v7609;

    // 0x1815109b7: add rax, r13
    rax = v7647;

    // 0x1815109ba: sub rdx, r13
    rdx = v7639;

    // 0x1815109c1: add rdx, rax
    rdx = v7651;

    // 0x1815109cb: mov rax, qword ptr [rbp - 0x138]
    rax = v4266;

    // 0x1815109d2: sub r9, rax
    r9 = t151;

    // 0x1815109da: add r9, rax
    r9 = v7690;

    // 0x1815109e4: mov rax, qword ptr [rbp - 0xc0]
    rax = v2831;

    // 0x1815109eb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4292;

    // 0x1815109ef: sub rdx, rax
    rdx = t152;

    // 0x1815109f2: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4141;

    // 0x1815109f9: mov r13, qword ptr [rbp - 0x30]
    r13 = v6308;

    // 0x1815109fd: or rcx, r13
    rcx = t153;

    // 0x181510a00: imul rcx, rdx
    rcx = t154;

    // 0x181510a04: add rcx, rax
    rcx = t155;

    // 0x181510a0e: mov rax, qword ptr [rbp - 0x148]
    rax = v4186;

    // 0x181510a1c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4305;

    // 0x181510a43: add r12, rdx
    r12 = v7782;

    // 0x181510a49: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4214;

    // 0x181510a64: add rdx, rax
    rdx = v7831;

    // 0x181510a67: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4079;

    // 0x181510a72: add r12, rdx
    r12 = v7800;

    // 0x181510a75: sub rax, rdx
    rax = v7790;

    // 0x181510a7c: add rax, r12
    rax = v7853;

    // 0x181510a86: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7250;

    // 0x181510a98: sub rdx, rdi
    rdx = v7896;

    // 0x181510a9b: mov rax, qword ptr [rbp - 0x50]
    rax = v7344;

    // 0x181510a9f: sub rdx, rax
    rdx = v7900;

    // 0x181510aa2: add rax, r14
    rax = v7383;

    // 0x181510aa5: sub rdx, r14
    rdx = v7910;

    // 0x181510ab0: sub rbx, rax
    rbx = v7334;

    // 0x181510ab3: add rcx, rdx
    rcx = v7934;

    // 0x181510ab6: sub rbx, rdx
    rbx = v7940;

    // 0x181510abd: add rbx, rcx
    rbx = v7948;

    // 0x181510ac7: add r8, qword ptr [rbp - 0x90]
    r8 = t156;

    // 0x181510ace: add r8, qword ptr [rbp - 0x38]
    r8 = v7987;

    // 0x181510adc: add rax, r8
    rax = t157;

    // 0x181510adf: add rax, qword ptr [rbp - 0x58]
    rax = v8005;

    // 0x181510aea: mov rax, qword ptr [rbp - 0x20]
    rax = v6590;

    // 0x181510aff: imul rax, r13
    rax = t158;

    // 0x181510b03: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7495;

    // 0x181510b07: sub r15, rdx
    r15 = v7477;

    // 0x181510b14: add rcx, r15
    rcx = t159;

    // 0x181510b1c: add rax, rsi
    rax = t160;

    // 0x181510b1f: add rax, qword ptr [rbp - 8]
    rax = t161;

    // 0x181510b23: add rax, qword ptr [rbp - 0x10]
    rax = v8083;

    // 0x181510b27: add rax, rdx
    rax = v8091;

    // 0x181510b2a: add rax, rcx
    rax = v8099;

    // 0x181510b37: add rcx, rax
    rcx = t162;

    // 0x181510b3a: add rcx, qword ptr [rbp - 0x18]
    rcx = t163;

    // 0x181510b3e: mov r12, r11
    r12 = v7529;

    // 0x181510b48: pop rbp
    rbp = v2057;

    // 0x1803a7f04: mov rsp, r12
    rsp = v8133;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6966;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7521;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7671;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7704;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7750;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7769;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7873;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7968;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v8175;

    // 0x180198970: mov r8, rcx
    r8 = v8175;

    // 0x180198973: imul r8, rax
    r8 = t164;

    // 0x180198977: mov r14, r8
    r14 = v8313;

    // 0x18019897a: shr r14, 0x20
    r14 = t165;

    // 0x18019897e: mov rcx, r8
    rcx = v8313;

    // 0x180198981: shr rcx, 0x3c
    rcx = t166;

    // 0x180198985: shr r14, cl
    r14 = t167;

    // 0x180198988: mov rsi, rdx
    rsi = v8177;

    // 0x18019898b: xor r14, r8
    r14 = t168;

    // 0x18019898e: imul r14, rax
    r14 = t169;

    // 0x180198992: xor r14, rdi
    r14 = t170;

    // 0x18019899f: imul rax, r14
    rax = t171;

    // 0x1801989aa: neg rax
    rax = t172;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t173;

    // 0x1801989c6: neg rax
    rax = t174;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t175;

    // 0x1801989e2: neg rax
    rax = t176;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t177;

    // 0x180198a01: xor r8, rdi
    r8 = t178;

    // 0x180198a04: xor r8, rax
    r8 = t179;

    // 0x180198a11: imul rax, r14
    rax = t180;

    // 0x180198a1c: sub r9, rax
    r9 = t181;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee7f = t189;
    *(uint8_t*)0x7fff001fee7e = t190;
    *(uint8_t*)0x7fff001fee7d = t191;
    *(uint8_t*)0x7fff001fee7c = t192;
    *(uint8_t*)0x7fff001fee7b = t193;
    *(uint8_t*)0x7fff001fee7a = t194;
    *(uint8_t*)0x7fff001fee79 = t195;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t196;
    *(uint8_t*)0x7fff001fee26 = t197;
    *(uint8_t*)0x7fff001fee25 = t198;
    *(uint8_t*)0x7fff001fee24 = t199;
    *(uint8_t*)0x7fff001fee23 = t200;
    *(uint8_t*)0x7fff001fee22 = t201;
    *(uint8_t*)0x7fff001fee21 = t202;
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
    *(uint8_t*)0x7fff001feebf = t203;
    *(uint8_t*)0x7fff001feebe = t204;
    *(uint8_t*)0x7fff001feebd = t205;
    *(uint8_t*)0x7fff001feebc = t206;
    *(uint8_t*)0x7fff001feebb = t207;
    *(uint8_t*)0x7fff001feeba = t208;
    *(uint8_t*)0x7fff001feeb9 = t209;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t210;
    *(uint8_t*)0x7fff001feec6 = t211;
    *(uint8_t*)0x7fff001feec5 = t212;
    *(uint8_t*)0x7fff001feec4 = t213;
    *(uint8_t*)0x7fff001feec3 = t214;
    *(uint8_t*)0x7fff001feec2 = t215;
    *(uint8_t*)0x7fff001feec1 = t216;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t217;
    *(uint8_t*)0x7fff001feee6 = t218;
    *(uint8_t*)0x7fff001feee5 = t219;
    *(uint8_t*)0x7fff001feee4 = t220;
    *(uint8_t*)0x7fff001feee3 = t221;
    *(uint8_t*)0x7fff001feee2 = t222;
    *(uint8_t*)0x7fff001feee1 = t223;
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
    *(uint8_t*)0x7fff001feeff = t224;
    *(uint8_t*)0x7fff001feefe = t225;
    *(uint8_t*)0x7fff001feefd = t226;
    *(uint8_t*)0x7fff001feefc = t227;
    *(uint8_t*)0x7fff001feefb = t228;
    *(uint8_t*)0x7fff001feefa = t229;
    *(uint8_t*)0x7fff001feef9 = t230;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t231;
    *(uint8_t*)0x7fff001fef0e = t232;
    *(uint8_t*)0x7fff001fef0d = t233;
    *(uint8_t*)0x7fff001fef0c = t234;
    *(uint8_t*)0x7fff001fef0b = t235;
    *(uint8_t*)0x7fff001fef0a = t236;
    *(uint8_t*)0x7fff001fef09 = t237;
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
    *(uint8_t*)0x7fff001fef37 = t238;
    *(uint8_t*)0x7fff001fef36 = t239;
    *(uint8_t*)0x7fff001fef35 = t240;
    *(uint8_t*)0x7fff001fef34 = t241;
    *(uint8_t*)0x7fff001fef33 = t242;
    *(uint8_t*)0x7fff001fef32 = t243;
    *(uint8_t*)0x7fff001fef31 = t244;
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
    *(uint8_t*)0x7fff001fef67 = t245;
    *(uint8_t*)0x7fff001fef66 = t246;
    *(uint8_t*)0x7fff001fef65 = t247;
    *(uint8_t*)0x7fff001fef64 = t248;
    *(uint8_t*)0x7fff001fef63 = t249;
    *(uint8_t*)0x7fff001fef62 = t250;
    *(uint8_t*)0x7fff001fef61 = t251;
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
    *(uint8_t*)0x7fff001fef7f = t252;
    *(uint8_t*)0x7fff001fef7e = t253;
    *(uint8_t*)0x7fff001fef7d = t254;
    *(uint8_t*)0x7fff001fef7c = t255;
    *(uint8_t*)0x7fff001fef7b = t256;
    *(uint8_t*)0x7fff001fef7a = t257;
    *(uint8_t*)0x7fff001fef79 = t258;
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
    *(uint8_t*)0x7fff001fefbf = t259;
    *(uint8_t*)0x7fff001fefbe = t260;
    *(uint8_t*)0x7fff001fefbd = t261;
    *(uint8_t*)0x7fff001fefbc = t262;
    *(uint8_t*)0x7fff001fefbb = t263;
    *(uint8_t*)0x7fff001fefba = t264;
    *(uint8_t*)0x7fff001fefb9 = t265;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d1aa6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fc4555: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fc4563: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180fc4575: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180fc4587: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180fc459c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18150fabb: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18150facb: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t266;
    *(uint8_t*)0x7fff001fed76 = t267;
    *(uint8_t*)0x7fff001fed75 = t268;
    *(uint8_t*)0x7fff001fed74 = t269;
    *(uint8_t*)0x7fff001fed73 = t270;
    *(uint8_t*)0x7fff001fed72 = t271;
    *(uint8_t*)0x7fff001fed71 = t272;
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x18150faf5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t273;
    *(uint8_t*)0x7fff001fee06 = t274;
    *(uint8_t*)0x7fff001fee05 = t275;
    *(uint8_t*)0x7fff001fee04 = t276;
    *(uint8_t*)0x7fff001fee03 = t277;
    *(uint8_t*)0x7fff001fee02 = t278;
    *(uint8_t*)0x7fff001fee01 = t279;
    *(uint64_t*)0x7fff001fee00 = v2866;

    // 0x18150faf9: cmp rcx, rax
    *(bytes<0>*)<sym> = t280;

    // 0x18150fafc: adc edx, 0
    *(bytes<0>*)<sym> = t281;

    // 0x18150fb11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x18150fb21: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2195dc1c99c9928e;

    // 0x18150fb99: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x18150fbc9: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x9;
    *(uint8_t*)0x7fff001fed55 = 0xea;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0x3a;
    *(uint8_t*)0x7fff001fed52 = 0x50;
    *(uint8_t*)0x7fff001fed51 = 0xd3;
    *(uint64_t*)0x7fff001fed50 = v3036;

    // 0x18150fbea: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t289;
    *(uint8_t*)0x7fff001fee16 = t290;
    *(uint8_t*)0x7fff001fee15 = t291;
    *(uint8_t*)0x7fff001fee14 = t292;
    *(uint8_t*)0x7fff001fee13 = t293;
    *(uint8_t*)0x7fff001fee12 = t294;
    *(uint8_t*)0x7fff001fee11 = t295;
    *(uint64_t*)0x7fff001fee10 = v3170;

    // 0x18150fc03: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x86;
    *(uint8_t*)0x7fff001fed5e = 0xb1;
    *(uint8_t*)0x7fff001fed5d = 0xe;
    *(uint8_t*)0x7fff001fed5c = 0x81;
    *(uint8_t*)0x7fff001fed5b = 0xad;
    *(uint8_t*)0x7fff001fed5a = 0x50;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v3194;

    // 0x18150fc12: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3217;

    // 0x18150fc19: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3168;

    // 0x18150fc61: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x12527edae1bbbcae;

    // 0x18150fc74: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3340;

    // 0x18150fc82: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf52a6227ba8464c6;

    // 0x18150fd08: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x73;
    *(uint8_t*)0x7fff001fed46 = 0xf4;
    *(uint8_t*)0x7fff001fed45 = 0x2;
    *(uint8_t*)0x7fff001fed44 = 0x5e;
    *(uint8_t*)0x7fff001fed43 = 0x9a;
    *(uint8_t*)0x7fff001fed42 = 0x59;
    *(uint8_t*)0x7fff001fed41 = 0xf9;
    *(uint64_t*)0x7fff001fed40 = v3420;

    // 0x18150fd31: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xb5;
    *(uint8_t*)0x7fff001fed4e = 0xaf;
    *(uint8_t*)0x7fff001fed4d = 0x5d;
    *(uint8_t*)0x7fff001fed4c = 0x4a;
    *(uint8_t*)0x7fff001fed4b = 0x26;
    *(uint8_t*)0x7fff001fed4a = 0xab;
    *(uint8_t*)0x7fff001fed49 = 0x72;
    *(uint64_t*)0x7fff001fed48 = v3476;

    // 0x18150fd92: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9afd80fd2603d8ad;

    // 0x18150fda5: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3686;

    // 0x18150fdb6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe03fa773896a0420;

    // 0x18150fdbc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x89;
    *(uint8_t*)0x7fff001fed96 = 0x77;
    *(uint8_t*)0x7fff001fed95 = 0x49;
    *(uint8_t*)0x7fff001fed94 = 0xac;
    *(uint8_t*)0x7fff001fed93 = 0x4d;
    *(uint8_t*)0x7fff001fed92 = 0x52;
    *(uint8_t*)0x7fff001fed91 = 0x23;
    *(uint64_t*)0x7fff001fed90 = v3585;

    // 0x18150fe44: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t296;
    *(uint8_t*)0x7fff001fed16 = t297;
    *(uint8_t*)0x7fff001fed15 = t298;
    *(uint8_t*)0x7fff001fed14 = t299;
    *(uint8_t*)0x7fff001fed13 = t300;
    *(uint8_t*)0x7fff001fed12 = t301;
    *(uint8_t*)0x7fff001fed11 = t302;
    *(uint64_t*)0x7fff001fed10 = v3731;

    // 0x18150fe73: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t303;
    *(uint8_t*)0x7fff001fed26 = t304;
    *(uint8_t*)0x7fff001fed25 = t305;
    *(uint8_t*)0x7fff001fed24 = t306;
    *(uint8_t*)0x7fff001fed23 = t307;
    *(uint8_t*)0x7fff001fed22 = t308;
    *(uint8_t*)0x7fff001fed21 = t309;
    *(uint64_t*)0x7fff001fed20 = v3831;

    // 0x18150fecf: cmp r9, rcx
    *(bytes<0>*)<sym> = t310;

    // 0x18150fee0: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4043;

    // 0x18150fee7: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4061;

    // 0x18150fef2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4079;

    // 0x18150fefc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4092;

    // 0x18150ff09: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4107;

    // 0x18150ff1d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4141;

    // 0x18150ff3f: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18150ff4f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t311;
    *(uint8_t*)0x7fff001fecee = t312;
    *(uint8_t*)0x7fff001feced = t313;
    *(uint8_t*)0x7fff001fecec = t314;
    *(uint8_t*)0x7fff001feceb = t315;
    *(uint8_t*)0x7fff001fecea = t316;
    *(uint8_t*)0x7fff001fece9 = t317;
    *(uint64_t*)0x7fff001fece8 = v4186;

    // 0x18150ff5a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x61;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0x31;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0x9d;
    *(uint8_t*)0x7fff001feda2 = 0xd6;
    *(uint8_t*)0x7fff001feda1 = 0x92;
    *(uint64_t*)0x7fff001feda0 = v4201;

    // 0x18150ff66: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v4214;

    // 0x18150ff72: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t318;
    *(uint8_t*)0x7fff001fed3e = t319;
    *(uint8_t*)0x7fff001fed3d = t320;
    *(uint8_t*)0x7fff001fed3c = t321;
    *(uint8_t*)0x7fff001fed3b = t322;
    *(uint8_t*)0x7fff001fed3a = t323;
    *(uint8_t*)0x7fff001fed39 = t324;
    *(uint64_t*)0x7fff001fed38 = v4227;

    // 0x18150ff81: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t325;
    *(uint8_t*)0x7fff001fede6 = t326;
    *(uint8_t*)0x7fff001fede5 = t327;
    *(uint8_t*)0x7fff001fede4 = t328;
    *(uint8_t*)0x7fff001fede3 = t329;
    *(uint8_t*)0x7fff001fede2 = t330;
    *(uint8_t*)0x7fff001fede1 = t331;
    *(uint64_t*)0x7fff001fede0 = v4240;

    // 0x18150ff8d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4253;

    // 0x18150ff9c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t332;
    *(uint8_t*)0x7fff001fecfe = t333;
    *(uint8_t*)0x7fff001fecfd = t334;
    *(uint8_t*)0x7fff001fecfc = t335;
    *(uint8_t*)0x7fff001fecfb = t336;
    *(uint8_t*)0x7fff001fecfa = t337;
    *(uint8_t*)0x7fff001fecf9 = t338;
    *(uint64_t*)0x7fff001fecf8 = v4266;

    // 0x18150ffab: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t339;
    *(uint8_t*)0x7fff001fedbe = t340;
    *(uint8_t*)0x7fff001fedbd = t341;
    *(uint8_t*)0x7fff001fedbc = t342;
    *(uint8_t*)0x7fff001fedbb = t343;
    *(uint8_t*)0x7fff001fedba = t344;
    *(uint8_t*)0x7fff001fedb9 = t345;
    *(uint64_t*)0x7fff001fedb8 = v4279;

    // 0x18150ffb7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t346;
    *(uint8_t*)0x7fff001fedb6 = t347;
    *(uint8_t*)0x7fff001fedb5 = t348;
    *(uint8_t*)0x7fff001fedb4 = t349;
    *(uint8_t*)0x7fff001fedb3 = t350;
    *(uint8_t*)0x7fff001fedb2 = t351;
    *(uint8_t*)0x7fff001fedb1 = t352;
    *(uint64_t*)0x7fff001fedb0 = v4292;

    // 0x18150ffc3: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v4305;

    // 0x18150ffd2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4318;

    // 0x18150ffe1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xa6;
    *(uint8_t*)0x7fff001fed0e = 0xea;
    *(uint8_t*)0x7fff001fed0d = 0xeb;
    *(uint8_t*)0x7fff001fed0c = 0x56;
    *(uint8_t*)0x7fff001fed0b = 0x2e;
    *(uint8_t*)0x7fff001fed0a = 0x5c;
    *(uint8_t*)0x7fff001fed09 = 0x93;
    *(uint64_t*)0x7fff001fed08 = v4331;

    // 0x18150fff0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4344;

    // 0x181510035: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4378;

    // 0x18151004b: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4369;

    // 0x181510056: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510060: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18151008d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4579;

    // 0x1815100ab: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815100b7: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815100cc: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815100d4: mov dword ptr [rbp - 0x94], r13d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1815100e3: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510123: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4829;

    // 0x181510133: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510144: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510153: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18151016b: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815101ba: cmp rax, 0x20
    *(bytes<0>*)<sym> = t353;

    // 0x1815101c2: adc ecx, 0
    *(bytes<0>*)<sym> = t354;

    // 0x1815101cc: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t355;
    *(uint8_t*)0x7fff001fee06 = t356;
    *(uint8_t*)0x7fff001fee05 = t357;
    *(uint8_t*)0x7fff001fee04 = t358;
    *(uint8_t*)0x7fff001fee03 = t359;
    *(uint8_t*)0x7fff001fee02 = t360;
    *(uint8_t*)0x7fff001fee01 = t361;
    *(uint64_t*)0x7fff001fee00 = v5094;

    // 0x1815101df: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t362;
    *(uint8_t*)0x7fff001fedc6 = t363;
    *(uint8_t*)0x7fff001fedc5 = t364;
    *(uint8_t*)0x7fff001fedc4 = t365;
    *(uint8_t*)0x7fff001fedc3 = t366;
    *(uint8_t*)0x7fff001fedc2 = t367;
    *(uint8_t*)0x7fff001fedc1 = t368;
    *(uint64_t*)0x7fff001fedc0 = v5122;

    // 0x181510222: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5152;

    // 0x181510236: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5156;

    // 0x181510240: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510249: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510251: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18151027b: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5371;

    // 0x18151028d: mov dword ptr [rbp - 0x20], r14d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181510294: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815102a0: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815102b6: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815102c6: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815102fb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5603;

    // 0x18151030a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5630;

    // 0x18151030e: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18151031f: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18151032e: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510340: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181510375: mov dword ptr [rax + rcx], r10d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1815103c7: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5891;

    // 0x1815103f3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5891;

    // 0x1815104d4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v6191;

    // 0x181510527: cmp r9, rax
    *(bytes<0>*)<sym> = t376;

    // 0x181510532: and eax, esi
    *(bytes<0>*)<sym> = t377;

    // 0x181510537: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
    *(uint64_t*)0x7fff001fee00 = v6308;

    // 0x181510572: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6379;

    // 0x1815105b1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6464;

    // 0x181510629: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x16;
    *(uint8_t*)0x7fff001fee16 = 0xdd;
    *(uint8_t*)0x7fff001fee15 = 0x5a;
    *(uint8_t*)0x7fff001fee14 = 0x63;
    *(uint8_t*)0x7fff001fee13 = 0xf8;
    *(uint8_t*)0x7fff001fee12 = 0x2;
    *(uint8_t*)0x7fff001fee11 = 0x79;
    *(uint64_t*)0x7fff001fee10 = v6590;

    // 0x181510715: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v6851;

    // 0x18151076a: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t392;
    *(uint8_t*)0x7fff001fee46 = t393;
    *(uint8_t*)0x7fff001fee45 = t394;
    *(uint8_t*)0x7fff001fee44 = t395;
    *(uint8_t*)0x7fff001fee43 = t396;
    *(uint8_t*)0x7fff001fee42 = t397;
    *(uint8_t*)0x7fff001fee41 = t398;
    *(uint64_t*)0x7fff001fee40 = v6859;

    // 0x18151076d: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t399;
    *(uint8_t*)0x7fff001feebe = t400;
    *(uint8_t*)0x7fff001feebd = t401;
    *(uint8_t*)0x7fff001feebc = t402;
    *(uint8_t*)0x7fff001feebb = t403;
    *(uint8_t*)0x7fff001feeba = t404;
    *(uint8_t*)0x7fff001feeb9 = t405;
    *(uint64_t*)0x7fff001feeb8 = v6966;

    // 0x181510783: mov ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t406;

    // 0x1815107b9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7065;

    // 0x1815107e2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v7137;

    // 0x181510846: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xa6;
    *(uint8_t*)0x7fff001fedee = 0xea;
    *(uint8_t*)0x7fff001feded = 0xeb;
    *(uint8_t*)0x7fff001fedec = 0x56;
    *(uint8_t*)0x7fff001fedeb = 0x2e;
    *(uint8_t*)0x7fff001fedea = 0x5c;
    *(uint8_t*)0x7fff001fede9 = 0x93;
    *(uint64_t*)0x7fff001fede8 = v7250;

    // 0x18151085b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7279;

    // 0x18151088c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7344;

    // 0x1815108ca: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t414;
    *(uint8_t*)0x7fff001fee2e = t415;
    *(uint8_t*)0x7fff001fee2d = t416;
    *(uint8_t*)0x7fff001fee2c = t417;
    *(uint8_t*)0x7fff001fee2b = t418;
    *(uint8_t*)0x7fff001fee2a = t419;
    *(uint8_t*)0x7fff001fee29 = t420;
    *(uint64_t*)0x7fff001fee28 = v7403;

    // 0x1815108e8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7445;

    // 0x1815108f7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7462;

    // 0x18151090f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7495;

    // 0x181510926: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t421;
    *(uint8_t*)0x7fff001feec6 = t422;
    *(uint8_t*)0x7fff001feec5 = t423;
    *(uint8_t*)0x7fff001feec4 = t424;
    *(uint8_t*)0x7fff001feec3 = t425;
    *(uint8_t*)0x7fff001feec2 = t426;
    *(uint8_t*)0x7fff001feec1 = t427;
    *(uint64_t*)0x7fff001feec0 = v7521;

    // 0x1815109c4: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7671;

    // 0x1815109dd: mov qword ptr [r11 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t428;
    *(uint8_t*)0x7fff001feee6 = t429;
    *(uint8_t*)0x7fff001feee5 = t430;
    *(uint8_t*)0x7fff001feee4 = t431;
    *(uint8_t*)0x7fff001feee3 = t432;
    *(uint8_t*)0x7fff001feee2 = t433;
    *(uint8_t*)0x7fff001feee1 = t434;
    *(uint64_t*)0x7fff001feee0 = v7704;

    // 0x181510a07: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t435;
    *(uint8_t*)0x7fff001fef0e = t436;
    *(uint8_t*)0x7fff001fef0d = t437;
    *(uint8_t*)0x7fff001fef0c = t438;
    *(uint8_t*)0x7fff001fef0b = t439;
    *(uint8_t*)0x7fff001fef0a = t440;
    *(uint8_t*)0x7fff001fef09 = t441;
    *(uint64_t*)0x7fff001fef08 = v7750;

    // 0x181510a15: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t442;
    *(uint8_t*)0x7fff001fef36 = t443;
    *(uint8_t*)0x7fff001fef35 = t444;
    *(uint8_t*)0x7fff001fef34 = t445;
    *(uint8_t*)0x7fff001fef33 = t446;
    *(uint8_t*)0x7fff001fef32 = t447;
    *(uint8_t*)0x7fff001fef31 = t448;
    *(uint64_t*)0x7fff001fef30 = v7769;

    // 0x181510a7f: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7873;

    // 0x181510ac0: mov qword ptr [r11 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7968;

    // 0x181510ae3: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v8013;

    // 0x181510aee: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8032;

    // 0x1803a7f07: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7f0c;

    // 0x1803a7f14: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x1803a7f19;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v8183;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v8187;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t470;
    *(uint8_t*)0x7fff001fefe6 = t471;
    *(uint8_t*)0x7fff001fefe5 = t472;
    *(uint8_t*)0x7fff001fefe4 = t473;
    *(uint8_t*)0x7fff001fefe3 = t474;
    *(uint8_t*)0x7fff001fefe2 = t475;
    *(uint8_t*)0x7fff001fefe1 = t476;
    *(uint64_t*)0x7fff001fefe0 = v8203;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v8161;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t484;
    *(uint8_t*)0x7fff001fefd6 = t485;
    *(uint8_t*)0x7fff001fefd5 = t486;
    *(uint8_t*)0x7fff001fefd4 = t487;
    *(uint8_t*)0x7fff001fefd3 = t488;
    *(uint8_t*)0x7fff001fefd2 = t489;
    *(uint8_t*)0x7fff001fefd1 = t490;
    *(uint64_t*)0x7fff001fefd0 = v8195;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x4d712a53f882c382: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t491;
    *(uint8_t*)0x633c59ed4d84aa4 = t491;

    // 0x4d712a53f882c384: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t492;
    *(uint8_t*)0x633c59ed4d84aa4 = t492;

    // 0x4d712a53f882c386: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t493;
    *(uint8_t*)0x633c59ed4d84aa4 = t493;

    // 0x4d712a53f882c388: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t494;
    *(uint8_t*)0x633c59ed4d84aa4 = t494;

    // 0x4d712a53f882c38a: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t495;
    *(uint8_t*)0x633c59ed4d84aa4 = t495;

    // 0x4d712a53f882c38c: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t496;
    *(uint8_t*)0x633c59ed4d84aa4 = t496;

    // 0x4d712a53f882c38e: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t497;
    *(uint8_t*)0x633c59ed4d84aa4 = t497;

    // 0x4d712a53f882c390: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t498;
    *(uint8_t*)0x633c59ed4d84aa4 = t498;

    // 0x4d712a53f882c392: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t499;
    *(uint8_t*)0x633c59ed4d84aa4 = t499;

    // 0x4d712a53f882c394: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t500;
    *(uint8_t*)0x633c59ed4d84aa4 = t500;

    // 0x4d712a53f882c396: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t501;
    *(uint8_t*)0x633c59ed4d84aa4 = t501;

    // 0x4d712a53f882c398: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t502;
    *(uint8_t*)0x633c59ed4d84aa4 = t502;

    // 0x4d712a53f882c39a: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t503;
    *(uint8_t*)0x633c59ed4d84aa4 = t503;

    // 0x4d712a53f882c39c: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t504;
    *(uint8_t*)0x633c59ed4d84aa4 = t504;

    // 0x4d712a53f882c39e: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t505;
    *(uint8_t*)0x633c59ed4d84aa4 = t505;

    // 0x4d712a53f882c3a0: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t506;
    *(uint8_t*)0x633c59ed4d84aa4 = t506;

    // 0x4d712a53f882c3a2: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t507;
    *(uint8_t*)0x633c59ed4d84aa4 = t507;

    // 0x4d712a53f882c3a4: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t508;
    *(uint8_t*)0x633c59ed4d84aa4 = t508;

    // 0x4d712a53f882c3a6: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t509;
    *(uint8_t*)0x633c59ed4d84aa4 = t509;

    // 0x4d712a53f882c3a8: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t510;
    *(uint8_t*)0x633c59ed4d84aa4 = t510;

    // 0x4d712a53f882c3aa: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t511;
    *(uint8_t*)0x633c59ed4d84aa4 = t511;

    // 0x4d712a53f882c3ac: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t512;
    *(uint8_t*)0x633c59ed4d84aa4 = t512;

    // 0x4d712a53f882c3ae: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t513;
    *(uint8_t*)0x633c59ed4d84aa4 = t513;

    // 0x4d712a53f882c3b0: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t514;
    *(uint8_t*)0x633c59ed4d84aa4 = t514;

    // 0x4d712a53f882c3b2: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t515;
    *(uint8_t*)0x633c59ed4d84aa4 = t515;

    // 0x4d712a53f882c3b4: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t516;
    *(uint8_t*)0x633c59ed4d84aa4 = t516;

    // 0x4d712a53f882c3b6: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t517;
    *(uint8_t*)0x633c59ed4d84aa4 = t517;

    // 0x4d712a53f882c3b8: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t518;
    *(uint8_t*)0x633c59ed4d84aa4 = t518;

    // 0x4d712a53f882c3ba: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t519;
    *(uint8_t*)0x633c59ed4d84aa4 = t519;

    // 0x4d712a53f882c3bc: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t520;
    *(uint8_t*)0x633c59ed4d84aa4 = t520;

    // 0x4d712a53f882c3be: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t521;
    *(uint8_t*)0x633c59ed4d84aa4 = t521;

    // 0x4d712a53f882c3c0: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t522;
    *(uint8_t*)0x633c59ed4d84aa4 = t522;

    // 0x4d712a53f882c3c2: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t523;
    *(uint8_t*)0x633c59ed4d84aa4 = t523;

    // 0x4d712a53f882c3c4: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t524;
    *(uint8_t*)0x633c59ed4d84aa4 = t524;

    // 0x4d712a53f882c3c6: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t525;
    *(uint8_t*)0x633c59ed4d84aa4 = t525;

    // 0x4d712a53f882c3c8: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t526;
    *(uint8_t*)0x633c59ed4d84aa4 = t526;

    // 0x4d712a53f882c3ca: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t527;
    *(uint8_t*)0x633c59ed4d84aa4 = t527;

    // 0x4d712a53f882c3cc: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t528;
    *(uint8_t*)0x633c59ed4d84aa4 = t528;

    // 0x4d712a53f882c3ce: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t529;
    *(uint8_t*)0x633c59ed4d84aa4 = t529;

    // 0x4d712a53f882c3d0: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t530;
    *(uint8_t*)0x633c59ed4d84aa4 = t530;

    // 0x4d712a53f882c3d2: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t531;
    *(uint8_t*)0x633c59ed4d84aa4 = t531;

    // 0x4d712a53f882c3d4: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t532;
    *(uint8_t*)0x633c59ed4d84aa4 = t532;

    // 0x4d712a53f882c3d6: add byte ptr [rax], al
    *(uint8_t*)0x633c59ed4d84aa4 = t533;
    *(uint8_t*)0x633c59ed4d84aa4 = t533;
```
