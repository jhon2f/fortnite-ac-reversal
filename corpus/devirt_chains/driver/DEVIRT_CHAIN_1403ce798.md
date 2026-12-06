# Devirtualized pseudocode — chain driver_1403ce798

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce798` |
| seed | `0x13ec7a1a4782257d` |
| insns_emulated | `3451` |
| expected_insns | `872` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bcd00` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 6078 |
| stmts after lifting | 2138 |
| constant-only writes before fold | 1105 |
| constant-only writes after fold  | 1105 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 548 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bcd02
```

## CSE common sub-expressions

```
    t1 = (v4224 ^ v4220)
    t2 = (v4226 * v4220)
    t3 = (v4237 >> 0x3c)
    t4 = (v4246 >> 0x20)
    t5 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
    t6 = (v4264 ^ v4262)
    t7 = (v4268 * v4262)
    t8 = (v4279 >> 0x3c)
    t9 = (v4288 >> 0x20)
   t10 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t11 = (v4255 ^ v4233)
   t12 = (v4304 * v4220)
   t13 = (v4297 ^ v4275)
   t14 = (v4315 * v4262)
   t15 = (v4311 ^ v4322)
   t16 = (v4333 + v4326)
   t17 = (v4345 ^ v4343)
   t18 = (v4347 * v4343)
   t19 = (v4358 >> 0x3c)
   t20 = (v4367 >> 0x20)
   t21 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
   t22 = (v4376 ^ v4354)
   t23 = (v4383 * v4343)
   t24 = (v4390 ^ v4322)
   t25 = (v4401 ^ v4394)
   t26 = (v4412 ^ v4410)
   t27 = (v4414 * v4410)
   t28 = (v4425 >> 0x3c)
   t29 = (v4434 >> 0x20)
   t30 = (v4436 >> (zext<64>(extract<7:0>(v4427)) & 0x3f))
   t31 = (v4443 ^ v4421)
   t32 = (v4450 * v4410)
   t33 = (v4457 ^ v4322)
   t34 = (v4468 ^ v4461)
   t35 = (v4470 | v4403)
   t36 = concat(0x0, ((v4489 == 1) ? 0x1 : 0x0))
   t37 = (v4495 ^ v4493)
   t38 = (v4497 * v4493)
   t39 = (v4508 >> 0x3c)
   t40 = (v4517 >> 0x20)
   t41 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t42 = (v4526 ^ v4504)
   t43 = (v4533 * v4493)
   t44 = (v4540 ^ v4322)
   t45 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4565)
   t47 = (v4335 * v4573)
   t48 = (v4882 - v4856)
   t49 = (v4892 + v4856)
   t50 = (v5013 - v5005)
   t51 = (v5023 + v5015)
   t52 = (v5047 ^ v5045)
   t53 = (v5049 * v5045)
   t54 = (v5060 >> 0x3c)
   t55 = (v5069 >> 0x20)
   t56 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t57 = (v5087 ^ v5085)
   t58 = (v5089 * v5085)
   t59 = (v5100 >> 0x3c)
   t60 = (v5109 >> 0x20)
   t61 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
   t62 = (v5078 ^ v5056)
   t63 = (v5125 * v5045)
   t64 = (v5118 ^ v5096)
   t65 = (v5136 * v5085)
   t66 = (v5132 ^ v5143)
   t67 = (v5154 ^ v5147)
   t68 = (v5167 ^ v5163)
   t69 = (v5169 * v5163)
   t70 = (v5180 >> 0x3c)
   t71 = (v5189 >> 0x20)
   t72 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
   t73 = (v5198 ^ v5176)
   t74 = (v5205 * v5163)
   t75 = (v5212 ^ v5143)
   t76 = (v5223 ^ v5216)
   t77 = (v5256 - v5037)
   t78 = (v5225 | v5156)
   t79 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
   t80 = (v5294 ^ v5292)
   t81 = (v5296 * v5292)
   t82 = (v5307 >> 0x3c)
   t83 = (v5316 >> 0x20)
   t84 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t85 = (v5325 ^ v5303)
   t86 = (v5332 * v5292)
   t87 = concat(0x0, (((v5288 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v5339 ^ v5143)
   t89 = concat(0x0, ((v5365 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5372)
   t91 = zext<?>(v5375)
   t92 = (v5398 ^ v5396)
   t93 = (v5400 * v5396)
   t94 = (v5411 >> 0x3c)
   t95 = (v5420 >> 0x20)
   t96 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
   t97 = (v5429 ^ v5407)
   t98 = (v5436 * v5396)
   t99 = (v5443 ^ v5143)
  t100 = (v5465 - v5037)
  t101 = (v5467 - v5279)
  t102 = (v5483 + v5475)
  t103 = (v5497 ^ v5493)
  t104 = (v5499 * v5493)
  t105 = (v5510 >> 0x3c)
  t106 = (v5519 >> 0x20)
  t107 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t108 = (v5528 ^ v5506)
  t109 = (v5544 ^ v5542)
  t110 = (v5546 * v5542)
  t111 = (v5557 >> 0x3c)
  t112 = (v5566 >> 0x20)
  t113 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t114 = (v5535 * v5493)
  t115 = (v5575 ^ v5553)
  t116 = (v5586 * v5542)
  t117 = (v5485 * v5383)
  t118 = (v5279 + v5597)
  t119 = (v5612 + v5037)
  t120 = (v5622 - v5614)
  t121 = (v5582 ^ v5593)
  t122 = concat(0xc397a8ba0a4b89, ((v5664 == 1) ? 0x1 : 0x0))
  t123 = (v5674 ^ v5672)
  t124 = (v5676 * v5672)
  t125 = (v5687 >> 0x3c)
  t126 = (v5696 >> 0x20)
  t127 = (v5698 >> (zext<64>(extract<7:0>(v5689)) & 0x3f))
  t128 = (v5705 ^ v5683)
  t129 = (v5712 * v5672)
  t130 = (v5719 ^ v5593)
  t131 = concat(0x0, ((v5745 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5749)
  t133 = (v5761 ^ v5759)
  t134 = (v5763 * v5759)
  t135 = (v5774 >> 0x3c)
  t136 = (v5783 >> 0x20)
  t137 = (v5785 >> (zext<64>(extract<7:0>(v5776)) & 0x3f))
  t138 = (v5792 ^ v5770)
  t139 = (v5799 * v5759)
  t140 = zext<?>(v5810)
  t141 = concat(extract<63:8>(v5811), (((v5664 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v5811), 0x0)
  t143 = (v5806 ^ v5593)
  t144 = concat(0x0, ((v5849 == 1) ? 0x1 : 0x0))
  t145 = (v5495 ^ v5853)
  t146 = (v5855 * v5853)
  t147 = (v5866 >> 0x3c)
  t148 = (v5877 >> 0x20)
  t149 = (v5879 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
  t150 = (v5886 ^ v5868)
  t151 = (v5910 * v5853)
  t152 = (v5917 ^ v5593)
  t153 = (v5928 - v5037)
  t154 = (v5930 - v5279)
  t155 = (v5938 - v5597)
  t156 = (v5962 + v5954)
  t157 = (v5614 + v3137)
  t158 = (v5988 + v5980)
  t159 = (v6047 - v6049)
  t160 = (v6074 - v6049)
  t161 = (v6070 + v6049)
  t162 = (v6076 - v6070)
  t163 = (v6051 - v6070)
  t164 = (v6104 | v5266)
  t165 = (v6086 * v6106)
  t166 = (v6084 + v6113)
  t167 = (v6094 - v6113)
  t168 = (v6190 - v6192)
  t169 = (v6206 - v6192)
  t170 = (v6192 + v6202)
  t171 = (v6208 - v6202)
  t172 = (v6232 - v6216)
  t173 = (v6234 * v6106)
  t174 = (v6216 + v6242)
  t175 = (v6224 - v6242)
  t176 = (v6289 - v6296)
  t177 = (v6306 + v6298)
  t178 = (v6320 - v6296)
  t179 = (v6296 + v6316)
  t180 = (v6322 - v6316)
  t181 = (v6180 - v6188)
  t182 = (v6346 - v6330)
  t183 = (v6368 * v6106)
  t184 = (v6330 + v6376)
  t185 = (v6338 - v6376)
  t186 = concat(extract<63:8>(v6376), 0x0)
  t187 = concat(extract<63:8>(v6188), 0x1)
  t188 = concat(extract<63:8>(v6188), 0x0)
  t189 = zext<?>(v6458)
  t190 = (v6475 * v6463)
  t191 = (v6486 - v6482)
  t192 = (v6482 + v3099)
  t193 = concat(0x0, (((v5849 == 1) ? 0x1 : 0x0) & ((v5664 == 1) ? 0x1 : 0x0)))
  t194 = zext<?>(v6611)
  t195 = zext<?>(v6632)
  t196 = (v6647 * v6568)
  t197 = extract<127:64>((zext<?>(v6647) * 0x98a7789ac1efbec2))
  t198 = (v6658 + v3401)
  t199 = ((v6663 + v3420) + zext<?>(v6673))
  t200 = (v6711 - v6718)
  t201 = (v6728 + v6720)
  t202 = (v6738 + v6718)
  t203 = (v6045 - v6742)
  t204 = (v6750 * v6106)
  t205 = (v6764 - v6742)
  t206 = (v6742 + v6758)
  t207 = (v6771 - v6758)
  t208 = (v6795 + v6787)
  t209 = (v6854 + v6846)
  t210 = (v6856 * v6102)
  t211 = (v6870 - v6864)
  t212 = (v6886 + v6878)
  t213 = (v6896 + v6864)
  t214 = (v6912 + v6904)
  t215 = (v6947 * v6949)
  t216 = (v6955 * v6949)
  t217 = (v6961 + v6957)
  t218 = (v6957 - v6971)
  t219 = (v6983 + v6975)
  t220 = (v7005 + v6997)
  t221 = (v6997 - v7015)
  t222 = (v7027 * v6868)
  t223 = (v7019 - v7029)
  t224 = (v7041 + v7033)
  t225 = (v7063 + v7055)
  t226 = (v6951 + v3178)
  t227 = (v7077 + v6971)
  t228 = (v7093 + v7015)
  t229 = (v7101 + v7029)
  t230 = (v7133 + v7125)
  t231 = (v7135 + v6024)
  t232 = zext<?>(v7233)
  t233 = (v7209 << 0x2)
  t234 = (v7366 | v7179)
  t235 = (v7382 * v7380)
  t236 = (v7388 >> 0x20)
  t237 = (v7397 >> 0x3c)
  t238 = (v7390 >> (zext<64>(extract<7:0>(v7399)) & 0x3f))
  t239 = (v7406 ^ v7384)
  t240 = (v7413 * v7380)
  t241 = (v7420 ^ v7373)
  t242 = zext<?>(v7433)
  t243 = zext<?>(v7448)
  t244 = zext<?>(v7460)
  t245 = zext<?>(v7475)
  t246 = zext<?>(v7519)
  t247 = (v7535 * v7424)
  t248 = (v7373 ^ v7541)
  t249 = (v7543 ^ v7537)
  t250 = (v7557 * v7424)
  t251 = (v7563 - v7559)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v3150)
  t337 = extract<55:48>(v3150)
  t338 = extract<47:40>(v3150)
  t339 = extract<39:32>(v3150)
  t340 = extract<31:24>(v3150)
  t341 = extract<23:16>(v3150)
  t342 = extract<15:8>(v3150)
  t343 = extract<63:56>(v3163)
  t344 = extract<55:48>(v3163)
  t345 = extract<47:40>(v3163)
  t346 = extract<39:32>(v3163)
  t347 = extract<31:24>(v3163)
  t348 = extract<23:16>(v3163)
  t349 = extract<15:8>(v3163)
  t350 = extract<63:56>(v3191)
  t351 = extract<55:48>(v3191)
  t352 = extract<47:40>(v3191)
  t353 = extract<39:32>(v3191)
  t354 = extract<31:24>(v3191)
  t355 = extract<23:16>(v3191)
  t356 = extract<15:8>(v3191)
  t357 = extract<63:56>(v3206)
  t358 = extract<55:48>(v3206)
  t359 = extract<47:40>(v3206)
  t360 = extract<39:32>(v3206)
  t361 = extract<31:24>(v3206)
  t362 = extract<23:16>(v3206)
  t363 = extract<15:8>(v3206)
  t364 = extract<63:56>(v3219)
  t365 = extract<55:48>(v3219)
  t366 = extract<47:40>(v3219)
  t367 = extract<39:32>(v3219)
  t368 = extract<31:24>(v3219)
  t369 = extract<23:16>(v3219)
  t370 = extract<15:8>(v3219)
  t371 = extract<63:56>(v3232)
  t372 = extract<55:48>(v3232)
  t373 = extract<47:40>(v3232)
  t374 = extract<39:32>(v3232)
  t375 = extract<31:24>(v3232)
  t376 = extract<23:16>(v3232)
  t377 = extract<15:8>(v3232)
  t378 = extract<63:56>(v3245)
  t379 = extract<55:48>(v3245)
  t380 = extract<47:40>(v3245)
  t381 = extract<39:32>(v3245)
  t382 = extract<31:24>(v3245)
  t383 = extract<23:16>(v3245)
  t384 = extract<15:8>(v3245)
  t385 = extract<63:56>(v3258)
  t386 = extract<55:48>(v3258)
  t387 = extract<47:40>(v3258)
  t388 = extract<39:32>(v3258)
  t389 = extract<31:24>(v3258)
  t390 = extract<23:16>(v3258)
  t391 = extract<15:8>(v3258)
  t392 = extract<63:56>(v3297)
  t393 = extract<55:48>(v3297)
  t394 = extract<47:40>(v3297)
  t395 = extract<39:32>(v3297)
  t396 = extract<31:24>(v3297)
  t397 = extract<23:16>(v3297)
  t398 = extract<15:8>(v3297)
  t399 = (v4544 - v4551)
  t400 = (extract<31:0>(v4563) & extract<31:0>(v4491))
  t401 = extract<63:56>(v4566)
  t402 = extract<55:48>(v4566)
  t403 = extract<47:40>(v4566)
  t404 = extract<39:32>(v4566)
  t405 = extract<31:24>(v4565)
  t406 = extract<23:16>(v4565)
  t407 = extract<15:8>(v4565)
  t408 = (v5350 - v5357)
  t409 = (((v5288 == 1) ? 0x1 : 0x0) & 0x1)
  t410 = zext<?>(v5371)
  t411 = (extract<31:0>(v5369) & v5372)
  t412 = extract<63:56>(v5376)
  t413 = extract<55:48>(v5376)
  t414 = extract<47:40>(v5376)
  t415 = extract<39:32>(v5376)
  t416 = extract<31:24>(v5375)
  t417 = extract<23:16>(v5375)
  t418 = extract<15:8>(v5375)
  t419 = extract<63:56>(v5447)
  t420 = extract<55:48>(v5447)
  t421 = extract<47:40>(v5447)
  t422 = extract<39:32>(v5447)
  t423 = extract<31:24>(v5447)
  t424 = extract<23:16>(v5447)
  t425 = extract<15:8>(v5447)
  t426 = (v5649 - v5656)
  t427 = ((v5664 == 1) ? 0x1 : 0x0)
  t428 = (v5723 - v5730)
  t429 = extract<31:0>(v5747)
  t430 = ((v5745 == 1) ? 0x1 : 0x0)
  t431 = extract<31:0>(v5666)
  t432 = (v5827 - v5834)
  t433 = extract<63:56>(v6024)
  t434 = extract<55:48>(v6024)
  t435 = extract<47:40>(v6024)
  t436 = extract<39:32>(v6024)
  t437 = extract<31:24>(v6024)
  t438 = extract<23:16>(v6024)
  t439 = extract<15:8>(v6024)
  t440 = extract<63:56>(v6032)
  t441 = extract<55:48>(v6032)
  t442 = extract<47:40>(v6032)
  t443 = extract<39:32>(v6032)
  t444 = extract<31:24>(v6032)
  t445 = extract<23:16>(v6032)
  t446 = extract<15:8>(v6032)
  t447 = extract<63:56>(v6146)
  t448 = extract<55:48>(v6146)
  t449 = extract<47:40>(v6146)
  t450 = extract<39:32>(v6146)
  t451 = extract<31:24>(v6146)
  t452 = extract<23:16>(v6146)
  t453 = extract<15:8>(v6146)
  t454 = extract<63:56>(v6266)
  t455 = extract<55:48>(v6266)
  t456 = extract<47:40>(v6266)
  t457 = extract<39:32>(v6266)
  t458 = extract<31:24>(v6266)
  t459 = extract<23:16>(v6266)
  t460 = extract<15:8>(v6266)
  t461 = extract<63:56>(v6400)
  t462 = extract<55:48>(v6400)
  t463 = extract<47:40>(v6400)
  t464 = extract<39:32>(v6400)
  t465 = extract<31:24>(v6400)
  t466 = extract<23:16>(v6400)
  t467 = extract<15:8>(v6400)
  t468 = extract<31:0>(v6451)
  t469 = extract<63:56>(v6514)
  t470 = extract<55:48>(v6514)
  t471 = extract<47:40>(v6514)
  t472 = extract<39:32>(v6514)
  t473 = extract<31:24>(v6514)
  t474 = extract<23:16>(v6514)
  t475 = extract<15:8>(v6514)
  t476 = extract<63:56>(v6360)
  t477 = extract<55:48>(v6360)
  t478 = extract<47:40>(v6360)
  t479 = extract<39:32>(v6360)
  t480 = extract<31:24>(v6360)
  t481 = extract<23:16>(v6360)
  t482 = extract<15:8>(v6360)
  t483 = (0x1 | v5375)
  t484 = extract<63:56>(v6679)
  t485 = extract<55:48>(v6679)
  t486 = extract<47:40>(v6679)
  t487 = extract<39:32>(v6679)
  t488 = extract<31:24>(v6679)
  t489 = extract<23:16>(v6679)
  t490 = extract<15:8>(v6679)
  t491 = extract<63:56>(v6671)
  t492 = extract<55:48>(v6671)
  t493 = extract<47:40>(v6671)
  t494 = extract<39:32>(v6671)
  t495 = extract<31:24>(v6671)
  t496 = extract<23:16>(v6671)
  t497 = extract<15:8>(v6671)
  t498 = extract<63:56>(v6809)
  t499 = extract<55:48>(v6809)
  t500 = extract<47:40>(v6809)
  t501 = extract<39:32>(v6809)
  t502 = extract<31:24>(v6809)
  t503 = extract<23:16>(v6809)
  t504 = extract<15:8>(v6809)
  t505 = extract<63:56>(v6928)
  t506 = extract<55:48>(v6928)
  t507 = extract<47:40>(v6928)
  t508 = extract<39:32>(v6928)
  t509 = extract<31:24>(v6928)
  t510 = extract<23:16>(v6928)
  t511 = extract<15:8>(v6928)
  t512 = concat(v6688, v6689, v6690, v6691, v6692, v6693, v6694, v6695, v6699, v6700, v6701, v6702, v6703, v6704, v6705, v6706)
  t513 = extract<63:56>(v7215)
  t514 = extract<55:48>(v7215)
  t515 = extract<47:40>(v7215)
  t516 = extract<39:32>(v7215)
  t517 = extract<31:24>(v7215)
  t518 = extract<23:16>(v7215)
  t519 = extract<15:8>(v7215)
  t520 = extract<63:56>(v7191)
  t521 = extract<55:48>(v7191)
  t522 = extract<47:40>(v7191)
  t523 = extract<39:32>(v7191)
  t524 = extract<31:24>(v7191)
  t525 = extract<23:16>(v7191)
  t526 = extract<15:8>(v7191)
  t527 = extract<63:56>(v7213)
  t528 = extract<55:48>(v7213)
  t529 = extract<47:40>(v7213)
  t530 = extract<39:32>(v7213)
  t531 = extract<31:24>(v7213)
  t532 = extract<23:16>(v7213)
  t533 = extract<15:8>(v7213)
  t534 = extract<63:56>(v7199)
  t535 = extract<55:48>(v7199)
  t536 = extract<47:40>(v7199)
  t537 = extract<39:32>(v7199)
  t538 = extract<31:24>(v7199)
  t539 = extract<23:16>(v7199)
  t540 = extract<15:8>(v7199)
  t541 = extract<63:56>(v7231)
  t542 = extract<55:48>(v7231)
  t543 = extract<47:40>(v7231)
  t544 = extract<39:32>(v7231)
  t545 = extract<31:24>(v7231)
  t546 = extract<23:16>(v7231)
  t547 = extract<15:8>(v7231)
  t548 = extract<63:56>(v7221)
  t549 = extract<55:48>(v7221)
  t550 = extract<47:40>(v7221)
  t551 = extract<39:32>(v7221)
  t552 = extract<31:24>(v7221)
  t553 = extract<23:16>(v7221)
  t554 = extract<15:8>(v7221)
  t555 = extract<63:56>(v7229)
  t556 = extract<55:48>(v7229)
  t557 = extract<47:40>(v7229)
  t558 = extract<39:32>(v7229)
  t559 = extract<31:24>(v7229)
  t560 = extract<23:16>(v7229)
  t561 = extract<15:8>(v7229)
  t562 = (extract<31:0>(v7424) * 0x3f7e)
  t563 = extract<15:0>(v7433)
  t564 = zext<?>(v7447)
  t565 = (v7448 - 0x9f12)
  t566 = (extract<31:0>(v7424) * 0xffffeb8d)
  t567 = extract<15:0>(v7460)
  t568 = zext<?>(v7474)
  t569 = (v7475 - 0xe37d)
  t570 = zext<?>(v7518)
  t571 = (v7519 - 0xe37d)
  t572 = extract<7:0>(v7559)
  t573 = (0x2 * extract<7:0>(v7559))
  t574 = (0x3 * extract<7:0>(v7559))
  t575 = (0x4 * extract<7:0>(v7559))
  t576 = (0x5 * extract<7:0>(v7559))
  t577 = (0x6 * extract<7:0>(v7559))
  t578 = (0x7 * extract<7:0>(v7559))
  t579 = (0x8 * extract<7:0>(v7559))
  t580 = (0x9 * extract<7:0>(v7559))
  t581 = (0xa * extract<7:0>(v7559))
  t582 = (0xb * extract<7:0>(v7559))
  t583 = (0xc * extract<7:0>(v7559))
  t584 = (0xd * extract<7:0>(v7559))
  t585 = (0xe * extract<7:0>(v7559))
  t586 = (0xf * extract<7:0>(v7559))
  t587 = (0x10 * extract<7:0>(v7559))
  t588 = (0x11 * extract<7:0>(v7559))
  t589 = (0x12 * extract<7:0>(v7559))
  t590 = (0x13 * extract<7:0>(v7559))
  t591 = (0x14 * extract<7:0>(v7559))
  t592 = (0x15 * extract<7:0>(v7559))
  t593 = (0x16 * extract<7:0>(v7559))
  t594 = (0x17 * extract<7:0>(v7559))
  t595 = (0x18 * extract<7:0>(v7559))
  t596 = (0x19 * extract<7:0>(v7559))
  t597 = (0x1a * extract<7:0>(v7559))
  t598 = (0x1b * extract<7:0>(v7559))
  t599 = (0x1c * extract<7:0>(v7559))
  t600 = (0x1d * extract<7:0>(v7559))
  t601 = (0x1e * extract<7:0>(v7559))
  t602 = (0x1f * extract<7:0>(v7559))
  t603 = (0x20 * extract<7:0>(v7559))
  t604 = (0x21 * extract<7:0>(v7559))
  t605 = (0x22 * extract<7:0>(v7559))
  t606 = (0x23 * extract<7:0>(v7559))
  t607 = (0x24 * extract<7:0>(v7559))
  t608 = (0x25 * extract<7:0>(v7559))
  t609 = (0x26 * extract<7:0>(v7559))
  t610 = (0x27 * extract<7:0>(v7559))
  t611 = (0x28 * extract<7:0>(v7559))
  t612 = (0x29 * extract<7:0>(v7559))
  t613 = (0x2a * extract<7:0>(v7559))
  t614 = (0x2b * extract<7:0>(v7559))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14183438e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d2a8db: mov rbp, rsp
    rbp = v2770;

    // 0x141d2a8e5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d2a8ed: mov r10, r12
    r10 = v2673;

    // 0x141d2a8f0: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141d2a90c: mov rcx, rdx
    rcx = v2807;

    // 0x141d2a90f: mov r13, rdx
    r13 = v2807;

    // 0x141d2a915: mov rdx, rcx
    rdx = v2813;

    // 0x141d2a971: imul rsi, rdx
    rsi = v2833;

    // 0x141d2a989: mov r11, r9
    r11 = v2947;

    // 0x141d2a9ba: add rdi, r9
    rdi = v3009;

    // 0x141d2a9e4: mov r9, r8
    r9 = v3034;

    // 0x141d2aa13: add r8, rsi
    r8 = v3099;

    // 0x141d2aa1d: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x141d2aa24: mov rsi, qword ptr [r10 + 8]
    rsi = v2048;

    // 0x141d2aa2f: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x141d2aa3e: mov r11, qword ptr [r10 + 0xc0]
    r11 = v2390;

    // 0x141d2aa4c: mov r9, qword ptr [r10 + 0xe8]
    r9 = v2051;

    // 0x141d2aa5a: mov r15, qword ptr [r10 + 0xf0]
    r15 = v2406;

    // 0x141d2aa61: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x141d2aa6f: mov r9, qword ptr [r10 + 0x100]
    r9 = v2055;

    // 0x141d2aa7d: mov r9, qword ptr [r10 + 0x120]
    r9 = v2057;

    // 0x141d2aa8b: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x141d2aa96: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x141d2aabd: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x141d2aae6: mov r8, rcx
    r8 = v2813;

    // 0x141d2aaf9: imul r9, rdx
    r9 = v3344;

    // 0x141d2ab64: mov r8, rcx
    r8 = v2813;

    // 0x141d2ab77: imul r9, rdx
    r9 = v3487;

    // 0x141d2abab: mov r8, rcx
    r8 = v2813;

    // 0x141d2abbe: imul r9, rdx
    r9 = v3562;

    // 0x141d2ac02: imul r8, rdx
    r8 = v3635;

    // 0x141d2ac29: mov rcx, r13
    rcx = v2811;

    // 0x141d2ac2f: imul rcx, rdx
    rcx = v3691;

    // 0x141d2ac57: imul rdx, r14
    rdx = v3732;

    // 0x141d2ac91: mov r10, qword ptr [rbp - 0x48]
    r10 = v2858;

    // 0x141d2ac95: imul rsi, r10
    rsi = v3771;

    // 0x141d2acb0: mov r13, rax
    r13 = v3847;

    // 0x141d2acc6: mov rsi, r15
    rsi = v3204;

    // 0x141d2acd7: mov rax, rsi
    rax = v3884;

    // 0x141d2acdd: mov rcx, rax
    rcx = v3895;

    // 0x141d2acff: mov rax, r15
    rax = v3204;

    // 0x141d2ad0f: mov r14, r15
    r14 = v3204;

    // 0x141d2ad22: mov r15, qword ptr [rbp - 0x30]
    r15 = v2949;

    // 0x141d2ad31: imul r8, r10
    r8 = v3904;

    // 0x141d2ad35: mov r13, r10
    r13 = v3812;

    // 0x141d2ad38: add rax, rcx
    rax = v3900;

    // 0x141d2ad47: mov r10, rax
    r10 = v3992;

    // 0x141d2ad4d: add r10, r10
    r10 = v4012;

    // 0x141d2ad50: lea rcx, [rax + r9]
    rcx = v4008;

    // 0x141d2ad54: mov r11, rcx
    r11 = v4027;

    // 0x141d2ad57: sub rcx, r10
    rcx = v4027;

    // 0x141d2ad5d: mov r10, rax
    r10 = v3992;

    // 0x141d2ada9: mov rbx, r15
    rbx = v3969;

    // 0x141d2adac: add r10, r8
    r10 = v3986;

    // 0x141d2adc3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3245;

    // 0x141d2adc7: mov rdi, rdx
    rdi = v4222;

    // 0x141d2adca: xor rdi, rax
    rdi = t1;

    // 0x141d2adcd: imul rdi, rax
    rdi = t2;

    // 0x141d2add1: mov rcx, rdi
    rcx = v4233;

    // 0x141d2add4: shr rcx, 0x3c
    rcx = t3;

    // 0x141d2add8: mov rsi, rdi
    rsi = v4233;

    // 0x141d2addb: shr rsi, 0x20
    rsi = t4;

    // 0x141d2addf: shr rsi, cl
    rsi = t5;

    // 0x141d2adec: mov r9, rdx
    r9 = v4222;

    // 0x141d2adef: mov r15, rdx
    r15 = v4222;

    // 0x141d2adf2: xor r9, r8
    r9 = t6;

    // 0x141d2adf5: imul r9, r8
    r9 = t7;

    // 0x141d2adf9: mov rcx, r9
    rcx = v4275;

    // 0x141d2adfc: shr rcx, 0x3c
    rcx = t8;

    // 0x141d2ae00: mov rdx, r9
    rdx = v4275;

    // 0x141d2ae03: shr rdx, 0x20
    rdx = t9;

    // 0x141d2ae07: shr rdx, cl
    rdx = t10;

    // 0x141d2ae0a: xor rsi, rdi
    rsi = t11;

    // 0x141d2ae0d: imul rsi, rax
    rsi = t12;

    // 0x141d2ae11: xor rdx, r9
    rdx = t13;

    // 0x141d2ae14: imul rdx, r8
    rdx = t14;

    // 0x141d2ae18: xor rsi, rdx
    rsi = t15;

    // 0x141d2ae25: add rax, rsi
    rax = t16;

    // 0x141d2ae32: mov rdi, r15
    rdi = v4266;

    // 0x141d2ae35: xor rdi, rsi
    rdi = t17;

    // 0x141d2ae38: imul rdi, rsi
    rdi = t18;

    // 0x141d2ae3c: mov rcx, rdi
    rcx = v4354;

    // 0x141d2ae3f: shr rcx, 0x3c
    rcx = t19;

    // 0x141d2ae43: mov r8, rdi
    r8 = v4354;

    // 0x141d2ae46: shr r8, 0x20
    r8 = t20;

    // 0x141d2ae4a: shr r8, cl
    r8 = t21;

    // 0x141d2ae4d: xor r8, rdi
    r8 = t22;

    // 0x141d2ae50: imul r8, rsi
    r8 = t23;

    // 0x141d2ae54: xor r8, rdx
    r8 = t24;

    // 0x141d2ae61: xor rdi, r8
    rdi = t25;

    // 0x141d2ae6e: mov r8, r15
    r8 = v4266;

    // 0x141d2ae71: xor r8, rsi
    r8 = t26;

    // 0x141d2ae74: imul r8, rsi
    r8 = t27;

    // 0x141d2ae78: mov rcx, r8
    rcx = v4421;

    // 0x141d2ae7b: shr rcx, 0x3c
    rcx = t28;

    // 0x141d2ae7f: mov r9, r8
    r9 = v4421;

    // 0x141d2ae82: shr r9, 0x20
    r9 = t29;

    // 0x141d2ae86: shr r9, cl
    r9 = t30;

    // 0x141d2ae89: xor r9, r8
    r9 = t31;

    // 0x141d2ae8c: imul r9, rsi
    r9 = t32;

    // 0x141d2ae90: xor r9, rdx
    r9 = t33;

    // 0x141d2ae9d: xor rcx, r9
    rcx = t34;

    // 0x141d2aea2: or rcx, rdi
    rcx = t35;

    // 0x141d2aea5: sete sil
    rsi = t36;

    // 0x141d2aeb3: mov r8, r15
    r8 = v4266;

    // 0x141d2aeb6: xor r8, rdi
    r8 = t37;

    // 0x141d2aeb9: imul r8, rdi
    r8 = t38;

    // 0x141d2aebd: mov rcx, r8
    rcx = v4504;

    // 0x141d2aec0: shr rcx, 0x3c
    rcx = t39;

    // 0x141d2aec4: mov r9, r8
    r9 = v4504;

    // 0x141d2aec7: shr r9, 0x20
    r9 = t40;

    // 0x141d2aecb: shr r9, cl
    r9 = t41;

    // 0x141d2aece: xor r9, r8
    r9 = t42;

    // 0x141d2aed1: imul r9, rdi
    r9 = t43;

    // 0x141d2aed5: xor r9, rdx
    r9 = t44;

    // 0x141d2aeea: sete cl
    rcx = t45;

    // 0x141d2aeed: and ecx, esi
    rcx = t46;

    // 0x141d2aeef: mov r11, rcx
    r11 = v4566;

    // 0x141d2af03: mov rdi, r14
    rdi = v3952;

    // 0x141d2af06: xor rdi, rsi
    rdi = v4586;

    // 0x141d2af0d: mov rcx, rdi
    rcx = v4597;

    // 0x141d2af14: mov rdx, rdi
    rdx = v4597;

    // 0x141d2af28: mov r9, r14
    r9 = v3952;

    // 0x141d2af2b: xor r9, r8
    r9 = v4626;

    // 0x141d2af32: mov rcx, r9
    rcx = v4637;

    // 0x141d2af39: mov r10, r9
    r10 = v4637;

    // 0x141d2af6b: mov r8, r14
    r8 = v3952;

    // 0x141d2af6e: xor r8, rdi
    r8 = v4704;

    // 0x141d2af75: mov rcx, r8
    rcx = v4715;

    // 0x141d2af7c: mov r9, r8
    r9 = v4715;

    // 0x141d2afa7: mov r9, r14
    r9 = v3952;

    // 0x141d2afae: xor r9, r8
    r9 = v4771;

    // 0x141d2afb5: mov rcx, r9
    rcx = v4793;

    // 0x141d2afbc: mov r10, r9
    r10 = v4793;

    // 0x141d2afe0: imul rax, r11
    rax = t47;

    // 0x141d2afe7: mov r10, qword ptr [rbp - 0x10]
    r10 = v2888;

    // 0x141d2affc: sub rsi, rax
    rsi = t48;

    // 0x141d2afff: imul rsi, r8
    rsi = v4884;

    // 0x141d2b00d: mov r9, r8
    r9 = v4910;

    // 0x141d2b01e: mov r8, r14
    r8 = v3952;

    // 0x141d2b021: xor r8, rdi
    r8 = v4918;

    // 0x141d2b028: mov rcx, r8
    rcx = v4929;

    // 0x141d2b02f: mov r11, r8
    r11 = v4929;

    // 0x141d2b051: add rsi, rax
    rsi = t49;

    // 0x141d2b054: mov rax, r11
    rax = v4987;

    // 0x141d2b057: sub rax, rsi
    rax = t50;

    // 0x141d2b064: add r14, rax
    r14 = t51;

    // 0x141d2b06b: add r14, rsi
    r14 = v5005;

    // 0x141d2b078: mov rdi, r15
    rdi = v4266;

    // 0x141d2b07b: xor rdi, rsi
    rdi = t52;

    // 0x141d2b07e: imul rdi, rsi
    rdi = t53;

    // 0x141d2b082: mov rcx, rdi
    rcx = v5056;

    // 0x141d2b085: shr rcx, 0x3c
    rcx = t54;

    // 0x141d2b089: mov rdx, rdi
    rdx = v5056;

    // 0x141d2b08c: shr rdx, 0x20
    rdx = t55;

    // 0x141d2b090: shr rdx, cl
    rdx = t56;

    // 0x141d2b09d: mov r10, r15
    r10 = v4266;

    // 0x141d2b0a0: xor r10, r9
    r10 = t57;

    // 0x141d2b0a3: imul r10, r9
    r10 = t58;

    // 0x141d2b0a7: mov rcx, r10
    rcx = v5096;

    // 0x141d2b0aa: shr rcx, 0x3c
    rcx = t59;

    // 0x141d2b0ae: mov rax, r10
    rax = v5096;

    // 0x141d2b0b1: shr rax, 0x20
    rax = t60;

    // 0x141d2b0b5: shr rax, cl
    rax = t61;

    // 0x141d2b0b8: xor rdx, rdi
    rdx = t62;

    // 0x141d2b0bb: imul rdx, rsi
    rdx = t63;

    // 0x141d2b0bf: xor rax, r10
    rax = t64;

    // 0x141d2b0c2: imul rax, r9
    rax = t65;

    // 0x141d2b0c6: xor rdx, rax
    rdx = t66;

    // 0x141d2b0d3: xor rsi, rdx
    rsi = t67;

    // 0x141d2b0e0: mov r10, r15
    r10 = v4266;

    // 0x141d2b0e3: mov rdi, r15
    rdi = v4266;

    // 0x141d2b0e6: xor rdi, rdx
    rdi = t68;

    // 0x141d2b0e9: imul rdi, rdx
    rdi = t69;

    // 0x141d2b0ed: mov rcx, rdi
    rcx = v5176;

    // 0x141d2b0f0: shr rcx, 0x3c
    rcx = t70;

    // 0x141d2b0f4: mov r9, rdi
    r9 = v5176;

    // 0x141d2b0f7: shr r9, 0x20
    r9 = t71;

    // 0x141d2b0fb: shr r9, cl
    r9 = t72;

    // 0x141d2b0fe: xor r9, rdi
    r9 = t73;

    // 0x141d2b101: imul r9, rdx
    r9 = t74;

    // 0x141d2b105: xor r9, rax
    r9 = t75;

    // 0x141d2b112: xor rcx, r9
    rcx = t76;

    // 0x141d2b118: mov r15, r12
    r15 = v2796;

    // 0x141d2b11f: mov r8, r13
    r8 = v3990;

    // 0x141d2b12f: sub r12, r14
    r12 = t77;

    // 0x141d2b139: imul r12, rdx
    r12 = v5258;

    // 0x141d2b13d: or rcx, rsi
    rcx = t78;

    // 0x141d2b140: sete dl
    rdx = t79;

    // 0x141d2b14d: mov rdi, r10
    rdi = v5165;

    // 0x141d2b150: xor rdi, rsi
    rdi = t80;

    // 0x141d2b153: imul rdi, rsi
    rdi = t81;

    // 0x141d2b157: mov rcx, rdi
    rcx = v5303;

    // 0x141d2b15a: shr rcx, 0x3c
    rcx = t82;

    // 0x141d2b15e: mov r9, rdi
    r9 = v5303;

    // 0x141d2b161: shr r9, 0x20
    r9 = t83;

    // 0x141d2b165: shr r9, cl
    r9 = t84;

    // 0x141d2b168: xor r9, rdi
    r9 = t85;

    // 0x141d2b16b: imul r9, rsi
    r9 = t86;

    // 0x141d2b16f: and dl, r8b
    rdx = t87;

    // 0x141d2b172: xor r9, rax
    r9 = t88;

    // 0x141d2b187: sete sil
    rsi = t89;

    // 0x141d2b18b: movzx ecx, dl
    rcx = t90;

    // 0x141d2b18e: and esi, ecx
    rsi = t91;

    // 0x141d2b190: mov r8, rsi
    r8 = v5376;

    // 0x141d2b1a1: mov rsi, r10
    rsi = v5165;

    // 0x141d2b1a4: xor rsi, rdx
    rsi = t92;

    // 0x141d2b1a7: imul rsi, rdx
    rsi = t93;

    // 0x141d2b1ab: mov rcx, rsi
    rcx = v5407;

    // 0x141d2b1ae: shr rcx, 0x3c
    rcx = t94;

    // 0x141d2b1b2: mov rdi, rsi
    rdi = v5407;

    // 0x141d2b1b5: shr rdi, 0x20
    rdi = t95;

    // 0x141d2b1b9: shr rdi, cl
    rdi = t96;

    // 0x141d2b1bc: xor rdi, rsi
    rdi = t97;

    // 0x141d2b1bf: imul rdi, rdx
    rdi = t98;

    // 0x141d2b1c3: xor rdi, rax
    rdi = t99;

    // 0x141d2b1ca: mov rax, rdi
    rax = v5447;

    // 0x141d2b1cd: sub rax, r14
    rax = t100;

    // 0x141d2b1d0: sub rax, r12
    rax = t101;

    // 0x141d2b1dd: add r11, rax
    r11 = t102;

    // 0x141d2b1ea: mov r10, qword ptr [rbp - 0x20]
    r10 = v3258;

    // 0x141d2b1ee: mov rax, r10
    rax = v5495;

    // 0x141d2b1f1: xor rax, rsi
    rax = t103;

    // 0x141d2b1f4: imul rax, rsi
    rax = t104;

    // 0x141d2b1f8: mov rcx, rax
    rcx = v5506;

    // 0x141d2b1fb: shr rcx, 0x3c
    rcx = t105;

    // 0x141d2b1ff: mov rdx, rax
    rdx = v5506;

    // 0x141d2b202: shr rdx, 0x20
    rdx = t106;

    // 0x141d2b206: shr rdx, cl
    rdx = t107;

    // 0x141d2b209: xor rdx, rax
    rdx = t108;

    // 0x141d2b216: mov r9, r10
    r9 = v5495;

    // 0x141d2b219: xor r9, rdi
    r9 = t109;

    // 0x141d2b21c: imul r9, rdi
    r9 = t110;

    // 0x141d2b220: mov rcx, r9
    rcx = v5553;

    // 0x141d2b223: shr rcx, 0x3c
    rcx = t111;

    // 0x141d2b227: mov rax, r9
    rax = v5553;

    // 0x141d2b22a: shr rax, 0x20
    rax = t112;

    // 0x141d2b22e: shr rax, cl
    rax = t113;

    // 0x141d2b231: imul rdx, rsi
    rdx = t114;

    // 0x141d2b235: xor rax, r9
    rax = t115;

    // 0x141d2b238: imul rax, rdi
    rax = t116;

    // 0x141d2b23c: imul r11, r8
    r11 = t117;

    // 0x141d2b243: mov r8, rbx
    r8 = v4191;

    // 0x141d2b249: lea rsi, [r12 + r11]
    rsi = t118;

    // 0x141d2b24d: add rsi, r14
    rsi = t119;

    // 0x141d2b25a: sub rdi, rsi
    rdi = t120;

    // 0x141d2b268: xor rdx, rax
    rdx = t121;

    // 0x141d2b278: sete r15b
    r15 = t122;

    // 0x141d2b28a: mov r9, r10
    r9 = v5495;

    // 0x141d2b28d: xor r9, rdx
    r9 = t123;

    // 0x141d2b290: imul r9, rdx
    r9 = t124;

    // 0x141d2b294: mov rcx, r9
    rcx = v5683;

    // 0x141d2b297: shr rcx, 0x3c
    rcx = t125;

    // 0x141d2b29b: mov rbx, r9
    rbx = v5683;

    // 0x141d2b29e: shr rbx, 0x20
    rbx = t126;

    // 0x141d2b2a2: shr rbx, cl
    rbx = t127;

    // 0x141d2b2a5: xor rbx, r9
    rbx = t128;

    // 0x141d2b2a8: imul rbx, rdx
    rbx = t129;

    // 0x141d2b2ac: xor rbx, rax
    rbx = t130;

    // 0x141d2b2be: sete dl
    rdx = t131;

    // 0x141d2b2c1: mov r13d, edx
    r13 = t132;

    // 0x141d2b2d1: mov r9, r10
    r9 = v5495;

    // 0x141d2b2d4: xor r9, rdx
    r9 = t133;

    // 0x141d2b2d7: imul r9, rdx
    r9 = t134;

    // 0x141d2b2db: mov rcx, r9
    rcx = v5770;

    // 0x141d2b2de: shr rcx, 0x3c
    rcx = t135;

    // 0x141d2b2e2: mov rbx, r9
    rbx = v5770;

    // 0x141d2b2e5: shr rbx, 0x20
    rbx = t136;

    // 0x141d2b2e9: shr rbx, cl
    rbx = t137;

    // 0x141d2b2ec: xor rbx, r9
    rbx = t138;

    // 0x141d2b2ef: imul rbx, rdx
    rbx = t139;

    // 0x141d2b2f3: mov edx, r15d
    rdx = t140;

    // 0x141d2b2f6: and dl, r13b
    rdx = t141;

    // 0x141d2b2f9: and dl, r8b
    rdx = t142;

    // 0x141d2b2fc: xor rbx, rax
    rbx = t143;

    // 0x141d2b30f: sete r15b
    r15 = t144;

    // 0x141d2b31d: xor r10, r8
    r10 = t145;

    // 0x141d2b320: imul r10, r8
    r10 = t146;

    // 0x141d2b324: mov rcx, r10
    rcx = v5862;

    // 0x141d2b327: mov rbx, r10
    rbx = v5862;

    // 0x141d2b32a: shr rcx, 0x3c
    rcx = t147;

    // 0x141d2b32e: mov r9, r10
    r9 = v5862;

    // 0x141d2b331: shr r9, 0x20
    r9 = t148;

    // 0x141d2b335: shr r9, cl
    r9 = t149;

    // 0x141d2b338: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3818;

    // 0x141d2b33c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3971;

    // 0x141d2b343: mov r13, qword ptr [rbp - 0x88]
    r13 = v4201;

    // 0x141d2b34e: xor r9, rbx
    r9 = t150;

    // 0x141d2b351: imul r9, r8
    r9 = t151;

    // 0x141d2b355: xor r9, rax
    r9 = t152;

    // 0x141d2b358: mov rax, r9
    rax = v5921;

    // 0x141d2b35b: sub rax, r14
    rax = t153;

    // 0x141d2b35e: sub rax, r12
    rax = t154;

    // 0x141d2b361: sub rax, r11
    rax = t155;

    // 0x141d2b364: sub rax, rdi
    rax = v5946;

    // 0x141d2b371: add r8, rax
    r8 = t156;

    // 0x141d2b374: add rsi, qword ptr [rbp - 0x60]
    rsi = t157;

    // 0x141d2b378: add rsi, rdi
    rsi = v5972;

    // 0x141d2b385: add rax, rsi
    rax = t158;

    // 0x141d2b393: mov r14, r13
    r14 = v6000;

    // 0x141d2b39a: add rax, r8
    rax = v5990;

    // 0x141d2b39d: mov r8, rax
    r8 = v6024;

    // 0x141d2b3a4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3219;

    // 0x141d2b3ab: mov rax, r13
    rax = v6045;

    // 0x141d2b3ae: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3150;

    // 0x141d2b3b5: sub rax, rsi
    rax = t159;

    // 0x141d2b3b8: mov r10, qword ptr [rbp - 0x10]
    r10 = v4958;

    // 0x141d2b3bc: or r10, qword ptr [rbp - 0x58]
    r10 = v4864;

    // 0x141d2b3c0: mov rdx, r10
    rdx = v6061;

    // 0x141d2b3c3: imul rdx, rax
    rdx = v6051;

    // 0x141d2b3c7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3206;

    // 0x141d2b3ce: sub rcx, rsi
    rcx = t160;

    // 0x141d2b3d1: lea rdi, [rdx + rsi]
    rdi = t161;

    // 0x141d2b3d5: sub rcx, rdx
    rcx = t162;

    // 0x141d2b3d8: sub rax, rdx
    rax = t163;

    // 0x141d2b3db: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5376;

    // 0x141d2b3df: mov r11, rbx
    r11 = v6102;

    // 0x141d2b3e2: or r11, qword ptr [rbp - 0x40]
    r11 = t164;

    // 0x141d2b3e6: imul rcx, r11
    rcx = t165;

    // 0x141d2b3ea: add rdi, rcx
    rdi = t166;

    // 0x141d2b3ed: sub rax, rcx
    rax = t167;

    // 0x141d2b3f0: mov rsi, r14
    rsi = v6011;

    // 0x141d2b3f3: or rsi, qword ptr [rbp - 0x50]
    rsi = v5632;

    // 0x141d2b3fb: add rax, rdi
    rax = v6117;

    // 0x141d2b3fe: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2794;

    // 0x141d2b41d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3232;

    // 0x141d2b424: mov rdx, rcx
    rdx = v6188;

    // 0x141d2b427: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3163;

    // 0x141d2b42e: sub rdx, r8
    rdx = t168;

    // 0x141d2b431: imul rdx, r10
    rdx = v6194;

    // 0x141d2b435: mov rdi, rax
    rdi = v6180;

    // 0x141d2b438: sub rdi, r8
    rdi = t169;

    // 0x141d2b43b: add r8, rdx
    r8 = t170;

    // 0x141d2b43e: sub rdi, rdx
    rdi = t171;

    // 0x141d2b441: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3245;

    // 0x141d2b445: sub rdx, r8
    rdx = t172;

    // 0x141d2b448: imul rdx, r11
    rdx = t173;

    // 0x141d2b44c: add r8, rdx
    r8 = t174;

    // 0x141d2b44f: sub rdi, rdx
    rdi = t175;

    // 0x141d2b456: add rdi, r8
    rdi = v6246;

    // 0x141d2b467: mov r12, qword ptr [rbp - 0x70]
    r12 = v2796;

    // 0x141d2b46e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3191;

    // 0x141d2b475: sub rdx, rdi
    rdx = t176;

    // 0x141d2b482: add r8, rdx
    r8 = t177;

    // 0x141d2b485: imul r8, r10
    r8 = v6308;

    // 0x141d2b489: mov rdx, rax
    rdx = v6180;

    // 0x141d2b48c: sub rdx, rdi
    rdx = t178;

    // 0x141d2b48f: add rdi, r8
    rdi = t179;

    // 0x141d2b492: sub rdx, r8
    rdx = t180;

    // 0x141d2b495: mov r8, rcx
    r8 = v6188;

    // 0x141d2b498: sub rax, rcx
    rax = t181;

    // 0x141d2b49f: add rax, rcx
    rax = v6188;

    // 0x141d2b4a2: sub r8, rdi
    r8 = t182;

    // 0x141d2b4a5: imul r8, r11
    r8 = t183;

    // 0x141d2b4a9: add rdi, r8
    rdi = t184;

    // 0x141d2b4ac: sub rdx, r8
    rdx = t185;

    // 0x141d2b4b3: add rdx, rdi
    rdx = v6380;

    // 0x141d2b4d3: mov r8b, byte ptr [rbp - 3]
    r8 = t186;

    // 0x141d2b4da: mov cl, byte ptr [rbp - 2]
    rcx = t187;

    // 0x141d2b4dd: or cl, r8b
    rcx = t187;

    // 0x141d2b4e0: and cl, dl
    rcx = t188;

    // 0x141d2b4e2: mov edx, ecx
    rdx = t189;

    // 0x141d2b4e4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3952;

    // 0x141d2b4e8: add rcx, rdi
    rcx = v6421;

    // 0x141d2b4ee: mov r8, rdx
    r8 = v6471;

    // 0x141d2b4f1: or r8, r11
    r8 = v6106;

    // 0x141d2b4f4: imul r8, rcx
    r8 = t190;

    // 0x141d2b4ff: sub rdi, r8
    rdi = t191;

    // 0x141d2b502: add r8, qword ptr [rbp - 0x118]
    r8 = t192;

    // 0x141d2b50d: add r8, rdi
    r8 = v6502;

    // 0x141d2b51e: mov r8, qword ptr [rbp - 0x100]
    r8 = v3284;

    // 0x141d2b536: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3271;

    // 0x141d2b550: and r15b, byte ptr [rbp - 1]
    r15 = t193;

    // 0x141d2b554: mov r8, qword ptr [rbp - 0x48]
    r8 = v2858;

    // 0x141d2b558: mov rax, qword ptr [rbp - 0x30]
    rax = v2949;

    // 0x141d2b566: mov r15d, dword ptr [rbp - 0x24]
    r15 = t194;

    // 0x141d2b571: mov r8, r12
    r8 = v6287;

    // 0x141d2b577: or eax, ebx
    rax = t195;

    // 0x141d2b579: or eax, edx
    rax = t195;

    // 0x141d2b57b: or eax, r15d
    rax = t195;

    // 0x141d2b582: mul rdi
    rax = t196;
    rdx = t197;

    // 0x141d2b585: add rdx, rcx
    rdx = v6659;

    // 0x141d2b588: add rax, qword ptr [rbp - 0x120]
    rax = t198;

    // 0x141d2b58f: adc rdx, qword ptr [rbp - 0x128]
    rdx = t199;

    // 0x141d2b5b1: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3297;

    // 0x141d2b5b8: sub rax, rdi
    rax = t200;

    // 0x141d2b5c5: add rdx, rax
    rdx = t201;

    // 0x141d2b5c8: imul rdx, r10
    rdx = v6730;

    // 0x141d2b5cc: add rdx, rdi
    rdx = t202;

    // 0x141d2b5cf: sub r13, rdx
    r13 = t203;

    // 0x141d2b5d2: imul r13, r11
    r13 = t204;

    // 0x141d2b5e3: sub rax, rdx
    rax = t205;

    // 0x141d2b5e6: add rdx, r13
    rdx = t206;

    // 0x141d2b5e9: sub rax, r13
    rax = t207;

    // 0x141d2b5f6: add rdi, rax
    rdi = t208;

    // 0x141d2b5fd: add rdi, rdx
    rdi = v6779;

    // 0x141d2b618: mov r8, qword ptr [rbp - 0x10]
    r8 = v4958;

    // 0x141d2b620: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5447;

    // 0x141d2b624: sub rcx, rax
    rcx = v6844;

    // 0x141d2b631: add rdx, rcx
    rdx = t209;

    // 0x141d2b634: imul rdx, rbx
    rdx = t210;

    // 0x141d2b638: mov r15, rbx
    r15 = v6102;

    // 0x141d2b63b: sub r9, rax
    r9 = v5921;

    // 0x141d2b63e: sub r9, rdx
    r9 = t211;

    // 0x141d2b64b: add rsi, r9
    rsi = t212;

    // 0x141d2b64e: add rax, qword ptr [rbp - 0x60]
    rax = v3137;

    // 0x141d2b652: add rax, rdx
    rax = t213;

    // 0x141d2b65f: add rdx, rax
    rdx = t214;

    // 0x141d2b662: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6000;

    // 0x141d2b66a: add rdx, rsi
    rdx = v6914;

    // 0x141d2b67e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4566;

    // 0x141d2b685: imul rax, rcx
    rax = t215;

    // 0x141d2b693: imul rsi, rcx
    rsi = t216;

    // 0x141d2b6a1: add rdx, rsi
    rdx = t217;

    // 0x141d2b6a4: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6963;

    // 0x141d2b6a9: sub rsi, rdx
    rsi = t218;

    // 0x141d2b6b6: add rdi, rsi
    rdi = t219;

    // 0x141d2b6bd: sub rsi, rdi
    rsi = v6975;

    // 0x141d2b6ca: add r8, rsi
    r8 = t220;

    // 0x141d2b6cd: imul r8, qword ptr [rbp - 0x40]
    r8 = v7007;

    // 0x141d2b6d2: sub rsi, r8
    rsi = t221;

    // 0x141d2b6d5: mov r9, rsi
    r9 = v7019;

    // 0x141d2b6d8: imul r9, r15
    r9 = t222;

    // 0x141d2b6dc: sub rsi, r9
    rsi = t223;

    // 0x141d2b6e9: add r10, rsi
    r10 = t224;

    // 0x141d2b6f1: sub rsi, r10
    rsi = v7033;

    // 0x141d2b6fe: add r11, rsi
    r11 = t225;

    // 0x141d2b705: add rax, qword ptr [rbp - 0x110]
    rax = t226;

    // 0x141d2b70c: add rax, rdx
    rax = t227;

    // 0x141d2b70f: add rax, rdi
    rax = v7085;

    // 0x141d2b712: add rax, r8
    rax = t228;

    // 0x141d2b715: add rax, r9
    rax = t229;

    // 0x141d2b718: add rax, r10
    rax = v7109;

    // 0x141d2b71b: add rax, r11
    rax = v7117;

    // 0x141d2b728: add rcx, rax
    rcx = t230;

    // 0x141d2b72b: add rcx, qword ptr [rbp - 0x20]
    rcx = t231;

    // 0x141d2b72f: mov r12, r14
    r12 = v6154;

    // 0x141d2b739: pop rbp
    rbp = v2057;

    // 0x1403c3b1e: mov rsp, r12
    rsp = v7151;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6146;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6266;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v6400;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6514;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6360;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t232;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6809;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v7185;

    // 0x140146687: mov rdi, rdx
    rdi = v7236;

    // 0x14014668a: shl r9, 2
    r9 = t233;

    // 0x14014668e: or r9, rcx
    r9 = t234;

    // 0x14014669b: mov rdx, r9
    rdx = v7373;

    // 0x14014669e: imul rdx, rax
    rdx = t235;

    // 0x1401466a2: mov r15, rdx
    r15 = v7384;

    // 0x1401466a5: shr r15, 0x20
    r15 = t236;

    // 0x1401466a9: mov rcx, rdx
    rcx = v7384;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t237;

    // 0x1401466b0: shr r15, cl
    r15 = t238;

    // 0x1401466b3: xor r15, rdx
    r15 = t239;

    // 0x1401466b6: imul r15, rax
    r15 = t240;

    // 0x1401466ba: xor r15, r9
    r15 = t241;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t242;

    // 0x1401466c8: mov eax, ebp
    rax = t242;

    // 0x1401466ca: xor eax, ebx
    rax = t242;

    // 0x1401466cc: movzx eax, ax
    rax = t243;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t244;

    // 0x140146746: mov eax, ebp
    rax = t244;

    // 0x140146748: xor eax, ebx
    rax = t244;

    // 0x14014674a: movzx eax, ax
    rax = t245;

    // 0x140146779: mov r12, rax
    r12 = v7487;

    // 0x14014677c: mov ecx, ebp
    rcx = t244;

    // 0x14014677e: xor ecx, eax
    rcx = t244;

    // 0x140146780: movzx eax, cx
    rax = t246;

    // 0x140146783: mov r13, rsi
    r13 = v7362;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x14014679f: imul rax, r15
    rax = t247;

    // 0x1401467ad: xor r9, rcx
    r9 = t248;

    // 0x1401467b0: xor r9, rax
    r9 = t249;

    // 0x1401467bd: imul rax, r15
    rax = t250;

    // 0x1401467c8: sub r10, rax
    r10 = t251;

    // 0x1401467cb: mov rcx, rsi
    rcx = v7362;

    // 0x1401467ce: mov rdx, r9
    rdx = v7550;

    // 0x1401467d1: mov r8, r14
    r8 = v7533;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ce7af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14183439f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418343b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d2a8da: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d2a935: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x10d09a04d95783ea;

    // 0x141d2a93c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2858;

    // 0x141d2a94d: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x67c92e72a4ad5bbc;

    // 0x141d2a954: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x141d2a962: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x67c92e72a4ad5bbb;

    // 0x141d2a968: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d2a982: cmp r12, r8
    *(bytes<0>*)<sym> = 0xdd36e45066507260;

    // 0x141d2a9b0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2949;

    // 0x141d2a9da: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x75;
    *(uint8_t*)0x7fff001fed56 = 0x36;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x8d;
    *(uint8_t*)0x7fff001fed53 = 0x66;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0x8b;
    *(uint64_t*)0x7fff001fed50 = v3044;

    // 0x141d2a9e7: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x30;
    *(uint8_t*)0x7fff001fed3e = 0x58;
    *(uint8_t*)0x7fff001fed3d = 0x1e;
    *(uint8_t*)0x7fff001fed3c = 0x38;
    *(uint8_t*)0x7fff001fed3b = 0xbd;
    *(uint8_t*)0x7fff001fed3a = 0xc9;
    *(uint8_t*)0x7fff001fed39 = 0xf3;
    *(uint64_t*)0x7fff001fed38 = v3034;

    // 0x141d2aa0c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x98;
    *(uint8_t*)0x7fff001fed1e = 0x59;
    *(uint8_t*)0x7fff001fed1d = 0x7;
    *(uint8_t*)0x7fff001fed1c = 0x5c;
    *(uint8_t*)0x7fff001fed1b = 0x3e;
    *(uint8_t*)0x7fff001fed1a = 0x2f;
    *(uint8_t*)0x7fff001fed19 = 0xb4;
    *(uint64_t*)0x7fff001fed18 = v3099;

    // 0x141d2aa16: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x141d2aa20: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x83;
    *(uint8_t*)0x7fff001fedd6 = 0xd0;
    *(uint8_t*)0x7fff001fedd5 = 0xa4;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0xc;
    *(uint8_t*)0x7fff001fedd2 = 0x9a;
    *(uint8_t*)0x7fff001fedd1 = 0x4c;
    *(uint64_t*)0x7fff001fedd0 = v3137;

    // 0x141d2aa28: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v3150;

    // 0x141d2aa33: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t343;
    *(uint8_t*)0x7fff001fed5e = t344;
    *(uint8_t*)0x7fff001fed5d = t345;
    *(uint8_t*)0x7fff001fed5c = t346;
    *(uint8_t*)0x7fff001fed5b = t347;
    *(uint8_t*)0x7fff001fed5a = t348;
    *(uint8_t*)0x7fff001fed59 = t349;
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x141d2aa45: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3178;

    // 0x141d2aa53: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t350;
    *(uint8_t*)0x7fff001fed4e = t351;
    *(uint8_t*)0x7fff001fed4d = t352;
    *(uint8_t*)0x7fff001fed4c = t353;
    *(uint8_t*)0x7fff001fed4b = t354;
    *(uint8_t*)0x7fff001fed4a = t355;
    *(uint8_t*)0x7fff001fed49 = t356;
    *(uint64_t*)0x7fff001fed48 = v3191;

    // 0x141d2aa68: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t357;
    *(uint8_t*)0x7fff001fed76 = t358;
    *(uint8_t*)0x7fff001fed75 = t359;
    *(uint8_t*)0x7fff001fed74 = t360;
    *(uint8_t*)0x7fff001fed73 = t361;
    *(uint8_t*)0x7fff001fed72 = t362;
    *(uint8_t*)0x7fff001fed71 = t363;
    *(uint64_t*)0x7fff001fed70 = v3206;

    // 0x141d2aa76: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t364;
    *(uint8_t*)0x7fff001fed86 = t365;
    *(uint8_t*)0x7fff001fed85 = t366;
    *(uint8_t*)0x7fff001fed84 = t367;
    *(uint8_t*)0x7fff001fed83 = t368;
    *(uint8_t*)0x7fff001fed82 = t369;
    *(uint8_t*)0x7fff001fed81 = t370;
    *(uint64_t*)0x7fff001fed80 = v3219;

    // 0x141d2aa84: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t371;
    *(uint8_t*)0x7fff001fed66 = t372;
    *(uint8_t*)0x7fff001fed65 = t373;
    *(uint8_t*)0x7fff001fed64 = t374;
    *(uint8_t*)0x7fff001fed63 = t375;
    *(uint8_t*)0x7fff001fed62 = t376;
    *(uint8_t*)0x7fff001fed61 = t377;
    *(uint64_t*)0x7fff001fed60 = v3232;

    // 0x141d2aa92: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t378;
    *(uint8_t*)0x7fff001fedfe = t379;
    *(uint8_t*)0x7fff001fedfd = t380;
    *(uint8_t*)0x7fff001fedfc = t381;
    *(uint8_t*)0x7fff001fedfb = t382;
    *(uint8_t*)0x7fff001fedfa = t383;
    *(uint8_t*)0x7fff001fedf9 = t384;
    *(uint64_t*)0x7fff001fedf8 = v3245;

    // 0x141d2aa9d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t389;
    *(uint8_t*)0x7fff001fee12 = t390;
    *(uint8_t*)0x7fff001fee11 = t391;
    *(uint64_t*)0x7fff001fee10 = v3258;

    // 0x141d2aaa8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3271;

    // 0x141d2aab6: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3284;

    // 0x141d2aac4: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t392;
    *(uint8_t*)0x7fff001fed06 = t393;
    *(uint8_t*)0x7fff001fed05 = t394;
    *(uint8_t*)0x7fff001fed04 = t395;
    *(uint8_t*)0x7fff001fed03 = t396;
    *(uint8_t*)0x7fff001fed02 = t397;
    *(uint8_t*)0x7fff001fed01 = t398;
    *(uint64_t*)0x7fff001fed00 = v3297;

    // 0x141d2aad5: mov qword ptr [r9 + rdi], r8
    *(uint64_t*)0x7fff001fecf0 = v3118;

    // 0x141d2ab10: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0x95;
    *(uint8_t*)0x7fff001fed45 = 0xef;
    *(uint8_t*)0x7fff001fed44 = 0x25;
    *(uint8_t*)0x7fff001fed43 = 0x99;
    *(uint8_t*)0x7fff001fed42 = 0x24;
    *(uint8_t*)0x7fff001fed41 = 0x62;
    *(uint64_t*)0x7fff001fed40 = v3374;

    // 0x141d2ab27: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x67;
    *(uint8_t*)0x7fff001fed16 = 0x58;
    *(uint8_t*)0x7fff001fed15 = 0x87;
    *(uint8_t*)0x7fff001fed14 = 0x65;
    *(uint8_t*)0x7fff001fed13 = 0x3e;
    *(uint8_t*)0x7fff001fed12 = 0x10;
    *(uint8_t*)0x7fff001fed11 = 0x41;
    *(uint64_t*)0x7fff001fed10 = v3401;

    // 0x141d2ab32: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v3420;

    // 0x141d2ab51: movdqu xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint8_t*)0x7fff001fecf7 = 0x67;
    *(uint8_t*)0x7fff001fecf6 = 0x58;
    *(uint8_t*)0x7fff001fecf5 = 0x87;
    *(uint8_t*)0x7fff001fecf4 = 0x65;
    *(uint128_t*)0x7fff001fecf0 = 0xffffffffffffffff675887653e10413e;

    // 0x141d2ac25: mov dword ptr [r8 + rdi], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x3d;
    *(uint8_t*)0x7fff001fecf2 = 0xef;
    *(uint8_t*)0x7fff001fecf1 = 0xc1;
    *(uint32_t*)0x7fff001fecf0 = 0x3defc1c3;

    // 0x141d2ac9c: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3818;

    // 0x141d2ad2a: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3971;

    // 0x141d2ad78: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2ad80: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2ad98: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xc7;
    *(uint8_t*)0x7fff001fed8e = 0x76;
    *(uint8_t*)0x7fff001fed8d = 0xea;
    *(uint8_t*)0x7fff001fed8c = 0x95;
    *(uint8_t*)0x7fff001fed8b = 0x33;
    *(uint8_t*)0x7fff001fed8a = 0xc5;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v4153;

    // 0x141d2adb2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x14;
    *(uint8_t*)0x7fff001feda9 = 0x66;
    *(uint64_t*)0x7fff001feda8 = v4201;

    // 0x141d2aee2: cmp r9, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x141d2aeed: and ecx, esi
    *(bytes<0>*)<sym> = t400;

    // 0x141d2aef2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t401;
    *(uint8_t*)0x7fff001fed96 = t402;
    *(uint8_t*)0x7fff001fed95 = t403;
    *(uint8_t*)0x7fff001fed94 = t404;
    *(uint8_t*)0x7fff001fed93 = t405;
    *(uint8_t*)0x7fff001fed92 = t406;
    *(uint8_t*)0x7fff001fed91 = t407;
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x141d2afaa: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3952;

    // 0x141d2afee: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4864;

    // 0x141d2b010: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141d2b03c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4958;

    // 0x141d2b04a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xf;
    *(uint8_t*)0x7fff001feda6 = 0xb0;
    *(uint8_t*)0x7fff001feda5 = 0x14;
    *(uint8_t*)0x7fff001feda4 = 0x3d;
    *(uint8_t*)0x7fff001feda3 = 0x63;
    *(uint8_t*)0x7fff001feda2 = 0x5e;
    *(uint8_t*)0x7fff001feda1 = 0x2e;
    *(uint64_t*)0x7fff001feda0 = v4987;

    // 0x141d2b11b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xc3;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0xa8;
    *(uint8_t*)0x7fff001fedc4 = 0xba;
    *(uint8_t*)0x7fff001fedc3 = 0xa;
    *(uint8_t*)0x7fff001fedc2 = 0x4b;
    *(uint8_t*)0x7fff001fedc1 = 0x89;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x141d2b135: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5266;

    // 0x141d2b17f: cmp r9, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x141d2b18b: movzx ecx, dl
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x141d2b18e: and esi, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x141d2b193: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t412;
    *(uint8_t*)0x7fff001fedce = t413;
    *(uint8_t*)0x7fff001fedcd = t414;
    *(uint8_t*)0x7fff001fedcc = t415;
    *(uint8_t*)0x7fff001fedcb = t416;
    *(uint8_t*)0x7fff001fedca = t417;
    *(uint8_t*)0x7fff001fedc9 = t418;
    *(uint64_t*)0x7fff001fedc8 = v5376;

    // 0x141d2b1c6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t419;
    *(uint8_t*)0x7fff001fedbe = t420;
    *(uint8_t*)0x7fff001fedbd = t421;
    *(uint8_t*)0x7fff001fedbc = t422;
    *(uint8_t*)0x7fff001fedbb = t423;
    *(uint8_t*)0x7fff001fedba = t424;
    *(uint8_t*)0x7fff001fedb9 = t425;
    *(uint64_t*)0x7fff001fedb8 = v5447;

    // 0x141d2b260: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5632;

    // 0x141d2b275: cmp rdx, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x141d2b27c: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t427;
    *(uint8_t*)0x7fff001fee2f = t427;

    // 0x141d2b2bb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x141d2b2c1: mov r13d, edx
    *(bytes<0>*)<sym> = t429;

    // 0x141d2b2c4: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t430;
    *(uint32_t*)0x7fff001fee0c = t429;

    // 0x141d2b2f3: mov edx, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x141d2b30c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x141d2b34a: mov qword ptr [r10 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v5897;

    // 0x141d2b396: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6000;

    // 0x141d2b3a0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v6024;

    // 0x141d2b405: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t440;
    *(uint8_t*)0x7fff001fee46 = t441;
    *(uint8_t*)0x7fff001fee45 = t442;
    *(uint8_t*)0x7fff001fee44 = t443;
    *(uint8_t*)0x7fff001fee43 = t444;
    *(uint8_t*)0x7fff001fee42 = t445;
    *(uint8_t*)0x7fff001fee41 = t446;
    *(uint64_t*)0x7fff001fee40 = v6032;

    // 0x141d2b408: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v6146;

    // 0x141d2b459: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v6266;

    // 0x141d2b4b6: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v6400;

    // 0x141d2b4e2: mov edx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x141d2b510: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t469;
    *(uint8_t*)0x7fff001fef36 = t470;
    *(uint8_t*)0x7fff001fef35 = t471;
    *(uint8_t*)0x7fff001fef34 = t472;
    *(uint8_t*)0x7fff001fef33 = t473;
    *(uint8_t*)0x7fff001fef32 = t474;
    *(uint8_t*)0x7fff001fef31 = t475;
    *(uint64_t*)0x7fff001fef30 = v6514;

    // 0x141d2b517: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t476;
    *(uint8_t*)0x7fff001fef66 = t477;
    *(uint8_t*)0x7fff001fef65 = t478;
    *(uint8_t*)0x7fff001fef64 = t479;
    *(uint8_t*)0x7fff001fef63 = t480;
    *(uint8_t*)0x7fff001fef62 = t481;
    *(uint8_t*)0x7fff001fef61 = t482;
    *(uint64_t*)0x7fff001fef60 = v6360;

    // 0x141d2b566: mov r15d, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t429;

    // 0x141d2b577: or eax, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x141d2b596: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t484;
    *(uint8_t*)0x7fff001fefae = t485;
    *(uint8_t*)0x7fff001fefad = t486;
    *(uint8_t*)0x7fff001fefac = t487;
    *(uint8_t*)0x7fff001fefab = t488;
    *(uint8_t*)0x7fff001fefaa = t489;
    *(uint8_t*)0x7fff001fefa9 = t490;
    *(uint64_t*)0x7fff001fefa8 = v6679;

    // 0x141d2b59d: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t491;
    *(uint8_t*)0x7fff001fefa6 = t492;
    *(uint8_t*)0x7fff001fefa5 = t493;
    *(uint8_t*)0x7fff001fefa4 = t494;
    *(uint8_t*)0x7fff001fefa3 = t495;
    *(uint8_t*)0x7fff001fefa2 = t496;
    *(uint8_t*)0x7fff001fefa1 = t497;
    *(uint64_t*)0x7fff001fefa0 = v6671;

    // 0x141d2b600: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v6809;

    // 0x141d2b66d: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v6928;

    // 0x1403c3b21: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403c3b26;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t512;

    // 0x1403c3b2e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1403c3b32;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t513;
    *(uint8_t*)0x7fff001feff6 = t514;
    *(uint8_t*)0x7fff001feff5 = t515;
    *(uint8_t*)0x7fff001feff4 = t516;
    *(uint8_t*)0x7fff001feff3 = t517;
    *(uint8_t*)0x7fff001feff2 = t518;
    *(uint8_t*)0x7fff001feff1 = t519;
    *(uint64_t*)0x7fff001feff0 = v7215;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t520;
    *(uint8_t*)0x7fff001fefee = t521;
    *(uint8_t*)0x7fff001fefed = t522;
    *(uint8_t*)0x7fff001fefec = t523;
    *(uint8_t*)0x7fff001fefeb = t524;
    *(uint8_t*)0x7fff001fefea = t525;
    *(uint8_t*)0x7fff001fefe9 = t526;
    *(uint64_t*)0x7fff001fefe8 = v7191;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t527;
    *(uint8_t*)0x7fff001fefe6 = t528;
    *(uint8_t*)0x7fff001fefe5 = t529;
    *(uint8_t*)0x7fff001fefe4 = t530;
    *(uint8_t*)0x7fff001fefe3 = t531;
    *(uint8_t*)0x7fff001fefe2 = t532;
    *(uint8_t*)0x7fff001fefe1 = t533;
    *(uint64_t*)0x7fff001fefe0 = v7213;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7189;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t534;
    *(uint8_t*)0x7fff001fefd6 = t535;
    *(uint8_t*)0x7fff001fefd5 = t536;
    *(uint8_t*)0x7fff001fefd4 = t537;
    *(uint8_t*)0x7fff001fefd3 = t538;
    *(uint8_t*)0x7fff001fefd2 = t539;
    *(uint8_t*)0x7fff001fefd1 = t540;
    *(uint64_t*)0x7fff001fefd0 = v7199;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t541;
    *(uint8_t*)0x7fff001fefce = t542;
    *(uint8_t*)0x7fff001fefcd = t543;
    *(uint8_t*)0x7fff001fefcc = t544;
    *(uint8_t*)0x7fff001fefcb = t545;
    *(uint8_t*)0x7fff001fefca = t546;
    *(uint8_t*)0x7fff001fefc9 = t547;
    *(uint64_t*)0x7fff001fefc8 = v7231;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t548;
    *(uint8_t*)0x7fff001fefc6 = t549;
    *(uint8_t*)0x7fff001fefc5 = t550;
    *(uint8_t*)0x7fff001fefc4 = t551;
    *(uint8_t*)0x7fff001fefc3 = t552;
    *(uint8_t*)0x7fff001fefc2 = t553;
    *(uint8_t*)0x7fff001fefc1 = t554;
    *(uint64_t*)0x7fff001fefc0 = v7221;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t555;
    *(uint8_t*)0x7fff001fefbe = t556;
    *(uint8_t*)0x7fff001fefbd = t557;
    *(uint8_t*)0x7fff001fefbc = t558;
    *(uint8_t*)0x7fff001fefbb = t559;
    *(uint8_t*)0x7fff001fefba = t560;
    *(uint8_t*)0x7fff001fefb9 = t561;
    *(uint64_t*)0x7fff001fefb8 = v7229;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t562;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t565;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t566;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t569;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t570;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t571;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bb9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xacb141101a6bb9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xacb141101a6bb9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xacb141101a6bb9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xacb141101a6bb9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xacb141101a6bb9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xacb141101a6bb9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xacb141101a6bb9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xacb141101a6bb9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xacb141101a6bb9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0xacb141101a6bb9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0xacb141101a6bb9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xacb141101a6bb9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xacb141101a6bb9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xacb141101a6bb9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xacb141101a6bb9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xacb141101a6bb9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xacb141101a6bb9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xacb141101a6bb9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xacb141101a6bb9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xacb141101a6bb9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xacb141101a6bb9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xacb141101a6bba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xacb141101a6bba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xacb141101a6bba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xacb141101a6bba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xacb141101a6bba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xacb141101a6bba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xacb141101a6bba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xacb141101a6bba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xacb141101a6bba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xacb141101a6bba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xacb141101a6bba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xacb141101a6bba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xacb141101a6bba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xacb141101a6bba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xacb141101a6bba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xacb141101a6bba1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xacb141101a6bba20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xacb141101a6bba22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xacb141101a6bba24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xacb141101a6bba26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xacb141101a6bba28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;
```
