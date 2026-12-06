# Devirtualized pseudocode — chain driver_14045600a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045600a` |
| seed | `0xf298da05baa92371` |
| insns_emulated | `4000` |
| expected_insns | `896` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd250a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2185 |
| raw mem_writes | 6904 |
| stmts after lifting | 6461 |
| constant-only writes before fold | 3849 |
| constant-only writes after fold  | 3849 |
| byte-stores coalesced | 461 |
| stmts killed by DCE | 3055 |
| CSE duplicate RHS avoided | 116 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd250a8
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
  t111 = (v6006 - v5790)
  t112 = (v6022 + v6014)
  t113 = (v6032 + v6034)
  t114 = (v4592 + v6036)
  t115 = (v6063 + v5590)
  t116 = (v6071 + v5790)
  t117 = (v6087 + v6079)
  t118 = (v6122 - v6120)
  t119 = (v6120 + v6169)
  t120 = -(v6173)
  t121 = (v6169 + v6191)
  t122 = -(v6195)
  t123 = (v6211 * v6213)
  t124 = (v6221 - v6173)
  t125 = (v6228 - v6191)
  t126 = (v6236 - v6215)
  t127 = (v6252 + v6244)
  t128 = (v6191 + v6173)
  t129 = (v6203 - v6215)
  t130 = (v6262 + v6215)
  t131 = (v6270 - v6288)
  t132 = (v6278 + v6288)
  t133 = (v5323 - v6371)
  t134 = (v6383 * v6373)
  t135 = (v6407 - v6371)
  t136 = (v6414 - v6401)
  t137 = (v6430 + v6422)
  t138 = (v6401 + v6371)
  t139 = (v6373 - v6401)
  t140 = (v6440 + v6452)
  t141 = (v6442 - v6452)
  t142 = (v6213 | v6450)
  t143 = (v6531 | v6189)
  t144 = (v6515 | v6533)
  t145 = (v6554 * v6547)
  t146 = (v6560 + v6556)
  t147 = (v6562 * v2792)
  t148 = (v6612 & v6610)
  t149 = (v6600 & v6610)
  t150 = (v6589 >> 0x25)
  t151 = zext<?>(v6644)
  t152 = zext<?>(v6660)
  t153 = zext<?>(v6684)
  t154 = (v6685 << 0x25)
  t155 = (v6714 - v6700)
  t156 = (v6724 * v6716)
  t157 = (v6731 + v6700)
  t158 = (v6823 * v6816)
  t159 = (v6831 + v6808)
  t160 = zext<?>(v6865)
  t161 = zext<?>(v6885)
  t162 = (v6893 * v6877)
  t163 = (v6932 + v5476)
  t164 = (v6934 + v6968)
  t165 = (v6976 * v6522)
  t166 = (v6984 - v6994)
  t167 = (v7008 + v7006)
  t168 = (v7018 + v6994)
  t169 = (v7034 + v7026)
  t170 = (v7067 - v4460)
  t171 = (v7069 - v7077)
  t172 = (v7089 + v7087)
  t173 = (v7099 + v7077)
  t174 = (v7109 + v7101)
  t175 = (v7204 * v6992)
  t176 = (v7194 - v7212)
  t177 = (v7226 + v7224)
  t178 = (v7224 - v7236)
  t179 = (v7248 + v7240)
  t180 = (v7278 + v7212)
  t181 = (v7286 + v7236)
  t182 = (v7310 + v7302)
  t183 = (v7312 + v6101)
  t184 = zext<?>(v8134)
  t185 = zext<?>(v8211)
  t186 = zext<?>(v8288)
  t187 = zext<?>(v8441)
  t188 = zext<?>(v8670)
  t189 = zext<?>(v8709)
  t190 = zext<?>(v8786)
  t191 = zext<?>(v8901)
  t192 = zext<?>(v8940)
  t193 = zext<?>(v8979)
  t194 = (v9295 ^ v9148)
  t195 = zext<?>(v9311)
  t196 = ((v9309 == 1) ? v9201 : v9312)
  t197 = ((v9309 == 1) ? v9318 : v9316)
  t198 = ((v9309 == 1) ? v9335 : v9333)
  t199 = ((v9309 == 1) ? v9335 : v9352)
  t200 = ((v9309 == 0) ? v9297 : v9197)
  t201 = ((v9309 == 0) ? v9205 : v9203)
  t202 = ((v9309 == 1) ? v9205 : v9384)
  t203 = ((v9404 == 1) ? v9152 : v9388)
  t204 = ((v9404 == 1) ? v9148 : v9297)
  t205 = ((v9404 == 1) ? v9165 : v9148)
  t206 = ((v9404 == 1) ? v9182 : v9392)
  t207 = ((v9426 == 1) ? v9135 : v9414)
  t208 = ((v9435 == 1) ? v9439 : v9437)
  t209 = zext<?>(v9786)
  t210 = zext<?>(v9877)
  t211 = zext<?>(v9908)
  t212 = zext<?>(v9939)
  t213 = zext<?>(v10030)
  t214 = zext<?>(v10091)
  t215 = zext<?>(v10122)
  t216 = zext<?>(v10303)
  t217 = zext<?>(v10424)
  t218 = zext<?>(v10485)
  t219 = zext<?>(v10546)
  t220 = (v14407 - v14400)
  t221 = (v14409 - v14475)
  t222 = (v14642 - v14635)
  t223 = (v14644 + v14652)
  t224 = (v14678 - v14668)
  t225 = (v14680 + v14652)
  t226 = (v14654 - v14700)
  t227 = (v14676 - v14726)
  t228 = (v14751 - v14696)
  t229 = (v14775 + v14767)
  t230 = (v14696 + v14668)
  t231 = (v14831 + v14823)
  t232 = (v14877 - v14879)
  t233 = (v14881 - v14364)
  t234 = (v14897 + v14889)
  t235 = (v14949 + v14733)
  t236 = concat(extract<63:8>(v14943), 0x92)
  t237 = concat(extract<63:8>(v14943), 0x93)
  t238 = (v14743 + v14995)
  t239 = (v14947 + v15248)
  t240 = (v15592 - v15585)
  t241 = (v15620 & v15618)
  t242 = (v15556 & v15618)
  t243 = (v15545 >> 0x29)
  t244 = zext<?>(v15654)
  t245 = zext<?>(v15670)
  t246 = zext<?>(v15694)
  t247 = (v15695 << 0x29)
  t248 = (v15790 - v15616)
  t249 = (v15717 - v15811)
  t250 = (v15616 + v15811)
  t251 = (v16018 - v15811)
  t252 = (v16623 - v15710)
  t253 = (v16616 - v15710)
  t254 = (v16653 + v16645)
  t255 = concat(extract<63:8>(v16848), 0x1)
  t256 = (v17332 * v17330)
  t257 = (v17338 >> 0x20)
  t258 = (v17347 >> 0x3c)
  t259 = (v17340 >> (zext<64>(extract<7:0>(v17349)) & 0x3f))
  t260 = (v17356 ^ v17334)
  t261 = (v17365 * v17330)
  t262 = (v17372 ^ v17326)
  t263 = (v17397 * v17376)
  t264 = -(v17399)
  t265 = (v17415 * v17376)
  t266 = (v17421 ^ v17326)
  t267 = (v17423 ^ v17417)
  t268 = (v17437 * v17376)
  t269 = (v17443 - v17439)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v4057)
  t355 = extract<55:48>(v4057)
  t356 = extract<47:40>(v4057)
  t357 = extract<39:32>(v4057)
  t358 = extract<31:24>(v4057)
  t359 = extract<23:16>(v4057)
  t360 = extract<15:8>(v4057)
  t361 = (v4386 - v4393)
  t362 = (extract<31:0>(v4410) & extract<31:0>(v4333))
  t363 = extract<63:56>(v4460)
  t364 = extract<55:48>(v4460)
  t365 = extract<47:40>(v4460)
  t366 = extract<39:32>(v4460)
  t367 = extract<31:24>(v4460)
  t368 = extract<23:16>(v4460)
  t369 = extract<15:8>(v4460)
  t370 = extract<63:56>(v4996)
  t371 = extract<55:48>(v4996)
  t372 = extract<47:40>(v4996)
  t373 = extract<39:32>(v4996)
  t374 = extract<31:24>(v4996)
  t375 = extract<23:16>(v4996)
  t376 = extract<15:8>(v4996)
  t377 = (v5286 - v5293)
  t378 = extract<63:56>(v5325)
  t379 = extract<55:48>(v5325)
  t380 = extract<47:40>(v5325)
  t381 = extract<39:32>(v5325)
  t382 = extract<31:24>(v5325)
  t383 = extract<23:16>(v5325)
  t384 = extract<15:8>(v5325)
  t385 = extract<63:56>(v5338)
  t386 = extract<55:48>(v5338)
  t387 = extract<47:40>(v5338)
  t388 = extract<39:32>(v5338)
  t389 = extract<31:24>(v5338)
  t390 = extract<23:16>(v5338)
  t391 = extract<15:8>(v5338)
  t392 = extract<63:56>(v5351)
  t393 = extract<55:48>(v5351)
  t394 = extract<47:40>(v5351)
  t395 = extract<39:32>(v5351)
  t396 = extract<31:24>(v5351)
  t397 = extract<23:16>(v5351)
  t398 = extract<15:8>(v5351)
  t399 = extract<63:56>(v5364)
  t400 = extract<55:48>(v5364)
  t401 = extract<47:40>(v5364)
  t402 = extract<39:32>(v5364)
  t403 = extract<31:24>(v5364)
  t404 = extract<23:16>(v5364)
  t405 = extract<15:8>(v5364)
  t406 = (((v5211 == 1) ? 0x1 : 0x0) & 0x1)
  t407 = zext<?>(v5442)
  t408 = (extract<31:0>(v5400) & v5443)
  t409 = extract<63:56>(v5447)
  t410 = extract<55:48>(v5447)
  t411 = extract<47:40>(v5447)
  t412 = extract<39:32>(v5447)
  t413 = extract<31:24>(v5446)
  t414 = extract<23:16>(v5446)
  t415 = extract<15:8>(v5446)
  t416 = extract<63:56>(v5476)
  t417 = extract<55:48>(v5476)
  t418 = extract<47:40>(v5476)
  t419 = extract<39:32>(v5476)
  t420 = extract<31:24>(v5476)
  t421 = extract<23:16>(v5476)
  t422 = extract<15:8>(v5476)
  t423 = extract<63:56>(v5169)
  t424 = extract<55:48>(v5169)
  t425 = extract<47:40>(v5169)
  t426 = extract<39:32>(v5169)
  t427 = extract<31:24>(v5169)
  t428 = extract<23:16>(v5169)
  t429 = extract<15:8>(v5169)
  t430 = extract<63:56>(v5204)
  t431 = extract<55:48>(v5204)
  t432 = extract<47:40>(v5204)
  t433 = extract<39:32>(v5204)
  t434 = extract<31:24>(v5204)
  t435 = extract<23:16>(v5204)
  t436 = extract<15:8>(v5204)
  t437 = extract<63:56>(v5590)
  t438 = extract<55:48>(v5590)
  t439 = extract<47:40>(v5590)
  t440 = extract<39:32>(v5590)
  t441 = extract<31:24>(v5590)
  t442 = extract<23:16>(v5590)
  t443 = extract<15:8>(v5590)
  t444 = extract<63:56>(v6036)
  t445 = extract<55:48>(v6036)
  t446 = extract<47:40>(v6036)
  t447 = extract<39:32>(v6036)
  t448 = extract<31:24>(v6036)
  t449 = extract<23:16>(v6036)
  t450 = extract<15:8>(v6036)
  t451 = extract<63:56>(v6101)
  t452 = extract<55:48>(v6101)
  t453 = extract<47:40>(v6101)
  t454 = extract<39:32>(v6101)
  t455 = extract<31:24>(v6101)
  t456 = extract<23:16>(v6101)
  t457 = extract<15:8>(v6101)
  t458 = extract<63:56>(v6312)
  t459 = extract<55:48>(v6312)
  t460 = extract<47:40>(v6312)
  t461 = extract<39:32>(v6312)
  t462 = extract<31:24>(v6312)
  t463 = extract<23:16>(v6312)
  t464 = extract<15:8>(v6312)
  t465 = extract<63:56>(v6383)
  t466 = extract<55:48>(v6383)
  t467 = extract<47:40>(v6383)
  t468 = extract<39:32>(v6383)
  t469 = extract<63:56>(v6476)
  t470 = extract<55:48>(v6476)
  t471 = extract<47:40>(v6476)
  t472 = extract<39:32>(v6476)
  t473 = extract<31:24>(v6476)
  t474 = extract<23:16>(v6476)
  t475 = extract<15:8>(v6476)
  t476 = extract<63:56>(v6570)
  t477 = extract<55:48>(v6570)
  t478 = extract<47:40>(v6570)
  t479 = extract<39:32>(v6570)
  t480 = extract<31:24>(v6570)
  t481 = extract<23:16>(v6570)
  t482 = extract<15:8>(v6570)
  t483 = extract<31:0>(v6635)
  t484 = (v6621 - v6614)
  t485 = (extract<31:0>(v6635) + zext<?>(v6654))
  t486 = (v6660 - (v6644 + zext<?>(v6678)))
  t487 = extract<63:56>(v6735)
  t488 = extract<55:48>(v6735)
  t489 = extract<47:40>(v6735)
  t490 = extract<39:32>(v6735)
  t491 = extract<31:24>(v6735)
  t492 = extract<23:16>(v6735)
  t493 = extract<15:8>(v6735)
  t494 = extract<63:56>(v6835)
  t495 = extract<55:48>(v6835)
  t496 = extract<47:40>(v6835)
  t497 = extract<39:32>(v6835)
  t498 = extract<31:24>(v6835)
  t499 = extract<23:16>(v6835)
  t500 = extract<15:8>(v6835)
  t501 = (0x4a & v5446)
  t502 = (v6865 & 0x1)
  t503 = extract<63:56>(v6904)
  t504 = extract<55:48>(v6904)
  t505 = extract<47:40>(v6904)
  t506 = extract<39:32>(v6904)
  t507 = extract<31:24>(v6904)
  t508 = extract<23:16>(v6904)
  t509 = extract<15:8>(v6904)
  t510 = extract<63:56>(v7048)
  t511 = extract<55:48>(v7048)
  t512 = extract<47:40>(v7048)
  t513 = extract<39:32>(v7048)
  t514 = extract<31:24>(v7048)
  t515 = extract<23:16>(v7048)
  t516 = extract<15:8>(v7048)
  t517 = extract<63:56>(v7125)
  t518 = extract<55:48>(v7125)
  t519 = extract<47:40>(v7125)
  t520 = extract<39:32>(v7125)
  t521 = extract<31:24>(v7125)
  t522 = extract<23:16>(v7125)
  t523 = extract<15:8>(v7125)
  t524 = extract<63:56>(v7354)
  t525 = extract<55:48>(v7354)
  t526 = extract<47:40>(v7354)
  t527 = extract<39:32>(v7354)
  t528 = extract<31:24>(v7354)
  t529 = extract<23:16>(v7354)
  t530 = extract<15:8>(v7354)
  t531 = extract<63:56>(v7360)
  t532 = extract<55:48>(v7360)
  t533 = extract<47:40>(v7360)
  t534 = extract<39:32>(v7360)
  t535 = extract<31:24>(v7360)
  t536 = extract<23:16>(v7360)
  t537 = extract<15:8>(v7360)
  t538 = extract<63:56>(v7366)
  t539 = extract<55:48>(v7366)
  t540 = extract<47:40>(v7366)
  t541 = extract<39:32>(v7366)
  t542 = extract<31:24>(v7366)
  t543 = extract<23:16>(v7366)
  t544 = extract<15:8>(v7366)
  t545 = extract<63:56>(v7374)
  t546 = extract<55:48>(v7374)
  t547 = extract<47:40>(v7374)
  t548 = extract<39:32>(v7374)
  t549 = extract<31:24>(v7374)
  t550 = extract<23:16>(v7374)
  t551 = extract<15:8>(v7374)
  t552 = extract<63:56>(v7386)
  t553 = extract<55:48>(v7386)
  t554 = extract<47:40>(v7386)
  t555 = extract<39:32>(v7386)
  t556 = extract<31:24>(v7386)
  t557 = extract<23:16>(v7386)
  t558 = extract<15:8>(v7386)
  t559 = extract<63:56>(v7654)
  t560 = extract<55:48>(v7654)
  t561 = extract<47:40>(v7654)
  t562 = extract<39:32>(v7654)
  t563 = extract<31:24>(v7654)
  t564 = extract<23:16>(v7654)
  t565 = extract<15:8>(v7654)
  t566 = extract<63:56>(v7701)
  t567 = extract<55:48>(v7701)
  t568 = extract<47:40>(v7701)
  t569 = extract<39:32>(v7701)
  t570 = extract<31:24>(v7701)
  t571 = extract<23:16>(v7701)
  t572 = extract<15:8>(v7701)
  t573 = extract<63:56>(v7404)
  t574 = extract<55:48>(v7404)
  t575 = extract<47:40>(v7404)
  t576 = extract<39:32>(v7404)
  t577 = extract<31:24>(v7404)
  t578 = extract<23:16>(v7404)
  t579 = extract<15:8>(v7404)
  t580 = extract<63:56>(v7384)
  t581 = extract<55:48>(v7384)
  t582 = extract<47:40>(v7384)
  t583 = extract<39:32>(v7384)
  t584 = extract<31:24>(v7384)
  t585 = extract<23:16>(v7384)
  t586 = extract<15:8>(v7384)
  t587 = extract<63:56>(v7779)
  t588 = extract<55:48>(v7779)
  t589 = extract<47:40>(v7779)
  t590 = extract<39:32>(v7779)
  t591 = extract<31:24>(v7779)
  t592 = extract<23:16>(v7779)
  t593 = extract<15:8>(v7779)
  t594 = extract<63:56>(v7388)
  t595 = extract<55:48>(v7388)
  t596 = extract<47:40>(v7388)
  t597 = extract<39:32>(v7388)
  t598 = extract<31:24>(v7388)
  t599 = extract<23:16>(v7388)
  t600 = extract<15:8>(v7388)
  t601 = extract<63:56>(v7390)
  t602 = extract<55:48>(v7390)
  t603 = extract<47:40>(v7390)
  t604 = extract<39:32>(v7390)
  t605 = extract<31:24>(v7390)
  t606 = extract<23:16>(v7390)
  t607 = extract<15:8>(v7390)
  t608 = extract<63:56>(v7396)
  t609 = extract<55:48>(v7396)
  t610 = extract<47:40>(v7396)
  t611 = extract<39:32>(v7396)
  t612 = extract<31:24>(v7396)
  t613 = extract<23:16>(v7396)
  t614 = extract<15:8>(v7396)
  t615 = extract<63:56>(v7776)
  t616 = extract<55:48>(v7776)
  t617 = extract<47:40>(v7776)
  t618 = extract<39:32>(v7776)
  t619 = extract<31:24>(v7776)
  t620 = extract<23:16>(v7776)
  t621 = extract<15:8>(v7776)
  t622 = extract<63:56>(v7406)
  t623 = extract<55:48>(v7406)
  t624 = extract<47:40>(v7406)
  t625 = extract<39:32>(v7406)
  t626 = extract<31:24>(v7406)
  t627 = extract<23:16>(v7406)
  t628 = extract<15:8>(v7406)
  t629 = extract<63:56>(v7410)
  t630 = extract<55:48>(v7410)
  t631 = extract<47:40>(v7410)
  t632 = extract<39:32>(v7410)
  t633 = extract<31:24>(v7410)
  t634 = extract<23:16>(v7410)
  t635 = extract<15:8>(v7410)
  t636 = concat(v7467, v7468, v7469, v7470, v7471, v7472, v7473, v7474, v7448, v7449, v7450, v7451, v7452, v7453, v7454, v7455)
  t637 = concat(v7497, v7498, v7499, v7500, v7501, v7502, v7503, v7504, v7478, v7479, v7480, v7481, v7482, v7483, v7484, v7485)
  t638 = concat(v7538, v7539, v7540, v7541, v7542, v7543, v7544, v7545, v7527, v7528, v7529, v7530, v7531, v7532, v7533, v7534)
  t639 = concat(v7644, v7645, v7646, v7647, v7648, v7649, v7650, v7651, v7606, v7607, v7608, v7609, v7610, v7611, v7612, v7613)
  t640 = concat(v7834, v7835, v7836, v7837, v7838, v7839, v7840, v7841, v7823, v7824, v7825, v7826, v7827, v7828, v7829, v7830)
  t641 = concat(v7856, v7857, v7858, v7859, v7860, v7861, v7862, v7863, v7845, v7846, v7847, v7848, v7849, v7850, v7851, v7852)
  t642 = concat(v7897, v7898, v7899, v7900, v7901, v7902, v7903, v7904, v7878, v7879, v7880, v7881, v7882, v7883, v7884, v7885)
  t643 = concat(v7957, v7958, v7959, v7960, v7961, v7962, v7963, v7964, v7938, v7939, v7940, v7941, v7942, v7943, v7944, v7945)
  t644 = concat(v7987, v7988, v7989, v7990, v7991, v7992, v7993, v7994, v7968, v7969, v7970, v7971, v7972, v7973, v7974, v7975)
  t645 = concat(v7998, v7999, v8000, v8001, v8002, v8003, v8004, v8005, v7979, v7980, v7981, v7982, v7983, v7984, v7985, v7986)
  t646 = extract<63:56>(v9135)
  t647 = extract<55:48>(v9135)
  t648 = extract<47:40>(v9135)
  t649 = extract<39:32>(v9135)
  t650 = extract<31:24>(v9135)
  t651 = extract<23:16>(v9135)
  t652 = extract<15:8>(v9135)
  t653 = extract<63:56>(v9152)
  t654 = extract<55:48>(v9152)
  t655 = extract<47:40>(v9152)
  t656 = extract<39:32>(v9152)
  t657 = extract<31:24>(v9152)
  t658 = extract<23:16>(v9152)
  t659 = extract<15:8>(v9152)
  t660 = extract<63:56>(v9165)
  t661 = extract<55:48>(v9165)
  t662 = extract<47:40>(v9165)
  t663 = extract<39:32>(v9165)
  t664 = extract<31:24>(v9165)
  t665 = extract<23:16>(v9165)
  t666 = extract<15:8>(v9165)
  t667 = extract<63:56>(v9182)
  t668 = extract<55:48>(v9182)
  t669 = extract<47:40>(v9182)
  t670 = extract<39:32>(v9182)
  t671 = extract<31:24>(v9182)
  t672 = extract<23:16>(v9182)
  t673 = extract<15:8>(v9182)
  t674 = extract<63:56>(v9197)
  t675 = extract<55:48>(v9197)
  t676 = extract<47:40>(v9197)
  t677 = extract<39:32>(v9197)
  t678 = extract<31:24>(v9197)
  t679 = extract<23:16>(v9197)
  t680 = extract<15:8>(v9197)
  t681 = extract<63:56>(v9195)
  t682 = extract<55:48>(v9195)
  t683 = extract<47:40>(v9195)
  t684 = extract<39:32>(v9195)
  t685 = extract<31:24>(v9195)
  t686 = extract<23:16>(v9195)
  t687 = extract<15:8>(v9195)
  t688 = extract<63:56>(v9203)
  t689 = extract<55:48>(v9203)
  t690 = extract<47:40>(v9203)
  t691 = extract<39:32>(v9203)
  t692 = extract<31:24>(v9203)
  t693 = extract<23:16>(v9203)
  t694 = extract<15:8>(v9203)
  t695 = extract<63:56>(v9199)
  t696 = extract<55:48>(v9199)
  t697 = extract<47:40>(v9199)
  t698 = extract<39:32>(v9199)
  t699 = extract<31:24>(v9199)
  t700 = extract<23:16>(v9199)
  t701 = extract<15:8>(v9199)
  t702 = extract<63:56>(v9201)
  t703 = extract<55:48>(v9201)
  t704 = extract<47:40>(v9201)
  t705 = extract<39:32>(v9201)
  t706 = extract<31:24>(v9201)
  t707 = extract<23:16>(v9201)
  t708 = extract<15:8>(v9201)
  t709 = extract<31:0>(v9135)
  t710 = extract<63:56>(v9356)
  t711 = extract<55:48>(v9356)
  t712 = extract<47:40>(v9356)
  t713 = extract<39:32>(v9356)
  t714 = extract<31:24>(v9356)
  t715 = extract<23:16>(v9356)
  t716 = extract<15:8>(v9356)
  t717 = extract<63:56>(v9369)
  t718 = extract<55:48>(v9369)
  t719 = extract<47:40>(v9369)
  t720 = extract<39:32>(v9369)
  t721 = extract<31:24>(v9369)
  t722 = extract<23:16>(v9369)
  t723 = extract<15:8>(v9369)
  t724 = extract<63:56>(v9428)
  t725 = extract<55:48>(v9428)
  t726 = extract<47:40>(v9428)
  t727 = extract<39:32>(v9428)
  t728 = extract<31:24>(v9428)
  t729 = extract<23:16>(v9428)
  t730 = extract<15:8>(v9428)
  t731 = extract<63:56>(v9408)
  t732 = extract<55:48>(v9408)
  t733 = extract<47:40>(v9408)
  t734 = extract<39:32>(v9408)
  t735 = extract<31:24>(v9408)
  t736 = extract<23:16>(v9408)
  t737 = extract<15:8>(v9408)
  t738 = extract<63:56>(v9406)
  t739 = extract<55:48>(v9406)
  t740 = extract<47:40>(v9406)
  t741 = extract<39:32>(v9406)
  t742 = extract<31:24>(v9406)
  t743 = extract<23:16>(v9406)
  t744 = extract<15:8>(v9406)
  t745 = extract<63:56>(v9410)
  t746 = extract<55:48>(v9410)
  t747 = extract<47:40>(v9410)
  t748 = extract<39:32>(v9410)
  t749 = extract<31:24>(v9410)
  t750 = extract<23:16>(v9410)
  t751 = extract<15:8>(v9410)
  t752 = extract<63:56>(v9412)
  t753 = extract<55:48>(v9412)
  t754 = extract<47:40>(v9412)
  t755 = extract<39:32>(v9412)
  t756 = extract<31:24>(v9412)
  t757 = extract<23:16>(v9412)
  t758 = extract<15:8>(v9412)
  t759 = extract<63:56>(v9547)
  t760 = extract<55:48>(v9547)
  t761 = extract<47:40>(v9547)
  t762 = extract<39:32>(v9547)
  t763 = extract<31:24>(v9547)
  t764 = extract<23:16>(v9547)
  t765 = extract<15:8>(v9547)
  t766 = extract<63:56>(v9314)
  t767 = extract<55:48>(v9314)
  t768 = extract<47:40>(v9314)
  t769 = extract<39:32>(v9314)
  t770 = extract<31:24>(v9314)
  t771 = extract<23:16>(v9314)
  t772 = extract<15:8>(v9314)
  t773 = extract<63:56>(v9571)
  t774 = extract<55:48>(v9571)
  t775 = extract<47:40>(v9571)
  t776 = extract<39:32>(v9571)
  t777 = extract<31:24>(v9571)
  t778 = extract<23:16>(v9571)
  t779 = extract<15:8>(v9571)
  t780 = extract<63:56>(v9386)
  t781 = extract<55:48>(v9386)
  t782 = extract<47:40>(v9386)
  t783 = extract<39:32>(v9386)
  t784 = extract<31:24>(v9386)
  t785 = extract<23:16>(v9386)
  t786 = extract<15:8>(v9386)
  t787 = extract<63:56>(v9635)
  t788 = extract<55:48>(v9635)
  t789 = extract<47:40>(v9635)
  t790 = extract<39:32>(v9635)
  t791 = extract<31:24>(v9635)
  t792 = extract<23:16>(v9635)
  t793 = extract<15:8>(v9635)
  t794 = extract<63:56>(v9629)
  t795 = extract<55:48>(v9629)
  t796 = extract<47:40>(v9629)
  t797 = extract<39:32>(v9629)
  t798 = extract<31:24>(v9629)
  t799 = extract<23:16>(v9629)
  t800 = extract<15:8>(v9629)
  t801 = extract<63:56>(v9633)
  t802 = extract<55:48>(v9633)
  t803 = extract<47:40>(v9633)
  t804 = extract<39:32>(v9633)
  t805 = extract<31:24>(v9633)
  t806 = extract<23:16>(v9633)
  t807 = extract<15:8>(v9633)
  t808 = extract<63:56>(v9625)
  t809 = extract<55:48>(v9625)
  t810 = extract<47:40>(v9625)
  t811 = extract<39:32>(v9625)
  t812 = extract<31:24>(v9625)
  t813 = extract<23:16>(v9625)
  t814 = extract<15:8>(v9625)
  t815 = extract<63:56>(v9623)
  t816 = extract<55:48>(v9623)
  t817 = extract<47:40>(v9623)
  t818 = extract<39:32>(v9623)
  t819 = extract<31:24>(v9623)
  t820 = extract<23:16>(v9623)
  t821 = extract<15:8>(v9623)
  t822 = extract<63:56>(v9627)
  t823 = extract<55:48>(v9627)
  t824 = extract<47:40>(v9627)
  t825 = extract<39:32>(v9627)
  t826 = extract<31:24>(v9627)
  t827 = extract<23:16>(v9627)
  t828 = extract<15:8>(v9627)
  t829 = extract<63:56>(v9637)
  t830 = extract<55:48>(v9637)
  t831 = extract<47:40>(v9637)
  t832 = extract<39:32>(v9637)
  t833 = extract<31:24>(v9637)
  t834 = extract<23:16>(v9637)
  t835 = extract<15:8>(v9637)
  t836 = concat(v9728, v9729, v9730, v9731, v9732, v9733, v9734, v9735, v9717, v9718, v9719, v9720, v9721, v9722, v9723, v9724)
  t837 = concat(v9585, v9586, v9587, v9588, v9589, v9590, v9591, v9592, v8991, v8992, v8993, v8994, v8995, v8996, v8997, v8998)
  t838 = concat(v8944, v8945, v8946, v8947, v8948, v8949, v8950, v8951, v9706, v9707, v9708, v9709, v9710, v9711, v9712, v9713)
  t839 = concat(v9695, v9696, v9697, v9698, v9699, v9700, v9701, v9702, v8913, v8914, v8915, v8916, v8917, v8918, v8919, v8920)
  t840 = concat(v9684, v9685, v9686, v9687, v9688, v9689, v9690, v9691, v8798, v8799, v8800, v8801, v8802, v8803, v8804, v8805)
  t841 = concat(v9550, v9551, v9552, v9553, v9554, v9555, v9556, v9557, v9673, v9674, v9675, v9676, v9677, v9678, v9679, v9680)
  t842 = concat(v9537, v9538, v9539, v9540, v9541, v9542, v9543, v9544, v9526, v9527, v9528, v9529, v9530, v9531, v9532, v9533)
  t843 = concat(v8445, v8446, v8447, v8448, v8449, v8450, v8451, v8452, v9662, v9663, v9664, v9665, v9666, v9667, v9668, v9669)
  t844 = concat(v9651, v9652, v9653, v9654, v9655, v9656, v9657, v9658, v9640, v9641, v9642, v9643, v9644, v9645, v9646, v9647)
  t845 = concat(v9474, v9475, v9476, v9477, v9478, v9479, v9480, v9481, v8223, v8224, v8225, v8226, v8227, v8228, v8229, v8230)
  t846 = concat(v8138, v8139, v8140, v8141, v8142, v8143, v8144, v8145, v9463, v9464, v9465, v9466, v9467, v9468, v9469, v9470)
  t847 = extract<63:56>(v10597)
  t848 = extract<55:48>(v10597)
  t849 = extract<47:40>(v10597)
  t850 = extract<39:32>(v10597)
  t851 = extract<31:24>(v10597)
  t852 = extract<23:16>(v10597)
  t853 = extract<15:8>(v10597)
  t854 = extract<63:56>(v10635)
  t855 = extract<55:48>(v10635)
  t856 = extract<47:40>(v10635)
  t857 = extract<39:32>(v10635)
  t858 = extract<31:24>(v10635)
  t859 = extract<23:16>(v10635)
  t860 = extract<15:8>(v10635)
  t861 = extract<63:56>(v10641)
  t862 = extract<55:48>(v10641)
  t863 = extract<47:40>(v10641)
  t864 = extract<39:32>(v10641)
  t865 = extract<31:24>(v10641)
  t866 = extract<23:16>(v10641)
  t867 = extract<15:8>(v10641)
  t868 = extract<63:56>(v10647)
  t869 = extract<55:48>(v10647)
  t870 = extract<47:40>(v10647)
  t871 = extract<39:32>(v10647)
  t872 = extract<31:24>(v10647)
  t873 = extract<23:16>(v10647)
  t874 = extract<15:8>(v10647)
  t875 = extract<63:56>(v10655)
  t876 = extract<55:48>(v10655)
  t877 = extract<47:40>(v10655)
  t878 = extract<39:32>(v10655)
  t879 = extract<31:24>(v10655)
  t880 = extract<23:16>(v10655)
  t881 = extract<15:8>(v10655)
  t882 = extract<63:56>(v10685)
  t883 = extract<55:48>(v10685)
  t884 = extract<47:40>(v10685)
  t885 = extract<39:32>(v10685)
  t886 = extract<31:24>(v10685)
  t887 = extract<23:16>(v10685)
  t888 = extract<15:8>(v10685)
  t889 = extract<63:56>(v10665)
  t890 = extract<55:48>(v10665)
  t891 = extract<47:40>(v10665)
  t892 = extract<39:32>(v10665)
  t893 = extract<31:24>(v10665)
  t894 = extract<23:16>(v10665)
  t895 = extract<15:8>(v10665)
  t896 = extract<63:56>(v10669)
  t897 = extract<55:48>(v10669)
  t898 = extract<47:40>(v10669)
  t899 = extract<39:32>(v10669)
  t900 = extract<31:24>(v10669)
  t901 = extract<23:16>(v10669)
  t902 = extract<15:8>(v10669)
  t903 = extract<63:56>(v10671)
  t904 = extract<55:48>(v10671)
  t905 = extract<47:40>(v10671)
  t906 = extract<39:32>(v10671)
  t907 = extract<31:24>(v10671)
  t908 = extract<23:16>(v10671)
  t909 = extract<15:8>(v10671)
  t910 = extract<63:56>(v10677)
  t911 = extract<55:48>(v10677)
  t912 = extract<47:40>(v10677)
  t913 = extract<39:32>(v10677)
  t914 = extract<31:24>(v10677)
  t915 = extract<23:16>(v10677)
  t916 = extract<15:8>(v10677)
  t917 = extract<63:56>(v11046)
  t918 = extract<55:48>(v11046)
  t919 = extract<47:40>(v11046)
  t920 = extract<39:32>(v11046)
  t921 = extract<31:24>(v11046)
  t922 = extract<23:16>(v11046)
  t923 = extract<15:8>(v11046)
  t924 = extract<63:56>(v10687)
  t925 = extract<55:48>(v10687)
  t926 = extract<47:40>(v10687)
  t927 = extract<39:32>(v10687)
  t928 = extract<31:24>(v10687)
  t929 = extract<23:16>(v10687)
  t930 = extract<15:8>(v10687)
  t931 = extract<63:56>(v10691)
  t932 = extract<55:48>(v10691)
  t933 = extract<47:40>(v10691)
  t934 = extract<39:32>(v10691)
  t935 = extract<31:24>(v10691)
  t936 = extract<23:16>(v10691)
  t937 = extract<15:8>(v10691)
  t938 = extract<63:56>(v11448)
  t939 = extract<55:48>(v11448)
  t940 = extract<47:40>(v11448)
  t941 = extract<39:32>(v11448)
  t942 = extract<31:24>(v11448)
  t943 = extract<23:16>(v11448)
  t944 = extract<15:8>(v11448)
  t945 = extract<63:56>(v11461)
  t946 = extract<55:48>(v11461)
  t947 = extract<47:40>(v11461)
  t948 = extract<39:32>(v11461)
  t949 = extract<31:24>(v11461)
  t950 = extract<23:16>(v11461)
  t951 = extract<15:8>(v11461)
  t952 = extract<63:56>(v11474)
  t953 = extract<55:48>(v11474)
  t954 = extract<47:40>(v11474)
  t955 = extract<39:32>(v11474)
  t956 = extract<31:24>(v11474)
  t957 = extract<23:16>(v11474)
  t958 = extract<15:8>(v11474)
  t959 = extract<63:56>(v11578)
  t960 = extract<55:48>(v11578)
  t961 = extract<47:40>(v11578)
  t962 = extract<39:32>(v11578)
  t963 = extract<31:24>(v11578)
  t964 = extract<23:16>(v11578)
  t965 = extract<15:8>(v11578)
  t966 = extract<63:56>(v11597)
  t967 = extract<55:48>(v11597)
  t968 = extract<47:40>(v11597)
  t969 = extract<39:32>(v11597)
  t970 = extract<31:24>(v11597)
  t971 = extract<23:16>(v11597)
  t972 = extract<15:8>(v11597)
  t973 = extract<63:56>(v11623)
  t974 = extract<55:48>(v11623)
  t975 = extract<47:40>(v11623)
  t976 = extract<39:32>(v11623)
  t977 = extract<31:24>(v11623)
  t978 = extract<23:16>(v11623)
  t979 = extract<15:8>(v11623)
  t980 = extract<63:56>(v11636)
  t981 = extract<55:48>(v11636)
  t982 = extract<47:40>(v11636)
  t983 = extract<39:32>(v11636)
  t984 = extract<31:24>(v11636)
  t985 = extract<23:16>(v11636)
  t986 = extract<15:8>(v11636)
  t987 = extract<63:56>(v11649)
  t988 = extract<55:48>(v11649)
  t989 = extract<47:40>(v11649)
  t990 = extract<39:32>(v11649)
  t991 = extract<31:24>(v11649)
  t992 = extract<23:16>(v11649)
  t993 = extract<15:8>(v11649)
  t994 = extract<63:56>(v14858)
  t995 = extract<55:48>(v14858)
  t996 = extract<47:40>(v14858)
  t997 = extract<39:32>(v14858)
  t998 = extract<31:24>(v14858)
  t999 = extract<23:16>(v14858)
  t1000 = extract<15:8>(v14858)
  t1001 = extract<63:56>(v14999)
  t1002 = extract<55:48>(v14999)
  t1003 = extract<47:40>(v14999)
  t1004 = extract<39:32>(v14999)
  t1005 = extract<31:24>(v14999)
  t1006 = extract<23:16>(v14999)
  t1007 = extract<15:8>(v14999)
  t1008 = extract<63:56>(v15250)
  t1009 = extract<55:48>(v15250)
  t1010 = extract<47:40>(v15250)
  t1011 = extract<39:32>(v15250)
  t1012 = extract<31:24>(v15250)
  t1013 = extract<23:16>(v15250)
  t1014 = extract<15:8>(v15250)
  t1015 = extract<31:0>(v15645)
  t1016 = (v15629 - v15622)
  t1017 = (extract<31:0>(v15645) + zext<?>(v15664))
  t1018 = (v15670 - (v15654 + zext<?>(v15688)))
  t1019 = extract<63:56>(v16076)
  t1020 = extract<55:48>(v16076)
  t1021 = extract<47:40>(v16076)
  t1022 = extract<39:32>(v16076)
  t1023 = extract<31:24>(v16076)
  t1024 = extract<23:16>(v16076)
  t1025 = extract<15:8>(v16076)
  t1026 = extract<63:56>(v16796)
  t1027 = extract<55:48>(v16796)
  t1028 = extract<47:40>(v16796)
  t1029 = extract<39:32>(v16796)
  t1030 = extract<31:24>(v16796)
  t1031 = extract<23:16>(v16796)
  t1032 = extract<15:8>(v16796)
  t1033 = extract<63:56>(v16809)
  t1034 = extract<55:48>(v16809)
  t1035 = extract<47:40>(v16809)
  t1036 = extract<39:32>(v16809)
  t1037 = extract<31:24>(v16809)
  t1038 = extract<23:16>(v16809)
  t1039 = extract<15:8>(v16809)
  t1040 = extract<63:56>(v16822)
  t1041 = extract<55:48>(v16822)
  t1042 = extract<47:40>(v16822)
  t1043 = extract<39:32>(v16822)
  t1044 = extract<31:24>(v16822)
  t1045 = extract<23:16>(v16822)
  t1046 = extract<15:8>(v16822)
  t1047 = extract<63:56>(v16848)
  t1048 = extract<55:48>(v16848)
  t1049 = extract<47:40>(v16848)
  t1050 = extract<39:32>(v16848)
  t1051 = extract<31:24>(v16848)
  t1052 = extract<23:16>(v16848)
  t1053 = extract<15:8>(v16848)
  t1054 = extract<63:56>(v16697)
  t1055 = extract<55:48>(v16697)
  t1056 = extract<47:40>(v16697)
  t1057 = extract<39:32>(v16697)
  t1058 = extract<31:24>(v16697)
  t1059 = extract<23:16>(v16697)
  t1060 = extract<15:8>(v16697)
  t1061 = extract<63:56>(v17204)
  t1062 = extract<55:48>(v17204)
  t1063 = extract<47:40>(v17204)
  t1064 = extract<39:32>(v17204)
  t1065 = extract<31:24>(v17204)
  t1066 = extract<23:16>(v17204)
  t1067 = extract<15:8>(v17204)
  t1068 = extract<63:56>(v17212)
  t1069 = extract<55:48>(v17212)
  t1070 = extract<47:40>(v17212)
  t1071 = extract<39:32>(v17212)
  t1072 = extract<31:24>(v17212)
  t1073 = extract<23:16>(v17212)
  t1074 = extract<15:8>(v17212)
  t1075 = extract<63:56>(v17244)
  t1076 = extract<55:48>(v17244)
  t1077 = extract<47:40>(v17244)
  t1078 = extract<39:32>(v17244)
  t1079 = extract<31:24>(v17244)
  t1080 = extract<23:16>(v17244)
  t1081 = extract<15:8>(v17244)
  t1082 = extract<7:0>(v17390)
  t1083 = (0x2 * extract<7:0>(v17390))
  t1084 = (0x3 * extract<7:0>(v17390))
  t1085 = (0x4 * extract<7:0>(v17390))
  t1086 = (0x5 * extract<7:0>(v17390))
  t1087 = (0x6 * extract<7:0>(v17390))
  t1088 = (0x7 * extract<7:0>(v17390))
  t1089 = (0x8 * extract<7:0>(v17390))
  t1090 = (0x9 * extract<7:0>(v17390))
  t1091 = (0xa * extract<7:0>(v17390))
  t1092 = (0xb * extract<7:0>(v17390))
  t1093 = (0xc * extract<7:0>(v17390))
  t1094 = (0xd * extract<7:0>(v17390))
  t1095 = (0xe * extract<7:0>(v17390))
  t1096 = (0xf * extract<7:0>(v17390))
  t1097 = (0x10 * extract<7:0>(v17390))
  t1098 = (0x11 * extract<7:0>(v17390))
  t1099 = (0x12 * extract<7:0>(v17390))
  t1100 = (0x13 * extract<7:0>(v17390))
  t1101 = (0x14 * extract<7:0>(v17390))
  t1102 = (0x15 * extract<7:0>(v17390))
  t1103 = (0x16 * extract<7:0>(v17390))
  t1104 = (0x17 * extract<7:0>(v17390))
  t1105 = (0x18 * extract<7:0>(v17390))
  t1106 = (0x19 * extract<7:0>(v17390))
  t1107 = (0x1a * extract<7:0>(v17390))
  t1108 = (0x1b * extract<7:0>(v17390))
  t1109 = (0x1c * extract<7:0>(v17390))
  t1110 = (0x1d * extract<7:0>(v17390))
  t1111 = (0x1e * extract<7:0>(v17390))
  t1112 = (0x1f * extract<7:0>(v17390))
  t1113 = (0x20 * extract<7:0>(v17390))
  t1114 = (0x21 * extract<7:0>(v17390))
  t1115 = (0x22 * extract<7:0>(v17390))
  t1116 = (0x23 * extract<7:0>(v17390))
  t1117 = (0x24 * extract<7:0>(v17390))
  t1118 = (0x25 * extract<7:0>(v17390))
  t1119 = (0x26 * extract<7:0>(v17390))
  t1120 = (0x27 * extract<7:0>(v17390))
  t1121 = (0x28 * extract<7:0>(v17390))
  t1122 = (0x29 * extract<7:0>(v17390))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417a6093: mov rax, qword ptr [r12]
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

    // 0x141debbe1: imul rax, rcx
    rax = v2851;

    // 0x141debbfc: mov rcx, rdx
    rcx = v2805;

    // 0x141debc12: imul rdx, r11
    rdx = v3014;

    // 0x141debc27: mov rcx, rsi
    rcx = v2792;

    // 0x141debc47: imul rsi, r9
    rsi = v3074;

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

    // 0x141debd4f: imul rsi, rbx
    rsi = v3340;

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

    // 0x141debece: imul rdi, qword ptr [rbp - 0x28]
    rdi = v4010;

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

    // 0x141dec4ac: imul rbx, rdx
    rbx = v5613;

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
    rax = t111;

    // 0x141dec571: add rcx, rax
    rcx = t112;

    // 0x141dec574: mov rax, qword ptr [rbp - 0x88]
    rax = v4460;

    // 0x141dec57b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5310;

    // 0x141dec57f: add rax, rdx
    rax = t113;

    // 0x141dec586: add r14, rax
    r14 = t114;

    // 0x141dec589: add r14, qword ptr [rbp - 0xc0]
    r14 = v6055;

    // 0x141dec590: add r14, qword ptr [rbp - 0xa8]
    r14 = t115;

    // 0x141dec597: add r14, rbx
    r14 = t116;

    // 0x141dec5a4: add rbx, r14
    rbx = t117;

    // 0x141dec5ab: add rbx, rcx
    rbx = v6089;

    // 0x141dec5b2: mov rax, qword ptr [rbp - 0x100]
    rax = v4057;

    // 0x141dec5b9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5351;

    // 0x141dec5c0: sub rsi, rax
    rsi = t118;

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
    rax = t119;

    // 0x141dec5e6: sub rdx, rax
    rdx = t120;

    // 0x141dec5e9: mov r13, qword ptr [rbp - 0x68]
    r13 = v5187;

    // 0x141dec5ed: imul rdx, r13
    rdx = v6181;

    // 0x141dec5f1: add rcx, rdx
    rcx = t121;

    // 0x141dec5f4: neg rcx
    rcx = t122;

    // 0x141dec5f7: mov rsi, rcx
    rsi = v6203;

    // 0x141dec5fa: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5447;

    // 0x141dec601: imul rsi, r10
    rsi = t123;

    // 0x141dec612: sub rdi, rax
    rdi = t124;

    // 0x141dec615: sub rdi, rdx
    rdi = t125;

    // 0x141dec618: sub rdi, rsi
    rdi = t126;

    // 0x141dec625: add r8, rdi
    r8 = t127;

    // 0x141dec628: add rdx, rax
    rdx = t128;

    // 0x141dec62b: sub rcx, rsi
    rcx = t129;

    // 0x141dec62e: add rdx, rsi
    rdx = t130;

    // 0x141dec631: mov r9, qword ptr [rbp - 0x18]
    r9 = v5777;

    // 0x141dec635: imul r8, r9
    r8 = v6254;

    // 0x141dec639: sub rcx, r8
    rcx = t131;

    // 0x141dec63c: add rdx, r8
    rdx = t132;

    // 0x141dec643: add rdx, rcx
    rdx = v6300;

    // 0x141dec646: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x141dec660: or r8, qword ptr [rbp - 0x60]
    r8 = v2932;

    // 0x141dec664: mov rax, qword ptr [rbp - 0xd0]
    rax = v5325;

    // 0x141dec66b: sub r15, rax
    r15 = t133;

    // 0x141dec66e: mov rsi, r8
    rsi = v6364;

    // 0x141dec671: or rsi, r10
    rsi = v6213;

    // 0x141dec678: imul rsi, r15
    rsi = t134;

    // 0x141dec689: sub rdi, rax
    rdi = t135;

    // 0x141dec68c: sub rdi, rsi
    rdi = t136;

    // 0x141dec699: add r14, rdi
    r14 = t137;

    // 0x141dec69c: lea rdi, [rsi + rax]
    rdi = t138;

    // 0x141dec6a0: sub r15, rsi
    r15 = t139;

    // 0x141dec6a3: mov rsi, r9
    rsi = v6286;

    // 0x141dec6a6: imul r14, r9
    r14 = v6432;

    // 0x141dec6aa: add rdi, r14
    rdi = t140;

    // 0x141dec6ad: sub r15, r14
    r15 = t141;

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
    r10 = t142;

    // 0x141dec6e4: mov rsi, r10
    rsi = v6524;

    // 0x141dec6e7: or rsi, r13
    rsi = t143;

    // 0x141dec6ea: or rcx, rsi
    rcx = t144;

    // 0x141dec6ed: or rcx, r11
    rcx = v6540;

    // 0x141dec6fa: imul rdi, rcx
    rdi = t145;

    // 0x141dec708: add r14, rdi
    r14 = t146;

    // 0x141dec70b: imul r14, qword ptr [rbp - 0x128]
    r14 = t147;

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
    rcx = t148;

    // 0x141dec746: and r15, rdi
    r15 = t149;

    // 0x141dec74d: shr r13, 0x25
    r13 = t150;

    // 0x141dec753: or eax, r13d
    rax = t151;

    // 0x141dec759: adc ebx, r13d
    rbx = t152;

    // 0x141dec762: sbb ebx, eax
    rbx = t153;

    // 0x141dec764: shl rbx, 0x25
    rbx = t154;

    // 0x141dec768: or rbx, r14
    rbx = v6693;

    // 0x141dec76b: or r10, r8
    r10 = v6524;

    // 0x141dec76e: mov rax, qword ptr [rbp - 0xe0]
    rax = v5338;

    // 0x141dec775: sub rax, rbx
    rax = t155;

    // 0x141dec778: or r10, r11
    r10 = v6707;

    // 0x141dec77b: imul r10, rax
    r10 = t156;

    // 0x141dec77f: add r10, rbx
    r10 = t157;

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
    rax = t158;

    // 0x141dec7cc: add rax, rdi
    rax = t159;

    // 0x141dec7d7: mov rax, qword ptr [rbp - 0x50]
    rax = v6344;

    // 0x141dec7e1: and eax, dword ptr [rbp - 0x60]
    rax = t160;

    // 0x141dec7e4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5364;

    // 0x141dec7eb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5536;

    // 0x141dec7f2: sub rcx, rdx
    rcx = v6873;

    // 0x141dec7f5: and eax, 1
    rax = t161;

    // 0x141dec7f8: or eax, r11d
    rax = t161;

    // 0x141dec7fb: imul rax, rcx
    rax = t162;

    // 0x141dec7ff: add rax, rdx
    rax = v6900;

    // 0x141dec822: add rax, qword ptr [rbp - 0x48]
    rax = t163;

    // 0x141dec837: mov rdi, r10
    rdi = v6794;

    // 0x141dec83a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5310;

    // 0x141dec841: sub rsi, rdx
    rsi = v6960;

    // 0x141dec844: add rax, rsi
    rax = t164;

    // 0x141dec84b: mov r10, r9
    r10 = v6522;

    // 0x141dec84e: imul rax, r9
    rax = t165;

    // 0x141dec852: sub rsi, rax
    rsi = t166;

    // 0x141dec855: mov r9, rsi
    r9 = v6998;

    // 0x141dec862: add rsi, r9
    rsi = t167;

    // 0x141dec865: add rdx, rcx
    rdx = v6925;

    // 0x141dec868: add rdx, rax
    rdx = t168;

    // 0x141dec875: add rax, rdx
    rax = t169;

    // 0x141dec87c: add rax, rsi
    rax = v7036;

    // 0x141dec887: mov rax, qword ptr [rbp - 0x110]
    rax = v4902;

    // 0x141dec88e: sub rax, qword ptr [rbp - 0x88]
    rax = t170;

    // 0x141dec895: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x141dec89c: sub rax, r9
    rax = t171;

    // 0x141dec89f: mov rcx, rax
    rcx = v7079;

    // 0x141dec8ac: add rax, rcx
    rax = t172;

    // 0x141dec8af: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6036;

    // 0x141dec8b3: add rdx, r9
    rdx = t173;

    // 0x141dec8c0: add rcx, rdx
    rcx = t174;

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
    rax = t175;

    // 0x141dec92e: sub rdi, rax
    rdi = t176;

    // 0x141dec931: mov r10, rdi
    r10 = v7216;

    // 0x141dec93e: add rdi, r10
    rdi = t177;

    // 0x141dec941: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7228;

    // 0x141dec946: sub r10, rdi
    r10 = t178;

    // 0x141dec953: add r8, r10
    r8 = t179;

    // 0x141dec95d: add rcx, rdx
    rcx = v7262;

    // 0x141dec963: add rcx, rax
    rcx = t180;

    // 0x141dec966: add rcx, rdi
    rcx = t181;

    // 0x141dec969: add rcx, r8
    rcx = v7294;

    // 0x141dec976: add rax, rcx
    rax = t182;

    // 0x141dec979: add rax, qword ptr [rbp - 0x58]
    rax = t183;

    // 0x141dec984: pop rbp
    rbp = v2057;

    // 0x1403b9545: mov rsp, r12
    rsp = v6320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6312;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6476;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6735;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6835;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6904;

    // 0x14038d2f8: pop rax
    rax = v7386;

    // 0x14038d313: pop rax
    rax = v7654;

    // 0x14038d3d5: pop rbx
    rbx = v7404;

    // 0x14038d3d6: pop rax
    rax = v7701;

    // 0x141623d6a: mov rax, qword ptr [r12 + 0xb8]
    rax = v7763;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8079;

    // 0x14038efcd: mov rsp, r12
    rsp = v8046;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;

    // 0x14038f004: mov r12, rsp
    r12 = v8119;

    // 0x140065523: mov rbp, rsp
    rbp = v9113;

    // 0x14006552a: mov rbx, qword ptr [r12]
    rbx = v7354;

    // 0x140065532: mov r11, qword ptr [r12 + 0x28]
    r11 = v7360;

    // 0x14006553c: mov r15, qword ptr [r12 + 0x48]
    r15 = v7366;

    // 0x140065545: mov r14, qword ptr [r12 + 0x80]
    r14 = v7374;

    // 0x140065561: mov rax, qword ptr [r12 + 0xe0]
    rax = v7384;

    // 0x14006556d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v7388;

    // 0x140065575: mov r8, qword ptr [r12 + 0xf8]
    r8 = v7390;

    // 0x14006557d: mov r9, qword ptr [r12 + 0x118]
    r9 = v7396;

    // 0x140065585: mov rax, qword ptr [r12 + 0x148]
    rax = v7776;

    // 0x14006558d: mov r13, qword ptr [r12 + 0x150]
    r13 = v7406;

    // 0x140065595: mov r10, qword ptr [r12 + 0x168]
    r10 = v7410;

    // 0x1400655c7: xor r14, r11
    r14 = t194;

    // 0x1400655cd: mov r15d, ebx
    r15 = t195;

    // 0x1400655d0: cmove r15, rax
    r15 = t196;

    // 0x1400655e2: cmove r9, rax
    r9 = t197;

    // 0x1400655f9: cmove rax, rsi
    rax = t198;

    // 0x14006560f: cmove rdx, rsi
    rdx = t199;

    // 0x140065613: cmovne r8, r14
    r8 = t200;

    // 0x14006561b: cmovne r13, r10
    r13 = t201;

    // 0x140065629: cmove r8, r10
    r8 = t202;

    // 0x140065637: mov rdx, rax
    rdx = v9382;

    // 0x140065640: cmove rsi, qword ptr [rbp - 0x20]
    rsi = t203;

    // 0x140065645: cmove r14, r11
    r14 = t204;

    // 0x140065649: cmove r11, qword ptr [rbp - 0x28]
    r11 = t205;

    // 0x14006564e: cmove rdx, qword ptr [rbp - 0x30]
    rdx = t206;

    // 0x14006565a: cmove rax, qword ptr [rbp - 0x18]
    rax = t207;

    // 0x14006566d: cmove r10, r13
    r10 = t208;

    // 0x1400656b0: mov rax, qword ptr [rbp - 0x10]
    rax = v9356;

    // 0x1400656c4: mov rax, qword ptr [rbp - 8]
    rax = v9369;

    // 0x1400656dc: pop rbp
    rbp = v7396;

    // 0x14259fedf: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v9506;

    // 0x14259fefa: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v9201;

    // 0x14259ff01: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v9199;

    // 0x14259ff08: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v9203;

    // 0x14259ff0f: mov r8, qword ptr [rcx + 0x100]
    r8 = v9165;

    // 0x14259ff16: mov r9, qword ptr [rcx + 0x108]
    r9 = v9150;

    // 0x14259ff1d: mov r10, qword ptr [rcx + 0x110]
    r10 = v9195;

    // 0x14259ff24: mov r11, qword ptr [rcx + 0x118]
    r11 = v9152;

    // 0x14259ff2b: mov rcx, qword ptr [rcx + 0x120]
    rcx = v9197;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v9738;

    // 0x14038d534: mov rsp, r12
    rsp = v9094;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t209;
    zmm0 = t210;
    zmm0 = t211;
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;

    // 0x14038d56b: mov r12, rsp
    r12 = v10569;

    // 0x140136b1b: mov rax, qword ptr [r12 + 0x190]
    rax = v9637;

    // 0x14039c703: mov rsp, r12
    rsp = v10578;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9428;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v9408;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9635;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9629;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9412;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9633;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10597;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9625;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9623;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9627;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9386;

    // 0x14038d0ae: pop rax
    rax = v10667;

    // 0x14038d0c9: pop rax
    rax = v10924;

    // 0x14038d18b: pop rbx
    rbx = v10685;

    // 0x14038d18c: pop rax
    rax = v10971;

    // 0x1425cdfe5: mov rax, qword ptr [r12]
    rax = v11320;

    // 0x141d23801: mov rbp, rsp
    rbp = v11413;

    // 0x141d2380b: mov rax, qword ptr [r12]
    rax = v11353;

    // 0x141d23816: mov rax, qword ptr [r12 + 8]
    rax = v10635;

    // 0x141d2381f: mov rax, qword ptr [r12 + 0x30]
    rax = v10641;

    // 0x141d23828: mov r11, qword ptr [r12 + 0x50]
    r11 = v10647;

    // 0x141d23831: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v10958;

    // 0x141d23839: mov r8, qword ptr [r12 + 0x198]
    r8 = v11374;

    // 0x141d23864: mov rbx, rcx
    rbx = v11522;

    // 0x141d2387b: mov rax, rsi
    rax = v11487;

    // 0x141d2387e: mov r15, rsi
    r15 = v11487;

    // 0x141d23898: mov r10, qword ptr [r12 + 0x88]
    r10 = v10655;

    // 0x141d238a8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v11033;

    // 0x141d238b0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v10665;

    // 0x141d238bf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v11049;

    // 0x141d238ce: mov rdi, qword ptr [r12 + 0x150]
    rdi = v11046;

    // 0x141d238dd: mov r9, qword ptr [r12 + 0x158]
    r9 = v10687;

    // 0x141d238ec: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10691;

    // 0x141d2398b: mov rdi, rdx
    rdi = v11818;

    // 0x141d239a8: mov rcx, rdi
    rcx = v11826;

    // 0x141d239ab: mov r9, rdi
    r9 = v11826;

    // 0x141d239cd: mov rdx, rsi
    rdx = v11595;

    // 0x141d239d7: mov r11, rsi
    r11 = v11595;

    // 0x141d23a76: imul rax, rsi
    rax = v12090;

    // 0x141d23ada: mov r10, r15
    r10 = v12198;

    // 0x141d23ae0: mov rcx, r10
    rcx = v12202;

    // 0x141d23b04: mov rdi, r14
    rdi = v12149;

    // 0x141d23b07: mov rdx, r14
    rdx = v12149;

    // 0x141d23b0a: xor rdi, r13
    rdi = v12241;

    // 0x141d23b11: mov rcx, rdi
    rcx = v12254;

    // 0x141d23b18: mov r14, rdi
    r14 = v12254;

    // 0x141d23b2f: mov rax, rdx
    rax = v12245;

    // 0x141d23b32: xor rax, rsi
    rax = v12290;

    // 0x141d23b39: mov rcx, rax
    rcx = v12301;

    // 0x141d23b40: mov rdi, rax
    rdi = v12301;

    // 0x141d23b58: mov rax, rdi
    rax = v12341;

    // 0x141d23b65: mov rdi, rdx
    rdi = v12245;

    // 0x141d23b68: mov rsi, rdx
    rsi = v12245;

    // 0x141d23b72: xor rdi, r8
    rdi = v12354;

    // 0x141d23b79: mov rcx, rdi
    rcx = v12378;

    // 0x141d23b80: mov r13, rdi
    r13 = v12378;

    // 0x141d23bb2: mov r8, qword ptr [rbp - 0x20]
    r8 = v12058;

    // 0x141d23bb6: imul r9, r8
    r9 = v12181;

    // 0x141d23bc1: or rdx, rcx
    rdx = v12409;

    // 0x141d23bd2: xor rsi, rdx
    rsi = v12493;

    // 0x141d23bd9: mov rcx, rsi
    rcx = v12502;

    // 0x141d23be0: mov r13, rsi
    r13 = v12502;

    // 0x141d23c23: imul r12, rcx
    r12 = v12233;

    // 0x141d23c38: mov r9, qword ptr [rbp - 0x38]
    r9 = v11489;

    // 0x141d23c3f: mov rax, qword ptr [rbp - 0x50]
    rax = v11487;

    // 0x141d23c46: mov rdx, r15
    rdx = v12643;

    // 0x141d23c59: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11610;

    // 0x141d23c6f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v11595;

    // 0x141d23c76: mov rsi, r13
    rsi = v12697;

    // 0x141d23c8f: sub rdi, rcx
    rdi = v12726;

    // 0x141d23cbf: mov r11, r8
    r11 = v12454;

    // 0x141d23cc2: imul rdx, r8
    rdx = v12744;

    // 0x141d23cc9: sub rdi, rcx
    rdi = v12793;

    // 0x141d23cdc: mov r10, qword ptr [rbp - 0x30]
    r10 = v12563;

    // 0x141d23ce0: imul r14, r10
    r14 = v12771;

    // 0x141d23cea: add rbx, rcx
    rbx = v12841;

    // 0x141d23cf0: mov r8, qword ptr [rbp - 0x18]
    r8 = v11524;

    // 0x141d23cf8: add rbx, rsi
    rbx = v12857;

    // 0x141d23d08: mov rdx, r15
    rdx = v12643;

    // 0x141d23d27: add rdx, rsi
    rdx = v12881;

    // 0x141d23d4a: imul r14, r11
    r14 = v12949;

    // 0x141d23d51: imul r15, r10
    r15 = v12957;

    // 0x141d23d5f: mov r10, r8
    r10 = v12865;

    // 0x141d23d65: add r14, r15
    r14 = v13003;

    // 0x141d23d89: mov r8, r9
    r8 = v12632;

    // 0x141d23d9c: imul rdx, r11
    rdx = v13060;

    // 0x141d23da0: mov r9, r11
    r9 = v12787;

    // 0x141d23db0: mov r15, r8
    r15 = v13048;

    // 0x141d23ddd: add rcx, rsi
    rcx = v13129;

    // 0x141d23df1: mov r8, qword ptr [rbp - 0x90]
    r8 = v11610;

    // 0x141d23df8: mov r14, r8
    r14 = v13162;

    // 0x141d23e02: mov rcx, r14
    rcx = v13173;

    // 0x141d23e09: mov rax, r14
    rax = v13173;

    // 0x141d23e10: shr rax, cl
    rax = v13188;

    // 0x141d23e1d: mov rdi, r8
    rdi = v13162;

    // 0x141d23e27: mov rcx, rdi
    rcx = v13213;

    // 0x141d23e2e: mov r12, rdi
    r12 = v13213;

    // 0x141d23e59: mov r11, qword ptr [rbp - 0x48]
    r11 = v12675;

    // 0x141d23e6b: add rsi, r13
    rsi = v13276;

    // 0x141d23e6e: mov rdx, r15
    rdx = v13083;

    // 0x141d23e7a: imul rsi, rcx
    rsi = v13278;

    // 0x141d23e92: mov r14, r8
    r14 = v13162;

    // 0x141d23e9c: mov rcx, r14
    rcx = v13349;

    // 0x141d23ea3: mov rdi, r14
    rdi = v13349;

    // 0x141d23ede: mov rsi, r8
    rsi = v13162;

    // 0x141d23ee8: mov rcx, rsi
    rcx = v13434;

    // 0x141d23eef: mov rdi, rsi
    rdi = v13434;

    // 0x141d23f10: mov r9, qword ptr [rbp - 0x28]
    r9 = v12611;

    // 0x141d23f22: mov rsi, r11
    rsi = v13270;

    // 0x141d23f40: mov rax, r8
    rax = v13162;

    // 0x141d23f4a: mov rcx, rax
    rcx = v13537;

    // 0x141d23f51: mov r14, rax
    r14 = v13537;

    // 0x141d23f65: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12058;

    // 0x141d23fa4: mov r8, rcx
    r8 = v13628;

    // 0x141d23fb5: mov rax, r10
    rax = v13620;

    // 0x141d23fb8: xor rax, rdx
    rax = v13648;

    // 0x141d23fbf: mov rcx, rax
    rcx = v13659;

    // 0x141d23fc6: mov r9, rax
    r9 = v13659;

    // 0x141d23fdd: mov rdi, r10
    rdi = v13620;

    // 0x141d23fe0: mov r11, r10
    r11 = v13620;

    // 0x141d23fe3: xor rdi, rax
    rdi = v13695;

    // 0x141d23fea: mov rcx, rdi
    rcx = v13708;

    // 0x141d23ff1: mov r10, rdi
    r10 = v13708;

    // 0x141d2400a: mov r12, qword ptr [rbp - 0x18]
    r12 = v11524;

    // 0x141d24014: sub r13, r15
    r13 = v13330;

    // 0x141d24055: mov rdi, r11
    rdi = v13699;

    // 0x141d24058: mov rax, r11
    rax = v13699;

    // 0x141d2405b: xor rdi, rdx
    rdi = v13838;

    // 0x141d24062: mov rcx, rdi
    rcx = v13851;

    // 0x141d24069: mov r10, rdi
    r10 = v13851;

    // 0x141d240a5: mov rdi, rax
    rdi = v13842;

    // 0x141d240a8: mov rdx, rax
    rdx = v13842;

    // 0x141d240b2: xor rdi, r8
    rdi = v13934;

    // 0x141d240b9: mov rcx, rdi
    rcx = v13958;

    // 0x141d240c0: mov r10, rdi
    r10 = v13958;

    // 0x141d240f5: mov r11, rax
    r11 = v14036;

    // 0x141d24102: xor rdx, rax
    rdx = v14045;

    // 0x141d24109: mov rcx, rdx
    rcx = v14054;

    // 0x141d24110: mov r10, rdx
    r10 = v14054;

    // 0x141d2412b: mov r9, qword ptr [rbp - 0x30]
    r9 = v12563;

    // 0x141d2413c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v12245;

    // 0x141d24143: xor rdi, rax
    rdi = v14121;

    // 0x141d2414a: mov rcx, rdi
    rcx = v14132;

    // 0x141d24151: mov rdx, rdi
    rdx = v14132;

    // 0x141d2416a: sub r13, r14
    r13 = v13767;

    // 0x141d24188: sub r13, rax
    r13 = v14231;

    // 0x141d24198: add rsi, qword ptr [rbp - 0xb8]
    rsi = v11435;

    // 0x141d241a3: add rsi, r15
    rsi = v14265;

    // 0x141d241a6: add rsi, r14
    rsi = v14273;

    // 0x141d241a9: add rsi, rax
    rsi = v14281;

    // 0x141d241c1: add rax, rcx
    rax = v14299;

    // 0x141d241d2: mov r14, qword ptr [rbp - 0x38]
    r14 = v11489;

    // 0x141d2420b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11448;

    // 0x141d2420f: sub rdi, rdx
    rdi = t220;

    // 0x141d2421b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v13605;

    // 0x141d24222: mov rsi, rbx
    rsi = v14434;

    // 0x141d24228: mov rcx, rdi
    rcx = v14409;

    // 0x141d2422b: mov r13, qword ptr [rbp - 0x48]
    r13 = v12675;

    // 0x141d24233: add rdx, rcx
    rdx = v14400;

    // 0x141d24239: mov r12, qword ptr [rbp - 0x58]
    r12 = v13290;

    // 0x141d2423d: imul rsi, r12
    rsi = v14461;

    // 0x141d24241: add rcx, rsi
    rcx = v14471;

    // 0x141d24244: mov r10, rsi
    r10 = v14471;

    // 0x141d24247: sub rdi, rcx
    rdi = t221;

    // 0x141d2424a: mov rsi, rdi
    rsi = v14485;

    // 0x141d2424d: mov r8, rdi
    r8 = v14485;

    // 0x141d24250: mov rax, qword ptr [rbp - 0x28]
    rax = v13628;

    // 0x141d24261: mov rdi, rbx
    rdi = v14434;

    // 0x141d2426a: sub rdi, rsi
    rdi = v14529;

    // 0x141d24273: mov rcx, r8
    rcx = v14495;

    // 0x141d24276: sub rcx, rsi
    rcx = v14561;

    // 0x141d24279: add r10, rsi
    r10 = v14499;

    // 0x141d24281: sub rcx, rdi
    rcx = v14563;

    // 0x141d24284: add r10, rdi
    r10 = v14579;

    // 0x141d24287: mov rdx, r11
    rdx = v14043;

    // 0x141d2428a: or rdx, r9
    rdx = v14114;

    // 0x141d24291: mov r11, rdx
    r11 = v14601;

    // 0x141d24294: add r10, rcx
    r10 = v14608;

    // 0x141d242ab: mov r8, qword ptr [rbp - 0x78]
    r8 = v11461;

    // 0x141d242af: sub r8, rcx
    r8 = t222;

    // 0x141d242bc: add r8, rsi
    r8 = t223;

    // 0x141d242bf: mov rdi, r8
    rdi = v14654;

    // 0x141d242c6: add rcx, rdi
    rcx = v14635;

    // 0x141d242c9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11578;

    // 0x141d242cd: mov rdx, rbx
    rdx = v14676;

    // 0x141d242d0: sub rdx, rcx
    rdx = t224;

    // 0x141d242d3: add rdx, rsi
    rdx = t225;

    // 0x141d242d6: imul rdx, r12
    rdx = v14688;

    // 0x141d242da: add rdi, rdx
    rdi = v14696;

    // 0x141d242dd: sub r8, rdi
    r8 = t226;

    // 0x141d242e0: mov rdi, r8
    rdi = v14708;

    // 0x141d242e7: mov r13, rax
    r13 = v14497;

    // 0x141d242f7: sub rbx, r9
    rbx = t227;

    // 0x141d2430a: sub r9, rdx
    r9 = t228;

    // 0x141d2430d: sub r9, rdi
    r9 = v14759;

    // 0x141d2431a: add rsi, r9
    rsi = t229;

    // 0x141d2431d: add rdx, rcx
    rdx = t230;

    // 0x141d24320: sub r8, rdi
    r8 = v14708;

    // 0x141d24323: add rdx, rdi
    rdx = v14785;

    // 0x141d24326: mov r12, qword ptr [rbp - 0x10]
    r12 = v13785;

    // 0x141d2432e: sub r8, rsi
    r8 = v14793;

    // 0x141d24331: add rdx, rsi
    rdx = v14801;

    // 0x141d2433e: add rcx, rdx
    rcx = t231;

    // 0x141d24341: mov rdx, r11
    rdx = v14612;

    // 0x141d2434c: add rcx, r8
    rcx = v14833;

    // 0x141d24353: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11474;

    // 0x141d24357: mov r11, qword ptr [rbp - 0x50]
    r11 = v11487;

    // 0x141d2435b: sub rcx, r11
    rcx = t232;

    // 0x141d2435e: sub rcx, r15
    rcx = t233;

    // 0x141d2436b: add rax, rcx
    rax = t234;

    // 0x141d2436e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12675;

    // 0x141d24372: mov rcx, rsi
    rcx = v14907;

    // 0x141d24375: mov rdi, qword ptr [rbp - 0x58]
    rdi = v13290;

    // 0x141d24379: or rcx, rdi
    rcx = v14911;

    // 0x141d2437c: or rcx, r12
    rcx = v14913;

    // 0x141d2437f: mov r8, r13
    r8 = v14722;

    // 0x141d24382: or rcx, r13
    rcx = v14920;

    // 0x141d24385: or rcx, rdx
    rcx = v14929;

    // 0x141d24388: imul rcx, rax
    rcx = v14899;

    // 0x141d2438c: mov r14, rcx
    r14 = v14943;

    // 0x141d24399: add rax, rbx
    rax = t235;

    // 0x141d2439c: mov cl, byte ptr [rbp - 1]
    rcx = t236;

    // 0x141d2439f: or cl, byte ptr [rbp - 2]
    rcx = t237;

    // 0x141d243ac: or rcx, rdx
    rcx = v14981;

    // 0x141d243af: imul rcx, rax
    rcx = v14951;

    // 0x141d243b3: add r10, rcx
    r10 = t238;

    // 0x141d243ce: mov r13, rsi
    r13 = v14907;

    // 0x141d243da: or rdx, r8
    rdx = v15039;

    // 0x141d243e4: mov rdi, rdx
    rdi = v15046;

    // 0x141d243e7: or rdi, r12
    rdi = v15064;

    // 0x141d243ea: or rdi, qword ptr [rbp - 0x20]
    rdi = v15066;

    // 0x141d243ee: imul rdi, r11
    rdi = v14879;

    // 0x141d24414: mov r10, qword ptr [rbp - 0x88]
    r10 = v12245;

    // 0x141d2441b: mov r8, r10
    r8 = v15111;

    // 0x141d2441e: xor r8, rax
    r8 = v15109;

    // 0x141d24425: mov rcx, r8
    rcx = v15122;

    // 0x141d2442c: mov rsi, r8
    rsi = v15122;

    // 0x141d24443: xor r10, r8
    r10 = v15158;

    // 0x141d2444a: mov rcx, r10
    rcx = v15167;

    // 0x141d24451: mov r9, r10
    r9 = v15167;

    // 0x141d2448a: mov r15, qword ptr [rbp - 0x18]
    r15 = v14381;

    // 0x141d2448e: add r14, r15
    r14 = t239;

    // 0x141d2449e: mov rax, r11
    rax = v14879;

    // 0x141d244ae: mov rsi, r11
    rsi = v14879;

    // 0x141d244b7: mov r9, rsi
    r9 = v15293;

    // 0x141d244c4: mov rsi, r10
    rsi = v15240;

    // 0x141d244e6: mov r8, r11
    r8 = v14879;

    // 0x141d24529: or rcx, rbx
    rcx = v15480;

    // 0x141d2452c: mov rax, r11
    rax = v14879;

    // 0x141d24548: add rax, rdx
    rax = v15097;

    // 0x141d24552: mov r9, qword ptr [rbp - 0xa0]
    r9 = v13605;

    // 0x141d24559: mov rcx, r9
    rcx = v15541;

    // 0x141d2455c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11636;

    // 0x141d24563: or rcx, r8
    rcx = v15545;

    // 0x141d24566: lea rax, [r9 + r8]
    rax = v15545;

    // 0x141d2456a: mov rdx, rax
    rdx = v15554;

    // 0x141d24570: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11489;

    // 0x141d2457a: mov rsi, r15
    rsi = v15248;

    // 0x141d24580: mov r15, qword ptr [rbp - 0x98]
    r15 = v11597;

    // 0x141d24587: sub r15, rsi
    r15 = t240;

    // 0x141d2458a: mov rcx, r15
    rcx = v15594;

    // 0x141d24591: add rsi, rcx
    rsi = v15585;

    // 0x141d24594: mov r11, rsi
    r11 = v15608;

    // 0x141d245a1: mov rdi, r8
    rdi = v15545;

    // 0x141d245a4: and rdi, rsi
    rdi = t241;

    // 0x141d245a7: and rdx, rsi
    rdx = t242;

    // 0x141d245aa: mov r13, r9
    r13 = v15541;

    // 0x141d245b1: shr r8, 0x29
    r8 = t243;

    // 0x141d245b8: or ebx, r8d
    rbx = t244;

    // 0x141d245be: adc r13d, r8d
    r13 = t245;

    // 0x141d245c7: sbb r13d, ebx
    r13 = t246;

    // 0x141d245ca: shl r13, 0x29
    r13 = t247;

    // 0x141d245ce: or r13, rax
    r13 = v15703;

    // 0x141d245d1: sub r15, rcx
    r15 = v15594;

    // 0x141d245d4: mov rcx, r9
    rcx = v15541;

    // 0x141d245f8: or rdx, rsi
    rdx = v15763;

    // 0x141d24602: mov r10, r13
    r10 = v15710;

    // 0x141d24609: sub r10, r11
    r10 = t248;

    // 0x141d2460c: imul r10, qword ptr [rbp - 0x58]
    r10 = v15803;

    // 0x141d24611: sub r15, r10
    r15 = t249;

    // 0x141d24614: mov r9, r15
    r9 = v15815;

    // 0x141d2461c: add r11, r10
    r11 = t250;

    // 0x141d2461f: add r11, r9
    r11 = v15829;

    // 0x141d2467b: add rdx, rax
    rdx = v15995;

    // 0x141d2467e: sub rdx, r10
    rdx = t251;

    // 0x141d24681: sub rdx, r9
    rdx = v16026;

    // 0x141d24684: sub r15, r9
    r15 = v15815;

    // 0x141d24687: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13785;

    // 0x141d2468f: add r11, rdx
    r11 = v15837;

    // 0x141d24692: sub r15, rdx
    r15 = v16042;

    // 0x141d2469a: add r15, r11
    r15 = v16056;

    // 0x141d246ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11610;

    // 0x141d246b5: mov rax, rcx
    rax = v16097;

    // 0x141d246bc: mov r9, qword ptr [rbp - 0xd8]
    r9 = v15046;

    // 0x141d246c3: imul r9, rcx
    r9 = v16097;

    // 0x141d246c7: mov r8, rcx
    r8 = v16097;

    // 0x141d246ef: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11826;

    // 0x141d24700: mov rdi, rsi
    rdi = v16115;

    // 0x141d24703: sub rdi, rcx
    rdi = v16165;

    // 0x141d2470c: add r9, rcx
    r9 = v16125;

    // 0x141d2470f: sub rsi, rcx
    rsi = v16183;

    // 0x141d24735: add r9, rdi
    r9 = v16191;

    // 0x141d2473e: mov rax, qword ptr [rbp - 0x50]
    rax = v11487;

    // 0x141d24747: mov r10, rcx
    r10 = v16218;

    // 0x141d24766: mov r15, qword ptr [rbp - 0x128]
    r15 = v13011;

    // 0x141d2476d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v13141;

    // 0x141d24778: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v15293;

    // 0x141d247c9: or rax, r10
    rax = v16427;

    // 0x141d247d0: sub rsi, rdi
    rsi = v16199;

    // 0x141d247d6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v14114;

    // 0x141d247de: add rsi, r9
    rsi = v16230;

    // 0x141d247e7: mov r9, qword ptr [rbp - 0x138]
    r9 = v11623;

    // 0x141d247ee: mov r8, qword ptr [rbp - 0x88]
    r8 = v12245;

    // 0x141d247f5: sub r9, r8
    r9 = v16491;

    // 0x141d247fb: mov r15, qword ptr [rbp - 0x48]
    r15 = v12675;

    // 0x141d24807: mov r12, qword ptr [rbp - 0x28]
    r12 = v13628;

    // 0x141d2480b: or rax, r12
    rax = v16523;

    // 0x141d2480e: mov rdx, r9
    rdx = v16495;

    // 0x141d24815: mov r10, qword ptr [rbp - 0x148]
    r10 = v11649;

    // 0x141d2481c: mov rdi, r10
    rdi = v16538;

    // 0x141d2481f: sub rdi, r8
    rdi = v16540;

    // 0x141d24822: add r8, rdx
    r8 = v16534;

    // 0x141d24825: sub rdi, rdx
    rdi = v16542;

    // 0x141d24828: sub r9, rdx
    r9 = v16495;

    // 0x141d2482b: mov rdx, r9
    rdx = v16566;

    // 0x141d2482e: mov r14, qword ptr [rbp - 0x10]
    r14 = v13785;

    // 0x141d24836: add r8, rdi
    r8 = v16578;

    // 0x141d24839: sub rdx, rdi
    rdx = v16574;

    // 0x141d2483c: mov r11, qword ptr [rbp - 0x40]
    r11 = v14612;

    // 0x141d24844: add rdx, r8
    rdx = v16582;

    // 0x141d24847: mov r8, rdx
    r8 = v16604;

    // 0x141d24858: mov r9, qword ptr [rbp - 0xa8]
    r9 = v11636;

    // 0x141d2485f: sub r9, r13
    r9 = t252;

    // 0x141d24866: sub rdx, r13
    rdx = t253;

    // 0x141d24869: sub rdx, rax
    rdx = v16637;

    // 0x141d24876: add rdi, rdx
    rdi = t254;

    // 0x141d24879: lea rdx, [rax + r13]
    rdx = v15710;

    // 0x141d2487d: sub r9, rax
    r9 = v16625;

    // 0x141d24884: add rdx, rdi
    rdx = v16663;

    // 0x141d24887: sub r9, rdi
    r9 = v16665;

    // 0x141d2488e: add r9, rdx
    r9 = v16677;

    // 0x141d24894: mov r13, r12
    r13 = v16523;

    // 0x141d2489a: mov rax, r10
    rax = v16538;

    // 0x141d2489d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13842;

    // 0x141d248a4: sub rax, rdx
    rax = v16721;

    // 0x141d248a7: or rcx, r11
    rcx = v16598;

    // 0x141d248ae: add rcx, rdx
    rcx = v16723;

    // 0x141d248b1: mov rax, qword ptr [rbp - 0x108]
    rax = v14007;

    // 0x141d248c6: mov r12, qword ptr [rbp - 0x140]
    r12 = v11316;

    // 0x141d248cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v14322;

    // 0x141d248d5: mov rax, qword ptr [rbp - 0xf0]
    rax = v14614;

    // 0x141d248e1: mov rax, qword ptr [rbp - 0x78]
    rax = v14858;

    // 0x141d248ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v15250;

    // 0x141d248f6: mov rax, qword ptr [rbp - 0x80]
    rax = v14999;

    // 0x141d24902: mov rax, qword ptr [rbp - 0xe0]
    rax = v15522;

    // 0x141d24911: mov rax, qword ptr [rbp - 0x98]
    rax = v16076;

    // 0x141d24940: setne al
    rax = t255;

    // 0x141d24943: or al, byte ptr [rbp - 2]
    rax = t255;

    // 0x141d24949: or rax, rbx
    rax = v16914;

    // 0x141d24956: imul rcx, rax
    rcx = v16923;

    // 0x141d24985: mov rsi, qword ptr [rbp - 0x68]
    rsi = v14172;

    // 0x141d24989: sub rsi, rax
    rsi = v16964;

    // 0x141d2499d: add rax, qword ptr [rbp - 0xb8]
    rax = v11435;

    // 0x141d249b1: add rdx, rcx
    rdx = v16998;

    // 0x141d249d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13290;

    // 0x141d249d6: or rcx, r13
    rcx = v17041;

    // 0x141d249e3: add rax, rdi
    rax = v17050;

    // 0x141d249e6: imul rcx, rax
    rcx = v17052;

    // 0x141d249ed: mov rdx, rcx
    rdx = v17060;

    // 0x141d24a01: mov rcx, r15
    rcx = v16505;

    // 0x141d24a12: sub rdi, rax
    rdi = v17064;

    // 0x141d24a1c: add rcx, qword ptr [rbp - 0xb0]
    rcx = v11595;

    // 0x141d24a26: add rcx, rax
    rcx = v17124;

    // 0x141d24a29: add rcx, rdi
    rcx = v17132;

    // 0x141d24a43: pop rbp
    rbp = v10677;

    // 0x14048c923: mov rsp, r12
    rsp = v16768;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16783;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16796;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10645;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v16809;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16822;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16848;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16474;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10669;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10671;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10673;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10677;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10679;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16612;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16697;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16744;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v17198;

    // 0x14014ff7b: mov rax, rcx
    rax = v17192;

    // 0x14014ff88: mov r10, rsi
    r10 = v17326;

    // 0x14014ff8b: imul r10, r8
    r10 = t256;

    // 0x14014ff8f: mov rbx, r10
    rbx = v17334;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t257;

    // 0x14014ff96: mov rcx, r10
    rcx = v17334;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t258;

    // 0x14014ff9d: shr rbx, cl
    rbx = t259;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v17248;

    // 0x14014ffa3: xor rbx, r10
    rbx = t260;

    // 0x14014ffa6: imul rbx, r8
    rbx = t261;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t262;

    // 0x14014ffb1: or rax, r9
    rax = v17222;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t263;

    // 0x14014ffc9: neg rcx
    rcx = t264;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t265;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t266;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t267;

    // 0x14014fff8: imul rdx, rbx
    rdx = t268;

    // 0x140150003: sub r9, rdx
    r9 = t269;

    // 0x140150006: mov rdx, rax
    rdx = v17390;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140456021: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417a60a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417a60b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141debb2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141debb3f: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x141debb70: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141debb91: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb58608a172e043;

    // 0x141debba4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb58608a172e044;

    // 0x141debbba: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2fc144ce0f6d43e6;

    // 0x141debbd0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2fc144ce0f6d43e5;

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
    *(bytes<0>*)<sym> = 0x786f01e9badaf49f;

    // 0x141debc68: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3146;

    // 0x141debc7b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x786f01e9badaf4a0;

    // 0x141debc81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3176;

    // 0x141debcb0: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141debce7: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3303;

    // 0x141debd06: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3342;

    // 0x141debd15: mov qword ptr [rbp - 0x70], r12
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
    *(uint64_t*)0x7fff001fed18 = v3925;

    // 0x141debed9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4030;

    // 0x141debf99: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t354;
    *(uint8_t*)0x7fff001fed36 = t355;
    *(uint8_t*)0x7fff001fed35 = t356;
    *(uint8_t*)0x7fff001fed34 = t357;
    *(uint8_t*)0x7fff001fed33 = t358;
    *(uint8_t*)0x7fff001fed32 = t359;
    *(uint8_t*)0x7fff001fed31 = t360;
    *(uint64_t*)0x7fff001fed30 = v4057;

    // 0x141dec013: cmp r8, rax
    *(bytes<0>*)<sym> = t361;

    // 0x141dec03f: and r9d, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x141dec08c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4543;

    // 0x141dec0a0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t363;
    *(uint8_t*)0x7fff001fedae = t364;
    *(uint8_t*)0x7fff001fedad = t365;
    *(uint8_t*)0x7fff001fedac = t366;
    *(uint8_t*)0x7fff001fedab = t367;
    *(uint8_t*)0x7fff001fedaa = t368;
    *(uint8_t*)0x7fff001feda9 = t369;
    *(uint64_t*)0x7fff001feda8 = v4460;

    // 0x141dec0c7: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4619;

    // 0x141dec10f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4706;

    // 0x141dec15c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbfc30d6cad005860;

    // 0x141dec162: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4812;

    // 0x141dec179: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4831;

    // 0x141dec1ac: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v4902;

    // 0x141dec281: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v5141;

    // 0x141dec2a9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5187;

    // 0x141dec2ce: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t370;
    *(uint8_t*)0x7fff001fed5e = t371;
    *(uint8_t*)0x7fff001fed5d = t372;
    *(uint8_t*)0x7fff001fed5c = t373;
    *(uint8_t*)0x7fff001fed5b = t374;
    *(uint8_t*)0x7fff001fed5a = t375;
    *(uint8_t*)0x7fff001fed59 = t376;
    *(uint64_t*)0x7fff001fed58 = v4996;

    // 0x141dec303: cmp r9, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x141dec30a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5310;

    // 0x141dec319: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t378;
    *(uint8_t*)0x7fff001fed66 = t379;
    *(uint8_t*)0x7fff001fed65 = t380;
    *(uint8_t*)0x7fff001fed64 = t381;
    *(uint8_t*)0x7fff001fed63 = t382;
    *(uint8_t*)0x7fff001fed62 = t383;
    *(uint8_t*)0x7fff001fed61 = t384;
    *(uint64_t*)0x7fff001fed60 = v5325;

    // 0x141dec327: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t385;
    *(uint8_t*)0x7fff001fed56 = t386;
    *(uint8_t*)0x7fff001fed55 = t387;
    *(uint8_t*)0x7fff001fed54 = t388;
    *(uint8_t*)0x7fff001fed53 = t389;
    *(uint8_t*)0x7fff001fed52 = t390;
    *(uint8_t*)0x7fff001fed51 = t391;
    *(uint64_t*)0x7fff001fed50 = v5338;

    // 0x141dec335: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t392;
    *(uint8_t*)0x7fff001fed7e = t393;
    *(uint8_t*)0x7fff001fed7d = t394;
    *(uint8_t*)0x7fff001fed7c = t395;
    *(uint8_t*)0x7fff001fed7b = t396;
    *(uint8_t*)0x7fff001fed7a = t397;
    *(uint8_t*)0x7fff001fed79 = t398;
    *(uint64_t*)0x7fff001fed78 = v5351;

    // 0x141dec343: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t399;
    *(uint8_t*)0x7fff001fed4e = t400;
    *(uint8_t*)0x7fff001fed4d = t401;
    *(uint8_t*)0x7fff001fed4c = t402;
    *(uint8_t*)0x7fff001fed4b = t403;
    *(uint8_t*)0x7fff001fed4a = t404;
    *(uint8_t*)0x7fff001fed49 = t405;
    *(uint64_t*)0x7fff001fed48 = v5364;

    // 0x141dec35c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5381;

    // 0x141dec395: movzx ecx, sil
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x141dec399: and edi, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x141dec39b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t409;
    *(uint8_t*)0x7fff001fed86 = t410;
    *(uint8_t*)0x7fff001fed85 = t411;
    *(uint8_t*)0x7fff001fed84 = t412;
    *(uint8_t*)0x7fff001fed83 = t413;
    *(uint8_t*)0x7fff001fed82 = t414;
    *(uint8_t*)0x7fff001fed81 = t415;
    *(uint64_t*)0x7fff001fed80 = v5447;

    // 0x141dec3ac: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t416;
    *(uint8_t*)0x7fff001fedee = t417;
    *(uint8_t*)0x7fff001feded = t418;
    *(uint8_t*)0x7fff001fedec = t419;
    *(uint8_t*)0x7fff001fedeb = t420;
    *(uint8_t*)0x7fff001fedea = t421;
    *(uint8_t*)0x7fff001fede9 = t422;
    *(uint64_t*)0x7fff001fede8 = v5476;

    // 0x141dec3b3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t423;
    *(uint8_t*)0x7fff001fed9e = t424;
    *(uint8_t*)0x7fff001fed9d = t425;
    *(uint8_t*)0x7fff001fed9c = t426;
    *(uint8_t*)0x7fff001fed9b = t427;
    *(uint8_t*)0x7fff001fed9a = t428;
    *(uint8_t*)0x7fff001fed99 = t429;
    *(uint64_t*)0x7fff001fed98 = v5169;

    // 0x141dec3bd: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t430;
    *(uint8_t*)0x7fff001fed96 = t431;
    *(uint8_t*)0x7fff001fed95 = t432;
    *(uint8_t*)0x7fff001fed94 = t433;
    *(uint8_t*)0x7fff001fed93 = t434;
    *(uint8_t*)0x7fff001fed92 = t435;
    *(uint8_t*)0x7fff001fed91 = t436;
    *(uint64_t*)0x7fff001fed90 = v5204;

    // 0x141dec404: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
    *(uint64_t*)0x7fff001fed88 = v5590;

    // 0x141dec4a8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5777;

    // 0x141dec4c3: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5536;

    // 0x141dec4ee: mov qword ptr [r13 + rcx], r12
    *(uint64_t*)0x7fff001ff008 = v5858;

    // 0x141dec50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfbf65c958e74974;

    // 0x141dec54c: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5970;

    // 0x141dec582: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v6036;

    // 0x141dec5ae: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
    *(uint64_t*)0x7fff001fedd8 = v6101;

    // 0x141dec64a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t451;
    *(uint8_t*)0x7fff001fee46 = t452;
    *(uint8_t*)0x7fff001fee45 = t453;
    *(uint8_t*)0x7fff001fee44 = t454;
    *(uint8_t*)0x7fff001fee43 = t455;
    *(uint8_t*)0x7fff001fee42 = t456;
    *(uint8_t*)0x7fff001fee41 = t457;
    *(uint64_t*)0x7fff001fee40 = v6101;

    // 0x141dec64e: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v6312;

    // 0x141dec658: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6344;

    // 0x141dec674: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t465;
    *(uint8_t*)0x7fff001fedd6 = t466;
    *(uint8_t*)0x7fff001fedd5 = t467;
    *(uint8_t*)0x7fff001fedd4 = t468;
    *(uint8_t*)0x7fff001fedd3 = t413;
    *(uint8_t*)0x7fff001fedd2 = t414;
    *(uint8_t*)0x7fff001fedd1 = t415;
    *(uint64_t*)0x7fff001fedd0 = v6383;

    // 0x141dec6b7: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
    *(uint64_t*)0x7fff001fee70 = v6476;

    // 0x141dec713: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t476;
    *(uint8_t*)0x7fff001feeee = t477;
    *(uint8_t*)0x7fff001feeed = t478;
    *(uint8_t*)0x7fff001feeec = t479;
    *(uint8_t*)0x7fff001feeeb = t480;
    *(uint8_t*)0x7fff001feeea = t481;
    *(uint8_t*)0x7fff001feee9 = t482;
    *(uint64_t*)0x7fff001feee8 = v6570;

    // 0x141dec753: or eax, r13d
    *(bytes<0>*)<sym> = t483;

    // 0x141dec756: cmp r15, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x141dec759: adc ebx, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x141dec75f: cmp r15, r14
    *(bytes<0>*)<sym> = v6621;

    // 0x141dec762: sbb ebx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141dec782: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t487;
    *(uint8_t*)0x7fff001fef2e = t488;
    *(uint8_t*)0x7fff001fef2d = t489;
    *(uint8_t*)0x7fff001fef2c = t490;
    *(uint8_t*)0x7fff001fef2b = t491;
    *(uint8_t*)0x7fff001fef2a = t492;
    *(uint8_t*)0x7fff001fef29 = t493;
    *(uint64_t*)0x7fff001fef28 = v6735;

    // 0x141dec7cf: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t494;
    *(uint8_t*)0x7fff001fef36 = t495;
    *(uint8_t*)0x7fff001fef35 = t496;
    *(uint8_t*)0x7fff001fef34 = t497;
    *(uint8_t*)0x7fff001fef33 = t498;
    *(uint8_t*)0x7fff001fef32 = t499;
    *(uint8_t*)0x7fff001fef31 = t500;
    *(uint64_t*)0x7fff001fef30 = v6835;

    // 0x141dec7e1: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t501;

    // 0x141dec7f5: and eax, 1
    *(bytes<0>*)<sym> = t502;

    // 0x141dec802: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v6904;

    // 0x141dec87f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v7048;

    // 0x141dec8cd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v7125;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t524;
    *(uint8_t*)0x7fff001fee3e = t525;
    *(uint8_t*)0x7fff001fee3d = t526;
    *(uint8_t*)0x7fff001fee3c = t527;
    *(uint8_t*)0x7fff001fee3b = t528;
    *(uint8_t*)0x7fff001fee3a = t529;
    *(uint8_t*)0x7fff001fee39 = t530;
    *(uint64_t*)0x7fff001fee38 = v7354;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t531;
    *(uint8_t*)0x7fff001fee66 = t532;
    *(uint8_t*)0x7fff001fee65 = t533;
    *(uint8_t*)0x7fff001fee64 = t534;
    *(uint8_t*)0x7fff001fee63 = t535;
    *(uint8_t*)0x7fff001fee62 = t536;
    *(uint8_t*)0x7fff001fee61 = t537;
    *(uint64_t*)0x7fff001fee60 = v7360;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7364;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t538;
    *(uint8_t*)0x7fff001fee86 = t539;
    *(uint8_t*)0x7fff001fee85 = t540;
    *(uint8_t*)0x7fff001fee84 = t541;
    *(uint8_t*)0x7fff001fee83 = t542;
    *(uint8_t*)0x7fff001fee82 = t543;
    *(uint8_t*)0x7fff001fee81 = t544;
    *(uint64_t*)0x7fff001fee80 = v7366;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v7374;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t552;
    *(uint8_t*)0x7fff001fee2e = t553;
    *(uint8_t*)0x7fff001fee2d = t554;
    *(uint8_t*)0x7fff001fee2c = t555;
    *(uint8_t*)0x7fff001fee2b = t556;
    *(uint8_t*)0x7fff001fee2a = t557;
    *(uint8_t*)0x7fff001fee29 = t558;
    *(uint64_t*)0x7fff001fee28 = v7386;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7640;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t559;
    *(uint8_t*)0x7fff001fee2e = t560;
    *(uint8_t*)0x7fff001fee2d = t561;
    *(uint8_t*)0x7fff001fee2c = t562;
    *(uint8_t*)0x7fff001fee2b = t563;
    *(uint8_t*)0x7fff001fee2a = t564;
    *(uint8_t*)0x7fff001fee29 = t565;
    *(uint64_t*)0x7fff001fee28 = v7654;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7688;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v7701;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t573;
    *(uint8_t*)0x7fff001fee1e = t574;
    *(uint8_t*)0x7fff001fee1d = t575;
    *(uint8_t*)0x7fff001fee1c = t576;
    *(uint8_t*)0x7fff001fee1b = t577;
    *(uint8_t*)0x7fff001fee1a = t578;
    *(uint8_t*)0x7fff001fee19 = t579;
    *(uint64_t*)0x7fff001fee18 = v7404;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7763;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t580;
    *(uint8_t*)0x7fff001fef1e = t581;
    *(uint8_t*)0x7fff001fef1d = t582;
    *(uint8_t*)0x7fff001fef1c = t583;
    *(uint8_t*)0x7fff001fef1b = t584;
    *(uint8_t*)0x7fff001fef1a = t585;
    *(uint8_t*)0x7fff001fef19 = t586;
    *(uint64_t*)0x7fff001fef18 = v7384;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t587;
    *(uint8_t*)0x7fff001fef26 = t588;
    *(uint8_t*)0x7fff001fef25 = t589;
    *(uint8_t*)0x7fff001fef24 = t590;
    *(uint8_t*)0x7fff001fef23 = t591;
    *(uint8_t*)0x7fff001fef22 = t592;
    *(uint8_t*)0x7fff001fef21 = t593;
    *(uint64_t*)0x7fff001fef20 = v7779;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v7388;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v7390;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7392;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t608;
    *(uint8_t*)0x7fff001fef56 = t609;
    *(uint8_t*)0x7fff001fef55 = t610;
    *(uint8_t*)0x7fff001fef54 = t611;
    *(uint8_t*)0x7fff001fef53 = t612;
    *(uint8_t*)0x7fff001fef52 = t613;
    *(uint8_t*)0x7fff001fef51 = t614;
    *(uint64_t*)0x7fff001fef50 = v7396;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7398;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t615;
    *(uint8_t*)0x7fff001fef86 = t616;
    *(uint8_t*)0x7fff001fef85 = t617;
    *(uint8_t*)0x7fff001fef84 = t618;
    *(uint8_t*)0x7fff001fef83 = t619;
    *(uint8_t*)0x7fff001fef82 = t620;
    *(uint8_t*)0x7fff001fef81 = t621;
    *(uint64_t*)0x7fff001fef80 = v7776;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t622;
    *(uint8_t*)0x7fff001fef8e = t623;
    *(uint8_t*)0x7fff001fef8d = t624;
    *(uint8_t*)0x7fff001fef8c = t625;
    *(uint8_t*)0x7fff001fef8b = t626;
    *(uint8_t*)0x7fff001fef8a = t627;
    *(uint8_t*)0x7fff001fef89 = t628;
    *(uint64_t*)0x7fff001fef88 = v7406;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t629;
    *(uint8_t*)0x7fff001fefa6 = t630;
    *(uint8_t*)0x7fff001fefa5 = t631;
    *(uint8_t*)0x7fff001fefa4 = t632;
    *(uint8_t*)0x7fff001fefa3 = t633;
    *(uint8_t*)0x7fff001fefa2 = t634;
    *(uint8_t*)0x7fff001fefa1 = t635;
    *(uint64_t*)0x7fff001fefa0 = v7410;

    // 0x141623d85: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8079;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8101;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t636;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v7467;
    *(uint8_t*)0x7fff001fed1e = v7468;
    *(uint8_t*)0x7fff001fed1d = v7469;
    *(uint8_t*)0x7fff001fed1c = v7470;
    *(uint8_t*)0x7fff001fed1b = v7471;
    *(uint8_t*)0x7fff001fed1a = v7472;
    *(uint8_t*)0x7fff001fed19 = v7473;
    *(uint8_t*)0x7fff001fed17 = v7448;
    *(uint8_t*)0x7fff001fed16 = v7449;
    *(uint8_t*)0x7fff001fed15 = v7450;
    *(uint8_t*)0x7fff001fed14 = v7451;
    *(uint8_t*)0x7fff001fed13 = v7452;
    *(uint8_t*)0x7fff001fed12 = v7453;
    *(uint8_t*)0x7fff001fed11 = v7454;
    *(uint128_t*)0x7fff001fed10 = v8134;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t637;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v7497;
    *(uint8_t*)0x7fff001fed3e = v7498;
    *(uint8_t*)0x7fff001fed3d = v7499;
    *(uint8_t*)0x7fff001fed3c = v7500;
    *(uint8_t*)0x7fff001fed3b = v7501;
    *(uint8_t*)0x7fff001fed3a = v7502;
    *(uint8_t*)0x7fff001fed39 = v7503;
    *(uint8_t*)0x7fff001fed37 = v7478;
    *(uint8_t*)0x7fff001fed36 = v7479;
    *(uint8_t*)0x7fff001fed35 = v7480;
    *(uint8_t*)0x7fff001fed34 = v7481;
    *(uint8_t*)0x7fff001fed33 = v7482;
    *(uint8_t*)0x7fff001fed32 = v7483;
    *(uint8_t*)0x7fff001fed31 = v7484;
    *(uint128_t*)0x7fff001fed30 = v8211;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t638;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v7538;
    *(uint8_t*)0x7fff001fed5e = v7539;
    *(uint8_t*)0x7fff001fed5d = v7540;
    *(uint8_t*)0x7fff001fed5c = v7541;
    *(uint8_t*)0x7fff001fed5b = v7542;
    *(uint8_t*)0x7fff001fed5a = v7543;
    *(uint8_t*)0x7fff001fed59 = v7544;
    *(uint8_t*)0x7fff001fed57 = v7527;
    *(uint8_t*)0x7fff001fed56 = v7528;
    *(uint8_t*)0x7fff001fed55 = v7529;
    *(uint8_t*)0x7fff001fed54 = v7530;
    *(uint8_t*)0x7fff001fed53 = v7531;
    *(uint8_t*)0x7fff001fed52 = v7532;
    *(uint8_t*)0x7fff001fed51 = v7533;
    *(uint128_t*)0x7fff001fed50 = v8288;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t639;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v7644;
    *(uint8_t*)0x7fff001fed9e = v7645;
    *(uint8_t*)0x7fff001fed9d = v7646;
    *(uint8_t*)0x7fff001fed9c = v7647;
    *(uint8_t*)0x7fff001fed9b = v7648;
    *(uint8_t*)0x7fff001fed9a = v7649;
    *(uint8_t*)0x7fff001fed99 = v7650;
    *(uint8_t*)0x7fff001fed97 = v7606;
    *(uint8_t*)0x7fff001fed96 = v7607;
    *(uint8_t*)0x7fff001fed95 = v7608;
    *(uint8_t*)0x7fff001fed94 = v7609;
    *(uint8_t*)0x7fff001fed93 = v7610;
    *(uint8_t*)0x7fff001fed92 = v7611;
    *(uint8_t*)0x7fff001fed91 = v7612;
    *(uint128_t*)0x7fff001fed90 = v8441;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t640;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v7834;
    *(uint8_t*)0x7fff001fedfe = v7835;
    *(uint8_t*)0x7fff001fedfd = v7836;
    *(uint8_t*)0x7fff001fedfc = v7837;
    *(uint8_t*)0x7fff001fedfb = v7838;
    *(uint8_t*)0x7fff001fedfa = v7839;
    *(uint8_t*)0x7fff001fedf9 = v7840;
    *(uint8_t*)0x7fff001fedf7 = v7823;
    *(uint8_t*)0x7fff001fedf6 = v7824;
    *(uint8_t*)0x7fff001fedf5 = v7825;
    *(uint8_t*)0x7fff001fedf4 = v7826;
    *(uint8_t*)0x7fff001fedf3 = v7827;
    *(uint8_t*)0x7fff001fedf2 = v7828;
    *(uint8_t*)0x7fff001fedf1 = v7829;
    *(uint128_t*)0x7fff001fedf0 = v8670;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t641;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v7856;
    *(uint8_t*)0x7fff001fee0e = v7857;
    *(uint8_t*)0x7fff001fee0d = v7858;
    *(uint8_t*)0x7fff001fee0c = v7859;
    *(uint8_t*)0x7fff001fee0b = v7860;
    *(uint8_t*)0x7fff001fee0a = v7861;
    *(uint8_t*)0x7fff001fee09 = v7862;
    *(uint8_t*)0x7fff001fee07 = v7845;
    *(uint8_t*)0x7fff001fee06 = v7846;
    *(uint8_t*)0x7fff001fee05 = v7847;
    *(uint8_t*)0x7fff001fee04 = v7848;
    *(uint8_t*)0x7fff001fee03 = v7849;
    *(uint8_t*)0x7fff001fee02 = v7850;
    *(uint8_t*)0x7fff001fee01 = v7851;
    *(uint128_t*)0x7fff001fee00 = v8709;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t642;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v7897;
    *(uint8_t*)0x7fff001fee2e = v7898;
    *(uint8_t*)0x7fff001fee2d = v7899;
    *(uint8_t*)0x7fff001fee2c = v7900;
    *(uint8_t*)0x7fff001fee2b = v7901;
    *(uint8_t*)0x7fff001fee2a = v7902;
    *(uint8_t*)0x7fff001fee29 = v7903;
    *(uint8_t*)0x7fff001fee27 = v7878;
    *(uint8_t*)0x7fff001fee26 = v7879;
    *(uint8_t*)0x7fff001fee25 = v7880;
    *(uint8_t*)0x7fff001fee24 = v7881;
    *(uint8_t*)0x7fff001fee23 = v7882;
    *(uint8_t*)0x7fff001fee22 = v7883;
    *(uint8_t*)0x7fff001fee21 = v7884;
    *(uint128_t*)0x7fff001fee20 = v8786;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t643;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v7957;
    *(uint8_t*)0x7fff001fee5e = v7958;
    *(uint8_t*)0x7fff001fee5d = v7959;
    *(uint8_t*)0x7fff001fee5c = v7960;
    *(uint8_t*)0x7fff001fee5b = v7961;
    *(uint8_t*)0x7fff001fee5a = v7962;
    *(uint8_t*)0x7fff001fee59 = v7963;
    *(uint8_t*)0x7fff001fee57 = v7938;
    *(uint8_t*)0x7fff001fee56 = v7939;
    *(uint8_t*)0x7fff001fee55 = v7940;
    *(uint8_t*)0x7fff001fee54 = v7941;
    *(uint8_t*)0x7fff001fee53 = v7942;
    *(uint8_t*)0x7fff001fee52 = v7943;
    *(uint8_t*)0x7fff001fee51 = v7944;
    *(uint128_t*)0x7fff001fee50 = v8901;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t644;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v7987;
    *(uint8_t*)0x7fff001fee6e = v7988;
    *(uint8_t*)0x7fff001fee6d = v7989;
    *(uint8_t*)0x7fff001fee6c = v7990;
    *(uint8_t*)0x7fff001fee6b = v7991;
    *(uint8_t*)0x7fff001fee6a = v7992;
    *(uint8_t*)0x7fff001fee69 = v7993;
    *(uint8_t*)0x7fff001fee67 = v7968;
    *(uint8_t*)0x7fff001fee66 = v7969;
    *(uint8_t*)0x7fff001fee65 = v7970;
    *(uint8_t*)0x7fff001fee64 = v7971;
    *(uint8_t*)0x7fff001fee63 = v7972;
    *(uint8_t*)0x7fff001fee62 = v7973;
    *(uint8_t*)0x7fff001fee61 = v7974;
    *(uint128_t*)0x7fff001fee60 = v8940;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t645;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v7998;
    *(uint8_t*)0x7fff001fee7e = v7999;
    *(uint8_t*)0x7fff001fee7d = v8000;
    *(uint8_t*)0x7fff001fee7c = v8001;
    *(uint8_t*)0x7fff001fee7b = v8002;
    *(uint8_t*)0x7fff001fee7a = v8003;
    *(uint8_t*)0x7fff001fee79 = v8004;
    *(uint8_t*)0x7fff001fee77 = v7979;
    *(uint8_t*)0x7fff001fee76 = v7980;
    *(uint8_t*)0x7fff001fee75 = v7981;
    *(uint8_t*)0x7fff001fee74 = v7982;
    *(uint8_t*)0x7fff001fee73 = v7983;
    *(uint8_t*)0x7fff001fee72 = v7984;
    *(uint8_t*)0x7fff001fee71 = v7985;
    *(uint128_t*)0x7fff001fee70 = v8979;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140065522: push rbp
    *(uint8_t*)0x7fff001fed07 = t608;
    *(uint8_t*)0x7fff001fed06 = t609;
    *(uint8_t*)0x7fff001fed05 = t610;
    *(uint8_t*)0x7fff001fed04 = t611;
    *(uint8_t*)0x7fff001fed03 = t612;
    *(uint8_t*)0x7fff001fed02 = t613;
    *(uint8_t*)0x7fff001fed01 = t614;
    *(uint64_t*)0x7fff001fed00 = v7396;

    // 0x14006552e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fecef = t646;
    *(uint8_t*)0x7fff001fecee = t647;
    *(uint8_t*)0x7fff001feced = t648;
    *(uint8_t*)0x7fff001fecec = t649;
    *(uint8_t*)0x7fff001feceb = t650;
    *(uint8_t*)0x7fff001fecea = t651;
    *(uint8_t*)0x7fff001fece9 = t652;
    *(uint64_t*)0x7fff001fece8 = v9135;

    // 0x140065541: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fece7 = t653;
    *(uint8_t*)0x7fff001fece6 = t654;
    *(uint8_t*)0x7fff001fece5 = t655;
    *(uint8_t*)0x7fff001fece4 = t656;
    *(uint8_t*)0x7fff001fece3 = t657;
    *(uint8_t*)0x7fff001fece2 = t658;
    *(uint8_t*)0x7fff001fece1 = t659;
    *(uint64_t*)0x7fff001fece0 = v9152;

    // 0x14006554d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fecdf = t660;
    *(uint8_t*)0x7fff001fecde = t661;
    *(uint8_t*)0x7fff001fecdd = t662;
    *(uint8_t*)0x7fff001fecdc = t663;
    *(uint8_t*)0x7fff001fecdb = t664;
    *(uint8_t*)0x7fff001fecda = t665;
    *(uint8_t*)0x7fff001fecd9 = t666;
    *(uint64_t*)0x7fff001fecd8 = v9165;

    // 0x140065569: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fecd7 = t667;
    *(uint8_t*)0x7fff001fecd6 = t668;
    *(uint8_t*)0x7fff001fecd5 = t669;
    *(uint8_t*)0x7fff001fecd4 = t670;
    *(uint8_t*)0x7fff001fecd3 = t671;
    *(uint8_t*)0x7fff001fecd2 = t672;
    *(uint8_t*)0x7fff001fecd1 = t673;
    *(uint64_t*)0x7fff001fecd0 = v9182;

    // 0x14006559d: mov qword ptr [rcx - 8], r8
    *(uint8_t*)0x7fff001feff7 = t674;
    *(uint8_t*)0x7fff001feff6 = t675;
    *(uint8_t*)0x7fff001feff5 = t676;
    *(uint8_t*)0x7fff001feff4 = t677;
    *(uint8_t*)0x7fff001feff3 = t678;
    *(uint8_t*)0x7fff001feff2 = t679;
    *(uint8_t*)0x7fff001feff1 = t680;
    *(uint64_t*)0x7fff001feff0 = v9197;

    // 0x1400655a1: mov qword ptr [rcx - 0x10], r15
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v9152;

    // 0x1400655a5: mov qword ptr [rcx - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v9195;

    // 0x1400655a9: mov qword ptr [rcx - 0x20], rdx
    *(uint64_t*)0x7fff001fefd8 = v9150;

    // 0x1400655ad: mov qword ptr [rcx - 0x28], r14
    *(uint8_t*)0x7fff001fefd7 = t660;
    *(uint8_t*)0x7fff001fefd6 = t661;
    *(uint8_t*)0x7fff001fefd5 = t662;
    *(uint8_t*)0x7fff001fefd4 = t663;
    *(uint8_t*)0x7fff001fefd3 = t664;
    *(uint8_t*)0x7fff001fefd2 = t665;
    *(uint8_t*)0x7fff001fefd1 = t666;
    *(uint64_t*)0x7fff001fefd0 = v9165;

    // 0x1400655b1: mov qword ptr [rcx - 0x30], r13
    *(uint8_t*)0x7fff001fefcf = t688;
    *(uint8_t*)0x7fff001fefce = t689;
    *(uint8_t*)0x7fff001fefcd = t690;
    *(uint8_t*)0x7fff001fefcc = t691;
    *(uint8_t*)0x7fff001fefcb = t692;
    *(uint8_t*)0x7fff001fefca = t693;
    *(uint8_t*)0x7fff001fefc9 = t694;
    *(uint64_t*)0x7fff001fefc8 = v9203;

    // 0x1400655b5: mov qword ptr [rcx - 0x38], r9
    *(uint8_t*)0x7fff001fefc7 = t695;
    *(uint8_t*)0x7fff001fefc6 = t696;
    *(uint8_t*)0x7fff001fefc5 = t697;
    *(uint8_t*)0x7fff001fefc4 = t698;
    *(uint8_t*)0x7fff001fefc3 = t699;
    *(uint8_t*)0x7fff001fefc2 = t700;
    *(uint8_t*)0x7fff001fefc1 = t701;
    *(uint64_t*)0x7fff001fefc0 = v9199;

    // 0x1400655b9: mov qword ptr [rcx - 0x40], rax
    *(uint8_t*)0x7fff001fefbf = t702;
    *(uint8_t*)0x7fff001fefbe = t703;
    *(uint8_t*)0x7fff001fefbd = t704;
    *(uint8_t*)0x7fff001fefbc = t705;
    *(uint8_t*)0x7fff001fefbb = t706;
    *(uint8_t*)0x7fff001fefba = t707;
    *(uint8_t*)0x7fff001fefb9 = t708;
    *(uint64_t*)0x7fff001fefb8 = v9201;

    // 0x1400655ca: test r10, r10
    *(bytes<0>*)<sym> = v9205;

    // 0x1400655cd: mov r15d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x140065601: mov qword ptr [rdi + 0x373f55], rbx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v9339;

    // 0x140065617: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fecf7 = t710;
    *(uint8_t*)0x7fff001fecf6 = t711;
    *(uint8_t*)0x7fff001fecf5 = t712;
    *(uint8_t*)0x7fff001fecf4 = t713;
    *(uint8_t*)0x7fff001fecf3 = t714;
    *(uint8_t*)0x7fff001fecf2 = t715;
    *(uint8_t*)0x7fff001fecf1 = t716;
    *(uint64_t*)0x7fff001fecf0 = v9356;

    // 0x14006561f: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fecff = t717;
    *(uint8_t*)0x7fff001fecfe = t718;
    *(uint8_t*)0x7fff001fecfd = t719;
    *(uint8_t*)0x7fff001fecfc = t720;
    *(uint8_t*)0x7fff001fecfb = t721;
    *(uint8_t*)0x7fff001fecfa = t722;
    *(uint8_t*)0x7fff001fecf9 = t723;
    *(uint64_t*)0x7fff001fecf8 = v9369;

    // 0x14006563d: test r10, r10
    *(bytes<0>*)<sym> = v9205;

    // 0x140065657: test r10, r10
    *(bytes<0>*)<sym> = v9205;

    // 0x14006565f: test r10, r10
    *(bytes<0>*)<sym> = v9205;

    // 0x140065678: mov qword ptr [r10], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x14;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v9443;

    // 0x14006567b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fed17 = t724;
    *(uint8_t*)0x7fff001fed16 = t725;
    *(uint8_t*)0x7fff001fed15 = t726;
    *(uint8_t*)0x7fff001fed14 = t727;
    *(uint8_t*)0x7fff001fed13 = t728;
    *(uint8_t*)0x7fff001fed12 = t729;
    *(uint8_t*)0x7fff001fed11 = t730;
    *(uint64_t*)0x7fff001fed10 = v9428;

    // 0x14006567f: mov qword ptr [r12 + 0x28], r14
    *(uint8_t*)0x7fff001fed3f = t731;
    *(uint8_t*)0x7fff001fed3e = t732;
    *(uint8_t*)0x7fff001fed3d = t733;
    *(uint8_t*)0x7fff001fed3c = t734;
    *(uint8_t*)0x7fff001fed3b = t735;
    *(uint8_t*)0x7fff001fed3a = t736;
    *(uint8_t*)0x7fff001fed39 = t737;
    *(uint64_t*)0x7fff001fed38 = v9408;

    // 0x140065684: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fed5f = t738;
    *(uint8_t*)0x7fff001fed5e = t739;
    *(uint8_t*)0x7fff001fed5d = t740;
    *(uint8_t*)0x7fff001fed5c = t741;
    *(uint8_t*)0x7fff001fed5b = t742;
    *(uint8_t*)0x7fff001fed5a = t743;
    *(uint8_t*)0x7fff001fed59 = t744;
    *(uint64_t*)0x7fff001fed58 = v9406;

    // 0x140065689: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fed97 = t745;
    *(uint8_t*)0x7fff001fed96 = t746;
    *(uint8_t*)0x7fff001fed95 = t747;
    *(uint8_t*)0x7fff001fed94 = t748;
    *(uint8_t*)0x7fff001fed93 = t749;
    *(uint8_t*)0x7fff001fed92 = t750;
    *(uint8_t*)0x7fff001fed91 = t751;
    *(uint64_t*)0x7fff001fed90 = v9410;

    // 0x140065698: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fedb0 = v9506;

    // 0x1400656a0: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fedf7 = t752;
    *(uint8_t*)0x7fff001fedf6 = t753;
    *(uint8_t*)0x7fff001fedf5 = t754;
    *(uint8_t*)0x7fff001fedf4 = t755;
    *(uint8_t*)0x7fff001fedf3 = t756;
    *(uint8_t*)0x7fff001fedf2 = t757;
    *(uint8_t*)0x7fff001fedf1 = t758;
    *(uint64_t*)0x7fff001fedf0 = v9412;

    // 0x1400656a8: mov qword ptr [r12 + 0xe8], rbx
    *(uint64_t*)0x7fff001fedf8 = v9339;

    // 0x1400656b4: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fee0f = t759;
    *(uint8_t*)0x7fff001fee0e = t760;
    *(uint8_t*)0x7fff001fee0d = t761;
    *(uint8_t*)0x7fff001fee0c = t762;
    *(uint8_t*)0x7fff001fee0b = t763;
    *(uint8_t*)0x7fff001fee0a = t764;
    *(uint8_t*)0x7fff001fee09 = t765;
    *(uint64_t*)0x7fff001fee08 = v9547;

    // 0x1400656bc: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fee5f = t766;
    *(uint8_t*)0x7fff001fee5e = t767;
    *(uint8_t*)0x7fff001fee5d = t768;
    *(uint8_t*)0x7fff001fee5c = t769;
    *(uint8_t*)0x7fff001fee5b = t770;
    *(uint8_t*)0x7fff001fee5a = t771;
    *(uint8_t*)0x7fff001fee59 = t772;
    *(uint64_t*)0x7fff001fee58 = v9314;

    // 0x1400656c8: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fee67 = t773;
    *(uint8_t*)0x7fff001fee66 = t774;
    *(uint8_t*)0x7fff001fee65 = t775;
    *(uint8_t*)0x7fff001fee64 = t776;
    *(uint8_t*)0x7fff001fee63 = t777;
    *(uint8_t*)0x7fff001fee62 = t778;
    *(uint8_t*)0x7fff001fee61 = t779;
    *(uint64_t*)0x7fff001fee60 = v9571;

    // 0x1400656d0: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fee7f = t780;
    *(uint8_t*)0x7fff001fee7e = t781;
    *(uint8_t*)0x7fff001fee7d = t782;
    *(uint8_t*)0x7fff001fee7c = t783;
    *(uint8_t*)0x7fff001fee7b = t784;
    *(uint8_t*)0x7fff001fee7a = t785;
    *(uint8_t*)0x7fff001fee79 = t786;
    *(uint64_t*)0x7fff001fee78 = v9386;

    // 0x14259ff32: mov qword ptr [r12 + 0x40], r9
    *(uint64_t*)0x7fff001fed50 = v9631;

    // 0x14259ff37: mov qword ptr [r12 + 0x48], r11
    *(uint8_t*)0x7fff001fed5f = t787;
    *(uint8_t*)0x7fff001fed5e = t788;
    *(uint8_t*)0x7fff001fed5d = t789;
    *(uint8_t*)0x7fff001fed5c = t790;
    *(uint8_t*)0x7fff001fed5b = t791;
    *(uint8_t*)0x7fff001fed5a = t792;
    *(uint8_t*)0x7fff001fed59 = t793;
    *(uint64_t*)0x7fff001fed58 = v9635;

    // 0x14259ff3c: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fed97 = t794;
    *(uint8_t*)0x7fff001fed96 = t795;
    *(uint8_t*)0x7fff001fed95 = t796;
    *(uint8_t*)0x7fff001fed94 = t797;
    *(uint8_t*)0x7fff001fed93 = t798;
    *(uint8_t*)0x7fff001fed92 = t799;
    *(uint8_t*)0x7fff001fed91 = t800;
    *(uint64_t*)0x7fff001fed90 = v9629;

    // 0x14259ff44: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fee07 = t801;
    *(uint8_t*)0x7fff001fee06 = t802;
    *(uint8_t*)0x7fff001fee05 = t803;
    *(uint8_t*)0x7fff001fee04 = t804;
    *(uint8_t*)0x7fff001fee03 = t805;
    *(uint8_t*)0x7fff001fee02 = t806;
    *(uint8_t*)0x7fff001fee01 = t807;
    *(uint64_t*)0x7fff001fee00 = v9633;

    // 0x14259ff4c: mov qword ptr [r12 + 0x118], rsi
    *(uint8_t*)0x7fff001fee2f = t808;
    *(uint8_t*)0x7fff001fee2e = t809;
    *(uint8_t*)0x7fff001fee2d = t810;
    *(uint8_t*)0x7fff001fee2c = t811;
    *(uint8_t*)0x7fff001fee2b = t812;
    *(uint8_t*)0x7fff001fee2a = t813;
    *(uint8_t*)0x7fff001fee29 = t814;
    *(uint64_t*)0x7fff001fee28 = v9625;

    // 0x14259ff54: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fee5f = t815;
    *(uint8_t*)0x7fff001fee5e = t816;
    *(uint8_t*)0x7fff001fee5d = t817;
    *(uint8_t*)0x7fff001fee5c = t818;
    *(uint8_t*)0x7fff001fee5b = t819;
    *(uint8_t*)0x7fff001fee5a = t820;
    *(uint8_t*)0x7fff001fee59 = t821;
    *(uint64_t*)0x7fff001fee58 = v9623;

    // 0x14259ff5c: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fee67 = t822;
    *(uint8_t*)0x7fff001fee66 = t823;
    *(uint8_t*)0x7fff001fee65 = t824;
    *(uint8_t*)0x7fff001fee64 = t825;
    *(uint8_t*)0x7fff001fee63 = t826;
    *(uint8_t*)0x7fff001fee62 = t827;
    *(uint8_t*)0x7fff001fee61 = t828;
    *(uint64_t*)0x7fff001fee60 = v9627;

    // 0x14259ff64: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001feea7 = t829;
    *(uint8_t*)0x7fff001feea6 = t830;
    *(uint8_t*)0x7fff001feea5 = t831;
    *(uint8_t*)0x7fff001feea4 = t832;
    *(uint8_t*)0x7fff001feea3 = t833;
    *(uint8_t*)0x7fff001feea2 = t834;
    *(uint8_t*)0x7fff001feea1 = t835;
    *(uint64_t*)0x7fff001feea0 = v9637;

    // 0x14259ff6c: mov qword ptr [r12 + 0x198], 0x128
    *(uint64_t*)0x7fff001feea8 = 0x128;

    // 0x14259ff7f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001feeb0 = v9738;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v9760;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t836;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v9728;
    *(uint8_t*)0x7fff001fefd6 = v9729;
    *(uint8_t*)0x7fff001fefd5 = v9730;
    *(uint8_t*)0x7fff001fefd4 = v9731;
    *(uint8_t*)0x7fff001fefd3 = v9732;
    *(uint8_t*)0x7fff001fefd2 = v9733;
    *(uint8_t*)0x7fff001fefd1 = v9734;
    *(uint8_t*)0x7fff001fefcf = v9717;
    *(uint8_t*)0x7fff001fefce = v9718;
    *(uint8_t*)0x7fff001fefcd = v9719;
    *(uint8_t*)0x7fff001fefcc = v9720;
    *(uint8_t*)0x7fff001fefcb = v9721;
    *(uint8_t*)0x7fff001fefca = v9722;
    *(uint8_t*)0x7fff001fefc9 = v9723;
    *(uint128_t*)0x7fff001fefc8 = v9786;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t837;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v9585;
    *(uint8_t*)0x7fff001fefa6 = v9586;
    *(uint8_t*)0x7fff001fefa5 = v9587;
    *(uint8_t*)0x7fff001fefa4 = v9588;
    *(uint8_t*)0x7fff001fefa3 = v9589;
    *(uint8_t*)0x7fff001fefa2 = v9590;
    *(uint8_t*)0x7fff001fefa1 = v9591;
    *(uint8_t*)0x7fff001fef9f = v8991;
    *(uint8_t*)0x7fff001fef9e = v8992;
    *(uint8_t*)0x7fff001fef9d = v8993;
    *(uint8_t*)0x7fff001fef9c = v8994;
    *(uint8_t*)0x7fff001fef9b = v8995;
    *(uint8_t*)0x7fff001fef9a = v8996;
    *(uint8_t*)0x7fff001fef99 = v8997;
    *(uint128_t*)0x7fff001fef98 = v9877;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t838;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v8944;
    *(uint8_t*)0x7fff001fef96 = v8945;
    *(uint8_t*)0x7fff001fef95 = v8946;
    *(uint8_t*)0x7fff001fef94 = v8947;
    *(uint8_t*)0x7fff001fef93 = v8948;
    *(uint8_t*)0x7fff001fef92 = v8949;
    *(uint8_t*)0x7fff001fef91 = v8950;
    *(uint8_t*)0x7fff001fef8f = v9706;
    *(uint8_t*)0x7fff001fef8e = v9707;
    *(uint8_t*)0x7fff001fef8d = v9708;
    *(uint8_t*)0x7fff001fef8c = v9709;
    *(uint8_t*)0x7fff001fef8b = v9710;
    *(uint8_t*)0x7fff001fef8a = v9711;
    *(uint8_t*)0x7fff001fef89 = v9712;
    *(uint128_t*)0x7fff001fef88 = v9908;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t839;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v9695;
    *(uint8_t*)0x7fff001fef86 = v9696;
    *(uint8_t*)0x7fff001fef85 = v9697;
    *(uint8_t*)0x7fff001fef84 = v9698;
    *(uint8_t*)0x7fff001fef83 = v9699;
    *(uint8_t*)0x7fff001fef82 = v9700;
    *(uint8_t*)0x7fff001fef81 = v9701;
    *(uint8_t*)0x7fff001fef7f = v8913;
    *(uint8_t*)0x7fff001fef7e = v8914;
    *(uint8_t*)0x7fff001fef7d = v8915;
    *(uint8_t*)0x7fff001fef7c = v8916;
    *(uint8_t*)0x7fff001fef7b = v8917;
    *(uint8_t*)0x7fff001fef7a = v8918;
    *(uint8_t*)0x7fff001fef79 = v8919;
    *(uint128_t*)0x7fff001fef78 = v9939;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t840;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v9684;
    *(uint8_t*)0x7fff001fef56 = v9685;
    *(uint8_t*)0x7fff001fef55 = v9686;
    *(uint8_t*)0x7fff001fef54 = v9687;
    *(uint8_t*)0x7fff001fef53 = v9688;
    *(uint8_t*)0x7fff001fef52 = v9689;
    *(uint8_t*)0x7fff001fef51 = v9690;
    *(uint8_t*)0x7fff001fef4f = v8798;
    *(uint8_t*)0x7fff001fef4e = v8799;
    *(uint8_t*)0x7fff001fef4d = v8800;
    *(uint8_t*)0x7fff001fef4c = v8801;
    *(uint8_t*)0x7fff001fef4b = v8802;
    *(uint8_t*)0x7fff001fef4a = v8803;
    *(uint8_t*)0x7fff001fef49 = v8804;
    *(uint128_t*)0x7fff001fef48 = v10030;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t841;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v9550;
    *(uint8_t*)0x7fff001fef36 = v9551;
    *(uint8_t*)0x7fff001fef35 = v9552;
    *(uint8_t*)0x7fff001fef34 = v9553;
    *(uint8_t*)0x7fff001fef33 = v9554;
    *(uint8_t*)0x7fff001fef32 = v9555;
    *(uint8_t*)0x7fff001fef31 = v9556;
    *(uint8_t*)0x7fff001fef2f = v9673;
    *(uint8_t*)0x7fff001fef2e = v9674;
    *(uint8_t*)0x7fff001fef2d = v9675;
    *(uint8_t*)0x7fff001fef2c = v9676;
    *(uint8_t*)0x7fff001fef2b = v9677;
    *(uint8_t*)0x7fff001fef2a = v9678;
    *(uint8_t*)0x7fff001fef29 = v9679;
    *(uint128_t*)0x7fff001fef28 = v10091;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t842;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v9537;
    *(uint8_t*)0x7fff001fef26 = v9538;
    *(uint8_t*)0x7fff001fef25 = v9539;
    *(uint8_t*)0x7fff001fef24 = v9540;
    *(uint8_t*)0x7fff001fef23 = v9541;
    *(uint8_t*)0x7fff001fef22 = v9542;
    *(uint8_t*)0x7fff001fef21 = v9543;
    *(uint8_t*)0x7fff001fef1f = v9526;
    *(uint8_t*)0x7fff001fef1e = v9527;
    *(uint8_t*)0x7fff001fef1d = v9528;
    *(uint8_t*)0x7fff001fef1c = v9529;
    *(uint8_t*)0x7fff001fef1b = v9530;
    *(uint8_t*)0x7fff001fef1a = v9531;
    *(uint8_t*)0x7fff001fef19 = v9532;
    *(uint128_t*)0x7fff001fef18 = v10122;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t843;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v8445;
    *(uint8_t*)0x7fff001feec6 = v8446;
    *(uint8_t*)0x7fff001feec5 = v8447;
    *(uint8_t*)0x7fff001feec4 = v8448;
    *(uint8_t*)0x7fff001feec3 = v8449;
    *(uint8_t*)0x7fff001feec2 = v8450;
    *(uint8_t*)0x7fff001feec1 = v8451;
    *(uint8_t*)0x7fff001feebf = v9662;
    *(uint8_t*)0x7fff001feebe = v9663;
    *(uint8_t*)0x7fff001feebd = v9664;
    *(uint8_t*)0x7fff001feebc = v9665;
    *(uint8_t*)0x7fff001feebb = v9666;
    *(uint8_t*)0x7fff001feeba = v9667;
    *(uint8_t*)0x7fff001feeb9 = v9668;
    *(uint128_t*)0x7fff001feeb8 = v10303;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t844;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v9651;
    *(uint8_t*)0x7fff001fee86 = v9652;
    *(uint8_t*)0x7fff001fee85 = v9653;
    *(uint8_t*)0x7fff001fee84 = v9654;
    *(uint8_t*)0x7fff001fee83 = v9655;
    *(uint8_t*)0x7fff001fee82 = v9656;
    *(uint8_t*)0x7fff001fee81 = v9657;
    *(uint8_t*)0x7fff001fee7f = v9640;
    *(uint8_t*)0x7fff001fee7e = v9641;
    *(uint8_t*)0x7fff001fee7d = v9642;
    *(uint8_t*)0x7fff001fee7c = v9643;
    *(uint8_t*)0x7fff001fee7b = v9644;
    *(uint8_t*)0x7fff001fee7a = v9645;
    *(uint8_t*)0x7fff001fee79 = v9646;
    *(uint128_t*)0x7fff001fee78 = v10424;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t845;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v9474;
    *(uint8_t*)0x7fff001fee66 = v9475;
    *(uint8_t*)0x7fff001fee65 = v9476;
    *(uint8_t*)0x7fff001fee64 = v9477;
    *(uint8_t*)0x7fff001fee63 = v9478;
    *(uint8_t*)0x7fff001fee62 = v9479;
    *(uint8_t*)0x7fff001fee61 = v9480;
    *(uint8_t*)0x7fff001fee5f = v8223;
    *(uint8_t*)0x7fff001fee5e = v8224;
    *(uint8_t*)0x7fff001fee5d = v8225;
    *(uint8_t*)0x7fff001fee5c = v8226;
    *(uint8_t*)0x7fff001fee5b = v8227;
    *(uint8_t*)0x7fff001fee5a = v8228;
    *(uint8_t*)0x7fff001fee59 = v8229;
    *(uint128_t*)0x7fff001fee58 = v10485;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t846;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee47 = v8138;
    *(uint8_t*)0x7fff001fee46 = v8139;
    *(uint8_t*)0x7fff001fee45 = v8140;
    *(uint8_t*)0x7fff001fee44 = v8141;
    *(uint8_t*)0x7fff001fee43 = v8142;
    *(uint8_t*)0x7fff001fee42 = v8143;
    *(uint8_t*)0x7fff001fee41 = v8144;
    *(uint8_t*)0x7fff001fee3f = v9463;
    *(uint8_t*)0x7fff001fee3e = v9464;
    *(uint8_t*)0x7fff001fee3d = v9465;
    *(uint8_t*)0x7fff001fee3c = v9466;
    *(uint8_t*)0x7fff001fee3b = v9467;
    *(uint8_t*)0x7fff001fee3a = v9468;
    *(uint8_t*)0x7fff001fee39 = v9469;
    *(uint128_t*)0x7fff001fee38 = v10546;

    // 0x140136b23: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t847;
    *(uint8_t*)0x7fff001fef36 = t848;
    *(uint8_t*)0x7fff001fef35 = t849;
    *(uint8_t*)0x7fff001fef34 = t850;
    *(uint8_t*)0x7fff001fef33 = t851;
    *(uint8_t*)0x7fff001fef32 = t852;
    *(uint8_t*)0x7fff001fef31 = t853;
    *(uint64_t*)0x7fff001fef30 = v10597;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t854;
    *(uint8_t*)0x7fff001fee4e = t855;
    *(uint8_t*)0x7fff001fee4d = t856;
    *(uint8_t*)0x7fff001fee4c = t857;
    *(uint8_t*)0x7fff001fee4b = t858;
    *(uint8_t*)0x7fff001fee4a = t859;
    *(uint8_t*)0x7fff001fee49 = t860;
    *(uint64_t*)0x7fff001fee48 = v10635;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t861;
    *(uint8_t*)0x7fff001fee76 = t862;
    *(uint8_t*)0x7fff001fee75 = t863;
    *(uint8_t*)0x7fff001fee74 = t864;
    *(uint8_t*)0x7fff001fee73 = t865;
    *(uint8_t*)0x7fff001fee72 = t866;
    *(uint8_t*)0x7fff001fee71 = t867;
    *(uint64_t*)0x7fff001fee70 = v10641;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v10645;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t868;
    *(uint8_t*)0x7fff001fee96 = t869;
    *(uint8_t*)0x7fff001fee95 = t870;
    *(uint8_t*)0x7fff001fee94 = t871;
    *(uint8_t*)0x7fff001fee93 = t872;
    *(uint8_t*)0x7fff001fee92 = t873;
    *(uint8_t*)0x7fff001fee91 = t874;
    *(uint64_t*)0x7fff001fee90 = v10647;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t875;
    *(uint8_t*)0x7fff001feece = t876;
    *(uint8_t*)0x7fff001feecd = t877;
    *(uint8_t*)0x7fff001feecc = t878;
    *(uint8_t*)0x7fff001feecb = t879;
    *(uint8_t*)0x7fff001feeca = t880;
    *(uint8_t*)0x7fff001feec9 = t881;
    *(uint64_t*)0x7fff001feec8 = v10655;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10667;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10910;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v10924;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v10958;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xef;
    *(uint64_t*)0x7fff001fee28 = v10971;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t882;
    *(uint8_t*)0x7fff001fee26 = t883;
    *(uint8_t*)0x7fff001fee25 = t884;
    *(uint8_t*)0x7fff001fee24 = t885;
    *(uint8_t*)0x7fff001fee23 = t886;
    *(uint8_t*)0x7fff001fee22 = t887;
    *(uint8_t*)0x7fff001fee21 = t888;
    *(uint64_t*)0x7fff001fee20 = v10685;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v11033;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t889;
    *(uint8_t*)0x7fff001fef2e = t890;
    *(uint8_t*)0x7fff001fef2d = t891;
    *(uint8_t*)0x7fff001fef2c = t892;
    *(uint8_t*)0x7fff001fef2b = t893;
    *(uint8_t*)0x7fff001fef2a = t894;
    *(uint8_t*)0x7fff001fef29 = t895;
    *(uint64_t*)0x7fff001fef28 = v10665;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v11049;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t896;
    *(uint8_t*)0x7fff001fef3e = t897;
    *(uint8_t*)0x7fff001fef3d = t898;
    *(uint8_t*)0x7fff001fef3c = t899;
    *(uint8_t*)0x7fff001fef3b = t900;
    *(uint8_t*)0x7fff001fef3a = t901;
    *(uint8_t*)0x7fff001fef39 = t902;
    *(uint64_t*)0x7fff001fef38 = v10669;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t903;
    *(uint8_t*)0x7fff001fef46 = t904;
    *(uint8_t*)0x7fff001fef45 = t905;
    *(uint8_t*)0x7fff001fef44 = t906;
    *(uint8_t*)0x7fff001fef43 = t907;
    *(uint8_t*)0x7fff001fef42 = t908;
    *(uint8_t*)0x7fff001fef41 = t909;
    *(uint64_t*)0x7fff001fef40 = v10671;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10673;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t910;
    *(uint8_t*)0x7fff001fef66 = t911;
    *(uint8_t*)0x7fff001fef65 = t912;
    *(uint8_t*)0x7fff001fef64 = t913;
    *(uint8_t*)0x7fff001fef63 = t914;
    *(uint8_t*)0x7fff001fef62 = t915;
    *(uint8_t*)0x7fff001fef61 = t916;
    *(uint64_t*)0x7fff001fef60 = v10677;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10679;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t917;
    *(uint8_t*)0x7fff001fef96 = t918;
    *(uint8_t*)0x7fff001fef95 = t919;
    *(uint8_t*)0x7fff001fef94 = t920;
    *(uint8_t*)0x7fff001fef93 = t921;
    *(uint8_t*)0x7fff001fef92 = t922;
    *(uint8_t*)0x7fff001fef91 = t923;
    *(uint64_t*)0x7fff001fef90 = v11046;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t924;
    *(uint8_t*)0x7fff001fef9e = t925;
    *(uint8_t*)0x7fff001fef9d = t926;
    *(uint8_t*)0x7fff001fef9c = t927;
    *(uint8_t*)0x7fff001fef9b = t928;
    *(uint8_t*)0x7fff001fef9a = t929;
    *(uint8_t*)0x7fff001fef99 = t930;
    *(uint64_t*)0x7fff001fef98 = v10687;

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
    *(uint8_t*)0x7fff001fefb7 = t931;
    *(uint8_t*)0x7fff001fefb6 = t932;
    *(uint8_t*)0x7fff001fefb5 = t933;
    *(uint8_t*)0x7fff001fefb4 = t934;
    *(uint8_t*)0x7fff001fefb3 = t935;
    *(uint8_t*)0x7fff001fefb2 = t936;
    *(uint8_t*)0x7fff001fefb1 = t937;
    *(uint64_t*)0x7fff001fefb0 = v10691;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b9570: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11320;

    // 0x1425cdff6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11353;

    // 0x1425ce007: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11374;

    // 0x141d23800: push rbp
    *(uint8_t*)0x7fff001fee37 = t910;
    *(uint8_t*)0x7fff001fee36 = t911;
    *(uint8_t*)0x7fff001fee35 = t912;
    *(uint8_t*)0x7fff001fee34 = t913;
    *(uint8_t*)0x7fff001fee33 = t914;
    *(uint8_t*)0x7fff001fee32 = t915;
    *(uint8_t*)0x7fff001fee31 = t916;
    *(uint64_t*)0x7fff001fee30 = v10677;

    // 0x141d2380f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x97;
    *(uint8_t*)0x7fff001fed7e = 0xe0;
    *(uint8_t*)0x7fff001fed7d = 0xe2;
    *(uint8_t*)0x7fff001fed7c = 0x65;
    *(uint8_t*)0x7fff001fed7b = 0x5a;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0xc6;
    *(uint64_t*)0x7fff001fed78 = v11435;

    // 0x141d2381b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t938;
    *(uint8_t*)0x7fff001fedf6 = t939;
    *(uint8_t*)0x7fff001fedf5 = t940;
    *(uint8_t*)0x7fff001fedf4 = t941;
    *(uint8_t*)0x7fff001fedf3 = t942;
    *(uint8_t*)0x7fff001fedf2 = t943;
    *(uint8_t*)0x7fff001fedf1 = t944;
    *(uint64_t*)0x7fff001fedf0 = v11448;

    // 0x141d23824: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t945;
    *(uint8_t*)0x7fff001fedbe = t946;
    *(uint8_t*)0x7fff001fedbd = t947;
    *(uint8_t*)0x7fff001fedbc = t948;
    *(uint8_t*)0x7fff001fedbb = t949;
    *(uint8_t*)0x7fff001fedba = t950;
    *(uint8_t*)0x7fff001fedb9 = t951;
    *(uint64_t*)0x7fff001fedb8 = v11461;

    // 0x141d2382d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t952;
    *(uint8_t*)0x7fff001fedb6 = t953;
    *(uint8_t*)0x7fff001fedb5 = t954;
    *(uint8_t*)0x7fff001fedb4 = t955;
    *(uint8_t*)0x7fff001fedb3 = t956;
    *(uint8_t*)0x7fff001fedb2 = t957;
    *(uint8_t*)0x7fff001fedb1 = t958;
    *(uint64_t*)0x7fff001fedb0 = v11474;

    // 0x141d2384b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfedfd116e036e7a9;

    // 0x141d2384e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141d2385e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfedfd116e036e7aa;

    // 0x141d23881: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v11487;

    // 0x141d238a0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t959;
    *(uint8_t*)0x7fff001fedc6 = t960;
    *(uint8_t*)0x7fff001fedc5 = t961;
    *(uint8_t*)0x7fff001fedc4 = t962;
    *(uint8_t*)0x7fff001fedc3 = t963;
    *(uint8_t*)0x7fff001fedc2 = t964;
    *(uint8_t*)0x7fff001fedc1 = t965;
    *(uint64_t*)0x7fff001fedc0 = v11578;

    // 0x141d238b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t966;
    *(uint8_t*)0x7fff001fed9e = t967;
    *(uint8_t*)0x7fff001fed9d = t968;
    *(uint8_t*)0x7fff001fed9c = t969;
    *(uint8_t*)0x7fff001fed9b = t970;
    *(uint8_t*)0x7fff001fed9a = t971;
    *(uint8_t*)0x7fff001fed99 = t972;
    *(uint64_t*)0x7fff001fed98 = v11597;

    // 0x141d238c7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xef;
    *(uint64_t*)0x7fff001feda0 = v11610;

    // 0x141d238d6: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t973;
    *(uint8_t*)0x7fff001fecfe = t974;
    *(uint8_t*)0x7fff001fecfd = t975;
    *(uint8_t*)0x7fff001fecfc = t976;
    *(uint8_t*)0x7fff001fecfb = t977;
    *(uint8_t*)0x7fff001fecfa = t978;
    *(uint8_t*)0x7fff001fecf9 = t979;
    *(uint64_t*)0x7fff001fecf8 = v11623;

    // 0x141d238e5: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t980;
    *(uint8_t*)0x7fff001fed8e = t981;
    *(uint8_t*)0x7fff001fed8d = t982;
    *(uint8_t*)0x7fff001fed8c = t983;
    *(uint8_t*)0x7fff001fed8b = t984;
    *(uint8_t*)0x7fff001fed8a = t985;
    *(uint8_t*)0x7fff001fed89 = t986;
    *(uint64_t*)0x7fff001fed88 = v11636;

    // 0x141d238f4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t987;
    *(uint8_t*)0x7fff001fecee = t988;
    *(uint8_t*)0x7fff001feced = t989;
    *(uint8_t*)0x7fff001fecec = t990;
    *(uint8_t*)0x7fff001feceb = t991;
    *(uint8_t*)0x7fff001fecea = t992;
    *(uint8_t*)0x7fff001fece9 = t993;
    *(uint64_t*)0x7fff001fece8 = v11649;

    // 0x141d238fb: mov qword ptr [rdx + r14], r11
    *(uint8_t*)0x7fff001fecdf = t952;
    *(uint8_t*)0x7fff001fecde = t953;
    *(uint8_t*)0x7fff001fecdd = t954;
    *(uint8_t*)0x7fff001fecdc = t955;
    *(uint8_t*)0x7fff001fecdb = t956;
    *(uint8_t*)0x7fff001fecda = t957;
    *(uint8_t*)0x7fff001fecd9 = t958;
    *(uint64_t*)0x7fff001fecd8 = v11474;

    // 0x141d23920: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001fecdf = t959;
    *(uint8_t*)0x7fff001fecde = t960;
    *(uint8_t*)0x7fff001fecdd = t961;
    *(uint8_t*)0x7fff001fecdc = t962;
    *(uint8_t*)0x7fff001fecdb = t963;
    *(uint8_t*)0x7fff001fecda = t964;
    *(uint8_t*)0x7fff001fecd9 = t965;
    *(uint64_t*)0x7fff001fecd8 = v11578;

    // 0x141d23945: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fecdf = t980;
    *(uint8_t*)0x7fff001fecde = t981;
    *(uint8_t*)0x7fff001fecdd = t982;
    *(uint8_t*)0x7fff001fecdc = t983;
    *(uint8_t*)0x7fff001fecdb = t984;
    *(uint8_t*)0x7fff001fecda = t985;
    *(uint8_t*)0x7fff001fecd9 = t986;
    *(uint64_t*)0x7fff001fecd8 = v11636;

    // 0x141d2396a: mov qword ptr [rdx + r14], rdi
    *(uint8_t*)0x7fff001fecdf = t973;
    *(uint8_t*)0x7fff001fecde = t974;
    *(uint8_t*)0x7fff001fecdd = t975;
    *(uint8_t*)0x7fff001fecdc = t976;
    *(uint8_t*)0x7fff001fecdb = t977;
    *(uint8_t*)0x7fff001fecda = t978;
    *(uint8_t*)0x7fff001fecd9 = t979;
    *(uint64_t*)0x7fff001fecd8 = v11623;

    // 0x141d239ae: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xc6;
    *(uint8_t*)0x7fff001fed06 = 0x78;
    *(uint8_t*)0x7fff001fed05 = 0x4;
    *(uint8_t*)0x7fff001fed04 = 0x21;
    *(uint8_t*)0x7fff001fed03 = 0x2a;
    *(uint8_t*)0x7fff001fed02 = 0x45;
    *(uint8_t*)0x7fff001fed01 = 0x4e;
    *(uint64_t*)0x7fff001fed00 = v11826;

    // 0x141d239bc: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001fecd8 = v11839;

    // 0x141d239d0: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v11595;

    // 0x141d239f1: mov qword ptr [rdi + r14], r9
    *(uint8_t*)0x7fff001fecdf = 0xc6;
    *(uint8_t*)0x7fff001fecde = 0x78;
    *(uint8_t*)0x7fff001fecdd = 0x4;
    *(uint8_t*)0x7fff001fecdc = 0x21;
    *(uint64_t*)0x7fff001fecd8 = v11849;

    // 0x141d23a16: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v11524;

    // 0x141d23a29: mov dword ptr [rdi + r14], ecx
    *(uint8_t*)0x7fff001fecdb = 0x8e;
    *(uint8_t*)0x7fff001fecda = 0x24;
    *(uint8_t*)0x7fff001fecd9 = 0x5e;
    *(uint32_t*)0x7fff001fecd8 = 0x8e245ec3;

    // 0x141d23a2d: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v11535;

    // 0x141d23a3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1e2503b2d9aee367;

    // 0x141d23a3e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d23a4e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1e2503b2d9aee368;

    // 0x141d23a55: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12058;

    // 0x141d23aaf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x6a;
    *(uint8_t*)0x7fff001fedfe = 0xec;
    *(uint8_t*)0x7fff001fedfd = 0xfd;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0x21;
    *(uint8_t*)0x7fff001fedfa = 0xce;
    *(uint8_t*)0x7fff001fedf9 = 0xac;
    *(uint64_t*)0x7fff001fedf8 = v11489;

    // 0x141d23ae6: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v11316;

    // 0x141d23b6b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12245;

    // 0x141d23ba1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12352;

    // 0x141d23bfe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d23c0c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12563;

    // 0x141d23c2a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12611;

    // 0x141d23c6b: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12675;

    // 0x141d23d68: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0xd7;
    *(uint8_t*)0x7fff001fed0e = 0x5;
    *(uint8_t*)0x7fff001fed0d = 0x1;
    *(uint8_t*)0x7fff001fed0c = 0xcb;
    *(uint8_t*)0x7fff001fed0b = 0x30;
    *(uint8_t*)0x7fff001fed0a = 0xb4;
    *(uint8_t*)0x7fff001fed09 = 0x15;
    *(uint64_t*)0x7fff001fed08 = v13011;

    // 0x141d23de0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v13141;

    // 0x141d23e76: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13290;

    // 0x141d23e7e: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v13308;

    // 0x141d23f2d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x141d23f76: cmp r14, rax
    *(bytes<0>*)<sym> = 0x604b94173e410c9d;

    // 0x141d23f81: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13605;

    // 0x141d23fa7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13628;

    // 0x141d24027: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13785;

    // 0x141d24041: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe1;
    *(uint8_t*)0x7fff001fed1e = 0x19;
    *(uint8_t*)0x7fff001fed1d = 0xbe;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0xc2;
    *(uint8_t*)0x7fff001fed1a = 0x6;
    *(uint8_t*)0x7fff001fed19 = 0x3a;
    *(uint64_t*)0x7fff001fed18 = v13818;

    // 0x141d24090: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x8e;
    *(uint8_t*)0x7fff001fed26 = 0x36;
    *(uint8_t*)0x7fff001fed25 = 0x75;
    *(uint8_t*)0x7fff001fed24 = 0xc3;
    *(uint8_t*)0x7fff001fed23 = 0x6;
    *(uint8_t*)0x7fff001fed22 = 0x4a;
    *(uint8_t*)0x7fff001fed21 = 0x13;
    *(uint64_t*)0x7fff001fed20 = v13914;

    // 0x141d240ab: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13842;

    // 0x141d240e1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0x8e;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x5a;
    *(uint8_t*)0x7fff001fed2b = 0x6;
    *(uint8_t*)0x7fff001fed2a = 0xb;
    *(uint8_t*)0x7fff001fed29 = 0x91;
    *(uint64_t*)0x7fff001fed28 = v14007;

    // 0x141d24124: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x5f;
    *(uint8_t*)0x7fff001fed3e = 0x9e;
    *(uint8_t*)0x7fff001fed3d = 0x1c;
    *(uint8_t*)0x7fff001fed3c = 0xa8;
    *(uint8_t*)0x7fff001fed3b = 0xb8;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0xf8;
    *(uint64_t*)0x7fff001fed38 = v14094;

    // 0x141d24166: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x6a;
    *(uint8_t*)0x7fff001fedce = 0x55;
    *(uint8_t*)0x7fff001fedcd = 0x26;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0x65;
    *(uint8_t*)0x7fff001fedca = 0x9e;
    *(uint8_t*)0x7fff001fedc9 = 0x4f;
    *(uint64_t*)0x7fff001fedc8 = v14172;

    // 0x141d24181: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14043;

    // 0x141d241bd: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14114;

    // 0x141d241c4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xd8;
    *(uint8_t*)0x7fff001fedd6 = 0x2c;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0x2e;
    *(uint8_t*)0x7fff001fedd3 = 0xaa;
    *(uint8_t*)0x7fff001fedd2 = 0x8f;
    *(uint8_t*)0x7fff001fedd1 = 0xda;
    *(uint64_t*)0x7fff001fedd0 = v14322;

    // 0x141d24204: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14381;

    // 0x141d24297: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14614;

    // 0x141d24344: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14612;

    // 0x141d2434f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t994;
    *(uint8_t*)0x7fff001fedbe = t995;
    *(uint8_t*)0x7fff001fedbd = t996;
    *(uint8_t*)0x7fff001fedbc = t997;
    *(uint8_t*)0x7fff001fedbb = t998;
    *(uint8_t*)0x7fff001fedba = t999;
    *(uint8_t*)0x7fff001fedb9 = t1000;
    *(uint64_t*)0x7fff001fedb8 = v14858;

    // 0x141d243a5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14968;

    // 0x141d243b6: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t1001;
    *(uint8_t*)0x7fff001fedb6 = t1002;
    *(uint8_t*)0x7fff001fedb5 = t1003;
    *(uint8_t*)0x7fff001fedb4 = t1004;
    *(uint8_t*)0x7fff001fedb3 = t1005;
    *(uint8_t*)0x7fff001fedb2 = t1006;
    *(uint8_t*)0x7fff001fedb1 = t1007;
    *(uint64_t*)0x7fff001fedb0 = v14999;

    // 0x141d243dd: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15046;

    // 0x141d24469: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x43;
    *(uint8_t*)0x7fff001fed66 = 0x5d;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0x4e;
    *(uint8_t*)0x7fff001fed63 = 0xaf;
    *(uint8_t*)0x7fff001fed62 = 0x98;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v15211;

    // 0x141d24491: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t1008;
    *(uint8_t*)0x7fff001fed4e = t1009;
    *(uint8_t*)0x7fff001fed4d = t1010;
    *(uint8_t*)0x7fff001fed4c = t1011;
    *(uint8_t*)0x7fff001fed4b = t1012;
    *(uint8_t*)0x7fff001fed4a = t1013;
    *(uint8_t*)0x7fff001fed49 = t1014;
    *(uint64_t*)0x7fff001fed48 = v15250;

    // 0x141d244ba: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v15293;

    // 0x141d244cd: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x88;

    // 0x141d244ed: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15383;

    // 0x141d244fe: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d24507: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2454b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v15522;

    // 0x141d245b8: or ebx, r8d
    *(bytes<0>*)<sym> = t1015;

    // 0x141d245bb: cmp rdx, rdi
    *(bytes<0>*)<sym> = t1016;

    // 0x141d245be: adc r13d, r8d
    *(bytes<0>*)<sym> = t1017;

    // 0x141d245c4: cmp rdx, rax
    *(bytes<0>*)<sym> = v15629;

    // 0x141d245c7: sbb r13d, ebx
    *(bytes<0>*)<sym> = t1018;

    // 0x141d24605: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x72;
    *(uint8_t*)0x7fff001fee19 = 0x58;
    *(uint64_t*)0x7fff001fee18 = v15616;

    // 0x141d24633: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x141d24647: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141d24655: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141d2465d: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x141d2469d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t1019;
    *(uint8_t*)0x7fff001fed9e = t1020;
    *(uint8_t*)0x7fff001fed9d = t1021;
    *(uint8_t*)0x7fff001fed9c = t1022;
    *(uint8_t*)0x7fff001fed9b = t1023;
    *(uint8_t*)0x7fff001fed9a = t1024;
    *(uint8_t*)0x7fff001fed99 = t1025;
    *(uint64_t*)0x7fff001fed98 = v16076;

    // 0x141d24756: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1e01000;

    // 0x141d24774: mov qword ptr [r8 + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v16303;

    // 0x141d2479b: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x1c0007f;

    // 0x141d247a5: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff81;

    // 0x141d248d1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xd8;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xf7;
    *(uint8_t*)0x7fff001fee44 = 0x2e;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0xda;
    *(uint64_t*)0x7fff001fee40 = v16770;

    // 0x141d248dc: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v16783;

    // 0x141d248e5: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1026;
    *(uint8_t*)0x7fff001fee76 = t1027;
    *(uint8_t*)0x7fff001fee75 = t1028;
    *(uint8_t*)0x7fff001fee74 = t1029;
    *(uint8_t*)0x7fff001fee73 = t1030;
    *(uint8_t*)0x7fff001fee72 = t1031;
    *(uint8_t*)0x7fff001fee71 = t1032;
    *(uint64_t*)0x7fff001fee70 = v16796;

    // 0x141d248f1: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t1033;
    *(uint8_t*)0x7fff001fee96 = t1034;
    *(uint8_t*)0x7fff001fee95 = t1035;
    *(uint8_t*)0x7fff001fee94 = t1036;
    *(uint8_t*)0x7fff001fee93 = t1037;
    *(uint8_t*)0x7fff001fee92 = t1038;
    *(uint8_t*)0x7fff001fee91 = t1039;
    *(uint64_t*)0x7fff001fee90 = v16809;

    // 0x141d248fa: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1040;
    *(uint8_t*)0x7fff001feece = t1041;
    *(uint8_t*)0x7fff001feecd = t1042;
    *(uint8_t*)0x7fff001feecc = t1043;
    *(uint8_t*)0x7fff001feecb = t1044;
    *(uint8_t*)0x7fff001feeca = t1045;
    *(uint8_t*)0x7fff001feec9 = t1046;
    *(uint64_t*)0x7fff001feec8 = v16822;

    // 0x141d24909: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v16835;

    // 0x141d24918: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1047;
    *(uint8_t*)0x7fff001fef2e = t1048;
    *(uint8_t*)0x7fff001fef2d = t1049;
    *(uint8_t*)0x7fff001fef2c = t1050;
    *(uint8_t*)0x7fff001fef2b = t1051;
    *(uint8_t*)0x7fff001fef2a = t1052;
    *(uint8_t*)0x7fff001fef29 = t1053;
    *(uint64_t*)0x7fff001fef28 = v16848;

    // 0x141d24920: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v16474;

    // 0x141d24928: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v16612;

    // 0x141d24930: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t1054;
    *(uint8_t*)0x7fff001fef9e = t1055;
    *(uint8_t*)0x7fff001fef9d = t1056;
    *(uint8_t*)0x7fff001fef9c = t1057;
    *(uint8_t*)0x7fff001fef9b = t1058;
    *(uint8_t*)0x7fff001fef9a = t1059;
    *(uint8_t*)0x7fff001fef99 = t1060;
    *(uint64_t*)0x7fff001fef98 = v16697;

    // 0x141d24938: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16744;

    // 0x141d24967: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v16931;

    // 0x141d249b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v17006;

    // 0x14048c926: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14048c92b;

    // 0x14048c933: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14048c937;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1061;
    *(uint8_t*)0x7fff001feff6 = t1062;
    *(uint8_t*)0x7fff001feff5 = t1063;
    *(uint8_t*)0x7fff001feff4 = t1064;
    *(uint8_t*)0x7fff001feff3 = t1065;
    *(uint8_t*)0x7fff001feff2 = t1066;
    *(uint8_t*)0x7fff001feff1 = t1067;
    *(uint64_t*)0x7fff001feff0 = v17204;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1068;
    *(uint8_t*)0x7fff001fefee = t1069;
    *(uint8_t*)0x7fff001fefed = t1070;
    *(uint8_t*)0x7fff001fefec = t1071;
    *(uint8_t*)0x7fff001fefeb = t1072;
    *(uint8_t*)0x7fff001fefea = t1073;
    *(uint8_t*)0x7fff001fefe9 = t1074;
    *(uint64_t*)0x7fff001fefe8 = v17212;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1075;
    *(uint8_t*)0x7fff001fefe6 = t1076;
    *(uint8_t*)0x7fff001fefe5 = t1077;
    *(uint8_t*)0x7fff001fefe4 = t1078;
    *(uint8_t*)0x7fff001fefe3 = t1079;
    *(uint8_t*)0x7fff001fefe2 = t1080;
    *(uint8_t*)0x7fff001fefe1 = t1081;
    *(uint64_t*)0x7fff001fefe0 = v17244;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v17242;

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
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;
```
