# Devirtualized pseudocode — chain driver_14038ec69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038ec69` |
| seed | `0x4b81afc05b07351` |
| insns_emulated | `3549` |
| expected_insns | `1099` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xddebbf487d802433` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 5991 |
| stmts after lifting | 2330 |
| constant-only writes before fold | 1306 |
| constant-only writes after fold  | 1306 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xddebbf487d80118b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xddebbf487d802435
```

## CSE common sub-expressions

```
    t1 = (v5033 ^ v5031)
    t2 = (v5037 * v5031)
    t3 = (v5048 >> 0x3c)
    t4 = (v5057 >> 0x20)
    t5 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
    t6 = (v5075 ^ v5073)
    t7 = (v5077 * v5073)
    t8 = (v5088 >> 0x3c)
    t9 = (v5097 >> 0x20)
   t10 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t11 = (v5066 ^ v5044)
   t12 = (v5113 * v5031)
   t13 = (v5106 ^ v5084)
   t14 = (v5124 * v5073)
   t15 = (v5131 ^ v5120)
   t16 = (v5142 + v5135)
   t17 = (v5154 ^ v5152)
   t18 = (v5156 * v5152)
   t19 = (v5167 >> 0x3c)
   t20 = (v5176 >> 0x20)
   t21 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t22 = (v5185 ^ v5163)
   t23 = (v5192 * v5152)
   t24 = (v5199 ^ v5120)
   t25 = (v5210 ^ v5203)
   t26 = (v5221 ^ v5219)
   t27 = (v5234 * v5219)
   t28 = (v5245 >> 0x3c)
   t29 = (v5254 >> 0x20)
   t30 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t31 = (v5263 ^ v5241)
   t32 = (v5270 * v5219)
   t33 = (v5277 ^ v5120)
   t34 = (v5288 ^ v5281)
   t35 = (v5290 | v5212)
   t36 = concat(0x0, ((v5309 == 1) ? 0x1 : 0x0))
   t37 = (v5315 ^ v5313)
   t38 = (v5317 * v5313)
   t39 = (v5328 >> 0x3c)
   t40 = (v5337 >> 0x20)
   t41 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t42 = (v5346 ^ v5324)
   t43 = (v5498 * v5313)
   t44 = (v5505 ^ v5120)
   t45 = concat(0x0, ((v5531 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5628)
   t47 = (v5144 * v5636)
   t48 = (v5835 - v5818)
   t49 = (v6077 - v6069)
   t50 = (v6087 + v6079)
   t51 = (v6113 ^ v6109)
   t52 = (v6115 * v6109)
   t53 = (v6126 >> 0x3c)
   t54 = (v6135 >> 0x20)
   t55 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
   t56 = (v6144 ^ v6122)
   t57 = (v6160 ^ v6158)
   t58 = (v6162 * v6158)
   t59 = (v6173 >> 0x3c)
   t60 = (v6182 >> 0x20)
   t61 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t62 = (v6151 * v6109)
   t63 = (v6191 ^ v6169)
   t64 = (v6202 * v6158)
   t65 = (v6209 ^ v6198)
   t66 = (v6222 ^ v6220)
   t67 = (v6224 * v6220)
   t68 = (v6235 >> 0x3c)
   t69 = (v6244 >> 0x20)
   t70 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
   t71 = (v6260 ^ v6213)
   t72 = (v6253 ^ v6231)
   t73 = (v6282 * v6220)
   t74 = (v6289 ^ v6198)
   t75 = (v6300 ^ v6293)
   t76 = (v6331 - v6101)
   t77 = (v6360 | v6302)
   t78 = concat(0xa6bc228db44ddd, ((v6367 == 1) ? 0x1 : 0x0))
   t79 = (v6373 ^ v6371)
   t80 = (v6375 * v6371)
   t81 = (v6386 >> 0x3c)
   t82 = (v6395 >> 0x20)
   t83 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
   t84 = (v6404 ^ v6382)
   t85 = (v6418 * v6371)
   t86 = (v6425 ^ v6198)
   t87 = (v6436 ^ v6429)
   t88 = concat(0x0, ((v6443 == 1) ? 0x1 : 0x0))
   t89 = (v6484 ^ v6482)
   t90 = (v6486 * v6482)
   t91 = (v6497 >> 0x3c)
   t92 = (v6506 >> 0x20)
   t93 = (v6508 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
   t94 = (v6515 ^ v6493)
   t95 = (v6522 * v6482)
   t96 = (v6529 ^ v6198)
   t97 = (v6551 - v6101)
   t98 = (v6569 + v6561)
   t99 = (v6581 ^ v6579)
  t100 = (v6583 * v6579)
  t101 = (v6594 >> 0x3c)
  t102 = (v6603 >> 0x20)
  t103 = (v6605 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
  t104 = (v6612 ^ v6590)
  t105 = (v6628 ^ v6626)
  t106 = (v6630 * v6626)
  t107 = (v6641 >> 0x3c)
  t108 = (v6650 >> 0x20)
  t109 = (v6652 >> (zext<64>(extract<7:0>(v6643)) & 0x3f))
  t110 = (v6619 * v6579)
  t111 = (v6659 ^ v6637)
  t112 = (v6670 * v6626)
  t113 = (v6666 ^ v6677)
  t114 = (v6690 ^ v6688)
  t115 = (v6692 * v6688)
  t116 = (v6703 >> 0x3c)
  t117 = (v6712 >> 0x20)
  t118 = (v6714 >> (zext<64>(extract<7:0>(v6705)) & 0x3f))
  t119 = (v6728 ^ v6681)
  t120 = (v6721 ^ v6699)
  t121 = (v6737 * v6688)
  t122 = (v6744 ^ v6677)
  t123 = (v6755 ^ v6748)
  t124 = (v6791 - v6783)
  t125 = (v6757 | v6730)
  t126 = concat(0xb33155, ((v6823 == 1) ? 0x1 : 0x0))
  t127 = (v6836 ^ v6834)
  t128 = (v6840 * v6834)
  t129 = (v6851 >> 0x3c)
  t130 = (v6860 >> 0x20)
  t131 = (v6862 >> (zext<64>(extract<7:0>(v6853)) & 0x3f))
  t132 = (v6869 ^ v6847)
  t133 = (v6876 * v6834)
  t134 = (v6883 ^ v6677)
  t135 = concat(0x0, ((v6909 == 1) ? 0x1 : 0x0))
  t136 = (v6838 ^ v6930)
  t137 = (v6932 * v6930)
  t138 = (v6943 >> 0x3c)
  t139 = (v6952 >> 0x20)
  t140 = (v6954 >> (zext<64>(extract<7:0>(v6945)) & 0x3f))
  t141 = (v6961 ^ v6939)
  t142 = (v6977 * v6930)
  t143 = (v6984 ^ v6677)
  t144 = (v7006 - v6101)
  t145 = (v7040 + v7032)
  t146 = (v6783 + v5353)
  t147 = (v7093 - v7091)
  t148 = (v7123 * v7095)
  t149 = (v7134 - v7091)
  t150 = (v7136 - v7130)
  t151 = (v7095 - v7130)
  t152 = (v7130 + v7091)
  t153 = (v7468 * v7352)
  t154 = zext<?>(v7476)
  t155 = (v7493 * v5629)
  t156 = (v7477 - v7481)
  t157 = (v7499 - v7495)
  t158 = (v7481 + v7519)
  t159 = (v7535 - v7519)
  t160 = (v7485 - v7519)
  t161 = (v7553 - v7519)
  t162 = (v7672 * v7674)
  t163 = (v7699 - v7695)
  t164 = (v7680 - v7695)
  t165 = (v7815 - v7364)
  t166 = (v7851 | v6262)
  t167 = (v7860 - v7862)
  t168 = (v7853 | v6302)
  t169 = (0x2992a + (v7885 + v7887))
  t170 = concat(extract<63:8>(v7954), ((v7877 == 0) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v7954), (((v7877 == 0) ? 0x1 : 0x0) | 0x1))
  t172 = zext<?>(v8023)
  t173 = (v8065 + v6533)
  t174 = (v8067 + v8079)
  t175 = (v8079 + v6988)
  t176 = (v8125 + v8117)
  t177 = (v8243 * v8245)
  t178 = (v8251 * v8245)
  t179 = (v8257 + v8253)
  t180 = (v8279 + v8271)
  t181 = (v8301 + v8293)
  t182 = (v8323 + v8315)
  t183 = (v8337 + v8345)
  t184 = (v8247 + v8202)
  t185 = (v8407 + v8399)
  t186 = (v8409 + v7889)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v5035)
  t272 = extract<55:48>(v5035)
  t273 = extract<47:40>(v5035)
  t274 = extract<39:32>(v5035)
  t275 = extract<31:24>(v5035)
  t276 = extract<23:16>(v5035)
  t277 = extract<15:8>(v5035)
  t278 = extract<63:56>(v5366)
  t279 = extract<55:48>(v5366)
  t280 = extract<47:40>(v5366)
  t281 = extract<39:32>(v5366)
  t282 = extract<31:24>(v5366)
  t283 = extract<23:16>(v5366)
  t284 = extract<15:8>(v5366)
  t285 = extract<63:56>(v5392)
  t286 = extract<55:48>(v5392)
  t287 = extract<47:40>(v5392)
  t288 = extract<39:32>(v5392)
  t289 = extract<31:24>(v5392)
  t290 = extract<23:16>(v5392)
  t291 = extract<15:8>(v5392)
  t292 = extract<63:56>(v5405)
  t293 = extract<55:48>(v5405)
  t294 = extract<47:40>(v5405)
  t295 = extract<39:32>(v5405)
  t296 = extract<31:24>(v5405)
  t297 = extract<23:16>(v5405)
  t298 = extract<15:8>(v5405)
  t299 = extract<63:56>(v5431)
  t300 = extract<55:48>(v5431)
  t301 = extract<47:40>(v5431)
  t302 = extract<39:32>(v5431)
  t303 = extract<31:24>(v5431)
  t304 = extract<23:16>(v5431)
  t305 = extract<15:8>(v5431)
  t306 = extract<63:56>(v5444)
  t307 = extract<55:48>(v5444)
  t308 = extract<47:40>(v5444)
  t309 = extract<39:32>(v5444)
  t310 = extract<31:24>(v5444)
  t311 = extract<23:16>(v5444)
  t312 = extract<15:8>(v5444)
  t313 = extract<63:56>(v5457)
  t314 = extract<55:48>(v5457)
  t315 = extract<47:40>(v5457)
  t316 = extract<39:32>(v5457)
  t317 = extract<31:24>(v5457)
  t318 = extract<23:16>(v5457)
  t319 = extract<15:8>(v5457)
  t320 = extract<63:56>(v5470)
  t321 = extract<55:48>(v5470)
  t322 = extract<47:40>(v5470)
  t323 = extract<39:32>(v5470)
  t324 = extract<31:24>(v5470)
  t325 = extract<23:16>(v5470)
  t326 = extract<15:8>(v5470)
  t327 = (v5509 - v5516)
  t328 = (extract<31:0>(v5584) & extract<31:0>(v5311))
  t329 = extract<63:56>(v5629)
  t330 = extract<55:48>(v5629)
  t331 = extract<47:40>(v5629)
  t332 = extract<39:32>(v5629)
  t333 = extract<31:24>(v5628)
  t334 = extract<23:16>(v5628)
  t335 = extract<15:8>(v5628)
  t336 = extract<63:56>(v6262)
  t337 = extract<55:48>(v6262)
  t338 = extract<47:40>(v6262)
  t339 = extract<39:32>(v6262)
  t340 = extract<31:24>(v6262)
  t341 = extract<23:16>(v6262)
  t342 = extract<15:8>(v6262)
  t343 = extract<63:56>(v6302)
  t344 = extract<55:48>(v6302)
  t345 = extract<47:40>(v6302)
  t346 = extract<39:32>(v6302)
  t347 = extract<31:24>(v6302)
  t348 = extract<23:16>(v6302)
  t349 = extract<15:8>(v6302)
  t350 = extract<63:56>(v6438)
  t351 = extract<55:48>(v6438)
  t352 = extract<47:40>(v6438)
  t353 = extract<39:32>(v6438)
  t354 = extract<31:24>(v6438)
  t355 = extract<23:16>(v6438)
  t356 = extract<15:8>(v6438)
  t357 = extract<63:56>(v6533)
  t358 = extract<55:48>(v6533)
  t359 = extract<47:40>(v6533)
  t360 = extract<39:32>(v6533)
  t361 = extract<31:24>(v6533)
  t362 = extract<23:16>(v6533)
  t363 = extract<15:8>(v6533)
  t364 = (v6887 - v6894)
  t365 = extract<63:56>(v6988)
  t366 = extract<55:48>(v6988)
  t367 = extract<47:40>(v6988)
  t368 = extract<39:32>(v6988)
  t369 = extract<31:24>(v6988)
  t370 = extract<23:16>(v6988)
  t371 = extract<15:8>(v6988)
  t372 = extract<63:56>(v7072)
  t373 = extract<55:48>(v7072)
  t374 = extract<47:40>(v7072)
  t375 = extract<39:32>(v7072)
  t376 = extract<31:24>(v7072)
  t377 = extract<23:16>(v7072)
  t378 = extract<15:8>(v7072)
  t379 = extract<63:56>(v7414)
  t380 = extract<55:48>(v7414)
  t381 = extract<47:40>(v7414)
  t382 = extract<39:32>(v7414)
  t383 = extract<31:24>(v7414)
  t384 = extract<23:16>(v7414)
  t385 = extract<15:8>(v7414)
  t386 = extract<63:56>(v7449)
  t387 = extract<55:48>(v7449)
  t388 = extract<47:40>(v7449)
  t389 = extract<39:32>(v7449)
  t390 = extract<31:24>(v7449)
  t391 = extract<23:16>(v7449)
  t392 = extract<15:8>(v7449)
  t393 = (extract<31:0>(v7470) * 0xf934f66f)
  t394 = extract<63:56>(v7653)
  t395 = extract<55:48>(v7653)
  t396 = extract<47:40>(v7653)
  t397 = extract<39:32>(v7653)
  t398 = extract<31:24>(v7653)
  t399 = extract<23:16>(v7653)
  t400 = extract<15:8>(v7653)
  t401 = extract<63:56>(v7889)
  t402 = extract<55:48>(v7889)
  t403 = extract<47:40>(v7889)
  t404 = extract<39:32>(v7889)
  t405 = extract<31:24>(v7889)
  t406 = extract<23:16>(v7889)
  t407 = extract<15:8>(v7889)
  t408 = extract<63:56>(v7250)
  t409 = extract<55:48>(v7250)
  t410 = extract<47:40>(v7250)
  t411 = extract<39:32>(v7250)
  t412 = extract<31:24>(v7250)
  t413 = extract<23:16>(v7250)
  t414 = extract<15:8>(v7250)
  t415 = extract<63:56>(v7928)
  t416 = extract<55:48>(v7928)
  t417 = extract<47:40>(v7928)
  t418 = extract<39:32>(v7928)
  t419 = extract<31:24>(v7928)
  t420 = extract<23:16>(v7928)
  t421 = extract<15:8>(v7928)
  t422 = extract<63:56>(v7941)
  t423 = extract<55:48>(v7941)
  t424 = extract<47:40>(v7941)
  t425 = extract<39:32>(v7941)
  t426 = extract<31:24>(v7941)
  t427 = extract<23:16>(v7941)
  t428 = extract<15:8>(v7941)
  t429 = extract<63:56>(v7954)
  t430 = extract<55:48>(v7954)
  t431 = extract<47:40>(v7954)
  t432 = extract<39:32>(v7954)
  t433 = extract<31:24>(v7954)
  t434 = extract<23:16>(v7954)
  t435 = extract<15:8>(v7954)
  t436 = extract<63:56>(v7757)
  t437 = extract<55:48>(v7757)
  t438 = extract<47:40>(v7757)
  t439 = extract<39:32>(v7757)
  t440 = extract<31:24>(v7757)
  t441 = extract<23:16>(v7757)
  t442 = extract<15:8>(v7757)
  t443 = extract<63:56>(v7781)
  t444 = extract<55:48>(v7781)
  t445 = extract<47:40>(v7781)
  t446 = extract<39:32>(v7781)
  t447 = extract<31:24>(v7781)
  t448 = extract<23:16>(v7781)
  t449 = extract<15:8>(v7781)
  t450 = extract<63:56>(v7805)
  t451 = extract<55:48>(v7805)
  t452 = extract<47:40>(v7805)
  t453 = extract<39:32>(v7805)
  t454 = extract<31:24>(v7805)
  t455 = extract<23:16>(v7805)
  t456 = extract<15:8>(v7805)
  t457 = extract<63:56>(v7843)
  t458 = extract<55:48>(v7843)
  t459 = extract<47:40>(v7843)
  t460 = extract<39:32>(v7843)
  t461 = extract<31:24>(v7843)
  t462 = extract<23:16>(v7843)
  t463 = extract<15:8>(v7843)
  t464 = (((v7877 == 0) ? 0x1 : 0x0) | 0x1)
  t465 = zext<?>(v8022)
  t466 = extract<63:56>(v8046)
  t467 = extract<55:48>(v8046)
  t468 = extract<47:40>(v8046)
  t469 = extract<39:32>(v8046)
  t470 = extract<31:24>(v8046)
  t471 = extract<23:16>(v8046)
  t472 = extract<15:8>(v8046)
  t473 = extract<7:0>(v8483)
  t474 = (0x2 * extract<7:0>(v8483))
  t475 = (0x3 * extract<7:0>(v8483))
  t476 = (0x4 * extract<7:0>(v8483))
  t477 = (0x5 * extract<7:0>(v8483))
  t478 = (0x6 * extract<7:0>(v8483))
  t479 = (0x7 * extract<7:0>(v8483))
  t480 = (0x8 * extract<7:0>(v8483))
  t481 = (0x9 * extract<7:0>(v8483))
  t482 = (0xa * extract<7:0>(v8483))
  t483 = (0xb * extract<7:0>(v8483))
  t484 = (0xc * extract<7:0>(v8483))
  t485 = (0xd * extract<7:0>(v8483))
  t486 = (0xe * extract<7:0>(v8483))
  t487 = (0xf * extract<7:0>(v8483))
  t488 = (0x10 * extract<7:0>(v8483))
  t489 = (0x11 * extract<7:0>(v8483))
  t490 = (0x12 * extract<7:0>(v8483))
  t491 = (0x13 * extract<7:0>(v8483))
  t492 = (0x14 * extract<7:0>(v8483))
  t493 = (0x15 * extract<7:0>(v8483))
  t494 = (0x16 * extract<7:0>(v8483))
  t495 = (0x17 * extract<7:0>(v8483))
  t496 = (0x18 * extract<7:0>(v8483))
  t497 = (0x19 * extract<7:0>(v8483))
  t498 = (0x1a * extract<7:0>(v8483))
  t499 = (0x1b * extract<7:0>(v8483))
  t500 = (0x1c * extract<7:0>(v8483))
  t501 = (0x1d * extract<7:0>(v8483))
  t502 = (0x1e * extract<7:0>(v8483))
  t503 = (0x1f * extract<7:0>(v8483))
  t504 = (0x20 * extract<7:0>(v8483))
  t505 = (0x21 * extract<7:0>(v8483))
  t506 = (0x22 * extract<7:0>(v8483))
  t507 = (0x23 * extract<7:0>(v8483))
  t508 = (0x24 * extract<7:0>(v8483))
  t509 = (0x25 * extract<7:0>(v8483))
  t510 = (0x26 * extract<7:0>(v8483))
  t511 = (0x27 * extract<7:0>(v8483))
  t512 = (0x28 * extract<7:0>(v8483))
  t513 = (0x29 * extract<7:0>(v8483))
  t514 = (0x2a * extract<7:0>(v8483))
  t515 = (0x2b * extract<7:0>(v8483))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f94203: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dca520: mov rbp, rsp
    rbp = v2770;

    // 0x140dca52a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140dca536: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140dca53e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140dca5d5: add rdi, rax
    rdi = v2811;

    // 0x140dca5fe: mov rsi, rdx
    rsi = v3004;

    // 0x140dca615: sub rcx, rax
    rcx = v3028;

    // 0x140dca62c: add rdi, rax
    rdi = v3058;

    // 0x140dca62f: add rdi, rdx
    rdi = v3066;

    // 0x140dca63b: mov r9, r10
    r9 = v2805;

    // 0x140dca642: mov rcx, r10
    rcx = v2805;

    // 0x140dca656: mov rax, r14
    rax = v3117;

    // 0x140dca668: mov r11, r13
    r11 = v3144;

    // 0x140dca676: mov r8, rcx
    r8 = v3110;

    // 0x140dca679: add r11, r15
    r11 = v3168;

    // 0x140dca683: mov r12, r11
    r12 = v3174;

    // 0x140dca686: add r11, rax
    r11 = v3137;

    // 0x140dca6e9: mov r9, qword ptr [rbp - 0x38]
    r9 = v2805;

    // 0x140dca6fe: mov r13, r11
    r13 = v3251;

    // 0x140dca7b4: mov r12, rcx
    r12 = v3654;

    // 0x140dca7c4: mov rdi, r8
    rdi = v3172;

    // 0x140dca7ce: mov rsi, r15
    rsi = v3692;

    // 0x140dca7d5: mov r8, qword ptr [rbp - 0x18]
    r8 = v3128;

    // 0x140dca7e0: mov rcx, rax
    rcx = v3707;

    // 0x140dca7ee: mov r13, rdi
    r13 = v3690;

    // 0x140dca7f1: add rcx, r14
    rcx = v3720;

    // 0x140dca7f4: mov rbx, rcx
    rbx = v3726;

    // 0x140dca7f7: add rcx, rsi
    rcx = v3698;

    // 0x140dca807: add rsi, rsi
    rsi = v3746;

    // 0x140dca814: add rdi, rcx
    rdi = v3761;

    // 0x140dca817: mov r11, rdi
    r11 = v3763;

    // 0x140dca81a: sub rdi, rsi
    rdi = v3763;

    // 0x140dca850: mov rsi, rcx
    rsi = v3736;

    // 0x140dca863: mov r9, rdx
    r9 = v3850;

    // 0x140dca8ae: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x140dca8b2: mov rdi, r8
    rdi = v4015;

    // 0x140dca8c3: mov rax, rdi
    rax = v4019;

    // 0x140dca8c9: mov rsi, rax
    rsi = v4030;

    // 0x140dca8d4: mov rax, r8
    rax = v4015;

    // 0x140dca8eb: mov rax, rcx
    rax = v4051;

    // 0x140dca8fa: mov rdi, r9
    rdi = v4008;

    // 0x140dca907: sub rdi, r10
    rdi = v4105;

    // 0x140dca90f: lea rcx, [r10 + r12]
    rcx = v3678;

    // 0x140dca913: add rcx, rdi
    rcx = v4136;

    // 0x140dca91a: add rax, rsi
    rax = v4035;

    // 0x140dca949: mov r11, rax
    r11 = v4157;

    // 0x140dca950: mov r9, rax
    r9 = v4157;

    // 0x140dca998: mov r14, rax
    r14 = v4157;

    // 0x140dcaa0b: sub rdx, r10
    rdx = v4521;

    // 0x140dcaa0e: sub rdx, rdi
    rdx = v4540;

    // 0x140dcaa16: add rdx, qword ptr [rbp - 0x18]
    rdx = v4138;

    // 0x140dcaa24: mov r10, qword ptr [rbp - 0x50]
    r10 = v2807;

    // 0x140dcaa32: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x140dcaa39: mov rsi, rcx
    rsi = v4583;

    // 0x140dcaa55: imul rdi, rsi
    rdi = v4603;

    // 0x140dcaa6c: mov r8, rcx
    r8 = v4583;

    // 0x140dcaa7f: imul r9, rsi
    r9 = v4663;

    // 0x140dcaa96: mov r8, rcx
    r8 = v4583;

    // 0x140dcaaa9: imul r9, rsi
    r9 = v4712;

    // 0x140dcaac0: mov r8, rcx
    r8 = v4583;

    // 0x140dcaad3: imul r9, rsi
    r9 = v4761;

    // 0x140dcaaea: mov r8, rcx
    r8 = v4583;

    // 0x140dcaafd: imul r9, rsi
    r9 = v4810;

    // 0x140dcab18: mov r8, rcx
    r8 = v4583;

    // 0x140dcab2b: imul r9, rsi
    r9 = v4870;

    // 0x140dcab49: mov r8, rcx
    r8 = v4583;

    // 0x140dcab5c: imul r9, rsi
    r9 = v4930;

    // 0x140dcab8a: imul r8, rsi
    r8 = v4988;

    // 0x140dcab9b: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x140dcaba2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140dcabb4: mov r8, rcx
    r8 = v5029;

    // 0x140dcabb7: mov r13, rcx
    r13 = v5029;

    // 0x140dcabba: xor r8, rsi
    r8 = t1;

    // 0x140dcabbd: imul r8, rsi
    r8 = t2;

    // 0x140dcabc1: mov rcx, r8
    rcx = v5044;

    // 0x140dcabc4: shr rcx, 0x3c
    rcx = t3;

    // 0x140dcabc8: mov r9, r8
    r9 = v5044;

    // 0x140dcabcb: shr r9, 0x20
    r9 = t4;

    // 0x140dcabcf: shr r9, cl
    r9 = t5;

    // 0x140dcabdc: mov rbx, r13
    rbx = v5035;

    // 0x140dcabdf: xor rbx, r10
    rbx = t6;

    // 0x140dcabe2: imul rbx, r10
    rbx = t7;

    // 0x140dcabe6: mov rcx, rbx
    rcx = v5084;

    // 0x140dcabe9: shr rcx, 0x3c
    rcx = t8;

    // 0x140dcabed: mov r14, rbx
    r14 = v5084;

    // 0x140dcabf0: shr r14, 0x20
    r14 = t9;

    // 0x140dcabf4: shr r14, cl
    r14 = t10;

    // 0x140dcabf7: xor r9, r8
    r9 = t11;

    // 0x140dcabfa: imul r9, rsi
    r9 = t12;

    // 0x140dcabfe: xor r14, rbx
    r14 = t13;

    // 0x140dcac01: imul r14, r10
    r14 = t14;

    // 0x140dcac05: xor r14, r9
    r14 = t15;

    // 0x140dcac12: add rsi, r14
    rsi = t16;

    // 0x140dcac1f: mov r10, r13
    r10 = v5035;

    // 0x140dcac22: xor r10, r8
    r10 = t17;

    // 0x140dcac25: imul r10, r8
    r10 = t18;

    // 0x140dcac29: mov rcx, r10
    rcx = v5163;

    // 0x140dcac2c: shr rcx, 0x3c
    rcx = t19;

    // 0x140dcac30: mov rbx, r10
    rbx = v5163;

    // 0x140dcac33: shr rbx, 0x20
    rbx = t20;

    // 0x140dcac37: shr rbx, cl
    rbx = t21;

    // 0x140dcac3a: xor rbx, r10
    rbx = t22;

    // 0x140dcac3d: imul rbx, r8
    rbx = t23;

    // 0x140dcac41: xor rbx, r9
    rbx = t24;

    // 0x140dcac4e: xor r8, rbx
    r8 = t25;

    // 0x140dcac5b: mov rbx, r13
    rbx = v5035;

    // 0x140dcac62: xor rbx, r10
    rbx = t26;

    // 0x140dcac65: imul rbx, r10
    rbx = t27;

    // 0x140dcac69: mov rcx, rbx
    rcx = v5241;

    // 0x140dcac6c: shr rcx, 0x3c
    rcx = t28;

    // 0x140dcac70: mov r14, rbx
    r14 = v5241;

    // 0x140dcac73: shr r14, 0x20
    r14 = t29;

    // 0x140dcac77: shr r14, cl
    r14 = t30;

    // 0x140dcac7a: xor r14, rbx
    r14 = t31;

    // 0x140dcac7d: imul r14, r10
    r14 = t32;

    // 0x140dcac81: xor r14, r9
    r14 = t33;

    // 0x140dcac8e: xor rcx, r14
    rcx = t34;

    // 0x140dcac94: or rcx, r8
    rcx = t35;

    // 0x140dcac97: sete r14b
    r14 = t36;

    // 0x140dcaca5: mov rbx, r13
    rbx = v5035;

    // 0x140dcaca8: xor rbx, r8
    rbx = t37;

    // 0x140dcacab: imul rbx, r8
    rbx = t38;

    // 0x140dcacaf: mov rcx, rbx
    rcx = v5324;

    // 0x140dcacb2: shr rcx, 0x3c
    rcx = t39;

    // 0x140dcacb6: mov r13, rbx
    r13 = v5324;

    // 0x140dcacb9: shr r13, 0x20
    r13 = t40;

    // 0x140dcacbd: shr r13, cl
    r13 = t41;

    // 0x140dcacc0: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x140dcaccb: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x140dcace3: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x140dcacec: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140dcacf8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140dcad07: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x140dcad16: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140dcad25: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140dcad31: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140dcad4a: mov r10, qword ptr [rbp - 0x28]
    r10 = v3074;

    // 0x140dcad52: xor r13, rbx
    r13 = t42;

    // 0x140dcad55: imul r13, r8
    r13 = t43;

    // 0x140dcad59: xor r13, r9
    r13 = t44;

    // 0x140dcadb8: sete dl
    rdx = t45;

    // 0x140dcadbb: mov r8, rdx
    r8 = v5582;

    // 0x140dcadc8: mov rdi, rcx
    rdi = v5580;

    // 0x140dcadcb: mov r10, rcx
    r10 = v5580;

    // 0x140dcadce: xor rdi, rax
    rdi = v5586;

    // 0x140dcadd5: mov rcx, rdi
    rcx = v5599;

    // 0x140dcaddc: mov rdx, rdi
    rdx = v5599;

    // 0x140dcade6: and r8d, r14d
    r8 = t46;

    // 0x140dcade9: mov r9, r8
    r9 = v5629;

    // 0x140dcae01: mov r8, r10
    r8 = v5590;

    // 0x140dcae04: xor r8, rdi
    r8 = v5660;

    // 0x140dcae0b: mov rcx, r8
    rcx = v5671;

    // 0x140dcae12: mov rax, r8
    rax = v5671;

    // 0x140dcae19: shr rax, cl
    rax = v5686;

    // 0x140dcae33: mov r11, rcx
    r11 = v5720;

    // 0x140dcae47: mov rdi, r10
    rdi = v5590;

    // 0x140dcae4a: xor rdi, rdx
    rdi = v5740;

    // 0x140dcae51: mov rcx, rdi
    rcx = v5751;

    // 0x140dcae58: mov r8, rdi
    r8 = v5751;

    // 0x140dcae80: imul rsi, r9
    rsi = t47;

    // 0x140dcae84: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2849;

    // 0x140dcae8a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x140dcae9b: sub rdx, rsi
    rdx = t48;

    // 0x140dcaea9: mov rcx, r11
    rcx = v5727;

    // 0x140dcaebf: mov r8, r10
    r8 = v5590;

    // 0x140dcaec9: xor r8, rdi
    r8 = v5880;

    // 0x140dcaed0: mov rcx, r8
    rcx = v5902;

    // 0x140dcaed7: mov r9, r8
    r9 = v5902;

    // 0x140dcaf04: mov r9, rcx
    r9 = v5976;

    // 0x140dcaf11: mov r8, r10
    r8 = v5590;

    // 0x140dcaf14: xor r8, rdi
    r8 = v5980;

    // 0x140dcaf1b: mov rcx, r8
    rcx = v5991;

    // 0x140dcaf22: mov r10, r8
    r10 = v5991;

    // 0x140dcaf47: add rdx, rsi
    rdx = v5818;

    // 0x140dcaf4a: mov rcx, r10
    rcx = v6051;

    // 0x140dcaf4d: sub rcx, rdx
    rcx = t49;

    // 0x140dcaf5a: add rax, rcx
    rax = t50;

    // 0x140dcaf61: add rax, rdx
    rax = v6069;

    // 0x140dcaf6e: mov r10, qword ptr [rbp - 0x70]
    r10 = v5035;

    // 0x140dcaf72: mov rdi, r10
    rdi = v6111;

    // 0x140dcaf75: xor rdi, rsi
    rdi = t51;

    // 0x140dcaf78: imul rdi, rsi
    rdi = t52;

    // 0x140dcaf7c: mov rcx, rdi
    rcx = v6122;

    // 0x140dcaf7f: shr rcx, 0x3c
    rcx = t53;

    // 0x140dcaf83: mov rdx, rdi
    rdx = v6122;

    // 0x140dcaf86: shr rdx, 0x20
    rdx = t54;

    // 0x140dcaf8a: shr rdx, cl
    rdx = t55;

    // 0x140dcaf8d: xor rdx, rdi
    rdx = t56;

    // 0x140dcaf9a: mov r9, r10
    r9 = v6111;

    // 0x140dcaf9d: xor r9, r8
    r9 = t57;

    // 0x140dcafa0: imul r9, r8
    r9 = t58;

    // 0x140dcafa4: mov rcx, r9
    rcx = v6169;

    // 0x140dcafa7: shr rcx, 0x3c
    rcx = t59;

    // 0x140dcafab: mov rdi, r9
    rdi = v6169;

    // 0x140dcafae: shr rdi, 0x20
    rdi = t60;

    // 0x140dcafb2: shr rdi, cl
    rdi = t61;

    // 0x140dcafb5: imul rdx, rsi
    rdx = t62;

    // 0x140dcafb9: xor rdi, r9
    rdi = t63;

    // 0x140dcafbc: imul rdi, r8
    rdi = t64;

    // 0x140dcafc0: xor rdi, rdx
    rdi = t65;

    // 0x140dcafcd: mov r8, r10
    r8 = v6111;

    // 0x140dcafd0: xor r8, rsi
    r8 = t66;

    // 0x140dcafd3: imul r8, rsi
    r8 = t67;

    // 0x140dcafd7: mov rcx, r8
    rcx = v6231;

    // 0x140dcafda: shr rcx, 0x3c
    rcx = t68;

    // 0x140dcafde: mov r9, r8
    r9 = v6231;

    // 0x140dcafe1: shr r9, 0x20
    r9 = t69;

    // 0x140dcafe5: shr r9, cl
    r9 = t70;

    // 0x140dcaff2: xor rcx, rdi
    rcx = t71;

    // 0x140dcaff5: mov rdi, rcx
    rdi = v6262;

    // 0x140dcafff: xor r9, r8
    r9 = t72;

    // 0x140dcb002: imul r9, rsi
    r9 = t73;

    // 0x140dcb006: xor r9, rdx
    r9 = t74;

    // 0x140dcb013: xor r8, r9
    r8 = t75;

    // 0x140dcb020: mov r11, qword ptr [rbp - 0x10]
    r11 = v2924;

    // 0x140dcb031: sub rsi, rax
    rsi = t76;

    // 0x140dcb03f: mov r14, rsi
    r14 = v6354;

    // 0x140dcb042: mov rcx, rdi
    rcx = v6269;

    // 0x140dcb045: or rcx, r8
    rcx = t77;

    // 0x140dcb048: sete bl
    rbx = t78;

    // 0x140dcb055: mov r8, r10
    r8 = v6111;

    // 0x140dcb058: xor r8, rdi
    r8 = t79;

    // 0x140dcb05b: imul r8, rdi
    r8 = t80;

    // 0x140dcb05f: mov rcx, r8
    rcx = v6382;

    // 0x140dcb062: shr rcx, 0x3c
    rcx = t81;

    // 0x140dcb066: mov r9, r8
    r9 = v6382;

    // 0x140dcb069: shr r9, 0x20
    r9 = t82;

    // 0x140dcb06d: shr r9, cl
    r9 = t83;

    // 0x140dcb073: xor r9, r8
    r9 = t84;

    // 0x140dcb076: imul r9, rdi
    r9 = t85;

    // 0x140dcb07a: xor r9, rdx
    r9 = t86;

    // 0x140dcb087: xor rcx, r9
    rcx = t87;

    // 0x140dcb096: sete dil
    rdi = t88;

    // 0x140dcb09f: mov rsi, rdi
    rsi = v6462;

    // 0x140dcb0b0: mov r8, r10
    r8 = v6111;

    // 0x140dcb0b3: xor r8, rdi
    r8 = t89;

    // 0x140dcb0b6: imul r8, rdi
    r8 = t90;

    // 0x140dcb0ba: mov rcx, r8
    rcx = v6493;

    // 0x140dcb0bd: shr rcx, 0x3c
    rcx = t91;

    // 0x140dcb0c1: mov r9, r8
    r9 = v6493;

    // 0x140dcb0c4: shr r9, 0x20
    r9 = t92;

    // 0x140dcb0c8: shr r9, cl
    r9 = t93;

    // 0x140dcb0cb: xor r9, r8
    r9 = t94;

    // 0x140dcb0ce: imul r9, rdi
    r9 = t95;

    // 0x140dcb0d2: xor r9, rdx
    r9 = t96;

    // 0x140dcb0dc: mov rcx, r9
    rcx = v6533;

    // 0x140dcb0df: sub rcx, rax
    rcx = t97;

    // 0x140dcb0e2: sub rcx, r14
    rcx = v6553;

    // 0x140dcb0ef: add r13, rcx
    r13 = t98;

    // 0x140dcb0fc: mov r8, r10
    r8 = v6111;

    // 0x140dcb0ff: xor r8, rdi
    r8 = t99;

    // 0x140dcb102: imul r8, rdi
    r8 = t100;

    // 0x140dcb106: mov rcx, r8
    rcx = v6590;

    // 0x140dcb109: shr rcx, 0x3c
    rcx = t101;

    // 0x140dcb10d: mov rdx, r8
    rdx = v6590;

    // 0x140dcb110: shr rdx, 0x20
    rdx = t102;

    // 0x140dcb114: shr rdx, cl
    rdx = t103;

    // 0x140dcb117: xor rdx, r8
    rdx = t104;

    // 0x140dcb124: mov rbx, r10
    rbx = v6111;

    // 0x140dcb127: xor rbx, r8
    rbx = t105;

    // 0x140dcb12a: imul rbx, r8
    rbx = t106;

    // 0x140dcb12e: mov rcx, rbx
    rcx = v6637;

    // 0x140dcb131: shr rcx, 0x3c
    rcx = t107;

    // 0x140dcb135: mov r11, rbx
    r11 = v6637;

    // 0x140dcb138: shr r11, 0x20
    r11 = t108;

    // 0x140dcb13c: shr r11, cl
    r11 = t109;

    // 0x140dcb13f: imul rdx, rdi
    rdx = t110;

    // 0x140dcb143: xor r11, rbx
    r11 = t111;

    // 0x140dcb146: imul r11, r8
    r11 = t112;

    // 0x140dcb14a: xor rdx, r11
    rdx = t113;

    // 0x140dcb157: mov r8, r10
    r8 = v6111;

    // 0x140dcb15a: xor r8, rdi
    r8 = t114;

    // 0x140dcb15d: imul r8, rdi
    r8 = t115;

    // 0x140dcb161: mov rcx, r8
    rcx = v6699;

    // 0x140dcb164: shr rcx, 0x3c
    rcx = t116;

    // 0x140dcb168: mov rbx, r8
    rbx = v6699;

    // 0x140dcb16b: shr rbx, 0x20
    rbx = t117;

    // 0x140dcb16f: shr rbx, cl
    rbx = t118;

    // 0x140dcb17c: xor rcx, rdx
    rcx = t119;

    // 0x140dcb17f: xor rbx, r8
    rbx = t120;

    // 0x140dcb182: imul rbx, rdi
    rbx = t121;

    // 0x140dcb186: xor rbx, r11
    rbx = t122;

    // 0x140dcb193: xor rdx, rbx
    rdx = t123;

    // 0x140dcb19a: mov rdi, r12
    rdi = v5826;

    // 0x140dcb19f: mov r8, qword ptr [rbp - 0x40]
    r8 = v3004;

    // 0x140dcb1aa: add rsi, rax
    rsi = v6101;

    // 0x140dcb1b7: sub r15, rsi
    r15 = t124;

    // 0x140dcb1c6: or rdx, rcx
    rdx = t125;

    // 0x140dcb1c9: sete bl
    rbx = t126;

    // 0x140dcb1d9: mov r9, r10
    r9 = v6111;

    // 0x140dcb1dc: mov r12, r10
    r12 = v6111;

    // 0x140dcb1df: xor r9, rdx
    r9 = t127;

    // 0x140dcb1e2: imul r9, rdx
    r9 = t128;

    // 0x140dcb1e6: mov rcx, r9
    rcx = v6847;

    // 0x140dcb1e9: shr rcx, 0x3c
    rcx = t129;

    // 0x140dcb1ed: mov r8, r9
    r8 = v6847;

    // 0x140dcb1f0: shr r8, 0x20
    r8 = t130;

    // 0x140dcb1f4: shr r8, cl
    r8 = t131;

    // 0x140dcb1f7: xor r8, r9
    r8 = t132;

    // 0x140dcb1fa: imul r8, rdx
    r8 = t133;

    // 0x140dcb1fe: xor r8, r11
    r8 = t134;

    // 0x140dcb21b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4830;

    // 0x140dcb22a: sete r9b
    r9 = t135;

    // 0x140dcb238: xor r12, r8
    r12 = t136;

    // 0x140dcb23b: imul r12, r8
    r12 = t137;

    // 0x140dcb23f: mov rcx, r12
    rcx = v6939;

    // 0x140dcb242: shr rcx, 0x3c
    rcx = t138;

    // 0x140dcb246: mov rdx, r12
    rdx = v6939;

    // 0x140dcb249: shr rdx, 0x20
    rdx = t139;

    // 0x140dcb24d: shr rdx, cl
    rdx = t140;

    // 0x140dcb256: xor rdx, r12
    rdx = t141;

    // 0x140dcb259: imul rdx, r8
    rdx = t142;

    // 0x140dcb25d: xor rdx, r11
    rdx = t143;

    // 0x140dcb267: mov rcx, rdx
    rcx = v6988;

    // 0x140dcb26a: sub rcx, rax
    rcx = t144;

    // 0x140dcb26d: sub rcx, r14
    rcx = v7008;

    // 0x140dcb270: sub rcx, r13
    rcx = v7016;

    // 0x140dcb273: sub rcx, r15
    rcx = v7024;

    // 0x140dcb280: add rax, rcx
    rax = t145;

    // 0x140dcb283: add rsi, qword ptr [rbp - 0xa8]
    rsi = t146;

    // 0x140dcb28a: add rsi, r15
    rsi = v7050;

    // 0x140dcb291: mov r14, r9
    r14 = v6970;

    // 0x140dcb294: add rsi, rax
    rsi = v7058;

    // 0x140dcb29b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5457;

    // 0x140dcb29f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5366;

    // 0x140dcb2a6: sub r8, rcx
    r8 = t147;

    // 0x140dcb2a9: mov rax, qword ptr [rbp - 0x28]
    rax = v5845;

    // 0x140dcb2ad: or rax, qword ptr [rbp - 0x78]
    rax = v6022;

    // 0x140dcb2b5: or rax, qword ptr [rbp - 0x30]
    rax = v5629;

    // 0x140dcb2b9: imul rax, r8
    rax = t148;

    // 0x140dcb2bd: mov r10, qword ptr [rbp - 0x90]
    r10 = v5431;

    // 0x140dcb2c4: sub r10, rcx
    r10 = t149;

    // 0x140dcb2c7: sub r10, rax
    r10 = t150;

    // 0x140dcb2ca: sub r8, rax
    r8 = t151;

    // 0x140dcb2cd: add rax, rcx
    rax = t152;

    // 0x140dcb2d0: mov rsi, r10
    rsi = v7144;

    // 0x140dcb2d3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6341;

    // 0x140dcb2db: add rax, rsi
    rax = v7160;

    // 0x140dcb2de: sub r8, rsi
    r8 = v7152;

    // 0x140dcb2e1: mov rdx, r8
    rdx = v7184;

    // 0x140dcb2e4: sub r10, rsi
    r10 = v7144;

    // 0x140dcb2e7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6462;

    // 0x140dcb2ef: add rax, rdx
    rax = v7176;

    // 0x140dcb2f2: sub r10, rdx
    r10 = v7194;

    // 0x140dcb2f5: mov r8, r9
    r8 = v6970;

    // 0x140dcb2f8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6801;

    // 0x140dcb2fc: or r8, rdx
    r8 = v7226;

    // 0x140dcb307: add r10, rax
    r10 = v7208;

    // 0x140dcb30a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5958;

    // 0x140dcb318: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5379;

    // 0x140dcb31f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6915;

    // 0x140dcb326: sub r15, r12
    r15 = v7267;

    // 0x140dcb329: mov rax, rcx
    rax = v7170;

    // 0x140dcb32c: or rax, rdx
    rax = v7226;

    // 0x140dcb32f: or rax, rsi
    rax = v7202;

    // 0x140dcb34e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4890;

    // 0x140dcb363: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4950;

    // 0x140dcb37c: or rax, r13
    rax = v7343;

    // 0x140dcb37f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5035;

    // 0x140dcb383: mov rbx, rsi
    rbx = v7352;

    // 0x140dcb386: sub rbx, qword ptr [rbp - 0x88]
    rbx = v7354;

    // 0x140dcb38d: imul rbx, rax
    rbx = v7356;

    // 0x140dcb391: mov rdx, rax
    rdx = v7345;

    // 0x140dcb394: or rdx, r9
    rdx = v7368;

    // 0x140dcb397: imul r15, rdx
    r15 = v7271;

    // 0x140dcb39b: add r15, r12
    r15 = v7377;

    // 0x140dcb3a2: mov rax, qword ptr [rbp - 0x68]
    rax = v5392;

    // 0x140dcb3a6: sub rax, rcx
    rax = v7400;

    // 0x140dcb3a9: imul rax, rdx
    rax = v7402;

    // 0x140dcb3ad: add rax, rcx
    rax = v7410;

    // 0x140dcb3b4: mov rax, qword ptr [rbp - 0x18]
    rax = v5405;

    // 0x140dcb3b8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5590;

    // 0x140dcb3bf: sub rax, rcx
    rax = v7433;

    // 0x140dcb3c2: imul rax, rdx
    rax = v7437;

    // 0x140dcb3c6: add rax, rcx
    rax = v7445;

    // 0x140dcb3d7: mov rax, rsi
    rax = v7352;

    // 0x140dcb3da: imul r15, rsi
    r15 = t153;

    // 0x140dcb3de: imul r8d, eax, 0xf934f66f
    r8 = t154;

    // 0x140dcb3e5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3678;

    // 0x140dcb3ec: mov r12, qword ptr [rbp - 0x38]
    r12 = v2805;

    // 0x140dcb3f3: mov rax, r12
    rax = v7485;

    // 0x140dcb3f6: imul rax, qword ptr [rbp - 0x30]
    rax = t155;

    // 0x140dcb3fb: sub r8, rsi
    r8 = t156;

    // 0x140dcb3fe: sub r8, rax
    r8 = t157;

    // 0x140dcb406: add r8, rax
    r8 = v7495;

    // 0x140dcb409: add rsi, r8
    rsi = t158;

    // 0x140dcb40c: mov rax, qword ptr [rbp - 0x160]
    rax = v4105;

    // 0x140dcb413: sub rax, r8
    rax = t159;

    // 0x140dcb416: sub r12, r8
    r12 = t160;

    // 0x140dcb419: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4521;

    // 0x140dcb420: sub rcx, r8
    rcx = t161;

    // 0x140dcb423: mov r8, rax
    r8 = v7537;

    // 0x140dcb426: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6341;

    // 0x140dcb42e: add rsi, r8
    rsi = v7527;

    // 0x140dcb431: sub r12, r8
    r12 = v7545;

    // 0x140dcb434: mov rax, rcx
    rax = v7555;

    // 0x140dcb437: sub rax, r8
    rax = v7587;

    // 0x140dcb43a: mov r8, r12
    r8 = v7579;

    // 0x140dcb43d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6462;

    // 0x140dcb445: add rsi, r8
    rsi = v7571;

    // 0x140dcb448: sub rax, r8
    rax = v7589;

    // 0x140dcb44b: sub r12, r8
    r12 = v7579;

    // 0x140dcb453: add rsi, rax
    rsi = v7605;

    // 0x140dcb456: sub r12, rax
    r12 = v7621;

    // 0x140dcb45d: add r12, rsi
    r12 = v7633;

    // 0x140dcb46e: mov r12, qword ptr [rbp - 0x90]
    r12 = v5431;

    // 0x140dcb475: imul r8, r12
    r8 = t162;

    // 0x140dcb479: sub r12, r11
    r12 = v7674;

    // 0x140dcb47c: or r13, rdi
    r13 = v7343;

    // 0x140dcb47f: imul r13, r12
    r13 = v7680;

    // 0x140dcb483: sub r8, r11
    r8 = v7676;

    // 0x140dcb486: add r11, r13
    r11 = v7695;

    // 0x140dcb489: sub r8, r13
    r8 = t163;

    // 0x140dcb48c: sub r12, r13
    r12 = t164;

    // 0x140dcb493: add r11, r8
    r11 = v7707;

    // 0x140dcb496: sub r12, r8
    r12 = v7723;

    // 0x140dcb499: mov r9, qword ptr [rbp - 0x58]
    r9 = v7228;

    // 0x140dcb4a1: add r12, r11
    r12 = v7735;

    // 0x140dcb4a4: mov r13, qword ptr [rbp - 0x138]
    r13 = v5444;

    // 0x140dcb4ab: mov rax, qword ptr [rbp - 0x128]
    rax = v5550;

    // 0x140dcb4b2: sub r13, rax
    r13 = v7765;

    // 0x140dcb4b5: imul r13, rdx
    r13 = v7769;

    // 0x140dcb4b9: add r13, rax
    r13 = v7777;

    // 0x140dcb4bc: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5457;

    // 0x140dcb4c0: mov rax, qword ptr [rbp - 0x130]
    rax = v5535;

    // 0x140dcb4c7: sub rsi, rax
    rsi = v7789;

    // 0x140dcb4ca: imul rsi, rdx
    rsi = v7793;

    // 0x140dcb4ce: add rsi, rax
    rsi = v7801;

    // 0x140dcb4d1: mov rax, qword ptr [rbp - 0x88]
    rax = v5565;

    // 0x140dcb4d8: sub r15, rax
    r15 = v7472;

    // 0x140dcb4db: add rax, rbx
    rax = v7364;

    // 0x140dcb4de: sub r15, rbx
    r15 = t165;

    // 0x140dcb4e5: add r15, rax
    r15 = v7823;

    // 0x140dcb4e8: mov rax, qword ptr [rbp - 0xe0]
    rax = v6438;

    // 0x140dcb4ef: or rax, qword ptr [rbp - 0xf8]
    rax = t166;

    // 0x140dcb4f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5379;

    // 0x140dcb4fd: mov r8, qword ptr [rbp - 0x140]
    r8 = v5470;

    // 0x140dcb504: sub rdx, r8
    rdx = t167;

    // 0x140dcb507: or rax, qword ptr [rbp - 0x100]
    rax = t168;

    // 0x140dcb518: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5008;

    // 0x140dcb52d: mov rax, qword ptr [rbp - 0x40]
    rax = v7072;

    // 0x140dcb531: lea rax, [rcx + rax + 0x2992a]
    rax = t169;

    // 0x140dcb539: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x140dcb547: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7381;

    // 0x140dcb54f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7414;

    // 0x140dcb557: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7449;

    // 0x140dcb562: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7653;

    // 0x140dcb589: mov r12, rdi
    r12 = v7891;

    // 0x140dcb58c: setne cl
    rcx = t170;

    // 0x140dcb58f: or cl, byte ptr [rbp - 1]
    rcx = t171;

    // 0x140dcb592: movzx ecx, cl
    rcx = t172;

    // 0x140dcb595: mov r15, qword ptr [rbp - 0x20]
    r15 = v6341;

    // 0x140dcb59c: or rcx, r9
    rcx = v7751;

    // 0x140dcb5a3: add rcx, r8
    rcx = v7862;

    // 0x140dcb5b7: add rcx, qword ptr [rbp - 0xe8]
    rcx = t173;

    // 0x140dcb5be: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5353;

    // 0x140dcb5c5: mov rsi, rdi
    rsi = v8075;

    // 0x140dcb5c8: sub rsi, rbx
    rsi = v8077;

    // 0x140dcb5cb: add rcx, rsi
    rcx = t174;

    // 0x140dcb5ce: add rsi, qword ptr [rbp - 0xb8]
    rsi = t175;

    // 0x140dcb5d5: mov r10, qword ptr [rbp - 0x60]
    r10 = v6462;

    // 0x140dcb5dd: add rbx, rcx
    rbx = v8105;

    // 0x140dcb5e0: sub rsi, rcx
    rsi = v8095;

    // 0x140dcb5ed: add rcx, rsi
    rcx = t176;

    // 0x140dcb5f4: add rcx, rbx
    rcx = v8109;

    // 0x140dcb638: mov r9, qword ptr [rbp - 0x148]
    r9 = v5418;

    // 0x140dcb63f: mov rsi, rdi
    rsi = v8075;

    // 0x140dcb652: add rdx, rcx
    rdx = v8216;

    // 0x140dcb667: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5629;

    // 0x140dcb66b: imul rcx, rsi
    rcx = t177;

    // 0x140dcb679: imul rdx, rsi
    rdx = t178;

    // 0x140dcb687: add rsi, rdx
    rsi = t179;

    // 0x140dcb68f: sub rdx, rsi
    rdx = v8253;

    // 0x140dcb69c: add rdi, rdx
    rdi = t180;

    // 0x140dcb6a3: sub rdx, rdi
    rdx = v8271;

    // 0x140dcb6b0: add r8, rdx
    r8 = t181;

    // 0x140dcb6b7: sub rdx, r8
    rdx = v8293;

    // 0x140dcb6c4: add r10, rdx
    r10 = t182;

    // 0x140dcb6cc: sub rdx, r10
    rdx = v8315;

    // 0x140dcb6d9: add rdx, r11
    rdx = t183;

    // 0x140dcb6e0: add rcx, r9
    rcx = t184;

    // 0x140dcb6e3: add rcx, rsi
    rcx = v8359;

    // 0x140dcb6e6: add rcx, rdi
    rcx = v8367;

    // 0x140dcb6e9: add rcx, r8
    rcx = v8375;

    // 0x140dcb6ec: add rcx, r10
    rcx = v8383;

    // 0x140dcb6ef: add rcx, rdx
    rcx = v8391;

    // 0x140dcb6fc: add rdx, rcx
    rdx = t185;

    // 0x140dcb6ff: add rdx, rax
    rdx = t186;

    // 0x140dcb709: pop rbp
    rbp = v2057;

    // 0x1403fc5ac: mov rsp, r12
    rsp = v8011;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7250;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7915;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7928;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7941;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7954;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7757;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7781;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7805;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7843;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8046;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fc5bc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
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
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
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
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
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

    // 0x14038ec80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f94214: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f94225: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dca51f: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dca532: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140dca55d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xefd3830f80b665c3;

    // 0x140dca570: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xefd3830f80b665c4;

    // 0x140dca577: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x140dca5a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa78289f380ddaab1;

    // 0x140dca5a9: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140dca5b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa78289f380ddaab2;

    // 0x140dca5c0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x140dca5d1: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x11;
    *(uint8_t*)0x7fff001fede6 = 0x3a;
    *(uint8_t*)0x7fff001fede5 = 0xd6;
    *(uint8_t*)0x7fff001fede4 = 0x44;
    *(uint8_t*)0x7fff001fede3 = 0xb3;
    *(uint8_t*)0x7fff001fede2 = 0x31;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x140dca5f8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4501afb74a4714ce;

    // 0x140dca601: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3004;

    // 0x140dca632: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3074;

    // 0x140dca63e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x140dca664: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3128;

    // 0x140dca67c: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140dca6c7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca708: cmp r15, r12
    *(bytes<0>*)<sym> = v3168;

    // 0x140dca70f: cmp r11, r12
    *(bytes<0>*)<sym> = v3251;

    // 0x140dca738: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xd80118b;

    // 0x140dca76a: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca778: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca783: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0xebbf487;

    // 0x140dca86d: cmp r14, rbx
    *(bytes<0>*)<sym> = v3720;

    // 0x140dca874: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3850;

    // 0x140dca891: cmp r11, rsi
    *(bytes<0>*)<sym> = v3868;

    // 0x140dca89a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca8f3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0xdd;
    *(uint8_t*)0x7fff001fed86 = 0xeb;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0x48;
    *(uint8_t*)0x7fff001fed83 = 0x7d;
    *(uint8_t*)0x7fff001fed82 = 0x80;
    *(uint8_t*)0x7fff001fed81 = 0x11;
    *(uint64_t*)0x7fff001fed80 = v3678;

    // 0x140dca900: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x50;
    *(uint8_t*)0x7fff001fecd6 = 0xec;
    *(uint8_t*)0x7fff001fecd5 = 0x63;
    *(uint8_t*)0x7fff001fecd4 = 0x8d;
    *(uint8_t*)0x7fff001fecd3 = 0x54;
    *(uint8_t*)0x7fff001fecd2 = 0x4f;
    *(uint8_t*)0x7fff001fecd1 = 0x21;
    *(uint64_t*)0x7fff001fecd0 = v4105;

    // 0x140dca916: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4138;

    // 0x140dca960: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca969: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9a8: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9ae: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9bf: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dca9cb: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dcaa04: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xab;
    *(uint8_t*)0x7fff001fecde = 0x12;
    *(uint8_t*)0x7fff001fecdd = 0x7b;
    *(uint8_t*)0x7fff001fecdc = 0x2f;
    *(uint8_t*)0x7fff001fecdb = 0xaf;
    *(uint8_t*)0x7fff001fecda = 0x2c;
    *(uint8_t*)0x7fff001fecd9 = 0xa5;
    *(uint64_t*)0x7fff001fecd8 = v4521;

    // 0x140dcab07: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x140dcab35: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x87;
    *(uint8_t*)0x7fff001fed16 = 0xd2;
    *(uint8_t*)0x7fff001fed15 = 0xe4;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0x62;
    *(uint8_t*)0x7fff001fed12 = 0xde;
    *(uint8_t*)0x7fff001fed11 = 0x7d;
    *(uint64_t*)0x7fff001fed10 = v4890;

    // 0x140dcab66: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x54;
    *(uint8_t*)0x7fff001fed1e = 0x7f;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x76;
    *(uint8_t*)0x7fff001fed1b = 0x59;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0x8b;
    *(uint64_t*)0x7fff001fed18 = v4950;

    // 0x140dcab94: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x62;
    *(uint8_t*)0x7fff001fece6 = 0x66;
    *(uint8_t*)0x7fff001fece5 = 0x3e;
    *(uint8_t*)0x7fff001fece4 = 0x68;
    *(uint8_t*)0x7fff001fece3 = 0xf8;
    *(uint8_t*)0x7fff001fece2 = 0x52;
    *(uint8_t*)0x7fff001fece1 = 0xd5;
    *(uint64_t*)0x7fff001fece0 = v5008;

    // 0x140dcac5e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t271;
    *(uint8_t*)0x7fff001fedc6 = t272;
    *(uint8_t*)0x7fff001fedc5 = t273;
    *(uint8_t*)0x7fff001fedc4 = t274;
    *(uint8_t*)0x7fff001fedc3 = t275;
    *(uint8_t*)0x7fff001fedc2 = t276;
    *(uint8_t*)0x7fff001fedc1 = t277;
    *(uint64_t*)0x7fff001fedc0 = v5035;

    // 0x140dcacc4: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x75;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x98;
    *(uint8_t*)0x7fff001fed8c = 0x18;
    *(uint8_t*)0x7fff001fed8b = 0x13;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v5353;

    // 0x140dcacd0: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t278;
    *(uint8_t*)0x7fff001fed46 = t279;
    *(uint8_t*)0x7fff001fed45 = t280;
    *(uint8_t*)0x7fff001fed44 = t281;
    *(uint8_t*)0x7fff001fed43 = t282;
    *(uint8_t*)0x7fff001fed42 = t283;
    *(uint8_t*)0x7fff001fed41 = t284;
    *(uint64_t*)0x7fff001fed40 = v5366;

    // 0x140dcacdc: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v5379;

    // 0x140dcace8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t285;
    *(uint8_t*)0x7fff001fedce = t286;
    *(uint8_t*)0x7fff001fedcd = t287;
    *(uint8_t*)0x7fff001fedcc = t288;
    *(uint8_t*)0x7fff001fedcb = t289;
    *(uint8_t*)0x7fff001fedca = t290;
    *(uint8_t*)0x7fff001fedc9 = t291;
    *(uint64_t*)0x7fff001fedc8 = v5392;

    // 0x140dcacf4: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t292;
    *(uint8_t*)0x7fff001fee1e = t293;
    *(uint8_t*)0x7fff001fee1d = t294;
    *(uint8_t*)0x7fff001fee1c = t295;
    *(uint8_t*)0x7fff001fee1b = t296;
    *(uint8_t*)0x7fff001fee1a = t297;
    *(uint8_t*)0x7fff001fee19 = t298;
    *(uint64_t*)0x7fff001fee18 = v5405;

    // 0x140dcad00: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v5418;

    // 0x140dcad0f: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t299;
    *(uint8_t*)0x7fff001feda6 = t300;
    *(uint8_t*)0x7fff001feda5 = t301;
    *(uint8_t*)0x7fff001feda4 = t302;
    *(uint8_t*)0x7fff001feda3 = t303;
    *(uint8_t*)0x7fff001feda2 = t304;
    *(uint8_t*)0x7fff001feda1 = t305;
    *(uint64_t*)0x7fff001feda0 = v5431;

    // 0x140dcad1e: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t306;
    *(uint8_t*)0x7fff001fecfe = t307;
    *(uint8_t*)0x7fff001fecfd = t308;
    *(uint8_t*)0x7fff001fecfc = t309;
    *(uint8_t*)0x7fff001fecfb = t310;
    *(uint8_t*)0x7fff001fecfa = t311;
    *(uint8_t*)0x7fff001fecf9 = t312;
    *(uint64_t*)0x7fff001fecf8 = v5444;

    // 0x140dcad2d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t313;
    *(uint8_t*)0x7fff001fedb6 = t314;
    *(uint8_t*)0x7fff001fedb5 = t315;
    *(uint8_t*)0x7fff001fedb4 = t316;
    *(uint8_t*)0x7fff001fedb3 = t317;
    *(uint8_t*)0x7fff001fedb2 = t318;
    *(uint8_t*)0x7fff001fedb1 = t319;
    *(uint64_t*)0x7fff001fedb0 = v5457;

    // 0x140dcad39: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t320;
    *(uint8_t*)0x7fff001fecf6 = t321;
    *(uint8_t*)0x7fff001fecf5 = t322;
    *(uint8_t*)0x7fff001fecf4 = t323;
    *(uint8_t*)0x7fff001fecf3 = t324;
    *(uint8_t*)0x7fff001fecf2 = t325;
    *(uint8_t*)0x7fff001fecf1 = t326;
    *(uint64_t*)0x7fff001fecf0 = v5470;

    // 0x140dcad4e: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0xdd;
    *(uint8_t*)0x7fff001ff00e = 0xeb;
    *(uint8_t*)0x7fff001ff00d = 0xbf;
    *(uint8_t*)0x7fff001ff00c = 0x48;
    *(uint8_t*)0x7fff001ff00b = 0x7d;
    *(uint8_t*)0x7fff001ff00a = 0x80;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v4560;

    // 0x140dcad68: cmp r13, rcx
    *(bytes<0>*)<sym> = t327;

    // 0x140dcad79: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5535;

    // 0x140dcad8e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5550;

    // 0x140dcada3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5565;

    // 0x140dcade6: and r8d, r14d
    *(bytes<0>*)<sym> = t328;

    // 0x140dcadec: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v5629;

    // 0x140dcae36: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0xaf;
    *(uint8_t*)0x7fff001fed65 = 0x5d;
    *(uint8_t*)0x7fff001fed64 = 0x84;
    *(uint8_t*)0x7fff001fed63 = 0x51;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xa2;
    *(uint64_t*)0x7fff001fed60 = v5720;

    // 0x140dcae79: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xa6;
    *(uint8_t*)0x7fff001fed5e = 0xbc;
    *(uint8_t*)0x7fff001fed5d = 0x22;
    *(uint8_t*)0x7fff001fed5c = 0x8d;
    *(uint8_t*)0x7fff001fed5b = 0xb4;
    *(uint8_t*)0x7fff001fed5a = 0x4d;
    *(uint8_t*)0x7fff001fed59 = 0xdd;
    *(uint64_t*)0x7fff001fed58 = v5800;

    // 0x140dcaea1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5845;

    // 0x140dcaec2: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5590;

    // 0x140dcaefa: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0xfc;
    *(uint8_t*)0x7fff001fed6d = 0x97;
    *(uint8_t*)0x7fff001fed6c = 0x1d;
    *(uint8_t*)0x7fff001fed6b = 0x71;
    *(uint8_t*)0x7fff001fed6a = 0x4c;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v5958;

    // 0x140dcaf32: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6022;

    // 0x140dcaf40: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xe2;
    *(uint8_t*)0x7fff001fed26 = 0x5f;
    *(uint8_t*)0x7fff001fed25 = 0x74;
    *(uint8_t*)0x7fff001fed24 = 0x86;
    *(uint8_t*)0x7fff001fed23 = 0xf;
    *(uint8_t*)0x7fff001fed22 = 0x57;
    *(uint8_t*)0x7fff001fed21 = 0x94;
    *(uint64_t*)0x7fff001fed20 = v6051;

    // 0x140dcaff8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t336;
    *(uint8_t*)0x7fff001fed3e = t337;
    *(uint8_t*)0x7fff001fed3d = t338;
    *(uint8_t*)0x7fff001fed3c = t339;
    *(uint8_t*)0x7fff001fed3b = t340;
    *(uint8_t*)0x7fff001fed3a = t341;
    *(uint8_t*)0x7fff001fed39 = t342;
    *(uint64_t*)0x7fff001fed38 = v6262;

    // 0x140dcb016: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v6302;

    // 0x140dcb037: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6341;

    // 0x140dcb08a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t350;
    *(uint8_t*)0x7fff001fed56 = t351;
    *(uint8_t*)0x7fff001fed55 = t352;
    *(uint8_t*)0x7fff001fed54 = t353;
    *(uint8_t*)0x7fff001fed53 = t354;
    *(uint8_t*)0x7fff001fed52 = t355;
    *(uint8_t*)0x7fff001fed51 = t356;
    *(uint64_t*)0x7fff001fed50 = v6438;

    // 0x140dcb0a2: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6462;

    // 0x140dcb0d5: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t357;
    *(uint8_t*)0x7fff001fed4e = t358;
    *(uint8_t*)0x7fff001fed4d = t359;
    *(uint8_t*)0x7fff001fed4c = t360;
    *(uint8_t*)0x7fff001fed4b = t361;
    *(uint8_t*)0x7fff001fed4a = t362;
    *(uint8_t*)0x7fff001fed49 = t363;
    *(uint64_t*)0x7fff001fed48 = v6533;

    // 0x140dcb1be: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6801;

    // 0x140dcb20e: cmp r8, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x140dcb223: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6915;

    // 0x140dcb260: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t365;
    *(uint8_t*)0x7fff001fed7e = t366;
    *(uint8_t*)0x7fff001fed7d = t367;
    *(uint8_t*)0x7fff001fed7c = t368;
    *(uint8_t*)0x7fff001fed7b = t369;
    *(uint8_t*)0x7fff001fed7a = t370;
    *(uint8_t*)0x7fff001fed79 = t371;
    *(uint64_t*)0x7fff001fed78 = v6988;

    // 0x140dcb297: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t372;
    *(uint8_t*)0x7fff001fedf6 = t373;
    *(uint8_t*)0x7fff001fedf5 = t374;
    *(uint8_t*)0x7fff001fedf4 = t375;
    *(uint8_t*)0x7fff001fedf3 = t376;
    *(uint8_t*)0x7fff001fedf2 = t377;
    *(uint8_t*)0x7fff001fedf1 = t378;
    *(uint64_t*)0x7fff001fedf0 = v7072;

    // 0x140dcb2b1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7105;

    // 0x140dcb2ff: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7228;

    // 0x140dcb39e: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7381;

    // 0x140dcb3b0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v7414;

    // 0x140dcb3c9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v7449;

    // 0x140dcb3de: imul r8d, eax, 0xf934f66f
    *(bytes<0>*)<sym> = t393;

    // 0x140dcb460: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t394;
    *(uint8_t*)0x7fff001fedfe = t395;
    *(uint8_t*)0x7fff001fedfd = t396;
    *(uint8_t*)0x7fff001fedfc = t397;
    *(uint8_t*)0x7fff001fedfb = t398;
    *(uint8_t*)0x7fff001fedfa = t399;
    *(uint8_t*)0x7fff001fedf9 = t400;
    *(uint64_t*)0x7fff001fedf8 = v7653;

    // 0x140dcb540: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v7889;

    // 0x140dcb543: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v7250;

    // 0x140dcb54b: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7915;

    // 0x140dcb553: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t415;
    *(uint8_t*)0x7fff001fee96 = t416;
    *(uint8_t*)0x7fff001fee95 = t417;
    *(uint8_t*)0x7fff001fee94 = t418;
    *(uint8_t*)0x7fff001fee93 = t419;
    *(uint8_t*)0x7fff001fee92 = t420;
    *(uint8_t*)0x7fff001fee91 = t421;
    *(uint64_t*)0x7fff001fee90 = v7928;

    // 0x140dcb55b: mov qword ptr [rdi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t422;
    *(uint8_t*)0x7fff001feece = t423;
    *(uint8_t*)0x7fff001feecd = t424;
    *(uint8_t*)0x7fff001feecc = t425;
    *(uint8_t*)0x7fff001feecb = t426;
    *(uint8_t*)0x7fff001feeca = t427;
    *(uint8_t*)0x7fff001feec9 = t428;
    *(uint64_t*)0x7fff001feec8 = v7941;

    // 0x140dcb566: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v7954;

    // 0x140dcb56d: mov qword ptr [rdi + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t436;
    *(uint8_t*)0x7fff001fef3e = t437;
    *(uint8_t*)0x7fff001fef3d = t438;
    *(uint8_t*)0x7fff001fef3c = t439;
    *(uint8_t*)0x7fff001fef3b = t440;
    *(uint8_t*)0x7fff001fef3a = t441;
    *(uint8_t*)0x7fff001fef39 = t442;
    *(uint64_t*)0x7fff001fef38 = v7757;

    // 0x140dcb574: mov qword ptr [rdi + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v7781;

    // 0x140dcb57b: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v7805;

    // 0x140dcb582: mov qword ptr [rdi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v7843;

    // 0x140dcb592: movzx ecx, cl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x140dcb5a6: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t466;
    *(uint8_t*)0x7fff001fefb6 = t467;
    *(uint8_t*)0x7fff001fefb5 = t468;
    *(uint8_t*)0x7fff001fefb4 = t469;
    *(uint8_t*)0x7fff001fefb3 = t470;
    *(uint8_t*)0x7fff001fefb2 = t471;
    *(uint8_t*)0x7fff001fefb1 = t472;
    *(uint64_t*)0x7fff001fefb0 = v8046;

    // 0x140dcb5f7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8139;

    // 0x140dcb61a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xca;
    *(uint8_t*)0x7fff001fefe6 = 0x4d;
    *(uint8_t*)0x7fff001fefe5 = 0x5;
    *(uint8_t*)0x7fff001fefe4 = 0x41;
    *(uint8_t*)0x7fff001fefe3 = 0xd0;
    *(uint8_t*)0x7fff001fefe2 = 0xe7;
    *(uint8_t*)0x7fff001fefe1 = 0x47;
    *(uint64_t*)0x7fff001fefe0 = v8169;

    // 0x140dcb655: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0x15;
    *(uint64_t*)0x7fff001fefe8 = v8224;

    // 0x1403fc5af: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403fc5b4;

    // 0x1403fc5bc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403fc5c0;

    // 0xddebbf487d80118b: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t473;
    *(uint8_t*)0xddebbf487d80118b = t473;

    // 0xddebbf487d80118d: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t474;
    *(uint8_t*)0xddebbf487d80118b = t474;

    // 0xddebbf487d80118f: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t475;
    *(uint8_t*)0xddebbf487d80118b = t475;

    // 0xddebbf487d801191: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t476;
    *(uint8_t*)0xddebbf487d80118b = t476;

    // 0xddebbf487d801193: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t477;
    *(uint8_t*)0xddebbf487d80118b = t477;

    // 0xddebbf487d801195: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t478;
    *(uint8_t*)0xddebbf487d80118b = t478;

    // 0xddebbf487d801197: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t479;
    *(uint8_t*)0xddebbf487d80118b = t479;

    // 0xddebbf487d801199: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t480;
    *(uint8_t*)0xddebbf487d80118b = t480;

    // 0xddebbf487d80119b: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t481;
    *(uint8_t*)0xddebbf487d80118b = t481;

    // 0xddebbf487d80119d: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t482;
    *(uint8_t*)0xddebbf487d80118b = t482;

    // 0xddebbf487d80119f: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t483;
    *(uint8_t*)0xddebbf487d80118b = t483;

    // 0xddebbf487d8011a1: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t484;
    *(uint8_t*)0xddebbf487d80118b = t484;

    // 0xddebbf487d8011a3: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t485;
    *(uint8_t*)0xddebbf487d80118b = t485;

    // 0xddebbf487d8011a5: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t486;
    *(uint8_t*)0xddebbf487d80118b = t486;

    // 0xddebbf487d8011a7: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t487;
    *(uint8_t*)0xddebbf487d80118b = t487;

    // 0xddebbf487d8011a9: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t488;
    *(uint8_t*)0xddebbf487d80118b = t488;

    // 0xddebbf487d8011ab: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t489;
    *(uint8_t*)0xddebbf487d80118b = t489;

    // 0xddebbf487d8011ad: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t490;
    *(uint8_t*)0xddebbf487d80118b = t490;

    // 0xddebbf487d8011af: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t491;
    *(uint8_t*)0xddebbf487d80118b = t491;

    // 0xddebbf487d8011b1: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t492;
    *(uint8_t*)0xddebbf487d80118b = t492;

    // 0xddebbf487d8011b3: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t493;
    *(uint8_t*)0xddebbf487d80118b = t493;

    // 0xddebbf487d8011b5: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t494;
    *(uint8_t*)0xddebbf487d80118b = t494;

    // 0xddebbf487d8011b7: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t495;
    *(uint8_t*)0xddebbf487d80118b = t495;

    // 0xddebbf487d8011b9: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t496;
    *(uint8_t*)0xddebbf487d80118b = t496;

    // 0xddebbf487d8011bb: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t497;
    *(uint8_t*)0xddebbf487d80118b = t497;

    // 0xddebbf487d8011bd: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t498;
    *(uint8_t*)0xddebbf487d80118b = t498;

    // 0xddebbf487d8011bf: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t499;
    *(uint8_t*)0xddebbf487d80118b = t499;

    // 0xddebbf487d8011c1: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t500;
    *(uint8_t*)0xddebbf487d80118b = t500;

    // 0xddebbf487d8011c3: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t501;
    *(uint8_t*)0xddebbf487d80118b = t501;

    // 0xddebbf487d8011c5: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t502;
    *(uint8_t*)0xddebbf487d80118b = t502;

    // 0xddebbf487d8011c7: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t503;
    *(uint8_t*)0xddebbf487d80118b = t503;

    // 0xddebbf487d8011c9: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t504;
    *(uint8_t*)0xddebbf487d80118b = t504;

    // 0xddebbf487d8011cb: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t505;
    *(uint8_t*)0xddebbf487d80118b = t505;

    // 0xddebbf487d8011cd: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t506;
    *(uint8_t*)0xddebbf487d80118b = t506;

    // 0xddebbf487d8011cf: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t507;
    *(uint8_t*)0xddebbf487d80118b = t507;

    // 0xddebbf487d8011d1: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t508;
    *(uint8_t*)0xddebbf487d80118b = t508;

    // 0xddebbf487d8011d3: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t509;
    *(uint8_t*)0xddebbf487d80118b = t509;

    // 0xddebbf487d8011d5: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t510;
    *(uint8_t*)0xddebbf487d80118b = t510;

    // 0xddebbf487d8011d7: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t511;
    *(uint8_t*)0xddebbf487d80118b = t511;

    // 0xddebbf487d8011d9: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t512;
    *(uint8_t*)0xddebbf487d80118b = t512;

    // 0xddebbf487d8011db: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t513;
    *(uint8_t*)0xddebbf487d80118b = t513;

    // 0xddebbf487d8011dd: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t514;
    *(uint8_t*)0xddebbf487d80118b = t514;

    // 0xddebbf487d8011df: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = t515;
    *(uint8_t*)0xddebbf487d80118b = t515;
```
