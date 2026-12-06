# Devirtualized pseudocode — chain driver_1403ba3cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba3cf` |
| seed | `0x1d11572e29973993` |
| insns_emulated | `3263` |
| expected_insns | `1025` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22c6bbec4efc36bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 955 |
| raw mem_writes | 5632 |
| stmts after lifting | 2319 |
| constant-only writes before fold | 1114 |
| constant-only writes after fold  | 1114 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.91 |

## Final register state (meta.final_regs)

```
   rax = 0x22c6bbec4efc25bf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x22c6bbec4efc36c1
```

## CSE common sub-expressions

```
    t1 = (v2837 + v2055)
    t2 = (v2900 - v2890)
    t3 = (v2912 + v2904)
    t4 = (v2924 + v2890)
    t5 = concat(v3170, v3171, v3172, v3173, v3174, v3175, v3249, v3250)
    t6 = zext<?>(v4267)
    t7 = zext<?>(v4270)
    t8 = zext<?>(v4278)
    t9 = zext<?>(v4281)
   t10 = (v4289 >> 0x19)
   t11 = zext<?>(v4300)
   t12 = zext<?>(v4303)
   t13 = zext<?>(v4319)
   t14 = zext<?>(v4328)
   t15 = (v4320 << 0x19)
   t16 = (v4282 | v4336)
   t17 = (v4350 >> 0x32)
   t18 = concat(extract<63:16>(v4352), (extract<15:0>(v4352) + zext<?>(v4361)))
   t19 = (v4343 & v4169)
   t20 = zext<?>(v4383)
   t21 = (v4384 << 0x32)
   t22 = (v4375 - v4393)
   t23 = (v4395 + v4386)
   t24 = (v4426 * v2818)
   t25 = zext<?>(v4432)
   t26 = zext<?>(v4437)
   t27 = zext<?>(v4445)
   t28 = zext<?>(v4452)
   t29 = zext<?>(v4461)
   t30 = zext<?>(v4474)
   t31 = zext<?>(v4482)
   t32 = zext<?>(v4490)
   t33 = zext<?>(v4500)
   t34 = zext<?>(v4510)
   t35 = zext<?>(v4518)
   t36 = zext<?>(v4534)
   t37 = zext<?>(v4542)
   t38 = zext<?>(v4553)
   t39 = concat(0x0, (((~(v4570) & ~(v4574)) == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, (((~(v4587) & ~(v4591)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4595)
   t42 = zext<?>(v4606)
   t43 = zext<?>(v4614)
   t44 = zext<?>(v4623)
   t45 = zext<?>(v4632)
   t46 = zext<?>(v4640)
   t47 = zext<?>(v4648)
   t48 = zext<?>(v4658)
   t49 = zext<?>(v4666)
   t50 = zext<?>(v4669)
   t51 = zext<?>(v4677)
   t52 = concat(0x0, (((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4702)
   t54 = concat(0x0, ((v4723 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4727)
   t56 = zext<?>(v4735)
   t57 = concat(0x0, (((~(v4752) & ~(v4756)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4760)
   t59 = zext<?>(v4769)
   t60 = concat(0x0, ((v4790 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4794)
   t62 = zext<?>(v4802)
   t63 = zext<?>(v4810)
   t64 = zext<?>(v4819)
   t65 = zext<?>(v4828)
   t66 = zext<?>(v4837)
   t67 = zext<?>(v4846)
   t68 = zext<?>(v4854)
   t69 = zext<?>(v4862)
   t70 = (v5257 ^ v5253)
   t71 = (v5259 * v5253)
   t72 = (v5270 >> 0x3c)
   t73 = (v5279 >> 0x20)
   t74 = (v5281 >> (zext<64>(extract<7:0>(v5272)) & 0x3f))
   t75 = (v5297 ^ v5295)
   t76 = (v5299 * v5295)
   t77 = (v5310 >> 0x3c)
   t78 = (v5319 >> 0x20)
   t79 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t80 = (v5288 ^ v5266)
   t81 = (v5335 * v5253)
   t82 = (v5328 ^ v5306)
   t83 = (v5346 * v5295)
   t84 = (v5353 ^ v5342)
   t85 = (v5364 ^ v5357)
   t86 = (v5377 ^ v5373)
   t87 = (v5379 * v5373)
   t88 = (v5390 >> 0x3c)
   t89 = (v5399 >> 0x20)
   t90 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t91 = (v5408 ^ v5386)
   t92 = (v5415 * v5373)
   t93 = (v5422 ^ v5342)
   t94 = (v5433 ^ v5426)
   t95 = (v5435 | v5366)
   t96 = concat(extract<63:8>(v5426), ((v5489 == 1) ? 0x1 : 0x0))
   t97 = (v5495 ^ v5493)
   t98 = (v5497 * v5493)
   t99 = (v5508 >> 0x3c)
  t100 = (v5517 >> 0x20)
  t101 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
  t102 = (v5526 ^ v5504)
  t103 = (v5533 * v5493)
  t104 = concat(0x0, (0x1 & ((v5489 == 1) ? 0x1 : 0x0)))
  t105 = (v5540 ^ v5342)
  t106 = concat(0x0, ((v5568 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5575)
  t108 = zext<?>(v5578)
  t109 = (v5601 ^ v5599)
  t110 = (v5603 * v5599)
  t111 = (v5614 >> 0x3c)
  t112 = (v5623 >> 0x20)
  t113 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
  t114 = (v5632 ^ v5610)
  t115 = (v5639 * v5599)
  t116 = (v5646 ^ v5342)
  t117 = (v5650 - v5657)
  t118 = (v5673 + v5665)
  t119 = (v5675 * v5586)
  t120 = (v5693 ^ v5689)
  t121 = (v5695 * v5689)
  t122 = (v5706 >> 0x3c)
  t123 = (v5715 >> 0x20)
  t124 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
  t125 = (v5687 + v5657)
  t126 = (v5724 ^ v5702)
  t127 = (v5739 * v5689)
  t128 = (v5752 ^ v5750)
  t129 = (v5754 * v5750)
  t130 = (v5765 >> 0x3c)
  t131 = (v5774 >> 0x20)
  t132 = (v5776 >> (zext<64>(extract<7:0>(v5767)) & 0x3f))
  t133 = (v5783 ^ v5761)
  t134 = (v5790 * v5750)
  t135 = (v5797 ^ v5746)
  t136 = (v5808 ^ v5801)
  t137 = (v5819 ^ v5817)
  t138 = (v5821 * v5817)
  t139 = (v5832 >> 0x3c)
  t140 = (v5841 >> 0x20)
  t141 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
  t142 = (v5850 ^ v5828)
  t143 = (v5857 * v5817)
  t144 = (v5864 ^ v5746)
  t145 = (v5877 ^ v5875)
  t146 = (v5881 * v5875)
  t147 = (v5892 >> 0x3c)
  t148 = (v5901 >> 0x20)
  t149 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
  t150 = (v5917 ^ v5868)
  t151 = (v5919 | v5810)
  t152 = (v5910 ^ v5888)
  t153 = (v5933 * v5875)
  t154 = (v5940 ^ v5746)
  t155 = (v5951 ^ v5944)
  t156 = (v5973 - v5731)
  t157 = (v5953 | v5926)
  t158 = concat(0x0, ((v6012 == 1) ? 0x1 : 0x0))
  t159 = (v6020 ^ v6018)
  t160 = (v6022 * v6018)
  t161 = (v6033 >> 0x3c)
  t162 = (v6042 >> 0x20)
  t163 = (v6044 >> (zext<64>(extract<7:0>(v6035)) & 0x3f))
  t164 = zext<?>(v6058)
  t165 = (v6051 ^ v6029)
  t166 = (v6077 * v6018)
  t167 = (v6084 ^ v5746)
  t168 = (v6106 - v5731)
  t169 = (v6108 - v5996)
  t170 = (v6141 ^ v6137)
  t171 = (v6143 * v6137)
  t172 = (v6154 >> 0x3c)
  t173 = (v6163 >> 0x20)
  t174 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
  t175 = (v6179 + v6129)
  t176 = (v6172 ^ v6150)
  t177 = (v6189 * v6137)
  t178 = (v6202 ^ v6200)
  t179 = (v6204 * v6200)
  t180 = (v6215 >> 0x3c)
  t181 = (v6224 >> 0x20)
  t182 = (v6226 >> (zext<64>(extract<7:0>(v6217)) & 0x3f))
  t183 = (v6233 ^ v6211)
  t184 = (v6240 * v6200)
  t185 = (v6196 ^ v6247)
  t186 = (v6258 ^ v6251)
  t187 = (v6269 ^ v6267)
  t188 = (v6271 * v6267)
  t189 = (v6282 >> 0x3c)
  t190 = (v6291 >> 0x20)
  t191 = (v6293 >> (zext<64>(extract<7:0>(v6284)) & 0x3f))
  t192 = (v6300 ^ v6278)
  t193 = (v6307 * v6267)
  t194 = (v6314 ^ v6247)
  t195 = (v6325 ^ v6318)
  t196 = (v6181 * v6059)
  t197 = (v5996 + v6334)
  t198 = (v6349 + v6116)
  t199 = (v6359 - v6351)
  t200 = (v6327 | v6260)
  t201 = concat(extract<63:8>(v6260), ((v6391 == 1) ? 0x1 : 0x0))
  t202 = (v6397 ^ v6395)
  t203 = (v6399 * v6395)
  t204 = (v6410 >> 0x3c)
  t205 = (v6419 >> 0x20)
  t206 = (v6421 >> (zext<64>(extract<7:0>(v6412)) & 0x3f))
  t207 = concat(extract<63:8>(v6260), 0x0)
  t208 = (v6428 ^ v6406)
  t209 = (v6455 * v6395)
  t210 = (v6462 ^ v6247)
  t211 = concat(0x0, ((v6488 == 1) ? 0x1 : 0x0))
  t212 = (v6496 ^ v6494)
  t213 = (v6498 * v6494)
  t214 = (v6509 >> 0x3c)
  t215 = (v6518 >> 0x20)
  t216 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
  t217 = (v6527 ^ v6505)
  t218 = (v6554 * v6494)
  t219 = (v6561 ^ v6247)
  t220 = (v6583 - v5731)
  t221 = (v6585 - v5996)
  t222 = (v6593 - v6334)
  t223 = (v6617 + v6609)
  t224 = (v6351 + v2792)
  t225 = (v6643 + v6635)
  t226 = (v6704 & 0xffffffffffff0000)
  t227 = (v6713 | v6706)
  t228 = (v6702 - v6715)
  t229 = (v6746 - v6738)
  t230 = (v6722 - v6773)
  t231 = (v6815 - v5117)
  t232 = (v6825 + v6817)
  t233 = (v6827 * v6843)
  t234 = (v6886 * v6894)
  t235 = (v6876 - v6896)
  t236 = (v6919 + v6911)
  t237 = (v6911 - v6931)
  t238 = (v6954 + v6946)
  t239 = (v6956 * v6843)
  t240 = (v6843 | v6929)
  t241 = (v6802 * v6894)
  t242 = (v6680 - v6738)
  t243 = (v7003 - v6781)
  t244 = (v7011 - v6986)
  t245 = (v7027 + v7019)
  t246 = (v7141 & 0xffffffffffffff00)
  t247 = (v7158 | v7001)
  t248 = (v7160 | v6979)
  t249 = (v7183 * v7139)
  t250 = (v7139 - v7150)
  t251 = (v7215 - v7207)
  t252 = (v7029 * v6979)
  t253 = (v7246 * v6979)
  t254 = (v6979 | v7167)
  t255 = (v7195 - v7276)
  t256 = (v6845 + v5117)
  t257 = (v7311 - v7292)
  t258 = (v7338 - v7292)
  t259 = (v7356 + v7348)
  t260 = (v6946 - v6964)
  t261 = (v7385 + v7377)
  t262 = (v7418 + v7410)
  t263 = (v7428 - v3005)
  t264 = (v7430 * v7176)
  t265 = -(v7477)
  t266 = (v7269 * v7284)
  t267 = (v7185 - v7207)
  t268 = (v7557 - v7225)
  t269 = (v7565 - v7553)
  t270 = (v7284 - v7553)
  t271 = (v7644 + v6738)
  t272 = (v7654 - v7656)
  t273 = (v7646 + v7656)
  t274 = (v7658 - v7240)
  t275 = (v7666 + v7240)
  t276 = (v7730 - v7732)
  t277 = (v7732 + v7742)
  t278 = (v7734 - v7742)
  t279 = (v7785 - v7783)
  t280 = (v7462 * v7787)
  t281 = (v7795 + v7783)
  t282 = (v7927 + v7207)
  t283 = (v7929 + v7553)
  t284 = (v7972 + v2792)
  t285 = (v7992 + v7990)
  t286 = (v8029 + v6896)
  t287 = (v8037 + v6931)
  t288 = (v8045 + v6964)
  t289 = (v8077 + v8069)
  t290 = (v8079 + v6657)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2403)
  t355 = extract<55:48>(v2403)
  t356 = extract<47:40>(v2403)
  t357 = extract<39:32>(v2403)
  t358 = extract<31:24>(v2403)
  t359 = extract<23:16>(v2403)
  t360 = extract<15:8>(v2403)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2805)
  t376 = extract<55:48>(v2805)
  t377 = extract<47:40>(v2805)
  t378 = extract<39:32>(v2805)
  t379 = extract<31:24>(v2805)
  t380 = extract<23:16>(v2805)
  t381 = extract<15:8>(v2805)
  t382 = extract<63:56>(v2818)
  t383 = extract<55:48>(v2818)
  t384 = extract<47:40>(v2818)
  t385 = extract<39:32>(v2818)
  t386 = extract<31:24>(v2818)
  t387 = extract<23:16>(v2818)
  t388 = extract<15:8>(v2818)
  t389 = extract<63:56>(v2877)
  t390 = extract<55:48>(v2877)
  t391 = extract<47:40>(v2877)
  t392 = extract<39:32>(v2877)
  t393 = extract<31:24>(v2877)
  t394 = extract<23:16>(v2877)
  t395 = extract<15:8>(v2877)
  t396 = extract<63:56>(v2949)
  t397 = extract<55:48>(v2949)
  t398 = extract<47:40>(v2949)
  t399 = extract<39:32>(v2949)
  t400 = extract<31:24>(v2949)
  t401 = extract<23:16>(v2949)
  t402 = extract<15:8>(v2949)
  t403 = extract<63:56>(v2964)
  t404 = extract<55:48>(v2964)
  t405 = extract<47:40>(v2964)
  t406 = extract<39:32>(v2964)
  t407 = extract<31:24>(v2964)
  t408 = extract<23:16>(v2964)
  t409 = extract<15:8>(v2964)
  t410 = extract<63:56>(v3005)
  t411 = extract<55:48>(v3005)
  t412 = extract<47:40>(v3005)
  t413 = extract<39:32>(v3005)
  t414 = extract<31:24>(v3005)
  t415 = extract<23:16>(v3005)
  t416 = extract<15:8>(v3005)
  t417 = extract<63:56>(v3018)
  t418 = extract<55:48>(v3018)
  t419 = extract<47:40>(v3018)
  t420 = extract<39:32>(v3018)
  t421 = extract<31:24>(v3018)
  t422 = extract<23:16>(v3018)
  t423 = extract<15:8>(v3018)
  t424 = extract<63:56>(v2831)
  t425 = extract<55:48>(v2831)
  t426 = extract<47:40>(v2831)
  t427 = extract<39:32>(v2831)
  t428 = extract<31:24>(v2831)
  t429 = extract<23:16>(v2831)
  t430 = extract<15:8>(v2831)
  t431 = extract<63:56>(v2990)
  t432 = extract<55:48>(v2990)
  t433 = extract<47:40>(v2990)
  t434 = extract<39:32>(v2990)
  t435 = extract<31:24>(v2990)
  t436 = extract<23:16>(v2990)
  t437 = extract<15:8>(v2990)
  t438 = extract<31:0>(v4265)
  t439 = (v4267 & 0x1ffffff)
  t440 = extract<31:0>((0x1c + v4265))
  t441 = (v4278 & 0x1ffffff)
  t442 = extract<31:0>(v4293)
  t443 = (v4300 & 0x1ffffff)
  t444 = (v4281 - v4270)
  t445 = (extract<31:0>(v4293) + zext<?>(v4313))
  t446 = (0x1ffffff & v4319)
  t447 = (v4328 - v4303)
  t448 = (extract<15:0>(v4352) + zext<?>(v4361))
  t449 = zext<?>(v4382)
  t450 = concat(v3174, v3175, v3249, v3250)
  t451 = (v4432 & extract<31:0>(v4428))
  t452 = extract<31:0>((v4433 + v4428))
  t453 = (v4445 - v4437)
  t454 = (v4452 - v4437)
  t455 = (v4432 & 0x7ff)
  t456 = (v4445 & 0x7ff)
  t457 = (v4461 & 0x7ff)
  t458 = (v4432 >> 0xb)
  t459 = (v4500 & 0x7ff)
  t460 = extract<31:0>(v4448)
  t461 = extract<63:56>(v4448)
  t462 = extract<55:48>(v4448)
  t463 = extract<47:40>(v4448)
  t464 = extract<39:32>(v4448)
  t465 = extract<31:24>(v4448)
  t466 = extract<23:16>(v4448)
  t467 = extract<15:8>(v4448)
  t468 = (v4518 >> 0xb)
  t469 = (v4500 + v4534)
  t470 = (v4437 >> 0xa)
  t471 = (extract<15:0>(v4474) - extract<15:0>(v4482))
  t472 = (extract<15:0>(v4490) - extract<15:0>(v4482))
  t473 = (v4542 + extract<31:0>(v4576))
  t474 = (v4595 & 0x7ff)
  t475 = (v4595 - v4553)
  t476 = (v4614 - extract<31:0>(v4593))
  t477 = (0x7ff & v4623)
  t478 = (v4623 << 0xb)
  t479 = (v4640 | v4490)
  t480 = (v4432 >> 0x16)
  t481 = extract<31:0>(v4521)
  t482 = (v4666 >> 0x16)
  t483 = (v4437 >> 0x15)
  t484 = (extract<15:0>(v4510) - extract<15:0>(v4606))
  t485 = (v4534 + extract<31:0>(v4576))
  t486 = (v4702 & 0x7ff)
  t487 = (extract<31:0>(v4725) & extract<31:0>(v4576))
  t488 = (v4727 | extract<31:0>(v4700))
  t489 = (extract<15:0>(v4632) - extract<15:0>(v4606))
  t490 = (v4553 + extract<31:0>(v4593))
  t491 = -(v4760)
  t492 = (v4769 & 0x7ff)
  t493 = (extract<31:0>(v4792) & extract<31:0>(v4593))
  t494 = (v4794 | extract<31:0>(v4758))
  t495 = (v4802 + v4677)
  t496 = (v4669 + v4658)
  t497 = (v4819 + v4735)
  t498 = (v4828 - v4810)
  t499 = (v4837 << 0x16)
  t500 = (v4648 & 0x3fffff)
  t501 = (v4854 | v4846)
  t502 = extract<31:24>(v4862)
  t503 = extract<23:16>(v4862)
  t504 = extract<15:8>(v4862)
  t505 = (v5553 - v5560)
  t506 = (0x1 & ((v5489 == 1) ? 0x1 : 0x0))
  t507 = zext<?>(v5574)
  t508 = (extract<31:0>(v5572) & v5575)
  t509 = extract<63:56>(v5579)
  t510 = extract<55:48>(v5579)
  t511 = extract<47:40>(v5579)
  t512 = extract<39:32>(v5579)
  t513 = extract<31:24>(v5578)
  t514 = extract<23:16>(v5578)
  t515 = extract<15:8>(v5578)
  t516 = (extract<31:0>(v6016) & 0x1)
  t517 = extract<63:56>(v6059)
  t518 = extract<55:48>(v6059)
  t519 = extract<47:40>(v6059)
  t520 = extract<39:32>(v6059)
  t521 = extract<31:24>(v6058)
  t522 = extract<23:16>(v6058)
  t523 = extract<15:8>(v6058)
  t524 = extract<63:56>(v6088)
  t525 = extract<55:48>(v6088)
  t526 = extract<47:40>(v6088)
  t527 = extract<39:32>(v6088)
  t528 = extract<31:24>(v6088)
  t529 = extract<23:16>(v6088)
  t530 = extract<15:8>(v6088)
  t531 = extract<63:56>(v5731)
  t532 = extract<55:48>(v5731)
  t533 = extract<47:40>(v5731)
  t534 = extract<39:32>(v5731)
  t535 = extract<31:24>(v5731)
  t536 = extract<23:16>(v5731)
  t537 = extract<15:8>(v5731)
  t538 = (v6466 - v6473)
  t539 = extract<63:56>(v6565)
  t540 = extract<55:48>(v6565)
  t541 = extract<47:40>(v6565)
  t542 = extract<39:32>(v6565)
  t543 = extract<31:24>(v6565)
  t544 = extract<23:16>(v6565)
  t545 = extract<15:8>(v6565)
  t546 = extract<63:56>(v6657)
  t547 = extract<55:48>(v6657)
  t548 = extract<47:40>(v6657)
  t549 = extract<39:32>(v6657)
  t550 = extract<31:24>(v6657)
  t551 = extract<23:16>(v6657)
  t552 = extract<15:8>(v6657)
  t553 = extract<63:56>(v6738)
  t554 = extract<55:48>(v6738)
  t555 = extract<47:40>(v6738)
  t556 = extract<39:32>(v6738)
  t557 = extract<31:24>(v6738)
  t558 = extract<23:16>(v6738)
  t559 = extract<15:8>(v6738)
  t560 = extract<63:56>(v6769)
  t561 = extract<55:48>(v6769)
  t562 = extract<47:40>(v6769)
  t563 = extract<39:32>(v6769)
  t564 = extract<31:24>(v6769)
  t565 = extract<23:16>(v6769)
  t566 = extract<15:8>(v6769)
  t567 = extract<63:56>(v6794)
  t568 = extract<55:48>(v6794)
  t569 = extract<47:40>(v6794)
  t570 = extract<39:32>(v6794)
  t571 = extract<31:24>(v6794)
  t572 = extract<23:16>(v6794)
  t573 = extract<15:8>(v6794)
  t574 = extract<63:56>(v6896)
  t575 = extract<55:48>(v6896)
  t576 = extract<47:40>(v6896)
  t577 = extract<39:32>(v6896)
  t578 = extract<31:24>(v6896)
  t579 = extract<23:16>(v6896)
  t580 = extract<15:8>(v6896)
  t581 = extract<63:56>(v6931)
  t582 = extract<55:48>(v6931)
  t583 = extract<47:40>(v6931)
  t584 = extract<39:32>(v6931)
  t585 = extract<31:24>(v6931)
  t586 = extract<23:16>(v6931)
  t587 = extract<15:8>(v6931)
  t588 = extract<63:56>(v6964)
  t589 = extract<55:48>(v6964)
  t590 = extract<47:40>(v6964)
  t591 = extract<39:32>(v6964)
  t592 = extract<31:24>(v6964)
  t593 = extract<23:16>(v6964)
  t594 = extract<15:8>(v6964)
  t595 = extract<63:56>(v6986)
  t596 = extract<55:48>(v6986)
  t597 = extract<47:40>(v6986)
  t598 = extract<39:32>(v6986)
  t599 = extract<31:24>(v6986)
  t600 = extract<23:16>(v6986)
  t601 = extract<15:8>(v6986)
  t602 = extract<63:56>(v7225)
  t603 = extract<55:48>(v7225)
  t604 = extract<47:40>(v7225)
  t605 = extract<39:32>(v7225)
  t606 = extract<31:24>(v7225)
  t607 = extract<23:16>(v7225)
  t608 = extract<15:8>(v7225)
  t609 = extract<63:56>(v7254)
  t610 = extract<55:48>(v7254)
  t611 = extract<47:40>(v7254)
  t612 = extract<39:32>(v7254)
  t613 = extract<31:24>(v7254)
  t614 = extract<23:16>(v7254)
  t615 = extract<15:8>(v7254)
  t616 = extract<63:56>(v7292)
  t617 = extract<55:48>(v7292)
  t618 = extract<47:40>(v7292)
  t619 = extract<39:32>(v7292)
  t620 = extract<31:24>(v7292)
  t621 = extract<23:16>(v7292)
  t622 = extract<15:8>(v7292)
  t623 = extract<63:56>(v7358)
  t624 = extract<55:48>(v7358)
  t625 = extract<47:40>(v7358)
  t626 = extract<39:32>(v7358)
  t627 = extract<31:24>(v7358)
  t628 = extract<23:16>(v7358)
  t629 = extract<15:8>(v7358)
  t630 = extract<63:56>(v7438)
  t631 = extract<55:48>(v7438)
  t632 = extract<47:40>(v7438)
  t633 = extract<39:32>(v7438)
  t634 = extract<31:24>(v7438)
  t635 = extract<23:16>(v7438)
  t636 = extract<15:8>(v7438)
  t637 = extract<63:56>(v7706)
  t638 = extract<55:48>(v7706)
  t639 = extract<47:40>(v7706)
  t640 = extract<39:32>(v7706)
  t641 = extract<31:24>(v7706)
  t642 = extract<23:16>(v7706)
  t643 = extract<15:8>(v7706)
  t644 = extract<63:56>(v7702)
  t645 = extract<55:48>(v7702)
  t646 = extract<47:40>(v7702)
  t647 = extract<39:32>(v7702)
  t648 = extract<31:24>(v7702)
  t649 = extract<23:16>(v7702)
  t650 = extract<15:8>(v7702)
  t651 = extract<63:56>(v7764)
  t652 = extract<55:48>(v7764)
  t653 = extract<47:40>(v7764)
  t654 = extract<39:32>(v7764)
  t655 = extract<31:24>(v7764)
  t656 = extract<23:16>(v7764)
  t657 = extract<15:8>(v7764)
  t658 = extract<63:56>(v7799)
  t659 = extract<55:48>(v7799)
  t660 = extract<47:40>(v7799)
  t661 = extract<39:32>(v7799)
  t662 = extract<31:24>(v7799)
  t663 = extract<23:16>(v7799)
  t664 = extract<15:8>(v7799)
  t665 = extract<63:56>(v7838)
  t666 = extract<55:48>(v7838)
  t667 = extract<47:40>(v7838)
  t668 = extract<39:32>(v7838)
  t669 = extract<31:24>(v7838)
  t670 = extract<23:16>(v7838)
  t671 = extract<15:8>(v7838)
  t672 = extract<63:56>(v7953)
  t673 = extract<55:48>(v7953)
  t674 = extract<47:40>(v7953)
  t675 = extract<39:32>(v7953)
  t676 = extract<31:24>(v7953)
  t677 = extract<23:16>(v7953)
  t678 = extract<15:8>(v7953)
  t679 = extract<63:56>(v8002)
  t680 = extract<55:48>(v8002)
  t681 = extract<47:40>(v8002)
  t682 = extract<39:32>(v8002)
  t683 = extract<31:24>(v8002)
  t684 = extract<23:16>(v8002)
  t685 = extract<15:8>(v8002)
  t686 = extract<7:0>(v8155)
  t687 = (0x2 * extract<7:0>(v8155))
  t688 = (0x3 * extract<7:0>(v8155))
  t689 = (0x4 * extract<7:0>(v8155))
  t690 = (0x5 * extract<7:0>(v8155))
  t691 = (0x6 * extract<7:0>(v8155))
  t692 = (0x7 * extract<7:0>(v8155))
  t693 = (0x8 * extract<7:0>(v8155))
  t694 = (0x9 * extract<7:0>(v8155))
  t695 = (0xa * extract<7:0>(v8155))
  t696 = (0xb * extract<7:0>(v8155))
  t697 = (0xc * extract<7:0>(v8155))
  t698 = (0xd * extract<7:0>(v8155))
  t699 = (0xe * extract<7:0>(v8155))
  t700 = (0xf * extract<7:0>(v8155))
  t701 = (0x10 * extract<7:0>(v8155))
  t702 = (0x11 * extract<7:0>(v8155))
  t703 = (0x12 * extract<7:0>(v8155))
  t704 = (0x13 * extract<7:0>(v8155))
  t705 = (0x14 * extract<7:0>(v8155))
  t706 = (0x15 * extract<7:0>(v8155))
  t707 = (0x16 * extract<7:0>(v8155))
  t708 = (0x17 * extract<7:0>(v8155))
  t709 = (0x18 * extract<7:0>(v8155))
  t710 = (0x19 * extract<7:0>(v8155))
  t711 = (0x1a * extract<7:0>(v8155))
  t712 = (0x1b * extract<7:0>(v8155))
  t713 = (0x1c * extract<7:0>(v8155))
  t714 = (0x1d * extract<7:0>(v8155))
  t715 = (0x1e * extract<7:0>(v8155))
  t716 = (0x1f * extract<7:0>(v8155))
  t717 = (0x20 * extract<7:0>(v8155))
  t718 = (0x21 * extract<7:0>(v8155))
  t719 = (0x22 * extract<7:0>(v8155))
  t720 = (0x23 * extract<7:0>(v8155))
  t721 = (0x24 * extract<7:0>(v8155))
  t722 = (0x25 * extract<7:0>(v8155))
  t723 = (0x26 * extract<7:0>(v8155))
  t724 = (0x27 * extract<7:0>(v8155))
  t725 = (0x28 * extract<7:0>(v8155))
  t726 = (0x29 * extract<7:0>(v8155))
  t727 = (0x2a * extract<7:0>(v8155))
  t728 = (0x2b * extract<7:0>(v8155))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417c34fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400ece2a: mov rbp, rsp
    rbp = v2770;

    // 0x1400ece34: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1400ece3f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1400ece4b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1400ece54: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1400ece59: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1400ece92: mov r14, r8
    r14 = v2873;

    // 0x1400ece95: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400ecea4: add rdx, qword ptr [r12 + 0x100]
    rdx = t1;

    // 0x1400eceb3: mov rsi, rdi
    rsi = v2898;

    // 0x1400eceb6: mov r9, rdi
    r9 = v2898;

    // 0x1400eceb9: sub rsi, rdx
    rsi = t2;

    // 0x1400ecec6: add r8, rsi
    r8 = t3;

    // 0x1400ecec9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1400eced1: imul r8, r14
    r8 = v2914;

    // 0x1400eced5: add r8, rdx
    r8 = t4;

    // 0x1400eced8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1400ecee7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1400ecef6: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1400ecefe: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1400ecf19: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1400ecf30: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400ecf3f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1400ecf6e: mov rsi, r9
    rsi = v2902;

    // 0x1400ecf74: mov r9, rsi
    r9 = v3057;

    // 0x1400ecf87: imul r10, r14
    r10 = v3077;

    // 0x1400ecfac: mov r8, rsi
    r8 = v3057;

    // 0x1400ecfbf: imul r9, r14
    r9 = v3139;

    // 0x1400ecfe4: mov rdx, rsi
    rdx = v3057;

    // 0x1400ecff7: imul r8, r14
    r8 = v3201;

    // 0x1400ed02c: mov rax, rsi
    rax = v3057;

    // 0x1400ed056: mov r9, r8
    r9 = v3299;

    // 0x1400ed060: imul rax, rdx
    rax = v3274;

    // 0x1400ed088: mov r8, r11
    r8 = v2833;

    // 0x1400ed09b: imul rdx, r14
    rdx = v3384;

    // 0x1400ed0c3: imul rcx, r9
    rcx = v3434;

    // 0x1400ed0fc: add rdx, rax
    rdx = v3510;

    // 0x1400ed12d: mov r8, rcx
    r8 = v3569;

    // 0x1400ed135: mov rax, rbx
    rax = v2962;

    // 0x1400ed13c: mov rcx, rbx
    rcx = v2962;

    // 0x1400ed150: mov rdi, r15
    rdi = v3617;

    // 0x1400ed15e: mov rsi, r10
    rsi = v3630;

    // 0x1400ed173: add rsi, r12
    rsi = v3654;

    // 0x1400ed176: mov r13, rsi
    r13 = v3658;

    // 0x1400ed179: add rsi, rdi
    rsi = v3623;

    // 0x1400ed17c: imul r8, r14
    r8 = v3577;

    // 0x1400ed1dd: mov rax, qword ptr [rbp - 0x50]
    rax = v2962;

    // 0x1400ed1f7: mov rcx, rdi
    rcx = v3700;

    // 0x1400ed291: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3335;

    // 0x1400ed295: mov rax, qword ptr [rax + rsi]
    rax = t5;

    // 0x1400ed2e9: imul rsi, qword ptr [rbp - 8]
    rsi = v4222;

    // 0x1400ed2ff: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2949;

    // 0x1400ed306: mov ecx, esi
    rcx = t6;

    // 0x1400ed308: and ecx, ebx
    rcx = t7;

    // 0x1400ed30a: lea r8d, [rsi + 0x1c]
    r8 = t8;

    // 0x1400ed30e: and r8d, ebx
    r8 = t9;

    // 0x1400ed311: mov rdx, rsi
    rdx = v4265;

    // 0x1400ed314: mov rdi, rsi
    rdi = v4265;

    // 0x1400ed317: shr rdx, 0x19
    rdx = t10;

    // 0x1400ed31b: mov esi, edx
    rsi = t11;

    // 0x1400ed31d: and esi, ebx
    rsi = t12;

    // 0x1400ed322: adc edx, 0
    rdx = t13;

    // 0x1400ed325: and ebx, edx
    rbx = t14;

    // 0x1400ed327: shl rdx, 0x19
    rdx = t15;

    // 0x1400ed32b: or r8, rdx
    r8 = t16;

    // 0x1400ed32e: mov rcx, rdi
    rcx = v4291;

    // 0x1400ed331: shr rcx, 0x32
    rcx = t17;

    // 0x1400ed337: adc cx, 0
    rcx = t18;

    // 0x1400ed33b: and r8, rax
    r8 = t19;

    // 0x1400ed33e: movzx eax, cx
    rax = t20;

    // 0x1400ed341: shl rax, 0x32
    rax = t21;

    // 0x1400ed34c: sub r8, rdx
    r8 = t22;

    // 0x1400ed34f: add r8, rax
    r8 = t23;

    // 0x1400ed365: imul rcx, qword ptr [rbp - 0x60]
    rcx = t24;

    // 0x1400ed36a: mov r10d, dword ptr [r8 + rdx]
    r10 = t25;

    // 0x1400ed36e: mov eax, r10d
    rax = t25;

    // 0x1400ed371: and eax, ecx
    rax = t26;

    // 0x1400ed373: lea r8d, [r10 + rcx]
    r8 = t27;

    // 0x1400ed377: mov rsi, rcx
    rsi = v4428;

    // 0x1400ed37a: mov r14d, r8d
    r14 = t27;

    // 0x1400ed37d: sub r8d, eax
    r8 = t28;

    // 0x1400ed380: sub r8d, eax
    r8 = t29;

    // 0x1400ed388: mov ebx, r10d
    rbx = t25;

    // 0x1400ed38b: and ebx, ecx
    rbx = t30;

    // 0x1400ed38d: and r14d, ecx
    r14 = t31;

    // 0x1400ed390: and r8d, ecx
    r8 = t32;

    // 0x1400ed393: mov edx, r10d
    rdx = t25;

    // 0x1400ed396: shr edx, 0xb
    rdx = t33;

    // 0x1400ed399: mov r15d, edx
    r15 = t33;

    // 0x1400ed39c: and r15d, ecx
    r15 = t34;

    // 0x1400ed39f: mov r9d, esi
    r9 = t35;

    // 0x1400ed3a2: mov rdi, rsi
    rdi = v4448;

    // 0x1400ed3ac: shr r9d, 0xb
    r9 = t36;

    // 0x1400ed3b0: add edx, r9d
    rdx = t37;

    // 0x1400ed3b3: mov esi, eax
    rsi = t26;

    // 0x1400ed3b5: shr esi, 0xa
    rsi = t38;

    // 0x1400ed3bf: seta r11b
    r11 = t39;

    // 0x1400ed3c9: seta bl
    rbx = t40;

    // 0x1400ed3cc: add edx, r11d
    rdx = t41;

    // 0x1400ed3cf: mov r12d, edx
    r12 = t41;

    // 0x1400ed3d2: and r12d, ecx
    r12 = t42;

    // 0x1400ed3d5: sub edx, esi
    rdx = t43;

    // 0x1400ed3d7: sub edx, ebx
    rdx = t44;

    // 0x1400ed3d9: and ecx, edx
    rcx = t45;

    // 0x1400ed3db: shl edx, 0xb
    rdx = t46;

    // 0x1400ed3de: or edx, r8d
    rdx = t47;

    // 0x1400ed3e1: mov r14d, r10d
    r14 = t25;

    // 0x1400ed3e4: shr r14d, 0x16
    r14 = t48;

    // 0x1400ed3e8: mov r8d, edi
    r8 = t49;

    // 0x1400ed3eb: shr r8d, 0x16
    r8 = t50;

    // 0x1400ed3ef: shr eax, 0x15
    rax = t51;

    // 0x1400ed3f9: seta r13b
    r13 = t52;

    // 0x1400ed3fd: add r9d, r11d
    r9 = t53;

    // 0x1400ed40a: sete r15b
    r15 = t54;

    // 0x1400ed40e: and r15d, r11d
    r15 = t55;

    // 0x1400ed411: or r15d, r13d
    r15 = t56;

    // 0x1400ed41b: seta r9b
    r9 = t57;

    // 0x1400ed41f: add esi, ebx
    rsi = t58;

    // 0x1400ed421: neg esi
    rsi = t59;

    // 0x1400ed42b: sete cl
    rcx = t60;

    // 0x1400ed42e: and ecx, ebx
    rcx = t61;

    // 0x1400ed430: or ecx, r9d
    rcx = t62;

    // 0x1400ed433: add ecx, eax
    rcx = t63;

    // 0x1400ed435: add r8d, r14d
    r8 = t64;

    // 0x1400ed438: add r8d, r15d
    r8 = t65;

    // 0x1400ed43b: sub r8d, ecx
    r8 = t66;

    // 0x1400ed43e: shl r8d, 0x16
    r8 = t67;

    // 0x1400ed442: and edx, 0x3fffff
    rdx = t68;

    // 0x1400ed448: or edx, r8d
    rdx = t69;

    // 0x1400ed458: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3033;

    // 0x1400ed45c: mov r8, rsi
    r8 = v4879;

    // 0x1400ed45f: xor r8, rax
    r8 = v4877;

    // 0x1400ed466: mov rcx, r8
    rcx = v4890;

    // 0x1400ed46d: mov rdi, r8
    rdi = v4890;

    // 0x1400ed481: mov r11, rsi
    r11 = v4879;

    // 0x1400ed484: mov rdx, rsi
    rdx = v4879;

    // 0x1400ed487: xor r11, r9
    r11 = v4919;

    // 0x1400ed48e: mov rcx, r11
    rcx = v4932;

    // 0x1400ed495: mov rsi, r11
    rsi = v4932;

    // 0x1400ed4b7: mov r9, rdx
    r9 = v4923;

    // 0x1400ed4ba: xor r9, r8
    r9 = v4983;

    // 0x1400ed4c1: mov rcx, r9
    rcx = v4994;

    // 0x1400ed4c8: mov rax, r9
    rax = v4994;

    // 0x1400ed4e6: mov r9, rdx
    r9 = v4923;

    // 0x1400ed4e9: xor r9, r8
    r9 = v5041;

    // 0x1400ed4f0: mov rcx, r9
    rcx = v5052;

    // 0x1400ed4f7: mov r11, r9
    r11 = v5052;

    // 0x1400ed54b: mov r9, rdx
    r9 = v4923;

    // 0x1400ed54e: xor r9, r8
    r9 = v5161;

    // 0x1400ed555: mov rcx, r9
    rcx = v5172;

    // 0x1400ed55c: mov r11, r9
    r11 = v5172;

    // 0x1400ed587: mov r15, rcx
    r15 = v5233;

    // 0x1400ed59b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3005;

    // 0x1400ed5a2: mov r9, rdi
    r9 = v5255;

    // 0x1400ed5a5: xor r9, r8
    r9 = t70;

    // 0x1400ed5a8: imul r9, r8
    r9 = t71;

    // 0x1400ed5ac: mov rcx, r9
    rcx = v5266;

    // 0x1400ed5af: shr rcx, 0x3c
    rcx = t72;

    // 0x1400ed5b3: mov rsi, r9
    rsi = v5266;

    // 0x1400ed5b6: shr rsi, 0x20
    rsi = t73;

    // 0x1400ed5ba: shr rsi, cl
    rsi = t74;

    // 0x1400ed5c7: mov rbx, rdi
    rbx = v5255;

    // 0x1400ed5ca: xor rbx, r11
    rbx = t75;

    // 0x1400ed5cd: imul rbx, r11
    rbx = t76;

    // 0x1400ed5d1: mov rcx, rbx
    rcx = v5306;

    // 0x1400ed5d4: shr rcx, 0x3c
    rcx = t77;

    // 0x1400ed5d8: mov r14, rbx
    r14 = v5306;

    // 0x1400ed5db: shr r14, 0x20
    r14 = t78;

    // 0x1400ed5df: shr r14, cl
    r14 = t79;

    // 0x1400ed5e2: xor rsi, r9
    rsi = t80;

    // 0x1400ed5e5: imul rsi, r8
    rsi = t81;

    // 0x1400ed5e9: xor r14, rbx
    r14 = t82;

    // 0x1400ed5ec: imul r14, r11
    r14 = t83;

    // 0x1400ed5f0: xor r14, rsi
    r14 = t84;

    // 0x1400ed5fd: xor r9, r14
    r9 = t85;

    // 0x1400ed60a: mov rdx, rdi
    rdx = v5255;

    // 0x1400ed60d: mov r11, rdi
    r11 = v5255;

    // 0x1400ed610: xor r11, r8
    r11 = t86;

    // 0x1400ed613: imul r11, r8
    r11 = t87;

    // 0x1400ed617: mov rcx, r11
    rcx = v5386;

    // 0x1400ed61a: shr rcx, 0x3c
    rcx = t88;

    // 0x1400ed61e: mov rbx, r11
    rbx = v5386;

    // 0x1400ed621: shr rbx, 0x20
    rbx = t89;

    // 0x1400ed625: shr rbx, cl
    rbx = t90;

    // 0x1400ed628: xor rbx, r11
    rbx = t91;

    // 0x1400ed62b: imul rbx, r8
    rbx = t92;

    // 0x1400ed62f: xor rbx, rsi
    rbx = t93;

    // 0x1400ed63c: xor rcx, rbx
    rcx = t94;

    // 0x1400ed643: mov r15, qword ptr [rbp - 0x38]
    r15 = v3372;

    // 0x1400ed64a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2875;

    // 0x1400ed662: sub r8, rax
    r8 = v5470;

    // 0x1400ed665: imul r8, rdi
    r8 = v5472;

    // 0x1400ed669: or rcx, r9
    rcx = t95;

    // 0x1400ed66c: sete bl
    rbx = t96;

    // 0x1400ed679: mov r11, rdx
    r11 = v5375;

    // 0x1400ed67c: xor r11, r9
    r11 = t97;

    // 0x1400ed67f: imul r11, r9
    r11 = t98;

    // 0x1400ed683: mov rcx, r11
    rcx = v5504;

    // 0x1400ed686: shr rcx, 0x3c
    rcx = t99;

    // 0x1400ed68a: mov r14, r11
    r14 = v5504;

    // 0x1400ed68d: shr r14, 0x20
    r14 = t100;

    // 0x1400ed691: shr r14, cl
    r14 = t101;

    // 0x1400ed694: xor r14, r11
    r14 = t102;

    // 0x1400ed697: imul r14, r9
    r14 = t103;

    // 0x1400ed69b: mov rdi, r12
    rdi = v5450;

    // 0x1400ed69e: and dil, bl
    rdi = t104;

    // 0x1400ed6a1: xor r14, rsi
    r14 = t105;

    // 0x1400ed6b7: sete r9b
    r9 = t106;

    // 0x1400ed6bb: movzx ecx, dil
    rcx = t107;

    // 0x1400ed6bf: and r9d, ecx
    r9 = t108;

    // 0x1400ed6c2: mov rdi, r9
    rdi = v5579;

    // 0x1400ed6d3: mov r11, rdx
    r11 = v5375;

    // 0x1400ed6d6: xor r11, r9
    r11 = t109;

    // 0x1400ed6d9: imul r11, r9
    r11 = t110;

    // 0x1400ed6dd: mov rcx, r11
    rcx = v5610;

    // 0x1400ed6e0: shr rcx, 0x3c
    rcx = t111;

    // 0x1400ed6e4: mov rbx, r11
    rbx = v5610;

    // 0x1400ed6e7: shr rbx, 0x20
    rbx = t112;

    // 0x1400ed6eb: shr rbx, cl
    rbx = t113;

    // 0x1400ed6ee: xor rbx, r11
    rbx = t114;

    // 0x1400ed6f1: imul rbx, r9
    rbx = t115;

    // 0x1400ed6f5: xor rbx, rsi
    rbx = t116;

    // 0x1400ed6f8: add r8, rax
    r8 = v5480;

    // 0x1400ed6fb: sub rbx, r8
    rbx = t117;

    // 0x1400ed708: add rax, rbx
    rax = t118;

    // 0x1400ed70b: imul rax, rdi
    rax = t119;

    // 0x1400ed70f: mov r12, rax
    r12 = v5683;

    // 0x1400ed71c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2877;

    // 0x1400ed723: mov r11, rdi
    r11 = v5691;

    // 0x1400ed726: xor r11, rax
    r11 = t120;

    // 0x1400ed729: imul r11, rax
    r11 = t121;

    // 0x1400ed72d: mov rcx, r11
    rcx = v5702;

    // 0x1400ed730: shr rcx, 0x3c
    rcx = t122;

    // 0x1400ed734: mov r9, r11
    r9 = v5702;

    // 0x1400ed737: shr r9, 0x20
    r9 = t123;

    // 0x1400ed73b: shr r9, cl
    r9 = t124;

    // 0x1400ed73e: add r12, r8
    r12 = t125;

    // 0x1400ed741: xor r9, r11
    r9 = t126;

    // 0x1400ed744: imul r9, rax
    r9 = t127;

    // 0x1400ed752: mov r8, rdi
    r8 = v5691;

    // 0x1400ed755: xor r8, rax
    r8 = t128;

    // 0x1400ed758: imul r8, rax
    r8 = t129;

    // 0x1400ed75c: mov rcx, r8
    rcx = v5761;

    // 0x1400ed75f: shr rcx, 0x3c
    rcx = t130;

    // 0x1400ed763: mov r11, r8
    r11 = v5761;

    // 0x1400ed766: shr r11, 0x20
    r11 = t131;

    // 0x1400ed76a: shr r11, cl
    r11 = t132;

    // 0x1400ed76d: xor r11, r8
    r11 = t133;

    // 0x1400ed770: imul r11, rax
    r11 = t134;

    // 0x1400ed774: xor r11, r9
    r11 = t135;

    // 0x1400ed781: xor rax, r11
    rax = t136;

    // 0x1400ed78e: mov rbx, rdi
    rbx = v5691;

    // 0x1400ed791: xor rbx, r11
    rbx = t137;

    // 0x1400ed794: imul rbx, r11
    rbx = t138;

    // 0x1400ed798: mov rcx, rbx
    rcx = v5828;

    // 0x1400ed79b: shr rcx, 0x3c
    rcx = t139;

    // 0x1400ed79f: mov r8, rbx
    r8 = v5828;

    // 0x1400ed7a2: shr r8, 0x20
    r8 = t140;

    // 0x1400ed7a6: shr r8, cl
    r8 = t141;

    // 0x1400ed7a9: xor r8, rbx
    r8 = t142;

    // 0x1400ed7ac: imul r8, r11
    r8 = t143;

    // 0x1400ed7b0: xor r8, r9
    r8 = t144;

    // 0x1400ed7bd: mov rbx, rdi
    rbx = v5691;

    // 0x1400ed7c0: mov rsi, rdi
    rsi = v5691;

    // 0x1400ed7c3: xor rbx, r11
    rbx = t145;

    // 0x1400ed7c6: imul rbx, r11
    rbx = t146;

    // 0x1400ed7ca: mov rcx, rbx
    rcx = v5888;

    // 0x1400ed7cd: shr rcx, 0x3c
    rcx = t147;

    // 0x1400ed7d1: mov r14, rbx
    r14 = v5888;

    // 0x1400ed7d4: shr r14, 0x20
    r14 = t148;

    // 0x1400ed7d8: shr r14, cl
    r14 = t149;

    // 0x1400ed7e5: xor rcx, r8
    rcx = t150;

    // 0x1400ed7e8: or rcx, rax
    rcx = t151;

    // 0x1400ed7eb: xor r14, rbx
    r14 = t152;

    // 0x1400ed7ee: imul r14, r11
    r14 = t153;

    // 0x1400ed7f2: xor r14, r9
    r14 = t154;

    // 0x1400ed7ff: xor r8, r14
    r8 = t155;

    // 0x1400ed802: mov rdi, r15
    rdi = v5446;

    // 0x1400ed807: mov rax, qword ptr [rbp - 8]
    rax = v3299;

    // 0x1400ed817: sub rdx, r12
    rdx = t156;

    // 0x1400ed822: imul rdx, r11
    rdx = v5975;

    // 0x1400ed829: or r8, rcx
    r8 = t157;

    // 0x1400ed82c: sete r11b
    r11 = t158;

    // 0x1400ed830: mov r8, r11
    r8 = v6014;

    // 0x1400ed83d: mov rbx, rsi
    rbx = v5879;

    // 0x1400ed840: xor rbx, r11
    rbx = t159;

    // 0x1400ed843: imul rbx, r11
    rbx = t160;

    // 0x1400ed847: mov rcx, rbx
    rcx = v6029;

    // 0x1400ed84a: shr rcx, 0x3c
    rcx = t161;

    // 0x1400ed84e: mov rsi, rbx
    rsi = v6029;

    // 0x1400ed851: shr rsi, 0x20
    rsi = t162;

    // 0x1400ed855: shr rsi, cl
    rsi = t163;

    // 0x1400ed858: and r8d, eax
    r8 = t164;

    // 0x1400ed85f: xor rsi, rbx
    rsi = t165;

    // 0x1400ed862: imul rsi, r11
    rsi = t166;

    // 0x1400ed866: xor rsi, r9
    rsi = t167;

    // 0x1400ed86d: mov r11, rsi
    r11 = v6088;

    // 0x1400ed870: sub r11, r12
    r11 = t168;

    // 0x1400ed873: mov r14, r12
    r14 = v5731;

    // 0x1400ed87a: sub r11, rdx
    r11 = t169;

    // 0x1400ed887: mov rsi, r10
    rsi = v4433;

    // 0x1400ed88a: mov r12, r10
    r12 = v4433;

    // 0x1400ed88d: xor r12, rbx
    r12 = t170;

    // 0x1400ed890: imul r12, rbx
    r12 = t171;

    // 0x1400ed894: mov rcx, r12
    rcx = v6150;

    // 0x1400ed897: shr rcx, 0x3c
    rcx = t172;

    // 0x1400ed89b: mov r15, r12
    r15 = v6150;

    // 0x1400ed89e: shr r15, 0x20
    r15 = t173;

    // 0x1400ed8a2: shr r15, cl
    r15 = t174;

    // 0x1400ed8af: add r9, r11
    r9 = t175;

    // 0x1400ed8b2: xor r15, r12
    r15 = t176;

    // 0x1400ed8b5: imul r15, rbx
    r15 = t177;

    // 0x1400ed8c3: mov r12, r10
    r12 = v4433;

    // 0x1400ed8c6: xor r12, r11
    r12 = t178;

    // 0x1400ed8c9: imul r12, r11
    r12 = t179;

    // 0x1400ed8cd: mov rcx, r12
    rcx = v6211;

    // 0x1400ed8d0: shr rcx, 0x3c
    rcx = t180;

    // 0x1400ed8d4: mov rbx, r12
    rbx = v6211;

    // 0x1400ed8d7: shr rbx, 0x20
    rbx = t181;

    // 0x1400ed8db: shr rbx, cl
    rbx = t182;

    // 0x1400ed8de: xor rbx, r12
    rbx = t183;

    // 0x1400ed8e1: imul rbx, r11
    rbx = t184;

    // 0x1400ed8e5: xor r15, rbx
    r15 = t185;

    // 0x1400ed8f2: xor r11, r15
    r11 = t186;

    // 0x1400ed8ff: mov r12, r10
    r12 = v4433;

    // 0x1400ed902: xor r12, r15
    r12 = t187;

    // 0x1400ed905: imul r12, r15
    r12 = t188;

    // 0x1400ed909: mov rcx, r12
    rcx = v6278;

    // 0x1400ed90c: shr rcx, 0x3c
    rcx = t189;

    // 0x1400ed910: mov r13, r12
    r13 = v6278;

    // 0x1400ed913: shr r13, 0x20
    r13 = t190;

    // 0x1400ed917: shr r13, cl
    r13 = t191;

    // 0x1400ed91a: xor r13, r12
    r13 = t192;

    // 0x1400ed91d: imul r13, r15
    r13 = t193;

    // 0x1400ed921: xor r13, rbx
    r13 = t194;

    // 0x1400ed92e: xor rcx, r13
    rcx = t195;

    // 0x1400ed931: imul r9, r8
    r9 = t196;

    // 0x1400ed938: mov rax, qword ptr [rbp - 0x20]
    rax = v3463;

    // 0x1400ed93f: lea r15, [rdx + r9]
    r15 = t197;

    // 0x1400ed943: add r15, r14
    r15 = t198;

    // 0x1400ed950: sub r13, r15
    r13 = t199;

    // 0x1400ed95f: or rcx, r11
    rcx = t200;

    // 0x1400ed962: sete r11b
    r11 = t201;

    // 0x1400ed970: mov rdi, r10
    rdi = v4433;

    // 0x1400ed973: xor rdi, r12
    rdi = t202;

    // 0x1400ed976: imul rdi, r12
    rdi = t203;

    // 0x1400ed97a: mov rcx, rdi
    rcx = v6406;

    // 0x1400ed97d: shr rcx, 0x3c
    rcx = t204;

    // 0x1400ed981: mov r10, rdi
    r10 = v6406;

    // 0x1400ed984: shr r10, 0x20
    r10 = t205;

    // 0x1400ed988: shr r10, cl
    r10 = t206;

    // 0x1400ed98b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4411;

    // 0x1400ed996: mov r8d, dword ptr [rbp - 0x30]
    r8 = t69;

    // 0x1400ed99e: and r11b, al
    r11 = t207;

    // 0x1400ed9a1: xor r10, rdi
    r10 = t208;

    // 0x1400ed9a4: imul r10, r12
    r10 = t209;

    // 0x1400ed9a8: xor r10, rbx
    r10 = t210;

    // 0x1400ed9ba: sete al
    rax = t211;

    // 0x1400ed9bd: mov r8, rax
    r8 = v6490;

    // 0x1400ed9ca: mov rax, rsi
    rax = v6139;

    // 0x1400ed9cd: xor rax, rdi
    rax = t212;

    // 0x1400ed9d0: imul rax, rdi
    rax = t213;

    // 0x1400ed9d4: mov rcx, rax
    rcx = v6505;

    // 0x1400ed9d7: shr rcx, 0x3c
    rcx = t214;

    // 0x1400ed9db: mov rsi, rax
    rsi = v6505;

    // 0x1400ed9de: shr rsi, 0x20
    rsi = t215;

    // 0x1400ed9e2: shr rsi, cl
    rsi = t216;

    // 0x1400ed9f3: xor rsi, rax
    rsi = t217;

    // 0x1400ed9f6: imul rsi, rdi
    rsi = t218;

    // 0x1400ed9fa: xor rsi, rbx
    rsi = t219;

    // 0x1400eda01: mov rcx, rsi
    rcx = v6565;

    // 0x1400eda04: sub rcx, qword ptr [rbp - 0x68]
    rcx = t220;

    // 0x1400eda08: sub rcx, rdx
    rcx = t221;

    // 0x1400eda0b: sub rcx, r9
    rcx = t222;

    // 0x1400eda0e: sub rcx, r13
    rcx = v6601;

    // 0x1400eda1b: add rax, rcx
    rax = t223;

    // 0x1400eda1e: add r15, qword ptr [rbp - 0xd0]
    r15 = t224;

    // 0x1400eda25: add r15, r13
    r15 = v6627;

    // 0x1400eda32: add rcx, r15
    rcx = t225;

    // 0x1400eda39: add rcx, rax
    rcx = v6645;

    // 0x1400eda4a: mov rax, qword ptr [rbp - 0x38]
    rax = v3372;

    // 0x1400eda5b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2805;

    // 0x1400eda62: mov rcx, rdi
    rcx = v6702;

    // 0x1400eda65: and rcx, 0xffffffffffff0000
    rcx = t226;

    // 0x1400eda70: or r8, rcx
    r8 = t227;

    // 0x1400eda73: sub rdi, r8
    rdi = t228;

    // 0x1400eda76: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5233;

    // 0x1400eda7d: mov rax, rdx
    rax = v6730;

    // 0x1400eda84: add r8, rax
    r8 = v6715;

    // 0x1400eda87: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4133;

    // 0x1400eda8e: sub rcx, r8
    rcx = t229;

    // 0x1400eda98: mov r14, qword ptr [rbp - 0x108]
    r14 = v5452;

    // 0x1400eda9f: imul rcx, r14
    rcx = v6748;

    // 0x1400edaa3: add rax, rcx
    rax = v6769;

    // 0x1400edaa6: mov r10, rcx
    r10 = v6769;

    // 0x1400edab0: sub rdi, rax
    rdi = t230;

    // 0x1400edab3: mov r11, rdi
    r11 = v6794;

    // 0x1400edabd: mov rax, qword ptr [rbp - 8]
    rax = v6088;

    // 0x1400edac1: sub rax, qword ptr [rbp - 0x10]
    rax = t231;

    // 0x1400edacf: add r9, rax
    r9 = t232;

    // 0x1400edae0: mov rbx, rdx
    rbx = v6730;

    // 0x1400edae3: mov r12, qword ptr [rbp - 0x70]
    r12 = v6059;

    // 0x1400edae7: imul r9, r12
    r9 = t233;

    // 0x1400edaf5: add rcx, rax
    rcx = v6849;

    // 0x1400edaf8: mov rdx, r14
    rdx = v6767;

    // 0x1400edafb: imul rcx, r14
    rcx = v6851;

    // 0x1400edb13: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5579;

    // 0x1400edb17: imul rcx, rdi
    rcx = t234;

    // 0x1400edb22: sub rax, rcx
    rax = t235;

    // 0x1400edb2f: add r14, rax
    r14 = t236;

    // 0x1400edb32: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5983;

    // 0x1400edb36: imul r14, rcx
    r14 = v6921;

    // 0x1400edb41: sub rax, r14
    rax = t237;

    // 0x1400edb4e: add r14, rax
    r14 = t238;

    // 0x1400edb51: imul r14, r12
    r14 = t239;

    // 0x1400edb59: or r12, rcx
    r12 = t240;

    // 0x1400edb5c: imul r11, rdi
    r11 = t241;

    // 0x1400edb67: mov r14, rdi
    r14 = v6894;

    // 0x1400edb6a: sub rsi, r8
    rsi = t242;

    // 0x1400edb6d: sub rsi, r10
    rsi = t243;

    // 0x1400edb70: sub rsi, r11
    rsi = t244;

    // 0x1400edb7d: add r13, rsi
    r13 = t245;

    // 0x1400edb80: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6369;

    // 0x1400edb84: mov r8, rdi
    r8 = v7037;

    // 0x1400edb87: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2977;

    // 0x1400edbb2: add rsi, rcx
    rsi = v7060;

    // 0x1400edbb9: mov r8, rdi
    r8 = v7037;

    // 0x1400edbbc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2992;

    // 0x1400edbe7: add rsi, rcx
    rsi = v7110;

    // 0x1400edbee: mov r11, qword ptr [rbp - 0x88]
    r11 = v3018;

    // 0x1400edbf5: mov r15, r11
    r15 = v7139;

    // 0x1400edbf8: and r15, 0xffffffffffffff00
    r15 = t246;

    // 0x1400edbff: add r15, qword ptr [rbp - 0x18]
    r15 = v7143;

    // 0x1400edc03: mov rcx, rdx
    rcx = v6859;

    // 0x1400edc06: or rcx, r14
    rcx = t247;

    // 0x1400edc09: mov r10, r14
    r10 = v7001;

    // 0x1400edc0c: or rcx, r12
    rcx = t248;

    // 0x1400edc0f: or rcx, rbx
    rcx = v7169;

    // 0x1400edc1c: imul r14, r11
    r14 = t249;

    // 0x1400edc2e: sub r11, r15
    r11 = t250;

    // 0x1400edc35: add r15, rbx
    r15 = v7150;

    // 0x1400edc38: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2964;

    // 0x1400edc3c: sub rsi, r15
    rsi = t251;

    // 0x1400edc3f: imul rsi, rdx
    rsi = v7217;

    // 0x1400edc47: imul r13, r12
    r13 = t252;

    // 0x1400edc4b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4178;

    // 0x1400edc4f: sub rdx, qword ptr [rbp - 0x50]
    rdx = v7244;

    // 0x1400edc53: imul rdx, r12
    rdx = t253;

    // 0x1400edc5b: or r12, r10
    r12 = t254;

    // 0x1400edc5e: add rbx, rsi
    rbx = v7225;

    // 0x1400edc61: sub r11, rbx
    r11 = t255;

    // 0x1400edc64: add r9, qword ptr [rbp - 0x10]
    r9 = t256;

    // 0x1400edc79: sub rsi, r9
    rsi = t257;

    // 0x1400edc7c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6369;

    // 0x1400edc88: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6565;

    // 0x1400edc8c: sub rdx, r9
    rdx = t258;

    // 0x1400edc8f: sub rdx, rsi
    rdx = v7340;

    // 0x1400edc9c: add rsi, rdx
    rsi = t259;

    // 0x1400edca3: sub rax, qword ptr [rbp - 0x38]
    rax = t260;

    // 0x1400edcb1: add rdx, rax
    rdx = t261;

    // 0x1400edcbc: sub rax, rdx
    rax = v7377;

    // 0x1400edcc9: add r10, rax
    r10 = t262;

    // 0x1400edccc: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x1400edcd0: sub rax, qword ptr [rbp - 0x90]
    rax = t263;

    // 0x1400edcd7: imul rax, rcx
    rax = t264;

    // 0x1400edcdf: or rcx, rbx
    rcx = v7176;

    // 0x1400edce2: mov r9, qword ptr [rbp - 0x100]
    r9 = v6536;

    // 0x1400edce9: or rcx, r9
    rcx = v7453;

    // 0x1400edcf6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2962;

    // 0x1400edcfe: mov rax, qword ptr [rbp - 0x28]
    rax = v7254;

    // 0x1400edd02: sub rdi, rax
    rdi = t265;

    // 0x1400edd17: sub rdx, rax
    rdx = t265;

    // 0x1400edd1a: sub rdx, rdi
    rdx = v7497;

    // 0x1400edd1d: mov rsi, r9
    rsi = v7460;

    // 0x1400edd24: mov r9, qword ptr [rbp - 0x20]
    r9 = v7070;

    // 0x1400edd30: mov r9, qword ptr [rbp - 8]
    r9 = v7120;

    // 0x1400edd3c: imul r12, r11
    r12 = t266;

    // 0x1400edd40: sub r14, r15
    r14 = t267;

    // 0x1400edd43: sub r14, qword ptr [rbp - 0x58]
    r14 = t268;

    // 0x1400edd47: sub r14, r12
    r14 = t269;

    // 0x1400edd4e: sub r11, r12
    r11 = t270;

    // 0x1400edd51: sub r11, r14
    r11 = v7585;

    // 0x1400edd58: mov r9, qword ptr [rbp - 0x18]
    r9 = v7358;

    // 0x1400edd6c: or rsi, rbx
    rsi = v7321;

    // 0x1400edd6f: mov r9, qword ptr [rbp - 0x98]
    r9 = v6769;

    // 0x1400edd76: add r9, qword ptr [rbp - 0xe8]
    r9 = t271;

    // 0x1400edd7d: mov rax, qword ptr [rbp - 0xa0]
    rax = v6794;

    // 0x1400edd84: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6986;

    // 0x1400edd8b: sub rax, r10
    rax = t272;

    // 0x1400edd8e: add r9, r10
    r9 = t273;

    // 0x1400edd91: sub rax, r13
    rax = t274;

    // 0x1400edd94: add r9, r13
    r9 = t275;

    // 0x1400edd9b: add r9, rax
    r9 = v7682;

    // 0x1400edd9e: mov r13, r9
    r13 = v7694;

    // 0x1400edda1: mov r9, qword ptr [rbp - 0x120]
    r9 = v2673;

    // 0x1400edda8: mov rax, qword ptr [rbp - 0x48]
    rax = v6657;

    // 0x1400eddb3: mov rax, qword ptr [rbp - 0x118]
    rax = v4448;

    // 0x1400eddba: mov r13, qword ptr [rbp - 0x90]
    r13 = v3005;

    // 0x1400eddc1: sub rax, r13
    rax = t276;

    // 0x1400eddc4: mov r10, qword ptr [rbp - 0x60]
    r10 = v7438;

    // 0x1400eddc8: add r13, r10
    r13 = t277;

    // 0x1400eddcb: sub rax, r10
    rax = t278;

    // 0x1400eddd2: add rax, r13
    rax = v7744;

    // 0x1400eddd9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2877;

    // 0x1400edde0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2949;

    // 0x1400edde7: sub r13, rsi
    r13 = t279;

    // 0x1400eddea: imul rcx, r13
    rcx = t280;

    // 0x1400eddee: add rcx, rsi
    rcx = t281;

    // 0x1400eddf8: mov rax, qword ptr [rbp - 0x50]
    rax = v2962;

    // 0x1400eddfc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7254;

    // 0x1400ede00: add rcx, rax
    rcx = v7820;

    // 0x1400ede03: add rcx, rdi
    rcx = v7822;

    // 0x1400ede06: add rdx, rcx
    rdx = v7830;

    // 0x1400ede1f: add rax, qword ptr [rbp - 0xb8]
    rax = v2977;

    // 0x1400ede26: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7521;

    // 0x1400ede2a: add rdx, rax
    rdx = v7863;

    // 0x1400ede43: add rax, qword ptr [rbp - 0xc0]
    rax = v2992;

    // 0x1400ede4a: mov rdx, qword ptr [rbp - 8]
    rdx = v7538;

    // 0x1400ede4e: add rdx, rax
    rdx = v7898;

    // 0x1400ede58: mov rax, qword ptr [rbp - 0x58]
    rax = v7225;

    // 0x1400ede5c: add rax, r15
    rax = t282;

    // 0x1400ede5f: add rax, r12
    rax = t283;

    // 0x1400ede62: add rax, r14
    rax = v7937;

    // 0x1400ede65: add rax, r11
    rax = v7945;

    // 0x1400ede6f: mov rax, qword ptr [rbp - 0x88]
    rax = v7292;

    // 0x1400ede76: add rax, qword ptr [rbp - 0xd0]
    rax = t284;

    // 0x1400ede7d: add rax, qword ptr [rbp - 0x80]
    rax = v7974;

    // 0x1400ede81: mov rdx, rax
    rdx = v7982;

    // 0x1400ede8e: add rax, rdx
    rax = t285;

    // 0x1400ede91: add rax, qword ptr [rbp - 0x18]
    rax = v7994;

    // 0x1400ede9c: add r8, qword ptr [rbp - 0xc8]
    r8 = v2936;

    // 0x1400edea7: add r8, qword ptr [rbp - 0xf8]
    r8 = t286;

    // 0x1400edeae: add r8, qword ptr [rbp - 0xf0]
    r8 = t287;

    // 0x1400edeb5: add r8, qword ptr [rbp - 0x38]
    r8 = t288;

    // 0x1400edeb9: add r8, qword ptr [rbp - 0x10]
    r8 = v8053;

    // 0x1400edebd: add r8, qword ptr [rbp - 0x30]
    r8 = v8061;

    // 0x1400edecb: add rax, r8
    rax = t289;

    // 0x1400edece: add rax, qword ptr [rbp - 0x48]
    rax = t290;

    // 0x1400eded2: mov r12, r9
    r12 = v7704;

    // 0x1400ededc: pop rbp
    rbp = v2057;

    // 0x140468326: mov rsp, r12
    rsp = v8095;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7702;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7764;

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
    r9 = v7799;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7838;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7873;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7908;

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
    rdx = v7953;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140468336: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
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
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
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
    *(uint8_t*)0x7fff001fee97 = t305;
    *(uint8_t*)0x7fff001fee96 = t306;
    *(uint8_t*)0x7fff001fee95 = t307;
    *(uint8_t*)0x7fff001fee94 = t308;
    *(uint8_t*)0x7fff001fee93 = t309;
    *(uint8_t*)0x7fff001fee92 = t310;
    *(uint8_t*)0x7fff001fee91 = t311;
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
    *(uint8_t*)0x7fff001feecf = t312;
    *(uint8_t*)0x7fff001feece = t313;
    *(uint8_t*)0x7fff001feecd = t314;
    *(uint8_t*)0x7fff001feecc = t315;
    *(uint8_t*)0x7fff001feecb = t316;
    *(uint8_t*)0x7fff001feeca = t317;
    *(uint8_t*)0x7fff001feec9 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001fef2f = t326;
    *(uint8_t*)0x7fff001fef2e = t327;
    *(uint8_t*)0x7fff001fef2d = t328;
    *(uint8_t*)0x7fff001fef2c = t329;
    *(uint8_t*)0x7fff001fef2b = t330;
    *(uint8_t*)0x7fff001fef2a = t331;
    *(uint8_t*)0x7fff001fef29 = t332;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t333;
    *(uint8_t*)0x7fff001fef3e = t334;
    *(uint8_t*)0x7fff001fef3d = t335;
    *(uint8_t*)0x7fff001fef3c = t336;
    *(uint8_t*)0x7fff001fef3b = t337;
    *(uint8_t*)0x7fff001fef3a = t338;
    *(uint8_t*)0x7fff001fef39 = t339;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t340;
    *(uint8_t*)0x7fff001fef46 = t341;
    *(uint8_t*)0x7fff001fef45 = t342;
    *(uint8_t*)0x7fff001fef44 = t343;
    *(uint8_t*)0x7fff001fef43 = t344;
    *(uint8_t*)0x7fff001fef42 = t345;
    *(uint8_t*)0x7fff001fef41 = t346;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t354;
    *(uint8_t*)0x7fff001fef96 = t355;
    *(uint8_t*)0x7fff001fef95 = t356;
    *(uint8_t*)0x7fff001fef94 = t357;
    *(uint8_t*)0x7fff001fef93 = t358;
    *(uint8_t*)0x7fff001fef92 = t359;
    *(uint8_t*)0x7fff001fef91 = t360;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t361;
    *(uint8_t*)0x7fff001fef9e = t362;
    *(uint8_t*)0x7fff001fef9d = t363;
    *(uint8_t*)0x7fff001fef9c = t364;
    *(uint8_t*)0x7fff001fef9b = t365;
    *(uint8_t*)0x7fff001fef9a = t366;
    *(uint8_t*)0x7fff001fef99 = t367;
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
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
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

    // 0x1403ba3e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417c350e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417c351f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400ece29: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400ece38: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x1d;
    *(uint8_t*)0x7fff001fed66 = 0x81;
    *(uint8_t*)0x7fff001fed65 = 0x43;
    *(uint8_t*)0x7fff001fed64 = 0x2e;
    *(uint8_t*)0x7fff001fed63 = 0x18;
    *(uint8_t*)0x7fff001fed62 = 0x42;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1400ece44: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t375;
    *(uint8_t*)0x7fff001fed96 = t376;
    *(uint8_t*)0x7fff001fed95 = t377;
    *(uint8_t*)0x7fff001fed94 = t378;
    *(uint8_t*)0x7fff001fed93 = t379;
    *(uint8_t*)0x7fff001fed92 = t380;
    *(uint8_t*)0x7fff001fed91 = t381;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1400ece50: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t382;
    *(uint8_t*)0x7fff001fedd6 = t383;
    *(uint8_t*)0x7fff001fedd5 = t384;
    *(uint8_t*)0x7fff001fedd4 = t385;
    *(uint8_t*)0x7fff001fedd3 = t386;
    *(uint8_t*)0x7fff001fedd2 = t387;
    *(uint8_t*)0x7fff001fedd1 = t388;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1400ece78: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x558f6d21c810bf6f;

    // 0x1400ece8b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x558f6d21c810bf70;

    // 0x1400ece9d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t389;
    *(uint8_t*)0x7fff001fed8e = t390;
    *(uint8_t*)0x7fff001fed8d = t391;
    *(uint8_t*)0x7fff001fed8c = t392;
    *(uint8_t*)0x7fff001fed8b = t393;
    *(uint8_t*)0x7fff001fed8a = t394;
    *(uint8_t*)0x7fff001fed89 = t395;
    *(uint64_t*)0x7fff001fed88 = v2877;

    // 0x1400ecee0: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2936;

    // 0x1400eceef: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t396;
    *(uint8_t*)0x7fff001fed86 = t397;
    *(uint8_t*)0x7fff001fed85 = t398;
    *(uint8_t*)0x7fff001fed84 = t399;
    *(uint8_t*)0x7fff001fed83 = t400;
    *(uint8_t*)0x7fff001fed82 = t401;
    *(uint8_t*)0x7fff001fed81 = t402;
    *(uint64_t*)0x7fff001fed80 = v2949;

    // 0x1400ecf06: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t403;
    *(uint8_t*)0x7fff001fedde = t404;
    *(uint8_t*)0x7fff001feddd = t405;
    *(uint8_t*)0x7fff001feddc = t406;
    *(uint8_t*)0x7fff001feddb = t407;
    *(uint8_t*)0x7fff001fedda = t408;
    *(uint8_t*)0x7fff001fedd9 = t409;
    *(uint64_t*)0x7fff001fedd8 = v2964;

    // 0x1400ecf12: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2977;

    // 0x1400ecf29: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2992;

    // 0x1400ecf38: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v3005;

    // 0x1400ecf47: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v3018;

    // 0x1400ecf5d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3033;

    // 0x1400ecf9b: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x1400ecfd3: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fed5f = t431;
    *(uint8_t*)0x7fff001fed5e = t432;
    *(uint8_t*)0x7fff001fed5d = t433;
    *(uint8_t*)0x7fff001fed5c = t434;
    *(uint8_t*)0x7fff001fed5b = t435;
    *(uint8_t*)0x7fff001fed5a = t436;
    *(uint8_t*)0x7fff001fed59 = t437;
    *(uint64_t*)0x7fff001fed58 = v2990;

    // 0x1400ed01a: mov word ptr [r8 + rax], dx
    *(uint16_t*)0x7fff001fed58 = 0x4ffe;

    // 0x1400ed04c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1d073907da91738;

    // 0x1400ed059: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3299;

    // 0x1400ed06a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3335;

    // 0x1400ed09f: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2875;

    // 0x1400ed0d4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdcdbcf8bd47e6cca;

    // 0x1400ed0db: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x1400ed109: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3372;

    // 0x1400ed138: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2962;

    // 0x1400ed165: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1400ed180: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3676;

    // 0x1400ed1c4: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ed201: cmp r12, r13
    *(bytes<0>*)<sym> = v3654;

    // 0x1400ed208: cmp rdi, r13
    *(bytes<0>*)<sym> = v3700;

    // 0x1400ed22c: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xfc25bf;

    // 0x1400ed25f: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ed26e: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ed281: cmp esi, eax
    *(bytes<0>*)<sym> = 0x15df627;

    // 0x1400ed299: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = v3170;
    *(uint8_t*)0x7fff001fed9e = v3171;
    *(uint8_t*)0x7fff001fed9d = v3172;
    *(uint8_t*)0x7fff001fed9c = v3173;
    *(uint8_t*)0x7fff001fed9b = v3174;
    *(uint8_t*)0x7fff001fed9a = v3175;
    *(uint8_t*)0x7fff001fed99 = v3249;
    *(uint64_t*)0x7fff001fed98 = v4133;

    // 0x1400ed2bd: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4178;

    // 0x1400ed2fb: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x22;
    *(uint8_t*)0x7fff001ff00e = 0xc6;
    *(uint8_t*)0x7fff001ff00d = 0xbb;
    *(uint8_t*)0x7fff001ff00c = 0xec;
    *(uint8_t*)0x7fff001ff00b = 0x4e;
    *(uint8_t*)0x7fff001ff00a = 0xfc;
    *(uint8_t*)0x7fff001ff009 = 0x25;
    *(uint64_t*)0x7fff001ff008 = v4244;

    // 0x1400ed306: mov ecx, esi
    *(bytes<0>*)<sym> = t438;

    // 0x1400ed308: and ecx, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x1400ed30a: lea r8d, [rsi + 0x1c]
    *(bytes<0>*)<sym> = t440;

    // 0x1400ed30e: and r8d, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x1400ed31b: mov esi, edx
    *(bytes<0>*)<sym> = t442;

    // 0x1400ed31d: and esi, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1400ed31f: cmp r8d, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x1400ed322: adc edx, 0
    *(bytes<0>*)<sym> = t445;

    // 0x1400ed325: and ebx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x1400ed335: cmp ebx, esi
    *(bytes<0>*)<sym> = t447;

    // 0x1400ed33e: movzx eax, cx
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1400ed357: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4411;

    // 0x1400ed36a: mov r10d, dword ptr [r8 + rdx]
    *(bytes<0>*)<sym> = t450;

    // 0x1400ed371: and eax, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1400ed373: lea r8d, [r10 + rcx]
    *(bytes<0>*)<sym> = t452;

    // 0x1400ed37d: sub r8d, eax
    *(bytes<0>*)<sym> = t453;

    // 0x1400ed380: sub r8d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x1400ed38b: and ebx, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1400ed38d: and r14d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x1400ed390: and r8d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x1400ed396: shr edx, 0xb
    *(bytes<0>*)<sym> = t458;

    // 0x1400ed39c: and r15d, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1400ed39f: mov r9d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1400ed3a5: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t461;
    *(uint8_t*)0x7fff001fed1e = t462;
    *(uint8_t*)0x7fff001fed1d = t463;
    *(uint8_t*)0x7fff001fed1c = t464;
    *(uint8_t*)0x7fff001fed1b = t465;
    *(uint8_t*)0x7fff001fed1a = t466;
    *(uint8_t*)0x7fff001fed19 = t467;
    *(uint64_t*)0x7fff001fed18 = v4448;

    // 0x1400ed3ac: shr r9d, 0xb
    *(bytes<0>*)<sym> = t468;

    // 0x1400ed3b0: add edx, r9d
    *(bytes<0>*)<sym> = t469;

    // 0x1400ed3b5: shr esi, 0xa
    *(bytes<0>*)<sym> = t470;

    // 0x1400ed3bb: cmp bx, r14w
    *(bytes<0>*)<sym> = t471;

    // 0x1400ed3c5: cmp r8w, r14w
    *(bytes<0>*)<sym> = t472;

    // 0x1400ed3cc: add edx, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x1400ed3d2: and r12d, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1400ed3d5: sub edx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1400ed3d7: sub edx, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x1400ed3d9: and ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1400ed3db: shl edx, 0xb
    *(bytes<0>*)<sym> = t478;

    // 0x1400ed3de: or edx, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1400ed3e4: shr r14d, 0x16
    *(bytes<0>*)<sym> = t480;

    // 0x1400ed3e8: mov r8d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1400ed3eb: shr r8d, 0x16
    *(bytes<0>*)<sym> = t482;

    // 0x1400ed3ef: shr eax, 0x15
    *(bytes<0>*)<sym> = t483;

    // 0x1400ed3f5: cmp r15w, r12w
    *(bytes<0>*)<sym> = t484;

    // 0x1400ed3fd: add r9d, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x1400ed403: test r9d, 0x7ff
    *(bytes<0>*)<sym> = t486;

    // 0x1400ed40e: and r15d, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x1400ed411: or r15d, r13d
    *(bytes<0>*)<sym> = t488;

    // 0x1400ed417: cmp cx, r12w
    *(bytes<0>*)<sym> = t489;

    // 0x1400ed41f: add esi, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x1400ed421: neg esi
    *(bytes<0>*)<sym> = t491;

    // 0x1400ed425: test esi, 0x7ff
    *(bytes<0>*)<sym> = t492;

    // 0x1400ed42e: and ecx, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1400ed430: or ecx, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1400ed433: add ecx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x1400ed435: add r8d, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x1400ed438: add r8d, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1400ed43b: sub r8d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1400ed43e: shl r8d, 0x16
    *(bytes<0>*)<sym> = t499;

    // 0x1400ed442: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t500;

    // 0x1400ed448: or edx, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x1400ed44b: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t502;
    *(uint8_t*)0x7fff001fee02 = t503;
    *(uint8_t*)0x7fff001fee01 = t504;
    *(uint32_t*)0x7fff001fee00 = v4862;

    // 0x1400ed528: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5117;

    // 0x1400ed57a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xadf075f5f652a35e;

    // 0x1400ed58a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5233;

    // 0x1400ed651: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5452;

    // 0x1400ed6ae: cmp r14, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x1400ed6bb: movzx ecx, dil
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x1400ed6bf: and r9d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x1400ed6c5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t509;
    *(uint8_t*)0x7fff001fedb6 = t510;
    *(uint8_t*)0x7fff001fedb5 = t511;
    *(uint8_t*)0x7fff001fedb4 = t512;
    *(uint8_t*)0x7fff001fedb3 = t513;
    *(uint8_t*)0x7fff001fedb2 = t514;
    *(uint8_t*)0x7fff001fedb1 = t515;
    *(uint64_t*)0x7fff001fedb0 = v5579;

    // 0x1400ed81e: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5983;

    // 0x1400ed858: and r8d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1400ed85b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t517;
    *(uint8_t*)0x7fff001fedc6 = t518;
    *(uint8_t*)0x7fff001fedc5 = t519;
    *(uint8_t*)0x7fff001fedc4 = t520;
    *(uint8_t*)0x7fff001fedc3 = t521;
    *(uint8_t*)0x7fff001fedc2 = t522;
    *(uint8_t*)0x7fff001fedc1 = t523;
    *(uint64_t*)0x7fff001fedc0 = v6059;

    // 0x1400ed869: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t524;
    *(uint8_t*)0x7fff001fee2e = t525;
    *(uint8_t*)0x7fff001fee2d = t526;
    *(uint8_t*)0x7fff001fee2c = t527;
    *(uint8_t*)0x7fff001fee2b = t528;
    *(uint8_t*)0x7fff001fee2a = t529;
    *(uint8_t*)0x7fff001fee29 = t530;
    *(uint64_t*)0x7fff001fee28 = v6088;

    // 0x1400ed876: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t531;
    *(uint8_t*)0x7fff001fedce = t532;
    *(uint8_t*)0x7fff001fedcd = t533;
    *(uint8_t*)0x7fff001fedcc = t534;
    *(uint8_t*)0x7fff001fedcb = t535;
    *(uint8_t*)0x7fff001fedca = t536;
    *(uint8_t*)0x7fff001fedc9 = t537;
    *(uint64_t*)0x7fff001fedc8 = v5731;

    // 0x1400ed957: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6369;

    // 0x1400ed99a: mov dword ptr [rcx + r14], r8d
    *(uint8_t*)0x7fff001fed5b = t502;
    *(uint8_t*)0x7fff001fed5a = t503;
    *(uint8_t*)0x7fff001fed59 = t504;
    *(uint32_t*)0x7fff001fed58 = v4862;

    // 0x1400ed9b7: cmp r10, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x1400ed9ec: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6536;

    // 0x1400ed9fd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v6565;

    // 0x1400eda3c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t546;
    *(uint8_t*)0x7fff001fedee = t547;
    *(uint8_t*)0x7fff001feded = t548;
    *(uint8_t*)0x7fff001fedec = t549;
    *(uint8_t*)0x7fff001fedeb = t550;
    *(uint8_t*)0x7fff001fedea = t551;
    *(uint8_t*)0x7fff001fede9 = t552;
    *(uint64_t*)0x7fff001fede8 = v6657;

    // 0x1400eda91: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t553;
    *(uint8_t*)0x7fff001fed4e = t554;
    *(uint8_t*)0x7fff001fed4d = t555;
    *(uint8_t*)0x7fff001fed4c = t556;
    *(uint8_t*)0x7fff001fed4b = t557;
    *(uint8_t*)0x7fff001fed4a = t558;
    *(uint8_t*)0x7fff001fed49 = t559;
    *(uint64_t*)0x7fff001fed48 = v6738;

    // 0x1400edaa9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v6769;

    // 0x1400edab6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t567;
    *(uint8_t*)0x7fff001fed96 = t568;
    *(uint8_t*)0x7fff001fed95 = t569;
    *(uint8_t*)0x7fff001fed94 = t570;
    *(uint8_t*)0x7fff001fed93 = t571;
    *(uint8_t*)0x7fff001fed92 = t572;
    *(uint8_t*)0x7fff001fed91 = t573;
    *(uint64_t*)0x7fff001fed90 = v6794;

    // 0x1400edaff: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x81;
    *(uint8_t*)0x7fff001fedce = 0xc9;
    *(uint8_t*)0x7fff001fedcd = 0xf3;
    *(uint8_t*)0x7fff001fedcc = 0x23;
    *(uint8_t*)0x7fff001fedcb = 0x3e;
    *(uint8_t*)0x7fff001fedca = 0xf7;
    *(uint8_t*)0x7fff001fedc9 = 0xd;
    *(uint64_t*)0x7fff001fedc8 = v6861;

    // 0x1400edb1b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t574;
    *(uint8_t*)0x7fff001fed3e = t575;
    *(uint8_t*)0x7fff001fed3d = t576;
    *(uint8_t*)0x7fff001fed3c = t577;
    *(uint8_t*)0x7fff001fed3b = t578;
    *(uint8_t*)0x7fff001fed3a = t579;
    *(uint8_t*)0x7fff001fed39 = t580;
    *(uint64_t*)0x7fff001fed38 = v6896;

    // 0x1400edb3a: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t581;
    *(uint8_t*)0x7fff001fed46 = t582;
    *(uint8_t*)0x7fff001fed45 = t583;
    *(uint8_t*)0x7fff001fed44 = t584;
    *(uint8_t*)0x7fff001fed43 = t585;
    *(uint8_t*)0x7fff001fed42 = t586;
    *(uint8_t*)0x7fff001fed41 = t587;
    *(uint64_t*)0x7fff001fed40 = v6931;

    // 0x1400edb55: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t588;
    *(uint8_t*)0x7fff001fedfe = t589;
    *(uint8_t*)0x7fff001fedfd = t590;
    *(uint8_t*)0x7fff001fedfc = t591;
    *(uint8_t*)0x7fff001fedfb = t592;
    *(uint8_t*)0x7fff001fedfa = t593;
    *(uint8_t*)0x7fff001fedf9 = t594;
    *(uint64_t*)0x7fff001fedf8 = v6964;

    // 0x1400edb60: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t595;
    *(uint8_t*)0x7fff001fed56 = t596;
    *(uint8_t*)0x7fff001fed55 = t597;
    *(uint8_t*)0x7fff001fed54 = t598;
    *(uint8_t*)0x7fff001fed53 = t599;
    *(uint8_t*)0x7fff001fed52 = t600;
    *(uint8_t*)0x7fff001fed51 = t601;
    *(uint64_t*)0x7fff001fed50 = v6986;

    // 0x1400edb92: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7043;

    // 0x1400edbb5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7070;

    // 0x1400edbc7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7093;

    // 0x1400edbea: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7120;

    // 0x1400edc43: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t602;
    *(uint8_t*)0x7fff001fedde = t603;
    *(uint8_t*)0x7fff001feddd = t604;
    *(uint8_t*)0x7fff001feddc = t605;
    *(uint8_t*)0x7fff001feddb = t606;
    *(uint8_t*)0x7fff001fedda = t607;
    *(uint8_t*)0x7fff001fedd9 = t608;
    *(uint64_t*)0x7fff001fedd8 = v7225;

    // 0x1400edc57: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint8_t*)0x7fff001fee0b = t613;
    *(uint8_t*)0x7fff001fee0a = t614;
    *(uint8_t*)0x7fff001fee09 = t615;
    *(uint64_t*)0x7fff001fee08 = v7254;

    // 0x1400edc68: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t616;
    *(uint8_t*)0x7fff001fedae = t617;
    *(uint8_t*)0x7fff001fedad = t618;
    *(uint8_t*)0x7fff001fedac = t619;
    *(uint8_t*)0x7fff001fedab = t620;
    *(uint8_t*)0x7fff001fedaa = t621;
    *(uint8_t*)0x7fff001feda9 = t622;
    *(uint64_t*)0x7fff001feda8 = v7292;

    // 0x1400edc84: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7323;

    // 0x1400edc9f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t623;
    *(uint8_t*)0x7fff001fee1e = t624;
    *(uint8_t*)0x7fff001fee1d = t625;
    *(uint8_t*)0x7fff001fee1c = t626;
    *(uint8_t*)0x7fff001fee1b = t627;
    *(uint8_t*)0x7fff001fee1a = t628;
    *(uint8_t*)0x7fff001fee19 = t629;
    *(uint64_t*)0x7fff001fee18 = v7358;

    // 0x1400edcb8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7395;

    // 0x1400edcdb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t630;
    *(uint8_t*)0x7fff001fedd6 = t631;
    *(uint8_t*)0x7fff001fedd5 = t632;
    *(uint8_t*)0x7fff001fedd4 = t633;
    *(uint8_t*)0x7fff001fedd3 = t634;
    *(uint8_t*)0x7fff001fedd2 = t635;
    *(uint8_t*)0x7fff001fedd1 = t636;
    *(uint64_t*)0x7fff001fedd0 = v7438;

    // 0x1400edd2c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7521;

    // 0x1400edd38: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7538;

    // 0x1400edd60: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7607;

    // 0x1400edd68: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7622;

    // 0x1400eddac: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t637;
    *(uint8_t*)0x7fff001fee46 = t638;
    *(uint8_t*)0x7fff001fee45 = t639;
    *(uint8_t*)0x7fff001fee44 = t640;
    *(uint8_t*)0x7fff001fee43 = t641;
    *(uint8_t*)0x7fff001fee42 = t642;
    *(uint8_t*)0x7fff001fee41 = t643;
    *(uint64_t*)0x7fff001fee40 = v7706;

    // 0x1400eddaf: mov qword ptr [r9 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t644;
    *(uint8_t*)0x7fff001fee4e = t645;
    *(uint8_t*)0x7fff001fee4d = t646;
    *(uint8_t*)0x7fff001fee4c = t647;
    *(uint8_t*)0x7fff001fee4b = t648;
    *(uint8_t*)0x7fff001fee4a = t649;
    *(uint8_t*)0x7fff001fee49 = t650;
    *(uint64_t*)0x7fff001fee48 = v7702;

    // 0x1400eddd5: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
    *(uint64_t*)0x7fff001fee70 = v7764;

    // 0x1400eddf1: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t658;
    *(uint8_t*)0x7fff001fef2e = t659;
    *(uint8_t*)0x7fff001fef2d = t660;
    *(uint8_t*)0x7fff001fef2c = t661;
    *(uint8_t*)0x7fff001fef2b = t662;
    *(uint8_t*)0x7fff001fef2a = t663;
    *(uint8_t*)0x7fff001fef29 = t664;
    *(uint64_t*)0x7fff001fef28 = v7799;

    // 0x1400ede09: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v7838;

    // 0x1400ede2d: mov qword ptr [r9 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7873;

    // 0x1400ede51: mov qword ptr [r9 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7908;

    // 0x1400ede68: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v7953;

    // 0x1400ede95: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v8002;

    // 0x140468329: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x83;
    *(uint64_t*)0x7fff001fee38 = 0x14046832e;

    // 0x140468336: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x83;
    *(uint64_t*)0x7fff001feff8 = 0x14046833a;

    // 0x22c6bbec4efc25bf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t686;
    *(uint8_t*)0x22c6bbec4efc25bf = t686;

    // 0x22c6bbec4efc25c1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t687;
    *(uint8_t*)0x22c6bbec4efc25bf = t687;

    // 0x22c6bbec4efc25c3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t688;
    *(uint8_t*)0x22c6bbec4efc25bf = t688;

    // 0x22c6bbec4efc25c5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t689;
    *(uint8_t*)0x22c6bbec4efc25bf = t689;

    // 0x22c6bbec4efc25c7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t690;
    *(uint8_t*)0x22c6bbec4efc25bf = t690;

    // 0x22c6bbec4efc25c9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t691;
    *(uint8_t*)0x22c6bbec4efc25bf = t691;

    // 0x22c6bbec4efc25cb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t692;
    *(uint8_t*)0x22c6bbec4efc25bf = t692;

    // 0x22c6bbec4efc25cd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t693;
    *(uint8_t*)0x22c6bbec4efc25bf = t693;

    // 0x22c6bbec4efc25cf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t694;
    *(uint8_t*)0x22c6bbec4efc25bf = t694;

    // 0x22c6bbec4efc25d1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t695;
    *(uint8_t*)0x22c6bbec4efc25bf = t695;

    // 0x22c6bbec4efc25d3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t696;
    *(uint8_t*)0x22c6bbec4efc25bf = t696;

    // 0x22c6bbec4efc25d5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t697;
    *(uint8_t*)0x22c6bbec4efc25bf = t697;

    // 0x22c6bbec4efc25d7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t698;
    *(uint8_t*)0x22c6bbec4efc25bf = t698;

    // 0x22c6bbec4efc25d9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t699;
    *(uint8_t*)0x22c6bbec4efc25bf = t699;

    // 0x22c6bbec4efc25db: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t700;
    *(uint8_t*)0x22c6bbec4efc25bf = t700;

    // 0x22c6bbec4efc25dd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t701;
    *(uint8_t*)0x22c6bbec4efc25bf = t701;

    // 0x22c6bbec4efc25df: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t702;
    *(uint8_t*)0x22c6bbec4efc25bf = t702;

    // 0x22c6bbec4efc25e1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t703;
    *(uint8_t*)0x22c6bbec4efc25bf = t703;

    // 0x22c6bbec4efc25e3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t704;
    *(uint8_t*)0x22c6bbec4efc25bf = t704;

    // 0x22c6bbec4efc25e5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t705;
    *(uint8_t*)0x22c6bbec4efc25bf = t705;

    // 0x22c6bbec4efc25e7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t706;
    *(uint8_t*)0x22c6bbec4efc25bf = t706;

    // 0x22c6bbec4efc25e9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t707;
    *(uint8_t*)0x22c6bbec4efc25bf = t707;

    // 0x22c6bbec4efc25eb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t708;
    *(uint8_t*)0x22c6bbec4efc25bf = t708;

    // 0x22c6bbec4efc25ed: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t709;
    *(uint8_t*)0x22c6bbec4efc25bf = t709;

    // 0x22c6bbec4efc25ef: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t710;
    *(uint8_t*)0x22c6bbec4efc25bf = t710;

    // 0x22c6bbec4efc25f1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t711;
    *(uint8_t*)0x22c6bbec4efc25bf = t711;

    // 0x22c6bbec4efc25f3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t712;
    *(uint8_t*)0x22c6bbec4efc25bf = t712;

    // 0x22c6bbec4efc25f5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t713;
    *(uint8_t*)0x22c6bbec4efc25bf = t713;

    // 0x22c6bbec4efc25f7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t714;
    *(uint8_t*)0x22c6bbec4efc25bf = t714;

    // 0x22c6bbec4efc25f9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t715;
    *(uint8_t*)0x22c6bbec4efc25bf = t715;

    // 0x22c6bbec4efc25fb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t716;
    *(uint8_t*)0x22c6bbec4efc25bf = t716;

    // 0x22c6bbec4efc25fd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t717;
    *(uint8_t*)0x22c6bbec4efc25bf = t717;

    // 0x22c6bbec4efc25ff: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t718;
    *(uint8_t*)0x22c6bbec4efc25bf = t718;

    // 0x22c6bbec4efc2601: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t719;
    *(uint8_t*)0x22c6bbec4efc25bf = t719;

    // 0x22c6bbec4efc2603: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t720;
    *(uint8_t*)0x22c6bbec4efc25bf = t720;

    // 0x22c6bbec4efc2605: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t721;
    *(uint8_t*)0x22c6bbec4efc25bf = t721;

    // 0x22c6bbec4efc2607: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t722;
    *(uint8_t*)0x22c6bbec4efc25bf = t722;

    // 0x22c6bbec4efc2609: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t723;
    *(uint8_t*)0x22c6bbec4efc25bf = t723;

    // 0x22c6bbec4efc260b: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t724;
    *(uint8_t*)0x22c6bbec4efc25bf = t724;

    // 0x22c6bbec4efc260d: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t725;
    *(uint8_t*)0x22c6bbec4efc25bf = t725;

    // 0x22c6bbec4efc260f: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t726;
    *(uint8_t*)0x22c6bbec4efc25bf = t726;

    // 0x22c6bbec4efc2611: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t727;
    *(uint8_t*)0x22c6bbec4efc25bf = t727;

    // 0x22c6bbec4efc2613: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t728;
    *(uint8_t*)0x22c6bbec4efc25bf = t728;
```
