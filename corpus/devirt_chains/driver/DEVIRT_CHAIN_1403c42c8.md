# Devirtualized pseudocode — chain driver_1403c42c8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c42c8` |
| seed | `0x4cd631bbd4f64b8a` |
| insns_emulated | `3324` |
| expected_insns | `867` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x12b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 818 |
| raw mem_writes | 5900 |
| stmts after lifting | 2012 |
| constant-only writes before fold | 1108 |
| constant-only writes after fold  | 1108 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 548 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x12b8
```

## CSE common sub-expressions

```
    t1 = (v3751 & v3738)
    t2 = (v3771 >> 0x16)
    t3 = (v3773 & v3738)
    t4 = (v3928 >> 0x2c)
    t5 = (v3971 & v3969)
    t6 = (v3914 & v3969)
    t7 = (v3998 >> 0x21)
    t8 = (v3895 >> 0x20)
    t9 = zext<?>(v4153)
   t10 = (v3916 & v4170)
   t11 = (v4187 << 0x21)
   t12 = (v4195 | v4172)
   t13 = (v4202 - v4230)
   t14 = (v4248 + v4238)
   t15 = (v4260 + v4268)
   t16 = (v5115 ^ v5111)
   t17 = (v5117 * v5111)
   t18 = (v5128 >> 0x3c)
   t19 = (v5137 >> 0x20)
   t20 = (v5139 >> (zext<64>(extract<7:0>(v5130)) & 0x3f))
   t21 = (v5146 ^ v5124)
   t22 = (v5185 * v5111)
   t23 = (v5198 ^ v5196)
   t24 = (v5200 * v5196)
   t25 = (v5211 >> 0x3c)
   t26 = (v5220 >> 0x20)
   t27 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
   t28 = (v5229 ^ v5207)
   t29 = (v5236 * v5196)
   t30 = (v5192 ^ v5243)
   t31 = (v5254 ^ v5247)
   t32 = (v5265 ^ v5263)
   t33 = (v5267 * v5263)
   t34 = (v5278 >> 0x3c)
   t35 = (v5287 >> 0x20)
   t36 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
   t37 = (v5296 ^ v5274)
   t38 = (v5303 * v5263)
   t39 = (v5310 ^ v5243)
   t40 = (v5323 ^ v5321)
   t41 = (v5325 * v5321)
   t42 = (v5336 >> 0x3c)
   t43 = (v5345 >> 0x20)
   t44 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t45 = (v5361 ^ v5314)
   t46 = (v5363 | v5256)
   t47 = (v5354 ^ v5332)
   t48 = (v5377 * v5321)
   t49 = (v5384 ^ v5243)
   t50 = (v5395 ^ v5388)
   t51 = (v5397 | v5370)
   t52 = concat(0x0, ((v5439 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5445)
   t54 = (v5457 ^ v5455)
   t55 = (v5459 * v5455)
   t56 = (v5470 >> 0x3c)
   t57 = (v5479 >> 0x20)
   t58 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
   t59 = (v5488 ^ v5466)
   t60 = (v5495 * v5455)
   t61 = (v5502 ^ v5243)
   t62 = (v5524 - v5093)
   t63 = (v5534 - v5419)
   t64 = (v5550 + v5542)
   t65 = (v5552 * v5453)
   t66 = (v5586 + v5607)
   t67 = (v5658 - v5651)
   t68 = (v5716 - v5712)
   t69 = (v5829 | v5417)
   t70 = (v5813 * v5831)
   t71 = (v5821 + v5838)
   t72 = (v5874 - v5113)
   t73 = (v5884 - v5113)
   t74 = (v5925 * v5842)
   t75 = (v5937 + v5113)
   t76 = zext<?>(v5957)
   t77 = zext<?>(v5965)
   t78 = zext<?>(v5970)
   t79 = zext<?>(v5990)
   t80 = zext<?>(v5998)
   t81 = (v5955 >> 0x18)
   t82 = zext<?>(v6042)
   t83 = zext<?>(v6045)
   t84 = concat(0x0, (((~(v6062) & ~(v6066)) == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, (((~(v6079) & ~(v6083)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6104)
   t87 = zext<?>(v6115)
   t88 = zext<?>(v6123)
   t89 = zext<?>(v6132)
   t90 = zext<?>(v6141)
   t91 = (v6133 << 0x18)
   t92 = (v5999 | v6149)
   t93 = (v6172 >> 0x30)
   t94 = zext<?>(v6183)
   t95 = concat(0x0, (((~(v6200) & ~(v6204)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6208)
   t97 = concat(0x0, ((v6229 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6233)
   t99 = zext<?>(v6241)
  t100 = concat(0x0, (((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6303)
  t102 = zext<?>(v6312)
  t103 = concat(0x0, ((v6333 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6337)
  t105 = zext<?>(v6345)
  t106 = zext<?>(v6353)
  t107 = zext<?>(v6362)
  t108 = zext<?>(v6371)
  t109 = zext<?>(v6380)
  t110 = (v6389 & v6156)
  t111 = (v6381 << 0x30)
  t112 = (v6391 | v6398)
  t113 = (v6414 | v6416)
  t114 = (v6412 + v6416)
  t115 = (v6425 - v6418)
  t116 = (v6437 - v6405)
  t117 = (v6427 & v6455)
  t118 = (v6416 >> 0x26)
  t119 = zext<?>(v6489)
  t120 = zext<?>(v6505)
  t121 = (v6429 & v6455)
  t122 = zext<?>(v6529)
  t123 = (v6530 << 0x26)
  t124 = (v6538 | v6514)
  t125 = (v6545 - v6405)
  t126 = (v6560 + v6588)
  t127 = (v6578 - v6588)
  t128 = (v6600 * v6612)
  t129 = (v6619 + v6592)
  t130 = -(v6834)
  t131 = (v6846 * v6854)
  t132 = (v6856 + v6838)
  t133 = (v6879 * v6881)
  t134 = (v6883 + v6887)
  t135 = (v6889 - v6897)
  t136 = (v6887 + v6881)
  t137 = (v6911 - v6897)
  t138 = (v6919 - v6907)
  t139 = (v6907 + v3272)
  t140 = (v6927 * v6943)
  t141 = (v6935 + v6945)
  t142 = (v6968 - v6970)
  t143 = (v7002 * v6943)
  t144 = (v7010 + v6994)
  t145 = (v7035 + v7033)
  t146 = (v7045 + v7037)
  t147 = (v7055 * v6854)
  t148 = (v7065 + v7073)
  t149 = (v7169 * v6854)
  t150 = (v7205 + v7177)
  t151 = (v7221 + v7213)
  t152 = (v7223 + v5611)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2805)
  t238 = extract<55:48>(v2805)
  t239 = extract<47:40>(v2805)
  t240 = extract<39:32>(v2805)
  t241 = extract<31:24>(v2805)
  t242 = extract<23:16>(v2805)
  t243 = extract<15:8>(v2805)
  t244 = extract<63:56>(v2818)
  t245 = extract<55:48>(v2818)
  t246 = extract<47:40>(v2818)
  t247 = extract<39:32>(v2818)
  t248 = extract<31:24>(v2818)
  t249 = extract<23:16>(v2818)
  t250 = extract<15:8>(v2818)
  t251 = extract<63:56>(v2911)
  t252 = extract<55:48>(v2911)
  t253 = extract<47:40>(v2911)
  t254 = extract<39:32>(v2911)
  t255 = extract<31:24>(v2911)
  t256 = extract<23:16>(v2911)
  t257 = extract<15:8>(v2911)
  t258 = extract<63:56>(v2944)
  t259 = extract<55:48>(v2944)
  t260 = extract<47:40>(v2944)
  t261 = extract<39:32>(v2944)
  t262 = extract<31:24>(v2944)
  t263 = extract<23:16>(v2944)
  t264 = extract<15:8>(v2944)
  t265 = extract<63:56>(v2959)
  t266 = extract<55:48>(v2959)
  t267 = extract<47:40>(v2959)
  t268 = extract<39:32>(v2959)
  t269 = extract<31:24>(v2959)
  t270 = extract<23:16>(v2959)
  t271 = extract<15:8>(v2959)
  t272 = extract<63:56>(v2974)
  t273 = extract<55:48>(v2974)
  t274 = extract<47:40>(v2974)
  t275 = extract<39:32>(v2974)
  t276 = extract<31:24>(v2974)
  t277 = extract<23:16>(v2974)
  t278 = extract<15:8>(v2974)
  t279 = extract<63:56>(v2987)
  t280 = extract<55:48>(v2987)
  t281 = extract<47:40>(v2987)
  t282 = extract<39:32>(v2987)
  t283 = extract<31:24>(v2987)
  t284 = extract<23:16>(v2987)
  t285 = extract<15:8>(v2987)
  t286 = extract<63:56>(v3000)
  t287 = extract<55:48>(v3000)
  t288 = extract<47:40>(v3000)
  t289 = extract<39:32>(v3000)
  t290 = extract<31:24>(v3000)
  t291 = extract<23:16>(v3000)
  t292 = extract<15:8>(v3000)
  t293 = extract<63:56>(v3013)
  t294 = extract<55:48>(v3013)
  t295 = extract<47:40>(v3013)
  t296 = extract<39:32>(v3013)
  t297 = extract<31:24>(v3013)
  t298 = extract<23:16>(v3013)
  t299 = extract<15:8>(v3013)
  t300 = extract<63:56>(v3973)
  t301 = extract<55:48>(v3973)
  t302 = extract<47:40>(v3973)
  t303 = extract<39:32>(v3973)
  t304 = extract<31:24>(v3973)
  t305 = extract<23:16>(v3973)
  t306 = extract<15:8>(v3973)
  t307 = (v3991 - v3973)
  t308 = (extract<31:0>(v4000) + zext<?>(v4147))
  t309 = extract<63:56>(v4202)
  t310 = extract<55:48>(v4202)
  t311 = extract<47:40>(v4202)
  t312 = extract<39:32>(v4202)
  t313 = extract<31:24>(v4202)
  t314 = extract<23:16>(v4202)
  t315 = extract<15:8>(v4202)
  t316 = extract<63:56>(v4272)
  t317 = extract<55:48>(v4272)
  t318 = extract<47:40>(v4272)
  t319 = extract<39:32>(v4272)
  t320 = extract<31:24>(v4272)
  t321 = extract<23:16>(v4272)
  t322 = extract<15:8>(v4272)
  t323 = (extract<31:0>(v5443) & 0x1)
  t324 = extract<63:56>(v5506)
  t325 = extract<55:48>(v5506)
  t326 = extract<47:40>(v5506)
  t327 = extract<39:32>(v5506)
  t328 = extract<31:24>(v5506)
  t329 = extract<23:16>(v5506)
  t330 = extract<15:8>(v5506)
  t331 = extract<63:56>(v5453)
  t332 = extract<55:48>(v5453)
  t333 = extract<47:40>(v5453)
  t334 = extract<39:32>(v5453)
  t335 = extract<31:24>(v5445)
  t336 = extract<23:16>(v5445)
  t337 = extract<15:8>(v5445)
  t338 = extract<63:56>(v5611)
  t339 = extract<55:48>(v5611)
  t340 = extract<47:40>(v5611)
  t341 = extract<39:32>(v5611)
  t342 = extract<31:24>(v5611)
  t343 = extract<23:16>(v5611)
  t344 = extract<15:8>(v5611)
  t345 = extract<63:56>(v5831)
  t346 = extract<55:48>(v5831)
  t347 = extract<47:40>(v5831)
  t348 = extract<39:32>(v5831)
  t349 = extract<31:24>(v5831)
  t350 = extract<23:16>(v5831)
  t351 = extract<15:8>(v5831)
  t352 = (0xd6b1ef94 | extract<31:0>(v5955))
  t353 = extract<31:0>((v5955 + v4051))
  t354 = (v5965 - v5957)
  t355 = (v5965 & 0xffffff)
  t356 = (v5970 & 0xffffff)
  t357 = extract<31:0>((v6026 + v6006))
  t358 = (0x716bebd6 | extract<31:0>(v6006))
  t359 = (0xb1ef94 - v5990)
  t360 = (v5998 - v5990)
  t361 = extract<63:56>(v6091)
  t362 = extract<55:48>(v6091)
  t363 = extract<47:40>(v6091)
  t364 = extract<39:32>(v6091)
  t365 = extract<31:24>(v6091)
  t366 = extract<23:16>(v6091)
  t367 = extract<15:8>(v6091)
  t368 = (v6042 + extract<31:0>(v6068))
  t369 = (v6104 & 0xffffff)
  t370 = (v6104 - v6045)
  t371 = (v6123 - extract<31:0>(v6085))
  t372 = (0xffffff & v6132)
  t373 = (0x3671 | extract<31:0>(v6174))
  t374 = (0x6bebd6 - v6115)
  t375 = (extract<31:0>(v6006) + extract<31:0>(v6068))
  t376 = (v6208 & 0xffffff)
  t377 = (extract<31:0>(v6231) & extract<31:0>(v6068))
  t378 = (v6233 | extract<31:0>(v6206))
  t379 = (v6141 - v6115)
  t380 = extract<63:56>(v6266)
  t381 = extract<55:48>(v6266)
  t382 = extract<47:40>(v6266)
  t383 = extract<39:32>(v6266)
  t384 = extract<31:24>(v6266)
  t385 = extract<23:16>(v6266)
  t386 = extract<15:8>(v6266)
  t387 = extract<63:56>(v5855)
  t388 = extract<55:48>(v5855)
  t389 = extract<47:40>(v5855)
  t390 = extract<39:32>(v5855)
  t391 = extract<31:24>(v5855)
  t392 = extract<23:16>(v5855)
  t393 = extract<15:8>(v5855)
  t394 = extract<63:56>(v5945)
  t395 = extract<55:48>(v5945)
  t396 = extract<47:40>(v5945)
  t397 = extract<39:32>(v5945)
  t398 = extract<31:24>(v5945)
  t399 = extract<23:16>(v5945)
  t400 = extract<15:8>(v5945)
  t401 = (v6045 + extract<31:0>(v6085))
  t402 = -(v6303)
  t403 = (v6312 & 0xffffff)
  t404 = (extract<31:0>(v6335) & extract<31:0>(v6085))
  t405 = (v6337 | extract<31:0>(v6301))
  t406 = (v6345 + v6183)
  t407 = (0x3671 + extract<31:0>(v6174))
  t408 = (v6362 + v6241)
  t409 = (v6371 - v6353)
  t410 = (0xd9c5af | extract<31:0>(v6473))
  t411 = (v6466 - v6459)
  t412 = ((0xd9c5af + extract<31:0>(v6473)) + zext<?>(v6499))
  t413 = (v6466 - v6514)
  t414 = (v6505 - (v6489 + zext<?>(v6523)))
  t415 = extract<63:56>(v6623)
  t416 = extract<55:48>(v6623)
  t417 = extract<47:40>(v6623)
  t418 = extract<39:32>(v6623)
  t419 = extract<31:24>(v6623)
  t420 = extract<23:16>(v6623)
  t421 = extract<15:8>(v6623)
  t422 = extract<63:56>(v6860)
  t423 = extract<55:48>(v6860)
  t424 = extract<47:40>(v6860)
  t425 = extract<39:32>(v6860)
  t426 = extract<31:24>(v6860)
  t427 = extract<23:16>(v6860)
  t428 = extract<15:8>(v6860)
  t429 = extract<63:56>(v6949)
  t430 = extract<55:48>(v6949)
  t431 = extract<47:40>(v6949)
  t432 = extract<39:32>(v6949)
  t433 = extract<31:24>(v6949)
  t434 = extract<23:16>(v6949)
  t435 = extract<15:8>(v6949)
  t436 = extract<63:56>(v7014)
  t437 = extract<55:48>(v7014)
  t438 = extract<47:40>(v7014)
  t439 = extract<39:32>(v7014)
  t440 = extract<31:24>(v7014)
  t441 = extract<23:16>(v7014)
  t442 = extract<15:8>(v7014)
  t443 = extract<63:56>(v7077)
  t444 = extract<55:48>(v7077)
  t445 = extract<47:40>(v7077)
  t446 = extract<39:32>(v7077)
  t447 = extract<31:24>(v7077)
  t448 = extract<23:16>(v7077)
  t449 = extract<15:8>(v7077)
  t450 = extract<7:0>(v7299)
  t451 = (0x2 * extract<7:0>(v7299))
  t452 = (0x3 * extract<7:0>(v7299))
  t453 = (0x4 * extract<7:0>(v7299))
  t454 = (0x5 * extract<7:0>(v7299))
  t455 = (0x6 * extract<7:0>(v7299))
  t456 = (0x7 * extract<7:0>(v7299))
  t457 = (0x8 * extract<7:0>(v7299))
  t458 = (0x9 * extract<7:0>(v7299))
  t459 = (0xa * extract<7:0>(v7299))
  t460 = (0xb * extract<7:0>(v7299))
  t461 = (0xc * extract<7:0>(v7299))
  t462 = (0xd * extract<7:0>(v7299))
  t463 = (0xe * extract<7:0>(v7299))
  t464 = (0xf * extract<7:0>(v7299))
  t465 = (0x10 * extract<7:0>(v7299))
  t466 = (0x11 * extract<7:0>(v7299))
  t467 = (0x12 * extract<7:0>(v7299))
  t468 = (0x13 * extract<7:0>(v7299))
  t469 = (0x14 * extract<7:0>(v7299))
  t470 = (0x15 * extract<7:0>(v7299))
  t471 = (0x16 * extract<7:0>(v7299))
  t472 = (0x17 * extract<7:0>(v7299))
  t473 = (0x18 * extract<7:0>(v7299))
  t474 = (0x19 * extract<7:0>(v7299))
  t475 = (0x1a * extract<7:0>(v7299))
  t476 = (0x1b * extract<7:0>(v7299))
  t477 = (0x1c * extract<7:0>(v7299))
  t478 = (0x1d * extract<7:0>(v7299))
  t479 = (0x1e * extract<7:0>(v7299))
  t480 = (0x1f * extract<7:0>(v7299))
  t481 = (0x20 * extract<7:0>(v7299))
  t482 = (0x21 * extract<7:0>(v7299))
  t483 = (0x22 * extract<7:0>(v7299))
  t484 = (0x23 * extract<7:0>(v7299))
  t485 = (0x24 * extract<7:0>(v7299))
  t486 = (0x25 * extract<7:0>(v7299))
  t487 = (0x26 * extract<7:0>(v7299))
  t488 = (0x27 * extract<7:0>(v7299))
  t489 = (0x28 * extract<7:0>(v7299))
  t490 = (0x29 * extract<7:0>(v7299))
  t491 = (0x2a * extract<7:0>(v7299))
  t492 = (0x2b * extract<7:0>(v7299))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b9d034: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14136a551: mov rbp, rsp
    rbp = v2770;

    // 0x14136a55b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14136a566: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14136a56f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14136a578: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14136a5b1: mov r11, rsi
    r11 = v2873;

    // 0x14136a5b4: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14136a5c3: mov rdx, rax
    rdx = v2879;

    // 0x14136a5c9: mov rsi, rdx
    rsi = v2883;

    // 0x14136a5dc: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14136a5e5: imul rdi, r11
    rdi = v2903;

    // 0x14136a5ef: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14136a5fe: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14136a606: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14136a615: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14136a61d: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14136a629: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14136a635: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14136a641: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14136a665: mov rcx, rax
    rcx = v2879;

    // 0x14136a668: sub rcx, rdi
    rcx = v3041;

    // 0x14136a66b: mov r8, r11
    r8 = v2875;

    // 0x14136a66e: imul rcx, r11
    rcx = v3043;

    // 0x14136a6ad: imul rcx, r8
    rcx = v3109;

    // 0x14136a6b1: mov r13, r8
    r13 = v3051;

    // 0x14136a6c7: mov r15, rdi
    r15 = v3140;

    // 0x14136a701: imul r8, r13
    r8 = v3172;

    // 0x14136a72c: imul rax, r15
    rax = v3250;

    // 0x14136a778: imul rcx, r13
    rcx = v3338;

    // 0x14136a77c: mov rax, rdx
    rax = v2883;

    // 0x14136a79c: imul rsi, r15
    rsi = v3370;

    // 0x14136a7d1: imul rcx, r13
    rcx = v3456;

    // 0x14136a7f2: imul rax, r15
    rax = v3497;

    // 0x14136a82b: imul rcx, r13
    rcx = v3583;

    // 0x14136a855: imul rdx, r15
    rdx = v3622;

    // 0x14136a8a1: mov r11, r14
    r11 = v2972;

    // 0x14136a8a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2974;

    // 0x14136a8ab: mov r13, rsi
    r13 = v3749;

    // 0x14136a8ae: and r13, rcx
    r13 = t1;

    // 0x14136a8b5: mov r12, rsi
    r12 = v3749;

    // 0x14136a8b8: shr r12, 0x16
    r12 = t2;

    // 0x14136a8bc: and r12, rcx
    r12 = t3;

    // 0x14136a8bf: mov r9, r14
    r9 = v2972;

    // 0x14136a8c2: mov rsi, r14
    rsi = v2972;

    // 0x14136a8db: mov rcx, r13
    rcx = v3753;

    // 0x14136a8e2: mov rdx, r12
    rdx = v3780;

    // 0x14136a8e9: mov rax, rdx
    rax = v3835;

    // 0x14136a8f4: mov rdi, rcx
    rdi = v3848;

    // 0x14136a8fb: add rdi, r13
    rdi = v3829;

    // 0x14136a8fe: mov rbx, rdi
    rbx = v3861;

    // 0x14136a901: add rdi, rax
    rdi = v3841;

    // 0x14136a914: mov r10, qword ptr [rbp - 0x30]
    r10 = v2911;

    // 0x14136a918: lea r8, [rdi + r10]
    r8 = v3895;

    // 0x14136a91f: add rdi, rdi
    rdi = v3899;

    // 0x14136a922: mov r14, r8
    r14 = v3897;

    // 0x14136a925: sub r8, rdi
    r8 = v3897;

    // 0x14136a92c: mov rax, qword ptr [rbp - 0x10]
    rax = v2974;

    // 0x14136a930: shr rax, 0x2c
    rax = t4;

    // 0x14136a93c: mov rax, qword ptr [rbp - 0x18]
    rax = v3719;

    // 0x14136a940: imul rax, qword ptr [rbp - 0x38]
    rax = v3952;

    // 0x14136a953: mov rdi, r10
    rdi = v3895;

    // 0x14136a956: and rdi, rax
    rdi = t5;

    // 0x14136a95d: and r14, rax
    r14 = t6;

    // 0x14136a960: mov r9, r10
    r9 = v3895;

    // 0x14136a963: shr r9, 0x21
    r9 = t7;

    // 0x14136a967: mov rdi, r15
    rdi = v3888;

    // 0x14136a988: mov r13, qword ptr [rbp - 0x60]
    r13 = v3409;

    // 0x14136a98c: mov r13, qword ptr [r11 + r13]
    r13 = v3194;

    // 0x14136a9ab: shr r10, 0x20
    r10 = t8;

    // 0x14136a9b9: adc edi, r9d
    rdi = t9;

    // 0x14136a9bc: add edi, ecx
    rdi = t9;

    // 0x14136a9c8: and r8, rcx
    r8 = t10;

    // 0x14136a9ce: sbb edi, r15d
    rdi = t9;

    // 0x14136a9d1: shl rdi, 0x21
    rdi = t11;

    // 0x14136a9d5: or rdi, r8
    rdi = t12;

    // 0x14136a9dc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3682;

    // 0x14136a9e8: sub rdi, rcx
    rdi = t13;

    // 0x14136a9eb: mov rdx, rcx
    rdx = v4230;

    // 0x14136a9f8: add rcx, rdi
    rcx = t14;

    // 0x14136aa08: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4250;

    // 0x14136aa0d: add rax, rcx
    rax = t15;

    // 0x14136aa1e: mov rsi, r13
    rsi = v4051;

    // 0x14136aa28: mov rcx, rsi
    rcx = v4302;

    // 0x14136aa2f: mov rax, rsi
    rax = v4302;

    // 0x14136aa46: mov rdi, r13
    rdi = v4051;

    // 0x14136aa50: mov rcx, rdi
    rcx = v4349;

    // 0x14136aa57: mov r8, rdi
    r8 = v4349;

    // 0x14136aa5e: shr r8, cl
    r8 = v4364;

    // 0x14136aa6c: mov r9, r8
    r9 = v4389;

    // 0x14136aa79: mov rsi, r13
    rsi = v4051;

    // 0x14136aa83: mov rcx, rsi
    rcx = v4406;

    // 0x14136aa8a: mov r8, rsi
    r8 = v4406;

    // 0x14136aab5: mov rsi, r13
    rsi = v4051;

    // 0x14136aabf: mov rcx, rsi
    rcx = v4473;

    // 0x14136aac6: mov r8, rsi
    r8 = v4473;

    // 0x14136ab0d: mov r8, r13
    r8 = v4051;

    // 0x14136ab17: mov rcx, r8
    rcx = v4584;

    // 0x14136ab1e: mov r9, r8
    r9 = v4584;

    // 0x14136ab25: shr r9, cl
    r9 = v4599;

    // 0x14136ab4b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3536;

    // 0x14136ab4f: mov r10, qword ptr [rax + rdi]
    r10 = v3194;

    // 0x14136ab56: mov r9, rcx
    r9 = v4654;

    // 0x14136ab63: mov r8, r10
    r8 = v4652;

    // 0x14136ab6d: mov rcx, r8
    rcx = v4669;

    // 0x14136ab74: mov rax, r8
    rax = v4669;

    // 0x14136ab81: mov r11, r9
    r11 = v4698;

    // 0x14136ab99: mov r8, r10
    r8 = v4652;

    // 0x14136aba3: mov rcx, r8
    rcx = v4740;

    // 0x14136abaa: mov rdx, r8
    rdx = v4740;

    // 0x14136abc8: mov r8, r10
    r8 = v4652;

    // 0x14136abd2: mov rcx, r8
    rcx = v4798;

    // 0x14136abd9: mov r9, r8
    r9 = v4798;

    // 0x14136ac0b: mov r8, qword ptr [rbp - 0x38]
    r8 = v3121;

    // 0x14136ac12: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2831;

    // 0x14136ac26: sub r9, rsi
    r9 = v4880;

    // 0x14136ac30: imul r9, rdi
    r9 = v4882;

    // 0x14136ac47: mov r11, r10
    r11 = v4652;

    // 0x14136ac4e: mov r8, r10
    r8 = v4652;

    // 0x14136ac58: mov rcx, r8
    rcx = v4947;

    // 0x14136ac5f: mov r10, r8
    r10 = v4947;

    // 0x14136ac86: mov r12, rdi
    r12 = v5011;

    // 0x14136ac93: mov r8, r11
    r8 = v4925;

    // 0x14136ac9d: mov rcx, r8
    rcx = v5026;

    // 0x14136aca4: mov r10, r8
    r10 = v5026;

    // 0x14136acc2: add r9, rsi
    r9 = v4903;

    // 0x14136acc5: mov rdx, r10
    rdx = v5075;

    // 0x14136acd5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2944;

    // 0x14136acdc: mov r8, r14
    r8 = v5113;

    // 0x14136acdf: xor r8, rsi
    r8 = t16;

    // 0x14136ace2: imul r8, rsi
    r8 = t17;

    // 0x14136ace6: mov rcx, r8
    rcx = v5124;

    // 0x14136ace9: shr rcx, 0x3c
    rcx = t18;

    // 0x14136aced: mov rdi, r8
    rdi = v5124;

    // 0x14136acf0: shr rdi, 0x20
    rdi = t19;

    // 0x14136acf4: shr rdi, cl
    rdi = t20;

    // 0x14136ad15: sub r11, rax
    r11 = v5169;

    // 0x14136ad18: xor rdi, r8
    rdi = t21;

    // 0x14136ad1b: imul rdi, rsi
    rdi = t22;

    // 0x14136ad29: mov r8, r14
    r8 = v5113;

    // 0x14136ad2c: xor r8, rsi
    r8 = t23;

    // 0x14136ad2f: imul r8, rsi
    r8 = t24;

    // 0x14136ad33: mov rcx, r8
    rcx = v5207;

    // 0x14136ad36: shr rcx, 0x3c
    rcx = t25;

    // 0x14136ad3a: mov rdx, r8
    rdx = v5207;

    // 0x14136ad3d: shr rdx, 0x20
    rdx = t26;

    // 0x14136ad41: shr rdx, cl
    rdx = t27;

    // 0x14136ad44: xor rdx, r8
    rdx = t28;

    // 0x14136ad47: imul rdx, rsi
    rdx = t29;

    // 0x14136ad4b: xor rdi, rdx
    rdi = t30;

    // 0x14136ad58: xor rsi, rdi
    rsi = t31;

    // 0x14136ad65: mov r10, r14
    r10 = v5113;

    // 0x14136ad68: xor r10, r8
    r10 = t32;

    // 0x14136ad6b: imul r10, r8
    r10 = t33;

    // 0x14136ad6f: mov rcx, r10
    rcx = v5274;

    // 0x14136ad72: shr rcx, 0x3c
    rcx = t34;

    // 0x14136ad76: mov rdi, r10
    rdi = v5274;

    // 0x14136ad79: shr rdi, 0x20
    rdi = t35;

    // 0x14136ad7d: shr rdi, cl
    rdi = t36;

    // 0x14136ad80: xor rdi, r10
    rdi = t37;

    // 0x14136ad83: imul rdi, r8
    rdi = t38;

    // 0x14136ad87: xor rdi, rdx
    rdi = t39;

    // 0x14136ad94: mov r10, r14
    r10 = v5113;

    // 0x14136ad97: xor r10, r8
    r10 = t40;

    // 0x14136ad9a: imul r10, r8
    r10 = t41;

    // 0x14136ad9e: mov rcx, r10
    rcx = v5332;

    // 0x14136ada1: shr rcx, 0x3c
    rcx = t42;

    // 0x14136ada5: mov rbx, r10
    rbx = v5332;

    // 0x14136ada8: shr rbx, 0x20
    rbx = t43;

    // 0x14136adac: shr rbx, cl
    rbx = t44;

    // 0x14136adb9: xor rcx, rdi
    rcx = t45;

    // 0x14136adbc: or rcx, rsi
    rcx = t46;

    // 0x14136adbf: xor rbx, r10
    rbx = t47;

    // 0x14136adc2: imul rbx, r8
    rbx = t48;

    // 0x14136adc6: xor rbx, rdx
    rbx = t49;

    // 0x14136add3: xor rsi, rbx
    rsi = t50;

    // 0x14136add6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3142;

    // 0x14136addc: mov r8, r15
    r8 = v4871;

    // 0x14136ade6: imul r11, r10
    r11 = v5177;

    // 0x14136adf1: or rsi, rcx
    rsi = t51;

    // 0x14136adf9: sete cl
    rcx = t52;

    // 0x14136adfc: and ecx, edi
    rcx = t53;

    // 0x14136adfe: mov r15, rcx
    r15 = v5446;

    // 0x14136ae0b: mov rdi, r14
    rdi = v5113;

    // 0x14136ae0e: xor rdi, rsi
    rdi = t54;

    // 0x14136ae11: imul rdi, rsi
    rdi = t55;

    // 0x14136ae15: mov rcx, rdi
    rcx = v5466;

    // 0x14136ae18: shr rcx, 0x3c
    rcx = t56;

    // 0x14136ae1c: mov rbx, rdi
    rbx = v5466;

    // 0x14136ae1f: shr rbx, 0x20
    rbx = t57;

    // 0x14136ae23: shr rbx, cl
    rbx = t58;

    // 0x14136ae26: xor rbx, rdi
    rbx = t59;

    // 0x14136ae29: imul rbx, rsi
    rbx = t60;

    // 0x14136ae2d: xor rbx, rdx
    rbx = t61;

    // 0x14136ae37: mov rcx, rbx
    rcx = v5506;

    // 0x14136ae3a: sub rcx, r9
    rcx = t62;

    // 0x14136ae3d: sub rcx, rax
    rcx = v5526;

    // 0x14136ae40: sub rcx, r11
    rcx = t63;

    // 0x14136ae4d: add rdx, rcx
    rdx = t64;

    // 0x14136ae57: add r9, rax
    r9 = v5560;

    // 0x14136ae6a: mov r11, r15
    r11 = v5453;

    // 0x14136ae74: imul rdx, r15
    rdx = t65;

    // 0x14136ae78: add rax, rdx
    rax = t66;

    // 0x14136ae7f: mov r9, r8
    r9 = v5408;

    // 0x14136ae8b: mov rax, r13
    rax = v4051;

    // 0x14136ae91: mov r8, qword ptr [rbp - 0x58]
    r8 = v2805;

    // 0x14136ae95: sub r8, rax
    r8 = t67;

    // 0x14136aea1: mov rsi, r13
    rsi = v4051;

    // 0x14136aea7: mov r15, qword ptr [rbp - 0x30]
    r15 = v4698;

    // 0x14136aeab: mov rdx, r15
    rdx = v5694;

    // 0x14136aeb2: lea rcx, [rax + rdx]
    rcx = v5651;

    // 0x14136aeb9: imul rsi, qword ptr [rbp - 0x40]
    rsi = v5704;

    // 0x14136aebe: sub r8, rdx
    r8 = v5660;

    // 0x14136aec1: sub r8, rsi
    r8 = t68;

    // 0x14136aee2: mov rdi, rbx
    rdi = v5743;

    // 0x14136aeeb: sub rdi, rdx
    rdi = v5772;

    // 0x14136aef1: mov rax, r8
    rax = v5724;

    // 0x14136aeff: sub rdi, rax
    rdi = v5780;

    // 0x14136af02: add rsi, rax
    rsi = v5788;

    // 0x14136af05: mov rax, r11
    rax = v5594;

    // 0x14136af08: or rax, r10
    rax = t69;

    // 0x14136af0b: imul rdi, rax
    rdi = t70;

    // 0x14136af0f: mov r8, rax
    r8 = v5831;

    // 0x14136af16: add rsi, rdi
    rsi = t71;

    // 0x14136af21: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2818;

    // 0x14136af25: sub rcx, r14
    rcx = t72;

    // 0x14136af28: mov r10, qword ptr [rbp - 0x80]
    r10 = v2987;

    // 0x14136af2c: sub r10, r14
    r10 = t73;

    // 0x14136af40: sub r10, rcx
    r10 = v5886;

    // 0x14136af43: imul r10, r8
    r10 = t74;

    // 0x14136af47: add r10, rcx
    r10 = v5933;

    // 0x14136af4a: add r10, r14
    r10 = t75;

    // 0x14136af50: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3000;

    // 0x14136af54: or eax, ecx
    rax = t76;

    // 0x14136af56: lea r14d, [rcx + r13]
    r14 = t77;

    // 0x14136af5a: mov ebx, r14d
    rbx = t77;

    // 0x14136af5d: sub r14d, eax
    r14 = t78;

    // 0x14136af6b: and ebx, edx
    rbx = t79;

    // 0x14136af6d: and r14d, edx
    r14 = t80;

    // 0x14136af70: shr rcx, 0x18
    rcx = t81;

    // 0x14136af74: mov rdi, r13
    rdi = v4051;

    // 0x14136af88: lea r8d, [rdi + rcx]
    r8 = t82;

    // 0x14136af8c: or edi, ecx
    rdi = t83;

    // 0x14136af94: seta r9b
    r9 = t84;

    // 0x14136af9e: seta r15b
    r15 = t85;

    // 0x14136afac: mov rax, qword ptr [rbp - 0xc8]
    rax = v3650;

    // 0x14136afb3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4272;

    // 0x14136afbb: add r8d, r9d
    r8 = t86;

    // 0x14136afbe: mov ebx, r8d
    rbx = t86;

    // 0x14136afc1: and ebx, edx
    rbx = t87;

    // 0x14136afc3: sub r8d, edi
    r8 = t88;

    // 0x14136afc6: sub r8d, r15d
    r8 = t89;

    // 0x14136afc9: and edx, r8d
    rdx = t90;

    // 0x14136afcc: shl r8, 0x18
    r8 = t91;

    // 0x14136afd0: or r14, r8
    r14 = t92;

    // 0x14136afd3: mov r8, r13
    r8 = v4051;

    // 0x14136afda: mov r11, qword ptr [rbp - 0x28]
    r11 = v3000;

    // 0x14136afde: shr r11, 0x30
    r11 = t93;

    // 0x14136afe5: or r13d, r11d
    r13 = t94;

    // 0x14136afed: seta al
    rax = t95;

    // 0x14136aff0: add ecx, r9d
    rcx = t96;

    // 0x14136affc: sete r12b
    r12 = t97;

    // 0x14136b000: and r12d, r9d
    r12 = t98;

    // 0x14136b003: or r12d, eax
    r12 = t99;

    // 0x14136b00a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x14136b00e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5611;

    // 0x14136b01d: seta al
    rax = t100;

    // 0x14136b020: add edi, r15d
    rdi = t101;

    // 0x14136b023: neg edi
    rdi = t102;

    // 0x14136b02d: sete cl
    rcx = t103;

    // 0x14136b030: and ecx, r15d
    rcx = t104;

    // 0x14136b033: or ecx, eax
    rcx = t105;

    // 0x14136b035: add ecx, r13d
    rcx = t106;

    // 0x14136b038: add r8d, r11d
    r8 = t107;

    // 0x14136b03b: add r8d, r12d
    r8 = t108;

    // 0x14136b03e: sub r8d, ecx
    r8 = t109;

    // 0x14136b04b: and rax, r14
    rax = t110;

    // 0x14136b04e: shl r8, 0x30
    r8 = t111;

    // 0x14136b052: or rax, r8
    rax = t112;

    // 0x14136b055: mov r11, qword ptr [rbp - 0x90]
    r11 = v4051;

    // 0x14136b05c: mov rcx, r11
    rcx = v6412;

    // 0x14136b05f: mov r10, qword ptr [rbp - 0x28]
    r10 = v3000;

    // 0x14136b063: or rcx, r10
    rcx = t113;

    // 0x14136b066: lea rdx, [r11 + r10]
    rdx = t114;

    // 0x14136b06a: mov rsi, rdx
    rsi = v6425;

    // 0x14136b06d: sub rdx, rcx
    rdx = t115;

    // 0x14136b070: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2959;

    // 0x14136b077: sub r9, rax
    r9 = t116;

    // 0x14136b07a: mov rcx, r9
    rcx = v6439;

    // 0x14136b07d: mov r15, qword ptr [rbp - 0x30]
    r15 = v4698;

    // 0x14136b08f: mov r8, r11
    r8 = v6412;

    // 0x14136b095: and rsi, rdi
    rsi = t117;

    // 0x14136b098: shr r10, 0x26
    r10 = t118;

    // 0x14136b0a3: or ebx, r10d
    rbx = t119;

    // 0x14136b0a9: adc r11d, r10d
    r11 = t120;

    // 0x14136b0ac: and rdx, rdi
    rdx = t121;

    // 0x14136b0b2: sbb r11d, ebx
    r11 = t122;

    // 0x14136b0b5: shl r11, 0x26
    r11 = t123;

    // 0x14136b0b9: or r11, rdx
    r11 = t124;

    // 0x14136b0bc: sub r11, rax
    r11 = t125;

    // 0x14136b0bf: add rax, rcx
    rax = v6405;

    // 0x14136b0c2: sub r11, rcx
    r11 = v6552;

    // 0x14136b0c5: mov rdx, r9
    rdx = v6439;

    // 0x14136b0c8: sub rdx, rcx
    rdx = v6576;

    // 0x14136b0cb: mov r9, qword ptr [rbp - 0x40]
    r9 = v4890;

    // 0x14136b0cf: imul r11, r9
    r11 = v6568;

    // 0x14136b0d3: add rax, r11
    rax = t126;

    // 0x14136b0d6: sub rdx, r11
    rdx = t127;

    // 0x14136b0d9: mov r8, qword ptr [rbp - 0x98]
    r8 = v5057;

    // 0x14136b0e0: mov rcx, r8
    rcx = v6608;

    // 0x14136b0e3: or rcx, qword ptr [rbp - 0x20]
    rcx = v5831;

    // 0x14136b0e7: imul rdx, rcx
    rdx = t128;

    // 0x14136b0eb: add rdx, rax
    rdx = t129;

    // 0x14136b0ee: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x14136b0f9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5075;

    // 0x14136b13c: mov r11, r15
    r11 = v6449;

    // 0x14136b14d: add rcx, rdx
    rcx = v6699;

    // 0x14136b150: imul rcx, r9
    rcx = v6701;

    // 0x14136b168: or r8, r9
    r8 = v6586;

    // 0x14136b175: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2972;

    // 0x14136b180: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3028;

    // 0x14136b187: sub r10, rbx
    r10 = v6744;

    // 0x14136b19c: add rbx, r11
    rbx = v6766;

    // 0x14136b19f: sub r9, rbx
    r9 = v6746;

    // 0x14136b1a6: mov r15, qword ptr [rbp - 0x60]
    r15 = v4202;

    // 0x14136b1aa: sub r15, rbx
    r15 = v6790;

    // 0x14136b1ad: add rbx, r9
    rbx = v6786;

    // 0x14136b1b0: sub r15, r9
    r15 = v6792;

    // 0x14136b1b3: add r9, r11
    r9 = v6766;

    // 0x14136b1b6: sub r10, r9
    r10 = v6752;

    // 0x14136b1b9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5417;

    // 0x14136b1c0: imul r15, r13
    r15 = v6808;

    // 0x14136b1c4: add rbx, r15
    rbx = v6834;

    // 0x14136b1c7: sub r10, r15
    r10 = t130;

    // 0x14136b1ca: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5453;

    // 0x14136b1d1: imul r10, r15
    r10 = t131;

    // 0x14136b1d5: add r10, rbx
    r10 = t132;

    // 0x14136b1e9: mov r10, qword ptr [rbp - 0x80]
    r10 = v2987;

    // 0x14136b1ed: imul r9, r10
    r9 = t133;

    // 0x14136b1f1: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3204;

    // 0x14136b1f8: add r9, r11
    r9 = t134;

    // 0x14136b1fb: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3083;

    // 0x14136b202: sub r9, rbx
    r9 = t135;

    // 0x14136b205: imul r9, r8
    r9 = v6899;

    // 0x14136b209: add r11, r10
    r11 = t136;

    // 0x14136b20c: sub r11, rbx
    r11 = t137;

    // 0x14136b20f: sub r11, r9
    r11 = t138;

    // 0x14136b212: add r9, qword ptr [rbp - 0xe8]
    r9 = t139;

    // 0x14136b219: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5831;

    // 0x14136b21d: imul r11, rbx
    r11 = t140;

    // 0x14136b221: add r9, r11
    r9 = t141;

    // 0x14136b22b: mov r9, qword ptr [rbp - 0x100]
    r9 = v3013;

    // 0x14136b232: mov r8, qword ptr [rbp - 0x50]
    r8 = v4652;

    // 0x14136b236: sub r9, r8
    r9 = t142;

    // 0x14136b23e: mov r10, qword ptr [rbp - 0x58]
    r10 = v5743;

    // 0x14136b245: add r8, r9
    r8 = v6970;

    // 0x14136b248: sub r10, r9
    r10 = v6986;

    // 0x14136b24b: imul r10, rbx
    r10 = t143;

    // 0x14136b24f: add r10, r8
    r10 = t144;

    // 0x14136b259: mov r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x14136b260: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5506;

    // 0x14136b267: add r10, r9
    r10 = t145;

    // 0x14136b274: add r8, r10
    r8 = t146;

    // 0x14136b277: add r8, rdi
    r8 = v7047;

    // 0x14136b284: add rdi, qword ptr [rbp - 0x28]
    rdi = v7063;

    // 0x14136b288: imul r8, r15
    r8 = t147;

    // 0x14136b28c: add rdi, r8
    rdi = t148;

    // 0x14136b296: mov r8, qword ptr [rbp - 0x10]
    r8 = v4529;

    // 0x14136b2aa: add rdi, r14
    rdi = v7108;

    // 0x14136b2b4: mov r8, rax
    r8 = v6631;

    // 0x14136b2b7: sub rdx, rsi
    rdx = v6713;

    // 0x14136b2c7: imul rax, r13
    rax = v7147;

    // 0x14136b2db: imul rdi, r15
    rdi = t149;

    // 0x14136b2df: add r12, qword ptr [rbp - 0x78]
    r12 = v2877;

    // 0x14136b2e6: add r12, rsi
    r12 = v7189;

    // 0x14136b2ec: add r12, rdi
    r12 = t150;

    // 0x14136b2f9: add rax, r12
    rax = t151;

    // 0x14136b2fc: add rax, qword ptr [rbp - 0x18]
    rax = t152;

    // 0x14136b300: mov r12, r8
    r12 = v7135;

    // 0x14136b30a: pop rbp
    rbp = v2057;

    // 0x1403a306d: mov rsp, r12
    rsp = v7239;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5855;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5945;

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
    r9 = v6623;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6860;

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
    rbx = v6949;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7014;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a307d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x1403c42df: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b9d045: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b9d056: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14136a550: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14136a55f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xcd;
    *(uint8_t*)0x7fff001fedae = 0xa5;
    *(uint8_t*)0x7fff001fedad = 0x5a;
    *(uint8_t*)0x7fff001fedac = 0xdc;
    *(uint8_t*)0x7fff001fedab = 0x4e;
    *(uint8_t*)0x7fff001fedaa = 0xca;
    *(uint8_t*)0x7fff001feda9 = 0x12;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x14136a56b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t237;
    *(uint8_t*)0x7fff001fedde = t238;
    *(uint8_t*)0x7fff001feddd = t239;
    *(uint8_t*)0x7fff001feddc = t240;
    *(uint8_t*)0x7fff001feddb = t241;
    *(uint8_t*)0x7fff001fedda = t242;
    *(uint8_t*)0x7fff001fedd9 = t243;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14136a574: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t244;
    *(uint8_t*)0x7fff001fedce = t245;
    *(uint8_t*)0x7fff001fedcd = t246;
    *(uint8_t*)0x7fff001fedcc = t247;
    *(uint8_t*)0x7fff001fedcb = t248;
    *(uint8_t*)0x7fff001fedca = t249;
    *(uint8_t*)0x7fff001fedc9 = t250;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x14136a597: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xab52bfe880ed7633;

    // 0x14136a59a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14136a5aa: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xab52bfe880ed7634;

    // 0x14136a5e1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t251;
    *(uint8_t*)0x7fff001fee06 = t252;
    *(uint8_t*)0x7fff001fee05 = t253;
    *(uint8_t*)0x7fff001fee04 = t254;
    *(uint8_t*)0x7fff001fee03 = t255;
    *(uint8_t*)0x7fff001fee02 = t256;
    *(uint8_t*)0x7fff001fee01 = t257;
    *(uint64_t*)0x7fff001fee00 = v2911;

    // 0x14136a5f7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t258;
    *(uint8_t*)0x7fff001fed76 = t259;
    *(uint8_t*)0x7fff001fed75 = t260;
    *(uint8_t*)0x7fff001fed74 = t261;
    *(uint8_t*)0x7fff001fed73 = t262;
    *(uint8_t*)0x7fff001fed72 = t263;
    *(uint8_t*)0x7fff001fed71 = t264;
    *(uint64_t*)0x7fff001fed70 = v2944;

    // 0x14136a60e: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t265;
    *(uint8_t*)0x7fff001fed5e = t266;
    *(uint8_t*)0x7fff001fed5d = t267;
    *(uint8_t*)0x7fff001fed5c = t268;
    *(uint8_t*)0x7fff001fed5b = t269;
    *(uint8_t*)0x7fff001fed5a = t270;
    *(uint8_t*)0x7fff001fed59 = t271;
    *(uint64_t*)0x7fff001fed58 = v2959;

    // 0x14136a625: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
    *(uint64_t*)0x7fff001fee20 = v2974;

    // 0x14136a631: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t279;
    *(uint8_t*)0x7fff001fedb6 = t280;
    *(uint8_t*)0x7fff001fedb5 = t281;
    *(uint8_t*)0x7fff001fedb4 = t282;
    *(uint8_t*)0x7fff001fedb3 = t283;
    *(uint8_t*)0x7fff001fedb2 = t284;
    *(uint8_t*)0x7fff001fedb1 = t285;
    *(uint64_t*)0x7fff001fedb0 = v2987;

    // 0x14136a63d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t286;
    *(uint8_t*)0x7fff001fee0e = t287;
    *(uint8_t*)0x7fff001fee0d = t288;
    *(uint8_t*)0x7fff001fee0c = t289;
    *(uint8_t*)0x7fff001fee0b = t290;
    *(uint8_t*)0x7fff001fee0a = t291;
    *(uint8_t*)0x7fff001fee09 = t292;
    *(uint64_t*)0x7fff001fee08 = v3000;

    // 0x14136a649: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t293;
    *(uint8_t*)0x7fff001fed36 = t294;
    *(uint8_t*)0x7fff001fed35 = t295;
    *(uint8_t*)0x7fff001fed34 = t296;
    *(uint8_t*)0x7fff001fed33 = t297;
    *(uint8_t*)0x7fff001fed32 = t298;
    *(uint8_t*)0x7fff001fed31 = t299;
    *(uint64_t*)0x7fff001fed30 = v3013;

    // 0x14136a65e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3028;

    // 0x14136a680: mov dword ptr [rcx + rdi], esi
    *(uint32_t*)0x7fff001fed28 = 0xf76e9ada;

    // 0x14136a6c0: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x67c229f81e8d838e;

    // 0x14136a715: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xd5;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0xe5;
    *(uint8_t*)0x7fff001fed44 = 0xa7;
    *(uint8_t*)0x7fff001fed43 = 0x3d;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0x56;
    *(uint64_t*)0x7fff001fed40 = v3204;

    // 0x14136a71f: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x7;
    *(uint8_t*)0x7fff001fed56 = 0xbe;
    *(uint8_t*)0x7fff001fed55 = 0x44;
    *(uint8_t*)0x7fff001fed54 = 0xb;
    *(uint8_t*)0x7fff001fed53 = 0x26;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0xe2;
    *(uint64_t*)0x7fff001fed50 = v3083;

    // 0x14136a740: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x31;
    *(uint8_t*)0x7fff001fed4e = 0xdf;
    *(uint8_t*)0x7fff001fed4d = 0x5e;
    *(uint8_t*)0x7fff001fed4c = 0x63;
    *(uint8_t*)0x7fff001fed4b = 0xe8;
    *(uint8_t*)0x7fff001fed4a = 0xb1;
    *(uint8_t*)0x7fff001fed49 = 0x8b;
    *(uint64_t*)0x7fff001fed48 = v3272;

    // 0x14136a74a: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fed2f = 0x36;
    *(uint8_t*)0x7fff001fed2e = 0x71;
    *(uint8_t*)0x7fff001fed2d = 0x6b;
    *(uint8_t*)0x7fff001fed2c = 0xeb;
    *(uint8_t*)0x7fff001fed2b = 0xd6;
    *(uint8_t*)0x7fff001fed2a = 0xb1;
    *(uint8_t*)0x7fff001fed29 = 0xef;
    *(uint64_t*)0x7fff001fed28 = v3194;

    // 0x14136a792: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2877;

    // 0x14136a7a3: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3409;

    // 0x14136a7d5: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3121;

    // 0x14136a7f6: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3142;

    // 0x14136a7fd: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3536;

    // 0x14136a85c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xc7;
    *(uint8_t*)0x7fff001fed6e = 0x60;
    *(uint8_t*)0x7fff001fed6d = 0x41;
    *(uint8_t*)0x7fff001fed6c = 0x55;
    *(uint8_t*)0x7fff001fed6b = 0xe0;
    *(uint8_t*)0x7fff001fed6a = 0xf8;
    *(uint8_t*)0x7fff001fed69 = 0x3;
    *(uint64_t*)0x7fff001fed68 = v3650;

    // 0x14136a86d: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0xe6;
    *(uint8_t*)0x7fff001fed86 = 0xe2;
    *(uint8_t*)0x7fff001fed85 = 0xb4;
    *(uint8_t*)0x7fff001fed84 = 0x44;
    *(uint8_t*)0x7fff001fed83 = 0x5a;
    *(uint8_t*)0x7fff001fed82 = 0xc2;
    *(uint8_t*)0x7fff001fed81 = 0x6b;
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x14136a877: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3682;

    // 0x14136a898: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3719;

    // 0x14136a8b1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14136a8c5: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2972;

    // 0x14136a938: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3937;

    // 0x14136a945: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3954;

    // 0x14136a959: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t300;
    *(uint8_t*)0x7fff001fedee = t301;
    *(uint8_t*)0x7fff001feded = t302;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint8_t*)0x7fff001fedeb = t304;
    *(uint8_t*)0x7fff001fedea = t305;
    *(uint8_t*)0x7fff001fede9 = t306;
    *(uint64_t*)0x7fff001fede8 = v3973;

    // 0x14136a978: cmp r13, rbx
    *(bytes<0>*)<sym> = v3829;

    // 0x14136a99a: cmp r15, rbx
    *(bytes<0>*)<sym> = v3888;

    // 0x14136a9b5: cmp r14, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t307;

    // 0x14136a9b9: adc edi, r9d
    *(bytes<0>*)<sym> = t308;

    // 0x14136a9cb: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14136a9d8: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v4202;

    // 0x14136aa10: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
    *(uint64_t*)0x7fff001fede8 = v4272;

    // 0x14136aaea: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x48;
    *(uint8_t*)0x7fff001fee26 = 0xad;
    *(uint8_t*)0x7fff001fee25 = 0x8;
    *(uint8_t*)0x7fff001fee24 = 0x7b;
    *(uint8_t*)0x7fff001fee23 = 0xbe;
    *(uint8_t*)0x7fff001fee22 = 0x3;
    *(uint8_t*)0x7fff001fee21 = 0xf8;
    *(uint64_t*)0x7fff001fee20 = v4529;

    // 0x14136ab3e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf83673151803d759;

    // 0x14136ab84: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4698;

    // 0x14136ac2c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4890;

    // 0x14136ac4a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x36;
    *(uint8_t*)0x7fff001fede6 = 0x71;
    *(uint8_t*)0x7fff001fede5 = 0x6b;
    *(uint8_t*)0x7fff001fede4 = 0xeb;
    *(uint8_t*)0x7fff001fede3 = 0xd6;
    *(uint8_t*)0x7fff001fede2 = 0xb1;
    *(uint8_t*)0x7fff001fede1 = 0xef;
    *(uint64_t*)0x7fff001fede0 = v4652;

    // 0x14136ac7f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d9f7b8584b2af85;

    // 0x14136acbe: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x71;
    *(uint8_t*)0x7fff001fedfe = 0xb3;
    *(uint8_t*)0x7fff001fedfd = 0x49;
    *(uint8_t*)0x7fff001fedfc = 0xf8;
    *(uint8_t*)0x7fff001fedfb = 0x70;
    *(uint8_t*)0x7fff001fedfa = 0x7e;
    *(uint8_t*)0x7fff001fedf9 = 0xba;
    *(uint64_t*)0x7fff001fedf8 = v5075;

    // 0x14136adea: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5417;

    // 0x14136adfc: and ecx, edi
    *(bytes<0>*)<sym> = t323;

    // 0x14136ae30: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t324;
    *(uint8_t*)0x7fff001fed7e = t325;
    *(uint8_t*)0x7fff001fed7d = t326;
    *(uint8_t*)0x7fff001fed7c = t327;
    *(uint8_t*)0x7fff001fed7b = t328;
    *(uint8_t*)0x7fff001fed7a = t329;
    *(uint8_t*)0x7fff001fed79 = t330;
    *(uint64_t*)0x7fff001fed78 = v5506;

    // 0x14136ae6d: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t331;
    *(uint8_t*)0x7fff001fed8e = t332;
    *(uint8_t*)0x7fff001fed8d = t333;
    *(uint8_t*)0x7fff001fed8c = t334;
    *(uint8_t*)0x7fff001fed8b = t335;
    *(uint8_t*)0x7fff001fed8a = t336;
    *(uint8_t*)0x7fff001fed89 = t337;
    *(uint64_t*)0x7fff001fed88 = v5453;

    // 0x14136ae7b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t338;
    *(uint8_t*)0x7fff001fee1e = t339;
    *(uint8_t*)0x7fff001fee1d = t340;
    *(uint8_t*)0x7fff001fee1c = t341;
    *(uint8_t*)0x7fff001fee1b = t342;
    *(uint8_t*)0x7fff001fee1a = t343;
    *(uint8_t*)0x7fff001fee19 = t344;
    *(uint64_t*)0x7fff001fee18 = v5611;

    // 0x14136aede: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5743;

    // 0x14136aef4: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5057;

    // 0x14136af12: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t345;
    *(uint8_t*)0x7fff001fee16 = t346;
    *(uint8_t*)0x7fff001fee15 = t347;
    *(uint8_t*)0x7fff001fee14 = t348;
    *(uint8_t*)0x7fff001fee13 = t349;
    *(uint8_t*)0x7fff001fee12 = t350;
    *(uint8_t*)0x7fff001fee11 = t351;
    *(uint64_t*)0x7fff001fee10 = v5831;

    // 0x14136af38: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5903;

    // 0x14136af54: or eax, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x14136af56: lea r14d, [rcx + r13]
    *(bytes<0>*)<sym> = t353;

    // 0x14136af5d: sub r14d, eax
    *(bytes<0>*)<sym> = t354;

    // 0x14136af6b: and ebx, edx
    *(bytes<0>*)<sym> = t355;

    // 0x14136af6d: and r14d, edx
    *(bytes<0>*)<sym> = t356;

    // 0x14136af77: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x36;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0x6b;
    *(uint8_t*)0x7fff001feda4 = 0xeb;
    *(uint8_t*)0x7fff001feda3 = 0xd6;
    *(uint8_t*)0x7fff001feda2 = 0xb1;
    *(uint8_t*)0x7fff001feda1 = 0xef;
    *(uint64_t*)0x7fff001feda0 = v4051;

    // 0x14136af88: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t357;

    // 0x14136af8c: or edi, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x14136af91: cmp r11d, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x14136af9b: cmp r14d, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x14136afb7: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x7fff001ff00f = t361;
    *(uint8_t*)0x7fff001ff00e = t362;
    *(uint8_t*)0x7fff001ff00d = t363;
    *(uint8_t*)0x7fff001ff00c = t364;
    *(uint8_t*)0x7fff001ff00b = t365;
    *(uint8_t*)0x7fff001ff00a = t366;
    *(uint8_t*)0x7fff001ff009 = t367;
    *(uint64_t*)0x7fff001ff008 = v6091;

    // 0x14136afbb: add r8d, r9d
    *(bytes<0>*)<sym> = t368;

    // 0x14136afc1: and ebx, edx
    *(bytes<0>*)<sym> = t369;

    // 0x14136afc3: sub r8d, edi
    *(bytes<0>*)<sym> = t370;

    // 0x14136afc6: sub r8d, r15d
    *(bytes<0>*)<sym> = t371;

    // 0x14136afc9: and edx, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x14136afe5: or r13d, r11d
    *(bytes<0>*)<sym> = t373;

    // 0x14136afea: cmp r12d, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x14136aff0: add ecx, r9d
    *(bytes<0>*)<sym> = t375;

    // 0x14136aff6: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t376;

    // 0x14136b000: and r12d, r9d
    *(bytes<0>*)<sym> = t377;

    // 0x14136b003: or r12d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x14136b008: cmp edx, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x14136b012: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v6266;

    // 0x14136b015: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v5855;

    // 0x14136b019: mov qword ptr [rcx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
    *(uint64_t*)0x7fff001fee70 = v5945;

    // 0x14136b020: add edi, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x14136b023: neg edi
    *(bytes<0>*)<sym> = t402;

    // 0x14136b027: test edi, 0xffffff
    *(bytes<0>*)<sym> = t403;

    // 0x14136b030: and ecx, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x14136b033: or ecx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x14136b035: add ecx, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x14136b038: add r8d, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x14136b03b: add r8d, r12d
    *(bytes<0>*)<sym> = t408;

    // 0x14136b03e: sub r8d, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x14136b0a3: or ebx, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x14136b0a6: cmp rsi, r8
    *(bytes<0>*)<sym> = t411;

    // 0x14136b0a9: adc r11d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x14136b0af: cmp rsi, rdx
    *(bytes<0>*)<sym> = t413;

    // 0x14136b0b2: sbb r11d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x14136b0f2: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v6623;

    // 0x14136b11c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6666;

    // 0x14136b1d8: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t422;
    *(uint8_t*)0x7fff001fef36 = t423;
    *(uint8_t*)0x7fff001fef35 = t424;
    *(uint8_t*)0x7fff001fef34 = t425;
    *(uint8_t*)0x7fff001fef33 = t426;
    *(uint8_t*)0x7fff001fef32 = t427;
    *(uint8_t*)0x7fff001fef31 = t428;
    *(uint64_t*)0x7fff001fef30 = v6860;

    // 0x14136b224: mov qword ptr [rax + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v6949;

    // 0x14136b252: mov qword ptr [rax + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v7014;

    // 0x14136b28f: mov qword ptr [rax + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t443;
    *(uint8_t*)0x7fff001fefde = t444;
    *(uint8_t*)0x7fff001fefdd = t445;
    *(uint8_t*)0x7fff001fefdc = t446;
    *(uint8_t*)0x7fff001fefdb = t447;
    *(uint8_t*)0x7fff001fefda = t448;
    *(uint8_t*)0x7fff001fefd9 = t449;
    *(uint64_t*)0x7fff001fefd8 = v7077;

    // 0x14136b2ad: mov qword ptr [rax + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x1a;
    *(uint8_t*)0x7fff001fefe6 = 0x52;
    *(uint8_t*)0x7fff001fefe5 = 0xb4;
    *(uint8_t*)0x7fff001fefe4 = 0x95;
    *(uint8_t*)0x7fff001fefe3 = 0xcd;
    *(uint8_t*)0x7fff001fefe2 = 0xb2;
    *(uint8_t*)0x7fff001fefe1 = 0xe8;
    *(uint64_t*)0x7fff001fefe0 = v7116;

    // 0x1403a3070: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3075;

    // 0x1403a307d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1403a3081;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;
```
