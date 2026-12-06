# Devirtualized pseudocode — chain driver_140457b03

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457b03` |
| seed | `0x614880efdbe6875e` |
| insns_emulated | `3600` |
| expected_insns | `896` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 882 |
| raw mem_writes | 6344 |
| stmts after lifting | 2100 |
| constant-only writes before fold | 1144 |
| constant-only writes after fold  | 1144 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 593 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6e
```

## CSE common sub-expressions

```
    t1 = (v4055 ^ v4053)
    t2 = (v4059 * v4053)
    t3 = (v4070 >> 0x3c)
    t4 = (v4079 >> 0x20)
    t5 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
    t6 = (v4097 ^ v4095)
    t7 = (v4099 * v4095)
    t8 = (v4110 >> 0x3c)
    t9 = (v4119 >> 0x20)
   t10 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t11 = (v4088 ^ v4066)
   t12 = (v4135 * v4053)
   t13 = (v4128 ^ v4106)
   t14 = (v4146 * v4095)
   t15 = (v4153 ^ v4142)
   t16 = (v4164 + v4157)
   t17 = (v4176 ^ v4174)
   t18 = (v4178 * v4174)
   t19 = (v4189 >> 0x3c)
   t20 = (v4198 >> 0x20)
   t21 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t22 = (v4207 ^ v4185)
   t23 = (v4214 * v4174)
   t24 = (v4221 ^ v4142)
   t25 = (v4232 ^ v4225)
   t26 = (v4243 ^ v4241)
   t27 = (v4256 * v4241)
   t28 = (v4267 >> 0x3c)
   t29 = (v4276 >> 0x20)
   t30 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t31 = (v4285 ^ v4263)
   t32 = (v4292 * v4241)
   t33 = (v4299 ^ v4142)
   t34 = (v4310 ^ v4303)
   t35 = (v4312 | v4234)
   t36 = concat(0x0, ((v4331 == 1) ? 0x1 : 0x0))
   t37 = (v4337 ^ v4335)
   t38 = (v4339 * v4335)
   t39 = (v4350 >> 0x3c)
   t40 = (v4359 >> 0x20)
   t41 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t42 = (v4368 ^ v4346)
   t43 = (v4375 * v4335)
   t44 = (v4382 ^ v4142)
   t45 = concat(0x0, ((v4408 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4452)
   t47 = (v4453 * v4166)
   t48 = (v4561 - v4460)
   t49 = (v4563 + 0x69f65)
   t50 = (v4571 + v4592)
   t51 = (v4928 - v4920)
   t52 = (v4938 + v4930)
   t53 = (v4952 ^ v4950)
   t54 = (v4956 * v4950)
   t55 = (v4967 >> 0x3c)
   t56 = (v4976 >> 0x20)
   t57 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
   t58 = (v4994 ^ v4992)
   t59 = (v4998 * v4992)
   t60 = (v5009 >> 0x3c)
   t61 = (v5018 >> 0x20)
   t62 = (v5020 >> (zext<64>(extract<7:0>(v5011)) & 0x3f))
   t63 = (v4985 ^ v4963)
   t64 = (v5034 * v4950)
   t65 = (v5027 ^ v5005)
   t66 = (v5045 * v4992)
   t67 = (v5052 ^ v5041)
   t68 = (v5063 ^ v5056)
   t69 = (v5074 ^ v5072)
   t70 = (v5076 * v5072)
   t71 = (v5087 >> 0x3c)
   t72 = (v5096 >> 0x20)
   t73 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t74 = (v5105 ^ v5083)
   t75 = (v5112 * v5072)
   t76 = (v5119 ^ v5041)
   t77 = (v5130 ^ v5123)
   t78 = (v5177 - v5169)
   t79 = (v5132 | v5065)
   t80 = concat(0x0, ((v5211 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v5211 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v5224 ^ v5222)
   t83 = (v5239 * v5222)
   t84 = (v5250 >> 0x3c)
   t85 = (v5259 >> 0x20)
   t86 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
   t87 = (v5268 ^ v5246)
   t88 = (v5275 * v5222)
   t89 = (v5282 ^ v5041)
   t90 = concat(0x0, ((v5308 == 1) ? 0x1 : 0x0))
   t91 = (v5404 ^ v5402)
   t92 = (v5406 * v5402)
   t93 = (v5417 >> 0x3c)
   t94 = (v5426 >> 0x20)
   t95 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t96 = zext<?>(v5443)
   t97 = zext<?>(v5446)
   t98 = (v5435 ^ v5413)
   t99 = (v5465 * v5402)
  t100 = (v5472 ^ v5041)
  t101 = (v5494 - v5169)
  t102 = (v5507 - v5204)
  t103 = (v5576 + v5526)
  t104 = (v5578 * v5447)
  t105 = (v5204 + v5586)
  t106 = (v5590 + v5169)
  t107 = (v5611 - v5603)
  t108 = (v5988 - v5169)
  t109 = (v5990 - v5204)
  t110 = (v5998 - v5586)
  t111 = (v6022 + v6014)
  t112 = (v6032 + v6034)
  t113 = (v4592 + v6036)
  t114 = (v6063 + v5590)
  t115 = (v6087 + v6079)
  t116 = (v6122 - v6120)
  t117 = (v6120 + v6169)
  t118 = -(v6173)
  t119 = (v6169 + v6191)
  t120 = -(v6195)
  t121 = (v6211 * v6213)
  t122 = (v6221 - v6173)
  t123 = (v6228 - v6191)
  t124 = (v6236 - v6215)
  t125 = (v6252 + v6244)
  t126 = (v6191 + v6173)
  t127 = (v6203 - v6215)
  t128 = (v6262 + v6215)
  t129 = (v5323 - v6371)
  t130 = (v6383 * v6373)
  t131 = (v6407 - v6371)
  t132 = (v6414 - v6401)
  t133 = (v6430 + v6422)
  t134 = (v6401 + v6371)
  t135 = (v6373 - v6401)
  t136 = (v6531 | v6189)
  t137 = (v6515 | v6533)
  t138 = (v6554 * v6547)
  t139 = (v6560 + v6556)
  t140 = (v6562 * v2792)
  t141 = (v6612 & v6610)
  t142 = (v6600 & v6610)
  t143 = (v6589 >> 0x25)
  t144 = zext<?>(v6644)
  t145 = zext<?>(v6660)
  t146 = zext<?>(v6684)
  t147 = (v6685 << 0x25)
  t148 = (v6714 - v6700)
  t149 = (v6724 * v6716)
  t150 = (v6731 + v6700)
  t151 = (v6823 * v6816)
  t152 = (v6831 + v6808)
  t153 = zext<?>(v6865)
  t154 = zext<?>(v6885)
  t155 = (v6893 * v6877)
  t156 = (v6932 + v5476)
  t157 = (v6934 + v6968)
  t158 = (v6976 * v6522)
  t159 = (v6984 - v6994)
  t160 = (v7008 + v7006)
  t161 = (v7018 + v6994)
  t162 = (v7034 + v7026)
  t163 = (v7067 - v4460)
  t164 = (v7069 - v7077)
  t165 = (v7089 + v7087)
  t166 = (v7099 + v7077)
  t167 = (v7109 + v7101)
  t168 = (v7204 * v6992)
  t169 = (v7194 - v7212)
  t170 = (v7226 + v7224)
  t171 = (v7248 + v7240)
  t172 = (v7278 + v7212)
  t173 = (v7310 + v7302)
  t174 = (v7312 + v6101)
  t175 = (v7494 * v7492)
  t176 = (v7500 >> 0x20)
  t177 = (v7509 >> 0x3c)
  t178 = (v7502 >> (zext<64>(extract<7:0>(v7511)) & 0x3f))
  t179 = (v7518 ^ v7496)
  t180 = (v7527 * v7492)
  t181 = (v7534 ^ v7488)
  t182 = (v7490 << 0x30)
  t183 = (v7545 | v7384)
  t184 = (v7559 * v7538)
  t185 = -(v7561)
  t186 = (v7577 * v7538)
  t187 = (v7583 ^ v7488)
  t188 = (v7585 ^ v7579)
  t189 = (v7599 * v7538)
  t190 = (v7605 - v7601)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2403)
  t255 = extract<55:48>(v2403)
  t256 = extract<47:40>(v2403)
  t257 = extract<39:32>(v2403)
  t258 = extract<31:24>(v2403)
  t259 = extract<23:16>(v2403)
  t260 = extract<15:8>(v2403)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v4057)
  t276 = extract<55:48>(v4057)
  t277 = extract<47:40>(v4057)
  t278 = extract<39:32>(v4057)
  t279 = extract<31:24>(v4057)
  t280 = extract<23:16>(v4057)
  t281 = extract<15:8>(v4057)
  t282 = (v4386 - v4393)
  t283 = (extract<31:0>(v4410) & extract<31:0>(v4333))
  t284 = extract<63:56>(v4460)
  t285 = extract<55:48>(v4460)
  t286 = extract<47:40>(v4460)
  t287 = extract<39:32>(v4460)
  t288 = extract<31:24>(v4460)
  t289 = extract<23:16>(v4460)
  t290 = extract<15:8>(v4460)
  t291 = extract<63:56>(v4996)
  t292 = extract<55:48>(v4996)
  t293 = extract<47:40>(v4996)
  t294 = extract<39:32>(v4996)
  t295 = extract<31:24>(v4996)
  t296 = extract<23:16>(v4996)
  t297 = extract<15:8>(v4996)
  t298 = (v5286 - v5293)
  t299 = extract<63:56>(v5325)
  t300 = extract<55:48>(v5325)
  t301 = extract<47:40>(v5325)
  t302 = extract<39:32>(v5325)
  t303 = extract<31:24>(v5325)
  t304 = extract<23:16>(v5325)
  t305 = extract<15:8>(v5325)
  t306 = extract<63:56>(v5338)
  t307 = extract<55:48>(v5338)
  t308 = extract<47:40>(v5338)
  t309 = extract<39:32>(v5338)
  t310 = extract<31:24>(v5338)
  t311 = extract<23:16>(v5338)
  t312 = extract<15:8>(v5338)
  t313 = extract<63:56>(v5351)
  t314 = extract<55:48>(v5351)
  t315 = extract<47:40>(v5351)
  t316 = extract<39:32>(v5351)
  t317 = extract<31:24>(v5351)
  t318 = extract<23:16>(v5351)
  t319 = extract<15:8>(v5351)
  t320 = extract<63:56>(v5364)
  t321 = extract<55:48>(v5364)
  t322 = extract<47:40>(v5364)
  t323 = extract<39:32>(v5364)
  t324 = extract<31:24>(v5364)
  t325 = extract<23:16>(v5364)
  t326 = extract<15:8>(v5364)
  t327 = (((v5211 == 1) ? 0x1 : 0x0) & 0x1)
  t328 = zext<?>(v5442)
  t329 = (extract<31:0>(v5400) & v5443)
  t330 = extract<63:56>(v5447)
  t331 = extract<55:48>(v5447)
  t332 = extract<47:40>(v5447)
  t333 = extract<39:32>(v5447)
  t334 = extract<31:24>(v5446)
  t335 = extract<23:16>(v5446)
  t336 = extract<15:8>(v5446)
  t337 = extract<63:56>(v5476)
  t338 = extract<55:48>(v5476)
  t339 = extract<47:40>(v5476)
  t340 = extract<39:32>(v5476)
  t341 = extract<31:24>(v5476)
  t342 = extract<23:16>(v5476)
  t343 = extract<15:8>(v5476)
  t344 = extract<63:56>(v5169)
  t345 = extract<55:48>(v5169)
  t346 = extract<47:40>(v5169)
  t347 = extract<39:32>(v5169)
  t348 = extract<31:24>(v5169)
  t349 = extract<23:16>(v5169)
  t350 = extract<15:8>(v5169)
  t351 = extract<63:56>(v5204)
  t352 = extract<55:48>(v5204)
  t353 = extract<47:40>(v5204)
  t354 = extract<39:32>(v5204)
  t355 = extract<31:24>(v5204)
  t356 = extract<23:16>(v5204)
  t357 = extract<15:8>(v5204)
  t358 = extract<63:56>(v5590)
  t359 = extract<55:48>(v5590)
  t360 = extract<47:40>(v5590)
  t361 = extract<39:32>(v5590)
  t362 = extract<31:24>(v5590)
  t363 = extract<23:16>(v5590)
  t364 = extract<15:8>(v5590)
  t365 = extract<63:56>(v6036)
  t366 = extract<55:48>(v6036)
  t367 = extract<47:40>(v6036)
  t368 = extract<39:32>(v6036)
  t369 = extract<31:24>(v6036)
  t370 = extract<23:16>(v6036)
  t371 = extract<15:8>(v6036)
  t372 = extract<63:56>(v6101)
  t373 = extract<55:48>(v6101)
  t374 = extract<47:40>(v6101)
  t375 = extract<39:32>(v6101)
  t376 = extract<31:24>(v6101)
  t377 = extract<23:16>(v6101)
  t378 = extract<15:8>(v6101)
  t379 = extract<63:56>(v6312)
  t380 = extract<55:48>(v6312)
  t381 = extract<47:40>(v6312)
  t382 = extract<39:32>(v6312)
  t383 = extract<31:24>(v6312)
  t384 = extract<23:16>(v6312)
  t385 = extract<15:8>(v6312)
  t386 = extract<63:56>(v6383)
  t387 = extract<55:48>(v6383)
  t388 = extract<47:40>(v6383)
  t389 = extract<39:32>(v6383)
  t390 = extract<63:56>(v6476)
  t391 = extract<55:48>(v6476)
  t392 = extract<47:40>(v6476)
  t393 = extract<39:32>(v6476)
  t394 = extract<31:24>(v6476)
  t395 = extract<23:16>(v6476)
  t396 = extract<15:8>(v6476)
  t397 = extract<63:56>(v6570)
  t398 = extract<55:48>(v6570)
  t399 = extract<47:40>(v6570)
  t400 = extract<39:32>(v6570)
  t401 = extract<31:24>(v6570)
  t402 = extract<23:16>(v6570)
  t403 = extract<15:8>(v6570)
  t404 = extract<31:0>(v6635)
  t405 = (v6621 - v6614)
  t406 = (extract<31:0>(v6635) + zext<?>(v6654))
  t407 = (v6660 - (v6644 + zext<?>(v6678)))
  t408 = extract<63:56>(v6735)
  t409 = extract<55:48>(v6735)
  t410 = extract<47:40>(v6735)
  t411 = extract<39:32>(v6735)
  t412 = extract<31:24>(v6735)
  t413 = extract<23:16>(v6735)
  t414 = extract<15:8>(v6735)
  t415 = extract<63:56>(v6835)
  t416 = extract<55:48>(v6835)
  t417 = extract<47:40>(v6835)
  t418 = extract<39:32>(v6835)
  t419 = extract<31:24>(v6835)
  t420 = extract<23:16>(v6835)
  t421 = extract<15:8>(v6835)
  t422 = (0x69 & v5446)
  t423 = (v6865 & 0x1)
  t424 = extract<63:56>(v6904)
  t425 = extract<55:48>(v6904)
  t426 = extract<47:40>(v6904)
  t427 = extract<39:32>(v6904)
  t428 = extract<31:24>(v6904)
  t429 = extract<23:16>(v6904)
  t430 = extract<15:8>(v6904)
  t431 = extract<63:56>(v7048)
  t432 = extract<55:48>(v7048)
  t433 = extract<47:40>(v7048)
  t434 = extract<39:32>(v7048)
  t435 = extract<31:24>(v7048)
  t436 = extract<23:16>(v7048)
  t437 = extract<15:8>(v7048)
  t438 = extract<63:56>(v7125)
  t439 = extract<55:48>(v7125)
  t440 = extract<47:40>(v7125)
  t441 = extract<39:32>(v7125)
  t442 = extract<31:24>(v7125)
  t443 = extract<23:16>(v7125)
  t444 = extract<15:8>(v7125)
  t445 = extract<63:56>(v7366)
  t446 = extract<55:48>(v7366)
  t447 = extract<47:40>(v7366)
  t448 = extract<39:32>(v7366)
  t449 = extract<31:24>(v7366)
  t450 = extract<23:16>(v7366)
  t451 = extract<15:8>(v7366)
  t452 = extract<63:56>(v7374)
  t453 = extract<55:48>(v7374)
  t454 = extract<47:40>(v7374)
  t455 = extract<39:32>(v7374)
  t456 = extract<31:24>(v7374)
  t457 = extract<23:16>(v7374)
  t458 = extract<15:8>(v7374)
  t459 = extract<63:56>(v7406)
  t460 = extract<55:48>(v7406)
  t461 = extract<47:40>(v7406)
  t462 = extract<39:32>(v7406)
  t463 = extract<31:24>(v7406)
  t464 = extract<23:16>(v7406)
  t465 = extract<15:8>(v7406)
  t466 = extract<63:56>(v7404)
  t467 = extract<55:48>(v7404)
  t468 = extract<47:40>(v7404)
  t469 = extract<39:32>(v7404)
  t470 = extract<31:24>(v7404)
  t471 = extract<23:16>(v7404)
  t472 = extract<15:8>(v7404)
  t473 = extract<7:0>(v7552)
  t474 = (0x2 * extract<7:0>(v7552))
  t475 = (0x3 * extract<7:0>(v7552))
  t476 = (0x4 * extract<7:0>(v7552))
  t477 = (0x5 * extract<7:0>(v7552))
  t478 = (0x6 * extract<7:0>(v7552))
  t479 = (0x7 * extract<7:0>(v7552))
  t480 = (0x8 * extract<7:0>(v7552))
  t481 = (0x9 * extract<7:0>(v7552))
  t482 = (0xa * extract<7:0>(v7552))
  t483 = (0xb * extract<7:0>(v7552))
  t484 = (0xc * extract<7:0>(v7552))
  t485 = (0xd * extract<7:0>(v7552))
  t486 = (0xe * extract<7:0>(v7552))
  t487 = (0xf * extract<7:0>(v7552))
  t488 = (0x10 * extract<7:0>(v7552))
  t489 = (0x11 * extract<7:0>(v7552))
  t490 = (0x12 * extract<7:0>(v7552))
  t491 = (0x13 * extract<7:0>(v7552))
  t492 = (0x14 * extract<7:0>(v7552))
  t493 = (0x15 * extract<7:0>(v7552))
  t494 = (0x16 * extract<7:0>(v7552))
  t495 = (0x17 * extract<7:0>(v7552))
  t496 = (0x18 * extract<7:0>(v7552))
  t497 = (0x19 * extract<7:0>(v7552))
  t498 = (0x1a * extract<7:0>(v7552))
  t499 = (0x1b * extract<7:0>(v7552))
  t500 = (0x1c * extract<7:0>(v7552))
  t501 = (0x1d * extract<7:0>(v7552))
  t502 = (0x1e * extract<7:0>(v7552))
  t503 = (0x1f * extract<7:0>(v7552))
  t504 = (0x20 * extract<7:0>(v7552))
  t505 = (0x21 * extract<7:0>(v7552))
  t506 = (0x22 * extract<7:0>(v7552))
  t507 = (0x23 * extract<7:0>(v7552))
  t508 = (0x24 * extract<7:0>(v7552))
  t509 = (0x25 * extract<7:0>(v7552))
  t510 = (0x26 * extract<7:0>(v7552))
  t511 = (0x27 * extract<7:0>(v7552))
  t512 = (0x28 * extract<7:0>(v7552))
  t513 = (0x29 * extract<7:0>(v7552))
  t514 = (0x2a * extract<7:0>(v7552))
  t515 = (0x2b * extract<7:0>(v7552))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14284f00d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141debb2d: mov rbp, rsp
    rbp = v2770;

    // 0x141debb37: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141debb46: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141debb4e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141debb6a: mov rax, r8
    rax = v2818;

    // 0x141debbab: mov r9, rdi
    r9 = v2890;

    // 0x141debbc1: mov r11, rdi
    r11 = v2911;

    // 0x141debbdb: mov rax, rdi
    rax = v2932;

    // 0x141debbde: or rax, r9
    rax = v2892;

    // 0x141debbe8: add r10, rax
    r10 = v2958;

    // 0x141debbfc: mov rcx, rdx
    rcx = v2805;

    // 0x141debc12: imul rdx, r11
    rdx = v3014;

    // 0x141debc27: mov rcx, rsi
    rcx = v2792;

    // 0x141debc4f: mov rbx, r9
    rbx = v2892;

    // 0x141debca2: imul rsi, rdx
    rsi = v3208;

    // 0x141debce0: imul rdi, r11
    rdi = v3258;

    // 0x141debcfb: mov rsi, rcx
    rsi = v3332;

    // 0x141debcfe: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141debd0f: mov rcx, rdx
    rcx = v3342;

    // 0x141debd19: mov r12, rdx
    r12 = v3342;

    // 0x141debd31: mov rax, r10
    rax = v3397;

    // 0x141debd3f: mov rdi, r14
    rdi = v3410;

    // 0x141debd46: add rdi, r9
    rdi = v3393;

    // 0x141debd49: mov r11, rdi
    r11 = v3423;

    // 0x141debd4c: add rdi, rax
    rdi = v3403;

    // 0x141debd90: mov r8, rdi
    r8 = v3433;

    // 0x141debdd8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3342;

    // 0x141debdea: mov rax, rdx
    rax = v3657;

    // 0x141debded: mov r12, rdx
    r12 = v3657;

    // 0x141debe00: mov r10, rcx
    r10 = v3465;

    // 0x141debe71: mov rdx, rax
    rdx = v3918;

    // 0x141debe7e: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x141debe92: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x141debe9c: mov rsi, rdx
    rsi = v3925;

    // 0x141debeb9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3971;

    // 0x141debed3: add rdi, rsi
    rdi = v3958;

    // 0x141debedd: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x141debee1: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141debeef: mov rsi, rcx
    rsi = v4051;

    // 0x141debef2: mov r10, rcx
    r10 = v4051;

    // 0x141debef5: xor rsi, rax
    rsi = t1;

    // 0x141debef8: imul rsi, rax
    rsi = t2;

    // 0x141debefc: mov rcx, rsi
    rcx = v4066;

    // 0x141debeff: shr rcx, 0x3c
    rcx = t3;

    // 0x141debf03: mov rdi, rsi
    rdi = v4066;

    // 0x141debf06: shr rdi, 0x20
    rdi = t4;

    // 0x141debf0a: shr rdi, cl
    rdi = t5;

    // 0x141debf17: mov r8, r10
    r8 = v4057;

    // 0x141debf1a: xor r8, rdx
    r8 = t6;

    // 0x141debf1d: imul r8, rdx
    r8 = t7;

    // 0x141debf21: mov rcx, r8
    rcx = v4106;

    // 0x141debf24: shr rcx, 0x3c
    rcx = t8;

    // 0x141debf28: mov r9, r8
    r9 = v4106;

    // 0x141debf2b: shr r9, 0x20
    r9 = t9;

    // 0x141debf2f: shr r9, cl
    r9 = t10;

    // 0x141debf32: xor rdi, rsi
    rdi = t11;

    // 0x141debf35: imul rdi, rax
    rdi = t12;

    // 0x141debf39: xor r9, r8
    r9 = t13;

    // 0x141debf3c: imul r9, rdx
    r9 = t14;

    // 0x141debf40: xor r9, rdi
    r9 = t15;

    // 0x141debf4d: add rsi, r9
    rsi = t16;

    // 0x141debf5a: mov rdx, r10
    rdx = v4057;

    // 0x141debf5d: xor rdx, rax
    rdx = t17;

    // 0x141debf60: imul rdx, rax
    rdx = t18;

    // 0x141debf64: mov rcx, rdx
    rcx = v4185;

    // 0x141debf67: shr rcx, 0x3c
    rcx = t19;

    // 0x141debf6b: mov r8, rdx
    r8 = v4185;

    // 0x141debf6e: shr r8, 0x20
    r8 = t20;

    // 0x141debf72: shr r8, cl
    r8 = t21;

    // 0x141debf75: xor r8, rdx
    r8 = t22;

    // 0x141debf78: imul r8, rax
    r8 = t23;

    // 0x141debf7c: xor r8, rdi
    r8 = t24;

    // 0x141debf89: xor rax, r8
    rax = t25;

    // 0x141debf96: mov r8, r10
    r8 = v4057;

    // 0x141debfa0: xor r8, rdx
    r8 = t26;

    // 0x141debfa3: imul r8, rdx
    r8 = t27;

    // 0x141debfa7: mov rcx, r8
    rcx = v4263;

    // 0x141debfaa: shr rcx, 0x3c
    rcx = t28;

    // 0x141debfae: mov r9, r8
    r9 = v4263;

    // 0x141debfb1: shr r9, 0x20
    r9 = t29;

    // 0x141debfb5: shr r9, cl
    r9 = t30;

    // 0x141debfb8: xor r9, r8
    r9 = t31;

    // 0x141debfbb: imul r9, rdx
    r9 = t32;

    // 0x141debfbf: xor r9, rdi
    r9 = t33;

    // 0x141debfcc: xor rcx, r9
    rcx = t34;

    // 0x141debfd1: or rcx, rax
    rcx = t35;

    // 0x141debfd4: sete bl
    rbx = t36;

    // 0x141debfe1: mov rdx, r10
    rdx = v4057;

    // 0x141debfe4: xor rdx, rax
    rdx = t37;

    // 0x141debfe7: imul rdx, rax
    rdx = t38;

    // 0x141debfeb: mov rcx, rdx
    rcx = v4346;

    // 0x141debfee: shr rcx, 0x3c
    rcx = t39;

    // 0x141debff2: mov r8, rdx
    r8 = v4346;

    // 0x141debff5: shr r8, 0x20
    r8 = t40;

    // 0x141debff9: shr r8, cl
    r8 = t41;

    // 0x141debffc: xor r8, rdx
    r8 = t42;

    // 0x141debfff: imul r8, rax
    r8 = t43;

    // 0x141dec003: xor r8, rdi
    r8 = t44;

    // 0x141dec016: sete r9b
    r9 = t45;

    // 0x141dec024: mov rdi, r12
    rdi = v3685;

    // 0x141dec027: xor rdi, rdx
    rdi = v4412;

    // 0x141dec02e: mov rcx, rdi
    rcx = v4423;

    // 0x141dec035: mov rax, rdi
    rax = v4423;

    // 0x141dec03f: and r9d, ebx
    r9 = t46;

    // 0x141dec042: imul r9, rsi
    r9 = t47;

    // 0x141dec057: mov rdi, r12
    rdi = v3685;

    // 0x141dec05a: xor rdi, rdx
    rdi = v4475;

    // 0x141dec061: mov rcx, rdi
    rcx = v4486;

    // 0x141dec068: mov rsi, rdi
    rsi = v4486;

    // 0x141dec085: mov r10, qword ptr [rbp - 0x30]
    r10 = v3176;

    // 0x141dec09a: sub r14, r9
    r14 = t48;

    // 0x141dec09d: mov r8, r9
    r8 = v4460;

    // 0x141dec0a7: add r14, 0x69f65
    r14 = t49;

    // 0x141dec0ae: imul r14, rdx
    r14 = v4584;

    // 0x141dec0d8: mov rdx, r12
    rdx = v3685;

    // 0x141dec0db: xor rdx, rax
    rdx = v4632;

    // 0x141dec0e2: mov rcx, rdx
    rcx = v4643;

    // 0x141dec0e9: mov r9, rdx
    r9 = v4643;

    // 0x141dec126: mov rdi, r12
    rdi = v3685;

    // 0x141dec129: xor rdi, rdx
    rdi = v4728;

    // 0x141dec130: mov rcx, rdi
    rcx = v4739;

    // 0x141dec137: mov r9, rdi
    r9 = v4739;

    // 0x141dec148: mov rdx, r10
    rdx = v4541;

    // 0x141dec176: mov rbx, rcx
    rbx = v4831;

    // 0x141dec187: mov rdx, r12
    rdx = v3685;

    // 0x141dec18a: xor rdx, rax
    rdx = v4851;

    // 0x141dec191: mov rcx, rdx
    rcx = v4862;

    // 0x141dec198: mov rdi, rdx
    rdi = v4862;

    // 0x141dec1b3: add r8, r14
    r8 = t50;

    // 0x141dec1b6: mov rax, rdi
    rax = v4902;

    // 0x141dec1b9: sub rax, r8
    rax = t51;

    // 0x141dec1c6: add r12, rax
    r12 = t52;

    // 0x141dec1c9: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x141dec1da: mov rsi, rax
    rsi = v4948;

    // 0x141dec1dd: mov r10, rax
    r10 = v4948;

    // 0x141dec1e0: xor rsi, rdx
    rsi = t53;

    // 0x141dec1e3: imul rsi, rdx
    rsi = t54;

    // 0x141dec1e7: mov rcx, rsi
    rcx = v4963;

    // 0x141dec1ea: shr rcx, 0x3c
    rcx = t55;

    // 0x141dec1ee: mov rax, rsi
    rax = v4963;

    // 0x141dec1f1: shr rax, 0x20
    rax = t56;

    // 0x141dec1f5: shr rax, cl
    rax = t57;

    // 0x141dec202: mov r9, r10
    r9 = v4954;

    // 0x141dec205: mov r15, r10
    r15 = v4954;

    // 0x141dec208: xor r9, rdi
    r9 = t58;

    // 0x141dec20b: imul r9, rdi
    r9 = t59;

    // 0x141dec20f: mov rcx, r9
    rcx = v5005;

    // 0x141dec212: shr rcx, 0x3c
    rcx = t60;

    // 0x141dec216: mov r10, r9
    r10 = v5005;

    // 0x141dec219: shr r10, 0x20
    r10 = t61;

    // 0x141dec21d: shr r10, cl
    r10 = t62;

    // 0x141dec220: xor rax, rsi
    rax = t63;

    // 0x141dec223: imul rax, rdx
    rax = t64;

    // 0x141dec227: xor r10, r9
    r10 = t65;

    // 0x141dec22a: imul r10, rdi
    r10 = t66;

    // 0x141dec22e: xor r10, rax
    r10 = t67;

    // 0x141dec23b: xor rdx, r10
    rdx = t68;

    // 0x141dec248: mov rdi, r15
    rdi = v4996;

    // 0x141dec24b: xor rdi, rsi
    rdi = t69;

    // 0x141dec24e: imul rdi, rsi
    rdi = t70;

    // 0x141dec252: mov rcx, rdi
    rcx = v5083;

    // 0x141dec255: shr rcx, 0x3c
    rcx = t71;

    // 0x141dec259: mov r9, rdi
    r9 = v5083;

    // 0x141dec25c: shr r9, 0x20
    r9 = t72;

    // 0x141dec260: shr r9, cl
    r9 = t73;

    // 0x141dec263: xor r9, rdi
    r9 = t74;

    // 0x141dec266: imul r9, rsi
    r9 = t75;

    // 0x141dec26a: xor r9, rax
    r9 = t76;

    // 0x141dec277: xor rcx, r9
    rcx = t77;

    // 0x141dec27a: mov r9, r12
    r9 = v4940;

    // 0x141dec28b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2913;

    // 0x141dec292: mov r12, r8
    r12 = v4920;

    // 0x141dec295: add r12, r9
    r12 = v5167;

    // 0x141dec2a2: sub r9, r12
    r9 = t78;

    // 0x141dec2ad: imul r9, rsi
    r9 = v5179;

    // 0x141dec2b1: mov rbx, r9
    rbx = v5200;

    // 0x141dec2b4: or rcx, rdx
    rcx = t79;

    // 0x141dec2b7: sete sil
    rsi = t80;

    // 0x141dec2bb: and sil, dil
    rsi = t81;

    // 0x141dec2c8: mov rdi, r15
    rdi = v4996;

    // 0x141dec2cb: mov r11, r15
    r11 = v4996;

    // 0x141dec2d5: xor rdi, rdx
    rdi = t82;

    // 0x141dec2d8: imul rdi, rdx
    rdi = t83;

    // 0x141dec2dc: mov rcx, rdi
    rcx = v5246;

    // 0x141dec2df: shr rcx, 0x3c
    rcx = t84;

    // 0x141dec2e3: mov r9, rdi
    r9 = v5246;

    // 0x141dec2e6: shr r9, 0x20
    r9 = t85;

    // 0x141dec2ea: shr r9, cl
    r9 = t86;

    // 0x141dec2ed: xor r9, rdi
    r9 = t87;

    // 0x141dec2f0: imul r9, rdx
    r9 = t88;

    // 0x141dec2f4: xor r9, rax
    r9 = t89;

    // 0x141dec306: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x141dec30e: mov r15, qword ptr [r13 + 0x30]
    r15 = v2050;

    // 0x141dec312: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x141dec320: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141dec32e: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141dec33c: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141dec354: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2966;

    // 0x141dec360: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3082;

    // 0x141dec364: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3101;

    // 0x141dec36c: sete dil
    rdi = t90;

    // 0x141dec37a: mov r9, r11
    r9 = v5226;

    // 0x141dec37d: xor r9, rdx
    r9 = t91;

    // 0x141dec380: imul r9, rdx
    r9 = t92;

    // 0x141dec384: mov rcx, r9
    rcx = v5413;

    // 0x141dec387: shr rcx, 0x3c
    rcx = t93;

    // 0x141dec38b: mov r8, r9
    r8 = v5413;

    // 0x141dec38e: shr r8, 0x20
    r8 = t94;

    // 0x141dec392: shr r8, cl
    r8 = t95;

    // 0x141dec395: movzx ecx, sil
    rcx = t96;

    // 0x141dec399: and edi, ecx
    rdi = t97;

    // 0x141dec3a2: xor r8, r9
    r8 = t98;

    // 0x141dec3a5: imul r8, rdx
    r8 = t99;

    // 0x141dec3a9: xor r8, rax
    r8 = t100;

    // 0x141dec3b0: mov rsi, r8
    rsi = v5476;

    // 0x141dec3ba: sub rsi, r12
    rsi = t101;

    // 0x141dec3c4: sub rsi, rbx
    rsi = t102;

    // 0x141dec3d1: mov r8, r10
    r8 = v5398;

    // 0x141dec3d4: mov r9, r10
    r9 = v5398;

    // 0x141dec3d7: xor r9, r11
    r9 = v5534;

    // 0x141dec3de: mov rcx, r9
    rcx = v5547;

    // 0x141dec3e5: mov rdx, r9
    rdx = v5547;

    // 0x141dec3f9: add r10, rsi
    r10 = t103;

    // 0x141dec3fc: imul r10, rdi
    r10 = t104;

    // 0x141dec400: lea rcx, [rbx + r10]
    rcx = t105;

    // 0x141dec40b: add rcx, r12
    rcx = t106;

    // 0x141dec418: sub rbx, rcx
    rbx = t107;

    // 0x141dec42c: mov r11, r8
    r11 = v5536;

    // 0x141dec42f: xor r11, r9
    r11 = v5632;

    // 0x141dec436: mov rcx, r11
    rcx = v5643;

    // 0x141dec43d: mov rsi, r11
    rsi = v5643;

    // 0x141dec45b: mov rax, r8
    rax = v5536;

    // 0x141dec45e: xor rax, r9
    rax = v5690;

    // 0x141dec465: mov rcx, rax
    rcx = v5701;

    // 0x141dec46c: mov r11, rax
    r11 = v5701;

    // 0x141dec49a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2807;

    // 0x141dec49e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2892;

    // 0x141dec4c0: mov r11, r8
    r11 = v5536;

    // 0x141dec4ca: xor r11, rdx
    r11 = v5803;

    // 0x141dec4d1: mov rcx, r11
    rcx = v5825;

    // 0x141dec4d8: mov r9, r11
    r9 = v5825;

    // 0x141dec4e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3303;

    // 0x141dec4e6: mov r13, qword ptr [rbp - 0x50]
    r13 = v3441;

    // 0x141dec4ea: mov r12, qword ptr [rbp - 0x40]
    r12 = v4030;

    // 0x141dec527: mov rdx, r8
    rdx = v5536;

    // 0x141dec52a: xor rdx, rax
    rdx = v5919;

    // 0x141dec531: mov rcx, rdx
    rcx = v5930;

    // 0x141dec538: mov r8, rdx
    r8 = v5930;

    // 0x141dec550: mov rax, r8
    rax = v5970;

    // 0x141dec553: sub rax, qword ptr [rbp - 0x98]
    rax = t108;

    // 0x141dec55a: sub rax, qword ptr [rbp - 0xa0]
    rax = t109;

    // 0x141dec561: sub rax, r10
    rax = t110;

    // 0x141dec564: sub rax, rbx
    rax = v6006;

    // 0x141dec571: add rcx, rax
    rcx = t111;

    // 0x141dec574: mov rax, qword ptr [rbp - 0x88]
    rax = v4460;

    // 0x141dec57b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5310;

    // 0x141dec57f: add rax, rdx
    rax = t112;

    // 0x141dec586: add r14, rax
    r14 = t113;

    // 0x141dec589: add r14, qword ptr [rbp - 0xc0]
    r14 = v6055;

    // 0x141dec590: add r14, qword ptr [rbp - 0xa8]
    r14 = t114;

    // 0x141dec597: add r14, rbx
    r14 = v6071;

    // 0x141dec5a4: add rbx, r14
    rbx = t115;

    // 0x141dec5ab: add rbx, rcx
    rbx = v6089;

    // 0x141dec5b2: mov rax, qword ptr [rbp - 0x100]
    rax = v4057;

    // 0x141dec5b9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5351;

    // 0x141dec5c0: sub rsi, rax
    rsi = t116;

    // 0x141dec5c3: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x141dec5d0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5381;

    // 0x141dec5d7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4831;

    // 0x141dec5db: or rcx, qword ptr [rbp - 0x80]
    rcx = v4543;

    // 0x141dec5df: imul rcx, rsi
    rcx = v6124;

    // 0x141dec5e3: add rax, rcx
    rax = t117;

    // 0x141dec5e6: sub rdx, rax
    rdx = t118;

    // 0x141dec5e9: mov r13, qword ptr [rbp - 0x68]
    r13 = v5187;

    // 0x141dec5ed: imul rdx, r13
    rdx = v6181;

    // 0x141dec5f1: add rcx, rdx
    rcx = t119;

    // 0x141dec5f4: neg rcx
    rcx = t120;

    // 0x141dec5f7: mov rsi, rcx
    rsi = v6203;

    // 0x141dec5fa: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5447;

    // 0x141dec601: imul rsi, r10
    rsi = t121;

    // 0x141dec612: sub rdi, rax
    rdi = t122;

    // 0x141dec615: sub rdi, rdx
    rdi = t123;

    // 0x141dec618: sub rdi, rsi
    rdi = t124;

    // 0x141dec625: add r8, rdi
    r8 = t125;

    // 0x141dec628: add rdx, rax
    rdx = t126;

    // 0x141dec62b: sub rcx, rsi
    rcx = t127;

    // 0x141dec62e: add rdx, rsi
    rdx = t128;

    // 0x141dec631: mov r9, qword ptr [rbp - 0x18]
    r9 = v5777;

    // 0x141dec639: sub rcx, r8
    rcx = v6270;

    // 0x141dec63c: add rdx, r8
    rdx = v6278;

    // 0x141dec643: add rdx, rcx
    rdx = v6300;

    // 0x141dec646: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141dec660: or r8, qword ptr [rbp - 0x60]
    r8 = v2932;

    // 0x141dec664: mov rax, qword ptr [rbp - 0xd0]
    rax = v5325;

    // 0x141dec66b: sub r15, rax
    r15 = t129;

    // 0x141dec66e: mov rsi, r8
    rsi = v6364;

    // 0x141dec671: or rsi, r10
    rsi = v6213;

    // 0x141dec678: imul rsi, r15
    rsi = t130;

    // 0x141dec689: sub rdi, rax
    rdi = t131;

    // 0x141dec68c: sub rdi, rsi
    rdi = t132;

    // 0x141dec699: add r14, rdi
    r14 = t133;

    // 0x141dec69c: lea rdi, [rsi + rax]
    rdi = t134;

    // 0x141dec6a0: sub r15, rsi
    r15 = t135;

    // 0x141dec6a3: mov rsi, r9
    rsi = v6286;

    // 0x141dec6aa: add rdi, r14
    rdi = v6440;

    // 0x141dec6ad: sub r15, r14
    r15 = v6442;

    // 0x141dec6b4: add r15, rdi
    r15 = v6456;

    // 0x141dec6bc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4812;

    // 0x141dec6c3: or rcx, qword ptr [rbp - 0x120]
    rcx = v6495;

    // 0x141dec6ca: mov rax, qword ptr [rbp - 0x108]
    rax = v4619;

    // 0x141dec6d4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4706;

    // 0x141dec6de: mov r9, r10
    r9 = v6213;

    // 0x141dec6e1: or r10, rsi
    r10 = v6213;

    // 0x141dec6e4: mov rsi, r10
    rsi = v6524;

    // 0x141dec6e7: or rsi, r13
    rsi = t136;

    // 0x141dec6ea: or rcx, rsi
    rcx = t137;

    // 0x141dec6ed: or rcx, r11
    rcx = v6540;

    // 0x141dec6fa: imul rdi, rcx
    rdi = t138;

    // 0x141dec708: add r14, rdi
    r14 = t139;

    // 0x141dec70b: imul r14, qword ptr [rbp - 0x128]
    r14 = t140;

    // 0x141dec71b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5381;

    // 0x141dec71f: mov rdi, rbx
    rdi = v6585;

    // 0x141dec722: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4996;

    // 0x141dec729: or rdi, r13
    rdi = v6589;

    // 0x141dec72c: lea r14, [rbx + r13]
    r14 = v6589;

    // 0x141dec730: mov r15, r14
    r15 = v6598;

    // 0x141dec740: mov rcx, r13
    rcx = v6589;

    // 0x141dec743: and rcx, rdi
    rcx = t141;

    // 0x141dec746: and r15, rdi
    r15 = t142;

    // 0x141dec74d: shr r13, 0x25
    r13 = t143;

    // 0x141dec753: or eax, r13d
    rax = t144;

    // 0x141dec759: adc ebx, r13d
    rbx = t145;

    // 0x141dec762: sbb ebx, eax
    rbx = t146;

    // 0x141dec764: shl rbx, 0x25
    rbx = t147;

    // 0x141dec768: or rbx, r14
    rbx = v6693;

    // 0x141dec76b: or r10, r8
    r10 = v6524;

    // 0x141dec76e: mov rax, qword ptr [rbp - 0xe0]
    rax = v5338;

    // 0x141dec775: sub rax, rbx
    rax = t148;

    // 0x141dec778: or r10, r11
    r10 = v6707;

    // 0x141dec77b: imul r10, rax
    r10 = t149;

    // 0x141dec77f: add r10, rbx
    r10 = t150;

    // 0x141dec794: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3925;

    // 0x141dec79f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3342;

    // 0x141dec7a3: sub rcx, rdi
    rcx = v6756;

    // 0x141dec7a6: mov r8, qword ptr [rbp - 0x80]
    r8 = v4543;

    // 0x141dec7aa: imul rcx, r8
    rcx = v6764;

    // 0x141dec7ae: sub rax, rdi
    rax = v6758;

    // 0x141dec7b4: mov r10, qword ptr [rbp - 0x30]
    r10 = v4831;

    // 0x141dec7bc: add rax, rcx
    rax = v6774;

    // 0x141dec7bf: add rdi, rax
    rdi = v6800;

    // 0x141dec7c2: or rsi, r11
    rsi = v6533;

    // 0x141dec7c8: imul rax, rsi
    rax = t151;

    // 0x141dec7cc: add rax, rdi
    rax = t152;

    // 0x141dec7d7: mov rax, qword ptr [rbp - 0x50]
    rax = v6344;

    // 0x141dec7e1: and eax, dword ptr [rbp - 0x60]
    rax = t153;

    // 0x141dec7e4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5364;

    // 0x141dec7eb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5536;

    // 0x141dec7f2: sub rcx, rdx
    rcx = v6873;

    // 0x141dec7f5: and eax, 1
    rax = t154;

    // 0x141dec7f8: or eax, r11d
    rax = t154;

    // 0x141dec7fb: imul rax, rcx
    rax = t155;

    // 0x141dec7ff: add rax, rdx
    rax = v6900;

    // 0x141dec822: add rax, qword ptr [rbp - 0x48]
    rax = t156;

    // 0x141dec837: mov rdi, r10
    rdi = v6794;

    // 0x141dec83a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5310;

    // 0x141dec841: sub rsi, rdx
    rsi = v6960;

    // 0x141dec844: add rax, rsi
    rax = t157;

    // 0x141dec84b: mov r10, r9
    r10 = v6522;

    // 0x141dec84e: imul rax, r9
    rax = t158;

    // 0x141dec852: sub rsi, rax
    rsi = t159;

    // 0x141dec855: mov r9, rsi
    r9 = v6998;

    // 0x141dec862: add rsi, r9
    rsi = t160;

    // 0x141dec865: add rdx, rcx
    rdx = v6925;

    // 0x141dec868: add rdx, rax
    rdx = t161;

    // 0x141dec875: add rax, rdx
    rax = t162;

    // 0x141dec87c: add rax, rsi
    rax = v7036;

    // 0x141dec887: mov rax, qword ptr [rbp - 0x110]
    rax = v4902;

    // 0x141dec88e: sub rax, qword ptr [rbp - 0x88]
    rax = t163;

    // 0x141dec895: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x141dec89c: sub rax, r9
    rax = t164;

    // 0x141dec89f: mov rcx, rax
    rcx = v7079;

    // 0x141dec8ac: add rax, rcx
    rax = t165;

    // 0x141dec8af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6036;

    // 0x141dec8b3: add rdx, r9
    rdx = t166;

    // 0x141dec8c0: add rcx, rdx
    rcx = t167;

    // 0x141dec8c3: mov rsi, rdi
    rsi = v6956;

    // 0x141dec8ca: add rcx, rax
    rcx = v7111;

    // 0x141dec8df: mov rdi, r8
    rdi = v6772;

    // 0x141dec8e2: imul rcx, r8
    rcx = v7144;

    // 0x141dec8f0: imul rdi, rax
    rdi = v7152;

    // 0x141dec905: sub rdi, rdx
    rdi = v7154;

    // 0x141dec915: imul rsi, qword ptr [rbp - 0x68]
    rsi = v7182;

    // 0x141dec92a: imul rax, r10
    rax = t168;

    // 0x141dec92e: sub rdi, rax
    rdi = t169;

    // 0x141dec931: mov r10, rdi
    r10 = v7216;

    // 0x141dec93e: add rdi, r10
    rdi = t170;

    // 0x141dec946: sub r10, rdi
    r10 = v7224;

    // 0x141dec953: add r8, r10
    r8 = t171;

    // 0x141dec95d: add rcx, rdx
    rcx = v7262;

    // 0x141dec963: add rcx, rax
    rcx = t172;

    // 0x141dec966: add rcx, rdi
    rcx = v7286;

    // 0x141dec969: add rcx, r8
    rcx = v7294;

    // 0x141dec976: add rax, rcx
    rax = t173;

    // 0x141dec979: add rax, qword ptr [rbp - 0x58]
    rax = t174;

    // 0x141dec984: pop rbp
    rbp = v2057;

    // 0x140403acd: mov rsp, r12
    rsp = v6320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6312;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6476;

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
    r9 = v6735;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6835;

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
    rdx = v6904;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7360;

    // 0x14014ff7b: mov rax, rcx
    rax = v7354;

    // 0x14014ff88: mov r10, rsi
    r10 = v7488;

    // 0x14014ff8b: imul r10, r8
    r10 = t175;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7496;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t176;

    // 0x14014ff96: mov rcx, r10
    rcx = v7496;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t177;

    // 0x14014ff9d: shr rbx, cl
    rbx = t178;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7410;

    // 0x14014ffa3: xor rbx, r10
    rbx = t179;

    // 0x14014ffa6: imul rbx, r8
    rbx = t180;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t181;

    // 0x14014ffad: shl rax, 0x30
    rax = t182;

    // 0x14014ffb1: or rax, r9
    rax = t183;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t184;

    // 0x14014ffc9: neg rcx
    rcx = t185;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t186;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t187;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t188;

    // 0x14014fff8: imul rdx, rbx
    rdx = t189;

    // 0x140150003: sub r9, rdx
    r9 = t190;

    // 0x140150006: mov rdx, rax
    rdx = v7552;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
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
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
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
    *(uint8_t*)0x7fff001feecf = t212;
    *(uint8_t*)0x7fff001feece = t213;
    *(uint8_t*)0x7fff001feecd = t214;
    *(uint8_t*)0x7fff001feecc = t215;
    *(uint8_t*)0x7fff001feecb = t216;
    *(uint8_t*)0x7fff001feeca = t217;
    *(uint8_t*)0x7fff001feec9 = t218;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t233;
    *(uint8_t*)0x7fff001fef3e = t234;
    *(uint8_t*)0x7fff001fef3d = t235;
    *(uint8_t*)0x7fff001fef3c = t236;
    *(uint8_t*)0x7fff001fef3b = t237;
    *(uint8_t*)0x7fff001fef3a = t238;
    *(uint8_t*)0x7fff001fef39 = t239;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t240;
    *(uint8_t*)0x7fff001fef46 = t241;
    *(uint8_t*)0x7fff001fef45 = t242;
    *(uint8_t*)0x7fff001fef44 = t243;
    *(uint8_t*)0x7fff001fef43 = t244;
    *(uint8_t*)0x7fff001fef42 = t245;
    *(uint8_t*)0x7fff001fef41 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef97 = t254;
    *(uint8_t*)0x7fff001fef96 = t255;
    *(uint8_t*)0x7fff001fef95 = t256;
    *(uint8_t*)0x7fff001fef94 = t257;
    *(uint8_t*)0x7fff001fef93 = t258;
    *(uint8_t*)0x7fff001fef92 = t259;
    *(uint8_t*)0x7fff001fef91 = t260;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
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
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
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

    // 0x140457b1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14284f01e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14284f02f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141debb2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141debb3f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141debb70: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141debb91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe57aa67891756c61;

    // 0x141debb94: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141debba4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe57aa67891756c62;

    // 0x141debbba: cmp r14, rax
    *(bytes<0>*)<sym> = 0x886653dff6fd004;

    // 0x141debbd0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x886653dff6fd003;

    // 0x141debbd7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2932;

    // 0x141debbeb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x141debc16: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x141debc43: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3082;

    // 0x141debc4b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x141debc52: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x141debc62: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51342259aadd80bd;

    // 0x141debc68: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3146;

    // 0x141debc7b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51342259aadd80be;

    // 0x141debc81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3176;

    // 0x141debcb0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x9e;
    *(uint8_t*)0x7fff001fedfe = 0x6d;
    *(uint8_t*)0x7fff001fedfd = 0x9b;
    *(uint8_t*)0x7fff001fedfc = 0x8e;
    *(uint8_t*)0x7fff001fedfb = 0x13;
    *(uint8_t*)0x7fff001fedfa = 0xd6;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141debce7: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3303;

    // 0x141debd06: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3342;

    // 0x141debd15: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141debd53: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3441;

    // 0x141debda9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debdaf: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x3c8ba93;

    // 0x141debe09: cmp r9, r11
    *(bytes<0>*)<sym> = v3393;

    // 0x141debe0f: cmp rcx, r11
    *(bytes<0>*)<sym> = v3465;

    // 0x141debe2f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debe3d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141debe4b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfb9eb1;

    // 0x141debe9f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0xc7;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0xba;
    *(uint64_t*)0x7fff001fed18 = v3925;

    // 0x141debed9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4030;

    // 0x141debf99: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t275;
    *(uint8_t*)0x7fff001fed36 = t276;
    *(uint8_t*)0x7fff001fed35 = t277;
    *(uint8_t*)0x7fff001fed34 = t278;
    *(uint8_t*)0x7fff001fed33 = t279;
    *(uint8_t*)0x7fff001fed32 = t280;
    *(uint8_t*)0x7fff001fed31 = t281;
    *(uint64_t*)0x7fff001fed30 = v4057;

    // 0x141dec013: cmp r8, rax
    *(bytes<0>*)<sym> = t282;

    // 0x141dec03f: and r9d, ebx
    *(bytes<0>*)<sym> = t283;

    // 0x141dec07f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x68;

    // 0x141dec08c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4543;

    // 0x141dec0a0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t284;
    *(uint8_t*)0x7fff001fedae = t285;
    *(uint8_t*)0x7fff001fedad = t286;
    *(uint8_t*)0x7fff001fedac = t287;
    *(uint8_t*)0x7fff001fedab = t288;
    *(uint8_t*)0x7fff001fedaa = t289;
    *(uint8_t*)0x7fff001feda9 = t290;
    *(uint64_t*)0x7fff001feda8 = v4460;

    // 0x141dec0c7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4619;

    // 0x141dec10f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4706;

    // 0x141dec15c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbfc30d6cad005860;

    // 0x141dec162: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4812;

    // 0x141dec179: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4831;

    // 0x141dec1ac: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xab;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x90;
    *(uint8_t*)0x7fff001fed24 = 0x10;
    *(uint8_t*)0x7fff001fed23 = 0xc0;
    *(uint8_t*)0x7fff001fed22 = 0xa6;
    *(uint8_t*)0x7fff001fed21 = 0x58;
    *(uint64_t*)0x7fff001fed20 = v4902;

    // 0x141dec281: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5141;

    // 0x141dec2a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5187;

    // 0x141dec2ce: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t291;
    *(uint8_t*)0x7fff001fed5e = t292;
    *(uint8_t*)0x7fff001fed5d = t293;
    *(uint8_t*)0x7fff001fed5c = t294;
    *(uint8_t*)0x7fff001fed5b = t295;
    *(uint8_t*)0x7fff001fed5a = t296;
    *(uint8_t*)0x7fff001fed59 = t297;
    *(uint64_t*)0x7fff001fed58 = v4996;

    // 0x141dec303: cmp r9, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x141dec30a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa1;
    *(uint8_t*)0x7fff001fee26 = 0x2b;
    *(uint8_t*)0x7fff001fee25 = 0x20;
    *(uint8_t*)0x7fff001fee24 = 0xbf;
    *(uint8_t*)0x7fff001fee23 = 0xfb;
    *(uint8_t*)0x7fff001fee22 = 0x77;
    *(uint8_t*)0x7fff001fee21 = 0xb7;
    *(uint64_t*)0x7fff001fee20 = v5310;

    // 0x141dec319: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v5325;

    // 0x141dec327: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t306;
    *(uint8_t*)0x7fff001fed56 = t307;
    *(uint8_t*)0x7fff001fed55 = t308;
    *(uint8_t*)0x7fff001fed54 = t309;
    *(uint8_t*)0x7fff001fed53 = t310;
    *(uint8_t*)0x7fff001fed52 = t311;
    *(uint8_t*)0x7fff001fed51 = t312;
    *(uint64_t*)0x7fff001fed50 = v5338;

    // 0x141dec335: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t313;
    *(uint8_t*)0x7fff001fed7e = t314;
    *(uint8_t*)0x7fff001fed7d = t315;
    *(uint8_t*)0x7fff001fed7c = t316;
    *(uint8_t*)0x7fff001fed7b = t317;
    *(uint8_t*)0x7fff001fed7a = t318;
    *(uint8_t*)0x7fff001fed79 = t319;
    *(uint64_t*)0x7fff001fed78 = v5351;

    // 0x141dec343: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t320;
    *(uint8_t*)0x7fff001fed4e = t321;
    *(uint8_t*)0x7fff001fed4d = t322;
    *(uint8_t*)0x7fff001fed4c = t323;
    *(uint8_t*)0x7fff001fed4b = t324;
    *(uint8_t*)0x7fff001fed4a = t325;
    *(uint8_t*)0x7fff001fed49 = t326;
    *(uint64_t*)0x7fff001fed48 = v5364;

    // 0x141dec35c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5381;

    // 0x141dec395: movzx ecx, sil
    *(bytes<0>*)<sym> = t327;
    *(bytes<0>*)<sym> = t328;

    // 0x141dec399: and edi, ecx
    *(bytes<0>*)<sym> = t329;

    // 0x141dec39b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t330;
    *(uint8_t*)0x7fff001fed86 = t331;
    *(uint8_t*)0x7fff001fed85 = t332;
    *(uint8_t*)0x7fff001fed84 = t333;
    *(uint8_t*)0x7fff001fed83 = t334;
    *(uint8_t*)0x7fff001fed82 = t335;
    *(uint8_t*)0x7fff001fed81 = t336;
    *(uint64_t*)0x7fff001fed80 = v5447;

    // 0x141dec3ac: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t337;
    *(uint8_t*)0x7fff001fedee = t338;
    *(uint8_t*)0x7fff001feded = t339;
    *(uint8_t*)0x7fff001fedec = t340;
    *(uint8_t*)0x7fff001fedeb = t341;
    *(uint8_t*)0x7fff001fedea = t342;
    *(uint8_t*)0x7fff001fede9 = t343;
    *(uint64_t*)0x7fff001fede8 = v5476;

    // 0x141dec3b3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t344;
    *(uint8_t*)0x7fff001fed9e = t345;
    *(uint8_t*)0x7fff001fed9d = t346;
    *(uint8_t*)0x7fff001fed9c = t347;
    *(uint8_t*)0x7fff001fed9b = t348;
    *(uint8_t*)0x7fff001fed9a = t349;
    *(uint8_t*)0x7fff001fed99 = t350;
    *(uint64_t*)0x7fff001fed98 = v5169;

    // 0x141dec3bd: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t351;
    *(uint8_t*)0x7fff001fed96 = t352;
    *(uint8_t*)0x7fff001fed95 = t353;
    *(uint8_t*)0x7fff001fed94 = t354;
    *(uint8_t*)0x7fff001fed93 = t355;
    *(uint8_t*)0x7fff001fed92 = t356;
    *(uint8_t*)0x7fff001fed91 = t357;
    *(uint64_t*)0x7fff001fed90 = v5204;

    // 0x141dec404: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v5590;

    // 0x141dec4a8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5777;

    // 0x141dec4c3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5536;

    // 0x141dec4ee: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5858;

    // 0x141dec50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfbf65c958e74974;

    // 0x141dec54c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x92;
    *(uint8_t*)0x7fff001fedf6 = 0x81;
    *(uint8_t*)0x7fff001fedf5 = 0x9d;
    *(uint8_t*)0x7fff001fedf4 = 0x2d;
    *(uint8_t*)0x7fff001fedf3 = 0x43;
    *(uint8_t*)0x7fff001fedf2 = 0x5b;
    *(uint8_t*)0x7fff001fedf1 = 0xfc;
    *(uint64_t*)0x7fff001fedf0 = v5970;

    // 0x141dec582: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t365;
    *(uint8_t*)0x7fff001fee0e = t366;
    *(uint8_t*)0x7fff001fee0d = t367;
    *(uint8_t*)0x7fff001fee0c = t368;
    *(uint8_t*)0x7fff001fee0b = t369;
    *(uint8_t*)0x7fff001fee0a = t370;
    *(uint8_t*)0x7fff001fee09 = t371;
    *(uint64_t*)0x7fff001fee08 = v6036;

    // 0x141dec5ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t372;
    *(uint8_t*)0x7fff001fedde = t373;
    *(uint8_t*)0x7fff001feddd = t374;
    *(uint8_t*)0x7fff001feddc = t375;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v6101;

    // 0x141dec64a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t372;
    *(uint8_t*)0x7fff001fee46 = t373;
    *(uint8_t*)0x7fff001fee45 = t374;
    *(uint8_t*)0x7fff001fee44 = t375;
    *(uint8_t*)0x7fff001fee43 = t376;
    *(uint8_t*)0x7fff001fee42 = t377;
    *(uint8_t*)0x7fff001fee41 = t378;
    *(uint64_t*)0x7fff001fee40 = v6101;

    // 0x141dec64e: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
    *(uint64_t*)0x7fff001fee48 = v6312;

    // 0x141dec658: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6344;

    // 0x141dec674: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t386;
    *(uint8_t*)0x7fff001fedd6 = t387;
    *(uint8_t*)0x7fff001fedd5 = t388;
    *(uint8_t*)0x7fff001fedd4 = t389;
    *(uint8_t*)0x7fff001fedd3 = t334;
    *(uint8_t*)0x7fff001fedd2 = t335;
    *(uint8_t*)0x7fff001fedd1 = t336;
    *(uint64_t*)0x7fff001fedd0 = v6383;

    // 0x141dec6b7: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v6476;

    // 0x141dec713: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t397;
    *(uint8_t*)0x7fff001feeee = t398;
    *(uint8_t*)0x7fff001feeed = t399;
    *(uint8_t*)0x7fff001feeec = t400;
    *(uint8_t*)0x7fff001feeeb = t401;
    *(uint8_t*)0x7fff001feeea = t402;
    *(uint8_t*)0x7fff001feee9 = t403;
    *(uint64_t*)0x7fff001feee8 = v6570;

    // 0x141dec753: or eax, r13d
    *(bytes<0>*)<sym> = t404;

    // 0x141dec756: cmp r15, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x141dec759: adc ebx, r13d
    *(bytes<0>*)<sym> = t406;

    // 0x141dec75f: cmp r15, r14
    *(bytes<0>*)<sym> = v6621;

    // 0x141dec762: sbb ebx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x141dec782: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v6735;

    // 0x141dec7cf: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v6835;

    // 0x141dec7e1: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t422;

    // 0x141dec7f5: and eax, 1
    *(bytes<0>*)<sym> = t423;

    // 0x141dec802: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t424;
    *(uint8_t*)0x7fff001fefb6 = t425;
    *(uint8_t*)0x7fff001fefb5 = t426;
    *(uint8_t*)0x7fff001fefb4 = t427;
    *(uint8_t*)0x7fff001fefb3 = t428;
    *(uint8_t*)0x7fff001fefb2 = t429;
    *(uint8_t*)0x7fff001fefb1 = t430;
    *(uint64_t*)0x7fff001fefb0 = v6904;

    // 0x141dec87f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t431;
    *(uint8_t*)0x7fff001fefde = t432;
    *(uint8_t*)0x7fff001fefdd = t433;
    *(uint8_t*)0x7fff001fefdc = t434;
    *(uint8_t*)0x7fff001fefdb = t435;
    *(uint8_t*)0x7fff001fefda = t436;
    *(uint8_t*)0x7fff001fefd9 = t437;
    *(uint64_t*)0x7fff001fefd8 = v7048;

    // 0x141dec8cd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t438;
    *(uint8_t*)0x7fff001fefe6 = t439;
    *(uint8_t*)0x7fff001fefe5 = t440;
    *(uint8_t*)0x7fff001fefe4 = t441;
    *(uint8_t*)0x7fff001fefe3 = t442;
    *(uint8_t*)0x7fff001fefe2 = t443;
    *(uint8_t*)0x7fff001fefe1 = t444;
    *(uint64_t*)0x7fff001fefe0 = v7125;

    // 0x140403ad0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140403ad5;

    // 0x140403add: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140403ae1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t445;
    *(uint8_t*)0x7fff001feff6 = t446;
    *(uint8_t*)0x7fff001feff5 = t447;
    *(uint8_t*)0x7fff001feff4 = t448;
    *(uint8_t*)0x7fff001feff3 = t449;
    *(uint8_t*)0x7fff001feff2 = t450;
    *(uint8_t*)0x7fff001feff1 = t451;
    *(uint64_t*)0x7fff001feff0 = v7366;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t452;
    *(uint8_t*)0x7fff001fefee = t453;
    *(uint8_t*)0x7fff001fefed = t454;
    *(uint8_t*)0x7fff001fefec = t455;
    *(uint8_t*)0x7fff001fefeb = t456;
    *(uint8_t*)0x7fff001fefea = t457;
    *(uint8_t*)0x7fff001fefe9 = t458;
    *(uint64_t*)0x7fff001fefe8 = v7374;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t459;
    *(uint8_t*)0x7fff001fefe6 = t460;
    *(uint8_t*)0x7fff001fefe5 = t461;
    *(uint8_t*)0x7fff001fefe4 = t462;
    *(uint8_t*)0x7fff001fefe3 = t463;
    *(uint8_t*)0x7fff001fefe2 = t464;
    *(uint8_t*)0x7fff001fefe1 = t465;
    *(uint64_t*)0x7fff001fefe0 = v7406;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t466;
    *(uint8_t*)0x7fff001fefde = t467;
    *(uint8_t*)0x7fff001fefdd = t468;
    *(uint8_t*)0x7fff001fefdc = t469;
    *(uint8_t*)0x7fff001fefdb = t470;
    *(uint8_t*)0x7fff001fefda = t471;
    *(uint8_t*)0x7fff001fefd9 = t472;
    *(uint64_t*)0x7fff001fefd8 = v7404;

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
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;
```
