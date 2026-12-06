# Devirtualized pseudocode — chain bdll_1803c987e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c987e` |
| seed | `0x851774d7f149d648` |
| insns_emulated | `4000` |
| expected_insns | `1271` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2942 |
| raw mem_writes | 4459 |
| stmts after lifting | 7401 |
| constant-only writes before fold | 5518 |
| constant-only writes after fold  | 5518 |
| byte-stores coalesced | 304 |
| stmts killed by DCE | 4635 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x5b4
```

## CSE common sub-expressions

```
    t1 = (v3470 - v3730)
    t2 = (v3792 - v3788)
    t3 = (v3808 + v3800)
    t4 = (v3828 + v3836)
    t5 = (v3908 * v3403)
    t6 = (v3916 & v3914)
    t7 = (v3925 & v3914)
    t8 = (v3934 + 0xc)
    t9 = (v3951 >> 0x22)
   t10 = zext<?>(v3960)
   t11 = (v3936 & v3914)
   t12 = zext<?>(v4001)
   t13 = (v4002 << 0x22)
   t14 = (v3986 - v3874)
   t15 = (v4017 + v4010)
   t16 = zext<?>(v4172)
   t17 = (v4192 & v4194)
   t18 = (v4220 + 0xc)
   t19 = (v4222 & v4194)
   t20 = zext<?>(v4245)
   t21 = (v4246 << 0x22)
   t22 = (v4230 - v3874)
   t23 = (v4261 + v4254)
   t24 = (v5227 ^ v5223)
   t25 = (v5229 * v5223)
   t26 = (v5240 >> 0x3c)
   t27 = (v5249 >> 0x20)
   t28 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t29 = (v5258 ^ v5236)
   t30 = (v5274 ^ v5272)
   t31 = (v5276 * v5272)
   t32 = (v5287 >> 0x3c)
   t33 = (v5296 >> 0x20)
   t34 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t35 = (v5265 * v5223)
   t36 = (v5305 ^ v5283)
   t37 = (v5316 * v5272)
   t38 = (v5312 ^ v5323)
   t39 = concat(0xe8dddb13744bb7, ((v5346 == 1) ? 0x1 : 0x0))
   t40 = (v5356 ^ v5354)
   t41 = (v5358 * v5354)
   t42 = (v5369 >> 0x3c)
   t43 = (v5378 >> 0x20)
   t44 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t45 = (v5387 ^ v5365)
   t46 = (v5394 * v5354)
   t47 = (v5401 ^ v5323)
   t48 = concat(0x0, ((v5431 == 1) ? 0x1 : 0x0))
   t49 = (v5225 ^ v5439)
   t50 = (v5441 * v5439)
   t51 = (v5452 >> 0x3c)
   t52 = (v5461 >> 0x20)
   t53 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t54 = (v5470 ^ v5448)
   t55 = (v5477 * v5439)
   t56 = zext<?>(v5488)
   t57 = concat(extract<63:8>(v5489), (((v5431 == 1) ? 0x1 : 0x0) & ((v5346 == 1) ? 0x1 : 0x0)))
   t58 = (v5484 ^ v5323)
   t59 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5535)
   t61 = zext<?>(v5538)
   t62 = (v5539 * v5215)
   t63 = (v5557 + v4760)
   t64 = (v5561 - v5569)
   t65 = (v5571 - v5072)
   t66 = (v5579 - v5327)
   t67 = (v5643 ^ v5639)
   t68 = (v5645 * v5639)
   t69 = (v5656 >> 0x3c)
   t70 = (v5665 >> 0x20)
   t71 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
   t72 = (v5674 ^ v5652)
   t73 = (v5685 * v5639)
   t74 = (v5700 ^ v5698)
   t75 = (v5702 * v5698)
   t76 = (v5713 >> 0x3c)
   t77 = (v5722 >> 0x20)
   t78 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t79 = (v5740 ^ v5738)
   t80 = (v5742 * v5738)
   t81 = (v5753 >> 0x3c)
   t82 = (v5762 >> 0x20)
   t83 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
   t84 = (v5731 ^ v5709)
   t85 = (v5778 * v5698)
   t86 = (v5771 ^ v5749)
   t87 = (v5789 * v5738)
   t88 = (v5796 ^ v5785)
   t89 = (v5807 ^ v5800)
   t90 = (v5818 ^ v5816)
   t91 = (v5820 * v5816)
   t92 = (v5831 >> 0x3c)
   t93 = (v5840 >> 0x20)
   t94 = (v5842 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
   t95 = (v5849 ^ v5827)
   t96 = (v5856 * v5816)
   t97 = (v5863 ^ v5785)
   t98 = (v5874 ^ v5867)
   t99 = (v5696 ^ v5785)
  t100 = (v6039 + v6019)
  t101 = (v5876 | v5809)
  t102 = concat(extract<63:8>(v5809), ((v6062 == 1) ? 0x1 : 0x0))
  t103 = (v6068 ^ v6066)
  t104 = (v6070 * v6066)
  t105 = (v6081 >> 0x3c)
  t106 = (v6090 >> 0x20)
  t107 = (v6092 >> (zext<64>(extract<7:0>(v6083)) & 0x3f))
  t108 = (v6099 ^ v6077)
  t109 = (v6106 * v6066)
  t110 = (v6113 ^ v5785)
  t111 = concat(0x0, (0x1 & ((v6062 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, ((v6139 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6146)
  t114 = zext<?>(v6149)
  t115 = (v6055 * v6157)
  t116 = (v6015 - v6431)
  t117 = (v6465 + v6457)
  t118 = (v6457 + v6597)
  t119 = (v6615 - v6488)
  t120 = (v6625 + v6617)
  t121 = (v6652 - v6639)
  t122 = (v6662 + v6654)
  t123 = (v7022 ^ v7020)
  t124 = (v7024 * v7020)
  t125 = (v7035 >> 0x3c)
  t126 = (v7044 >> 0x20)
  t127 = (v7046 >> (zext<64>(extract<7:0>(v7037)) & 0x3f))
  t128 = (v7053 ^ v7031)
  t129 = (v7071 * v7020)
  t130 = (v7078 ^ v5323)
  t131 = (v7082 + v6457)
  t132 = (v7089 - v6488)
  t133 = (v7121 + v7113)
  t134 = (v7133 + v6431)
  t135 = (v7141 + v6639)
  t136 = (v7207 - v7199)
  t137 = (v7217 + v7209)
  t138 = concat(extract<63:8>(v6488), 0x1c)
  t139 = zext<?>(v7229)
  t140 = concat(extract<63:8>(v7230), 0x1c)
  t141 = (v7367 * v7369)
  t142 = (v7375 * v7371)
  t143 = (v7381 * v7383)
  t144 = (v7389 - v7369)
  t145 = (v7377 - v7409)
  t146 = (v7429 + v7383)
  t147 = (v7437 + 0x1)
  t148 = (v7385 + v7399)
  t149 = (v7391 + v7460)
  t150 = (v7462 - v7409)
  t151 = (v7452 + v7409)
  t152 = (v7775 - v7777)
  t153 = (v8155 | v5972)
  t154 = (v8172 * v8157)
  t155 = (v8232 - v8193)
  t156 = (v8278 ^ v8274)
  t157 = (v8280 * v8274)
  t158 = (v8291 >> 0x3c)
  t159 = (v8300 >> 0x20)
  t160 = (v8302 >> (zext<64>(extract<7:0>(v8293)) & 0x3f))
  t161 = (v8276 ^ v8320)
  t162 = (v8322 * v8320)
  t163 = (v8333 >> 0x3c)
  t164 = (v8342 >> 0x20)
  t165 = (v8344 >> (zext<64>(extract<7:0>(v8335)) & 0x3f))
  t166 = zext<?>(v8358)
  t167 = zext<?>(v8366)
  t168 = zext<?>(v8371)
  t169 = zext<?>(v8379)
  t170 = zext<?>(v8384)
  t171 = concat(extract<63:8>(v8385), (extract<7:0>(v8384) ^ 0x76))
  t172 = concat(extract<63:8>(v8385), ((extract<7:0>(v8384) ^ 0x76) + 0xef))
  t173 = zext<?>(v8407)
  t174 = (v8425 - v8193)
  t175 = (v8433 - v8193)
  t176 = (v8441 + v8193)
  t177 = (v8449 - v8316)
  t178 = (v8457 - v8316)
  t179 = (v8465 + v8316)
  t180 = (v7768 - v8533)
  t181 = zext<?>(v8562)
  t182 = concat(extract<63:8>(v8563), (((v5513 == 1) ? 0x1 : 0x0) & ((v5346 == 1) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v8563), 0x1)
  t184 = (0x70e3 + (v8624 + v8626))
  t185 = (v8846 + v6019)
  t186 = (v8854 * v8872)
  t187 = (v8840 - v8874)
  t188 = (v8864 + v8878)
  t189 = (v8908 + v8900)
  t190 = (v8924 + v8874)
  t191 = (v8948 + v8940)
  t192 = (v9003 * v8872)
  t193 = (v8999 - v9005)
  t194 = (v9017 + v9009)
  t195 = (v9009 - v9027)
  t196 = (v9039 + v9031)
  t197 = (v8624 + v9053)
  t198 = (v9083 + v9081)
  t199 = (v9097 + v9005)
  t200 = (v9105 + v9027)
  t201 = (v9149 + v9147)
  t202 = (v9151 + v8628)
  t203 = zext<?>(v9377)
  t204 = (v15627 + v15676)
  t205 = (v15689 - v15584)
  t206 = (v15697 - v15653)
  t207 = (v15727 + v15713)
  t208 = (v16789 + v9488)
  t209 = (v18359 + v18369)
  t210 = (v18451 + v15676)
  t211 = (v18465 + v18455)
  t212 = (v18477 + v18443)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2247)
  t270 = extract<55:48>(v2247)
  t271 = extract<47:40>(v2247)
  t272 = extract<39:32>(v2247)
  t273 = extract<31:24>(v2247)
  t274 = extract<23:16>(v2247)
  t275 = extract<15:8>(v2247)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v3390)
  t298 = extract<55:48>(v3390)
  t299 = extract<47:40>(v3390)
  t300 = extract<39:32>(v3390)
  t301 = extract<31:24>(v3390)
  t302 = extract<23:16>(v3390)
  t303 = extract<15:8>(v3390)
  t304 = extract<63:56>(v3403)
  t305 = extract<55:48>(v3403)
  t306 = extract<47:40>(v3403)
  t307 = extract<39:32>(v3403)
  t308 = extract<31:24>(v3403)
  t309 = extract<23:16>(v3403)
  t310 = extract<15:8>(v3403)
  t311 = extract<63:56>(v3416)
  t312 = extract<55:48>(v3416)
  t313 = extract<47:40>(v3416)
  t314 = extract<39:32>(v3416)
  t315 = extract<31:24>(v3416)
  t316 = extract<23:16>(v3416)
  t317 = extract<15:8>(v3416)
  t318 = extract<63:56>(v3431)
  t319 = extract<55:48>(v3431)
  t320 = extract<47:40>(v3431)
  t321 = extract<39:32>(v3431)
  t322 = extract<31:24>(v3431)
  t323 = extract<23:16>(v3431)
  t324 = extract<15:8>(v3431)
  t325 = extract<63:56>(v3444)
  t326 = extract<55:48>(v3444)
  t327 = extract<47:40>(v3444)
  t328 = extract<39:32>(v3444)
  t329 = extract<31:24>(v3444)
  t330 = extract<23:16>(v3444)
  t331 = extract<15:8>(v3444)
  t332 = extract<63:56>(v3472)
  t333 = extract<55:48>(v3472)
  t334 = extract<47:40>(v3472)
  t335 = extract<39:32>(v3472)
  t336 = extract<31:24>(v3472)
  t337 = extract<23:16>(v3472)
  t338 = extract<15:8>(v3472)
  t339 = extract<63:56>(v3840)
  t340 = extract<55:48>(v3840)
  t341 = extract<47:40>(v3840)
  t342 = extract<39:32>(v3840)
  t343 = extract<31:24>(v3840)
  t344 = extract<23:16>(v3840)
  t345 = extract<15:8>(v3840)
  t346 = extract<31:0>(v3953)
  t347 = (v3986 - 0xc)
  t348 = (v3960 + zext<?>(v3995))
  t349 = extract<63:56>(v3910)
  t350 = extract<55:48>(v3910)
  t351 = extract<47:40>(v3910)
  t352 = extract<39:32>(v3910)
  t353 = extract<31:24>(v3910)
  t354 = extract<23:16>(v3910)
  t355 = extract<15:8>(v3910)
  t356 = (v4230 - 0xc)
  t357 = (v4172 + zext<?>(v4239))
  t358 = (v5331 - v5338)
  t359 = ((v5346 == 1) ? 0x1 : 0x0)
  t360 = extract<63:56>(v5323)
  t361 = extract<55:48>(v5323)
  t362 = extract<47:40>(v5323)
  t363 = extract<39:32>(v5323)
  t364 = extract<31:24>(v5323)
  t365 = extract<23:16>(v5323)
  t366 = extract<15:8>(v5323)
  t367 = (v5405 - v5423)
  t368 = ((v5431 == 1) ? 0x1 : 0x0)
  t369 = extract<31:0>(v5433)
  t370 = (v5498 - v5505)
  t371 = extract<31:0>(v5525)
  t372 = (((v5431 == 1) ? 0x1 : 0x0) & ((v5346 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v5534)
  t374 = (v5535 & extract<31:0>(v5525))
  t375 = extract<63:56>(v5539)
  t376 = extract<55:48>(v5539)
  t377 = extract<47:40>(v5539)
  t378 = extract<39:32>(v5539)
  t379 = extract<31:24>(v5538)
  t380 = extract<23:16>(v5538)
  t381 = extract<15:8>(v5538)
  t382 = extract<63:56>(v6019)
  t383 = extract<55:48>(v6019)
  t384 = extract<47:40>(v6019)
  t385 = extract<39:32>(v6019)
  t386 = extract<31:24>(v6019)
  t387 = extract<23:16>(v6019)
  t388 = extract<15:8>(v6019)
  t389 = (v6117 - v6131)
  t390 = (0x1 & ((v6062 == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v6145)
  t392 = (extract<31:0>(v6143) & v6146)
  t393 = extract<63:56>(v6150)
  t394 = extract<55:48>(v6150)
  t395 = extract<47:40>(v6150)
  t396 = extract<39:32>(v6150)
  t397 = extract<31:24>(v6149)
  t398 = extract<23:16>(v6149)
  t399 = extract<15:8>(v6149)
  t400 = extract<63:56>(v6431)
  t401 = extract<55:48>(v6431)
  t402 = extract<47:40>(v6431)
  t403 = extract<39:32>(v6431)
  t404 = extract<31:24>(v6431)
  t405 = extract<23:16>(v6431)
  t406 = extract<15:8>(v6431)
  t407 = extract<63:56>(v6639)
  t408 = extract<55:48>(v6639)
  t409 = extract<47:40>(v6639)
  t410 = extract<39:32>(v6639)
  t411 = extract<31:24>(v6639)
  t412 = extract<23:16>(v6639)
  t413 = extract<15:8>(v6639)
  t414 = extract<63:56>(v7169)
  t415 = extract<55:48>(v7169)
  t416 = extract<47:40>(v7169)
  t417 = extract<39:32>(v7169)
  t418 = extract<31:24>(v7169)
  t419 = extract<23:16>(v7169)
  t420 = extract<15:8>(v7169)
  t421 = extract<31:0>(v7227)
  t422 = extract<63:56>(v7526)
  t423 = extract<55:48>(v7526)
  t424 = extract<47:40>(v7526)
  t425 = extract<39:32>(v7526)
  t426 = extract<31:24>(v7526)
  t427 = extract<23:16>(v7526)
  t428 = extract<15:8>(v7526)
  t429 = extract<63:56>(v7791)
  t430 = extract<55:48>(v7791)
  t431 = extract<47:40>(v7791)
  t432 = extract<39:32>(v7791)
  t433 = extract<31:24>(v7791)
  t434 = extract<23:16>(v7791)
  t435 = extract<15:8>(v7791)
  t436 = (extract<31:0>(v8287) ^ extract<31:0>(v8309))
  t437 = (v8358 * 0x22271ceb)
  t438 = (extract<31:0>(v8329) ^ extract<31:0>(v8351))
  t439 = (v8371 * 0x1dd4b251)
  t440 = (v8379 ^ v8366)
  t441 = extract<31:0>(v8399)
  t442 = extract<63:56>(v8628)
  t443 = extract<55:48>(v8628)
  t444 = extract<47:40>(v8628)
  t445 = extract<39:32>(v8628)
  t446 = extract<31:24>(v8628)
  t447 = extract<23:16>(v8628)
  t448 = extract<15:8>(v8628)
  t449 = extract<63:56>(v8656)
  t450 = extract<55:48>(v8656)
  t451 = extract<47:40>(v8656)
  t452 = extract<39:32>(v8656)
  t453 = extract<31:24>(v8656)
  t454 = extract<23:16>(v8656)
  t455 = extract<15:8>(v8656)
  t456 = extract<63:56>(v8682)
  t457 = extract<55:48>(v8682)
  t458 = extract<47:40>(v8682)
  t459 = extract<39:32>(v8682)
  t460 = extract<31:24>(v8682)
  t461 = extract<23:16>(v8682)
  t462 = extract<15:8>(v8682)
  t463 = extract<63:56>(v8525)
  t464 = extract<55:48>(v8525)
  t465 = extract<47:40>(v8525)
  t466 = extract<39:32>(v8525)
  t467 = extract<31:24>(v8525)
  t468 = extract<23:16>(v8525)
  t469 = extract<15:8>(v8525)
  t470 = extract<63:56>(v8547)
  t471 = extract<55:48>(v8547)
  t472 = extract<47:40>(v8547)
  t473 = extract<39:32>(v8547)
  t474 = extract<31:24>(v8547)
  t475 = extract<23:16>(v8547)
  t476 = extract<15:8>(v8547)
  t477 = extract<63:56>(v8962)
  t478 = extract<55:48>(v8962)
  t479 = extract<47:40>(v8962)
  t480 = extract<39:32>(v8962)
  t481 = extract<31:24>(v8962)
  t482 = extract<23:16>(v8962)
  t483 = extract<15:8>(v8962)
  t484 = extract<63:56>(v9215)
  t485 = extract<55:48>(v9215)
  t486 = extract<47:40>(v9215)
  t487 = extract<39:32>(v9215)
  t488 = extract<31:24>(v9215)
  t489 = extract<23:16>(v9215)
  t490 = extract<15:8>(v9215)
  t491 = extract<63:56>(v9219)
  t492 = extract<55:48>(v9219)
  t493 = extract<47:40>(v9219)
  t494 = extract<39:32>(v9219)
  t495 = extract<31:24>(v9219)
  t496 = extract<23:16>(v9219)
  t497 = extract<15:8>(v9219)
  t498 = extract<63:56>(v9239)
  t499 = extract<55:48>(v9239)
  t500 = extract<47:40>(v9239)
  t501 = extract<39:32>(v9239)
  t502 = extract<31:24>(v9239)
  t503 = extract<23:16>(v9239)
  t504 = extract<15:8>(v9239)
  t505 = extract<63:56>(v9235)
  t506 = extract<55:48>(v9235)
  t507 = extract<47:40>(v9235)
  t508 = extract<39:32>(v9235)
  t509 = extract<31:24>(v9235)
  t510 = extract<23:16>(v9235)
  t511 = extract<15:8>(v9235)
  t512 = extract<63:56>(v9193)
  t513 = extract<55:48>(v9193)
  t514 = extract<47:40>(v9193)
  t515 = extract<39:32>(v9193)
  t516 = extract<31:24>(v9193)
  t517 = extract<23:16>(v9193)
  t518 = extract<15:8>(v9193)
  t519 = extract<63:56>(v9249)
  t520 = extract<55:48>(v9249)
  t521 = extract<47:40>(v9249)
  t522 = extract<39:32>(v9249)
  t523 = extract<31:24>(v9249)
  t524 = extract<23:16>(v9249)
  t525 = extract<15:8>(v9249)
  t526 = extract<63:56>(v9227)
  t527 = extract<55:48>(v9227)
  t528 = extract<47:40>(v9227)
  t529 = extract<39:32>(v9227)
  t530 = extract<31:24>(v9227)
  t531 = extract<23:16>(v9227)
  t532 = extract<15:8>(v9227)
  t533 = extract<31:0>(v9207)
  t534 = extract<63:56>(v9479)
  t535 = extract<55:48>(v9479)
  t536 = extract<47:40>(v9479)
  t537 = extract<39:32>(v9479)
  t538 = extract<31:24>(v9479)
  t539 = extract<23:16>(v9479)
  t540 = extract<15:8>(v9479)
  t541 = extract<63:56>(v9473)
  t542 = extract<55:48>(v9473)
  t543 = extract<47:40>(v9473)
  t544 = extract<39:32>(v9473)
  t545 = extract<31:24>(v9473)
  t546 = extract<23:16>(v9473)
  t547 = extract<15:8>(v9473)
  t548 = extract<63:56>(v9494)
  t549 = extract<55:48>(v9494)
  t550 = extract<47:40>(v9494)
  t551 = extract<39:32>(v9494)
  t552 = extract<31:24>(v9494)
  t553 = extract<23:16>(v9494)
  t554 = extract<15:8>(v9494)
  t555 = extract<63:56>(v9491)
  t556 = extract<55:48>(v9491)
  t557 = extract<47:40>(v9491)
  t558 = extract<39:32>(v9491)
  t559 = extract<31:24>(v9491)
  t560 = extract<23:16>(v9491)
  t561 = extract<15:8>(v9491)
  t562 = extract<63:56>(v9221)
  t563 = extract<55:48>(v9221)
  t564 = extract<47:40>(v9221)
  t565 = extract<39:32>(v9221)
  t566 = extract<31:24>(v9221)
  t567 = extract<23:16>(v9221)
  t568 = extract<15:8>(v9221)
  t569 = extract<63:56>(v9686)
  t570 = extract<55:48>(v9686)
  t571 = extract<47:40>(v9686)
  t572 = extract<39:32>(v9686)
  t573 = extract<31:24>(v9686)
  t574 = extract<23:16>(v9686)
  t575 = extract<15:8>(v9686)
  t576 = extract<63:56>(v9482)
  t577 = extract<55:48>(v9482)
  t578 = extract<47:40>(v9482)
  t579 = extract<39:32>(v9482)
  t580 = extract<31:24>(v9482)
  t581 = extract<23:16>(v9482)
  t582 = extract<15:8>(v9482)
  t583 = extract<63:56>(v9488)
  t584 = extract<55:48>(v9488)
  t585 = extract<47:40>(v9488)
  t586 = extract<39:32>(v9488)
  t587 = extract<31:24>(v9488)
  t588 = extract<23:16>(v9488)
  t589 = extract<15:8>(v9488)
  t590 = extract<63:56>(v9476)
  t591 = extract<55:48>(v9476)
  t592 = extract<47:40>(v9476)
  t593 = extract<39:32>(v9476)
  t594 = extract<31:24>(v9476)
  t595 = extract<23:16>(v9476)
  t596 = extract<15:8>(v9476)
  t597 = extract<63:56>(v12393)
  t598 = extract<55:48>(v12393)
  t599 = extract<47:40>(v12393)
  t600 = extract<39:32>(v12393)
  t601 = extract<31:24>(v12393)
  t602 = extract<23:16>(v12393)
  t603 = extract<15:8>(v12393)
  t604 = extract<63:56>(v14222)
  t605 = extract<55:48>(v14222)
  t606 = extract<47:40>(v14222)
  t607 = extract<39:32>(v14222)
  t608 = extract<31:24>(v14222)
  t609 = extract<23:16>(v14222)
  t610 = extract<15:8>(v14222)
  t611 = extract<63:56>(v15551)
  t612 = extract<55:48>(v15551)
  t613 = extract<47:40>(v15551)
  t614 = extract<39:32>(v15551)
  t615 = extract<31:24>(v15551)
  t616 = extract<23:16>(v15551)
  t617 = extract<15:8>(v15551)
  t618 = extract<63:56>(v15676)
  t619 = extract<55:48>(v15676)
  t620 = extract<47:40>(v15676)
  t621 = extract<39:32>(v15676)
  t622 = extract<31:24>(v15676)
  t623 = extract<23:16>(v15676)
  t624 = extract<15:8>(v15676)
  t625 = extract<63:56>(v15735)
  t626 = extract<55:48>(v15735)
  t627 = extract<47:40>(v15735)
  t628 = extract<39:32>(v15735)
  t629 = extract<31:24>(v15735)
  t630 = extract<23:16>(v15735)
  t631 = extract<15:8>(v15735)
  t632 = extract<63:56>(v16818)
  t633 = extract<55:48>(v16818)
  t634 = extract<47:40>(v16818)
  t635 = extract<39:32>(v16818)
  t636 = extract<31:24>(v16818)
  t637 = extract<23:16>(v16818)
  t638 = extract<15:8>(v16818)
  t639 = extract<63:56>(v17819)
  t640 = extract<55:48>(v17819)
  t641 = extract<47:40>(v17819)
  t642 = extract<39:32>(v17819)
  t643 = extract<31:24>(v17819)
  t644 = extract<23:16>(v17819)
  t645 = extract<15:8>(v17819)
  t646 = extract<63:56>(v18373)
  t647 = extract<55:48>(v18373)
  t648 = extract<47:40>(v18373)
  t649 = extract<39:32>(v18373)
  t650 = extract<31:24>(v18373)
  t651 = extract<23:16>(v18373)
  t652 = extract<15:8>(v18373)
  t653 = extract<63:56>(v18481)
  t654 = extract<55:48>(v18481)
  t655 = extract<47:40>(v18481)
  t656 = extract<39:32>(v18481)
  t657 = extract<31:24>(v18481)
  t658 = extract<23:16>(v18481)
  t659 = extract<15:8>(v18481)
  t660 = extract<63:56>(v18650)
  t661 = extract<55:48>(v18650)
  t662 = extract<47:40>(v18650)
  t663 = extract<39:32>(v18650)
  t664 = extract<31:24>(v18650)
  t665 = extract<23:16>(v18650)
  t666 = extract<15:8>(v18650)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b77ca2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808b4d21: mov rbp, rsp
    rbp = v2770;

    // 0x1808b4d2b: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1808b4d30: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1808b4d3c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1808b4d5d: mov rsi, rcx
    rsi = v2818;

    // 0x1808b4d60: mov r9, rcx
    r9 = v2818;

    // 0x1808b4d63: xor rsi, rax
    rsi = v2820;

    // 0x1808b4d6a: mov rcx, rsi
    rcx = v2833;

    // 0x1808b4d71: mov rdi, rsi
    rdi = v2833;

    // 0x1808b4d89: mov r8, rdi
    r8 = v2871;

    // 0x1808b4d96: mov rsi, r9
    rsi = v2824;

    // 0x1808b4d99: xor rsi, rax
    rsi = v2877;

    // 0x1808b4da0: mov rcx, rsi
    rcx = v2888;

    // 0x1808b4da7: mov rdi, rsi
    rdi = v2888;

    // 0x1808b4dbb: mov r11, r8
    r11 = v2875;

    // 0x1808b4dd5: mov rdi, r9
    rdi = v2824;

    // 0x1808b4dd8: mov r14, r9
    r14 = v2824;

    // 0x1808b4ddf: xor rdi, r8
    rdi = v2946;

    // 0x1808b4de6: mov rcx, rdi
    rcx = v2970;

    // 0x1808b4ded: mov r9, rdi
    r9 = v2970;

    // 0x1808b4df7: mov rsi, rbx
    rsi = v2862;

    // 0x1808b4e3e: mov r8, r14
    r8 = v2950;

    // 0x1808b4e41: xor r8, rax
    r8 = v3084;

    // 0x1808b4e48: mov rcx, r8
    rcx = v3095;

    // 0x1808b4e4f: mov r9, r8
    r9 = v3095;

    // 0x1808b4e9c: mov r11, r13
    r11 = v2807;

    // 0x1808b4eb9: mov r13, r8
    r13 = v3228;

    // 0x1808b4ee9: sub rdi, rcx
    rdi = v3281;

    // 0x1808b4efd: add rdx, rcx
    rdx = v3303;

    // 0x1808b4f00: add rdx, rdi
    rdx = v3322;

    // 0x1808b4f2b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808b4f36: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808b4f42: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808b4f4b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808b4f5a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1808b4f62: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1808b4f71: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1808b4f89: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1808b4f91: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1808b4fc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x1808b500a: imul rdx, r14
    rdx = v3541;

    // 0x1808b5011: mov rsi, r10
    rsi = v2792;

    // 0x1808b502e: add rax, r8
    rax = v3616;

    // 0x1808b5035: imul rax, r13
    rax = v3628;

    // 0x1808b5043: mov rdi, r15
    rdi = v3653;

    // 0x1808b5067: add rdx, r8
    rdx = v3708;

    // 0x1808b509b: mov r10, r14
    r10 = v3364;

    // 0x1808b50a2: imul r8, r14
    r8 = v3767;

    // 0x1808b50a6: sub rcx, rax
    rcx = t1;

    // 0x1808b50a9: sub rcx, r8
    rcx = t2;

    // 0x1808b50b6: add rdi, rcx
    rdi = t3;

    // 0x1808b50c9: imul rdi, r13
    rdi = v3810;

    // 0x1808b50cd: add rax, rdi
    rax = t4;

    // 0x1808b50eb: mov rcx, r9
    rcx = v3429;

    // 0x1808b50ee: mov r14, r9
    r14 = v3429;

    // 0x1808b511d: imul rsi, qword ptr [rbp - 0x50]
    rsi = t5;

    // 0x1808b512c: mov rcx, rsi
    rcx = v3910;

    // 0x1808b512f: and rcx, r12
    rcx = t6;

    // 0x1808b5132: lea rdi, [rax + rsi]
    rdi = v3910;

    // 0x1808b5136: and rdi, r12
    rdi = t7;

    // 0x1808b5139: lea rdx, [rax + rsi]
    rdx = v3910;

    // 0x1808b513d: add rdx, 0xc
    rdx = t8;

    // 0x1808b5145: mov r8, rsi
    r8 = v3910;

    // 0x1808b5148: shr r8, 0x22
    r8 = t9;

    // 0x1808b514c: add eax, r8d
    rax = t10;

    // 0x1808b5159: and rdx, r12
    rdx = t11;

    // 0x1808b5160: adc r9d, eax
    r9 = t12;

    // 0x1808b5163: shl r9, 0x22
    r9 = t13;

    // 0x1808b5167: sub rdx, r13
    rdx = t14;

    // 0x1808b516a: add rdx, r9
    rdx = t15;

    // 0x1808b518a: imul rdi, r10
    rdi = v4052;

    // 0x1808b519b: mov r12, r11
    r12 = v3199;

    // 0x1808b51bf: add r9, r10
    r9 = v4120;

    // 0x1808b51c6: mov r11, rbx
    r11 = v3209;

    // 0x1808b51e2: mov rax, r15
    rax = v4161;

    // 0x1808b51e9: add eax, r8d
    rax = t16;

    // 0x1808b51f3: lea r8, [r15 + rsi]
    r8 = v3910;

    // 0x1808b5201: and r8, rbx
    r8 = t17;

    // 0x1808b520e: lea rcx, [r15 + rsi]
    rcx = v3910;

    // 0x1808b5212: add rcx, 0xc
    rcx = t18;

    // 0x1808b5216: and rcx, rbx
    rcx = t19;

    // 0x1808b521d: adc r9d, eax
    r9 = t20;

    // 0x1808b5220: shl r9, 0x22
    r9 = t21;

    // 0x1808b5224: sub rcx, r13
    rcx = t22;

    // 0x1808b5227: add rcx, r9
    rcx = t23;

    // 0x1808b522a: mov rsi, rcx
    rsi = v4269;

    // 0x1808b5243: mov r8, r12
    r8 = v4073;

    // 0x1808b52a4: mov r10, r15
    r10 = v4161;

    // 0x1808b52a7: xor r10, rax
    r10 = v4456;

    // 0x1808b52ae: mov rcx, r10
    rcx = v4467;

    // 0x1808b52b5: mov rdi, r10
    rdi = v4467;

    // 0x1808b52d7: mov r11, r15
    r11 = v4161;

    // 0x1808b52da: xor r11, r10
    r11 = v4521;

    // 0x1808b52e1: mov rcx, r11
    rcx = v4532;

    // 0x1808b52e8: mov rax, r11
    rax = v4532;

    // 0x1808b5306: mov r11, r15
    r11 = v4161;

    // 0x1808b5309: xor r11, r10
    r11 = v4579;

    // 0x1808b5310: mov rcx, r11
    rcx = v4590;

    // 0x1808b5317: mov rbx, r11
    rbx = v4590;

    // 0x1808b5352: mov r10, r15
    r10 = v4161;

    // 0x1808b5355: xor r10, rax
    r10 = v4662;

    // 0x1808b535c: mov rcx, r10
    rcx = v4673;

    // 0x1808b5363: mov rbx, r10
    rbx = v4673;

    // 0x1808b539b: mov r8, rdi
    r8 = v4740;

    // 0x1808b53b9: mov r14, r15
    r14 = v4161;

    // 0x1808b53c0: mov r12, r15
    r12 = v4161;

    // 0x1808b5443: imul r9, r8
    r9 = v4760;

    // 0x1808b544b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3653;

    // 0x1808b5469: mov r8, qword ptr [rbp - 0x38]
    r8 = v4073;

    // 0x1808b5492: add r14, rsi
    r14 = v5139;

    // 0x1808b5495: mov rax, rdx
    rax = v5090;

    // 0x1808b5498: imul rax, qword ptr [rbp - 0x18]
    rax = v5149;

    // 0x1808b54a7: mov r12, qword ptr [rbp - 0x40]
    r12 = v3872;

    // 0x1808b54ab: mov rcx, r12
    rcx = v5182;

    // 0x1808b54df: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3910;

    // 0x1808b54e6: mov rsi, rdx
    rsi = v5225;

    // 0x1808b54e9: xor rsi, rbx
    rsi = t24;

    // 0x1808b54ec: imul rsi, rbx
    rsi = t25;

    // 0x1808b54f0: mov rcx, rsi
    rcx = v5236;

    // 0x1808b54f3: shr rcx, 0x3c
    rcx = t26;

    // 0x1808b54f7: mov r11, rsi
    r11 = v5236;

    // 0x1808b54fa: shr r11, 0x20
    r11 = t27;

    // 0x1808b54fe: shr r11, cl
    r11 = t28;

    // 0x1808b5501: xor r11, rsi
    r11 = t29;

    // 0x1808b550e: mov rdi, rdx
    rdi = v5225;

    // 0x1808b5511: xor rdi, rsi
    rdi = t30;

    // 0x1808b5514: imul rdi, rsi
    rdi = t31;

    // 0x1808b5518: mov rcx, rdi
    rcx = v5283;

    // 0x1808b551b: shr rcx, 0x3c
    rcx = t32;

    // 0x1808b551f: mov rax, rdi
    rax = v5283;

    // 0x1808b5522: shr rax, 0x20
    rax = t33;

    // 0x1808b5526: shr rax, cl
    rax = t34;

    // 0x1808b5529: imul r11, rbx
    r11 = t35;

    // 0x1808b552d: xor rax, rdi
    rax = t36;

    // 0x1808b5530: imul rax, rsi
    rax = t37;

    // 0x1808b5534: imul r14, qword ptr [rbp - 0x20]
    r14 = v5174;

    // 0x1808b5539: xor r11, rax
    r11 = t38;

    // 0x1808b5549: sete bl
    rbx = t39;

    // 0x1808b5559: mov rdi, rdx
    rdi = v5225;

    // 0x1808b555c: xor rdi, rsi
    rdi = t40;

    // 0x1808b555f: imul rdi, rsi
    rdi = t41;

    // 0x1808b5563: mov rcx, rdi
    rcx = v5365;

    // 0x1808b5566: shr rcx, 0x3c
    rcx = t42;

    // 0x1808b556a: mov r11, rdi
    r11 = v5365;

    // 0x1808b556d: shr r11, 0x20
    r11 = t43;

    // 0x1808b5571: shr r11, cl
    r11 = t44;

    // 0x1808b5574: xor r11, rdi
    r11 = t45;

    // 0x1808b5577: imul r11, rsi
    r11 = t46;

    // 0x1808b557b: xor r11, rax
    r11 = t47;

    // 0x1808b5592: sete r15b
    r15 = t48;

    // 0x1808b55a4: xor rdx, rsi
    rdx = t49;

    // 0x1808b55a7: imul rdx, rsi
    rdx = t50;

    // 0x1808b55ab: mov rcx, rdx
    rcx = v5448;

    // 0x1808b55ae: shr rcx, 0x3c
    rcx = t51;

    // 0x1808b55b2: mov r11, rdx
    r11 = v5448;

    // 0x1808b55b5: shr r11, 0x20
    r11 = t52;

    // 0x1808b55b9: shr r11, cl
    r11 = t53;

    // 0x1808b55bc: xor r11, rdx
    r11 = t54;

    // 0x1808b55bf: imul r11, rsi
    r11 = t55;

    // 0x1808b55c3: mov ecx, r15d
    rcx = t56;

    // 0x1808b55c6: and cl, bl
    rcx = t57;

    // 0x1808b55c8: xor r11, rax
    r11 = t58;

    // 0x1808b55df: mov rax, qword ptr [rbp - 0x30]
    rax = v4363;

    // 0x1808b55ec: sete al
    rax = t59;

    // 0x1808b55f5: movzx ecx, cl
    rcx = t60;

    // 0x1808b55f8: and ecx, eax
    rcx = t61;

    // 0x1808b5601: imul rcx, r8
    rcx = t62;

    // 0x1808b5605: add rcx, qword ptr [rbp - 0x48]
    rcx = t63;

    // 0x1808b5609: mov rax, qword ptr [rbp - 0x10]
    rax = v5151;

    // 0x1808b560d: sub rcx, rax
    rcx = t64;

    // 0x1808b5610: sub rcx, r9
    rcx = t65;

    // 0x1808b561c: sub rcx, r14
    rcx = t66;

    // 0x1808b562a: add r10, rcx
    r10 = v5619;

    // 0x1808b5637: mov r14, qword ptr [rbp - 0x70]
    r14 = v3444;

    // 0x1808b563b: mov rdx, r14
    rdx = v5641;

    // 0x1808b563e: xor rdx, rax
    rdx = t67;

    // 0x1808b5641: imul rdx, rax
    rdx = t68;

    // 0x1808b5645: mov rcx, rdx
    rcx = v5652;

    // 0x1808b5648: shr rcx, 0x3c
    rcx = t69;

    // 0x1808b564c: mov rsi, rdx
    rsi = v5652;

    // 0x1808b564f: shr rsi, 0x20
    rsi = t70;

    // 0x1808b5653: shr rsi, cl
    rsi = t71;

    // 0x1808b5664: xor rsi, rdx
    rsi = t72;

    // 0x1808b5667: imul rsi, rax
    rsi = t73;

    // 0x1808b566b: mov r11, rsi
    r11 = v5692;

    // 0x1808b5678: mov rsi, r14
    rsi = v5641;

    // 0x1808b567b: xor rsi, rdx
    rsi = t74;

    // 0x1808b567e: imul rsi, rdx
    rsi = t75;

    // 0x1808b5682: mov rcx, rsi
    rcx = v5709;

    // 0x1808b5685: shr rcx, 0x3c
    rcx = t76;

    // 0x1808b5689: mov rax, rsi
    rax = v5709;

    // 0x1808b568c: shr rax, 0x20
    rax = t77;

    // 0x1808b5690: shr rax, cl
    rax = t78;

    // 0x1808b569d: mov r8, r14
    r8 = v5641;

    // 0x1808b56a0: xor r8, rdi
    r8 = t79;

    // 0x1808b56a3: imul r8, rdi
    r8 = t80;

    // 0x1808b56a7: mov rcx, r8
    rcx = v5749;

    // 0x1808b56aa: shr rcx, 0x3c
    rcx = t81;

    // 0x1808b56ae: mov r9, r8
    r9 = v5749;

    // 0x1808b56b1: shr r9, 0x20
    r9 = t82;

    // 0x1808b56b5: shr r9, cl
    r9 = t83;

    // 0x1808b56b8: xor rax, rsi
    rax = t84;

    // 0x1808b56bb: imul rax, rdx
    rax = t85;

    // 0x1808b56bf: xor r9, r8
    r9 = t86;

    // 0x1808b56c2: imul r9, rdi
    r9 = t87;

    // 0x1808b56c6: xor r9, rax
    r9 = t88;

    // 0x1808b56d3: xor rdx, r9
    rdx = t89;

    // 0x1808b56e0: mov rdi, r14
    rdi = v5641;

    // 0x1808b56e3: xor rdi, rsi
    rdi = t90;

    // 0x1808b56e6: imul rdi, rsi
    rdi = t91;

    // 0x1808b56ea: mov rcx, rdi
    rcx = v5827;

    // 0x1808b56ed: shr rcx, 0x3c
    rcx = t92;

    // 0x1808b56f1: mov r8, rdi
    r8 = v5827;

    // 0x1808b56f4: shr r8, 0x20
    r8 = t93;

    // 0x1808b56f8: shr r8, cl
    r8 = t94;

    // 0x1808b56fb: xor r8, rdi
    r8 = t95;

    // 0x1808b56fe: imul r8, rsi
    r8 = t96;

    // 0x1808b5702: xor r8, rax
    r8 = t97;

    // 0x1808b570f: xor rcx, r8
    rcx = t98;

    // 0x1808b5712: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3457;

    // 0x1808b5716: sub rbx, r10
    rbx = v5883;

    // 0x1808b5719: imul rbx, qword ptr [rbp - 0xc8]
    rbx = v5885;

    // 0x1808b5721: mov rsi, r15
    rsi = v5515;

    // 0x1808b5724: sub rsi, r10
    rsi = v5897;

    // 0x1808b572a: add rbx, r10
    rbx = v5893;

    // 0x1808b572d: mov r15, r10
    r15 = v5683;

    // 0x1808b5730: mov r9, qword ptr [rbp - 0x18]
    r9 = v3364;

    // 0x1808b5734: imul rsi, r9
    rsi = v5907;

    // 0x1808b573c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4073;

    // 0x1808b5756: mov r10, rsi
    r10 = v5942;

    // 0x1808b576a: mov r8, rdi
    r8 = v5972;

    // 0x1808b576d: imul r8, rsi
    r8 = v5990;

    // 0x1808b5789: imul r12, rdi
    r12 = v6013;

    // 0x1808b578d: xor r11, rax
    r11 = t99;

    // 0x1808b57a4: add rsi, r11
    rsi = t100;

    // 0x1808b57a7: mov r13, rsi
    r13 = v6047;

    // 0x1808b57aa: or rcx, rdx
    rcx = t101;

    // 0x1808b57ad: sete dl
    rdx = t102;

    // 0x1808b57ba: mov r8, r14
    r8 = v5641;

    // 0x1808b57bd: xor r8, rsi
    r8 = t103;

    // 0x1808b57c0: imul r8, rsi
    r8 = t104;

    // 0x1808b57c4: mov rcx, r8
    rcx = v6077;

    // 0x1808b57c7: shr rcx, 0x3c
    rcx = t105;

    // 0x1808b57cb: mov rdi, r8
    rdi = v6077;

    // 0x1808b57ce: shr rdi, 0x20
    rdi = t106;

    // 0x1808b57d2: shr rdi, cl
    rdi = t107;

    // 0x1808b57d5: xor rdi, r8
    rdi = t108;

    // 0x1808b57d8: imul rdi, rsi
    rdi = t109;

    // 0x1808b57dc: xor rdi, rax
    rdi = t110;

    // 0x1808b57df: and r9b, dl
    r9 = t111;

    // 0x1808b57f4: sete cl
    rcx = t112;

    // 0x1808b57f7: movzx eax, r9b
    rax = t113;

    // 0x1808b57fb: and ecx, eax
    rcx = t114;

    // 0x1808b57fd: mov r11, rcx
    r11 = v6150;

    // 0x1808b580e: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x1808b5812: mov rax, r9
    rax = v6172;

    // 0x1808b5815: xor rax, rsi
    rax = v6170;

    // 0x1808b581c: mov rcx, rax
    rcx = v6183;

    // 0x1808b5823: mov rdx, rax
    rdx = v6183;

    // 0x1808b583a: mov r8, r9
    r8 = v6172;

    // 0x1808b583d: xor r8, rdi
    r8 = v6219;

    // 0x1808b5844: mov rcx, r8
    rcx = v6230;

    // 0x1808b584b: mov rax, r8
    rax = v6230;

    // 0x1808b586d: mov rdi, r9
    rdi = v6172;

    // 0x1808b5870: xor rdi, rsi
    rdi = v6281;

    // 0x1808b5877: mov rcx, rdi
    rcx = v6292;

    // 0x1808b587e: mov r8, rdi
    r8 = v6292;

    // 0x1808b58b9: mov rdi, r9
    rdi = v6172;

    // 0x1808b58bc: xor rdi, rsi
    rdi = v6364;

    // 0x1808b58c3: mov rcx, rdi
    rcx = v6375;

    // 0x1808b58ca: mov r8, rdi
    r8 = v6375;

    // 0x1808b58eb: imul r13, r11
    r13 = t115;

    // 0x1808b58f6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3230;

    // 0x1808b58ff: sub r12, r13
    r12 = t116;

    // 0x1808b590c: add r10, r12
    r10 = t117;

    // 0x1808b5916: imul r10, rcx
    r10 = v6467;

    // 0x1808b5932: mov rdi, rax
    rdi = v6526;

    // 0x1808b5943: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2824;

    // 0x1808b5947: xor rdx, rax
    rdx = v6546;

    // 0x1808b594e: mov rcx, rdx
    rcx = v6557;

    // 0x1808b5955: mov rsi, rdx
    rsi = v6557;

    // 0x1808b596e: lea rax, [r12 + rsi]
    rax = t118;

    // 0x1808b5972: sub rax, r10
    rax = t119;

    // 0x1808b597f: add r8, rax
    r8 = t120;

    // 0x1808b5986: lea rcx, [r10 + r8]
    rcx = v6488;

    // 0x1808b5991: mov rax, r12
    rax = v6457;

    // 0x1808b5994: sub rax, rcx
    rax = t121;

    // 0x1808b59a1: add rdi, rax
    rdi = t122;

    // 0x1808b59ae: mov rsi, r15
    rsi = v5923;

    // 0x1808b59b1: mov r11, r15
    r11 = v5923;

    // 0x1808b59b4: xor r11, r9
    r11 = v6672;

    // 0x1808b59bb: mov rcx, r11
    rcx = v6685;

    // 0x1808b59c2: mov rax, r11
    rax = v6685;

    // 0x1808b59d6: xor r15, rdx
    r15 = v6714;

    // 0x1808b59dd: mov rcx, r15
    rcx = v6723;

    // 0x1808b59e4: mov r14, r15
    r14 = v6723;

    // 0x1808b59fc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4073;

    // 0x1808b5a00: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3209;

    // 0x1808b5a37: mov r9, rsi
    r9 = v6674;

    // 0x1808b5a3a: mov r13, rsi
    r13 = v6674;

    // 0x1808b5a44: xor r9, rdx
    r9 = v6825;

    // 0x1808b5a4b: mov rcx, r9
    rcx = v6849;

    // 0x1808b5a52: mov r11, r9
    r11 = v6849;

    // 0x1808b5a83: mov r9, r13
    r9 = v6829;

    // 0x1808b5a86: xor r9, rsi
    r9 = v6912;

    // 0x1808b5a8d: mov rcx, r9
    rcx = v6923;

    // 0x1808b5a94: mov r11, r9
    r11 = v6923;

    // 0x1808b5a9e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5927;

    // 0x1808b5ad2: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5539;

    // 0x1808b5ae6: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3910;

    // 0x1808b5aed: xor r9, rdx
    r9 = t123;

    // 0x1808b5af0: imul r9, rdx
    r9 = t124;

    // 0x1808b5af4: mov rcx, r9
    rcx = v7031;

    // 0x1808b5af7: shr rcx, 0x3c
    rcx = t125;

    // 0x1808b5afb: mov r11, r9
    r11 = v7031;

    // 0x1808b5afe: shr r11, 0x20
    r11 = t126;

    // 0x1808b5b02: shr r11, cl
    r11 = t127;

    // 0x1808b5b0a: mov r15, rbx
    r15 = v7062;

    // 0x1808b5b0d: xor r11, r9
    r11 = t128;

    // 0x1808b5b10: imul r11, rdx
    r11 = t129;

    // 0x1808b5b14: xor r11, qword ptr [rbp - 0x108]
    r11 = t130;

    // 0x1808b5b1b: add r11, r12
    r11 = t131;

    // 0x1808b5b1e: sub r11, r10
    r11 = t132;

    // 0x1808b5b21: sub r11, r8
    r11 = v7097;

    // 0x1808b5b24: sub r11, rdi
    r11 = v7105;

    // 0x1808b5b31: add rax, r11
    rax = t133;

    // 0x1808b5b34: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5994;

    // 0x1808b5b3f: add rcx, qword ptr [rbp - 0x100]
    rcx = t134;

    // 0x1808b5b46: add rcx, qword ptr [rbp - 0xf0]
    rcx = t135;

    // 0x1808b5b4d: add rcx, rdi
    rcx = v7149;

    // 0x1808b5b54: add rcx, rax
    rcx = v7157;

    // 0x1808b5b65: mov r13, qword ptr [rbp - 0x38]
    r13 = v4073;

    // 0x1808b5b73: mov rax, qword ptr [rbp - 0x88]
    rax = v3390;

    // 0x1808b5b7a: sub rax, rcx
    rax = t136;

    // 0x1808b5b87: add rdx, rax
    rdx = t137;

    // 0x1808b5b8a: mov r10b, byte ptr [rbp - 3]
    r10 = t138;

    // 0x1808b5b8e: mov eax, r10d
    rax = t139;

    // 0x1808b5b91: or al, byte ptr [rbp - 0xd0]
    rax = t140;

    // 0x1808b5b97: mov r14, qword ptr [rbp - 0x28]
    r14 = v6785;

    // 0x1808b5ba6: mov r11, qword ptr [rbp - 0x20]
    r11 = v6526;

    // 0x1808b5baa: or rax, r11
    rax = v7259;

    // 0x1808b5bc1: sub rsi, rdx
    rsi = v7281;

    // 0x1808b5bd1: add rdx, rcx
    rdx = v7199;

    // 0x1808b5be5: add rcx, rdi
    rcx = v7317;

    // 0x1808b5c09: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6150;

    // 0x1808b5c0d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3403;

    // 0x1808b5c11: imul rdx, r9
    rdx = t141;

    // 0x1808b5c1f: imul rdi, rdx
    rdi = t142;

    // 0x1808b5c23: mov rbx, rdx
    rbx = v7371;

    // 0x1808b5c30: imul rbx, r8
    rbx = t143;

    // 0x1808b5c34: mov rsi, rdi
    rsi = v7377;

    // 0x1808b5c37: sub rsi, r9
    rsi = t144;

    // 0x1808b5c3a: mov rdx, r9
    rdx = v7369;

    // 0x1808b5c3d: add rcx, rsi
    rcx = v7391;

    // 0x1808b5c40: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7401;

    // 0x1808b5c45: sub rdi, rcx
    rdi = t145;

    // 0x1808b5c48: mov r9, r11
    r9 = v7259;

    // 0x1808b5c4b: mov r12, r11
    r12 = v7259;

    // 0x1808b5c52: sub rdi, r9
    rdi = v7413;

    // 0x1808b5c55: add rdi, r8
    rdi = t146;

    // 0x1808b5c58: inc rdi
    rdi = t147;

    // 0x1808b5c5b: add rbx, rdx
    rbx = t148;

    // 0x1808b5c5e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3457;

    // 0x1808b5c62: add rsi, rdx
    rsi = t149;

    // 0x1808b5c65: sub rsi, rcx
    rsi = t150;

    // 0x1808b5c68: add rbx, rcx
    rbx = t151;

    // 0x1808b5c6b: sub rsi, r9
    rsi = v7470;

    // 0x1808b5c6e: add rbx, r9
    rbx = v7478;

    // 0x1808b5c75: sub rsi, rdi
    rsi = v7486;

    // 0x1808b5c78: add rbx, rdi
    rbx = v7494;

    // 0x1808b5c7f: add rbx, rsi
    rbx = v7514;

    // 0x1808b5c86: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3416;

    // 0x1808b5c8d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6674;

    // 0x1808b5c94: sub rcx, r9
    rcx = v7545;

    // 0x1808b5cac: sub rax, r9
    rax = v7570;

    // 0x1808b5caf: sub rax, rcx
    rax = v7578;

    // 0x1808b5cbf: add rcx, r9
    rcx = v7547;

    // 0x1808b5ccd: add rsi, rcx
    rsi = v7604;

    // 0x1808b5cf1: lea rsi, [r9 + rcx]
    rsi = v7666;

    // 0x1808b5cf5: mov rdi, rsi
    rdi = v7668;

    // 0x1808b5cf8: sub rsi, rax
    rsi = v7668;

    // 0x1808b5d08: mov r13, r9
    r13 = v7547;

    // 0x1808b5d0f: mov rax, r9
    rax = v7547;

    // 0x1808b5d39: mov rcx, r13
    rcx = v7768;

    // 0x1808b5d3c: mov rax, qword ptr [rbp - 0x98]
    rax = v3431;

    // 0x1808b5d43: sub rcx, rax
    rcx = t152;

    // 0x1808b5d4a: add rcx, rax
    rcx = v7777;

    // 0x1808b5d77: mov rax, rdx
    rax = v7460;

    // 0x1808b5d88: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2794;

    // 0x1808b5d8c: mov r10, rsi
    r10 = v7841;

    // 0x1808b5d8f: xor r10, r9
    r10 = v7839;

    // 0x1808b5d96: mov rcx, r10
    rcx = v7852;

    // 0x1808b5d9d: mov rdi, r10
    rdi = v7852;

    // 0x1808b5db1: mov r14, rsi
    r14 = v7841;

    // 0x1808b5db4: xor r14, rbx
    r14 = v7881;

    // 0x1808b5dbb: mov rcx, r14
    rcx = v7892;

    // 0x1808b5dc2: mov r15, r14
    r15 = v7892;

    // 0x1808b5df4: mov rbx, rsi
    rbx = v7841;

    // 0x1808b5df7: xor rbx, r9
    rbx = v7959;

    // 0x1808b5dfe: mov rcx, rbx
    rcx = v7970;

    // 0x1808b5e05: mov r14, rbx
    r14 = v7970;

    // 0x1808b5e26: add rax, r8
    rax = v7835;

    // 0x1808b5e3d: mov rbx, rsi
    rbx = v7841;

    // 0x1808b5e40: xor rbx, r10
    rbx = v8050;

    // 0x1808b5e47: mov rcx, rbx
    rcx = v8061;

    // 0x1808b5e4e: mov r14, rbx
    r14 = v8061;

    // 0x1808b5e77: or rbx, qword ptr [rbp - 0xc8]
    rbx = v5059;

    // 0x1808b5e7e: imul rbx, rax
    rbx = v8026;

    // 0x1808b5e93: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6150;

    // 0x1808b5e97: or rcx, qword ptr [rbp - 0x48]
    rcx = t153;

    // 0x1808b5ea1: mov rdx, r8
    rdx = v8164;

    // 0x1808b5ea8: imul r9, rcx
    r9 = t154;

    // 0x1808b5eac: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3209;

    // 0x1808b5eba: mov rax, qword ptr [rbp - 0x38]
    rax = v4073;

    // 0x1808b5ec3: mov r14, r12
    r14 = v7423;

    // 0x1808b5ec6: or r14, qword ptr [rbp - 0x10]
    r14 = v6475;

    // 0x1808b5eca: mov rdi, rsi
    rdi = v7841;

    // 0x1808b5ecd: add rdi, rdx
    rdi = v8180;

    // 0x1808b5ed0: sub rdi, r9
    rdi = t155;

    // 0x1808b5ed9: mov r8, qword ptr [rbp - 0x120]
    r8 = v4281;

    // 0x1808b5ef0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3910;

    // 0x1808b5ef7: mov r12, rsi
    r12 = v8276;

    // 0x1808b5efa: xor r12, r15
    r12 = t156;

    // 0x1808b5efd: imul r12, r15
    r12 = t157;

    // 0x1808b5f01: mov rcx, r12
    rcx = v8287;

    // 0x1808b5f04: shr rcx, 0x3c
    rcx = t158;

    // 0x1808b5f08: mov rdx, r12
    rdx = v8287;

    // 0x1808b5f0b: shr rdx, 0x20
    rdx = t159;

    // 0x1808b5f0f: shr rdx, cl
    rdx = t160;

    // 0x1808b5f12: imul rdi, r14
    rdi = v8240;

    // 0x1808b5f20: xor rsi, r14
    rsi = t161;

    // 0x1808b5f23: imul rsi, r14
    rsi = t162;

    // 0x1808b5f27: mov rcx, rsi
    rcx = v8329;

    // 0x1808b5f2a: shr rcx, 0x3c
    rcx = t163;

    // 0x1808b5f2e: mov rax, rsi
    rax = v8329;

    // 0x1808b5f31: shr rax, 0x20
    rax = t164;

    // 0x1808b5f35: shr rax, cl
    rax = t165;

    // 0x1808b5f38: xor r12d, edx
    r12 = t166;

    // 0x1808b5f3b: imul r12d, r15d
    r12 = t167;

    // 0x1808b5f3f: xor esi, eax
    rsi = t168;

    // 0x1808b5f41: imul esi, r14d
    rsi = t169;

    // 0x1808b5f45: xor esi, r12d
    rsi = t170;

    // 0x1808b5f48: xor sil, 0x76
    rsi = t171;

    // 0x1808b5f4c: add sil, 0xef
    rsi = t172;

    // 0x1808b5f50: mov ecx, esi
    rcx = t173;

    // 0x1808b5f63: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8164;

    // 0x1808b5f67: add rax, rcx
    rax = v8423;

    // 0x1808b5f6a: add r8, rcx
    r8 = v8423;

    // 0x1808b5f6d: add rbx, qword ptr [rbp - 0x90]
    rbx = v8141;

    // 0x1808b5f74: sub rax, r9
    rax = t174;

    // 0x1808b5f77: sub r8, r9
    r8 = t175;

    // 0x1808b5f7a: add rbx, r9
    rbx = t176;

    // 0x1808b5f7d: sub rax, rdi
    rax = t177;

    // 0x1808b5f80: sub r8, rdi
    r8 = t178;

    // 0x1808b5f83: add rbx, rdi
    rbx = t179;

    // 0x1808b5f86: mov r14, qword ptr [rbp - 0x28]
    r14 = v6785;

    // 0x1808b5f8e: sub r8, rax
    r8 = v8481;

    // 0x1808b5f91: add rbx, rax
    rbx = v8489;

    // 0x1808b5f94: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7069;

    // 0x1808b5f9f: add rbx, r8
    rbx = v8511;

    // 0x1808b5fa2: mov rax, qword ptr [rbp - 0x130]
    rax = v3472;

    // 0x1808b5fa9: sub r13, rax
    r13 = t180;

    // 0x1808b5fb0: add r13, rax
    r13 = v8533;

    // 0x1808b5fb3: or r11, qword ptr [rbp - 0xd0]
    r11 = v3249;

    // 0x1808b5fba: mov eax, dword ptr [rbp - 0xc0]
    rax = t181;

    // 0x1808b5fc0: and al, byte ptr [rbp - 4]
    rax = t182;

    // 0x1808b5fc8: mov al, byte ptr [rbp - 0x68]
    rax = t183;

    // 0x1808b5fcb: or al, byte ptr [rbp - 2]
    rax = t183;

    // 0x1808b5fce: or al, byte ptr [rbp - 0x78]
    rax = t183;

    // 0x1808b5fdb: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3144;

    // 0x1808b5ff3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7169;

    // 0x1808b5ff7: lea rcx, [rsi + rcx + 0x70e3]
    rcx = t184;

    // 0x1808b5fff: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x1808b600a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7329;

    // 0x1808b6016: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7526;

    // 0x1808b601f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7627;

    // 0x1808b602b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7791;

    // 0x1808b6050: or rax, r11
    rax = v8719;

    // 0x1808b6053: or rax, rdx
    rax = v8726;

    // 0x1808b6060: imul rdi, rax
    rdi = v8740;

    // 0x1808b606e: mul rdx
    rax = v8746;

    // 0x1808b6071: add rdx, rdi
    rdx = v8742;

    // 0x1808b608e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3498;

    // 0x1808b6099: mov r8, qword ptr [rbp - 0x140]
    r8 = v3485;

    // 0x1808b60a7: add rdx, r8
    rdx = v8789;

    // 0x1808b60aa: add rdx, rdi
    rdx = v8783;

    // 0x1808b60c7: mov r11, qword ptr [rbp - 0x48]
    r11 = v5972;

    // 0x1808b60cb: imul rdx, r11
    rdx = v8836;

    // 0x1808b60dc: add rax, qword ptr [rbp - 0x110]
    rax = t185;

    // 0x1808b60f1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6150;

    // 0x1808b60f5: imul rax, rbx
    rax = t186;

    // 0x1808b60f9: sub rdx, rax
    rdx = t187;

    // 0x1808b60fc: add rdi, rdx
    rdi = t188;

    // 0x1808b60ff: mov r15, qword ptr [rbp - 0x20]
    r15 = v6526;

    // 0x1808b6107: sub rdx, rdi
    rdx = v8878;

    // 0x1808b6114: add r8, rdx
    r8 = t189;

    // 0x1808b6121: imul rdx, r11
    rdx = v8918;

    // 0x1808b612c: add rdx, rax
    rdx = t190;

    // 0x1808b612f: add rdx, rdi
    rdx = v8932;

    // 0x1808b613c: add rax, rdx
    rax = t191;

    // 0x1808b6143: add rax, r8
    rax = v8950;

    // 0x1808b616a: imul r10, r11
    r10 = v8993;

    // 0x1808b616e: imul r8, r11
    r8 = v8985;

    // 0x1808b6176: imul rax, rbx
    rax = t192;

    // 0x1808b617a: sub r8, rax
    r8 = t193;

    // 0x1808b6187: add rdx, r8
    rdx = t194;

    // 0x1808b618a: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9019;

    // 0x1808b618f: sub r8, rdx
    r8 = t195;

    // 0x1808b619c: add rdi, r8
    rdi = t196;

    // 0x1808b61a3: sub r8, rdi
    r8 = v9031;

    // 0x1808b61a6: add rsi, r8
    rsi = t197;

    // 0x1808b61ad: sub r8, rsi
    r8 = v9053;

    // 0x1808b61b0: mov r11, r8
    r11 = v9073;

    // 0x1808b61bd: add r8, r11
    r8 = t198;

    // 0x1808b61cb: add r10, rax
    r10 = t199;

    // 0x1808b61ce: add r10, rdx
    r10 = t200;

    // 0x1808b61d1: add r10, rdi
    r10 = v9113;

    // 0x1808b61d4: mov rax, r10
    rax = v9121;

    // 0x1808b61d7: add rax, rsi
    rax = v9129;

    // 0x1808b61da: add rax, r8
    rax = v9131;

    // 0x1808b61dd: mov rdx, rax
    rdx = v9139;

    // 0x1808b61ea: add rax, rdx
    rax = t201;

    // 0x1808b61ed: add rax, rcx
    rax = t202;

    // 0x1808b61f7: pop rbp
    rbp = v2057;

    // 0x1803b5551: mov rsp, r12
    rsp = v8630;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8643;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8656;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8669;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8682;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8525;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8547;

    // 0x180196f3b: mov rsi, rdx
    rsi = v9209;

    // 0x180196f3e: mov ebx, ecx
    rbx = t203;

    // 0x180196f4e: mov r13, rdx
    r13 = v9382;

    // 0x180196f55: mov rcx, rdx
    rcx = v9382;

    // 0x180196f5f: xor r13, rdx
    r13 = v9404;

    // 0x180196f66: xor r13, rsi
    r13 = v9418;

    // 0x180196f8a: xor rdx, rcx
    rdx = v9437;

    // 0x18019707b: mov rax, r14
    rax = v9456;

    // 0x180197082: pop rbx
    rbx = v9227;

    // 0x180197083: pop rbp
    rbp = v9249;

    // 0x180197084: pop rdi
    rdi = v9193;

    // 0x180197085: pop rsi
    rsi = v9235;

    // 0x180197086: pop r12
    r12 = v9229;

    // 0x180197088: pop r13
    r13 = v9239;

    // 0x18019708a: pop r14
    r14 = v9219;

    // 0x18019708c: pop r15
    r15 = v9215;

    // 0x180390143: pop rax
    rax = v9463;

    // 0x18039025e: pop rbx
    rbx = v9473;

    // 0x18039025f: pop rax
    rax = v9562;

    // 0x1803901b4: pop rax
    rax = v9689;

    // 0x1808d5792: mov rax, qword ptr [r12]
    rax = v10116;

    // 0x180ca1f14: mov rbp, rsp
    rbp = v10209;

    // 0x180ca1f1e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v9837;

    // 0x180ca1f26: mov r11, qword ptr [r12 + 0x170]
    r11 = v9850;

    // 0x180ca1f2e: mov r13, qword ptr [r12 + 0x198]
    r13 = v10170;

    // 0x180ca1f4d: mov r15, rax
    r15 = v10248;

    // 0x180ca1f6b: mov r8, r11
    r8 = v10233;

    // 0x180ca1f6e: xor r8, rdi
    r8 = v10271;

    // 0x180ca1f75: mov rcx, r8
    rcx = v10282;

    // 0x180ca1f7c: mov rdx, r8
    rdx = v10282;

    // 0x180ca1f9a: mov r8, r11
    r8 = v10233;

    // 0x180ca1f9d: xor r8, rdi
    r8 = v10330;

    // 0x180ca1fa4: mov rcx, r8
    rcx = v10341;

    // 0x180ca1fab: mov r9, r8
    r9 = v10341;

    // 0x180ca1fbf: mov rbx, r9
    rbx = v10377;

    // 0x180ca1fd9: mov r8, r11
    r8 = v10233;

    // 0x180ca1fdc: xor r8, rdx
    r8 = v10399;

    // 0x180ca1fe3: mov rcx, r8
    rcx = v10410;

    // 0x180ca1fea: mov r9, r8
    r9 = v10410;

    // 0x180ca2014: or rcx, rdi
    rcx = v10392;

    // 0x180ca2024: mov r8, r11
    r8 = v10233;

    // 0x180ca2027: xor r8, rdi
    r8 = v10493;

    // 0x180ca202e: mov rcx, r8
    rcx = v10504;

    // 0x180ca2035: mov r9, r8
    r9 = v10504;

    // 0x180ca2069: imul rcx, rdi
    rcx = v10533;

    // 0x180ca2080: mov r8, rdi
    r8 = v10606;

    // 0x180ca20bc: mov rdx, rdi
    rdx = v10679;

    // 0x180ca20bf: or rdx, r8
    rdx = v10608;

    // 0x180ca20e4: add r10, rax
    r10 = v10761;

    // 0x180ca20f1: mov rdx, r11
    rdx = v10233;

    // 0x180ca20f4: xor rdx, rax
    rdx = v10777;

    // 0x180ca20fb: mov rcx, rdx
    rcx = v10788;

    // 0x180ca2102: mov rsi, rdx
    rsi = v10788;

    // 0x180ca2116: mov rbx, r11
    rbx = v10233;

    // 0x180ca2119: xor rbx, r9
    rbx = v10817;

    // 0x180ca2120: mov rcx, rbx
    rcx = v10828;

    // 0x180ca2127: mov rdi, rbx
    rdi = v10828;

    // 0x180ca212e: shr rdi, cl
    rdi = v10843;

    // 0x180ca2149: mov r9, r11
    r9 = v10233;

    // 0x180ca214c: xor r9, rdx
    r9 = v10879;

    // 0x180ca2153: mov rcx, r9
    rcx = v10890;

    // 0x180ca215a: mov rax, r9
    rax = v10890;

    // 0x180ca216e: mov r14, r11
    r14 = v10233;

    // 0x180ca2171: xor r14, rbx
    r14 = v10919;

    // 0x180ca2178: mov rcx, r14
    rcx = v10930;

    // 0x180ca217f: mov r15, r14
    r15 = v10930;

    // 0x180ca222c: mov r15, r11
    r15 = v10233;

    // 0x180ca222f: xor r15, r14
    r15 = v11162;

    // 0x180ca2236: mov rcx, r15
    rcx = v11173;

    // 0x180ca223d: mov rbx, r15
    rbx = v11173;

    // 0x180ca2255: mov r13, r11
    r13 = v10233;

    // 0x180ca2258: xor r13, r12
    r13 = v11213;

    // 0x180ca225f: mov rcx, r13
    rcx = v11224;

    // 0x180ca2266: mov rax, r13
    rax = v11224;

    // 0x180ca2281: mov rdx, rax
    rdx = v11271;

    // 0x180ca22a1: mov r14, r11
    r14 = v10233;

    // 0x180ca22a4: xor r14, rbx
    r14 = v11300;

    // 0x180ca22ab: mov rcx, r14
    rcx = v11311;

    // 0x180ca22b2: mov r15, r14
    r15 = v11311;

    // 0x180ca22f2: mov r14, r11
    r14 = v10233;

    // 0x180ca22f5: xor r14, rbx
    r14 = v11397;

    // 0x180ca22fc: mov rcx, r14
    rcx = v11408;

    // 0x180ca2303: mov r15, r14
    r15 = v11408;

    // 0x180ca2340: mov r12, r11
    r12 = v10233;

    // 0x180ca2343: xor r12, r15
    r12 = v11492;

    // 0x180ca234a: mov rcx, r12
    rcx = v11503;

    // 0x180ca2351: mov r14, r12
    r14 = v11503;

    // 0x180ca236c: mov r12, r11
    r12 = v10233;

    // 0x180ca236f: xor r12, r15
    r12 = v11543;

    // 0x180ca2376: mov rcx, r12
    rcx = v11554;

    // 0x180ca237d: mov rax, r12
    rax = v11554;

    // 0x180ca238e: mov r15, rax
    r15 = v11590;

    // 0x180ca239a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10235;

    // 0x180ca239e: mov rax, qword ptr [rbp - 0x50]
    rax = v10638;

    // 0x180ca23a8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10567;

    // 0x180ca23b2: mov rdx, rax
    rdx = v11618;

    // 0x180ca23b8: mov r12, r15
    r12 = v11594;

    // 0x180ca23dd: mov r14, r11
    r14 = v10233;

    // 0x180ca23e0: xor r14, rbx
    r14 = v11695;

    // 0x180ca23e7: mov rcx, r14
    rcx = v11706;

    // 0x180ca23ee: mov r15, r14
    r15 = v11706;

    // 0x180ca2402: mov rdi, r12
    rdi = v11667;

    // 0x180ca241e: mov r12, rbx
    r12 = v11783;

    // 0x180ca2432: mov r14, r11
    r14 = v10233;

    // 0x180ca2435: xor r14, rbx
    r14 = v11798;

    // 0x180ca243c: mov rcx, r14
    rcx = v11809;

    // 0x180ca2443: mov r15, r14
    r15 = v11809;

    // 0x180ca247b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10112;

    // 0x180ca247f: mov rdx, qword ptr [rsi + 0x10]
    rdx = v9548;

    // 0x180ca248d: mov r12, rdx
    r12 = v11904;

    // 0x180ca2497: mov rcx, r12
    rcx = v11917;

    // 0x180ca249e: mov rax, r12
    rax = v11917;

    // 0x180ca24b9: mov r13, rdx
    r13 = v11904;

    // 0x180ca24c3: mov rcx, r13
    rcx = v11968;

    // 0x180ca24ca: mov r15, r13
    r15 = v11968;

    // 0x180ca24db: mov rdi, rax
    rdi = v11953;

    // 0x180ca24eb: mov rax, rdx
    rax = v11904;

    // 0x180ca24fc: mov rcx, rax
    rcx = v12039;

    // 0x180ca2503: mov r13, rax
    r13 = v12039;

    // 0x180ca254c: mov rcx, rdx
    rcx = v12131;

    // 0x180ca2553: mov r13, rdx
    r13 = v12131;

    // 0x180ca257a: mov r14, rcx
    r14 = v12189;

    // 0x180ca2584: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10606;

    // 0x180ca258a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10235;

    // 0x180ca25a2: or r9, qword ptr [rbp - 0x20]
    r9 = v11106;

    // 0x180ca25b0: mov r15, rbx
    r15 = v12209;

    // 0x180ca25b3: mov rax, qword ptr [rbp - 0x80]
    rax = v11640;

    // 0x180ca25b7: or rax, r14
    rax = v12276;

    // 0x180ca25be: mov rdx, rax
    rdx = v12278;

    // 0x180ca25d6: or rax, r12
    rax = v12256;

    // 0x180ca25e0: or r8, rax
    r8 = v12329;

    // 0x180ca25e3: or r8, rdx
    r8 = v12298;

    // 0x180ca25e6: or r9, qword ptr [rbp - 0x40]
    r9 = v11598;

    // 0x180ca25ea: or r9, r8
    r9 = v12354;

    // 0x180ca25f7: imul rax, r9
    rax = v12375;

    // 0x180ca2608: mov rax, rsi
    rax = v11902;

    // 0x180ca260b: imul rcx, qword ptr [rsi + 8]
    rcx = v9479;

    // 0x180ca2621: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10231;

    // 0x180ca2629: add rcx, qword ptr [rsi + 0x190]
    rcx = v12412;

    // 0x180ca2637: mov rcx, qword ptr [rsi]
    rcx = v10149;

    // 0x180ca2641: mov rcx, qword ptr [rsi + 0x38]
    rcx = v9199;

    // 0x180ca264c: mov rsi, qword ptr [rsi + 0x50]
    rsi = v9673;

    // 0x180ca2654: mov rcx, qword ptr [rax + 0x78]
    rcx = v9433;

    // 0x180ca265f: mov rcx, qword ptr [rax + 0xf8]
    rcx = v9485;

    // 0x180ca2686: mov r8, qword ptr [rax + 0x80]
    r8 = v9439;

    // 0x180ca2697: mov r13, qword ptr [rbp - 0x10]
    r13 = v11003;

    // 0x180ca26ac: mov r14, qword ptr [rbp - 0xe8]
    r14 = v10248;

    // 0x180ca26b3: mov rcx, r14
    rcx = v12552;

    // 0x180ca26b9: mov r10, rdx
    r10 = v12545;

    // 0x180ca26e0: mov r9, rbx
    r9 = v12410;

    // 0x180ca26f6: imul rdx, qword ptr [rbp - 0x18]
    rdx = v12579;

    // 0x180ca26fe: mov r9, qword ptr [rbp - 0x50]
    r9 = v10638;

    // 0x180ca2702: imul r10, r9
    r10 = v12636;

    // 0x180ca2713: mov rsi, rdx
    rsi = v12660;

    // 0x180ca272a: add r10, rdx
    r10 = v12680;

    // 0x180ca2742: mov r12, rbx
    r12 = v12410;

    // 0x180ca2756: mov rcx, r13
    rcx = v12530;

    // 0x180ca2759: sub rcx, r11
    rcx = v12749;

    // 0x180ca2760: add rcx, r11
    rcx = v10233;

    // 0x180ca2781: mov r8, rcx
    r8 = v12784;

    // 0x180ca279e: imul r15, rdx
    r15 = v12832;

    // 0x180ca27a2: mov r11, rdx
    r11 = v12825;

    // 0x180ca27a5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10714;

    // 0x180ca27af: imul rbx, r9
    rbx = v12850;

    // 0x180ca27c0: mov rcx, r12
    rcx = v12717;

    // 0x180ca2809: mov r12, qword ptr [rbp - 0x10]
    r12 = v12763;

    // 0x180ca283f: mov r12, r14
    r12 = v12552;

    // 0x180ca2846: imul r10, r11
    r10 = v13018;

    // 0x180ca284d: mov rax, rsi
    rax = v12840;

    // 0x180ca2859: imul r8, r9
    r8 = v13034;

    // 0x180ca285d: mov r14, r9
    r14 = v12644;

    // 0x180ca2886: mov rdx, r12
    rdx = v13016;

    // 0x180ca2899: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10567;

    // 0x180ca289d: imul r10, rsi
    r10 = v13116;

    // 0x180ca28cc: imul r15, r11
    r15 = v13159;

    // 0x180ca28d0: mov r9, r11
    r9 = v12838;

    // 0x180ca28e2: mov rax, r14
    rax = v13062;

    // 0x180ca28e9: sub r10, rbx
    r10 = v13199;

    // 0x180ca28ef: add rdx, rbx
    rdx = v13221;

    // 0x180ca28f2: mov r14, qword ptr [rbp - 0x60]
    r14 = v10606;

    // 0x180ca28fa: add rdx, r10
    rdx = v13229;

    // 0x180ca2938: imul rbx, rax
    rbx = v13279;

    // 0x180ca2974: mov r11, r12
    r11 = v13016;

    // 0x180ca298b: imul r15, rsi
    r15 = v13372;

    // 0x180ca299c: mov rdi, r9
    rdi = v13165;

    // 0x180ca29a6: imul rbx, r9
    rbx = v13360;

    // 0x180ca29be: sub r10, r12
    r10 = v13443;

    // 0x180ca29c4: add rdx, r12
    rdx = v13463;

    // 0x180ca29cb: add rdx, r10
    rdx = v13471;

    // 0x180ca29ce: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v12545;

    // 0x180ca29e9: imul r8, rax
    r8 = v13503;

    // 0x180ca29fa: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10233;

    // 0x180ca2a01: mov r9, r10
    r9 = v13525;

    // 0x180ca2a04: xor r9, rax
    r9 = v13523;

    // 0x180ca2a0b: mov rcx, r9
    rcx = v13536;

    // 0x180ca2a12: mov rsi, r9
    rsi = v13536;

    // 0x180ca2a31: mov rax, r10
    rax = v13525;

    // 0x180ca2a34: mov r9, r10
    r9 = v13525;

    // 0x180ca2a41: xor rax, rdx
    rax = v13593;

    // 0x180ca2a48: mov rcx, rax
    rcx = v13602;

    // 0x180ca2a4f: mov r8, rax
    r8 = v13602;

    // 0x180ca2a7f: imul rax, rdi
    rax = v13669;

    // 0x180ca2a98: add rdx, rax
    rdx = v13677;

    // 0x180ca2a9b: mov rax, r10
    rax = v13525;

    // 0x180ca2aa8: xor rax, rdi
    rax = v13713;

    // 0x180ca2aaf: mov rcx, rax
    rcx = v13722;

    // 0x180ca2ab6: mov rsi, rax
    rsi = v13722;

    // 0x180ca2adf: imul r8, qword ptr [rbp - 0x48]
    r8 = v13782;

    // 0x180ca2ae4: mov rax, rsi
    rax = v13762;

    // 0x180ca2afa: mov rax, qword ptr [rbp - 0x28]
    rax = v10235;

    // 0x180ca2b08: or r14, qword ptr [rbp - 0x190]
    r14 = v10679;

    // 0x180ca2b0f: mov rax, qword ptr [rbp - 0x58]
    rax = v12487;

    // 0x180ca2b13: sub rax, r9
    rax = v13842;

    // 0x180ca2b16: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v12316;

    // 0x180ca2b1d: or r14, rdi
    r14 = v13852;

    // 0x180ca2b20: mov r11, qword ptr [rbp - 0xf8]
    r11 = v12256;

    // 0x180ca2b27: or r14, r11
    r14 = v13861;

    // 0x180ca2b2a: or r14, qword ptr [rbp - 0x20]
    r14 = v12278;

    // 0x180ca2b2e: imul rax, r14
    rax = v13844;

    // 0x180ca2b32: add rax, r9
    rax = v13877;

    // 0x180ca2b43: add rsi, r9
    rsi = v13900;

    // 0x180ca2b50: xor r9, r15
    r9 = v13910;

    // 0x180ca2b57: mov rcx, r9
    rcx = v13919;

    // 0x180ca2b5e: mov rbx, r9
    rbx = v13919;

    // 0x180ca2b76: imul r10, qword ptr [rbp - 0x80]
    r10 = v13814;

    // 0x180ca2b7b: mov rcx, rbx
    rcx = v13959;

    // 0x180ca2ba4: add rcx, r9
    rcx = v14012;

    // 0x180ca2bc2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v11904;

    // 0x180ca2bd0: mov rcx, rdi
    rcx = v14047;

    // 0x180ca2bd7: mov rax, rdi
    rax = v14047;

    // 0x180ca2bf8: sub rax, r9
    rax = v14110;

    // 0x180ca2bfb: sub rax, r12
    rax = v14118;

    // 0x180ca2c19: add rdx, r9
    rdx = v14156;

    // 0x180ca2c1c: add rdx, r12
    rdx = v14164;

    // 0x180ca2c2c: add rdi, rcx
    rdi = v14182;

    // 0x180ca2c33: mov r9, qword ptr [rbp - 0x70]
    r9 = v10112;

    // 0x180ca2c3a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12393;

    // 0x180ca2c45: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13165;

    // 0x180ca2c4c: or rcx, qword ptr [rbp - 0x40]
    rcx = v14235;

    // 0x180ca2c50: mov rdi, qword ptr [rbp - 0x130]
    rdi = v12298;

    // 0x180ca2c64: mov r8, qword ptr [rbp - 0x118]
    r8 = v12448;

    // 0x180ca2c6f: imul rdi, rdx
    rdi = v14257;

    // 0x180ca2c94: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12329;

    // 0x180ca2c9f: add rax, rdx
    rax = v14287;

    // 0x180ca2cb4: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12474;

    // 0x180ca2ccb: mov rdx, rcx
    rdx = v14237;

    // 0x180ca2cce: imul rdx, r8
    rdx = v14341;

    // 0x180ca2cdc: mov r12, qword ptr [rbp - 0x78]
    r12 = v12461;

    // 0x180ca2cfd: mov r10, qword ptr [rbp - 0x48]
    r10 = v11620;

    // 0x180ca2d01: imul r11, r10
    r11 = v14381;

    // 0x180ca2d18: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12278;

    // 0x180ca2d1c: or rdx, rdi
    rdx = v14437;

    // 0x180ca2d1f: imul r8, rdx
    r8 = v14411;

    // 0x180ca2d37: mov r9, rcx
    r9 = v14237;

    // 0x180ca2d3a: imul r9, rax
    r9 = v14460;

    // 0x180ca2d3e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v12702;

    // 0x180ca2d6a: imul r8, r10
    r8 = v14486;

    // 0x180ca2d6e: mov r11, r10
    r11 = v14405;

    // 0x180ca2d84: imul rax, rdx
    rax = v14522;

    // 0x180ca2da3: imul rcx, rsi
    rcx = v14566;

    // 0x180ca2dbe: sub rsi, r9
    rsi = v14608;

    // 0x180ca2dd6: add rcx, r9
    rcx = v14634;

    // 0x180ca2de6: add r9, rsi
    r9 = v14624;

    // 0x180ca2de9: mov r8, qword ptr [rbp - 0x150]
    r8 = v12513;

    // 0x180ca2df0: mov r13, r8
    r13 = v14668;

    // 0x180ca2e04: mov r12, qword ptr [rbp - 0xb0]
    r12 = v12500;

    // 0x180ca2e3b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11147;

    // 0x180ca2e49: mov rsi, rcx
    rsi = v14757;

    // 0x180ca2e4c: mov rax, rcx
    rax = v14757;

    // 0x180ca2e53: mul r13
    rax = v14694;

    // 0x180ca2e56: mov r11, rax
    r11 = v14772;

    // 0x180ca2e59: mov rcx, rdx
    rcx = v14773;

    // 0x180ca2e5c: or rcx, rsi
    rcx = v14768;

    // 0x180ca2e68: mov rdi, qword ptr [rbp - 0x188]
    rdi = v11783;

    // 0x180ca2e81: mov rax, r8
    rax = v14668;

    // 0x180ca2e95: add rdx, rsi
    rdx = v14817;

    // 0x180ca2e98: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12500;

    // 0x180ca2ea3: add rsi, rdx
    rsi = v14828;

    // 0x180ca2ea6: mov r8, qword ptr [rbp - 0x80]
    r8 = v11640;

    // 0x180ca2eb3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10112;

    // 0x180ca2ed6: mov r10, rdx
    r10 = v14875;

    // 0x180ca2ee9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13881;

    // 0x180ca2efc: mov rdx, qword ptr [rbp - 0x170]
    rdx = v12236;

    // 0x180ca2f0c: sbb r12, rcx
    r12 = v14702;

    // 0x180ca2f0f: sub r13, rax
    r13 = v14974;

    // 0x180ca2f12: sbb r12, rsi
    r12 = v14982;

    // 0x180ca2f1d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v12919;

    // 0x180ca2f35: add rdx, rax
    rdx = v14954;

    // 0x180ca2f3b: add rdx, r13
    rdx = v15010;

    // 0x180ca2f41: mov r12, r10
    r12 = v14917;

    // 0x180ca2f72: imul rcx, r14
    rcx = v15107;

    // 0x180ca2f8d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12435;

    // 0x180ca2f94: mov rax, rcx
    rax = v15148;

    // 0x180ca2fa7: mov rdi, rcx
    rdi = v15148;

    // 0x180ca2faa: mov r9, qword ptr [rbp - 0x98]
    r9 = v13165;

    // 0x180ca2fb1: imul rdx, r9
    rdx = v15162;

    // 0x180ca2fb5: mov rsi, rax
    rsi = v15152;

    // 0x180ca2fc8: mov r10, qword ptr [rbp - 0x48]
    r10 = v11620;

    // 0x180ca2fcc: imul rcx, r10
    rcx = v15190;

    // 0x180ca2fd3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13762;

    // 0x180ca2fe7: imul rdx, r8
    rdx = v15224;

    // 0x180ca3019: add rdx, rsi
    rdx = v15284;

    // 0x180ca3024: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13631;

    // 0x180ca3048: imul rcx, r10
    rcx = v15323;

    // 0x180ca3076: imul rax, r9
    rax = v15393;

    // 0x180ca3084: imul rdx, r9
    rdx = v15399;

    // 0x180ca309a: sub rdx, rcx
    rdx = v15401;

    // 0x180ca30aa: imul rsi, r10
    rsi = v15429;

    // 0x180ca30be: imul rdi, qword ptr [rbp - 0x20]
    rdi = v15451;

    // 0x180ca30df: add rax, rcx
    rax = v15485;

    // 0x180ca30e8: add rax, r8
    rax = v15509;

    // 0x180ca3103: pop rbp
    rbp = v9476;

    // 0x18058744e: mov rbp, rsp
    rbp = v15556;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v9673;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v15292;

    // 0x180587484: mov rsi, rcx
    rsi = v15608;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v9837;

    // 0x1805874ad: imul rdx, rsi
    rdx = v15645;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v9686;

    // 0x1805874d4: add rcx, rsi
    rcx = t204;

    // 0x1805874d7: sub rcx, r10
    rcx = t205;

    // 0x1805874da: sub rcx, rdx
    rcx = t206;

    // 0x1805874dd: imul rcx, r8
    rcx = v15705;

    // 0x1805874e1: mov r14, r8
    r14 = v15674;

    // 0x1805874ea: add r10, rcx
    r10 = t207;

    // 0x180587521: mov rdi, r9
    rdi = v15578;

    // 0x18058752b: mov rcx, rdi
    rcx = v15805;

    // 0x180587532: mov rdx, rdi
    rdx = v15805;

    // 0x180587546: mov r10, r9
    r10 = v15578;

    // 0x180587549: mov r11, r9
    r11 = v15578;

    // 0x180587553: mov rcx, r10
    rcx = v15847;

    // 0x18058755a: mov r13, r10
    r13 = v15847;

    // 0x180587598: mov rsi, r9
    rsi = v15578;

    // 0x1805875a2: mov rcx, rsi
    rcx = v15943;

    // 0x1805875a9: mov rdi, rsi
    rdi = v15943;

    // 0x1805875dc: mov rsi, r11
    rsi = v15838;

    // 0x1805875e6: mov rcx, rsi
    rcx = v16017;

    // 0x1805875ed: mov rdi, rsi
    rdi = v16017;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v14660;

    // 0x180587628: mov rdi, rbx
    rdi = v16074;

    // 0x18058762b: xor rdi, rdx
    rdi = v16082;

    // 0x180587632: mov rcx, rdi
    rcx = v16093;

    // 0x180587639: mov rsi, rdi
    rsi = v16093;

    // 0x180587654: mov rdi, rbx
    rdi = v16074;

    // 0x180587657: xor rdi, rdx
    rdi = v16133;

    // 0x18058765e: mov rcx, rdi
    rcx = v16144;

    // 0x180587665: mov r11, rdi
    r11 = v16144;

    // 0x1805876b7: mov rdi, rbx
    rdi = v16074;

    // 0x1805876ba: xor rdi, rsi
    rdi = v16263;

    // 0x1805876c1: mov rcx, rdi
    rcx = v16274;

    // 0x1805876c8: mov r8, rdi
    r8 = v16274;

    // 0x1805876f3: mov r9, rsi
    r9 = v16349;

    // 0x180587707: mov rdi, rbx
    rdi = v16074;

    // 0x18058770a: xor rdi, rsi
    rdi = v16364;

    // 0x180587711: mov rcx, rdi
    rcx = v16375;

    // 0x180587718: mov r8, rdi
    r8 = v16375;

    // 0x180587772: or rax, rcx
    rax = v16510;

    // 0x18058777c: or rsi, r10
    rsi = v16202;

    // 0x180587786: or rax, rsi
    rax = v16523;

    // 0x180587793: imul rcx, rax
    rcx = v16566;

    // 0x1805877a4: mov r11, rax
    r11 = v16574;

    // 0x1805877c2: mov rsi, rax
    rsi = v16593;

    // 0x1805877c5: mov r10, rax
    r10 = v16593;

    // 0x1805877c8: xor rsi, rdx
    rsi = v16597;

    // 0x1805877cf: mov rcx, rsi
    rcx = v16610;

    // 0x1805877d6: mov rax, rsi
    rax = v16610;

    // 0x1805877dd: shr rax, cl
    rax = v16625;

    // 0x1805877ea: mov r8, r10
    r8 = v16601;

    // 0x1805877ed: xor r8, rdi
    r8 = v16639;

    // 0x1805877f4: mov rcx, r8
    rcx = v16650;

    // 0x1805877fb: mov r9, r8
    r9 = v16650;

    // 0x180587802: shr r9, cl
    r9 = v16665;

    // 0x18058781d: mov rsi, r10
    rsi = v16601;

    // 0x180587820: xor rsi, rdx
    rsi = v16701;

    // 0x180587827: mov rcx, rsi
    rcx = v16712;

    // 0x18058782e: mov rdi, rsi
    rdi = v16712;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = v14301;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v14450;

    // 0x180587872: add rdx, rcx
    rdx = v16789;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t208;

    // 0x18058788b: mov rcx, r9
    rcx = v16697;

    // 0x1805878ce: mov rdi, r10
    rdi = v16601;

    // 0x1805878d1: xor rdi, rsi
    rdi = v16900;

    // 0x1805878d8: mov rcx, rdi
    rcx = v16922;

    // 0x1805878df: mov r8, rdi
    r8 = v16922;

    // 0x180587912: mov rdi, r10
    rdi = v16601;

    // 0x180587915: xor rdi, rsi
    rdi = v16985;

    // 0x18058791c: mov rcx, rdi
    rcx = v16996;

    // 0x180587923: mov r8, rdi
    r8 = v16996;

    // 0x18058795e: mov r8, rbx
    r8 = v16074;

    // 0x180587961: xor r8, rdi
    r8 = v17080;

    // 0x180587968: mov rcx, r8
    rcx = v17091;

    // 0x18058796f: mov rax, r8
    rax = v17091;

    // 0x18058798a: mov r8, rbx
    r8 = v16074;

    // 0x18058798d: xor r8, rdi
    r8 = v17131;

    // 0x180587994: mov rcx, r8
    rcx = v17142;

    // 0x18058799b: mov r11, r8
    r11 = v17142;

    // 0x1805879dd: mov rdi, rbx
    rdi = v16074;

    // 0x1805879e0: xor rdi, rsi
    rdi = v17229;

    // 0x1805879e7: mov rcx, rdi
    rcx = v17240;

    // 0x1805879ee: mov r8, rdi
    r8 = v17240;

    // 0x180587a21: mov rdi, rbx
    rdi = v16074;

    // 0x180587a24: xor rdi, rsi
    rdi = v17303;

    // 0x180587a2b: mov rcx, rdi
    rcx = v17314;

    // 0x180587a32: mov r8, rdi
    r8 = v17314;

    // 0x180587a6d: mov r8, r11
    r8 = v17386;

    // 0x180587a70: xor r8, rdi
    r8 = v17388;

    // 0x180587a77: mov rcx, r8
    rcx = v17399;

    // 0x180587a7e: mov rax, r8
    rax = v17399;

    // 0x180587a99: mov r8, r11
    r8 = v17386;

    // 0x180587a9c: xor r8, rdi
    r8 = v17439;

    // 0x180587aa3: mov rcx, r8
    rcx = v17450;

    // 0x180587aaa: mov r15, r8
    r15 = v17450;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15608;

    // 0x180587ad6: sub r14, r9
    r14 = v17519;

    // 0x180587ad9: imul r14, rcx
    r14 = v17521;

    // 0x180587aff: mov rdi, r11
    rdi = v17386;

    // 0x180587b02: xor rdi, rsi
    rdi = v17556;

    // 0x180587b09: mov rcx, rdi
    rcx = v17567;

    // 0x180587b10: mov r8, rdi
    r8 = v17567;

    // 0x180587b44: mov rdi, r11
    rdi = v17386;

    // 0x180587b47: xor rdi, r8
    rdi = v17640;

    // 0x180587b4e: mov rcx, rdi
    rcx = v17651;

    // 0x180587b55: mov r10, r12
    r10 = v15075;

    // 0x180587b58: mov r12, rdi
    r12 = v17651;

    // 0x180587b97: xor r11, rsi
    r11 = v17744;

    // 0x180587b9e: mov rcx, r11
    rcx = v17753;

    // 0x180587ba5: mov rdi, r11
    rdi = v17753;

    // 0x180587bac: shr rdi, cl
    rdi = v17768;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v14190;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v14552;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v9476;

    // 0x180587bd9: mov rcx, qword ptr [r10 + 0x188]
    rcx = v15067;

    // 0x180587be7: mov rcx, qword ptr [r10 + 0x180]
    rcx = v15059;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15735;

    // 0x180587c1f: add r14, r9
    r14 = v17529;

    // 0x180587c22: mov rax, rdi
    rax = v17886;

    // 0x180587c40: imul rdi, rax
    rdi = v17924;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v15578;

    // 0x180587c59: mov rcx, r8
    rcx = v17967;

    // 0x180587c60: mov rax, r8
    rax = v17967;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15580;

    // 0x180587c92: imul r10, rcx
    r10 = v18046;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17501;

    // 0x180587ca0: mov r13, rdx
    r13 = v18074;

    // 0x180587cb1: mov r15, r13
    r15 = v18078;

    // 0x180587cc6: mov r8, rbx
    r8 = v16074;

    // 0x180587cde: xor rbx, rsi
    rbx = v18113;

    // 0x180587ce5: mov rcx, rbx
    rcx = v18122;

    // 0x180587cec: mov r14, rbx
    r14 = v18122;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v16202;

    // 0x180587d1d: lea rax, [r10 + rcx]
    rax = v18054;

    // 0x180587d24: mov rsi, r14
    rsi = v18172;

    // 0x180587d2d: sub rsi, rcx
    rsi = v18216;

    // 0x180587d40: imul rcx, qword ptr [rbp - 0x20]
    rcx = v18234;

    // 0x180587d5d: add rdi, rax
    rdi = v18254;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17664;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v16752;

    // 0x180587d76: mov rdi, rcx
    rdi = v18303;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v16799;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v16818;

    // 0x180587d8f: sub rsi, rax
    rsi = v18337;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = v16769;

    // 0x180587d99: mov rcx, rax
    rcx = v18347;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v16523;

    // 0x180587db0: imul rsi, r14
    rsi = v18339;

    // 0x180587db4: add rax, rsi
    rax = t209;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v17806;

    // 0x180587dd4: mov rax, rbx
    rax = v18190;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v18031;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17934;

    // 0x180587ddf: mov rbx, rsi
    rbx = v18411;

    // 0x180587de5: mov r10, rbx
    r10 = v18415;

    // 0x180587de8: or r10, rax
    r10 = v18422;

    // 0x180587deb: imul r10, rcx
    r10 = v18396;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t210;

    // 0x180587e1e: add r10, rcx
    r10 = t211;

    // 0x180587e21: imul r10, r14
    r10 = v18469;

    // 0x180587e25: add r10, rdx
    r10 = t212;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v17664;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = v16601;

    // 0x180587e49: add r9, r13
    r9 = v18512;

    // 0x180587e50: add r15, r9
    r15 = v18524;

    // 0x180587e53: sub r13, r9
    r13 = v18512;

    // 0x180587e56: add r8, r13
    r8 = v18536;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v17862;

    // 0x180587e60: add r11, rdx
    r11 = v18552;

    // 0x180587e63: add r11, r13
    r11 = v18536;

    // 0x180587e6a: add r15, r8
    r15 = v18570;

    // 0x180587e6d: sub r11, r8
    r11 = v18562;

    // 0x180587e74: add r11, r15
    r11 = v18574;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v17184;

    // 0x180587e89: or rax, r14
    rax = v18613;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v17819;

    // 0x180587e96: sub rcx, rdx
    rcx = v18636;

    // 0x180587e99: imul rax, rcx
    rax = v18638;

    // 0x180587e9d: add rax, rdx
    rax = v18646;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v17845;

    // 0x180587eb9: mov rax, r12
    rax = v18671;

    // 0x180587ebf: mov rcx, rax
    rcx = v18675;

    // 0x180587ecc: mov rax, r12
    rax = v18671;

    // 0x180587ed3: add rdx, rax
    rdx = v18686;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v17832;

    // 0x180587ee1: add r11, rdx
    r11 = v18690;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v15608;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v15580;

    // 0x180587f32: mov rsi, rax
    rsi = v18834;

    // 0x180587f3c: mov r10, rax
    r10 = v18847;

    // 0x180587f3f: mov rdi, rdx
    rdi = v18848;

    // 0x180587f42: add rdi, rsi
    rdi = v18843;

    // 0x180587f4f: mov rsi, rdi
    rsi = v18856;

    // 0x180587f59: mov r9, rax
    r9 = v18872;

    // 0x180587f5c: mov r8, rdx
    r8 = v18873;

    // 0x180587f6d: add r8, rax
    r8 = v18883;

    // 0x180587f70: add r8, rsi
    r8 = v18868;

    // 0x180587f73: add r9, rcx
    r9 = v18680;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v15717;

    // 0x180587f86: mov rcx, rbx
    rcx = v18804;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v16349;

    // 0x180587fb3: mov rax, r12
    rax = v18671;

    // 0x180587fb9: mov rcx, rax
    rcx = v18974;

    // 0x180587fbc: add rdx, rsi
    rdx = v18966;

    // 0x180587fbf: mov rax, r15
    rax = v18698;

    // 0x180587fc6: add rax, rdx
    rax = v18981;

    // 0x180587fc9: mov rsi, rax
    rsi = v18995;

    // 0x180587fde: mov rax, r10
    rax = v18852;

    // 0x180587fe4: add rdx, r13
    rdx = v19011;

    // 0x180587fe7: add rdx, rdi
    rdx = v19007;

    // 0x180587fea: add rax, rcx
    rax = v18979;

    // 0x180587ff8: add rax, r9
    rax = v18903;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v17664;

    // 0x180588023: mov r8, r14
    r8 = v18620;

    // 0x180588034: sub rcx, rax
    rcx = v19118;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v17501;

    // 0x18058803b: imul rcx, rbx
    rcx = v19120;

    // 0x18058803f: add rcx, rax
    rcx = v19130;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v17793;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v17934;

    // 0x18058805e: imul rax, r15
    rax = v19148;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v15578;

    // 0x180588082: add r8, r9
    r8 = v19174;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v18172;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v18031;

    // 0x1805880a6: imul r10, r9
    r10 = v19202;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v16483;

    // 0x1805880d8: add rdx, rcx
    rdx = v19270;

    // 0x180588109: add rax, rdi
    rax = v19332;

    // 0x18058810c: imul rax, rbx
    rax = v19334;

    // 0x180588120: imul rcx, r15
    rcx = v19356;

    // 0x180588134: imul rdx, r9
    rdx = v19378;

    // 0x18058814d: sub rdi, r9
    rdi = v19390;

    // 0x18058815d: imul r10, qword ptr [rbp - 0x20]
    r10 = v19422;

    // 0x180588175: add r8, r9
    r8 = v19470;

    // 0x18058817b: add r8, rdi
    r8 = v19486;

    // 0x180588196: pop rbp
    rbp = v15551;

    // 0x1803ce142: mov rsp, r12
    rsp = v19078;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14222;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18316;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18373;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18481;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9211;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9494;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9491;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9221;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9686;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14937;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9482;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9488;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18594;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v18650;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15129;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t241;
    *(uint8_t*)0x7fff001feec6 = t242;
    *(uint8_t*)0x7fff001feec5 = t243;
    *(uint8_t*)0x7fff001feec4 = t244;
    *(uint8_t*)0x7fff001feec3 = t245;
    *(uint8_t*)0x7fff001feec2 = t246;
    *(uint8_t*)0x7fff001feec1 = t247;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t248;
    *(uint8_t*)0x7fff001feee6 = t249;
    *(uint8_t*)0x7fff001feee5 = t250;
    *(uint8_t*)0x7fff001feee4 = t251;
    *(uint8_t*)0x7fff001feee3 = t252;
    *(uint8_t*)0x7fff001feee2 = t253;
    *(uint8_t*)0x7fff001feee1 = t254;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t283;
    *(uint8_t*)0x7fff001fef7e = t284;
    *(uint8_t*)0x7fff001fef7d = t285;
    *(uint8_t*)0x7fff001fef7c = t286;
    *(uint8_t*)0x7fff001fef7b = t287;
    *(uint8_t*)0x7fff001fef7a = t288;
    *(uint8_t*)0x7fff001fef79 = t289;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c9895: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b77cb3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b77cc4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808b4d20: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808b4d38: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1808b4ddb: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2824;

    // 0x1808b4e14: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x1808b4e2a: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3064;

    // 0x1808b4e70: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3144;

    // 0x1808b4e8c: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3166;

    // 0x1808b4e9f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf952ed1e7d639b16;

    // 0x1808b4eb2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1510f7587deb8434;

    // 0x1808b4ec9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1510f7587deb8433;

    // 0x1808b4ed0: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3249;

    // 0x1808b4ef6: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1808b4f1d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37c005df8734f94a;

    // 0x1808b4f24: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1808b4f2f: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3377;

    // 0x1808b4f3b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t297;
    *(uint8_t*)0x7fff001fedae = t298;
    *(uint8_t*)0x7fff001fedad = t299;
    *(uint8_t*)0x7fff001fedac = t300;
    *(uint8_t*)0x7fff001fedab = t301;
    *(uint8_t*)0x7fff001fedaa = t302;
    *(uint8_t*)0x7fff001feda9 = t303;
    *(uint64_t*)0x7fff001feda8 = v3390;

    // 0x1808b4f47: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v3403;

    // 0x1808b4f53: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t311;
    *(uint8_t*)0x7fff001feda6 = t312;
    *(uint8_t*)0x7fff001feda5 = t313;
    *(uint8_t*)0x7fff001feda4 = t314;
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint64_t*)0x7fff001feda0 = v3416;

    // 0x1808b4f6a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t318;
    *(uint8_t*)0x7fff001fed9e = t319;
    *(uint8_t*)0x7fff001fed9d = t320;
    *(uint8_t*)0x7fff001fed9c = t321;
    *(uint8_t*)0x7fff001fed9b = t322;
    *(uint8_t*)0x7fff001fed9a = t323;
    *(uint8_t*)0x7fff001fed99 = t324;
    *(uint64_t*)0x7fff001fed98 = v3431;

    // 0x1808b4f79: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t325;
    *(uint8_t*)0x7fff001fedc6 = t326;
    *(uint8_t*)0x7fff001fedc5 = t327;
    *(uint8_t*)0x7fff001fedc4 = t328;
    *(uint8_t*)0x7fff001fedc3 = t329;
    *(uint8_t*)0x7fff001fedc2 = t330;
    *(uint8_t*)0x7fff001fedc1 = t331;
    *(uint64_t*)0x7fff001fedc0 = v3444;

    // 0x1808b4f85: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3457;

    // 0x1808b4f99: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t332;
    *(uint8_t*)0x7fff001fed06 = t333;
    *(uint8_t*)0x7fff001fed05 = t334;
    *(uint8_t*)0x7fff001fed04 = t335;
    *(uint8_t*)0x7fff001fed03 = t336;
    *(uint8_t*)0x7fff001fed02 = t337;
    *(uint8_t*)0x7fff001fed01 = t338;
    *(uint64_t*)0x7fff001fed00 = v3472;

    // 0x1808b4fa8: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3485;

    // 0x1808b4fb7: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3498;

    // 0x1808b4fcc: mov dword ptr [rax + rdx], r8d
    *(uint8_t*)0x180331093 = 0x0;
    *(uint8_t*)0x180331092 = 0x0;
    *(uint8_t*)0x180331091 = 0x0;
    *(uint8_t*)0x180331090 = 0x0;
    *(uint32_t*)0x180331090 = 0x0;

    // 0x1808b5031: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3230;

    // 0x1808b5046: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3653;

    // 0x1808b5084: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3739;

    // 0x1808b509e: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3364;

    // 0x1808b50da: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x18033109f = t339;
    *(uint8_t*)0x18033109e = t340;
    *(uint8_t*)0x18033109d = t341;
    *(uint8_t*)0x18033109c = t342;
    *(uint8_t*)0x18033109b = t343;
    *(uint8_t*)0x18033109a = t344;
    *(uint8_t*)0x180331099 = t345;
    *(uint64_t*)0x180331098 = v3840;

    // 0x1808b514c: add eax, r8d
    *(bytes<0>*)<sym> = t346;

    // 0x1808b5152: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b515c: cmp rdx, 0xc
    *(bytes<0>*)<sym> = t347;

    // 0x1808b5160: adc r9d, eax
    *(bytes<0>*)<sym> = t348;

    // 0x1808b51b4: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3872;

    // 0x1808b51c9: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3209;

    // 0x1808b51e9: add eax, r8d
    *(bytes<0>*)<sym> = t346;

    // 0x1808b51ec: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t349;
    *(uint8_t*)0x7fff001fed86 = t350;
    *(uint8_t*)0x7fff001fed85 = t351;
    *(uint8_t*)0x7fff001fed84 = t352;
    *(uint8_t*)0x7fff001fed83 = t353;
    *(uint8_t*)0x7fff001fed82 = t354;
    *(uint8_t*)0x7fff001fed81 = t355;
    *(uint64_t*)0x7fff001fed80 = v3910;

    // 0x1808b5207: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b5219: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t356;

    // 0x1808b521d: adc r9d, eax
    *(bytes<0>*)<sym> = t357;

    // 0x1808b523c: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4281;

    // 0x1808b5246: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4073;

    // 0x1808b5270: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4363;

    // 0x1808b528b: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b5294: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b53ae: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4760;

    // 0x1808b53df: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b53ef: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1808b53ff: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b540e: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b543c: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v5059;

    // 0x1808b549d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5151;

    // 0x1808b5546: cmp r11, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x1808b554c: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t359;
    *(uint8_t*)0x7fff001fee2c = t359;

    // 0x1808b557e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t360;
    *(uint8_t*)0x7fff001fed2e = t361;
    *(uint8_t*)0x7fff001fed2d = t362;
    *(uint8_t*)0x7fff001fed2c = t363;
    *(uint8_t*)0x7fff001fed2b = t364;
    *(uint8_t*)0x7fff001fed2a = t365;
    *(uint8_t*)0x7fff001fed29 = t366;
    *(uint64_t*)0x7fff001fed28 = v5323;

    // 0x1808b558f: cmp r11, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1808b5596: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2f = t368;

    // 0x1808b55c3: mov ecx, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x1808b55d5: cmp r11, rsi
    *(bytes<0>*)<sym> = t370;

    // 0x1808b55ef: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = t371;

    // 0x1808b55f5: movzx ecx, cl
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1808b55f8: and ecx, eax
    *(bytes<0>*)<sym> = t374;

    // 0x1808b55fa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t375;
    *(uint8_t*)0x7fff001fed96 = t376;
    *(uint8_t*)0x7fff001fed95 = t377;
    *(uint8_t*)0x7fff001fed94 = t378;
    *(uint8_t*)0x7fff001fed93 = t379;
    *(uint8_t*)0x7fff001fed92 = t380;
    *(uint8_t*)0x7fff001fed91 = t381;
    *(uint64_t*)0x7fff001fed90 = v5539;

    // 0x1808b5738: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5927;

    // 0x1808b574e: mov dword ptr [rbp - 0xbc], edi
    *(uint32_t*)0x7fff001fed74 = 0x30af69c2;

    // 0x1808b575c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5972;

    // 0x1808b5771: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5994;

    // 0x1808b5790: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t382;
    *(uint8_t*)0x7fff001fed26 = t383;
    *(uint8_t*)0x7fff001fed25 = t384;
    *(uint8_t*)0x7fff001fed24 = t385;
    *(uint8_t*)0x7fff001fed23 = t386;
    *(uint8_t*)0x7fff001fed22 = t387;
    *(uint8_t*)0x7fff001fed21 = t388;
    *(uint64_t*)0x7fff001fed20 = v6019;

    // 0x1808b57ec: cmp rdi, rax
    *(bytes<0>*)<sym> = t389;

    // 0x1808b57f7: movzx eax, r9b
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x1808b57fb: and ecx, eax
    *(bytes<0>*)<sym> = t392;

    // 0x1808b5800: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v6150;

    // 0x1808b58ef: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t400;
    *(uint8_t*)0x7fff001fed36 = t401;
    *(uint8_t*)0x7fff001fed35 = t402;
    *(uint8_t*)0x7fff001fed34 = t403;
    *(uint8_t*)0x7fff001fed33 = t404;
    *(uint8_t*)0x7fff001fed32 = t405;
    *(uint8_t*)0x7fff001fed31 = t406;
    *(uint64_t*)0x7fff001fed30 = v6431;

    // 0x1808b5912: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6475;

    // 0x1808b592a: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1808b5935: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6526;

    // 0x1808b596a: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v6597;

    // 0x1808b598a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t407;
    *(uint8_t*)0x7fff001fed46 = t408;
    *(uint8_t*)0x7fff001fed45 = t409;
    *(uint8_t*)0x7fff001fed44 = t410;
    *(uint8_t*)0x7fff001fed43 = t411;
    *(uint8_t*)0x7fff001fed42 = t412;
    *(uint8_t*)0x7fff001fed41 = t413;
    *(uint64_t*)0x7fff001fed40 = v6639;

    // 0x1808b5a0d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6785;

    // 0x1808b5a22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfcc8a4132b0774b2;

    // 0x1808b5a3d: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6674;

    // 0x1808b5a70: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbba363c9b7e5e96d;

    // 0x1808b5aa9: mov word ptr [rcx + rbx], r13w
    *(uint16_t*)0x7fff001fed78 = 0x69c2;

    // 0x1808b5ac7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c421c7e7c8afca4;

    // 0x1808b5b57: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v7169;

    // 0x1808b5b8e: mov eax, r10d
    *(bytes<0>*)<sym> = t421;

    // 0x1808b5be8: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7329;

    // 0x1808b5c82: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v7526;

    // 0x1808b5cc6: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v7069;

    // 0x1808b5cd0: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7627;

    // 0x1808b5d1b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b5d25: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808b5d4d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t429;
    *(uint8_t*)0x7fff001fed9e = t430;
    *(uint8_t*)0x7fff001fed9d = t431;
    *(uint8_t*)0x7fff001fed9c = t432;
    *(uint8_t*)0x7fff001fed9b = t433;
    *(uint8_t*)0x7fff001fed9a = t434;
    *(uint8_t*)0x7fff001fed99 = t435;
    *(uint64_t*)0x7fff001fed98 = v7791;

    // 0x1808b5d70: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v7818;

    // 0x1808b5e6e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa2ba5c251142cccf;

    // 0x1808b5ea4: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8164;

    // 0x1808b5f38: xor r12d, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1808b5f3b: imul r12d, r15d
    *(bytes<0>*)<sym> = t437;

    // 0x1808b5f3f: xor esi, eax
    *(bytes<0>*)<sym> = t438;

    // 0x1808b5f41: imul esi, r14d
    *(bytes<0>*)<sym> = t439;

    // 0x1808b5f45: xor esi, r12d
    *(bytes<0>*)<sym> = t440;

    // 0x1808b5f50: mov ecx, esi
    *(bytes<0>*)<sym> = t441;

    // 0x1808b5fba: mov eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t371;

    // 0x1808b6006: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v8628;

    // 0x1808b6011: mov qword ptr [r12 + 0x38], rdi
    *(uint64_t*)0x7fff001fee78 = v8643;

    // 0x1808b601a: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t449;
    *(uint8_t*)0x7fff001feebe = t450;
    *(uint8_t*)0x7fff001feebd = t451;
    *(uint8_t*)0x7fff001feebc = t452;
    *(uint8_t*)0x7fff001feebb = t453;
    *(uint8_t*)0x7fff001feeba = t454;
    *(uint8_t*)0x7fff001feeb9 = t455;
    *(uint64_t*)0x7fff001feeb8 = v8656;

    // 0x1808b6023: mov qword ptr [r12 + 0x80], rdi
    *(uint64_t*)0x7fff001feec0 = v8669;

    // 0x1808b6032: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t456;
    *(uint8_t*)0x7fff001fef0e = t457;
    *(uint8_t*)0x7fff001fef0d = t458;
    *(uint8_t*)0x7fff001fef0c = t459;
    *(uint8_t*)0x7fff001fef0b = t460;
    *(uint8_t*)0x7fff001fef0a = t461;
    *(uint8_t*)0x7fff001fef09 = t462;
    *(uint64_t*)0x7fff001fef08 = v8682;

    // 0x1808b603a: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v8525;

    // 0x1808b6042: mov qword ptr [r12 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t470;
    *(uint8_t*)0x7fff001fefbe = t471;
    *(uint8_t*)0x7fff001fefbd = t472;
    *(uint8_t*)0x7fff001fefbc = t473;
    *(uint8_t*)0x7fff001fefbb = t474;
    *(uint8_t*)0x7fff001fefba = t475;
    *(uint8_t*)0x7fff001fefb9 = t476;
    *(uint64_t*)0x7fff001fefb8 = v8547;

    // 0x1808b60ad: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8793;

    // 0x1808b60b5: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8806;

    // 0x1808b6146: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v8962;

    // 0x180196f2b: push r15
    *(uint8_t*)0x7fff001feff7 = t484;
    *(uint8_t*)0x7fff001feff6 = t485;
    *(uint8_t*)0x7fff001feff5 = t486;
    *(uint8_t*)0x7fff001feff4 = t487;
    *(uint8_t*)0x7fff001feff3 = t488;
    *(uint8_t*)0x7fff001feff2 = t489;
    *(uint8_t*)0x7fff001feff1 = t490;
    *(uint64_t*)0x7fff001feff0 = v9215;

    // 0x180196f2d: push r14
    *(uint8_t*)0x7fff001fefef = t491;
    *(uint8_t*)0x7fff001fefee = t492;
    *(uint8_t*)0x7fff001fefed = t493;
    *(uint8_t*)0x7fff001fefec = t494;
    *(uint8_t*)0x7fff001fefeb = t495;
    *(uint8_t*)0x7fff001fefea = t496;
    *(uint8_t*)0x7fff001fefe9 = t497;
    *(uint64_t*)0x7fff001fefe8 = v9219;

    // 0x180196f2f: push r13
    *(uint8_t*)0x7fff001fefe7 = t498;
    *(uint8_t*)0x7fff001fefe6 = t499;
    *(uint8_t*)0x7fff001fefe5 = t500;
    *(uint8_t*)0x7fff001fefe4 = t501;
    *(uint8_t*)0x7fff001fefe3 = t502;
    *(uint8_t*)0x7fff001fefe2 = t503;
    *(uint8_t*)0x7fff001fefe1 = t504;
    *(uint64_t*)0x7fff001fefe0 = v9239;

    // 0x180196f31: push r12
    *(uint64_t*)0x7fff001fefd8 = v9229;

    // 0x180196f33: push rsi
    *(uint8_t*)0x7fff001fefd7 = t505;
    *(uint8_t*)0x7fff001fefd6 = t506;
    *(uint8_t*)0x7fff001fefd5 = t507;
    *(uint8_t*)0x7fff001fefd4 = t508;
    *(uint8_t*)0x7fff001fefd3 = t509;
    *(uint8_t*)0x7fff001fefd2 = t510;
    *(uint8_t*)0x7fff001fefd1 = t511;
    *(uint64_t*)0x7fff001fefd0 = v9235;

    // 0x180196f34: push rdi
    *(uint8_t*)0x7fff001fefcf = t512;
    *(uint8_t*)0x7fff001fefce = t513;
    *(uint8_t*)0x7fff001fefcd = t514;
    *(uint8_t*)0x7fff001fefcc = t515;
    *(uint8_t*)0x7fff001fefcb = t516;
    *(uint8_t*)0x7fff001fefca = t517;
    *(uint8_t*)0x7fff001fefc9 = t518;
    *(uint64_t*)0x7fff001fefc8 = v9193;

    // 0x180196f35: push rbp
    *(uint8_t*)0x7fff001fefc7 = t519;
    *(uint8_t*)0x7fff001fefc6 = t520;
    *(uint8_t*)0x7fff001fefc5 = t521;
    *(uint8_t*)0x7fff001fefc4 = t522;
    *(uint8_t*)0x7fff001fefc3 = t523;
    *(uint8_t*)0x7fff001fefc2 = t524;
    *(uint8_t*)0x7fff001fefc1 = t525;
    *(uint64_t*)0x7fff001fefc0 = v9249;

    // 0x180196f36: push rbx
    *(uint8_t*)0x7fff001fefbf = t526;
    *(uint8_t*)0x7fff001fefbe = t527;
    *(uint8_t*)0x7fff001fefbd = t528;
    *(uint8_t*)0x7fff001fefbc = t529;
    *(uint8_t*)0x7fff001fefbb = t530;
    *(uint8_t*)0x7fff001fefba = t531;
    *(uint8_t*)0x7fff001fefb9 = t532;
    *(uint64_t*)0x7fff001fefb8 = v9227;

    // 0x180196f3e: mov ebx, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x180196f91: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v9479;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9463;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9548;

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
    *(uint64_t*)0x7fff001fee78 = v9199;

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
    *(uint64_t*)0x7fff001fee28 = v9562;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t541;
    *(uint8_t*)0x7fff001fee26 = t542;
    *(uint8_t*)0x7fff001fee25 = t543;
    *(uint8_t*)0x7fff001fee24 = t544;
    *(uint8_t*)0x7fff001fee23 = t545;
    *(uint8_t*)0x7fff001fee22 = t546;
    *(uint8_t*)0x7fff001fee21 = t547;
    *(uint64_t*)0x7fff001fee20 = v9473;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9673;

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
    *(uint64_t*)0x7fff001feeb8 = v9433;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v9439;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9211;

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
    *(uint8_t*)0x7fff001feee7 = t548;
    *(uint8_t*)0x7fff001feee6 = t549;
    *(uint8_t*)0x7fff001feee5 = t550;
    *(uint8_t*)0x7fff001feee4 = t551;
    *(uint8_t*)0x7fff001feee3 = t552;
    *(uint8_t*)0x7fff001feee2 = t553;
    *(uint8_t*)0x7fff001feee1 = t554;
    *(uint64_t*)0x7fff001feee0 = v9494;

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
    *(uint8_t*)0x7fff001feeff = t555;
    *(uint8_t*)0x7fff001feefe = t556;
    *(uint8_t*)0x7fff001feefd = t557;
    *(uint8_t*)0x7fff001feefc = t558;
    *(uint8_t*)0x7fff001feefb = t559;
    *(uint8_t*)0x7fff001feefa = t560;
    *(uint8_t*)0x7fff001feef9 = t561;
    *(uint64_t*)0x7fff001feef8 = v9491;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9689;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9837;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t562;
    *(uint8_t*)0x7fff001fef0e = t563;
    *(uint8_t*)0x7fff001fef0d = t564;
    *(uint8_t*)0x7fff001fef0c = t565;
    *(uint8_t*)0x7fff001fef0b = t566;
    *(uint8_t*)0x7fff001fef0a = t567;
    *(uint8_t*)0x7fff001fef09 = t568;
    *(uint64_t*)0x7fff001fef08 = v9221;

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
    *(uint8_t*)0x7fff001fef37 = t569;
    *(uint8_t*)0x7fff001fef36 = t570;
    *(uint8_t*)0x7fff001fef35 = t571;
    *(uint8_t*)0x7fff001fef34 = t572;
    *(uint8_t*)0x7fff001fef33 = t573;
    *(uint8_t*)0x7fff001fef32 = t574;
    *(uint8_t*)0x7fff001fef31 = t575;
    *(uint64_t*)0x7fff001fef30 = v9686;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v9485;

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
    *(uint8_t*)0x7fff001fef67 = t576;
    *(uint8_t*)0x7fff001fef66 = t577;
    *(uint8_t*)0x7fff001fef65 = t578;
    *(uint8_t*)0x7fff001fef64 = t579;
    *(uint8_t*)0x7fff001fef63 = t580;
    *(uint8_t*)0x7fff001fef62 = t581;
    *(uint8_t*)0x7fff001fef61 = t582;
    *(uint64_t*)0x7fff001fef60 = v9482;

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
    *(uint8_t*)0x7fff001fef7f = t583;
    *(uint8_t*)0x7fff001fef7e = t584;
    *(uint8_t*)0x7fff001fef7d = t585;
    *(uint8_t*)0x7fff001fef7c = t586;
    *(uint8_t*)0x7fff001fef7b = t587;
    *(uint8_t*)0x7fff001fef7a = t588;
    *(uint8_t*)0x7fff001fef79 = t589;
    *(uint64_t*)0x7fff001fef78 = v9488;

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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9850;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t590;
    *(uint8_t*)0x7fff001fefbe = t591;
    *(uint8_t*)0x7fff001fefbd = t592;
    *(uint8_t*)0x7fff001fefbc = t593;
    *(uint8_t*)0x7fff001fefbb = t594;
    *(uint8_t*)0x7fff001fefba = t595;
    *(uint8_t*)0x7fff001fefb9 = t596;
    *(uint64_t*)0x7fff001fefb8 = v9476;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9253;

    // 0x1803b557d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10116;

    // 0x1808d57a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10149;

    // 0x1808d57b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10170;

    // 0x180ca1f13: push rbp
    *(uint8_t*)0x7fff001fee37 = t590;
    *(uint8_t*)0x7fff001fee36 = t591;
    *(uint8_t*)0x7fff001fee35 = t592;
    *(uint8_t*)0x7fff001fee34 = t593;
    *(uint8_t*)0x7fff001fee33 = t594;
    *(uint8_t*)0x7fff001fee32 = t595;
    *(uint8_t*)0x7fff001fee31 = t596;
    *(uint64_t*)0x7fff001fee30 = v9476;

    // 0x180ca1f50: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10248;

    // 0x180ca1ffe: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x53;
    *(uint8_t*)0x7fff001fecb6 = 0xd;
    *(uint8_t*)0x7fff001fecb5 = 0x72;
    *(uint8_t*)0x7fff001fecb4 = 0x97;
    *(uint8_t*)0x7fff001fecb3 = 0xc5;
    *(uint8_t*)0x7fff001fecb2 = 0x7f;
    *(uint8_t*)0x7fff001fecb1 = 0x84;
    *(uint64_t*)0x7fff001fecb0 = v10388;

    // 0x180ca2057: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca2065: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10567;

    // 0x180ca2079: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd503feb2c61b470e;

    // 0x180ca2083: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v10606;

    // 0x180ca2093: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2ae4dd054583fb98;

    // 0x180ca209a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10638;

    // 0x180ca20aa: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2ae4dd054583fb97;

    // 0x180ca20ad: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v10235;

    // 0x180ca20b5: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10679;

    // 0x180ca20c9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10231;

    // 0x180ca20d0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10714;

    // 0x180ca21a4: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xeb;
    *(uint8_t*)0x7fff001fec9e = 0x5c;
    *(uint8_t*)0x7fff001fec9d = 0x1;
    *(uint8_t*)0x7fff001fec9c = 0x6a;
    *(uint8_t*)0x7fff001fec9b = 0x4c;
    *(uint8_t*)0x7fff001fec9a = 0xd5;
    *(uint8_t*)0x7fff001fec99 = 0xa0;
    *(uint64_t*)0x7fff001fec98 = v10983;

    // 0x180ca21b8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11003;

    // 0x180ca21bc: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0xfd;
    *(uint8_t*)0x7fff001feced = 0x21;
    *(uint8_t*)0x7fff001fecec = 0x7f;
    *(uint8_t*)0x7fff001feceb = 0xee;
    *(uint8_t*)0x7fff001fecea = 0x9f;
    *(uint8_t*)0x7fff001fece9 = 0x96;
    *(uint64_t*)0x7fff001fece8 = v10864;

    // 0x180ca21db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca21e1: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x180ca21f4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca21fa: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11106;

    // 0x180ca2211: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ca2217: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v11147;

    // 0x180ca2247: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v10112;

    // 0x180ca228e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xad97ec3d6412648c;

    // 0x180ca22c6: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v11282;

    // 0x180ca22d9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xba4f673801ebf7ef;

    // 0x180ca22e2: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180ca2328: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7bb8d794447037a2;

    // 0x180ca2330: mov dword ptr [rbp - 0x8c], eax
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180ca2396: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11598;

    // 0x180ca23a4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11620;

    // 0x180ca23ae: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11640;

    // 0x180ca23c7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7aa69faa3cbb8d3a;

    // 0x180ca23cd: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180ca2405: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x1d;
    *(uint8_t*)0x7fff001fecce = 0xf5;
    *(uint8_t*)0x7fff001feccd = 0x73;
    *(uint8_t*)0x7fff001feccc = 0x94;
    *(uint8_t*)0x7fff001feccb = 0x5f;
    *(uint8_t*)0x7fff001fecca = 0x2b;
    *(uint8_t*)0x7fff001fecc9 = 0xd8;
    *(uint64_t*)0x7fff001fecc8 = v11667;

    // 0x180ca2418: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4273204a376e7b4f;

    // 0x180ca2421: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v11783;

    // 0x180ca246c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9079d3503eae93e;

    // 0x180ca2475: mov dword ptr [rbp - 0x84], eax
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180ca24ee: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11904;

    // 0x180ca2524: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x41;
    *(uint8_t*)0x7fff001fecfe = 0x18;
    *(uint8_t*)0x7fff001fecfd = 0x9a;
    *(uint8_t*)0x7fff001fecfc = 0x85;
    *(uint8_t*)0x7fff001fecfb = 0x1e;
    *(uint8_t*)0x7fff001fecfa = 0xf2;
    *(uint8_t*)0x7fff001fecf9 = 0x21;
    *(uint64_t*)0x7fff001fecf8 = v12008;

    // 0x180ca257d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v12189;

    // 0x180ca259b: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12236;

    // 0x180ca25a9: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v12256;

    // 0x180ca25ba: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12278;

    // 0x180ca25c5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12298;

    // 0x180ca25cf: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v12316;

    // 0x180ca25d9: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v12329;

    // 0x180ca2610: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t597;
    *(uint8_t*)0x7fff001fed16 = t598;
    *(uint8_t*)0x7fff001fed15 = t599;
    *(uint8_t*)0x7fff001fed14 = t600;
    *(uint8_t*)0x7fff001fed13 = t601;
    *(uint8_t*)0x7fff001fed12 = t602;
    *(uint8_t*)0x7fff001fed11 = t603;
    *(uint64_t*)0x7fff001fed10 = v12393;

    // 0x180ca2630: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x2e;
    *(uint8_t*)0x7fff001fecbe = 0x8e;
    *(uint8_t*)0x7fff001fecbd = 0x78;
    *(uint8_t*)0x7fff001fecbc = 0x17;
    *(uint8_t*)0x7fff001fecbb = 0x91;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0xb0;
    *(uint64_t*)0x7fff001fecb8 = v12416;

    // 0x180ca263a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v12435;

    // 0x180ca2645: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v12448;

    // 0x180ca2650: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12461;

    // 0x180ca2658: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12474;

    // 0x180ca2666: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12487;

    // 0x180ca2671: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v12500;

    // 0x180ca267f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12513;

    // 0x180ca269b: mov qword ptr [rax + r10], r13
    *(uint64_t*)0x7fff001fec70 = v12530;

    // 0x180ca26bc: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v12545;

    // 0x180ca273b: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v12702;

    // 0x180ca2748: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v12719;

    // 0x180ca274f: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v10233;

    // 0x180ca2763: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12763;

    // 0x180ca2784: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v12784;

    // 0x180ca27d6: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v12892;

    // 0x180ca27ed: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xdd;
    *(uint8_t*)0x7fff001fecde = 0x24;
    *(uint8_t*)0x7fff001fecdd = 0x12;
    *(uint8_t*)0x7fff001fecdc = 0x15;
    *(uint8_t*)0x7fff001fecdb = 0xdf;
    *(uint8_t*)0x7fff001fecda = 0x59;
    *(uint8_t*)0x7fff001fecd9 = 0xf6;
    *(uint64_t*)0x7fff001fecd8 = v12919;

    // 0x180ca27f8: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v12938;

    // 0x180ca280d: mov qword ptr [rdx + r10], r12
    *(uint64_t*)0x7fff001fec70 = v12959;

    // 0x180ca281f: movdqu xmmword ptr [rbx + r15], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0xdd;
    *(uint8_t*)0x7fff001fec86 = 0x24;
    *(uint8_t*)0x7fff001fec85 = 0x12;
    *(uint8_t*)0x7fff001fec84 = 0x15;
    *(uint8_t*)0x7fff001fec83 = 0xdf;
    *(uint8_t*)0x7fff001fec82 = 0x59;
    *(uint8_t*)0x7fff001fec81 = 0xf6;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffdd241215df59f646;

    // 0x180ca2949: mov qword ptr [r8 + rdx], r10
    *(uint64_t*)0x7fff001fec70 = v13309;

    // 0x180ca299f: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v13165;

    // 0x180ca2a26: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v13515;

    // 0x180ca2a60: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v13631;

    // 0x180ca2ace: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee26 = 0x44;
    *(uint8_t*)0x7fff001fee25 = 0x4b;
    *(uint8_t*)0x7fff001fee24 = 0x8e;
    *(uint64_t*)0x7fff001fee20 = v13762;

    // 0x180ca2b35: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13881;

    // 0x180ca2c2f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v14190;

    // 0x180ca2c37: mov qword ptr [r9], rdi
    *(uint64_t*)0x7fff001fee40 = v14190;

    // 0x180ca2c41: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t604;
    *(uint8_t*)0x7fff001fee4e = t605;
    *(uint8_t*)0x7fff001fee4d = t606;
    *(uint8_t*)0x7fff001fee4c = t607;
    *(uint8_t*)0x7fff001fee4b = t608;
    *(uint8_t*)0x7fff001fee4a = t609;
    *(uint8_t*)0x7fff001fee49 = t610;
    *(uint64_t*)0x7fff001fee48 = v14222;

    // 0x180ca2ca2: mov qword ptr [r9 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v14301;

    // 0x180ca2eb7: mov qword ptr [rdx + 0x78], r15
    *(uint64_t*)0x7fff001feeb8 = v14450;

    // 0x180ca2ecf: mov qword ptr [rdx + 0x80], r10
    *(uint64_t*)0x7fff001feec0 = v14552;

    // 0x180ca2eed: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14937;

    // 0x180ca2f2e: mov qword ptr [r10 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v14660;

    // 0x180ca2f44: mov qword ptr [r10 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v15067;

    // 0x180ca2f4b: mov qword ptr [r10 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v15059;

    // 0x180ca2f86: mov qword ptr [r10 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v15129;

    // 0x180ca301c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15292;

    // 0x180ca304f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15353;

    // 0x180ca3064: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x5f;
    *(uint8_t*)0x7fff001fefee = 0xb7;
    *(uint8_t*)0x7fff001fefed = 0x99;
    *(uint8_t*)0x7fff001fefec = 0x2a;
    *(uint8_t*)0x7fff001fefeb = 0x21;
    *(uint8_t*)0x7fff001fefea = 0xff;
    *(uint8_t*)0x7fff001fefe9 = 0x6a;
    *(uint64_t*)0x7fff001fefe8 = v15374;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t611;
    *(uint8_t*)0x7fff001fee36 = t612;
    *(uint8_t*)0x7fff001fee35 = t613;
    *(uint8_t*)0x7fff001fee34 = t614;
    *(uint8_t*)0x7fff001fee33 = t615;
    *(uint8_t*)0x7fff001fee32 = t616;
    *(uint8_t*)0x7fff001fee31 = t617;
    *(uint64_t*)0x7fff001fee30 = v15551;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7018a75f6c6b15ca;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15608;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x12e229d35ce47164;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t618;
    *(uint8_t*)0x7fff001fed16 = t619;
    *(uint8_t*)0x7fff001fed15 = t620;
    *(uint8_t*)0x7fff001fed14 = t621;
    *(uint8_t*)0x7fff001fed13 = t622;
    *(uint8_t*)0x7fff001fed12 = t623;
    *(uint8_t*)0x7fff001fed11 = t624;
    *(uint64_t*)0x7fff001fed10 = v15676;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t625;
    *(uint8_t*)0x7fff001fee1e = t626;
    *(uint8_t*)0x7fff001fee1d = t627;
    *(uint8_t*)0x7fff001fee1c = t628;
    *(uint8_t*)0x7fff001fee1b = t629;
    *(uint8_t*)0x7fff001fee1a = t630;
    *(uint8_t*)0x7fff001fee19 = t631;
    *(uint64_t*)0x7fff001fee18 = v15735;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1bbc18b5352b8f8b;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1bbc18b5352b8f8c;

    // 0x180587514: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587586: mov byte ptr [rbp - 9], r8b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v15578;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x18058761a: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16202;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15717;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa4c45c2fc1c329b8;

    // 0x1805876aa: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v16180;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b7f4004dc456891;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v16349;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xd52b7afd14f15491;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xbf;
    *(uint8_t*)0x7fff001fedc6 = 0xc0;
    *(uint8_t*)0x7fff001fedc5 = 0xdc;
    *(uint8_t*)0x7fff001fedc4 = 0x75;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x27;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v15580;

    // 0x180587754: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16483;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16510;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16523;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16541;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x80;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0x46;
    *(uint64_t*)0x7fff001fed48 = v16752;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x14;
    *(uint8_t*)0x7fff001fed54 = 0xf4;
    *(uint8_t*)0x7fff001fed53 = 0x89;
    *(uint8_t*)0x7fff001fed52 = 0x62;
    *(uint8_t*)0x7fff001fed51 = 0x85;
    *(uint64_t*)0x7fff001fed50 = v16769;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xd;
    *(uint8_t*)0x7fff001fed66 = 0x6d;
    *(uint8_t*)0x7fff001fed65 = 0xf7;
    *(uint8_t*)0x7fff001fed64 = 0x3b;
    *(uint8_t*)0x7fff001fed63 = 0xad;
    *(uint8_t*)0x7fff001fed62 = 0x9;
    *(uint8_t*)0x7fff001fed61 = 0x59;
    *(uint64_t*)0x7fff001fed60 = v16799;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t632;
    *(uint8_t*)0x7fff001fed5e = t633;
    *(uint8_t*)0x7fff001fed5d = t634;
    *(uint8_t*)0x7fff001fed5c = t635;
    *(uint8_t*)0x7fff001fed5b = t636;
    *(uint8_t*)0x7fff001fed5a = t637;
    *(uint8_t*)0x7fff001fed59 = t638;
    *(uint64_t*)0x7fff001fed58 = v16818;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0x62;
    *(uint8_t*)0x7fff001fed2d = 0x90;
    *(uint8_t*)0x7fff001fed2c = 0x7b;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x87;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v16839;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe61a8d8e7f08184;

    // 0x1805878ba: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16601;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa54ad652d21eb08e;

    // 0x180587904: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa67abdb337bb1780;

    // 0x180587951: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17184;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x284249bdfbf0eff9;

    // 0x1805879d0: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7f9707fadaf7d51c;

    // 0x180587a13: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = 0x57408ba2d3eb915a;

    // 0x180587a5c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17501;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587af1: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b37: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180587b8a: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v17664;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0x8a;
    *(uint8_t*)0x7fff001feda2 = 0xad;
    *(uint8_t*)0x7fff001feda1 = 0xb3;
    *(uint64_t*)0x7fff001feda0 = v17793;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xd9;
    *(uint8_t*)0x7fff001fedae = 0xdf;
    *(uint8_t*)0x7fff001fedad = 0x81;
    *(uint8_t*)0x7fff001fedac = 0x71;
    *(uint8_t*)0x7fff001fedab = 0xd8;
    *(uint8_t*)0x7fff001fedaa = 0x12;
    *(uint8_t*)0x7fff001feda9 = 0x54;
    *(uint64_t*)0x7fff001feda8 = v17806;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t639;
    *(uint8_t*)0x7fff001fed96 = t640;
    *(uint8_t*)0x7fff001fed95 = t641;
    *(uint8_t*)0x7fff001fed94 = t642;
    *(uint8_t*)0x7fff001fed93 = t643;
    *(uint8_t*)0x7fff001fed92 = t644;
    *(uint8_t*)0x7fff001fed91 = t645;
    *(uint64_t*)0x7fff001fed90 = v17819;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17832;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17845;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17862;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x3e;
    *(uint8_t*)0x7fff001fed46 = 0xa5;
    *(uint8_t*)0x7fff001fed45 = 0xc1;
    *(uint8_t*)0x7fff001fed44 = 0x79;
    *(uint8_t*)0x7fff001fed43 = 0xdf;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0x48;
    *(uint64_t*)0x7fff001fed40 = v17886;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17934;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18031;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0xd5;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x79;
    *(uint8_t*)0x7fff001fed7b = 0x91;
    *(uint8_t*)0x7fff001fed7a = 0x75;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v18172;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0xfc;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0x43;
    *(uint8_t*)0x7fff001fee0b = 0xcb;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xca;
    *(uint64_t*)0x7fff001fee08 = v18284;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0xfc;
    *(uint8_t*)0x7fff001fee45 = 0x1a;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0xcb;
    *(uint8_t*)0x7fff001fee42 = 0x73;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v18284;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x80;
    *(uint8_t*)0x7fff001fee7a = 0x30;
    *(uint8_t*)0x7fff001fee79 = 0x46;
    *(uint64_t*)0x7fff001fee78 = v18316;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t646;
    *(uint8_t*)0x7fff001feebe = t647;
    *(uint8_t*)0x7fff001feebd = t648;
    *(uint8_t*)0x7fff001feebc = t649;
    *(uint8_t*)0x7fff001feebb = t650;
    *(uint8_t*)0x7fff001feeba = t651;
    *(uint8_t*)0x7fff001feeb9 = t652;
    *(uint64_t*)0x7fff001feeb8 = v18373;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t653;
    *(uint8_t*)0x7fff001feec6 = t654;
    *(uint8_t*)0x7fff001feec5 = t655;
    *(uint8_t*)0x7fff001feec4 = t656;
    *(uint8_t*)0x7fff001feec3 = t657;
    *(uint8_t*)0x7fff001feec2 = t658;
    *(uint8_t*)0x7fff001feec1 = t659;
    *(uint64_t*)0x7fff001feec0 = v18481;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18594;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t660;
    *(uint8_t*)0x7fff001fefbe = t661;
    *(uint8_t*)0x7fff001fefbd = t662;
    *(uint8_t*)0x7fff001fefbc = t663;
    *(uint8_t*)0x7fff001fefbb = t664;
    *(uint8_t*)0x7fff001fefba = t665;
    *(uint8_t*)0x7fff001fefb9 = t666;
    *(uint64_t*)0x7fff001fefb8 = v18650;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v19062;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v19070;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v19284;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x96;
    *(uint8_t*)0x7fff001fefe6 = 0x55;
    *(uint8_t*)0x7fff001fefe5 = 0x9f;
    *(uint8_t*)0x7fff001fefe4 = 0x22;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0x68;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v19313;

    // 0x1803ce145: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce14a;

    // 0x1803ce152: call qword ptr [rax + 0xf8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce158;

    // 0x5b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
