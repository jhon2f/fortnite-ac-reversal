# Devirtualized pseudocode — chain driver_14044df44

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044df44` |
| seed | `0x7d7b004eceb86216` |
| insns_emulated | `3809` |
| expected_insns | `1120` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7481a595a2f2f10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 6334 |
| stmts after lifting | 2345 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 703 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1ddc1c94133938be
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf7481a595a2f2f12
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3063)
    t2 = (v3073 + v3411)
    t3 = zext<?>(v4200)
    t4 = (v5179 ^ v5175)
    t5 = (v5181 * v5175)
    t6 = (v5192 >> 0x3c)
    t7 = (v5201 >> 0x20)
    t8 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
    t9 = (v5219 ^ v5217)
   t10 = (v5221 * v5217)
   t11 = (v5232 >> 0x3c)
   t12 = (v5241 >> 0x20)
   t13 = (v5243 >> (zext<64>(extract<7:0>(v5234)) & 0x3f))
   t14 = (v5210 ^ v5188)
   t15 = (v5257 * v5175)
   t16 = (v5250 ^ v5228)
   t17 = (v5268 * v5217)
   t18 = (v5275 ^ v5264)
   t19 = (v5286 ^ v5279)
   t20 = (v5297 ^ v5295)
   t21 = (v5299 * v5295)
   t22 = (v5310 >> 0x3c)
   t23 = (v5319 >> 0x20)
   t24 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t25 = (v5328 ^ v5306)
   t26 = (v5335 * v5295)
   t27 = (v5342 ^ v5264)
   t28 = (v5353 ^ v5346)
   t29 = (v5364 ^ v5362)
   t30 = (v5366 * v5362)
   t31 = (v5377 >> 0x3c)
   t32 = (v5386 >> 0x20)
   t33 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
   t34 = (v5355 | v5288)
   t35 = (v5395 ^ v5373)
   t36 = (v5409 * v5362)
   t37 = (v5416 ^ v5264)
   t38 = (v5427 ^ v5420)
   t39 = (v5429 | v5402)
   t40 = concat(0x0, ((v5469 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5475)
   t42 = (v5498 ^ v5496)
   t43 = (v5500 * v5496)
   t44 = (v5511 >> 0x3c)
   t45 = (v5520 >> 0x20)
   t46 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t47 = (v5529 ^ v5507)
   t48 = (v5536 * v5496)
   t49 = (v5543 ^ v5264)
   t50 = (v5573 - v5565)
   t51 = (v5583 + v5575)
   t52 = (v5585 * v5483)
   t53 = (v5633 + v5565)
   t54 = (v5814 - v5637)
   t55 = (v6031 - v5637)
   t56 = (v6033 - v5837)
   t57 = (v6049 + v6041)
   t58 = (v6061 ^ v6059)
   t59 = (v6063 * v6059)
   t60 = (v6074 >> 0x3c)
   t61 = (v6083 >> 0x20)
   t62 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t63 = (v6101 ^ v6099)
   t64 = (v6103 * v6099)
   t65 = (v6114 >> 0x3c)
   t66 = (v6123 >> 0x20)
   t67 = (v6125 >> (zext<64>(extract<7:0>(v6116)) & 0x3f))
   t68 = (v6092 ^ v6070)
   t69 = (v6139 * v6059)
   t70 = (v6132 ^ v6110)
   t71 = (v6150 * v6099)
   t72 = (v6157 ^ v6146)
   t73 = (v6168 ^ v6161)
   t74 = (v6179 ^ v6177)
   t75 = (v6181 * v6177)
   t76 = (v6192 >> 0x3c)
   t77 = (v6201 >> 0x20)
   t78 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
   t79 = (v6210 ^ v6188)
   t80 = (v6217 * v6177)
   t81 = (v6224 ^ v6146)
   t82 = (v6235 ^ v6228)
   t83 = (v6246 ^ v6244)
   t84 = (v6248 * v6244)
   t85 = (v6259 >> 0x3c)
   t86 = (v6268 >> 0x20)
   t87 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
   t88 = (v6237 | v6170)
   t89 = (v6277 ^ v6255)
   t90 = (v6291 * v6244)
   t91 = (v6298 ^ v6146)
   t92 = (v6309 ^ v6302)
   t93 = (v6333 + v5637)
   t94 = (v6343 - v6335)
   t95 = (v6311 | v6284)
   t96 = concat(0x0, ((v6375 == 1) ? 0x1 : 0x0))
   t97 = (v6392 ^ v6390)
   t98 = (v6394 * v6390)
   t99 = (v6405 >> 0x3c)
  t100 = (v6414 >> 0x20)
  t101 = (v6416 >> (zext<64>(extract<7:0>(v6407)) & 0x3f))
  t102 = (v6423 ^ v6401)
  t103 = (v6430 * v6390)
  t104 = (v6437 ^ v6146)
  t105 = (v6441 - v5637)
  t106 = (v6448 - v5837)
  t107 = (v6480 + v6472)
  t108 = (v6335 + v2792)
  t109 = (v6506 + v6498)
  t110 = (v6554 - v6588)
  t111 = -(v6588)
  t112 = (v6660 * v6662)
  t113 = (v6652 - v6664)
  t114 = (v6606 - v6664)
  t115 = (v6664 + v6676)
  t116 = (v6680 - v6676)
  t117 = (v6712 - v6688)
  t118 = (v6704 + v6688)
  t119 = (v6832 - v6813)
  t120 = (v6834 + v6842)
  t121 = (v6844 - v6895)
  t122 = (v6897 * v6662)
  t123 = zext<?>(v6920)
  t124 = zext<?>(v6923)
  t125 = zext<?>(v6931)
  t126 = zext<?>(v6942)
  t127 = zext<?>(v6947)
  t128 = zext<?>(v6955)
  t129 = zext<?>(v6964)
  t130 = zext<?>(v6973)
  t131 = zext<?>(v6982)
  t132 = (v6990 >> 0x1d)
  t133 = (v6999 >> 0x1c)
  t134 = zext<?>(v7010)
  t135 = concat(0x0, ((v7027 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v7052)
  t138 = zext<?>(v7063)
  t139 = zext<?>(v7068)
  t140 = zext<?>(v7077)
  t141 = (v7078 << 0x1d)
  t142 = (v6983 | v7088)
  t143 = zext<?>(v7102)
  t144 = zext<?>(v7110)
  t145 = (v7118 >> 0x3a)
  t146 = (v7001 >> 0x39)
  t147 = concat(extract<63:8>(v7127), (extract<7:0>(v7127) & 0x13))
  t148 = concat(extract<63:8>(v7053), ((v7146 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x1e9fcf, ((v7161 == 1) ? 0x1 : 0x0))
  t151 = concat(0x1e9fcf, (((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))))
  t152 = concat(0x0, (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7186)
  t154 = zext<?>(v7195)
  t155 = concat(extract<63:8>(v7196), ((v7209 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, ((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, (((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)))
  t158 = concat(0x0, ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13)))
  t159 = concat(0x1e9fcf, ((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)))
  t160 = concat(0x1e9fcf, (((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)) - ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13))))
  t161 = concat(0x1e9fcf, ((((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)) - ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13))) + 0x9))
  t162 = zext<?>(v7260)
  t163 = (v7261 << 0x3a)
  t164 = (v7095 & v7270)
  t165 = (v7272 - v7279)
  t166 = (v7289 + v7263)
  t167 = (v7297 - v6891)
  t168 = (v7305 - v6916)
  t169 = (v7313 + v7321)
  t170 = (v7370 - v6916)
  t171 = (v7372 - v7366)
  t172 = (v7358 - v6916)
  t173 = (v7392 - v7366)
  t174 = (v7418 + v7408)
  t175 = (v7428 + v6916)
  t176 = (v7436 + v7366)
  t177 = (v7460 + v7452)
  t178 = (v7560 - v7553)
  t179 = (v7562 + v7570)
  t180 = (v7580 | v5017)
  t181 = (v7600 * v7572)
  t182 = (v7553 + v7607)
  t183 = -(v7788)
  t184 = (v7796 + v7804)
  t185 = (v7572 - v7607)
  t186 = (v7839 - v7858)
  t187 = (v7849 - v7788)
  t188 = (v7876 - v7858)
  t189 = (v7900 + v7892)
  t190 = (v7858 + v7788)
  t191 = (v7926 + v7918)
  t192 = (v8001 * v8009)
  t193 = (v7991 - v8011)
  t194 = (v8023 + v8015)
  t195 = (v8015 - v8033)
  t196 = (v8045 + v8037)
  t197 = (v8067 + v8059)
  t198 = (v8090 | v7582)
  t199 = (v8111 * v7961)
  t200 = (v8120 + v8124)
  t201 = (v8145 - v5047)
  t202 = (v8155 * v8009)
  t203 = (v8161 - v8157)
  t204 = (v8147 - v8157)
  t205 = (v8175 - v8171)
  t206 = (v8209 - v8157)
  t207 = (v8217 - v8171)
  t208 = (v8253 + v8157)
  t209 = (v8261 + v8171)
  t210 = (v8314 * v5476)
  t211 = (v8308 + v8322)
  t212 = (v8334 - v8326)
  t213 = (v8344 + v8336)
  t214 = (v8322 + v8310)
  t215 = (v8366 + v8358)
  t216 = (v8397 + v5547)
  t217 = (v8438 + v8430)
  t218 = (v8460 + v8011)
  t219 = (v8468 + v8033)
  t220 = (v8508 + v8500)
  t221 = (v8510 + v6531)
  t222 = (v8694 * v8692)
  t223 = (v8700 >> 0x20)
  t224 = (v8709 >> 0x3c)
  t225 = (v8702 >> (zext<64>(extract<7:0>(v8711)) & 0x3f))
  t226 = (v8718 ^ v8696)
  t227 = (v8727 * v8692)
  t228 = (v8734 ^ v8688)
  t229 = (v8690 << 0x30)
  t230 = (v8745 | v8584)
  t231 = (v8759 * v8738)
  t232 = -(v8761)
  t233 = (v8777 * v8738)
  t234 = (v8783 ^ v8688)
  t235 = (v8785 ^ v8779)
  t236 = (v8799 * v8738)
  t237 = (v8805 - v8801)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v2918)
  t323 = extract<55:48>(v2918)
  t324 = extract<47:40>(v2918)
  t325 = extract<39:32>(v2918)
  t326 = extract<31:24>(v2918)
  t327 = extract<23:16>(v2918)
  t328 = extract<15:8>(v2918)
  t329 = extract<63:56>(v2966)
  t330 = extract<55:48>(v2966)
  t331 = extract<47:40>(v2966)
  t332 = extract<39:32>(v2966)
  t333 = extract<31:24>(v2966)
  t334 = extract<23:16>(v2966)
  t335 = extract<15:8>(v2966)
  t336 = extract<63:56>(v2995)
  t337 = extract<55:48>(v2995)
  t338 = extract<47:40>(v2995)
  t339 = extract<39:32>(v2995)
  t340 = extract<31:24>(v2995)
  t341 = extract<23:16>(v2995)
  t342 = extract<15:8>(v2995)
  t343 = extract<63:56>(v3022)
  t344 = extract<55:48>(v3022)
  t345 = extract<47:40>(v3022)
  t346 = extract<39:32>(v3022)
  t347 = extract<31:24>(v3022)
  t348 = extract<23:16>(v3022)
  t349 = extract<15:8>(v3022)
  t350 = extract<63:56>(v3050)
  t351 = extract<55:48>(v3050)
  t352 = extract<47:40>(v3050)
  t353 = extract<39:32>(v3050)
  t354 = extract<31:24>(v3050)
  t355 = extract<23:16>(v3050)
  t356 = extract<15:8>(v3050)
  t357 = extract<31:0>(v2059)
  t358 = extract<63:56>(v3048)
  t359 = extract<55:48>(v3048)
  t360 = extract<47:40>(v3048)
  t361 = extract<39:32>(v3048)
  t362 = extract<31:24>(v3048)
  t363 = extract<23:16>(v3048)
  t364 = extract<15:8>(v3048)
  t365 = extract<63:56>(v3430)
  t366 = extract<55:48>(v3430)
  t367 = extract<47:40>(v3430)
  t368 = extract<39:32>(v3430)
  t369 = extract<31:24>(v3430)
  t370 = extract<23:16>(v3430)
  t371 = extract<15:8>(v3430)
  t372 = -(v3063)
  t373 = (extract<31:0>(v5473) & 0x1)
  t374 = extract<63:56>(v5476)
  t375 = extract<55:48>(v5476)
  t376 = extract<47:40>(v5476)
  t377 = extract<39:32>(v5476)
  t378 = extract<31:24>(v5475)
  t379 = extract<23:16>(v5475)
  t380 = extract<15:8>(v5475)
  t381 = extract<63:56>(v5547)
  t382 = extract<55:48>(v5547)
  t383 = extract<47:40>(v5547)
  t384 = extract<39:32>(v5547)
  t385 = extract<31:24>(v5547)
  t386 = extract<23:16>(v5547)
  t387 = extract<15:8>(v5547)
  t388 = extract<63:56>(v6531)
  t389 = extract<55:48>(v6531)
  t390 = extract<47:40>(v6531)
  t391 = extract<39:32>(v6531)
  t392 = extract<31:24>(v6531)
  t393 = extract<23:16>(v6531)
  t394 = extract<15:8>(v6531)
  t395 = extract<63:56>(v6772)
  t396 = extract<55:48>(v6772)
  t397 = extract<47:40>(v6772)
  t398 = extract<39:32>(v6772)
  t399 = extract<31:24>(v6772)
  t400 = extract<23:16>(v6772)
  t401 = extract<15:8>(v6772)
  t402 = extract<63:56>(v6897)
  t403 = extract<55:48>(v6897)
  t404 = extract<47:40>(v6897)
  t405 = extract<39:32>(v6897)
  t406 = extract<31:24>(v6897)
  t407 = extract<23:16>(v6897)
  t408 = extract<15:8>(v6897)
  t409 = extract<31:0>(v5177)
  t410 = (v6920 & 0x4550c04)
  t411 = (v6923 + v6923)
  t412 = extract<31:0>((v5177 + v6940))
  t413 = (v6942 & 0x1fffffff)
  t414 = -(v6931)
  t415 = (v6955 + extract<31:0>(v5177))
  t416 = (v6964 + 0x14550c04)
  t417 = (v6973 & 0x1fffffff)
  t418 = (extract<31:0>(v7003) & 0x1d3f9fe9)
  t419 = (v6947 - 0x14550c04)
  t420 = (v6982 - v6947)
  t421 = (extract<31:0>(v6992) + extract<31:0>(v7033))
  t422 = extract<31:0>((v7053 + v7061))
  t423 = (v7063 - v7010)
  t424 = (v7068 - extract<31:0>(v7050))
  t425 = (v7063 & 0x1fffffff)
  t426 = (v7077 & 0x1fffffff)
  t427 = (v7052 & 0x1fffffff)
  t428 = (v7102 - 0x1e9fcff4)
  t429 = (v7110 - v7102)
  t430 = (v7010 + extract<31:0>(v7050))
  t431 = -(v7186)
  t432 = (v7195 & 0x1fffffff)
  t433 = ((((((v7161 == 1) ? 0x1 : 0x0) | (((v7027 == 1) ? 0x1 : 0x0) & ((v7146 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7120)) - ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7209 == 1) ? 0x1 : 0x0)) | (((~(v7178) & ~(v7182)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x13))) + 0x9)
  t434 = zext<?>(v7259)
  t435 = extract<63:56>(v7582)
  t436 = extract<55:48>(v7582)
  t437 = extract<47:40>(v7582)
  t438 = extract<39:32>(v7582)
  t439 = extract<31:24>(v7582)
  t440 = extract<23:16>(v7582)
  t441 = extract<15:8>(v7582)
  t442 = extract<63:56>(v7734)
  t443 = extract<55:48>(v7734)
  t444 = extract<47:40>(v7734)
  t445 = extract<39:32>(v7734)
  t446 = extract<31:24>(v7734)
  t447 = extract<23:16>(v7734)
  t448 = extract<15:8>(v7734)
  t449 = extract<63:56>(v7747)
  t450 = extract<55:48>(v7747)
  t451 = extract<47:40>(v7747)
  t452 = extract<39:32>(v7747)
  t453 = extract<31:24>(v7747)
  t454 = extract<23:16>(v7747)
  t455 = extract<15:8>(v7747)
  t456 = extract<63:56>(v7474)
  t457 = extract<55:48>(v7474)
  t458 = extract<47:40>(v7474)
  t459 = extract<39:32>(v7474)
  t460 = extract<31:24>(v7474)
  t461 = extract<23:16>(v7474)
  t462 = extract<15:8>(v7474)
  t463 = extract<63:56>(v7940)
  t464 = extract<55:48>(v7940)
  t465 = extract<47:40>(v7940)
  t466 = extract<39:32>(v7940)
  t467 = extract<31:24>(v7940)
  t468 = extract<23:16>(v7940)
  t469 = extract<15:8>(v7940)
  t470 = extract<63:56>(v8126)
  t471 = extract<55:48>(v8126)
  t472 = extract<47:40>(v8126)
  t473 = extract<39:32>(v8126)
  t474 = extract<31:24>(v8126)
  t475 = extract<23:16>(v8126)
  t476 = extract<15:8>(v8126)
  t477 = extract<63:56>(v8285)
  t478 = extract<55:48>(v8285)
  t479 = extract<47:40>(v8285)
  t480 = extract<39:32>(v8285)
  t481 = extract<31:24>(v8285)
  t482 = extract<23:16>(v8285)
  t483 = extract<15:8>(v8285)
  t484 = extract<63:56>(v8376)
  t485 = extract<55:48>(v8376)
  t486 = extract<47:40>(v8376)
  t487 = extract<39:32>(v8376)
  t488 = extract<31:24>(v8376)
  t489 = extract<23:16>(v8376)
  t490 = extract<15:8>(v8376)
  t491 = extract<63:56>(v8405)
  t492 = extract<55:48>(v8405)
  t493 = extract<47:40>(v8405)
  t494 = extract<39:32>(v8405)
  t495 = extract<31:24>(v8405)
  t496 = extract<23:16>(v8405)
  t497 = extract<15:8>(v8405)
  t498 = extract<63:56>(v8566)
  t499 = extract<55:48>(v8566)
  t500 = extract<47:40>(v8566)
  t501 = extract<39:32>(v8566)
  t502 = extract<31:24>(v8566)
  t503 = extract<23:16>(v8566)
  t504 = extract<15:8>(v8566)
  t505 = extract<63:56>(v8574)
  t506 = extract<55:48>(v8574)
  t507 = extract<47:40>(v8574)
  t508 = extract<39:32>(v8574)
  t509 = extract<31:24>(v8574)
  t510 = extract<23:16>(v8574)
  t511 = extract<15:8>(v8574)
  t512 = extract<63:56>(v8606)
  t513 = extract<55:48>(v8606)
  t514 = extract<47:40>(v8606)
  t515 = extract<39:32>(v8606)
  t516 = extract<31:24>(v8606)
  t517 = extract<23:16>(v8606)
  t518 = extract<15:8>(v8606)
  t519 = extract<63:56>(v8604)
  t520 = extract<55:48>(v8604)
  t521 = extract<47:40>(v8604)
  t522 = extract<39:32>(v8604)
  t523 = extract<31:24>(v8604)
  t524 = extract<23:16>(v8604)
  t525 = extract<15:8>(v8604)
  t526 = extract<7:0>(v8752)
  t527 = (0x2 * extract<7:0>(v8752))
  t528 = (0x3 * extract<7:0>(v8752))
  t529 = (0x4 * extract<7:0>(v8752))
  t530 = (0x5 * extract<7:0>(v8752))
  t531 = (0x6 * extract<7:0>(v8752))
  t532 = (0x7 * extract<7:0>(v8752))
  t533 = (0x8 * extract<7:0>(v8752))
  t534 = (0x9 * extract<7:0>(v8752))
  t535 = (0xa * extract<7:0>(v8752))
  t536 = (0xb * extract<7:0>(v8752))
  t537 = (0xc * extract<7:0>(v8752))
  t538 = (0xd * extract<7:0>(v8752))
  t539 = (0xe * extract<7:0>(v8752))
  t540 = (0xf * extract<7:0>(v8752))
  t541 = (0x10 * extract<7:0>(v8752))
  t542 = (0x11 * extract<7:0>(v8752))
  t543 = (0x12 * extract<7:0>(v8752))
  t544 = (0x13 * extract<7:0>(v8752))
  t545 = (0x14 * extract<7:0>(v8752))
  t546 = (0x15 * extract<7:0>(v8752))
  t547 = (0x16 * extract<7:0>(v8752))
  t548 = (0x17 * extract<7:0>(v8752))
  t549 = (0x18 * extract<7:0>(v8752))
  t550 = (0x19 * extract<7:0>(v8752))
  t551 = (0x1a * extract<7:0>(v8752))
  t552 = (0x1b * extract<7:0>(v8752))
  t553 = (0x1c * extract<7:0>(v8752))
  t554 = (0x1d * extract<7:0>(v8752))
  t555 = (0x1e * extract<7:0>(v8752))
  t556 = (0x1f * extract<7:0>(v8752))
  t557 = (0x20 * extract<7:0>(v8752))
  t558 = (0x21 * extract<7:0>(v8752))
  t559 = (0x22 * extract<7:0>(v8752))
  t560 = (0x23 * extract<7:0>(v8752))
  t561 = (0x24 * extract<7:0>(v8752))
  t562 = (0x25 * extract<7:0>(v8752))
  t563 = (0x26 * extract<7:0>(v8752))
  t564 = (0x27 * extract<7:0>(v8752))
  t565 = (0x28 * extract<7:0>(v8752))
  t566 = (0x29 * extract<7:0>(v8752))
  t567 = (0x2a * extract<7:0>(v8752))
  t568 = (0x2b * extract<7:0>(v8752))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420897db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141daa753: mov rbp, rsp
    rbp = v2770;

    // 0x141daa75d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141daa768: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141daa770: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141daa797: mov rsi, rdx
    rsi = v2835;

    // 0x141daa7a1: mov rdx, r11
    rdx = v2839;

    // 0x141daa7bf: imul rcx, rsi
    rcx = v2883;

    // 0x141daa7c3: mov r9, rsi
    r9 = v2837;

    // 0x141daa7d9: mov rbx, rsi
    rbx = v2914;

    // 0x141daa7dc: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141daa805: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141daa814: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141daa827: add rax, rsi
    rax = v2987;

    // 0x141daa82a: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141daa832: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141daa841: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141daa84d: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141daa855: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    rdx = t1;

    // 0x141daa86c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141daa896: mov rdx, r11
    rdx = v3099;

    // 0x141daa8a9: imul rsi, r9
    rsi = v3119;

    // 0x141daa8db: add rax, rdi
    rax = v3185;

    // 0x141daa8f9: mov rax, r11
    rax = v3099;

    // 0x141daa910: mov rsi, r9
    rsi = v2895;

    // 0x141daa917: imul rcx, r9
    rcx = v3250;

    // 0x141daa941: mov rdi, rbx
    rdi = v2916;

    // 0x141daa94c: add r15, rdx
    r15 = v3318;

    // 0x141daa998: add r8, rax
    r8 = t2;

    // 0x141daa9ba: add rbx, rax
    rbx = v3455;

    // 0x141daa9e1: imul r11, rsi
    r11 = v3512;

    // 0x141daaa20: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x141daaa39: mov rax, r8
    rax = v3597;

    // 0x141daaa3c: xor rax, r10
    rax = v3599;

    // 0x141daaa43: mov rcx, rax
    rcx = v3610;

    // 0x141daaa4a: mov rdx, rax
    rdx = v3610;

    // 0x141daaa72: mov rdi, r8
    rdi = v3597;

    // 0x141daaa75: xor rdi, rax
    rdi = v3660;

    // 0x141daaa7c: mov rcx, rdi
    rcx = v3671;

    // 0x141daaa83: mov r10, rdi
    r10 = v3671;

    // 0x141daaaae: mov rsi, r8
    rsi = v3597;

    // 0x141daaab1: xor rsi, rdi
    rsi = v3727;

    // 0x141daaab8: mov rcx, rsi
    rcx = v3738;

    // 0x141daaabf: mov r10, rsi
    r10 = v3738;

    // 0x141daaae2: or rcx, rax
    rcx = v3720;

    // 0x141daaaf3: xor r8, rax
    r8 = v3810;

    // 0x141daaafa: mov rcx, r8
    rcx = v3819;

    // 0x141daab01: mov rsi, r8
    rsi = v3819;

    // 0x141daab37: imul rcx, r12
    rcx = v3641;

    // 0x141daab45: mov r15, qword ptr [rbp - 0x40]
    r15 = v3020;

    // 0x141daab55: mov r10, qword ptr [rbp - 0x18]
    r10 = v3555;

    // 0x141daab59: imul r9, r10
    r9 = v3937;

    // 0x141daab83: mov r12, qword ptr [rbp - 0x10]
    r12 = v2916;

    // 0x141daab8b: add r11, rcx
    r11 = v4002;

    // 0x141daabac: imul rcx, r10
    rcx = v4043;

    // 0x141daabb0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3390;

    // 0x141daabc5: add rcx, rax
    rcx = v4065;

    // 0x141daabe3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3099;

    // 0x141daabf7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2895;

    // 0x141daabfb: imul rcx, rbx
    rcx = v4119;

    // 0x141daac29: add rax, rsi
    rax = v4176;

    // 0x141daac2c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3035;

    // 0x141daac30: mov edx, dword ptr [rbp - 0x30]
    rdx = t1;

    // 0x141daac33: sub ecx, edx
    rcx = t3;

    // 0x141daac39: add ecx, edx
    rcx = t1;

    // 0x141daac55: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x141daac59: mov rax, r8
    rax = v4239;

    // 0x141daac72: mov rsi, r12
    rsi = v4010;

    // 0x141daac7c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141daac83: add r11, rcx
    r11 = v4280;

    // 0x141daacaa: mov r8, rdx
    r8 = v4278;

    // 0x141daacad: add rdi, rcx
    rdi = v4327;

    // 0x141daacda: mov r12, rbx
    r12 = v4127;

    // 0x141daacdd: imul r9, rbx
    r9 = v4373;

    // 0x141daad01: mov rbx, r10
    rbx = v3953;

    // 0x141daad04: imul rcx, r10
    rcx = v4414;

    // 0x141daad32: mov r10, rsi
    r10 = v4270;

    // 0x141daad35: add r9, rdx
    r9 = v4471;

    // 0x141daad52: mov r13, r14
    r13 = v2807;

    // 0x141daad65: imul rcx, r12
    rcx = v4523;

    // 0x141daad89: imul rdx, rbx
    rdx = v4562;

    // 0x141daadc4: add rax, rsi
    rax = v4627;

    // 0x141daadd1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3035;

    // 0x141daadd5: mov r8, r14
    r8 = v4649;

    // 0x141daadd8: xor r8, rsi
    r8 = v4647;

    // 0x141daaddf: mov rcx, r8
    rcx = v4660;

    // 0x141daade6: mov rdx, r8
    rdx = v4660;

    // 0x141daadfa: mov rbx, r14
    rbx = v4649;

    // 0x141daadfd: mov r15, r14
    r15 = v4649;

    // 0x141daae00: xor rbx, r10
    rbx = v4689;

    // 0x141daae07: mov rcx, rbx
    rcx = v4702;

    // 0x141daae0e: mov r14, rbx
    r14 = v4702;

    // 0x141daae40: mov r10, r15
    r10 = v4693;

    // 0x141daae43: xor r10, rsi
    r10 = v4769;

    // 0x141daae4a: mov rcx, r10
    rcx = v4780;

    // 0x141daae51: mov rbx, r10
    rbx = v4780;

    // 0x141daae85: mov r10, r15
    r10 = v4693;

    // 0x141daae88: mov r14, r15
    r14 = v4693;

    // 0x141daae8b: xor r10, r8
    r10 = v4852;

    // 0x141daae92: mov rcx, r10
    rcx = v4865;

    // 0x141daae99: mov rbx, r10
    rbx = v4865;

    // 0x141daaed2: mov rsi, rcx
    rsi = v4930;

    // 0x141daaed5: mov rbx, rcx
    rbx = v4930;

    // 0x141daaef1: mov r10, qword ptr [rbp - 8]
    r10 = v3353;

    // 0x141daaef5: add r10, rsi
    r10 = v4965;

    // 0x141daaef8: mov r8, rsi
    r8 = v4952;

    // 0x141daaf18: mov r15, r13
    r15 = v4511;

    // 0x141daaf1e: imul rsi, rcx
    rsi = v4998;

    // 0x141daaf22: mov r13, rcx
    r13 = v5017;

    // 0x141daaf30: lea rcx, [r8 + rsi]
    rcx = v5019;

    // 0x141daaf3b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3411;

    // 0x141daaf4f: add rsi, qword ptr [rcx + rdi]
    rsi = v5062;

    // 0x141daaf64: mov rdi, r14
    rdi = v4856;

    // 0x141daaf67: xor rdi, rsi
    rdi = v5091;

    // 0x141daaf6e: mov rcx, rdi
    rcx = v5102;

    // 0x141daaf75: mov r8, rdi
    r8 = v5102;

    // 0x141daaf97: mov r10, r8
    r10 = v5155;

    // 0x141daafab: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2995;

    // 0x141daafb2: mov rsi, r14
    rsi = v5177;

    // 0x141daafb5: xor rsi, rdx
    rsi = t4;

    // 0x141daafb8: imul rsi, rdx
    rsi = t5;

    // 0x141daafbc: mov rcx, rsi
    rcx = v5188;

    // 0x141daafbf: shr rcx, 0x3c
    rcx = t6;

    // 0x141daafc3: mov rax, rsi
    rax = v5188;

    // 0x141daafc6: shr rax, 0x20
    rax = t7;

    // 0x141daafca: shr rax, cl
    rax = t8;

    // 0x141daafd7: mov r8, r14
    r8 = v5177;

    // 0x141daafda: xor r8, rdi
    r8 = t9;

    // 0x141daafdd: imul r8, rdi
    r8 = t10;

    // 0x141daafe1: mov rcx, r8
    rcx = v5228;

    // 0x141daafe4: shr rcx, 0x3c
    rcx = t11;

    // 0x141daafe8: mov r9, r8
    r9 = v5228;

    // 0x141daafeb: shr r9, 0x20
    r9 = t12;

    // 0x141daafef: shr r9, cl
    r9 = t13;

    // 0x141daaff2: xor rax, rsi
    rax = t14;

    // 0x141daaff5: imul rax, rdx
    rax = t15;

    // 0x141daaff9: xor r9, r8
    r9 = t16;

    // 0x141daaffc: imul r9, rdi
    r9 = t17;

    // 0x141dab000: xor r9, rax
    r9 = t18;

    // 0x141dab00d: xor rdx, r9
    rdx = t19;

    // 0x141dab01a: mov rdi, r14
    rdi = v5177;

    // 0x141dab01d: xor rdi, rsi
    rdi = t20;

    // 0x141dab020: imul rdi, rsi
    rdi = t21;

    // 0x141dab024: mov rcx, rdi
    rcx = v5306;

    // 0x141dab027: shr rcx, 0x3c
    rcx = t22;

    // 0x141dab02b: mov r8, rdi
    r8 = v5306;

    // 0x141dab02e: shr r8, 0x20
    r8 = t23;

    // 0x141dab032: shr r8, cl
    r8 = t24;

    // 0x141dab035: xor r8, rdi
    r8 = t25;

    // 0x141dab038: imul r8, rsi
    r8 = t26;

    // 0x141dab03c: xor r8, rax
    r8 = t27;

    // 0x141dab049: xor rsi, r8
    rsi = t28;

    // 0x141dab056: mov r8, r14
    r8 = v5177;

    // 0x141dab059: xor r8, rdi
    r8 = t29;

    // 0x141dab05c: imul r8, rdi
    r8 = t30;

    // 0x141dab060: mov rcx, r8
    rcx = v5373;

    // 0x141dab063: shr rcx, 0x3c
    rcx = t31;

    // 0x141dab067: mov r9, r8
    r9 = v5373;

    // 0x141dab06a: shr r9, 0x20
    r9 = t32;

    // 0x141dab06e: shr r9, cl
    r9 = t33;

    // 0x141dab071: or rsi, rdx
    rsi = t34;

    // 0x141dab074: xor r9, r8
    r9 = t35;

    // 0x141dab077: imul r9, rdi
    r9 = t36;

    // 0x141dab07b: xor r9, rax
    r9 = t37;

    // 0x141dab088: xor rcx, r9
    rcx = t38;

    // 0x141dab0a6: sub rdx, rdi
    rdx = v5450;

    // 0x141dab0a9: imul rdx, r13
    rdx = v5452;

    // 0x141dab0ad: or rcx, rsi
    rcx = t39;

    // 0x141dab0b5: sete cl
    rcx = t40;

    // 0x141dab0b8: and ecx, r12d
    rcx = t41;

    // 0x141dab0bb: mov r10, rcx
    r10 = v5476;

    // 0x141dab0cc: mov r8, r14
    r8 = v5177;

    // 0x141dab0cf: xor r8, rsi
    r8 = t42;

    // 0x141dab0d2: imul r8, rsi
    r8 = t43;

    // 0x141dab0d6: mov rcx, r8
    rcx = v5507;

    // 0x141dab0d9: shr rcx, 0x3c
    rcx = t44;

    // 0x141dab0dd: mov r9, r8
    r9 = v5507;

    // 0x141dab0e0: shr r9, 0x20
    r9 = t45;

    // 0x141dab0e4: shr r9, cl
    r9 = t46;

    // 0x141dab0e7: xor r9, r8
    r9 = t47;

    // 0x141dab0ea: imul r9, rsi
    r9 = t48;

    // 0x141dab0ee: xor r9, rax
    r9 = t49;

    // 0x141dab0f8: add rdx, rdi
    rdx = v5460;

    // 0x141dab0fb: mov rcx, r9
    rcx = v5547;

    // 0x141dab0fe: sub rcx, rdx
    rcx = t50;

    // 0x141dab10b: add rax, rcx
    rax = t51;

    // 0x141dab118: mov r8, r11
    r8 = v4924;

    // 0x141dab11b: xor r8, rsi
    r8 = v5593;

    // 0x141dab122: mov rcx, r8
    rcx = v5604;

    // 0x141dab129: mov rdi, r8
    rdi = v5604;

    // 0x141dab133: imul rax, r10
    rax = t52;

    // 0x141dab137: add rax, rdx
    rax = t53;

    // 0x141dab141: mov rdx, r11
    rdx = v4924;

    // 0x141dab14e: xor rdx, r8
    rdx = v5658;

    // 0x141dab155: mov rcx, rdx
    rcx = v5667;

    // 0x141dab15c: mov rsi, rdx
    rsi = v5667;

    // 0x141dab163: shr rsi, cl
    rsi = v5682;

    // 0x141dab170: mov rdx, r11
    rdx = v4924;

    // 0x141dab17d: xor rdx, r8
    rdx = v5716;

    // 0x141dab184: mov rcx, rdx
    rcx = v5725;

    // 0x141dab18b: mov r9, rdx
    r9 = v5725;

    // 0x141dab1bc: mov r12, r15
    r12 = v5015;

    // 0x141dab1c3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3555;

    // 0x141dab1d4: sub rdx, rax
    rdx = t54;

    // 0x141dab1df: imul rdx, r8
    rdx = v5816;

    // 0x141dab1ec: mov rdi, r11
    rdi = v4924;

    // 0x141dab1fd: xor rdi, r8
    rdi = v5870;

    // 0x141dab204: mov rcx, rdi
    rcx = v5879;

    // 0x141dab20b: mov r9, rdi
    r9 = v5879;

    // 0x141dab23a: mov r15, rdi
    r15 = v5942;

    // 0x141dab241: mov rdi, r11
    rdi = v4924;

    // 0x141dab24e: xor rdi, r8
    rdi = v5964;

    // 0x141dab255: mov rcx, rdi
    rcx = v5973;

    // 0x141dab25c: mov r9, rdi
    r9 = v5973;

    // 0x141dab277: mov rcx, r9
    rcx = v6013;

    // 0x141dab27a: sub rcx, rax
    rcx = t55;

    // 0x141dab27d: sub rcx, rdx
    rcx = t56;

    // 0x141dab28a: add rsi, rcx
    rsi = t57;

    // 0x141dab297: mov r9, r14
    r9 = v5177;

    // 0x141dab29a: xor r9, r8
    r9 = t58;

    // 0x141dab29d: imul r9, r8
    r9 = t59;

    // 0x141dab2a1: mov rcx, r9
    rcx = v6070;

    // 0x141dab2a4: shr rcx, 0x3c
    rcx = t60;

    // 0x141dab2a8: mov rdi, r9
    rdi = v6070;

    // 0x141dab2ab: shr rdi, 0x20
    rdi = t61;

    // 0x141dab2af: shr rdi, cl
    rdi = t62;

    // 0x141dab2bc: mov r11, r14
    r11 = v5177;

    // 0x141dab2bf: xor r11, r10
    r11 = t63;

    // 0x141dab2c2: imul r11, r10
    r11 = t64;

    // 0x141dab2c6: mov rcx, r11
    rcx = v6110;

    // 0x141dab2c9: shr rcx, 0x3c
    rcx = t65;

    // 0x141dab2cd: mov rbx, r11
    rbx = v6110;

    // 0x141dab2d0: shr rbx, 0x20
    rbx = t66;

    // 0x141dab2d4: shr rbx, cl
    rbx = t67;

    // 0x141dab2d7: xor rdi, r9
    rdi = t68;

    // 0x141dab2da: imul rdi, r8
    rdi = t69;

    // 0x141dab2de: xor rbx, r11
    rbx = t70;

    // 0x141dab2e1: imul rbx, r10
    rbx = t71;

    // 0x141dab2e5: xor rbx, rdi
    rbx = t72;

    // 0x141dab2f2: xor r8, rbx
    r8 = t73;

    // 0x141dab2ff: mov r10, r14
    r10 = v5177;

    // 0x141dab302: xor r10, r9
    r10 = t74;

    // 0x141dab305: imul r10, r9
    r10 = t75;

    // 0x141dab309: mov rcx, r10
    rcx = v6188;

    // 0x141dab30c: shr rcx, 0x3c
    rcx = t76;

    // 0x141dab310: mov r11, r10
    r11 = v6188;

    // 0x141dab313: shr r11, 0x20
    r11 = t77;

    // 0x141dab317: shr r11, cl
    r11 = t78;

    // 0x141dab31a: xor r11, r10
    r11 = t79;

    // 0x141dab31d: imul r11, r9
    r11 = t80;

    // 0x141dab321: xor r11, rdi
    r11 = t81;

    // 0x141dab32e: xor r9, r11
    r9 = t82;

    // 0x141dab33b: mov r11, r14
    r11 = v5177;

    // 0x141dab33e: xor r11, r10
    r11 = t83;

    // 0x141dab341: imul r11, r10
    r11 = t84;

    // 0x141dab345: mov rcx, r11
    rcx = v6255;

    // 0x141dab348: shr rcx, 0x3c
    rcx = t85;

    // 0x141dab34c: mov rbx, r11
    rbx = v6255;

    // 0x141dab34f: shr rbx, 0x20
    rbx = t86;

    // 0x141dab353: shr rbx, cl
    rbx = t87;

    // 0x141dab356: or r9, r8
    r9 = t88;

    // 0x141dab359: xor rbx, r11
    rbx = t89;

    // 0x141dab35c: imul rbx, r10
    rbx = t90;

    // 0x141dab360: xor rbx, rdi
    rbx = t91;

    // 0x141dab36d: xor rcx, rbx
    rcx = t92;

    // 0x141dab377: mov r11, qword ptr [rbp - 0x10]
    r11 = v2916;

    // 0x141dab37e: lea r8, [rdx + rsi]
    r8 = v5837;

    // 0x141dab382: add r8, rax
    r8 = t93;

    // 0x141dab38f: sub r10, r8
    r10 = t94;

    // 0x141dab3a1: or rcx, r9
    rcx = t95;

    // 0x141dab3a9: sete cl
    rcx = t96;

    // 0x141dab3af: mov r12, rcx
    r12 = v6381;

    // 0x141dab3bc: mov r11, r14
    r11 = v5177;

    // 0x141dab3bf: xor r11, r9
    r11 = t97;

    // 0x141dab3c2: imul r11, r9
    r11 = t98;

    // 0x141dab3c6: mov rcx, r11
    rcx = v6401;

    // 0x141dab3c9: shr rcx, 0x3c
    rcx = t99;

    // 0x141dab3cd: mov rbx, r11
    rbx = v6401;

    // 0x141dab3d0: shr rbx, 0x20
    rbx = t100;

    // 0x141dab3d4: shr rbx, cl
    rbx = t101;

    // 0x141dab3d7: xor rbx, r11
    rbx = t102;

    // 0x141dab3da: imul rbx, r9
    rbx = t103;

    // 0x141dab3de: xor rbx, rdi
    rbx = t104;

    // 0x141dab3e1: sub rbx, rax
    rbx = t105;

    // 0x141dab3e4: sub rbx, rdx
    rbx = t106;

    // 0x141dab3e7: sub rbx, rsi
    rbx = v6456;

    // 0x141dab3ea: sub rbx, r10
    rbx = v6464;

    // 0x141dab3f7: add rax, rbx
    rax = t107;

    // 0x141dab3fa: add r8, qword ptr [rbp - 0xb0]
    r8 = t108;

    // 0x141dab401: add r8, r10
    r8 = v6490;

    // 0x141dab40e: add rcx, r8
    rcx = t109;

    // 0x141dab419: add rcx, rax
    rcx = v6508;

    // 0x141dab420: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2918;

    // 0x141dab424: mov r8, qword ptr [rbp - 0x68]
    r8 = v3077;

    // 0x141dab428: sub rdi, r8
    rdi = v6550;

    // 0x141dab42b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4930;

    // 0x141dab42f: mov rax, r11
    rax = v6562;

    // 0x141dab43a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3050;

    // 0x141dab43e: sub rcx, rdx
    rcx = v6572;

    // 0x141dab441: mov r13, qword ptr [rbp - 0x30]
    r13 = v5017;

    // 0x141dab445: imul rcx, r13
    rcx = v6574;

    // 0x141dab449: add rax, rcx
    rax = v6584;

    // 0x141dab44c: mov r9, rcx
    r9 = v6584;

    // 0x141dab44f: sub rdi, rax
    rdi = t110;

    // 0x141dab452: neg rax
    rax = t111;

    // 0x141dab455: mov r10, qword ptr [rbp - 0x80]
    r10 = v5015;

    // 0x141dab462: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4924;

    // 0x141dab469: mov rcx, rax
    rcx = v6606;

    // 0x141dab46c: sub rcx, r8
    rcx = v6642;

    // 0x141dab46f: add rcx, rsi
    rcx = v6644;

    // 0x141dab472: mov rsi, rdi
    rsi = v6598;

    // 0x141dab475: mov r8, qword ptr [rbp - 8]
    r8 = v5476;

    // 0x141dab479: imul rsi, r8
    rsi = t112;

    // 0x141dab47d: sub rcx, rsi
    rcx = t113;

    // 0x141dab480: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6668;

    // 0x141dab485: sub rax, rsi
    rax = t114;

    // 0x141dab488: add rsi, rcx
    rsi = t115;

    // 0x141dab48b: sub rax, rcx
    rax = t116;

    // 0x141dab48e: add r9, rdx
    r9 = v6596;

    // 0x141dab491: mov rcx, rdi
    rcx = v6598;

    // 0x141dab494: sub rcx, rsi
    rcx = t117;

    // 0x141dab497: add r9, rsi
    r9 = t118;

    // 0x141dab49f: sub rax, rcx
    rax = v6696;

    // 0x141dab4a2: add r9, rcx
    r9 = v6722;

    // 0x141dab4a5: or r12, r15
    r12 = v6353;

    // 0x141dab4b0: add r9, rax
    r9 = v6742;

    // 0x141dab4c8: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x141dab4d3: mov r15, qword ptr [rbp - 0x38]
    r15 = v2966;

    // 0x141dab4d7: sub r15, rdx
    r15 = t119;

    // 0x141dab4e4: add r15, rax
    r15 = t120;

    // 0x141dab4fb: sub rax, r11
    rax = v6865;

    // 0x141dab50b: imul rbx, r13
    rbx = v6883;

    // 0x141dab50f: lea r10, [r11 + rbx]
    r10 = v6891;

    // 0x141dab513: sub r15, r10
    r15 = t121;

    // 0x141dab51a: imul r15, r8
    r15 = t122;

    // 0x141dab51e: mov eax, r14d
    rax = t123;

    // 0x141dab521: and eax, 0x4550c04
    rax = t124;

    // 0x141dab526: add eax, eax
    rax = t125;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    r8 = t126;

    // 0x141dab537: and r8d, r12d
    r8 = t127;

    // 0x141dab53a: neg eax
    rax = t128;

    // 0x141dab53c: add eax, r14d
    rax = t129;

    // 0x141dab53f: add eax, 0x14550c04
    rax = t130;

    // 0x141dab544: and eax, r12d
    rax = t131;

    // 0x141dab547: mov rdx, r14
    rdx = v5177;

    // 0x141dab54a: shr rdx, 0x1d
    rdx = t132;

    // 0x141dab54e: mov rcx, r14
    rcx = v5177;

    // 0x141dab551: mov r9, r14
    r9 = v5177;

    // 0x141dab554: shr rcx, 0x1c
    rcx = t133;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    rcx = t134;

    // 0x141dab563: setb sil
    rsi = t135;

    // 0x141dab56d: seta r13b
    r13 = t136;

    // 0x141dab571: add edx, esi
    rdx = t137;

    // 0x141dab578: lea r8d, [rdx + rdi]
    r8 = t138;

    // 0x141dab57c: mov edi, r8d
    rdi = t138;

    // 0x141dab57f: sub r8d, ecx
    r8 = t139;

    // 0x141dab582: sub r8d, r13d
    r8 = t140;

    // 0x141dab585: mov r14d, r8d
    r14 = t140;

    // 0x141dab588: shl r8, 0x1d
    r8 = t141;

    // 0x141dab58c: or rax, r8
    rax = t142;

    // 0x141dab58f: and edi, r12d
    rdi = t143;

    // 0x141dab592: and r14d, r12d
    r14 = t144;

    // 0x141dab595: mov r8, r9
    r8 = v7001;

    // 0x141dab598: shr r8, 0x3a
    r8 = t145;

    // 0x141dab59c: shr r9, 0x39
    r9 = t146;

    // 0x141dab5a0: and r9b, 0x13
    r9 = t147;

    // 0x141dab5aa: sete dl
    rdx = t148;

    // 0x141dab5ad: and sil, dl
    rsi = t149;

    // 0x141dab5b7: setb dl
    rdx = t150;

    // 0x141dab5ba: or dl, sil
    rdx = t151;

    // 0x141dab5c0: seta sil
    rsi = t152;

    // 0x141dab5c4: add ecx, r13d
    rcx = t153;

    // 0x141dab5c7: neg ecx
    rcx = t154;

    // 0x141dab5cf: sete cl
    rcx = t155;

    // 0x141dab5d2: and r13b, cl
    r13 = t156;

    // 0x141dab5d5: or r13b, sil
    r13 = t157;

    // 0x141dab5d8: add r13b, r9b
    r13 = t158;

    // 0x141dab5db: add dl, r8b
    rdx = t159;

    // 0x141dab5de: sub dl, r13b
    rdx = t160;

    // 0x141dab5e1: add dl, 9
    rdx = t161;

    // 0x141dab5e4: movzx ecx, dl
    rcx = t162;

    // 0x141dab5e7: shl rcx, 0x3a
    rcx = t163;

    // 0x141dab5f5: and rax, rdx
    rax = t164;

    // 0x141dab5f8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6813;

    // 0x141dab5fc: sub rax, rdi
    rax = t165;

    // 0x141dab5ff: sub rax, r11
    rax = v7281;

    // 0x141dab602: add rax, rcx
    rax = t166;

    // 0x141dab605: sub rax, rbx
    rax = t167;

    // 0x141dab608: sub rax, r15
    rax = t168;

    // 0x141dab615: add rax, rcx
    rax = t169;

    // 0x141dab618: add r11, qword ptr [rbp - 0x70]
    r11 = v6793;

    // 0x141dab626: mov r13, qword ptr [rbp - 0x80]
    r13 = v5015;

    // 0x141dab633: imul rax, qword ptr [rbp - 0x28]
    rax = v7323;

    // 0x141dab638: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6897;

    // 0x141dab63c: sub rdx, r15
    rdx = t170;

    // 0x141dab63f: sub rdx, rax
    rdx = t171;

    // 0x141dab647: sub rcx, r15
    rcx = t172;

    // 0x141dab64a: sub rcx, rax
    rcx = t173;

    // 0x141dab64d: sub rcx, rdx
    rcx = v7400;

    // 0x141dab650: mov rsi, rdx
    rsi = v7388;

    // 0x141dab65d: add rdx, rcx
    rdx = t174;

    // 0x141dab663: add r10, r15
    r10 = t175;

    // 0x141dab666: add r10, rax
    r10 = t176;

    // 0x141dab669: add r10, rsi
    r10 = v7444;

    // 0x141dab676: add r11, r10
    r11 = t177;

    // 0x141dab67e: add r11, rdx
    r11 = v7462;

    // 0x141dab681: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4924;

    // 0x141dab685: mov rsi, rdx
    rsi = v7482;

    // 0x141dab6aa: or rax, rcx
    rax = v7522;

    // 0x141dab6ad: mov rcx, rdx
    rcx = v7482;

    // 0x141dab6c3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3022;

    // 0x141dab6ca: sub rcx, rdi
    rcx = t178;

    // 0x141dab6d7: add rcx, rdx
    rcx = t179;

    // 0x141dab6da: mov rdx, qword ptr [rbp - 8]
    rdx = v5476;

    // 0x141dab6de: or rdx, qword ptr [rbp - 0x30]
    rdx = t180;

    // 0x141dab6e6: or rdx, qword ptr [rbp - 0x20]
    rdx = v7582;

    // 0x141dab6ea: imul rdx, rcx
    rdx = t181;

    // 0x141dab735: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x141dab73c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6531;

    // 0x141dab743: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6772;

    // 0x141dab75f: add rdi, rdx
    rdi = t182;

    // 0x141dab762: sub rax, rdi
    rax = t183;

    // 0x141dab76f: add rax, rsi
    rax = t184;

    // 0x141dab77b: add rax, rsi
    rax = v7806;

    // 0x141dab77e: sub rcx, rdx
    rcx = t185;

    // 0x141dab78e: mov r15, qword ptr [rbp - 0x28]
    r15 = v5824;

    // 0x141dab792: imul rax, r15
    rax = v7831;

    // 0x141dab796: sub rcx, rax
    rcx = t186;

    // 0x141dab799: mov r13, qword ptr [rbp - 0x18]
    r13 = v5942;

    // 0x141dab7a1: sub rdx, rdi
    rdx = t187;

    // 0x141dab7a4: sub rdx, rax
    rdx = t188;

    // 0x141dab7a7: sub rdx, rcx
    rdx = v7884;

    // 0x141dab7b4: add rsi, rdx
    rsi = t189;

    // 0x141dab7b7: add rax, rdi
    rax = t190;

    // 0x141dab7ba: add rax, rcx
    rax = v7910;

    // 0x141dab7c7: add rcx, rax
    rcx = t191;

    // 0x141dab7cf: add rcx, rsi
    rcx = v7928;

    // 0x141dab7d9: mov r11, qword ptr [rbp - 0x90]
    r11 = v3411;

    // 0x141dab7e0: add r11, qword ptr [rbp - 0x58]
    r11 = v7959;

    // 0x141dab7ee: mov r14, qword ptr [rbp - 0x20]
    r14 = v4930;

    // 0x141dab800: add r12, rcx
    r12 = v7977;

    // 0x141dab803: imul r12, qword ptr [rbp - 0x30]
    r12 = v7979;

    // 0x141dab818: mov rax, qword ptr [rbp - 8]
    rax = v5476;

    // 0x141dab81c: imul rdx, rax
    rdx = t192;

    // 0x141dab820: sub rcx, rdx
    rcx = t193;

    // 0x141dab82d: add rsi, rcx
    rsi = t194;

    // 0x141dab830: imul rsi, r15
    rsi = v8025;

    // 0x141dab834: sub rcx, rsi
    rcx = t195;

    // 0x141dab841: add rdi, rcx
    rdi = t196;

    // 0x141dab848: sub rcx, rdi
    rcx = v8037;

    // 0x141dab855: add r10, rcx
    r10 = t197;

    // 0x141dab858: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6353;

    // 0x141dab863: or r9, r15
    r9 = v7856;

    // 0x141dab866: or r9, qword ptr [rbp - 0x48]
    r9 = v8083;

    // 0x141dab86a: or r9, qword ptr [rbp - 0x38]
    r9 = t198;

    // 0x141dab86e: or r9, r14
    r9 = v8097;

    // 0x141dab871: or r9, r13
    r9 = v8104;

    // 0x141dab874: mov r14, r13
    r14 = v7870;

    // 0x141dab877: imul r9, r11
    r9 = t199;

    // 0x141dab87b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3455;

    // 0x141dab882: add r9, rbx
    r9 = t200;

    // 0x141dab88c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3430;

    // 0x141dab893: sub r9, qword ptr [rbp - 0xe8]
    r9 = t201;

    // 0x141dab89a: mov r8, r9
    r8 = v8147;

    // 0x141dab89d: imul r8, rax
    r8 = t202;

    // 0x141dab8a1: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5072;

    // 0x141dab8a8: sub r13, r8
    r13 = t203;

    // 0x141dab8ab: imul r13, r15
    r13 = v8163;

    // 0x141dab8af: sub r9, r8
    r9 = t204;

    // 0x141dab8b2: sub r9, r13
    r9 = t205;

    // 0x141dab8b9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3390;

    // 0x141dab8c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v5019;

    // 0x141dab8ca: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4952;

    // 0x141dab8d1: sub r11, r15
    r11 = v8199;

    // 0x141dab8d4: sub r11, r8
    r11 = t206;

    // 0x141dab8d7: sub r11, r13
    r11 = t207;

    // 0x141dab8da: sub r11, r9
    r11 = v8225;

    // 0x141dab8e2: add r15, rbx
    r15 = v8124;

    // 0x141dab8e8: add r15, r8
    r15 = t208;

    // 0x141dab8eb: add r15, r13
    r15 = t209;

    // 0x141dab8ee: add r15, r9
    r15 = v8269;

    // 0x141dab8f1: add r15, r11
    r15 = v8277;

    // 0x141dab8f4: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141dab902: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x141dab909: mov rax, qword ptr [rbp - 0xd8]
    rax = v5155;

    // 0x141dab921: imul r9, qword ptr [rbp - 8]
    r9 = t210;

    // 0x141dab926: add rax, r9
    rax = t211;

    // 0x141dab929: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6013;

    // 0x141dab930: sub r15, rax
    r15 = t212;

    // 0x141dab93d: add r11, r15
    r11 = t213;

    // 0x141dab944: add r9, r8
    r9 = t214;

    // 0x141dab951: add r8, r9
    r8 = t215;

    // 0x141dab954: add r8, r11
    r8 = v8368;

    // 0x141dab96b: add r8, qword ptr [rbp - 0xd0]
    r8 = t216;

    // 0x141dab988: sub rcx, r10
    rcx = v8059;

    // 0x141dab995: add r9, rcx
    r9 = t217;

    // 0x141dab99d: add r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x141dab9a4: add r8, rdx
    r8 = t218;

    // 0x141dab9a7: add r8, rsi
    r8 = t219;

    // 0x141dab9aa: add r8, rdi
    r8 = v8476;

    // 0x141dab9ad: add r8, r10
    r8 = v8484;

    // 0x141dab9b0: add r8, r9
    r8 = v8492;

    // 0x141dab9bd: add rax, r8
    rax = t220;

    // 0x141dab9c0: add rax, qword ptr [rbp - 0x50]
    rax = t221;

    // 0x141dab9c4: mov r12, r13
    r12 = v8293;

    // 0x141dab9ce: pop rbp
    rbp = v2057;

    // 0x1403e7431: mov rsp, r12
    rsp = v8526;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7747;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7474;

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
    r9 = v7940;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8126;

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
    rdx = v8285;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8560;

    // 0x14014ff7b: mov rax, rcx
    rax = v8554;

    // 0x14014ff88: mov r10, rsi
    r10 = v8688;

    // 0x14014ff8b: imul r10, r8
    r10 = t222;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8696;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t223;

    // 0x14014ff96: mov rcx, r10
    rcx = v8696;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t224;

    // 0x14014ff9d: shr rbx, cl
    rbx = t225;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8610;

    // 0x14014ffa3: xor rbx, r10
    rbx = t226;

    // 0x14014ffa6: imul rbx, r8
    rbx = t227;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t228;

    // 0x14014ffad: shl rax, 0x30
    rax = t229;

    // 0x14014ffb1: or rax, r9
    rax = t230;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t231;

    // 0x14014ffc9: neg rcx
    rcx = t232;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t233;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t234;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t235;

    // 0x14014fff8: imul rdx, rbx
    rdx = t236;

    // 0x140150003: sub r9, rdx
    r9 = t237;

    // 0x140150006: mov rdx, rax
    rdx = v8752;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x14044df5b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420897ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420897fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141daa752: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141daa761: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x61;
    *(uint8_t*)0x7fff001fed86 = 0x48;
    *(uint8_t*)0x7fff001fed85 = 0xc2;
    *(uint8_t*)0x7fff001fed84 = 0x55;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0x95;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141daa791: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5b71eb855073e004;

    // 0x141daa7a7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x141daa7ab: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141daa7d2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf80bf55a38eadb68;

    // 0x141daa7e1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t322;
    *(uint8_t*)0x7fff001fedc6 = t323;
    *(uint8_t*)0x7fff001fedc5 = t324;
    *(uint8_t*)0x7fff001fedc4 = t325;
    *(uint8_t*)0x7fff001fedc3 = t326;
    *(uint8_t*)0x7fff001fedc2 = t327;
    *(uint8_t*)0x7fff001fedc1 = t328;
    *(uint64_t*)0x7fff001fedc0 = v2918;

    // 0x141daa80a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t329;
    *(uint8_t*)0x7fff001fedfe = t330;
    *(uint8_t*)0x7fff001fedfd = t331;
    *(uint8_t*)0x7fff001fedfc = t332;
    *(uint8_t*)0x7fff001fedfb = t333;
    *(uint8_t*)0x7fff001fedfa = t334;
    *(uint8_t*)0x7fff001fedf9 = t335;
    *(uint64_t*)0x7fff001fedf8 = v2966;

    // 0x141daa81c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t336;
    *(uint8_t*)0x7fff001fed76 = t337;
    *(uint8_t*)0x7fff001fed75 = t338;
    *(uint8_t*)0x7fff001fed74 = t339;
    *(uint8_t*)0x7fff001fed73 = t340;
    *(uint8_t*)0x7fff001fed72 = t341;
    *(uint8_t*)0x7fff001fed71 = t342;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x141daa83a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v3022;

    // 0x141daa849: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x141daa85d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t350;
    *(uint8_t*)0x7fff001fedbe = t351;
    *(uint8_t*)0x7fff001fedbd = t352;
    *(uint8_t*)0x7fff001fedbc = t353;
    *(uint8_t*)0x7fff001fedbb = t354;
    *(uint8_t*)0x7fff001fedba = t355;
    *(uint8_t*)0x7fff001fedb9 = t356;
    *(uint64_t*)0x7fff001fedb8 = v3050;

    // 0x141daa861: mov edx, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t357;

    // 0x141daa869: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t312;
    *(uint8_t*)0x7fff001fee02 = t313;
    *(uint8_t*)0x7fff001fee01 = t314;
    *(uint32_t*)0x7fff001fee00 = v3063;

    // 0x141daa882: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x141daa8d0: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3020;

    // 0x141daa8e8: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed27 = t358;
    *(uint8_t*)0x7fff001fed26 = t359;
    *(uint8_t*)0x7fff001fed25 = t360;
    *(uint8_t*)0x7fff001fed24 = t361;
    *(uint8_t*)0x7fff001fed23 = t362;
    *(uint8_t*)0x7fff001fed22 = t363;
    *(uint8_t*)0x7fff001fed21 = t364;
    *(uint64_t*)0x7fff001fed20 = v3048;

    // 0x141daa8fc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3099;

    // 0x141daa913: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2895;

    // 0x141daa944: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x141daa95c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3353;

    // 0x141daa97d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x4;
    *(uint8_t*)0x7fff001fed8e = 0x4f;
    *(uint8_t*)0x7fff001fed8d = 0x87;
    *(uint8_t*)0x7fff001fed8c = 0xcf;
    *(uint8_t*)0x7fff001fed8b = 0x2c;
    *(uint8_t*)0x7fff001fed8a = 0x56;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v3390;

    // 0x141daa991: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2a;
    *(uint8_t*)0x7fff001feda6 = 0x59;
    *(uint8_t*)0x7fff001feda5 = 0xa4;
    *(uint8_t*)0x7fff001feda4 = 0x25;
    *(uint8_t*)0x7fff001feda3 = 0x53;
    *(uint8_t*)0x7fff001feda2 = 0x69;
    *(uint8_t*)0x7fff001feda1 = 0x4b;
    *(uint64_t*)0x7fff001feda0 = v3411;

    // 0x141daa99b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v3430;

    // 0x141daa9b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd5;
    *(uint8_t*)0x7fff001fed9e = 0xa6;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0xda;
    *(uint8_t*)0x7fff001fed9b = 0xac;
    *(uint8_t*)0x7fff001fed9a = 0x96;
    *(uint8_t*)0x7fff001fed99 = 0xb4;
    *(uint64_t*)0x7fff001fed98 = v3455;

    // 0x141daa9bd: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141daa9ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0x17efa1d2045a9e1d;

    // 0x141daaa02: cmp r14, rax
    *(bytes<0>*)<sym> = 0x17efa1d2045a9e1e;

    // 0x141daaa08: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3555;

    // 0x141daab15: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001fed27 = 0xd5;
    *(uint8_t*)0x7fff001fed26 = 0xa6;
    *(uint8_t*)0x7fff001fed25 = 0x5b;
    *(uint8_t*)0x7fff001fed24 = 0xda;
    *(uint64_t*)0x7fff001fed20 = v3474;

    // 0x141daab2f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141daabd2: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x140331ecf = 0x0;
    *(uint8_t*)0x140331ece = 0x0;
    *(uint8_t*)0x140331ecd = 0x0;
    *(uint8_t*)0x140331ecc = 0x0;
    *(uint8_t*)0x140331ecb = 0x0;
    *(uint8_t*)0x140331eca = 0x0;
    *(uint8_t*)0x140331ec9 = 0x0;
    *(uint64_t*)0x140331ec8 = v4077;

    // 0x141daac33: sub ecx, edx
    *(bytes<0>*)<sym> = t372;

    // 0x141daac45: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed23 = t312;
    *(uint8_t*)0x7fff001fed22 = t313;
    *(uint8_t*)0x7fff001fed21 = t314;
    *(uint32_t*)0x7fff001fed20 = v3063;

    // 0x141daaeb7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6ebd1e540214679f;

    // 0x141daaed8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4930;

    // 0x141daaefb: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4952;

    // 0x141daaf25: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5017;

    // 0x141daaf29: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x70;
    *(uint8_t*)0x7fff001fed46 = 0x32;
    *(uint8_t*)0x7fff001fed45 = 0x5;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0xd4;
    *(uint8_t*)0x7fff001fed42 = 0xe5;
    *(uint8_t*)0x7fff001fed41 = 0x87;
    *(uint64_t*)0x7fff001fed40 = v5019;

    // 0x141daaf34: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0x32;
    *(uint8_t*)0x7fff001fed4d = 0x5;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0xd4;
    *(uint8_t*)0x7fff001fed4a = 0xe5;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v5047;

    // 0x141daaf53: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xba;
    *(uint8_t*)0x7fff001fed56 = 0x27;
    *(uint8_t*)0x7fff001fed55 = 0x9f;
    *(uint8_t*)0x7fff001fed54 = 0x1d;
    *(uint8_t*)0x7fff001fed53 = 0x7e;
    *(uint8_t*)0x7fff001fed52 = 0x83;
    *(uint8_t*)0x7fff001fed51 = 0xc3;
    *(uint64_t*)0x7fff001fed50 = v5072;

    // 0x141daaf89: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4639;

    // 0x141daaf9a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x34;
    *(uint8_t*)0x7fff001fed5e = 0x88;
    *(uint8_t*)0x7fff001fed5d = 0x8e;
    *(uint8_t*)0x7fff001fed5c = 0x98;
    *(uint8_t*)0x7fff001fed5b = 0x63;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v5155;

    // 0x141dab0b8: and ecx, r12d
    *(bytes<0>*)<sym> = t373;

    // 0x141dab0be: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t374;
    *(uint8_t*)0x7fff001fee2e = t375;
    *(uint8_t*)0x7fff001fee2d = t376;
    *(uint8_t*)0x7fff001fee2c = t377;
    *(uint8_t*)0x7fff001fee2b = t378;
    *(uint8_t*)0x7fff001fee2a = t379;
    *(uint8_t*)0x7fff001fee29 = t380;
    *(uint64_t*)0x7fff001fee28 = v5476;

    // 0x141dab0f1: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t381;
    *(uint8_t*)0x7fff001fed66 = t382;
    *(uint8_t*)0x7fff001fed65 = t383;
    *(uint8_t*)0x7fff001fed64 = t384;
    *(uint8_t*)0x7fff001fed63 = t385;
    *(uint8_t*)0x7fff001fed62 = t386;
    *(uint8_t*)0x7fff001fed61 = t387;
    *(uint64_t*)0x7fff001fed60 = v5547;

    // 0x141dab1bf: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xd8;
    *(uint8_t*)0x7fff001fedb6 = 0x62;
    *(uint8_t*)0x7fff001fedb5 = 0x36;
    *(uint8_t*)0x7fff001fedb4 = 0x2b;
    *(uint8_t*)0x7fff001fedb3 = 0x25;
    *(uint8_t*)0x7fff001fedb2 = 0x87;
    *(uint8_t*)0x7fff001fedb1 = 0xb8;
    *(uint64_t*)0x7fff001fedb0 = v5015;

    // 0x141dab1db: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5824;

    // 0x141dab1ef: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4924;

    // 0x141dab229: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x826f6a6300b9266;

    // 0x141dab23d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5942;

    // 0x141dab270: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x4;
    *(uint8_t*)0x7fff001fed6e = 0xd1;
    *(uint8_t*)0x7fff001fed6d = 0x5f;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0xf7;
    *(uint8_t*)0x7fff001fed6a = 0x34;
    *(uint8_t*)0x7fff001fed69 = 0x1c;
    *(uint64_t*)0x7fff001fed68 = v6013;

    // 0x141dab39a: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6353;

    // 0x141dab415: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6388;

    // 0x141dab41c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v6531;

    // 0x141dab4a8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6750;

    // 0x141dab4b3: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t395;
    *(uint8_t*)0x7fff001fedbe = t396;
    *(uint8_t*)0x7fff001fedbd = t397;
    *(uint8_t*)0x7fff001fedbc = t398;
    *(uint8_t*)0x7fff001fedbb = t399;
    *(uint8_t*)0x7fff001fedba = t400;
    *(uint8_t*)0x7fff001fedb9 = t401;
    *(uint64_t*)0x7fff001fedb8 = v6772;

    // 0x141dab4c4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xc6;
    *(uint8_t*)0x7fff001fedc6 = 0x3a;
    *(uint8_t*)0x7fff001fedc5 = 0xb0;
    *(uint8_t*)0x7fff001fedc4 = 0x9e;
    *(uint8_t*)0x7fff001fedc3 = 0x2d;
    *(uint8_t*)0x7fff001fedc2 = 0x40;
    *(uint8_t*)0x7fff001fedc1 = 0x10;
    *(uint64_t*)0x7fff001fedc0 = v6793;

    // 0x141dab4cf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xc6;
    *(uint8_t*)0x7fff001fedce = 0x3a;
    *(uint8_t*)0x7fff001fedcd = 0xb0;
    *(uint8_t*)0x7fff001fedcc = 0x9f;
    *(uint8_t*)0x7fff001fedcb = 0x6d;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0x4d;
    *(uint64_t*)0x7fff001fedc8 = v6813;

    // 0x141dab516: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t402;
    *(uint8_t*)0x7fff001fedfe = t403;
    *(uint8_t*)0x7fff001fedfd = t404;
    *(uint8_t*)0x7fff001fedfc = t405;
    *(uint8_t*)0x7fff001fedfb = t406;
    *(uint8_t*)0x7fff001fedfa = t407;
    *(uint8_t*)0x7fff001fedf9 = t408;
    *(uint64_t*)0x7fff001fedf8 = v6897;

    // 0x141dab51e: mov eax, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x141dab521: and eax, 0x4550c04
    *(bytes<0>*)<sym> = t410;

    // 0x141dab526: add eax, eax
    *(bytes<0>*)<sym> = t411;

    // 0x141dab52d: lea r8d, [r14 + rdi]
    *(bytes<0>*)<sym> = t412;

    // 0x141dab537: and r8d, r12d
    *(bytes<0>*)<sym> = t413;

    // 0x141dab53a: neg eax
    *(bytes<0>*)<sym> = t414;

    // 0x141dab53c: add eax, r14d
    *(bytes<0>*)<sym> = t415;

    // 0x141dab53f: add eax, 0x14550c04
    *(bytes<0>*)<sym> = t416;

    // 0x141dab544: and eax, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x141dab558: and ecx, 0x1d3f9fe9
    *(bytes<0>*)<sym> = t418;

    // 0x141dab560: cmp r8d, edi
    *(bytes<0>*)<sym> = t419;

    // 0x141dab56a: cmp eax, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x141dab571: add edx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x141dab578: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t422;

    // 0x141dab57f: sub r8d, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x141dab582: sub r8d, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x141dab58f: and edi, r12d
    *(bytes<0>*)<sym> = t425;

    // 0x141dab592: and r14d, r12d
    *(bytes<0>*)<sym> = t426;

    // 0x141dab5a4: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t427;

    // 0x141dab5b5: cmp edi, edx
    *(bytes<0>*)<sym> = t428;

    // 0x141dab5bd: cmp r14d, edi
    *(bytes<0>*)<sym> = t429;

    // 0x141dab5c4: add ecx, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x141dab5c7: neg ecx
    *(bytes<0>*)<sym> = t431;

    // 0x141dab5c9: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t432;

    // 0x141dab5e4: movzx ecx, dl
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x141dab6e2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t435;
    *(uint8_t*)0x7fff001fedfe = t436;
    *(uint8_t*)0x7fff001fedfd = t437;
    *(uint8_t*)0x7fff001fedfc = t438;
    *(uint8_t*)0x7fff001fedfb = t439;
    *(uint8_t*)0x7fff001fedfa = t440;
    *(uint8_t*)0x7fff001fedf9 = t441;
    *(uint64_t*)0x7fff001fedf8 = v7582;

    // 0x141dab706: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x141dab71c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dab729: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x141dab732: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141dab740: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v7734;

    // 0x141dab747: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v7747;

    // 0x141dab74b: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v7474;

    // 0x141dab7d2: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t463;
    *(uint8_t*)0x7fff001fef2e = t464;
    *(uint8_t*)0x7fff001fef2d = t465;
    *(uint8_t*)0x7fff001fef2c = t466;
    *(uint8_t*)0x7fff001fef2b = t467;
    *(uint8_t*)0x7fff001fef2a = t468;
    *(uint8_t*)0x7fff001fef29 = t469;
    *(uint64_t*)0x7fff001fef28 = v7940;

    // 0x141dab885: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v8126;

    // 0x141dab8fb: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t477;
    *(uint8_t*)0x7fff001fefb6 = t478;
    *(uint8_t*)0x7fff001fefb5 = t479;
    *(uint8_t*)0x7fff001fefb4 = t480;
    *(uint8_t*)0x7fff001fefb3 = t481;
    *(uint8_t*)0x7fff001fefb2 = t482;
    *(uint8_t*)0x7fff001fefb1 = t483;
    *(uint64_t*)0x7fff001fefb0 = v8285;

    // 0x141dab957: mov qword ptr [r13 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t484;
    *(uint8_t*)0x7fff001fefde = t485;
    *(uint8_t*)0x7fff001fefdd = t486;
    *(uint8_t*)0x7fff001fefdc = t487;
    *(uint8_t*)0x7fff001fefdb = t488;
    *(uint8_t*)0x7fff001fefda = t489;
    *(uint8_t*)0x7fff001fefd9 = t490;
    *(uint64_t*)0x7fff001fefd8 = v8376;

    // 0x141dab972: mov qword ptr [r13 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t491;
    *(uint8_t*)0x7fff001fefe6 = t492;
    *(uint8_t*)0x7fff001fefe5 = t493;
    *(uint8_t*)0x7fff001fefe4 = t494;
    *(uint8_t*)0x7fff001fefe3 = t495;
    *(uint8_t*)0x7fff001fefe2 = t496;
    *(uint8_t*)0x7fff001fefe1 = t497;
    *(uint64_t*)0x7fff001fefe0 = v8405;

    // 0x1403e7434: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1403e7439;

    // 0x1403e7441: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7445;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t498;
    *(uint8_t*)0x7fff001feff6 = t499;
    *(uint8_t*)0x7fff001feff5 = t500;
    *(uint8_t*)0x7fff001feff4 = t501;
    *(uint8_t*)0x7fff001feff3 = t502;
    *(uint8_t*)0x7fff001feff2 = t503;
    *(uint8_t*)0x7fff001feff1 = t504;
    *(uint64_t*)0x7fff001feff0 = v8566;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t505;
    *(uint8_t*)0x7fff001fefee = t506;
    *(uint8_t*)0x7fff001fefed = t507;
    *(uint8_t*)0x7fff001fefec = t508;
    *(uint8_t*)0x7fff001fefeb = t509;
    *(uint8_t*)0x7fff001fefea = t510;
    *(uint8_t*)0x7fff001fefe9 = t511;
    *(uint64_t*)0x7fff001fefe8 = v8574;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t512;
    *(uint8_t*)0x7fff001fefe6 = t513;
    *(uint8_t*)0x7fff001fefe5 = t514;
    *(uint8_t*)0x7fff001fefe4 = t515;
    *(uint8_t*)0x7fff001fefe3 = t516;
    *(uint8_t*)0x7fff001fefe2 = t517;
    *(uint8_t*)0x7fff001fefe1 = t518;
    *(uint64_t*)0x7fff001fefe0 = v8606;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v8604;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xf7481a595a2f1ad4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0xf7481a595a2f1ad6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xf7481a595a2f1ad8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xf7481a595a2f1ada: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xf7481a595a2f1adc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xf7481a595a2f1ade: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xf7481a595a2f1ae0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xf7481a595a2f1ae2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xf7481a595a2f1ae4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xf7481a595a2f1ae6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xf7481a595a2f1ae8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xf7481a595a2f1aea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xf7481a595a2f1aec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xf7481a595a2f1aee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xf7481a595a2f1af0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xf7481a595a2f1af2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xf7481a595a2f1af4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xf7481a595a2f1af6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xf7481a595a2f1af8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xf7481a595a2f1afa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xf7481a595a2f1afc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xf7481a595a2f1afe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xf7481a595a2f1b00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xf7481a595a2f1b02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xf7481a595a2f1b04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xf7481a595a2f1b06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xf7481a595a2f1b08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xf7481a595a2f1b0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xf7481a595a2f1b0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xf7481a595a2f1b0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xf7481a595a2f1b10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xf7481a595a2f1b12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xf7481a595a2f1b14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xf7481a595a2f1b16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xf7481a595a2f1b18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xf7481a595a2f1b1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xf7481a595a2f1b1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xf7481a595a2f1b1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xf7481a595a2f1b20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xf7481a595a2f1b22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xf7481a595a2f1b24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xf7481a595a2f1b26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xf7481a595a2f1b28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;
```
