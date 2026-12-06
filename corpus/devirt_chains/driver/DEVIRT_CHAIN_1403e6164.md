# Devirtualized pseudocode — chain driver_1403e6164

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6164` |
| seed | `0x9bcf6a59652daa32` |
| insns_emulated | `4000` |
| expected_insns | `1114` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9d00f9154723dcaa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1032 |
| raw mem_writes | 6986 |
| stmts after lifting | 8018 |
| constant-only writes before fold | 7005 |
| constant-only writes after fold  | 7005 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 6379 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x9d00f9154723c69a
   rcx = 0x0
   rdx = 0x240
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9d00f9154723dcac
```

## CSE common sub-expressions

```
    t1 = (v3824 - v3442)
    t2 = (v3826 - v3817)
    t3 = (v3842 + v3834)
    t4 = (v3985 - v3987)
    t5 = (v5318 ^ v5314)
    t6 = (v5320 * v5314)
    t7 = (v5331 >> 0x3c)
    t8 = (v5340 >> 0x20)
    t9 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t10 = (v5349 ^ v5327)
   t11 = (v5375 * v5314)
   t12 = (v5388 ^ v5386)
   t13 = (v5392 * v5386)
   t14 = (v5403 >> 0x3c)
   t15 = (v5412 >> 0x20)
   t16 = (v5414 >> (zext<64>(extract<7:0>(v5405)) & 0x3f))
   t17 = (v5421 ^ v5399)
   t18 = (v5428 * v5386)
   t19 = (v5382 ^ v5435)
   t20 = (v5517 + v5508)
   t21 = (v5550 ^ v5548)
   t22 = (v5554 * v5548)
   t23 = (v5565 >> 0x3c)
   t24 = (v5574 >> 0x20)
   t25 = (v5576 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
   t26 = (v5583 ^ v5561)
   t27 = (v5590 * v5548)
   t28 = (v5597 ^ v5435)
   t29 = (v5608 ^ v5601)
   t30 = (v5390 ^ v5617)
   t31 = (v5619 * v5617)
   t32 = (v5630 >> 0x3c)
   t33 = (v5639 >> 0x20)
   t34 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t35 = (v5648 ^ v5626)
   t36 = (v5655 * v5617)
   t37 = (v5662 ^ v5435)
   t38 = (v5675 ^ v5673)
   t39 = (v5677 * v5673)
   t40 = (v5688 >> 0x3c)
   t41 = (v5697 >> 0x20)
   t42 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t43 = (v5713 ^ v5666)
   t44 = (v5715 | v5610)
   t45 = (v5706 ^ v5684)
   t46 = (v5729 * v5673)
   t47 = (v5736 ^ v5435)
   t48 = (v5747 ^ v5740)
   t49 = (v5749 | v5722)
   t50 = concat(0x0, ((v5787 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5839)
   t52 = (v5546 * v5847)
   t53 = (v6105 - v6081)
   t54 = (v6115 + v6107)
   t55 = (v6107 + v6239)
   t56 = (v6257 - v6138)
   t57 = (v6267 + v6259)
   t58 = (v6107 - v6281)
   t59 = (v6306 ^ v6302)
   t60 = (v6308 * v6302)
   t61 = (v6319 >> 0x3c)
   t62 = (v6328 >> 0x20)
   t63 = (v6330 >> (zext<64>(extract<7:0>(v6321)) & 0x3f))
   t64 = (v6344 + v6294)
   t65 = (v6337 ^ v6315)
   t66 = (v6354 * v6302)
   t67 = (v6367 ^ v6365)
   t68 = (v6369 * v6365)
   t69 = (v6380 >> 0x3c)
   t70 = (v6389 >> 0x20)
   t71 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
   t72 = (v6398 ^ v6376)
   t73 = (v6405 * v6365)
   t74 = (v6412 ^ v6361)
   t75 = (v6425 ^ v6423)
   t76 = (v6427 * v6423)
   t77 = (v6438 >> 0x3c)
   t78 = (v6447 >> 0x20)
   t79 = (v6449 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
   t80 = (v6463 ^ v6416)
   t81 = (v6456 ^ v6434)
   t82 = (v6472 * v6423)
   t83 = (v6479 ^ v6361)
   t84 = (v6490 ^ v6483)
   t85 = (v6492 | v6465)
   t86 = (v6508 ^ v6506)
   t87 = (v6512 * v6506)
   t88 = (v6523 >> 0x3c)
   t89 = (v6532 >> 0x20)
   t90 = (v6534 >> (zext<64>(extract<7:0>(v6525)) & 0x3f))
   t91 = (v6541 ^ v6519)
   t92 = (v6548 * v6506)
   t93 = (v6555 ^ v6361)
   t94 = (v6566 ^ v6559)
   t95 = (v6568 | v6499)
   t96 = concat(0x0, ((v6617 == 1) ? 0x1 : 0x0))
   t97 = (v6623 ^ v6621)
   t98 = (v6625 * v6621)
   t99 = (v6636 >> 0x3c)
  t100 = (v6645 >> 0x20)
  t101 = (v6647 >> (zext<64>(extract<7:0>(v6638)) & 0x3f))
  t102 = (v6654 ^ v6632)
  t103 = (v6687 * v6621)
  t104 = (v6694 ^ v6361)
  t105 = (v6698 + v5500)
  t106 = (v6705 - v6713)
  t107 = (v6715 - v6138)
  t108 = (v6747 + v6739)
  t109 = (v6765 + v6713)
  t110 = (v6773 + v6281)
  t111 = (v6797 + v6789)
  t112 = (v6860 * v6862)
  t113 = (v6890 | v5467)
  t114 = (v6907 * v6892)
  t115 = (v6930 - v6911)
  t116 = (v6909 - v6911)
  t117 = (v6938 + v6975)
  t118 = (v6987 - v6975)
  t119 = (v7044 - v7046)
  t120 = (v7065 * v7048)
  t121 = -(v7046)
  t122 = (v7046 + v7078)
  t123 = (v7086 - v7078)
  t124 = (v7082 - v7078)
  t125 = (v7094 + v7118)
  t126 = (v7130 - v7118)
  t127 = (v7200 | v7058)
  t128 = (v7167 * v7207)
  t129 = concat(extract<63:8>(v7122), 0x1)
  t130 = concat(extract<63:8>(v7122), 0x2d)
  t131 = zext<?>(v7328)
  t132 = zext<?>(v7336)
  t133 = zext<?>(v7351)
  t134 = zext<?>(v7354)
  t135 = zext<?>(v7362)
  t136 = (v7377 >> 0x1d)
  t137 = zext<?>(v7386)
  t138 = zext<?>(v7389)
  t139 = zext<?>(v7406)
  t140 = zext<?>(v7409)
  t141 = concat(0x0, (((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7461)
  t143 = zext<?>(v7477)
  t144 = zext<?>(v7488)
  t145 = (v7478 << 0x1d)
  t146 = (v7326 >> 0x3a)
  t147 = concat(0x0, extract<7:0>(v7517))
  t148 = concat(extract<63:8>(v7390), 0x0)
  t149 = concat(0x0, (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7649)
  t151 = zext<?>(v7658)
  t152 = concat(extract<63:8>(v7623), ((v7672 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, ((((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7517)))
  t156 = concat(0x0, (extract<7:0>(v7517) - ((((((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7517))))
  t157 = (v7722 & v7503)
  t158 = zext<?>(v7732)
  t159 = (v7733 << 0x3a)
  t160 = (v7724 | v7735)
  t161 = (v7749 - v7742)
  t162 = (v7759 * v7761)
  t163 = -(v7742)
  t164 = (v7742 + v7763)
  t165 = (v7769 - v7763)
  t166 = (v7751 - v7763)
  t167 = (v7777 + v7801)
  t168 = (v7793 - v7801)
  t169 = (v7898 | v7900)
  t170 = (v8021 - v8014)
  t171 = (v8031 + v8023)
  t172 = (v8033 * v8051)
  t173 = (v8043 + v8053)
  t174 = (v8088 * v8080)
  t175 = (v8103 - v8090)
  t176 = (v8123 + v8113)
  t177 = concat(extract<63:8>(v8113), 0x0)
  t178 = concat(extract<63:8>(v8090), 0x2c)
  t179 = concat(extract<63:8>(v7517), ((v5787 == 0) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v7517), (((v5787 == 0) ? 0x1 : 0x0) & 0x2c))
  t181 = zext<?>(v8172)
  t182 = (v8164 | v8173)
  t183 = (v8184 - v8182)
  t184 = (v8175 * v8186)
  t185 = (v8194 + v8182)
  t186 = (v8226 - v8219)
  t187 = (v8236 + v8228)
  t188 = (v8238 * v8051)
  t189 = (v8252 + v8246)
  t190 = (v8080 - v8121)
  t191 = (v8279 + v8160)
  t192 = (v8281 - v8160)
  t193 = (v8419 * v7900)
  t194 = -(v8427)
  t195 = (v8439 + v8431)
  t196 = (v8431 - v8449)
  t197 = (v8461 + v8453)
  t198 = (v8483 + v8475)
  t199 = (v8507 + v8505)
  t200 = (v8346 + v8427)
  t201 = (v8521 + v8449)
  t202 = (v8553 + v6841)
  t203 = (v8569 + v8561)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2403)
  t268 = extract<55:48>(v2403)
  t269 = extract<47:40>(v2403)
  t270 = extract<39:32>(v2403)
  t271 = extract<31:24>(v2403)
  t272 = extract<23:16>(v2403)
  t273 = extract<15:8>(v2403)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<63:56>(v2996)
  t289 = extract<55:48>(v2996)
  t290 = extract<47:40>(v2996)
  t291 = extract<39:32>(v2996)
  t292 = extract<31:24>(v2996)
  t293 = extract<23:16>(v2996)
  t294 = extract<15:8>(v2996)
  t295 = extract<63:56>(v3009)
  t296 = extract<55:48>(v3009)
  t297 = extract<47:40>(v3009)
  t298 = extract<39:32>(v3009)
  t299 = extract<31:24>(v3009)
  t300 = extract<23:16>(v3009)
  t301 = extract<15:8>(v3009)
  t302 = extract<63:56>(v3035)
  t303 = extract<55:48>(v3035)
  t304 = extract<47:40>(v3035)
  t305 = extract<39:32>(v3035)
  t306 = extract<31:24>(v3035)
  t307 = extract<23:16>(v3035)
  t308 = extract<15:8>(v3035)
  t309 = extract<63:56>(v3048)
  t310 = extract<55:48>(v3048)
  t311 = extract<47:40>(v3048)
  t312 = extract<39:32>(v3048)
  t313 = extract<31:24>(v3048)
  t314 = extract<23:16>(v3048)
  t315 = extract<15:8>(v3048)
  t316 = extract<63:56>(v3063)
  t317 = extract<55:48>(v3063)
  t318 = extract<47:40>(v3063)
  t319 = extract<39:32>(v3063)
  t320 = extract<31:24>(v3063)
  t321 = extract<23:16>(v3063)
  t322 = extract<15:8>(v3063)
  t323 = extract<63:56>(v3076)
  t324 = extract<55:48>(v3076)
  t325 = extract<47:40>(v3076)
  t326 = extract<39:32>(v3076)
  t327 = extract<31:24>(v3076)
  t328 = extract<23:16>(v3076)
  t329 = extract<15:8>(v3076)
  t330 = extract<63:56>(v3089)
  t331 = extract<55:48>(v3089)
  t332 = extract<47:40>(v3089)
  t333 = extract<39:32>(v3089)
  t334 = extract<31:24>(v3089)
  t335 = extract<23:16>(v3089)
  t336 = extract<15:8>(v3089)
  t337 = extract<63:56>(v3102)
  t338 = extract<55:48>(v3102)
  t339 = extract<47:40>(v3102)
  t340 = extract<39:32>(v3102)
  t341 = extract<31:24>(v3102)
  t342 = extract<23:16>(v3102)
  t343 = extract<15:8>(v3102)
  t344 = extract<63:56>(v3115)
  t345 = extract<55:48>(v3115)
  t346 = extract<47:40>(v3115)
  t347 = extract<39:32>(v3115)
  t348 = extract<31:24>(v3115)
  t349 = extract<23:16>(v3115)
  t350 = extract<15:8>(v3115)
  t351 = extract<63:56>(v3128)
  t352 = extract<55:48>(v3128)
  t353 = extract<47:40>(v3128)
  t354 = extract<39:32>(v3128)
  t355 = extract<31:24>(v3128)
  t356 = extract<23:16>(v3128)
  t357 = extract<15:8>(v3128)
  t358 = extract<63:56>(v3141)
  t359 = extract<55:48>(v3141)
  t360 = extract<47:40>(v3141)
  t361 = extract<39:32>(v3141)
  t362 = extract<31:24>(v3141)
  t363 = extract<23:16>(v3141)
  t364 = extract<15:8>(v3141)
  t365 = extract<63:56>(v3659)
  t366 = extract<55:48>(v3659)
  t367 = extract<47:40>(v3659)
  t368 = extract<39:32>(v3659)
  t369 = extract<31:24>(v3659)
  t370 = extract<23:16>(v3659)
  t371 = extract<15:8>(v3659)
  t372 = extract<63:56>(v3703)
  t373 = extract<55:48>(v3703)
  t374 = extract<47:40>(v3703)
  t375 = extract<39:32>(v3703)
  t376 = extract<31:24>(v3703)
  t377 = extract<23:16>(v3703)
  t378 = extract<15:8>(v3703)
  t379 = extract<63:56>(v4001)
  t380 = extract<55:48>(v4001)
  t381 = extract<47:40>(v4001)
  t382 = extract<39:32>(v4001)
  t383 = extract<31:24>(v4001)
  t384 = extract<23:16>(v4001)
  t385 = extract<15:8>(v4001)
  t386 = (extract<31:0>(v5791) & 0x1)
  t387 = extract<63:56>(v5840)
  t388 = extract<55:48>(v5840)
  t389 = extract<47:40>(v5840)
  t390 = extract<39:32>(v5840)
  t391 = extract<31:24>(v5839)
  t392 = extract<23:16>(v5839)
  t393 = extract<15:8>(v5839)
  t394 = extract<63:56>(v6081)
  t395 = extract<55:48>(v6081)
  t396 = extract<47:40>(v6081)
  t397 = extract<39:32>(v6081)
  t398 = extract<31:24>(v6081)
  t399 = extract<23:16>(v6081)
  t400 = extract<15:8>(v6081)
  t401 = extract<63:56>(v6281)
  t402 = extract<55:48>(v6281)
  t403 = extract<47:40>(v6281)
  t404 = extract<39:32>(v6281)
  t405 = extract<31:24>(v6281)
  t406 = extract<23:16>(v6281)
  t407 = extract<15:8>(v6281)
  t408 = extract<63:56>(v6841)
  t409 = extract<55:48>(v6841)
  t410 = extract<47:40>(v6841)
  t411 = extract<39:32>(v6841)
  t412 = extract<31:24>(v6841)
  t413 = extract<23:16>(v6841)
  t414 = extract<15:8>(v6841)
  t415 = extract<63:56>(v6892)
  t416 = extract<55:48>(v6892)
  t417 = extract<47:40>(v6892)
  t418 = extract<39:32>(v6892)
  t419 = extract<31:24>(v6892)
  t420 = extract<23:16>(v6892)
  t421 = extract<15:8>(v6892)
  t422 = extract<63:56>(v7025)
  t423 = extract<55:48>(v7025)
  t424 = extract<47:40>(v7025)
  t425 = extract<39:32>(v7025)
  t426 = extract<31:24>(v7025)
  t427 = extract<23:16>(v7025)
  t428 = extract<15:8>(v7025)
  t429 = extract<63:56>(v7058)
  t430 = extract<55:48>(v7058)
  t431 = extract<47:40>(v7058)
  t432 = extract<39:32>(v7058)
  t433 = extract<31:24>(v7058)
  t434 = extract<23:16>(v7058)
  t435 = extract<15:8>(v7058)
  t436 = extract<63:56>(v7144)
  t437 = extract<55:48>(v7144)
  t438 = extract<47:40>(v7144)
  t439 = extract<39:32>(v7144)
  t440 = extract<31:24>(v7144)
  t441 = extract<23:16>(v7144)
  t442 = extract<15:8>(v7144)
  t443 = extract<63:56>(v7207)
  t444 = extract<55:48>(v7207)
  t445 = extract<47:40>(v7207)
  t446 = extract<39:32>(v7207)
  t447 = extract<31:24>(v7207)
  t448 = extract<23:16>(v7207)
  t449 = extract<15:8>(v7207)
  t450 = extract<63:56>(v7229)
  t451 = extract<55:48>(v7229)
  t452 = extract<47:40>(v7229)
  t453 = extract<39:32>(v7229)
  t454 = extract<31:24>(v7229)
  t455 = extract<23:16>(v7229)
  t456 = extract<15:8>(v7229)
  t457 = extract<31:0>(v7326)
  t458 = (v7351 & 0x1fffffff)
  t459 = (v7336 & 0x1fffffff)
  t460 = extract<31:0>(v7379)
  t461 = (v7386 & 0x1fffffff)
  t462 = -(v7362)
  t463 = (v7406 & 0x1fffffff)
  t464 = -(extract<31:0>(v7449))
  t465 = (v7477 & 0x1fffffff)
  t466 = (v7488 - v7461)
  t467 = extract<63:56>(v7584)
  t468 = extract<55:48>(v7584)
  t469 = extract<47:40>(v7584)
  t470 = extract<39:32>(v7584)
  t471 = extract<31:24>(v7584)
  t472 = extract<23:16>(v7584)
  t473 = extract<15:8>(v7584)
  t474 = extract<63:56>(v7597)
  t475 = extract<55:48>(v7597)
  t476 = extract<47:40>(v7597)
  t477 = extract<39:32>(v7597)
  t478 = extract<31:24>(v7597)
  t479 = extract<23:16>(v7597)
  t480 = extract<15:8>(v7597)
  t481 = extract<63:56>(v7610)
  t482 = extract<55:48>(v7610)
  t483 = extract<47:40>(v7610)
  t484 = extract<39:32>(v7610)
  t485 = extract<31:24>(v7610)
  t486 = extract<23:16>(v7610)
  t487 = extract<15:8>(v7610)
  t488 = extract<63:56>(v7623)
  t489 = extract<55:48>(v7623)
  t490 = extract<47:40>(v7623)
  t491 = extract<39:32>(v7623)
  t492 = extract<31:24>(v7623)
  t493 = extract<23:16>(v7623)
  t494 = extract<15:8>(v7623)
  t495 = (v7409 + extract<31:0>(v7449))
  t496 = -(v7649)
  t497 = (v7658 & 0x1fffffff)
  t498 = (extract<7:0>(v7517) - ((((((~(v7443) & ~(v7447)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7576) & ~(v7580)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7517)))
  t499 = zext<?>(v7731)
  t500 = extract<63:56>(v7827)
  t501 = extract<55:48>(v7827)
  t502 = extract<47:40>(v7827)
  t503 = extract<39:32>(v7827)
  t504 = extract<31:24>(v7827)
  t505 = extract<23:16>(v7827)
  t506 = extract<15:8>(v7827)
  t507 = extract<63:56>(v8057)
  t508 = extract<55:48>(v8057)
  t509 = extract<47:40>(v8057)
  t510 = extract<39:32>(v8057)
  t511 = extract<31:24>(v8057)
  t512 = extract<23:16>(v8057)
  t513 = extract<15:8>(v8057)
  t514 = (((v5787 == 0) ? 0x1 : 0x0) & 0x2c)
  t515 = zext<?>(v8171)
  t516 = extract<63:56>(v8198)
  t517 = extract<55:48>(v8198)
  t518 = extract<47:40>(v8198)
  t519 = extract<39:32>(v8198)
  t520 = extract<31:24>(v8198)
  t521 = extract<23:16>(v8198)
  t522 = extract<15:8>(v8198)
  t523 = extract<63:56>(v8260)
  t524 = extract<55:48>(v8260)
  t525 = extract<47:40>(v8260)
  t526 = extract<39:32>(v8260)
  t527 = extract<31:24>(v8260)
  t528 = extract<23:16>(v8260)
  t529 = extract<15:8>(v8260)
  t530 = extract<63:56>(v8309)
  t531 = extract<55:48>(v8309)
  t532 = extract<47:40>(v8309)
  t533 = extract<39:32>(v8309)
  t534 = extract<31:24>(v8309)
  t535 = extract<23:16>(v8309)
  t536 = extract<15:8>(v8309)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141312eb4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14076be15: mov rbp, rsp
    rbp = v2783;

    // 0x14076be1f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14076be27: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14076be33: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14076be52: mov rsi, rdi
    rsi = v2838;

    // 0x14076be70: mov r10, rax
    r10 = v2831;

    // 0x14076beac: sub rcx, rsi
    rcx = v2939;

    // 0x14076beb2: add rdx, rsi
    rdx = v2955;

    // 0x14076beb5: imul rcx, r14
    rcx = v2947;

    // 0x14076bebc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14076bec7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14076bed3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14076bee5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14076bef1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14076befd: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14076bf05: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14076bf14: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x14076bf23: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14076bf32: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14076bf41: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14076bf4d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14076bf5c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14076bf6b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x14076bfb0: mov rax, r10
    rax = v2883;

    // 0x14076bfc8: sub r8, r9
    r8 = v3238;

    // 0x14076bfd5: add rdx, r9
    rdx = v3254;

    // 0x14076bfdc: imul r8, r14
    r8 = v3246;

    // 0x14076c01c: sub r8, rdi
    r8 = v3346;

    // 0x14076c022: add rdx, rdi
    rdx = v3366;

    // 0x14076c025: imul r8, r14
    r8 = v3358;

    // 0x14076c066: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2805;

    // 0x14076c06d: mov rdi, r14
    rdi = v3442;

    // 0x14076c10a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3022;

    // 0x14076c133: mov r8, rax
    r8 = v3446;

    // 0x14076c136: mov rax, qword ptr [rbp - 0x40]
    rax = v3048;

    // 0x14076c15f: mov rax, qword ptr [rbp - 0xc8]
    rax = v3128;

    // 0x14076c16a: mov r13, r8
    r13 = v3657;

    // 0x14076c1ad: imul rcx, rax
    rcx = v3768;

    // 0x14076c1de: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3102;

    // 0x14076c1e5: sub r9, r14
    r9 = t1;

    // 0x14076c1e8: sub r9, rdx
    r9 = t2;

    // 0x14076c1f5: add r10, r9
    r10 = t3;

    // 0x14076c20c: add r9, r10
    r9 = v3862;

    // 0x14076c237: imul rdx, rax
    rdx = v3924;

    // 0x14076c25b: mov r9, r13
    r9 = v3716;

    // 0x14076c265: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3115;

    // 0x14076c269: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3089;

    // 0x14076c270: sub rcx, r13
    rcx = t4;

    // 0x14076c277: add rcx, r13
    rcx = v3987;

    // 0x14076c29b: imul rdx, rax
    rdx = v4039;

    // 0x14076c29f: mov r8, rax
    r8 = v3747;

    // 0x14076c320: mov rcx, r15
    rcx = v2931;

    // 0x14076c341: add rax, rdx
    rax = v4239;

    // 0x14076c355: mov rax, qword ptr [rbp - 0x20]
    rax = v2842;

    // 0x14076c36e: add rax, rcx
    rax = v4268;

    // 0x14076c377: imul r15, qword ptr [rbp - 0x38]
    r15 = v4315;

    // 0x14076c3a9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3061;

    // 0x14076c3b9: imul rcx, r8
    rcx = v4354;

    // 0x14076c3dd: add rax, rdx
    rax = v4443;

    // 0x14076c3e9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2807;

    // 0x14076c3ed: mov r13, rsi
    r13 = v4476;

    // 0x14076c401: mov rcx, rdx
    rcx = v4501;

    // 0x14076c40f: mov rdi, r8
    rdi = v4514;

    // 0x14076c421: add rdi, rax
    rdi = v4527;

    // 0x14076c424: mov r10, rdi
    r10 = v4542;

    // 0x14076c427: add rdi, rcx
    rdi = v4507;

    // 0x14076c42e: mov rax, qword ptr [rbp - 0x10]
    rax = v4121;

    // 0x14076c43e: add r9, qword ptr [rbp - 0x40]
    r9 = v4178;

    // 0x14076c4bc: mov rcx, r9
    rcx = v4672;

    // 0x14076c4ce: mov r13, qword ptr [rbp - 0x78]
    r13 = v2807;

    // 0x14076c517: mov rax, qword ptr [rbp - 0x90]
    rax = v4064;

    // 0x14076c51e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4573;

    // 0x14076c522: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4592;

    // 0x14076c5ea: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x14076c5f8: mov r15, qword ptr [rbp - 0x80]
    r15 = v3747;

    // 0x14076c5fc: imul rcx, r15
    rcx = v5240;

    // 0x14076c620: mov r8, rdx
    r8 = v5300;

    // 0x14076c632: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3009;

    // 0x14076c636: mov rdi, rbx
    rdi = v5316;

    // 0x14076c639: xor rdi, rsi
    rdi = t5;

    // 0x14076c63c: imul rdi, rsi
    rdi = t6;

    // 0x14076c640: mov rcx, rdi
    rcx = v5327;

    // 0x14076c643: shr rcx, 0x3c
    rcx = t7;

    // 0x14076c647: mov rdx, rdi
    rdx = v5327;

    // 0x14076c64a: shr rdx, 0x20
    rdx = t8;

    // 0x14076c64e: shr rdx, cl
    rdx = t9;

    // 0x14076c651: add r8, rax
    r8 = v5308;

    // 0x14076c658: xor rdx, rdi
    rdx = t10;

    // 0x14076c65b: imul rdx, rsi
    rdx = t11;

    // 0x14076c669: mov rdi, rbx
    rdi = v5316;

    // 0x14076c66c: mov r9, rbx
    r9 = v5316;

    // 0x14076c66f: xor rdi, rsi
    rdi = t12;

    // 0x14076c672: imul rdi, rsi
    rdi = t13;

    // 0x14076c676: mov rcx, rdi
    rcx = v5399;

    // 0x14076c679: shr rcx, 0x3c
    rcx = t14;

    // 0x14076c67d: mov rax, rdi
    rax = v5399;

    // 0x14076c680: shr rax, 0x20
    rax = t15;

    // 0x14076c684: shr rax, cl
    rax = t16;

    // 0x14076c687: xor rax, rdi
    rax = t17;

    // 0x14076c68a: imul rax, rsi
    rax = t18;

    // 0x14076c6a1: mov r8, qword ptr [rbp - 0x70]
    r8 = v2883;

    // 0x14076c6b3: add rsi, rdi
    rsi = v5451;

    // 0x14076c6b6: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2820;

    // 0x14076c6bf: mov r14, qword ptr [rbp - 0x38]
    r14 = v2916;

    // 0x14076c6ca: imul rsi, rcx
    rsi = v5453;

    // 0x14076c6d8: xor rdx, rax
    rdx = t19;

    // 0x14076c6e8: mov r13, rdi
    r13 = v5500;

    // 0x14076c6f2: add rcx, rdx
    rcx = t20;

    // 0x14076c6f5: mov r10, rcx
    r10 = v5538;

    // 0x14076c702: mov rsi, r9
    rsi = v5390;

    // 0x14076c705: mov r11, r9
    r11 = v5390;

    // 0x14076c708: xor rsi, rdx
    rsi = t21;

    // 0x14076c70b: imul rsi, rdx
    rsi = t22;

    // 0x14076c70f: mov rcx, rsi
    rcx = v5561;

    // 0x14076c712: shr rcx, 0x3c
    rcx = t23;

    // 0x14076c716: mov rdi, rsi
    rdi = v5561;

    // 0x14076c719: shr rdi, 0x20
    rdi = t24;

    // 0x14076c71d: shr rdi, cl
    rdi = t25;

    // 0x14076c720: xor rdi, rsi
    rdi = t26;

    // 0x14076c723: imul rdi, rdx
    rdi = t27;

    // 0x14076c727: xor rdi, rax
    rdi = t28;

    // 0x14076c734: xor rdx, rdi
    rdx = t29;

    // 0x14076c741: xor r9, rdi
    r9 = t30;

    // 0x14076c744: imul r9, rdi
    r9 = t31;

    // 0x14076c748: mov rcx, r9
    rcx = v5626;

    // 0x14076c74b: shr rcx, 0x3c
    rcx = t32;

    // 0x14076c74f: mov rsi, r9
    rsi = v5626;

    // 0x14076c752: shr rsi, 0x20
    rsi = t33;

    // 0x14076c756: shr rsi, cl
    rsi = t34;

    // 0x14076c759: xor rsi, r9
    rsi = t35;

    // 0x14076c75c: imul rsi, rdi
    rsi = t36;

    // 0x14076c760: xor rsi, rax
    rsi = t37;

    // 0x14076c76d: mov r9, r11
    r9 = v5552;

    // 0x14076c770: xor r9, rdi
    r9 = t38;

    // 0x14076c773: imul r9, rdi
    r9 = t39;

    // 0x14076c777: mov rcx, r9
    rcx = v5684;

    // 0x14076c77a: shr rcx, 0x3c
    rcx = t40;

    // 0x14076c77e: mov r11, r9
    r11 = v5684;

    // 0x14076c781: shr r11, 0x20
    r11 = t41;

    // 0x14076c785: shr r11, cl
    r11 = t42;

    // 0x14076c792: xor rcx, rsi
    rcx = t43;

    // 0x14076c795: or rcx, rdx
    rcx = t44;

    // 0x14076c798: xor r11, r9
    r11 = t45;

    // 0x14076c79b: imul r11, rdi
    r11 = t46;

    // 0x14076c79f: xor r11, rax
    r11 = t47;

    // 0x14076c7ac: xor rax, r11
    rax = t48;

    // 0x14076c7c7: or rax, rcx
    rax = t49;

    // 0x14076c7ca: sete dl
    rdx = t50;

    // 0x14076c7cd: mov rsi, rdx
    rsi = v5789;

    // 0x14076c7e1: mov r11, qword ptr [rbp - 0x78]
    r11 = v2807;

    // 0x14076c7e5: mov rdx, r11
    rdx = v5799;

    // 0x14076c7e8: xor rdx, rax
    rdx = v5797;

    // 0x14076c7ef: mov rcx, rdx
    rcx = v5810;

    // 0x14076c7f6: mov rdi, rdx
    rdi = v5810;

    // 0x14076c7fd: shr rdi, cl
    rdi = v5825;

    // 0x14076c800: and esi, r14d
    rsi = t51;

    // 0x14076c803: mov r12, rsi
    r12 = v5840;

    // 0x14076c81b: mov r9, r11
    r9 = v5799;

    // 0x14076c81e: mov r14, r11
    r14 = v5799;

    // 0x14076c821: xor r9, rdx
    r9 = v5871;

    // 0x14076c828: mov rcx, r9
    rcx = v5884;

    // 0x14076c82f: mov rax, r9
    rax = v5884;

    // 0x14076c85a: xor r11, r9
    r11 = v5940;

    // 0x14076c861: mov rcx, r11
    rcx = v5949;

    // 0x14076c868: mov rdi, r11
    rdi = v5949;

    // 0x14076c886: mov r11, r14
    r11 = v5875;

    // 0x14076c889: mov rsi, r14
    rsi = v5875;

    // 0x14076c88c: xor r11, r9
    r11 = v5996;

    // 0x14076c893: mov rcx, r11
    rcx = v6009;

    // 0x14076c89a: mov r14, r11
    r14 = v6009;

    // 0x14076c8cb: imul r10, r12
    r10 = t52;

    // 0x14076c8dc: mov r11, r13
    r11 = v5525;

    // 0x14076c8df: sub r11, r10
    r11 = t53;

    // 0x14076c8ec: add r12, r11
    r12 = t54;

    // 0x14076c8f7: imul r12, r9
    r12 = v6117;

    // 0x14076c905: mov r14, r9
    r14 = v6156;

    // 0x14076c912: mov r9, rsi
    r9 = v6000;

    // 0x14076c915: xor r9, rdx
    r9 = v6160;

    // 0x14076c91c: mov rcx, r9
    rcx = v6171;

    // 0x14076c923: mov rbx, r9
    rbx = v6171;

    // 0x14076c937: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4247;

    // 0x14076c958: lea rax, [r11 + rbx]
    rax = t55;

    // 0x14076c95c: sub rax, r12
    rax = t56;

    // 0x14076c969: add rdi, rax
    rdi = t57;

    // 0x14076c970: lea rax, [r12 + rdi]
    rax = v6138;

    // 0x14076c97b: sub r11, rax
    r11 = t58;

    // 0x14076c988: mov rax, qword ptr [rbp - 0x18]
    rax = v3009;

    // 0x14076c98c: mov r14, rax
    r14 = v6304;

    // 0x14076c98f: xor r14, r9
    r14 = t59;

    // 0x14076c992: imul r14, r9
    r14 = t60;

    // 0x14076c996: mov rcx, r14
    rcx = v6315;

    // 0x14076c999: shr rcx, 0x3c
    rcx = t61;

    // 0x14076c99d: mov r13, r14
    r13 = v6315;

    // 0x14076c9a0: shr r13, 0x20
    r13 = t62;

    // 0x14076c9a4: shr r13, cl
    r13 = t63;

    // 0x14076c9b1: add rsi, r11
    rsi = t64;

    // 0x14076c9b4: xor r13, r14
    r13 = t65;

    // 0x14076c9b7: imul r13, r9
    r13 = t66;

    // 0x14076c9c5: mov r11, rax
    r11 = v6304;

    // 0x14076c9c8: xor r11, r9
    r11 = t67;

    // 0x14076c9cb: imul r11, r9
    r11 = t68;

    // 0x14076c9cf: mov rcx, r11
    rcx = v6376;

    // 0x14076c9d2: shr rcx, 0x3c
    rcx = t69;

    // 0x14076c9d6: mov r14, r11
    r14 = v6376;

    // 0x14076c9d9: shr r14, 0x20
    r14 = t70;

    // 0x14076c9dd: shr r14, cl
    r14 = t71;

    // 0x14076c9e0: xor r14, r11
    r14 = t72;

    // 0x14076c9e3: imul r14, r9
    r14 = t73;

    // 0x14076c9e7: xor r14, r13
    r14 = t74;

    // 0x14076c9f4: mov r11, rax
    r11 = v6304;

    // 0x14076c9f7: xor r11, r9
    r11 = t75;

    // 0x14076c9fa: imul r11, r9
    r11 = t76;

    // 0x14076c9fe: mov rcx, r11
    rcx = v6434;

    // 0x14076ca01: shr rcx, 0x3c
    rcx = t77;

    // 0x14076ca05: mov r15, r11
    r15 = v6434;

    // 0x14076ca08: shr r15, 0x20
    r15 = t78;

    // 0x14076ca0c: shr r15, cl
    r15 = t79;

    // 0x14076ca19: xor rcx, r14
    rcx = t80;

    // 0x14076ca1c: xor r15, r11
    r15 = t81;

    // 0x14076ca1f: imul r15, r9
    r15 = t82;

    // 0x14076ca23: xor r15, r13
    r15 = t83;

    // 0x14076ca30: xor r9, r15
    r9 = t84;

    // 0x14076ca33: or r9, rcx
    r9 = t85;

    // 0x14076ca40: mov r14, rax
    r14 = v6304;

    // 0x14076ca43: mov r10, rax
    r10 = v6304;

    // 0x14076ca46: xor r14, r11
    r14 = t86;

    // 0x14076ca49: imul r14, r11
    r14 = t87;

    // 0x14076ca4d: mov rcx, r14
    rcx = v6519;

    // 0x14076ca50: shr rcx, 0x3c
    rcx = t88;

    // 0x14076ca54: mov r15, r14
    r15 = v6519;

    // 0x14076ca57: shr r15, 0x20
    r15 = t89;

    // 0x14076ca5b: shr r15, cl
    r15 = t90;

    // 0x14076ca5e: xor r15, r14
    r15 = t91;

    // 0x14076ca61: imul r15, r11
    r15 = t92;

    // 0x14076ca65: xor r15, r13
    r15 = t93;

    // 0x14076ca72: xor rcx, r15
    rcx = t94;

    // 0x14076ca75: mov r15, qword ptr [rbp - 0x98]
    r15 = v2820;

    // 0x14076ca7f: mov rax, qword ptr [rbp - 0x58]
    rax = v3440;

    // 0x14076ca94: or rcx, r9
    rcx = t95;

    // 0x14076ca97: sete dl
    rdx = t96;

    // 0x14076caa4: mov r11, r10
    r11 = v6510;

    // 0x14076caa7: xor r11, r9
    r11 = t97;

    // 0x14076caaa: imul r11, r9
    r11 = t98;

    // 0x14076caae: mov rcx, r11
    rcx = v6632;

    // 0x14076cab1: shr rcx, 0x3c
    rcx = t99;

    // 0x14076cab5: mov r14, r11
    r14 = v6632;

    // 0x14076cab8: shr r14, 0x20
    r14 = t100;

    // 0x14076cabc: shr r14, cl
    r14 = t101;

    // 0x14076cac9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4455;

    // 0x14076cacd: mov r10, qword ptr [rbp - 0x28]
    r10 = v5356;

    // 0x14076cad5: mov rcx, rdx
    rcx = v6619;

    // 0x14076cada: xor r14, r11
    r14 = t102;

    // 0x14076cadd: imul r14, r9
    r14 = t103;

    // 0x14076cae1: xor r14, r13
    r14 = t104;

    // 0x14076cae4: add r14, qword ptr [rbp - 0xf8]
    r14 = t105;

    // 0x14076caeb: mov rax, qword ptr [rbp - 0x100]
    rax = v6081;

    // 0x14076caf2: sub r14, rax
    r14 = t106;

    // 0x14076caf5: sub r14, r12
    r14 = t107;

    // 0x14076caf8: sub r14, rdi
    r14 = v6723;

    // 0x14076cafb: sub r14, rsi
    r14 = v6731;

    // 0x14076cb08: add rdx, r14
    rdx = t108;

    // 0x14076cb0b: add r8, qword ptr [rbp - 0xe0]
    r8 = v2983;

    // 0x14076cb19: add r8, rax
    r8 = t109;

    // 0x14076cb1c: add r8, qword ptr [rbp - 0xf0]
    r8 = t110;

    // 0x14076cb23: add r8, rsi
    r8 = v6781;

    // 0x14076cb30: add rax, r8
    rax = t111;

    // 0x14076cb37: mov r8, rcx
    r8 = v6680;

    // 0x14076cb3d: mov rbx, r15
    rbx = v6575;

    // 0x14076cb46: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3306;

    // 0x14076cb50: add rax, rdx
    rax = v6799;

    // 0x14076cb61: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2996;

    // 0x14076cb68: imul rax, rdx
    rax = t112;

    // 0x14076cb6c: sub rax, rsi
    rax = v6864;

    // 0x14076cb6f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2883;

    // 0x14076cb77: add rax, rsi
    rax = v6834;

    // 0x14076cb7a: mov r12, qword ptr [rbp - 0x10]
    r12 = v5840;

    // 0x14076cb7e: or r12, qword ptr [rbp - 0x30]
    r12 = t113;

    // 0x14076cb82: sub rdx, rax
    rdx = v6862;

    // 0x14076cb85: mov rcx, rdx
    rcx = v6899;

    // 0x14076cb88: mov r9, rdx
    r9 = v6899;

    // 0x14076cb8b: imul rcx, r12
    rcx = t114;

    // 0x14076cb93: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3035;

    // 0x14076cb9a: mov rdx, rsi
    rdx = v6926;

    // 0x14076cb9d: sub rdx, rax
    rdx = v6928;

    // 0x14076cba0: add rax, rcx
    rax = v6911;

    // 0x14076cba3: sub rdx, rcx
    rdx = t115;

    // 0x14076cba6: sub r9, rcx
    r9 = t116;

    // 0x14076cba9: mov r11, qword ptr [rbp - 0x48]
    r11 = v6210;

    // 0x14076cbad: mov r15, r11
    r15 = v6962;

    // 0x14076cbb0: mov r10, qword ptr [rbp - 0x38]
    r10 = v6125;

    // 0x14076cbb4: or r15, r10
    r15 = v6966;

    // 0x14076cbb7: imul rdx, r15
    rdx = v6946;

    // 0x14076cbbb: add rax, rdx
    rax = t117;

    // 0x14076cbbe: mov rcx, r9
    rcx = v6954;

    // 0x14076cbc1: sub rcx, rdx
    rcx = t118;

    // 0x14076cbc4: mov rdx, r8
    rdx = v6811;

    // 0x14076cbc7: mov r9, qword ptr [rbp - 0x50]
    r9 = v6588;

    // 0x14076cbcb: or rdx, r9
    rdx = v6999;

    // 0x14076cbd2: mov r13, rdx
    r13 = v7001;

    // 0x14076cbd9: add rcx, rax
    rcx = v6979;

    // 0x14076cbe3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3009;

    // 0x14076cbe7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3115;

    // 0x14076cbeb: sub rcx, rdx
    rcx = t119;

    // 0x14076cbee: mov r14, r12
    r14 = v6892;

    // 0x14076cbf1: or r14, rdi
    r14 = v7056;

    // 0x14076cbf4: mov rax, r14
    rax = v7058;

    // 0x14076cbfb: imul rax, rcx
    rax = t120;

    // 0x14076cbff: mov rdi, rcx
    rdi = v7048;

    // 0x14076cc02: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4178;

    // 0x14076cc06: sub rcx, rdx
    rcx = t121;

    // 0x14076cc09: add rdx, rax
    rdx = t122;

    // 0x14076cc0c: sub rcx, rax
    rcx = t123;

    // 0x14076cc0f: sub rdi, rax
    rdi = t124;

    // 0x14076cc12: imul rcx, r15
    rcx = v7102;

    // 0x14076cc16: add rdx, rcx
    rdx = t125;

    // 0x14076cc19: mov rax, rdi
    rax = v7110;

    // 0x14076cc1c: sub rax, rcx
    rax = t126;

    // 0x14076cc23: add rax, rdx
    rax = v7122;

    // 0x14076cc2a: mov rax, rsi
    rax = v6926;

    // 0x14076cc2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3169;

    // 0x14076cc34: sub rax, rcx
    rax = v7163;

    // 0x14076cc37: or r10, r9
    r10 = v6966;

    // 0x14076cc3e: or r10, r8
    r10 = v7175;

    // 0x14076cc41: or r10, r11
    r10 = v7193;

    // 0x14076cc44: or r10, r14
    r10 = t127;

    // 0x14076cc4b: imul rax, r10
    rax = t128;

    // 0x14076cc4f: add rax, rcx
    rax = v7225;

    // 0x14076cc73: mov dl, byte ptr [rbp - 1]
    rdx = t129;

    // 0x14076cc76: or dl, byte ptr [rbp - 0x60]
    rdx = t130;

    // 0x14076cc7f: or rdx, r8
    rdx = v7278;

    // 0x14076cc82: imul rdx, rcx
    rdx = v7259;

    // 0x14076cc9d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3306;

    // 0x14076cca7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3128;

    // 0x14076ccae: or eax, ebx
    rax = t131;

    // 0x14076ccb0: lea r13d, [r8 + rbx]
    r13 = t132;

    // 0x14076ccb4: mov ecx, r13d
    rcx = t132;

    // 0x14076ccbf: mov r12d, ebx
    r12 = t133;

    // 0x14076ccc2: and r12d, edi
    r12 = t134;

    // 0x14076ccc5: and ecx, edi
    rcx = t135;

    // 0x14076ccca: mov r11, rbx
    r11 = v7326;

    // 0x14076cccd: shr r11, 0x1d
    r11 = t136;

    // 0x14076ccd1: mov esi, r11d
    rsi = t137;

    // 0x14076ccd4: and esi, edi
    rsi = t138;

    // 0x14076ccd6: mov rax, r8
    rax = v7322;

    // 0x14076ccdd: lea r10d, [rax + r11]
    r10 = t139;

    // 0x14076cce1: or r11d, eax
    r11 = t140;

    // 0x14076ccf4: seta r12b
    r12 = t141;

    // 0x14076ccf8: add r10d, r14d
    r10 = t139;

    // 0x14076ccfb: mov ecx, r10d
    rcx = t139;

    // 0x14076ccfe: and ecx, edi
    rcx = t142;

    // 0x14076cd03: sub r10d, r12d
    r10 = t143;

    // 0x14076cd06: mov edx, r10d
    rdx = t143;

    // 0x14076cd09: and edx, edi
    rdx = t144;

    // 0x14076cd0b: shl r10, 0x1d
    r10 = t145;

    // 0x14076cd0f: or r10, r13
    r10 = v7496;

    // 0x14076cd16: shr rbx, 0x3a
    rbx = t146;

    // 0x14076cd1d: or dil, bl
    rdi = t147;

    // 0x14076cd22: seta sil
    rsi = t148;

    // 0x14076cd39: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x14076cd40: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6841;

    // 0x14076cd48: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7025;

    // 0x14076cd53: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7144;

    // 0x14076cd5b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7229;

    // 0x14076cd6d: seta al
    rax = t149;

    // 0x14076cd70: add r11d, r12d
    r11 = t150;

    // 0x14076cd73: neg r11d
    r11 = t151;

    // 0x14076cd7d: sete cl
    rcx = t152;

    // 0x14076cd80: add r8b, bl
    r8 = t147;

    // 0x14076cd83: add r8b, r14b
    r8 = t147;

    // 0x14076cd86: and r12b, cl
    r12 = t153;

    // 0x14076cd89: or r12b, al
    r12 = t154;

    // 0x14076cd8c: add r12b, dil
    r12 = t155;

    // 0x14076cd8f: sub r8b, r12b
    r8 = t156;

    // 0x14076cd9c: and rax, r10
    rax = t157;

    // 0x14076cd9f: movzx ecx, r8b
    rcx = t158;

    // 0x14076cda3: shl rcx, 0x3a
    rcx = t159;

    // 0x14076cda7: or rax, rcx
    rax = t160;

    // 0x14076cdaa: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3063;

    // 0x14076cdb1: sub rdx, rax
    rdx = t161;

    // 0x14076cdb4: mov rcx, rdx
    rcx = v7751;

    // 0x14076cdb7: mov r9, qword ptr [rbp - 0x28]
    r9 = v7058;

    // 0x14076cdbb: imul rcx, r9
    rcx = t162;

    // 0x14076cdbf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4178;

    // 0x14076cdc3: sub rsi, rax
    rsi = t163;

    // 0x14076cdc6: add rax, rcx
    rax = t164;

    // 0x14076cdc9: sub rsi, rcx
    rsi = t165;

    // 0x14076cdcc: sub rdx, rcx
    rdx = t166;

    // 0x14076cdcf: imul rsi, r15
    rsi = v7785;

    // 0x14076cdd3: add rax, rsi
    rax = t167;

    // 0x14076cdd6: sub rdx, rsi
    rdx = t168;

    // 0x14076cdd9: mov r12, qword ptr [rbp - 0x30]
    r12 = v7001;

    // 0x14076cde1: add rdx, rax
    rdx = v7805;

    // 0x14076cdfd: mov rax, qword ptr [rbp - 0x70]
    rax = v2883;

    // 0x14076ce25: mov r8, qword ptr [rbp - 0x78]
    r8 = v2807;

    // 0x14076ce32: mov r11, qword ptr [rbp - 0x10]
    r11 = v6892;

    // 0x14076ce36: or rax, r11
    rax = t169;

    // 0x14076ce47: mov rdi, rax
    rdi = v7909;

    // 0x14076ce4e: add rdi, rdx
    rdi = v7887;

    // 0x14076ce5d: add rcx, rax
    rcx = v7929;

    // 0x14076ce60: add rcx, qword ptr [rbp - 0x90]
    rcx = v5204;

    // 0x14076ce6b: add r8, rax
    r8 = v7929;

    // 0x14076ce6e: imul rcx, r15
    rcx = v7947;

    // 0x14076ce72: add rdi, rcx
    rdi = v7967;

    // 0x14076ce7c: add r8, rdi
    r8 = v7971;

    // 0x14076ce90: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2820;

    // 0x14076ce9a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3076;

    // 0x14076cea1: sub rdx, rax
    rdx = t170;

    // 0x14076ceae: add rcx, rdx
    rcx = t171;

    // 0x14076cebe: mov r8, qword ptr [rbp - 0x68]
    r8 = v7207;

    // 0x14076cec2: imul rcx, r8
    rcx = t172;

    // 0x14076cec6: add rdx, rcx
    rdx = t173;

    // 0x14076ced0: mov r10, qword ptr [rbp - 0x138]
    r10 = v3141;

    // 0x14076ced7: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3396;

    // 0x14076cede: sub r10, rcx
    r10 = v8076;

    // 0x14076cee1: mov rdx, r9
    rdx = v7761;

    // 0x14076cee4: imul rdx, r10
    rdx = t174;

    // 0x14076cef5: sub rax, rcx
    rax = v8096;

    // 0x14076cef8: mov r9, rcx
    r9 = v8078;

    // 0x14076cefb: sub rax, rdx
    rax = t175;

    // 0x14076cefe: mov rdi, rdx
    rdi = v8090;

    // 0x14076cf0b: add rcx, rax
    rcx = t176;

    // 0x14076cf0e: mov al, byte ptr [rbp - 2]
    rax = t177;

    // 0x14076cf11: mov dl, byte ptr [rbp - 0x60]
    rdx = t178;

    // 0x14076cf14: or dl, al
    rdx = t178;

    // 0x14076cf16: mov bl, byte ptr [rbp - 0x88]
    rbx = t179;

    // 0x14076cf1c: or bl, al
    rbx = t179;

    // 0x14076cf1e: and bl, dl
    rbx = t180;

    // 0x14076cf20: imul rcx, r15
    rcx = v8125;

    // 0x14076cf24: or r15, r12
    r15 = v6968;

    // 0x14076cf27: movzx eax, bl
    rax = t181;

    // 0x14076cf2a: or r15, rax
    r15 = t182;

    // 0x14076cf2d: mov rax, qword ptr [rbp - 0x140]
    rax = v3154;

    // 0x14076cf34: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3089;

    // 0x14076cf3b: sub rdx, rax
    rdx = t183;

    // 0x14076cf3e: imul r15, rdx
    r15 = t184;

    // 0x14076cf42: add r15, rax
    r15 = t185;

    // 0x14076cf59: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3102;

    // 0x14076cf60: sub rsi, rax
    rsi = t186;

    // 0x14076cf6d: add rdx, rsi
    rdx = t187;

    // 0x14076cf70: imul rdx, r8
    rdx = t188;

    // 0x14076cf81: add rsi, rdx
    rsi = t189;

    // 0x14076cf8b: lea rax, [rdi + r9]
    rax = v8121;

    // 0x14076cf8f: sub r10, rdi
    r10 = t190;

    // 0x14076cf92: add rax, rcx
    rax = t191;

    // 0x14076cf95: sub r10, rcx
    r10 = t192;

    // 0x14076cf9c: add r10, rax
    r10 = v8289;

    // 0x14076cfb4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6210;

    // 0x14076cfbc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3061;

    // 0x14076cfc3: add r14, rcx
    r14 = v8344;

    // 0x14076cfc6: sub rcx, rax
    rcx = v8344;

    // 0x14076cfd6: add rax, qword ptr [rbp - 0xe0]
    rax = v2983;

    // 0x14076cfea: mov r10, qword ptr [rbp - 0x50]
    r10 = v6588;

    // 0x14076cff2: add rcx, rdx
    rcx = v8382;

    // 0x14076d006: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7866;

    // 0x14076d00a: add rax, rdi
    rax = v8415;

    // 0x14076d00d: imul rax, r11
    rax = t193;

    // 0x14076d011: sub rdi, rax
    rdi = t194;

    // 0x14076d01e: add rcx, rdi
    rcx = t195;

    // 0x14076d021: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8441;

    // 0x14076d026: sub rdi, rcx
    rdi = t196;

    // 0x14076d033: add rdx, rdi
    rdx = t197;

    // 0x14076d03a: sub rdi, rdx
    rdi = v8453;

    // 0x14076d047: add rsi, rdi
    rsi = t198;

    // 0x14076d04e: sub rdi, rsi
    rdi = v8475;

    // 0x14076d051: mov r10, rdi
    r10 = v8497;

    // 0x14076d05e: add rdi, r10
    rdi = t199;

    // 0x14076d066: add r14, rax
    r14 = t200;

    // 0x14076d069: add r14, rcx
    r14 = t201;

    // 0x14076d06c: add r14, rdx
    r14 = v8529;

    // 0x14076d06f: add r14, rsi
    r14 = v8537;

    // 0x14076d072: add r14, rdi
    r14 = v8545;

    // 0x14076d075: add r14, qword ptr [rbp - 0x20]
    r14 = t202;

    // 0x14076d083: add rax, r14
    rax = t203;

    // 0x14076d086: mov r12, r13
    r12 = v7582;

    // 0x14076d090: pop rbp
    rbp = v2057;

    // 0x140483213: mov rsp, r12
    rsp = v8579;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7597;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7610;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7623;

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
    r9 = v7827;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7991;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8057;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8198;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8260;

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
    rdx = v8309;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140483223: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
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
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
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
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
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
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001fef2f = t239;
    *(uint8_t*)0x7fff001fef2e = t240;
    *(uint8_t*)0x7fff001fef2d = t241;
    *(uint8_t*)0x7fff001fef2c = t242;
    *(uint8_t*)0x7fff001fef2b = t243;
    *(uint8_t*)0x7fff001fef2a = t244;
    *(uint8_t*)0x7fff001fef29 = t245;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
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
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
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

    // 0x1403e617b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141312ec5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141312ed3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141312ee8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x86;
    *(uint8_t*)0x7fff001fefe6 = 0x10;
    *(uint8_t*)0x7fff001fefe5 = 0x1a;
    *(uint8_t*)0x7fff001fefe4 = 0x70;
    *(uint8_t*)0x7fff001fefe3 = 0x5d;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0x5e;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14076be14: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14076be2f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x14076be58: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x14076be7d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x557248fa31d05d25;

    // 0x14076be80: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14076be91: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x557248fa31d05d26;

    // 0x14076be9f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14076bec0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0xef;
    *(uint8_t*)0x7fff001fed55 = 0xf0;
    *(uint8_t*)0x7fff001fed54 = 0x57;
    *(uint8_t*)0x7fff001fed53 = 0xbf;
    *(uint8_t*)0x7fff001fed52 = 0x26;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint64_t*)0x7fff001fed50 = v2983;

    // 0x14076becc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v2996;

    // 0x14076bed8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t295;
    *(uint8_t*)0x7fff001fee1e = t296;
    *(uint8_t*)0x7fff001fee1d = t297;
    *(uint8_t*)0x7fff001fee1c = t298;
    *(uint8_t*)0x7fff001fee1b = t299;
    *(uint8_t*)0x7fff001fee1a = t300;
    *(uint8_t*)0x7fff001fee19 = t301;
    *(uint64_t*)0x7fff001fee18 = v3009;

    // 0x14076bee1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3022;

    // 0x14076beea: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t302;
    *(uint8_t*)0x7fff001fed8e = t303;
    *(uint8_t*)0x7fff001fed8d = t304;
    *(uint8_t*)0x7fff001fed8c = t305;
    *(uint8_t*)0x7fff001fed8b = t306;
    *(uint8_t*)0x7fff001fed8a = t307;
    *(uint8_t*)0x7fff001fed89 = t308;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x14076bef9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t309;
    *(uint8_t*)0x7fff001fedf6 = t310;
    *(uint8_t*)0x7fff001fedf5 = t311;
    *(uint8_t*)0x7fff001fedf4 = t312;
    *(uint8_t*)0x7fff001fedf3 = t313;
    *(uint8_t*)0x7fff001fedf2 = t314;
    *(uint8_t*)0x7fff001fedf1 = t315;
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x14076bf0d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t316;
    *(uint8_t*)0x7fff001fed16 = t317;
    *(uint8_t*)0x7fff001fed15 = t318;
    *(uint8_t*)0x7fff001fed14 = t319;
    *(uint8_t*)0x7fff001fed13 = t320;
    *(uint8_t*)0x7fff001fed12 = t321;
    *(uint8_t*)0x7fff001fed11 = t322;
    *(uint64_t*)0x7fff001fed10 = v3063;

    // 0x14076bf1c: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = t323;
    *(uint8_t*)0x7fff001fed0e = t324;
    *(uint8_t*)0x7fff001fed0d = t325;
    *(uint8_t*)0x7fff001fed0c = t326;
    *(uint8_t*)0x7fff001fed0b = t327;
    *(uint8_t*)0x7fff001fed0a = t328;
    *(uint8_t*)0x7fff001fed09 = t329;
    *(uint64_t*)0x7fff001fed08 = v3076;

    // 0x14076bf2b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t330;
    *(uint8_t*)0x7fff001fed66 = t331;
    *(uint8_t*)0x7fff001fed65 = t332;
    *(uint8_t*)0x7fff001fed64 = t333;
    *(uint8_t*)0x7fff001fed63 = t334;
    *(uint8_t*)0x7fff001fed62 = t335;
    *(uint8_t*)0x7fff001fed61 = t336;
    *(uint64_t*)0x7fff001fed60 = v3089;

    // 0x14076bf3a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t337;
    *(uint8_t*)0x7fff001fed5e = t338;
    *(uint8_t*)0x7fff001fed5d = t339;
    *(uint8_t*)0x7fff001fed5c = t340;
    *(uint8_t*)0x7fff001fed5b = t341;
    *(uint8_t*)0x7fff001fed5a = t342;
    *(uint8_t*)0x7fff001fed59 = t343;
    *(uint64_t*)0x7fff001fed58 = v3102;

    // 0x14076bf49: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t344;
    *(uint8_t*)0x7fff001fedce = t345;
    *(uint8_t*)0x7fff001fedcd = t346;
    *(uint8_t*)0x7fff001fedcc = t347;
    *(uint8_t*)0x7fff001fedcb = t348;
    *(uint8_t*)0x7fff001fedca = t349;
    *(uint8_t*)0x7fff001fedc9 = t350;
    *(uint64_t*)0x7fff001fedc8 = v3115;

    // 0x14076bf55: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v3128;

    // 0x14076bf64: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t358;
    *(uint8_t*)0x7fff001fecfe = t359;
    *(uint8_t*)0x7fff001fecfd = t360;
    *(uint8_t*)0x7fff001fecfc = t361;
    *(uint8_t*)0x7fff001fecfb = t362;
    *(uint8_t*)0x7fff001fecfa = t363;
    *(uint8_t*)0x7fff001fecf9 = t364;
    *(uint64_t*)0x7fff001fecf8 = v3141;

    // 0x14076bf73: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xdd;
    *(uint8_t*)0x7fff001fecf6 = 0xa7;
    *(uint8_t*)0x7fff001fecf5 = 0x56;
    *(uint8_t*)0x7fff001fecf4 = 0x92;
    *(uint8_t*)0x7fff001fecf3 = 0xc6;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0x4c;
    *(uint64_t*)0x7fff001fecf0 = v3154;

    // 0x14076bf88: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3169;

    // 0x14076bfb3: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2883;

    // 0x14076bfce: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3061;

    // 0x14076bfd8: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2916;

    // 0x14076bff1: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3306;

    // 0x14076c03a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3396;

    // 0x14076c04b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xbddfc94b2d501de7;

    // 0x14076c04e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14076c05f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xbddfc94b2d501de8;

    // 0x14076c09b: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7fff001fed4f = t330;
    *(uint8_t*)0x7fff001fed4e = t331;
    *(uint8_t*)0x7fff001fed4d = t332;
    *(uint8_t*)0x7fff001fed4c = t333;
    *(uint8_t*)0x7fff001fed4b = t334;
    *(uint8_t*)0x7fff001fed4a = t335;
    *(uint8_t*)0x7fff001fed49 = t336;
    *(uint64_t*)0x7fff001fed48 = v3089;

    // 0x14076c0c0: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fed4f = t302;
    *(uint8_t*)0x7fff001fed4e = t303;
    *(uint8_t*)0x7fff001fed4d = t304;
    *(uint8_t*)0x7fff001fed4c = t305;
    *(uint8_t*)0x7fff001fed4b = t306;
    *(uint8_t*)0x7fff001fed4a = t307;
    *(uint8_t*)0x7fff001fed49 = t308;
    *(uint64_t*)0x7fff001fed48 = v3035;

    // 0x14076c0e5: mov qword ptr [r8 + rax], r13
    *(uint8_t*)0x7fff001fed4f = t323;
    *(uint8_t*)0x7fff001fed4e = t324;
    *(uint8_t*)0x7fff001fed4d = t325;
    *(uint8_t*)0x7fff001fed4c = t326;
    *(uint8_t*)0x7fff001fed4b = t327;
    *(uint8_t*)0x7fff001fed4a = t328;
    *(uint8_t*)0x7fff001fed49 = t329;
    *(uint64_t*)0x7fff001fed48 = v3076;

    // 0x14076c10e: mov qword ptr [r8 + rax], rcx
    *(uint64_t*)0x7fff001fed48 = v3613;

    // 0x14076c13a: mov qword ptr [rsi + r8], rax
    *(uint8_t*)0x7fff001fed4f = t365;
    *(uint8_t*)0x7fff001fed4e = t366;
    *(uint8_t*)0x7fff001fed4d = t367;
    *(uint8_t*)0x7fff001fed4c = t368;
    *(uint8_t*)0x7fff001fed4b = t369;
    *(uint8_t*)0x7fff001fed4a = t370;
    *(uint8_t*)0x7fff001fed49 = t371;
    *(uint64_t*)0x7fff001fed48 = v3659;

    // 0x14076c166: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001fed4f = t372;
    *(uint8_t*)0x7fff001fed4e = t373;
    *(uint8_t*)0x7fff001fed4d = t374;
    *(uint8_t*)0x7fff001fed4c = t375;
    *(uint8_t*)0x7fff001fed4b = t376;
    *(uint8_t*)0x7fff001fed4a = t377;
    *(uint8_t*)0x7fff001fed49 = t378;
    *(uint64_t*)0x7fff001fed48 = v3703;

    // 0x14076c177: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x19856eff82e86c89;

    // 0x14076c18a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x19856eff82e86c8a;

    // 0x14076c216: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x7f;
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x1f;
    *(uint8_t*)0x7fff001ff039 = 0xf0;
    *(uint64_t*)0x7fff001ff038 = v3874;

    // 0x14076c27a: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001ff027 = t379;
    *(uint8_t*)0x7fff001ff026 = t380;
    *(uint8_t*)0x7fff001ff025 = t381;
    *(uint8_t*)0x7fff001ff024 = t382;
    *(uint8_t*)0x7fff001ff023 = t383;
    *(uint8_t*)0x7fff001ff022 = t384;
    *(uint8_t*)0x7fff001ff021 = t385;
    *(uint64_t*)0x7fff001ff020 = v4001;

    // 0x14076c2a2: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3747;

    // 0x14076c2a9: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4064;

    // 0x14076c2bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x23;
    *(uint8_t*)0x7fff001fedd6 = 0x21;
    *(uint8_t*)0x7fff001fedd5 = 0xe7;
    *(uint8_t*)0x7fff001fedd4 = 0xa;
    *(uint8_t*)0x7fff001fedd3 = 0xba;
    *(uint8_t*)0x7fff001fedd2 = 0xf;
    *(uint8_t*)0x7fff001fedd1 = 0x2;
    *(uint64_t*)0x7fff001fedd0 = v4085;

    // 0x14076c2d4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4121;

    // 0x14076c30f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4178;

    // 0x14076c344: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4247;

    // 0x14076c3e0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4455;

    // 0x14076c41d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4527;

    // 0x14076c42a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3440;

    // 0x14076c436: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4573;

    // 0x14076c442: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4592;

    // 0x14076c449: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x86;
    *(uint8_t*)0x7fff001fed9e = 0x10;
    *(uint8_t*)0x7fff001fed9d = 0x1a;
    *(uint8_t*)0x7fff001fed9c = 0x70;
    *(uint8_t*)0x7fff001fed9b = 0x5d;
    *(uint8_t*)0x7fff001fed9a = 0x15;
    *(uint8_t*)0x7fff001fed99 = 0x5e;
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x14076c459: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14076c4ab: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c4b3: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c4b9: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14076c4f0: cmp qword ptr [rbp - 0x30], r10
    *(bytes<0>*)<sym> = v4527;

    // 0x14076c511: cmp r9, r10
    *(bytes<0>*)<sym> = v4672;

    // 0x14076c529: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4916;

    // 0x14076c580: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c588: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c598: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c5a2: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076c5cc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x9d;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0xf9;
    *(uint8_t*)0x7fff001feda4 = 0x15;
    *(uint8_t*)0x7fff001feda3 = 0x47;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0xc6;
    *(uint64_t*)0x7fff001feda0 = v5204;

    // 0x14076c654: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5356;

    // 0x14076c6c6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5467;

    // 0x14076c6ce: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xf4;
    *(uint8_t*)0x7fff001fed2e = 0x11;
    *(uint8_t*)0x7fff001fed2d = 0x94;
    *(uint8_t*)0x7fff001fed2c = 0x82;
    *(uint8_t*)0x7fff001fed2b = 0x58;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0x1f;
    *(uint64_t*)0x7fff001fed28 = v5485;

    // 0x14076c6eb: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xb;
    *(uint8_t*)0x7fff001fed3e = 0xee;
    *(uint8_t*)0x7fff001fed3d = 0x6b;
    *(uint8_t*)0x7fff001fed3c = 0x7d;
    *(uint8_t*)0x7fff001fed3b = 0xa7;
    *(uint8_t*)0x7fff001fed3a = 0x40;
    *(uint8_t*)0x7fff001fed39 = 0xe0;
    *(uint64_t*)0x7fff001fed38 = v5500;

    // 0x14076c800: and esi, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x14076c806: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v5840;

    // 0x14076c8cf: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t394;
    *(uint8_t*)0x7fff001fed36 = t395;
    *(uint8_t*)0x7fff001fed35 = t396;
    *(uint8_t*)0x7fff001fed34 = t397;
    *(uint8_t*)0x7fff001fed33 = t398;
    *(uint8_t*)0x7fff001fed32 = t399;
    *(uint8_t*)0x7fff001fed31 = t400;
    *(uint64_t*)0x7fff001fed30 = v6081;

    // 0x14076c8f3: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6125;

    // 0x14076c93f: mov byte ptr [rcx + rsi], r13b
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x14076c946: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6210;

    // 0x14076c954: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xd0;
    *(uint8_t*)0x7fff001fedb6 = 0x98;
    *(uint8_t*)0x7fff001fedb5 = 0xa2;
    *(uint8_t*)0x7fff001fedb4 = 0x19;
    *(uint8_t*)0x7fff001fedb3 = 0x55;
    *(uint8_t*)0x7fff001fedb2 = 0x55;
    *(uint8_t*)0x7fff001fedb1 = 0x4d;
    *(uint64_t*)0x7fff001fedb0 = v6239;

    // 0x14076c974: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t401;
    *(uint8_t*)0x7fff001fed46 = t402;
    *(uint8_t*)0x7fff001fed45 = t403;
    *(uint8_t*)0x7fff001fed44 = t404;
    *(uint8_t*)0x7fff001fed43 = t405;
    *(uint8_t*)0x7fff001fed42 = t406;
    *(uint8_t*)0x7fff001fed41 = t407;
    *(uint64_t*)0x7fff001fed40 = v6281;

    // 0x14076ca8a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6588;

    // 0x14076cad1: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = 0x9d;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0xf9;
    *(uint8_t*)0x7fff001ff00c = 0x15;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc6;
    *(uint64_t*)0x7fff001ff008 = v6665;

    // 0x14076cb53: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t408;
    *(uint8_t*)0x7fff001fee16 = t409;
    *(uint8_t*)0x7fff001fee15 = t410;
    *(uint8_t*)0x7fff001fee14 = t411;
    *(uint8_t*)0x7fff001fee13 = t412;
    *(uint8_t*)0x7fff001fee12 = t413;
    *(uint8_t*)0x7fff001fee11 = t414;
    *(uint64_t*)0x7fff001fee10 = v6841;

    // 0x14076cb8f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
    *(uint64_t*)0x7fff001fee20 = v6892;

    // 0x14076cbd5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7001;

    // 0x14076cbdc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t422;
    *(uint8_t*)0x7fff001fed86 = t423;
    *(uint8_t*)0x7fff001fed85 = t424;
    *(uint8_t*)0x7fff001fed84 = t425;
    *(uint8_t*)0x7fff001fed83 = t426;
    *(uint8_t*)0x7fff001fed82 = t427;
    *(uint8_t*)0x7fff001fed81 = t428;
    *(uint64_t*)0x7fff001fed80 = v7025;

    // 0x14076cbf7: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t429;
    *(uint8_t*)0x7fff001fee0e = t430;
    *(uint8_t*)0x7fff001fee0d = t431;
    *(uint8_t*)0x7fff001fee0c = t432;
    *(uint8_t*)0x7fff001fee0b = t433;
    *(uint8_t*)0x7fff001fee0a = t434;
    *(uint8_t*)0x7fff001fee09 = t435;
    *(uint64_t*)0x7fff001fee08 = v7058;

    // 0x14076cc26: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t436;
    *(uint8_t*)0x7fff001fee1e = t437;
    *(uint8_t*)0x7fff001fee1d = t438;
    *(uint8_t*)0x7fff001fee1c = t439;
    *(uint8_t*)0x7fff001fee1b = t440;
    *(uint8_t*)0x7fff001fee1a = t441;
    *(uint8_t*)0x7fff001fee19 = t442;
    *(uint64_t*)0x7fff001fee18 = v7144;

    // 0x14076cc3a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6811;

    // 0x14076cc47: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t443;
    *(uint8_t*)0x7fff001fedce = t444;
    *(uint8_t*)0x7fff001fedcd = t445;
    *(uint8_t*)0x7fff001fedcc = t446;
    *(uint8_t*)0x7fff001fedcb = t447;
    *(uint8_t*)0x7fff001fedca = t448;
    *(uint8_t*)0x7fff001fedc9 = t449;
    *(uint64_t*)0x7fff001fedc8 = v7207;

    // 0x14076cc52: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t450;
    *(uint8_t*)0x7fff001fed8e = t451;
    *(uint8_t*)0x7fff001fed8d = t452;
    *(uint8_t*)0x7fff001fed8c = t453;
    *(uint8_t*)0x7fff001fed8b = t454;
    *(uint8_t*)0x7fff001fed8a = t455;
    *(uint8_t*)0x7fff001fed89 = t456;
    *(uint64_t*)0x7fff001fed88 = v7229;

    // 0x14076ccae: or eax, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x14076ccb0: lea r13d, [r8 + rbx]
    *(bytes<0>*)<sym> = t457;

    // 0x14076ccbf: mov r12d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x14076ccc2: and r12d, edi
    *(bytes<0>*)<sym> = t458;

    // 0x14076ccc5: and ecx, edi
    *(bytes<0>*)<sym> = t459;

    // 0x14076ccd1: mov esi, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x14076ccd4: and esi, edi
    *(bytes<0>*)<sym> = t461;

    // 0x14076ccdd: lea r10d, [rax + r11]
    *(bytes<0>*)<sym> = t460;

    // 0x14076cce1: or r11d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x14076cce7: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076ccf1: cmp r13d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x14076ccfe: and ecx, edi
    *(bytes<0>*)<sym> = t463;

    // 0x14076cd03: sub r10d, r12d
    *(bytes<0>*)<sym> = t464;

    // 0x14076cd09: and edx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x14076cd20: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076cd29: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14076cd37: cmp edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x14076cd44: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t467;
    *(uint8_t*)0x7fff001fee46 = t468;
    *(uint8_t*)0x7fff001fee45 = t469;
    *(uint8_t*)0x7fff001fee44 = t470;
    *(uint8_t*)0x7fff001fee43 = t471;
    *(uint8_t*)0x7fff001fee42 = t472;
    *(uint8_t*)0x7fff001fee41 = t473;
    *(uint64_t*)0x7fff001fee40 = v7584;

    // 0x14076cd4f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t474;
    *(uint8_t*)0x7fff001fee4e = t475;
    *(uint8_t*)0x7fff001fee4d = t476;
    *(uint8_t*)0x7fff001fee4c = t477;
    *(uint8_t*)0x7fff001fee4b = t478;
    *(uint8_t*)0x7fff001fee4a = t479;
    *(uint8_t*)0x7fff001fee49 = t480;
    *(uint64_t*)0x7fff001fee48 = v7597;

    // 0x14076cd57: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t481;
    *(uint8_t*)0x7fff001fee76 = t482;
    *(uint8_t*)0x7fff001fee75 = t483;
    *(uint8_t*)0x7fff001fee74 = t484;
    *(uint8_t*)0x7fff001fee73 = t485;
    *(uint8_t*)0x7fff001fee72 = t486;
    *(uint8_t*)0x7fff001fee71 = t487;
    *(uint64_t*)0x7fff001fee70 = v7610;

    // 0x14076cd62: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t488;
    *(uint8_t*)0x7fff001fee96 = t489;
    *(uint8_t*)0x7fff001fee95 = t490;
    *(uint8_t*)0x7fff001fee94 = t491;
    *(uint8_t*)0x7fff001fee93 = t492;
    *(uint8_t*)0x7fff001fee92 = t493;
    *(uint8_t*)0x7fff001fee91 = t494;
    *(uint64_t*)0x7fff001fee90 = v7623;

    // 0x14076cd66: mov qword ptr [r13 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7314;

    // 0x14076cd70: add r11d, r12d
    *(bytes<0>*)<sym> = t495;

    // 0x14076cd73: neg r11d
    *(bytes<0>*)<sym> = t496;

    // 0x14076cd76: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t497;

    // 0x14076cd9f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t498;
    *(bytes<0>*)<sym> = t499;

    // 0x14076cde4: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v7827;

    // 0x14076ce13: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7866;

    // 0x14076ce7f: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x9d;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xf9;
    *(uint8_t*)0x7fff001fef34 = 0x15;
    *(uint8_t*)0x7fff001fef33 = 0x47;
    *(uint8_t*)0x7fff001fef32 = 0x23;
    *(uint8_t*)0x7fff001fef31 = 0xc6;
    *(uint64_t*)0x7fff001fef30 = v7991;

    // 0x14076cec9: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v8057;

    // 0x14076cf27: movzx eax, bl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x14076cf45: mov qword ptr [r13 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
    *(uint64_t*)0x7fff001fef40 = v8198;

    // 0x14076cf84: mov qword ptr [r13 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t523;
    *(uint8_t*)0x7fff001fef66 = t524;
    *(uint8_t*)0x7fff001fef65 = t525;
    *(uint8_t*)0x7fff001fef64 = t526;
    *(uint8_t*)0x7fff001fef63 = t527;
    *(uint8_t*)0x7fff001fef62 = t528;
    *(uint8_t*)0x7fff001fef61 = t529;
    *(uint64_t*)0x7fff001fef60 = v8260;

    // 0x14076cf9f: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t530;
    *(uint8_t*)0x7fff001fefb6 = t531;
    *(uint8_t*)0x7fff001fefb5 = t532;
    *(uint8_t*)0x7fff001fefb4 = t533;
    *(uint8_t*)0x7fff001fefb3 = t534;
    *(uint8_t*)0x7fff001fefb2 = t535;
    *(uint8_t*)0x7fff001fefb1 = t536;
    *(uint64_t*)0x7fff001fefb0 = v8309;

    // 0x14076cff5: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0xb0;
    *(uint8_t*)0x7fff001fefdc = 0xfb;
    *(uint8_t*)0x7fff001fefdb = 0xc3;
    *(uint8_t*)0x7fff001fefda = 0x44;
    *(uint8_t*)0x7fff001fefd9 = 0x42;
    *(uint64_t*)0x7fff001fefd8 = v8396;

    // 0x140483216: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x14048321b;

    // 0x140483223: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x140483227;

    // 0x9d00f9154723dcaa: add byte ptr [rax], al
    *(uint8_t*)0x9d00f9154723c69a = 0x6a;
```
