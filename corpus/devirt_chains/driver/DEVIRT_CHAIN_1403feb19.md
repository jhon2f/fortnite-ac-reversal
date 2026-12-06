# Devirtualized pseudocode — chain driver_1403feb19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403feb19` |
| seed | `0xbe6025736eb2e772` |
| insns_emulated | `4000` |
| expected_insns | `1507` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258c6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1438 |
| raw mem_writes | 6220 |
| stmts after lifting | 2950 |
| constant-only writes before fold | 1868 |
| constant-only writes after fold  | 1868 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 1131 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.98 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258c8
```

## CSE common sub-expressions

```
    t1 = (v3967 - v3969)
    t2 = (v3989 + v3969)
    t3 = (v5909 ^ v5905)
    t4 = (v5911 * v5905)
    t5 = (v5922 >> 0x3c)
    t6 = (v5931 >> 0x20)
    t7 = (v5933 >> (zext<64>(extract<7:0>(v5924)) & 0x3f))
    t8 = (v5949 ^ v5947)
    t9 = (v5951 * v5947)
   t10 = (v5962 >> 0x3c)
   t11 = (v5971 >> 0x20)
   t12 = (v5973 >> (zext<64>(extract<7:0>(v5964)) & 0x3f))
   t13 = (v5940 ^ v5918)
   t14 = (v5987 * v5905)
   t15 = (v5980 ^ v5958)
   t16 = (v5998 * v5947)
   t17 = (v6011 ^ v6009)
   t18 = (v6013 * v6009)
   t19 = (v6024 >> 0x3c)
   t20 = (v6033 >> 0x20)
   t21 = (v6035 >> (zext<64>(extract<7:0>(v6026)) & 0x3f))
   t22 = (v6042 ^ v6020)
   t23 = (v6049 * v6009)
   t24 = (v6056 ^ v6005)
   t25 = (v6069 ^ v6067)
   t26 = (v6071 * v6067)
   t27 = (v6082 >> 0x3c)
   t28 = (v6091 >> 0x20)
   t29 = (v6093 >> (zext<64>(extract<7:0>(v6084)) & 0x3f))
   t30 = (v6107 ^ v6060)
   t31 = (v6100 ^ v6078)
   t32 = (v6116 * v6067)
   t33 = (v6123 ^ v6005)
   t34 = (v6134 ^ v6127)
   t35 = (v5994 ^ v6005)
   t36 = (v6161 + v6143)
   t37 = (v6136 | v6109)
   t38 = concat(0x0, ((v6183 == 1) ? 0x1 : 0x0))
   t39 = (v6189 ^ v6187)
   t40 = (v6191 * v6187)
   t41 = (v6202 >> 0x3c)
   t42 = (v6211 >> 0x20)
   t43 = (v6213 >> (zext<64>(extract<7:0>(v6204)) & 0x3f))
   t44 = (v6220 ^ v6198)
   t45 = (v6227 * v6187)
   t46 = (v6234 ^ v6005)
   t47 = concat(0x0, ((v6260 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6308)
   t49 = (v6163 * v6316)
   t50 = (v6515 - v6474)
   t51 = (v6525 + v6474)
   t52 = (v6718 - v6710)
   t53 = (v6728 + v6720)
   t54 = (v6970 - v6784)
   t55 = (v7188 - v6784)
   t56 = (v7190 - v6993)
   t57 = (v7206 + v7198)
   t58 = (v7420 + v6784)
   t59 = (v7430 - v7422)
   t60 = (v7619 - v6784)
   t61 = (v7621 - v6993)
   t62 = (v7653 + v7645)
   t63 = (v7422 + v3037)
   t64 = (v7688 + v7680)
   t65 = (v8087 & 0xffffffffffffff00)
   t66 = (v8096 + v8104)
   t67 = (v8114 * v8085)
   t68 = (v8395 - v8397)
   t69 = (v8399 + v8407)
   t70 = (v8452 - v8397)
   t71 = (v8460 + v8407)
   t72 = (v8476 - v8510)
   t73 = (v8484 + v8510)
   t74 = (v8678 - v8671)
   t75 = (v8688 + v8680)
   t76 = (v8700 + v8733)
   t77 = (v8765 - v8758)
   t78 = (v8775 + v8767)
   t79 = (v8791 + v8785)
   t80 = (v8818 - v3193)
   t81 = -(v9247)
   t82 = (v8820 - v9277)
   t83 = (v9293 * v3154)
   t84 = (v9295 - v9247)
   t85 = (v9313 - v9273)
   t86 = (v9273 + v9247)
   t87 = (v9388 * v6309)
   t88 = (v9386 - v9390)
   t89 = (v9394 + v9378)
   t90 = (v9402 - v9363)
   t91 = (v9390 + v9363)
   t92 = (v9404 - v9432)
   t93 = (v9450 - v9420)
   t94 = (v9457 - v9432)
   t95 = (v9481 + v9473)
   t96 = (v9412 - v9432)
   t97 = (v9511 + v9503)
   t98 = (v9420 + v9432)
   t99 = (v9545 - v9491)
  t100 = (v9521 - v9491)
  t101 = (v9537 + v9491)
  t102 = (v9591 + v9583)
  t103 = concat(extract<63:8>(v9605), 0x0)
  t104 = (v9940 - v9933)
  t105 = (v10058 - v6143)
  t106 = (v10068 + v10060)
  t107 = (v10100 * v6309)
  t108 = (v10106 + v10102)
  t109 = (v10128 * v10130)
  t110 = (v10102 - v10116)
  t111 = (v10158 + v10150)
  t112 = (v10370 - v10362)
  t113 = (v10380 + v10372)
  t114 = (v10394 - v10362)
  t115 = (v10414 + v10412)
  t116 = (v10362 + v3037)
  t117 = (v10440 + v10432)
  t118 = (v10473 * v6309)
  t119 = (v10487 + v10479)
  t120 = (v10479 - v10497)
  t121 = (v10509 + v10501)
  t122 = (v10531 + v10523)
  t123 = (v10553 + v10545)
  t124 = (v10475 + v3141)
  t125 = (v10567 + v10116)
  t126 = (v10583 + v10497)
  t127 = (v10623 + v10615)
  t128 = (v10625 + v7702)
  t129 = (v10809 * v10807)
  t130 = (v10815 >> 0x20)
  t131 = (v10824 >> 0x3c)
  t132 = (v10817 >> (zext<64>(extract<7:0>(v10826)) & 0x3f))
  t133 = (v10833 ^ v10811)
  t134 = (v10842 * v10807)
  t135 = (v10849 ^ v10803)
  t136 = (v10874 * v10853)
  t137 = -(v10876)
  t138 = (v10892 * v10853)
  t139 = (v10898 ^ v10803)
  t140 = (v10900 ^ v10894)
  t141 = (v10914 * v10853)
  t142 = (v10920 - v10916)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v3050)
  t228 = extract<55:48>(v3050)
  t229 = extract<47:40>(v3050)
  t230 = extract<39:32>(v3050)
  t231 = extract<31:24>(v3050)
  t232 = extract<23:16>(v3050)
  t233 = extract<15:8>(v3050)
  t234 = extract<63:56>(v3089)
  t235 = extract<55:48>(v3089)
  t236 = extract<47:40>(v3089)
  t237 = extract<39:32>(v3089)
  t238 = extract<31:24>(v3089)
  t239 = extract<23:16>(v3089)
  t240 = extract<15:8>(v3089)
  t241 = extract<63:56>(v3102)
  t242 = extract<55:48>(v3102)
  t243 = extract<47:40>(v3102)
  t244 = extract<39:32>(v3102)
  t245 = extract<31:24>(v3102)
  t246 = extract<23:16>(v3102)
  t247 = extract<15:8>(v3102)
  t248 = extract<63:56>(v3115)
  t249 = extract<55:48>(v3115)
  t250 = extract<47:40>(v3115)
  t251 = extract<39:32>(v3115)
  t252 = extract<31:24>(v3115)
  t253 = extract<23:16>(v3115)
  t254 = extract<15:8>(v3115)
  t255 = extract<63:56>(v3154)
  t256 = extract<55:48>(v3154)
  t257 = extract<47:40>(v3154)
  t258 = extract<39:32>(v3154)
  t259 = extract<31:24>(v3154)
  t260 = extract<23:16>(v3154)
  t261 = extract<15:8>(v3154)
  t262 = extract<63:56>(v3180)
  t263 = extract<55:48>(v3180)
  t264 = extract<47:40>(v3180)
  t265 = extract<39:32>(v3180)
  t266 = extract<31:24>(v3180)
  t267 = extract<23:16>(v3180)
  t268 = extract<15:8>(v3180)
  t269 = extract<63:56>(v3193)
  t270 = extract<55:48>(v3193)
  t271 = extract<47:40>(v3193)
  t272 = extract<39:32>(v3193)
  t273 = extract<31:24>(v3193)
  t274 = extract<23:16>(v3193)
  t275 = extract<15:8>(v3193)
  t276 = extract<63:56>(v3206)
  t277 = extract<55:48>(v3206)
  t278 = extract<47:40>(v3206)
  t279 = extract<39:32>(v3206)
  t280 = extract<31:24>(v3206)
  t281 = extract<23:16>(v3206)
  t282 = extract<15:8>(v3206)
  t283 = extract<63:56>(v3245)
  t284 = extract<55:48>(v3245)
  t285 = extract<47:40>(v3245)
  t286 = extract<39:32>(v3245)
  t287 = extract<31:24>(v3245)
  t288 = extract<23:16>(v3245)
  t289 = extract<15:8>(v3245)
  t290 = extract<63:56>(v3993)
  t291 = extract<55:48>(v3993)
  t292 = extract<47:40>(v3993)
  t293 = extract<39:32>(v3993)
  t294 = extract<31:24>(v3993)
  t295 = extract<23:16>(v3993)
  t296 = extract<15:8>(v3993)
  t297 = extract<63:56>(v6143)
  t298 = extract<55:48>(v6143)
  t299 = extract<47:40>(v6143)
  t300 = extract<39:32>(v6143)
  t301 = extract<31:24>(v6143)
  t302 = extract<23:16>(v6143)
  t303 = extract<15:8>(v6143)
  t304 = (v6238 - v6245)
  t305 = (extract<31:0>(v6264) & extract<31:0>(v6185))
  t306 = extract<63:56>(v6309)
  t307 = extract<55:48>(v6309)
  t308 = extract<47:40>(v6309)
  t309 = extract<39:32>(v6309)
  t310 = extract<31:24>(v6308)
  t311 = extract<23:16>(v6308)
  t312 = extract<15:8>(v6308)
  t313 = extract<63:56>(v7702)
  t314 = extract<55:48>(v7702)
  t315 = extract<47:40>(v7702)
  t316 = extract<39:32>(v7702)
  t317 = extract<31:24>(v7702)
  t318 = extract<23:16>(v7702)
  t319 = extract<15:8>(v7702)
  t320 = extract<63:56>(v8554)
  t321 = extract<55:48>(v8554)
  t322 = extract<47:40>(v8554)
  t323 = extract<39:32>(v8554)
  t324 = extract<31:24>(v8554)
  t325 = extract<23:16>(v8554)
  t326 = extract<15:8>(v8554)
  t327 = extract<63:56>(v8737)
  t328 = extract<55:48>(v8737)
  t329 = extract<47:40>(v8737)
  t330 = extract<39:32>(v8737)
  t331 = extract<31:24>(v8737)
  t332 = extract<23:16>(v8737)
  t333 = extract<15:8>(v8737)
  t334 = extract<63:56>(v8799)
  t335 = extract<55:48>(v8799)
  t336 = extract<47:40>(v8799)
  t337 = extract<39:32>(v8799)
  t338 = extract<31:24>(v8799)
  t339 = extract<23:16>(v8799)
  t340 = extract<15:8>(v8799)
  t341 = extract<63:56>(v9788)
  t342 = extract<55:48>(v9788)
  t343 = extract<47:40>(v9788)
  t344 = extract<39:32>(v9788)
  t345 = extract<31:24>(v9788)
  t346 = extract<23:16>(v9788)
  t347 = extract<15:8>(v9788)
  t348 = extract<63:56>(v9838)
  t349 = extract<55:48>(v9838)
  t350 = extract<47:40>(v9838)
  t351 = extract<39:32>(v9838)
  t352 = extract<31:24>(v9838)
  t353 = extract<23:16>(v9838)
  t354 = extract<15:8>(v9838)
  t355 = extract<63:56>(v9864)
  t356 = extract<55:48>(v9864)
  t357 = extract<47:40>(v9864)
  t358 = extract<39:32>(v9864)
  t359 = extract<31:24>(v9864)
  t360 = extract<23:16>(v9864)
  t361 = extract<15:8>(v9864)
  t362 = extract<63:56>(v9877)
  t363 = extract<55:48>(v9877)
  t364 = extract<47:40>(v9877)
  t365 = extract<39:32>(v9877)
  t366 = extract<31:24>(v9877)
  t367 = extract<23:16>(v9877)
  t368 = extract<15:8>(v9877)
  t369 = extract<63:56>(v9351)
  t370 = extract<55:48>(v9351)
  t371 = extract<47:40>(v9351)
  t372 = extract<39:32>(v9351)
  t373 = extract<31:24>(v9351)
  t374 = extract<23:16>(v9351)
  t375 = extract<15:8>(v9351)
  t376 = extract<63:56>(v9605)
  t377 = extract<55:48>(v9605)
  t378 = extract<47:40>(v9605)
  t379 = extract<39:32>(v9605)
  t380 = extract<31:24>(v9605)
  t381 = extract<23:16>(v9605)
  t382 = extract<15:8>(v9605)
  t383 = extract<63:56>(v10454)
  t384 = extract<55:48>(v10454)
  t385 = extract<47:40>(v10454)
  t386 = extract<39:32>(v10454)
  t387 = extract<31:24>(v10454)
  t388 = extract<23:16>(v10454)
  t389 = extract<15:8>(v10454)
  t390 = extract<63:56>(v10681)
  t391 = extract<55:48>(v10681)
  t392 = extract<47:40>(v10681)
  t393 = extract<39:32>(v10681)
  t394 = extract<31:24>(v10681)
  t395 = extract<23:16>(v10681)
  t396 = extract<15:8>(v10681)
  t397 = extract<63:56>(v10689)
  t398 = extract<55:48>(v10689)
  t399 = extract<47:40>(v10689)
  t400 = extract<39:32>(v10689)
  t401 = extract<31:24>(v10689)
  t402 = extract<23:16>(v10689)
  t403 = extract<15:8>(v10689)
  t404 = extract<63:56>(v10721)
  t405 = extract<55:48>(v10721)
  t406 = extract<47:40>(v10721)
  t407 = extract<39:32>(v10721)
  t408 = extract<31:24>(v10721)
  t409 = extract<23:16>(v10721)
  t410 = extract<15:8>(v10721)
  t411 = extract<63:56>(v10719)
  t412 = extract<55:48>(v10719)
  t413 = extract<47:40>(v10719)
  t414 = extract<39:32>(v10719)
  t415 = extract<31:24>(v10719)
  t416 = extract<23:16>(v10719)
  t417 = extract<15:8>(v10719)
  t418 = extract<7:0>(v10867)
  t419 = (0x2 * extract<7:0>(v10867))
  t420 = (0x3 * extract<7:0>(v10867))
  t421 = (0x4 * extract<7:0>(v10867))
  t422 = (0x5 * extract<7:0>(v10867))
  t423 = (0x6 * extract<7:0>(v10867))
  t424 = (0x7 * extract<7:0>(v10867))
  t425 = (0x8 * extract<7:0>(v10867))
  t426 = (0x9 * extract<7:0>(v10867))
  t427 = (0xa * extract<7:0>(v10867))
  t428 = (0xb * extract<7:0>(v10867))
  t429 = (0xc * extract<7:0>(v10867))
  t430 = (0xd * extract<7:0>(v10867))
  t431 = (0xe * extract<7:0>(v10867))
  t432 = (0xf * extract<7:0>(v10867))
  t433 = (0x10 * extract<7:0>(v10867))
  t434 = (0x11 * extract<7:0>(v10867))
  t435 = (0x12 * extract<7:0>(v10867))
  t436 = (0x13 * extract<7:0>(v10867))
  t437 = (0x14 * extract<7:0>(v10867))
  t438 = (0x15 * extract<7:0>(v10867))
  t439 = (0x16 * extract<7:0>(v10867))
  t440 = (0x17 * extract<7:0>(v10867))
  t441 = (0x18 * extract<7:0>(v10867))
  t442 = (0x19 * extract<7:0>(v10867))
  t443 = (0x1a * extract<7:0>(v10867))
  t444 = (0x1b * extract<7:0>(v10867))
  t445 = (0x1c * extract<7:0>(v10867))
  t446 = (0x1d * extract<7:0>(v10867))
  t447 = (0x1e * extract<7:0>(v10867))
  t448 = (0x1f * extract<7:0>(v10867))
  t449 = (0x20 * extract<7:0>(v10867))
  t450 = (0x21 * extract<7:0>(v10867))
  t451 = (0x22 * extract<7:0>(v10867))
  t452 = (0x23 * extract<7:0>(v10867))
  t453 = (0x24 * extract<7:0>(v10867))
  t454 = (0x25 * extract<7:0>(v10867))
  t455 = (0x26 * extract<7:0>(v10867))
  t456 = (0x27 * extract<7:0>(v10867))
  t457 = (0x28 * extract<7:0>(v10867))
  t458 = (0x29 * extract<7:0>(v10867))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428180a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c5fa9c: mov rbp, rsp
    rbp = v2770;

    // 0x140c5fabc: mov rax, rcx
    rax = v2792;

    // 0x140c5faca: mov rdx, rcx
    rdx = v2792;

    // 0x140c5fae1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140c5faf0: mov r8, rcx
    r8 = v2883;

    // 0x140c5fb28: mov r11, rdx
    r11 = v2942;

    // 0x140c5fb47: mov r10, rcx
    r10 = v2923;

    // 0x140c5fb59: mov rax, rcx
    rax = v3006;

    // 0x140c5fb5c: mov rdi, rcx
    rdi = v3006;

    // 0x140c5fb62: mov r9, r8
    r9 = v2890;

    // 0x140c5fb6c: imul rax, rdx
    rax = v3012;

    // 0x140c5fb70: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c5fb7b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c5fb9f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140c5fbab: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c5fbb4: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c5fbc3: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140c5fbcf: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140c5fbde: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c5fbed: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140c5fbf9: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c5fc08: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140c5fc17: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140c5fc44: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c5fc5c: lea rax, [rcx + rdx]
    rax = v3260;

    // 0x140c5fc74: add rax, rcx
    rax = v3301;

    // 0x140c5fc88: mov rdx, r8
    rdx = v3128;

    // 0x140c5fca2: imul rax, r11
    rax = v3309;

    // 0x140c5fca6: mov rcx, r9
    rcx = v3368;

    // 0x140c5fcac: imul rcx, r10
    rcx = v3382;

    // 0x140c5fcef: mov r14, rcx
    r14 = v3468;

    // 0x140c5fcff: add rdx, rcx
    rdx = v3479;

    // 0x140c5fd05: mov rax, rcx
    rax = v3468;

    // 0x140c5fd16: add r15, rcx
    r15 = v3505;

    // 0x140c5fd63: mov r8, rdx
    r8 = v3610;

    // 0x140c5fd69: imul r8, qword ptr [rbp - 0x10]
    r8 = v3614;

    // 0x140c5fd78: add rbx, rcx
    rbx = v3626;

    // 0x140c5fd9a: imul rbx, qword ptr [rbp - 0x28]
    rbx = v3676;

    // 0x140c5fdc0: imul r14, qword ptr [rbp - 0x20]
    r14 = v3715;

    // 0x140c5fde0: mov r10, rcx
    r10 = v3468;

    // 0x140c5fdeb: mov r11, r10
    r11 = v3770;

    // 0x140c5fe08: or rax, r11
    rax = v3781;

    // 0x140c5fe11: mov rsi, r10
    rsi = v3770;

    // 0x140c5fe34: or rax, rsi
    rax = v3912;

    // 0x140c5fe4c: btr rax, 0x3f
    rax = v3919;

    // 0x140c5fe51: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3180;

    // 0x140c5fe58: sub rax, rsi
    rax = t1;

    // 0x140c5fe5b: add rax, rcx
    rax = v3971;

    // 0x140c5fe5e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2923;

    // 0x140c5fe62: imul rax, rdx
    rax = v3979;

    // 0x140c5fe66: add rax, rsi
    rax = t2;

    // 0x140c5fe69: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3737;

    // 0x140c5fe7c: mov rax, r15
    rax = v4028;

    // 0x140c5fe82: imul rax, qword ptr [rbp - 0x10]
    rax = v4032;

    // 0x140c5fe94: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x140c5fe9b: mov rax, r8
    rax = v4065;

    // 0x140c5fea1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2942;

    // 0x140c5fea5: imul rax, r14
    rax = v4069;

    // 0x140c5fea9: mov rcx, r9
    rcx = v3368;

    // 0x140c5feaf: imul rcx, rdx
    rcx = v4085;

    // 0x140c5feb3: mov r12, rdx
    r12 = v3987;

    // 0x140c5fec4: mov r11, qword ptr [rbp - 0x30]
    r11 = v3433;

    // 0x140c5fed9: mov rdx, rsi
    rdx = v4131;

    // 0x140c5fedc: mov rdi, rsi
    rdi = v4131;

    // 0x140c5fef2: or rax, rdx
    rax = v4144;

    // 0x140c5fef7: mov rdx, rdi
    rdx = v4153;

    // 0x140c5fefa: mov r10, rdi
    r10 = v4153;

    // 0x140c5ff24: or rax, rdx
    rax = v4268;

    // 0x140c5ff29: mov rdx, r10
    rdx = v4212;

    // 0x140c5ff3e: btr rax, 0x3f
    rax = v4275;

    // 0x140c5ff43: or rax, rcx
    rax = v4325;

    // 0x140c5ff4c: mov rdx, r15
    rdx = v4028;

    // 0x140c5ff6e: mov r8, qword ptr [rbp - 0x50]
    r8 = v2831;

    // 0x140c5ff76: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3167;

    // 0x140c5ff88: mov rdx, r14
    rdx = v4077;

    // 0x140c5ff8b: imul rcx, r14
    rcx = v4416;

    // 0x140c5ff92: mov r10, r12
    r10 = v4097;

    // 0x140c5ff95: imul r9, r12
    r9 = v4430;

    // 0x140c5ffaf: mov rax, qword ptr [rbp - 0xb8]
    rax = v2890;

    // 0x140c5ffb9: imul rax, rdx
    rax = v4478;

    // 0x140c5ffbd: mov rbx, rdx
    rbx = v4424;

    // 0x140c5ffcd: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3141;

    // 0x140c5ffd4: mov rdi, r8
    rdi = v4501;

    // 0x140c5ffed: imul rdx, r12
    rdx = v4531;

    // 0x140c60003: mov r9, r11
    r9 = v4125;

    // 0x140c6001b: mov r12, qword ptr [rbp - 0x48]
    r12 = v3128;

    // 0x140c60022: mov rdx, r15
    rdx = v4599;

    // 0x140c60035: mov rax, qword ptr [rbp - 0x10]
    rax = v2993;

    // 0x140c60039: imul rsi, rax
    rsi = v4619;

    // 0x140c6005e: mov rdx, r15
    rdx = v4599;

    // 0x140c60071: imul rsi, rax
    rsi = v4683;

    // 0x140c600be: mov rdx, r15
    rdx = v4599;

    // 0x140c600d1: imul rsi, rax
    rsi = v4786;

    // 0x140c60125: imul rdx, rbx
    rdx = v4859;

    // 0x140c60139: imul rax, r10
    rax = v4898;

    // 0x140c60198: mov rdx, rcx
    rdx = v5009;

    // 0x140c601a5: add rdx, r14
    rdx = v5027;

    // 0x140c601a8: imul rdx, rbx
    rdx = v5042;

    // 0x140c601ac: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3319;

    // 0x140c601c6: mov rdi, r10
    rdi = v4438;

    // 0x140c601c9: imul rsi, r10
    rsi = v5074;

    // 0x140c601e0: add rax, rcx
    rax = v5128;

    // 0x140c60222: imul rsi, rbx
    rsi = v5191;

    // 0x140c60246: imul rcx, rdi
    rcx = v5230;

    // 0x140c6024a: mov r15, rdi
    r15 = v5090;

    // 0x140c60277: add rsi, rdx
    rsi = v5287;

    // 0x140c602a7: lea r9, [rdi + r10]
    r9 = v5353;

    // 0x140c602ab: imul r9, rbx
    r9 = v5361;

    // 0x140c602cf: mov r8, qword ptr [rbp - 0x78]
    r8 = v3167;

    // 0x140c602d3: mov rsi, r8
    rsi = v5402;

    // 0x140c602e4: mov rax, rsi
    rax = v5406;

    // 0x140c602ea: mov r10, rax
    r10 = v5417;

    // 0x140c602f5: sub r11, rsi
    r11 = v5426;

    // 0x140c60305: mov r14, rsi
    r14 = v5438;

    // 0x140c60316: mov rax, rsi
    rax = v5438;

    // 0x140c6031c: mov rcx, rax
    rcx = v5458;

    // 0x140c6031f: mov r8, rdx
    r8 = v5459;

    // 0x140c60322: sub r14, rsi
    r14 = v5447;

    // 0x140c60325: add r8, r14
    r8 = v5467;

    // 0x140c60328: imul rbx, r15
    rbx = v5394;

    // 0x140c6032c: add rcx, r10
    rcx = v5422;

    // 0x140c6035b: mov rsi, rcx
    rsi = v5487;

    // 0x140c60368: mov r12, rcx
    r12 = v5487;

    // 0x140c603a0: mov rax, rcx
    rax = v5487;

    // 0x140c60420: add rax, rdi
    rax = v5874;

    // 0x140c60434: mov r12, qword ptr [rbp - 0x60]
    r12 = v3102;

    // 0x140c60438: mov rsi, r12
    rsi = v5907;

    // 0x140c6043b: xor rsi, rax
    rsi = t3;

    // 0x140c6043e: imul rsi, rax
    rsi = t4;

    // 0x140c60442: mov rcx, rsi
    rcx = v5918;

    // 0x140c60445: shr rcx, 0x3c
    rcx = t5;

    // 0x140c60449: mov r9, rsi
    r9 = v5918;

    // 0x140c6044c: shr r9, 0x20
    r9 = t6;

    // 0x140c60450: shr r9, cl
    r9 = t7;

    // 0x140c6045d: mov r8, r12
    r8 = v5907;

    // 0x140c60460: xor r8, rdi
    r8 = t8;

    // 0x140c60463: imul r8, rdi
    r8 = t9;

    // 0x140c60467: mov rcx, r8
    rcx = v5958;

    // 0x140c6046a: shr rcx, 0x3c
    rcx = t10;

    // 0x140c6046e: mov rdx, r8
    rdx = v5958;

    // 0x140c60471: shr rdx, 0x20
    rdx = t11;

    // 0x140c60475: shr rdx, cl
    rdx = t12;

    // 0x140c60478: xor r9, rsi
    r9 = t13;

    // 0x140c6047b: imul r9, rax
    r9 = t14;

    // 0x140c6047f: xor rdx, r8
    rdx = t15;

    // 0x140c60482: imul rdx, rdi
    rdx = t16;

    // 0x140c60490: mov rdi, r12
    rdi = v5907;

    // 0x140c60493: xor rdi, rsi
    rdi = t17;

    // 0x140c60496: imul rdi, rsi
    rdi = t18;

    // 0x140c6049a: mov rcx, rdi
    rcx = v6020;

    // 0x140c6049d: shr rcx, 0x3c
    rcx = t19;

    // 0x140c604a1: mov rax, rdi
    rax = v6020;

    // 0x140c604a4: shr rax, 0x20
    rax = t20;

    // 0x140c604a8: shr rax, cl
    rax = t21;

    // 0x140c604ab: xor rax, rdi
    rax = t22;

    // 0x140c604ae: imul rax, rsi
    rax = t23;

    // 0x140c604b2: xor rax, rdx
    rax = t24;

    // 0x140c604bf: mov rdi, r12
    rdi = v5907;

    // 0x140c604c2: xor rdi, rsi
    rdi = t25;

    // 0x140c604c5: imul rdi, rsi
    rdi = t26;

    // 0x140c604c9: mov rcx, rdi
    rcx = v6078;

    // 0x140c604cc: shr rcx, 0x3c
    rcx = t27;

    // 0x140c604d0: mov r8, rdi
    r8 = v6078;

    // 0x140c604d3: shr r8, 0x20
    r8 = t28;

    // 0x140c604d7: shr r8, cl
    r8 = t29;

    // 0x140c604e4: xor rcx, rax
    rcx = t30;

    // 0x140c604e7: xor r8, rdi
    r8 = t31;

    // 0x140c604ea: imul r8, rsi
    r8 = t32;

    // 0x140c604ee: xor r8, rdx
    r8 = t33;

    // 0x140c604fb: xor rdi, r8
    rdi = t34;

    // 0x140c604fe: xor r9, rdx
    r9 = t35;

    // 0x140c6050f: add rax, r9
    rax = t36;

    // 0x140c60514: or rdi, rcx
    rdi = t37;

    // 0x140c60517: sete sil
    rsi = t38;

    // 0x140c60525: mov r8, r12
    r8 = v5907;

    // 0x140c60528: xor r8, rdi
    r8 = t39;

    // 0x140c6052b: imul r8, rdi
    r8 = t40;

    // 0x140c6052f: mov rcx, r8
    rcx = v6198;

    // 0x140c60532: shr rcx, 0x3c
    rcx = t41;

    // 0x140c60536: mov r9, r8
    r9 = v6198;

    // 0x140c60539: shr r9, 0x20
    r9 = t42;

    // 0x140c6053d: shr r9, cl
    r9 = t43;

    // 0x140c60540: xor r9, r8
    r9 = t44;

    // 0x140c60543: imul r9, rdi
    r9 = t45;

    // 0x140c60547: xor r9, rdx
    r9 = t46;

    // 0x140c60559: sete dl
    rdx = t47;

    // 0x140c6055c: mov r9, rdx
    r9 = v6262;

    // 0x140c60569: mov r11, qword ptr [rbp - 0x58]
    r11 = v3770;

    // 0x140c6056d: mov r8, r11
    r8 = v6268;

    // 0x140c60570: xor r8, rdx
    r8 = v6266;

    // 0x140c60577: mov rcx, r8
    rcx = v6279;

    // 0x140c6057e: mov rdi, r8
    rdi = v6279;

    // 0x140c60588: and r9d, esi
    r9 = t48;

    // 0x140c6058b: mov r10, r9
    r10 = v6309;

    // 0x140c605a3: mov r8, r11
    r8 = v6268;

    // 0x140c605a6: xor r8, rsi
    r8 = v6340;

    // 0x140c605ad: mov rcx, r8
    rcx = v6351;

    // 0x140c605b4: mov rdx, r8
    rdx = v6351;

    // 0x140c605d2: mov r8, r11
    r8 = v6268;

    // 0x140c605d5: xor r8, rsi
    r8 = v6398;

    // 0x140c605dc: mov rcx, r8
    rcx = v6409;

    // 0x140c605e3: mov r9, r8
    r9 = v6409;

    // 0x140c60611: imul rax, r10
    rax = t49;

    // 0x140c60615: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2874;

    // 0x140c60628: mov r10, qword ptr [rbp - 0x28]
    r10 = v2942;

    // 0x140c6063d: sub rdi, rax
    rdi = t50;

    // 0x140c60640: imul rdi, r8
    rdi = v6517;

    // 0x140c60654: mov r8, r11
    r8 = v6268;

    // 0x140c60657: xor r8, rsi
    r8 = v6538;

    // 0x140c6065e: mov rcx, r8
    rcx = v6549;

    // 0x140c60665: mov r9, r8
    r9 = v6549;

    // 0x140c60676: mov r8, r10
    r8 = v6495;

    // 0x140c6069b: mov r8, rsi
    r8 = v6621;

    // 0x140c606ac: mov r9, r11
    r9 = v6268;

    // 0x140c606af: xor r9, rsi
    r9 = v6641;

    // 0x140c606b6: mov rcx, r9
    rcx = v6652;

    // 0x140c606b9: mov r10, r9
    r10 = v6652;

    // 0x140c606d8: add rdi, rax
    rdi = t51;

    // 0x140c606db: mov rcx, r9
    rcx = v6692;

    // 0x140c606de: sub rcx, rdi
    rcx = t52;

    // 0x140c606eb: add r15, rcx
    r15 = t53;

    // 0x140c606fc: mov r12, qword ptr [rbp - 0x40]
    r12 = v4575;

    // 0x140c60700: mov r8, r12
    r8 = v6744;

    // 0x140c60703: xor r8, rdx
    r8 = v6742;

    // 0x140c6070a: mov rcx, r8
    rcx = v6755;

    // 0x140c60711: mov rsi, r8
    rsi = v6755;

    // 0x140c6071b: add r15, rdi
    r15 = v6710;

    // 0x140c6072f: mov rdi, r12
    rdi = v6744;

    // 0x140c60732: xor rdi, rdx
    rdi = v6803;

    // 0x140c60739: mov rcx, rdi
    rcx = v6814;

    // 0x140c60740: mov r8, rdi
    r8 = v6814;

    // 0x140c60772: mov rdi, r12
    rdi = v6744;

    // 0x140c60775: xor rdi, rdx
    rdi = v6881;

    // 0x140c6077c: mov rcx, rdi
    rcx = v6892;

    // 0x140c60783: mov r8, rdi
    r8 = v6892;

    // 0x140c607ae: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2923;

    // 0x140c607bf: sub rdx, r15
    rdx = t54;

    // 0x140c607c9: imul rdx, rcx
    rdx = v6972;

    // 0x140c607cd: mov rcx, rax
    rcx = v6863;

    // 0x140c607e3: mov r8, r12
    r8 = v6744;

    // 0x140c607e6: xor r8, rdi
    r8 = v7015;

    // 0x140c607ed: mov rcx, r8
    rcx = v7026;

    // 0x140c607f4: mov r9, r8
    r9 = v7026;

    // 0x140c6082a: mov rax, rdi
    rax = v7099;

    // 0x140c6083b: mov r8, r12
    r8 = v6744;

    // 0x140c6083e: xor r8, rdi
    r8 = v7119;

    // 0x140c60845: mov rcx, r8
    rcx = v7130;

    // 0x140c6084c: mov r9, r8
    r9 = v7130;

    // 0x140c60867: mov rcx, r9
    rcx = v7170;

    // 0x140c6086a: sub rcx, r15
    rcx = t55;

    // 0x140c6086d: sub rcx, rdx
    rcx = t56;

    // 0x140c6087a: add rsi, rcx
    rsi = t57;

    // 0x140c60887: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3167;

    // 0x140c6088b: mov r9, rbx
    r9 = v7218;

    // 0x140c6088e: xor r9, r8
    r9 = v7216;

    // 0x140c60895: mov rcx, r9
    rcx = v7229;

    // 0x140c6089c: mov rdi, r9
    rdi = v7229;

    // 0x140c608b0: mov r11, rbx
    r11 = v7218;

    // 0x140c608b3: mov r14, rbx
    r14 = v7218;

    // 0x140c608b6: xor r11, r10
    r11 = v7258;

    // 0x140c608bd: mov rcx, r11
    rcx = v7271;

    // 0x140c608c4: mov rbx, r11
    rbx = v7271;

    // 0x140c608f6: mov r9, r14
    r9 = v7262;

    // 0x140c608f9: xor r9, r8
    r9 = v7338;

    // 0x140c60900: mov rcx, r9
    rcx = v7349;

    // 0x140c60907: mov r11, r9
    r11 = v7349;

    // 0x140c6092c: mov r11, qword ptr [rbp - 0x30]
    r11 = v3433;

    // 0x140c60936: lea r8, [rdx + rsi]
    r8 = v6993;

    // 0x140c6093a: add r8, r15
    r8 = t58;

    // 0x140c60947: sub r9, r8
    r9 = t59;

    // 0x140c60969: mov rbx, r14
    rbx = v7262;

    // 0x140c6096c: mov rax, r14
    rax = v7262;

    // 0x140c6096f: xor rbx, r11
    rbx = v7473;

    // 0x140c60976: mov rcx, rbx
    rcx = v7486;

    // 0x140c6097d: mov r14, rbx
    r14 = v7486;

    // 0x140c609af: xor rax, r11
    rax = v7552;

    // 0x140c609b6: mov rcx, rax
    rcx = v7561;

    // 0x140c609bd: mov r14, rax
    r14 = v7561;

    // 0x140c609d8: mov rcx, r14
    rcx = v7601;

    // 0x140c609db: sub rcx, r15
    rcx = t60;

    // 0x140c609de: sub rcx, rdx
    rcx = t61;

    // 0x140c609e1: sub rcx, rsi
    rcx = v7629;

    // 0x140c609e4: sub rcx, r9
    rcx = v7637;

    // 0x140c609f1: add rax, rcx
    rax = t62;

    // 0x140c609fb: add r8, qword ptr [rbp - 0xf8]
    r8 = t63;

    // 0x140c60a02: add r8, r9
    r8 = v7672;

    // 0x140c60a0f: add rcx, r8
    rcx = t64;

    // 0x140c60a16: add rcx, rax
    rcx = v7690;

    // 0x140c60a22: mov r11, qword ptr [rbp - 0x118]
    r11 = v5150;

    // 0x140c60a4e: mov rcx, r11
    rcx = v7723;

    // 0x140c60a59: mov r8, r11
    r8 = v7723;

    // 0x140c60a90: mov rdx, r11
    rdx = v7723;

    // 0x140c60a97: mov r9, r11
    r9 = v7723;

    // 0x140c60ae3: mov r8, qword ptr [rbp - 0x138]
    r8 = v4153;

    // 0x140c60aed: imul r8, qword ptr [rbp - 0x38]
    r8 = v8046;

    // 0x140c60af5: mov r15, r13
    r15 = v6478;

    // 0x140c60b01: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3050;

    // 0x140c60b08: mov rax, rdx
    rax = v8085;

    // 0x140c60b0b: and rax, 0xffffffffffffff00
    rax = t65;

    // 0x140c60b11: sub rax, r8
    rax = v8089;

    // 0x140c60b17: add rax, rcx
    rax = t66;

    // 0x140c60b24: imul r13, rdx
    r13 = t67;

    // 0x140c60b28: sub rdx, r8
    rdx = v8085;

    // 0x140c60b2e: mov r14, r15
    r14 = v8066;

    // 0x140c60b37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4575;

    // 0x140c60b3e: mov rcx, rdx
    rcx = v8120;

    // 0x140c60b41: mov r9, qword ptr [rbp - 0x28]
    r9 = v6621;

    // 0x140c60b49: sub rsi, r8
    rsi = v8149;

    // 0x140c60b4c: sub rsi, rcx
    rsi = v8164;

    // 0x140c60b4f: mov r10, qword ptr [rbp - 0x50]
    r10 = v6980;

    // 0x140c60b5b: sub rdx, rdi
    rdx = v8120;

    // 0x140c60b5e: add rdi, r8
    rdi = v8058;

    // 0x140c60b61: sub r13, r8
    r13 = v8116;

    // 0x140c60b64: sub rax, rcx
    rax = v8106;

    // 0x140c60b67: sub r13, rcx
    r13 = v8204;

    // 0x140c60b6a: sub rax, rsi
    rax = v8212;

    // 0x140c60b6d: sub r13, rsi
    r13 = v8220;

    // 0x140c60b70: mov r8, qword ptr [rbp - 0x58]
    r8 = v7099;

    // 0x140c60b78: add rdi, rdx
    rdi = v8246;

    // 0x140c60b7b: sub rax, rdx
    rax = v8228;

    // 0x140c60b7e: sub r13, rdx
    r13 = v8236;

    // 0x140c60b81: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7440;

    // 0x140c60b89: add rdi, rax
    rdi = v8276;

    // 0x140c60b8c: sub r13, rax
    r13 = v8266;

    // 0x140c60b93: add r13, rdi
    r13 = v8280;

    // 0x140c60b96: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3063;

    // 0x140c60b9d: mov rcx, rsi
    rcx = v8308;

    // 0x140c60bae: mov rax, rcx
    rax = v8312;

    // 0x140c60bc2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3076;

    // 0x140c60bd1: add rdi, rdx
    rdi = v8321;

    // 0x140c60bd4: add rdi, r15
    rdi = v8327;

    // 0x140c60bd7: add rax, rsi
    rax = v8308;

    // 0x140c60beb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3089;

    // 0x140c60bf2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4713;

    // 0x140c60bf9: sub rcx, rsi
    rcx = t68;

    // 0x140c60c06: add rcx, rax
    rcx = t69;

    // 0x140c60c1e: or r15, r9
    r15 = v8158;

    // 0x140c60c21: mov r9, r15
    r9 = v8437;

    // 0x140c60c28: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3206;

    // 0x140c60c2f: sub rdx, r9
    rdx = v8450;

    // 0x140c60c32: sub rdx, rsi
    rdx = t70;

    // 0x140c60c35: add rdx, rax
    rdx = t71;

    // 0x140c60c38: sub rcx, r9
    rcx = v8409;

    // 0x140c60c3b: add r9, qword ptr [rbp - 0x148]
    r9 = v4733;

    // 0x140c60c42: or r8, r10
    r8 = v8180;

    // 0x140c60c4c: imul rdx, r8
    rdx = v8468;

    // 0x140c60c50: sub rcx, rdx
    rcx = t72;

    // 0x140c60c53: add r9, rdx
    r9 = t73;

    // 0x140c60c5a: mov rax, r12
    rax = v7665;

    // 0x140c60c5d: or rax, rbx
    rax = v8274;

    // 0x140c60c64: add r9, rcx
    r9 = v8522;

    // 0x140c60c6e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7075;

    // 0x140c60c7c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x140c60c83: sub r8, r11
    r8 = v8582;

    // 0x140c60c9e: or rcx, rax
    rcx = v8543;

    // 0x140c60ca9: add r8, r11
    r8 = v7723;

    // 0x140c60cc0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3102;

    // 0x140c60cc4: sub rdx, rax
    rdx = t74;

    // 0x140c60cd1: add rcx, rdx
    rcx = t75;

    // 0x140c60cec: or rax, r12
    rax = v8719;

    // 0x140c60cef: imul rcx, rax
    rcx = v8690;

    // 0x140c60cf3: add rdx, rcx
    rdx = t76;

    // 0x140c60d07: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3115;

    // 0x140c60d0e: sub rsi, rcx
    rsi = t77;

    // 0x140c60d1b: add rdx, rsi
    rdx = t78;

    // 0x140c60d1e: imul rdx, rax
    rdx = v8777;

    // 0x140c60d2f: add rax, rdx
    rax = t79;

    // 0x140c60d39: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3154;

    // 0x140c60d40: sub r14, qword ptr [rbp - 0xd0]
    r14 = t80;

    // 0x140c60d4b: mov r12, qword ptr [rbp - 0x40]
    r12 = v4575;

    // 0x140c60d59: mov rax, r12
    rax = v8832;

    // 0x140c60d96: or r9, rcx
    r9 = v8913;

    // 0x140c60dfd: or r9, rax
    r9 = v9089;

    // 0x140c60e4e: btr r9, 0x3f
    r9 = v9105;

    // 0x140c60e53: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3193;

    // 0x140c60e5a: add rcx, r15
    rcx = v9245;

    // 0x140c60e5d: sub r9, rcx
    r9 = t81;

    // 0x140c60e60: add r9, rax
    r9 = v9255;

    // 0x140c60e63: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8492;

    // 0x140c60e6a: imul r9, r11
    r9 = v9263;

    // 0x140c60e6e: add r15, r9
    r15 = v9273;

    // 0x140c60e71: sub r14, r15
    r14 = t82;

    // 0x140c60e7e: imul rax, qword ptr [rbp - 0xe8]
    rax = t83;

    // 0x140c60e86: mov r15, qword ptr [rbp - 0x20]
    r15 = v7440;

    // 0x140c60e8e: sub rax, rcx
    rax = t84;

    // 0x140c60e91: sub rax, r14
    rax = v9305;

    // 0x140c60e94: sub rax, r9
    rax = t85;

    // 0x140c60e97: add r9, rcx
    r9 = t86;

    // 0x140c60e9a: add r9, r14
    r9 = v9329;

    // 0x140c60e9d: mov r14, qword ptr [rbp - 0x48]
    r14 = v7665;

    // 0x140c60ea5: add r9, rax
    r9 = v9337;

    // 0x140c60eb2: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2874;

    // 0x140c60ec6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3167;

    // 0x140c60edf: imul rsi, qword ptr [rbp - 0x10]
    rsi = t87;

    // 0x140c60ee4: sub rcx, rsi
    rcx = t88;

    // 0x140c60ee7: mov r8, rcx
    r8 = v9394;

    // 0x140c60eea: add rcx, rdi
    rcx = t89;

    // 0x140c60eed: sub r8, rax
    r8 = t90;

    // 0x140c60ef0: add rsi, rax
    rsi = t91;

    // 0x140c60ef3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4474;

    // 0x140c60efa: lea rax, [r8 + rbx]
    rax = v9412;

    // 0x140c60efe: imul rax, qword ptr [rbp - 0x38]
    rax = v9430;

    // 0x140c60f03: sub rcx, rax
    rcx = t92;

    // 0x140c60f18: sub rdi, rsi
    rdi = t93;

    // 0x140c60f1b: sub rdi, rax
    rdi = t94;

    // 0x140c60f1e: sub rdi, rcx
    rdi = v9465;

    // 0x140c60f2b: add r10, rdi
    r10 = t95;

    // 0x140c60f2e: imul r10, r11
    r10 = v9483;

    // 0x140c60f32: sub r8, rax
    r8 = t96;

    // 0x140c60f35: sub r8, rcx
    r8 = v9495;

    // 0x140c60f38: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5814;

    // 0x140c60f3f: add rdi, r8
    rdi = t97;

    // 0x140c60f42: add rdx, r8
    rdx = v9503;

    // 0x140c60f45: add rsi, rax
    rsi = t98;

    // 0x140c60f48: add rsi, rcx
    rsi = v9529;

    // 0x140c60f4b: mov rax, rdi
    rax = v9513;

    // 0x140c60f4e: sub rax, r10
    rax = t99;

    // 0x140c60f51: sub rdx, r10
    rdx = t100;

    // 0x140c60f54: add rsi, r10
    rsi = t101;

    // 0x140c60f5b: sub rdx, rax
    rdx = v9555;

    // 0x140c60f5e: add rsi, rax
    rsi = v9563;

    // 0x140c60f6b: add rcx, rsi
    rcx = t102;

    // 0x140c60f72: add rcx, rdx
    rcx = v9593;

    // 0x140c60f75: mov r8, rbx
    r8 = v9428;

    // 0x140c60f87: mov rsi, rbx
    rsi = v9428;

    // 0x140c60fa2: mov r10, qword ptr [rbp - 0x80]
    r10 = v5299;

    // 0x140c60fa6: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5886;

    // 0x140c60fb7: or rax, rsi
    rax = v9626;

    // 0x140c60fbd: mov rsi, r8
    rsi = v9613;

    // 0x140c60fe2: or rax, rsi
    rax = v9743;

    // 0x140c60fec: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2673;

    // 0x140c60ff3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7702;

    // 0x140c60ffe: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8376;

    // 0x140c61009: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8357;

    // 0x140c61014: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8554;

    // 0x140c6101f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8650;

    // 0x140c6102a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8737;

    // 0x140c61032: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8799;

    // 0x140c6104e: seta cl
    rcx = t103;

    // 0x140c61051: xor cl, r8b
    rcx = t103;

    // 0x140c6105b: btr rax, 0x3f
    rax = v9764;

    // 0x140c61060: or rax, rcx
    rax = v9931;

    // 0x140c61063: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3193;

    // 0x140c6106a: sub rcx, rax
    rcx = t104;

    // 0x140c61072: add rcx, rax
    rcx = v9933;

    // 0x140c6107c: mov r8, qword ptr [rbp - 0x168]
    r8 = v3219;

    // 0x140c61083: mov rax, r8
    rax = v9973;

    // 0x140c610a5: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3232;

    // 0x140c610b4: add rsi, rdx
    rsi = v9990;

    // 0x140c610b7: add rsi, rcx
    rsi = v9983;

    // 0x140c610ba: add rax, r8
    rax = v9973;

    // 0x140c610ce: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6692;

    // 0x140c610d5: sub rcx, qword ptr [rbp - 0x68]
    rcx = t105;

    // 0x140c610e3: add rax, rcx
    rax = t106;

    // 0x140c610e6: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2792;

    // 0x140c610ed: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4940;

    // 0x140c610f7: mov rdi, rcx
    rdi = v10082;

    // 0x140c610fa: mov r15, rcx
    r15 = v10082;

    // 0x140c610fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6497;

    // 0x140c61101: imul rdi, rsi
    rdi = v10090;

    // 0x140c6110f: imul rdx, qword ptr [rbp - 0x10]
    rdx = t107;

    // 0x140c6111e: add r12, rdx
    r12 = t108;

    // 0x140c61121: imul r12, rsi
    r12 = v10108;

    // 0x140c61132: mov r9, qword ptr [rbp - 0x178]
    r9 = v3245;

    // 0x140c61139: imul r8, r9
    r8 = t109;

    // 0x140c6113d: sub r9, r14
    r9 = v10130;

    // 0x140c61140: mov r10, qword ptr [rbp - 0x28]
    r10 = v6621;

    // 0x140c61148: sub rdx, r12
    rdx = t110;

    // 0x140c61155: add rsi, rdx
    rsi = t111;

    // 0x140c61160: add rdi, r10
    rdi = v10096;

    // 0x140c61177: mov r13, qword ptr [rbp - 0x50]
    r13 = v6980;

    // 0x140c61183: sub r9, r11
    r9 = v10136;

    // 0x140c61186: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7099;

    // 0x140c6118e: sub rdi, r14
    rdi = v10194;

    // 0x140c61191: sub rdi, r10
    rdi = v10223;

    // 0x140c61194: sub rdi, r15
    rdi = v10231;

    // 0x140c61197: sub rdi, r9
    rdi = v10239;

    // 0x140c611a7: add r11, r14
    r11 = v10120;

    // 0x140c611aa: sub r8, r14
    r8 = v10132;

    // 0x140c611ad: sub r8, r10
    r8 = v10273;

    // 0x140c611b0: sub r8, r15
    r8 = v10281;

    // 0x140c611b3: add r11, r9
    r11 = v10219;

    // 0x140c611b6: sub r8, r9
    r8 = v10289;

    // 0x140c611b9: mov r10, qword ptr [rbp - 0x20]
    r10 = v7440;

    // 0x140c611c1: add r11, rbx
    r11 = v10315;

    // 0x140c611c4: sub r8, rbx
    r8 = v10305;

    // 0x140c611c7: mov r14, qword ptr [rbp - 0x48]
    r14 = v7665;

    // 0x140c611cf: add r8, r11
    r8 = v10319;

    // 0x140c611d2: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2673;

    // 0x140c611e0: add rax, qword ptr [rbp - 0x68]
    rax = v6143;

    // 0x140c611e4: mov r8, qword ptr [rbp - 0x128]
    r8 = v7170;

    // 0x140c611eb: sub r8, rax
    r8 = t112;

    // 0x140c611f8: add rdi, r8
    rdi = t113;

    // 0x140c611ff: mov r8, qword ptr [rbp - 0x120]
    r8 = v7601;

    // 0x140c61206: sub r8, rax
    r8 = t114;

    // 0x140c61209: sub r8, rdi
    r8 = v10396;

    // 0x140c6120c: mov r11, r8
    r11 = v10404;

    // 0x140c61219: add r8, r11
    r8 = t115;

    // 0x140c6121c: add rax, qword ptr [rbp - 0xf8]
    rax = t116;

    // 0x140c61223: add rax, rdi
    rax = v10424;

    // 0x140c61230: add rdi, rax
    rdi = t117;

    // 0x140c61237: add rdi, r8
    rdi = v10442;

    // 0x140c6124b: imul rax, qword ptr [rbp - 0x10]
    rax = t118;

    // 0x140c61250: sub rdx, rsi
    rdx = v10150;

    // 0x140c6125d: add rdi, rdx
    rdi = t119;

    // 0x140c61260: imul rdi, r13
    rdi = v10489;

    // 0x140c61264: sub rdx, rdi
    rdx = t120;

    // 0x140c61271: add r8, rdx
    r8 = t121;

    // 0x140c61278: sub rdx, r8
    rdx = v10501;

    // 0x140c61285: add r9, rdx
    r9 = t122;

    // 0x140c6128c: sub rdx, r9
    rdx = v10523;

    // 0x140c61299: add r10, rdx
    r10 = t123;

    // 0x140c612a0: add rax, qword ptr [rbp - 0xe0]
    rax = t124;

    // 0x140c612a7: add rax, r12
    rax = t125;

    // 0x140c612aa: add rax, rsi
    rax = v10575;

    // 0x140c612ad: add rax, rdi
    rax = t126;

    // 0x140c612b0: add rax, r8
    rax = v10591;

    // 0x140c612b3: add rax, r9
    rax = v10599;

    // 0x140c612b6: add rax, r10
    rax = v10607;

    // 0x140c612c3: add rcx, rax
    rcx = t127;

    // 0x140c612c6: add rcx, qword ptr [rbp - 0x30]
    rcx = t128;

    // 0x140c612ca: mov r12, rbx
    r12 = v10349;

    // 0x140c612d4: pop rbp
    rbp = v2057;

    // 0x1403d6756: mov rsp, r12
    rsp = v10641;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8300;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9838;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9851;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9864;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9877;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9351;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9605;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9954;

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
    rdx = v10341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10675;

    // 0x14014ff7b: mov rax, rcx
    rax = v10669;

    // 0x14014ff88: mov r10, rsi
    r10 = v10803;

    // 0x14014ff8b: imul r10, r8
    r10 = t129;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10811;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t130;

    // 0x14014ff96: mov rcx, r10
    rcx = v10811;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t131;

    // 0x14014ff9d: shr rbx, cl
    rbx = t132;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10725;

    // 0x14014ffa3: xor rbx, r10
    rbx = t133;

    // 0x14014ffa6: imul rbx, r8
    rbx = t134;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t135;

    // 0x14014ffb1: or rax, r9
    rax = v10699;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t136;

    // 0x14014ffc9: neg rcx
    rcx = t137;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t138;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t139;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t140;

    // 0x14014fff8: imul rdx, rbx
    rdx = t141;

    // 0x140150003: sub r9, rdx
    r9 = t142;

    // 0x140150006: mov rdx, rax
    rdx = v10867;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x1403feb30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428180b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428180c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c5fa9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c5faab: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x140c5fac2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2809;

    // 0x140c5fad1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x140c5fad8: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x140c5fafd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x24d2bdb908531305;

    // 0x140c5fb10: cmp r13, rax
    *(bytes<0>*)<sym> = 0x24d2bdb908531306;

    // 0x140c5fb22: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2eb7581414a3af2a;

    // 0x140c5fb2b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2942;

    // 0x140c5fb39: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2eb7581414a3af29;

    // 0x140c5fb4a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2923;

    // 0x140c5fb51: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2993;

    // 0x140c5fb65: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v2890;

    // 0x140c5fb74: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x3;
    *(uint8_t*)0x7fff001fed3e = 0xcb;
    *(uint8_t*)0x7fff001fed3d = 0x2b;
    *(uint8_t*)0x7fff001fed3c = 0x73;
    *(uint8_t*)0x7fff001fed3b = 0x35;
    *(uint8_t*)0x7fff001fed3a = 0xe7;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v3037;

    // 0x140c5fb80: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t227;
    *(uint8_t*)0x7fff001fecd6 = t228;
    *(uint8_t*)0x7fff001fecd5 = t229;
    *(uint8_t*)0x7fff001fecd4 = t230;
    *(uint8_t*)0x7fff001fecd3 = t231;
    *(uint8_t*)0x7fff001fecd2 = t232;
    *(uint8_t*)0x7fff001fecd1 = t233;
    *(uint64_t*)0x7fff001fecd0 = v3050;

    // 0x140c5fb8c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3063;

    // 0x140c5fb98: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x140c5fba4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t234;
    *(uint8_t*)0x7fff001fed96 = t235;
    *(uint8_t*)0x7fff001fed95 = t236;
    *(uint8_t*)0x7fff001fed94 = t237;
    *(uint8_t*)0x7fff001fed93 = t238;
    *(uint8_t*)0x7fff001fed92 = t239;
    *(uint8_t*)0x7fff001fed91 = t240;
    *(uint64_t*)0x7fff001fed90 = v3089;

    // 0x140c5fbb0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t241;
    *(uint8_t*)0x7fff001fedd6 = t242;
    *(uint8_t*)0x7fff001fedd5 = t243;
    *(uint8_t*)0x7fff001fedd4 = t244;
    *(uint8_t*)0x7fff001fedd3 = t245;
    *(uint8_t*)0x7fff001fedd2 = t246;
    *(uint8_t*)0x7fff001fedd1 = t247;
    *(uint64_t*)0x7fff001fedd0 = v3102;

    // 0x140c5fbbc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t248;
    *(uint8_t*)0x7fff001fed76 = t249;
    *(uint8_t*)0x7fff001fed75 = t250;
    *(uint8_t*)0x7fff001fed74 = t251;
    *(uint8_t*)0x7fff001fed73 = t252;
    *(uint8_t*)0x7fff001fed72 = t253;
    *(uint8_t*)0x7fff001fed71 = t254;
    *(uint64_t*)0x7fff001fed70 = v3115;

    // 0x140c5fbcb: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3128;

    // 0x140c5fbd7: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3141;

    // 0x140c5fbe6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t255;
    *(uint8_t*)0x7fff001fed4e = t256;
    *(uint8_t*)0x7fff001fed4d = t257;
    *(uint8_t*)0x7fff001fed4c = t258;
    *(uint8_t*)0x7fff001fed4b = t259;
    *(uint8_t*)0x7fff001fed4a = t260;
    *(uint8_t*)0x7fff001fed49 = t261;
    *(uint64_t*)0x7fff001fed48 = v3154;

    // 0x140c5fbf5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3167;

    // 0x140c5fc01: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t262;
    *(uint8_t*)0x7fff001fedae = t263;
    *(uint8_t*)0x7fff001fedad = t264;
    *(uint8_t*)0x7fff001fedac = t265;
    *(uint8_t*)0x7fff001fedab = t266;
    *(uint8_t*)0x7fff001fedaa = t267;
    *(uint8_t*)0x7fff001feda9 = t268;
    *(uint64_t*)0x7fff001feda8 = v3180;

    // 0x140c5fc10: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t269;
    *(uint8_t*)0x7fff001fed66 = t270;
    *(uint8_t*)0x7fff001fed65 = t271;
    *(uint8_t*)0x7fff001fed64 = t272;
    *(uint8_t*)0x7fff001fed63 = t273;
    *(uint8_t*)0x7fff001fed62 = t274;
    *(uint8_t*)0x7fff001fed61 = t275;
    *(uint64_t*)0x7fff001fed60 = v3193;

    // 0x140c5fc1f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t276;
    *(uint8_t*)0x7fff001fed8e = t277;
    *(uint8_t*)0x7fff001fed8d = t278;
    *(uint8_t*)0x7fff001fed8c = t279;
    *(uint8_t*)0x7fff001fed8b = t280;
    *(uint8_t*)0x7fff001fed8a = t281;
    *(uint8_t*)0x7fff001fed89 = t282;
    *(uint64_t*)0x7fff001fed88 = v3206;

    // 0x140c5fc2e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3219;

    // 0x140c5fc3d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3232;

    // 0x140c5fc4c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t283;
    *(uint8_t*)0x7fff001fecbe = t284;
    *(uint8_t*)0x7fff001fecbd = t285;
    *(uint8_t*)0x7fff001fecbc = t286;
    *(uint8_t*)0x7fff001fecbb = t287;
    *(uint8_t*)0x7fff001fecba = t288;
    *(uint8_t*)0x7fff001fecb9 = t289;
    *(uint64_t*)0x7fff001fecb8 = v3245;

    // 0x140c5fc67: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5fc84: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3319;

    // 0x140c5fc8e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3339;

    // 0x140c5fcbd: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf0507461258a92ef;

    // 0x140c5fcc0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140c5fcd1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf0507461258a92f0;

    // 0x140c5fce7: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3433;

    // 0x140c5fd1c: cmp r15, r14
    *(bytes<0>*)<sym> = v3515;

    // 0x140c5fd1f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x140c5fd30: cmp rdx, r14
    *(bytes<0>*)<sym> = v3489;

    // 0x140c5fd88: cmp rbx, r14
    *(bytes<0>*)<sym> = v3638;

    // 0x140c5fdd0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3737;

    // 0x140c5fdf7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x60;

    // 0x140c5fdfd: mov qword ptr [r8 + rsi], rdi
    *(uint64_t*)0x7fff001fee18 = v3602;

    // 0x140c5fe0d: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3770;

    // 0x140c5fe1c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5fe3d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5fe6d: mov qword ptr [r14 + rcx], rax
    *(uint8_t*)0x7fff001ff0a7 = t290;
    *(uint8_t*)0x7fff001ff0a6 = t291;
    *(uint8_t*)0x7fff001ff0a5 = t292;
    *(uint8_t*)0x7fff001ff0a4 = t293;
    *(uint8_t*)0x7fff001ff0a3 = t294;
    *(uint8_t*)0x7fff001ff0a2 = t295;
    *(uint8_t*)0x7fff001ff0a1 = t296;
    *(uint64_t*)0x7fff001ff0a0 = v3993;

    // 0x140c5fee7: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x60;

    // 0x140c5fefd: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4153;

    // 0x140c5ff0c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5ff30: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c5ff6a: cmp rcx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x8;

    // 0x140c5ff7a: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint64_t*)0x60 = v4388;

    // 0x140c6000a: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4575;

    // 0x140c6004d: mov qword ptr [rdx + rcx], r11
    *(uint64_t*)0x7fff001fee18 = v4575;

    // 0x140c60088: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xf4;
    *(uint8_t*)0x7fff001fecf6 = 0x4;
    *(uint8_t*)0x7fff001fecf5 = 0xa2;
    *(uint8_t*)0x7fff001fecf4 = 0xb2;
    *(uint8_t*)0x7fff001fecf3 = 0xf4;
    *(uint8_t*)0x7fff001fecf2 = 0xab;
    *(uint8_t*)0x7fff001fecf1 = 0xec;
    *(uint64_t*)0x7fff001fecf0 = v4713;

    // 0x140c6009c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xd8;
    *(uint8_t*)0x7fff001fecee = 0xd7;
    *(uint8_t*)0x7fff001feced = 0x25;
    *(uint8_t*)0x7fff001fecec = 0xbe;
    *(uint8_t*)0x7fff001feceb = 0x72;
    *(uint8_t*)0x7fff001fecea = 0xcd;
    *(uint8_t*)0x7fff001fece9 = 0xcd;
    *(uint64_t*)0x7fff001fece8 = v4733;

    // 0x140c600ad: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fee1f = 0xd8;
    *(uint8_t*)0x7fff001fee1e = 0xd7;
    *(uint8_t*)0x7fff001fee1d = 0x25;
    *(uint8_t*)0x7fff001fee1c = 0xbe;
    *(uint64_t*)0x7fff001fee18 = v4733;

    // 0x140c600f4: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001fee1b = 0x12;
    *(uint8_t*)0x7fff001fee1a = 0xcd;
    *(uint8_t*)0x7fff001fee19 = 0x51;
    *(uint32_t*)0x7fff001fee18 = 0x12cd51a0;

    // 0x140c60153: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4940;

    // 0x140c6015a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4474;

    // 0x140c60183: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c601f1: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5150;

    // 0x140c6027a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xbf;
    *(uint8_t*)0x7fff001fedb6 = 0x75;
    *(uint8_t*)0x7fff001fedb5 = 0x55;
    *(uint8_t*)0x7fff001fedb4 = 0xea;
    *(uint8_t*)0x7fff001fedb3 = 0xfa;
    *(uint8_t*)0x7fff001fedb2 = 0xa;
    *(uint8_t*)0x7fff001fedb1 = 0x3f;
    *(uint64_t*)0x7fff001fedb0 = v5299;

    // 0x140c60288: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x9e;
    *(uint8_t*)0x7fff001fed6e = 0xaa;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0x55;
    *(uint8_t*)0x7fff001fed6b = 0x12;
    *(uint8_t*)0x7fff001fed6a = 0x6f;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v2874;

    // 0x140c60296: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5338;

    // 0x140c60379: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6037f: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x1f1850c1;

    // 0x140c603b1: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c603bf: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c603d0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x56a55d2a;

    // 0x140c603f7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xeb;
    *(uint8_t*)0x7fff001fece6 = 0x52;
    *(uint8_t*)0x7fff001fece5 = 0xae;
    *(uint8_t*)0x7fff001fece4 = 0x95;
    *(uint8_t*)0x7fff001fece3 = 0x1f;
    *(uint8_t*)0x7fff001fece2 = 0x18;
    *(uint8_t*)0x7fff001fece1 = 0x50;
    *(uint64_t*)0x7fff001fece0 = v5814;

    // 0x140c60423: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v5886;

    // 0x140c60501: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t297;
    *(uint8_t*)0x7fff001fedce = t298;
    *(uint8_t*)0x7fff001fedcd = t299;
    *(uint8_t*)0x7fff001fedcc = t300;
    *(uint8_t*)0x7fff001fedcb = t301;
    *(uint8_t*)0x7fff001fedca = t302;
    *(uint8_t*)0x7fff001fedc9 = t303;
    *(uint64_t*)0x7fff001fedc8 = v6143;

    // 0x140c60556: cmp r9, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x140c60588: and r9d, esi
    *(bytes<0>*)<sym> = t305;

    // 0x140c6058e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v6309;

    // 0x140c60622: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x76;

    // 0x140c6062f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6497;

    // 0x140c60689: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc05569904347ae89;

    // 0x140c6069e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6621;

    // 0x140c606d1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x30;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0xb5;
    *(uint8_t*)0x7fff001fed04 = 0x48;
    *(uint8_t*)0x7fff001fed03 = 0x37;
    *(uint8_t*)0x7fff001fed02 = 0x85;
    *(uint8_t*)0x7fff001fed01 = 0x8b;
    *(uint64_t*)0x7fff001fed00 = v6692;

    // 0x140c60761: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xba;
    *(uint8_t*)0x7fff001fed26 = 0x14;
    *(uint8_t*)0x7fff001fed25 = 0xfb;
    *(uint8_t*)0x7fff001fed24 = 0x7b;
    *(uint8_t*)0x7fff001fed23 = 0xc0;
    *(uint8_t*)0x7fff001fed22 = 0x77;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v6863;

    // 0x140c607a4: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0x4e;
    *(uint8_t*)0x7fff001fed2d = 0xe5;
    *(uint8_t*)0x7fff001fed2c = 0x63;
    *(uint8_t*)0x7fff001fed2b = 0x2d;
    *(uint8_t*)0x7fff001fed2a = 0x6c;
    *(uint8_t*)0x7fff001fed29 = 0x22;
    *(uint64_t*)0x7fff001fed28 = v6941;

    // 0x140c607c5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6980;

    // 0x140c60815: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x7d;
    *(uint8_t*)0x7fff001fed36 = 0x95;
    *(uint8_t*)0x7fff001fed35 = 0x16;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0xc5;
    *(uint8_t*)0x7fff001fed32 = 0x1b;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v7075;

    // 0x140c6082d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7099;

    // 0x140c60860: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0xdd;
    *(uint8_t*)0x7fff001fed0d = 0x18;
    *(uint8_t*)0x7fff001fed0c = 0x55;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0x41;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v7170;

    // 0x140c6094d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7440;

    // 0x140c6099e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6e81659e9b6eec40;

    // 0x140c609d1: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xf2;
    *(uint8_t*)0x7fff001fed16 = 0x91;
    *(uint8_t*)0x7fff001fed15 = 0x88;
    *(uint8_t*)0x7fff001fed14 = 0x28;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0x33;
    *(uint8_t*)0x7fff001fed11 = 0x99;
    *(uint64_t*)0x7fff001fed10 = v7601;

    // 0x140c60a19: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t313;
    *(uint8_t*)0x7fff001fee06 = t314;
    *(uint8_t*)0x7fff001fee05 = t315;
    *(uint8_t*)0x7fff001fee04 = t316;
    *(uint8_t*)0x7fff001fee03 = t317;
    *(uint8_t*)0x7fff001fee02 = t318;
    *(uint8_t*)0x7fff001fee01 = t319;
    *(uint64_t*)0x7fff001fee00 = v7702;

    // 0x140c60a69: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60a70: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x24e84a13;

    // 0x140c60aa2: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60aad: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60ac1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1c80545a;

    // 0x140c60bda: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8357;

    // 0x140c60be4: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8376;

    // 0x140c60c45: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8492;

    // 0x140c60c56: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7665;

    // 0x140c60c67: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t320;
    *(uint8_t*)0x7fff001fed86 = t321;
    *(uint8_t*)0x7fff001fed85 = t322;
    *(uint8_t*)0x7fff001fed84 = t323;
    *(uint8_t*)0x7fff001fed83 = t324;
    *(uint8_t*)0x7fff001fed82 = t325;
    *(uint8_t*)0x7fff001fed81 = t326;
    *(uint64_t*)0x7fff001fed80 = v8554;

    // 0x140c60ca1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8628;

    // 0x140c60cac: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8650;

    // 0x140c60cf6: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t327;
    *(uint8_t*)0x7fff001fedd6 = t328;
    *(uint8_t*)0x7fff001fedd5 = t329;
    *(uint8_t*)0x7fff001fedd4 = t330;
    *(uint8_t*)0x7fff001fedd3 = t331;
    *(uint8_t*)0x7fff001fedd2 = t332;
    *(uint8_t*)0x7fff001fedd1 = t333;
    *(uint64_t*)0x7fff001fedd0 = v8737;

    // 0x140c60d32: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t334;
    *(uint8_t*)0x7fff001fed76 = t335;
    *(uint8_t*)0x7fff001fed75 = t336;
    *(uint8_t*)0x7fff001fed74 = t337;
    *(uint8_t*)0x7fff001fed73 = t338;
    *(uint8_t*)0x7fff001fed72 = t339;
    *(uint8_t*)0x7fff001fed71 = t340;
    *(uint64_t*)0x7fff001fed70 = v8799;

    // 0x140c60d6a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60d78: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x140c60da8: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60dc3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60dcc: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x140c60e10: cmp ebx, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60e1c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60e2d: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x140c60e37: test esi, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x140c60f93: cmp eax, edx
    *(bytes<0>*)<sym> = 0xdc;

    // 0x140c60fad: mov qword ptr [rdx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9671;

    // 0x140c60fc9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60fe9: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c60ff7: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = t341;
    *(uint8_t*)0x7fff001fee46 = t342;
    *(uint8_t*)0x7fff001fee45 = t343;
    *(uint8_t*)0x7fff001fee44 = t344;
    *(uint8_t*)0x7fff001fee43 = t345;
    *(uint8_t*)0x7fff001fee42 = t346;
    *(uint8_t*)0x7fff001fee41 = t347;
    *(uint64_t*)0x7fff001fee40 = v9788;

    // 0x140c60ffa: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8300;

    // 0x140c61005: mov qword ptr [r10 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9812;

    // 0x140c61010: mov qword ptr [r10 + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9825;

    // 0x140c6101b: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v9838;

    // 0x140c61026: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9851;

    // 0x140c6102e: mov qword ptr [r10 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
    *(uint64_t*)0x7fff001fee90 = v9864;

    // 0x140c61039: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
    *(uint64_t*)0x7fff001feec8 = v9877;

    // 0x140c61040: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v9351;

    // 0x140c61047: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
    *(uint64_t*)0x7fff001fef30 = v9605;

    // 0x140c61075: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9954;

    // 0x140c610c0: mov qword ptr [r10 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v10028;

    // 0x140c610c7: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10020;

    // 0x140c611d9: mov qword ptr [rbx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10341;

    // 0x140c6123a: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t383;
    *(uint8_t*)0x7fff001fefde = t384;
    *(uint8_t*)0x7fff001fefdd = t385;
    *(uint8_t*)0x7fff001fefdc = t386;
    *(uint8_t*)0x7fff001fefdb = t387;
    *(uint8_t*)0x7fff001fefda = t388;
    *(uint8_t*)0x7fff001fefd9 = t389;
    *(uint64_t*)0x7fff001fefd8 = v10454;

    // 0x1403d6759: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1403d675e;

    // 0x1403d6766: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1403d676a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t390;
    *(uint8_t*)0x7fff001feff6 = t391;
    *(uint8_t*)0x7fff001feff5 = t392;
    *(uint8_t*)0x7fff001feff4 = t393;
    *(uint8_t*)0x7fff001feff3 = t394;
    *(uint8_t*)0x7fff001feff2 = t395;
    *(uint8_t*)0x7fff001feff1 = t396;
    *(uint64_t*)0x7fff001feff0 = v10681;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t397;
    *(uint8_t*)0x7fff001fefee = t398;
    *(uint8_t*)0x7fff001fefed = t399;
    *(uint8_t*)0x7fff001fefec = t400;
    *(uint8_t*)0x7fff001fefeb = t401;
    *(uint8_t*)0x7fff001fefea = t402;
    *(uint8_t*)0x7fff001fefe9 = t403;
    *(uint64_t*)0x7fff001fefe8 = v10689;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t404;
    *(uint8_t*)0x7fff001fefe6 = t405;
    *(uint8_t*)0x7fff001fefe5 = t406;
    *(uint8_t*)0x7fff001fefe4 = t407;
    *(uint8_t*)0x7fff001fefe3 = t408;
    *(uint8_t*)0x7fff001fefe2 = t409;
    *(uint8_t*)0x7fff001fefe1 = t410;
    *(uint64_t*)0x7fff001fefe0 = v10721;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t411;
    *(uint8_t*)0x7fff001fefde = t412;
    *(uint8_t*)0x7fff001fefdd = t413;
    *(uint8_t*)0x7fff001fefdc = t414;
    *(uint8_t*)0x7fff001fefdb = t415;
    *(uint8_t*)0x7fff001fefda = t416;
    *(uint8_t*)0x7fff001fefd9 = t417;
    *(uint64_t*)0x7fff001fefd8 = v10719;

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
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;
```
