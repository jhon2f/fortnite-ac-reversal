# Devirtualized pseudocode — chain driver_140407837

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140407837` |
| seed | `0xc6549999f91ba974` |
| insns_emulated | `3732` |
| expected_insns | `1105` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9da6f7e02a95943` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 6367 |
| stmts after lifting | 2352 |
| constant-only writes before fold | 1401 |
| constant-only writes after fold  | 1401 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 748 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xb9da6f7e02a94539
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9da6f7e02a95945
```

## CSE common sub-expressions

```
    t1 = (v3883 ^ v2403)
    t2 = -(v4112)
    t3 = (v4170 + v4151)
    t4 = (v6168 ^ v6164)
    t5 = (v6170 * v6164)
    t6 = (v6181 >> 0x3c)
    t7 = (v6190 >> 0x20)
    t8 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
    t9 = (v6199 ^ v6177)
   t10 = (v6216 * v6164)
   t11 = (v6229 ^ v6227)
   t12 = (v6231 * v6227)
   t13 = (v6242 >> 0x3c)
   t14 = (v6251 >> 0x20)
   t15 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
   t16 = (v6260 ^ v6238)
   t17 = (v6267 * v6227)
   t18 = (v6223 ^ v6274)
   t19 = (v6285 ^ v6278)
   t20 = (v6296 ^ v6294)
   t21 = (v6298 * v6294)
   t22 = (v6309 >> 0x3c)
   t23 = (v6318 >> 0x20)
   t24 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
   t25 = (v6327 ^ v6305)
   t26 = (v6334 * v6294)
   t27 = (v6341 ^ v6274)
   t28 = (v6354 ^ v6352)
   t29 = (v6356 * v6352)
   t30 = (v6367 >> 0x3c)
   t31 = (v6376 >> 0x20)
   t32 = (v6378 >> (zext<64>(extract<7:0>(v6369)) & 0x3f))
   t33 = (v6392 ^ v6345)
   t34 = (v6394 | v6287)
   t35 = (v6385 ^ v6363)
   t36 = (v6408 * v6352)
   t37 = (v6415 ^ v6274)
   t38 = (v6426 ^ v6419)
   t39 = (v6428 | v6401)
   t40 = concat(0x0, ((v6496 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v6502)
   t42 = (v6166 ^ v6512)
   t43 = (v6514 * v6512)
   t44 = (v6525 >> 0x3c)
   t45 = (v6534 >> 0x20)
   t46 = (v6536 >> (zext<64>(extract<7:0>(v6527)) & 0x3f))
   t47 = (v6543 ^ v6521)
   t48 = (v6550 * v6512)
   t49 = (v6557 ^ v6274)
   t50 = (v6579 - v5712)
   t51 = (v6581 - v5963)
   t52 = (v6597 - v6487)
   t53 = (v6613 + v6605)
   t54 = (v6615 * v6510)
   t55 = (v6641 + v6649)
   t56 = (v6769 - v6730)
   t57 = (v6783 * v6790)
   t58 = (v6790 + v6718)
   t59 = (v6792 + v6718)
   t60 = (v6710 + v6730)
   t61 = (v6796 - v6730)
   t62 = (v6804 - v6730)
   t63 = (v6812 + v6779)
   t64 = (v6820 - v6779)
   t65 = (v6828 - v6779)
   t66 = (v6836 + v6862)
   t67 = (v6852 - v6862)
   t68 = (v6874 * v6653)
   t69 = (v6882 + v6866)
   t70 = (v6924 - v6898)
   t71 = (v6916 + v6942)
   t72 = -(v6942)
   t73 = (v6898 * v6910)
   t74 = (v6962 + v6954)
   t75 = (v6946 + v7013)
   t76 = (v7033 - v7013)
   t77 = (v7035 * v6653)
   t78 = (v7056 + v7025)
   t79 = concat(extract<63:8>(v7013), 0x0)
   t80 = concat(extract<63:8>(v7013), 0xcc)
   t81 = (v7262 * v7240)
   t82 = (v7266 + v7260)
   t83 = zext<?>(v7284)
   t84 = zext<?>(v7292)
   t85 = zext<?>(v7305)
   t86 = zext<?>(v7310)
   t87 = zext<?>(v7318)
   t88 = (v7333 >> 0x19)
   t89 = zext<?>(v7344)
   t90 = zext<?>(v7347)
   t91 = zext<?>(v7364)
   t92 = zext<?>(v7367)
   t93 = concat(0x0, (((~(v7401) & ~(v7405)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v7419)
   t95 = zext<?>(v7435)
   t96 = zext<?>(v7444)
   t97 = (v7436 << 0x19)
   t98 = (v7335 >> 0x32)
   t99 = zext<?>(v7504)
  t100 = concat(0x0, (((~(v7593) & ~(v7597)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7651)
  t102 = zext<?>(v7660)
  t103 = concat(0x0, ((v7681 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7685)
  t105 = zext<?>(v7693)
  t106 = zext<?>(v7701)
  t107 = zext<?>(v7712)
  t108 = zext<?>(v7729)
  t109 = (v7459 & v7738)
  t110 = (v7730 << 0x32)
  t111 = (v7740 | v7747)
  t112 = (v7831 | v7927)
  t113 = (v7936 | v7929)
  t114 = (v7945 - v7754)
  t115 = (v7947 * v7938)
  t116 = (v7955 + v7754)
  t117 = (v8010 * v7927)
  t118 = (v8018 + v8002)
  t119 = (v8041 * v8043)
  t120 = (v8045 * v7240)
  t121 = (v8049 + v8043)
  t122 = (v8129 - v8117)
  t123 = (v8145 * v7929)
  t124 = (v8153 + v8137)
  t125 = (v8206 + v8228)
  t126 = (v8230 - v8224)
  t127 = (v8244 * v8228)
  t128 = (v8251 + v8206)
  t129 = (v8255 - v8224)
  t130 = (v8271 - v8240)
  t131 = (v8287 * v8295)
  t132 = (v8297 + v8279)
  t133 = (v8322 - v8320)
  t134 = (v8332 + v8324)
  t135 = (v8334 * v8295)
  t136 = (v8354 + v8362)
  t137 = (v8401 * v8295)
  t138 = (v8445 + v8409)
  t139 = (v8461 + v8453)
  t140 = (v8463 + v6655)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v4112)
  t226 = extract<55:48>(v4112)
  t227 = extract<47:40>(v4112)
  t228 = extract<39:32>(v4112)
  t229 = extract<31:24>(v4112)
  t230 = extract<23:16>(v4112)
  t231 = extract<15:8>(v4112)
  t232 = extract<63:56>(v4151)
  t233 = extract<55:48>(v4151)
  t234 = extract<47:40>(v4151)
  t235 = extract<39:32>(v4151)
  t236 = extract<31:24>(v4151)
  t237 = extract<23:16>(v4151)
  t238 = extract<15:8>(v4151)
  t239 = extract<63:56>(v4172)
  t240 = extract<55:48>(v4172)
  t241 = extract<47:40>(v4172)
  t242 = extract<39:32>(v4172)
  t243 = extract<31:24>(v4172)
  t244 = extract<23:16>(v4172)
  t245 = extract<15:8>(v4172)
  t246 = extract<63:56>(v4855)
  t247 = extract<55:48>(v4855)
  t248 = extract<47:40>(v4855)
  t249 = extract<39:32>(v4855)
  t250 = extract<31:24>(v4855)
  t251 = extract<23:16>(v4855)
  t252 = extract<15:8>(v4855)
  t253 = extract<63:56>(v4881)
  t254 = extract<55:48>(v4881)
  t255 = extract<47:40>(v4881)
  t256 = extract<39:32>(v4881)
  t257 = extract<31:24>(v4881)
  t258 = extract<23:16>(v4881)
  t259 = extract<15:8>(v4881)
  t260 = extract<63:56>(v4894)
  t261 = extract<55:48>(v4894)
  t262 = extract<47:40>(v4894)
  t263 = extract<39:32>(v4894)
  t264 = extract<31:24>(v4894)
  t265 = extract<23:16>(v4894)
  t266 = extract<15:8>(v4894)
  t267 = extract<63:56>(v4907)
  t268 = extract<55:48>(v4907)
  t269 = extract<47:40>(v4907)
  t270 = extract<39:32>(v4907)
  t271 = extract<31:24>(v4907)
  t272 = extract<23:16>(v4907)
  t273 = extract<15:8>(v4907)
  t274 = extract<63:56>(v4920)
  t275 = extract<55:48>(v4920)
  t276 = extract<47:40>(v4920)
  t277 = extract<39:32>(v4920)
  t278 = extract<31:24>(v4920)
  t279 = extract<23:16>(v4920)
  t280 = extract<15:8>(v4920)
  t281 = extract<63:56>(v4933)
  t282 = extract<55:48>(v4933)
  t283 = extract<47:40>(v4933)
  t284 = extract<39:32>(v4933)
  t285 = extract<31:24>(v4933)
  t286 = extract<23:16>(v4933)
  t287 = extract<15:8>(v4933)
  t288 = extract<63:56>(v4946)
  t289 = extract<55:48>(v4946)
  t290 = extract<47:40>(v4946)
  t291 = extract<39:32>(v4946)
  t292 = extract<31:24>(v4946)
  t293 = extract<23:16>(v4946)
  t294 = extract<15:8>(v4946)
  t295 = extract<63:56>(v4959)
  t296 = extract<55:48>(v4959)
  t297 = extract<47:40>(v4959)
  t298 = extract<39:32>(v4959)
  t299 = extract<31:24>(v4959)
  t300 = extract<23:16>(v4959)
  t301 = extract<15:8>(v4959)
  t302 = (extract<31:0>(v6500) & 0x1)
  t303 = extract<63:56>(v6561)
  t304 = extract<55:48>(v6561)
  t305 = extract<47:40>(v6561)
  t306 = extract<39:32>(v6561)
  t307 = extract<31:24>(v6561)
  t308 = extract<23:16>(v6561)
  t309 = extract<15:8>(v6561)
  t310 = extract<63:56>(v6655)
  t311 = extract<55:48>(v6655)
  t312 = extract<47:40>(v6655)
  t313 = extract<39:32>(v6655)
  t314 = extract<31:24>(v6655)
  t315 = extract<23:16>(v6655)
  t316 = extract<15:8>(v6655)
  t317 = extract<63:56>(v6653)
  t318 = extract<55:48>(v6653)
  t319 = extract<47:40>(v6653)
  t320 = extract<39:32>(v6653)
  t321 = extract<31:24>(v6502)
  t322 = extract<23:16>(v6502)
  t323 = extract<15:8>(v6502)
  t324 = extract<63:56>(v7060)
  t325 = extract<55:48>(v7060)
  t326 = extract<47:40>(v7060)
  t327 = extract<39:32>(v7060)
  t328 = extract<31:24>(v7060)
  t329 = extract<23:16>(v7060)
  t330 = extract<15:8>(v7060)
  t331 = extract<63:56>(v7240)
  t332 = extract<55:48>(v7240)
  t333 = extract<47:40>(v7240)
  t334 = extract<39:32>(v7240)
  t335 = extract<31:0>(v7282)
  t336 = (v7305 & 0x1ffffff)
  t337 = (v7292 & 0x1ffffff)
  t338 = extract<31:0>(v7337)
  t339 = (v7344 & 0x1ffffff)
  t340 = -(v7318)
  t341 = (v7364 & 0x1ffffff)
  t342 = -(extract<31:0>(v7407))
  t343 = (0x1ffffff & v7435)
  t344 = extract<63:56>(v7484)
  t345 = extract<55:48>(v7484)
  t346 = extract<47:40>(v7484)
  t347 = extract<39:32>(v7484)
  t348 = extract<31:24>(v7484)
  t349 = extract<23:16>(v7484)
  t350 = extract<15:8>(v7484)
  t351 = extract<31:0>(v7484)
  t352 = (v7444 - v7419)
  t353 = extract<63:56>(v7601)
  t354 = extract<55:48>(v7601)
  t355 = extract<47:40>(v7601)
  t356 = extract<39:32>(v7601)
  t357 = extract<31:24>(v7601)
  t358 = extract<23:16>(v7601)
  t359 = extract<15:8>(v7601)
  t360 = extract<63:56>(v6886)
  t361 = extract<55:48>(v6886)
  t362 = extract<47:40>(v6886)
  t363 = extract<39:32>(v6886)
  t364 = extract<31:24>(v6886)
  t365 = extract<23:16>(v6886)
  t366 = extract<15:8>(v6886)
  t367 = extract<63:56>(v7625)
  t368 = extract<55:48>(v7625)
  t369 = extract<47:40>(v7625)
  t370 = extract<39:32>(v7625)
  t371 = extract<31:24>(v7625)
  t372 = extract<23:16>(v7625)
  t373 = extract<15:8>(v7625)
  t374 = extract<63:56>(v7270)
  t375 = extract<55:48>(v7270)
  t376 = extract<47:40>(v7270)
  t377 = extract<39:32>(v7270)
  t378 = extract<31:24>(v7270)
  t379 = extract<23:16>(v7270)
  t380 = extract<15:8>(v7270)
  t381 = (v7367 + extract<31:0>(v7407))
  t382 = -(v7651)
  t383 = (v7660 & 0x1ffffff)
  t384 = (extract<31:0>(v7683) & extract<31:0>(v7407))
  t385 = (v7685 | extract<31:0>(v7649))
  t386 = (v7693 + v7504)
  t387 = (v7712 - v7701)
  t388 = extract<63:56>(v7959)
  t389 = extract<55:48>(v7959)
  t390 = extract<47:40>(v7959)
  t391 = extract<39:32>(v7959)
  t392 = extract<31:24>(v7959)
  t393 = extract<23:16>(v7959)
  t394 = extract<15:8>(v7959)
  t395 = extract<63:56>(v8022)
  t396 = extract<55:48>(v8022)
  t397 = extract<47:40>(v8022)
  t398 = extract<39:32>(v8022)
  t399 = extract<31:24>(v8022)
  t400 = extract<23:16>(v8022)
  t401 = extract<15:8>(v8022)
  t402 = extract<63:56>(v8053)
  t403 = extract<55:48>(v8053)
  t404 = extract<47:40>(v8053)
  t405 = extract<39:32>(v8053)
  t406 = extract<31:24>(v8053)
  t407 = extract<23:16>(v8053)
  t408 = extract<15:8>(v8053)
  t409 = extract<63:56>(v8157)
  t410 = extract<55:48>(v8157)
  t411 = extract<47:40>(v8157)
  t412 = extract<39:32>(v8157)
  t413 = extract<31:24>(v8157)
  t414 = extract<23:16>(v8157)
  t415 = extract<15:8>(v8157)
  t416 = extract<63:56>(v8301)
  t417 = extract<55:48>(v8301)
  t418 = extract<47:40>(v8301)
  t419 = extract<39:32>(v8301)
  t420 = extract<31:24>(v8301)
  t421 = extract<23:16>(v8301)
  t422 = extract<15:8>(v8301)
  t423 = extract<63:56>(v8366)
  t424 = extract<55:48>(v8366)
  t425 = extract<47:40>(v8366)
  t426 = extract<39:32>(v8366)
  t427 = extract<31:24>(v8366)
  t428 = extract<23:16>(v8366)
  t429 = extract<15:8>(v8366)
  t430 = extract<7:0>(v8539)
  t431 = (0x2 * extract<7:0>(v8539))
  t432 = (0x3 * extract<7:0>(v8539))
  t433 = (0x4 * extract<7:0>(v8539))
  t434 = (0x5 * extract<7:0>(v8539))
  t435 = (0x6 * extract<7:0>(v8539))
  t436 = (0x7 * extract<7:0>(v8539))
  t437 = (0x8 * extract<7:0>(v8539))
  t438 = (0x9 * extract<7:0>(v8539))
  t439 = (0xa * extract<7:0>(v8539))
  t440 = (0xb * extract<7:0>(v8539))
  t441 = (0xc * extract<7:0>(v8539))
  t442 = (0xd * extract<7:0>(v8539))
  t443 = (0xe * extract<7:0>(v8539))
  t444 = (0xf * extract<7:0>(v8539))
  t445 = (0x10 * extract<7:0>(v8539))
  t446 = (0x11 * extract<7:0>(v8539))
  t447 = (0x12 * extract<7:0>(v8539))
  t448 = (0x13 * extract<7:0>(v8539))
  t449 = (0x14 * extract<7:0>(v8539))
  t450 = (0x15 * extract<7:0>(v8539))
  t451 = (0x16 * extract<7:0>(v8539))
  t452 = (0x17 * extract<7:0>(v8539))
  t453 = (0x18 * extract<7:0>(v8539))
  t454 = (0x19 * extract<7:0>(v8539))
  t455 = (0x1a * extract<7:0>(v8539))
  t456 = (0x1b * extract<7:0>(v8539))
  t457 = (0x1c * extract<7:0>(v8539))
  t458 = (0x1d * extract<7:0>(v8539))
  t459 = (0x1e * extract<7:0>(v8539))
  t460 = (0x1f * extract<7:0>(v8539))
  t461 = (0x20 * extract<7:0>(v8539))
  t462 = (0x21 * extract<7:0>(v8539))
  t463 = (0x22 * extract<7:0>(v8539))
  t464 = (0x23 * extract<7:0>(v8539))
  t465 = (0x24 * extract<7:0>(v8539))
  t466 = (0x25 * extract<7:0>(v8539))
  t467 = (0x26 * extract<7:0>(v8539))
  t468 = (0x27 * extract<7:0>(v8539))
  t469 = (0x28 * extract<7:0>(v8539))
  t470 = (0x29 * extract<7:0>(v8539))
  t471 = (0x2a * extract<7:0>(v8539))
  t472 = (0x2b * extract<7:0>(v8539))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f8fe91: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14295b202: mov rbp, rsp
    rbp = v2783;

    // 0x14295b210: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14295b21d: mov r8, r13
    r8 = v2816;

    // 0x14295b231: mov r9, rsi
    r9 = v2833;

    // 0x14295b238: add r9, rdi
    r9 = v2829;

    // 0x14295b245: mov r11, r13
    r11 = v2816;

    // 0x14295b256: mov rcx, r10
    rcx = v2872;

    // 0x14295b25d: add rcx, r9
    rcx = v2846;

    // 0x14295b2af: mov r8, rax
    r8 = v2900;

    // 0x14295b2bd: mov r11, r13
    r11 = v2816;

    // 0x14295b354: mov r8, qword ptr [rbp - 0x30]
    r8 = v2673;

    // 0x14295b358: mov r11, qword ptr [r8 + 0x1a0]
    r11 = v2744;

    // 0x14295b3c0: mov rsi, rcx
    rsi = v3451;

    // 0x14295b3eb: mov r10, rcx
    r10 = v3502;

    // 0x14295b3ff: mov rdx, r13
    rdx = v2816;

    // 0x14295b402: xor rdx, rax
    rdx = v3517;

    // 0x14295b409: mov rcx, rdx
    rcx = v3528;

    // 0x14295b410: mov rdi, rdx
    rdi = v3528;

    // 0x14295b41d: mov r9, rdi
    r9 = v3557;

    // 0x14295b42a: mov r8, r13
    r8 = v2816;

    // 0x14295b42d: xor r8, rdi
    r8 = v3566;

    // 0x14295b434: mov rcx, r8
    rcx = v3577;

    // 0x14295b43b: mov rdx, r8
    rdx = v3577;

    // 0x14295b45d: mov rdi, r13
    rdi = v2816;

    // 0x14295b460: xor rdi, rax
    rdi = v3628;

    // 0x14295b467: mov rcx, rdi
    rcx = v3639;

    // 0x14295b46e: mov r8, rdi
    r8 = v3639;

    // 0x14295b48f: mov rbx, r9
    rbx = v3606;

    // 0x14295b4a3: or r10, rsi
    r10 = v3453;

    // 0x14295b4a6: mov r12, rsi
    r12 = v3453;

    // 0x14295b4b4: mov rax, r9
    rax = v3737;

    // 0x14295b4ba: imul rax, r10
    rax = v3741;

    // 0x14295b4d4: mov rdi, r13
    rdi = v2816;

    // 0x14295b4d7: xor rdi, rdx
    rdi = v3780;

    // 0x14295b4de: mov rcx, rdi
    rcx = v3791;

    // 0x14295b4e5: mov r8, rdi
    r8 = v3791;

    // 0x14295b510: mov rbx, rcx
    rbx = v3852;

    // 0x14295b53e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x14295b542: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x14295b549: mov rax, r9
    rax = v3737;

    // 0x14295b54f: mov rcx, rax
    rcx = v3906;

    // 0x14295b562: imul rdi, r10
    rdi = v3926;

    // 0x14295b594: imul rcx, r10
    rcx = v3995;

    // 0x14295b5c8: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4051;

    // 0x14295b5d3: mov rdi, rsi
    rdi = v3900;

    // 0x14295b5d6: mov rsi, qword ptr [rsi + 0xa8]
    rsi = v2315;

    // 0x14295b5f4: xor r14, qword ptr [rdi + 0x150]
    r14 = t1;

    // 0x14295b615: sub rcx, r14
    rcx = t2;

    // 0x14295b61c: mov rdi, qword ptr [rdi + 8]
    rdi = v2048;

    // 0x14295b620: add rdi, rcx
    rdi = t3;

    // 0x14295b627: imul rax, r12
    rax = v4104;

    // 0x14295b64f: mov r9, rdi
    r9 = v4226;

    // 0x14295b67c: imul rdi, r9
    rdi = v4268;

    // 0x14295b6b9: mov rbx, r13
    rbx = v2816;

    // 0x14295b6bf: mov r14, r13
    r14 = v2816;

    // 0x14295b6cd: mov rax, r13
    rax = v2816;

    // 0x14295b6f2: mov r15, rdi
    r15 = v4426;

    // 0x14295b702: mov r12, rcx
    r12 = v4447;

    // 0x14295b70b: imul r10, qword ptr [rbp - 0x10]
    r10 = v4343;

    // 0x14295b71b: add r15, rsi
    r15 = v4472;

    // 0x14295b722: add r12, r15
    r12 = v4483;

    // 0x14295b762: mov rdi, r14
    rdi = v4515;

    // 0x14295b7e6: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x14295b7ea: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14295b7f4: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14295b80a: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x14295b815: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14295b820: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x14295b82e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14295b83c: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14295b84a: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14295b858: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14295b866: mov r13, qword ptr [rax + 0x198]
    r13 = v2729;

    // 0x14295b86d: mov rax, qword ptr [rbp - 0x98]
    rax = v3402;

    // 0x14295b874: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3749;

    // 0x14295b88d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3957;

    // 0x14295b8db: mov rax, rcx
    rax = v5054;

    // 0x14295b8fb: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5100;

    // 0x14295b914: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2816;

    // 0x14295b918: xor rdx, rax
    rdx = v5141;

    // 0x14295b91f: mov rcx, rdx
    rcx = v5152;

    // 0x14295b926: mov rdi, rdx
    rdi = v5152;

    // 0x14295b93b: mov r10, rdi
    r10 = v5192;

    // 0x14295b94f: mov r9, rsi
    r9 = v5010;

    // 0x14295b952: xor rsi, rax
    rsi = v5212;

    // 0x14295b959: mov rcx, rsi
    rcx = v5223;

    // 0x14295b960: mov rdx, rsi
    rdx = v5223;

    // 0x14295b967: shr rdx, cl
    rdx = v5238;

    // 0x14295b977: mov r8, r9
    r8 = v5214;

    // 0x14295b97a: xor r8, rdi
    r8 = v5259;

    // 0x14295b981: mov rcx, r8
    rcx = v5270;

    // 0x14295b988: mov rsi, r8
    rsi = v5270;

    // 0x14295b9aa: mov rdi, r9
    rdi = v5214;

    // 0x14295b9ad: xor rdi, rax
    rdi = v5321;

    // 0x14295b9b4: mov rcx, rdi
    rcx = v5332;

    // 0x14295b9bb: mov r8, rdi
    r8 = v5332;

    // 0x14295b9f0: mov rdi, rax
    rdi = v5401;

    // 0x14295ba0c: mov r14, r11
    r14 = v3323;

    // 0x14295ba1a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3472;

    // 0x14295ba2e: sub rsi, r8
    rsi = v5472;

    // 0x14295ba31: imul rsi, rax
    rsi = v5474;

    // 0x14295ba35: mov rax, rcx
    rax = v5363;

    // 0x14295ba48: mov r11, r9
    r11 = v5214;

    // 0x14295ba52: xor r9, rdi
    r9 = v5497;

    // 0x14295ba59: mov rcx, r9
    rcx = v5519;

    // 0x14295ba60: mov r10, r9
    r10 = v5519;

    // 0x14295ba8f: mov r10, rax
    r10 = v5600;

    // 0x14295ba9c: mov rdi, r11
    rdi = v5499;

    // 0x14295ba9f: xor rdi, rax
    rdi = v5604;

    // 0x14295baa6: mov rcx, rdi
    rcx = v5615;

    // 0x14295baad: mov r9, rdi
    r9 = v5615;

    // 0x14295bacb: add rsi, r8
    rsi = v5482;

    // 0x14295bae2: add rdi, rsi
    rdi = v5682;

    // 0x14295baef: mov rax, r13
    rax = v4972;

    // 0x14295baf9: mov rcx, rax
    rcx = v5731;

    // 0x14295bb00: mov rdx, rax
    rdx = v5731;

    // 0x14295bb17: mov r9, r13
    r9 = v4972;

    // 0x14295bb21: mov rcx, r9
    rcx = v5778;

    // 0x14295bb28: mov rax, r9
    rax = v5778;

    // 0x14295bb4a: mov r8, r13
    r8 = v4972;

    // 0x14295bb54: mov rcx, r8
    rcx = v5840;

    // 0x14295bb5b: mov r9, r8
    r9 = v5840;

    // 0x14295bb72: mov rdx, rcx
    rdx = v5871;

    // 0x14295bb9a: mov r11, qword ptr [rbp - 0x38]
    r11 = v3453;

    // 0x14295bbbb: imul r15, rcx
    r15 = v5942;

    // 0x14295bbbf: mov rcx, rdx
    rcx = v5878;

    // 0x14295bbd2: mov r9, r13
    r9 = v4972;

    // 0x14295bbe3: mov rcx, r9
    rcx = v6000;

    // 0x14295bbea: mov r10, r9
    r10 = v6000;

    // 0x14295bc2c: mov rcx, r13
    rcx = v6092;

    // 0x14295bc33: mov r8, r13
    r8 = v6092;

    // 0x14295bc5c: mov r12, qword ptr [rbp - 0x48]
    r12 = v4894;

    // 0x14295bc60: mov r10, r12
    r10 = v6166;

    // 0x14295bc63: xor r10, rax
    r10 = t4;

    // 0x14295bc66: imul r10, rax
    r10 = t5;

    // 0x14295bc6a: mov rcx, r10
    rcx = v6177;

    // 0x14295bc6d: shr rcx, 0x3c
    rcx = t6;

    // 0x14295bc71: mov r9, r10
    r9 = v6177;

    // 0x14295bc74: shr r9, 0x20
    r9 = t7;

    // 0x14295bc78: shr r9, cl
    r9 = t8;

    // 0x14295bc88: xor r9, r10
    r9 = t9;

    // 0x14295bc8b: imul r9, rax
    r9 = t10;

    // 0x14295bc99: mov r8, r12
    r8 = v6166;

    // 0x14295bc9c: xor r8, rax
    r8 = t11;

    // 0x14295bc9f: imul r8, rax
    r8 = t12;

    // 0x14295bca3: mov rcx, r8
    rcx = v6238;

    // 0x14295bca6: shr rcx, 0x3c
    rcx = t13;

    // 0x14295bcaa: mov r13, r8
    r13 = v6238;

    // 0x14295bcad: shr r13, 0x20
    r13 = t14;

    // 0x14295bcb1: shr r13, cl
    r13 = t15;

    // 0x14295bcb4: xor r13, r8
    r13 = t16;

    // 0x14295bcb7: imul r13, rax
    r13 = t17;

    // 0x14295bcbb: xor r9, r13
    r9 = t18;

    // 0x14295bcc8: xor rax, r9
    rax = t19;

    // 0x14295bcd5: mov r10, r12
    r10 = v6166;

    // 0x14295bcd8: xor r10, r9
    r10 = t20;

    // 0x14295bcdb: imul r10, r9
    r10 = t21;

    // 0x14295bcdf: mov rcx, r10
    rcx = v6305;

    // 0x14295bce2: shr rcx, 0x3c
    rcx = t22;

    // 0x14295bce6: mov r8, r10
    r8 = v6305;

    // 0x14295bce9: shr r8, 0x20
    r8 = t23;

    // 0x14295bced: shr r8, cl
    r8 = t24;

    // 0x14295bcf0: xor r8, r10
    r8 = t25;

    // 0x14295bcf3: imul r8, r9
    r8 = t26;

    // 0x14295bcf7: xor r8, r13
    r8 = t27;

    // 0x14295bd04: mov r10, r12
    r10 = v6166;

    // 0x14295bd07: xor r10, r9
    r10 = t28;

    // 0x14295bd0a: imul r10, r9
    r10 = t29;

    // 0x14295bd0e: mov rcx, r10
    rcx = v6363;

    // 0x14295bd11: shr rcx, 0x3c
    rcx = t30;

    // 0x14295bd15: mov r11, r10
    r11 = v6363;

    // 0x14295bd18: shr r11, 0x20
    r11 = t31;

    // 0x14295bd1c: shr r11, cl
    r11 = t32;

    // 0x14295bd29: xor rcx, r8
    rcx = t33;

    // 0x14295bd2c: or rcx, rax
    rcx = t34;

    // 0x14295bd2f: xor r11, r10
    r11 = t35;

    // 0x14295bd32: imul r11, r9
    r11 = t36;

    // 0x14295bd36: xor r11, r13
    r11 = t37;

    // 0x14295bd43: xor r8, r11
    r8 = t38;

    // 0x14295bd4a: mov r11, rsi
    r11 = v6123;

    // 0x14295bd4d: mov r9, qword ptr [rbp - 0x18]
    r9 = v4226;

    // 0x14295bd54: mov rsi, r14
    rsi = v5435;

    // 0x14295bd5a: lea rax, [r15 + rdx]
    rax = v5963;

    // 0x14295bd76: imul r14, r10
    r14 = v6466;

    // 0x14295bd7a: or r8, rcx
    r8 = t39;

    // 0x14295bd82: sete cl
    rcx = t40;

    // 0x14295bd85: and ecx, r9d
    rcx = t41;

    // 0x14295bd88: mov rbx, rcx
    rbx = v6503;

    // 0x14295bd95: xor r12, r8
    r12 = t42;

    // 0x14295bd98: imul r12, r8
    r12 = t43;

    // 0x14295bd9c: mov rcx, r12
    rcx = v6521;

    // 0x14295bd9f: shr rcx, 0x3c
    rcx = t44;

    // 0x14295bda3: mov r9, r12
    r9 = v6521;

    // 0x14295bda6: shr r9, 0x20
    r9 = t45;

    // 0x14295bdaa: shr r9, cl
    r9 = t46;

    // 0x14295bdad: xor r9, r12
    r9 = t47;

    // 0x14295bdb0: imul r9, r8
    r9 = t48;

    // 0x14295bdb4: xor r9, r13
    r9 = t49;

    // 0x14295bdbe: mov rcx, r9
    rcx = v6561;

    // 0x14295bdc1: sub rcx, rdi
    rcx = t50;

    // 0x14295bdc4: sub rcx, r15
    rcx = t51;

    // 0x14295bdc7: sub rcx, rdx
    rcx = v6589;

    // 0x14295bdca: sub rcx, r14
    rcx = t52;

    // 0x14295bdd7: add rdx, rcx
    rdx = t53;

    // 0x14295bdf1: imul rdx, rbx
    rdx = t54;

    // 0x14295bdf5: mov r13, rbx
    r13 = v6510;

    // 0x14295bdf8: add rcx, rdx
    rcx = t55;

    // 0x14295be07: mov r14, qword ptr [rbp - 0x28]
    r14 = v4995;

    // 0x14295be0b: mov rax, r14
    rax = v6689;

    // 0x14295be1d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4130;

    // 0x14295be25: add rdx, qword ptr [rbp - 0x70]
    rdx = v4112;

    // 0x14295be29: mov r9, qword ptr [rbp - 0x68]
    r9 = v4151;

    // 0x14295be2d: add rax, r9
    rax = v6718;

    // 0x14295be30: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5454;

    // 0x14295be34: imul rax, rdi
    rax = v6720;

    // 0x14295be38: mov r15, r11
    r15 = v6439;

    // 0x14295be3b: mov rsi, r11
    rsi = v6439;

    // 0x14295be3e: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5950;

    // 0x14295be45: or rsi, rbx
    rsi = v6738;

    // 0x14295be4c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5646;

    // 0x14295be50: mov rcx, r10
    rcx = v6758;

    // 0x14295be53: or rcx, rsi
    rcx = v6740;

    // 0x14295be56: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4172;

    // 0x14295be5a: sub rsi, rax
    rsi = t56;

    // 0x14295be5d: imul rsi, rcx
    rsi = v6771;

    // 0x14295be64: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4881;

    // 0x14295be6b: imul r8, rcx
    r8 = t57;

    // 0x14295be6f: add rcx, r9
    rcx = t58;

    // 0x14295be72: add r8, r9
    r8 = t59;

    // 0x14295be75: add rdx, rax
    rdx = t60;

    // 0x14295be78: sub rcx, rax
    rcx = t61;

    // 0x14295be7b: sub r8, rax
    r8 = t62;

    // 0x14295be7e: add rdx, rsi
    rdx = t63;

    // 0x14295be81: sub rcx, rsi
    rcx = t64;

    // 0x14295be84: sub r8, rsi
    r8 = t65;

    // 0x14295be87: mov r12, qword ptr [rbp - 0x38]
    r12 = v6474;

    // 0x14295be8b: imul rcx, r12
    rcx = v6844;

    // 0x14295be8f: add rdx, rcx
    rdx = t66;

    // 0x14295be92: sub r8, rcx
    r8 = t67;

    // 0x14295be95: imul r8, r13
    r8 = t68;

    // 0x14295be99: add r8, rdx
    r8 = t69;

    // 0x14295be9c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3852;

    // 0x14295bea0: mov rax, rdx
    rax = v6894;

    // 0x14295bea3: mov r9, qword ptr [rbp - 0x90]
    r9 = v4855;

    // 0x14295beca: add rax, r9
    rax = v6898;

    // 0x14295becd: mov r11, qword ptr [rbp - 0x100]
    r11 = v4946;

    // 0x14295bed4: sub r11, r9
    r11 = t70;

    // 0x14295bed7: add r11, rcx
    r11 = v6926;

    // 0x14295beda: imul r11, rdi
    r11 = v6934;

    // 0x14295bede: add rax, r11
    rax = t71;

    // 0x14295bee1: sub rcx, r11
    rcx = t72;

    // 0x14295bee4: imul r9, rsi
    r9 = t73;

    // 0x14295bee8: mov rdi, r15
    rdi = v6734;

    // 0x14295beeb: or rdi, r10
    rdi = v6758;

    // 0x14295bef2: mov rsi, rbx
    rsi = v6738;

    // 0x14295bef8: or rsi, rdi
    rsi = v6988;

    // 0x14295beff: imul rsi, rcx
    rsi = v6954;

    // 0x14295bf03: add r9, rcx
    r9 = t74;

    // 0x14295bf06: add rax, rsi
    rax = t75;

    // 0x14295bf09: mov rcx, r9
    rcx = v7017;

    // 0x14295bf0c: sub rcx, rsi
    rcx = t76;

    // 0x14295bf0f: mov r12, r13
    r12 = v6653;

    // 0x14295bf16: imul rcx, r13
    rcx = t77;

    // 0x14295bf1a: add rcx, rax
    rcx = t78;

    // 0x14295bf24: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6063;

    // 0x14295bf42: mov sil, byte ptr [rbp - 0x80]
    rsi = t79;

    // 0x14295bf46: or sil, r11b
    rsi = t80;

    // 0x14295bf51: mov rcx, r11
    rcx = v7110;

    // 0x14295bf54: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3502;

    // 0x14295bf5b: or rcx, rdi
    rcx = v7130;

    // 0x14295bf5e: mov r10, rcx
    r10 = v7132;

    // 0x14295bf6f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5582;

    // 0x14295bfa7: or edx, r12d
    rdx = t41;

    // 0x14295bfbb: mov rax, qword ptr [rbp - 0x128]
    rax = v4081;

    // 0x14295bfc6: imul r15, rdx
    r15 = t81;

    // 0x14295bfca: add r15, rax
    r15 = t82;

    // 0x14295bfcd: mov r11, r14
    r11 = v6689;

    // 0x14295bfd3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4894;

    // 0x14295bfd7: or eax, edx
    rax = t83;

    // 0x14295bfd9: lea r10d, [r14 + rdx]
    r10 = t84;

    // 0x14295bfdd: mov ecx, r10d
    rcx = t84;

    // 0x14295bfe3: mov esi, edx
    rsi = t85;

    // 0x14295bfea: and esi, eax
    rsi = t86;

    // 0x14295bfec: and ecx, eax
    rcx = t87;

    // 0x14295bff1: mov r13, rdx
    r13 = v7282;

    // 0x14295bff4: mov r12, rdx
    r12 = v7282;

    // 0x14295bff7: shr r13, 0x19
    r13 = t88;

    // 0x14295bffb: mov ebx, r13d
    rbx = t89;

    // 0x14295bffe: and ebx, eax
    rbx = t90;

    // 0x14295c00a: lea edi, [r14 + r13]
    rdi = t91;

    // 0x14295c00e: or r13d, r14d
    r13 = t92;

    // 0x14295c01d: seta sil
    rsi = t93;

    // 0x14295c021: add edi, edx
    rdi = t91;

    // 0x14295c023: mov ecx, edi
    rcx = t91;

    // 0x14295c025: and ecx, r9d
    rcx = t94;

    // 0x14295c02b: sub edi, esi
    rdi = t95;

    // 0x14295c02d: and r9d, edi
    r9 = t96;

    // 0x14295c030: shl rdi, 0x19
    rdi = t97;

    // 0x14295c034: or r10, rdi
    r10 = v7452;

    // 0x14295c03f: shr r12, 0x32
    r12 = t98;

    // 0x14295c04a: or edi, r12d
    rdi = t99;

    // 0x14295c05e: mov r12, qword ptr [rbp - 0x138]
    r12 = v4296;

    // 0x14295c065: mov r11, qword ptr [rbp - 0x110]
    r11 = v5122;

    // 0x14295c088: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x14295c08c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6655;

    // 0x14295c097: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7060;

    // 0x14295c0a9: seta al
    rax = t100;

    // 0x14295c0ac: add r13d, esi
    r13 = t101;

    // 0x14295c0af: neg r13d
    r13 = t102;

    // 0x14295c0bb: sete cl
    rcx = t103;

    // 0x14295c0be: and ecx, esi
    rcx = t104;

    // 0x14295c0c0: or ecx, eax
    rcx = t105;

    // 0x14295c0c2: add ecx, edi
    rcx = t106;

    // 0x14295c0c4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7466;

    // 0x14295c0c8: add edx, dword ptr [rbp - 0x48]
    rdx = t107;

    // 0x14295c0cb: add edx, ebx
    rdx = t107;

    // 0x14295c0cd: sub edx, ecx
    rdx = t108;

    // 0x14295c0d9: and r10, rax
    r10 = t109;

    // 0x14295c0dc: shl rdx, 0x32
    rdx = t110;

    // 0x14295c0e0: or r10, rdx
    r10 = t111;

    // 0x14295c0e3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5950;

    // 0x14295c0ea: or rsi, qword ptr [rbp - 0xb0]
    rsi = v7761;

    // 0x14295c0f1: or rsi, qword ptr [rbp - 0x60]
    rsi = v7763;

    // 0x14295c0f5: or rsi, qword ptr [rbp - 0x68]
    rsi = v7770;

    // 0x14295c0f9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2816;

    // 0x14295c0fd: mov rax, qword ptr [rbp - 0x98]
    rax = v3402;

    // 0x14295c10b: mov r13, rsi
    r13 = v7777;

    // 0x14295c10e: imul rsi, rcx
    rsi = v7788;

    // 0x14295c112: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5054;

    // 0x14295c11f: mov r8, qword ptr [rbp - 0x38]
    r8 = v6474;

    // 0x14295c123: imul rdi, r8
    rdi = v7823;

    // 0x14295c140: add rbx, rdx
    rbx = v7843;

    // 0x14295c143: imul rbx, qword ptr [rbp - 0x20]
    rbx = v7845;

    // 0x14295c158: mov r11, qword ptr [rbp - 0x40]
    r11 = v5646;

    // 0x14295c160: sub rdx, r14
    rdx = v7857;

    // 0x14295c170: mov r9, qword ptr [rbp - 0x70]
    r9 = v6740;

    // 0x14295c174: imul r15, r9
    r15 = v7891;

    // 0x14295c188: imul r12, r8
    r12 = v7915;

    // 0x14295c18c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6653;

    // 0x14295c190: or r8, rcx
    r8 = t112;

    // 0x14295c193: mov rax, r13
    rax = v7807;

    // 0x14295c196: or rax, r8
    rax = t113;

    // 0x14295c199: mov r13, qword ptr [rbp - 0x140]
    r13 = v4907;

    // 0x14295c1a0: sub r13, r10
    r13 = t114;

    // 0x14295c1a3: imul r13, rax
    r13 = t115;

    // 0x14295c1a7: add r13, r10
    r13 = t116;

    // 0x14295c1aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x14295c1b5: mov r13, rsi
    r13 = v7809;

    // 0x14295c1b8: mov rax, qword ptr [rbp - 0x98]
    rax = v3402;

    // 0x14295c1c2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7788;

    // 0x14295c1c9: add rax, rdi
    rax = v7833;

    // 0x14295c1cf: imul rsi, rcx
    rsi = t117;

    // 0x14295c1d3: add rsi, rax
    rsi = t118;

    // 0x14295c1e7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4920;

    // 0x14295c1ee: imul rax, rsi
    rax = t119;

    // 0x14295c1f2: imul rax, qword ptr [rbp - 0x88]
    rax = t120;

    // 0x14295c1fa: add rax, rsi
    rax = t121;

    // 0x14295c204: mov r13, r10
    r13 = v7967;

    // 0x14295c207: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7132;

    // 0x14295c20b: or rcx, r11
    rcx = v7875;

    // 0x14295c20e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4933;

    // 0x14295c215: mov rax, qword ptr [rbp - 0x150]
    rax = v4978;

    // 0x14295c21c: sub rsi, rax
    rsi = v8083;

    // 0x14295c223: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4972;

    // 0x14295c22a: sub rdi, rax
    rdi = v8099;

    // 0x14295c22d: sub rdi, rcx
    rdi = v8101;

    // 0x14295c230: imul rdi, r9
    rdi = v8109;

    // 0x14295c234: add rax, rcx
    rax = v8095;

    // 0x14295c237: sub rsi, rcx
    rsi = v8087;

    // 0x14295c23a: add rax, rdi
    rax = v8117;

    // 0x14295c23d: sub rsi, rdi
    rsi = t122;

    // 0x14295c240: imul rsi, r8
    rsi = t123;

    // 0x14295c244: add rsi, rax
    rsi = t124;

    // 0x14295c24e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3852;

    // 0x14295c252: mov rax, r8
    rax = v8176;

    // 0x14295c255: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4868;

    // 0x14295c27c: add rax, rdi
    rax = v8180;

    // 0x14295c282: mov r11, qword ptr [rbp - 0x120]
    r11 = v5214;

    // 0x14295c289: add r11, rcx
    r11 = v8206;

    // 0x14295c28c: imul r11, qword ptr [rbp - 0x20]
    r11 = v8216;

    // 0x14295c291: mov r10, qword ptr [rbp - 0x168]
    r10 = v4959;

    // 0x14295c298: lea rdi, [rcx + r10]
    rdi = t125;

    // 0x14295c29c: sub rdi, r11
    rdi = t126;

    // 0x14295c29f: imul rdi, qword ptr [rbp - 0x78]
    rdi = v8232;

    // 0x14295c2a7: imul rsi, r10
    rsi = t127;

    // 0x14295c2ab: add rsi, rcx
    rsi = t128;

    // 0x14295c2b1: sub rsi, r11
    rsi = t129;

    // 0x14295c2b4: add rax, rdi
    rax = v8240;

    // 0x14295c2b7: sub rsi, rdi
    rsi = t130;

    // 0x14295c2ba: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6653;

    // 0x14295c2be: imul rsi, rdi
    rsi = t131;

    // 0x14295c2c2: add rsi, rax
    rsi = t132;

    // 0x14295c2cc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5192;

    // 0x14295c2d3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6561;

    // 0x14295c2da: sub rsi, rcx
    rsi = t133;

    // 0x14295c2e7: add rax, rsi
    rax = t134;

    // 0x14295c2f1: mov rsi, rcx
    rsi = v8342;

    // 0x14295c301: imul rax, rdi
    rax = t135;

    // 0x14295c305: add rcx, rax
    rcx = t136;

    // 0x14295c308: mov rax, r8
    rax = v8176;

    // 0x14295c326: imul rdx, rdi
    rdx = t137;

    // 0x14295c32a: add rax, qword ptr [rbp - 0xb8]
    rax = v3902;

    // 0x14295c334: add rax, r14
    rax = v8421;

    // 0x14295c33d: add rax, rdx
    rax = t138;

    // 0x14295c34a: add rcx, rax
    rcx = t139;

    // 0x14295c34d: add rcx, qword ptr [rbp - 0x10]
    rcx = t140;

    // 0x14295c351: mov r12, r13
    r12 = v8072;

    // 0x14295c35b: pop rbp
    rbp = v2057;

    // 0x140465e02: mov rsp, r12
    rsp = v8479;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6886;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7625;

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
    r9 = v7959;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8022;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8157;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8301;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140465e12: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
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
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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

    // 0x14040784e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f8fea2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f8feb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f8fec5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc9;
    *(uint8_t*)0x7fff001fefe6 = 0x57;
    *(uint8_t*)0x7fff001fefe5 = 0xe0;
    *(uint8_t*)0x7fff001fefe4 = 0x51;
    *(uint8_t*)0x7fff001fefe3 = 0x3b;
    *(uint8_t*)0x7fff001fefe2 = 0x8b;
    *(uint8_t*)0x7fff001fefe1 = 0xbf;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14295b201: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14295b20c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14295b290: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b298: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b2d6: cmp rdi, r9
    *(bytes<0>*)<sym> = v2829;

    // 0x14295b2dc: cmp rax, r9
    *(bytes<0>*)<sym> = v2900;

    // 0x14295b333: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b33c: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b34e: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b362: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b393: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xe8;
    *(uint8_t*)0x7fff001fed9e = 0x8d;
    *(uint8_t*)0x7fff001fed9d = 0x41;
    *(uint8_t*)0x7fff001fed9c = 0x16;
    *(uint8_t*)0x7fff001fed9b = 0xe2;
    *(uint8_t*)0x7fff001fed9a = 0x9f;
    *(uint8_t*)0x7fff001fed99 = 0xea;
    *(uint64_t*)0x7fff001fed98 = v3402;

    // 0x14295b3a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37942d32a46536d1;

    // 0x14295b3ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0x37942d32a46536d2;

    // 0x14295b3cf: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaaa378485003f80c;

    // 0x14295b3d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3472;

    // 0x14295b3e5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaaa378485003f80b;

    // 0x14295b3ee: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3502;

    // 0x14295b492: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3606;

    // 0x14295b4a9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3453;

    // 0x14295b4be: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3749;

    // 0x14295b503: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc61cb50eb0dd4594;

    // 0x14295b513: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3852;

    // 0x14295b569: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3902;

    // 0x14295b573: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3957;

    // 0x14295b5e0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v4081;

    // 0x14295b5fb: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t225;
    *(uint8_t*)0x7fff001fedc6 = t226;
    *(uint8_t*)0x7fff001fedc5 = t227;
    *(uint8_t*)0x7fff001fedc4 = t228;
    *(uint8_t*)0x7fff001fedc3 = t229;
    *(uint8_t*)0x7fff001fedc2 = t230;
    *(uint8_t*)0x7fff001fedc1 = t231;
    *(uint64_t*)0x7fff001fedc0 = v4112;

    // 0x14295b603: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4130;

    // 0x14295b618: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t232;
    *(uint8_t*)0x7fff001fedce = t233;
    *(uint8_t*)0x7fff001fedcd = t234;
    *(uint8_t*)0x7fff001fedcc = t235;
    *(uint8_t*)0x7fff001fedcb = t236;
    *(uint8_t*)0x7fff001fedca = t237;
    *(uint8_t*)0x7fff001fedc9 = t238;
    *(uint64_t*)0x7fff001fedc8 = v4151;

    // 0x14295b623: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t239;
    *(uint8_t*)0x7fff001fedbe = t240;
    *(uint8_t*)0x7fff001fedbd = t241;
    *(uint8_t*)0x7fff001fedbc = t242;
    *(uint8_t*)0x7fff001fedbb = t243;
    *(uint8_t*)0x7fff001fedba = t244;
    *(uint8_t*)0x7fff001fedb9 = t245;
    *(uint64_t*)0x7fff001fedb8 = v4172;

    // 0x14295b635: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x13e9dc15bfde48b5;

    // 0x14295b648: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x13e9dc15bfde48b6;

    // 0x14295b652: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4226;

    // 0x14295b683: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xbb;
    *(uint8_t*)0x7fff001fecfe = 0xa2;
    *(uint8_t*)0x7fff001fecfd = 0x27;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0xf5;
    *(uint8_t*)0x7fff001fecfa = 0x75;
    *(uint8_t*)0x7fff001fecf9 = 0xc6;
    *(uint64_t*)0x7fff001fecf8 = v4296;

    // 0x14295b6c2: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2816;

    // 0x14295b76c: cmp rsi, r15
    *(bytes<0>*)<sym> = v4472;

    // 0x14295b773: cmp r14, r15
    *(bytes<0>*)<sym> = v4515;

    // 0x14295b786: cmp eax, edx
    *(bytes<0>*)<sym> = 0x2a94539;

    // 0x14295b791: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b7ce: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295b7e4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x2769bdf8;

    // 0x14295b7ed: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0x29;
    *(uint8_t*)0x7fff001fed8d = 0xf4;
    *(uint8_t*)0x7fff001fed8c = 0x62;
    *(uint8_t*)0x7fff001fed8b = 0xe9;
    *(uint8_t*)0x7fff001fed8a = 0x4d;
    *(uint8_t*)0x7fff001fed89 = 0x67;
    *(uint64_t*)0x7fff001fed88 = v4842;

    // 0x14295b7f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t246;
    *(uint8_t*)0x7fff001feda6 = t247;
    *(uint8_t*)0x7fff001feda5 = t248;
    *(uint8_t*)0x7fff001feda4 = t249;
    *(uint8_t*)0x7fff001feda3 = t250;
    *(uint8_t*)0x7fff001feda2 = t251;
    *(uint8_t*)0x7fff001feda1 = t252;
    *(uint64_t*)0x7fff001feda0 = v4855;

    // 0x14295b803: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v4868;

    // 0x14295b80e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t253;
    *(uint8_t*)0x7fff001fed3e = t254;
    *(uint8_t*)0x7fff001fed3d = t255;
    *(uint8_t*)0x7fff001fed3c = t256;
    *(uint8_t*)0x7fff001fed3b = t257;
    *(uint8_t*)0x7fff001fed3a = t258;
    *(uint8_t*)0x7fff001fed39 = t259;
    *(uint64_t*)0x7fff001fed38 = v4881;

    // 0x14295b81c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t260;
    *(uint8_t*)0x7fff001fedee = t261;
    *(uint8_t*)0x7fff001feded = t262;
    *(uint8_t*)0x7fff001fedec = t263;
    *(uint8_t*)0x7fff001fedeb = t264;
    *(uint8_t*)0x7fff001fedea = t265;
    *(uint8_t*)0x7fff001fede9 = t266;
    *(uint64_t*)0x7fff001fede8 = v4894;

    // 0x14295b827: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t267;
    *(uint8_t*)0x7fff001fecf6 = t268;
    *(uint8_t*)0x7fff001fecf5 = t269;
    *(uint8_t*)0x7fff001fecf4 = t270;
    *(uint8_t*)0x7fff001fecf3 = t271;
    *(uint8_t*)0x7fff001fecf2 = t272;
    *(uint8_t*)0x7fff001fecf1 = t273;
    *(uint64_t*)0x7fff001fecf0 = v4907;

    // 0x14295b835: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t274;
    *(uint8_t*)0x7fff001fecee = t275;
    *(uint8_t*)0x7fff001feced = t276;
    *(uint8_t*)0x7fff001fecec = t277;
    *(uint8_t*)0x7fff001feceb = t278;
    *(uint8_t*)0x7fff001fecea = t279;
    *(uint8_t*)0x7fff001fece9 = t280;
    *(uint64_t*)0x7fff001fece8 = v4920;

    // 0x14295b843: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t281;
    *(uint8_t*)0x7fff001fecde = t282;
    *(uint8_t*)0x7fff001fecdd = t283;
    *(uint8_t*)0x7fff001fecdc = t284;
    *(uint8_t*)0x7fff001fecdb = t285;
    *(uint8_t*)0x7fff001fecda = t286;
    *(uint8_t*)0x7fff001fecd9 = t287;
    *(uint64_t*)0x7fff001fecd8 = v4933;

    // 0x14295b851: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t288;
    *(uint8_t*)0x7fff001fed36 = t289;
    *(uint8_t*)0x7fff001fed35 = t290;
    *(uint8_t*)0x7fff001fed34 = t291;
    *(uint8_t*)0x7fff001fed33 = t292;
    *(uint8_t*)0x7fff001fed32 = t293;
    *(uint8_t*)0x7fff001fed31 = t294;
    *(uint64_t*)0x7fff001fed30 = v4946;

    // 0x14295b85f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t295;
    *(uint8_t*)0x7fff001fecce = t296;
    *(uint8_t*)0x7fff001feccd = t297;
    *(uint8_t*)0x7fff001feccc = t298;
    *(uint8_t*)0x7fff001feccb = t299;
    *(uint8_t*)0x7fff001fecca = t300;
    *(uint8_t*)0x7fff001fecc9 = t301;
    *(uint64_t*)0x7fff001fecc8 = v4959;

    // 0x14295b87c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4978;

    // 0x14295b895: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4995;

    // 0x14295b8ca: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xb9;
    *(uint8_t*)0x7fff001fed1e = 0xda;
    *(uint8_t*)0x7fff001fed1d = 0x6f;
    *(uint8_t*)0x7fff001fed1c = 0x7e;
    *(uint8_t*)0x7fff001fed1b = 0x2;
    *(uint8_t*)0x7fff001fed1a = 0xa9;
    *(uint8_t*)0x7fff001fed19 = 0x45;
    *(uint64_t*)0x7fff001fed18 = v5054;

    // 0x14295b903: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xb9;
    *(uint8_t*)0x7fff001fed26 = 0xda;
    *(uint8_t*)0x7fff001fed25 = 0x6f;
    *(uint8_t*)0x7fff001fed24 = 0x7e;
    *(uint8_t*)0x7fff001fed23 = 0x2;
    *(uint8_t*)0x7fff001fed22 = 0xa9;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v5122;

    // 0x14295b93e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x3c;
    *(uint8_t*)0x7fff001fed06 = 0x2b;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0xe7;
    *(uint8_t*)0x7fff001fed03 = 0x68;
    *(uint8_t*)0x7fff001fed02 = 0x28;
    *(uint8_t*)0x7fff001fed01 = 0xaa;
    *(uint64_t*)0x7fff001fed00 = v5192;

    // 0x14295b9d2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0x19;
    *(uint8_t*)0x7fff001fed55 = 0x21;
    *(uint8_t*)0x7fff001fed54 = 0x43;
    *(uint8_t*)0x7fff001fed53 = 0x34;
    *(uint8_t*)0x7fff001fed52 = 0xb9;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v5363;

    // 0x14295b9f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x6b;
    *(uint8_t*)0x7fff001fed4e = 0x9f;
    *(uint8_t*)0x7fff001fed4d = 0xf1;
    *(uint8_t*)0x7fff001fed4c = 0x4;
    *(uint8_t*)0x7fff001fed4b = 0x2f;
    *(uint8_t*)0x7fff001fed4a = 0x9e;
    *(uint8_t*)0x7fff001fed49 = 0x36;
    *(uint64_t*)0x7fff001fed48 = v5401;

    // 0x14295ba14: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xcc;

    // 0x14295ba20: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5454;

    // 0x14295ba4b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5214;

    // 0x14295ba85: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x30;
    *(uint8_t*)0x7fff001fed5e = 0xbc;
    *(uint8_t*)0x7fff001fed5d = 0xc8;
    *(uint8_t*)0x7fff001fed5c = 0x85;
    *(uint8_t*)0x7fff001fed5b = 0xf;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v5582;

    // 0x14295babd: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5646;

    // 0x14295bb75: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xaa;
    *(uint8_t*)0x7fff001fed66 = 0xca;
    *(uint8_t*)0x7fff001fed65 = 0x6d;
    *(uint8_t*)0x7fff001fed64 = 0xb5;
    *(uint8_t*)0x7fff001fed63 = 0x2;
    *(uint8_t*)0x7fff001fed62 = 0xd9;
    *(uint8_t*)0x7fff001fed61 = 0xe9;
    *(uint64_t*)0x7fff001fed60 = v5871;

    // 0x14295bb93: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xb6;
    *(uint8_t*)0x7fff001fed6e = 0x65;
    *(uint8_t*)0x7fff001fed6d = 0xb0;
    *(uint8_t*)0x7fff001fed6c = 0x8b;
    *(uint8_t*)0x7fff001fed6b = 0x9;
    *(uint8_t*)0x7fff001fed6a = 0x6;
    *(uint8_t*)0x7fff001fed69 = 0xf4;
    *(uint64_t*)0x7fff001fed68 = v5911;

    // 0x14295bbb4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5950;

    // 0x14295bbd5: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x2c;
    *(uint8_t*)0x7fff001fed2e = 0xe4;
    *(uint8_t*)0x7fff001fed2d = 0x1a;
    *(uint8_t*)0x7fff001fed2c = 0x8e;
    *(uint8_t*)0x7fff001fed2b = 0xe0;
    *(uint8_t*)0x7fff001fed2a = 0x42;
    *(uint8_t*)0x7fff001fed29 = 0x44;
    *(uint64_t*)0x7fff001fed28 = v4972;

    // 0x14295bc10: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xb3;
    *(uint8_t*)0x7fff001fed76 = 0x8e;
    *(uint8_t*)0x7fff001fed75 = 0x47;
    *(uint8_t*)0x7fff001fed74 = 0xea;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1d;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint64_t*)0x7fff001fed70 = v6063;

    // 0x14295bd72: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6474;

    // 0x14295bd85: and ecx, r9d
    *(bytes<0>*)<sym> = t302;

    // 0x14295bdb7: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t303;
    *(uint8_t*)0x7fff001fed46 = t304;
    *(uint8_t*)0x7fff001fed45 = t305;
    *(uint8_t*)0x7fff001fed44 = t306;
    *(uint8_t*)0x7fff001fed43 = t307;
    *(uint8_t*)0x7fff001fed42 = t308;
    *(uint8_t*)0x7fff001fed41 = t309;
    *(uint64_t*)0x7fff001fed40 = v6561;

    // 0x14295bdfb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v6655;

    // 0x14295be48: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6740;

    // 0x14295beee: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6968;

    // 0x14295befb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6995;

    // 0x14295bf12: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t317;
    *(uint8_t*)0x7fff001fee1e = t318;
    *(uint8_t*)0x7fff001fee1d = t319;
    *(uint8_t*)0x7fff001fee1c = t320;
    *(uint8_t*)0x7fff001fee1b = t321;
    *(uint8_t*)0x7fff001fee1a = t322;
    *(uint8_t*)0x7fff001fee19 = t323;
    *(uint64_t*)0x7fff001fee18 = v6653;

    // 0x14295bf1d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t324;
    *(uint8_t*)0x7fff001feda6 = t325;
    *(uint8_t*)0x7fff001feda5 = t326;
    *(uint8_t*)0x7fff001feda4 = t327;
    *(uint8_t*)0x7fff001feda3 = t328;
    *(uint8_t*)0x7fff001feda2 = t329;
    *(uint8_t*)0x7fff001feda1 = t330;
    *(uint64_t*)0x7fff001feda0 = v7060;

    // 0x14295bf4d: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7110;

    // 0x14295bf61: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7132;

    // 0x14295bfaa: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t331;
    *(uint8_t*)0x7fff001fedae = t332;
    *(uint8_t*)0x7fff001fedad = t333;
    *(uint8_t*)0x7fff001fedac = t334;
    *(uint8_t*)0x7fff001fedab = t321;
    *(uint8_t*)0x7fff001fedaa = t322;
    *(uint8_t*)0x7fff001feda9 = t323;
    *(uint64_t*)0x7fff001feda8 = v7240;

    // 0x14295bfd7: or eax, edx
    *(bytes<0>*)<sym> = t335;

    // 0x14295bfd9: lea r10d, [r14 + rdx]
    *(bytes<0>*)<sym> = t335;

    // 0x14295bfe3: mov esi, edx
    *(bytes<0>*)<sym> = t335;

    // 0x14295bfea: and esi, eax
    *(bytes<0>*)<sym> = t336;

    // 0x14295bfec: and ecx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x14295bffb: mov ebx, r13d
    *(bytes<0>*)<sym> = t338;

    // 0x14295bffe: and ebx, eax
    *(bytes<0>*)<sym> = t339;

    // 0x14295c00a: lea edi, [r14 + r13]
    *(bytes<0>*)<sym> = t338;

    // 0x14295c00e: or r13d, r14d
    *(bytes<0>*)<sym> = t338;

    // 0x14295c013: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295c01a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x14295c025: and ecx, r9d
    *(bytes<0>*)<sym> = t341;

    // 0x14295c02b: sub edi, esi
    *(bytes<0>*)<sym> = t342;

    // 0x14295c02d: and r9d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x14295c03b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7466;

    // 0x14295c043: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v7484;

    // 0x14295c04a: or edi, r12d
    *(bytes<0>*)<sym> = t351;

    // 0x14295c04f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295c06c: mov qword ptr [rbx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0xda;
    *(uint8_t*)0x7fff001ff00d = 0x6f;
    *(uint8_t*)0x7fff001ff00c = 0x7e;
    *(uint8_t*)0x7fff001ff00b = 0x2;
    *(uint8_t*)0x7fff001ff00a = 0xa9;
    *(uint8_t*)0x7fff001ff009 = 0x45;
    *(uint64_t*)0x7fff001ff008 = v7533;

    // 0x14295c075: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295c085: cmp r9d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x14295c090: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t353;
    *(uint8_t*)0x7fff001fee46 = t354;
    *(uint8_t*)0x7fff001fee45 = t355;
    *(uint8_t*)0x7fff001fee44 = t356;
    *(uint8_t*)0x7fff001fee43 = t357;
    *(uint8_t*)0x7fff001fee42 = t358;
    *(uint8_t*)0x7fff001fee41 = t359;
    *(uint64_t*)0x7fff001fee40 = v7601;

    // 0x14295c093: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t360;
    *(uint8_t*)0x7fff001fee4e = t361;
    *(uint8_t*)0x7fff001fee4d = t362;
    *(uint8_t*)0x7fff001fee4c = t363;
    *(uint8_t*)0x7fff001fee4b = t364;
    *(uint8_t*)0x7fff001fee4a = t365;
    *(uint8_t*)0x7fff001fee49 = t366;
    *(uint64_t*)0x7fff001fee48 = v6886;

    // 0x14295c09e: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t367;
    *(uint8_t*)0x7fff001fee76 = t368;
    *(uint8_t*)0x7fff001fee75 = t369;
    *(uint8_t*)0x7fff001fee74 = t370;
    *(uint8_t*)0x7fff001fee73 = t371;
    *(uint8_t*)0x7fff001fee72 = t372;
    *(uint8_t*)0x7fff001fee71 = t373;
    *(uint64_t*)0x7fff001fee70 = v7625;

    // 0x14295c0a2: mov qword ptr [rdx + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t374;
    *(uint8_t*)0x7fff001feeee = t375;
    *(uint8_t*)0x7fff001feeed = t376;
    *(uint8_t*)0x7fff001feeec = t377;
    *(uint8_t*)0x7fff001feeeb = t378;
    *(uint8_t*)0x7fff001feeea = t379;
    *(uint8_t*)0x7fff001feee9 = t380;
    *(uint64_t*)0x7fff001feee8 = v7270;

    // 0x14295c0ac: add r13d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x14295c0af: neg r13d
    *(bytes<0>*)<sym> = t382;

    // 0x14295c0b4: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t383;

    // 0x14295c0be: and ecx, esi
    *(bytes<0>*)<sym> = t384;

    // 0x14295c0c0: or ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x14295c0c2: add ecx, edi
    *(bytes<0>*)<sym> = t386;

    // 0x14295c0c8: add edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t351;

    // 0x14295c0cd: sub edx, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x14295c107: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x17;
    *(uint8_t*)0x7fff001fedde = 0x72;
    *(uint8_t*)0x7fff001feddd = 0xbe;
    *(uint8_t*)0x7fff001feddc = 0xe9;
    *(uint8_t*)0x7fff001feddb = 0x1d;
    *(uint8_t*)0x7fff001fedda = 0x60;
    *(uint8_t*)0x7fff001fedd9 = 0x15;
    *(uint64_t*)0x7fff001fedd8 = v7788;

    // 0x14295c1ae: mov qword ptr [r10 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t388;
    *(uint8_t*)0x7fff001fef2e = t389;
    *(uint8_t*)0x7fff001fef2d = t390;
    *(uint8_t*)0x7fff001fef2c = t391;
    *(uint8_t*)0x7fff001fef2b = t392;
    *(uint8_t*)0x7fff001fef2a = t393;
    *(uint8_t*)0x7fff001fef29 = t394;
    *(uint64_t*)0x7fff001fef28 = v7959;

    // 0x14295c1d6: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
    *(uint64_t*)0x7fff001fef30 = v8022;

    // 0x14295c1fd: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t402;
    *(uint8_t*)0x7fff001fef3e = t403;
    *(uint8_t*)0x7fff001fef3d = t404;
    *(uint8_t*)0x7fff001fef3c = t405;
    *(uint8_t*)0x7fff001fef3b = t406;
    *(uint8_t*)0x7fff001fef3a = t407;
    *(uint8_t*)0x7fff001fef39 = t408;
    *(uint64_t*)0x7fff001fef38 = v8053;

    // 0x14295c247: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t409;
    *(uint8_t*)0x7fff001fef46 = t410;
    *(uint8_t*)0x7fff001fef45 = t411;
    *(uint8_t*)0x7fff001fef44 = t412;
    *(uint8_t*)0x7fff001fef43 = t413;
    *(uint8_t*)0x7fff001fef42 = t414;
    *(uint8_t*)0x7fff001fef41 = t415;
    *(uint64_t*)0x7fff001fef40 = v8157;

    // 0x14295c2c5: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v8301;

    // 0x14295c30b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t423;
    *(uint8_t*)0x7fff001fefde = t424;
    *(uint8_t*)0x7fff001fefdd = t425;
    *(uint8_t*)0x7fff001fefdc = t426;
    *(uint8_t*)0x7fff001fefdb = t427;
    *(uint8_t*)0x7fff001fefda = t428;
    *(uint8_t*)0x7fff001fefd9 = t429;
    *(uint64_t*)0x7fff001fefd8 = v8366;

    // 0x140465e05: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140465e0a;

    // 0x140465e12: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140465e16;

    // 0xb9da6f7e02a94539: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t430;
    *(uint8_t*)0xb9da6f7e02a94539 = t430;

    // 0xb9da6f7e02a9453b: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t431;
    *(uint8_t*)0xb9da6f7e02a94539 = t431;

    // 0xb9da6f7e02a9453d: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t432;
    *(uint8_t*)0xb9da6f7e02a94539 = t432;

    // 0xb9da6f7e02a9453f: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t433;
    *(uint8_t*)0xb9da6f7e02a94539 = t433;

    // 0xb9da6f7e02a94541: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t434;
    *(uint8_t*)0xb9da6f7e02a94539 = t434;

    // 0xb9da6f7e02a94543: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t435;
    *(uint8_t*)0xb9da6f7e02a94539 = t435;

    // 0xb9da6f7e02a94545: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t436;
    *(uint8_t*)0xb9da6f7e02a94539 = t436;

    // 0xb9da6f7e02a94547: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t437;
    *(uint8_t*)0xb9da6f7e02a94539 = t437;

    // 0xb9da6f7e02a94549: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t438;
    *(uint8_t*)0xb9da6f7e02a94539 = t438;

    // 0xb9da6f7e02a9454b: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t439;
    *(uint8_t*)0xb9da6f7e02a94539 = t439;

    // 0xb9da6f7e02a9454d: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t440;
    *(uint8_t*)0xb9da6f7e02a94539 = t440;

    // 0xb9da6f7e02a9454f: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t441;
    *(uint8_t*)0xb9da6f7e02a94539 = t441;

    // 0xb9da6f7e02a94551: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t442;
    *(uint8_t*)0xb9da6f7e02a94539 = t442;

    // 0xb9da6f7e02a94553: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t443;
    *(uint8_t*)0xb9da6f7e02a94539 = t443;

    // 0xb9da6f7e02a94555: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t444;
    *(uint8_t*)0xb9da6f7e02a94539 = t444;

    // 0xb9da6f7e02a94557: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t445;
    *(uint8_t*)0xb9da6f7e02a94539 = t445;

    // 0xb9da6f7e02a94559: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t446;
    *(uint8_t*)0xb9da6f7e02a94539 = t446;

    // 0xb9da6f7e02a9455b: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t447;
    *(uint8_t*)0xb9da6f7e02a94539 = t447;

    // 0xb9da6f7e02a9455d: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t448;
    *(uint8_t*)0xb9da6f7e02a94539 = t448;

    // 0xb9da6f7e02a9455f: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t449;
    *(uint8_t*)0xb9da6f7e02a94539 = t449;

    // 0xb9da6f7e02a94561: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t450;
    *(uint8_t*)0xb9da6f7e02a94539 = t450;

    // 0xb9da6f7e02a94563: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t451;
    *(uint8_t*)0xb9da6f7e02a94539 = t451;

    // 0xb9da6f7e02a94565: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t452;
    *(uint8_t*)0xb9da6f7e02a94539 = t452;

    // 0xb9da6f7e02a94567: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t453;
    *(uint8_t*)0xb9da6f7e02a94539 = t453;

    // 0xb9da6f7e02a94569: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t454;
    *(uint8_t*)0xb9da6f7e02a94539 = t454;

    // 0xb9da6f7e02a9456b: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t455;
    *(uint8_t*)0xb9da6f7e02a94539 = t455;

    // 0xb9da6f7e02a9456d: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t456;
    *(uint8_t*)0xb9da6f7e02a94539 = t456;

    // 0xb9da6f7e02a9456f: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t457;
    *(uint8_t*)0xb9da6f7e02a94539 = t457;

    // 0xb9da6f7e02a94571: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t458;
    *(uint8_t*)0xb9da6f7e02a94539 = t458;

    // 0xb9da6f7e02a94573: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t459;
    *(uint8_t*)0xb9da6f7e02a94539 = t459;

    // 0xb9da6f7e02a94575: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t460;
    *(uint8_t*)0xb9da6f7e02a94539 = t460;

    // 0xb9da6f7e02a94577: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t461;
    *(uint8_t*)0xb9da6f7e02a94539 = t461;

    // 0xb9da6f7e02a94579: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t462;
    *(uint8_t*)0xb9da6f7e02a94539 = t462;

    // 0xb9da6f7e02a9457b: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t463;
    *(uint8_t*)0xb9da6f7e02a94539 = t463;

    // 0xb9da6f7e02a9457d: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t464;
    *(uint8_t*)0xb9da6f7e02a94539 = t464;

    // 0xb9da6f7e02a9457f: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t465;
    *(uint8_t*)0xb9da6f7e02a94539 = t465;

    // 0xb9da6f7e02a94581: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t466;
    *(uint8_t*)0xb9da6f7e02a94539 = t466;

    // 0xb9da6f7e02a94583: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t467;
    *(uint8_t*)0xb9da6f7e02a94539 = t467;

    // 0xb9da6f7e02a94585: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t468;
    *(uint8_t*)0xb9da6f7e02a94539 = t468;

    // 0xb9da6f7e02a94587: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t469;
    *(uint8_t*)0xb9da6f7e02a94539 = t469;

    // 0xb9da6f7e02a94589: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t470;
    *(uint8_t*)0xb9da6f7e02a94539 = t470;

    // 0xb9da6f7e02a9458b: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t471;
    *(uint8_t*)0xb9da6f7e02a94539 = t471;

    // 0xb9da6f7e02a9458d: add byte ptr [rax], al
    *(uint8_t*)0xb9da6f7e02a94539 = t472;
    *(uint8_t*)0xb9da6f7e02a94539 = t472;
```
