# Devirtualized pseudocode — chain bdll_18039a628

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039a628` |
| seed | `0xad12680c94958e4` |
| insns_emulated | `3539` |
| expected_insns | `1100` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x39824d802eb4d576` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1071 |
| raw mem_writes | 6035 |
| stmts after lifting | 2524 |
| constant-only writes before fold | 1287 |
| constant-only writes after fold  | 1287 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 710 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x53ade1d90b766195
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x39824d802eb4d578
```

## CSE common sub-expressions

```
    t1 = (v3029 + v2247)
    t2 = (v3876 ^ v3872)
    t3 = (v3878 * v3872)
    t4 = (v3889 >> 0x3c)
    t5 = (v3898 >> 0x20)
    t6 = (v3900 >> (zext<64>(extract<7:0>(v3891)) & 0x3f))
    t7 = (v3914 + v3047)
    t8 = (v3907 ^ v3885)
    t9 = (v3935 * v3872)
   t10 = (v3948 ^ v3946)
   t11 = (v3952 * v3946)
   t12 = (v3963 >> 0x3c)
   t13 = (v3972 >> 0x20)
   t14 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t15 = (v3990 ^ v3988)
   t16 = (v3994 * v3988)
   t17 = (v4005 >> 0x3c)
   t18 = (v4014 >> 0x20)
   t19 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t20 = (v3981 ^ v3959)
   t21 = (v4030 * v3946)
   t22 = (v4023 ^ v4001)
   t23 = (v4041 * v3988)
   t24 = (v4037 ^ v3942)
   t25 = (v4102 + v4084)
   t26 = (v4048 ^ v3942)
   t27 = (v4119 ^ v4112)
   t28 = concat(0x0, ((v4133 == 0) ? 0x1 : 0x0))
   t29 = (v4150 ^ v4148)
   t30 = (v4152 * v4148)
   t31 = (v4163 >> 0x3c)
   t32 = (v4172 >> 0x20)
   t33 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
   t34 = (v4181 ^ v4159)
   t35 = (v4188 * v4148)
   t36 = (v4195 ^ v3942)
   t37 = (v4206 ^ v4199)
   t38 = concat(0x0, ((v4220 == 0) ? 0x1 : 0x0))
   t39 = (v4215 | v4128)
   t40 = concat(0x0, ((v4247 == 1) ? 0x1 : 0x0))
   t41 = (v4253 ^ v4251)
   t42 = (v4255 * v4251)
   t43 = (v4266 >> 0x3c)
   t44 = (v4275 >> 0x20)
   t45 = (v4277 >> (zext<64>(extract<7:0>(v4268)) & 0x3f))
   t46 = (v4284 ^ v4262)
   t47 = (v4291 * v4251)
   t48 = (v4298 ^ v3942)
   t49 = concat(0x0, ((v4324 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v4324 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4345)
   t52 = (v4104 * v4346)
   t53 = (v4598 - v4364)
   t54 = (v4608 + v4364)
   t55 = (v4804 - v4796)
   t56 = (v4814 + v4806)
   t57 = (v4953 - v4828)
   t58 = (v4967 - v4828)
   t59 = (v4969 - v4963)
   t60 = (v5040 + v4977)
   t61 = (v4985 + v5195)
   t62 = (v5210 + v4828)
   t63 = (v5220 - v5212)
   t64 = (v5432 - v4828)
   t65 = (v5434 - v4963)
   t66 = (v5442 - v5195)
   t67 = (v5450 - v5243)
   t68 = (v5466 + v5458)
   t69 = (v5212 + v2831)
   t70 = (v5476 + v5243)
   t71 = (v5492 + v5484)
   t72 = (v5584 * v5586)
   t73 = (v5592 * v5588)
   t74 = (v5594 - v5577)
   t75 = (v5546 + v5611)
   t76 = (v5642 + v5611)
   t77 = (v5650 - v5629)
   t78 = (v5666 + v5658)
   t79 = (v5676 * v5598)
   t80 = (v5678 + v5577)
   t81 = (v5682 + v5629)
   t82 = (v5700 - v5629)
   t83 = (v5611 + v5573)
   t84 = (v5716 - v5629)
   t85 = (v5738 + v5766)
   t86 = (v5756 - v5766)
   t87 = (v5813 + v5770)
   t88 = (v5836 ^ v5882)
   t89 = (v5891 - v5884)
   t90 = (v5908 | v5586)
   t91 = (v5923 * v5893)
   t92 = (v5936 - v5884)
   t93 = (v5884 + v5930)
   t94 = (v5938 - v5930)
   t95 = (v5934 - v5930)
   t96 = (v5946 + v5970)
   t97 = (v5984 - v5970)
   t98 = (v5994 + v5976)
   t99 = (v6083 - v6081)
  t100 = (v6095 + v6081)
  t101 = (v6074 - v6185)
  t102 = (v6187 + v6178)
  t103 = (v6095 + v6203)
  t104 = (v6085 - v6207)
  t105 = (v6236 ^ v5882)
  t106 = (v6250 - v6185)
  t107 = (v6257 - v6246)
  t108 = (v6265 - v6203)
  t109 = (v6203 + v6185)
  t110 = (v6215 - v6246)
  t111 = (v6281 + v6246)
  t112 = (v6289 - v6307)
  t113 = (v6297 + v6307)
  t114 = (v6341 * v6343)
  t115 = (v6349 * v6343)
  t116 = (v6357 - v6359)
  t117 = (v6345 + v5577)
  t118 = (v6351 - v5577)
  t119 = (v6443 + v6416)
  t120 = (v6400 + v6416)
  t121 = (v6461 - v6457)
  t122 = (v6433 + v6416)
  t123 = (v6483 - v6457)
  t124 = (v6507 + v6499)
  t125 = (v6355 + v6416)
  t126 = (v6416 + v3916)
  t127 = (v6408 + v6457)
  t128 = (v6517 - v6457)
  t129 = (v6525 - v6457)
  t130 = (v6557 + v6585)
  t131 = (v6597 - v6585)
  t132 = (v6575 - v6585)
  t133 = (v6589 + v6619)
  t134 = (v6607 - v6619)
  t135 = (v6599 - v6619)
  t136 = (v6623 + v6647)
  t137 = (v6639 - v6647)
  t138 = (v6690 | v4222)
  t139 = (v6699 | v6692)
  t140 = (v6701 | v6728)
  t141 = (v6755 | v6737)
  t142 = (v6789 * v6771)
  t143 = (v6795 + v6791)
  t144 = (v6811 * v6813)
  t145 = (v6762 * v6813)
  t146 = (v6823 * v6819)
  t147 = (v6825 + v6815)
  t148 = (v6837 * v6813)
  t149 = (v6819 * v6809)
  t150 = (v6843 + v6839)
  t151 = zext<?>(v6871)
  t152 = zext<?>(v6874)
  t153 = (v6882 >> 0x1f)
  t154 = zext<?>(v6895)
  t155 = zext<?>(v6898)
  t156 = zext<?>(v6906)
  t157 = zext<?>(v6914)
  t158 = concat(0x0, ((v6935 == 0) ? 0x1 : 0x0))
  t159 = concat(0x0, (((~(v6948) & ~(v6952)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6956)
  t161 = zext<?>(v6965)
  t162 = zext<?>(v6970)
  t163 = zext<?>(v6978)
  t164 = zext<?>(v6987)
  t165 = zext<?>(v6996)
  t166 = (v6988 << 0x1f)
  t167 = zext<?>(v7011)
  t168 = (v7012 | v7004)
  t169 = concat(extract<63:8>(v7004), ((v7031 == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, (((v6935 == 0) ? 0x1 : 0x0) & ((v7031 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v7004), ((v7044 == 1) ? 0x1 : 0x0))
  t172 = concat(extract<63:8>(v7004), (((v7044 == 1) ? 0x1 : 0x0) | (((v6935 == 0) ? 0x1 : 0x0) & ((v7031 == 1) ? 0x1 : 0x0))))
  t173 = concat(extract<63:8>(v7117), (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7156)
  t175 = zext<?>(v7165)
  t176 = concat(0x7fff001fee, ((v7179 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((((~(v6948) & ~(v6952)) == 1) ? 0x1 : 0x0) & ((v7179 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((~(v6948) & ~(v6952)) == 1) ? 0x1 : 0x0) & ((v7179 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v7004), ((((v7044 == 1) ? 0x1 : 0x0) | (((v6935 == 0) ? 0x1 : 0x0) & ((v7031 == 1) ? 0x1 : 0x0))) - (((((~(v6948) & ~(v6952)) == 1) ? 0x1 : 0x0) & ((v7179 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0))))
  t180 = (v7205 & v7019)
  t181 = zext<?>(v7215)
  t182 = (v7216 << 0x3e)
  t183 = (v7207 | v7218)
  t184 = (v7234 * v7225)
  t185 = (v7240 * v7236)
  t186 = (v7242 + v7225)
  t187 = (v7254 - v7225)
  t188 = (v7264 * v7236)
  t189 = (v7266 + v7256)
  t190 = (v7294 + v7246)
  t191 = (v7326 * v7330)
  t192 = (v7336 * v7332)
  t193 = (v7342 * v7332)
  t194 = (v7358 - v7330)
  t195 = (v7350 + v7360)
  t196 = (v7338 + v7330)
  t197 = (v7376 + v7386)
  t198 = (v7344 - v7386)
  t199 = (v7406 - v7330)
  t200 = (v7408 + v5863)
  t201 = (v7424 * v7330)
  t202 = (v7430 - v7432)
  t203 = (v7444 + v7432)
  t204 = (v7456 * v7328)
  t205 = (v7462 + v7448)
  t206 = (v7494 - v7464)
  t207 = (v7510 + v7458)
  t208 = (v7458 - v7520)
  t209 = (v7543 + v7535)
  t210 = (v7426 + v7398)
  t211 = (v7390 + v7592)
  t212 = (v7398 - v7592)
  t213 = (v7614 - v7588)
  t214 = (v7594 + v7610)
  t215 = (v7622 - v7610)
  t216 = (v7671 | v5901)
  t217 = (v7682 * v7684)
  t218 = (v7673 * v7684)
  t219 = (v7696 * v7694)
  t220 = (v7698 + v7686)
  t221 = (v7710 * v7684)
  t222 = (v7690 * v7680)
  t223 = (v7728 - v7448)
  t224 = (v7746 + v7738)
  t225 = (v7770 + v7762)
  t226 = (v7762 - v7782)
  t227 = (v7794 + v7786)
  t228 = (v7716 + v7724)
  t229 = (v7694 * v7684)
  t230 = (v7831 * v7684)
  t231 = (v7724 - v7823)
  t232 = (v7827 + v7837)
  t233 = (v7833 + v7837)
  t234 = (v7823 + v7702)
  t235 = (v7853 - v7871)
  t236 = (v7861 + v7871)
  t237 = (v7918 * v7920)
  t238 = (v8066 * v8068)
  t239 = (v8074 + v8070)
  t240 = (v8076 * v3172)
  t241 = (v8099 * v8068)
  t242 = (v8105 + v8101)
  t243 = (v8130 - v7448)
  t244 = (v8140 - v7758)
  t245 = (v8158 + v8156)
  t246 = (v8168 + v7758)
  t247 = (v8184 + v8176)
  t248 = (v7786 - v7804)
  t249 = (v8280 + v8272)
  t250 = (v8272 - v8290)
  t251 = (v8302 + v8294)
  t252 = (v7922 + v3055)
  t253 = (v8316 + v7520)
  t254 = (v8332 + v7782)
  t255 = (v8340 + v7804)
  t256 = (v8348 + v8290)
  t257 = (v8372 + v8364)
  t258 = (v8374 + v5517)
  t259 = (v8568 * v8566)
  t260 = (v8574 >> 0x20)
  t261 = (v8583 >> 0x3c)
  t262 = (v8576 >> (zext<64>(extract<7:0>(v8585)) & 0x3f))
  t263 = (v8592 ^ v8570)
  t264 = (v8601 * v8566)
  t265 = (v8608 ^ v8564)
  t266 = (v8619 * v8612)
  t267 = -(v8621)
  t268 = (v8637 * v8612)
  t269 = -(v8639)
  t270 = (v8655 * v8612)
  t271 = -(v8657)
  t272 = (v8673 * v8612)
  t273 = (v8679 ^ v8564)
  t274 = (v8681 ^ v8675)
  t275 = (v8695 * v8612)
  t276 = (v8701 - v8697)
  t277 = extract<63:56>(v2059)
  t278 = extract<55:48>(v2059)
  t279 = extract<47:40>(v2059)
  t280 = extract<39:32>(v2059)
  t281 = extract<31:24>(v2059)
  t282 = extract<23:16>(v2059)
  t283 = extract<15:8>(v2059)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2056)
  t292 = extract<55:48>(v2056)
  t293 = extract<47:40>(v2056)
  t294 = extract<39:32>(v2056)
  t295 = extract<31:24>(v2056)
  t296 = extract<23:16>(v2056)
  t297 = extract<15:8>(v2056)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2055)
  t313 = extract<55:48>(v2055)
  t314 = extract<47:40>(v2055)
  t315 = extract<39:32>(v2055)
  t316 = extract<31:24>(v2055)
  t317 = extract<23:16>(v2055)
  t318 = extract<15:8>(v2055)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2247)
  t334 = extract<55:48>(v2247)
  t335 = extract<47:40>(v2247)
  t336 = extract<39:32>(v2247)
  t337 = extract<31:24>(v2247)
  t338 = extract<23:16>(v2247)
  t339 = extract<15:8>(v2247)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2844)
  t362 = extract<55:48>(v2844)
  t363 = extract<47:40>(v2844)
  t364 = extract<39:32>(v2844)
  t365 = extract<31:24>(v2844)
  t366 = extract<23:16>(v2844)
  t367 = extract<15:8>(v2844)
  t368 = extract<63:56>(v2970)
  t369 = extract<55:48>(v2970)
  t370 = extract<47:40>(v2970)
  t371 = extract<39:32>(v2970)
  t372 = extract<31:24>(v2970)
  t373 = extract<23:16>(v2970)
  t374 = extract<15:8>(v2970)
  t375 = extract<63:56>(v3068)
  t376 = extract<55:48>(v3068)
  t377 = extract<47:40>(v3068)
  t378 = extract<39:32>(v3068)
  t379 = extract<31:24>(v3068)
  t380 = extract<23:16>(v3068)
  t381 = extract<15:8>(v3068)
  t382 = extract<63:56>(v3081)
  t383 = extract<55:48>(v3081)
  t384 = extract<47:40>(v3081)
  t385 = extract<39:32>(v3081)
  t386 = extract<31:24>(v3081)
  t387 = extract<23:16>(v3081)
  t388 = extract<15:8>(v3081)
  t389 = extract<63:56>(v3107)
  t390 = extract<55:48>(v3107)
  t391 = extract<47:40>(v3107)
  t392 = extract<39:32>(v3107)
  t393 = extract<31:24>(v3107)
  t394 = extract<23:16>(v3107)
  t395 = extract<15:8>(v3107)
  t396 = extract<63:56>(v3120)
  t397 = extract<55:48>(v3120)
  t398 = extract<47:40>(v3120)
  t399 = extract<39:32>(v3120)
  t400 = extract<31:24>(v3120)
  t401 = extract<23:16>(v3120)
  t402 = extract<15:8>(v3120)
  t403 = extract<63:56>(v3133)
  t404 = extract<55:48>(v3133)
  t405 = extract<47:40>(v3133)
  t406 = extract<39:32>(v3133)
  t407 = extract<31:24>(v3133)
  t408 = extract<23:16>(v3133)
  t409 = extract<15:8>(v3133)
  t410 = extract<63:56>(v3146)
  t411 = extract<55:48>(v3146)
  t412 = extract<47:40>(v3146)
  t413 = extract<39:32>(v3146)
  t414 = extract<31:24>(v3146)
  t415 = extract<23:16>(v3146)
  t416 = extract<15:8>(v3146)
  t417 = extract<63:56>(v3172)
  t418 = extract<55:48>(v3172)
  t419 = extract<47:40>(v3172)
  t420 = extract<39:32>(v3172)
  t421 = extract<31:24>(v3172)
  t422 = extract<23:16>(v3172)
  t423 = extract<15:8>(v3172)
  t424 = extract<63:56>(v3916)
  t425 = extract<55:48>(v3916)
  t426 = extract<47:40>(v3916)
  t427 = extract<39:32>(v3916)
  t428 = extract<31:24>(v3916)
  t429 = extract<23:16>(v3916)
  t430 = extract<15:8>(v3916)
  t431 = extract<63:56>(v4084)
  t432 = extract<55:48>(v4084)
  t433 = extract<47:40>(v4084)
  t434 = extract<39:32>(v4084)
  t435 = extract<31:24>(v4084)
  t436 = extract<23:16>(v4084)
  t437 = extract<15:8>(v4084)
  t438 = (v4302 - v4309)
  t439 = (extract<31:0>(v4343) & extract<31:0>(v4249))
  t440 = extract<63:56>(v4346)
  t441 = extract<55:48>(v4346)
  t442 = extract<47:40>(v4346)
  t443 = extract<39:32>(v4346)
  t444 = extract<31:24>(v4345)
  t445 = extract<23:16>(v4345)
  t446 = extract<15:8>(v4345)
  t447 = extract<63:56>(v4963)
  t448 = extract<55:48>(v4963)
  t449 = extract<47:40>(v4963)
  t450 = extract<39:32>(v4963)
  t451 = extract<31:24>(v4963)
  t452 = extract<23:16>(v4963)
  t453 = extract<15:8>(v4963)
  t454 = extract<63:56>(v5296)
  t455 = extract<55:48>(v5296)
  t456 = extract<47:40>(v5296)
  t457 = extract<39:32>(v5296)
  t458 = extract<31:24>(v5296)
  t459 = extract<23:16>(v5296)
  t460 = extract<15:8>(v5296)
  t461 = extract<63:56>(v5517)
  t462 = extract<55:48>(v5517)
  t463 = extract<47:40>(v5517)
  t464 = extract<39:32>(v5517)
  t465 = extract<31:24>(v5517)
  t466 = extract<23:16>(v5517)
  t467 = extract<15:8>(v5517)
  t468 = extract<63:56>(v5588)
  t469 = extract<55:48>(v5588)
  t470 = extract<47:40>(v5588)
  t471 = extract<39:32>(v5588)
  t472 = extract<31:24>(v5588)
  t473 = extract<23:16>(v5588)
  t474 = extract<15:8>(v5588)
  t475 = extract<63:56>(v5998)
  t476 = extract<55:48>(v5998)
  t477 = extract<47:40>(v5998)
  t478 = extract<39:32>(v5998)
  t479 = extract<31:24>(v5998)
  t480 = extract<23:16>(v5998)
  t481 = extract<15:8>(v5998)
  t482 = extract<63:56>(v6671)
  t483 = extract<55:48>(v6671)
  t484 = extract<47:40>(v6671)
  t485 = extract<39:32>(v6671)
  t486 = extract<31:24>(v6671)
  t487 = extract<23:16>(v6671)
  t488 = extract<15:8>(v6671)
  t489 = extract<63:56>(v6701)
  t490 = extract<55:48>(v6701)
  t491 = extract<47:40>(v6701)
  t492 = extract<39:32>(v6701)
  t493 = extract<31:24>(v6701)
  t494 = extract<23:16>(v6701)
  t495 = extract<15:8>(v6701)
  t496 = extract<63:56>(v6771)
  t497 = extract<55:48>(v6771)
  t498 = extract<47:40>(v6771)
  t499 = extract<39:32>(v6771)
  t500 = extract<31:24>(v6771)
  t501 = extract<23:16>(v6771)
  t502 = extract<15:8>(v6771)
  t503 = extract<31:0>(v6869)
  t504 = (v6871 & 0x7fffffff)
  t505 = extract<31:0>(v6886)
  t506 = (v6895 | 0x1ffffff)
  t507 = (extract<31:0>(v6869) - 0x1)
  t508 = (v6906 & 0x7fffffff)
  t509 = (v6914 - 0x7fffffff)
  t510 = (v6874 - v6914)
  t511 = (extract<31:0>(v6886) + extract<31:0>(v6937))
  t512 = extract<31:0>((v6957 + v6893))
  t513 = (v6965 & 0x7fffffff)
  t514 = (v6965 - v6898)
  t515 = (v6978 - extract<31:0>(v6954))
  t516 = (0x7fffffff & v6987)
  t517 = (extract<31:0>(v6884) & 0x7fffffff)
  t518 = (v6956 & 0x7fffffff)
  t519 = (v6970 - 0x1ffffff)
  t520 = (v6996 - v6970)
  t521 = extract<63:56>(v7067)
  t522 = extract<55:48>(v7067)
  t523 = extract<47:40>(v7067)
  t524 = extract<39:32>(v7067)
  t525 = extract<31:24>(v7067)
  t526 = extract<23:16>(v7067)
  t527 = extract<15:8>(v7067)
  t528 = extract<63:56>(v5817)
  t529 = extract<55:48>(v5817)
  t530 = extract<47:40>(v5817)
  t531 = extract<39:32>(v5817)
  t532 = extract<31:24>(v5817)
  t533 = extract<23:16>(v5817)
  t534 = extract<15:8>(v5817)
  t535 = extract<63:56>(v7093)
  t536 = extract<55:48>(v7093)
  t537 = extract<47:40>(v7093)
  t538 = extract<39:32>(v7093)
  t539 = extract<31:24>(v7093)
  t540 = extract<23:16>(v7093)
  t541 = extract<15:8>(v7093)
  t542 = extract<63:56>(v6333)
  t543 = extract<55:48>(v6333)
  t544 = extract<47:40>(v6333)
  t545 = extract<39:32>(v6333)
  t546 = extract<31:24>(v6333)
  t547 = extract<23:16>(v6333)
  t548 = extract<15:8>(v6333)
  t549 = extract<63:56>(v7117)
  t550 = extract<55:48>(v7117)
  t551 = extract<47:40>(v7117)
  t552 = extract<39:32>(v7117)
  t553 = extract<31:24>(v7117)
  t554 = extract<23:16>(v7117)
  t555 = extract<15:8>(v7117)
  t556 = extract<63:56>(v6859)
  t557 = extract<55:48>(v6859)
  t558 = extract<47:40>(v6859)
  t559 = extract<39:32>(v6859)
  t560 = extract<31:24>(v6859)
  t561 = extract<23:16>(v6859)
  t562 = extract<15:8>(v6859)
  t563 = (v6898 + extract<31:0>(v6954))
  t564 = -(v7156)
  t565 = (v7165 & 0x7e000001)
  t566 = ((((v7044 == 1) ? 0x1 : 0x0) | (((v6935 == 0) ? 0x1 : 0x0) & ((v7031 == 1) ? 0x1 : 0x0))) - (((((~(v6948) & ~(v6952)) == 1) ? 0x1 : 0x0) & ((v7179 == 1) ? 0x1 : 0x0)) | (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0)))
  t567 = zext<?>(v7214)
  t568 = extract<63:56>(v7298)
  t569 = extract<55:48>(v7298)
  t570 = extract<47:40>(v7298)
  t571 = extract<39:32>(v7298)
  t572 = extract<31:24>(v7298)
  t573 = extract<23:16>(v7298)
  t574 = extract<15:8>(v7298)
  t575 = extract<63:56>(v7448)
  t576 = extract<55:48>(v7448)
  t577 = extract<47:40>(v7448)
  t578 = extract<39:32>(v7448)
  t579 = extract<31:24>(v7448)
  t580 = extract<23:16>(v7448)
  t581 = extract<15:8>(v7448)
  t582 = extract<63:56>(v7464)
  t583 = extract<55:48>(v7464)
  t584 = extract<47:40>(v7464)
  t585 = extract<39:32>(v7464)
  t586 = extract<31:24>(v7464)
  t587 = extract<23:16>(v7464)
  t588 = extract<15:8>(v7464)
  t589 = extract<63:56>(v7520)
  t590 = extract<55:48>(v7520)
  t591 = extract<47:40>(v7520)
  t592 = extract<39:32>(v7520)
  t593 = extract<31:24>(v7520)
  t594 = extract<23:16>(v7520)
  t595 = extract<15:8>(v7520)
  t596 = extract<63:56>(v7650)
  t597 = extract<55:48>(v7650)
  t598 = extract<47:40>(v7650)
  t599 = extract<39:32>(v7650)
  t600 = extract<31:24>(v7650)
  t601 = extract<23:16>(v7650)
  t602 = extract<15:8>(v7650)
  t603 = extract<63:56>(v7897)
  t604 = extract<55:48>(v7897)
  t605 = extract<47:40>(v7897)
  t606 = extract<39:32>(v7897)
  t607 = extract<31:24>(v7897)
  t608 = extract<23:16>(v7897)
  t609 = extract<15:8>(v7897)
  t610 = extract<63:56>(v8084)
  t611 = extract<55:48>(v8084)
  t612 = extract<47:40>(v8084)
  t613 = extract<39:32>(v8084)
  t614 = extract<31:24>(v8084)
  t615 = extract<23:16>(v8084)
  t616 = extract<15:8>(v8084)
  t617 = extract<63:56>(v8198)
  t618 = extract<55:48>(v8198)
  t619 = extract<47:40>(v8198)
  t620 = extract<39:32>(v8198)
  t621 = extract<31:24>(v8198)
  t622 = extract<23:16>(v8198)
  t623 = extract<15:8>(v8198)
  t624 = extract<63:56>(v8440)
  t625 = extract<55:48>(v8440)
  t626 = extract<47:40>(v8440)
  t627 = extract<39:32>(v8440)
  t628 = extract<31:24>(v8440)
  t629 = extract<23:16>(v8440)
  t630 = extract<15:8>(v8440)
  t631 = extract<63:56>(v8444)
  t632 = extract<55:48>(v8444)
  t633 = extract<47:40>(v8444)
  t634 = extract<39:32>(v8444)
  t635 = extract<31:24>(v8444)
  t636 = extract<23:16>(v8444)
  t637 = extract<15:8>(v8444)
  t638 = extract<63:56>(v8460)
  t639 = extract<55:48>(v8460)
  t640 = extract<47:40>(v8460)
  t641 = extract<39:32>(v8460)
  t642 = extract<31:24>(v8460)
  t643 = extract<23:16>(v8460)
  t644 = extract<15:8>(v8460)
  t645 = extract<63:56>(v8418)
  t646 = extract<55:48>(v8418)
  t647 = extract<47:40>(v8418)
  t648 = extract<39:32>(v8418)
  t649 = extract<31:24>(v8418)
  t650 = extract<23:16>(v8418)
  t651 = extract<15:8>(v8418)
  t652 = extract<63:56>(v8452)
  t653 = extract<55:48>(v8452)
  t654 = extract<47:40>(v8452)
  t655 = extract<39:32>(v8452)
  t656 = extract<31:24>(v8452)
  t657 = extract<23:16>(v8452)
  t658 = extract<15:8>(v8452)
  t659 = extract<7:0>(v8697)
  t660 = (0x2 * extract<7:0>(v8697))
  t661 = (0x3 * extract<7:0>(v8697))
  t662 = (0x4 * extract<7:0>(v8697))
  t663 = (0x5 * extract<7:0>(v8697))
  t664 = (0x6 * extract<7:0>(v8697))
  t665 = (0x7 * extract<7:0>(v8697))
  t666 = (0x8 * extract<7:0>(v8697))
  t667 = (0x9 * extract<7:0>(v8697))
  t668 = (0xa * extract<7:0>(v8697))
  t669 = (0xb * extract<7:0>(v8697))
  t670 = (0xc * extract<7:0>(v8697))
  t671 = (0xd * extract<7:0>(v8697))
  t672 = (0xe * extract<7:0>(v8697))
  t673 = (0xf * extract<7:0>(v8697))
  t674 = (0x10 * extract<7:0>(v8697))
  t675 = (0x11 * extract<7:0>(v8697))
  t676 = (0x12 * extract<7:0>(v8697))
  t677 = (0x13 * extract<7:0>(v8697))
  t678 = (0x14 * extract<7:0>(v8697))
  t679 = (0x15 * extract<7:0>(v8697))
  t680 = (0x16 * extract<7:0>(v8697))
  t681 = (0x17 * extract<7:0>(v8697))
  t682 = (0x18 * extract<7:0>(v8697))
  t683 = (0x19 * extract<7:0>(v8697))
  t684 = (0x1a * extract<7:0>(v8697))
  t685 = (0x1b * extract<7:0>(v8697))
  t686 = (0x1c * extract<7:0>(v8697))
  t687 = (0x1d * extract<7:0>(v8697))
  t688 = (0x1e * extract<7:0>(v8697))
  t689 = (0x1f * extract<7:0>(v8697))
  t690 = (0x20 * extract<7:0>(v8697))
  t691 = (0x21 * extract<7:0>(v8697))
  t692 = (0x22 * extract<7:0>(v8697))
  t693 = (0x23 * extract<7:0>(v8697))
  t694 = (0x24 * extract<7:0>(v8697))
  t695 = (0x25 * extract<7:0>(v8697))
  t696 = (0x26 * extract<7:0>(v8697))
  t697 = (0x27 * extract<7:0>(v8697))
  t698 = (0x28 * extract<7:0>(v8697))
  t699 = (0x29 * extract<7:0>(v8697))
  t700 = (0x2a * extract<7:0>(v8697))
  t701 = (0x2b * extract<7:0>(v8697))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dbc093: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ab490f: mov rbp, rsp
    rbp = v2809;

    // 0x180ab4919: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ab4924: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ab4930: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180ab4938: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x180ab4960: mov r10, rsi
    r10 = v2887;

    // 0x180ab4997: mov rdx, rsi
    rdx = v2942;

    // 0x180ab49aa: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180ab49b9: imul rdi, rax
    rdi = v2962;

    // 0x180ab49bd: mov r10, rax
    r10 = v2990;

    // 0x180ab49c4: mov rdx, r8
    rdx = v2857;

    // 0x180ab49e1: add r8, qword ptr [r12 + 0xf0]
    r8 = t1;

    // 0x180ab49e9: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ab49f5: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ab4a01: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180ab4a1c: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180ab4a2b: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180ab4a3a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180ab4a46: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180ab4a55: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ab4a64: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180ab4a82: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x180ab4a91: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x180ab4aca: mov r13, r9
    r13 = v2859;

    // 0x180ab4ad1: mov rax, rsi
    rax = v2942;

    // 0x180ab4ae4: imul r9, r10
    r9 = v3275;

    // 0x180ab4aeb: mov r12, rdx
    r12 = v3009;

    // 0x180ab4af8: mov rax, r15
    rax = v3239;

    // 0x180ab4afb: xor rax, rdi
    rax = v3297;

    // 0x180ab4b02: mov rcx, rax
    rcx = v3308;

    // 0x180ab4b09: mov rdx, rax
    rdx = v3308;

    // 0x180ab4b1d: mov rbx, r15
    rbx = v3239;

    // 0x180ab4b20: xor rbx, r10
    rbx = v3337;

    // 0x180ab4b27: mov rcx, rbx
    rcx = v3348;

    // 0x180ab4b2e: mov r14, rbx
    r14 = v3348;

    // 0x180ab4b63: mov r9, r15
    r9 = v3239;

    // 0x180ab4b6a: xor r9, rax
    r9 = v3423;

    // 0x180ab4b71: mov rcx, r9
    rcx = v3445;

    // 0x180ab4b78: mov r10, r9
    r10 = v3445;

    // 0x180ab4bc7: or rcx, rbx
    rcx = v3416;

    // 0x180ab4bd7: xor r15, rbx
    r15 = v3559;

    // 0x180ab4bde: mov rcx, r15
    rcx = v3568;

    // 0x180ab4be5: mov rdi, r15
    rdi = v3568;

    // 0x180ab4c28: imul r10, rcx
    r10 = v3535;

    // 0x180ab4c2c: mov rsi, rcx
    rsi = v3644;

    // 0x180ab4c40: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2990;

    // 0x180ab4c44: imul r13, rdx
    r13 = v3676;

    // 0x180ab4c67: mov rax, r13
    rax = v3727;

    // 0x180ab4c86: or r13, rcx
    r13 = v3753;

    // 0x180ab4c8c: imul r9, rsi
    r9 = v3797;

    // 0x180ab4c97: mov r14, rsi
    r14 = v3809;

    // 0x180ab4ca0: imul r14, rdx
    r14 = v3821;

    // 0x180ab4cae: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2859;

    // 0x180ab4cc8: mov r12, rax
    r12 = v3862;

    // 0x180ab4cd5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3133;

    // 0x180ab4cd9: mov rsi, rdi
    rsi = v3874;

    // 0x180ab4cdc: xor rsi, rax
    rsi = t2;

    // 0x180ab4cdf: imul rsi, rax
    rsi = t3;

    // 0x180ab4ce3: mov rcx, rsi
    rcx = v3885;

    // 0x180ab4ce6: shr rcx, 0x3c
    rcx = t4;

    // 0x180ab4cea: mov r11, rsi
    r11 = v3885;

    // 0x180ab4ced: shr r11, 0x20
    r11 = t5;

    // 0x180ab4cf1: shr r11, cl
    r11 = t6;

    // 0x180ab4cfe: add rcx, r8
    rcx = t7;

    // 0x180ab4d05: xor r11, rsi
    r11 = t8;

    // 0x180ab4d08: imul r11, rax
    r11 = t9;

    // 0x180ab4d16: mov rsi, rdi
    rsi = v3874;

    // 0x180ab4d19: mov r10, rdi
    r10 = v3874;

    // 0x180ab4d1c: xor rsi, rax
    rsi = t10;

    // 0x180ab4d1f: imul rsi, rax
    rsi = t11;

    // 0x180ab4d23: mov rcx, rsi
    rcx = v3959;

    // 0x180ab4d26: shr rcx, 0x3c
    rcx = t12;

    // 0x180ab4d2a: mov r15, rsi
    r15 = v3959;

    // 0x180ab4d2d: shr r15, 0x20
    r15 = t13;

    // 0x180ab4d31: shr r15, cl
    r15 = t14;

    // 0x180ab4d3e: mov r8, r10
    r8 = v3950;

    // 0x180ab4d41: mov rbx, r10
    rbx = v3950;

    // 0x180ab4d44: xor r8, rdi
    r8 = t15;

    // 0x180ab4d47: imul r8, rdi
    r8 = t16;

    // 0x180ab4d4b: mov rcx, r8
    rcx = v4001;

    // 0x180ab4d4e: shr rcx, 0x3c
    rcx = t17;

    // 0x180ab4d52: mov r10, r8
    r10 = v4001;

    // 0x180ab4d55: shr r10, 0x20
    r10 = t18;

    // 0x180ab4d59: shr r10, cl
    r10 = t19;

    // 0x180ab4d5c: xor r15, rsi
    r15 = t20;

    // 0x180ab4d5f: imul r15, rax
    r15 = t21;

    // 0x180ab4d63: xor r10, r8
    r10 = t22;

    // 0x180ab4d66: imul r10, rdi
    r10 = t23;

    // 0x180ab4d70: imul r12, qword ptr [rbp - 0x10]
    r12 = v3870;

    // 0x180ab4d79: xor r15, r11
    r15 = t24;

    // 0x180ab4d8d: add r8, r15
    r8 = t25;

    // 0x180ab4d90: xor r10, r11
    r10 = t26;

    // 0x180ab4d9f: xor rsi, r10
    rsi = t27;

    // 0x180ab4da2: setne cl
    rcx = t28;

    // 0x180ab4db6: mov r10, rbx
    r10 = v3992;

    // 0x180ab4db9: xor r10, rdi
    r10 = t29;

    // 0x180ab4dbc: imul r10, rdi
    r10 = t30;

    // 0x180ab4dc0: mov rcx, r10
    rcx = v4159;

    // 0x180ab4dc3: shr rcx, 0x3c
    rcx = t31;

    // 0x180ab4dc7: mov r15, r10
    r15 = v4159;

    // 0x180ab4dca: shr r15, 0x20
    r15 = t32;

    // 0x180ab4dce: shr r15, cl
    r15 = t33;

    // 0x180ab4dd1: xor r15, r10
    r15 = t34;

    // 0x180ab4dd4: imul r15, rdi
    r15 = t35;

    // 0x180ab4dd8: xor r15, r11
    r15 = t36;

    // 0x180ab4de7: xor rcx, r15
    rcx = t37;

    // 0x180ab4dea: setne dil
    rdi = t38;

    // 0x180ab4df8: or rcx, rsi
    rcx = t39;

    // 0x180ab4dfb: sete r10b
    r10 = t40;

    // 0x180ab4e09: mov rdi, rbx
    rdi = v3992;

    // 0x180ab4e0c: xor rdi, rsi
    rdi = t41;

    // 0x180ab4e0f: imul rdi, rsi
    rdi = t42;

    // 0x180ab4e13: mov rcx, rdi
    rcx = v4262;

    // 0x180ab4e16: shr rcx, 0x3c
    rcx = t43;

    // 0x180ab4e1a: mov r15, rdi
    r15 = v4262;

    // 0x180ab4e1d: shr r15, 0x20
    r15 = t44;

    // 0x180ab4e21: shr r15, cl
    r15 = t45;

    // 0x180ab4e24: xor r15, rdi
    r15 = t46;

    // 0x180ab4e27: imul r15, rsi
    r15 = t47;

    // 0x180ab4e2b: xor r15, r11
    r15 = t48;

    // 0x180ab4e41: setne dil
    rdi = t49;

    // 0x180ab4e51: sete cl
    rcx = t50;

    // 0x180ab4e54: and ecx, r10d
    rcx = t51;

    // 0x180ab4e5e: imul r8, rcx
    r8 = t52;

    // 0x180ab4e80: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3211;

    // 0x180ab4e87: mov r10, r12
    r10 = v4389;

    // 0x180ab4e91: mov rcx, r10
    rcx = v4400;

    // 0x180ab4e98: mov r11, r10
    r11 = v4400;

    // 0x180ab4eb7: mov rsi, r12
    rsi = v4389;

    // 0x180ab4ec1: mov rcx, rsi
    rcx = v4455;

    // 0x180ab4ec8: mov rdi, rsi
    rdi = v4455;

    // 0x180ab4ef3: mov rdi, r12
    rdi = v4389;

    // 0x180ab4efd: mov rcx, rdi
    rcx = v4522;

    // 0x180ab4f04: mov r10, rdi
    r10 = v4522;

    // 0x180ab4f38: sub rax, r8
    rax = t53;

    // 0x180ab4f3b: imul rax, rdi
    rax = v4600;

    // 0x180ab4f50: mov r10, r12
    r10 = v4389;

    // 0x180ab4f5a: mov rcx, r10
    rcx = v4632;

    // 0x180ab4f61: mov r14, r10
    r14 = v4632;

    // 0x180ab4f8b: mov r14, rsi
    r14 = v4703;

    // 0x180ab4f98: mov rdi, r12
    rdi = v4389;

    // 0x180ab4fa2: mov rcx, rdi
    rcx = v4718;

    // 0x180ab4fa9: mov r10, rdi
    r10 = v4718;

    // 0x180ab4fb0: shr r10, cl
    r10 = v4733;

    // 0x180ab4fcf: add rax, r8
    rax = t54;

    // 0x180ab4fd2: mov rcx, r10
    rcx = v4778;

    // 0x180ab4fd5: sub rcx, rax
    rcx = t55;

    // 0x180ab4fe2: add r13, rcx
    r13 = t56;

    // 0x180ab4fe9: add r13, rax
    r13 = v4796;

    // 0x180ab4ff6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3239;

    // 0x180ab4ffa: xor rdi, rax
    rdi = v4836;

    // 0x180ab5001: mov rcx, rdi
    rcx = v4847;

    // 0x180ab5008: mov rsi, rdi
    rsi = v4847;

    // 0x180ab500b: mov r8, rdi
    r8 = v4847;

    // 0x180ab5015: mov r15, rdx
    r15 = v3835;

    // 0x180ab5020: mov r11, qword ptr [rbp - 0x30]
    r11 = v3644;

    // 0x180ab504b: sub rcx, r13
    rcx = t57;

    // 0x180ab504e: imul rcx, rax
    rcx = v4955;

    // 0x180ab5052: mov rdx, rsi
    rdx = v4922;

    // 0x180ab5055: sub rdx, r13
    rdx = t58;

    // 0x180ab5058: sub rdx, rcx
    rdx = t59;

    // 0x180ab505b: mov rbx, rcx
    rbx = v4963;

    // 0x180ab506c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3159;

    // 0x180ab5073: mov r9, r10
    r9 = v5000;

    // 0x180ab5076: xor r9, rsi
    r9 = v4998;

    // 0x180ab507d: mov rcx, r9
    rcx = v5011;

    // 0x180ab5084: mov r8, r9
    r8 = v5011;

    // 0x180ab508b: shr r8, cl
    r8 = v5026;

    // 0x180ab5098: add rdi, rdx
    rdi = t60;

    // 0x180ab50ac: mov rsi, r10
    rsi = v5000;

    // 0x180ab50af: xor rsi, rdx
    rsi = v5061;

    // 0x180ab50b6: mov rcx, rsi
    rcx = v5072;

    // 0x180ab50bd: mov r9, rsi
    r9 = v5072;

    // 0x180ab50de: mov rdx, r10
    rdx = v5000;

    // 0x180ab50eb: xor rdx, rax
    rdx = v5130;

    // 0x180ab50f2: mov rcx, rdx
    rcx = v5139;

    // 0x180ab50f9: mov r9, rdx
    r9 = v5139;

    // 0x180ab511a: imul rdi, r11
    rdi = v5042;

    // 0x180ab5121: mov rax, qword ptr [rbp - 0x10]
    rax = v2887;

    // 0x180ab5128: lea rdx, [rbx + rdi]
    rdx = t61;

    // 0x180ab512c: add rdx, r13
    rdx = t62;

    // 0x180ab5139: sub r11, rdx
    r11 = t63;

    // 0x180ab5144: imul r11, r9
    r11 = v5222;

    // 0x180ab5159: mov r15, r10
    r15 = v5000;

    // 0x180ab515c: xor r10, r9
    r10 = v5256;

    // 0x180ab5163: mov rcx, r10
    rcx = v5267;

    // 0x180ab516a: mov r14, r10
    r14 = v5267;

    // 0x180ab5174: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3916;

    // 0x180ab517f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4069;

    // 0x180ab51b2: mov r14, r9
    r14 = v5354;

    // 0x180ab51bf: mov r9, r15
    r9 = v5258;

    // 0x180ab51c2: xor r9, rsi
    r9 = v5363;

    // 0x180ab51c9: mov rcx, r9
    rcx = v5374;

    // 0x180ab51d0: mov r10, r9
    r10 = v5374;

    // 0x180ab51eb: mov rcx, r10
    rcx = v5414;

    // 0x180ab51ee: sub rcx, r13
    rcx = t64;

    // 0x180ab51f1: sub rcx, qword ptr [rbp - 0x68]
    rcx = t65;

    // 0x180ab51f5: sub rcx, rdi
    rcx = t66;

    // 0x180ab51f8: sub rcx, r11
    rcx = t67;

    // 0x180ab5205: add rax, rcx
    rax = t68;

    // 0x180ab5208: add rdx, qword ptr [rbp - 0xa8]
    rdx = t69;

    // 0x180ab520f: add rdx, r11
    rdx = t70;

    // 0x180ab521c: add rcx, rdx
    rcx = t71;

    // 0x180ab5227: add rcx, rax
    rcx = v5494;

    // 0x180ab5238: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3055;

    // 0x180ab5250: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2859;

    // 0x180ab525c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2844;

    // 0x180ab5263: mov r13, r10
    r13 = v5573;

    // 0x180ab5266: shr r13, cl
    r13 = v5575;

    // 0x180ab5269: mov rcx, r13
    rcx = v5577;

    // 0x180ab526c: mov r8, qword ptr [rbp - 0x88]
    r8 = v4346;

    // 0x180ab5273: imul rcx, r8
    rcx = t72;

    // 0x180ab5281: imul r12, rcx
    r12 = t73;

    // 0x180ab5285: mov rdx, rcx
    rdx = v5588;

    // 0x180ab528f: sub r12, r13
    r12 = t74;

    // 0x180ab5292: add rax, r12
    rax = t75;

    // 0x180ab5295: mov r11, qword ptr [rbp - 0x20]
    r11 = v4580;

    // 0x180ab5299: imul rax, r11
    rax = v5619;

    // 0x180ab52ad: add rcx, r12
    rcx = t76;

    // 0x180ab52b0: sub rcx, rax
    rcx = t77;

    // 0x180ab52bd: add rsi, rcx
    rsi = t78;

    // 0x180ab52ca: imul rcx, rdx
    rcx = t79;

    // 0x180ab52ce: add rcx, r13
    rcx = t80;

    // 0x180ab52d1: add rcx, rax
    rcx = t81;

    // 0x180ab52d4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3727;

    // 0x180ab52d8: add rdx, r12
    rdx = v5611;

    // 0x180ab52db: sub rdx, rax
    rdx = t82;

    // 0x180ab52de: add r12, r10
    r12 = t83;

    // 0x180ab52e1: sub r12, rax
    r12 = t84;

    // 0x180ab52e4: mov r10, qword ptr [rbp - 0x80]
    r10 = v4749;

    // 0x180ab52ec: add rcx, rsi
    rcx = v5690;

    // 0x180ab52ef: mov rax, rdx
    rax = v5708;

    // 0x180ab52f2: sub rax, rsi
    rax = v5746;

    // 0x180ab52f5: sub r12, rsi
    r12 = v5724;

    // 0x180ab52f8: mov rdx, qword ptr [rbp - 8]
    rdx = v4940;

    // 0x180ab52fc: imul rax, rdx
    rax = v5748;

    // 0x180ab5300: add rcx, rax
    rcx = t85;

    // 0x180ab5303: sub r12, rax
    r12 = t86;

    // 0x180ab5306: mov rax, qword ptr [rbp - 0x30]
    rax = v4893;

    // 0x180ab5312: or rax, r14
    rax = v5788;

    // 0x180ab5315: imul r12, rax
    r12 = v5778;

    // 0x180ab5319: add r12, rcx
    r12 = t87;

    // 0x180ab535b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3146;

    // 0x180ab5362: xor rcx, r15
    rcx = t88;

    // 0x180ab5365: mov r9, qword ptr [rbp - 0x48]
    r9 = v2970;

    // 0x180ab5369: sub r9, rcx
    r9 = t89;

    // 0x180ab536c: or r10, r11
    r10 = v5627;

    // 0x180ab536f: mov rsi, r10
    rsi = v5901;

    // 0x180ab5372: mov rbx, r10
    rbx = v5901;

    // 0x180ab5379: or rsi, r8
    rsi = t90;

    // 0x180ab537c: imul rsi, r9
    rsi = t91;

    // 0x180ab5380: mov r8, r9
    r8 = v5893;

    // 0x180ab5383: mov rdi, r14
    rdi = v5863;

    // 0x180ab5386: sub rdi, rcx
    rdi = t92;

    // 0x180ab5389: add rcx, rsi
    rcx = t93;

    // 0x180ab538c: sub rdi, rsi
    rdi = t94;

    // 0x180ab538f: sub r8, rsi
    r8 = t95;

    // 0x180ab5392: imul rdi, rdx
    rdi = v5954;

    // 0x180ab5396: mov r11, rdx
    r11 = v5764;

    // 0x180ab5399: add rcx, rdi
    rcx = t96;

    // 0x180ab539c: mov rdx, r8
    rdx = v5962;

    // 0x180ab539f: sub rdx, rdi
    rdx = t97;

    // 0x180ab53a2: imul rdx, rax
    rdx = v5986;

    // 0x180ab53a6: add rdx, rcx
    rdx = t98;

    // 0x180ab53b7: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3627;

    // 0x180ab53be: mov rcx, r9
    rcx = v6019;

    // 0x180ab53c4: add rcx, rcx
    rcx = v6023;

    // 0x180ab53c7: add r14, r9
    r14 = v6017;

    // 0x180ab53ca: mov r10, r14
    r10 = v6038;

    // 0x180ab53cd: sub r14, rcx
    r14 = v6038;

    // 0x180ab53d0: mov rdi, r9
    rdi = v6019;

    // 0x180ab53e6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3133;

    // 0x180ab53ea: mov rax, qword ptr [rbp - 0x108]
    rax = v3068;

    // 0x180ab53f1: sub rax, rdx
    rax = t99;

    // 0x180ab53f4: mov rcx, rbx
    rcx = v5910;

    // 0x180ab53f7: imul rcx, rax
    rcx = v6085;

    // 0x180ab53fb: mov r8, r9
    r8 = v6019;

    // 0x180ab542d: lea r9, [rcx + rdx]
    r9 = t100;

    // 0x180ab5431: sub r14, r9
    r14 = t101;

    // 0x180ab5434: add r14, r8
    r14 = t102;

    // 0x180ab5437: imul r14, r11
    r14 = v6195;

    // 0x180ab543b: add rcx, r14
    rcx = t103;

    // 0x180ab543e: sub rax, rcx
    rax = t104;

    // 0x180ab544b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2859;

    // 0x180ab545f: mov rdi, rax
    rdi = v6215;

    // 0x180ab5462: imul rdi, qword ptr [rbp - 0x30]
    rdi = v6244;

    // 0x180ab5467: xor rcx, r15
    rcx = t105;

    // 0x180ab546a: sub rcx, r9
    rcx = t106;

    // 0x180ab546d: sub rcx, rdi
    rcx = t107;

    // 0x180ab5470: sub rcx, r14
    rcx = t108;

    // 0x180ab5473: add r14, r9
    r14 = t109;

    // 0x180ab5476: sub rax, rdi
    rax = t110;

    // 0x180ab5479: add r14, rdi
    r14 = t111;

    // 0x180ab547c: mov r10, qword ptr [rbp - 0x28]
    r10 = v5230;

    // 0x180ab5480: imul rcx, r10
    rcx = v6273;

    // 0x180ab5484: sub rax, rcx
    rax = t112;

    // 0x180ab5487: add r14, rcx
    r14 = t113;

    // 0x180ab548a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5361;

    // 0x180ab5492: add r14, rax
    r14 = v6319;

    // 0x180ab549f: mov rax, qword ptr [rbp - 0xe8]
    rax = v5588;

    // 0x180ab54a6: imul rdi, rax
    rdi = t114;

    // 0x180ab54b4: imul r8, rax
    r8 = t115;

    // 0x180ab54b8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3081;

    // 0x180ab54bc: mov rdx, rsi
    rdx = v6355;

    // 0x180ab54bf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3211;

    // 0x180ab54c6: sub rdx, rcx
    rdx = t116;

    // 0x180ab54c9: mov rax, qword ptr [rbp - 0x98]
    rax = v3224;

    // 0x180ab54e1: add rdx, rcx
    rdx = v6359;

    // 0x180ab54e4: add rdi, r13
    rdi = t117;

    // 0x180ab54e7: sub r8, r13
    r8 = t118;

    // 0x180ab5509: add rax, r8
    rax = t119;

    // 0x180ab550c: mov r11, qword ptr [rbp - 0x20]
    r11 = v4580;

    // 0x180ab5510: imul rax, r11
    rax = v6447;

    // 0x180ab5514: add rdx, r8
    rdx = t120;

    // 0x180ab5517: sub rdx, rax
    rdx = t121;

    // 0x180ab551a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4749;

    // 0x180ab5522: add r9, r8
    r9 = t122;

    // 0x180ab5525: sub r9, rax
    r9 = t123;

    // 0x180ab5528: sub r9, rdx
    r9 = v6491;

    // 0x180ab5535: add rcx, r9
    rcx = t124;

    // 0x180ab5538: add rsi, r8
    rsi = t125;

    // 0x180ab553b: add r8, qword ptr [rbp - 0x38]
    r8 = t126;

    // 0x180ab553f: add rdi, rax
    rdi = t127;

    // 0x180ab5542: sub rsi, rax
    rsi = t128;

    // 0x180ab5545: sub r8, rax
    r8 = t129;

    // 0x180ab5548: add rdi, rdx
    rdi = v6533;

    // 0x180ab554b: sub rsi, rdx
    rsi = v6541;

    // 0x180ab554e: mov rax, rsi
    rax = v6565;

    // 0x180ab5551: sub r8, rdx
    r8 = v6549;

    // 0x180ab5554: mov rsi, qword ptr [rbp - 8]
    rsi = v4940;

    // 0x180ab5558: imul rcx, rsi
    rcx = v6509;

    // 0x180ab555c: add rdi, rcx
    rdi = t130;

    // 0x180ab555f: mov rdx, rax
    rdx = v6573;

    // 0x180ab5562: sub rdx, rcx
    rdx = t131;

    // 0x180ab5565: sub r8, rcx
    r8 = t132;

    // 0x180ab5568: mov rax, rdx
    rax = v6599;

    // 0x180ab556b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4893;

    // 0x180ab556f: imul rax, rcx
    rax = v6615;

    // 0x180ab5573: add rdi, rax
    rdi = t133;

    // 0x180ab5576: sub r8, rax
    r8 = t134;

    // 0x180ab5579: sub rdx, rax
    rdx = t135;

    // 0x180ab557c: imul r8, r10
    r8 = v6631;

    // 0x180ab5580: add rdi, r8
    rdi = t136;

    // 0x180ab5583: sub rdx, r8
    rdx = t137;

    // 0x180ab558a: add rdx, rdi
    rdx = v6651;

    // 0x180ab5591: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4135;

    // 0x180ab5598: or rdx, qword ptr [rbp - 0xf8]
    rdx = t138;

    // 0x180ab559f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4328;

    // 0x180ab55a6: or rdi, rdx
    rdi = t139;

    // 0x180ab55b0: mov r8, r10
    r8 = v6305;

    // 0x180ab55b9: mov rdx, rcx
    rdx = v6617;

    // 0x180ab55bc: or rdx, rbx
    rdx = v6735;

    // 0x180ab55c3: or rdi, r8
    rdi = t140;

    // 0x180ab55c6: or rdi, rdx
    rdi = t141;

    // 0x180ab55c9: mov rcx, rdi
    rcx = v6762;

    // 0x180ab55cc: or rcx, r15
    rcx = v6769;

    // 0x180ab55dd: imul rax, rcx
    rax = t142;

    // 0x180ab55eb: add r9, rax
    r9 = t143;

    // 0x180ab5604: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3107;

    // 0x180ab560b: imul rcx, rsi
    rcx = t144;

    // 0x180ab560f: imul rdi, rsi
    rdi = t145;

    // 0x180ab561d: imul rdx, rdi
    rdx = t146;

    // 0x180ab5621: add rdx, rcx
    rdx = t147;

    // 0x180ab562e: imul rcx, rsi
    rcx = t148;

    // 0x180ab5632: imul rdi, rax
    rdi = t149;

    // 0x180ab5636: add rdi, rcx
    rdi = t150;

    // 0x180ab563d: add rdi, rdx
    rdi = v6829;

    // 0x180ab5645: mov rax, qword ptr [rbp - 0xc0]
    rax = v2844;

    // 0x180ab564c: mov r15d, eax
    r15 = t151;

    // 0x180ab564f: and r15d, esi
    r15 = t152;

    // 0x180ab5652: mov rcx, rax
    rcx = v6869;

    // 0x180ab5655: mov r13, rax
    r13 = v6869;

    // 0x180ab5658: shr rcx, 0x1f
    rcx = t153;

    // 0x180ab5662: mov ebx, ecx
    rbx = t154;

    // 0x180ab5664: or ebx, r10d
    rbx = t155;

    // 0x180ab5667: dec eax
    rax = t156;

    // 0x180ab5669: and eax, esi
    rax = t157;

    // 0x180ab566f: setne dl
    rdx = t158;

    // 0x180ab5678: seta r11b
    r11 = t159;

    // 0x180ab567c: add ecx, edx
    rcx = t160;

    // 0x180ab567e: lea eax, [rcx + r10]
    rax = t161;

    // 0x180ab5682: mov r15d, eax
    r15 = t161;

    // 0x180ab5685: and r15d, esi
    r15 = t162;

    // 0x180ab5688: sub eax, ebx
    rax = t163;

    // 0x180ab568a: sub eax, r11d
    rax = t164;

    // 0x180ab568d: and esi, eax
    rsi = t165;

    // 0x180ab568f: shl rax, 0x1f
    rax = t166;

    // 0x180ab5693: and r13d, 0x7fffffff
    r13 = t167;

    // 0x180ab569a: or r13, rax
    r13 = t168;

    // 0x180ab56a3: sete al
    rax = t169;

    // 0x180ab56a6: and dl, al
    rdx = t170;

    // 0x180ab56ab: setb al
    rax = t171;

    // 0x180ab56ae: or al, dl
    rax = t172;

    // 0x180ab56b3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5517;

    // 0x180ab56b7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x180ab56c5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5998;

    // 0x180ab56d1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6671;

    // 0x180ab56ea: mov r9, rdx
    r9 = v7069;

    // 0x180ab56ed: seta cl
    rcx = t173;

    // 0x180ab56f0: add ebx, r11d
    rbx = t174;

    // 0x180ab56f3: neg ebx
    rbx = t175;

    // 0x180ab56fb: sete dl
    rdx = t176;

    // 0x180ab56fe: and r11b, dl
    r11 = t177;

    // 0x180ab5701: or r11b, cl
    r11 = t178;

    // 0x180ab5704: sub al, r11b
    rax = t179;

    // 0x180ab5711: and rcx, r13
    rcx = t180;

    // 0x180ab5714: movzx eax, al
    rax = t181;

    // 0x180ab5717: shl rax, 0x3e
    rax = t182;

    // 0x180ab571b: or rcx, rax
    rcx = t183;

    // 0x180ab571e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4346;

    // 0x180ab5725: mov rax, rdi
    rax = v7232;

    // 0x180ab5728: imul rax, rcx
    rax = t184;

    // 0x180ab5736: imul rdx, rax
    rdx = t185;

    // 0x180ab573a: add rdx, rcx
    rdx = t186;

    // 0x180ab573d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3120;

    // 0x180ab5744: sub rsi, rcx
    rsi = t187;

    // 0x180ab5751: imul rcx, rax
    rcx = t188;

    // 0x180ab5755: add rcx, rsi
    rcx = t189;

    // 0x180ab5758: mov r13, qword ptr [rbp - 0x10]
    r13 = v5361;

    // 0x180ab575c: or r8, r13
    r8 = v6728;

    // 0x180ab5763: imul rcx, r8
    rcx = v7270;

    // 0x180ab5767: add rcx, rdx
    rcx = t190;

    // 0x180ab577f: mov rdx, rdi
    rdx = v7232;

    // 0x180ab5782: mov r9, rdi
    r9 = v7232;

    // 0x180ab5785: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3133;

    // 0x180ab5789: imul rdx, rcx
    rdx = t191;

    // 0x180ab5797: imul r12, rdx
    r12 = t192;

    // 0x180ab57a5: imul r8, rdx
    r8 = t193;

    // 0x180ab57b6: mov rax, r8
    rax = v7344;

    // 0x180ab57b9: sub rax, rcx
    rax = t194;

    // 0x180ab57bc: add rdx, rax
    rdx = t195;

    // 0x180ab57bf: add r12, rcx
    r12 = t196;

    // 0x180ab57c2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4580;

    // 0x180ab57c6: imul rdx, rdi
    rdx = v7368;

    // 0x180ab57ca: add r12, rdx
    r12 = t197;

    // 0x180ab57cd: sub r8, rdx
    r8 = t198;

    // 0x180ab57d0: mov r10, r8
    r10 = v7398;

    // 0x180ab57d3: sub r10, rcx
    r10 = t199;

    // 0x180ab57d6: add r10, qword ptr [rbp - 0xf0]
    r10 = t200;

    // 0x180ab57e7: imul rsi, rcx
    rsi = t201;

    // 0x180ab57f5: mov rax, qword ptr [rbp - 0x130]
    rax = v4084;

    // 0x180ab57fc: sub rdx, rax
    rdx = t202;

    // 0x180ab57ff: mov rcx, rdi
    rcx = v7384;

    // 0x180ab5802: imul rdx, rdi
    rdx = v7434;

    // 0x180ab5806: add rdx, rax
    rdx = t203;

    // 0x180ab5813: imul r15, r9
    r15 = t204;

    // 0x180ab5817: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x180ab581e: add rax, rdx
    rax = t205;

    // 0x180ab5833: sub rdi, rax
    rdi = t206;

    // 0x180ab5836: mov r9, qword ptr [rbp - 0x80]
    r9 = v4749;

    // 0x180ab5848: add rax, r15
    rax = t207;

    // 0x180ab584b: imul rax, rcx
    rax = v7512;

    // 0x180ab5853: sub r15, rax
    r15 = t208;

    // 0x180ab5860: add r11, r15
    r11 = t209;

    // 0x180ab586f: add rsi, r8
    rsi = t210;

    // 0x180ab5872: sub r10, r9
    r10 = v7416;

    // 0x180ab5875: imul r10, qword ptr [rbp - 8]
    r10 = v7580;

    // 0x180ab587a: lea r14, [r9 + r10]
    r14 = v7588;

    // 0x180ab587e: add r12, r14
    r12 = t211;

    // 0x180ab5881: sub r8, r14
    r8 = t212;

    // 0x180ab5884: imul r8, qword ptr [rbp - 0x70]
    r8 = v7602;

    // 0x180ab5889: sub rsi, r9
    rsi = v7572;

    // 0x180ab588c: sub rsi, r10
    rsi = t213;

    // 0x180ab588f: add r12, r8
    r12 = t214;

    // 0x180ab5892: sub rsi, r8
    rsi = t215;

    // 0x180ab5899: add rsi, r12
    rsi = v7630;

    // 0x180ab589c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x180ab58aa: mov rax, qword ptr [rbp - 0x90]
    rax = v6701;

    // 0x180ab58b1: or rax, qword ptr [rbp - 0x68]
    rax = t216;

    // 0x180ab58c3: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3146;

    // 0x180ab58ca: imul rsi, r13
    rsi = t217;

    // 0x180ab58ce: imul rax, r13
    rax = t218;

    // 0x180ab58dc: mov r14, rax
    r14 = v7690;

    // 0x180ab58df: imul r14, r8
    r14 = t219;

    // 0x180ab58e3: add r14, rsi
    r14 = t220;

    // 0x180ab58ea: imul r9, r13
    r9 = t221;

    // 0x180ab58ee: add r9, qword ptr [rbp - 0xb8]
    r9 = v7712;

    // 0x180ab58f5: imul rax, r10
    rax = t222;

    // 0x180ab58f9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4922;

    // 0x180ab58fd: sub rcx, rdx
    rcx = t223;

    // 0x180ab5900: sub rcx, rdi
    rcx = v7730;

    // 0x180ab590d: add r10, rcx
    r10 = t224;

    // 0x180ab5910: mov r12, qword ptr [rbp - 0x30]
    r12 = v4893;

    // 0x180ab5914: imul r10, r12
    r10 = v7748;

    // 0x180ab5918: sub r15, r11
    r15 = v7535;

    // 0x180ab5925: add rbx, r15
    rbx = t225;

    // 0x180ab5928: mov rcx, qword ptr [rbp - 8]
    rcx = v4940;

    // 0x180ab592c: imul rbx, rcx
    rbx = v7772;

    // 0x180ab5930: sub r15, rbx
    r15 = t226;

    // 0x180ab593d: add r11, r15
    r11 = t227;

    // 0x180ab5940: imul r11, r12
    r11 = v7796;

    // 0x180ab5944: or r12, rcx
    r12 = v7756;

    // 0x180ab5947: add r9, rax
    r9 = t228;

    // 0x180ab594a: imul r9, r12
    r9 = v7815;

    // 0x180ab594e: imul r8, r13
    r8 = t229;

    // 0x180ab595c: imul r12, r13
    r12 = t230;

    // 0x180ab5960: sub rax, r9
    rax = t231;

    // 0x180ab5963: add r8, rax
    r8 = t232;

    // 0x180ab5966: add r12, rax
    r12 = t233;

    // 0x180ab5969: add r9, r14
    r9 = t234;

    // 0x180ab596c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5230;

    // 0x180ab5970: imul r8, rdx
    r8 = v7845;

    // 0x180ab5974: sub r12, r8
    r12 = t235;

    // 0x180ab5977: add r9, r8
    r9 = t236;

    // 0x180ab597a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5361;

    // 0x180ab5982: add r9, r12
    r9 = v7883;

    // 0x180ab5985: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2673;

    // 0x180ab599d: mov r9, qword ptr [rbp - 0x88]
    r9 = v4346;

    // 0x180ab59a4: imul r8, r9
    r8 = t237;

    // 0x180ab59a8: mov rax, qword ptr [rbp - 0xd8]
    rax = v3159;

    // 0x180ab59cf: add r14, rax
    r14 = v7926;

    // 0x180ab59d2: mov r9, r12
    r9 = v7940;

    // 0x180ab59d5: sub r9, rax
    r9 = v7952;

    // 0x180ab59d8: mov r13, qword ptr [rbp - 0x140]
    r13 = v3198;

    // 0x180ab59ea: add rax, r13
    rax = v7962;

    // 0x180ab59fb: add r9, r13
    r9 = v7986;

    // 0x180ab59fe: imul r9, qword ptr [rbp - 0x20]
    r9 = v7990;

    // 0x180ab5a03: mov rax, qword ptr [rbp - 8]
    rax = v4940;

    // 0x180ab5a07: or rax, rdx
    rax = v8002;

    // 0x180ab5a0a: or rax, rcx
    rax = v8004;

    // 0x180ab5a0d: mov r13, rcx
    r13 = v7891;

    // 0x180ab5a10: or rax, qword ptr [rbp - 0x38]
    rax = v8011;

    // 0x180ab5a14: add r14, r9
    r14 = v7998;

    // 0x180ab5a1a: imul r12, rax
    r12 = v8035;

    // 0x180ab5a32: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6771;

    // 0x180ab5a36: imul rax, rcx
    rax = t238;

    // 0x180ab5a44: add r9, rax
    r9 = t239;

    // 0x180ab5a47: imul r9, qword ptr [rbp - 0x148]
    r9 = t240;

    // 0x180ab5a60: imul rax, rcx
    rax = t241;

    // 0x180ab5a6e: add r9, rax
    r9 = t242;

    // 0x180ab5a80: mov rax, qword ptr [rbp - 0x110]
    rax = v5414;

    // 0x180ab5a87: sub rax, qword ptr [rbp - 0x40]
    rax = t243;

    // 0x180ab5a8b: sub rax, rdi
    rax = v8132;

    // 0x180ab5a8e: sub rax, r10
    rax = t244;

    // 0x180ab5a91: mov rcx, rax
    rcx = v8148;

    // 0x180ab5a9e: add rax, rcx
    rax = t245;

    // 0x180ab5aa1: add rdi, qword ptr [rbp - 0x50]
    rdi = v7464;

    // 0x180ab5aa5: add rdi, r10
    rdi = t246;

    // 0x180ab5ab2: add r9, rdi
    r9 = t247;

    // 0x180ab5ab9: add r9, rax
    r9 = v8186;

    // 0x180ab5b04: sub r15, r11
    r15 = t248;

    // 0x180ab5b11: add rax, r15
    rax = t249;

    // 0x180ab5b14: imul rax, qword ptr [rbp - 0x28]
    rax = v8282;

    // 0x180ab5b19: sub r15, rax
    r15 = t250;

    // 0x180ab5b26: add rcx, r15
    rcx = t251;

    // 0x180ab5b2d: add r8, qword ptr [rbp - 0xd0]
    r8 = t252;

    // 0x180ab5b34: add r8, qword ptr [rbp - 0x18]
    r8 = t253;

    // 0x180ab5b38: add r8, qword ptr [rbp - 0x48]
    r8 = v8324;

    // 0x180ab5b3c: add r8, rbx
    r8 = t254;

    // 0x180ab5b3f: add r8, r11
    r8 = t255;

    // 0x180ab5b42: add r8, rax
    r8 = t256;

    // 0x180ab5b45: add r8, rcx
    r8 = v8356;

    // 0x180ab5b52: add rax, r8
    rax = t257;

    // 0x180ab5b55: add rax, qword ptr [rbp - 0x60]
    rax = t258;

    // 0x180ab5b59: mov r12, rsi
    r12 = v7905;

    // 0x180ab5b63: pop rbp
    rbp = v2057;

    // 0x18040937c: mov rsp, r12
    rsp = v8390;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5817;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7093;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6333;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7117;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6805;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6859;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7298;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7650;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7897;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8047;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8084;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8115;

    // 0x1801987f6: mov rdi, rcx
    rdi = v8432;

    // 0x180198803: mov r8, rcx
    r8 = v8432;

    // 0x180198806: imul r8, rax
    r8 = t259;

    // 0x18019880a: mov r14, r8
    r14 = v8570;

    // 0x18019880d: shr r14, 0x20
    r14 = t260;

    // 0x180198811: mov rcx, r8
    rcx = v8570;

    // 0x180198814: shr rcx, 0x3c
    rcx = t261;

    // 0x180198818: shr r14, cl
    r14 = t262;

    // 0x18019881b: mov rsi, rdx
    rsi = v8434;

    // 0x18019881e: xor r14, r8
    r14 = t263;

    // 0x180198821: imul r14, rax
    r14 = t264;

    // 0x180198825: xor r14, rdi
    r14 = t265;

    // 0x180198832: imul rax, r14
    rax = t266;

    // 0x18019883d: neg rax
    rax = t267;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t268;

    // 0x180198859: neg rax
    rax = t269;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t270;

    // 0x180198875: neg rax
    rax = t271;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t272;

    // 0x180198894: xor r8, rdi
    r8 = t273;

    // 0x180198897: xor r8, rax
    r8 = t274;

    // 0x1801988a4: imul rax, r14
    rax = t275;

    // 0x1801988af: sub r9, rax
    r9 = t276;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee7f = t284;
    *(uint8_t*)0x7fff001fee7e = t285;
    *(uint8_t*)0x7fff001fee7d = t286;
    *(uint8_t*)0x7fff001fee7c = t287;
    *(uint8_t*)0x7fff001fee7b = t288;
    *(uint8_t*)0x7fff001fee7a = t289;
    *(uint8_t*)0x7fff001fee79 = t290;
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
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee26 = t292;
    *(uint8_t*)0x7fff001fee25 = t293;
    *(uint8_t*)0x7fff001fee24 = t294;
    *(uint8_t*)0x7fff001fee23 = t295;
    *(uint8_t*)0x7fff001fee22 = t296;
    *(uint8_t*)0x7fff001fee21 = t297;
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
    *(uint8_t*)0x7fff001feebf = t298;
    *(uint8_t*)0x7fff001feebe = t299;
    *(uint8_t*)0x7fff001feebd = t300;
    *(uint8_t*)0x7fff001feebc = t301;
    *(uint8_t*)0x7fff001feebb = t302;
    *(uint8_t*)0x7fff001feeba = t303;
    *(uint8_t*)0x7fff001feeb9 = t304;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t305;
    *(uint8_t*)0x7fff001feec6 = t306;
    *(uint8_t*)0x7fff001feec5 = t307;
    *(uint8_t*)0x7fff001feec4 = t308;
    *(uint8_t*)0x7fff001feec3 = t309;
    *(uint8_t*)0x7fff001feec2 = t310;
    *(uint8_t*)0x7fff001feec1 = t311;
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
    *(uint8_t*)0x7fff001feee7 = t312;
    *(uint8_t*)0x7fff001feee6 = t313;
    *(uint8_t*)0x7fff001feee5 = t314;
    *(uint8_t*)0x7fff001feee4 = t315;
    *(uint8_t*)0x7fff001feee3 = t316;
    *(uint8_t*)0x7fff001feee2 = t317;
    *(uint8_t*)0x7fff001feee1 = t318;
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
    *(uint8_t*)0x7fff001feeff = t319;
    *(uint8_t*)0x7fff001feefe = t320;
    *(uint8_t*)0x7fff001feefd = t321;
    *(uint8_t*)0x7fff001feefc = t322;
    *(uint8_t*)0x7fff001feefb = t323;
    *(uint8_t*)0x7fff001feefa = t324;
    *(uint8_t*)0x7fff001feef9 = t325;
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
    *(uint8_t*)0x7fff001fef0f = t326;
    *(uint8_t*)0x7fff001fef0e = t327;
    *(uint8_t*)0x7fff001fef0d = t328;
    *(uint8_t*)0x7fff001fef0c = t329;
    *(uint8_t*)0x7fff001fef0b = t330;
    *(uint8_t*)0x7fff001fef0a = t331;
    *(uint8_t*)0x7fff001fef09 = t332;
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
    *(uint8_t*)0x7fff001fef37 = t333;
    *(uint8_t*)0x7fff001fef36 = t334;
    *(uint8_t*)0x7fff001fef35 = t335;
    *(uint8_t*)0x7fff001fef34 = t336;
    *(uint8_t*)0x7fff001fef33 = t337;
    *(uint8_t*)0x7fff001fef32 = t338;
    *(uint8_t*)0x7fff001fef31 = t339;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef7f = t347;
    *(uint8_t*)0x7fff001fef7e = t348;
    *(uint8_t*)0x7fff001fef7d = t349;
    *(uint8_t*)0x7fff001fef7c = t350;
    *(uint8_t*)0x7fff001fef7b = t351;
    *(uint8_t*)0x7fff001fef7a = t352;
    *(uint8_t*)0x7fff001fef79 = t353;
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
    *(uint8_t*)0x7fff001fefbf = t354;
    *(uint8_t*)0x7fff001fefbe = t355;
    *(uint8_t*)0x7fff001fefbd = t356;
    *(uint8_t*)0x7fff001fefbc = t357;
    *(uint8_t*)0x7fff001fefbb = t358;
    *(uint8_t*)0x7fff001fefba = t359;
    *(uint8_t*)0x7fff001fefb9 = t360;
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

    // 0x18039a63f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dbc0a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dbc0b2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180dbc0c4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180dbc0d6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180dbc0eb: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180ab490e: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ab491d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x53;
    *(uint8_t*)0x7fff001fed8e = 0x41;
    *(uint8_t*)0x7fff001fed8d = 0x5f;
    *(uint8_t*)0x7fff001fed8c = 0x95;
    *(uint8_t*)0x7fff001fed8b = 0xad;
    *(uint8_t*)0x7fff001fed8a = 0x98;
    *(uint8_t*)0x7fff001fed89 = 0x98;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180ab4929: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t361;
    *(uint8_t*)0x7fff001fed76 = t362;
    *(uint8_t*)0x7fff001fed75 = t363;
    *(uint8_t*)0x7fff001fed74 = t364;
    *(uint8_t*)0x7fff001fed73 = t365;
    *(uint8_t*)0x7fff001fed72 = t366;
    *(uint8_t*)0x7fff001fed71 = t367;
    *(uint64_t*)0x7fff001fed70 = v2844;

    // 0x180ab4959: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3b63df6345ccdc70;

    // 0x180ab4963: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2887;

    // 0x180ab4973: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3de0c6e22d1c097a;

    // 0x180ab497a: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x180ab4987: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3de0c6e22d1c0979;

    // 0x180ab49af: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t368;
    *(uint8_t*)0x7fff001fedee = t369;
    *(uint8_t*)0x7fff001feded = t370;
    *(uint8_t*)0x7fff001fedec = t371;
    *(uint8_t*)0x7fff001fedeb = t372;
    *(uint8_t*)0x7fff001fedea = t373;
    *(uint8_t*)0x7fff001fede9 = t374;
    *(uint64_t*)0x7fff001fede8 = v2970;

    // 0x180ab49c0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2990;

    // 0x180ab49da: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180ab49ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3055;

    // 0x180ab49fa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t375;
    *(uint8_t*)0x7fff001fed2e = t376;
    *(uint8_t*)0x7fff001fed2d = t377;
    *(uint8_t*)0x7fff001fed2c = t378;
    *(uint8_t*)0x7fff001fed2b = t379;
    *(uint8_t*)0x7fff001fed2a = t380;
    *(uint8_t*)0x7fff001fed29 = t381;
    *(uint64_t*)0x7fff001fed28 = v3068;

    // 0x180ab4a09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v3081;

    // 0x180ab4a15: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3094;

    // 0x180ab4a24: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t389;
    *(uint8_t*)0x7fff001fed16 = t390;
    *(uint8_t*)0x7fff001fed15 = t391;
    *(uint8_t*)0x7fff001fed14 = t392;
    *(uint8_t*)0x7fff001fed13 = t393;
    *(uint8_t*)0x7fff001fed12 = t394;
    *(uint8_t*)0x7fff001fed11 = t395;
    *(uint64_t*)0x7fff001fed10 = v3107;

    // 0x180ab4a33: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v3120;

    // 0x180ab4a42: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t403;
    *(uint8_t*)0x7fff001fedf6 = t404;
    *(uint8_t*)0x7fff001fedf5 = t405;
    *(uint8_t*)0x7fff001fedf4 = t406;
    *(uint8_t*)0x7fff001fedf3 = t407;
    *(uint8_t*)0x7fff001fedf2 = t408;
    *(uint8_t*)0x7fff001fedf1 = t409;
    *(uint64_t*)0x7fff001fedf0 = v3133;

    // 0x180ab4a4e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t410;
    *(uint8_t*)0x7fff001fed6e = t411;
    *(uint8_t*)0x7fff001fed6d = t412;
    *(uint8_t*)0x7fff001fed6c = t413;
    *(uint8_t*)0x7fff001fed6b = t414;
    *(uint8_t*)0x7fff001fed6a = t415;
    *(uint8_t*)0x7fff001fed69 = t416;
    *(uint64_t*)0x7fff001fed68 = v3146;

    // 0x180ab4a5d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3159;

    // 0x180ab4a6c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t417;
    *(uint8_t*)0x7fff001fecee = t418;
    *(uint8_t*)0x7fff001feced = t419;
    *(uint8_t*)0x7fff001fecec = t420;
    *(uint8_t*)0x7fff001feceb = t421;
    *(uint8_t*)0x7fff001fecea = t422;
    *(uint8_t*)0x7fff001fece9 = t423;
    *(uint64_t*)0x7fff001fece8 = v3172;

    // 0x180ab4a7b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3185;

    // 0x180ab4a8a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x4a;
    *(uint8_t*)0x7fff001fecf6 = 0x2;
    *(uint8_t*)0x7fff001fecf5 = 0xa0;
    *(uint8_t*)0x7fff001fecf4 = 0xf9;
    *(uint8_t*)0x7fff001fecf3 = 0x8b;
    *(uint8_t*)0x7fff001fecf2 = 0xc6;
    *(uint8_t*)0x7fff001fecf1 = 0xc4;
    *(uint64_t*)0x7fff001fecf0 = v3198;

    // 0x180ab4a99: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x3e;
    *(uint8_t*)0x7fff001fed86 = 0x8d;
    *(uint8_t*)0x7fff001fed85 = 0x78;
    *(uint8_t*)0x7fff001fed84 = 0xbe;
    *(uint8_t*)0x7fff001fed83 = 0x52;
    *(uint8_t*)0x7fff001fed82 = 0x1e;
    *(uint8_t*)0x7fff001fed81 = 0xc2;
    *(uint64_t*)0x7fff001fed80 = v3211;

    // 0x180ab4aa8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3224;

    // 0x180ab4acd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x180ab4b66: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3239;

    // 0x180ab4b8c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3403;

    // 0x180ab4c03: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab4c14: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3627;

    // 0x180ab4c2f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3644;

    // 0x180ab4c36: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v3295;

    // 0x180ab4c59: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3727;

    // 0x180ab4c7b: cmp rcx, rax
    *(bytes<0>*)<sym> = v3753;

    // 0x180ab4d01: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t424;
    *(uint8_t*)0x7fff001fedfe = t425;
    *(uint8_t*)0x7fff001fedfd = t426;
    *(uint8_t*)0x7fff001fedfc = t427;
    *(uint8_t*)0x7fff001fedfb = t428;
    *(uint8_t*)0x7fff001fedfa = t429;
    *(uint8_t*)0x7fff001fedf9 = t430;
    *(uint64_t*)0x7fff001fedf8 = v3916;

    // 0x180ab4d75: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4069;

    // 0x180ab4d7c: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t431;
    *(uint8_t*)0x7fff001fed06 = t432;
    *(uint8_t*)0x7fff001fed05 = t433;
    *(uint8_t*)0x7fff001fed04 = t434;
    *(uint8_t*)0x7fff001fed03 = t435;
    *(uint8_t*)0x7fff001fed02 = t436;
    *(uint8_t*)0x7fff001fed01 = t437;
    *(uint64_t*)0x7fff001fed00 = v4084;

    // 0x180ab4da5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4135;

    // 0x180ab4dee: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4222;

    // 0x180ab4e3a: cmp r15, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x180ab4e45: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4328;

    // 0x180ab4e54: and ecx, r10d
    *(bytes<0>*)<sym> = t439;

    // 0x180ab4e57: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t440;
    *(uint8_t*)0x7fff001fedae = t441;
    *(uint8_t*)0x7fff001fedad = t442;
    *(uint8_t*)0x7fff001fedac = t443;
    *(uint8_t*)0x7fff001fedab = t444;
    *(uint8_t*)0x7fff001fedaa = t445;
    *(uint8_t*)0x7fff001feda9 = t446;
    *(uint64_t*)0x7fff001feda8 = v4346;

    // 0x180ab4e6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x54c4576b50cf2ea8;

    // 0x180ab4ea2: mov byte ptr [r14 + rsi], al
    *(uint8_t*)0x7fff001fed50 = 0xb7;

    // 0x180ab4f2a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4580;

    // 0x180ab4f84: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9205d15f9e9b2337;

    // 0x180ab4fba: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4749;

    // 0x180ab4fc8: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0xa7;
    *(uint8_t*)0x7fff001fed0e = 0xf9;
    *(uint8_t*)0x7fff001fed0d = 0x27;
    *(uint8_t*)0x7fff001fed0c = 0xb0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x81;
    *(uint8_t*)0x7fff001fed09 = 0xd0;
    *(uint64_t*)0x7fff001fed08 = v4778;

    // 0x180ab5027: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4893;

    // 0x180ab5036: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xee;
    *(uint8_t*)0x7fff001fedbe = 0xf1;
    *(uint8_t*)0x7fff001fedbd = 0x59;
    *(uint8_t*)0x7fff001fedbc = 0xc3;
    *(uint8_t*)0x7fff001fedbb = 0x4e;
    *(uint8_t*)0x7fff001fedba = 0x47;
    *(uint8_t*)0x7fff001fedb9 = 0x17;
    *(uint64_t*)0x7fff001fedb8 = v4922;

    // 0x180ab503d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4940;

    // 0x180ab505e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v4963;

    // 0x180ab5140: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5230;

    // 0x180ab5183: mov qword ptr [rbx + r12], rcx
    *(uint8_t*)0x7fff001ff03f = t454;
    *(uint8_t*)0x7fff001ff03e = t455;
    *(uint8_t*)0x7fff001ff03d = t456;
    *(uint8_t*)0x7fff001ff03c = t457;
    *(uint8_t*)0x7fff001ff03b = t458;
    *(uint8_t*)0x7fff001ff03a = t459;
    *(uint8_t*)0x7fff001ff039 = t460;
    *(uint64_t*)0x7fff001ff038 = v5296;

    // 0x180ab519e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfe6ab59cf0732272;

    // 0x180ab51e4: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x24;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0xd6;
    *(uint8_t*)0x7fff001fed24 = 0xdf;
    *(uint8_t*)0x7fff001fed23 = 0x37;
    *(uint8_t*)0x7fff001fed22 = 0x33;
    *(uint8_t*)0x7fff001fed21 = 0x6a;
    *(uint64_t*)0x7fff001fed20 = v5414;

    // 0x180ab5223: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5361;

    // 0x180ab522a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t461;
    *(uint8_t*)0x7fff001fedd6 = t462;
    *(uint8_t*)0x7fff001fedd5 = t463;
    *(uint8_t*)0x7fff001fedd4 = t464;
    *(uint8_t*)0x7fff001fedd3 = t465;
    *(uint8_t*)0x7fff001fedd2 = t466;
    *(uint8_t*)0x7fff001fedd1 = t467;
    *(uint64_t*)0x7fff001fedd0 = v5517;

    // 0x180ab5288: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t468;
    *(uint8_t*)0x7fff001fed4e = t469;
    *(uint8_t*)0x7fff001fed4d = t470;
    *(uint8_t*)0x7fff001fed4c = t471;
    *(uint8_t*)0x7fff001fed4b = t472;
    *(uint8_t*)0x7fff001fed4a = t473;
    *(uint8_t*)0x7fff001fed49 = t474;
    *(uint64_t*)0x7fff001fed48 = v5588;

    // 0x180ab530e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5788;

    // 0x180ab5354: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0xe8;
    *(uint8_t*)0x7fff001fed45 = 0xc4;
    *(uint8_t*)0x7fff001fed44 = 0xf0;
    *(uint8_t*)0x7fff001fed43 = 0xe8;
    *(uint8_t*)0x7fff001fed42 = 0x45;
    *(uint8_t*)0x7fff001fed41 = 0x8e;
    *(uint64_t*)0x7fff001fed40 = v5863;

    // 0x180ab5375: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5901;

    // 0x180ab53a9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t475;
    *(uint8_t*)0x7fff001fedee = t476;
    *(uint8_t*)0x7fff001feded = t477;
    *(uint8_t*)0x7fff001fedec = t478;
    *(uint8_t*)0x7fff001fedeb = t479;
    *(uint8_t*)0x7fff001fedea = t480;
    *(uint8_t*)0x7fff001fede9 = t481;
    *(uint64_t*)0x7fff001fede8 = v5998;

    // 0x180ab540f: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ab5418: cmp r10, rdi
    *(bytes<0>*)<sym> = v6067;

    // 0x180ab54d6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6378;

    // 0x180ab558d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v6671;

    // 0x180ab55a9: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t489;
    *(uint8_t*)0x7fff001feda6 = t490;
    *(uint8_t*)0x7fff001feda5 = t491;
    *(uint8_t*)0x7fff001feda4 = t492;
    *(uint8_t*)0x7fff001feda3 = t493;
    *(uint8_t*)0x7fff001feda2 = t494;
    *(uint8_t*)0x7fff001feda1 = t495;
    *(uint64_t*)0x7fff001feda0 = v6701;

    // 0x180ab55bf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6737;

    // 0x180ab55cf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t496;
    *(uint8_t*)0x7fff001fedde = t497;
    *(uint8_t*)0x7fff001feddd = t498;
    *(uint8_t*)0x7fff001feddc = t499;
    *(uint8_t*)0x7fff001feddb = t500;
    *(uint8_t*)0x7fff001fedda = t501;
    *(uint8_t*)0x7fff001fedd9 = t502;
    *(uint64_t*)0x7fff001fedd8 = v6771;

    // 0x180ab564c: mov r15d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x180ab564f: and r15d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x180ab5662: mov ebx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x180ab5664: or ebx, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x180ab5667: dec eax
    *(bytes<0>*)<sym> = t507;

    // 0x180ab5669: and eax, esi
    *(bytes<0>*)<sym> = t508;

    // 0x180ab566d: cmp eax, esi
    *(bytes<0>*)<sym> = t509;

    // 0x180ab5675: cmp r15d, eax
    *(bytes<0>*)<sym> = t510;

    // 0x180ab567c: add ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x180ab567e: lea eax, [rcx + r10]
    *(bytes<0>*)<sym> = t512;

    // 0x180ab5685: and r15d, esi
    *(bytes<0>*)<sym> = t513;

    // 0x180ab5688: sub eax, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x180ab568a: sub eax, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x180ab568d: and esi, eax
    *(bytes<0>*)<sym> = t516;

    // 0x180ab5693: and r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t517;

    // 0x180ab569d: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t518;

    // 0x180ab56a8: cmp r15d, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x180ab56b0: cmp esi, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x180ab56be: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t521;
    *(uint8_t*)0x7fff001fee46 = t522;
    *(uint8_t*)0x7fff001fee45 = t523;
    *(uint8_t*)0x7fff001fee44 = t524;
    *(uint8_t*)0x7fff001fee43 = t525;
    *(uint8_t*)0x7fff001fee42 = t526;
    *(uint8_t*)0x7fff001fee41 = t527;
    *(uint64_t*)0x7fff001fee40 = v7067;

    // 0x180ab56c1: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v5817;

    // 0x180ab56c9: mov qword ptr [rdx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t535;
    *(uint8_t*)0x7fff001fee7e = t536;
    *(uint8_t*)0x7fff001fee7d = t537;
    *(uint8_t*)0x7fff001fee7c = t538;
    *(uint8_t*)0x7fff001fee7b = t539;
    *(uint8_t*)0x7fff001fee7a = t540;
    *(uint8_t*)0x7fff001fee79 = t541;
    *(uint64_t*)0x7fff001fee78 = v7093;

    // 0x180ab56cd: mov qword ptr [rdx + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t542;
    *(uint8_t*)0x7fff001feebe = t543;
    *(uint8_t*)0x7fff001feebd = t544;
    *(uint8_t*)0x7fff001feebc = t545;
    *(uint8_t*)0x7fff001feebb = t546;
    *(uint8_t*)0x7fff001feeba = t547;
    *(uint8_t*)0x7fff001feeb9 = t548;
    *(uint64_t*)0x7fff001feeb8 = v6333;

    // 0x180ab56d5: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t549;
    *(uint8_t*)0x7fff001feec6 = t550;
    *(uint8_t*)0x7fff001feec5 = t551;
    *(uint8_t*)0x7fff001feec4 = t552;
    *(uint8_t*)0x7fff001feec3 = t553;
    *(uint8_t*)0x7fff001feec2 = t554;
    *(uint8_t*)0x7fff001feec1 = t555;
    *(uint64_t*)0x7fff001feec0 = v7117;

    // 0x180ab56dc: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6805;

    // 0x180ab56e3: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t556;
    *(uint8_t*)0x7fff001feee6 = t557;
    *(uint8_t*)0x7fff001feee5 = t558;
    *(uint8_t*)0x7fff001feee4 = t559;
    *(uint8_t*)0x7fff001feee3 = t560;
    *(uint8_t*)0x7fff001feee2 = t561;
    *(uint8_t*)0x7fff001feee1 = t562;
    *(uint64_t*)0x7fff001feee0 = v6859;

    // 0x180ab56f0: add ebx, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x180ab56f3: neg ebx
    *(bytes<0>*)<sym> = t564;

    // 0x180ab56f5: test ebx, 0x7e000001
    *(bytes<0>*)<sym> = t565;

    // 0x180ab5714: movzx eax, al
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x180ab576a: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v7298;

    // 0x180ab5821: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t575;
    *(uint8_t*)0x7fff001fedf6 = t576;
    *(uint8_t*)0x7fff001fedf5 = t577;
    *(uint8_t*)0x7fff001fedf4 = t578;
    *(uint8_t*)0x7fff001fedf3 = t579;
    *(uint8_t*)0x7fff001fedf2 = t580;
    *(uint8_t*)0x7fff001fedf1 = t581;
    *(uint64_t*)0x7fff001fedf0 = v7448;

    // 0x180ab5825: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t582;
    *(uint8_t*)0x7fff001fede6 = t583;
    *(uint8_t*)0x7fff001fede5 = t584;
    *(uint8_t*)0x7fff001fede4 = t585;
    *(uint8_t*)0x7fff001fede3 = t586;
    *(uint8_t*)0x7fff001fede2 = t587;
    *(uint8_t*)0x7fff001fede1 = t588;
    *(uint64_t*)0x7fff001fede0 = v7464;

    // 0x180ab584f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v7520;

    // 0x180ab5867: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7553;

    // 0x180ab58a3: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t596;
    *(uint8_t*)0x7fff001fef66 = t597;
    *(uint8_t*)0x7fff001fef65 = t598;
    *(uint8_t*)0x7fff001fef64 = t599;
    *(uint8_t*)0x7fff001fef63 = t600;
    *(uint8_t*)0x7fff001fef62 = t601;
    *(uint8_t*)0x7fff001fef61 = t602;
    *(uint64_t*)0x7fff001fef60 = v7650;

    // 0x180ab598c: mov qword ptr [rsi + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t603;
    *(uint8_t*)0x7fff001fef7e = t604;
    *(uint8_t*)0x7fff001fef7d = t605;
    *(uint8_t*)0x7fff001fef7c = t606;
    *(uint8_t*)0x7fff001fef7b = t607;
    *(uint8_t*)0x7fff001fef7a = t608;
    *(uint8_t*)0x7fff001fef79 = t609;
    *(uint64_t*)0x7fff001fef78 = v7897;

    // 0x180ab5a21: mov qword ptr [rsi + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8047;

    // 0x180ab5a4f: mov qword ptr [rsi + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t610;
    *(uint8_t*)0x7fff001fefbe = t611;
    *(uint8_t*)0x7fff001fefbd = t612;
    *(uint8_t*)0x7fff001fefbc = t613;
    *(uint8_t*)0x7fff001fefbb = t614;
    *(uint8_t*)0x7fff001fefba = t615;
    *(uint8_t*)0x7fff001fefb9 = t616;
    *(uint64_t*)0x7fff001fefb8 = v8084;

    // 0x180ab5a79: mov qword ptr [rsi + 0x190], r9
    *(uint64_t*)0x7fff001fefd0 = v8115;

    // 0x180ab5abc: mov qword ptr [rsi + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v8198;

    // 0x180ab5acd: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8217;

    // 0x180ab5ade: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8230;

    // 0x180ab5afd: mov qword ptr [rsi + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8253;

    // 0x18040937f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x180409384;

    // 0x18040938c: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x180409391;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t624;
    *(uint8_t*)0x7fff001feff6 = t625;
    *(uint8_t*)0x7fff001feff5 = t626;
    *(uint8_t*)0x7fff001feff4 = t627;
    *(uint8_t*)0x7fff001feff3 = t628;
    *(uint8_t*)0x7fff001feff2 = t629;
    *(uint8_t*)0x7fff001feff1 = t630;
    *(uint64_t*)0x7fff001feff0 = v8440;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t631;
    *(uint8_t*)0x7fff001fefee = t632;
    *(uint8_t*)0x7fff001fefed = t633;
    *(uint8_t*)0x7fff001fefec = t634;
    *(uint8_t*)0x7fff001fefeb = t635;
    *(uint8_t*)0x7fff001fefea = t636;
    *(uint8_t*)0x7fff001fefe9 = t637;
    *(uint64_t*)0x7fff001fefe8 = v8444;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t638;
    *(uint8_t*)0x7fff001fefe6 = t639;
    *(uint8_t*)0x7fff001fefe5 = t640;
    *(uint8_t*)0x7fff001fefe4 = t641;
    *(uint8_t*)0x7fff001fefe3 = t642;
    *(uint8_t*)0x7fff001fefe2 = t643;
    *(uint8_t*)0x7fff001fefe1 = t644;
    *(uint64_t*)0x7fff001fefe0 = v8460;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t645;
    *(uint8_t*)0x7fff001fefde = t646;
    *(uint8_t*)0x7fff001fefdd = t647;
    *(uint8_t*)0x7fff001fefdc = t648;
    *(uint8_t*)0x7fff001fefdb = t649;
    *(uint8_t*)0x7fff001fefda = t650;
    *(uint8_t*)0x7fff001fefd9 = t651;
    *(uint64_t*)0x7fff001fefd8 = v8418;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t652;
    *(uint8_t*)0x7fff001fefd6 = t653;
    *(uint8_t*)0x7fff001fefd5 = t654;
    *(uint8_t*)0x7fff001fefd4 = t655;
    *(uint8_t*)0x7fff001fefd3 = t656;
    *(uint8_t*)0x7fff001fefd2 = t657;
    *(uint8_t*)0x7fff001fefd1 = t658;
    *(uint64_t*)0x7fff001fefd0 = v8452;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x39824d802eb4c33c: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t659;
    *(uint8_t*)0x53ade1d90b766195 = t659;

    // 0x39824d802eb4c33e: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t660;
    *(uint8_t*)0x53ade1d90b766195 = t660;

    // 0x39824d802eb4c340: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t661;
    *(uint8_t*)0x53ade1d90b766195 = t661;

    // 0x39824d802eb4c342: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t662;
    *(uint8_t*)0x53ade1d90b766195 = t662;

    // 0x39824d802eb4c344: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t663;
    *(uint8_t*)0x53ade1d90b766195 = t663;

    // 0x39824d802eb4c346: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t664;
    *(uint8_t*)0x53ade1d90b766195 = t664;

    // 0x39824d802eb4c348: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t665;
    *(uint8_t*)0x53ade1d90b766195 = t665;

    // 0x39824d802eb4c34a: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t666;
    *(uint8_t*)0x53ade1d90b766195 = t666;

    // 0x39824d802eb4c34c: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t667;
    *(uint8_t*)0x53ade1d90b766195 = t667;

    // 0x39824d802eb4c34e: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t668;
    *(uint8_t*)0x53ade1d90b766195 = t668;

    // 0x39824d802eb4c350: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t669;
    *(uint8_t*)0x53ade1d90b766195 = t669;

    // 0x39824d802eb4c352: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t670;
    *(uint8_t*)0x53ade1d90b766195 = t670;

    // 0x39824d802eb4c354: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t671;
    *(uint8_t*)0x53ade1d90b766195 = t671;

    // 0x39824d802eb4c356: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t672;
    *(uint8_t*)0x53ade1d90b766195 = t672;

    // 0x39824d802eb4c358: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t673;
    *(uint8_t*)0x53ade1d90b766195 = t673;

    // 0x39824d802eb4c35a: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t674;
    *(uint8_t*)0x53ade1d90b766195 = t674;

    // 0x39824d802eb4c35c: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t675;
    *(uint8_t*)0x53ade1d90b766195 = t675;

    // 0x39824d802eb4c35e: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t676;
    *(uint8_t*)0x53ade1d90b766195 = t676;

    // 0x39824d802eb4c360: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t677;
    *(uint8_t*)0x53ade1d90b766195 = t677;

    // 0x39824d802eb4c362: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t678;
    *(uint8_t*)0x53ade1d90b766195 = t678;

    // 0x39824d802eb4c364: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t679;
    *(uint8_t*)0x53ade1d90b766195 = t679;

    // 0x39824d802eb4c366: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t680;
    *(uint8_t*)0x53ade1d90b766195 = t680;

    // 0x39824d802eb4c368: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t681;
    *(uint8_t*)0x53ade1d90b766195 = t681;

    // 0x39824d802eb4c36a: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t682;
    *(uint8_t*)0x53ade1d90b766195 = t682;

    // 0x39824d802eb4c36c: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t683;
    *(uint8_t*)0x53ade1d90b766195 = t683;

    // 0x39824d802eb4c36e: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t684;
    *(uint8_t*)0x53ade1d90b766195 = t684;

    // 0x39824d802eb4c370: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t685;
    *(uint8_t*)0x53ade1d90b766195 = t685;

    // 0x39824d802eb4c372: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t686;
    *(uint8_t*)0x53ade1d90b766195 = t686;

    // 0x39824d802eb4c374: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t687;
    *(uint8_t*)0x53ade1d90b766195 = t687;

    // 0x39824d802eb4c376: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t688;
    *(uint8_t*)0x53ade1d90b766195 = t688;

    // 0x39824d802eb4c378: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t689;
    *(uint8_t*)0x53ade1d90b766195 = t689;

    // 0x39824d802eb4c37a: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t690;
    *(uint8_t*)0x53ade1d90b766195 = t690;

    // 0x39824d802eb4c37c: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t691;
    *(uint8_t*)0x53ade1d90b766195 = t691;

    // 0x39824d802eb4c37e: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t692;
    *(uint8_t*)0x53ade1d90b766195 = t692;

    // 0x39824d802eb4c380: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t693;
    *(uint8_t*)0x53ade1d90b766195 = t693;

    // 0x39824d802eb4c382: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t694;
    *(uint8_t*)0x53ade1d90b766195 = t694;

    // 0x39824d802eb4c384: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t695;
    *(uint8_t*)0x53ade1d90b766195 = t695;

    // 0x39824d802eb4c386: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t696;
    *(uint8_t*)0x53ade1d90b766195 = t696;

    // 0x39824d802eb4c388: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t697;
    *(uint8_t*)0x53ade1d90b766195 = t697;

    // 0x39824d802eb4c38a: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t698;
    *(uint8_t*)0x53ade1d90b766195 = t698;

    // 0x39824d802eb4c38c: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t699;
    *(uint8_t*)0x53ade1d90b766195 = t699;

    // 0x39824d802eb4c38e: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t700;
    *(uint8_t*)0x53ade1d90b766195 = t700;

    // 0x39824d802eb4c390: add byte ptr [rax], al
    *(uint8_t*)0x53ade1d90b766195 = t701;
    *(uint8_t*)0x53ade1d90b766195 = t701;
```
