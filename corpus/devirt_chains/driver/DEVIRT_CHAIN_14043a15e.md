# Devirtualized pseudocode — chain driver_14043a15e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043a15e` |
| seed | `0x33a7fe75153bf088` |
| insns_emulated | `3623` |
| expected_insns | `966` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85c5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 6275 |
| stmts after lifting | 2089 |
| constant-only writes before fold | 1187 |
| constant-only writes after fold  | 1187 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 617 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140334558
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85c7
```

## CSE common sub-expressions

```
    t1 = (v5498 ^ v5494)
    t2 = (v5500 * v5494)
    t3 = (v5511 >> 0x3c)
    t4 = (v5520 >> 0x20)
    t5 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
    t6 = (v5529 ^ v5507)
    t7 = (v5546 * v5494)
    t8 = (v5559 ^ v5557)
    t9 = (v5561 * v5557)
   t10 = (v5572 >> 0x3c)
   t11 = (v5581 >> 0x20)
   t12 = (v5583 >> (zext<64>(extract<7:0>(v5574)) & 0x3f))
   t13 = (v5590 ^ v5568)
   t14 = (v5597 * v5557)
   t15 = (v5604 ^ v5553)
   t16 = (v5615 ^ v5608)
   t17 = (v5626 ^ v5624)
   t18 = (v5628 * v5624)
   t19 = (v5639 >> 0x3c)
   t20 = (v5648 >> 0x20)
   t21 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
   t22 = (v5657 ^ v5635)
   t23 = (v5664 * v5624)
   t24 = (v5671 ^ v5553)
   t25 = (v5682 ^ v5675)
   t26 = (v5684 | v5617)
   t27 = concat(extract<63:8>(v5617), ((v5748 == 1) ? 0x1 : 0x0))
   t28 = (v5754 ^ v5752)
   t29 = (v5756 * v5752)
   t30 = (v5767 >> 0x3c)
   t31 = (v5776 >> 0x20)
   t32 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t33 = concat(extract<63:8>(v5617), (((v5748 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v5785 ^ v5763)
   t35 = (v5799 * v5752)
   t36 = (v5806 ^ v5553)
   t37 = concat(0x0, ((v5832 == 1) ? 0x1 : 0x0))
   t38 = (v5840 ^ v5838)
   t39 = (v5842 * v5838)
   t40 = (v5853 >> 0x3c)
   t41 = (v5862 >> 0x20)
   t42 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
   t43 = zext<?>(v5879)
   t44 = zext<?>(v5882)
   t45 = (v5871 ^ v5849)
   t46 = (v5890 * v5838)
   t47 = (v5897 ^ v5553)
   t48 = (v5919 - v5032)
   t49 = (v5921 - v5356)
   t50 = (v5929 - v5691)
   t51 = (v5937 - v5739)
   t52 = (v5953 + v5945)
   t53 = (v5955 * v5883)
   t54 = (v5981 + v5989)
   t55 = zext<?>(v6018)
   t56 = zext<?>(v6021)
   t57 = zext<?>(v6029)
   t58 = zext<?>(v6032)
   t59 = zext<?>(v6040)
   t60 = zext<?>(v6049)
   t61 = zext<?>(v6052)
   t62 = zext<?>(v6060)
   t63 = zext<?>(v6069)
   t64 = zext<?>(v6078)
   t65 = zext<?>(v6087)
   t66 = (v6095 >> 0x1b)
   t67 = zext<?>(v6104)
   t68 = zext<?>(v6107)
   t69 = (v6115 >> 0x1a)
   t70 = zext<?>(v6124)
   t71 = concat(0x0, (((~(v6141) & ~(v6145)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v6157)
   t73 = zext<?>(v6168)
   t74 = zext<?>(v6177)
   t75 = (v6178 << 0x1b)
   t76 = (v6088 | v6188)
   t77 = zext<?>(v6202)
   t78 = zext<?>(v6210)
   t79 = (v6218 >> 0x36)
   t80 = (v6016 >> 0x35)
   t81 = zext<?>(v6234)
   t82 = zext<?>(v6242)
   t83 = zext<?>(v6251)
   t84 = concat(0x0, ((v6272 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6276)
   t86 = concat(0x0, (((~(v6293) & ~(v6297)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6301)
   t88 = zext<?>(v6309)
   t89 = concat(extract<63:16>(v6220), (extract<15:0>(v6220) + zext<?>(v6320)))
   t90 = zext<?>(v6351)
   t91 = (v6360 & v6195)
   t92 = zext<?>(v6369)
   t93 = (v6370 << 0x36)
   t94 = (v6362 | v6378)
   t95 = (v6423 - v6385)
   t96 = (v6385 + v6433)
   t97 = -(v6437)
   t98 = (v6433 + v6457)
   t99 = (v6425 - v6461)
  t100 = (v6488 - v6437)
  t101 = (v6490 + v6481)
  t102 = (v6437 + v6457)
  t103 = (v6498 - v6457)
  t104 = (v6508 - v6520)
  t105 = (v6532 + v6524)
  t106 = (v6506 + v6520)
  t107 = (v6469 - v6520)
  t108 = (v6542 + v6560)
  t109 = (v6550 - v6560)
  t110 = (v6572 * v5993)
  t111 = (v6591 + v6564)
  t112 = (v6607 - v6609)
  t113 = (v6637 | v6558)
  t114 = (v6646 | v6518)
  t115 = (v6673 * v6666)
  t116 = (v6675 + v6609)
  t117 = (v6829 * v6822)
  t118 = (v6835 + v6831)
  t119 = (v6837 * v3412)
  t120 = (v7034 * v5993)
  t121 = (v7042 + v7018)
  t122 = (v7067 * v6666)
  t123 = (v7100 * v7102)
  t124 = (v7142 - v7138)
  t125 = (v7108 - v7138)
  t126 = (v7216 + v7242)
  t127 = (v7232 - v7242)
  t128 = (v7224 - v7242)
  t129 = (v7246 + v7270)
  t130 = (v7262 - v7270)
  t131 = (v7282 * v7290)
  t132 = (v7292 + v7274)
  t133 = (v7315 - v7317)
  t134 = (v7327 - v7317)
  t135 = (v7317 + v7339)
  t136 = (v7329 - v7339)
  t137 = (v7319 - v7339)
  t138 = (v7343 + v7367)
  t139 = (v7359 - v7367)
  t140 = (v7290 | v6968)
  t141 = (v7379 * v7387)
  t142 = (v7394 + v7371)
  t143 = (v7439 - v7417)
  t144 = (v7441 - v7449)
  t145 = (v7461 + v7453)
  t146 = (v7463 * v7505)
  t147 = (v7497 + v7507)
  t148 = (v7610 * v7505)
  t149 = (v7662 + v7618)
  t150 = (v7678 + v7670)
  t151 = (v7680 + v5995)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v3373)
  t237 = extract<55:48>(v3373)
  t238 = extract<47:40>(v3373)
  t239 = extract<39:32>(v3373)
  t240 = extract<31:24>(v3373)
  t241 = extract<23:16>(v3373)
  t242 = extract<15:8>(v3373)
  t243 = extract<63:56>(v3386)
  t244 = extract<55:48>(v3386)
  t245 = extract<47:40>(v3386)
  t246 = extract<39:32>(v3386)
  t247 = extract<31:24>(v3386)
  t248 = extract<23:16>(v3386)
  t249 = extract<15:8>(v3386)
  t250 = extract<63:56>(v3412)
  t251 = extract<55:48>(v3412)
  t252 = extract<47:40>(v3412)
  t253 = extract<39:32>(v3412)
  t254 = extract<31:24>(v3412)
  t255 = extract<23:16>(v3412)
  t256 = extract<15:8>(v3412)
  t257 = extract<63:56>(v3438)
  t258 = extract<55:48>(v3438)
  t259 = extract<47:40>(v3438)
  t260 = extract<39:32>(v3438)
  t261 = extract<31:24>(v3438)
  t262 = extract<23:16>(v3438)
  t263 = extract<15:8>(v3438)
  t264 = extract<63:56>(v3451)
  t265 = extract<55:48>(v3451)
  t266 = extract<47:40>(v3451)
  t267 = extract<39:32>(v3451)
  t268 = extract<31:24>(v3451)
  t269 = extract<23:16>(v3451)
  t270 = extract<15:8>(v3451)
  t271 = extract<63:56>(v3464)
  t272 = extract<55:48>(v3464)
  t273 = extract<47:40>(v3464)
  t274 = extract<39:32>(v3464)
  t275 = extract<31:24>(v3464)
  t276 = extract<23:16>(v3464)
  t277 = extract<15:8>(v3464)
  t278 = extract<63:56>(v3477)
  t279 = extract<55:48>(v3477)
  t280 = extract<47:40>(v3477)
  t281 = extract<39:32>(v3477)
  t282 = extract<31:24>(v3477)
  t283 = extract<23:16>(v3477)
  t284 = extract<15:8>(v3477)
  t285 = extract<63:56>(v3490)
  t286 = extract<55:48>(v3490)
  t287 = extract<47:40>(v3490)
  t288 = extract<39:32>(v3490)
  t289 = extract<31:24>(v3490)
  t290 = extract<23:16>(v3490)
  t291 = extract<15:8>(v3490)
  t292 = (v5810 - v5817)
  t293 = (((v5748 == 1) ? 0x1 : 0x0) & 0x1)
  t294 = zext<?>(v5878)
  t295 = (extract<31:0>(v5836) & v5879)
  t296 = extract<63:56>(v5901)
  t297 = extract<55:48>(v5901)
  t298 = extract<47:40>(v5901)
  t299 = extract<39:32>(v5901)
  t300 = extract<31:24>(v5901)
  t301 = extract<23:16>(v5901)
  t302 = extract<15:8>(v5901)
  t303 = extract<63:56>(v5995)
  t304 = extract<55:48>(v5995)
  t305 = extract<47:40>(v5995)
  t306 = extract<39:32>(v5995)
  t307 = extract<31:24>(v5995)
  t308 = extract<23:16>(v5995)
  t309 = extract<15:8>(v5995)
  t310 = extract<31:0>(v6016)
  t311 = (v6018 & 0x7ffffff)
  t312 = (v6029 & 0x30d01ae)
  t313 = (v6032 + v6032)
  t314 = extract<31:0>((0x70d01ae + v5496))
  t315 = (v6049 & 0x7ffffff)
  t316 = -(v6040)
  t317 = (v6060 + extract<31:0>(v5496))
  t318 = (v6069 + 0x70d01ae)
  t319 = (v6078 & 0x7ffffff)
  t320 = extract<31:0>(v6097)
  t321 = (v6104 & 0x7ffffff)
  t322 = (extract<31:0>(v6117) & 0x217f9df)
  t323 = (v6087 - v6052)
  t324 = (v6052 - v6021)
  t325 = ((extract<31:0>(v6097) + 0x50bfcef) + zext<?>(v6151))
  t326 = (v6157 - v6124)
  t327 = (v6168 - extract<31:0>(v6147))
  t328 = (v6177 & 0x7ffffff)
  t329 = (v6157 & 0x7ffffff)
  t330 = (extract<31:0>(v6227) & 0x349)
  t331 = (v6124 + extract<31:0>(v6147))
  t332 = -(v6242)
  t333 = (v6251 & 0x7ffffff)
  t334 = (extract<31:0>(v6274) & extract<31:0>(v6147))
  t335 = (v6202 - v6210)
  t336 = (extract<31:0>(v6299) | v6276)
  t337 = (v6301 + v6234)
  t338 = (v6210 - v6107)
  t339 = (extract<31:0>(v6326) - v6309)
  t340 = (v6351 + 0x1a4)
  t341 = extract<63:56>(v5993)
  t342 = extract<55:48>(v5993)
  t343 = extract<47:40>(v5993)
  t344 = extract<39:32>(v5993)
  t345 = extract<31:24>(v5882)
  t346 = extract<23:16>(v5882)
  t347 = extract<15:8>(v5882)
  t348 = extract<63:56>(v6639)
  t349 = extract<55:48>(v6639)
  t350 = extract<47:40>(v6639)
  t351 = extract<39:32>(v6639)
  t352 = extract<31:24>(v6639)
  t353 = extract<23:16>(v6639)
  t354 = extract<15:8>(v6639)
  t355 = extract<63:56>(v6762)
  t356 = extract<55:48>(v6762)
  t357 = extract<47:40>(v6762)
  t358 = extract<39:32>(v6762)
  t359 = extract<31:24>(v6762)
  t360 = extract<23:16>(v6762)
  t361 = extract<15:8>(v6762)
  t362 = extract<63:56>(v6595)
  t363 = extract<55:48>(v6595)
  t364 = extract<47:40>(v6595)
  t365 = extract<39:32>(v6595)
  t366 = extract<31:24>(v6595)
  t367 = extract<23:16>(v6595)
  t368 = extract<15:8>(v6595)
  t369 = extract<63:56>(v6687)
  t370 = extract<55:48>(v6687)
  t371 = extract<47:40>(v6687)
  t372 = extract<39:32>(v6687)
  t373 = extract<31:24>(v6687)
  t374 = extract<23:16>(v6687)
  t375 = extract<15:8>(v6687)
  t376 = extract<63:56>(v6845)
  t377 = extract<55:48>(v6845)
  t378 = extract<47:40>(v6845)
  t379 = extract<39:32>(v6845)
  t380 = extract<31:24>(v6845)
  t381 = extract<23:16>(v6845)
  t382 = extract<15:8>(v6845)
  t383 = extract<63:56>(v7046)
  t384 = extract<55:48>(v7046)
  t385 = extract<47:40>(v7046)
  t386 = extract<39:32>(v7046)
  t387 = extract<31:24>(v7046)
  t388 = extract<23:16>(v7046)
  t389 = extract<15:8>(v7046)
  t390 = extract<63:56>(v7079)
  t391 = extract<55:48>(v7079)
  t392 = extract<47:40>(v7079)
  t393 = extract<39:32>(v7079)
  t394 = extract<31:24>(v7079)
  t395 = extract<23:16>(v7079)
  t396 = extract<15:8>(v7079)
  t397 = extract<63:56>(v7296)
  t398 = extract<55:48>(v7296)
  t399 = extract<47:40>(v7296)
  t400 = extract<39:32>(v7296)
  t401 = extract<31:24>(v7296)
  t402 = extract<23:16>(v7296)
  t403 = extract<15:8>(v7296)
  t404 = extract<63:56>(v7398)
  t405 = extract<55:48>(v7398)
  t406 = extract<47:40>(v7398)
  t407 = extract<39:32>(v7398)
  t408 = extract<31:24>(v7398)
  t409 = extract<23:16>(v7398)
  t410 = extract<15:8>(v7398)
  t411 = extract<63:56>(v7511)
  t412 = extract<55:48>(v7511)
  t413 = extract<47:40>(v7511)
  t414 = extract<39:32>(v7511)
  t415 = extract<31:24>(v7511)
  t416 = extract<23:16>(v7511)
  t417 = extract<15:8>(v7511)
  t418 = extract<7:0>(v7754)
  t419 = (0x2 * extract<7:0>(v7754))
  t420 = (0x3 * extract<7:0>(v7754))
  t421 = (0x4 * extract<7:0>(v7754))
  t422 = (0x5 * extract<7:0>(v7754))
  t423 = (0x6 * extract<7:0>(v7754))
  t424 = (0x7 * extract<7:0>(v7754))
  t425 = (0x8 * extract<7:0>(v7754))
  t426 = (0x9 * extract<7:0>(v7754))
  t427 = (0xa * extract<7:0>(v7754))
  t428 = (0xb * extract<7:0>(v7754))
  t429 = (0xc * extract<7:0>(v7754))
  t430 = (0xd * extract<7:0>(v7754))
  t431 = (0xe * extract<7:0>(v7754))
  t432 = (0xf * extract<7:0>(v7754))
  t433 = (0x10 * extract<7:0>(v7754))
  t434 = (0x11 * extract<7:0>(v7754))
  t435 = (0x12 * extract<7:0>(v7754))
  t436 = (0x13 * extract<7:0>(v7754))
  t437 = (0x14 * extract<7:0>(v7754))
  t438 = (0x15 * extract<7:0>(v7754))
  t439 = (0x16 * extract<7:0>(v7754))
  t440 = (0x17 * extract<7:0>(v7754))
  t441 = (0x18 * extract<7:0>(v7754))
  t442 = (0x19 * extract<7:0>(v7754))
  t443 = (0x1a * extract<7:0>(v7754))
  t444 = (0x1b * extract<7:0>(v7754))
  t445 = (0x1c * extract<7:0>(v7754))
  t446 = (0x1d * extract<7:0>(v7754))
  t447 = (0x1e * extract<7:0>(v7754))
  t448 = (0x1f * extract<7:0>(v7754))
  t449 = (0x20 * extract<7:0>(v7754))
  t450 = (0x21 * extract<7:0>(v7754))
  t451 = (0x22 * extract<7:0>(v7754))
  t452 = (0x23 * extract<7:0>(v7754))
  t453 = (0x24 * extract<7:0>(v7754))
  t454 = (0x25 * extract<7:0>(v7754))
  t455 = (0x26 * extract<7:0>(v7754))
  t456 = (0x27 * extract<7:0>(v7754))
  t457 = (0x28 * extract<7:0>(v7754))
  t458 = (0x29 * extract<7:0>(v7754))
  t459 = (0x2a * extract<7:0>(v7754))
  t460 = (0x2b * extract<7:0>(v7754))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426ec7cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419348d8: mov rbp, rsp
    rbp = v2770;

    // 0x1419348e2: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1419348ea: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141934978: imul rcx, rsi
    rcx = v2825;

    // 0x1419349db: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419349ed: mov r9, rax
    r9 = v3063;

    // 0x1419349f0: mov rsi, rax
    rsi = v3063;

    // 0x1419349f3: xor r9, r8
    r9 = v3065;

    // 0x1419349fa: mov rcx, r9
    rcx = v3078;

    // 0x141934a01: mov rdi, r9
    rdi = v3078;

    // 0x141934a15: mov rax, r12
    rax = v2673;

    // 0x141934a18: mov r12, rsi
    r12 = v3069;

    // 0x141934a1b: xor r12, r15
    r12 = v3107;

    // 0x141934a22: mov rcx, r12
    rcx = v3120;

    // 0x141934a29: mov r13, r12
    r13 = v3120;

    // 0x141934a5b: mov r8, rsi
    r8 = v3069;

    // 0x141934a5e: mov r12, rsi
    r12 = v3069;

    // 0x141934a65: xor r8, rdi
    r8 = v3187;

    // 0x141934a6c: mov rcx, r8
    rcx = v3211;

    // 0x141934a73: mov r15, r8
    r15 = v3211;

    // 0x141934a87: mov rdi, r13
    rdi = v3167;

    // 0x141934a9b: imul r10, qword ptr [rbp - 0x10]
    r10 = v3018;

    // 0x141934aa3: or rcx, r9
    rcx = v3180;

    // 0x141934abb: xor r12, r9
    r12 = v3311;

    // 0x141934ac2: mov rcx, r12
    rcx = v3320;

    // 0x141934ac9: mov r13, r12
    r13 = v3320;

    // 0x141934ada: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141934ae1: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141934aec: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141934aff: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141934b0d: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x141934b18: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141934b26: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141934b31: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141934b3f: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141934b4d: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141934ba9: imul r14, rax
    r14 = v3055;

    // 0x141934bb0: mov r13, qword ptr [rbp - 0x18]
    r13 = v2880;

    // 0x141934bb4: imul rcx, r13
    rcx = v3597;

    // 0x141934bc4: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x141934bf5: imul rsi, rax
    rsi = v3659;

    // 0x141934bf9: mov rbx, rax
    rbx = v3630;

    // 0x141934c1c: mov rsi, rcx
    rsi = v3728;

    // 0x141934c1f: or rsi, rdx
    rsi = v3730;

    // 0x141934c25: add rsi, rcx
    rsi = v3741;

    // 0x141934c2f: add rcx, rdx
    rcx = v3730;

    // 0x141934c54: or rcx, r8
    rcx = v3815;

    // 0x141934c57: mov rdx, rcx
    rdx = v3822;

    // 0x141934c71: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3425;

    // 0x141934c86: lea r10, [r9 + rdx]
    r10 = v3865;

    // 0x141934c8a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2910;

    // 0x141934c8e: imul r10, r8
    r10 = v3873;

    // 0x141934ca2: mov r11, qword ptr [rbp - 0x50]
    r11 = v3069;

    // 0x141934ca6: mov rcx, r11
    rcx = v3899;

    // 0x141934cb7: mov rax, rcx
    rax = v3903;

    // 0x141934cbd: mov rsi, rax
    rsi = v3914;

    // 0x141934cc2: imul r12, r13
    r12 = v3891;

    // 0x141934cd0: mov rax, r11
    rax = v3899;

    // 0x141934ce3: add rax, rsi
    rax = v3919;

    // 0x141934cf2: add rcx, rax
    rcx = v3967;

    // 0x141934d02: add rdi, rdi
    rdi = v3979;

    // 0x141934d05: mov rsi, rcx
    rsi = v3969;

    // 0x141934d08: sub rcx, rdi
    rcx = v3969;

    // 0x141934d0b: mov rdi, rax
    rdi = v3951;

    // 0x141934d17: mov rdi, rax
    rdi = v3951;

    // 0x141934d67: imul r9, rbx
    r9 = v4153;

    // 0x141934d7f: mov rsi, r11
    rsi = v3899;

    // 0x141934d82: xor rsi, rax
    rsi = v4202;

    // 0x141934d89: mov rcx, rsi
    rcx = v4213;

    // 0x141934d90: mov rdi, rsi
    rdi = v4213;

    // 0x141934da4: mov r10, r11
    r10 = v3899;

    // 0x141934da7: xor r10, r9
    r10 = v4242;

    // 0x141934dae: mov rcx, r10
    rcx = v4253;

    // 0x141934db5: mov rdx, r10
    rdx = v4253;

    // 0x141934dd7: mov r9, r11
    r9 = v3899;

    // 0x141934dda: xor r9, rsi
    r9 = v4304;

    // 0x141934de1: mov rcx, r9
    rcx = v4315;

    // 0x141934de8: mov rax, r9
    rax = v4315;

    // 0x141934e06: mov r9, r11
    r9 = v3899;

    // 0x141934e09: xor r9, rsi
    r9 = v4362;

    // 0x141934e10: mov rcx, r9
    rcx = v4373;

    // 0x141934e17: mov r10, r9
    r10 = v4373;

    // 0x141934e6f: mov r10, r11
    r10 = v3899;

    // 0x141934e72: mov rbx, r11
    rbx = v3899;

    // 0x141934e75: xor r10, r9
    r10 = v4482;

    // 0x141934e7c: mov rcx, r10
    rcx = v4495;

    // 0x141934e83: mov r14, r10
    r14 = v4495;

    // 0x141934ea9: mov rdi, rdx
    rdi = v4559;

    // 0x141934eb6: mov r9, r15
    r9 = v3505;

    // 0x141934eb9: xor r9, rdx
    r9 = v4563;

    // 0x141934ec0: mov rcx, r9
    rcx = v4574;

    // 0x141934ec7: mov r10, r9
    r10 = v4574;

    // 0x141934ee8: mov rsi, r15
    rsi = v3505;

    // 0x141934eeb: xor rsi, rdx
    rsi = v4632;

    // 0x141934ef2: mov rcx, rsi
    rcx = v4643;

    // 0x141934ef9: mov r9, rsi
    r9 = v4643;

    // 0x141934f0e: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x141934f29: sub rdx, rax
    rdx = v4709;

    // 0x141934f2c: imul rdx, rcx
    rdx = v4711;

    // 0x141934f4e: mov r14, r15
    r14 = v3505;

    // 0x141934f51: xor r14, r9
    r14 = v4743;

    // 0x141934f58: mov rcx, r14
    rcx = v4754;

    // 0x141934f5f: mov r12, r14
    r12 = v4754;

    // 0x141934f95: mov r14, r15
    r14 = v3505;

    // 0x141934f98: xor r14, r9
    r14 = v4823;

    // 0x141934f9f: mov rcx, r14
    rcx = v4834;

    // 0x141934fa6: mov r12, r14
    r12 = v4834;

    // 0x141934fd0: mov rdi, rsi
    rdi = v4905;

    // 0x141934fe5: xor r15, r9
    r15 = v4915;

    // 0x141934fec: mov rcx, r15
    rcx = v4924;

    // 0x141934ff3: mov r11, r15
    r11 = v4924;

    // 0x141935017: add rdx, rax
    rdx = v4719;

    // 0x14193501a: mov rax, r11
    rax = v4982;

    // 0x141935031: add r14, rdx
    r14 = v5000;

    // 0x14193503e: mov r12, qword ptr [rbp - 0x60]
    r12 = v3399;

    // 0x141935042: mov rsi, r12
    rsi = v5042;

    // 0x14193504c: mov rcx, rsi
    rcx = v5053;

    // 0x141935053: mov rax, rsi
    rax = v5053;

    // 0x14193506a: mov r10, r12
    r10 = v5042;

    // 0x141935074: mov rcx, r10
    rcx = v5100;

    // 0x14193507b: mov rsi, r10
    rsi = v5100;

    // 0x14193509d: mov r9, r12
    r9 = v5042;

    // 0x1419350a7: mov rcx, r9
    rcx = v5162;

    // 0x1419350ae: mov r10, r9
    r10 = v5162;

    // 0x1419350c5: mov r8, rcx
    r8 = v5193;

    // 0x1419350e6: mov r10, rcx
    r10 = v5233;

    // 0x1419350f7: mov rsi, r12
    rsi = v5042;

    // 0x141935101: mov rcx, rsi
    rcx = v5264;

    // 0x141935108: mov r9, rsi
    r9 = v5264;

    // 0x141935129: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2880;

    // 0x14193512f: mov rdi, r13
    rdi = v4687;

    // 0x141935149: imul r13, rax
    r13 = v5335;

    // 0x14193514d: mov rax, r10
    rax = v5240;

    // 0x141935161: mov r8, rax
    r8 = v5380;

    // 0x14193516e: mov rdx, rbx
    rdx = v4486;

    // 0x141935171: xor rdx, rax
    rdx = v5389;

    // 0x141935178: mov rcx, rdx
    rcx = v5400;

    // 0x14193517f: mov r9, rdx
    r9 = v5400;

    // 0x1419351a2: mov rdx, r9
    rdx = v5458;

    // 0x1419351b5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3477;

    // 0x1419351bc: mov rbx, r9
    rbx = v5496;

    // 0x1419351bf: xor rbx, r11
    rbx = t1;

    // 0x1419351c2: imul rbx, r11
    rbx = t2;

    // 0x1419351c6: mov rcx, rbx
    rcx = v5507;

    // 0x1419351c9: shr rcx, 0x3c
    rcx = t3;

    // 0x1419351cd: mov rsi, rbx
    rsi = v5507;

    // 0x1419351d0: shr rsi, 0x20
    rsi = t4;

    // 0x1419351d4: shr rsi, cl
    rsi = t5;

    // 0x1419351e4: xor rsi, rbx
    rsi = t6;

    // 0x1419351e7: imul rsi, r11
    rsi = t7;

    // 0x1419351f5: mov r11, r9
    r11 = v5496;

    // 0x1419351f8: xor r11, rdx
    r11 = t8;

    // 0x1419351fb: imul r11, rdx
    r11 = t9;

    // 0x1419351ff: mov rcx, r11
    rcx = v5568;

    // 0x141935202: shr rcx, 0x3c
    rcx = t10;

    // 0x141935206: mov r15, r11
    r15 = v5568;

    // 0x141935209: shr r15, 0x20
    r15 = t11;

    // 0x14193520d: shr r15, cl
    r15 = t12;

    // 0x141935210: xor r15, r11
    r15 = t13;

    // 0x141935213: imul r15, rdx
    r15 = t14;

    // 0x141935217: xor r15, rsi
    r15 = t15;

    // 0x141935224: xor rbx, r15
    rbx = t16;

    // 0x141935231: mov r11, r9
    r11 = v5496;

    // 0x141935234: xor r11, rdx
    r11 = t17;

    // 0x141935237: imul r11, rdx
    r11 = t18;

    // 0x14193523b: mov rcx, r11
    rcx = v5635;

    // 0x14193523e: shr rcx, 0x3c
    rcx = t19;

    // 0x141935242: mov r15, r11
    r15 = v5635;

    // 0x141935245: shr r15, 0x20
    r15 = t20;

    // 0x141935249: shr r15, cl
    r15 = t21;

    // 0x14193524c: xor r15, r11
    r15 = t22;

    // 0x14193524f: imul r15, rdx
    r15 = t23;

    // 0x141935253: xor r15, rsi
    r15 = t24;

    // 0x141935260: xor rcx, r15
    rcx = t25;

    // 0x141935263: imul r10, r8
    r10 = v5538;

    // 0x14193526a: mov r8, qword ptr [rbp - 0x40]
    r8 = v3630;

    // 0x14193528d: imul rdx, rax
    rdx = v5718;

    // 0x141935291: or rcx, rbx
    rcx = t26;

    // 0x141935294: sete bl
    rbx = t27;

    // 0x1419352a1: mov rax, r9
    rax = v5496;

    // 0x1419352a4: xor rax, r15
    rax = t28;

    // 0x1419352a7: imul rax, r15
    rax = t29;

    // 0x1419352ab: mov rcx, rax
    rcx = v5763;

    // 0x1419352ae: shr rcx, 0x3c
    rcx = t30;

    // 0x1419352b2: mov rdi, rax
    rdi = v5763;

    // 0x1419352b5: shr rdi, 0x20
    rdi = t31;

    // 0x1419352b9: shr rdi, cl
    rdi = t32;

    // 0x1419352bc: and bl, r8b
    rbx = t33;

    // 0x1419352bf: xor rdi, rax
    rdi = t34;

    // 0x1419352c2: imul rdi, r15
    rdi = t35;

    // 0x1419352c6: xor rdi, rsi
    rdi = t36;

    // 0x1419352d8: sete cl
    rcx = t37;

    // 0x1419352db: mov r8, rcx
    r8 = v5834;

    // 0x1419352e8: mov rdi, r9
    rdi = v5496;

    // 0x1419352eb: xor rdi, rax
    rdi = t38;

    // 0x1419352ee: imul rdi, rax
    rdi = t39;

    // 0x1419352f2: mov rcx, rdi
    rcx = v5849;

    // 0x1419352f5: shr rcx, 0x3c
    rcx = t40;

    // 0x1419352f9: mov r15, rdi
    r15 = v5849;

    // 0x1419352fc: shr r15, 0x20
    r15 = t41;

    // 0x141935300: shr r15, cl
    r15 = t42;

    // 0x141935303: movzx ecx, bl
    rcx = t43;

    // 0x141935306: and r8d, ecx
    r8 = t44;

    // 0x141935309: xor r15, rdi
    r15 = t45;

    // 0x14193530c: imul r15, rax
    r15 = t46;

    // 0x141935310: xor r15, rsi
    r15 = t47;

    // 0x141935317: mov rax, r15
    rax = v5901;

    // 0x14193531a: sub rax, r14
    rax = t48;

    // 0x14193531d: sub rax, r13
    rax = t49;

    // 0x141935320: sub rax, r10
    rax = t50;

    // 0x141935323: sub rax, rdx
    rax = t51;

    // 0x141935330: add rsi, rax
    rsi = t52;

    // 0x141935347: imul rsi, r8
    rsi = t53;

    // 0x14193534b: mov r15, r8
    r15 = v5883;

    // 0x14193534e: add rax, rsi
    rax = t54;

    // 0x14193535b: mov rcx, r9
    rcx = v5496;

    // 0x14193535e: mov r13d, ecx
    r13 = t55;

    // 0x141935361: and r13d, r11d
    r13 = t56;

    // 0x141935364: mov eax, ecx
    rax = t57;

    // 0x141935366: and eax, 0x30d01ae
    rax = t58;

    // 0x14193536b: add eax, eax
    rax = t59;

    // 0x14193536d: lea edi, [r9 + 0x70d01ae]
    rdi = t60;

    // 0x141935374: and edi, r11d
    rdi = t61;

    // 0x141935377: neg eax
    rax = t62;

    // 0x141935379: add eax, r9d
    rax = t63;

    // 0x14193537c: add eax, 0x70d01ae
    rax = t64;

    // 0x141935381: and eax, r11d
    rax = t65;

    // 0x141935384: mov rdx, r9
    rdx = v5496;

    // 0x141935387: shr rdx, 0x1b
    rdx = t66;

    // 0x14193538b: mov esi, edx
    rsi = t67;

    // 0x14193538d: and esi, r11d
    rsi = t68;

    // 0x141935390: mov rbx, r9
    rbx = v5496;

    // 0x141935393: shr rbx, 0x1a
    rbx = t69;

    // 0x141935397: and ebx, 0x217f9df
    rbx = t70;

    // 0x1419353a2: seta r14b
    r14 = t71;

    // 0x1419353a9: adc edx, 0x50bfcef
    rdx = t72;

    // 0x1419353af: mov edi, edx
    rdi = t72;

    // 0x1419353b1: sub edi, ebx
    rdi = t73;

    // 0x1419353b3: sub edi, r14d
    rdi = t74;

    // 0x1419353b6: mov r13d, edi
    r13 = t74;

    // 0x1419353b9: shl rdi, 0x1b
    rdi = t75;

    // 0x1419353bd: or rax, rdi
    rax = t76;

    // 0x1419353c0: and r13d, r11d
    r13 = t77;

    // 0x1419353c3: and edx, r11d
    rdx = t78;

    // 0x1419353c6: mov r11, r9
    r11 = v5496;

    // 0x1419353c9: shr r11, 0x36
    r11 = t79;

    // 0x1419353cd: shr rcx, 0x35
    rcx = t80;

    // 0x1419353d1: and ecx, 0x349
    rcx = t81;

    // 0x1419353d7: add ebx, r14d
    rbx = t82;

    // 0x1419353da: neg ebx
    rbx = t83;

    // 0x1419353e4: sete dil
    rdi = t84;

    // 0x1419353e8: and edi, r14d
    rdi = t85;

    // 0x1419353f0: seta bl
    rbx = t86;

    // 0x1419353f3: or ebx, edi
    rbx = t87;

    // 0x1419353f5: add ebx, ecx
    rbx = t88;

    // 0x1419353f9: adc r11w, 0
    r11 = t89;

    // 0x141935408: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3700;

    // 0x14193540c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4183;

    // 0x141935417: sub r11d, ebx
    r11 = t90;

    // 0x141935424: and rdx, rax
    rdx = t91;

    // 0x141935427: add r11d, 0x1a4
    r11 = t92;

    // 0x14193542e: shl r11, 0x36
    r11 = t93;

    // 0x141935432: or rdx, r11
    rdx = t94;

    // 0x141935435: mov r13, qword ptr [rbp - 0x90]
    r13 = v4953;

    // 0x14193543c: mov rax, r13
    rax = v6392;

    // 0x14193543f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4691;

    // 0x141935446: or rax, rbx
    rax = v6396;

    // 0x14193544d: or rax, qword ptr [rbp - 0x28]
    rax = v6398;

    // 0x141935451: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3373;

    // 0x141935458: sub rdi, rdx
    rdi = t95;

    // 0x14193545b: imul rax, rdi
    rax = v6425;

    // 0x14193545f: add rdx, rax
    rdx = t96;

    // 0x141935462: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3069;

    // 0x141935466: sub rsi, rdx
    rsi = t97;

    // 0x141935469: mov r9, qword ptr [rbp - 0x78]
    r9 = v5343;

    // 0x14193546d: imul rsi, r9
    rsi = v6447;

    // 0x141935471: add rax, rsi
    rax = t98;

    // 0x141935474: sub rdi, rax
    rdi = t99;

    // 0x141935481: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x141935488: mov r8, qword ptr [rbp - 0x58]
    r8 = v3425;

    // 0x14193548c: sub r8, rdx
    r8 = t100;

    // 0x14193548f: add r8, rax
    r8 = t101;

    // 0x141935492: lea rax, [rdx + rsi]
    rax = t102;

    // 0x141935496: sub r8, rsi
    r8 = t103;

    // 0x141935499: mov rdx, rdi
    rdx = v6469;

    // 0x14193549c: mov r10, qword ptr [rbp - 0x30]
    r10 = v5429;

    // 0x1419354a0: imul rdx, r10
    rdx = v6516;

    // 0x1419354a4: sub r8, rdx
    r8 = t104;

    // 0x1419354b1: add rsi, r8
    rsi = t105;

    // 0x1419354b4: add rax, rdx
    rax = t106;

    // 0x1419354b7: sub rdi, rdx
    rdi = t107;

    // 0x1419354ba: mov r11, qword ptr [rbp - 0x38]
    r11 = v5726;

    // 0x1419354be: imul rsi, r11
    rsi = v6534;

    // 0x1419354c2: add rax, rsi
    rax = t108;

    // 0x1419354c5: sub rdi, rsi
    rdi = t109;

    // 0x1419354cc: imul rdi, r15
    rdi = t110;

    // 0x1419354d0: add rdi, rax
    rdi = t111;

    // 0x1419354d8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3386;

    // 0x1419354df: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3399;

    // 0x1419354e3: sub rdx, rcx
    rdx = t112;

    // 0x1419354ee: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2850;

    // 0x1419354f5: or r14, rsi
    r14 = v6628;

    // 0x1419354f8: mov rax, r15
    rax = v5993;

    // 0x1419354fb: or rax, r11
    rax = t113;

    // 0x1419354fe: or r14, rax
    r14 = v6639;

    // 0x141935501: mov r15, rax
    r15 = v6639;

    // 0x141935508: or r14, r10
    r14 = t114;

    // 0x14193550b: mov rax, rdx
    rax = v6611;

    // 0x14193550e: imul rax, r14
    rax = t115;

    // 0x141935512: add rax, rcx
    rax = t116;

    // 0x141935515: mov r8, rax
    r8 = v6679;

    // 0x14193553b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3527;

    // 0x141935542: or r10, qword ptr [rbp - 0xf8]
    r10 = v3291;

    // 0x141935549: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3109;

    // 0x141935550: mov r10, qword ptr [rbp - 0x18]
    r10 = v5995;

    // 0x14193556e: or rdx, r15
    rdx = v6653;

    // 0x14193557b: imul rax, rdx
    rax = t117;

    // 0x141935589: add rdx, rax
    rdx = t118;

    // 0x14193558c: imul rdx, qword ptr [rbp - 0x100]
    rdx = t119;

    // 0x1419355aa: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3822;

    // 0x1419355b5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3069;

    // 0x1419355b9: sub r8, rcx
    r8 = v6864;

    // 0x1419355c4: sub rax, rdx
    rax = v6866;

    // 0x1419355cb: mov r15, r13
    r15 = v6392;

    // 0x1419355ce: add rdx, rax
    rdx = v6894;

    // 0x1419355d1: add rax, r8
    rax = v6880;

    // 0x1419355d4: mov r10, rax
    r10 = v6908;

    // 0x1419355da: mov r8, r10
    r8 = v6918;

    // 0x1419355dd: sub r10, rcx
    r10 = v6918;

    // 0x1419355e0: add r10, qword ptr [rbp - 0xc0]
    r10 = v4111;

    // 0x1419355ef: sub rsi, rax
    rsi = v6948;

    // 0x1419355f2: sub rsi, r8
    rsi = v6952;

    // 0x1419355f5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5429;

    // 0x1419355fd: sub r10, r8
    r10 = v6936;

    // 0x141935600: add r8, rsi
    r8 = v6970;

    // 0x141935603: sub r10, rsi
    r10 = v6974;

    // 0x141935606: add rdx, r8
    rdx = v6982;

    // 0x141935609: add rax, r8
    rax = v6982;

    // 0x14193560c: imul r10, r11
    r10 = v6990;

    // 0x141935610: add rdx, r10
    rdx = v7014;

    // 0x141935613: add rax, r10
    rax = v7014;

    // 0x141935619: imul rax, qword ptr [rbp - 0x10]
    rax = t120;

    // 0x14193561e: add rax, rdx
    rax = t121;

    // 0x141935629: mov rax, qword ptr [rbp - 0x68]
    rax = v3451;

    // 0x14193562d: sub rax, rcx
    rax = v7065;

    // 0x141935630: imul rax, r14
    rax = t122;

    // 0x141935634: add rax, rcx
    rax = v7075;

    // 0x14193564b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3464;

    // 0x141935652: imul rdx, r10
    rdx = t123;

    // 0x141935656: sub r10, rax
    r10 = v7102;

    // 0x141935672: add r11, r14
    r11 = v7122;

    // 0x141935675: mov rsi, rbx
    rsi = v6396;

    // 0x141935678: imul r11, rbx
    r11 = v7124;

    // 0x14193567c: imul rsi, r10
    rsi = v7108;

    // 0x141935680: sub rdx, rax
    rdx = v7104;

    // 0x141935683: lea r13, [rsi + rax]
    r13 = v7138;

    // 0x141935687: sub rdx, rsi
    rdx = t124;

    // 0x14193568a: sub r10, rsi
    r10 = t125;

    // 0x14193568d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4438;

    // 0x141935694: mov rax, qword ptr [rbp - 0xb8]
    rax = v4982;

    // 0x1419356ab: mov rax, r15
    rax = v6898;

    // 0x1419356cb: add r13, rax
    r13 = v7150;

    // 0x1419356ce: sub r10, rax
    r10 = v7160;

    // 0x1419356d1: sub rdx, rax
    rdx = v7152;

    // 0x1419356d4: mov rax, r10
    rax = v7224;

    // 0x1419356d7: imul rax, r9
    rax = v7240;

    // 0x1419356db: add r13, rax
    r13 = t126;

    // 0x1419356de: sub rdx, rax
    rdx = t127;

    // 0x1419356e1: sub r10, rax
    r10 = t128;

    // 0x1419356e4: imul rdx, rdi
    rdx = v7254;

    // 0x1419356e8: add r13, rdx
    r13 = t129;

    // 0x1419356eb: sub r10, rdx
    r10 = t130;

    // 0x1419356ee: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6639;

    // 0x1419356f2: imul r10, rcx
    r10 = t131;

    // 0x1419356f6: add r10, r13
    r10 = t132;

    // 0x141935701: mov r10, qword ptr [rbp - 0x118]
    r10 = v3490;

    // 0x141935708: mov rax, qword ptr [rbp - 0x68]
    rax = v3451;

    // 0x14193570c: sub r10, rax
    r10 = t133;

    // 0x14193570f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3438;

    // 0x141935716: sub rdx, rax
    rdx = t134;

    // 0x141935719: mov r13, qword ptr [rbp - 0x48]
    r13 = v6398;

    // 0x14193571d: imul r13, r10
    r13 = v7319;

    // 0x141935721: add rax, r13
    rax = t135;

    // 0x141935724: sub rdx, r13
    rdx = t136;

    // 0x141935727: sub r10, r13
    r10 = t137;

    // 0x14193572a: imul rdx, r9
    rdx = v7351;

    // 0x14193572e: add rax, rdx
    rax = t138;

    // 0x141935731: sub r10, rdx
    r10 = t139;

    // 0x141935734: or rcx, rdi
    rcx = t140;

    // 0x141935737: imul r10, rcx
    r10 = t141;

    // 0x14193573b: add r10, rax
    r10 = t142;

    // 0x141935746: lea rax, [rbx + rsi]
    rax = v7168;

    // 0x14193574a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5458;

    // 0x141935761: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5901;

    // 0x141935765: sub rcx, rax
    rcx = t143;

    // 0x141935768: imul rdx, rdi
    rdx = v7431;

    // 0x14193576c: sub rcx, rdx
    rcx = t144;

    // 0x141935779: add rax, rcx
    rax = t145;

    // 0x141935780: add rbx, rsi
    rbx = v7471;

    // 0x141935793: mov r10, qword ptr [rbp - 0x10]
    r10 = v5993;

    // 0x141935797: imul rax, r10
    rax = t146;

    // 0x14193579b: add rdx, rax
    rdx = t147;

    // 0x1419357a6: sub r14, r15
    r14 = v7196;

    // 0x1419357b6: imul rsi, r9
    rsi = v7540;

    // 0x1419357ba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4603;

    // 0x1419357c8: imul r8, rdi
    r8 = v7566;

    // 0x1419357dc: imul rax, qword ptr [rbp - 0x38]
    rax = v7588;

    // 0x1419357f1: imul rdi, r10
    rdi = t148;

    // 0x1419357f5: add rdx, qword ptr [rbp - 0x58]
    rdx = v3425;

    // 0x1419357fc: add rdx, r15
    rdx = v7630;

    // 0x141935808: add rdx, rdi
    rdx = t149;

    // 0x141935815: add rax, rdx
    rax = t150;

    // 0x141935818: add rax, qword ptr [rbp - 0x18]
    rax = t151;

    // 0x141935823: pop rbp
    rbp = v2057;

    // 0x14044dfad: mov rsp, r12
    rsp = v6760;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6687;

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
    rsi = v6845;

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
    rax = v7046;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7079;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7296;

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
    rdx = v7398;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044dfbd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x14043a175: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426ec7de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426ec7ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419348d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141934925: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x79178324e5e900d1;

    // 0x14193492b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2850;

    // 0x14193493e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x79178324e5e900d2;

    // 0x141934944: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x141934955: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa894ffc527158982;

    // 0x14193495c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x14193496a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa894ffc527158981;

    // 0x141934970: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14193497c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1419349a0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141934a61: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3069;

    // 0x141934a8a: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3167;

    // 0x141934aa6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3291;

    // 0x141934ad3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3109;

    // 0x141934add: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe4;
    *(uint8_t*)0x7fff001fedc6 = 0x6d;
    *(uint8_t*)0x7fff001fedc5 = 0xa;
    *(uint8_t*)0x7fff001fedc4 = 0xdb;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xb5;
    *(uint8_t*)0x7fff001fedc1 = 0x35;
    *(uint64_t*)0x7fff001fedc0 = v3360;

    // 0x141934ae5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t236;
    *(uint8_t*)0x7fff001fed6e = t237;
    *(uint8_t*)0x7fff001fed6d = t238;
    *(uint8_t*)0x7fff001fed6c = t239;
    *(uint8_t*)0x7fff001fed6b = t240;
    *(uint8_t*)0x7fff001fed6a = t241;
    *(uint8_t*)0x7fff001fed69 = t242;
    *(uint64_t*)0x7fff001fed68 = v3373;

    // 0x141934af0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t243;
    *(uint8_t*)0x7fff001fed56 = t244;
    *(uint8_t*)0x7fff001fed55 = t245;
    *(uint8_t*)0x7fff001fed54 = t246;
    *(uint8_t*)0x7fff001fed53 = t247;
    *(uint8_t*)0x7fff001fed52 = t248;
    *(uint8_t*)0x7fff001fed51 = t249;
    *(uint64_t*)0x7fff001fed50 = v3386;

    // 0x141934afb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v3399;

    // 0x141934b06: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t250;
    *(uint8_t*)0x7fff001fed36 = t251;
    *(uint8_t*)0x7fff001fed35 = t252;
    *(uint8_t*)0x7fff001fed34 = t253;
    *(uint8_t*)0x7fff001fed33 = t254;
    *(uint8_t*)0x7fff001fed32 = t255;
    *(uint8_t*)0x7fff001fed31 = t256;
    *(uint64_t*)0x7fff001fed30 = v3412;

    // 0x141934b14: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3425;

    // 0x141934b1f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t257;
    *(uint8_t*)0x7fff001fed16 = t258;
    *(uint8_t*)0x7fff001fed15 = t259;
    *(uint8_t*)0x7fff001fed14 = t260;
    *(uint8_t*)0x7fff001fed13 = t261;
    *(uint8_t*)0x7fff001fed12 = t262;
    *(uint8_t*)0x7fff001fed11 = t263;
    *(uint64_t*)0x7fff001fed10 = v3438;

    // 0x141934b2d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t264;
    *(uint8_t*)0x7fff001fedce = t265;
    *(uint8_t*)0x7fff001fedcd = t266;
    *(uint8_t*)0x7fff001fedcc = t267;
    *(uint8_t*)0x7fff001fedcb = t268;
    *(uint8_t*)0x7fff001fedca = t269;
    *(uint8_t*)0x7fff001fedc9 = t270;
    *(uint64_t*)0x7fff001fedc8 = v3451;

    // 0x141934b38: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t271;
    *(uint8_t*)0x7fff001fed26 = t272;
    *(uint8_t*)0x7fff001fed25 = t273;
    *(uint8_t*)0x7fff001fed24 = t274;
    *(uint8_t*)0x7fff001fed23 = t275;
    *(uint8_t*)0x7fff001fed22 = t276;
    *(uint8_t*)0x7fff001fed21 = t277;
    *(uint64_t*)0x7fff001fed20 = v3464;

    // 0x141934b46: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t278;
    *(uint8_t*)0x7fff001fed8e = t279;
    *(uint8_t*)0x7fff001fed8d = t280;
    *(uint8_t*)0x7fff001fed8c = t281;
    *(uint8_t*)0x7fff001fed8b = t282;
    *(uint8_t*)0x7fff001fed8a = t283;
    *(uint8_t*)0x7fff001fed89 = t284;
    *(uint64_t*)0x7fff001fed88 = v3477;

    // 0x141934b54: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t285;
    *(uint8_t*)0x7fff001fed1e = t286;
    *(uint8_t*)0x7fff001fed1d = t287;
    *(uint8_t*)0x7fff001fed1c = t288;
    *(uint8_t*)0x7fff001fed1b = t289;
    *(uint8_t*)0x7fff001fed1a = t290;
    *(uint8_t*)0x7fff001fed19 = t291;
    *(uint64_t*)0x7fff001fed18 = v3490;

    // 0x141934b80: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3527;

    // 0x141934b92: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3549;

    // 0x141934bc8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x55d51b0e77248e7c;

    // 0x141934bfc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3630;

    // 0x141934c03: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3700;

    // 0x141934c35: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141934c3c: cmp rcx, rsi
    *(bytes<0>*)<sym> = v3765;

    // 0x141934c5a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3822;

    // 0x141934d29: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4036;

    // 0x141934d32: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141934d44: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xfe;
    *(uint8_t*)0x7fff001fed76 = 0x35;
    *(uint8_t*)0x7fff001fed75 = 0x73;
    *(uint8_t*)0x7fff001fed74 = 0x3f;
    *(uint8_t*)0x7fff001fed73 = 0x51;
    *(uint8_t*)0x7fff001fed72 = 0xdf;
    *(uint8_t*)0x7fff001fed71 = 0x71;
    *(uint64_t*)0x7fff001fed70 = v4111;

    // 0x141934d6e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xfe;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0x3f;
    *(uint8_t*)0x7fff001fed83 = 0x51;
    *(uint8_t*)0x7fff001fed82 = 0xdf;
    *(uint8_t*)0x7fff001fed81 = 0x71;
    *(uint64_t*)0x7fff001fed80 = v4183;

    // 0x141934e48: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xd2;
    *(uint8_t*)0x7fff001fed66 = 0x6e;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0xa6;
    *(uint8_t*)0x7fff001fed63 = 0xe1;
    *(uint8_t*)0x7fff001fed62 = 0xdd;
    *(uint8_t*)0x7fff001fed61 = 0xbf;
    *(uint64_t*)0x7fff001fed60 = v4438;

    // 0x141934ea3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2fadb1dafa99f77b;

    // 0x141934ed3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4603;

    // 0x141934f18: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4691;

    // 0x141934f40: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141934f80: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141934fc9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9fce97ca4b8d26cf;

    // 0x141934fd7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141934fff: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4953;

    // 0x141935010: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xdf;
    *(uint8_t*)0x7fff001fed7e = 0x77;
    *(uint8_t*)0x7fff001fed7d = 0x1a;
    *(uint8_t*)0x7fff001fed7c = 0xd2;
    *(uint8_t*)0x7fff001fed7b = 0xe0;
    *(uint8_t*)0x7fff001fed7a = 0x8;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v4982;

    // 0x1419350c8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0x5e;
    *(uint8_t*)0x7fff001fedac = 0xe4;
    *(uint8_t*)0x7fff001fedab = 0x18;
    *(uint8_t*)0x7fff001fedaa = 0x59;
    *(uint8_t*)0x7fff001feda9 = 0x8a;
    *(uint64_t*)0x7fff001feda8 = v5193;

    // 0x1419350e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x5e;
    *(uint8_t*)0x7fff001fedb6 = 0xe2;
    *(uint8_t*)0x7fff001fedb5 = 0x3c;
    *(uint8_t*)0x7fff001fedb4 = 0x71;
    *(uint8_t*)0x7fff001fedb3 = 0xc3;
    *(uint8_t*)0x7fff001fedb2 = 0x3b;
    *(uint8_t*)0x7fff001fedb1 = 0x1b;
    *(uint64_t*)0x7fff001fedb0 = v5233;

    // 0x141935145: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5343;

    // 0x14193518c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5429;

    // 0x14193519b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x9f;
    *(uint8_t*)0x7fff001fed96 = 0x61;
    *(uint8_t*)0x7fff001fed95 = 0xf1;
    *(uint8_t*)0x7fff001fed94 = 0x74;
    *(uint8_t*)0x7fff001fed93 = 0x1;
    *(uint8_t*)0x7fff001fed92 = 0x9a;
    *(uint8_t*)0x7fff001fed91 = 0xc;
    *(uint64_t*)0x7fff001fed90 = v5458;

    // 0x141935289: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5726;

    // 0x1419352d5: cmp rdi, rax
    *(bytes<0>*)<sym> = t292;

    // 0x141935303: movzx ecx, bl
    *(bytes<0>*)<sym> = t293;
    *(bytes<0>*)<sym> = t294;

    // 0x141935306: and r8d, ecx
    *(bytes<0>*)<sym> = t295;

    // 0x141935313: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t296;
    *(uint8_t*)0x7fff001fedf6 = t297;
    *(uint8_t*)0x7fff001fedf5 = t298;
    *(uint8_t*)0x7fff001fedf4 = t299;
    *(uint8_t*)0x7fff001fedf3 = t300;
    *(uint8_t*)0x7fff001fedf2 = t301;
    *(uint8_t*)0x7fff001fedf1 = t302;
    *(uint64_t*)0x7fff001fedf0 = v5901;

    // 0x141935351: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t303;
    *(uint8_t*)0x7fff001fee1e = t304;
    *(uint8_t*)0x7fff001fee1d = t305;
    *(uint8_t*)0x7fff001fee1c = t306;
    *(uint8_t*)0x7fff001fee1b = t307;
    *(uint8_t*)0x7fff001fee1a = t308;
    *(uint8_t*)0x7fff001fee19 = t309;
    *(uint64_t*)0x7fff001fee18 = v5995;

    // 0x14193535e: mov r13d, ecx
    *(bytes<0>*)<sym> = t310;

    // 0x141935361: and r13d, r11d
    *(bytes<0>*)<sym> = t311;

    // 0x141935364: mov eax, ecx
    *(bytes<0>*)<sym> = t310;

    // 0x141935366: and eax, 0x30d01ae
    *(bytes<0>*)<sym> = t312;

    // 0x14193536b: add eax, eax
    *(bytes<0>*)<sym> = t313;

    // 0x14193536d: lea edi, [r9 + 0x70d01ae]
    *(bytes<0>*)<sym> = t314;

    // 0x141935374: and edi, r11d
    *(bytes<0>*)<sym> = t315;

    // 0x141935377: neg eax
    *(bytes<0>*)<sym> = t316;

    // 0x141935379: add eax, r9d
    *(bytes<0>*)<sym> = t317;

    // 0x14193537c: add eax, 0x70d01ae
    *(bytes<0>*)<sym> = t318;

    // 0x141935381: and eax, r11d
    *(bytes<0>*)<sym> = t319;

    // 0x14193538b: mov esi, edx
    *(bytes<0>*)<sym> = t320;

    // 0x14193538d: and esi, r11d
    *(bytes<0>*)<sym> = t321;

    // 0x141935397: and ebx, 0x217f9df
    *(bytes<0>*)<sym> = t322;

    // 0x1419353a0: cmp eax, edi
    *(bytes<0>*)<sym> = t323;

    // 0x1419353a6: cmp edi, r13d
    *(bytes<0>*)<sym> = t324;

    // 0x1419353a9: adc edx, 0x50bfcef
    *(bytes<0>*)<sym> = t325;

    // 0x1419353b1: sub edi, ebx
    *(bytes<0>*)<sym> = t326;

    // 0x1419353b3: sub edi, r14d
    *(bytes<0>*)<sym> = t327;

    // 0x1419353c0: and r13d, r11d
    *(bytes<0>*)<sym> = t328;

    // 0x1419353c3: and edx, r11d
    *(bytes<0>*)<sym> = t329;

    // 0x1419353d1: and ecx, 0x349
    *(bytes<0>*)<sym> = t330;

    // 0x1419353d7: add ebx, r14d
    *(bytes<0>*)<sym> = t331;

    // 0x1419353da: neg ebx
    *(bytes<0>*)<sym> = t332;

    // 0x1419353de: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t333;

    // 0x1419353e8: and edi, r14d
    *(bytes<0>*)<sym> = t334;

    // 0x1419353ed: cmp r13d, edx
    *(bytes<0>*)<sym> = t335;

    // 0x1419353f3: or ebx, edi
    *(bytes<0>*)<sym> = t336;

    // 0x1419353f5: add ebx, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x1419353f7: cmp edx, esi
    *(bytes<0>*)<sym> = t338;

    // 0x141935413: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v6338;

    // 0x141935417: sub r11d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x141935427: add r11d, 0x1a4
    *(bytes<0>*)<sym> = t340;

    // 0x141935449: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6398;

    // 0x1419354c8: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v5993;

    // 0x141935504: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t348;
    *(uint8_t*)0x7fff001fee16 = t349;
    *(uint8_t*)0x7fff001fee15 = t350;
    *(uint8_t*)0x7fff001fee14 = t351;
    *(uint8_t*)0x7fff001fee13 = t352;
    *(uint8_t*)0x7fff001fee12 = t353;
    *(uint8_t*)0x7fff001fee11 = t354;
    *(uint64_t*)0x7fff001fee10 = v6639;

    // 0x141935554: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v6762;

    // 0x141935558: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v6595;

    // 0x14193555d: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v6687;

    // 0x141935594: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
    *(uint64_t*)0x7fff001feec8 = v6845;

    // 0x141935621: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
    *(uint64_t*)0x7fff001fef30 = v7046;

    // 0x141935637: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
    *(uint64_t*)0x7fff001fef40 = v7079;

    // 0x1419356f9: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
    *(uint64_t*)0x7fff001fef60 = v7296;

    // 0x14193573e: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
    *(uint64_t*)0x7fff001fefb0 = v7398;

    // 0x14193579e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t411;
    *(uint8_t*)0x7fff001fefde = t412;
    *(uint8_t*)0x7fff001fefdd = t413;
    *(uint8_t*)0x7fff001fefdc = t414;
    *(uint8_t*)0x7fff001fefdb = t415;
    *(uint8_t*)0x7fff001fefda = t416;
    *(uint8_t*)0x7fff001fefd9 = t417;
    *(uint64_t*)0x7fff001fefd8 = v7511;

    // 0x14044dfb0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14044dfb5;

    // 0x14044dfbd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14044dfc1;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t418;
    *(uint8_t*)0xfe35733f51df717f = t418;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t419;
    *(uint8_t*)0xfe35733f51df717f = t419;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t420;
    *(uint8_t*)0xfe35733f51df717f = t420;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t421;
    *(uint8_t*)0xfe35733f51df717f = t421;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t422;
    *(uint8_t*)0xfe35733f51df717f = t422;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t423;
    *(uint8_t*)0xfe35733f51df717f = t423;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t424;
    *(uint8_t*)0xfe35733f51df717f = t424;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t425;
    *(uint8_t*)0xfe35733f51df717f = t425;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t426;
    *(uint8_t*)0xfe35733f51df717f = t426;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t427;
    *(uint8_t*)0xfe35733f51df717f = t427;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t428;
    *(uint8_t*)0xfe35733f51df717f = t428;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t429;
    *(uint8_t*)0xfe35733f51df717f = t429;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t430;
    *(uint8_t*)0xfe35733f51df717f = t430;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t431;
    *(uint8_t*)0xfe35733f51df717f = t431;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t432;
    *(uint8_t*)0xfe35733f51df717f = t432;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t433;
    *(uint8_t*)0xfe35733f51df717f = t433;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t434;
    *(uint8_t*)0xfe35733f51df717f = t434;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t435;
    *(uint8_t*)0xfe35733f51df717f = t435;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t436;
    *(uint8_t*)0xfe35733f51df717f = t436;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t437;
    *(uint8_t*)0xfe35733f51df717f = t437;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t438;
    *(uint8_t*)0xfe35733f51df717f = t438;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t439;
    *(uint8_t*)0xfe35733f51df717f = t439;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t440;
    *(uint8_t*)0xfe35733f51df717f = t440;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t441;
    *(uint8_t*)0xfe35733f51df717f = t441;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t442;
    *(uint8_t*)0xfe35733f51df717f = t442;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t443;
    *(uint8_t*)0xfe35733f51df717f = t443;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t444;
    *(uint8_t*)0xfe35733f51df717f = t444;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t445;
    *(uint8_t*)0xfe35733f51df717f = t445;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t446;
    *(uint8_t*)0xfe35733f51df717f = t446;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t447;
    *(uint8_t*)0xfe35733f51df717f = t447;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t448;
    *(uint8_t*)0xfe35733f51df717f = t448;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t449;
    *(uint8_t*)0xfe35733f51df717f = t449;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t450;
    *(uint8_t*)0xfe35733f51df717f = t450;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t451;
    *(uint8_t*)0xfe35733f51df717f = t451;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t452;
    *(uint8_t*)0xfe35733f51df717f = t452;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t453;
    *(uint8_t*)0xfe35733f51df717f = t453;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t454;
    *(uint8_t*)0xfe35733f51df717f = t454;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t455;
    *(uint8_t*)0xfe35733f51df717f = t455;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t456;
    *(uint8_t*)0xfe35733f51df717f = t456;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t457;
    *(uint8_t*)0xfe35733f51df717f = t457;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t458;
    *(uint8_t*)0xfe35733f51df717f = t458;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t459;
    *(uint8_t*)0xfe35733f51df717f = t459;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t460;
    *(uint8_t*)0xfe35733f51df717f = t460;
```
