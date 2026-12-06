# Devirtualized pseudocode — chain driver_14047e677

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047e677` |
| seed | `0x3df40ab71dc55506` |
| insns_emulated | `3677` |
| expected_insns | `1009` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a24` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 990 |
| raw mem_writes | 6435 |
| stmts after lifting | 2371 |
| constant-only writes before fold | 1353 |
| constant-only writes after fold  | 1353 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 639 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a26
```

## CSE common sub-expressions

```
    t1 = (v2962 * v2796)
    t2 = (v2970 ^ v2968)
    t3 = (v2974 * v2968)
    t4 = (v2985 >> 0x3c)
    t5 = (v2994 >> 0x20)
    t6 = (v2996 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
    t7 = (v3003 ^ v2981)
    t8 = (v3026 * v2968)
    t9 = (v3039 ^ v3037)
   t10 = (v3043 * v3037)
   t11 = (v3054 >> 0x3c)
   t12 = (v3063 >> 0x20)
   t13 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t14 = (v3072 ^ v3050)
   t15 = (v3079 * v3037)
   t16 = (v3086 ^ v3033)
   t17 = (v3099 ^ v3097)
   t18 = (v3112 * v3097)
   t19 = (v3123 >> 0x3c)
   t20 = (v3132 >> 0x20)
   t21 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t22 = (v3148 ^ v3090)
   t23 = (v3141 ^ v3119)
   t24 = (v3157 * v3097)
   t25 = (v3164 ^ v3033)
   t26 = (v3186 ^ v3168)
   t27 = (v3188 | v3150)
   t28 = (v3041 ^ v3202)
   t29 = (v3204 * v3202)
   t30 = (v3215 >> 0x3c)
   t31 = (v3224 >> 0x20)
   t32 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t33 = (v3233 ^ v3211)
   t34 = (v3240 * v3202)
   t35 = (v3247 ^ v3033)
   t36 = (v3258 ^ v3251)
   t37 = (v3260 | v3195)
   t38 = concat(0x0, ((v3272 == 1) ? 0x1 : 0x0))
   t39 = (v4833 ^ v4829)
   t40 = (v4835 * v4829)
   t41 = (v4846 >> 0x3c)
   t42 = (v4855 >> 0x20)
   t43 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t44 = (v4864 ^ v4842)
   t45 = (v4891 * v4829)
   t46 = (v4904 ^ v4902)
   t47 = (v4906 * v4902)
   t48 = (v4917 >> 0x3c)
   t49 = (v4926 >> 0x20)
   t50 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
   t51 = (v4935 ^ v4913)
   t52 = (v4942 * v4902)
   t53 = (v4898 ^ v4949)
   t54 = (v4962 ^ v4960)
   t55 = (v4964 * v4960)
   t56 = (v4975 >> 0x3c)
   t57 = (v4984 >> 0x20)
   t58 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t59 = (v5000 ^ v4953)
   t60 = (v4993 ^ v4971)
   t61 = (v5009 * v4960)
   t62 = (v5016 ^ v4949)
   t63 = (v5027 ^ v5020)
   t64 = (v5029 | v5002)
   t65 = (v5045 ^ v5043)
   t66 = (v5047 * v5043)
   t67 = (v5058 >> 0x3c)
   t68 = (v5067 >> 0x20)
   t69 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t70 = (v5076 ^ v5054)
   t71 = (v5083 * v5043)
   t72 = (v5090 ^ v4949)
   t73 = (v5101 ^ v5094)
   t74 = (v5103 | v5036)
   t75 = concat(0x0, ((v5162 == 1) ? 0x1 : 0x0))
   t76 = (v5183 ^ v5181)
   t77 = (v5185 * v5181)
   t78 = (v5196 >> 0x3c)
   t79 = (v5205 >> 0x20)
   t80 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t81 = (v5214 ^ v5192)
   t82 = (v5241 * v5181)
   t83 = (v5248 ^ v4949)
   t84 = (v5288 + v5280)
   t85 = (v5316 ^ v5312)
   t86 = (v5318 * v5312)
   t87 = (v5329 >> 0x3c)
   t88 = (v5338 >> 0x20)
   t89 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t90 = (v5356 ^ v5354)
   t91 = (v5358 * v5354)
   t92 = (v5369 >> 0x3c)
   t93 = (v5378 >> 0x20)
   t94 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t95 = (v5347 ^ v5325)
   t96 = (v5394 * v5312)
   t97 = (v5387 ^ v5365)
   t98 = (v5405 * v5354)
   t99 = (v5401 ^ v5412)
  t100 = (v5423 ^ v5416)
  t101 = (v5434 ^ v5432)
  t102 = (v5436 * v5432)
  t103 = (v5447 >> 0x3c)
  t104 = (v5456 >> 0x20)
  t105 = (v5458 >> (zext<64>(extract<7:0>(v5449)) & 0x3f))
  t106 = (v5465 ^ v5443)
  t107 = (v5472 * v5432)
  t108 = (v5479 ^ v5412)
  t109 = (v5490 ^ v5483)
  t110 = (v5501 ^ v5499)
  t111 = (v5503 * v5499)
  t112 = (v5514 >> 0x3c)
  t113 = (v5523 >> 0x20)
  t114 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t115 = (v5492 | v5425)
  t116 = (v5532 ^ v5510)
  t117 = (v5546 * v5499)
  t118 = (v5553 ^ v5412)
  t119 = (v5564 ^ v5557)
  t120 = (v5566 | v5539)
  t121 = concat(0x0, ((v5616 == 1) ? 0x1 : 0x0))
  t122 = (v5644 ^ v5642)
  t123 = (v5646 * v5642)
  t124 = (v5657 >> 0x3c)
  t125 = (v5666 >> 0x20)
  t126 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
  t127 = (v5675 ^ v5653)
  t128 = (v5682 * v5642)
  t129 = (v5689 ^ v5412)
  t130 = (v5729 + v5721)
  t131 = (v5741 ^ v5739)
  t132 = (v5743 * v5739)
  t133 = (v5754 >> 0x3c)
  t134 = (v5763 >> 0x20)
  t135 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
  t136 = (v5772 ^ v5750)
  t137 = (v5779 * v5739)
  t138 = (v5786 ^ v3033)
  t139 = (v5901 + v5893)
  t140 = (v6008 & v6006)
  t141 = (v6010 + v6010)
  t142 = (v6006 + v5314)
  t143 = (v6035 - v6017)
  t144 = (v6047 & v6045)
  t145 = (v6037 & v6045)
  t146 = (v6122 >> 0x26)
  t147 = (v6033 >> 0x25)
  t148 = zext<?>(v6138)
  t149 = (v6025 >> 0x6)
  t150 = concat(0x0, (((~(v6162) & ~(v6166)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6170)
  t152 = zext<?>(v6186)
  t153 = zext<?>(v6195)
  t154 = zext<?>(v6204)
  t155 = (v6205 << 0x26)
  t156 = (v6213 + v6056)
  t157 = -(v6363)
  t158 = (v6389 * v6391)
  t159 = (v6397 * v6391)
  t160 = (v6391 + v6381)
  t161 = (v6393 + v6381)
  t162 = (v6399 + v6381)
  t163 = (v6602 & v6600)
  t164 = (v6590 & v6600)
  t165 = (v6579 >> 0x24)
  t166 = zext<?>(v6634)
  t167 = zext<?>(v6650)
  t168 = zext<?>(v6674)
  t169 = (v6675 << 0x24)
  t170 = -(v6710)
  t171 = (v6746 + v6738)
  t172 = (v6738 + v2972)
  t173 = (v6997 & 0xffffffffffffff00)
  t174 = (v7001 | v6995)
  t175 = (v7015 * v7008)
  t176 = (v7130 * v7104)
  t177 = (v7166 * v7104)
  t178 = (v7318 * v7320)
  t179 = (v7537 - v7529)
  t180 = (v7547 + v7539)
  t181 = (v7571 - v7563)
  t182 = (v7581 + v7573)
  t183 = (v7597 - v7563)
  t184 = (v7649 + v7647)
  t185 = (v8080 * v8078)
  t186 = (v8086 >> 0x20)
  t187 = (v8095 >> 0x3c)
  t188 = (v8088 >> (zext<64>(extract<7:0>(v8097)) & 0x3f))
  t189 = (v8104 ^ v8082)
  t190 = (v8113 * v8078)
  t191 = (v8120 ^ v8074)
  t192 = (v8145 * v8124)
  t193 = -(v8147)
  t194 = (v8163 * v8124)
  t195 = (v8169 ^ v8074)
  t196 = (v8171 ^ v8165)
  t197 = (v8185 * v8124)
  t198 = (v8191 - v8187)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v2796)
  t284 = extract<55:48>(v2796)
  t285 = extract<47:40>(v2796)
  t286 = extract<39:32>(v2796)
  t287 = extract<31:24>(v2796)
  t288 = extract<23:16>(v2796)
  t289 = extract<15:8>(v2796)
  t290 = extract<63:56>(v2972)
  t291 = extract<55:48>(v2972)
  t292 = extract<47:40>(v2972)
  t293 = extract<39:32>(v2972)
  t294 = extract<31:24>(v2972)
  t295 = extract<23:16>(v2972)
  t296 = extract<15:8>(v2972)
  t297 = extract<63:56>(v3033)
  t298 = extract<55:48>(v3033)
  t299 = extract<47:40>(v3033)
  t300 = extract<39:32>(v3033)
  t301 = extract<31:24>(v3033)
  t302 = extract<23:16>(v3033)
  t303 = extract<15:8>(v3033)
  t304 = extract<63:56>(v3614)
  t305 = extract<55:48>(v3614)
  t306 = extract<47:40>(v3614)
  t307 = extract<39:32>(v3614)
  t308 = extract<31:24>(v3614)
  t309 = extract<23:16>(v3614)
  t310 = extract<15:8>(v3614)
  t311 = extract<63:56>(v3627)
  t312 = extract<55:48>(v3627)
  t313 = extract<47:40>(v3627)
  t314 = extract<39:32>(v3627)
  t315 = extract<31:24>(v3627)
  t316 = extract<23:16>(v3627)
  t317 = extract<15:8>(v3627)
  t318 = extract<63:56>(v3640)
  t319 = extract<55:48>(v3640)
  t320 = extract<47:40>(v3640)
  t321 = extract<39:32>(v3640)
  t322 = extract<31:24>(v3640)
  t323 = extract<23:16>(v3640)
  t324 = extract<15:8>(v3640)
  t325 = extract<63:56>(v3653)
  t326 = extract<55:48>(v3653)
  t327 = extract<47:40>(v3653)
  t328 = extract<39:32>(v3653)
  t329 = extract<31:24>(v3653)
  t330 = extract<23:16>(v3653)
  t331 = extract<15:8>(v3653)
  t332 = extract<63:56>(v3692)
  t333 = extract<55:48>(v3692)
  t334 = extract<47:40>(v3692)
  t335 = extract<39:32>(v3692)
  t336 = extract<31:24>(v3692)
  t337 = extract<23:16>(v3692)
  t338 = extract<15:8>(v3692)
  t339 = extract<63:56>(v3705)
  t340 = extract<55:48>(v3705)
  t341 = extract<47:40>(v3705)
  t342 = extract<39:32>(v3705)
  t343 = extract<31:24>(v3705)
  t344 = extract<23:16>(v3705)
  t345 = extract<15:8>(v3705)
  t346 = extract<63:56>(v3718)
  t347 = extract<55:48>(v3718)
  t348 = extract<47:40>(v3718)
  t349 = extract<39:32>(v3718)
  t350 = extract<31:24>(v3718)
  t351 = extract<23:16>(v3718)
  t352 = extract<15:8>(v3718)
  t353 = extract<63:56>(v3731)
  t354 = extract<55:48>(v3731)
  t355 = extract<47:40>(v3731)
  t356 = extract<39:32>(v3731)
  t357 = extract<31:24>(v3731)
  t358 = extract<23:16>(v3731)
  t359 = extract<15:8>(v3731)
  t360 = extract<63:56>(v3770)
  t361 = extract<55:48>(v3770)
  t362 = extract<47:40>(v3770)
  t363 = extract<39:32>(v3770)
  t364 = extract<31:24>(v3770)
  t365 = extract<23:16>(v3770)
  t366 = extract<15:8>(v3770)
  t367 = extract<63:56>(v5252)
  t368 = extract<55:48>(v5252)
  t369 = extract<47:40>(v5252)
  t370 = extract<39:32>(v5252)
  t371 = extract<31:24>(v5252)
  t372 = extract<23:16>(v5252)
  t373 = extract<15:8>(v5252)
  t374 = extract<63:56>(v5693)
  t375 = extract<55:48>(v5693)
  t376 = extract<47:40>(v5693)
  t377 = extract<39:32>(v5693)
  t378 = extract<31:24>(v5693)
  t379 = extract<23:16>(v5693)
  t380 = extract<15:8>(v5693)
  t381 = extract<63:56>(v5790)
  t382 = extract<55:48>(v5790)
  t383 = extract<47:40>(v5790)
  t384 = extract<39:32>(v5790)
  t385 = extract<31:24>(v5790)
  t386 = extract<23:16>(v5790)
  t387 = extract<15:8>(v5790)
  t388 = (extract<31:0>(v6131) & 0x5bcd8e)
  t389 = (v6056 - v6049)
  t390 = (extract<31:0>(v6168) | v6138)
  t391 = (extract<31:0>(v6146) - 0x2d32cc89)
  t392 = (extract<31:0>(v6124) + zext<?>(v6180))
  t393 = (v6186 - v6170)
  t394 = (v6195 + 0x22de6c7)
  t395 = extract<63:56>(v6514)
  t396 = extract<55:48>(v6514)
  t397 = extract<47:40>(v6514)
  t398 = extract<39:32>(v6514)
  t399 = extract<31:24>(v6514)
  t400 = extract<23:16>(v6514)
  t401 = extract<15:8>(v6514)
  t402 = extract<31:0>(v6618)
  t403 = (v6611 - v6604)
  t404 = (extract<31:0>(v6618) + zext<?>(v6644))
  t405 = (v6650 - (v6634 + zext<?>(v6668)))
  t406 = extract<63:56>(v6790)
  t407 = extract<55:48>(v6790)
  t408 = extract<47:40>(v6790)
  t409 = extract<39:32>(v6790)
  t410 = extract<31:24>(v6790)
  t411 = extract<23:16>(v6790)
  t412 = extract<15:8>(v6790)
  t413 = extract<63:56>(v6959)
  t414 = extract<55:48>(v6959)
  t415 = extract<47:40>(v6959)
  t416 = extract<39:32>(v6959)
  t417 = extract<31:24>(v6959)
  t418 = extract<23:16>(v6959)
  t419 = extract<15:8>(v6959)
  t420 = extract<63:56>(v7213)
  t421 = extract<55:48>(v7213)
  t422 = extract<47:40>(v7213)
  t423 = extract<39:32>(v7213)
  t424 = extract<31:24>(v7213)
  t425 = extract<23:16>(v7213)
  t426 = extract<15:8>(v7213)
  t427 = extract<63:56>(v7952)
  t428 = extract<55:48>(v7952)
  t429 = extract<47:40>(v7952)
  t430 = extract<39:32>(v7952)
  t431 = extract<31:24>(v7952)
  t432 = extract<23:16>(v7952)
  t433 = extract<15:8>(v7952)
  t434 = extract<63:56>(v7960)
  t435 = extract<55:48>(v7960)
  t436 = extract<47:40>(v7960)
  t437 = extract<39:32>(v7960)
  t438 = extract<31:24>(v7960)
  t439 = extract<23:16>(v7960)
  t440 = extract<15:8>(v7960)
  t441 = extract<63:56>(v7992)
  t442 = extract<55:48>(v7992)
  t443 = extract<47:40>(v7992)
  t444 = extract<39:32>(v7992)
  t445 = extract<31:24>(v7992)
  t446 = extract<23:16>(v7992)
  t447 = extract<15:8>(v7992)
  t448 = extract<63:56>(v7990)
  t449 = extract<55:48>(v7990)
  t450 = extract<47:40>(v7990)
  t451 = extract<39:32>(v7990)
  t452 = extract<31:24>(v7990)
  t453 = extract<23:16>(v7990)
  t454 = extract<15:8>(v7990)
  t455 = extract<7:0>(v8138)
  t456 = (0x2 * extract<7:0>(v8138))
  t457 = (0x3 * extract<7:0>(v8138))
  t458 = (0x4 * extract<7:0>(v8138))
  t459 = (0x5 * extract<7:0>(v8138))
  t460 = (0x6 * extract<7:0>(v8138))
  t461 = (0x7 * extract<7:0>(v8138))
  t462 = (0x8 * extract<7:0>(v8138))
  t463 = (0x9 * extract<7:0>(v8138))
  t464 = (0xa * extract<7:0>(v8138))
  t465 = (0xb * extract<7:0>(v8138))
  t466 = (0xc * extract<7:0>(v8138))
  t467 = (0xd * extract<7:0>(v8138))
  t468 = (0xe * extract<7:0>(v8138))
  t469 = (0xf * extract<7:0>(v8138))
  t470 = (0x10 * extract<7:0>(v8138))
  t471 = (0x11 * extract<7:0>(v8138))
  t472 = (0x12 * extract<7:0>(v8138))
  t473 = (0x13 * extract<7:0>(v8138))
  t474 = (0x14 * extract<7:0>(v8138))
  t475 = (0x15 * extract<7:0>(v8138))
  t476 = (0x16 * extract<7:0>(v8138))
  t477 = (0x17 * extract<7:0>(v8138))
  t478 = (0x18 * extract<7:0>(v8138))
  t479 = (0x19 * extract<7:0>(v8138))
  t480 = (0x1a * extract<7:0>(v8138))
  t481 = (0x1b * extract<7:0>(v8138))
  t482 = (0x1c * extract<7:0>(v8138))
  t483 = (0x1d * extract<7:0>(v8138))
  t484 = (0x1e * extract<7:0>(v8138))
  t485 = (0x1f * extract<7:0>(v8138))
  t486 = (0x20 * extract<7:0>(v8138))
  t487 = (0x21 * extract<7:0>(v8138))
  t488 = (0x22 * extract<7:0>(v8138))
  t489 = (0x23 * extract<7:0>(v8138))
  t490 = (0x24 * extract<7:0>(v8138))
  t491 = (0x25 * extract<7:0>(v8138))
  t492 = (0x26 * extract<7:0>(v8138))
  t493 = (0x27 * extract<7:0>(v8138))
  t494 = (0x28 * extract<7:0>(v8138))
  t495 = (0x29 * extract<7:0>(v8138))
  t496 = (0x2a * extract<7:0>(v8138))
  t497 = (0x2b * extract<7:0>(v8138))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a2f627: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409a918a: mov rbp, rsp
    rbp = v2770;

    // 0x1409a9194: mov r13, r12
    r13 = v2673;

    // 0x1409a9197: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1409a919f: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x1409a91ae: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1409a9201: mov r11, rax
    r11 = v2889;

    // 0x1409a921c: mov r8, rsi
    r8 = v2913;

    // 0x1409a921f: mov rax, r9
    rax = v2794;

    // 0x1409a9229: mov rcx, r8
    rcx = v2930;

    // 0x1409a924a: imul rcx, r10
    rcx = t1;

    // 0x1409a9258: mov r11, rcx
    r11 = v2964;

    // 0x1409a925b: mov rbx, rcx
    rbx = v2964;

    // 0x1409a925e: xor r11, r10
    r11 = t2;

    // 0x1409a9261: imul r11, r10
    r11 = t3;

    // 0x1409a9265: mov rcx, r11
    rcx = v2981;

    // 0x1409a9268: shr rcx, 0x3c
    rcx = t4;

    // 0x1409a926c: mov r14, r11
    r14 = v2981;

    // 0x1409a926f: shr r14, 0x20
    r14 = t5;

    // 0x1409a9273: shr r14, cl
    r14 = t6;

    // 0x1409a9279: add rdi, r9
    rdi = v3010;

    // 0x1409a927c: xor r14, r11
    r14 = t7;

    // 0x1409a927f: imul r14, r10
    r14 = t8;

    // 0x1409a928d: mov r11, rbx
    r11 = v2972;

    // 0x1409a9290: mov rax, rbx
    rax = v2972;

    // 0x1409a9293: xor r11, r10
    r11 = t9;

    // 0x1409a9296: imul r11, r10
    r11 = t10;

    // 0x1409a929a: mov rcx, r11
    rcx = v3050;

    // 0x1409a929d: shr rcx, 0x3c
    rcx = t11;

    // 0x1409a92a1: mov r9, r11
    r9 = v3050;

    // 0x1409a92a4: shr r9, 0x20
    r9 = t12;

    // 0x1409a92a8: shr r9, cl
    r9 = t13;

    // 0x1409a92ab: xor r9, r11
    r9 = t14;

    // 0x1409a92ae: imul r9, r10
    r9 = t15;

    // 0x1409a92b2: xor r9, r14
    r9 = t16;

    // 0x1409a92bf: mov r11, rbx
    r11 = v2972;

    // 0x1409a92c6: xor r11, r10
    r11 = t17;

    // 0x1409a92c9: imul r11, r10
    r11 = t18;

    // 0x1409a92cd: mov rcx, r11
    rcx = v3119;

    // 0x1409a92d0: shr rcx, 0x3c
    rcx = t19;

    // 0x1409a92d4: mov rbx, r11
    rbx = v3119;

    // 0x1409a92d7: shr rbx, 0x20
    rbx = t20;

    // 0x1409a92db: shr rbx, cl
    rbx = t21;

    // 0x1409a92e8: xor rcx, r9
    rcx = t22;

    // 0x1409a92eb: xor rbx, r11
    rbx = t23;

    // 0x1409a92ee: imul rbx, r10
    rbx = t24;

    // 0x1409a92f2: xor rbx, r14
    rbx = t25;

    // 0x1409a9303: xor r9, rbx
    r9 = t26;

    // 0x1409a9306: or r9, rcx
    r9 = t27;

    // 0x1409a9313: xor rax, r10
    rax = t28;

    // 0x1409a9316: imul rax, r10
    rax = t29;

    // 0x1409a931a: mov rcx, rax
    rcx = v3211;

    // 0x1409a931d: shr rcx, 0x3c
    rcx = t30;

    // 0x1409a9321: mov rbx, rax
    rbx = v3211;

    // 0x1409a9324: shr rbx, 0x20
    rbx = t31;

    // 0x1409a9328: shr rbx, cl
    rbx = t32;

    // 0x1409a932b: xor rbx, rax
    rbx = t33;

    // 0x1409a932e: imul rbx, r10
    rbx = t34;

    // 0x1409a9332: xor rbx, r14
    rbx = t35;

    // 0x1409a933f: xor rcx, rbx
    rcx = t36;

    // 0x1409a9342: or rcx, r9
    rcx = t37;

    // 0x1409a934f: sete al
    rax = t38;

    // 0x1409a9363: or r11, rax
    r11 = v3309;

    // 0x1409a9377: imul rax, r11
    rax = v3334;

    // 0x1409a9385: imul rcx, r11
    rcx = v3340;

    // 0x1409a9393: imul r9, r11
    r9 = v3346;

    // 0x1409a93a1: imul r10, r11
    r10 = v3352;

    // 0x1409a93da: mov rbx, r9
    rbx = v3402;

    // 0x1409a9405: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x1409a940c: mov r10, rcx
    r10 = v3453;

    // 0x1409a9479: mov rbx, r9
    rbx = v3569;

    // 0x1409a948a: mov r9, qword ptr [r13]
    r9 = v2710;

    // 0x1409a9492: mov r9, qword ptr [r13 + 8]
    r9 = v2048;

    // 0x1409a949a: mov r9, qword ptr [r13 + 0x30]
    r9 = v2050;

    // 0x1409a94a5: mov r9, qword ptr [r13 + 0x50]
    r9 = v2054;

    // 0x1409a94ad: mov r9, qword ptr [r13 + 0x88]
    r9 = v2058;

    // 0x1409a94c9: mov r9, qword ptr [r13 + 0xf0]
    r9 = v2406;

    // 0x1409a94d7: mov r9, qword ptr [r13 + 0xf8]
    r9 = v2053;

    // 0x1409a94e5: mov r9, qword ptr [r13 + 0x100]
    r9 = v2055;

    // 0x1409a94f3: mov r9, qword ptr [r13 + 0x120]
    r9 = v2057;

    // 0x1409a9501: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x1409a9528: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x1409a968f: mov r12, qword ptr [rbp - 0x70]
    r12 = v2794;

    // 0x1409a9699: mov r11, qword ptr [rbp - 0x10]
    r11 = v2889;

    // 0x1409a96a4: sub rcx, r10
    rcx = v4195;

    // 0x1409a96b7: add rdi, r10
    rdi = v4221;

    // 0x1409a96be: add rdi, r8
    rdi = v4229;

    // 0x1409a96ce: mov rsi, rcx
    rsi = v4251;

    // 0x1409a96d5: sub rax, rsi
    rax = v4155;

    // 0x1409a96e5: sub rcx, rsi
    rcx = v4251;

    // 0x1409a96e8: add r14, rsi
    r14 = v4163;

    // 0x1409a96eb: mov rbx, qword ptr [rbp - 8]
    rbx = v2828;

    // 0x1409a96f3: sub rcx, r8
    rcx = v4283;

    // 0x1409a96f6: add r14, r8
    r14 = v4291;

    // 0x1409a96fd: add r14, rcx
    r14 = v4313;

    // 0x1409a9744: mov r11, r9
    r11 = v3798;

    // 0x1409a9747: xor r9, rax
    r9 = v4387;

    // 0x1409a974e: mov rcx, r9
    rcx = v4398;

    // 0x1409a9755: mov r10, r9
    r10 = v4398;

    // 0x1409a9763: add rsi, r8
    rsi = v4379;

    // 0x1409a9777: mov r8, r11
    r8 = v4389;

    // 0x1409a977a: mov r13, r11
    r13 = v4389;

    // 0x1409a977d: xor r8, rax
    r8 = v4450;

    // 0x1409a9784: mov rcx, r8
    rcx = v4463;

    // 0x1409a978b: mov r12, r8
    r12 = v4463;

    // 0x1409a979f: xor r11, r9
    r11 = v4492;

    // 0x1409a97a6: mov rcx, r11
    rcx = v4501;

    // 0x1409a97ad: mov rbx, r11
    rbx = v4501;

    // 0x1409a9806: mov r11, r13
    r11 = v4454;

    // 0x1409a9809: xor r11, r9
    r11 = v4616;

    // 0x1409a9810: mov rcx, r11
    rcx = v4638;

    // 0x1409a9817: mov rbx, r11
    rbx = v4638;

    // 0x1409a9858: mov r9, r13
    r9 = v4454;

    // 0x1409a985b: xor r9, rax
    r9 = v4730;

    // 0x1409a9862: mov rcx, r9
    rcx = v4741;

    // 0x1409a9869: mov r11, r9
    r11 = v4741;

    // 0x1409a9870: shr r11, cl
    r11 = v4756;

    // 0x1409a989d: mov r11, rcx
    r11 = v4825;

    // 0x1409a98aa: mov r12, qword ptr [rbp - 0x48]
    r12 = v3640;

    // 0x1409a98ae: mov r10, r12
    r10 = v4831;

    // 0x1409a98b1: xor r10, r9
    r10 = t39;

    // 0x1409a98b4: imul r10, r9
    r10 = t40;

    // 0x1409a98b8: mov rcx, r10
    rcx = v4842;

    // 0x1409a98bb: shr rcx, 0x3c
    rcx = t41;

    // 0x1409a98bf: mov rax, r10
    rax = v4842;

    // 0x1409a98c2: shr rax, 0x20
    rax = t42;

    // 0x1409a98c6: shr rax, cl
    rax = t43;

    // 0x1409a98cc: mov r13, r11
    r13 = v4871;

    // 0x1409a98d3: xor rax, r10
    rax = t44;

    // 0x1409a98d6: imul rax, r9
    rax = t45;

    // 0x1409a98e4: mov r11, r12
    r11 = v4831;

    // 0x1409a98e7: xor r11, r9
    r11 = t46;

    // 0x1409a98ea: imul r11, r9
    r11 = t47;

    // 0x1409a98ee: mov rcx, r11
    rcx = v4913;

    // 0x1409a98f1: shr rcx, 0x3c
    rcx = t48;

    // 0x1409a98f5: mov r10, r11
    r10 = v4913;

    // 0x1409a98f8: shr r10, 0x20
    r10 = t49;

    // 0x1409a98fc: shr r10, cl
    r10 = t50;

    // 0x1409a98ff: xor r10, r11
    r10 = t51;

    // 0x1409a9902: imul r10, r9
    r10 = t52;

    // 0x1409a9906: xor rax, r10
    rax = t53;

    // 0x1409a9913: mov r11, r12
    r11 = v4831;

    // 0x1409a9916: xor r11, r9
    r11 = t54;

    // 0x1409a9919: imul r11, r9
    r11 = t55;

    // 0x1409a991d: mov rcx, r11
    rcx = v4971;

    // 0x1409a9920: shr rcx, 0x3c
    rcx = t56;

    // 0x1409a9924: mov rbx, r11
    rbx = v4971;

    // 0x1409a9927: shr rbx, 0x20
    rbx = t57;

    // 0x1409a992b: shr rbx, cl
    rbx = t58;

    // 0x1409a9938: xor rcx, rax
    rcx = t59;

    // 0x1409a993b: xor rbx, r11
    rbx = t60;

    // 0x1409a993e: imul rbx, r9
    rbx = t61;

    // 0x1409a9942: xor rbx, r10
    rbx = t62;

    // 0x1409a994f: xor r9, rbx
    r9 = t63;

    // 0x1409a9952: or r9, rcx
    r9 = t64;

    // 0x1409a995f: mov r11, r12
    r11 = v4831;

    // 0x1409a9962: xor r11, rax
    r11 = t65;

    // 0x1409a9965: imul r11, rax
    r11 = t66;

    // 0x1409a9969: mov rcx, r11
    rcx = v5054;

    // 0x1409a996c: shr rcx, 0x3c
    rcx = t67;

    // 0x1409a9970: mov rbx, r11
    rbx = v5054;

    // 0x1409a9973: shr rbx, 0x20
    rbx = t68;

    // 0x1409a9977: shr rbx, cl
    rbx = t69;

    // 0x1409a997a: xor rbx, r11
    rbx = t70;

    // 0x1409a997d: imul rbx, rax
    rbx = t71;

    // 0x1409a9981: xor rbx, r10
    rbx = t72;

    // 0x1409a998e: xor rcx, rbx
    rcx = t73;

    // 0x1409a9998: mov r13, qword ptr [rbp - 0x10]
    r13 = v2889;

    // 0x1409a99ad: sub rax, r8
    rax = v5136;

    // 0x1409a99b7: or rcx, r9
    rcx = t74;

    // 0x1409a99cf: sete r11b
    r11 = t75;

    // 0x1409a99dd: mov r9, r12
    r9 = v4831;

    // 0x1409a99e0: xor r9, rdi
    r9 = t76;

    // 0x1409a99e3: imul r9, rdi
    r9 = t77;

    // 0x1409a99e7: mov rcx, r9
    rcx = v5192;

    // 0x1409a99ea: shr rcx, 0x3c
    rcx = t78;

    // 0x1409a99ee: mov rbx, r9
    rbx = v5192;

    // 0x1409a99f1: shr rbx, 0x20
    rbx = t79;

    // 0x1409a99f5: shr rbx, cl
    rbx = t80;

    // 0x1409a9a09: xor rbx, r9
    rbx = t81;

    // 0x1409a9a0c: imul rbx, rdi
    rbx = t82;

    // 0x1409a9a10: xor rbx, r10
    rbx = t83;

    // 0x1409a9a1a: add rax, r8
    rax = v5110;

    // 0x1409a9a1d: mov rcx, rbx
    rcx = v5252;

    // 0x1409a9a20: sub rcx, rax
    rcx = v5278;

    // 0x1409a9a2d: add rsi, rcx
    rsi = t84;

    // 0x1409a9a34: mov rbx, r11
    rbx = v5234;

    // 0x1409a9a37: add rsi, rax
    rsi = v5270;

    // 0x1409a9a44: mov r13, qword ptr [rbp - 0x98]
    r13 = v3653;

    // 0x1409a9a4b: mov r9, r13
    r9 = v5314;

    // 0x1409a9a4e: xor r9, rax
    r9 = t85;

    // 0x1409a9a51: imul r9, rax
    r9 = t86;

    // 0x1409a9a55: mov rcx, r9
    rcx = v5325;

    // 0x1409a9a58: shr rcx, 0x3c
    rcx = t87;

    // 0x1409a9a5c: mov r8, r9
    r8 = v5325;

    // 0x1409a9a5f: shr r8, 0x20
    r8 = t88;

    // 0x1409a9a63: shr r8, cl
    r8 = t89;

    // 0x1409a9a70: mov r11, r13
    r11 = v5314;

    // 0x1409a9a73: xor r11, r10
    r11 = t90;

    // 0x1409a9a76: imul r11, r10
    r11 = t91;

    // 0x1409a9a7a: mov rcx, r11
    rcx = v5365;

    // 0x1409a9a7d: shr rcx, 0x3c
    rcx = t92;

    // 0x1409a9a81: mov rdi, r11
    rdi = v5365;

    // 0x1409a9a84: shr rdi, 0x20
    rdi = t93;

    // 0x1409a9a88: shr rdi, cl
    rdi = t94;

    // 0x1409a9a8b: xor r8, r9
    r8 = t95;

    // 0x1409a9a8e: imul r8, rax
    r8 = t96;

    // 0x1409a9a92: xor rdi, r11
    rdi = t97;

    // 0x1409a9a95: imul rdi, r10
    rdi = t98;

    // 0x1409a9a99: xor r8, rdi
    r8 = t99;

    // 0x1409a9aa6: xor rax, r8
    rax = t100;

    // 0x1409a9ab3: mov r9, r13
    r9 = v5314;

    // 0x1409a9ab6: xor r9, r8
    r9 = t101;

    // 0x1409a9ab9: imul r9, r8
    r9 = t102;

    // 0x1409a9abd: mov rcx, r9
    rcx = v5443;

    // 0x1409a9ac0: shr rcx, 0x3c
    rcx = t103;

    // 0x1409a9ac4: mov r10, r9
    r10 = v5443;

    // 0x1409a9ac7: shr r10, 0x20
    r10 = t104;

    // 0x1409a9acb: shr r10, cl
    r10 = t105;

    // 0x1409a9ace: xor r10, r9
    r10 = t106;

    // 0x1409a9ad1: imul r10, r8
    r10 = t107;

    // 0x1409a9ad5: xor r10, rdi
    r10 = t108;

    // 0x1409a9ae2: xor r9, r10
    r9 = t109;

    // 0x1409a9aef: mov r10, r13
    r10 = v5314;

    // 0x1409a9af2: xor r10, r8
    r10 = t110;

    // 0x1409a9af5: imul r10, r8
    r10 = t111;

    // 0x1409a9af9: mov rcx, r10
    rcx = v5510;

    // 0x1409a9afc: shr rcx, 0x3c
    rcx = t112;

    // 0x1409a9b00: mov r11, r10
    r11 = v5510;

    // 0x1409a9b03: shr r11, 0x20
    r11 = t113;

    // 0x1409a9b07: shr r11, cl
    r11 = t114;

    // 0x1409a9b0a: or r9, rax
    r9 = t115;

    // 0x1409a9b0d: xor r11, r10
    r11 = t116;

    // 0x1409a9b10: imul r11, r8
    r11 = t117;

    // 0x1409a9b14: xor r11, rdi
    r11 = t118;

    // 0x1409a9b21: xor rax, r11
    rax = t119;

    // 0x1409a9b24: mov r10, qword ptr [rbp - 8]
    r10 = v2828;

    // 0x1409a9b38: sub r8, rsi
    r8 = v5584;

    // 0x1409a9b46: or rax, r9
    rax = t120;

    // 0x1409a9b4e: sete al
    rax = t121;

    // 0x1409a9b54: mov r14, rax
    r14 = v5622;

    // 0x1409a9b65: mov r9, r13
    r9 = v5314;

    // 0x1409a9b68: xor r9, rax
    r9 = t122;

    // 0x1409a9b6b: imul r9, rax
    r9 = t123;

    // 0x1409a9b6f: mov rcx, r9
    rcx = v5653;

    // 0x1409a9b72: shr rcx, 0x3c
    rcx = t124;

    // 0x1409a9b76: mov r10, r9
    r10 = v5653;

    // 0x1409a9b79: shr r10, 0x20
    r10 = t125;

    // 0x1409a9b7d: shr r10, cl
    r10 = t126;

    // 0x1409a9b80: xor r10, r9
    r10 = t127;

    // 0x1409a9b83: imul r10, rax
    r10 = t128;

    // 0x1409a9b87: xor r10, rdi
    r10 = t129;

    // 0x1409a9b91: mov rcx, r10
    rcx = v5693;

    // 0x1409a9b94: sub rcx, rsi
    rcx = v5711;

    // 0x1409a9b97: sub rcx, r8
    rcx = v5713;

    // 0x1409a9ba4: add rax, rcx
    rax = t130;

    // 0x1409a9bb1: mov r11, qword ptr [rbp - 0x68]
    r11 = v2972;

    // 0x1409a9bb5: xor r11, rdi
    r11 = t131;

    // 0x1409a9bb8: imul r11, rdi
    r11 = t132;

    // 0x1409a9bbc: mov rcx, r11
    rcx = v5750;

    // 0x1409a9bbf: shr rcx, 0x3c
    rcx = t133;

    // 0x1409a9bc3: mov r9, r11
    r9 = v5750;

    // 0x1409a9bc6: shr r9, 0x20
    r9 = t134;

    // 0x1409a9bca: shr r9, cl
    r9 = t135;

    // 0x1409a9bcd: xor r9, r11
    r9 = t136;

    // 0x1409a9bd0: imul r9, rdi
    r9 = t137;

    // 0x1409a9bd4: xor r9, qword ptr [rbp - 0x18]
    r9 = t138;

    // 0x1409a9be4: add rcx, rsi
    rcx = v5304;

    // 0x1409a9be7: mov rdi, r9
    rdi = v5790;

    // 0x1409a9bea: sub rdi, rsi
    rdi = v5822;

    // 0x1409a9bed: sub rdi, r8
    rdi = v5824;

    // 0x1409a9bf0: sub rdi, rax
    rdi = v5832;

    // 0x1409a9c0b: sub rax, rcx
    rax = v5879;

    // 0x1409a9c12: sub rdi, rax
    rdi = v5840;

    // 0x1409a9c1f: add rdx, rdi
    rdx = t139;

    // 0x1409a9c22: add rcx, qword ptr [rbp - 0x78]
    rcx = v3601;

    // 0x1409a9c26: add rcx, rax
    rcx = v5911;

    // 0x1409a9c36: mov r12, qword ptr [rbp - 0x58]
    r12 = v3289;

    // 0x1409a9c3e: add rax, rdx
    rax = v5929;

    // 0x1409a9c4e: mov r11, qword ptr [rbp - 0x50]
    r11 = v4454;

    // 0x1409a9c55: mov rax, qword ptr [rbp - 0x28]
    rax = v4871;

    // 0x1409a9c83: mov rax, r13
    rax = v5314;

    // 0x1409a9c86: and rax, rdx
    rax = t140;

    // 0x1409a9c89: add rax, rax
    rax = t141;

    // 0x1409a9c8c: add rdx, r13
    rdx = t142;

    // 0x1409a9c8f: mov r10, r13
    r10 = v5314;

    // 0x1409a9c92: mov rdi, rdx
    rdi = v6025;

    // 0x1409a9c95: sub rdi, rax
    rdi = t143;

    // 0x1409a9ca2: mov r9, rdx
    r9 = v6025;

    // 0x1409a9ca5: and r9, rax
    r9 = t144;

    // 0x1409a9ca8: and rdi, rax
    rdi = t145;

    // 0x1409a9cab: mov r15, rbx
    r15 = v5302;

    // 0x1409a9cb5: mov rax, rbx
    rax = v5302;

    // 0x1409a9cb8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5118;

    // 0x1409a9cbc: or rax, rbx
    rax = v6078;

    // 0x1409a9cc6: sub r14, r11
    r14 = v6002;

    // 0x1409a9cc9: mov r13, qword ptr [rbp - 0x20]
    r13 = v3614;

    // 0x1409a9ccd: add r13, r14
    r13 = v6106;

    // 0x1409a9cd0: mov r8, r13
    r8 = v6108;

    // 0x1409a9cd7: mov rax, r10
    rax = v6033;

    // 0x1409a9cda: shr rax, 0x26
    rax = t146;

    // 0x1409a9cde: shr r10, 0x25
    r10 = t147;

    // 0x1409a9ce2: and r10d, 0x5bcd8e
    r10 = t148;

    // 0x1409a9ce9: shr rdx, 6
    rdx = t149;

    // 0x1409a9cf2: seta cl
    rcx = t150;

    // 0x1409a9cf5: or ecx, r10d
    rcx = t151;

    // 0x1409a9cfe: adc eax, 0
    rax = t152;

    // 0x1409a9d01: sub eax, ecx
    rax = t153;

    // 0x1409a9d03: add eax, 0x22de6c7
    rax = t154;

    // 0x1409a9d08: shl rax, 0x26
    rax = t155;

    // 0x1409a9d0c: add rax, rdi
    rax = t156;

    // 0x1409a9d0f: add rax, r14
    rax = v6220;

    // 0x1409a9d12: sub rax, r8
    rax = v6228;

    // 0x1409a9d15: mov r9, qword ptr [rbp - 0x30]
    r9 = v5594;

    // 0x1409a9d1d: mov r10, r12
    r10 = v5937;

    // 0x1409a9d20: mov rcx, r12
    rcx = v5937;

    // 0x1409a9d23: or rcx, qword ptr [rbp - 8]
    rcx = v5866;

    // 0x1409a9d2b: mov r12, qword ptr [rbp - 0x38]
    r12 = v5622;

    // 0x1409a9d2f: or rcx, r12
    rcx = v6272;

    // 0x1409a9d32: mov rdx, r13
    rdx = v6108;

    // 0x1409a9d35: sub rdx, r8
    rdx = v6281;

    // 0x1409a9d38: sub rdx, rax
    rdx = v6283;

    // 0x1409a9d3f: add rsi, r11
    rsi = v5981;

    // 0x1409a9d42: add rsi, r8
    rsi = v6118;

    // 0x1409a9d45: add rsi, rax
    rsi = v6246;

    // 0x1409a9d48: add rsi, rdx
    rsi = v6299;

    // 0x1409a9d4b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2792;

    // 0x1409a9d52: mov rax, qword ptr [rbp - 0x10]
    rax = v5943;

    // 0x1409a9d5d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4871;

    // 0x1409a9d61: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3640;

    // 0x1409a9d85: sub rcx, rsi
    rcx = t157;

    // 0x1409a9d92: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3627;

    // 0x1409a9d99: imul rdx, r8
    rdx = t158;

    // 0x1409a9da7: imul rdi, r8
    rdi = t159;

    // 0x1409a9dab: add r8, rcx
    r8 = t160;

    // 0x1409a9dae: add rdx, rcx
    rdx = t161;

    // 0x1409a9db1: add rdi, rcx
    rdi = t162;

    // 0x1409a9db4: add rax, rsi
    rax = v6363;

    // 0x1409a9db7: mov rcx, rbx
    rcx = v6078;

    // 0x1409a9dba: or rcx, r9
    rcx = v6244;

    // 0x1409a9dbd: mov rsi, r15
    rsi = v6063;

    // 0x1409a9dc0: or rsi, r12
    rsi = v6272;

    // 0x1409a9dc3: or rcx, rsi
    rcx = v6446;

    // 0x1409a9dca: sub rdx, r8
    rdx = v6411;

    // 0x1409a9dcd: sub rdi, r8
    rdi = v6419;

    // 0x1409a9dd0: add rax, r8
    rax = v6427;

    // 0x1409a9dd3: mov r15, qword ptr [rbp - 8]
    r15 = v5866;

    // 0x1409a9ddb: sub rdi, rdx
    rdi = v6472;

    // 0x1409a9dde: add rax, rdx
    rax = v6480;

    // 0x1409a9de5: add rax, rdi
    rax = v6502;

    // 0x1409a9dec: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3425;

    // 0x1409a9df3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3666;

    // 0x1409a9dfe: mov rax, qword ptr [rbp - 0xe8]
    rax = v3402;

    // 0x1409a9e08: add rdx, rdi
    rdx = v6537;

    // 0x1409a9e0b: add rdx, qword ptr [rbp - 0xf0]
    rdx = v3485;

    // 0x1409a9e19: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4454;

    // 0x1409a9e1d: mov r9, rdi
    r9 = v6575;

    // 0x1409a9e20: mov r11, qword ptr [rbp - 0x60]
    r11 = v3731;

    // 0x1409a9e24: or r9, r11
    r9 = v6579;

    // 0x1409a9e27: lea rdx, [rdi + r11]
    rdx = v6579;

    // 0x1409a9e2b: mov r8, rdx
    r8 = v6588;

    // 0x1409a9e3b: mov r9, r11
    r9 = v6579;

    // 0x1409a9e3e: and r9, r13
    r9 = t163;

    // 0x1409a9e41: and r8, r13
    r8 = t164;

    // 0x1409a9e44: shr r11, 0x24
    r11 = t165;

    // 0x1409a9e4f: or r12d, r11d
    r12 = t166;

    // 0x1409a9e55: adc edi, r11d
    rdi = t167;

    // 0x1409a9e5e: sbb edi, r12d
    rdi = t168;

    // 0x1409a9e68: shl rdi, 0x24
    rdi = t169;

    // 0x1409a9e6c: or rdi, rdx
    rdi = v6694;

    // 0x1409a9e6f: mov rax, rdi
    rax = v6701;

    // 0x1409a9e72: mov r8, rdi
    r8 = v6701;

    // 0x1409a9e75: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4871;

    // 0x1409a9e99: add rdx, r8
    rdx = v6710;

    // 0x1409a9e9c: sub rdi, r8
    rdi = t170;

    // 0x1409a9e9f: mov rax, qword ptr [rbp - 0x158]
    rax = v2796;

    // 0x1409a9ea6: add rax, rdi
    rax = t171;

    // 0x1409a9ea9: add rdi, qword ptr [rbp - 0x68]
    rdi = t172;

    // 0x1409a9eb1: add rdx, rax
    rdx = v6730;

    // 0x1409a9eb4: sub rdi, rax
    rdi = v6756;

    // 0x1409a9eb7: mov r10, qword ptr [rbp - 0x20]
    r10 = v6254;

    // 0x1409a9ebf: add rdi, rdx
    rdi = v6768;

    // 0x1409a9ec9: mov rax, qword ptr [rbp - 0xb8]
    rax = v4701;

    // 0x1409a9ed7: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4603;

    // 0x1409a9ede: or r11, rcx
    r11 = v6818;

    // 0x1409a9ef2: mov r9, qword ptr [rbp - 0x108]
    r9 = v3679;

    // 0x1409a9f0b: mov r8, r11
    r8 = v6844;

    // 0x1409a9f12: add r8, rdi
    r8 = v6840;

    // 0x1409a9f27: add rdx, r11
    rdx = v6864;

    // 0x1409a9f2e: add rax, r11
    rax = v6864;

    // 0x1409a9f31: mov r12, r15
    r12 = v6488;

    // 0x1409a9f38: add r8, rdx
    r8 = v6896;

    // 0x1409a9f3b: sub rax, rdx
    rax = v6886;

    // 0x1409a9f3e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3289;

    // 0x1409a9f46: add rax, r8
    rax = v6900;

    // 0x1409a9f50: mov rax, qword ptr [rbp - 0x110]
    rax = v3692;

    // 0x1409a9f57: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5166;

    // 0x1409a9f5e: sub rax, r15
    rax = v6941;

    // 0x1409a9f61: mov r8, qword ptr [rbp - 0x128]
    r8 = v3316;

    // 0x1409a9f68: imul rax, r8
    rax = v6945;

    // 0x1409a9f6c: add rax, r15
    rax = v6955;

    // 0x1409a9f76: mov rax, qword ptr [rbp - 0x80]
    rax = v2809;

    // 0x1409a9f81: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3705;

    // 0x1409a9f88: mov rax, rdi
    rax = v6997;

    // 0x1409a9f8b: and rdi, 0xffffffffffffff00
    rdi = t173;

    // 0x1409a9f92: or rdi, rdx
    rdi = t174;

    // 0x1409a9f9f: imul rdx, rdi
    rdx = t175;

    // 0x1409a9fa3: sub rax, r9
    rax = v6999;

    // 0x1409a9faa: sub rdx, r9
    rdx = v7017;

    // 0x1409a9fb1: sub rdx, rcx
    rdx = v7033;

    // 0x1409a9fb4: sub rax, rcx
    rax = v7021;

    // 0x1409a9fbb: add rdi, rdx
    rdi = v7059;

    // 0x1409a9fbe: sub rax, rdx
    rax = v7051;

    // 0x1409a9fc5: add rax, rdi
    rax = v7063;

    // 0x1409a9fcf: mov rcx, rbx
    rcx = v6712;

    // 0x1409a9fd2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3718;

    // 0x1409a9ff9: add rax, rdi
    rax = v7104;

    // 0x1409aa006: imul rcx, rdi
    rcx = t176;

    // 0x1409aa00a: add rcx, rdx
    rcx = v7132;

    // 0x1409aa00d: mov r12, qword ptr [rbp - 0x40]
    r12 = v5118;

    // 0x1409aa015: add rax, rcx
    rax = v7122;

    // 0x1409aa018: sub rdx, rcx
    rdx = v7118;

    // 0x1409aa025: imul rcx, rdi
    rcx = t177;

    // 0x1409aa029: mov r13, qword ptr [rbp - 0x30]
    r13 = v5594;

    // 0x1409aa02d: or rsi, r13
    rsi = v7172;

    // 0x1409aa034: add rcx, rdx
    rcx = v7168;

    // 0x1409aa037: add rax, rsi
    rax = v7150;

    // 0x1409aa03a: sub rcx, rsi
    rcx = v7185;

    // 0x1409aa041: add rcx, rax
    rcx = v7193;

    // 0x1409aa044: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3757;

    // 0x1409aa05c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3744;

    // 0x1409aa081: imul rdx, r8
    rdx = v7245;

    // 0x1409aa0ab: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3770;

    // 0x1409aa0b2: imul rax, rcx
    rax = t178;

    // 0x1409aa0b6: mov rdi, r15
    rdi = v6943;

    // 0x1409aa0b9: sub rcx, r15
    rcx = v7320;

    // 0x1409aa0bc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6080;

    // 0x1409aa0c3: or rdx, rbx
    rdx = v6712;

    // 0x1409aa0c6: mov rsi, rbx
    rsi = v6712;

    // 0x1409aa0cd: add rdi, rdx
    rdi = v7347;

    // 0x1409aa0d0: mov r8, rdx
    r8 = v7347;

    // 0x1409aa0d3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3731;

    // 0x1409aa0d7: sub rdx, rdi
    rdx = v7361;

    // 0x1409aa0de: add r8, rdx
    r8 = v7371;

    // 0x1409aa0e1: sub rcx, r8
    rcx = v7328;

    // 0x1409aa0e4: sub rax, rdi
    rax = v7322;

    // 0x1409aa0e7: sub rax, rdx
    rax = v7391;

    // 0x1409aa0ea: mov r15, qword ptr [rbp - 0x38]
    r15 = v5622;

    // 0x1409aa0f2: sub rcx, rax
    rcx = v7383;

    // 0x1409aa0f9: add rdx, rdi
    rdx = v7351;

    // 0x1409aa0fc: add rdx, rax
    rdx = v7409;

    // 0x1409aa0ff: add rdx, rcx
    rdx = v7421;

    // 0x1409aa109: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3381;

    // 0x1409aa110: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3783;

    // 0x1409aa11b: mov rax, qword ptr [rbp - 0x170]
    rax = v3360;

    // 0x1409aa125: add rdx, rcx
    rdx = v7464;

    // 0x1409aa128: add rdx, qword ptr [rbp - 0x178]
    rdx = v3502;

    // 0x1409aa147: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4552;

    // 0x1409aa155: add rax, rcx
    rax = v7515;

    // 0x1409aa158: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5252;

    // 0x1409aa15f: sub rdx, rax
    rdx = t179;

    // 0x1409aa16c: add rcx, rdx
    rcx = t180;

    // 0x1409aa16f: mov r8, qword ptr [rbp - 0x88]
    r8 = v5302;

    // 0x1409aa17a: add rcx, rax
    rcx = v7529;

    // 0x1409aa17d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5693;

    // 0x1409aa184: sub rdx, rcx
    rdx = t181;

    // 0x1409aa191: add rax, rdx
    rax = t182;

    // 0x1409aa198: mov r10, r15
    r10 = v7407;

    // 0x1409aa19b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5790;

    // 0x1409aa19f: sub rdx, rcx
    rdx = t183;

    // 0x1409aa1a2: add rcx, rax
    rcx = v7563;

    // 0x1409aa1a5: sub rdx, rax
    rdx = v7599;

    // 0x1409aa1b5: mov r15, qword ptr [rbp - 8]
    r15 = v5866;

    // 0x1409aa1bd: sub rdx, rax
    rdx = v7615;

    // 0x1409aa1c0: mov rbx, rdx
    rbx = v7639;

    // 0x1409aa1cd: add rdx, rbx
    rdx = t184;

    // 0x1409aa1d8: add rcx, rax
    rcx = v7659;

    // 0x1409aa1e8: add rax, rdx
    rax = v7681;

    // 0x1409aa1fc: mov rcx, rsi
    rcx = v7345;

    // 0x1409aa21b: lea rdx, [rsi + rcx]
    rdx = v7722;

    // 0x1409aa223: sub rsi, rdx
    rsi = v7718;

    // 0x1409aa230: add rdi, rsi
    rdi = v7738;

    // 0x1409aa237: sub rsi, rdi
    rsi = v7730;

    // 0x1409aa244: add r8, rsi
    r8 = v7760;

    // 0x1409aa24b: sub rsi, r8
    rsi = v7752;

    // 0x1409aa24e: add rcx, rsi
    rcx = v7722;

    // 0x1409aa255: sub rsi, rcx
    rsi = v7774;

    // 0x1409aa262: add r9, rsi
    r9 = v7802;

    // 0x1409aa269: sub rsi, r9
    rsi = v7794;

    // 0x1409aa276: add r10, rsi
    r10 = v7824;

    // 0x1409aa27d: add rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x1409aa281: add rax, rdx
    rax = v7838;

    // 0x1409aa284: add rax, rdi
    rax = v7846;

    // 0x1409aa287: add rax, r8
    rax = v7854;

    // 0x1409aa28a: add rax, rcx
    rax = v7862;

    // 0x1409aa28d: add rax, r9
    rax = v7870;

    // 0x1409aa290: add rax, r10
    rax = v7878;

    // 0x1409aa2a4: mov r12, r14
    r12 = v6335;

    // 0x1409aa2ae: pop rbp
    rbp = v2057;

    // 0x1403975c4: mov rsp, r12
    rsp = v7912;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6327;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6514;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6790;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6922;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6959;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7083;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7213;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7441;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7946;

    // 0x14014ff7b: mov rax, rcx
    rax = v7940;

    // 0x14014ff88: mov r10, rsi
    r10 = v8074;

    // 0x14014ff8b: imul r10, r8
    r10 = t185;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8082;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t186;

    // 0x14014ff96: mov rcx, r10
    rcx = v8082;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t187;

    // 0x14014ff9d: shr rbx, cl
    rbx = t188;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7996;

    // 0x14014ffa3: xor rbx, r10
    rbx = t189;

    // 0x14014ffa6: imul rbx, r8
    rbx = t190;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t191;

    // 0x14014ffb1: or rax, r9
    rax = v7970;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t192;

    // 0x14014ffc9: neg rcx
    rcx = t193;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t194;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t195;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t196;

    // 0x14014fff8: imul rdx, rbx
    rdx = t197;

    // 0x140150003: sub r9, rdx
    r9 = t198;

    // 0x140150006: mov rdx, rax
    rdx = v8138;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x14047e68e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a2f638: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a2f649: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409a9189: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409a91a7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t283;
    *(uint8_t*)0x7fff001fecde = t284;
    *(uint8_t*)0x7fff001fecdd = t285;
    *(uint8_t*)0x7fff001fecdc = t286;
    *(uint8_t*)0x7fff001fecdb = t287;
    *(uint8_t*)0x7fff001fecda = t288;
    *(uint8_t*)0x7fff001fecd9 = t289;
    *(uint64_t*)0x7fff001fecd8 = v2796;

    // 0x1409a91c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x885a064d7b6c8fa2;

    // 0x1409a91c8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2828;

    // 0x1409a91d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e54ef7702599db1;

    // 0x1409a91e9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7e54ef7702599db2;

    // 0x1409a91fb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc92a80f31a9dc3e2;

    // 0x1409a9204: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2889;

    // 0x1409a9222: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1409a92c2: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t290;
    *(uint8_t*)0x7fff001fedce = t291;
    *(uint8_t*)0x7fff001fedcd = t292;
    *(uint8_t*)0x7fff001fedcc = t293;
    *(uint8_t*)0x7fff001fedcb = t294;
    *(uint8_t*)0x7fff001fedca = t295;
    *(uint8_t*)0x7fff001fedc9 = t296;
    *(uint64_t*)0x7fff001fedc8 = v2972;

    // 0x1409a92f5: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t297;
    *(uint8_t*)0x7fff001fee1e = t298;
    *(uint8_t*)0x7fff001fee1d = t299;
    *(uint8_t*)0x7fff001fee1c = t300;
    *(uint8_t*)0x7fff001fee1b = t301;
    *(uint8_t*)0x7fff001fee1a = t302;
    *(uint8_t*)0x7fff001fee19 = t303;
    *(uint64_t*)0x7fff001fee18 = v3033;

    // 0x1409a9357: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3289;

    // 0x1409a9366: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3316;

    // 0x1409a93b2: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3360;

    // 0x1409a93c6: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3381;

    // 0x1409a93dd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3402;

    // 0x1409a93f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3425;

    // 0x1409a942d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3485;

    // 0x1409a943f: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3502;

    // 0x1409a9457: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x3a;
    *(uint8_t*)0x7fff001fece6 = 0xd;
    *(uint8_t*)0x7fff001fece5 = 0xc7;
    *(uint8_t*)0x7fff001fece4 = 0x89;
    *(uint8_t*)0x7fff001fece3 = 0xe9;
    *(uint8_t*)0x7fff001fece2 = 0x34;
    *(uint8_t*)0x7fff001fece1 = 0xfe;
    *(uint64_t*)0x7fff001fece0 = v3523;

    // 0x1409a946e: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x8f;
    *(uint8_t*)0x7fff001fecf6 = 0xc2;
    *(uint8_t*)0x7fff001fecf5 = 0x93;
    *(uint8_t*)0x7fff001fecf4 = 0x33;
    *(uint8_t*)0x7fff001fecf3 = 0xb8;
    *(uint8_t*)0x7fff001fecf2 = 0xf4;
    *(uint8_t*)0x7fff001fecf1 = 0x39;
    *(uint64_t*)0x7fff001fecf0 = v3550;

    // 0x1409a947c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v3569;

    // 0x1409a9483: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1409a948e: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x6b;
    *(uint8_t*)0x7fff001fedbe = 0x3b;
    *(uint8_t*)0x7fff001fedbd = 0x12;
    *(uint8_t*)0x7fff001fedbc = 0xa1;
    *(uint8_t*)0x7fff001fedbb = 0xa4;
    *(uint8_t*)0x7fff001fedba = 0xe3;
    *(uint8_t*)0x7fff001fedb9 = 0x6c;
    *(uint64_t*)0x7fff001fedb8 = v3601;

    // 0x1409a9496: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t304;
    *(uint8_t*)0x7fff001fee16 = t305;
    *(uint8_t*)0x7fff001fee15 = t306;
    *(uint8_t*)0x7fff001fee14 = t307;
    *(uint8_t*)0x7fff001fee13 = t308;
    *(uint8_t*)0x7fff001fee12 = t309;
    *(uint8_t*)0x7fff001fee11 = t310;
    *(uint64_t*)0x7fff001fee10 = v3614;

    // 0x1409a949e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t311;
    *(uint8_t*)0x7fff001fed5e = t312;
    *(uint8_t*)0x7fff001fed5d = t313;
    *(uint8_t*)0x7fff001fed5c = t314;
    *(uint8_t*)0x7fff001fed5b = t315;
    *(uint8_t*)0x7fff001fed5a = t316;
    *(uint8_t*)0x7fff001fed59 = t317;
    *(uint64_t*)0x7fff001fed58 = v3627;

    // 0x1409a94a9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t318;
    *(uint8_t*)0x7fff001fedee = t319;
    *(uint8_t*)0x7fff001feded = t320;
    *(uint8_t*)0x7fff001fedec = t321;
    *(uint8_t*)0x7fff001fedeb = t322;
    *(uint8_t*)0x7fff001fedea = t323;
    *(uint8_t*)0x7fff001fede9 = t324;
    *(uint64_t*)0x7fff001fede8 = v3640;

    // 0x1409a94b4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v3653;

    // 0x1409a94c2: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3666;

    // 0x1409a94d0: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3679;

    // 0x1409a94de: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t332;
    *(uint8_t*)0x7fff001fed26 = t333;
    *(uint8_t*)0x7fff001fed25 = t334;
    *(uint8_t*)0x7fff001fed24 = t335;
    *(uint8_t*)0x7fff001fed23 = t336;
    *(uint8_t*)0x7fff001fed22 = t337;
    *(uint8_t*)0x7fff001fed21 = t338;
    *(uint64_t*)0x7fff001fed20 = v3692;

    // 0x1409a94ec: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t339;
    *(uint8_t*)0x7fff001fed1e = t340;
    *(uint8_t*)0x7fff001fed1d = t341;
    *(uint8_t*)0x7fff001fed1c = t342;
    *(uint8_t*)0x7fff001fed1b = t343;
    *(uint8_t*)0x7fff001fed1a = t344;
    *(uint8_t*)0x7fff001fed19 = t345;
    *(uint64_t*)0x7fff001fed18 = v3705;

    // 0x1409a94fa: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t346;
    *(uint8_t*)0x7fff001fed16 = t347;
    *(uint8_t*)0x7fff001fed15 = t348;
    *(uint8_t*)0x7fff001fed14 = t349;
    *(uint8_t*)0x7fff001fed13 = t350;
    *(uint8_t*)0x7fff001fed12 = t351;
    *(uint8_t*)0x7fff001fed11 = t352;
    *(uint64_t*)0x7fff001fed10 = v3718;

    // 0x1409a9508: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t353;
    *(uint8_t*)0x7fff001fedd6 = t354;
    *(uint8_t*)0x7fff001fedd5 = t355;
    *(uint8_t*)0x7fff001fedd4 = t356;
    *(uint8_t*)0x7fff001fedd3 = t357;
    *(uint8_t*)0x7fff001fedd2 = t358;
    *(uint8_t*)0x7fff001fedd1 = t359;
    *(uint64_t*)0x7fff001fedd0 = v3731;

    // 0x1409a9513: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3744;

    // 0x1409a9521: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3757;

    // 0x1409a952f: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t360;
    *(uint8_t*)0x7fff001fecd6 = t361;
    *(uint8_t*)0x7fff001fecd5 = t362;
    *(uint8_t*)0x7fff001fecd4 = t363;
    *(uint8_t*)0x7fff001fecd3 = t364;
    *(uint8_t*)0x7fff001fecd2 = t365;
    *(uint8_t*)0x7fff001fecd1 = t366;
    *(uint64_t*)0x7fff001fecd0 = v3770;

    // 0x1409a953d: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3783;

    // 0x1409a95ac: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint8_t*)0x7fff001feca8 = 0xff;
    *(uint8_t*)0x7fff001feca7 = 0x8f;
    *(uint8_t*)0x7fff001feca6 = 0xc2;
    *(uint8_t*)0x7fff001feca5 = 0x93;
    *(uint8_t*)0x7fff001feca4 = 0x33;
    *(uint128_t*)0x7fff001feca0 = 0xffffffffffffffff8fc29333b8f43900;

    // 0x1409a960a: mov word ptr [rdi + rsi], ax
    *(uint16_t*)0x7fff001feca0 = 0xf700;

    // 0x1409a963c: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x7fff001feca3 = 0xb8;
    *(uint8_t*)0x7fff001feca2 = 0xeb;
    *(uint8_t*)0x7fff001feca1 = 0xc5;
    *(uint32_t*)0x7fff001feca0 = 0xb8ebc500;

    // 0x1409a97c8: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x99;
    *(uint8_t*)0x7fff001fed36 = 0xd3;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0x46;
    *(uint8_t*)0x7fff001fed33 = 0x6f;
    *(uint8_t*)0x7fff001fed32 = 0x3d;
    *(uint8_t*)0x7fff001fed31 = 0xa2;
    *(uint64_t*)0x7fff001fed30 = v4552;

    // 0x1409a97f1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4603;

    // 0x1409a9802: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4454;

    // 0x1409a983f: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4701;

    // 0x1409a988c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x785e3bbe587c7b3b;

    // 0x1409a9893: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4812;

    // 0x1409a98cf: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4871;

    // 0x1409a999f: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5118;

    // 0x1409a99c8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5166;

    // 0x1409a9a02: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4431;

    // 0x1409a9a13: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t367;
    *(uint8_t*)0x7fff001fed6e = t368;
    *(uint8_t*)0x7fff001fed6d = t369;
    *(uint8_t*)0x7fff001fed6c = t370;
    *(uint8_t*)0x7fff001fed6b = t371;
    *(uint8_t*)0x7fff001fed6a = t372;
    *(uint8_t*)0x7fff001fed69 = t373;
    *(uint64_t*)0x7fff001fed68 = v5252;

    // 0x1409a9b3e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5594;

    // 0x1409a9b57: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5622;

    // 0x1409a9b8a: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t374;
    *(uint8_t*)0x7fff001fed8e = t375;
    *(uint8_t*)0x7fff001fed8d = t376;
    *(uint8_t*)0x7fff001fed8c = t377;
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint64_t*)0x7fff001fed88 = v5693;

    // 0x1409a9bd8: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t381;
    *(uint8_t*)0x7fff001fee1e = t382;
    *(uint8_t*)0x7fff001fee1d = t383;
    *(uint8_t*)0x7fff001fee1c = t384;
    *(uint8_t*)0x7fff001fee1b = t385;
    *(uint8_t*)0x7fff001fee1a = t386;
    *(uint8_t*)0x7fff001fee19 = t387;
    *(uint64_t*)0x7fff001fee18 = v5790;

    // 0x1409a9bf3: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x6b;
    *(uint8_t*)0x7fff001fedb6 = 0xba;
    *(uint8_t*)0x7fff001fedb5 = 0xb2;
    *(uint8_t*)0x7fff001fedb4 = 0x3a;
    *(uint8_t*)0x7fff001fedb3 = 0x2e;
    *(uint8_t*)0x7fff001fedb2 = 0xd8;
    *(uint8_t*)0x7fff001fedb1 = 0x1a;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x1409a9bfd: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5866;

    // 0x1409a9c41: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xa8;
    *(uint8_t*)0x7fff001fee26 = 0x43;
    *(uint8_t*)0x7fff001fee25 = 0xcf;
    *(uint8_t*)0x7fff001fee24 = 0x9d;
    *(uint8_t*)0x7fff001fee23 = 0xc;
    *(uint8_t*)0x7fff001fee22 = 0x50;
    *(uint8_t*)0x7fff001fee21 = 0x59;
    *(uint64_t*)0x7fff001fee20 = v5943;

    // 0x1409a9cae: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5302;

    // 0x1409a9cbf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6080;

    // 0x1409a9ce2: and r10d, 0x5bcd8e
    *(bytes<0>*)<sym> = t388;

    // 0x1409a9cef: cmp rdi, r9
    *(bytes<0>*)<sym> = t389;

    // 0x1409a9cf5: or ecx, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x1409a9cf8: cmp edx, 0x2d32cc89
    *(bytes<0>*)<sym> = t391;

    // 0x1409a9cfe: adc eax, 0
    *(bytes<0>*)<sym> = t392;

    // 0x1409a9d01: sub eax, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x1409a9d03: add eax, 0x22de6c7
    *(bytes<0>*)<sym> = t394;

    // 0x1409a9d27: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6254;

    // 0x1409a9d56: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0xa8;
    *(uint8_t*)0x7fff001fee46 = 0x43;
    *(uint8_t*)0x7fff001fee45 = 0xcf;
    *(uint8_t*)0x7fff001fee44 = 0x9d;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0x59;
    *(uint64_t*)0x7fff001fee40 = v6337;

    // 0x1409a9d59: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6327;

    // 0x1409a9de8: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v6514;

    // 0x1409a9e12: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6556;

    // 0x1409a9e4f: or r12d, r11d
    *(bytes<0>*)<sym> = t402;

    // 0x1409a9e52: cmp r8, r9
    *(bytes<0>*)<sym> = t403;

    // 0x1409a9e55: adc edi, r11d
    *(bytes<0>*)<sym> = t404;

    // 0x1409a9e5b: cmp r8, rdx
    *(bytes<0>*)<sym> = v6611;

    // 0x1409a9e5e: sbb edi, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x1409a9e61: mov qword ptr [r14 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6543;

    // 0x1409a9ec2: mov qword ptr [r14 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t406;
    *(uint8_t*)0x7fff001fef2e = t407;
    *(uint8_t*)0x7fff001fef2d = t408;
    *(uint8_t*)0x7fff001fef2c = t409;
    *(uint8_t*)0x7fff001fef2b = t410;
    *(uint8_t*)0x7fff001fef2a = t411;
    *(uint8_t*)0x7fff001fef29 = t412;
    *(uint64_t*)0x7fff001fef28 = v6790;

    // 0x1409a9f49: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6922;

    // 0x1409a9f6f: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t413;
    *(uint8_t*)0x7fff001fef3e = t414;
    *(uint8_t*)0x7fff001fef3d = t415;
    *(uint8_t*)0x7fff001fef3c = t416;
    *(uint8_t*)0x7fff001fef3b = t417;
    *(uint8_t*)0x7fff001fef3a = t418;
    *(uint8_t*)0x7fff001fef39 = t419;
    *(uint64_t*)0x7fff001fef38 = v6959;

    // 0x1409a9fc8: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7083;

    // 0x1409aa076: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v7213;

    // 0x1409aa093: mov qword ptr [r14 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v7288;

    // 0x1409aa09a: mov qword ptr [r14 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7280;

    // 0x1409aa102: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7441;

    // 0x1409aa12f: mov qword ptr [r14 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7483;

    // 0x1409aa136: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7470;

    // 0x1409aa1eb: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7689;

    // 0x1403975c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x1403975cc;

    // 0x1403975d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x1403975d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t427;
    *(uint8_t*)0x7fff001feff6 = t428;
    *(uint8_t*)0x7fff001feff5 = t429;
    *(uint8_t*)0x7fff001feff4 = t430;
    *(uint8_t*)0x7fff001feff3 = t431;
    *(uint8_t*)0x7fff001feff2 = t432;
    *(uint8_t*)0x7fff001feff1 = t433;
    *(uint64_t*)0x7fff001feff0 = v7952;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t434;
    *(uint8_t*)0x7fff001fefee = t435;
    *(uint8_t*)0x7fff001fefed = t436;
    *(uint8_t*)0x7fff001fefec = t437;
    *(uint8_t*)0x7fff001fefeb = t438;
    *(uint8_t*)0x7fff001fefea = t439;
    *(uint8_t*)0x7fff001fefe9 = t440;
    *(uint64_t*)0x7fff001fefe8 = v7960;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t441;
    *(uint8_t*)0x7fff001fefe6 = t442;
    *(uint8_t*)0x7fff001fefe5 = t443;
    *(uint8_t*)0x7fff001fefe4 = t444;
    *(uint8_t*)0x7fff001fefe3 = t445;
    *(uint8_t*)0x7fff001fefe2 = t446;
    *(uint8_t*)0x7fff001fefe1 = t447;
    *(uint64_t*)0x7fff001fefe0 = v7992;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t448;
    *(uint8_t*)0x7fff001fefde = t449;
    *(uint8_t*)0x7fff001fefdd = t450;
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint64_t*)0x7fff001fefd8 = v7990;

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
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;
```
